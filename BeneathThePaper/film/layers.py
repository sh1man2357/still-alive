"""The overlay is drawn in premultiplied paper colour. Times in song coordinates."""

import json
from pathlib import Path

from .etch import (
    BLACK,
    CYAN,
    GOLD,
    INK,
    MILK,
    RED,
    STEEL,
    S,
    alpha,
    ball,
    dot,
    field,
    hit,
)
from .inscription import chorus_one, drawers
from .instrument import shutter
from .pressure import points

CUTS = json.loads(
    (Path(__file__).resolve().parent.parent / "space" / "cuts.json").read_text()
)


def layer(c, t, low, mid, air, voc, pitch):
    take = next((key for a, b, key in CUTS if a <= t < b), None)
    if not take:
        return False
    c.clear(0)
    if take == "printworks":
        from .etch import CHERRY, PAPER, SUN, TEAL, hole, line, rect, ticks, tr
        from .first import title
        from .inscription import settype
        from .instrument import burst

        if t < 2.94:
            plunge = S(1.84, 2.97, t)
            r = 1450 * plunge**2.34 + 87 * S(0.6, 1.83, t)
            with tr(c):
                if r > 0:
                    hole(c, 0, 0, r)
                with tr(c, 0, 0, -9 * plunge, 1 + 0.57 * plunge):
                    title(c, t, low, mid, air, voc, pitch)
            if r > 0:
                ball(c, r + 4, CHERRY, 8)
                ball(c, r + 16, INK, 2)
                ticks(c, r + 31, 114, 8, INK, 1.4, 6)
                burst(c, t - 1.38, 0, 0, CHERRY, 44, 0.88)
        if t > 3.8:
            with tr(
                c,
                0,
                -326 - 410 * (1 - S(3.76, 4.1, t)) - 420 * S(7.21, 7.69, t),
                -2.4 + 2.4 * S(4, 6, t),
            ):
                rect(c, -742, -86, 1484, 177, alpha(BLACK, 0.91))
                for k in [-1, 1]:
                    line(c, -732, k * 78, 732, k * 78, GOLD, 2)
                    dot(c, k * 694, 0, 10, RED)
                    dot(c, k * 694, 0, 17, GOLD, 2)
                settype(
                    c, t, 3.92, "I'm making", -332, -4, 83, MILK, "r", 552, tempo=0.34
                )
                settype(
                    c, t, 4.75, "a note here:", 300, -4, 83, SUN, "i", 586, tempo=0.34
                )
        if 6.04 < t < 7.24:
            for k in (-1, 1):
                burst(c, t - 6.04, 703 * k, 40, GOLD, 52, 1.33)
        if t > 7.45:
            # The last round sort is the registration point of the next plate.
            dot(c, 0, 0, 1242 * S(7.56, 8.01, t), INK)
    elif take == "examine":
        from .etch import NIGHT
        from .inscription import motto

        r = 145 + 1100 * S(16, 17.84, t)
        if r < 1200:
            shutter(c, t, 0, -47, r, NIGHT, STEEL, CYAN, 0)
        motto(c, t)
    elif take == "door":
        from .etch import PAPER, TEAL
        from .inscription import gate_words, revolutions
        from .instrument import burst

        s = t - 31
        for i, when in enumerate([2.76, 2.98, 7.43, 7.54]):
            burst(c, s - when, 650 * (-1) ** i, 0, GOLD if not i % 2 else CYAN, 40, 0.6)
        if s < 0.69:
            shutter(c, t, 0, 0, 195 + 980 * (1 - (1 - s / 0.69) ** 3), BLACK, TEAL, RED)
        if t > 38.45:
            dot(c, 985, 0, 2332 * S(38.45, 39.14, t), PAPER)
            revolutions(c, t)
        else:
            gate_words(c, t)
    elif take == "clock":
        from .inscription import revolutions

        revolutions(c, t)
        chorus_one(c, t)
    elif take == "cabinet":
        if t > 29.52:
            q = S(29.62, 30.05, t)
            field(c, alpha(BLACK, q))
            dot(c, 0, 0, 7 * q + 7 * hit(t - 30.5), RED)
            if t >= 30.45:
                for i in range(3):
                    ball(
                        c, 254 * S(30.5 + 0.125 * i, 31.27, t), [CYAN, MILK, RED][i], 3
                    )
        drawers(c, t)
    elif take == "pursuit":
        chorus_one(c, t)
    elif take == "fracture":
        from .fault import embers, falling_dial, furnace
        from .instrument import burst
        from .pressure import heartbreak

        if t >= 69:
            furnace(c, t, S(69.25, 75.32, t))
        if 64.36 < t < 65.63:
            burst(c, (t - 64.36) * 0.84, 274, 24, GOLD, 122, 1.55)
        falling_dial(c, t)
        heartbreak(c, t)
        if t >= 67:
            embers(c, t, S(67, 72, t), 2)
    elif take == "metamorph":
        from .fault import embers
        from .pressure import burning

        if t < 76.56:
            from .etch import SUN
            from .instrument import burst

            burst(c, (t - 75.5) * 0.85, 0, 385, SUN, 108, 1.12)
        if t < 82.4:
            embers(c, t, 0.86 * (1 - S(80.6, 82.4, t)), 2.5)
            burning(c, t)
        points(c, t)
    elif take == "plot":
        from .etch import BLUE, rect, tr
        from .fault import embers

        if t < 84.8:
            embers(c, t, 1 - S(83, 84.8, t), 2)
        if t > 86.2:
            with tr(c, 0, 1392 * (1 - S(86.22, 87.09, t)), 9, -1, 1):
                rect(c, -1630, -850, 3260, 1830, BLUE)
                for i in range(66):
                    dot(c, i * 42 - 1320, -812, 11, INK)
        points(c, t)
    elif take == "assemble":
        points(c, t)
    elif take == "room":
        from .away import departure
        from .etch import PAPER, rect, tr

        s = t - 104
        q = S(2.60, 4.39, s)
        cx = 222 * q
        rad = 226 + 1142 * S(0, 2.47, s) - 1024 * q
        from .etch import bump, sin

        cz = (
            1690
            - 893 * S(0, 2.71, s)
            + 1251 * q
            - 57 * bump(2.55, 2.92, s)
            + 23 * sin(0.99 * s)
        )
        # Back lip of the sleeve is 243.5 units behind the front datum.
        rad *= 8 * (38 / 300) * cz / (cz + 243.5)
        departure(c, t, cx, 0 if s > 4.4 else rad)
        if t > 111.3:
            with tr(c, rot=9):
                rect(c, -1330, 810 - 1691 * S(111.3, 112.18, t), 2660, 1640, PAPER)
    elif take == "meadow":
        from .away import elsewhere
        from .etch import PAPER
        from .outside import breeze

        breeze(c, 8 + t - 112, 31)
        elsewhere(c, t)
        if t < 112.34:
            field(c, alpha(PAPER, 1 - S(112, 112.34, t)))
    elif take == "cake":
        from .away import plate, ticker
        from .etch import rect

        plate(c, t)
        if t > 134.29:
            for j in range(12):
                rect(
                    c,
                    j * 161 - 967,
                    -560,
                    164,
                    1150 * S(134.33 + 0.18 * (j % 3), 134.93, t),
                    BLACK,
                )
        ticker(c, t)
    elif take == "keys":
        from .away import ticker, window

        if t < 135.4:
            field(c, alpha(BLACK, 1 - S(135, 135.34, t)))
        ticker(c, t)
        window(c, t)
    elif take == "word":
        from .reversal import tickets

        tickets(c, t)
    elif take == "pinned":
        from .echo import testimony
        from .instrument import burst

        burst(c, t - 148.29, 0, -28, RED, 65, 0.82)
        if t > 152:
            ball(c, 1152 * S(152.31, 153, t), BLACK)
        testimony(c, t)
    elif take == "archive":
        from .echo import ecstatic, multiplication

        if t < 153.41:
            field(c, alpha(BLACK, 1 - S(153, 153.32, t)))
        if t < 157.9:
            multiplication(c, t)
        else:
            ecstatic(c, t)
    elif take == "bank":
        from .echo import multiplication
        from .instrument import lens

        if t < 153.41:
            field(c, alpha(BLACK, 1 - S(153, 153.32, t)))
        if t > 156.1:
            r = S(156.19, 157, t)
            ball(c, 1221 * r, BLACK)
            lens(c, t, 1.1 * r, 0.81, 0, 0, RED)
        multiplication(c, t)
    elif take == "rosette":
        from .echo import ecstatic
        from .etch import SUN
        from .instrument import burst

        if t > 159.4:
            for k in range(4):
                burst(
                    c,
                    (t - 159.48 - 0.25 * k) * 1.31,
                    (-1 if k % 2 else 1) * 761,
                    -78 * (1 if k % 2 == 0 else -1),
                    GOLD if k % 2 == 0 else MILK,
                    25,
                    1.04,
                    seed=72 + k,
                )
        if t > 160.35:
            q = S(160.35, 161.26, t)
            ball(c, 530 * q, SUN)
            ball(c, 476 * q, RED)
        ecstatic(c, t)
    elif take == "lemniscate":
        if t > 103:
            shutter(c, t, 0, 0, 1165 - 939 * S(103, 104, t), BLACK, STEEL, GOLD)
        points(c, t)
    else:
        raise ValueError(take)
    return True
