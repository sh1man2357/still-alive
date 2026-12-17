"""Expose the engraved printing blocks as textures without re-drawing from video."""

import skia as sk

from film.creature import body, feelers, moth, wings
from film.etch import (
    BLACK,
    CYAN,
    GOLD,
    INK,
    MILK,
    PAPER,
    RED,
    TEAL,
    alpha,
    arc,
    ball,
    dot,
    label,
    line,
    plate,
    rect,
    ticks,
    tr,
)
from film.first import mount
from film.instrument import drawer_tab, instrument, lens
from film.mirror import simulacrum, wired


def maketex(name):
    if name.startswith("ridge"):
        from film.outside import highland

        return highland(int(name[-1]))
    if name.startswith("fern"):
        from film.outside import stem

        return plate(
            460,
            910,
            1.33,
            lambda c: stem(c, 8, 0, 410, 1.33, 0, BLACK, TEAL, int(name[-1])),
        )
    if name == "sky":
        from film.etch import field, linear

        def sky(c):
            field(c, linear(0, -816, 0, 215, 0xFF79B6B9, MILK, PAPER))
            for i in range(25):
                x = (i * 641 % 4066) - 1700
                y = -474 + i % 9 * 96
                for j in range(3):
                    line(
                        c,
                        x,
                        y + 8 * j,
                        x - 290 - 98 * j,
                        y + 8 * j,
                        alpha(MILK, 0.95),
                        2.5 + 1.8 * j,
                    )

        return plate(4096, 2048, 0.5, sky)
    if name in ("fore", "hind"):
        return wings(name == "fore", 0)[0]
    if name in ("For", "On"):
        from film import punch

        def face(c):
            on = name == "On"
            rect(c, -512, -190, 1024, 380, RED if on else PAPER)
            for k in (-1, 1):
                line(c, -506, 181 * k, 506, 181 * k, INK if not on else GOLD, 3)
                for i in (-1, 1):
                    dot(c, 488 * i, 157 * k, 6, INK)
            punch.say(c, name, 0, -6, 240, MILK if on else INK, "b", 824, track=7)

        return plate(1024, 380, 1.76, face)
    if name == "type":
        from film.last import die

        return die(PAPER)
    if name == "muscle":
        from film.fault import pump

        return pump()
    if name == "face":
        return body()
    if name == "feel":
        return plate(285, 380, 3, lambda c: feelers(c, 1, INK))
    if name == "filigree":
        return wired()
    if name == "dead":
        return plate(
            1000,
            853,
            1.08,
            lambda c: moth(c, 0, 0, -41, 1, 0, 6, style=2, detail=False),
        )
    if name == "tissue":
        return plate(
            1040, 861, 1.3, lambda c: moth(c, 0, 0, -51, 1, 0, 18, detail=True)
        )
    if name == "robot":
        return plate(1080, 877, 1.3, lambda c: simulacrum(c, 1, 0, -50, 1, 0, 13))
    if name == "drawer":
        return plate(1680, 1000, 1.56, lambda c: mount(c, 25, blank=True))
    if name == "ticket":
        return plate(275, 220, 3, lambda c: drawer_tab(c, 0, 0, 1))
    if name.startswith("case"):
        num = int(name[4:])
        return plate(1680, 1000, 0.37, lambda c: mount(c, 25, dead=True, num=num))
    if name == "caliper":
        return plate(900, 900, 2, lambda c: instrument(c, 0, 1, TEAL, INK, CYAN))
    if name == "eye":
        return plate(636, 636, 2.6, lambda c: lens(c, 1, 1, 0.24, 0.23, -0.24, RED))
    if name.startswith("rule"):
        edge, other = (INK, RED) if name == "rule0" else (PAPER, GOLD)

        def circles(c):
            for i in range(5):
                ball(c, 633 - i * 24, alpha(edge, 0.35), 1.7)
            ticks(c, 610, 180, 19, edge, 2.6, 5, 2)
            for j in range(0, 360, 30):
                with tr(c, rot=j):
                    label(c, "%03d" % j, 0, -530, 18, edge)
                    arc(c, 575, 2, 19, other, 5)

        return plate(1300, 1300, 1.28, circles)
    raise ValueError(name)


def image(name):
    return maketex(name)[0].toarray(
        colorType=sk.ColorType.kRGBA_8888_ColorType,
        alphaType=sk.AlphaType.kUnpremul_AlphaType,
    )
