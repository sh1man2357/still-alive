"""Counterpoint II. The observer constructs its own wings, using the measurements."""

from functools import lru_cache
from math import atan2, cos, floor, pi, sin
from random import Random

import skia as sk

from .creature import flap, moth
from .etch import (
    BLACK,
    BLUE,
    BONE,
    CYAN,
    GOLD,
    INK,
    MILK,
    NIGHT,
    PAPER,
    RED,
    STEEL,
    SUN,
    TAU,
    TEAL,
    S,
    alpha,
    ball,
    cross,
    curve,
    d,
    dot,
    ellipse,
    field,
    gear,
    label,
    line,
    mix,
    out,
    path,
    plate,
    polar,
    poly,
    polygon,
    printplate,
    radial,
    rect,
    slide,
    ticks,
    tr,
    trace,
    wind,
)
from .fault import embers
from .instrument import arm, bearing, dust, guides, instrument, lens, pin, shutter
from .pressure import points


def armature(c, p, col, metal=INK, w=9):
    path(c, p, metal, w + 6, True)
    path(c, p, col, w, True)
    path(c, p, metal, w * 0.32, True)


def rack(c, x, y, r, t, metal=INK, col=GOLD):
    with tr(c, x, y, t, r / 68):
        ball(c, 68, metal)
        gear(c, 59, 28, 9, 12, col)
        ball(c, 56, col, 4)
        ball(c, 48, col, 1.6)
        for j in range(6):
            with tr(c, rot=j * 60):
                line(c, 0, -51, 0, -13, col, 7)
                dot(c, 0, -35, 1.75, metal)
        bearing(c, 0, 0, 18, col, metal)


def wirewing(c):
    outer = curve(
        (12, -19),
        (90, -182, 273, -281, 470, -252),
        (409, -158, 405, -47, 295, 3),
        (184, 54, 113, 20, 19, 29),
        (223, -2, 283, 33, 282, 77),
        (280, 127, 150, 204, 122, 287),
        (94, 385),
        (86, 235),
        (84, 155, 9, 94, 12, -19),
        (),
    )
    path(c, outer, alpha(NIGHT, 0.86))
    armature(c, outer, GOLD, w=8)
    with tr(c):
        c.clipPath(outer, True)
        for i in range(19):
            f = i / 18
            p = curve((12, 2), (155, -234 * f, 341, -282 * f, 458 - 152 * (1 - f) ** 3, 24 - 294 * f))
            path(c, p, CYAN if i % 4 else MILK, 1.4 if i % 4 else 3.9)
            p = curve(
                (15, 9), (91, 27 + 53 * f, 130 + 156 * f, 143 + 70 * f, 68 + 286 * f, 433 - 371 * f)
            )
            path(c, p, CYAN if i % 4 else MILK, 1.35 if i % 4 else 3.6)
        for i in range(8):
            with tr(c, s=1 - i * 0.069):
                path(c, outer, TEAL, 1.3)
        path(c, outer, INK, 14)
        path(c, outer, GOLD, 7)
    for x, y, r in [(114, -55, 38), (171, -108, 33), (104, 56, 31), (215, 54, 22), (325, -152, 37)]:
        rack(c, x, y, r, x, GOLD if r < 30 else INK, TEAL if r < 30 else GOLD)
    q = curve((25, 5), (194, -5, 346, -118, 468, -252))
    armature(c, q, MILK, w=10)
    for j in range(7):
        dot(c, 340 + j * 13, -193 + j * -6.6, 7.5 - j * 0.58, GOLD)
    armature(c, curve((37, 26), (111, 17, 156, 98, 95, 363)), GOLD)
    for x, y in [(14, -5), (462, -249), (96, 362), (120, 209), (246, 108), (306, -114), (291, 1)]:
        bearing(c, x, y, 10, GOLD, BLACK)
    for x, y, r in [(235, -89, 66), (148, 99, 52)]:
        dot(c, x, y, r + 4, INK)
        dot(c, x, y, r + 2, MILK, 2)


