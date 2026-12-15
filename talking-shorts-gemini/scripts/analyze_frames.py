"""Measure every decoded frame in a local MP4, folder, or ZIP of MP4s."""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import csv
import gzip
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import shutil
import statistics
import subprocess
import tempfile
from zipfile import ZipFile

HEADER = re.compile(r"frame:\s*(\d+)\s+pts:\s*-?\d+\s+pts_time:\s*(\S+)")
KEYS = ("lavfi.scd.score", "lavfi.signalstats.YAVG", "lavfi.signalstats.YDIF",
        "lavfi.signalstats.SATAVG")
FIELDS = ("frame", "seconds", "scene_score", "luma_8bit", "luma_change_8bit", "saturation_8bit")


def run(*args):
    return subprocess.run(args, check=True, capture_output=True, text=True, encoding="utf-8").stdout


def frame_rows(log):
    current = None
    for line in log.splitlines():
        match = HEADER.search(line)
        if match:
            if current is not None:
                yield tuple(current)
            current = [int(match[1]), float(match[2]), None, None, None, None]
        elif current is not None:
            key, _, value = line.partition("=")
            if key in KEYS:
                current[KEYS.index(key) + 2] = float(value)
    if current is not None:
        yield tuple(current)


def analyze(video, work, output, group, label):
    probe = json.loads(run("ffprobe", "-v", "error", "-show_streams",
                           "-show_format", "-of", "json", str(video)))
    stream = next(s for s in probe["streams"] if s["codec_type"] == "video")
    log = run("ffmpeg", "-nostdin", "-v", "error", "-threads", "1",
              "-filter_threads", "1", "-i", str(video), "-map", "0:v:0",
              "-vf", "scale=160:160:force_original_aspect_ratio=decrease,format=yuv420p,scdet,signalstats,metadata=print:file=-",
              "-an", "-f", "null", "-")
    rows = list(frame_rows(log))
    if not rows or any(None in row for row in rows):
        raise ValueError(f"Incomplete decoded frame metrics for {label}")
    duration = float(stream.get("duration") or probe["format"]["duration"])
    changes = []
    for frame, time, score, *_ in rows:
        if frame and score >= 10 and (not changes or time - changes[-1]["seconds"] >= .20):
            changes.append(dict(frame=frame, seconds=time, scene_score=score))
    boundaries = [0, *(cut["seconds"] for cut in changes if 0 < cut["seconds"] < duration), duration]
    shot_lengths = [b - a for a, b in zip(boundaries, boundaries[1:])]
    digest = hashlib.file_digest(work, "sha256").hexdigest()
    output.mkdir(parents=True, exist_ok=True)
    destination = output / f"{video.stem}-{digest[:10]}.frames.csv.gz"
    with tempfile.NamedTemporaryFile(dir=output, delete=False) as temp:
        partial = Path(temp.name)
    try:
        with gzip.open(partial, "wt", encoding="utf-8", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(FIELDS)
            writer.writerows(rows)
        partial.replace(destination)
    finally:
        partial.unlink(missing_ok=True)
    return dict(group=group, source=label, sha256=digest, frame_count=len(rows),
                duration_s=duration, audio=any(s["codec_type"] == "audio" for s in probe["streams"]),
                width=stream["width"], height=stream["height"], candidate_cuts=len(changes),
                median_candidate_shot_s=round(statistics.median(shot_lengths), 3),
                mean_luma=round(statistics.mean(row[3] for row in rows), 3),
                mean_luma_change=round(statistics.mean(row[4] for row in rows), 3),
                mean_saturation=round(statistics.mean(row[5] for row in rows), 3),
                frame_file=destination.name, cuts=changes)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--jobs", type=int, default=4)
    args = parser.parse_args()
    source, output = args.source.resolve(), args.output.resolve()

    def inspect(label):
        path = PurePosixPath(label)
        if source.suffix.lower() == ".zip":
            with ZipFile(source) as archive, tempfile.TemporaryDirectory() as directory:
                video = Path(directory) / path.name
                with archive.open(label) as entry, video.open("wb") as target:
                    shutil.copyfileobj(entry, target)
                with video.open("rb") as binary:
                    return analyze(video, binary, output, path.parent.name, label)
        video = source / label if source.is_dir() else source
        with video.open("rb") as binary:
            return analyze(video, binary, output, video.parent.name, label)

    if source.is_dir():
        labels = sorted(p.relative_to(source).as_posix() for p in source.rglob("*.mp4"))
    elif source.suffix.lower() == ".zip":
        with ZipFile(source) as archive:
            labels = sorted({name for name in archive.namelist() if name.lower().endswith(".mp4")})
    else:
        labels = [source.name]
    if not labels:
        parser.error("No MP4 videos found")
    output.mkdir(parents=True, exist_ok=True)
    failures = 0
    with ThreadPoolExecutor(max_workers=args.jobs) as pool, (output / "videos.jsonl").open("w", encoding="utf-8") as report:
        tasks = {pool.submit(inspect, label): label for label in labels}
        for index, task in enumerate(as_completed(tasks), 1):
            try:
                result = task.result()
            except (OSError, RuntimeError, ValueError, StopIteration, subprocess.SubprocessError) as error:
                result = dict(source=tasks[task], error=str(error))
                failures += 1
            report.write(json.dumps(result, ensure_ascii=False) + "\n")
            report.flush()
            if index % 20 == 0 or index == len(labels):
                print(f"{index}/{len(labels)} videos measured, {failures} failed", flush=True)
    return bool(failures)


if __name__ == "__main__":
    raise SystemExit(main())
