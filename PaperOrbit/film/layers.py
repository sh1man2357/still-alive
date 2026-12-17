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
    if take == "examine":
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
    elif take == "escapement":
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
                    0,
                    0,
                    GOLD if k % 2 == 0 else MILK,
                    31,
                    2.23,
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
