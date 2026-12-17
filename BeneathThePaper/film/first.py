"""I. The drawer. Clean, ruled space. The first pin strikes before the strings."""

from math import ceil, cos, floor, sin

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
    TAU,
    TEAL,
    S,
    alpha,
    arc,
    ball,
    bump,
    cross,
    dot,
    field,
    hit,
    label,
    line,
    out,
    polar,
    poly,
    rect,
    ticks,
    tr,
    u,
    wind,
)
from .inscription import drawers, margin, motto, record, triumph
from .instrument import (
    arm,
    bearing,
    burst,
    drawer_tab,
    dust,
    guides,
    instrument,
    lens,
    pin,
    registration,
    shutter,
)


def title(c, t, low, mid, air, voc, pitch):
    field(c, PAPER)
    q = S(0.55, 1.45, t)
    with tr(c, 0, -12 + 300 * S(3.58, 4.27, t), 0, 1.08 - 0.025 * t):
        with tr(c, rot=15 * (1 - q) - 4 * t):
            for i in range(6):
                f = out(0.08 + i * 0.165, 1.56 + i * 0.19, t)
                if f > 0:
                    arc(
                        c,
                        (72 + i * 71) * f,
                        -93,
                        -93 + 360 * f,
                        alpha(INK, 0.55 if i % 2 else 0.29),
                        1.2,
                    )
            for i in range(4):
                with tr(c, rot=90 * i):
                    line(c, 115, 0, 115 + 560 * q, 0, alpha(INK, 0.28), 1)
                    registration(c, 388 * q, 0, INK, 8 * q)
        with tr(c, rot=t * 11):
            arc(c, 309, -75, -75 + 120 * q, RED, 3)
            arc(c, 309, 105, 105 + 120 * q, RED, 3)
            ticks(c, 321, 120, 7 * q, INK, 1.55, 5, 2.6, 0, 360 * q)
        triumph(c, t, q)
        a = -50 + 48 * q + 26 * S(2.5, 4, t)
        f = out(-0.11, 0.34, t)
        ball(c, 56 * (1 + 0.1 * mid) * f, RED)
        ball(c, 62 * f, INK, 2)
        ball(c, 9, INK)
        pin(c, 0, 250 * (f - 1), a, 800 - 622 * q, 8 - 3 * q, RED, cast=62 - 32 * q)
        burst(c, t - 0.67, 0, 0, RED, 23, 0.59)
        with tr(c):
            for sd in (-1, 1):
                x = 802 * sd
                for y in [-416, 416]:
                    registration(c, x, y, INK)
                line(c, x, -380, x, -380 + 247 * q, INK, 1)
                line(c, x, 380, x, 380 - 247 * q, INK, 1)
                for i in range(5):
                    dot(c, x, 206 + i * 25, 3, RED if i == int(t * 4) % 5 else INK)
        dust(c, t, INK, 62)
    ball(c, 1300 * S(3.65, 4, t), INK)


def notation(c, t, low, mid, air, voc, pitch):
    field(c, INK)
    dt = t - 4
    f = S(4, 4.72, t)
    x = -356 + 165 * u(4, 8, t)
    z = 1.98 - 0.73 * f + 1.25 * S(7.1, 8, t)
    with tr(c, x, 20 + 58 * sin(dt * 1.2), -17 + 6 * dt, z):
        f2 = S(7.12, 8, t)
        c.translate(-239 * f2, -146 * f2)
        guides(c, t, CYAN, 96, 0.16)
        instrument(c, t * 1.8, 1.55, PAPER, INK, RED)
        ball(c, 486, PAPER)
        ball(c, 473, INK, 2)
        ticks(c, 465, 180, 8, INK, 1.1)
        for i in range(7):
            ball(c, 135 + i * 44, alpha(BLUE, 0.45), 1)
        ang = 60 - 38 * f + 11 * sin(dt * 2) + 12 * S(5.5, 6.4, t)
        pts = []
        n = 251 * S(4.04, 6.7, t)
        for j in [*range(ceil(n)), n]:
            a = j * 3.6
            r = 405 - 0.755 * j + 14 * sin(a * 0.081) + 5 * cos(a * 0.38)
            pts.append(polar(r, a - 3.6 * n + ang - 90))
        poly(c, pts, RED, 5, False, True)
        lens(c, t, 0.62, 0.15 + voc * 0.67, 0.52 + pitch, -0.45)
        px, py = pts[-1]
        with tr(c, px, py):
            pin(c, 0, 0, 95 - ang, 780, 9, head=GOLD, cast=42)
            arm(c, *polar(166, 5 - ang), 89 - ang, 800, 83, INK, MILK, RED)

        if t > 6.53:
            with tr(c, 344, 155):
                ball(c, 916 * S(6.7, 8.12, t), RED)
                for i in range(3):
                    ball(c, 840 * S(6.8 + 0.1 * i, 8.25, t), INK, 6 + i * 2)
                lens(c, t, 1.06 * S(7.01, 7.89, t), 0.5, 0, 0, GOLD, BLACK)
    record(c, t)
    dust(c, t, PAPER, 86)