@lru_cache(None)
def wired():
    def gen(c):
        c.translate(-236, -55)
        wirewing(c)

    return plate(520, 707, 1.96, gen)


def simulacrum(c, t, x, y, z, a, b=0, bank=0, halo=0, loose=0):
    if z <= 0.005:
        return
    with tr(c, x, y, a, z):
        for sd in (-1, 1):
            with tr(
                c,
                sd * loose * 252,
                -111 * loose,
                sd * loose * 29,
                sd * max(0.023, cos(d * (b + bank * sd))),
                1,
            ):
                c.skew(0, -sin(b * d) * 0.21)
                with tr(c, 236, 55):
                    printplate(c, wired())
                for i, (ex, ey, r) in enumerate([(235, -89, 65), (148, 99, 51)]):
                    rack(c, ex, ey, r, t * (79 if i == 0 else -93), INK, CYAN if i else GOLD)
                    dot(c, ex, ey, r * 0.15, RED)
        with tr(c, 0, 341 * loose):
            pin(c, 0, 192, 0, 308, 10, RED, INK, 0, 1.2)
            for j in (-1, 1):
                with tr(c, 0, -68, j * 28, 1, 1):
                    line(c, 0, 0, 0, -127, MILK, 4)
                    dot(c, 0, -127, 9, RED)
            for j in range(8):
                rect(c, -16 + j, 39 + j * 12, 32 - j * 2, 7, GOLD)
            lens(c, t, 0.197 + halo * 0.02, 0.32 + 0.18 * sin(7 * t), 0.42, 0, RED, BLACK, PAPER)


def curve_y(x, t):
    return 186 * sin(x / 248 - 4.2 * t) + 87 * sin(x / 133 + 2 * t) + 32 * sin(2.7 * t + x / 52)


@lru_cache(None)
def blueprint():
    wing = curve(
        (0, -29),
        (159, -264, 462, -300, 602, -255),
        (551, -92, 522, 16, 296, 41),
        (465, 84, 159, 219, 145, 398),
        (132, 306, 128, 194, 92, 188),
        (36, 162, 19, 124, 0, 8),
    )
    m = sk.PathMeasure(wing, False)
    p = [m.getPosTan(j / 75 * m.getLength())[0] for j in range(76)]
    return [(-v.x(), v.y()) for v in reversed(p[1:])] + [(v.x(), v.y()) for v in p]


def data(c, t, low, mid, air, voc, pitch):
    s = t - 83
    field(c, radial(0, 0, 1020, mix(BLACK, NIGHT, S(83, 84, t)), BLACK))
    dust(c, t, TEAL, 182)
    with tr(c, 0, 66, rot=7 * wind(0.42 * t)):
        guides(c, t, TEAL, 145, 0.2)
        for i in range(-6, 7):
            y = i * 145
            line(c, -1370, y, 1370, y, alpha(CYAN, 0.26), 0.8)
            for k in range(-8, 9):
                cross(c, k * 145, y, 7, TEAL, 1.7)
        shape = blueprint()
        progress = S(84.57, 85.94, t)
        for i in range(16):
            pts = []
            f = i / 15
            for j in range(151):
                x = (j - 75) * 16
                y = curve_y(x, t + (f - 0.5) * S(84.38, 86.88, t) * 0.62)
                y += sin(f * 14 + s * 3 + x / 187) * (f - 0.5) * 119 * S(84.28, 86.2, t)
                a, b = shape[j]
                x = slide(x, a * (1 - 0.43 * f), progress)
                y = slide(y, b * (1 - 0.83 * f) + 27 * sin(f * 8 + s * 4 + j * 0.2), progress)
                pts.append((x, y))
            if i in [0, 15] or t >= 84.35:
                trace(
                    c,
                    polygon(pts, False),
                    [PAPER, CYAN, TEAL, TEAL, GOLD][i % 5],
                    2.8 if i == 0 else 1.42,
                    S(83.32 + i * 0.068, 85.48 + i * 0.078, t),
                )
            if i == 0:
                rng = Random(248)
                for j, (x, y) in enumerate(pts[::3]):
                    h = S(82.66 + 0.034 * j, 83.41 + 0.045 * j, t)
                    cy = slide(rng.uniform(-720, 690), y, h)
                    col = mix(RED, SUN, h)
                    dot(c, x, cy, 7.4 + low * 2, col)
                    if j % 4 == 0:
                        line(c, x, cy, x, cy + 83 * h, col, 1.3)
                        dot(c, x, cy, 17 + 10 * air, col, 1.4)
                        label(c, "%02d" % j, x, cy + 102, 14, col)
        if t < 84.8:
            embers(c, t, 1 - S(83, 84.8, t), 2)
        if t > 85.37:
            for sd in [-1, 1]:
                for xx, yy in [(325, -109), (189, 102)]:
                    scale = out(85.51, 86.08, t)
                    with tr(c, sd * xx, yy, s * 78, 0.69 * scale):
                        if scale > 0.02:
                            rack(c, 0, 0, 82, s * 80, INK, GOLD)
            with tr(c, s=0.39 * out(85.72, 86.27, t)):
                if t > 85.72:
                    lens(c, t, 0.74, 0.5, 0, 0, RED)
    if t > 86.2:
        with tr(c, 0, 1392 * (1 - S(86.22, 87.09, t)), 9, -1, 1):
            rect(c, -1630, -850, 3260, 1830, BLUE)
            for i in range(66):
                dot(c, i * 42 - 1320, -812, 11, INK)
    points(c, t)


