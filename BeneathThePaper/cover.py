"""Print the companion one-sheet directly from the engraved components."""

import argparse
from pathlib import Path
from random import Random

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
    ORANGE,
    PAPER,
    RED,
    SUN,
    Rect,
    alpha,
    ball,
    dot,
    field,
    gear,
    label,
    line,
    linear,
    radial,
    rect,
    ticks,
    tr,
)
from film.instrument import drawer_tab, lens, pin, registration
from film.mirror import simulacrum
from film.press import Press
from film.punch import say


def eclipse(c, w, h, scale, caption):
    rng = Random(19)
    with tr(c):
        c.clipRect(Rect(-w, -h, 2 * w, 2 * h))
        field(c, BLACK)
        with tr(c, 0, -32 if caption else 0):
            for side in [-1, 1]:
                hot = side < 0
                ink = 0xFF45110B if hot else 0xFF051321
                a = 0xFFEC4213 if hot else 0xFF0EA9BC
                b = SUN if hot else CYAN
                with tr(c):
                    c.clipRect(Rect(-w - 1 if hot else 0, -h - 54, w + 2, 2 * h + 117))
                    field(c, radial(0, -19, 771, a, ink, BLACK))
                    for j in range(156):
                        with tr(c, rot=j * 360 / 156):
                            line(
                                c,
                                0,
                                201,
                                0,
                                788,
                                alpha(b, 0.07 + 0.12 * rng.random()),
                                rng.uniform(0.7, 6),
                            )
                    for i in range(105):
                        with tr(c, rot=i * 360 / 105):
                            y = 358 + rng.random() * 161
                            rect(c, -14, y, 34, 402, linear(-10, y, 15, y, ink, BLACK))
                            line(c, 0, y - 44, 0, y + 25, ink, 2)
                            dot(c, 0, y - 49, 2.5, b)
                            for k in range(9):
                                if rng.random() < 0.77:
                                    line(
                                        c,
                                        -7,
                                        y + 14 * k + 12,
                                        6,
                                        y + 14 * k + 12,
                                        alpha(b, rng.uniform(0.16, 0.72)),
                                        2,
                                    )
                    for r in (309, 316, 361, 413, 467, 510, 673):
                        ball(c, r, alpha(b, 0.37), 1.3)
                    gear(c, 398, 114, 10, 22, ink)
                    ticks(c, 368, 175, 11, alpha(b, 0.7), 1.45, 5, 2.74)
                    ball(c, 307, 0xFF0C101B)
                    ball(c, 297, b, 4.5)
                    ball(
                        c,
                        285,
                        radial(0, -65, 387, MILK, SUN, ORANGE, RED)
                        if hot
                        else radial(
                            15, 45, 377, 0xFF153948, 0xFF11455C, 0xFF07737E, 0xFF0D273F
                        ),
                    )
                    for r in [94, 165, 200, 260, 264, 278]:
                        ball(c, r, alpha(ink, 0.59) if hot else alpha(CYAN, 0.43), 1.2)
                    ticks(c, 276, 176, 12, alpha(ink if hot else b, 0.69), 1.3, 8, 2.79)
                    for i in range(465):
                        x, y = rng.uniform(-672, 672), rng.uniform(-437, 441)
                        dot(
                            c,
                            x,
                            y,
                            rng.uniform(0.46, 2.46),
                            alpha(b if i % 4 else MILK, rng.uniform(0.32, 0.84)),
                        )
                    with tr(c, 0, -31, 0, scale):
                        if hot:
                            moth(c, 1, 0, 0, 1, 0, 5, 1, 6, shadow=14)
                        else:
                            simulacrum(c, 1, 0, 0, 0.973, 0, 5, 1, gaze=(-0.46, -0.3))
            with tr(c, 0, -31, 0, scale):
                pin(c, 0, 216, 0, 320, 9, RED, INK, 10, 1.24)
                lens(c, 2, 0.249, 0.66, 0.17, -0.34, RED, BLACK, MILK)
                for k in [-1, 1]:
                    line(c, 0, -68, 55 * k, -166, INK, 6)
                    line(c, 0, -68, 55 * k, -166, GOLD, 2)
                    dot(c, 55 * k, -166, 11, RED)
                    dot(c, 55 * k - 3, -170, 3, MILK)
        if caption:
            y = h * 0.67
            for side in [-1, 1]:
                x = side * 364
                with tr(c, x, y, rot=-3 if side < 0 else 3):
                    is_left = side < 0
                    paper = PAPER if is_left else INK
                    rect(c, -242, -83, 484, 166, BLACK)
                    rect(c, -235, -76, 470, 152, paper)
                    rect(c, -226, -68, 452, 136, RED if is_left else CYAN, 2)
                    for k in [-1, 1]:
                        dot(c, k * 209, 0, 7, RED if is_left else GOLD)
                    say(
                        c,
                        "Still" if is_left else "Alive",
                        0,
                        -1,
                        97,
                        INK if is_left else MILK,
                        "r" if is_left else "i",
                        372,
                        track=3,
                    )
        drawer_tab(c, -w + 82, -h + 69, 0.54)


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
        eclipse(c, 548, 446, 1.026, False)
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
        "BENEATH THE PAPER     /     LYRIC EDITION     /     48 FPS",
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
            "Beneath the Paper - 4x3.jpg"
            if args.bili
            else "Beneath the Paper - 16x9.jpg"
            if args.wide
            else "The Type Specimen - Beneath the Paper.png"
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
        eclipse(c, 641, 481, 1.115, True)
        label(c, "B E N E A T H    T H E    P A P E R", 0, 435, 17, PAPER, track=5)
    elif args.wide:
        eclipse(c, 641, 361, 0.993, True)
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
