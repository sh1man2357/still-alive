"""Paper space. One design unit = 1/1080 of a full-height print."""

from contextlib import contextmanager
from functools import lru_cache
from math import ceil, cos, exp, pi, sin

import skia as sk

PAPER = 0xFFF3E7C9
MILK = 0xFFFFF5DA
BONE = 0xFFD9CAAC
INK = 0xFF101E29
BLACK = 0xFF09121C
STEEL = 0xFF45656A
MIST = 0xFF9FC0B9
GLASS = 0xFFC4D3BF
BLUE = 0xFF18647B
TEAL = 0xFF189BA5
CYAN = 0xFF62D9CF
NIGHT = 0xFF112F40
RED = 0xFFED3C1A
CHERRY = 0xFFB32921
RUST = 0xFF762121
ORANGE = 0xFFFF7025
GOLD = 0xFFFFB53B
SUN = 0xFFFFDF78
ZERO = 0x00000000
TAU = 2 * pi
d = pi / 180
Path = sk.Path
Rect = sk.Rect.MakeXYWH


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def u(a, b, t):
    return clamp((t - a) / (b - a))


def ease(f):
    return f * f * (3 - 2 * f)


def S(a, b, t):
    return ease(u(a, b, t))


def out(a, b, t):
    return 1 - (1 - u(a, b, t)) ** 3


def hit(t, dec=8):
    return exp(-t * dec) if 0 <= t < 2 else 0.0


def pulse(t, p=0.5, dec=10):
    phase = t % p
    return max(exp(-phase * dec), S(p - min(p * 0.14, 0.038), p, phase))


def bump(a, b, t):
    return sin(pi * u(a, b, t)) ** 2


def wind(t):
    return sin(t * 1.61) + 0.54 * sin(t * 2.87 + 0.4) + 0.21 * sin(t * 5.09 - 1.1)


def slide(a, b, t):
    return a + (b - a) * t


def mix(a, b, t):
    s = 1 - t
    return sum(
        int(((a >> j) & 255) * s + ((b >> j) & 255) * t + 0.5) << j
        for j in (0, 8, 16, 24)
    )


def alpha(c, a):
    return (c & 0xFFFFFF) | (round(255 * clamp(a)) << 24)


def polar(r, a):
    return r * cos(a * d), r * sin(a * d)


def key(t, *v, fn=S):
    if t <= v[0][0]:
        return v[0][1]
    for (a, x), (b, y) in zip(v, v[1:]):
        if t < b:
            return slide(x, y, fn(a, b, t))
    return v[-1][1]


def travel(t, *points):
    """Time-weighted piecewise cubic Hermite, with continuous velocity."""
    if t <= points[0][0]:
        return points[0][1:]
    if t >= points[-1][0]:
        return points[-1][1:]
    for i, (a, b) in enumerate(zip(points, points[1:])):
        if t <= b[0]:
            p = points[max(i - 1, 0)]
            q = points[min(i + 2, len(points) - 1)]
            l = b[0] - a[0]
            f = (t - a[0]) / l
            m = f * (1 - f) ** 2 * l / (b[0] - p[0])
            n = f**2 * (f - 1) * l / (q[0] - a[0])
            return tuple(
                slide(x, y, ease(f)) + (y - w) * m + (z - x) * n
                for w, x, y, z in zip(p[1:], a[1:], b[1:], q[1:])
            )
    raise ValueError(t)


def paint(color, w=0, roundcap=False):
    p = sk.Paint(AntiAlias=True)
    if isinstance(color, int):
        p.setColor(color)
    else:
        p.setShader(color)
    if w:
        p.setStyle(sk.Paint.kStroke_Style)
        p.setStrokeWidth(max(0, w))
        if roundcap:
            p.setStrokeCap(sk.Paint.kRound_Cap)
            p.setStrokeJoin(sk.Paint.kRound_Join)
    return p


def linear(x, y, x2, y2, *colors):
    return sk.GradientShader.MakeLinear([(x, y), (x2, y2)], list(colors))


def radial(x, y, r, *colors):
    return sk.GradientShader.MakeRadial((x, y), r, list(colors))


def ovalrect(x, y, w, h):
    return Rect(x - w, y - h, 2 * w, 2 * h)


def dot(c, x, y, r, col, w=0):
    if r > 0:
        c.drawCircle(x, y, r, paint(col, w))


def ball(c, r, col, w=0):
    dot(c, 0, 0, r, col, w)


def ellipse(c, x, y, rx, ry, col, w=0):
    if min(rx, ry) > 0:
        c.drawOval(ovalrect(x, y, rx, ry), paint(col, w))


def rect(c, x, y, w, h, col, sw=0):
    c.drawRect(Rect(x, y, w, h), paint(col, sw))


def line(c, x, y, xx, yy, col, w=1, rd=False):
    c.drawLine(x, y, xx, yy, paint(col, w, rd))


