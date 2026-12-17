"""Coda. Nothing outside can be kept. Nothing inside can leave."""

from functools import lru_cache
from math import atan2, cos, exp, floor, pi, sin, sqrt
from random import Random

from .creature import flap, moth, wings
from .echo import closing, ecstatic, multiplication, shadow
from .etch import (
    BLACK,
    BLUE,
    CHERRY,
    GOLD,
    INK,
    MILK,
    NIGHT,
    ORANGE,
    PAPER,
    RED,
    RUST,
    SUN,
    TAU,
    TEAL,
    S,
    alpha,
    arc,
    ball,
    bump,
    clip,
    curve,
    d,
    dot,
    ellipse,
    field,
    hole,
    line,
    linear,
    mix,
    out,
    path,
    plate,
    polygon,
    printplate,
    radial,
    rect,
    slide,
    ticks,
    tr,
    u,
    wind,
)
from .instrument import bearing, burst, dust, lens, pin, registration
from .mirror import simulacrum, wired
from .outside import highland, stem


@lru_cache(None)
def die(col):
    def gen(c):
        rect(c, -225, -171, 450, 342, col)
        rect(c, -216, -162, 432, 324, BLACK, 5)
        rect(c, -207, -152, 414, 304, BLACK, 1.7)
        for x in (-193, 193):
            for y in (-139, 139):
                bearing(c, x, y, 7, INK, PAPER)
        ball(c, 137, INK, 2)
        ticks(c, 130, 80, 7, INK, 1)
        for x in [-174, 174]:
            line(c, x, -103, x, 103, INK, 2)
        simulacrum(c, 0, 0, -16, 0.336, 0)
        pin(c, 0, -22, 28, 146, 3.8, RED, INK, 21)

    return plate(456, 350, 1.75, gen)


def propagate(c, t, low, mid, air, voc, pitch):
    s = t - 153
    field(c, BLACK)
    # Curved bank of drawers, running backwards around the spindle
    zoom = 2.91 * exp(-0.81 * s) + 0.57 + 0.027 * low
    with tr(c, 0, 0, 16 * sin(s * 1.68), zoom):
        for j in range(-4, 5):
            if abs(j * 345 * zoom) > 1130 + 450 * zoom:
                continue
            center = -s * 1.95 + 0.22 * sin(s * 3 + j * 0.72)
            for i in range(floor(center) - 7, floor(center) + 9):
                phi = (i - center) * 0.247
                if abs(phi) > 1.565:
                    continue
                l = cos(phi)
                xx = 1905 * sin(phi)
                yy = j * 356 * (0.71 + 0.29 * l)
                if abs(xx * zoom) > 1280 + 300 * zoom:
                    continue
                v = j - 2 * i
                xflip = cos(pi * S(153.61 + 0.077 * v, 154.28 + 0.077 * v, t))
                col = (
                    [PAPER, 0xFF8AB9B4, 0xFFC6D8C6][(i + j) % 3]
                    if xflip > 0
                    else [RED, GOLD, ORANGE][(i + j) % 3]
                )
                with tr(
                    c,
                    xx,
                    yy,
                    -j * 3 * sin(phi),
                    l * (0.7 + 0.3 * l),
                    (0.71 + 0.29 * l) * max(0.001, abs(xflip)),
                ):
                    printplate(c, die(col))
                    if xflip < 0:
                        ball(c, 94, BLACK)
                        ball(c, 89, col, 3)
                        lens(c, t, 0.25, 0.4, wind(t + j), 0.33, col)
    if t < 153.41:
        field(c, alpha(BLACK, 1 - S(153, 153.32, t)))
    if s > 3.1:
        r = S(156.19, 157, t)
        ball(c, 1221 * r, BLACK)
        lens(c, t, 1.1 * r, 0.81, 0, 0, RED)
    multiplication(c, t)


