"""Bilibili one-sheets from the vector masters; run with the MV environment."""

import argparse
import sys
from pathlib import Path

import skia as sk
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "LyricEdition"))
from film.creature import moth
from film.etch import (
    BLACK,
    BLUE,
    CHERRY,
    CYAN,
    GOLD,
    INK,
    MILK,
    NIGHT,
    PAPER,
    RED,
    Rect,
    alpha,
    ball,
    field,
    label,
    line,
    radial,
    ticks,
    tr,
)
from film.instrument import instrument, lens, pin, registration
from film.mirror import simulacrum
from film.press import Press
from film.punch import say


def pinup(c, half, version):
    narrow = half < 800
    typ = version == 1
    close = version == 2
    size = (1.275 if narrow else 1.39) if typ else (2.41 if close else 1.36 if narrow else 1.435)
    base = 64 if close else -89 if typ else -85
    with tr(c, 0, base):
        for sd in [-1, 1]:
            with tr(c):
                c.clipRect(Rect(-half - 3 if sd < 0 else 0, -1100, half + 3, 2200))
                dark = sd > 0
                ink = CYAN if dark else INK
                accent = GOLD if dark else RED
                field(c, radial(0, 0, half + 32, BLUE, NIGHT, BLACK) if dark else PAPER)
                with tr(c, s=1.20 if not close else 1.67):
                    ball(c, 410, NIGHT if dark else MILK)
                    instrument(c, 1.42, 1, ink, INK, accent)
                    for i in range(5):
                        ball(c, 120 + 49 * i, alpha(ink, 0.42), 1.3)
                    for i in range(2):
                        ball(c, 490 + 56 * i, alpha(ink, 0.38), 1.4)
                    line(c, 0, 0, sd * 1000, 0, alpha(ink, 0.6), 2)
                    if not close:
                        with tr(c, rot=12 * sd):
                            ticks(c, 562, 180, 9, alpha(ink, 0.5), 1.4)
                if not close:
                    registration(c, sd * (half - 80), -445 - base, ink, 17)
                    if not narrow:
                        label(
                            c,
                            "19" + ("B" if dark else "A"),
                            sd * (half - 82),
                            -385 - base,
                            26,
                            ink,
                            track=4,
                        )
                if typ:
                    ground = NIGHT if dark else PAPER
                    with tr(
                        c, sd * (443 if narrow else 594), (247 if narrow else 218) - base, 0, 1, 0.56
                    ):
                        field(
                            c,
                            radial(
                                0,
                                0,
                                397 if narrow else 454,
                                ground,
                                ground,
                                ground,
                                alpha(ground, 0.94),
                                alpha(ground, 0.13),
                                alpha(ground, 0),
                            ),
                        )
                if sd < 0:
                    moth(c, 1, 0, 0, size, 0, 5, 0, 13, shadow=18)
                else:
                    simulacrum(c, 1, 0, 0, size * 0.97, 0)
        pin(c, 0, 137, 0, 137 + base + 410, 10, RED, INK, 14, 1.38)
        lens(c, 1, 0.34 if not close else 0.53, 0.4, 0.10, -0.35, RED, BLACK, MILK)
    if typ:
        for sd in (-1, 1):
            x = (443 if narrow else 594) * sd
            w = 377 if narrow else 486
            y = 247 if narrow else 218
            color = INK if sd < 0 else MILK
            say(
                c,
                "Still" if sd < 0 else "Alive",
                x,
                y,
                148 if narrow else 168 if sd < 0 else 175,
                color,
                "r" if sd < 0 else "i",
                w,
                track=3,
            )


def profile(c, half):
    narrow = half < 800
    x = 352 if narrow else 423
    field(c, PAPER)
    with tr(c, x, 0, 0, 0.92 if narrow else 0.99):
        ball(c, 529, CHERRY)
        ball(c, 516, RED)
        instrument(c, 6, 1.24, MILK, PAPER, INK)
        for j in range(3):
            ball(c, 377 - j * 82, alpha(MILK, 0.57), 1.4)
        moth(c, 2, 28, -64, 1.18 if not narrow else 1.07, -27, 29, 12, -9, shadow=32)
        pin(c, 20, -60, 23, 357, 8, RED, INK, 23, 1.5)
    with tr(c, -413 if narrow else -586, 0):
        w = 402 if narrow else 560
        say(c, "Still", 0, -153, 181, INK, "r", w)
        say(c, "Alive", -13, 118, 192, CHERRY, "i", w + 50)


def printsheet(w, h, version):
    a = bytearray(w * h * 4)
    surf = sk.Surface.MakeRasterDirect(
        sk.ImageInfo.Make(w, h, sk.ColorType.kRGBA_8888_ColorType, sk.AlphaType.kPremul_AlphaType), a
    )
    c = surf.getCanvas()
    c.translate(w / 2, h / 2)
    c.scale(h / 1080, h / 1080)
    if version == 3:
        profile(c, 540 * w / h)
    else:
        pinup(c, 540 * w / h, version)
    surf.flushAndSubmit()
    data = Press(w, h).process(a, 0, 0.69)
    return Image.frombytes("RGBA", (w, h), bytes(data)).convert("RGB")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--proof", action="store_true")
    p.add_argument("--version", type=int, default=1)
    args = p.parse_args()
    if args.proof:
        grid = Image.new("RGB", (1168, 4 * 315), "#282626")
        for i in range(4):
            for j, (w, x) in enumerate(((1920, 0), (1440, 552))):
                im = printsheet(w // 2, 540, i)
                grid.paste(im.resize((w // 4, 270), Image.Resampling.LANCZOS), (x, 315 * i))
                if not j:
                    grid.paste(im.resize((208, 117), Image.Resampling.LANCZOS), (938, i * 315 + 74))
        grid.save(HERE / "preview.jpg", quality=96, subsampling=0)
    else:
        for w, name in [(1920, "16x9"), (1440, "4x3")]:
            im = printsheet(w, 1080, args.version)
            im.save(HERE / f"Still Alive - {name}.jpg", quality=92, optimize=True, subsampling=0)


if __name__ == "__main__":
    main()
