"""The chart and the accident. In the furnace the individual sorts come loose."""

from .etch import (
    BLACK,
    BLUE,
    CHERRY,
    CYAN,
    GOLD,
    INK,
    MILK,
    ORANGE,
    PAPER,
    RED,
    STEEL,
    SUN,
    TEAL,
    S,
    alpha,
    ball,
    curve,
    dot,
    hit,
    line,
    out,
    path,
    pi,
    polar,
    poly,
    rect,
    sin,
    ticks,
    tr,
    trace,
    u,
)
from .inscription import pair, tickline
from .instrument import bearing, pin, registration
from .punch import say, settype


def chart(c, t, dx, z):
    # Lightly bleach the portion of the graph where a moving-iron pen holds position.
    if t >= 59.56:
        return

    if t < 55.81:
        x = -232 - 57 * (t - 52)
        with tr(c, x, -202, 0, 1 / z**0.6):
            rect(c, -471, -87, 942, 174, alpha(PAPER, 0.78))
            settype(c, t, 51.94, "I'm not even", 0, -6, 89, INK, "r", 813)
            for sign in (-1, 1):
                registration(c, sign * 452, 0, STEEL, 8)
        with tr(c, 157 - (t - 53.25) * 160, 208):
            factor = 1 + 0.11 * hit(t - 53.19)
            rect(c, -411, -77, 822, 170, alpha(PAPER, 0.71))
            settype(
                c, t, 53.09, "angry.", 0, -2, 130 * factor, CHERRY, "i", 741, track=4
            )
            line(c, -389, 79, -389 + 773 * S(53.23, 54.09, t), 79, CHERRY, 4)
    else:
        # The italic and the literal reading are registered on opposite sides of zero.
        with tr(c, -195 - 205 * S(56, 59.12, t), -211):
            rect(c, -394, -72, 788, 141, PAPER)
            settype(c, t, 55.89, "I'm being so", 0, -7, 72, INK, "r", 726)
        x = 114 - 59 * (t - 57)
        with tr(c, x, 224):
            rect(c, -562, -76, 1124, 166, alpha(PAPER, 0.89))
            settype(c, t, 56.92, "sincere", -52, -7, 96, CHERRY, "i", 465, 1)
            settype(c, t, 57.74, "right now.", 6, -5, 76, INK, "r", 505, 0)


def fragment(c, t, s, x, y, h, a, cut="i", hot=GOLD, spread=1):
    # Each glyph keeps its own moment of inertia. A diode on the 'i' drops with its stem.
    def fall(j, n):
        w = (j * 17 % 11) / 11
        q = u(a + 0.48 * w, a + 1.31 + 0.38 * w, t)
        return (
            (j - n * 0.5) * q * 64 * spread,
            q * q * 840 - 116 * sin(q * pi),
            q * 201 * sin(j * 1.67 + 8),
            1 - 0.63 * q * q,
        )

    say(c, s, x, y, h, hot, cut, 1370, edge=(BLACK, 19), shake=fall)