def strip(c, t, low, mid, air, voc, pitch):
    s = t - 87
    field(c, NIGHT)
    with tr(c, 0, 0, 9 - 15 * S(87, 91, t), 1.33 - 0.54 * S(87, 90, t)):
        k = floor(s * 2)
        p = s * 2 - k
        offset = (k + S(0.55, 0.986, p)) * 570
        for j in range(-1, 2):
            with tr(c, 0, j * 669):
                rect(c, -1890, -328, 3780, 656, BLUE if j == 0 else INK)
                for sd in [-1, 1]:
                    line(c, -1700, sd * 272, 1700, sd * 272, CYAN, 1.7)
                    for i in range(-32, 33):
                        x = i * 57 - offset % 57
                        dot(c, x, sd * 300, 13, BLACK)
                for i in range(-4, 5):
                    x = i * 570 - offset + k * 570
                    with tr(c, x, 0):
                        line(c, -281, -265, -281, 263, CYAN, 1)
                        rect(c, -265, -251, 528, 502, alpha(MILK, 0.58), 1)
                        n = 19 + k + i + 13 * j
                        label(c, "%03d" % n, -221, -209, 18, PAPER)
                        for m in range(8):
                            rect(c, 111 + 15 * m, -218, 8, 18, RED if (n >> m) % 2 else CYAN)
                        cross(c, 0, 0, 202, alpha(CYAN, 0.43))
                        if k + i < 4:
                            moth(
                                c,
                                t,
                                0,
                                -12,
                                0.48,
                                0,
                                8 + 3 * sin(6 * t),
                                0,
                                0,
                                style=2,
                                tint=alpha(CYAN, 0.79),
                            )
                            for ex, ey in [(108, -62), (-108, -62), (66, 30), (-66, 30)]:
                                dot(c, ex, ey, 24, INK, 5)
                        else:
                            simulacrum(c, t, 0, -14, 0.445, 0, 2)
                        if i <= 0:
                            dot(c, 209, 191, 28, RED)
                            poly(c, [(194, 191), (207, 201), (228, 179)], MILK, 5, False)
        with tr(c, 0, -270 - 439 * S(0.0, 0.58, p)):
            arm(c, 0, 0, 0, 1296, 154, INK, MILK, GOLD)
            rect(c, -231, 0, 462, 43, INK)
            line(c, -227, 40, 227, 40, RED, 7)
    if s > 3.12:
        ball(c, 1231 * S(90.12, 91, t), NIGHT)
    points(c, t)


