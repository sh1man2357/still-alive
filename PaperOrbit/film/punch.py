"""Two cuts of a single alphabet. Drawn in units of 1/100 cap height.
The second cut uses a flattening nib, spurred terminals and forward slant.
Each metal sort is made only once. There are no font files or OS type calls.
"""

import re
from functools import lru_cache

import skia as sk

from .etch import (
    INK,
    Path,
    glyphs,
    out,
    paint,
    path,
    tr,
)

# Outline centre, starting at the left bearing. Rounded overshoots are intentional.
MINUS = {
    "a": (54, "3 45C10 26 53 20 53 53L53 100M53 55C34 63 0 53 0 82C0 111 48 104 53 78"),
    "b": (56, "0 -3L0 100M0 62C0 20 56 18 56 65C56 113 0 112 0 68"),
    "c": (52, "51 49C45 22 0 22 0 65C0 108 45 111 52 82"),
    "d": (56, "56 -3L56 100M56 63C56 20 0 18 0 65C0 113 56 111 56 68"),
    "e": (55, "0 62L55 62C55 18 0 19 0 64C0 109 43 109 54 84"),
    "f": (37, "14 100L14 20Q14 -5 38 0M0 32L35 32"),
    "g": (
        56,
        "56 31L56 94C56 137 16 139 4 117M56 61C56 21 0 17 0 63C0 107 56 107 56 65",
    ),
    "h": (52, "0 -3L0 100M0 60C0 26 52 14 52 55L52 100"),
    "i": (0, "0 31L0 100"),
    "j": (2, "1 31L1 108Q1 133 -20 128"),
    "k": (53, "0 -3L0 100M52 31L0 78M21 59L55 100"),
    "l": (0, "0 -3L0 100"),
    "m": (91, "0 31L0 100M0 58C0 29 45 13 45 55L45 100M45 58C45 28 91 13 91 55L91 100"),
    "n": (52, "0 31L0 100M0 60C0 26 52 14 52 55L52 100"),
    "o": (57, "28.5 30C-10 30 -10 101 28.5 101C67 101 67 30 28.5 30Z"),
    "p": (56, "0 31L0 129M0 62C0 20 56 18 56 65C56 113 0 112 0 68"),
    "q": (56, "56 31L56 129M56 63C56 20 0 18 0 65C0 113 56 111 56 68"),
    "r": (34, "0 31L0 100M0 66Q2 30 33 31"),
    "s": (49, "47 47C43 23 1 26 1 48C1 70 49 59 49 82C49 106 4 107 0 83"),
    "t": (35, "13 9L13 82Q13 104 36 99M0 32L34 32"),
    "u": (52, "52 31L52 100M52 70C52 104 0 116 0 75L0 31"),
    "v": (55, "0 31L27.5 94 55 31"),
    "w": (88, "0 31L19 94 44 32 69 94 88 31"),
    "x": (51, "0 31L52 100M51 31L0 100"),
    "y": (55, "0 31L28 98M56 31L24 110Q15 134 -1 128"),
    "z": (49, "1 31L49 31 0 100 50 100"),
    "I": (32, "0 0L32 0M16 0L16 100M0 100L32 100"),
    "'": (5, "4 1L0 23"),
    ".": (1, ""),
    ",": (3, ""),
    ":": (1, ""),
    "!": (5, "2 0L2 66"),
    " ": (23, ""),
}
SPURS = dict(
    a=[(53, 100)],
    b=[(0, -3)],
    d=[(56, -3), (56, 100)],
    f=[(14, 100)],
    g=[(56, 31)],
    h=[(0, -3), (0, 100), (52, 100)],
    i=[(0, 31), (0, 100)],
    j=[(1, 31)],
    k=[(0, -3), (0, 100), (52, 31), (55, 100)],
    l=[(0, -3), (0, 100)],
    m=[(0, 31), (0, 100), (45, 100), (91, 100)],
    n=[(0, 31), (0, 100), (52, 100)],
    p=[(0, 31), (0, 129)],
    r=[(0, 31), (0, 100)],
    u=[(0, 31), (52, 31), (52, 100)],
    v=[(0, 31), (55, 31)],
    w=[(0, 31), (88, 31)],
    x=[(0, 31), (0, 100), (52, 100), (51, 31)],
    y=[(0, 31), (56, 31)],
    A=[(0, 100), (70, 100)],
    B=[(0, 0), (0, 100)],
    D=[(0, 0), (0, 100)],
    F=[(0, 0), (0, 100)],
    H=[(0, 0), (0, 100), (70, 0), (70, 100)],
    L=[(0, 0)],
    M=[(0, 100), (70, 100)],
    T=[(35, 100)],
    W=[(-4, 0), (74, 0)],
    Y=[(0, 0), (70, 0), (35, 100)],
)
PEARLS = dict(
    a=(4, 44),
    c=(50, 47),
    f=(37, 2),
    r=(33, 34),
    s=(46, 47),
    y=(0, 126),
    g=(4, 117),
    j=(-20, 126),
)
KERN = {
    "Ta": -12,
    "To": -13,
    "Th": -5,
    "Fa": -6,
    "Fo": -9,
    "Yo": -13,
    "AT": -10,
    "TA": -10,
    "Wa": -11,
    "We": -10,
    "ve": -4,
    "yo": -4,
    "ry": -4,
    "tt": -1,
    "rr": 2,
    "wi": -2,
    "ki": -2,
    "ck": -1,
    "ov": -4,
    "ri": 2,
    "pe": -1,
    "ro": -4,
    "of": -2,
    "fo": -3,
    "tr": -1,
    "ti": -1,
    "ha": -2,
    "ea": -3,
    "ay": -6,
    "ou": -1,
    "I'": -3,
    "'m": -5,
    "ee": -1,
    "St": -2,
    "al": -1,
    "ne": -1,
    "re": -4,
    "ng": -1,
    "ra": -3,
    "ev": -3,
    "te": -3,
    "it": -2,
    "tw": -3,
    "to": -4,
    "fi": 0,
    "ca": -3,
    "rt": -3,
    "vo": -4,
    "Av": -5,
    "ke": -4,
    "on": -1,
    "ru": -2,
    "ok": -2,
    "ec": -2,
    "nc": -1,
    "ce": -3,
    "ff": 1,
    "qu": -1,
    "fa": -4,
    "va": -4,
    "ir": 1,
    "oo": -2,
    "we": -4,
    "be": -2,
    "ow": -5,
    "et": -3,
    "ns": -1,
    "rs": -3,
    "ct": -3,
    "vi": -2,
    "lt": -1,
    "er": -2,
    "ld": -1,
    "Li": -2,
    "li": 0,
    "si": -2,
    "La": -1,
    "ly": -1,
    "ga": -1,
    "sf": -1,
    "bi": -1,
    "gr": -1,
    "ty": -1,
    "en": -1,
    "af": -3,
    "lo": -2,
    "e.": -2,
    "v.": -5,
    "t.": 0,
    "y.": -5,
    "r.": -7,
    "s.": -1,
    "t!": 2,
}


