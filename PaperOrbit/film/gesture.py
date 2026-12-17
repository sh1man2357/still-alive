"""Two bars of pursuit, a call with a delayed reply, and the check of a spring.

All times here are local to the second instrumental break. The engraved
insect and its double have separate flight paths, attitudes and clocks.
"""

from math import sin

from .creature import flap, moth
from .etch import (
    BLACK,
    BONE,
    CYAN,
    GOLD,
    INK,
    MILK,
    NIGHT,
    PAPER,
    RED,
    STEEL,
    TEAL,
    S,
    alpha,
    arc,
    ball,
    bump,
    curve,
    dot,
    field,
    key,
    line,
    path,
    ticks,
    tr,
    travel,
    wind,
)
from .instrument import bearing, dust, shutter
from .mirror import simulacrum
from .pressure import points as register_lyrics

# On the pass *under* the automaton the animal has a shorter turn radius.
LIVE = (
    (0, 1140, 275, 0.24, -42),
    (0.55, 616, -12, 0.40, -56),
    (1.06, 111, -259, 0.52, -94),
    (1.49, -397, -190, 0.54, -135),
    (1.82, -531, 32, 0.44, -199),
    (2.09, -338, 234, 0.48, -267),
    (2.49, 132, 161, 0.48, -302),
    (2.89, 451, -24, 0.57, -377),
    (3.20, 481, -48, 0.71, -414),
    (3.48, 422, -17, 0.79, -421),
    (4.15, 398, -6, 0.81, -415),
    (4.76, 379, -34, 0.81, -420),
    (5.07, 399, -45, 0.77, -405),
    (5.36, 537, -164, 0.61, -305),
    (5.82, 696, -147, 0.47, -235),
    (6.18, 619, 86, 0.45, -176),
    (6.60, 186, 173, 0.43, -109),
    (6.84, 14, 109, 0.44, -39),
    (7, 0, 0, 0.467, 39),
)
COPY = (
    (0, 0, -47, 1.25, -9),
    (0.57, -437, 108, 0.64, 47),
    (1.12, -26, 222, 0.53, 78),
    (1.61, 399, -90, 0.58, 37),
    (1.95, 391, -232, 0.49, -67),
    (2.44, 16, -127, 0.56, -128),
    (2.91, -409, 69, 0.58, -220),
    (3.22, -488, 61, 0.73, -306),
    (3.51, -476, 52, 0.77, -306),
    (4.05, -471, 52, 0.77, -306),
    (4.60, -426, 47, 0.80, -301),
    (5.01, -411, 45, 0.80, -300),
    (5.45, -369, 36, 0.78, -294),
    (5.90, -123, -91, 0.71, -295),
    (6.08, -73, -124, 0.64, -295),
    (6.31, -323, -75, 0.59, -276),
    (6.47, -408, -43, 0.56, -267),
    (6.72, -394, -53, 0.54, -270),
    (7, -426, -60, 0.48, -280),
)


def signal(q, motor=False):
    """Fold, incline, spring wide. The second hinge seats with a little overshoot."""
    if motor:
        beat = key(
            q,
            (0, 0),
            (0.11, 22),
            (0.22, 62),
            (0.37, 66),
            (0.51, -12),
            (0.59, 3),
            (0.68, 0),
        )
        return beat, 33 * S(0.04, 0.27, q) - 38 * S(0.35, 0.55, q) + 5 * S(
            0.56, 0.70, q
        )
    return (
        64 * bump(-0.03, 0.52, q) - 8 * bump(0.43, 0.88, q),
        29 * bump(-0.015, 0.55, q) - 9 * bump(0.45, 0.89, q),
    )


