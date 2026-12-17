"""II. A flat statement, a contradictory trace, and the failure of the recorder."""

from functools import lru_cache
from math import atan2, pi, sin
from random import Random

import skia as sk

from .creature import flap, moth
from .etch import (
    BLACK,
    BLUE,
    CHERRY,
    GOLD,
    INK,
    MILK,
    ORANGE,
    PAPER,
    RED,
    RUST,
    STEEL,
    SUN,
    TAU,
    Rect,
    S,
    alpha,
    arc,
    ball,
    bump,
    clip,
    curve,
    d,
    dot,
    field,
    hit,
    label,
    line,
    linear,
    mix,
    out,
    path,
    plate,
    polar,
    poly,
    polygon,
    printplate,
    pulse,
    radial,
    rect,
    slide,
    ticks,
    tr,
    travel,
    wind,
)
from .flight import wheel
from .instrument import arm, bearing, burst, dust, guides, instrument, lens, pin, seal
from .pressure import burning, chart, heartbreak, points
from .score import at


@lru_cache(None)
def readings():
    a = []
    for i in range(1599):
        t = 47 + i * 0.01
        l, m, h, v, p = at(t)
        f = S(52.4, 55.7, t)
        q = t % 1
        shape = (
            -1.15 * bump(0.025, 0.186, q)
            + 0.4 * bump(0.135, 0.24, q)
            - 0.23 * bump(0.34, 0.65, q)
        )
        a.append(
            (34 + 121 * f) * shape
            + f
            * (
                (0.45 + l * 0.88) * 104 * sin(t * 24)
                + 76 * p
                + 39 * (v - 0.5)
                + 41 * h * sin(t * 71)
            )
            + (12 + f * 50) * sin(t * 4.7)
        )
    return a


def osc(t):
    k = (t - 47) * 100
    return slide(readings()[int(k)], readings()[int(k) + 1], k % 1)


def denial(c, t, low, mid, air, voc, pitch):
    s = t - 52
    field(c, CHERRY)
    dust(c, t, MILK, 196, 4)
    z = 1 + 0.11 * sin(s) + 0.24 * bump(55.87, 58.97, t)
    dx = 87 + 308 * sin(s * 0.56 + 0.38) + 252 * S(56.8, 59.1, t)
    with tr(c, 0, 0, -12 + 16 * S(52, 58, t), z):
        rect(c, -1400, -392, 2800, 832, RUST)
        rect(c, -1400, -406, 2800, 812, PAPER)
        off = (-s * 455) % 85
        for side in [-1, 1]:
            line(c, -1400, 340 * side, 1400, 340 * side, INK, 2)
            line(c, -1400, 352 * side, 1400, 352 * side, INK, 1)
            for j in range(-16, 17):
                dot(c, 85 * j + off, side * 381, 13, INK)
        with tr(c):
            c.clipRect(Rect(-1320, -337, 2640, 674))
            with tr(c, off, 0):
                guides(c, t, BLUE, 85, 0.35)
            for j in range(-5, 6):
                line(c, -1400, j * 85, 1400, j * 85, alpha(BLUE, 0.47), 1.4)
            line(c, -1300, 0, 1300, 0, INK, 2)
            for j in range(-3, 4):
                x = dx + 455 * (j - s % 1)
                if x < -1230 or x > 1230:
                    continue
                label(c, "%02d" % int(s + 52 + j), x, 303, 17, STEEL)
                for k in range(10):
                    xx = x + k * 45.5
                    line(c, xx, 326, xx, 300 if not k else 316, INK, 1.7)
                if x < dx - 60:
                    label(c, "0.00", x, -287, 18, STEEL, track=2.7)
            pts = [(dx - 4.55 * i, osc(t - 0.01 * i)) for i in range(406, -1, -1)]
            poly(c, pts, RED, 5, False, True)
            for i in range(1, 7):
                poly(
                    c,
                    [(x, y * (1 + i * 0.056) + i * 4) for x, y in pts],
                    alpha(RED, 0.37 - i * 0.042),
                    1.1,
                    False,
                )
            y = osc(t)
            dot(c, dx, y, 13, RED)
            if t > 53.5:
                dot(c, dx, y, 18 + 28 * pulse(t, 0.5, 7), RED, 1.5)
            if t > 56.78:
                # Keep all four stamped letters between the text baselines.
                with tr(c, dx - (s - 4.8) * 455 - 151, -1):
                    radius = 128 * (1 + 0.63 * hit(t - 56.78, 24))
                    ball(c, radius * 1.03, alpha(PAPER, 0.89))
                    seal(c, t - 56.78, 0, 0, 128, "CALM", INK)
        py = osc(t)
        with tr(c, dx, py):
            a = 29 + 3 * sin(s * 2) + py * 0.037
            pin(c, 0, 0, a, 1200, 12, RED, cast=97)
            arm(c, *polar(145, a - 90), a, 1244, 110, INK, MILK, RED)
        for side in (-1, 1):
            with tr(c, side * 963, 432 * side, 0, 1.28):
                wheel(c, 124 * s, 168, INK, MILK)
                wheel(c, 45 - 176 * s, 94, STEEL, PAPER)
        chart(c, t, dx, z)
    if s < 0.43:
        with tr(c, 420 * S(52, 52.4, t), 34, s * 50, 0.24 * (1 - S(52, 52.42, t))):
            ball(c, 1300, INK)
            instrument(c, -4 * s, 2.6, ORANGE, INK, MILK)
            lens(c, t, 2, 0.41, 0.5 * wind(t), 0, RED)
    if t > 59.4:
        dot(c, dx, osc(t), 1542 * S(59.4, 60.07, t), RED)


