"""Counterpoint I. The two holes are the same hole. A flight in 4 + 4 + 6 + 7."""

from math import cos, floor, pi, sin

from .creature import flap, moth
from .etch import (
    BLACK,
    BLUE,
    CYAN,
    GOLD,
    INK,
    MILK,
    NIGHT,
    ORANGE,
    PAPER,
    RED,
    TEAL,
    Rect,
    S,
    alpha,
    arc,
    ball,
    bump,
    clamp,
    d,
    dot,
    ellipse,
    field,
    gear,
    hit,
    line,
    out,
    polar,
    poly,
    pulse,
    radial,
    ticks,
    tr,
    travel,
    wind,
)
from .inscription import chorus_one, gate_words, revolutions
from .instrument import bearing, burst, dust, instrument, lens, pin, ring_gate, shutter


def route(q):
    return travel(
        q,
        (0, 0, 0, 0.02, 0),
        (0.41, -109, -68, 0.41, -48),
        (0.95, -369, -17, 0.56, -123),
        (1.5, -190, 176, 0.39, -218),
        (2.0, 162, -60, 0.47, -285),
        (2.5, 420, -59, 0.42, -234),
        (2.78, 665, 8, 0.33, -297),
        (3.23, 947, 26, 0.32, -291),
        (3.95, 1240, 5, 0.3, -302),
        (4.25, 1448, -83, 0.64, -319),
        (4.75, 1438, -113, 0.46, -390),
        (5.11, 1213, -76, 0.40, -474),
        (5.48, 991, 61, 0.43, -515),
        (5.87, 1126, 126, 0.53, -629),
        (6.18, 1485, 30, 0.48, -666),
        # The second approach is a refusal. A brake, recoil and involuntary pull.
        (6.52, 1696, -42, 0.56, -648),
        (6.67, 1714, -47, 0.54, -693),
        (6.94, 1609, -66, 0.49, -742),
        (7.14, 1593, -68, 0.48, -724),
        (7.29, 1707, -51, 0.42, -678),
        (7.50, 1980, 41, 0.27, -636),
        (7.74, 2215, 56, 0.47, -644),
        (8, 2387, -8, 0.54, -685),
    )


