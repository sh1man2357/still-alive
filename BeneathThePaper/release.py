"""Rebuild the 1440p / 48 fps screening print, or reprint just one reel."""

import argparse
import subprocess
import sys
from pathlib import Path

from film.score import TRACK, ffmpeg

BASE = Path(__file__).resolve().parent
REELS = [(0, 52), (52, 45), (97, 31), (128, None)]
TITLE = "Still Alive - Beneath the Paper"


def finish(path, copy_original=False):
    # The cut points are on integral seconds. Never join four independent AAC
    # encodes. Remux the AVC frames unchanged, encode the continuous song once.
    folder = BASE / "work"
    lines = ["ffconcat version 1.0"]
    for i, (_, length) in enumerate(REELS, 1):
        reel = folder / f"reel{i}.mp4"
        if not reel.is_file():
            raise FileNotFoundError(reel)
        lines.append(f"file '{reel.name}'")
        if length:
            lines.append(f"duration {length}")
    concat = folder / "picture.ffconcat"
    concat.write_text("\n".join(lines) + "\n", encoding="ascii")
    path.parent.mkdir(parents=True, exist_ok=True)
    sound = (
        ["-c:a", "copy"]
        if copy_original
        else ["-af", "volume=-2.5dB", "-c:a", "aac", "-b:a", "320k"]
    )
    subprocess.run(
        [
            ffmpeg(),
            "-nostdin",
            "-hide_banner",
            "-loglevel",
            "warning",
            "-y",
            "-f",
            "concat",
            "-safe",
            "1",
            "-i",
            str(concat),
            "-i",
            str(TRACK),
            "-map",
            "0:v:0",
            "-map",
            "1:a:0",
            "-map_metadata",
            "-1",
            "-c:v",
            "copy",
            # Concat can add one 1024-sample AAC priming packet to the video PTS.
            # Remove the same offset from PTS and DTS, preserving reordered frames.
            "-bsf:v",
            "setts=pts=PTS-STARTPTS:dts=DTS-STARTPTS",
            *sound,
            "-movflags",
            "+faststart",
            "-metadata",
            "title=Still Alive | The Type Specimen - Beneath the Paper",
            "-metadata",
            "artist=Jonathan Coulton / Ellen McLain",
            str(path),
        ],
        check=True,
    )
    print(path, path.stat().st_size)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    mode = p.add_mutually_exclusive_group()
    mode.add_argument(
        "--reel", type=int, choices=range(1, 5), help="render just the selected section"
    )
    mode.add_argument(
        "--finish", action="store_true", help="join all four existing sections"
    )
    p.add_argument("--jobs", type=int, default=8)
    p.add_argument("--cpu", action="store_true", help="software x264 encoding")
    p.add_argument(
        "--copy",
        action="store_true",
        help="also retain original MP3 packets in an archive version",
    )
    args = p.parse_args()
    if not args.finish:
        for i, (start, length) in enumerate(REELS, 1):
            if args.reel and args.reel != i:
                continue
            subprocess.run(
                [
                    sys.executable,
                    "-B",
                    "render.py",
                    "-W",
                    "2560",
                    "-H",
                    "1440",
                    "--fps",
                    "48",
                    "--jobs",
                    str(args.jobs),
                    "--start",
                    str(start),
                    *([] if length is None else ["--length", str(length)]),
                    *(["--crf", "15"] if args.cpu else ["--nv", "--crf", "18"]),
                    "-o",
                    f"work/reel{i}.mp4",
                ],
                cwd=BASE,
                check=True,
            )
    if not args.reel:
        finish(BASE / "output" / (TITLE + ".mp4"))
        if args.copy:
            finish(BASE / "output" / (TITLE + " - Original Audio.mp4"), True)