def piping(c, p, w=84, body=RED, ink=INK):
    path(c, p, ink, w + 12)
    path(c, p, body, w)
    for i in range(3):
        with tr(c, -w * (0.17 + 0.083 * i), 0):
            path(c, p, ink if i != 1 else PAPER, 1.5 if i != 1 else 5.2)
    m = sk.PathMeasure(p, False)
    L = m.getLength()
    for i in range(3, int(L), 16):
        pt, tan = m.getPosTan(i)
        x, y = pt.x(), pt.y()
        with tr(c, x, y, atan2(tan.y(), tan.x()) / d):
            line(c, 0, -w * 0.48, 0, w * 0.48, ink, 3.5)


def engraving(c):
    rng = Random(18)
    # Three major vessels, lined as flexible bellows
    for a, b, ang in [(-124, -334, -20), (-54, -393, 1), (48, -381, 15)]:
        with tr(c, a, b, ang):
            rect(c, -30, 0, 60, 218, INK)
            rect(c, -24, 0, 48, 216, ORANGE)
            for j in range(14):
                rect(c, -26, 12 * j, 52, 6, INK)
            rect(c, -40, -4, 80, 16, INK)
            rect(c, -34, -2, 68, 6, PAPER)
    piping(c, curve((-129, -42), (-237, -484, 147, -357, 120, -139), (83, 152)), 90)
    piping(c, curve((18, 56), (-68, -172, 102, -169, 219, -211)), 78, CHERRY)
    piping(c, curve((-129, 41), (-129, -178, -211, -89, -254, -215)), 69, RED)
    for sd in [-1, 1]:
        with tr(c, sd * 223, -212, sd * 71):
            rect(c, -53, -7, 106, 30, INK)
            rect(c, -51, -4, 102, 11, ORANGE)
            rect(c, -45, 0, 90, 3, PAPER)
    p = curve(
        (-151, -129),
        (-238, -128, -286, -34, -254, 66),
        (-215, 187, -119, 261, 118, 351),
        (193, 383, 222, 360, 223, 267),
        (229, 144, 261, -65, 134, -102),
        (56, -144, 40, -102, -30, -68),
        (-55, -102, -100, -143, -151, -129),
        (),
    )
    path(c, p, INK, 18)
    with tr(c):
        c.clipPath(p, True)
        field(c, radial(-137, -30, 413, ORANGE, RED, CHERRY, RUST, INK))
        for j in range(105):
            x = -422 + j * 7
            q = curve((x, -183), (x - 59, 76, x + 28, 204, x + 331, 372))
            path(c, q, alpha(INK, 0.74), 1.5 + (j % 5) * 0.26)
        for i in range(420):
            x = rng.uniform(-220, 215)
            y = rng.uniform(40, 369)
            line(c, x, y, x + 18, y + 12, alpha(MILK, 0.39), 0.84)
        q = curve((-36, -92), (17, -1, -73, 37, 17, 141), (67, 233, 123, 220, 194, 344))
        path(c, q, INK, 26)
        path(c, q, GOLD, 7)
        for i in range(8):
            with tr(c, -21 + i * i * 2.7, -7 + i * 42, 30):
                k = 1 if i % 2 else -1
                q = curve((0, 0), (35 * k, -36, 101 * k, -12, 156 * k, -77))
                path(c, q, INK, 16 - i)
                path(c, q, ORANGE, 3)
                q = curve((46 * k, -20), (76 * k, 12, 104 * k, 3, 158 * k, -25))
                path(c, q, BLACK, 5)
        path(c, p, INK, 23)
        path(c, p, ORANGE, 13)
        path(c, p, INK, 6)
    with tr(c, 112, 33, 14):
        wheel(c, 0, 106, INK, PAPER, GOLD, 24)
        ball(c, 76, INK)
        ball(c, 70, GOLD, 3)
        ticks(c, 62, 48, 8, GOLD, 1.6)
        ball(c, 39, PAPER, 2)
        bearing(c, 0, 0, 26, INK, ORANGE)
    with tr(c, -100, 43):
        ball(c, 129, INK)
        ball(c, 122, PAPER, 3)
        ball(c, 110, PAPER)
        ticks(c, 99, 54, 11, BLACK, 2, 6, 2, -208, 28)
        arc(c, 75, -64, 23, RED, 11)
        label(c, "PSI", 0, 58, 16, INK, wt=1.6)
    for i, (x, y) in enumerate(
        [(-105, 196), (91, 285), (-208, -33), (183, 132), (-45, -85)]
    ):
        bearing(c, x, y, 14, INK, GOLD, i * 91)


