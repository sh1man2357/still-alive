"""Field notes. The left column is the machine. The right margin belongs to the moth."""

from .etch import (
    BLACK,
    CHERRY,
    GOLD,
    INK,
    MILK,
    PAPER,
    RED,
    STEEL,
    TEAL,
    Rect,
    S,
    alpha,
    arc,
    ball,
    clip,
    dot,
    hole,
    line,
    out,
    rect,
    sin,
    ticks,
    tr,
)
from .inscription import impact, stamp, tickline
from .instrument import bearing, pin, registration
from .punch import say, settype


def departure(c, t, x, r):
    # The sign of the ink reverses as the eye crosses the sentence.
    if t < 107.77:

        def copy(ink, accent):
            f = S(105.89, 106.43, t)
            xx = -527 - 55 * f
            edge = (alpha(PAPER if ink == INK else BLACK, 0.69 * (1 - f)), 7)
            settype(
                c,
                t,
                103.94,
                "Go ahead",
                xx,
                -301,
                98,
                alpha(ink, 1 - f),
                "r",
                603,
                edge=edge,
            )
            settype(
                c,
                t,
                104.67,
                "and leave",
                xx,
                -150,
                89,
                alpha(ink, 1 - f),
                "r",
                582,
                edge=edge,
            )
            settype(
                c,
                t,
                105.36,
                "me.",
                -518,
                -5,
                124,
                alpha(accent, 1 - S(106.99, 107.51, t)),
                "i",
                358,
            )

        with tr(c):
            clip(c, x, 0, r)
            copy(INK, CHERRY)
        with tr(c):
            hole(c, x, 0, r)
            copy(PAPER, GOLD)
    elif t < 111.9:
        # Optically steady in the shadow of the inward moving shutter.
        with tr(c, -527, -235):
            q = out(107.81, 108.36, t)
            with tr(c):
                c.clipRect(Rect(-468, -263, 858 * q, 540))
                registration(c, -340, -218, TEAL, 9)
                line(c, -370, -218, 265, -218, STEEL, 2)
                tickline(c, -349, 174, 605, S(108, 111.08, t), TEAL)
                settype(c, t, 108.10, "I think I", -44, -148, 74, PAPER)
                settype(c, t, 108.61, "prefer to", -44, -44, 72, PAPER)
                settype(
                    c,
                    t,
                    109.86,
                    "stay inside.",
                    -44,
                    80,
                    93,
                    GOLD,
                    "i",
                    616,
                    edge=(BLACK, 8),
                )


def elsewhere(c, t):
    if not 112.77 < t < 119.87:
        return
    # One line at a time lifts off along the flight path.
    for i, (a, s, x, y, h, cut, ink) in enumerate(
        [
            (112.93, "Maybe you'll", -489, -395, 82, "r", INK),
            (114.37, "find someone", -477, -263, 79, "r", INK),
            (116.09, "else to help you.", -481, -117, 94, "i", CHERRY),
        ]
    ):
        if t < a - 0.075:
            continue

        def release(j, n):
            q = 1 - out(a - 0.09 + 0.21 * j / n, a + 0.17 + 0.21 * j / n, t)
            p = S(117.85 + i * 0.30 + 0.35 * j / n, 119.32 + i * 0.19 + 0.09 * j / n, t)
            return (
                p * (625 + 5 * j),
                p * (-766 - 36 * sin(j)) + 39 * q + 3 * sin(t * 3 + 0.4 * j),
                p * (41 - 8 * (j % 9)),
                (1 - q) * (1 - 0.69 * p),
            )

        say(c, s, x + 14 * sin(t * 1.83 + i), y, h, ink, cut, 711, shake=release)


def possibility(c, t):
    # The word finds a second door, and the full stop fails twice.
    f = S(120.13, 121.12, t)
    settype(c, t, 119.91, "Maybe", -483 + 480 * f, -351 - 65 * f, 93, INK, "r", 621)


def mesa_name(c, t):
    with tr(c, 0, 171):
        say(c, "Black Mesa...", 0, 12, 53, PAPER, "b", 547, track=2)
        line(c, -271, -38, 271, -38, RED, 2)
        line(c, -271, 64, 271, 64, RED, 2)


def joke(c, t):
    stamp(c, "THAT WAS A JOKE.", 134, 3, 171, 916, CHERRY, t - 124.32, -10, PAPER)
    if t >= 125.4:
        with tr(c, 136, 196, 4, impact(t - 125.54)):
            rect(c, -276, -78, 552, 156, INK)
            for k in (-1, 1):
                dot(c, k * 241, 0, 10, RED)
                line(c, -265, 65 * k, 265, 65 * k, PAPER, 2)
            settype(c, t, 125.48, "Ha", -17, -4, 92, GOLD, "i", 195, 1, tempo=0.127)
            settype(c, t, 125.74, "ha.", 17, -4, 92, GOLD, "i", 202, 0, tempo=0.127)


def probability(c, t):
    stamp(c, "FAT CHANCE.", 0, -190, 140, 736, CHERRY, t - 126.72, -6, PAPER)


