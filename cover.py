"""Print the companion one-sheet directly from the engraved components."""

import argparse
from pathlib import Path

import skia as sk
from PIL import Image

from film.creature import moth
from film.etch import (
    BLACK,
    CYAN,
    INK,
    MILK,
    NIGHT,
    PAPER,
    RED,
    STEEL,
    TEAL,
    Rect,
    alpha,
    ball,
    dot,
    field,
    label,
    line,
    rect,
    tr,
)
from film.instrument import instrument, pin, registration
from film.mirror import simulacrum
from film.press import Press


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
    for ch, x in zip("STILLALIVE", (-465, -354, -276, -197, -89, 89, 195, 274, 352, 459)):
        label(c, ch, x, -596, 110, INK, wt=1.87, ratio=0.91)
    label(c, "T H E     T Y P E     S P E C I M E N", 0, -464, 17, RED, wt=1.7, track=1.82)
    with tr(c, 0, 41):
        # An inspection leaf folded along the pin.
        for sd in [-1, 1]:
            with tr(c):
                c.clipRect(Rect(-548 if sd < 0 else 0, -447, 548, 947))
                ball(c, 424, RED if sd > 0 else INK)
                ball(c, 415, NIGHT if sd > 0 else MILK)
                instrument(c, 0, 0.994, CYAN if sd > 0 else INK, INK, RED)
                for i in range(8):
                    ball(c, 98 + i * 32, alpha(PAPER if sd > 0 else STEEL, 0.31), 1.2)
                line(c, -515, 0, 515, 0, TEAL if sd > 0 else INK, 1.3)
                if sd < 0:
                    moth(c, 1, 0, -15, 1.105, 0, 5, 0, 14, shadow=16)
                else:
                    simulacrum(c, 1, 0, -15, 1.06, 0)
        line(c, 0, 450, 0, -416, INK, 2)
        dot(c, 0, 420, 9, RED)
        pin(c, 0, 151, 0, 528, 7, RED, BLACK, 17, 1.1)
        for sd in [-1, 1]:
            label(c, "FIG. 19" + ("A" if sd < 0 else "B"), sd * 445, 392, 14, INK, track=3.1)
    line(c, -505, 534, 505, 534, INK, 2.6)
    for side in [-1, 1]:
        label(c, "WORDS + MUSIC" if side < 0 else "VOICE", 243 * side, 604, 13, RED, track=5.1)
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
    label(c, "2 MIN 56 SEC     /     COLOUR     /     48 FPS", 0, 754, 13, INK, track=3.3)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", default="output/The Type Specimen.png")
    p.add_argument("--width", type=int, default=1920)
    args = p.parse_args()
    w = args.width
    h = round(w * 4 / 3)
    a = bytearray(w * h * 4)
    surface = sk.Surface.MakeRasterDirect(
        sk.ImageInfo.Make(w, h, sk.ColorType.kRGBA_8888_ColorType, sk.AlphaType.kPremul_AlphaType), a
    )
    c = surface.getCanvas()
    c.translate(w / 2, h / 2)
    c.scale(w / 1280, w / 1280)
    jacket(c)
    surface.flushAndSubmit()
    data = Press(w, h).process(a, 0, 0.68)
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Image.frombytes("RGBA", (w, h), bytes(data)).convert("RGB").save(
        args.out, quality=98, subsampling=0
    )


if __name__ == "__main__":
    main()