@lru_cache(None)
def pump():
    return plate(680, 845, 2.35, engraving)


def drawheart(c, t, low=0):
    printplate(c, pump())
    a = 45 * sin(t * TAU) + 29 * low + 17 * sin(t * 6.55)
    with tr(c, -100, 43, a):
        poly(c, [(0, -88), (-7, 27), (7, 27)], RED)
        bearing(c, 0, 0, 17, INK, PAPER)


def clipped(poly0, a, b, h):
    res = []
    for i, p in enumerate(poly0):
        q = poly0[i - 1]
        u = p[0] * a + p[1] * b - h
        v = q[0] * a + q[1] * b - h
        if (u < 0) != (v < 0):
            f = v / (v - u)
            res.append((q[0] + (p[0] - q[0]) * f, q[1] + (p[1] - q[1]) * f))
        if u < 0:
            res.append(p)
    return res


@lru_cache(None)
def cells():
    rng = Random(237)
    sites = [(rng.uniform(-317, 317), rng.uniform(-405, 370)) for _ in range(67)]
    output = []
    for x, y in sites:
        p = [(-336, -417), (336, -417), (336, 397), (-336, 397)]
        for x1, y1 in sites:
            if (x, y) != (x1, y1):
                p = clipped(p, x1 - x, y1 - y, (x1 * x1 + y1 * y1 - x * x - y * y) / 2)
        output.append((x, y, polygon(p), rng.uniform(-1, 1), rng.uniform(0.4, 1.3)))
    return output


