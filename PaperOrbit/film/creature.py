"""A fictitious saturniid. Two pairs of independently hinged engraved wings."""

from functools import lru_cache
from math import atan2, cos, pi, sin
from random import Random

import skia as sk

from .etch import (
    BLACK,
    BLUE,
    BONE,
    CHERRY,
    CYAN,
    GOLD,
    INK,
    MILK,
    NIGHT,
    ORANGE,
    PAPER,
    RED,
    STEEL,
    SUN,
    TAU,
    TEAL,
    alpha,
    arc,
    ball,
    curve,
    d,
    dot,
    ellipse,
    field,
    line,
    linear,
    lines,
    path,
    plate,
    printplate,
    radial,
    ticks,
    tr,
    wind,
)


def ocellus(c, x, y, r, col, light, tint, large=False):
    with tr(c, x, y, -17, r / 60):
        ball(c, 66, col)
        ball(c, 58, light, 2)
        ball(c, 50, tint)
        ticks(c, 49, 64, 7, col, 1, 8, 1.6)
        ball(c, 38, col)
        ball(c, 34, light)
        dot(c, 7, -4, 28, col)
        dot(c, 17, -10, 9, light)
        if large:
            dot(c, -1, 9, 3, light)
            arc(c, 71, 184, 331, light, 3)
            arc(c, 77, 192, 315, col, 2)


def forewing(c):
    p = curve(
        (4, -28),
        (32, -87, 110, -176, 205, -214),
        (289, -249, 378, -250, 428, -236),
        (450, -227, 439, -201, 421, -178),
        (401, -153, 430, -138, 390, -97),
        (372, -74, 393, -62, 350, -31),
        (328, -13, 343, 6, 298, 23),
        (276, 31, 270, 67, 219, 70),
        (163, 94, 87, 62, 6, 12),
        (),
    )
    return p


def hindwing(c):
    return curve(
        (5, 1),
        (88, -39, 241, -47, 297, -11),
        (324, -3, 298, 37, 288, 49),
        (263, 78, 286, 95, 245, 117),
        (200, 143, 263, 152, 179, 191),
        (142, 211, 124, 185, 112, 234),
        (99, 291, 148, 369, 100, 392),
        (67, 392, 74, 346, 82, 290),
        (94, 195, 51, 211, 50, 167),
        (16, 156, 39, 124, 16, 105),
        (4, 91, -4, 47, 5, 1),
        (),
    )


