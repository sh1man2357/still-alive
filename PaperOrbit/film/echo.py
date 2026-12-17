"""Seven responses. The mechanism gets faster and bigger, the answer smaller."""

from .etch import (
    BLACK,
    CHERRY,
    GOLD,
    INK,
    MILK,
    ORANGE,
    PAPER,
    RED,
    SUN,
    S,
    alpha,
    ball,
    cos,
    curve,
    dot,
    line,
    out,
    path,
    pi,
    rect,
    sin,
    ticks,
    tr,
)
from .inscription import impact, pair
from .instrument import bearing, pin
from .punch import say, settype


def shutters(c, t, a, words, hot=CHERRY, ink=INK, bg=PAPER, sz=1, ex=1):
    # Two gauges slide back onto their witness marks.
    for j in range(2):
        sd = 2 * j - 1
        g = 1 - out(a - 0.14 + 0.15 * j, a + 0.18 + 0.15 * j, t)
        with tr(
            c, sd * (666 + 654 * g + 710 * ex), -11 + 16 * sin(t * 3 + j * 0.07), 0, sz
        ):
            rect(c, -313, -120, 626, 240, bg)
            for sy in [-1, 1]:
                line(c, -312, sy * 116, 312, sy * 116, ink, 3)
                line(c, -312, sy * 102, 312, sy * 102, ink, 1)
            bearing(c, -sd * 307, 0, 24, RED, ink, t * 80)
            settype(
                c,
                t,
                a + 0.353 * j,
                words[j],
                0,
                -4,
                111 if not j else 121,
                ink if not j else hot,
                "r" if not j else "i",
                462,
                track=1,
            )


def testimony(c, t):
    if t < 150.22:
        shutters(c, t, 148, ("still", "alive"), ex=S(149.7, 150.18, t))
    if 150.26 < t < 151.94:
        # A specimen slip locked to the collector, even as the case turns.
        with tr(c, 0, 270, 4 - 6 * S(150.31, 151.89, t)):
            rect(c, -747, -108, 1494, 216, INK)
            rect(c, -738, -99, 1476, 198, PAPER)
            rect(c, -724, -87, 1448, 174, INK, 2)
            settype(c, t, 150.36, "And believe me", -173, -7, 88, INK, "r", 839)
            settype(c, t, 151.16, "I am", 459, -7, 105, CHERRY, "i", 329)
            for k in [-1, 1]:
                pin(c, 675 * k, -7, 18 * k, 162, 4, RED, cast=18)
    if 151.9 < t < 154.01:
        g = out(151.87, 152.17, t) * (1 - S(153.43, 153.96, t))
        with tr(c, 0, 0, 0, max(0.001, g)):
            ball(c, 469, BLACK)
            ball(c, 463, CHERRY, 3)
            with tr(c, rot=45 * t):
                ticks(c, 448, 60, 17, GOLD, 2, 5, 2.35)
            rect(c, -557, -129, 1114, 257, BLACK)
            for sy in [-1, 1]:
                line(c, -557, sy * 127, 557, sy * 127, GOLD, 3)
            pair(c, t, 152, -24, -8, 0.96, PAPER, GOLD)


def multiplication(c, t):
    if t < 154.04:
        testimony(c, t)
    elif t < 157.91:
        q = S(155.71, 156.16, t)
        a = 9 * sin(1.68 * (t - 153)) * (1 - q)
        # Copy the rotating bank's pitch onto the next level up. A row of three
        # blanks flips over to reveal that the word has also been replicated.
        with tr(c, 0, 65 * (1 - q), a, 1 - 0.11 * S(156.88, 157.63, t)):
            for j in [-1, 0, 1]:
                h = cos(pi * S(155.68 + j * 0.093, 156.17 + j * 0.093, t))
                g = out(154.07 + 0.085 * j, 154.43 + 0.085 * j, t) * (
                    1 - S(157.39 + 0.095 * j, 157.83 + 0.095 * j, t)
                )
                if g < 0.008:
                    continue
                with tr(c, 566 * j, 0, 0, 1, g * max(0.003, abs(h))):
                    hot = h < 0
                    bg = BLACK if hot else PAPER
                    ink = GOLD if hot else INK
                    rect(c, -286, -164, 572, 328, BLACK)
                    rect(c, -277, -155, 554, 310, bg)
                    rect(c, -266, -144, 532, 288, ink, 2)
                    for k in [-1, 1]:
                        for sy in [-1, 1]:
                            bearing(c, 236 * k, 116 * sy, 10, CHERRY, ink, 64 * t)
                    if not hot:
                        text = ("I'm doing", "science", "and I'm")[j + 1]
                        settype(
                            c,
                            t,
                            [154.34, 154.92, 155.19][j + 1],
                            text,
                            0,
                            -9,
                            80 if j else 91,
                            INK if j else CHERRY,
                            "r" if j else "i",
                            467,
                        )
                    elif j == 0:
                        ball(c, 87, RED)
                        ball(c, 74, BLACK, 3)
                        with tr(c, rot=60 * t):
                            ticks(c, 125, 60, 13, PAPER, 2.5)
                        pin(c, 0, 0, 44, 150, 6, RED, PAPER)
                    else:
                        settype(
                            c,
                            t,
                            155.99 if j < 0 else 156.31,
                            "still" if j < 0 else "alive.",
                            0,
                            -8,
                            119,
                            PAPER if j < 0 else GOLD,
                            "r" if j < 0 else "i",
                            451,
                        )


