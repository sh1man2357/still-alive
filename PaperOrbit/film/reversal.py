"""IIIb. The preposition changes. The mechanism points at itself."""

from math import cos, floor, sin

from .away import cards, ticker, window
from .creature import flap, moth
from .echo import testimony
from .etch import (
    BLACK,
    BONE,
    CYAN,
    GOLD,
    INK,
    MILK,
    NIGHT,
    ORANGE,
    PAPER,
    RED,
    STEEL,
    TEAL,
    Rect,
    S,
    alpha,
    ball,
    bump,
    clip,
    curve,
    dot,
    field,
    label,
    line,
    linear,
    out,
    path,
    polar,
    poly,
    pulse,
    rect,
    tr,
    wind,
)
from .fault import drawheart
from .first import mount
from .flight import wheel
from .instrument import (
    arm,
    bearing,
    burst,
    drawer_tab,
    dust,
    guides,
    instrument,
    lens,
    pin,
    seal,
)
from .mirror import simulacrum
from .outside import hills
from .punch import say
from .score import at


def keys(c, t, low, mid, air, voc, pitch):
    s = t - 135
    field(c, BLACK)
    # An array of hammers and a slotted ribbon, seen through the back of the case
    z = 1.0 + 0.34 * S(135, 137.76, t)
    with tr(c, -160 * s + 290, 0, -6 + 3 * s, z):
        guides(c, t, CYAN, 95, 0.19)
        for j in range(-4, 5):
            with tr(c, 427 * j, 0):
                wheel(c, t * 63 * (-1 if j % 2 else 1), 203, STEEL, BLACK, TEAL, 32)
        for side in [-1, 1]:
            with tr(c, 0, 0, 0, 1, side):
                rect(c, -1800, -722, 3600, 341, NIGHT)
                rect(c, -1800, -381, 3600, 18, TEAL)
                rect(c, -1800, -332, 3600, 11, MILK)
                for j in range(-10, 11):
                    lag = 0.053 * (j + 10)
                    a = 0.35 + 0.56 * (0.5 + 0.5 * sin(7 * s - 2 * j))
                    f = pulse(t - lag, 0.5, 9)
                    y = -387 + (103 + 49 * low) * f + 42 * a + 73 * at(t - lag)[3]
                    with tr(c, j * 157, y):
                        rect(c, -51, -441, 102, 420, INK)
                        rect(c, -44, -441, 88, 413, BONE)
                        rect(c, -31, -371, 8, 300, INK)
                        rect(c, 16, -372, 22, 308, STEEL)
                        for k in range(5):
                            rect(c, -43, -63 - 43 * k, 86, 6, INK)
                        rect(c, -65, -44, 130, 66, INK)
                        rect(c, -57, -37, 114, 52, RED if f > 0.45 else TEAL)
                        bearing(c, 0, -11, 19, BLACK, PAPER, 37 * j)
                        line(c, 0, 22, 0, 77, BLACK, 12)
                        dot(c, 0, 78, 10, ORANGE)
        rect(c, -1730, -84, 3460, 168, INK)
        rect(c, -1730, -76, 3460, 152, PAPER)
        for j in range(-19, 20):
            x = j * 96 - (t * 300 % 96)
            for k in (-1, 1):
                rect(c, x - 5, k * 59 - 5, 11, 11, INK)
            line(c, x, -42, x, 42, STEEL, 1.4)
            if (j + floor(t * 300 / 96)) % 4 == 0:
                dot(c, x, 0, 16, RED)
        pts = []
        for j in range(231):
            a = s * 4 - 0.024 * j
            v = 19 * sin(a * 9.3) + 10 * cos(a * 6.6) + 8 * wind(a * 8)
            pts.append((-1450 + j * 13, v))
        poly(c, pts, RED, 4, False)
    with tr(
        c,
        260 * cos(s * 1.22) - 410 * S(137.93, 139.1, t),
        124 + 38 * sin(s * 5),
        -8 * wind(t),
    ):
        ball(c, 275, BLACK)
        instrument(c, t * 3, 0.65, PAPER, NIGHT, RED)
        lens(c, t, 0.68 + 0.05 * voc, 0.14 + mid, 0.8 * cos(s * 1.22), pitch, TEAL)
        for side in [-1, 1]:
            with tr(c, 0, 0, 0, side, 1):
                arm(c, 211, 87, 134 + 6 * sin(s * 3), 994, 72, INK, MILK)
                pin(c, 120, 118 + 35 * mid, 112 + 14 * mid, 285, 6, RED, PAPER)
    dust(c, t, MILK, 117, 2.2)
    if s < 0.4:
        field(c, alpha(BLACK, 1 - S(135, 135.34, t)))
    ticker(c, t)
    window(c, t)


