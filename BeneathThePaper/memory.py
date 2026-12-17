"""Draw the previous acts again for the 16 projectors inside the last moth.
They play at 24 fps while the physical drawer array moves at 48 fps.
No flattened film or neighbouring project is required.
"""

import subprocess
import sys

import numpy as np

from film.score import ROOT, analysis

BASE = ROOT / "work"
FILM = BASE / "projectors.rgba"
COUNT = 88
WIDTH, HEIGHT = 320, 180
REELS = (
    3.95,
    13.42,
    25.13,
    31.36,
    40.88,
    46.29,
    54.54,
    61.32,
    67.45,
    73.57,
    78.73,
    82.97,
    89.86,
    97.44,
    103.84,
    114.73,
)


def load_bank():
    if not FILM.is_file() or FILM.stat().st_size != COUNT * WIDTH * HEIGHT * 4 * 16:
        subprocess.run(
            [sys.executable, "-B", str(ROOT / "memory.py")], cwd=ROOT, check=True
        )
    return np.memmap(
        FILM, dtype="u1", mode="r", shape=(COUNT, 4 * HEIGHT, 4 * WIDTH, 4)
    )


def expose():
    from film.press import Press, draw

    analysis()
    scratch = BASE / "projection-in-progress.bin"
    data = np.memmap(
        scratch, dtype="u1", mode="w+", shape=(COUNT, HEIGHT * 4, WIDTH * 4, 4)
    )
    buf = bytearray(WIDTH * HEIGHT * 4)
    for j in range(4):
        # Batch by row so the peak geometry cache stays small.
        take = REELS[j * 4 : j * 4 + 4]
        times = [start + i / 24 for start in take for i in range(COUNT)]
        press = Press(WIDTH, HEIGHT)
        press.prepare(times)
        for index, t in enumerate(times):
            k, i = divmod(index, COUNT)
            draw(buf, WIDTH, HEIGHT, t)
            raw = press.process(buf, t)
            data[i, j * HEIGHT : (j + 1) * HEIGHT, k * WIDTH : (k + 1) * WIDTH] = (
                np.frombuffer(raw, np.uint8).reshape(HEIGHT, WIDTH, 4)
            )
        press.close()
        data.flush()
        print(f"{(j + 1) * 4} of 16 projectors complete", flush=True)
    del data
    scratch.replace(FILM)


if __name__ == "__main__":
    expose()
