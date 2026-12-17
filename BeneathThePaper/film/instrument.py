"""Mechanisms of the collecting room, drawn in local coordinates."""

from math import sin
from random import Random

from .etch import (
    BLACK,
    CHERRY,
    GOLD,
    INK,
    MILK,
    ORANGE,
    PAPER,
    RED,
    TEAL,
    alpha,
    arc,
    ball,
    cross,
    curve,
    dot,
    dots,
    field,
    gear,
    hit,
    hole,
    label,
    line,
    lines,
    mix,
    path,
    polar,
    poly,
    radial,
    rect,
    ticks,
    tr,
    wind,
)


def dust(c, t, col=INK, count=130, speed=1, seed=91, scale=1):
    rng = Random(seed)
    pts = [[], [], []]
    for i in range(count):
        x, y = rng.uniform(-1100, 1100), rng.uniform(-580, 580)
        k = i % 3
        x += wind(t * 0.3 + i) * 8 + 6 * t * speed
        y -= t * speed * (9 + 6 * k) + sin(t * 2 + i) * 7
        pts[k].append(((x + 1100) % 2200 - 1100, (y + 580) % 1160 - 580))
    for k, a in enumerate(pts):
        dots(c, a, alpha(col, 0.52 - 0.09 * k), (k + 1.5) * scale)


def guides(c, t, col=INK, size=104, g=0.12):
    pts = []
    for j in range(-13, 14):
        x = size * j
        pts.extend(((x, -1600), (x, 1600), (-1600, x), (1600, x)))
    lines(c, pts, alpha(col, g), 1)
    for j in range(-4, 5):
        for k in range(-2, 3):
            cross(c, j * 2 * size, k * 2 * size, 4, alpha(col, g * 2), 1.5)


def registration(c, x, y, col=INK, r=13):
    dot(c, x, y, r * 0.65, col, 1.3)
    cross(c, x, y, r * 1.5, col, 1.2)
    dot(c, x, y, r * 0.28, col)


def notches(c, r, n, dep, w, col, a=0):
    with tr(c, rot=a):
        gear(c, r, n, w, dep, col)


def pin(c, x, y, a=-37, L=720, w=7, head=RED, metal=INK, cast=0, ballsize=1):
    # a = direction measured from vertical
    with tr(c, x, y, a):
        if cast:
            poly(
                c,
                [(0, 0), (cast - w, -L + cast / 2), (cast + w, -L + cast / 2)],
                alpha(BLACK, 0.21),
            )
            dot(c, cast, -L + cast / 2, w * 4.4 * ballsize, alpha(BLACK, 0.21))
        q = curve((0, 0), (-w, -L * 0.21), (-w, -L), (w, -L), (w, -L * 0.21), ())
        path(c, q, metal)
        poly(
            c,
            [(-w * 0.55, -L), (-w * 0.2, -L), (-w * 0.55, -L * 0.18)],
            alpha(MILK, 0.8),
        )
        line(c, -w * 0.7, -L * 0.65, -w * 0.7, -L * 0.84, alpha(TEAL, 0.8), w * 0.26)
        rect(c, -1.35 * w, -L + 3 * w, 2.7 * w, 1.8 * w, metal)
        with tr(c, 0, -L, 0, w * ballsize):
            ball(c, 4.6, metal)
            ball(
                c,
                4.2,
                radial(
                    -1.8, -1.8, 5.6, slidecolor(head, MILK), head, mix(head, BLACK, 0.4)
                ),
            )
            dot(c, -1.5, -1.65, 1.08, MILK)
            arc(c, 3.45, 43, 120, alpha(MILK, 0.8), 0.28)


def slidecolor(a, b):
    return mix(a, b, 0.31)


def bearing(c, x=0, y=0, r=26, col=INK, rim=PAPER, a=0):
    with tr(c, x, y, a, r / 26):
        ball(c, 26, col)
        ball(c, 21, rim, 1.3)
        ball(c, 13, rim)
        ball(c, 10, col)
        line(c, -7, 0, 7, 0, rim, 3)