def glance(c, t, low, mid, air, voc, pitch):
    s = t - 139
    field(c, BLACK)
    z = 2.86 + 0.74 * sin(1.41 * s)
    x = -342 + 95 * sin(s * 1.9)
    y = 16 + 44 * wind(s)
    close = bump(139.94, 140.21, t) + S(142.04, 142.55, t)
    with tr(c, x, y, -12 + 4 * s, z):
        instrument(c, s * 2, 1.02, TEAL, BLACK, ORANGE)
        lens(c, t, 1, 0.27 + mid, 0.5, -0.4, TEAL)
        ball(c, 185, BLACK)
        ball(c, 172, PAPER)
        with tr(c):
            clip(c, 0, 0, 171)
            xx = 39 * wind(s * 1.1) + 4
            yy = 12 * wind(s * 0.56)
            with tr(c, xx, yy, 12 - 4 * s):
                ball(c, 148, INK)
                ball(c, 135, RED, 4)
                with tr(c):
                    clip(c, 0, 0, 123)
                    c.scale(0.27, 0.27)
                    hills(c, t, 7 + s, False, True)
                    moth(
                        c,
                        t,
                        -105 + 167 * sin(1.6 * s),
                        -84 - 101 * sin(t * 2),
                        0.37,
                        54,
                        flap(t, 2) * 0.63,
                    )
                dot(c, 66, -64, 31, alpha(MILK, 0.68))
                dot(c, 98, -31, 8, MILK)
        for side in (-1, 1):
            with tr(c, 0, 0, 0, 1, side):
                h = 1 - close
                with tr(c):
                    clip(c, 0, 0, 190)
                    path(
                        c,
                        curve(
                            (-194, -250),
                            (-194, 0),
                            (-118, -222 * h, 118, -222 * h, 194, 0),
                            (194, -250),
                            (),
                        ),
                        INK,
                    )
                    path(
                        c,
                        curve((-194, 0), (-118, -222 * h, 118, -222 * h, 194, 0)),
                        GOLD,
                        2.6,
                    )
    for j in range(3):
        q = t - 139.83 - j * 0.3
        x = 1014 - 576 * out(0, 0.82, q)
        pin(c, x + 31 * j, 95 + 100 * j, 64 + 26 * j, 706, 9, RED, PAPER)
    dust(c, t, PAPER, 96, 0.67)
    window(c, t)


def preposition(c, t, low, mid, air, voc, pitch):
    s = t - 142.5
    f = S(145.79, 146.9, t)
    field(c, linear(0, -540, 0, 550, NIGHT, BLACK, NIGHT))
    shift_out = S(146.03, 146.66, t)
    with tr(
        c,
        -489 * shift_out,
        91 - 124 * shift_out,
        6 - 10 * S(142.5, 146.15, t) + 4 * shift_out,
        0.82 + 0.29 * S(143.14, 145.82, t) - 0.43 * shift_out + 0.03 * low,
    ):
        for side in [-1, 1]:
            with tr(c, 818 * side, 0):
                wheel(c, side * s * 60, 385, TEAL, NIGHT, RED)
                wheel(c, -side * s * 81, 242, INK, GOLD, RED)
            arm(c, 532 * side, 0, side * 90, 1065, 184, INK, MILK, TEAL)
        for k in [-1, 1]:
            with tr(c, 0, k * 378):
                for j in range(-2, 3):
                    with tr(c, 289 * j, 0):
                        y = 19 + 22 * pulse(t - 0.25 * j, 0.5)
                        arm(c, 0, k * y, 180 if k > 0 else 0, 895, 126, INK, TEAL, RED)
        rect(c, -634, -291, 1268, 582, BLACK)
        rect(c, -615, -272, 1230, 544, GOLD, 5)
        rect(c, -599, -257, 1198, 514, MILK, 1.4)
        for x in [-568, 568]:
            for y in [-225, 225]:
                bearing(c, x, y, 14, ORANGE, INK)
        with tr(c):
            c.clipRect(Rect(-511, -190, 1022, 380))
            shift = S(146.13, 146.52, t)
            for i, txt in enumerate(["For", "On"]):
                y = 381 * (i - shift)
                rect(
                    c,
                    -511,
                    y - 189,
                    1022,
                    378,
                    linear(0, y - 189, 0, y + 189, BONE, MILK, PAPER, BONE)
                    if i == 0
                    else RED,
                )
                say(c, txt, 0, y - 6, 250, INK if i == 0 else MILK, "b", 830, track=7)
            rect(c, -511, -3, 1022, 6, alpha(BLACK, 0.58))
            for x in [-494, 494]:
                rect(c, x - 11, -36, 22, 72, BLACK)
                rect(c, x - 7, -24, 14, 39, BONE)
        for k in [-1, 1]:
            for j in range(-4, 5):
                dot(c, j * 90, 223 * k, 8, RED if (int(t * 8) + j) % 4 == 0 else STEEL)
        for j in range(2):
            with tr(c, 0, 0, 0, 1 if j else -1, 1):
                q = out(142.5 + 0.4 * j, 143.59 + 0.4 * j, t)
                pin(
                    c, 879 - 421 * q + 1162 * f, 281 - 142 * q, 113, 518, 10, RED, PAPER
                )
    tickets(c, t)