def plate(c, t):
    # Folded place card on a single steel dining pin.
    if t < 128.5 or t >= 134.48:
        return
    x = -539 + 44 * sin(t * 1.4)
    with tr(c, x, 671 * (1 - out(128.46, 129.13, t)) + 13, -5.2 + 2 * sin(0.4 * t)):
        line(c, 0, 229, 0, 780, INK, 10)
        line(c, 7, 229, 7, 780, STEEL, 3)
        for k in (1, 0):
            with tr(c, 19 * k, 23 * k):
                rect(c, -332, -304, 664, 612, alpha(BLACK, 0.24) if k else PAPER)
                for s in (-1, 1):
                    for j in range(27):
                        dot(
                            c,
                            325 * s,
                            j * 22 - 280,
                            14,
                            alpha(BLACK, 0.24) if k else PAPER,
                        )
        rect(c, -308, -283, 616, 565, CHERRY, 4)
        rect(c, -299, -275, 598, 548, CHERRY, 1.6)
        for k in (-1, 1):
            arc(c, 247, 90 * k - 27, 90 * k + 27, CHERRY, 2)
            for x in (-264, 264):
                registration(c, x, 238 * k, INK, 10)
        pin(c, 0, -245, 46, 115, 4, RED, INK, 13)
        if t < 132.1:
            settype(c, t, 128.93, "Anyway,", 0, -133, 91, INK, "i", 478)
            settype(c, t, 130.38, "this cake", 0, 1, 76, INK, "r", 486)
            settype(c, t, 131.19, "is great.", 0, 131, 89, CHERRY, "i", 482)
        else:
            settype(c, t, 132.15, "It's so", 0, -144, 82, INK, "r", 492)
            settype(c, t, 132.57, "delicious", 0, -16, 93, CHERRY, "i", 516)
            settype(c, t, 133.14, "and moist.", 0, 126, 86, INK, "r", 516)


def ticker(c, t):
    # Route the moving paper above the axle so the reading head can see the type.
    if t < 134.39 or t >= 138.44:
        return
    with tr(c, 0, -247 - 687 * (1 - out(134.28, 134.68, t)), -4 + 1.51 * (t - 135)):
        rect(c, -1280, -117, 2560, 236, BLACK)
        rect(c, -1280, -108, 2560, 216, PAPER)
        for k in (-1, 1):
            for m in range(-17, 18):
                x = 64 * m - (t * 264) % 64
                rect(c, x - 7, k * 84 - 7, 14, 14, INK)
            for j in range(6):
                x = k * (816 + 31 * j)
                line(c, x, -65, x, 65, CHERRY, 2 if j % 2 else 7)
        if t < 136.38:
            settype(c, t, 134.43, "Look at me", -452, -4, 77, INK, "r", 600)
            settype(c, t, 135.27, "still talking", 311, -6, 94, CHERRY, "i", 814)
        else:
            settype(c, t, 136.4, "when there's", -489, -4, 74, INK, "r", 613)
            settype(c, t, 137.07, "science to do.", 310, -6, 88, CHERRY, "i", 884)


def window(c, t):
    if t < 138.38:
        return
    # Close the line exactly where the outside of the iris begins.
    with tr(c, 548 + 994 * (1 - out(138.35, 138.79, t)), -75):
        ball(c, 417, BLACK)
        ball(c, 400, TEAL, 4)
        with tr(c, rot=25 * t):
            ticks(c, 391, 96, 11, PAPER, 1.42)
        if t < 140.1:
            settype(c, t, 138.44, "When I", 0, -150, 78, PAPER)
            settype(c, t, 138.95, "look out", 0, -9, 82, PAPER, "r", 568)
            settype(c, t, 139.41, "there", 0, 137, 113, GOLD, "i", 501)
        else:
            settype(c, t, 140.14, "it makes me", 0, -181, 71, PAPER, "r", 521)
            settype(c, t, 140.82, "GLaD", 0, -25, 136, GOLD, "b", 553, track=6)
            settype(c, t, 141.33, "I'm not you.", 0, 130, 86, MILK, "i", 540)
        pin(c, 0, 265, 77, 121, 4, RED, MILK)


def cards(c, t):
    if t < 144.41:
        with tr(c, 0, 228, 0):
            rect(c, -890, -95, 1780, 190, INK)
            line(c, -851, -83, 851, -83, GOLD, 2)
            line(c, -851, 83, 851, 83, GOLD, 2)
            for j in (-1, 1):
                bearing(c, 837 * j, 0, 19, RED, PAPER, t * 12)
            settype(c, t, 142.44, "I've experiments", -234, -5, 82, PAPER, "r", 1028)
            settype(c, t, 143.60, "to run", 542, -7, 89, GOLD, "i", 402)
    elif t < 146.43:
        with tr(c, 0, -376 - 311 * S(146.16, 146.49, t), -1):
            rect(c, -929, -92, 1858, 192, PAPER)
            line(c, -929, -82, 929, -82, INK, 2)
            line(c, -929, 90, 929, 90, INK, 2)
            settype(c, t, 144.44, "there is research", -278, -5, 74, INK, "r", 1035)
            settype(c, t, 145.38, "to be done", 530, -6, 90, CHERRY, "i", 582)
    elif t < 148.09:
        with tr(c, 483 + 1002 * (1 - out(146.38, 146.78, t)), -33):
            rect(c, -413, -243, 837, 486, BLACK)
            rect(c, -401, -230, 809, 460, GOLD, 3)
            for y in (-192, 192):
                for j in range(11):
                    dot(c, -336 + j * 67, y, 6, RED if j == int(t * 10) % 11 else STEEL)
            settype(c, t, 146.69, "the people", 0, -95, 91, MILK, "r", 688)
            settype(c, t, 147.18, "who are", 0, 76, 97, MILK, "r", 616)
