"""III. The only open horizon. Engraved ridges, moving grasses and cotyledons."""

from functools import lru_cache
from math import cos, sin
from random import Random

from .away import departure, elsewhere, mesa_name, possibility
from .creature import flap, moth
from .etch import (
    BLACK,
    CHERRY,
    CYAN,
    GOLD,
    INK,
    MILK,
    NIGHT,
    PAPER,
    RED,
    STEEL,
    TEAL,
    S,
    alpha,
    ball,
    bump,
    clip,
    curve,
    dot,
    ellipse,
    field,
    hit,
    line,
    linear,
    lines,
    mix,
    out,
    path,
    plate,
    poly,
    polygon,
    printplate,
    rect,
    ticks,
    tr,
    travel,
    wind,
)
from .instrument import dust, pin, shutter
from .mirror import simulacrum


def feather(c, l, b, col, highlight):
    p = curve(
        (0, 0),
        (-b * 0.84, -l * 0.23, -b * 0.43, -l * 0.72, b * 0.26, -l),
        (b * 0.59, -l * 0.61, b * 0.67, -l * 0.28, 0, 0),
    )
    path(c, p, col)
    q = curve((0, 0), (b * 0.08, -l * 0.52, b * 0.26, -l))
    path(c, q, highlight, 0.97)
    for i in range(1, 7):
        x = l * i * 0.107
        line(c, x * 0.063, -x, -b * 0.28, -x - 0.12 * l, highlight, 0.86)


def stem(c, t, x, y, size, angle, col, accent, kind=0):
    with tr(c, x, y, angle + 2 * wind(t), size):
        reach = 32 * wind(t * 0.56)
        path(c, curve((0, 0), (-28, -122, 88 + reach, -261, reach, -456)), col, 5)
        for i in range(9):
            f = i * 0.1
            px = (
                -84 * f * (1 - f) ** 2
                + (88 + reach) * 3 * f * f * (1 - f)
                + reach * f**3
            )
            py = -366 * f * (1 - f) ** 2 - 783 * f * f * (1 - f) - 456 * f**3
            a = (1 if i % 2 else -1) * (31 + 18 * wind(t * 0.35 + i))
            with tr(c, px, py, a):
                feather(c, 190 - i * 11, 37 - i * 2, col, accent)
        with tr(c, reach, -456, -17 + 3 * wind(t * 0.7)):
            if kind == 1:
                for j in range(18):
                    with tr(c, rot=20 * j):
                        r = 93 + 13 * sin(j * 1.8)
                        line(c, 0, 0, 0, -r, col, 1.6)
                        ellipse(c, 0, -r, 4, 11, col)
                ball(c, 21, col)
                ball(c, 12, accent, 2.2)
            elif kind == 2:
                for side in [-1, 1]:
                    with tr(c, rot=15 * side):
                        for j in range(10):
                            with tr(c, 0, -j * 10, side * (28 - j * 2.1)):
                                ellipse(c, 0, -18, 7, 25, col)
            else:
                for j in range(5):
                    with tr(c, rot=j * 27 - 54):
                        ellipse(c, 0, -26, 18, 27, col)
                        for k in range(3):
                            ellipse(c, -7 + 6 * k, -26, 1, 16, accent)
                ball(c, 11, col)


def ridge(x, seed):
    return (
        107 * sin(x * 0.0027 + seed)
        + 51 * sin(x * 0.0062 - seed * 2.3)
        + 34 * sin(x * 0.0119 + seed)
        + 11 * sin(x * 0.022 + seed * 7)
        + 3 * sin(x * 0.077 - seed)
        + 4 * sin(x * 0.147 - seed)
    )


@lru_cache(None)
def highland(j):
    seed = 0.93 + j * 8.74
    cc = [0xFFC2CBB2, 0xFF83ABA8, 0xFF387D88, 0xFF235664, 0xFF122E39][j]

    def gen(c):
        rng = Random(80 + j)
        pts = [(x, ridge(x, seed) - 158) for x in range(-1900, 1901, 4)]
        p = polygon([*pts, (1900, 460), (-1900, 460)])
        path(c, p, linear(0, -244, 0, 206, cc, mix(cc, PAPER, 0.33 if j < 3 else 0.12)))
        with tr(c):
            c.clipPath(p, True)
            g = []
            for x, y in pts:
                h = rng.uniform(25, 118) * (1 + 0.58 * cos(x * 0.018))
                g.extend([(x, y - 4), (x - h * 0.56, y + h)])
            lines(c, g, alpha(BLACK, 0.22), 1.52)
            for k in range(7):
                poly(
                    c,
                    [
                        (x + 15 * sin(k * 0.61 + x * 0.009), y + 13 + 18 * k)
                        for x, y in pts
                    ],
                    alpha(PAPER, 0.19),
                    1.18,
                    False,
                )
        poly(c, pts, alpha(INK, 0.4), 1.45, False)

    return plate(3800, 910, 0.93, gen)