def tickets(c, t):
    s = t - 142.5
    if s < 2.31:
        slide = S(143.13, 143.64, t)
        # The clerk relabels twenty in full view. The torn edge arrives
        # before the last two cards leave the press.
        lifts = [S(a, a + 0.46, t) for a in (143.21, 143.50, 143.8, 144.14)]
        # Inspection cards click out of the way to reveal the drum.
        for j in range(4):
            sd = 1 - 2 * (j % 2)
            g = lifts[j]
            with tr(c, (j - 1.5) * 480, sd * 1240 * g):
                rect(c, -240, -600, 480, 1200, BONE)
                rect(c, -233, -600, 466, 1200, PAPER)
                line(c, 0, -600, 0, 600, STEEL, 1.5)
                if j != 2:
                    label(c, "%02d" % (17 + j), 0, -332, 57, INK, wt=2)
                else:
                    # Vacant registration holes where the old ticket was held.
                    for k in (-1, 1):
                        dot(c, 64 * k, -333, 8, STEEL)
                    line(c, -99, -333, 99, -333, STEEL, 1.7)
                with tr(c, 0, -20, -18 + sd * 12 * s, 0.51):
                    instrument(c, t, 1, INK, PAPER, RED)
                    if j == 0:
                        drawheart(c, t)
                    if j == 1:
                        lens(c, t, 0.84, 0.5, 0, 0.4)
                    if j == 2:
                        moth(c, t, 0, -30, 0.81, -9 * slide, 6 + 61 * slide, 5, 9)
                    if j == 3:
                        simulacrum(
                            c,
                            t,
                            0,
                            0,
                            0.78,
                            0,
                            26 * (1 - slide) + 33 * bump(143.11, 143.62, t),
                            3,
                        )
                seal(c, 2, 0, 326, 98, "PASS", RED)
        # Brass shuttle under the ticket. The label itself travels in the clear.
        if t < 144.4:
            q = bump(143.06, 143.75, t)
            for h in (-1, 1):
                line(
                    c,
                    240,
                    -332 + 15 * h,
                    240 + 480 * q,
                    -332 + 15 * h,
                    alpha(INK, q),
                    4,
                )
            with tr(
                c,
                240 + 480 * slide + 14 * bump(143.61, 143.77, t),
                -332 - 1240 * lifts[3] - 44 * q,
                -5 * q,
                0.94 + 0.15 * q,
            ):
                drawer_tab(c, 0, 0, lift=q)
    cards(c, t)
    dust(c, t, PAPER, 103, 1)


def reverse(c, t, low, mid, air, voc, pitch):
    s = t - 147.5
    # The drawer from plate nineteen has rotated. It now holds the observer.
    field(c, BLACK)
    rot = -180 * (1 - out(147.98, 149.35, t))
    z = 2.87 - 1.735 * out(148, 149.35, t) + 0.50 * S(151.14, 153, t)
    with tr(c, 0, -9, rot, z):
        mount(c, t, blank=True)
        instrument(c, t * 0.52, 0.82, STEEL, INK, RED, rich=False)
        f = out(147.54, 148.34, t)
        for j in range(4):
            a = 33 + 90 * j + 5 * sin(t * 3.4)
            if j == 2:
                a += 20 * S(148, 148.73, t)
            x, y = polar(761 - 411 * f + 131 * S(149.85, 151.76, t), a)
            arm(c, x, y, a + 90, 940, 61, INK, MILK, RED)
        # The attempted gesture now hits a physical stop at the pin.
        b = 7 + 42 * bump(148.3, 148.9, t) + 28 * bump(149.8, 150.27, t)
        b += (
            24 * bump(150.65, 151.1, t)
            + 13 * bump(151.19, 151.55, t)
            + 6 * bump(151.61, 151.85, t)
        )
        with tr(
            c,
            0,
            0,
            (1 - S(148.35, 149.36, t)) * 7 * wind(2 * s) + 2 * bump(150.68, 151.2, t),
        ):
            simulacrum(c, t, 0, -17, 1.12 + 0.035 * low, 0, b, 6 * sin(2 * s), mid)
        g = out(148.07, 148.47, t)
        pin(
            c,
            473 * (1 - g),
            -31 - 772 * (1 - g),
            31 + 12 * sin(t * 4) * (1 - S(148.28, 149.4, t)),
            328,
            7,
            RED,
            INK,
            43,
        )
        burst(c, t - 148.29, 0, -28, RED, 65, 0.82)
        if t > 150:
            for j in range(9):
                with tr(c, rot=40 * j + 7 * s):
                    f2 = out(150 + j * 0.2, 150.36 + j * 0.2, t)
                    pin(c, 0, -756 + 605 * f2, 13 + 4 * wind(t), 492, 4, RED, INK, 18)
    if t > 152:
        ball(c, 1152 * S(152.31, 153, t), BLACK)
    testimony(c, t)
