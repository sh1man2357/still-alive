"""Print the companion one-sheet directly from the engraved components."""

import argparse
from math import pi, sin
from pathlib import Path

import skia as sk
from PIL import Image

from film.creature import moth
from film.etch import (
    BLACK,
    CHERRY,
    CYAN,
    GOLD,
    INK,
    MILK,
    NIGHT,
    PAPER,
    RED,
    TEAL,
    Rect,
    alpha,
    ball,
    dot,
    field,
    label,
    line,
    poly,
    rect,
    ticks,
    tr,
)
from film.instrument import drawer_tab, pin, registration
from film.mirror import simulacrum
from film.press import Press
from film.punch import say


def plate(c, w, h, zoom, *, wide=False):
    # Two flywheels share a pivot. Match the living and brass wings to the
    # opening spread, with the paths crossing the spine between them.
    for sign in (-1, 1):
        left = sign < 0
        tint = INK if left else CYAN
        rim = RED if left else GOLD
        with tr(c):
            c.clipRect(Rect(-w if left else 0, -h, w, h * 2))
            field(c, PAPER if left else NIGHT)
            with tr(c, sign * w * 0.543, 0):
                r = w * 0.48
                ball(c, r * 0.98, MILK if left else INK)
                for i in range(1, 11):
                    ball(c, r * i * 0.11, alpha(tint, 0.26), 1.15)
                for f, lw in [(0.95, 1.2), (1.012, 2.5), (1.029, 1.1), (1.19, 1.1)]:
                    ball(c, r * f, alpha(tint, 0.68), lw)
                ticks(c, r, 192, r * 0.036, tint, 1.3, 8, 2.8)
                ticks(c, r * 1.146, 72, r * 0.024, rim, 1.7, 6)
                line(c, -w * 0.53, 0, w * 0.53, 0, alpha(tint, 0.73), 1.1)
                for k in range(12):
                    with tr(c, rot=k * 30):
                        dot(c, 0, -r * 0.902, 3.1 if k % 3 == 0 else 1.9, rim)
                        line(c, 0, -r * 0.86, 0, -r * 0.78, alpha(tint, 0.55), 1.4)
            line(c, sign * 8, -h, sign * 8, h, tint, 1)
            for i in range(-18, 19):
                line(
                    c,
                    sign * 8,
                    i * 23,
                    sign * (19 if i % 5 == 0 else 13),
                    i * 23,
                    tint,
                    1.5,
                )
    line(c, 0, -h, 0, h, INK, 3)
    R = w * 0.94
    S = w * (0.385 if wide else 0.416)
    for sign in (-1, 1):

        def path_at(t):
            return sign * R * sin(t), S * sin(2 * t)

        loop = [path_at(i * pi / 500) for i in range(501)]
        track = RED if sign < 0 else CYAN
        for col, width in [
            (alpha(BLACK, 0.48), 20),
            (INK, 17),
            (PAPER if sign < 0 else TEAL, 13),
            (track, 10),
            (GOLD if sign < 0 else MILK, 2.4),
        ]:
            poly(c, loop, col, width, False, True)
        for i in range(1, 19):
            x, y = path_at(i * pi / 19)
            dot(c, x, y, 5.7, INK)
            dot(c, x, y, 3.9, GOLD if sign < 0 else MILK)
        for a in (0.82, 2.32):
            x, y = path_at(a)
            with tr(c, x, y):
                ball(c, 13.3, INK)
                ball(c, 10, track)
                ball(c, 5.5, INK)
                ball(c, 2, MILK)
    moth(c, 1, -w * 0.537, 2, zoom, 12, 9, -12, 4, shadow=13)
    simulacrum(c, 1, w * 0.552, -3, zoom * 0.97, -12, 8, 5, gaze=(-0.59, -0.08))
    with tr(c):
        ball(c, 40, INK)
        ball(c, 35, MILK)
        ball(c, 33, INK)
        ball(c, 29, RED)
        dot(c, -7, -7, 7, MILK)
        ball(c, 45, alpha(RED, 0.8), 1.5)
    if not wide:
        for sign in (-1, 1):
            col = INK if sign < 0 else MILK
            label(
                c,
                "FIG. 19" + ("A" if sign < 0 else "B"),
                sign * 435,
                387,
                14,
                col,
                track=3.1,
            )
            line(c, sign * 366, 366, sign * 504, 366, col, 1.9)
            say(
                c,
                "For" if sign < 0 else "On",
                sign * 435,
                328,
                46,
                col,
                "r" if sign < 0 else "i",
                128,
            )
        label(c, "01:39", 438, -359, 17, MILK, track=3)
        drawer_tab(c, -457, -354, 0.59)


