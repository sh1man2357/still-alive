"""Encode a smaller AVC/AAC print from the completed 48 fps master."""

import argparse
import subprocess
from pathlib import Path

from film.score import ffmpeg


def make_copy(src, out, nv=False):
    if src.resolve() == out.resolve():
        raise ValueError("Choose a different path for the viewing copy")
    out.parent.mkdir(parents=True, exist_ok=True)
    cpu = ["-c:v", "libx264", "-preset", "fast", "-crf", "17"]
    gpu = [
        "-c:v",
        "h264_nvenc",
        "-preset",
        "p6",
        "-rc",
        "vbr",
        "-cq",
        "19",
        "-b:v",
        "15M",
        "-bf",
        "3",
        "-spatial-aq",
        "1",
        "-aq-strength",
        "6",
    ]
    subprocess.run(
        [
            ffmpeg(),
            "-nostdin",
            "-hide_banner",
            "-loglevel",
            "error",
            "-y",
            "-i",
            str(src),
            "-map",
            "0:v:0",
            "-map",
            "0:a:0",
            "-vf",
            "scale=1920:1080:flags=lanczos+accurate_rnd+full_chroma_int,format=yuv420p",
            "-colorspace",
            "bt709",
            "-color_primaries",
            "bt709",
            "-color_trc",
            "bt709",
            "-color_range",
            "tv",
            *(gpu if nv else cpu),
            "-maxrate",
            "24M",
            "-bufsize",
            "48M",
            "-bsf:v",
            "h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1",
            "-c:a",
            "copy",
            "-movflags",
            "+faststart",
            str(out),
        ],
        check=True,
    )
    print(out, out.stat().st_size)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--src", type=Path, default=Path("output/Still Alive - Beneath the Paper.mp4")
    )
    p.add_argument(
        "--out",
        type=Path,
        default=Path("output/Still Alive - Beneath the Paper 1080p.mp4"),
    )
    p.add_argument("--nv", action="store_true")
    opts = p.parse_args()
    make_copy(opts.src, opts.out, opts.nv)