def mount(c, t, z=1, dead=False, blank=False, num=19, opening=0):
    # Cream enamel drawer with silk supports, brass corners and evidence slip.
    with tr(c, s=z):
        rect(c, -840, -500, 1680, 1000, INK)
        rect(c, -830, -490, 1660, 980, BONE)
        rect(c, -820, -480, 1640, 960, INK, 2)
        rect(c, -807, -466, 1614, 932, PAPER)
        rect(c, -794, -454, 1588, 908, alpha(INK, 0.6), 1.25)
        for x in [-770, 770]:
            for y in [-431, 431]:
                bearing(c, x, y, 8, INK, PAPER, x * 0.6 + y)
        for side in (-1, 1):
            with tr(c, side * 620, 0):
                line(c, 0, -328, 0, 312, INK, 1.25)
                for i in range(-16, 17):
                    line(c, -6 if i % 4 else -17, i * 20, 10, i * 20, INK, 1.3)
                if not dead:
                    with tr(c, side * 74, -158, 90):
                        label(c, "MM  /  10", 0, 0, 12)
            registration(c, side * 618, 363)
        for i in range(3):
            ball(c, 215 + 80 * i, alpha(INK, 0.22), 1.25)
        cross(c, 0, -6, 426, alpha(INK, 0.32))
        if num == 19 and not dead:
            drawer_tab(c, -667, -338, 1.06, bump(149.47, 149.9, t))
        else:
            label(c, "NO.", -713, -388, 18, INK)
            label(c, "%02d" % num, -709, -327, 57, INK, wt=1.65)
        with tr(c, 611, 371):
            rect(c, -132, -46, 264, 92, PAPER)
            rect(c, -132, -46, 264, 92, INK, 1.8)
            label(c, "L E P I D O P T E R A", 0, -20, 11.5, track=2.4)
            line(c, -120, 0, 120, 0, INK, 1)
            label(c, "IMAGO   /   %02d" % num, 0, 22, 16, wt=1.4)
        if blank:
            return
        if dead:
            moth(c, t, 0, -57, 1.05, 0, 8, style=2, shadow=10, detail=False)
            pin(c, 0, -62, 30, 246, 4, INK, cast=15)
        else:
            b = (
                4
                + 2.3 * wind(2 * t)
                + (17 + 13 * sin(TAU * t * 2)) * bump(12.05, 13.79, t)
                + opening
            )
            moth(c, t, 0, -62, 1.15, 0, b, 2 * sin(t * 3), 4, shadow=18 + b * 0.6)


def specimen(c, t, low, mid, air, voc, pitch):
    field(c, INK)
    f = S(8, 14, t)
    # reveal the instrument's roundel in the eyespot
    z = 1.13 + 9.9 * (1 - u(8, 14.3, t)) ** 2.54
    with tr(c, 349 * S(8.43, 9.28, t) * (1 - S(13.97, 15.11, t)), 0, -19 * (1 - f), z):
        c.translate(-241 * (1 - f), (186 - 5 * wind(t * 2)) * (1 - f))
        mount(c, t)
        if t > 12.36:
            for sd in [-1, 1]:
                h = 1 - out(12.5 + 0.23 * sd, 14.1 + 0.12 * sd, t)
                pin(
                    c,
                    sd * (409 + 219 * h),
                    -198 - 451 * h,
                    sd * 29,
                    274,
                    5,
                    RED,
                    cast=26 + h * 61,
                )
        if t > 13.15:
            f = out(13.69, 15.9, t)
            pin(
                c,
                0,
                -57 - 634 * (1 - f),
                -24 * (1 - f) + 31 * f,
                324,
                5.6,
                RED,
                cast=55 - 25 * f,
            )
    margin(c, t)
    if t > 15.42:
        shutter(c, t, 0, -47, 1190 - 1045 * S(15.42, 16.09, t), NIGHT, STEEL, CYAN)


