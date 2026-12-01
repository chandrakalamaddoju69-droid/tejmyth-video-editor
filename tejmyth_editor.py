#!/usr/bin/env python3
"""TejMyth 9:16 split-screen compositor. Requires FFmpeg and ffprobe."""
from __future__ import annotations
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

def run(cmd: list[str]) -> str:
    return subprocess.run(cmd, check=True, text=True, capture_output=True).stdout.strip()

def probe(path: Path) -> dict:
    return json.loads(run([
        "ffprobe", "-v", "error", "-show_entries",
        "format=duration:stream=codec_type,width,height", "-of", "json", str(path)
    ]))

def validate_ass(path: Path) -> None:
    in_events = False
    for n, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        if line.strip() == "[Events]":
            in_events = True
        elif in_events and line.startswith("Dialogue:"):
            fields = line.split(",", 9)
            if len(fields) != 10:
                raise SystemExit(f"Invalid ASS Dialogue at line {n}")
            if "\\N" in fields[9] or "\\n" in fields[9] or "\n" in fields[9]:
                raise SystemExit(f"Subtitle at line {n} has a line break; keep one line only.")

def main() -> None:
    p = argparse.ArgumentParser(description="Render TejMyth 9:16 documentary")
    p.add_argument("--speaker", required=True, type=Path)
    p.add_argument("--animation", required=True, type=Path)
    p.add_argument("--subtitles", type=Path)
    p.add_argument("--output", required=True, type=Path)
    p.add_argument("--fps", type=int, default=30)
    p.add_argument("--crf", type=int, default=18)
    p.add_argument("--font-dir", type=Path)
    a = p.parse_args()

    for binary in ("ffmpeg", "ffprobe"):
        if not shutil.which(binary):
            raise SystemExit(f"{binary} is required and must be on PATH.")
    for f in (a.speaker, a.animation):
        if not f.is_file():
            raise SystemExit(f"Missing input file: {f}")
    if a.subtitles:
        if not a.subtitles.is_file():
            raise SystemExit(f"Missing subtitle file: {a.subtitles}")
        validate_ass(a.subtitles)

    a.output.parent.mkdir(parents=True, exist_ok=True)
    filters = (
        "[0:v]scale=1080:960:force_original_aspect_ratio=increase,"
        "crop=1080:960,setsar=1,fps={fps}[bottom];"
        "[1:v]scale=1080:960:force_original_aspect_ratio=increase,"
        "crop=1080:960,setsar=1,fps={fps}[top];"
        "[top][bottom]vstack=inputs=2[base]"
    ).format(fps=a.fps)

    video_map = "[base]"
    if a.subtitles:
        sub = a.subtitles.resolve().as_posix().replace(":", "\\:")
        fonts = f":fontsdir='{a.font_dir.resolve().as_posix()}'" if a.font_dir else ""
        filters += f";[base]ass='{sub}'{fonts}[vout]"
        video_map = "[vout]"

    cmd = [
        "ffmpeg", "-y", "-i", str(a.speaker), "-stream_loop", "-1", "-i", str(a.animation),
        "-filter_complex", filters, "-map", video_map, "-map", "0:a?",
        "-c:v", "libx264", "-preset", "medium", "-crf", str(a.crf),
        "-pix_fmt", "yuv420p", "-r", str(a.fps),
        "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
        str(a.output)
    ]
    print("Rendering TejMyth split-screen video...")
    subprocess.run(cmd, check=True)
    info = probe(a.output)
    v = next((s for s in info.get("streams", []) if s.get("codec_type") == "video"), {})
    if (v.get("width"), v.get("height")) != (1080, 1920):
        raise SystemExit(f"Output QA failed: expected 1080x1920, got {v}")
    print(f"Verified: {a.output} — 1080x1920")

if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as e:
        print(e.stderr or str(e), file=sys.stderr)
        raise SystemExit(e.returncode)