def fault(c, t, low, mid, air, voc, pitch):
    s = t - 60
    f = S(62.62, 64.54, t)
    z = 0.93 + 0.26 * S(60, 62.58, t) + 0.073 * low + 0.049 * pulse(t, 1)
    z *= 1 + 0.69 * S(63.62, 64.46, t) - 0.74 * S(65, 68.1, t)
    if t >= 68:
        z = 1.14 - 0.33 * S(68.4, 73, t) + 0.32 * bump(71.18, 74.6, t)
    field(
        c,
        radial(0, 0, 1020, RED, CHERRY, mix(RED, BLACK, 0.1 + 0.82 * f))
        if f < 0.98
        else BLACK,
    )
    offset = 412 * S(60, 61.02, t) * (1 - S(66.9, 68.52, t))
    z *= 1 - 0.20 * S(60.4, 61.2, t) * (1 - S(66, 68, t))
    dust(c, t, GOLD, 267, 1 + 3 * f)
    with tr(c, offset, 16, -11 + 6 * wind(s * 0.46), z):
        for i in range(27):
            with tr(c, rot=i * 360 / 27 + 6 * s):
                rr = 530 + 35 * wind(0.6 * i + s) - 32 * low + f * 169
                line(
                    c,
                    0,
                    -rr,
                    0,
                    -1550,
                    alpha(INK if f < 0.6 else CHERRY, 0.66),
                    6 if i % 3 else 16,
                )
                if i % 3 == 0:
                    pin(c, 0, -rr + 67, 0, 490, 4.7, PAPER, INK, 27)
                else:
                    dot(c, 0, -rr, 9, GOLD)
        for i in range(6):
            a = 102 + i * 31 - 6 * t
            arc(c, 462 + 9 * i, a, a + 195, alpha(PAPER, 0.46), 1.7)
        ball(c, 425, mix(PAPER, ORANGE, f))
        ball(c, 413, BLACK, 2)
        ticks(c, 401, 144, 10, INK, 2)
        with tr(c, rot=-12):
            line(c, -1050, 0, 1050, 0, INK, 3)
        ball(c, 425 + 10 * f, INK, 5)
    if t > 64.34:
        field(c, alpha(BLACK, S(64.34, 65.61, t)))
        dust(c, t, ORANGE, 212, 3.8)
    if t > 69:
        furnace(c, t, S(69.25, 75.32, t))
        if t < 75.5:
            for j in range(11):
                x = (j - 5) * 203
                f = (t * 0.42 + j * 0.382) % 1
                y = 1485 - S(69, 74, t) * 837 - f * 766 + abs(x) * 0.26
                with tr(c, x, y, 4 * wind(t + j)):
                    line(
                        c, 0, 0, 0, 104 + 203 * f, alpha(ORANGE, 0.52 * sin(f * pi)), 3
                    )
                    dot(c, 0, 0, 9 * sin(f * pi), RED)
    with tr(
        c,
        offset + 14 * sin(s * 69) * hit(t - 64.36, 2),
        21 - 24 * pulse(t, 1),
        -16 + 5 * sin(s * 1.15),
        z,
    ):
        if t < 64.36:
            with tr(c, 17, 22):
                printplate(c, pump(), 0.26, INK)
            drawheart(c, t, low)
        else:
            for i, (x, y, p, a, k) in enumerate(cells()):
                f0 = out(64.36 + 0.7 * abs(x / 318), 65.66, t)
                peel = S(67.52 + k * 0.54, 69.36 + 0.68 * k, t)
                drop = S(70.45 + k * 0.66, 75 + k * 1.14, t)
                q = f0 * 0.044 + peel * 0.92
                dx = x * q * (1 + k) + a * peel * 86
                dy = (
                    y * q * 1.43
                    - 89 * peel
                    + drop * 2480
                    - 235 * bump(69.66, 72.5, t) * k
                )
                turn = a * (5 * f0 + peel * 82 + drop * 252)
                with tr(c, x + dx, y + dy, turn, 1 + 0.45 * a * peel):
                    c.translate(-x, -y)
                    c.clipPath(p, True)
                    printplate(c, pump())
                    if peel > 0.04:
                        path(c, p, alpha(ORANGE, peel * 0.75), 2.6)
        if 61.54 < t < 68:
            x, y = polar((1 - out(61.75, 64.3, t) + S(67.1, 68, t)) * 1150 - 130, -37)
            pin(c, x, y, 53, 1160, 11, RED, INK, 55)
        if t > 64.36:
            burst(c, (t - 64.36) * 0.84, -72, 56, GOLD, 122, 1.55)
    falling_dial(c, t)
    heartbreak(c, t)
    if t >= 67:
        embers(c, t, S(67, 72, t), 2)