def examine(c, t, low, mid, air, voc, pitch):
    field(c, PAPER)
    guides(c, t)
    # independent dial and catches, with short ratchet impulses from the shaker
    q = t - 16
    k = floor(q * 2) + S(0.27, 0.48, q % 0.5)
    a = 2 * q + 3.5 * k + 2 * air
    z = 1 + 0.08 * wind(t * 0.9) + 0.45 * bump(19.4, 22.84, t)
    with tr(c, 112 * sin(0.9 * q), -45 + 55 * wind(0.65 * t), -a * 0.5, z):
        instrument(c, a * 0.8, 1.18, INK, PAPER, TEAL)
        for i in range(4):
            with tr(c, rot=a + 90 * i + 32):
                s = 505 - 115 * S(18 + i * 0.5, 18.25 + i * 0.5, t) + air * 37
                line(c, 0, -s, 0, -149, INK, 4)
                poly(c, [(0, -105), (-9, -167), (9, -167)], RED)
                arm(c, 0, -s, 0, 1000, 90)
                for j in [-18, 18]:
                    line(c, j, -s + 6, j, -s + 136, INK, 3)
        b = (
            8
            + 5 * wind(t * 1.8)
            + 30 * bump(18.2, 19.92, t)
            + 55 * bump(21.62, 22.22, t)
            + 26 * bump(22.3, 22.98, t)
        )
        moth(c, t, 0, -37, 1, 12 * sin(q * 0.65), b, 7 * wind(2 * t), 12, shadow=25)
        pin(c, 0, -38, 30 + 18 * sin((t - 16) * 2), 246, 5, RED, cast=19)
    dust(c, t)
    r = 145 + 1100 * S(16, 17.84, t)
    if r < 1200:
        shutter(c, t, 0, -47, r, NIGHT, STEEL, CYAN, -a)
    motto(c, t)


def cabinet(c, t, low, mid, air, voc, pitch):
    field(c, BLACK)
    f = S(23.65, 28.54, t)
    stop = S(28, 30, t)
    # Dolly past the faces of a bank of drawers. The other side of the pull
    # is raked towards a vanishing point. Nineteen slides out of this plane.
    rake = S(24.19, 26.65, t) * (1 - S(27.38, 29.43, t))
    z = 1.135 / (1 + 2.83 * f)
    with tr(c, -251 * rake, -98 * rake - 39 * stop, -7 * rake + 2.5 * sin(f * TAU), z):
        if rake:
            c.concat(
                sk.Matrix.MakeAll(
                    1,
                    0.13 * rake,
                    0,
                    -0.027 * rake,
                    1,
                    0,
                    0.000065 * rake,
                    -0.000020 * rake,
                    1,
                )
            )
        for j in range(-2, 3):
            for i in range(-2, 4):
                if i == j == 0:
                    continue
                x, y = 1752 * i, 1060 * j
                if (
                    abs(x * z) > 1100 + 920 * z + 1040 * rake
                    or abs(y * z) > 622 + 540 * z + 760 * rake
                ):
                    continue
                delay = (abs(i) + abs(j)) * 0.085
                fall = S(28.10 + delay, 29.43 + delay, t)
                with tr(c, x, y + 454 * fall, 4 * fall, 1 - 0.59 * fall):
                    mount(c, t, 1, True, num=19 + i + 6 * j)
                    rect(
                        c,
                        -843,
                        -503,
                        1686,
                        1006,
                        alpha(BLACK, min(1, fall + rake * (0.04 + 0.055 * (i + 2)))),
                    )
        with tr(c, 0, -102 * rake, 0, 1 + 0.17 * rake + 0.12 * stop):
            # Lit lip, dark drawer side and dovetail strips.
            depth = 182 * rake
            if depth > 0:
                for side in (-1, 1):
                    x = side * 836
                    poly(
                        c,
                        [
                            (x, -490),
                            (x + depth, -490 + depth),
                            (x + depth, 492 + depth),
                            (x, 492),
                        ],
                        INK,
                    )
                poly(
                    c,
                    [
                        (-837, 490),
                        (837, 490),
                        (837 + depth, 490 + depth),
                        (-837 + depth, 490 + depth),
                    ],
                    STEEL,
                )
                for k in (0.21, 0.78):
                    line(
                        c,
                        -837 + k * depth,
                        490 + k * depth,
                        835 + k * depth,
                        490 + k * depth,
                        BONE,
                        4,
                    )
            mount(c, t, blank=True)
            pin(c, 0, -62, 31 + 87 * S(28.4, 29.65, t), 310, 6, RED, cast=28)
            twitch = bump(26.43, 26.83, t)
            rise = S(28.60, 29.69, t)
            press = bump(28.19, 28.82, t)
            b = (
                6
                + 2 * wind(t * 3)
                + 19 * twitch
                + 54 * press
                + rise * flap(t, 1.84) * 0.84
            )
            moth(
                c,
                t,
                -176 * rise,
                -62 + 55 * press - 194 * rise,
                1.13 + 0.42 * rise,
                9 * twitch - 18 * press + 49 * rise,
                b,
                3 + 14 * press - 14 * rise,
                9 + 21 * rise,
                shadow=13 + 104 * rise,
            )
    if t >= 29.52:
        q = S(29.62, 30.05, t)
        field(c, alpha(BLACK, q))
        dot(c, 0, 0, 7 * q + 7 * hit(t - 30.5), RED)
        if t >= 30.45:
            for i in range(3):
                ball(c, 254 * S(30.5 + 0.125 * i, 31.27, t), [CYAN, MILK, RED][i], 3)
    drawers(c, t)