def draw_wing(c, fore, style):
    rng = Random(761 if fore else 18)
    p = forewing(c) if fore else hindwing(c)
    ink, lt, hot, mid, dark, vein = [
        (0xFF211923, MILK, 0xFFFF9D32, 0xFFFF4117, 0xFFA71820, 0xFF5D1720),
        (BLACK, MILK, 0xFFB9ECE1, TEAL, BLUE, NIGHT),
        (0xFF18242C, MILK, MILK, 0xFFDDCDA7, STEEL, INK),
        (BLACK, SUN, 0xFFFFCE49, ORANGE, RED, CHERRY),
        (CYAN, PAPER, NIGHT, BLACK, BLUE, TEAL),
    ][style]
    root = (1, -17) if fore else (0, 0)
    # broad light stripe, scalloped margins and a second contour
    path(c, p, ink, 5)
    with tr(c):
        c.clipPath(p, True)
        field(
            c,
            linear(20, 40, 351, -190, ink, dark, mid, hot, mid)
            if fore
            else radial(61, 37, 249, dark, mid, hot, mid, dark),
        )
        if fore:
            rim = curve(
                (0, -193),
                (231, -229, 307, -256, 452, -195),
                (472, 26),
                (171, 109),
                (171, 72),
                (328, 21, 272, -24, 326, -77),
                (353, -116, 318, -173, 231, -186),
                (138, -183, 91, -135, 20, -99),
                (),
            )
            band = curve(
                (143, -162),
                (250, -219, 376, -179, 365, -91),
                (365, -31, 271, 88, 152, 89),
            )
            feath = curve(
                (3, -36),
                (134, -172, 174, -208, 266, -195),
                (156, -174, 83, -71, 5, -24),
                (),
            )
            ends = [
                (390, -241),
                (433, -217),
                (407, -154),
                (394, -105),
                (367, -59),
                (341, -21),
                (297, 24),
                (248, 59),
                (178, 74),
            ]
            dots1 = [
                (404, -214, 18, 6, -20),
                (385, -192, 15, 7, -17),
                (380, -158, 12, 6, -11),
                (379, -128, 16, 8, -5),
                (359, -84, 15, 6, 11),
                (335, -45, 19, 7, 20),
                (302, -12, 13, 6, 30),
                (278, 17, 13, 6, 45),
                (245, 38, 11, 5, 62),
                (210, 54, 8, 4, 68),
            ]
            spot = (215, -99, 46)
        else:
            rim = curve(
                (-10, 105),
                (36, 113, 93, 176, 161, 145),
                (229, 119, 214, 42, 306, 0),
                (365, 0),
                (281, 444),
                (-5, 386),
                (),
            )
            band = curve(
                (7, 101), (158, 222, 219, 122, 251, 75), (272, 49, 298, 24, 324, 17)
            )
            feath = curve(
                (2, 6), (38, 98, 72, 189, 112, 203), (76, 150, 69, 61, 2, 6), ()
            )
            ends = [
                (277, 6),
                (292, 47),
                (258, 108),
                (213, 159),
                (167, 197),
                (110, 247),
                (74, 197),
                (44, 161),
                (19, 117),
            ]
            dots1 = [
                (276, 46, 12, 7, 23),
                (247, 87, 14, 9, 30),
                (212, 139, 16, 8, 52),
                (167, 173, 15, 9, 68),
                (138, 178, 10, 6, 81),
                (90, 179, 11, 5, 93),
                (54, 148, 9, 5, 102),
            ]
            spot = (134, 89, 54)
        path(c, feath, alpha(hot, 0.52))
        path(c, band, alpha(vein, 0.5), 45)
        path(c, band, hot, 30)
        path(c, band, mid, 20)
        path(c, rim, ink)
        path(c, band, ink, 8)
        # elongated scale tracts following radial folding lines
        nests = [[], [], [], []]
        for i in range(2200 if fore else 1430):
            x = rng.uniform(2, 450 if fore else 308)
            y = rng.uniform(-245, 78) if fore else rng.uniform(-42, 211)
            a = atan2(y - root[1], x) + rng.gauss(0, 0.065)
            r = rng.uniform(3, 35)
            nests[i % 4].extend([(x, y), (x + r * cos(a), y + r * sin(a))])
        for j, g in enumerate(nests):
            lines(c, g, alpha([lt, ink, lt, ink][j], 0.24), [0.7, 0.9, 0.5, 0.5][j])
        for i, (x, y) in enumerate(ends):
            a = (x * 0.52, y * 0.2 + root[1] - 24 if fore else y * 0.38 + 4)
            b = (x * 0.7, y * 0.82 - 4) if fore else (x * 0.79, y * 0.65)
            q = curve(root, (*a, *b, x, y))
            path(c, q, alpha(hot, 0.61), 6)
            path(c, q, vein, 2.6)
            if i in (2, 4, 6):
                path(c, q, ink, 1.1)
        if fore:
            q = curve(
                (5, -19),
                (99, -104, 179, -165, 270, -150),
                (296, -135, 285, -86, 237, -63),
                (179, -35, 98, -25, 5, -19),
            )
            path(c, q, vein, 4)
            for j in range(3):
                q = curve(
                    (20, -19 + j * 9),
                    (120, -87 + j * 37, 167, -39 + j * 38, 260, -40 + j * 32),
                )
                path(c, q, alpha(ink, 0.67), 2.5)
        else:
            q = curve((73, 155), (108, 223, 76, 310, 94, 383))
            path(c, q, hot, 11)
            path(c, q, mid, 6)
            ellipse(c, 100, 360, 11, 28, hot)
            ellipse(c, 100, 359, 6, 19, mid)
        for i, (x, y, w, h, a) in enumerate(dots1):
            with tr(c, x, y, a):
                ellipse(c, 0, 0, w, h, lt if i % 3 != 1 else hot)
                ellipse(c, w + 11, 0, 4, 3, mid if i % 3 != 1 else lt)
                ellipse(c, -w - 8, 1, 2.2, 2, lt)
        ocellus(c, *spot, ink, lt, hot, True)
        # speckles on distal margins
        for j in range(220):
            x = rng.uniform(18, 432 if fore else 293)
            y = rng.uniform(-239, 60) if fore else rng.uniform(0, 198)
            dot(c, x, y, rng.uniform(0.35, 1.9), alpha(lt, rng.uniform(0.12, 0.8)))
        path(c, p, ink, 11)
        path(c, p, lt, 3)
    path(c, p, ink, 1.5)


@lru_cache(None)
def wings(fore, style):
    x, y, w, h = (224, -83, 462, 347) if fore else (155, 173, 330, 462)

    def part(c):
        c.translate(-x, -y)
        draw_wing(c, fore, style)

    return plate(w, h, 3 if style == 0 else 1.75, part), x, y