def ecstatic(c, t):
    if t < 157.9:
        multiplication(c, t)
        return
    if t < 159.99:
        with tr(c, 0, 0, -9 + 5 * S(158, 160, t)):
            f = out(158.24, 158.68, t)
            if f > 0:
                with tr(c, s=f):
                    # Leave the pupil looking through the type until the
                    # affirmative banner seals it on the sung stress.
                    ball(c, 249, BLACK, 132)
                    ball(c, 307, ORANGE, 3)
                    ball(c, 182, GOLD, 3)
                    ticks(c, 300, 100, 9, GOLD, 1.8)
            settype(c, t, 158.31, "I feel", 0, -226, 66, MILK, "r", 408)
            if t > 158.82:
                with tr(c, 0, 0, 0, impact(t - 158.98)):
                    # Sunburst and raised outline cut in the original display capitals.
                    for x in (-1, 1):
                        path(
                            c,
                            curve(
                                (x * 523, -157),
                                (x * 929, -149),
                                (x * 848, 0),
                                (x * 929, 135),
                                (x * 520, 157),
                                (),
                            ),
                            BLACK,
                        )
                    rect(c, -715, -130, 1430, 260, RED)
                    rect(c, -705, -119, 1410, 238, GOLD, 4)
                    rect(c, -685, -102, 1370, 204, INK, 2)
                    say(c, "FANTASTIC", 6, 4, 144, INK, "b", 1250, track=8)
                    say(c, "FANTASTIC", 0, -5, 144, MILK, "b", 1250, track=8)
            settype(c, t, 159.19, "and I'm", 0, 219, 65, MILK, "r", 404)
    if 159.97 <= t < 161.77:
        # The mechanism opens on the same axis as the rising sun.
        g = 1 - S(160.97, 161.55, t)
        if g <= 0.006:
            return
        with tr(c, 0, 0, 0, 1.15 * g):
            rect(c, -562, -134, 1124, 268, BLACK)
            for side in (-1, 1):
                dot(c, side * 561, 0, 134, BLACK)
                bearing(c, side * 574, 0, 44, RED, GOLD, t * 173)
                line(c, -565, side * 116, 565, side * 116, SUN, 3)
            pair(c, t, 160, -26, -6, 0.98, MILK, GOLD)


def shadow(c, t):
    if t < 161.77:
        ecstatic(c, t)
        return
    if t < 162.18:
        return
    if t < 163.97:
        # Black hillside passing in front of the sunset.
        with tr(c, 0, 299 + 544 * (1 - out(162.16, 162.51, t))):
            path(
                c,
                curve(
                    (-1271, -34),
                    (-621, -177, -118, -97, 465, -129),
                    (986, -148, 1097, -46),
                    (1270, 540),
                    (-1271, 540),
                    (),
                ),
                BLACK,
            )
            settype(c, t, 162.36, "While you're", -445, -13, 80, PAPER, "r", 677)
            settype(c, t, 162.98, "dying", -18, -18, 104, GOLD, "i", 413, 0)
            settype(c, t, 163.17, "I'll be", 642, -14, 78, PAPER, "r", 364)
    elif t < 166.22:
        g = out(163.88, 164.44, t) * (1 - S(165.71, 166.21, t))
        # The certainties split, leaving the centre unprinted.
        with tr(c, 0, 0):
            for j in (0, 1):
                k = 2 * j - 1
                x = k * (634 + 691 * (1 - g))
                with tr(c, x, 6):
                    dot(c, 0, 0, 266, BLACK)
                    dot(c, 0, 0, 255, RED, 2)
                    settype(
                        c,
                        t,
                        164.01 + 0.342 * j,
                        ["still", "alive."][j],
                        0,
                        -15,
                        123,
                        [PAPER, GOLD][j],
                        ["r", "i"][j],
                        406,
                    )
    elif t < 167.93:
        with tr(c, 0, -291):
            for j, (text, x, h, w, cut, ink, a) in enumerate(
                [
                    ("And when you're", -373, 74, 864, "r", MILK, 166.33),
                    ("dead", 403, 106, 365, "i", GOLD, 166.99),
                    ("I will be", 0, 89, 534, "r", MILK, 167.17),
                ]
            ):
                settype(
                    c,
                    t,
                    a,
                    text,
                    x,
                    155 if j == 2 else 0,
                    h,
                    ink,
                    cut,
                    w,
                    edge=(BLACK, 10),
                )
    else:
        f = 1 - S(168.85, 169.04, t)
        if f > 0:
            with tr(c, 0, 0, 0, 1 + 0.10 * (1 - f)):
                pair(c, t, 168, 0, -9, 1.19, alpha(PAPER, f), alpha(GOLD, f), space=124)


def closing(c, t):
    if t < 169.41:
        shadow(c, t)
    if 169.85 < t < 174.37:
        late = t >= 171.94
        a = 172 if late else 170
        g = 1 - S(a + 1.37, a + (2.28 if late else 1.93), t)
        # As the singer comes closer to the microphone, the type retreats.
        for j in range(2):
            h = (82 if late else 135) + j * (9 if late else 19)
            s = 1 if j else -1
            x = s * (209 if late else 248)
            settype(
                c,
                t,
                a + j * 0.31,
                "alive" if j else "Still",
                x,
                14,
                h,
                alpha((CHERRY if j else INK), g),
                "i" if j else "r",
                511,
                j == 0,
                track=5,
                tempo=0.22,
            )