def passage(c, t, low, mid, air, voc, pitch):
    s = t - 31
    f = out(31, 31.69, t)
    field(c, radial(-81, -118, 1210, BLUE, NIGHT, BLACK))
    # The arm that failed to keep the animal now follows its breath.
    track = S(3.76, 5.95, s) * (1 - S(7.19, 7.92, s))
    brake = S(6.41, 6.65, s) * (1 - S(7.08, 7.34, s))
    with tr(
        c,
        -254 * track,
        38 * track,
        -8 * sin(s * pi / 2) + 11 * bump(4.19, 6.90, s),
        0.95 + 0.35 * track,
    ):
        # Perspective shifts the far aperture out of the frame as the animal brakes.
        c.skew(-0.15 * track, 0.033 * track)
        for h in (-1, 1):
            for i in range(8):
                q = s - 0.26 * i
                x = -500 + i * 137
                y = h * (814 - 218 * bump(2.26, 5.64, q) - 80 * low - 67 * sin(q * 2.8))
                with tr(c, x, y, 180 if h > 0 else 0):
                    line(c, 0, -868, 0, -26, BLACK, 44)
                    line(c, 0, -868, 0, -26, TEAL, 1.7)
                    bearing(c, 0, -26, 27, BLACK, CYAN, 81 * t)
                    poly(c, [(-13, 1), (0, 101), (13, 1)], CYAN)
                    dot(c, 0, 114, 6, ORANGE)
        for i in range(11):
            q = (0.5 * s + i * 0.237) % 1
            r = 35 + 512 * q
            with tr(c, rot=15 * i + 7 * s):
                arc(c, r, 210, 237, alpha(MILK, 0.42 * (1 - q)), 2.3)
                dot(c, *polar(r, 237), 3.6, alpha(MILK, 1 - q))
        for j in range(18):
            r = 160 + j * 57 - (18 * low + 9 * sin(t * 5 + j * 0.2))
            with tr(c, rot=8 * s + j * 3):
                for k in (0, 180):
                    arc(c, r, k, k + 110, alpha(CYAN, 0.21), 1.45)
                    dot(c, *polar(r, k), 3 + air * 3, alpha(MILK, 0.56))
        for side in [-1, 1]:
            with tr(c, side * 653, 0):
                line(c, 0, -800, 0, 800, alpha(PAPER, 0.34), 2)
                for j in range(5):
                    x = side * (187 + 18 * j)
                    line(c, x, -800, x, 800, alpha(PAPER, 0.24), 2)
                r = 1 + 0.045 * pulse(t, 1, 11)
                ring_gate(
                    c,
                    t,
                    0,
                    0,
                    154 * r,
                    352 * r,
                    0,
                    CYAN if side < 0 else ORANGE,
                    BLACK,
                    MILK,
                    True,
                )
                for i in range(4):
                    f2 = (i * 0.25 + s * 0.5) % 1
                    ellipse(
                        c,
                        0,
                        0,
                        164 + f2 * 125,
                        428 + f2 * 215,
                        alpha(TEAL if side < 0 else ORANGE, (1 - f2) * 0.66),
                        2,
                    )
        track_points = [route(max(0, s - (58 - i) * 0.034)) for i in range(59)]
        for side in (1, -1):
            off = 0 if side == 1 else -1310
            with tr(c):
                c.clipRect(Rect(-655 if side == -1 else -1400, -1400, 2055, 2800))
                for j in range(9):
                    pts = []
                    for x, y, z, a in track_points:
                        pts.append(
                            (
                                x + off + (j - 4) * 5 * z * cos(a * d),
                                y + (j - 4) * 5 * z * sin(a * d),
                            )
                        )
                    poly(
                        c,
                        pts,
                        [ORANGE, ORANGE, RED, RED, MILK, GOLD, RED, RED, RED][j],
                        3 if j == 4 else 1.45,
                        False,
                    )
                    if j == 4:
                        for k, pt in enumerate(pts[::6]):
                            dot(c, *pt, 3 + k * 0.38, PAPER)
                x, y, z, a = route(s)
                if x + off > -1200 and x + off < 1200:
                    moth(
                        c,
                        t,
                        x + off,
                        y,
                        z,
                        a,
                        flap(t, 2.0) * 0.84 * (1 - brake)
                        + brake * (12 + 5 * wind(6 * t))
                        + 17 * bump(7.30, 7.49, s),
                        wind(t * 2) * 14 - 18 * bump(6.59, 7.11, s),
                        17 + pitch * 24 + 13 * brake,
                        shadow=24,
                    )
            ring_gate(
                c,
                t,
                side * 653,
                0,
                154,
                352,
                0,
                CYAN if side < 0 else ORANGE,
                BLACK,
                MILK,
            )
        if s > 6.25:
            # Radial flow reverses before the body accelerates.
            for j in range(11):
                g = clamp((s - 6.43 - 0.048 * j) / 0.49)
                if not 0 < g < 1:
                    continue
                y0 = (j % 2 * 2 - 1) * (118 + 28 * (j % 4))
                x0 = 281 + 366 * g * g
                line(
                    c,
                    x0 - 123 * g,
                    y0,
                    x0,
                    y0 * 0.88,
                    alpha(GOLD, 0.72 * sin(g * pi)),
                    2,
                )
        for i, at in enumerate([2.76, 2.98, 7.43, 7.54]):
            burst(c, s - at, 650 * (-1) ** i, 0, GOLD if i % 2 == 0 else CYAN, 40, 0.6)
    dust(c, t, MILK, 238, 4)
    if f < 1:
        shutter(c, t, 0, 0, 195 + 980 * f, BLACK, TEAL, RED)
    if t > 38.45:
        dot(c, 985, 0, 2332 * S(38.45, 39.14, t), PAPER)
        revolutions(c, t)
    else:
        gate_words(c, t)


def wheel(c, t, r, col=INK, light=PAPER, red=RED, n=40):
    with tr(c, rot=t, s=r / 250):
        ball(c, 232, col, 29)
        gear(c, 239, n, 23, 25, col)
        ball(c, 231, light, 2)
        for k in range(8):
            with tr(c, rot=k * 45):
                poly(c, [(-28, 0), (28, 0), (13, -220), (-13, -220)], col)
                line(c, 0, -67, 0, -207, light, 2)
                bearing(c, 0, -234, 9, col, light)
        ball(c, 70, col)
        ball(c, 53, light, 2)
        bearing(c, r=34, col=red, rim=col)