def breeze(c, t, n=22):
    rng = Random(219)
    for i in range(n):
        vx = rng.uniform(20, 125)
        q = t * 0.84 + i * 27
        x = (rng.uniform(-1152, 1152) + t * vx) % 2304 - 1152
        y = rng.uniform(-432, 434) + 39 * wind(q)
        with tr(c, x, y, 74 + 24 * wind(q * 0.76), vx * 0.008):
            line(c, 0, 4, 0, -35, MILK, 2.8)
            dot(c, 0, 4, 3.9, INK)
            for j in range(-5, 6):
                line(c, 0, -27, j * 4.7, -48 + j * j * 0.56, MILK, 1.8)


def hills(c, t, s, meadow=True, far=False):
    field(c, linear(0, -520, 0, 267, 0xFF99C2B6, MILK, PAPER))
    sunx, suny = (467 if far else 293) - 8 * s, -114 - 12 * sin(t * 0.51)
    with tr(c, sunx, suny):
        ball(c, 224, RED)
        ball(c, 232, alpha(CHERRY, 0.67), 1.7)
        for i in range(3):
            ball(c, 278 + i * 69, alpha(INK, 0.21), 1.2)
        with tr(c, rot=t * 1.1):
            ticks(c, 533, 181, 185, alpha(MILK, 0.5), 2.25)
    for j in range(18):
        y = -386 + (j // 3) * 93 + (j % 3) * 8
        x = 1526 - ((s * 17 + 1903 * (j // 3)) % 3070)
        line(
            c,
            x - 414 + (j % 3) * 52,
            y,
            x + (j % 3) * 78,
            y,
            MILK,
            2 + 4 * (j % 3),
            True,
        )
    for j in range(5):
        with tr(c, -s * (5 + 7 * j), 361 + j * 69 - 159 + 35 * sin(s * 0.33 + j)):
            printplate(c, highland(j))
        if j == 1 and not far:
            # scattered silhouettes of distant specimen pins
            for k in range(5):
                x = 720 - 380 * k - s * 20
                y = 136 + 71 * sin(k * 65)
                line(c, x, y, x, 460, STEEL, 2.8)
                dot(c, x, y, 8, STEEL)
    if meadow:
        for j in range(12):
            x = ((-s * 73 + 226 * j + 137) % 2490) - 1245
            stem(
                c,
                t * 0.63 + j,
                x,
                658,
                0.42 + 0.45 * (1 + sin(j * 2.64)) * 0.49,
                8 * wind(j),
                NIGHT,
                TEAL,
                j % 3,
            )
    dust(c, t, MILK, 197, 3)


def leave(c, t, low, mid, air, voc, pitch):
    s = t - 104
    f = S(104, 106.64, t)
    r = 226 + 960 * f
    x, y, z, a = travel(
        s,
        (0, 0, 0, 0.467, 39),
        (1, 157, -160, 0.57, 70),
        (1.85, 343, -106, 0.39, 115),
        (2.47, 458, -43, 0.294, 141),
        (2.84, 433, -54, 0.267, 219),
        (3.34, 346, -107, 0.263, 268),
        (3.73, 326, -115, 0.248, 283),
        (4.08, 313, -138, 0.198, 338),
        (4.61, 326, -201, 0.121, 409),
        (5.5, 422, -218, 0.074, 443),
        (6.76, 559, -192, 0.024, 418),
        (8.7, 750, -260, 0, 387),
    )
    with tr(c, -96 * s, -2 * s, 0, 1 + 0.08 * wind(s * 0.53)):
        hills(c, t, s * 0.55)
        # A backward glance. Keep the wings clear of the first descending rod.
        turn = S(2.71, 3.21, s) * (1 - S(3.58, 4.08, s))
        b = flap(t, 1.73) * 0.87 * (1 - turn) + turn * (11 + 58 * bump(3.12, 3.46, s))
        moth(
            c,
            t,
            x + 83 * s,
            y,
            z,
            a,
            b,
            16 * sin(t * 5) * (1 - turn),
            16 - 6 * turn,
            shadow=0,
        )
        breeze(c, s)
    if t < 106.12:
        shutter(c, t, 0, 0, r, BLACK, STEEL, GOLD)
    if t >= 106.12:
        # The boundary grows back, leaving a smaller and smaller field of view.
        g = 0.84 * S(106.12, 108.19, t) + 0.16 * S(108.19, 110.66, t)
        cx = 197 * g
        rad = 1330 - 969 * g
        with tr(c, cx, 0):
            shutter(c, t * 0.35, 0, 0, rad, BLACK, STEEL, TEAL)
            if g > 0.001:
                with tr(c):
                    clip(c, 0, 0, rad + 2)
                    for j in range(7):
                        y1 = 1170 - (j + 1) * 140 * g
                        rect(c, (j - 3) * 135 - 9, -y1 - 992, 18, 1473, INK)
                        dot(c, (j - 3) * 135, 481 - y1, 9, RED)
            dust(c, t, CYAN, 88, 0.25)
        x = -1273 + 921 * g
        pin(c, x, 198, -133, 903, 8, RED, INK)
        simulacrum(
            c,
            t,
            x,
            180,
            0.71 - 0.16 * g,
            36 + 20 * bump(107.55, 108.06, t) - 14 * S(108.03, 108.86, t),
            9
            + 57 * bump(107.54, 107.96, t)
            + 54 * S(108.14, 110.55, t)
            + 17 * bump(110.52, 111.62, t),
            -9,
            gaze=(0.89, -0.82),
        )
    departure(c, t, 0 if t < 106.12 else cx, r if t < 106.12 else rad)
    if t > 111.3:
        with tr(c, rot=9):
            rect(c, -1330, 810 - 1691 * S(111.3, 112.18, t), 2660, 1640, PAPER)


def landing(c, s):
    """An organic pin that actually gives under the visitor's weight."""
    touch = S(4.71, 4.95, s) * (1 - S(5.94, 6.13, s))
    bend = (
        24 * touch
        + 10 * bump(4.74, 5.04, s)
        - 22 * bump(5.99, 6.32, s)
        + 8 * bump(6.23, 6.62, s)
    )
    x = 154 + 49 * (5.17 - s) + 7 * wind(s) + 0.6 * bend + 755 * (1 - S(-0.8, 3.84, s))
    y = 58 + 78 * (1 - S(0, 3.65, s)) + bend + 5 * wind(s * 1.36)
    path(c, curve((x - 78, 654), (x - 111, 395, x + 46, y + 170, x, y)), INK, 8)
    for j in range(3):
        with tr(c, x + 6 - 23 * j, y + 231 + 92 * j, -44 if j != 1 else 44):
            feather(c, 184 - 15 * j, 41, NIGHT, TEAL)
    with tr(c, x, y, 6 * sin(s) - 0.2 * bend):
        for j in range(-9, 10):
            with tr(c, rot=12 * j):
                h = 65 + 14 * sin(j * 1.91)
                r = (
                    1 - S(5.99 + 0.014 * (j + 2), 6.27 + 0.019 * (j + 2), s)
                    if 0 <= j <= 5
                    else 1
                )
                line(c, 0, 0, 0, -h, INK, 2.4)
                ellipse(c, 0, -h, 6 * r, 13 * r, INK)
        ball(c, 27, INK)
        ball(c, 20, CHERRY)
        ball(c, 14, RED)
        dot(c, -5, -6, 5, PAPER)
    if s > 5.96:
        for j in range(6):
            a = 12 * j + 6 * sin(s) - 0.2 * bend
            q = max(0, s - 6.038 - j * 0.016)
            if q <= 0:
                continue
            h = 65 + 14 * sin(j * 1.91)
            px = x + sin(a * 0.0174533) * h + q * (155 + j * 23)
            py = y - cos(a * 0.0174533) * h - 165 * q + 31 * wind(q * 2.1 + 0.4 * j) * q
            with tr(c, px, py, a + q * (75 + j * 11)):
                ellipse(c, 0, 0, 5, 12, INK)
                line(c, 0, 0, 0, 29, INK, 1.5)
    return x, y


def openair(c, t, low, mid, air, voc, pitch):
    s = t - 112
    with tr(c, 0, 28 * cos(0.7 * s), 0, 1.14 - 0.076 * wind(s * 0.56)):
        hills(c, t, s * 1.35, far=True)
    x, y, z, a = travel(
        s,
        (0, -930, -162, 0.74, 66),
        (1.8, -96, -59, 0.65, 110),
        (3.24, 237, -177, 0.48, 11),
        (3.88, 158, -229, 0.44, -47),
        (4.56, 36, -55, 0.38, -41),
        (4.80, 6, 0, 0.36, -21),
        (5.68, -48, 3, 0.36, -16),
        (6.14, -52, -16, 0.35, 28),
        (6.53, 62, -150, 0.32, 65),
        (7.23, 273, -95, 0.19, 106),
        (8, 445, -204, 0.15, 72),
    )
    stemx, stemy = landing(c, s)
    hold = S(4.28, 4.81, s) * (1 - S(5.96, 6.42, s))
    x = (x + 171 * S(112, 113.2, t)) * (1 - hold) + (stemx + 8) * hold
    y = y * (1 - hold) + (stemy - 75) * hold
    fold = 11 + 58 * S(4.79, 5.16, s) - 54 * S(5.68, 5.99, s)
    b = (1 - hold) * flap(t, 1.64) * 0.78 + hold * fold
    bank = 15 * wind(t * 1.5) * (1 - hold) + hold * 4
    if hold > 0.82:
        for k in (-1, 1):
            poly(
                c,
                [(x, y), (x + k * 23, y + 41), (stemx + k * 12, stemy - 12)],
                alpha(INK, S(0.82, 1, hold)),
                3,
                False,
            )
    moth(c, t, x, y, z, a, b, bank, 20 + 23 * pitch * (1 - hold))
    breeze(c, 8 + s, 31)
    elsewhere(c, t)
    for j in range(6):
        x = ((j * 518 - 189 * s) % 3020) - 1490
        stem(
            c,
            t * 0.79 + j,
            x,
            726 + 180 * bump(3.52, 6.9, s) * bump(-450, 730, x),
            0.89 + 0.33 * (sin(j * 25) + 1),
            22 * wind(j * 0.53),
            BLACK,
            STEEL,
            (1 + j) % 3,
        )
    if t < 112.34:
        field(c, alpha(PAPER, 1 - S(112, 112.34, t)))


def mesa(c, t, low, mid, air, voc, pitch):
    s = t - 120
    hills(c, t, 10 + s * 0.54, False, True)
    possibility(c, t)
    f = out(120.31, 121.24, t)
    x = 616 + 164 * s
    moth(c, t, x, -204 - s * 65, 0.15, 72, flap(t, 2), 14, 24)
    with tr(c, 0, 814 * (1 - f) + 27 * hit(s - 0.5), 0, 1 + 0.2 * s):
        p = polygon(
            [
                (-1400, 745),
                (-1000, 405),
                (-647, 375),
                (-468, 184),
                (-310, 154),
                (-235, -189),
                (244, -189),
                (326, 85),
                (501, 132),
                (531, 204),
                (1200, 380),
                (1200, 711),
            ]
        )
        path(c, p, BLACK)
        with tr(c):
            c.clipPath(p, True)
            for j in range(51):
                x = j * 28 - 701
                poly(
                    c,
                    [(x, -198), (x + 16, -55), (x * 1.3, 132), (x * 1.39, 445)],
                    alpha(STEEL, 0.48),
                    2 if not j % 3 else 4,
                    False,
                )
        line(c, -236, -189, 244, -189, RED, 6)
        # a promise of a second exit ...
        with tr(c, 0, -34, 0, S(120.96, 121.79, t)):
            rect(c, -63, -93, 126, 216, PAPER)
            rect(c, -76, -106, 152, 242, TEAL, 3)
            rect(c, -55, -85, 110, 198, NIGHT)
            rect(c, -55, -85, 107 * S(121.52, 122.69, t), 198, MILK)
            dot(c, -82, -6, 6, RED)
        mesa_name(c, t)
    if t > 122.6:
        with tr(c, rot=-4):
            rect(c, -1170, -1962 + 1275 * S(122.6, 123.64, t), 2340, 829, RED)
            rect(c, -1170, 1190 - 1220 * S(122.74, 123.77, t), 2340, 1090, RED)
    dust(c, t, MILK, 50, 1)
