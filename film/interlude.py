"""The failed transfer and its consolation prize."""

from math import cos, pi, sin

from .creature import flap, moth
from .etch import (
    BLACK,
    CHERRY,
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
    curve,
    dot,
    ellipse,
    field,
    hit,
    label,
    line,
    out,
    path,
    poly,
    rect,
    ticks,
    tr,
    wind,
)
from .fault import wick
from .instrument import bearing, burst, dust, guides, instrument, pin, seal
from .mirror import simulacrum


def transfer(c, t, low, mid, air, voc, pitch):
    s = t - 124
    field(c, RED)
    guides(c, t, CHERRY, 128, 0.34)
    dust(c, t, INK, 90)
    y = -1060 * (1 - out(124, 124.47, t))
    with tr(c, 0, y + 37 * hit(s - 0.52), -5 + 4 * sin(s * 0.8), 1 + 0.17 * s):
        rect(c, -646, -304, 1342, 680, alpha(INK, 0.42))
        rect(c, -670, -334, 1340, 668, PAPER)
        rect(c, -651, -314, 1302, 628, INK, 3)
        rect(c, -640, -302, 1280, 604, INK, 1)
        for j in [-1, 1]:
            for i in range(12):
                dot(c, 670 * j, -286 + i * 52, 13, RED)
        line(c, -639, -172, 639, -172, INK, 4)
        label(c, "TRANSFER", -586, -239, 52, INK, 0, 5, 1.7, 1)
        label(c, "FORM 19-B", 583, -237, 22, INK, 1, 4, 1.6)
        line(c, -198, -171, -198, 301, INK, 2)
        for i, txt in enumerate(["DESTINATION", "PROBABILITY"]):
            label(c, txt, -595, -114 + i * 243, 19, INK, 0, 4)
        for j in range(7):
            line(c, -196, -115 + 57 * j, 636, -115 + 57 * j, alpha(TEAL, 0.6), 1)
        line(c, -640, 67, -196, 67, INK, 2)
        poly(c, [(-559, 7), (-500, -17), (-456, -67), (-364, -67), (-321, -16), (-267, 7)], BLACK)
        label(c, "0.00 %", -402, 221, 44, INK, wt=1.71)
        moth(c, t, 196, 41, 0.46, -5, 10, style=2)
        if t > 124.69:
            with tr(c, 183, 22, -13, 1 + 0.52 * hit(t - 124.69, 22)):
                rect(c, -354, -88, 708, 176, alpha(PAPER, 0.9))
                rect(c, -355, -90, 710, 180, RED, 10)
                rect(c, -367, -102, 734, 204, RED, 2)
                label(c, "DENIED", 0, 0, 91, RED, wt=2.55, track=5.1, ratio=1.02)
        seal(c, t - 125.51, -403, 50, 155, "HA", CHERRY)
        seal(c, t - 125.762, 437, 117, 161, "HA", CHERRY)
    if t >= 126.49:
        with tr(c, 0, 0, -8 * (1 - out(126.51, 126.94, t))):
            f = out(126.49, 126.76, t)
            x = 1078 * (1 - f)
            rect(c, -1178 - x, -830, 1178, 1660, BLACK)
            rect(c, x, -830, 1178, 1660, BLACK)
            if t >= 126.69:
                instrument(c, -s * 3, 1.32, STEEL, INK, TEAL)
                ball(c, 449, PAPER)
                ball(c, 433, INK, 3)
                ticks(c, 416, 140, 13, INK, 2, 5, 2)
                arc(c, 378, 194, 331, RED, 13)
                label(c, "P R O B A B I L I T Y", 0, -202, 17, INK, track=1.6)
                label(c, "0", -87, 4, 261, BLACK, wt=2.45, ratio=0.96)
                if t >= 126.79:
                    with tr(c, 171, 9, 0, 1 + 0.6 * hit(t - 126.79, 16)):
                        line(c, -74, 102, 74, -102, RED, 38)
                        dot(c, -52, -52, 35, RED, 21)
                        dot(c, 52, 52, 35, RED, 21)
                pin(c, 0, 204, 72 + 13 * sin(t * 22) * hit(t - 126.71, 3), 256, 5, RED, cast=17)
                dot(c, 0, 204, 14, INK)
                burst(c, (s - 2.7) * 1.7, 0, 0, RED, 49, 1.37)


def platter(c, y, r, depth, color, edge, t, teeth=False):
    ry = r * 0.215
    with tr(c, 0, y):
        ellipse(c, 0, depth, r, ry, INK)
        rect(c, -r, 0, 2 * r, depth, INK)
        ellipse(c, 0, depth - 6, r - 5, ry, color)
        rect(c, 5 - r, 0, 2 * r - 10, depth - 6, color)
        if teeth:
            for j in range(34):
                a = (j * pi / 34 + t * 1.2) % pi
                w = sin(a) * r * 0.06
                x = cos(a) * (r - 6)
                yy = sin(a) * ry
                rect(c, x - w / 2, yy - 4, w + 2, depth - 3, edge)
                line(c, x - w / 2, yy, x - w / 2, yy + depth - 5, INK, 1.6)
        ellipse(c, 0, 0, r, ry, edge)
        ellipse(c, 0, 0, r, ry, INK, 5)
        ellipse(c, 0, 0, r - 14, ry - 6, color, 4)