def lines(c, pts, col, w=1, rd=False):
    if len(pts):
        c.drawPoints(sk.Canvas.kLines_PointMode, pts, paint(col, w, rd))


def dots(c, pts, col, w=1):
    if len(pts):
        c.drawPoints(sk.Canvas.kPoints_PointMode, pts, paint(col, w, True))


def arc(c, r, a, b, col, w=1, rd=False):
    if r > 0 and abs(b - a) > 0.0001:
        c.drawArc(ovalrect(0, 0, r, r), a, b - a, False, paint(col, w, rd))


def path(c, p, col, w=0, rd=False):
    c.drawPath(p, paint(col, w, rd))


def polygon(pts, close=True):
    p = Path()
    p.addPoly(pts, close)
    return p


def poly(c, pts, col, w=0, close=True, rd=False):
    if len(pts) > 1:
        path(c, polygon(pts, close), col, w, rd)


def curve(start, *seg):
    p = Path().moveTo(*start)
    for s in seg:
        if len(s) == 2:
            p.lineTo(*s)
        elif len(s) == 4:
            p.quadTo(*s)
        elif len(s) == 6:
            p.cubicTo(*s)
        else:
            p.close()
    return p


def segment(p, a, b):
    m = sk.PathMeasure(p, False)
    q = Path()
    L = m.getLength()
    m.getSegment(a * L, b * L, q, True)
    return q


def trace(c, p, col, w, f=1, start=0):
    if f > start:
        path(c, p if f >= 1 and start <= 0 else segment(p, start, f), col, w, True)


def cross(c, x, y, r, col, w=1):
    line(c, x - r, y, x + r, y, col, w)
    line(c, x, y - r, x, y + r, col, w)


def clip(c, x, y, r):
    c.clipPath(Path().addCircle(x, y, r), True)


def hole(c, x, y, r):
    c.clipPath(Path().addCircle(x, y, r), sk.ClipOp.kDifference, True)


@contextmanager
def tr(c, x=0, y=0, rot=0, s=1, sy=None):
    c.save()
    if x or y:
        c.translate(x, y)
    if rot:
        c.rotate(rot)
    if sy != None:
        c.scale(s, sy)
    elif s != 1:
        c.scale(s, s)
    try:
        yield c
    finally:
        c.restore()


def field(c, col):
    c.drawPaint(paint(col))


def ticks(c, r, n, dep, col, w=1, k=5, ext=2.3, a=0, b=360):
    short = []
    long = []
    for j in range(n):
        v = (j * (b - a) / n + a) * d
        x, y = cos(v), sin(v)
        l = j % k == 0
        rr = r - dep * (ext if l else 1)
        (long if l else short).extend(((x * r, y * r), (x * rr, y * rr)))
    lines(c, short, col, w)
    lines(c, long, col, w * 1.8)


def hatch(c, x, y, w, h, space, col, lw=1, slope=-0.6):
    a = x - abs(slope * h)
    pts = []
    while a < x + w + abs(slope * h):
        pts.extend([(a, y), (a + h * slope, y + h)])
        a += space
    with tr(c):
        c.clipRect(Rect(x, y, w, h))
        lines(c, pts, col, lw)


def gear(c, r, n, w, h, col, a=0):
    pts = []
    for i in range(n):
        q = (i * 360 / n + a) * d
        pts.extend(((r * cos(q), r * sin(q)), ((r + h) * cos(q), (r + h) * sin(q))))
    lines(c, pts, col, w)


def plate(w, h, sc, fn):
    """Rasterise intricate original engravings once per process."""
    surf = sk.Surface(ceil(w * sc), ceil(h * sc))
    c = surf.getCanvas()
    c.clear(0)
    c.scale(sc, sc)
    c.translate(0.5 * w, 0.5 * h)
    fn(c)
    return surf.makeImageSnapshot().withDefaultMipmaps(), w, h


bilinear = sk.SamplingOptions(sk.FilterMode.kLinear, sk.MipmapMode.kNearest)


def printplate(c, obj, a=1, ink=None):
    im, w, h = obj
    p = sk.Paint(Alphaf=clamp(a), AntiAlias=True)
    if ink != None:
        p.setColorFilter(sk.ColorFilters.Blend(ink, sk.BlendMode.kSrcIn))
    c.drawImageRect(im, ovalrect(0, 0, 0.5 * w, 0.5 * h), bilinear, p)