def fantastic(c, t, low, mid, air, voc, pitch):
    s = t - 157
    field(c, radial(0, 0, 1170, CHERRY, NIGHT, BLACK))
    # Each radius is a feather, an iris spoke and a gear tooth at different scales.
    z = (
        1.42
        - 0.61 * S(157, 158.19, t)
        + 0.153 * low
        + 0.06 * sin(2.75 * s)
        + 0.44 * S(159.5, 161, t)
    )
    with tr(c, 0, 0, -17 * s, z):
        for i in range(40):
            with tr(c, rot=i * 9 - 4 * s):
                path(
                    c,
                    curve((0, 0), (-134, -823), (0, -1650), (134, -823), ()),
                    NIGHT if i % 2 else BLUE,
                )
                line(c, 0, -474, 0, -1666, TEAL, 3)
        # Two wreaths of wing plates sweep in opposite directions.
        for layer in [0, 1]:
            n = 17 if layer == 0 else 13
            q = S(157 + 0.16 * layer, 157.82 + 0.28 * layer, t)
            b = 55 * cos(s * 3.14 + layer * 1.1) * q
            drift = s * (38 if layer else -13)
            radius = (372 if not layer else 243) + 1220 * (1 - q) + 25 * sin(s * TAU)
            with tr(c, rot=drift):
                for i in range(n):
                    with tr(c, rot=i * 360 / n):
                        with tr(
                            c,
                            0,
                            -radius,
                            -59 + b * 0.25,
                            0.98 if not layer else 0.77,
                            0.62,
                        ):
                            if not layer:
                                with tr(c, 236, 55):
                                    printplate(c, wired())
                            else:
                                tile, x, y = wings(True, 0)
                                with tr(c, x, y):
                                    printplate(c, tile)
                ball(c, radius + 53, BLACK)
                ball(c, radius + 47, ORANGE, 4)
                ball(c, radius + 37, TEAL, 5)
                ticks(c, radius + 29, 156, 22, PAPER, 2.4, 4, 1.8)
        with tr(c, rot=38 * s):
            for i in range(12):
                with tr(c, rot=i * 30):
                    pin(c, 0, -80, 0, 165 + 17 * sin(s * TAU), 6.5, GOLD, MILK)
        q = S(157, 157.8, t)
        lens(c, t, 1.1 - 0.61 * q + 0.09 * low, voc, 0, 0, RED)
    if s > 2.4:
        for k in range(4):
            burst(
                c,
                (s - 2.48 - 0.25 * k) * 1.31,
                0,
                0,
                GOLD if k % 2 == 0 else MILK,
                31,
                2.23,
                seed=k + 72,
            )
    if s > 3.35:
        q = S(160.35, 161.26, t)
        ball(c, 530 * q, SUN)
        ball(c, 476 * q, RED)
    ecstatic(c, t)


def small(c, x, y, z, a, b, col):
    with tr(c, x, y, a, z):
        for side in (-1, 1):
            with tr(c, 0, 0, 0, side * b, 1):
                path(c, smallwing(), col)
        ellipse(c, 0, 0, 1.1, 5, col)


@lru_cache(None)
def smallwing():
    return curve(
        (0, 0),
        (3, -6, 11, -10, 16, -8),
        (16, -1, 13, 2, 8, 2),
        (10, 5, 6, 9, 3, 10),
        (2, 5),
        (0, 2),
        (),
    )


@lru_cache(None)
def fragments():
    rng = Random(942)
    return [
        (
            rng.uniform(-1, 1),
            rng.uniform(-1, 1),
            rng.random(),
            rng.uniform(0.42, 1.52),
            rng.random(),
        )
        for _ in range(355)
    ]