def icing(c, x, y, r):
    with tr(c, x, y, 0, r / 32):
        q = curve(
            (-32, 2), (-32, -18, -2, -16, -7, -40), (27, -32, 46, -2, 24, 9), (4, 20, -27, 20, -32, 2)
        )
        path(c, q, MILK)
        path(c, q, INK, 2.6)
        for j in range(3):
            a = 9 * j - 7
            path(c, curve((a - 5, 13), (a + 25, -5, -7, -15, -7, -34)), CHERRY, 1.4)


def cake(c, t, low, mid, air, voc, pitch):
    s = t - 128
    field(c, PAPER)
    z = 1.45 - 0.51 * S(128, 129.74, t) + 0.7 * S(132.09, 134.61, t)
    with tr(c, 0, 102 + 235 * S(132.1, 134.44, t), -3 + 3 * S(128, 130, t), z):
        ball(c, 502, RED)
        ball(c, 514, RED, 2)
        with tr(c, rot=t * 3):
            ticks(c, 601, 168, 74, CHERRY, 1.7, 7, 1.9)
        for j in [-1, 1]:
            pin(c, j * 664, 304, 7 * j, 689, 8, RED, INK, 57)
            with tr(c, j * 664, 304):
                for i in range(4):
                    ellipse(c, 0, 0, 95 + 22 * i, 9 + 7 * i, INK, 1.5)
        platter(c, 293, 266, 28, NIGHT, MILK, s, True)
        path(
            c,
            curve(
                (-68, 103),
                (-7, 247, -142, 276, -200, 292),
                (-79, 341, 134, 321, 200, 292),
                (116, 258, 23, 214, 68, 103),
            ),
            INK,
        )
        for y in (189, 203, 216):
            ellipse(c, 0, y, 69, 15, GOLD, 4)
        platter(c, 99, 424, 43, NIGHT, MILK, s, True)
        # A gateau assembled with the same tools as the machine.
        for i in range(3):
            drop = 1 - out(127.98 + 0.37 * i, 128.67 + 0.37 * i, t)
            yy = 25 - i * 113 - 918 * drop
            platter(c, yy, 351, 86, 0xFF51252A, BLACK, s * 0.6, True)
            platter(c, yy - 24, 360, 33, MILK, INK, t, False)
            for j in range(19):
                a = (j * pi / 19 + s * 0.38) % pi
                x, y = 350 * cos(a), yy + 77 * sin(a)
                if i == 1:
                    bearing(c, x, y + 35, 6 + 12 * sin(a), RED, GOLD, a * 140)
                else:
                    ellipse(c, x, y - 2, 13 * sin(a) + 1, 15 + 9 * cos(j * 2), MILK)
        yy = -241 - 1162 * (1 - out(128.95, 129.83, t))
        platter(c, yy, 365, 32, 0xFF522730, MILK, s, True)
        with tr(c, 0, yy):
            for j in range(3):
                ellipse(c, 0, 0, 267 - 44 * j, 55 - 9 * j, CHERRY, 2)
            for j in range(15):
                a = j * TAU / 15 + s * 0.45
                x, y = 311 * cos(a), 67 * sin(a)
                icing(c, x, y, 29 + 5 * sin(a))
                dot(c, x, y - 37, 16, INK)
                dot(c, x, y - 37, 14, RED)
                dot(c, x - 5, y - 43, 4, MILK)
            g = out(129.56, 130.49, t)
            with tr(c, 0, 0, 0, 1, g):
                rect(c, -17, -163, 34, 167, INK)
                for j in range(8):
                    with tr(c, 0, -18 - 18 * j):
                        poly(c, [(-13, 0), (13, -10), (13, -1), (-13, 9)], MILK)
                ellipse(c, 0, 0, 18, 6, INK)
                dot(c, 0, -169, 16, INK)
                line(c, 0, -163, 0, -186, INK, 4)
                if s > 2.35:
                    with tr(c, 0, -185, 7 * wind(t * 4), 0.62 + 0.12 * mid):
                        wick(c, t * 2, 45, 113 + 39 * mid, GOLD, MILK)
                        ellipse(c, 0, -32, 15, 38, MILK)
            if t > 132.2:
                f = S(132.23, 134.28, t)
                simulacrum(
                    c,
                    t,
                    1235 - 1112 * f,
                    -192 - 28 * sin(s * 3),
                    (0.37 + 0.035 * low) * S(132.23, 132.91, t),
                    -62 + 19 * f,
                    flap(t, 2) * 0.85,
                )
    dust(c, t, INK, 90)
    if s > 6.29:
        for j in range(12):
            x = j * 161 - 967
            rect(c, x, -560, 164, 1150 * S(134.33 + 0.18 * (j % 3), 134.93, t), BLACK)