def birth(c, t, low, mid, air, voc, pitch):
    s = t - 91
    field(c, radial(0, 0, 1200, BLUE, NIGHT, BLACK))
    z = 1.1 + 0.08 * sin(3 * s) + 0.23 * S(93, 96, t)
    zoom = 1.41 - 0.41 * S(91, 93.76, t)
    with tr(c, 349 * (1 - S(95.51, 96.52, t)), -47, 14 * sin(s * 1.13), zoom * 0.88):
        # A pair of plans: fine brass construction and an expanding family of loops
        for sd in [-1, 1]:
            with tr(c, 0, 0, 0, sd, 1):
                for j in range(22):
                    a = 11 * j + 33 * sin(t * 2 + j * 0.079)
                    r = 375 + 132 * sin(j * 0.2 + s * 0.8) + 100 * low
                    with tr(c, rot=a):
                        ellipse(c, r * 0.92, 0, r, 121 + j * 4, alpha(CYAN, 0.35), 1.45)
                        dot(c, 2 * r, 0, 5, PAPER)
                with tr(c, rot=11 * s):
                    gear(c, 429, 78, 1.2, 700, alpha(TEAL, 0.37))
        ball(c, 461, alpha(NIGHT, 0.7))
        instrument(c, t, 1.3, CYAN, NIGHT, GOLD)
        for j in range(12):
            a = 30 * j + s * 32
            r = 259 + 686 * S(92 + j % 3 * 0.25, 94 + j % 4 * 0.25, t)
            px, py = polar(r, a)
            pin(c, px, py, a + 90, 780, 4.1, GOLD, MILK, 0)
        f = 1 - out(91.1, 93.42, t)
        simulacrum(
            c, t, 0, 0, z, 0, 6 + S(93.5, 95.36, t) * flap(t, 2) * 0.72, 7 * sin(s * 4), low, 1.4 * f
        )
    dust(c, t, MILK, 209, 2)
    points(c, t)


def duet(c, t, low, mid, air, voc, pitch):
    s = t - 97
    field(c, INK)

    # Two creatures chase the same interrupted lemniscate.
    def xy(q, j):
        v = (q * 0.233 + 0.5 * j) * TAU
        return (
            545 * sin(v),
            -242 * sin(2 * v + j * pi),
            90 + atan2(-484 * cos(2 * v + j * pi), 545 * cos(v)) / d,
        )

    with tr(c, 0, 0, -19 + 5.6 * s, 1 - 0.09 * sin(s * 2)):
        for j in (1, 0):
            sd = 1 - 2 * j
            p = curve(
                (0, -1300),
                (990 * sd, 0, -960 * sd, 0, 0, 1300),
                (sd * 1800, 1300),
                (sd * 1800, -1300),
                (),
            )
            path(c, p, NIGHT if j == 0 else BONE)
            x = 451 * sd
            with tr(c, x, 0):
                col = TEAL if j == 0 else INK
                for n in range(7):
                    r = 168 + n * 69 + sin(s * 3 + n * 0.6) * 35
                    ball(c, r, alpha(col, 0.45), 1.5)
                with tr(c, rot=sd * 16 * s):
                    ticks(c, 349, 116, 15, col, 1.7, 4, 2.8)
                ball(c, 128 + 34 * low, RED if j == 1 else CYAN)
                ball(c, 71, NIGHT if j == 0 else BONE)
        for j in (0, 1):
            for h in range(4):
                pts = []
                for i in range(99):
                    x, y, a = xy(s - 1.9 + i * 1.9 / 98, j)
                    pts.append((x, y + 6 * h))
                poly(c, pts, (RED if not j else BLUE) if h else INK, 2 + h % 2, False)
            x, y, a = xy(s, j)
            b = flap(t, 2, j) * 0.74
            z = 0.58 + 0.14 * sin(s * 6 + j * pi) + 0.16 * sin(s * 3.2)
            if j:
                simulacrum(c, t, x, y, z, a, b, 8)
            else:
                moth(c, t, x, y, z, a, b, -9, 27, shadow=26)
    if s > 6:
        shutter(c, t, 0, 0, 1165 - 939 * S(103, 104, t), BLACK, STEEL, GOLD)
    points(c, t)