def bodyplate(c):
    rng = Random(71)
    for side in (-1, 1):
        with tr(c, 0, 0, 0, side, 1):
            for i in range(3):
                path(
                    c,
                    curve(
                        (3, -26 + 14 * i),
                        (37, -37 + 21 * i),
                        (44 + 11 * i, -61 + 55 * i),
                        (71, -74 + 61 * i),
                    ),
                    INK,
                    3,
                )
    ellipse(c, 0, 48, 18, 85, BLACK)
    for j in range(11):
        y = 24 + j * 9
        w = 17 - (j / 11) ** 2 * 8
        ellipse(c, 0, y, w, 12, ORANGE if j in (1, 5) else BONE)
        ellipse(c, 0, y - 3, w, 12, INK)
        ellipse(c, -0.38 * w, y + 4, 2, 1.4, MILK)
    ellipse(c, 0, -10, 27, 51, BLACK)
    for i in range(530):
        x = rng.gauss(0, 10)
        y = rng.uniform(-48, 24)
        line(
            c,
            x,
            y,
            x * 1.27,
            y + rng.uniform(3, 19),
            rng.choice(
                (
                    alpha(GOLD, 0.46),
                    INK,
                    alpha(PAPER, 0.44),
                    RED if abs(x) > 18 else BLACK,
                )
            ),
            rng.uniform(0.4, 1.7),
        )
    ellipse(c, 0, -53, 19, 20, INK)
    for side in [-1, 1]:
        dot(c, 15 * side, -55, 8, BLACK)
        dot(c, 15 * side - 2, -58, 3, MILK)
    ellipse(c, 0, -38, 13, 5, GOLD)


body = lru_cache(None)(lambda: plate(172, 303, 3.2, bodyplate))


def feelers(c, t, col):
    for sd in (-1, 1):
        a = wind(t * 2 + sd) * 9
        with tr(c, 0, -56, 2 * sin(t * 5), sd, 1):
            p = curve((6, 0), (30, -94, 71 + a, -120, 107 + a, -112))
            path(c, p, col, 2.6)
            strands = []
            for j in range(29):
                f = 0.21 + 0.027 * j
                h = sin(f * pi) ** 0.7 * 12
                x = (
                    6 * (1 - f) ** 3
                    + 90 * f * (1 - f) ** 2
                    + 3 * (71 + a) * f * f * (1 - f)
                    + (107 + a) * f**3
                )
                y = -282 * f * (1 - f) ** 2 - 360 * f * f * (1 - f) - 112 * f**3
                strands.extend(
                    [(x - h * 0.64, y - h * 1.1), (x + h * 1.3, y + 0.48 * h)]
                )
            lines(c, strands, col, 1.55)
            dot(c, 107 + a, -112, 3.5, col)


def flap(t, f=1, offset=0):
    return 38 - 41 * cos(TAU * t * f + offset) + 7 * sin(TAU * t * f * 2 + 2 * offset)


def moth(
    c,
    t,
    x=0,
    y=0,
    size=1,
    rot=0,
    beat=0,
    bank=0,
    pitch=0,
    style=0,
    shadow=0,
    tint=None,
    detail=True,
    split=0,
):
    """Pinhole projection of the four laminae, pitched and banked in 3-space.
    beat is the dihedral in degrees. Shadows are a second, oblique projection."""
    if size <= 0:
        return
    if shadow:
        moth(
            c,
            t,
            x + shadow * 0.42,
            y + shadow,
            size,
            rot,
            beat,
            bank,
            pitch,
            style,
            0,
            alpha(BLACK, 0.21),
            False,
            split,
        )
    with tr(c, x, y, rot, size):
        for front in (False, True):
            plate0, cx, cy = wings(front, style)
            w, h = plate0[1:]
            for side in [-1, 1] if bank > 0 else [1, -1]:
                q = (
                    beat + (0 if front else -8 * sin(beat * d * 1.8)) + side * bank
                ) * d
                twist = (
                    split * (1 if front else -1)
                    + (0.55 if front else 3) * sin(beat * d * 2)
                ) * d
                dst = []
                src = [
                    (-w / 2, -h / 2),
                    (w / 2, -h / 2),
                    (w / 2, h / 2),
                    (-w / 2, h / 2),
                ]
                for i, j in src:
                    X = i + cx
                    Y = j + cy
                    X, Y = (
                        X * cos(twist) + Y * sin(twist),
                        Y * cos(twist) - X * sin(twist),
                    )
                    Z = X * sin(q)
                    X = X * side * cos(q)
                    Y, Z = (
                        Y * cos(pitch * d) - Z * sin(pitch * d),
                        Z * cos(pitch * d) + Y * sin(pitch * d),
                    )
                    zoom = 1740 / (1740 - Z)
                    dst.append((X * zoom, Y * zoom))
                m = sk.Matrix()
                if not m.setPolyToPoly(src, dst) or abs(cos(q)) < 0.003:
                    continue
                with tr(c):
                    c.concat(m)
                    printplate(c, plate0, 1, tint)
                    if tint == None and abs(q) > 0.38 and size > 0.28:
                        printplate(c, plate0, 0.20 * (1 - cos(q)), BLACK)
        with tr(c, 0, 0, 0, 1, 0.3 + 0.7 * cos(d * pitch)):
            printplate(c, body(), 1, tint)
            if detail and size > 0.165:
                feelers(c, t, tint if tint != None else BLACK)