def facets(c, s, bass, pause):
    # The two search dials unroll into the edges of a pane of glass.
    with tr(c, 0, 0, -17 + 5 * s - 7 * S(2.5, 3.38, s)):
        for side in (-1, 1):
            sweep = 1 - 0.95 * pause
            j = 1 if side < 0 else 0
            p = curve(
                (0, -1820),
                (756 * side * sweep, -260, -806 * side * sweep, 190, 0, 1820),
                (side * 2000, 1820),
                (side * 2000, -1820),
                (),
            )
            path(c, p, NIGHT if side > 0 else BONE)
            x = side * (438 + 685 * pause)
            with tr(c, x, 0):
                col = TEAL if side > 0 else INK
                for n in range(7):
                    r = 168 + n * 69 + sin(s * 3 + n * 0.6) * 35
                    ball(c, r, alpha(col, 0.48 - 0.18 * pause), 1.6)
                with tr(c, rot=side * 16 * s):
                    ticks(c, 349, 116, 15, col, 1.7, 4, 2.8)
                    for h in range(4):
                        arc(c, 499, 90 * h, 90 * h + 17, col, 5)
                ball(c, 128 + 34 * bass, RED if j else CYAN)
                ball(c, 71, NIGHT if not j else BONE)
        if pause > 0.001:
            a = alpha(CYAN, pause * 0.58)
            for x in (17, 24):
                line(c, x, -800, x, 800, a, 1.6)
            for i in range(-13, 14):
                y = i * 48
                line(c, 26, y, 43 if i % 4 else 57, y, a, 2.0)
            for x in (-1, 1):
                for y in (-458, 453):
                    line(
                        c,
                        x * 66,
                        y,
                        x * 829,
                        y,
                        alpha(MILK if x > 0 else INK, pause * 0.29),
                        1.6,
                    )


def duet(c, t, low, mid, air, voc, pitch):
    s = t - 97
    pause = S(2.21, 3.46, s) * (1 - S(5.23, 6.52, s))
    field(c, INK)
    facets(c, s, low, pause)
    # A light trail records the pass; the private gesture happens without it.
    tail = 1 - S(2.69, 3.41, s)
    if tail:
        for route, col in [(LIVE, RED), (COPY, TEAL)]:
            points = [
                travel(max(0, s - 1.10 + i * 0.022), *route)[:2] for i in range(51)
            ]
            for i in range(1, len(points)):
                x, y = points[i]
                a, b = points[i - 1]
                f = i * 0.02
                line(c, a, b, x, y, alpha(col, tail * f), 2.8 * f, True)
                if i % 4 == 0:
                    dot(c, x, y, 3 * f, alpha(MILK, tail))
    x, y, z, angle = travel(s, *COPY)
    # A toothed arm comes taut only after it tries to follow.
    reach = S(5.20, 5.94, s)
    if reach:
        x0, y0 = -1130, 273
        f = 1 - S(5.34, 5.97, s)
        xx = x + (x0 - x) * f
        yy = y + (y0 - y) * f
        line(c, x0, y0, xx, yy, INK, 28)
        line(c, x0, y0, xx, yy, GOLD, 4)
        for k in range(10):
            q = 0.08 + k * 0.083
            if q > 1 - f:
                break
            px = x0 + (x - x0) * q
            py = y0 + (y - y0) * q
            bearing(c, px, py, 8.5, INK, PAPER, 90)
    slow = S(2.88, 3.31, s) * (1 - S(4.96, 5.53, s))
    angle0, bank0 = signal(s - 3.25)
    angle1, bank1 = signal(s - 3.88, True)
    lock = bump(6.02, 6.36, s)
    angle += bank1 + 14 * lock
    beat = (1 - slow) * flap(s, 2, 1.6) * 0.77 + slow * (10 + angle1) + lock * 13
    simulacrum(
        c,
        t,
        x,
        y - 0.68 * angle1,
        z,
        angle,
        beat,
        4 + 5 * lock,
        low,
        gaze=(1 - 0.8 * S(5.86, 6.49, s), -0.35 - 0.46 * slow),
    )
    x, y, z, angle = travel(s, *LIVE)
    beat = flap(t, 1.94, 0.6) * 0.81
    # Match to the insect revealed by the departing shutter.
    end = S(6.48, 7, s)
    beat = beat * (1 - end) + end * flap(t, 1.73) * 0.87
    b = slow * (8 + angle0 + 2.6 * wind(s * 4)) + (1 - slow) * beat
    moth(
        c,
        t,
        x - 16 * slow,
        y + 8 * wind(t * 2) * (1 - end) - 1.14 * angle0,
        z,
        angle - bank0,
        b,
        -7 + 10 * slow + end * (7 + 16 * sin(t * 5)),
        15 + 13 * (1 - slow) - 12 * end,
        shadow=(1 - end) * 22,
    )
    dust(c, t, MILK, 108, 1.36)
    if s > 6:
        shutter(c, t, 0, 0, 1165 - 939 * S(103, 104, t), BLACK, STEEL, GOLD)
    register_lyrics(c, t)