def heartbreak(c, t):
    # Piston and type separate in opposite directions. The crack begins in "heart".
    if not 60.73 < t < 75.51:
        return
    if t < 67.85:
        with tr(c, -514 - 23 * S(62.1, 64.12, t), -13, 0):
            if t < 64.1:
                with tr(c, 0, -54):
                    # Torn enamel edge. The pulse wheel is physically keyed to this jaw.
                    lip = [
                        (-630, -294),
                        (217, -294),
                        (248, -230),
                        (308, -230),
                        (378, -164),
                        (378, 198),
                        (334, 198),
                        (274, 275),
                        (-311, 275),
                        (-365, 218),
                        (-616, 218),
                    ]
                    poly(c, lip, INK)
                    poly(c, lip, BLACK, 8)
                    with tr(c, 0, 0, 0, 0.965, 0.946):
                        poly(c, lip, RED, 2)
                    for xx, yy in [(327, 153), (327, -145), (-345, -249), (-345, 175)]:
                        bearing(c, xx, yy, 14, CHERRY, PAPER, 88 * t)
                    tickline(c, -297, -204, 588, S(60.98, 63.67, t), PAPER)
                    settype(c, t, 60.93, "Even though", 0, -104, 68, PAPER, "r", 579)
                    settype(c, t, 62.27, "you broke", 0, 2, 79, PAPER, "r", 569)
                    settype(c, t, 62.91, "my heart", 0, 132, 96, SUN, "i", 551)
                    q = S(63.56, 64.08, t)
                    if q:
                        p = curve(
                            (102, 288),
                            (66, 199),
                            (112, 172),
                            (24, 110),
                            (72, 60),
                            (-63, -79),
                            (-26, -147),
                            (-111, -354),
                        )
                        trace(c, p, RED, 7, q)
            else:
                q = 1 - S(66.97, 67.84, t)
                with tr(c, s=max(0.0001, q)):
                    ball(c, 374, BLACK)
                    ball(c, 348, CHERRY, 3)
                    with tr(c, rot=15 * t):
                        ticks(c, 359, 96, 16, RED, 2.4, 4)
                    settype(c, t, 64.05, "and", 0, -165, 73, MILK)
                    settype(c, t, 64.35, "killed", 0, -7, 123, ORANGE, "b", 528)
                    settype(c, t, 64.68, "me.", 0, 142, 112, MILK, "i", 489)
                    dot(c, 0, 252, 9, RED)
    if 67.74 < t < 71.83:
        # The first words ride up with the fragments. Then the lead itself falls.
        with tr(c, 0, -330 - 432 * S(69.51, 70.21, t)):
            rect(c, -624, -90, 1248, 180, alpha(BLACK, 0.96))
            settype(c, t, 67.87, "And tore me to", 0, -6, 95, MILK, "r", 1110)
        y = 279
        if t < 69.72:
            settype(c, t, 68.84, "pieces.", 0, y, 168, SUN, "i", 1006, edge=(BLACK, 19))
        else:
            fragment(c, t, "pieces.", 0, y, 168, 69.73, hot=SUN)
    if t >= 71.8:
        if t < 73.52:
            with tr(c, -525, -160 + 47 * sin(t), -7):
                rect(c, -403, -192, 778, 401, alpha(BLACK, 0.53))
                tickline(c, -279, -157, 560, S(71.9, 73.45, t), GOLD)
                settype(c, t, 71.87, "And threw", 0, -60, 87, PAPER, "r", 634)
                settype(c, t, 72.67, "every piece", 0, 84, 94, GOLD, "i", 650)
        else:
            with tr(c, 379 + 97 * S(73.45, 74.13, t), -231 - 65 * S(74.38, 75.5, t), 3):
                if t < 75.34:
                    settype(
                        c,
                        t,
                        73.58,
                        "into a",
                        0,
                        -72,
                        90,
                        PAPER,
                        "r",
                        584,
                        edge=(BLACK, 7),
                    )
                if t < 75.0:
                    settype(
                        c,
                        t,
                        74.2,
                        "fire.",
                        0,
                        117,
                        186,
                        SUN,
                        "i",
                        651,
                        edge=(BLACK, 10),
                    )
                else:
                    fragment(c, t, "fire.", 0, 117, 186, 75, hot=ORANGE, spread=0.67)


def burning(c, t):
    # Dissolve the last even baseline. The ash keeps ascending after the voice stops.
    def line_of_type(a, s, y, h, cut, ink, b):
        if t < a - 0.1:
            return

        def drift(j, n):
            r = 1 - out(a - 0.09 + j / n * 0.15, a + 0.07 + j / n * 0.15, t)
            k = S(b + 0.14 * sin(2 * j), b + 0.68 + 0.16 * sin(2 * j), t)
            return (
                6 * k * j,
                42 * r - 482 * k + 3.2 * sin(j * 0.56 + t * 5),
                -32 * k * sin(j),
                1 - r,
            )

        say(c, s, 0, y, h, ink, cut, 1496, shake=drift)

    if 76.75 < t < 82.62:
        with tr(c, 0, -373 - 373 * (1 - out(76.75, 77.07, t))):
            # a carbon silhouette for the inverted plate
            path(
                c,
                curve(
                    (-1333, -460),
                    (1333, -460),
                    (1333, 337),
                    (621, 149, -619, 149, -1333, 337),
                    (),
                ),
                alpha(BLACK, 0.94),
            )

            for j in (-1, 1):
                dot(c, j * 855, -25, 11, GOLD)
                dot(c, j * 855, -25, 25, RED, 2)
            if t < 80.31:
                line_of_type(76.89, "As they burned", -66, 86, "r", PAPER, 79.86)
                line_of_type(78.5, "it hurt because", 66, 98, "i", GOLD, 79.97)
            else:
                line_of_type(80.32, "I was so happy", -78, 89, "r", PAPER, 81.96)
                line_of_type(81.26, "for you!", 83, 115, "i", SUN, 82.12)