def transform(p, sx=1, sy=1, skew=0, dx=0, dy=0):
    q = Path()
    p.transform(sk.Matrix.MakeAll(sx, skew, dx, 0, sy, dy, 0, 0, 1), q)
    return q


@lru_cache(None)
def sort(k, cut):
    italic = cut == "i"
    w, shape = MINUS[k] if k in MINUS else (70, glyphs[k])
    q = Path()
    for kind, args in re.findall("([MLCQZ])([^MLCQZ]*)", "M" + shape if shape else ""):
        a = [float(v) * (1 if k in MINUS else 10) for v in args.split()]
        if kind == "L":
            for j in range(0, len(a), 2):
                q.lineTo(*a[j : j + 2])
        else:
            {"M": q.moveTo, "Q": q.quadTo, "C": q.cubicTo, "Z": q.close}[kind](*a)
    if italic and k in "vwy":
        q = Path()
        for start, end in ((0, 27.5), (44, 69)) if k == "w" else ((0, 27.5),):
            start, end = (0, 19) if k == "w" and not start else (start, end)
            q.moveTo(start + 3, 31).lineTo(end + 1, 96)

    if italic:
        for x, y in SPURS.get(k, []):
            q.moveTo(x - 15, y).lineTo(x + (15 if y > 35 else 5), y)
    raw = Path()
    pen = paint(INK, 18 if italic else 21 if cut == "b" else 13.6)
    pen.setStrokeCap(sk.Paint.kButt_Cap if italic else sk.Paint.kSquare_Cap)
    pen.setStrokeMiter(2.9)
    pen.getFillPath(transform(q, 1, 3.05 if italic else 1), raw)
    raw = transform(raw, 1, 1 / 3.05) if italic else raw
    # Use same winding for overlapping ball ends and stems
    for x, y in ([(0, 0)] if k in "ij" else [(0, 94)] if k in ".,:!" else []) + (
        [(0, 39)] if k == ":" else []
    ):
        raw.addCircle(x, y, 10.6 if cut == "b" else 9.4)
    if k == ",":
        raw.addPath(
            Path()
            .moveTo(9, 94)
            .quadTo(8, 113, -10, 122)
            .lineTo(-13, 118)
            .quadTo(-2, 109, -3, 96)
            .close()
        )
    if italic:
        if k in "vwy":
            for x1, x2 in [(20, 44), (70, 88)] if k == "w" else [(28, 56)]:
                end = Path().moveTo(x2, 31).lineTo(x1, 98)
                if k == "y":
                    end.quadTo(16, 134, 0, 128)
                hair = Path()
                paint(INK, 6).getFillPath(end, hair)
                raw.addPath(hair)
        if k in PEARLS:
            raw.addCircle(*PEARLS[k], 9)
        raw = transform(raw, 0.943, 1, -0.21, 12)
        w *= 0.943
    return raw, w