def wide_jacket(c):
    with tr(c, 0, -57):
        plate(c, 642, 304, 0.511, wide=True)
    rect(c, -642, 230, 642, 140, PAPER)
    rect(c, 0, 230, 642, 140, NIGHT)
    for sd, ink in [(-1, INK), (1, MILK)]:
        line(c, sd * 11, 230, sd * 645, 230, ink, 2)
        registration(c, sd * 553, 294, ink, 15)
        say(
            c,
            "Still" if sd < 0 else "Alive",
            sd * 211,
            296,
            88,
            ink,
            "r" if sd < 0 else "i",
            361,
            track=2,
        )
    pin(c, 0, 346, 0, 78, 6.5, RED, INK, 6)
    drawer_tab(c, -574, -301, 0.45)


def jacket(c):
    field(c, PAPER)
    rect(c, -600, -807, 1200, 1614, INK, 2)
    rect(c, -591, -798, 1182, 1596, INK, 1)
    for sd in [-1, 1]:
        for y in [-759, 756]:
            registration(c, sd * 551, y, INK, 12)
        line(c, sd * 551, -695, sd * 551, 676, alpha(INK, 0.43), 1)
    label(c, "A   S O N G   F R O M   P O R T A L", 0, -754, 16, INK, track=1.2)
    line(c, -505, -702, 505, -702, INK, 2.6)
    say(c, "Still", -248, -595, 138, INK, "r", 407, track=5)
    say(c, "Alive", 258, -596, 146, CHERRY, "i", 447, track=2)
    dot(c, -30, -595, 23, RED)
    dot(c, -30, -595, 9, INK)
    with tr(c, -30, -595):
        ticks(c, 35, 29, 4, INK, 1.1)
    label(
        c, "T H E     T Y P E     S P E C I M E N", 0, -464, 17, RED, wt=1.7, track=1.82
    )
    with tr(c, 0, 40):
        plate(c, 548, 446, 0.453)
    rect(c, -548, -406, 1096, 892, INK, 2.4)
    line(c, -505, 534, 505, 534, INK, 2.6)
    for side in [-1, 1]:
        label(
            c,
            "WORDS + MUSIC" if side < 0 else "VOICE",
            243 * side,
            604,
            13,
            RED,
            track=5.1,
        )
        label(
            c,
            "JONATHAN COULTON" if side < 0 else "ELLEN MCLAIN",
            243 * side,
            656,
            22,
            INK,
            track=3.2,
            wt=1.72,
        )
    line(c, 0, 585, 0, 673, INK, 1.4)
    line(c, -505, 710, 505, 710, INK, 1.4)
    label(
        c,
        "PAPER ORBIT     /     LYRIC EDITION     /     48 FPS",
        0,
        754,
        13,
        INK,
        track=3.3,
    )


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out")
    p.add_argument("--wide", action="store_true", help="16:9 landscape cover")
    p.add_argument("--bili", action="store_true", help="4:3 cover")
    p.add_argument("--width", type=int, default=1920)
    args = p.parse_args()
    w = args.width
    h = round(w * (3 / 4 if args.bili else 9 / 16 if args.wide else 4 / 3))
    if not args.out:
        args.out = "output/" + (
            "Paper Orbit - 4x3.jpg"
            if args.bili
            else "Paper Orbit - 16x9.jpg"
            if args.wide
            else "The Type Specimen - Paper Orbit.png"
        )
    a = bytearray(w * h * 4)
    surface = sk.Surface.MakeRasterDirect(
        sk.ImageInfo.Make(
            w, h, sk.ColorType.kRGBA_8888_ColorType, sk.AlphaType.kPremul_AlphaType
        ),
        a,
    )
    c = surface.getCanvas()
    c.translate(w / 2, h / 2)
    c.scale(w / 1280, w / 1280)
    if args.bili:
        field(c, PAPER)
        rect(c, 0, -500, 660, 1000, NIGHT)
        with tr(c, 0, -30):
            wide_jacket(c)
        for sd, col in [(-1, INK), (1, MILK)]:
            line(c, sd * 6, 345, sd * 641, 345, col, 2)
        for sd, col in [(-1, INK), (1, MILK)]:
            line(c, sd * 6, -394, sd * 641, -394, col, 2)
            label(
                c,
                "A   S O N G" if sd < 0 else "F R O M   P O R T A L",
                sd * 317,
                -435,
                19,
                col,
                track=4,
            )
        label(c, "P A P E R    O R B I T", -317, 398, 20, INK, track=3.6)
        label(c, "L Y R I C    E D I T I O N", 317, 398, 20, MILK, track=3.6)
    elif args.wide:
        wide_jacket(c)
    else:
        jacket(c)
    surface.flushAndSubmit()
    data = Press(w, h).process(a, 0, 0.68)
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Image.frombytes("RGBA", (w, h), bytes(data)).convert("RGB").save(
        args.out, quality=95, subsampling=0
    )


if __name__ == "__main__":
    main()