# Letter punch. Flat terminals, low crossbar, round bowl, open 4.
glyphs = {
    "A": "0 10L3.5 0 7 10M1.25 6.7L5.75 6.7",
    "B": "0 10L0 0 3.8 0C7.6 0 7.5 4.8 4 4.8L0 4.8M4 4.8C8 4.8 8 10 4 10L0 10",
    "C": "7 2.4C6 -1.6 0 -1 0 4.1L0 5.9C0 11 6 11.6 7 7.6",
    "D": "0 10L0 0 2.8 0C8.4 0 8.4 10 2.8 10Z",
    "E": "7 0L0 0 0 10 7 10M0 4.8L5.6 4.8",
    "F": "7 0L0 0 0 10M0 4.8L5.6 4.8",
    "G": "7 2.3C6 -.9 0 -1.7 0 4.2L0 5.8C0 11.4 7 11.2 7 7.1L7 5.4 3.8 5.4",
    "H": "0 0L0 10M7 0L7 10M0 5L7 5",
    "I": "3.5 0L3.5 10",
    "J": "6 0L6 7C6 11 0 11 0 7",
    "K": "0 0L0 10M7 0L0 6.5M3 4L7 10",
    "L": "0 0L0 10 7 10",
    "M": "0 10L0 0 3.5 7.4 7 0 7 10",
    "N": "0 10L0 0 7 10 7 0",
    "O": "3.5 0C-1.4 0 -1.4 10 3.5 10C8.4 10 8.4 0 3.5 0Z",
    "P": "0 10L0 0 3.9 0C8 0 8 5.6 3.9 5.6L0 5.6",
    "R": "0 10L0 0 3.9 0C8 0 8 5.6 3.9 5.6L0 5.6M3.7 5.6L7 10",
    "S": "6.7 2.6C6.5 -1.2 .3 -1 .3 2.5C.3 5.9 6.9 4.1 6.9 7.4C6.9 11 .3 11 .1 7.3",
    "T": "0 0L7 0M3.5 0L3.5 10",
    "U": "0 0L0 6.6C0 11.3 7 11.3 7 6.6L7 0",
    "V": "0 0L3.5 10 7 0",
    "W": "-.4 0L1.5 10 3.5 2 5.5 10 7.4 0",
    "X": "0 0L7 10M7 0L0 10",
    "Y": "0 0L3.5 5.3 7 0M3.5 5.3L3.5 10",
    "Z": "0 0L7 0 0 10 7 10",
    "1": "1 2L4 0 4 10M1.5 10L6.5 10",
    "2": ".3 2.8C.3 -1 6.7 -1 6.7 2.5C6.7 4.5 3 6 0 10L7 10",
    "3": "0 0L6.4 0 2.6 4.3C8.9 3 7.6 12 .9 9.5L.1 8.1",
    "4": "7.5 7L0 7 4.8 0M5.5 3L5.5 10",
    "5": "7 0L1 0 .7 4.8C8 -1 9.4 12.3 1.3 9.6L0 8",
    "6": "5.8 0C1 0 -3.2 10 3.6 10C8 10 8.2 3.6 3.6 3.6C2 3.6 .8 4.4 .5 5.5",
    "7": "0 0L7 0 2 10",
    "8": "3.5 4.8C-.5 4.8 -.5 0 3.5 0C7.5 0 7.5 4.8 3.5 4.8C-1 4.8 -1 10 3.5 10C8 10 8 4.8 3.5 4.8Z",
    "9": "1 10C6 10 10.2 0 3.4 0C-1 0 -1 6.4 3.4 6.4C5 6.4 6.2 5.6 6.5 4.5",
    ".": "3 9L3 10",
    "/": "0 11L7 -1",
    "-": "0 5L7 5",
    "+": "0 5L7 5M3.5 1.5L3.5 8.5",
    ":": "3 2L3 3M3 8L3 9",
    "'": "4 0L3 2.4",
    "%": "0 10L7 0M1 1L1 3M6 7L6 9",
    "=": "0 3.6L7 3.6M0 6.4L7 6.4",
}
glyphs["0"] = glyphs["O"]
glyphs["Q"] = glyphs["O"] + "M4.5 7L8 10.5"


@lru_cache(1600)
def lettering(txt, track):
    import re

    x = 0
    p = Path()
    for ch in txt:
        if ch in glyphs:
            for kind, args in re.findall("([MLCZ])([^MLCZ]*)", "M" + glyphs[ch]):
                a = list(map(float, args.split()))
                for j in range(0, len(a), 2):
                    a[j] += x
                if kind == "M":
                    p.moveTo(*a)
                elif kind == "C":
                    p.cubicTo(*a)
                elif kind == "Z":
                    p.close()
                else:
                    for j in range(0, len(a), 2):
                        p.lineTo(a[j], a[j + 1])
        x += 7 + track
    return p, x - track


def label(c, txt, x, y, h=16, col=INK, align=0.5, track=3.5, wt=1.25, ratio=0.87):
    if h < 0.01:
        return
    p, l = lettering(str(txt).upper(), track)
    with tr(c, x, y, 0, ratio * h * 0.1, h * 0.1):
        c.translate(-l * align, -5)
        pen = paint(col, wt)
        pen.setStrokeCap(sk.Paint.kSquare_Cap)
        pen.setStrokeMiter(3.9)
        c.drawPath(p, pen)