@lru_cache(1000)
def run(s, cut="r", track=0):
    p = Path()
    gap = {"i": 32, "r": 29, "b": 34}[cut] + track
    x = 0
    letters = []
    for j, k in enumerate(s):
        x += KERN.get(s[j - 1 : j + 1], 0)
        q, w = sort(k, cut)
        p.addPath(q, x, 0)
        letters.append((k, x, w))
        x += w + gap
    return p, x - gap, letters


def width(s, h, cut="r", track=0):
    return run(s, cut, track)[1] * h * 0.01


def say(
    c, s, x, y, h, ink=INK, cut="r", fit=9999, align=0.5, track=0, edge=None, shake=None
):
    if h <= 0.01 or ink >> 24 == 0:
        return
    p, w, letters = run(s, cut, track)
    sy = h * 0.01
    sx = min(sy, fit / max(w, 1))
    with tr(c, x, y, 0, sx, sy):
        c.translate(-w * align, -53)
        if edge and not shake:
            path(c, p, edge[0], edge[1] / sx, True)
        if shake:
            for j, (k, x0, w0) in enumerate(letters):
                ox, oy, a, sc = shake(j, len(s))
                with tr(c, x0 + w0 * 0.5 + ox, 53 + oy, a, sc):
                    c.translate(-w0 * 0.5, -53)
                    letter = sort(k, cut)[0]
                    if edge and sc > 0.01:
                        path(c, letter, edge[0], edge[1] / sx, True)
                    path(c, letter, ink)
        else:
            path(c, p, ink)
    return w * sx


def settype(
    c,
    t,
    a,
    s,
    x,
    y,
    h,
    ink=INK,
    cut="r",
    fit=9999,
    align=0.5,
    track=0,
    edge=None,
    tempo=0.23,
):
    """A short cascade of punches. Word stays fixed after contact with paper."""
    if t < a - 0.085:
        return

    def punch(j, n):
        k = 1 - out(
            a - 0.085 + 0.55 * tempo * j / n,
            a - 0.085 + tempo * (0.60 + 0.55 * j / n),
            t,
        )
        return 0, 45 * k, 0, 1 - k

    return say(
        c,
        s,
        x,
        y,
        h,
        ink,
        cut,
        fit,
        align,
        track,
        edge,
        punch if t < a + tempo * 1.15 else None,
    )
