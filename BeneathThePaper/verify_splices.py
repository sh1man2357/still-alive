"""Compare uncompressed frames with the four reels and locate the song at each edit."""

import subprocess as sp
from pathlib import Path

import numpy as np

import inspect_print as qc
from film.score import TRACK, ffmpeg

m = Path("output/Still Alive - Beneath the Paper.mp4")
v = Path("output/Still Alive - Beneath the Paper 1080p.mp4")
a = qc.audio(TRACK)
b = qc.audio(m)


def frame(path, t, n):
    cmd = [
        ffmpeg(),
        "-nostdin",
        "-v",
        "error",
        "-ss",
        str(max(0, t - 0.003)),
        "-threads",
        "6",
        "-i",
        str(path),
        "-map",
        "0:v",
        "-frames:v",
        str(n),
        "-an",
        "-pix_fmt",
        "yuv420p",
        "-f",
        "framemd5",
        "-",
    ]
    r = sp.check_output(cmd).decode("ascii")
    return [
        row.split(",")[-1].strip()
        for row in r.splitlines()
        if row and not row.startswith("#")
    ]


pos = [0, 52, 97, 128]
report = [
    "Frame and sample check of all three splices",
    f"Source samples {len(a)} vs AAC {len(b)}, downmixed to 22050 Hz",
]
assert len(a) == len(b)
for k, t in enumerate(pos[1:], 1):
    j = round(t * 22050)
    x = a[j - 11025 : j + 11025]
    y = b[j - 11025 - 2500 : j + 11025 + 2500]
    lag = np.argmax(np.correlate(y, x, "valid")) - 2500
    corr = np.corrcoef(x, b[j - 11025 : j + 11025])[0, 1]
    main = frame(m, t - 0.125, 12)
    ref = frame("work/reel%d.mp4" % k, t - pos[k - 1] - 0.125, 6) + frame(
        "work/reel%d.mp4" % (k + 1), 0, 6
    )
    report.append(
        f"t={t}s  audio lag {lag:d} @ 22.05k, r={corr:.7f}    adjacent native YUV frames identical {len(main) == 12 and main == ref}"
    )
    print(report[-1], flush=True)
    assert len(main) == 12 and main == ref and lag == 0 and corr > 0.995
if v.exists():
    assert qc.packet_hash(m) == qc.packet_hash(v)
report.append("Main AAC " + qc.packet_hash(m))
Path("work/seams.txt").write_text("\n".join(report) + "\n")