def eclipse(c, t, low, mid, air, voc, pitch):
    s = t - 161
    f = S(161, 168.5, t)
    sundown = 10 + 181 * S(161.8, 166.9, t)
    sky = linear(
        0, -540, 0, 540, mix(RED, BLACK, f), mix(ORANGE, CHERRY, f), mix(GOLD, RED, f)
    )
    field(c, sky)
    with tr(c, 0, sundown):
        r = 418 + 11 * low + 67 * f
        ball(c, r + 12, alpha(MILK, 0.77), 2)
        ball(c, r, linear(0, -420, 0, 362, SUN, 0xFFFFD480, ORANGE))
        for i in range(26):
            w = sqrt(max(0, r * r - (172 + i * 11) ** 2))
            line(c, -w, 172 + i * 11, w, 172 + i * 11, alpha(RED, 0.37), 1.7 + i * 0.27)
        for i in range(3):
            ball(c, r + 60 + 78 * i, alpha(MILK, 0.59 - i * 0.15), 1.45)
        with tr(c, rot=-5 * s):
            ticks(c, r + 331, 216, 164, alpha(CHERRY, 0.36), 2.1)
        # The black disc is the head of the collecting pin.
        g = S(164.7, 168.46, t)
        if g:
            dot(c, 586 * (1 - g), -668 * (1 - g), 1065 * g, BLACK)
    for j in range(3):
        with tr(c, -17 * s * (1 + j), 651 + 85 * j + 130 * f):
            printplate(c, highland(j + 2), 1, [RUST, INK, BLACK][j])
    for i in range(8):
        x = -1108 + i * 334
        stem(
            c,
            t * 0.42 + i,
            x,
            833,
            1.25 + 0.39 * sin(i * 1.56) - 0.14 * f,
            12 * wind(i),
            BLACK,
            CHERRY,
            i % 3,
        )
    x = 155 * sin(s * 1.25) - 29
    y = -33 + 88 * sin(s * 2.3 - 0.5) - 39 * s
    # The living moth beats once more. Its image comes apart in the wind.
    if s < 4.73:
        with tr(c):
            if s > 0.75:
                edge = -688 + 1300 * S(161.69, 165.18, t)
                e = [
                    (edge + 28 * wind(i * 72.53) + 12 * cos(i * 141), i * 6)
                    for i in range(-110, 111)
                ]
                c.clipPath(polygon([*e, (1500, 682), (1500, -700)]), True)
            a = 13 + 14 * wind(s)
            height = 1.01 - 0.12 * s
            b = flap(t, 0.72) * 0.66
            moth(c, t, x, y, height, a, b, 12 * sin(s * 4), -16, style=0, tint=INK)
            if s < 2.34:
                with tr(c):
                    # Shadow of the approaching eclipse moves across the scales.
                    clip(
                        c,
                        x - 141 * S(162.14, 163.34, t),
                        y,
                        715 * (1 - S(162.14, 163.34, t)),
                    )
                    moth(c, t, x, y, height * 0.998, a, b, 12 * sin(s * 4), -16)
    for i, (dx, dy, off, scale, k) in enumerate(fragments()):
        life = s - (0.87 + k * 3.32)
        if life < 0:
            continue
        w = S(0, 1.5, life)
        fx = -362 + 824 * k + 147 * dx
        fy = 184 * dy - 69 - 109 * k
        a = atan2(dy, dx) + 0.72 * life + 0.62 * wind(i * 0.7 + life * 0.37)
        r = (253 + 674 * off) * (1 - 0.71 * S(166.7, 168.75, t))
        xx = slide(fx + 258 * life, r * cos(a) * 1.39, w) + 33 * sin(
            4 * life + off * 33
        )
        yy = slide(fy - life * 106, r * sin(a) * 0.76, w) + 47 * sin(
            life * 3 + off * 19
        )
        z = (
            scale
            * (0.42 + off * 0.95)
            * out(0, 0.42, life)
            * (1 - S(167.09 + 0.74 * off, 168.89, t))
        )
        col = BLACK if i % 9 else RED
        if t > 165.6:
            col = mix(col, GOLD if i % 3 else RED, S(165.6, 167, t))
        if z > 0.018:
            small(c, xx, yy, z, a / d + 90, 0.1 + 0.88 * abs(cos(life * 6 + i)), col)
    if s > 6.45:
        field(c, alpha(BLACK, S(167.45, 168.79, t)))
        ball(c, 8 + 48 * S(167.93, 168.92, t), RED)
        ball(c, 10, BLACK)
    shadow(c, t)


def answer(c, t, low, mid, air, voc, pitch):
    s = t - 169
    # The last two vocal pickups are separated by precisely two seconds.
    # No end title over the small second response.
    field(c, BLACK)
    r = 56 + 1417 * out(169.03, 169.73, t)
    ball(c, r, PAPER)
    if s >= 0:
        with tr(c, 0, 0, 0, 1 + 0.184 * S(169.27, 172.64, t)):
            ball(c, 56, RED)
            ball(c, 62, INK, 2)
            for j in range(3):
                q = S(169.2 + 0.18 * j, 170.38 + 0.15 * j, t)
                arc(c, 166 + 89 * j, -90, -90 + 360 * q, alpha(INK, 0.33), 1.3)
            for side in [-1, 1]:
                for y in [-417, 417]:
                    registration(c, 802 * side, y, alpha(INK, S(169.4, 170, t)))
            dust(c, t, INK, 65)
            g = out(169.38, 170.38, t)
            pin(c, 0, 0, 24 + 25 * (1 - g), 231 * g, 5 * g + 0.001, RED, INK, 39 * g)
            dot(c, 0, 0, 10, INK)
            if t > 170.9:
                # Two tiny wings grow from the steel itself.
                f = out(171.14, 172.16, t)
                with tr(c, 93.95, -211.03, 24):
                    b = (
                        78
                        - 62 * bump(171.24, 172.16, t)
                        - 71 * bump(172.14, 172.93, t)
                        - 57 * bump(173.26, 173.89, t)
                        - 25 * S(173.69, 174.57, t)
                    )
                    simulacrum(c, t, 0, 0, 0.39 * f, 0, b, 6 * wind(2 * t))
        if s > 1.31:
            q = u(170.31, 172.11, t)
            moth(
                c,
                t,
                -1525 + 3120 * q,
                329 - 648 * q,
                1.22,
                66,
                flap(t, 1.32),
                0,
                21,
                tint=alpha(INK, 0.15),
                detail=False,
            )
    closing(c, t)
    if t > 173.93:
        q = S(173.93, 175.48, t)
        with tr(c):
            hole(c, 0, 0, 1220 * (1 - q) + 0.02)
            field(c, BLACK)
    if s > 6.48:
        field(c, BLACK)
