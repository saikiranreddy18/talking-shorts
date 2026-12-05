#!/usr/bin/env python3
"""Assemble selected source ranges into a vertical story cut and time map."""

import argparse
import json
import math
from pathlib import Path
import subprocess
import tempfile


def run(*args):
    subprocess.run(args, check=True)


def probe(path):
    data = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)]
    )
    return json.loads(data)


def read_plan(path):
    plan = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(plan, dict) or not isinstance(plan.get("clips"), list) or not plan["clips"]:
        raise ValueError("The plan needs a nonempty clips list.")
    width, height, fps = (plan.get(key, default) for key, default in
                          (("width", 1080), ("height", 1920), ("fps", 30)))
    if any(type(value) is not int or value <= 0 for value in (width, height, fps)):
        raise ValueError("Width, height, and fps must be positive integers.")
    if width % 2 or height % 2 or fps > 120:
        raise ValueError("Dimensions must be even and fps must be at most 120.")
    media = {}
    edits = []
    for index, clip in enumerate(plan["clips"], 1):
        if not isinstance(clip, dict) or not isinstance(clip.get("src"), str) or not clip["src"].strip():
            raise ValueError(f"Clip {index} needs a source path.")
        src = (path.parent / clip["src"]).resolve(strict=True)
        if src not in media:
            media[src] = probe(src)
        info = media[src]
        streams = info["streams"]
        video = next((stream for stream in streams if stream["codec_type"] == "video"
                      and not stream.get("disposition", {}).get("attached_pic")), None)
        if video is None:
            raise ValueError(f"Clip {index} has no video stream.")
        audio = next((stream["index"] for stream in streams if stream["codec_type"] == "audio"), None)
        duration = float(video.get("duration") or info["format"].get("duration", 0))
        start, end = float(clip["in"]), float(clip["out"])
        if not math.isfinite(start) or not math.isfinite(end) or not 0 <= start < end <= duration + 0.001:
            raise ValueError(f"Clip {index} range {start}–{end} exceeds source duration {duration:.3f}s.")
        frames = round((end - start) * fps)
        if frames < 1:
            raise ValueError(f"Clip {index} is shorter than one output frame.")
        fit = clip.get("fit", "contain")
        if fit not in {"contain", "cover"}:
            raise ValueError(f"Clip {index} fit must be contain or cover.")
        edits.append((src, start, end, frames, fit, video["index"], audio))
    return width, height, fps, edits


def assemble(plan, output):
    width, height, fps, edits = read_plan(plan)
    sidecar = output.with_suffix(".timeline.json")
    if output.suffix.lower() != ".mp4":
        raise ValueError("The output filename must end in .mp4.")
    if output.exists() or sidecar.exists():
        raise ValueError("This revision already exists. Choose a new output filename.")
    if output == plan or any(output == edit[0] for edit in edits):
        raise ValueError("The output must be different from all inputs.")
    output.parent.mkdir(parents=True, exist_ok=True)
    timeline = []
    cursor = 0
    with tempfile.TemporaryDirectory(prefix=".story-", dir=output.parent) as folder:
        work = Path(folder)
        lines = []
        for i, (src, start, end, frames, fit, video, audio) in enumerate(edits):
            name = f"segment-{i:04d}.mkv"
            lines.append(f"file '{name}'")
            length = frames / fps
            filters = (f"scale={width}:{height}:force_original_aspect_ratio="
                       f"{'decrease' if fit == 'contain' else 'increase'}:force_divisible_by=2,"
                       + (f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2" if fit == "contain"
                          else f"crop={width}:{height}")
                       + f",setsar=1,fps={fps},tpad=stop_mode=clone:stop_duration={1/fps:.9f},"
                         f"trim=end_frame={frames}")
            args = ["ffmpeg", "-nostdin", "-v", "error", "-ss", str(start), "-i", str(src)]
            if audio is None:
                args += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
            args += ["-map", f"0:{video}", "-map", f"0:{audio}" if audio is not None else "1:a:0",
                     "-vf", filters, "-af", "aresample=48000,apad", "-t", f"{length:.9f}",
                     "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                     "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", str(work / name)]
            run(*args)
            timeline.append({"source": str(src), "source_in": start, "source_out": end,
                             "first_frame": cursor, "end_frame_exclusive": cursor + frames,
                             "edit_in": cursor / fps, "edit_out": (cursor + frames) / fps})
            cursor += frames
        manifest = work / "segments.txt"
        manifest.write_text("\n".join(lines) + "\n", encoding="ascii")
        video = work / "story.mp4"
        run("ffmpeg", "-nostdin", "-v", "error", "-f", "concat", "-safe", "1", "-i",
            str(manifest), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags",
            "+faststart", str(video))
        report = work / "story.timeline.json"
        report.write_text(json.dumps({"fps": fps, "duration": cursor / fps, "clips": timeline},
                                     indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        video.rename(output)
        report.rename(sidecar)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        assemble(args.plan.resolve(), args.output.resolve())
    except (OSError, ValueError, TypeError, KeyError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"Assembly failed: {error}\n")
    print(f"Created {args.output} and {args.output.with_suffix('.timeline.json')}")


if __name__ == "__main__":
    main()