def arm(c, x, y, a, L=530, w=60, col=INK, rim=PAPER, hot=RED):
    with tr(c, x, y, a, w / 60):
        l = L * 60 / w
        poly(
            c,
            [(-36, -l), (36, -l), (21, -10), (16, 18), (0, 29), (-16, 18), (-21, -10)],
            col,
        )
        for j in (-1, 1):
            line(c, 16 * j, -35, 30 * j, -l + 10, rim, 1.4)
        line(c, 0, -70, 0, -l + 60, rim, 15, True)
        line(c, 0, -70, 0, -l + 60, col, 10, True)
        for j in range(7):
            rect(c, -27, -l + 6 * j, 54, 2, hot if j % 3 == 0 else rim)
        bearing(c, 0, 0, 26, col, rim, a)
        ball(c, 7, hot)


def instrument(c, t, r=1, face=INK, rim=PAPER, accent=TEAL, f=1, rich=True):
    # graduated outer limb and off-centre vernier
    with tr(c, s=r):
        ball(c, 413, face, 2)
        ball(c, 402, face, 7)
        with tr(c, rot=t * 3):
            ticks(c, 397, 216, 10, face, 1.3, 6, 2.7)
            if rich:
                for i in range(0, 36, 3):
                    with tr(c, rot=i * 10):
                        label(c, "%03d" % (i * 10), 0, -352, 12, face, track=3)
            for j in range(3):
                a = 120 * j + 5
                arc(c, 423, a, a + 70, face, 4)
                dot(c, *polar(423, a), 7, accent)
        with tr(c, rot=-t * 9):
            arc(c, 434, -75, -75 + 118 * f, accent, 15)
            arc(c, 434, 68, 68 + 117 * f, face, 3)
            for a in (-75, 43, 68, 185):
                with tr(c, rot=a):
                    line(c, 412, 0, 461, 0, face, 2.3)
                    dot(c, 461, 0, 4, face)
        if rich:
            with tr(c, rot=t * 12):
                for a in [15, 195]:
                    arc(c, 327, a, a + 77, face, 1.7)
                    arc(c, 320, a, a + 77, face, 1.4)
                    ticks(c, 318, 52, 9, accent, 1.7, 5, 1.9, a, a + 78)


def lens(c, t, r=1, eye=0.5, ex=0, ey=0, accent=TEAL, dark=INK, light=MILK):
    """Watch-like optical head. The reflected catchlight stays stationary."""
    with tr(c, s=r):
        ball(c, 310, dark)
        ball(c, 303, light, 2.2)
        with tr(c, rot=-16 * t):
            ticks(c, 294, 120, 13, light, 2.1, 5, 1.9)
            for a in range(0, 360, 60):
                bearing(c, *polar(283, a), 14, dark, light, a - t * 51)
        ball(c, 255, light, 4)
        ball(c, 243, accent)
        ball(c, 229, dark, 2)
        with tr(c, rot=14 * t + eye * 35):
            ticks(c, 239, 156, 58, dark, 1.3, 3, 0.5)
            for i in range(12):
                with tr(c, rot=i * 30):
                    path(c, curve((0, -237), (145, -168, 156, -87, 162, 85)), dark, 3)
        ball(c, 189, dark)
        ball(c, 174, light)
        rad = 105 + 52 * eye
        with tr(c, ex * (173 - rad), ey * (173 - rad)):
            ball(c, rad, dark)
            ball(c, rad * 0.82, accent, 1.6)
            ball(c, rad * 0.61, BLACK)
            dot(c, rad * 0.31, -rad * 0.33, rad * 0.2, light)
            dot(c, rad * 0.05, -rad * 0.5, rad * 0.052, light)


def ring_gate(c, t, x, y, rx, ry, rot, col=TEAL, inside=INK, light=MILK, back=False):
    with tr(c, x, y, rot, rx / 300, ry / 300):
        if back:
            ball(c, 358, inside)
            ball(c, 354, col, 2)
            ball(c, 322, col, 26)
            ball(c, 302, light, 3)
            ticks(c, 346, 116, 24, inside, 2, 4, 0.5)
            for i in range(5):
                f = (0.2 * i + 0.55 * t) % 1
                ball(c, 290 * (1 - f), alpha(col, 0.6 * (1 - f)), 3.8)
        else:
            ball(c, 368, col, 1.8)
            with tr(c, rot=t * 53):
                for a in [0, 120, 240]:
                    arc(c, 376, a, a + 83, col, 4.4)
                    dot(c, *polar(376, a), 8, light)


