"""32 s screening excerpt. The complete film has continuous, untrimmed sound."""

import subprocess
from argparse import ArgumentParser
from pathlib import Path

from film.score import ffmpeg
from release import TITLE

if __name__ == "__main__":
    ap = ArgumentParser(description=__doc__)
    ap.add_argument("--nv", action="store_true")
    opts = ap.parse_args()
    target = Path("extras") / "Metamorphosis - 32s.mp4"
    target.parent.mkdir(exist_ok=True)
    codec = (
        [
            "-c:v",
            "h264_nvenc",
            "-preset",
            "p6",
            "-rc",
            "vbr",
            "-cq",
            "18",
            "-b:v",
            "19M",
            "-maxrate",
            "32M",
            "-bufsize",
            "70M",
        ]
        if opts.nv
        else ["-c:v", "libx264", "-crf", "17", "-preset", "medium"]
    )
    subprocess.run(
        [
            ffmpeg(),
            "-nostdin",
            "-v",
            "error",
            "-y",
            "-ss",
            "72",
            "-i",
            f"output/{TITLE}.mp4",
            "-t",
            "32",
            "-vf",
            "scale=1920:1080:flags=lanczos+accurate_rnd",
            "-af",
            "afade=t=in:d=0.03,afade=t=out:st=31.92:d=0.08",
            *codec,
            "-color_primaries",
            "bt709",
            "-color_trc",
            "bt709",
            "-colorspace",
            "bt709",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "aac",
            "-b:a",
            "320k",
            "-movflags",
            "+faststart",
            "-metadata",
            "title=Still Alive | Metamorphosis (01:12-01:44)",
            str(target),
        ],
        check=True,
    )
    print(target, target.stat().st_size)