def plunge(c, t, low, mid, air, voc, pitch):
    s = t - 39
    field(c, PAPER)
    x = -340 * sin(s * 1.07)
    y = 114 * sin(s * 1.27 - 0.6)
    with tr(c, -400 + x * 0.36 + 415 * S(43, 45, t), y, 21 * sin(s * 0.78)):
        for i in range(12):
            r = 75 * 1.32 ** (i + (s * 1.5) % 1)
            if r > 1980:
                continue
            with tr(c, rot=s * 39 + 16 * (i + (s * 1.5) % 1)):
                ball(c, r, alpha(INK, clamp(r / 300) * 0.27), 2)
                if r > 180:
                    ticks(
                        c,
                        r,
                        96,
                        r * 0.03,
                        alpha(INK, 0.47),
                        max(0.7, r * 0.0025),
                        4,
                        2.7,
                    )
        for j in range(4):
            a = j * 90 + 68 + 22 * s
            rr = 786 + 116 * sin(s * 1.5 + j * 0.2) - 38 * low
            with tr(c, *polar(rr, a)):
                wheel(c, -60 * s + a, 412, INK, PAPER, RED)
        instrument(c, s, 1 - 0.105 * sin(s) + 0.027 * low, BLUE, INK, RED)
        r = 145 + 32 * low + 1267 * S(43.7, 45.16, t)
        ball(c, r + 18, INK)
        ball(c, r, BLUE)
        ball(c, r * 0.81, INK)
        ball(c, r * 0.47, CYAN, 3)
        ticks(c, r * 0.93, 84, 11, PAPER, 1.5)
        for i in range(10):
            at = i * 0.5 + 0.25
            f = S(at - 0.2, at + 0.25, s)
            if f:
                a = (i * 137.5 - 55 + s * 29) % 360
                x1, y1 = polar(1083 - 766 * f + 700 * S(43, 45, t), a)
                pin(c, x1, y1, a + 90, 705, 5 + 4 * hit(s - at), RED, cast=51)
        a = -107 * s + 38
        rad = 331 + 52 * wind(1.35 * s)
        r0 = rad * (1 - S(42.8, 45, t))
        px, py = polar(r0, a)
        for j in range(3):
            arc(c, r0 + j * 6, a, a + 117, RED, 2 + j)
        z = 0.54 + 0.14 * sin(s * 4) + 0.23 * bump(41.5, 43.4, t)
        moth(
            c,
            t,
            px,
            py,
            z * (1 - S(44.25, 45, t)),
            a,
            flap(t, 2) * 0.85,
            21 * sin(s * 4),
            19 + 8 * mid,
            shadow=25,
        )
    dust(c, t, INK, 103, 3)
    revolutions(c, t)
    chorus_one(c, t)


def corridor(c, t, low, mid, air, voc, pitch):
    s = t - 45
    field(c, BLACK)
    x = 338 * sin(s * 0.95) * (1 - S(49.5, 52, t))
    y = -147 * sin(s * 1.62)
    with tr(c, x, y, 15 * s + 25 * sin(s * 0.73)):
        for i in range(9):
            p = i + (s * 1.21) % 1
            r = 19 * 1.775**p
            if r > 1840:
                continue
            j = i - floor(s * 1.21)
            col = [BLUE, RED, MILK, TEAL][j % 4]
            with tr(c, s=r / 450):
                ball(c, 370, col, 144)
                ball(c, 382, INK, 94)
                ball(c, 416, col, 4)
                ticks(c, 400, 96, 19, col, 3.3, 6, 2.6)
                if r > 232:
                    for k in range(12):
                        with tr(c, rot=k * 30 + 18 * s * (-1) ** j + j * 13):
                            bearing(c, 0, -369, 22, INK, col, s * 293)
                            if j % 2 == 0:
                                line(c, 0, -344, 0, -271, INK, 12)
                                line(c, 0, -344, 0, -271, col, 3)
                                dot(c, 0, -270, 10, col)
        ball(c, 45 + 19 * low, BLACK)
        ball(c, 36 + 13 * low, RED)
        if s < 5:
            a = -s * 105
            m = 88 + 251 * S(45, 48, t) - 292 * S(48.38, 50, t)
            for j in range(4):
                with tr(c, rot=90 * j + a):
                    z = (0.123 + 0.257 * S(45, 47.85, t)) * (1 - S(48.5, 50, t))
                    moth(
                        c,
                        t,
                        0,
                        -m,
                        z,
                        60,
                        flap(t, 2, j * 0.64) * 0.73,
                        12,
                        23,
                        style=0 if j == 0 else 2,
                    )
        q = S(48.63, 51.82, t)
        if q:
            ball(c, 1403 * q, RED)
            ball(c, 1352 * q, INK)
            instrument(c, -4 * s, 2.6 * q, ORANGE, INK, MILK)
            lens(c, t, 2 * q, 0.16 + 0.26 * mid, 0.5 * wind(t), 0, RED)
    dust(c, t, MILK, 140, 2)
    chorus_one(c, t)