def falling_dial(c, t):
    s = t - 60
    if 71.78 < t < 75.51:
        # Hold one clearly legible remnant over the fire on the last long vowel.
        x, y, a, z = travel(
            t,
            (71.78, 551, -927, -104, 0.29),
            (72.6, 282, -373, -67, 0.91),
            (73.40, 103, -128, 9, 1.36),
            (73.82, -115, -131, -14, 1.48),
            (74.25, -143, -144, -7, 1.48),
            (74.56, -136, -131, 2, 1.41),
            (74.98, 8, 200, 96, 0.63),
            (75.41, 0, 381, 227, 0.025),
        )
        if t > 74.06:
            # Its last pulse releases the four wings trapped under the dial.
            open_wing = S(74.06, 74.58, t)
            sink = S(74.62, 75.42, t)
            if open_wing > 0:
                moth(
                    c,
                    t,
                    x,
                    y,
                    (0.862 - 0.4 * sink) * open_wing,
                    -5 + 5 * sink,
                    11 + 47 * sink + 18 * sin((t - 74.32) * 14) ** 2 * (1 - sink),
                    -3 * (1 - sink),
                    0,
                )
        with tr(c, x, y, a, z):
            poly(
                c,
                [
                    (-129, -134),
                    (72, -161),
                    (161, 13),
                    (107, 119),
                    (-16, 167),
                    (-184, 71),
                ],
                CHERRY,
            )
            ball(c, 123, INK)
            ball(c, 117, GOLD, 3)
            ball(c, 105, mix(PAPER, GOLD, S(73.5, 74.7, t)))
            ticks(c, 96, 54, 12, INK, 2.1, 6, 2, -208, 28)
            arc(c, 74, -64, 23, RED, 10)
            label(c, "PSI", 0, 58, 16, INK, wt=1.6)
            # False all-clear. The needle comes to rest before gravity wins.
            reset = S(73.78, 74.11, t)
            angle = (
                (87 + 28 * sin(s * 15)) * (1 - reset)
                - 89 * reset
                - 11 * bump(74.05, 74.24, t)
            )
            with tr(c, rot=angle):
                poly(c, [(0, -88), (-7, 27), (7, 27)], RED)
                bearing(c, 0, 0, 17, INK, PAPER)
            poly(
                c,
                [(-72, -86), (-24, -56), (-44, -26), (0, 0), (-15, 60), (-71, 103)],
                BLACK,
                5,
                False,
            )
            poly(c, [(2, 1), (47, 23), (83, 11), (114, 19)], BLACK, 3, False)
        burst(c, (t - 74.87) * 1.25, 28, 339, SUN, 101, 1)


def embers(c, t, q=1, speed=1):
    rng = Random(266)
    for i in range(round(221 * q)):
        v = t * rng.uniform(0.4, 1.1) * speed
        x = rng.uniform(-1020, 1020) + sin(v * 1.81 + i) * 52
        y = 630 - ((rng.uniform(0, 1260) + 149 * v) % 1260)
        h = rng.uniform(1, 10)
        col = rng.choice((RED, ORANGE, SUN, PAPER))
        if i % 6 == 0:
            with tr(c, x, y, i * 25 + v * 128):
                rect(c, -h / 2, -h / 2, h, 1.6 * h, col)
        else:
            line(c, x, y, x + 2, y - h * 1.9, col, h * 0.39, True)


