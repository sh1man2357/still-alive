"""Decode a print from end to end. Check PTS, motion outliers, and sound alignment."""

import argparse
import re
import subprocess as sp
from pathlib import Path

import numpy as np

from film.score import TRACK, ffmpeg


def audio(path):
    return np.frombuffer(
        sp.check_output(
            [
                ffmpeg(),
                "-v",
                "error",
                "-i",
                str(path),
                "-map",
                "0:a:0",
                "-ac",
                "1",
                "-ar",
                "22050",
                "-f",
                "f32le",
                "-",
            ]
        ),
        "<f4",
    )


def packet_hash(path):
    """Hash audio payloads without covers, metadata, mux timing or re-encoding."""
    return sp.check_output(
        [
            ffmpeg(),
            "-v",
            "error",
            "-i",
            str(path),
            "-map",
            "0:a:0",
            "-c:a",
            "copy",
            "-f",
            "hash",
            "-hash",
            "sha256",
            "-",
        ],
        text=True,
    ).strip()


def soundcheck(path, offset=0):
    if not offset:
        print("Identical audio packets:", packet_hash(path) == packet_hash(TRACK))
    a = audio(TRACK)[round(offset * 22050) :]
    b = audio(path)
    length = min(len(a), len(b))
    print(f"Source {len(a) / 22050:.5f}  Output {len(b) / 22050:.5f} s")
    for frac in [0.025, 0.37, 0.585, 0.821, 0.95]:
        start = round(frac * length)
        x = a[start : start + 17640]
        if len(x) != 17640 or start < 2600 or start + 20140 > length:
            continue
        y = b[start - 2500 : start + 20140]
        k = np.argmax(np.correlate(y, x, "valid")) - 2500
        corr = np.corrcoef(x, b[start + k : start + 17640 + k])[0, 1]
        print(
            "%7.3fs     offset %+d    %+.3fms    r %.6f"
            % (start / 22050, k, k * 1000 / 22050, corr)
        )


def video(path, fps, offset=0):
    Path("work").mkdir(exist_ok=True)
    with open("work/pts.txt", "wb") as log:
        cmd = [
            ffmpeg(),
            "-nostdin",
            "-hide_banner",
            "-nostats",
            "-i",
            str(path),
            "-map",
            "0:v:0",
            "-vf",
            "scale=192:108:flags=area,showinfo",
            "-fps_mode",
            "passthrough",
            "-pix_fmt",
            "gray",
            "-f",
            "rawvideo",
            "-",
        ]
        proc = sp.Popen(cmd, stdout=sp.PIPE, stderr=log)
        prev = None
        R = []
        while True:
            buf = proc.stdout.read(192 * 108)
            if not buf:
                break
            x = np.frombuffer(buf, dtype="u1").astype("f").reshape(108, 192)
            if prev is None:
                prev = x
            err = np.abs(x - prev)
            R.append([x.mean(), x.std(), err.mean(), (err > 60).mean()])
            prev = x
        if proc.wait():
            raise RuntimeError("video decode failed")
    log = Path("work/pts.txt").read_text(errors="replace")
    ts = np.array([int(k) for k in re.findall(r" n:\s*\d+ pts:\s*(-?\d+)", log)])
    r = np.asarray(R)
    if len(ts):
        print(
            "Timestamps",
            len(ts),
            "start",
            ts[0],
            "spacing",
            np.unique(np.diff(ts), return_counts=True),
        )
    print(len(r), "frames", len(r) / fps, "s")
    np.savetxt(
        "work/motion.csv",
        np.column_stack([np.arange(len(r)) / fps + offset, r]),
        header="time,mean,contrast,delta,change",
        delimiter=",",
        fmt="%.4f",
    )
    print("Largest interframe changes")
    print(
        " ".join(
            "%.3fs/%d" % (j / fps + offset, r[j, 2])
            for j in sorted(np.argsort(-r[:, 2])[:28])
        )
    )
    print("High-contrast cuts")
    print(
        " ".join("%.3f" % (j / fps + offset) for j in np.where(r[:, 3] > 0.42)[0][:55])
    )
    print("Two-second blocks with least movement")
    n = int(2 * fps)
    d = r[: len(r) // n * n, 2].reshape(-1, n).mean(axis=1)
    print(
        " ".join("%d/%.2f" % (j * 2 + offset, d[j]) for j in sorted(np.argsort(d)[:9]))
    )
    return len(r)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("path")
    ap.add_argument("--fps", type=float, default=48)
    ap.add_argument("--offset", type=float, default=0)
    ap.add_argument("--sound-only", action="store_true")
    args = ap.parse_args()
    soundcheck(args.path, args.offset)
    if not args.sound_only:
        video(args.path, args.fps, args.offset)