def drawer_tab(c, x, y, scale=1, lift=0):
    """Torn vermilion inventory ticket. The same tear and brass repair identify one drawer."""
    with tr(c, x, y, -2.4 + 1.8 * lift, scale):
        pts = [
            (-109, -90),
            (76, -90),
            (109, -56),
            (109, 82),
            (35, 82),
            (19, 47),
            (8, 70),
            (-9, 57),
            (-28, 89),
            (-109, 89),
        ]
        with tr(c, 7 + 5 * lift, 9 + 9 * lift):
            poly(c, pts, alpha(BLACK, 0.32))
        poly(c, pts, CHERRY)
        poly(c, pts, INK, 4)
        poly(
            c,
            [(-100, 78), (-100, -81), (69, -81), (98, -50), (98, 72), (51, 72)],
            alpha(PAPER, 0.84),
            2.2,
            False,
        )
        poly(c, [(76, -90), (76, -55), (109, -56)], GOLD)
        line(c, -93, 54, -29, 54, ORANGE, 2)
        line(c, 44, 54, 88, 54, ORANGE, 2)
        label(c, "19", -2, -7, 95, MILK, track=2, wt=1.85, ratio=0.91)
        for i in range(2):
            with tr(c, -86 + 24 * i, -72, 21):
                for k in (-1, 1):
                    dot(c, 0, k * 21, 5, INK)
                line(c, 0, -21, 0, 21, INK, 7, True)
                line(c, -1, -21, -1, 21, GOLD, 4, True)


def burst(c, t, x, y, col, n=30, r=1, seed=36):
    if not 0 <= t < 1:
        return
    rng = Random(seed)
    with tr(c, x, y, s=r):
        for j in range(n):
            a = rng.random() * 360
            k = rng.uniform(180, 540)
            l = k * (1 - (1 - t) ** 4)
            z = rng.uniform(2.8, 14)
            line(
                c,
                *polar(l, a),
                *polar(l + z * 4 * (1 - t), a),
                alpha(col, 1 - t * t),
                z * (1 - t) * 0.68,
                True,
            )


def seal(c, t, x, y, r, txt="PASS", color=RED):
    if t < 0:
        return
    with tr(c, x, y, -14 + 3 * hit(t, 9), r / 158 * (1 + 0.63 * hit(t, 24))):
        ball(c, 145, color, 7)
        ball(c, 155, color, 1.8)
        ball(c, 135, color, 1.9)
        for j in (-1, 1):
            line(c, -143, 44 * j, 143, 44 * j, color, 4)
            with tr(c, rot=90 * j):
                ticks(c, 122, 19, 10, color, 3.2, 3, 1.8, -47, 49)
        label(c, txt, 0, 0, 52, color, 0.5, 4.1, 2.22, 1.03)
        label(c, "19", 0, -69, 20, color, wt=1.6)
        poly(c, [(-23, 65), (-7, 82), (23, 54)], color, 8, False)


def shutter(c, t, x, y, r, ink, trim, glow, rot=0):
    with tr(c, x, y, rot):
        hole(c, 0, 0, max(0.001, r))
        field(c, ink)
        ball(c, r + 5, trim, 2)
        ball(c, r + 20, glow, 7)
        with tr(c, rot=t * -12):
            for i in range(16):
                with tr(c, rot=i * 22.5):
                    p = curve(
                        (0, -r - 26), (489, -r - 21, 1104, -r - 335, 1660, -r - 1366)
                    )
                    path(c, p, trim, 1.5)
                    dot(c, 20, -r - 55, 5, glow)
                    line(c, 45, -r - 55, 165, -r - 67, trim, 2)
        with tr(c, rot=t * 9):
            ticks(c, r + 100, 180, 14, trim, 1.75, 5, 2.2)