def furnace(c, t, f):
    with tr(c, 0, 1528 - f * 817):
        ball(c, 666, RUST)
        for i in range(9):
            with tr(c, rot=(-1) ** i * 24 * t):
                ball(c, 630 - i * 55, RED if i % 2 else ORANGE, 19)
                ticks(c, 612 - 55 * i, 84, 23, CHERRY, 7)
        ball(c, 502, radial(0, 0, 512, MILK, SUN, ORANGE, RED))
        ticks(c, 493, 156, 51, CHERRY, 4)
        ball(c, 405, ORANGE, 5)


def wick(c, t, w, h, col, edge, fill=True):
    b = 0.26 * wind(1.5 * t)
    k = 0.28 * wind(t * 1.2 + 73)
    p = curve(
        (-w, 0),
        (-w * 1.23, -h * 0.35, w * (0.76 + b), -h * 0.41, w * b, -h * 0.68),
        (w * (1 + b), -h * 0.59, w * (1 + k), -h * 0.8, 2 * w * k, -h),
        (w * (2 + 2 * k), -h * 0.75, 0.47 * w, -0.56 * h, 0.89 * w, -0.38 * h),
        (w * 1.84, -0.18 * h, w, 0),
        (0, 36),
        (),
    )
    if fill:
        path(c, p, col)
    path(c, p, edge, 1.85)
    if fill:
        for j in range(1, 6):
            with tr(c, s=1 - j * 0.119):
                path(c, p, alpha(edge, 0.86 - j * 0.106), 1.2 + j * 0.28)


def pyre(c, t, low, mid, air, voc, pitch):
    s = t - 75.5
    f = S(75.5, 77.16, t)
    field(c, linear(0, -540, 0, 540, BLACK, mix(BLACK, RUST, f), CHERRY))
    furnace(c, t, 1 + 0.66 * f)
    for j, pair in enumerate(
        [(RUST, RED), (CHERRY, ORANGE), (RED, GOLD), (ORANGE, SUN), (GOLD, MILK)]
    ):
        for i in range(-5, 6):
            x = i * 239 + (j % 2) * 97
            q = s * 1.8 + i * 7.47 + j * 18
            h = 1123 - 165 * j + 178 * wind(q) + 82 * low
            with tr(c, x, 680 + (1 - f) * 485 + abs(x) * 0.13, 5 * wind(q)):
                wick(c, q, 143 + 20 * sin(q), h * f, *pair)
    embers(c, t, 0.8, 3.6)
    z = 0.02 + 1.17 * out(75.75, 78.81, t) + 0.37 * bump(80, 82, t)
    b = flap(t, 1.5) * (0.72 - 0.48 * S(77, 80, t))
    y = 619 - 526 * out(75.86, 78.94, t) - 54 * wind(t * 1.34)
    if t > 75.75:
        with tr(c, 42 * sin(s * 2), y, 11 * wind(t * 0.8), z):
            # the shape of the specimen survives as a hole in the fire
            moth(c, t, 0, 0, 1, 0, b, 7 * sin(s * 5), -8, style=2, tint=BLACK)
            ff = S(78.42, 81.04, t)
            if ff > 0:
                with tr(c):
                    clip(c, 0, 0, 603 * ff)
                    moth(c, t, 0, 0, 1, 0, b, 7 * sin(s * 5), -8, style=3)
            if t > 80:
                with tr(c):
                    clip(c, 0, 0, 624 * S(80, 81.86, t))
                    moth(c, t, 0, 0, 1, 0, b, 7 * sin(s * 5), -8, tint=MILK)
    embers(c, t, 0.69, 2.12)
    burning(c, t)
    if s > 5.9:
        # ash rises over the sun in staggered strips
        for i in range(46):
            x = -1012 + 44 * i
            y = 672 - 1667 * S(
                81.97 + i * 0.008 + sin(i * 7) * 0.14, 82.88 + 0.14 * sin(i * 4), t
            )
            rect(c, x, y, 45, 1820, BLACK)
            dot(c, x + 22, y, 22, BLACK)
            dot(c, x + 22, y - 42, 7, ORANGE)
        embers(c, t, S(81.54, 82.8, t), 2)
    points(c, t)
