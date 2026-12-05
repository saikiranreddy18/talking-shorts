#!/usr/bin/env python3
"""Jump-cut a talking-head take: remove pauses and dead air the way Shorts creators do.

Usage: python cuts.py IN.mp4 OUT.mp4 [--gap 0.30] [--pad 0.06] [--noise -35]
  --gap    pauses longer than this (seconds) are cut. Varun ~0.25, Vaibhav ~0.30, Sharan ~0.35, Kowshik ~0.30
  --pad    keep this much air on each side of speech
  --noise  silence threshold in dB (raise to -30 in a noisy room)
Writes OUT.mp4 (keyframe every frame-second so HyperFrames can seek it) and OUT.cuts.json.
Transcribe the OUT file afterwards, so word times match the cut video.
"""
import json, re, subprocess, sys
from fractions import Fraction


def arg(name, default):
    return float(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default


def main():
    src, out = sys.argv[1], sys.argv[2]
    gap, pad, noise = arg("--gap", .30), arg("--pad", .06), arg("--noise", -35)
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]).strip())
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-af", f"silencedetect=noise={noise}dB:d={gap}", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    if len(ends) < len(starts):
        ends.append(dur)
    keep, t = [], 0.0
    for s, e in zip(starts, ends):
        a, b = t, min(dur, s + pad)
        if b - a > .12:
            keep.append([round(max(0, a), 3), round(b, 3)])
        t = max(0, e - pad)
    if dur - t > .12:
        keep.append([round(t, 3), round(dur, 3)])
    if not keep:
        sys.exit("no speech found; check --noise")
    parts, n = [], len(keep)
    for i, (a, b) in enumerate(keep):
        parts.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[a{i}];")
    flt = "".join(parts) + "".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][a]"
    fps = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0", src]).decode().strip()
    try:
        g = max(1, round(Fraction(fps)))
    except (ValueError, ZeroDivisionError):
        g = 30
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", src, "-filter_complex", flt, "-map", "[v]", "-map", "[a]",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-g", str(g), "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", out], check=True)
    new = sum(b - a for a, b in keep)
    json.dump({"source": src, "kept": keep, "before_s": round(dur, 2), "after_s": round(new, 2), "cuts": n - 1}, open(out + ".cuts.json", "w"), indent=1)
    print(json.dumps({"before_s": round(dur, 2), "after_s": round(new, 2), "removed_s": round(dur - new, 2), "jump_cuts": n - 1}))


if __name__ == "__main__":
    main()
