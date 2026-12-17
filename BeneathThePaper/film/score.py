"""Read the actual decoded soundtrack. The first downbeat in the print is at .17 s."""

import subprocess as sp
from functools import lru_cache
from pathlib import Path

import numpy as np
from imageio_ffmpeg import get_ffmpeg_exe

LEAD = 0.170
ROOT = Path(__file__).resolve().parent.parent
TRACK = ROOT / "Still Alive.mp3"
CACHE = ROOT / "work" / "score.npz"


def ffmpeg():
    return get_ffmpeg_exe()


def analysis():
    CACHE.parent.mkdir(exist_ok=True)
    if CACHE.exists() and CACHE.stat().st_mtime > max(
        TRACK.stat().st_mtime, Path(__file__).stat().st_mtime
    ):
        return
    sr = 22050
    hop = 220
    x = np.frombuffer(
        sp.check_output(
            [
                ffmpeg(),
                "-v",
                "error",
                "-i",
                str(TRACK),
                "-map",
                "0:a:0",
                "-f",
                "f32le",
                "-ar",
                str(sr),
                "-ac",
                "2",
                "-",
            ]
        ),
        "<f4",
    ).reshape(-1, 2)
    dur = len(x) / sr
    x = x.mean(axis=1)

    def stft(n):
        win = np.lib.stride_tricks.sliding_window_view(np.pad(x, (n // 2, n // 2)), n)[
            ::hop
        ]
        for i in range(0, len(win), 320):
            yield (
                np.abs(np.fft.rfft(win[i : i + 320] * np.hanning(n), axis=1)).astype(
                    "f"
                )
                / n
            )

    spec = np.concatenate(list(stft(1024)), axis=0)
    f = np.fft.rfftfreq(1024, 1 / sr)

    def energy(lo, hi):
        powers = np.linalg.norm(spec[:, (f >= lo) & (f < hi)], axis=1)
        return np.convolve(
            np.clip((powers / np.quantile(powers, 0.98)), 0, 1),
            [0.07, 0.19, 0.32, 0.22, 0.12, 0.08],
            "same",
        )

    sub = energy(34, 165)
    air = energy(7000, 10900)
    mid = energy(240, 1500)
    # Chromatic comb for the unusually steady soprano. This is used for motion
    # inflection, not as a transcription. Measure local spectral contrast.
    fund = 440.0 * 2 ** ((np.arange(56, 77) - 69) / 12)
    bins = fund[:, None] * np.arange(1, 7)[None, :] * 4096 / sr
    freq = np.rint(bins).astype(int)

    def comb(a):
        amp = np.maximum.reduce([a[:, freq + i] for i in [-1, 0, 1]])
        contrast = np.maximum(amp - 0.58 * (a[:, freq + 4] + a[:, freq - 4]), 0)
        return ((contrast**0.54) * [1, 0.8, 1, 0.75, 0.6, 0.62]).sum(axis=2)

    H = np.concatenate([comb(a) for a in stft(4096)])
    H = np.stack([np.convolve(s, np.hanning(13) / 6, "same") for s in H.T], axis=1)
    mel = H.argmax(axis=1)
    pitch = np.convolve((mel - 8) / 10, np.hanning(21) / 10, "same")
    voice = np.clip((H.max(axis=1) - np.median(H, axis=1)) / 0.24, 0, 1)
    y = np.stack([sub, mid, air, voice, pitch], axis=1)
    np.savez(CACHE, data=y, duration=dur, sps=sr / hop)


@lru_cache(None)
def load():
    with np.load(CACHE) as a:
        return a["data"], float(a["duration"]), float(a["sps"])


def at(t):
    a, _, sps = load()
    v = max(0, min(len(a) - 1.001, (t + LEAD) * sps))
    i = int(v)
    return (a[i] + (v - i) * (a[i + 1] - a[i])).tolist()


if __name__ == "__main__":
    analysis()
    a, d, sps = load()
    print(d)
    for i in range(0, 174, 2):
        notes = [at(i + j / 8 + 0.07) for j in range(16)]
        print(
            "%3d" % i,
            " ".join(
                "%2d" % round(e * 10 + 64) if v > 0.30 else " ."
                for m, l, h, v, e in notes
            ),
        )
