"""Regression check on the actual letterpress calls, at selected full-read frames.
No OCR or external transcript. Run after any edit to words or cue timings.
A passing check verifies the copy, not contrast, timing or physical occlusion.
"""

from contextlib import ExitStack
from difflib import ndiff
from functools import wraps
from unittest.mock import patch

from film import away, echo, inscription, pressure, punch, reversal
from film.press import draw
from film.score import analysis
from subtitles import rows

# Absolute programme seconds. Each phrase is sampled at full registration.
TIMES = [
    2.04,
    6.71,
    13.46,
    18.86,
    23.04,
    27.82,
    30.14,
    32.18,
    34.23,
    36.22,
    38.20,
    40.18,
    42.27,
    43.87,
    45.13,
    54.05,
    58.66,
    63.66,
    65.46,
    69.50,
    73.24,
    74.79,
    79.54,
    81.83,
    83.78,
    86.02,
    88.02,
    90.20,
    92.11,
    94.26,
    95.76,
    97.05,
    105.99,
    110.90,
    117.93,
    121.93,
    126.21,
    127.58,
    131.91,
    134.02,
    136.10,
    138.21,
    139.98,
    142.14,
    144.05,
    146.02,
    147.78,
    149.41,
    151.71,
    153.12,
    155.78,
    156.97,
    159.84,
    160.81,
    163.84,
    165.03,
    167.79,
    168.78,
    170.96,
    172.91,
]


def audit():
    analysis()
    buf = bytearray(384 * 216 * 4)
    lines = []
    raw = []

    def witness(f):
        @wraps(f)
        def call(c, txt, *args, **kwargs):
            raw.append(txt)
            return f(c, txt, *args, **kwargs)

        return call

    with ExitStack() as stack:
        modules = [punch, inscription, pressure, away, echo, reversal]
        for m in modules:
            for name in ("say", "arcwords"):
                if hasattr(m, name):
                    stack.enter_context(
                        patch.object(m, name, witness(getattr(m, name)))
                    )
        for t in TIMES:
            raw.clear()
            if 142.5 < t < 148:
                # These two printing blocks are now mapped to a revolving 3D drum.
                from space.atlas import maketex

                for plate in ("For", "On"):
                    maketex(plate)
            draw(buf, 384, 216, t)
            if 6.35 < t < 7.62:
                from space.matrices import plate_text

                raw.append(plate_text()["first"])
            if 159.02 < t < 159.97:
                from space.matrices import plate_text

                raw.insert(raw.index("and I'm"), plate_text()["last"])
            # Remove second impressions (e.g. bevel, same word inside and outside an iris).
            unique = list(dict.fromkeys(raw))
            # The drum is drawn *behind* a moving slot. Only the lower half is sung.
            if 142.5 < t < 148:
                unique = [
                    w
                    for w in unique
                    if w not in (("For", "On") if t < 146.5 else ("For",))
                ]
            # The probability meter covers the original transfer receipt after the laugh.
            if 126.97 < t < 128:
                unique = [
                    w for w in unique if w not in ("THAT WAS A JOKE.", "Ha", "ha.")
                ]
            phrase = " ".join(unique).replace("Ha ha.", "Haha.")
            assert phrase, (t, raw)
            lines.append(phrase)
            print(f"{t:06.2f}    {phrase}")
    ref = " ".join(e for a, b, e, z in rows())
    observed = " ".join(lines)
    if observed != ref:
        raise SystemExit(
            "\n".join(v for v in ndiff(ref.split(), observed.split()) if v[0] != " ")
        )
    print(
        len(ref.split()),
        "words in order including case and punctuation,",
        len(lines),
        "registration checks",
    )


if __name__ == "__main__":
    audit()