def points(c, t):
    if 82.39 <= t < 86.4:
        # Gold construction line. Its locating pins are the plotted data.
        with tr(c, 0, -382 + 11 * sin(t * 2)):
            rect(c, -1290, -210, 2580, 333, alpha(BLACK, 0.87))
            line(c, -1050, 123, 1050, 123, GOLD, 2)
            y = 89
            line(c, -652, y, 652, y, TEAL, 2)
            for j in range(13):
                dot(c, (-6 + j) * 108, y, 6, GOLD if t > 82.48 + j * 0.145 else BLUE)
            dot(c, -648 + 1296 * S(82.48, 84.39, t), y, 13, GOLD, 2)
            if t < 84.4:
                settype(
                    c,
                    t,
                    82.47,
                    "Now these points of data",
                    0,
                    -7,
                    80,
                    MILK,
                    "r",
                    1436,
                    edge=(BLACK, 8),
                    tempo=0.48,
                )
            else:
                settype(
                    c,
                    t,
                    84.45,
                    "make a",
                    -420,
                    -4,
                    78,
                    PAPER,
                    "r",
                    376,
                    edge=(BLACK, 7),
                )
                settype(
                    c,
                    t,
                    84.94,
                    "beautiful line.",
                    234,
                    -11,
                    93,
                    GOLD,
                    "i",
                    788,
                    edge=(BLACK, 7),
                )
    if 86.4 <= t < 90.41:
        a = 86.47 if t < 88.41 else 88.45
        with tr(c, 0, 387 + 12 * sin(t * 2), 3 - 6 * S(87, 91, t), 0.91):
            rect(c, -1310, -117, 2620, 237, INK)
            for k in [-1, 1]:
                line(c, -1310, k * 104, 1310, k * 104, TEAL, 2)
                for i in range(35):
                    dot(c, (i - 17) * 67 - (t * 275) % 67, k * 83, 6, CYAN)
            settype(
                c,
                t,
                a,
                "And we're out of" if a < 87 else "we're releasing",
                -262,
                -5,
                75,
                MILK,
                "r",
                778,
            )
            settype(
                c,
                t,
                a + 0.99,
                "beta," if a < 87 else "on time.",
                420,
                -9,
                92,
                GOLD,
                "i",
                466,
            )
    if 90.41 <= t < 96:
        # A four-letter signature. A lowercase a is milled out of a run of capitals.
        with tr(c, -545, -15, 0, 0.93):
            q = out(90.36, 90.77, t)
            if q <= 0:
                return
            with tr(c, s=q):
                ball(c, 414, BLACK)
                ball(c, 406, GOLD, 3)
                ball(c, 389, TEAL, 2)
                ball(c, 353, BLUE, 2)
                with tr(c, rot=t * 19):
                    ticks(c, 389, 84, 9, PAPER, 1.5)
                    for a in range(0, 360, 90):
                        bearing(c, *polar(370, a), 14, RED, MILK)
                if t < 92.4:
                    settype(c, t, 90.44, "So I'm", 0, -183, 78, MILK, "r", 450)
                    settype(c, t, 90.97, "GLaD", 0, -35, 139, GOLD, "b", 567, track=6)
                    settype(c, t, 91.61, "I got burned.", 0, 138, 70, PAPER, "i", 559)
                elif t < 94.4:
                    settype(c, t, 92.47, "Think of all", 0, -160, 75, PAPER, "r", 557)
                    settype(c, t, 93.13, "the things", 0, -42, 75, PAPER, "r", 565)
                    settype(c, t, 93.62, "we learned", 0, 101, 87, GOLD, "i", 576)
                else:
                    settype(c, t, 94.44, "For", 0, -166, 107, GOLD, "b")
                    settype(c, t, 94.72, "the people", 0, -19, 73, PAPER, "r", 594)
                    settype(c, t, 95.28, "who are", 0, 111, 75, PAPER, "r", 560)
                pin(c, 0, 243, 77, 112, 4, RED, metal=PAPER)
    if 95.96 < t < 98.14:
        g = out(95.9, 96.3, t) * (1 - S(97.21, 97.78, t))
        with tr(c, 0, 352 + (1 - g) * 534, -4 + 2 * sin(t)):
            rect(c, -600, -122, 1200, 250, BLACK)
            rect(c, -600, -122, 1200, 250, GOLD, 4)
            for k in (-1, 1):
                bearing(c, 562 * k, 0, 17, RED, MILK)
                line(c, 560 * k, -104, -560 * k, -104, CYAN, 1.5)
            pair(c, t, 96, -8, -7, 1, PAPER, GOLD)
