"""Relief printing and curved baselines. All coordinates on the original plate."""

from .etch import (
    BLACK,
    BLUE,
    CHERRY,
    CYAN,
    GOLD,
    INK,
    MILK,
    ORANGE,
    PAPER,
    RED,
    STEEL,
    TAU,
    TEAL,
    Rect,
    S,
    alpha,
    arc,
    ball,
    bump,
    cos,
    d,
    dot,
    hatch,
    label,
    line,
    mix,
    out,
    path,
    poly,
    rect,
    sin,
    ticks,
    tr,
    u,
)
from .instrument import bearing, pin, registration
from .punch import run, say, settype, sort


def arcwords(c, s, x, y, h, bend, ink=INK, cut="r", fit=1500, track=0, sweep=1):
    """A shallow arc through x, y; bend measured at the ends, in degrees."""
    p, w, seq = run(s, cut, track)
    sx = min(h / 100, fit / w)
    rad = w * sx / (2 * d * bend)
    for j, (k, v, a) in enumerate(seq):
        g = out(j / len(s) * 0.68, j / len(s) * 0.68 + 0.32, sweep)
        if g < 0.001:
            continue
        phi = (v + a * 0.5 - w * 0.5) * sx / rad
        with tr(
            c,
            x + rad * sin(phi),
            y + rad * (1 - cos(phi)) + (1 - g) * 32,
            phi / d,
            sx * g,
            h * 0.01 * g,
        ):
            c.translate(-a * 0.5, -53)
            if ink == BLACK:
                path(c, sort(k, cut)[0], ink, 17, True)
            path(c, sort(k, cut)[0], ink)


def tickline(c, x, y, w, f, ink, accent=RED, n=40):
    line(c, x, y, x + w, y, ink, 1.65)
    for j in range(n + 1):
        x0 = x + j * w / n
        line(c, x0, y, x0, y + (15 if j % 5 == 0 else 6), ink, 2 if j % 5 == 0 else 1.4)
    x0 = x + w * f
    dot(c, x0, y, 9, accent)
    dot(c, x0, y, 3, ink)


def impact(t):
    return (
        1
        + 0.28 * (1 - S(-0.12, 0.015, t))
        - 0.048 * bump(0.015, 0.11, t)
        + 0.025 * bump(0.11, 0.21, t)
    )


def stamp(c, s, x, y, h, w, ink=CHERRY, dt=1, rot=-9, paper=None):
    if dt < -0.095:
        return
    ink = alpha(ink, S(-0.1, -0.007, dt))
    with tr(c, x, y, rot, impact(dt)):
        if paper:
            rect(c, -w * 0.5, -h * 0.5, w, h, paper)
        for i, sw in [(0, 4), (10, 2)]:
            rect(c, -w / 2 + i, -h / 2 + i, w - 2 * i, h - 2 * i, ink, sw)
        say(c, s, 0, 0, 0.54 * h, ink, "b", w - 0.43 * h, track=5)


def triumph(c, t, q):
    # The left and right halves of the column will be reused for the last two breaths.
    for j in range(2):
        x, a, s, cut, col = [
            (-447, -0.04, "This was a", "r", INK),
            (447, 0.63, "triumph.", "i", CHERRY),
        ][j]
        with tr(c, x):
            c.clipRect(Rect(-337, -111, 674, 249))
            rect(c, -333, -99, 666, 232, alpha(PAPER, S(a - 0.1, a + 0.08, t)))
            settype(c, t, a, s, 0, -8, 112 if not j else 128, col, cut, 602, tempo=0.42)
    if t > 0.58:
        label(c, "P L A T E     0 1", 0, -254, 16, alpha(INK, q), track=2)
        label(c, "TYPE  SPECIMEN", 0, 226, 16, alpha(INK, q), track=5)


def record(c, t):
    # A docket advanced by the spindle. Cancel the old general-purpose seal.
    if t > 7.88:
        return
    f = out(3.86, 4.38, t)
    with tr(
        c,
        474 + 864 * (1 - f),
        -24 + 20 * sin(t) + 906 * S(7.22, 7.86, t),
        -5 + 2 * sin(t * 0.9),
    ):
        for j in [1, 0]:
            with tr(c, j * 19, j * 26):
                rect(c, -350, -354, 700, 708, alpha(BLACK, 0.47) if j else PAPER)
                for i in range(40):
                    for k in (-1, 1):
                        dot(
                            c,
                            -343 + i * 17.55,
                            k * 354,
                            6,
                            alpha(BLACK, 0.47) if j else PAPER,
                        )
        rect(c, -326, -327, 652, 654, INK, 2)
        label(c, "19    /    OBSERVATION", -278, -273, 20, INK, 0, 2.6)
        for i in range(13):
            line(c, 115 + i * 13, -293, 115 + i * 13, -252, INK, 3 + i * i % 7)
        line(c, -325, -220, 325, -220, INK, 2)
        settype(c, t, 4, "I'm making", 0, -131, 74, INK, "r", 544)
        settype(c, t, 4.78, "a note here:", 0, -17, 74, INK, "r", 548)
        tickline(c, -276, 65, 552, S(4, 5.81, t), INK)
        label(c, "00      /      01", 0, 277, 17, STEEL, track=4)
        dt = t - 5.94
        if dt > -0.095:
            with tr(c, 0, 185, -8, impact(dt)):
                rect(c, -397, -88, 794, 176, PAPER)
                stamp(c, "HUGE SUCCESS.", 0, 0, 172, 790, CHERRY, 0.22, 0)
    if t > 7.34:
        dot(c, 49, 62, 1306 * S(7.36, 8.16, t), alpha(RED, 0.16))


def margin(c, t):
    if not 8.47 < t < 15.5:
        return
    f = out(8.47, 9.16, t) * (1 - S(14.50, 15.04, t))
    # A travelling mask, divided like a micrometer; the words are set into the paper.
    x = -1690 + 1092 * f
    with tr(c, x, 15 + 37 * sin(t * 1.2), -2 - 0.8 * sin(t)):
        with tr(c, -166, 0):
            ball(c, 594, alpha(BLACK, 0.39))
            ball(c, 581, INK)
            ball(c, 574, PAPER)
            ball(c, 561, INK, 2.4)
            ticks(c, 553, 190, 13, INK, 1.6, 5, 2.25)
            arc(c, 512, -37, -37 + 74 * S(8.9, 13.66, t), RED, 6)
            with tr(c, rot=-37 + 74 * S(8.9, 13.66, t)):
                bearing(c, 554, 0, 15, RED, INK)
        label(c, "PL.  01     /     XIX", 4, -333, 16, STEEL)
        tickline(c, -245, -289, 500, S(8.75, 11.35, t), INK)
        settype(c, t, 8.87, "It's hard to", 0, -191, 76, INK, "r", 532)
        settype(c, t, 9.88, "overstate", 0, -79, 88, INK, "r", 555)
        settype(c, t, 11.4, "my", 0, 41, 78, CHERRY, "i")
        settype(
            c, t, 11.93, "satisfaction.", -27, 171, 90, CHERRY, "i", 523, tempo=0.48
        )
        for k in [-1, 1]:
            line(c, k * 110, 76, k * 236, 76, CHERRY, 1.8)
            dot(c, k * 236, 76, 4, CHERRY)
        registration(c, 0, 323)


def motto(c, t):
    # Straightedges cut into either side of the specimen. The two grammatical halves
    # close toward each other on the same ratchet as the examining arms.
    for j in range(2):
        sign = 2 * j - 1
        f = out(15.88 + 0.28 * j, 16.35 + 0.38 * j, t)
        x = sign * (657 + 697 * (1 - f) + 650 * S(23.51, 23.88, t))
        with tr(c, x, 0):
            rect(c, -320, -157, 640, 317, INK if j else PAPER)
            col = PAPER if j else INK
            for y in [-156, 156]:
                line(c, -320, y, 320, y, col, 3)
            for k in range(11):
                dx = (k - 5) * 50
                line(c, dx, -133, dx, -111 + (12 if k == 5 else 0), col, 2)
                line(c, dx, 133, dx, 111 - (12 if k == 5 else 0), col, 2)
            dot(c, -250 + 500 * ((t * 0.5) % 1), -112, 7, RED)
            if t < 19.83:
                settype(
                    c,
                    t,
                    15.9 + 0.91 * j,
                    ("Aperture", "Science.")[j],
                    0,
                    -11,
                    93,
                    col,
                    "r",
                    504,
                )
            else:
                a = 19.9 + 1.67 * j
                settype(
                    c, t, a, ("We do what", "because")[j], 0, -52, 58, col, "r", 475
                )
                settype(
                    c,
                    t,
                    a + 0.71,
                    ("we must", "we can.")[j],
                    0,
                    42,
                    76,
                    CHERRY if not j else GOLD,
                    "i",
                    463,
                )
        bearing(c, x - sign * 313, 0, 24, RED, INK if not j else PAPER, t * 100)


def drawers(c, t):
    if 24.35 < t < 30.62:
        f = S(23.65, 28.54, t)
        ang = 5 * sin(f * TAU)
        y = (
            270
            + 438 * (1 - out(24.35, 24.99, t))
            - 39 * S(26, 28, t)
            - 226 * S(29.5, 30.47, t)
        )
        off = 1 - S(30.34, 30.56, t)
        with tr(c, 0, y, ang):
            # Sliding index between rows. Pull the field to black on 'Except'.
            a = S(28, 28.34, t)
            bg = mix(PAPER, BLACK, a)
            ink = mix(INK, MILK, a)
            with tr(c, 0, 0, 0, 1, max(0.002, off)):
                rect(c, -1250, -105, 2500, 210, bg)
                for k in [-1, 1]:
                    line(c, -1200, k * 94, 1200, k * 94, ink, 1.5)
                    line(c, -1200, k * 105, 1200, k * 105, BLACK, 4)
                    for j in range(6):
                        xx = k * (804 + j * 36)
                        dot(c, xx, 0, 9 if j % 3 else 15, ink, 2)
                if t < 28.17:
                    settype(c, t, 24.93, "For the good", -370, 0, 81, INK, "r", 630)
                    settype(c, t, 26.63, "of all of us", 351, 0, 88, CHERRY, "i", 628)
                else:
                    settype(
                        c,
                        t,
                        28.15,
                        "Except the ones who are",
                        -196,
                        0,
                        70,
                        ink,
                        "r",
                        1050,
                    )
                    settype(c, t, 29.5, "dead.", 586, -4, 100, ORANGE, "b", 330)
    if t > 30.42:
        gate_words(c, t)


def gate_words(c, t):
    # Top and bottom halves of the shuttle exchange colour but stay on the same pitch.
    a = 30.5 + 2 * int(max(0, t - 30.41) // 2)
    if a >= 38.5:
        return
    j = int((a - 30.5) * 0.5)
    start = [
        "But there's no sense",
        "over every",
        "You just keep on",
        "till you run out of",
    ][j]
    end = ["crying", "mistake.", "trying", "cake."][j]
    for k, (s, y, cut, ink) in enumerate(
        [(start, -405, "r", MILK), (end, 336, "i", GOLD if j < 2 else CYAN)]
    ):
        g = u(a - 0.085 + k * 0.91, a + 0.14 + k * 0.94, t)
        if g <= 0:
            continue
        h = 75 if not k else 102
        # arc shadows are separate relief impressions
        for dy, col in ((4, BLACK), (-1, BLACK), (0, ink)):
            arcwords(
                c,
                s,
                0,
                y + dy,
                h,
                (-1 if k else 1) * (15 + 3 * sin(t * 3)),
                col,
                cut,
                1140 if not k else 820,
                2,
                g,
            )


def pair(c, t, a, x=0, y=0, sz=1, ink=INK, hot=CHERRY, cap=False, stop=True, space=74):
    """Recurring answer. Acquired in two strokes, just like the pin."""
    with tr(c, x, y, 0, sz):
        settype(
            c,
            t,
            a,
            "Still" if cap else "still",
            -space,
            y * 0,
            118,
            ink,
            "r",
            399,
            1,
            track=4,
        )
        settype(
            c,
            t,
            a + 0.37,
            "alive" + ("." if stop else ""),
            space,
            0,
            129,
            hot,
            "i",
            485,
            0,
        )
        dot(c, 0, 0, 16 * S(a - 0.06, a + 0.19, t), hot)
        dot(c, 0, 0, 6 * S(a - 0.06, a + 0.19, t), ink)


def revolutions(c, t):
    """Upper jaw of a punch becomes the empty half of the wheel."""
    if t >= 44.07:
        return
    x = 444 + 26 * sin(t * 1.04) + 1366 * (1 - out(38.38, 39.02, t))
    with tr(c, x, -24 + 32 * sin(t), -4 * sin(0.94 * t)):
        # A non-circular counterform. Die-cut the right edge as if the
        # gears next to it could feed this card through the press.
        shape = [
            (-409, -379),
            (-347, -436),
            (432, -436),
            (432, 430),
            (-406, 430),
            (-406, 264),
            (-445, 222),
            (-445, -185),
            (-409, -220),
        ]
        with tr(c, 18, 29):
            poly(c, shape, alpha(BLACK, 0.38))
        poly(c, shape, INK)
        poly(c, shape, MILK, 5)
        with tr(c, s=0.976):
            poly(c, shape, TEAL, 2)
        for i in range(20):
            y0 = -377 + 39 * i
            rect(c, 362, y0, 36, 19, PAPER)
            rect(c, 362, y0, 36, 3, STEEL)
        for side in (-1, 1):
            line(c, -349, side * 260, 322, side * 260, TEAL, 2)
            for j in range(2):
                bearing(c, -333 + 629 * j, side * 370, 17, RED, PAPER, t * 113)
            hatch(c, -280, side * 368 - 8, 519, 17, 10, alpha(STEEL, 0.76), 3)
        label(c, "X I X", 0, -316, 21, MILK)
        for i in range(3):
            line(
                c,
                -314,
                -316 + 9 * i,
                -96,
                -316 + 9 * i,
                RED if i == int(4 * t) % 3 else TEAL,
                3,
            )
        for i in range(14):
            rect(c, 91 + 15 * i, -327, 7, 29, GOLD if i == int(t * 8) % 14 else STEEL)
        tickline(c, -281, 215, 562, (t % 2) / 2, PAPER)
        if t < 40.39:
            settype(c, t, 38.48, "And the", 0, -158, 67, PAPER, "r", 580)
            settype(c, t, 38.85, "science", 0, -29, 112, CYAN, "i", 631)
            settype(c, t, 39.53, "gets done", 0, 119, 69, PAPER, "r", 600)
        elif t < 42.38:
            settype(c, t, 40.46, "and you", 0, -158, 67, PAPER, "r", 580)
            settype(c, t, 40.89, "make a", 0, -47, 74, PAPER, "r", 610)
            settype(c, t, 41.58, "neat gun.", 0, 97, 105, GOLD, "i", 668)
        else:
            settype(c, t, 42.45, "For", 0, -160, 107, GOLD, "b")
            settype(c, t, 42.74, "the people", 0, -18, 73, PAPER, "r", 650)
            settype(c, t, 43.28, "who are", 0, 115, 75, PAPER, "r", 570)
        # Red pin-socket in each plate.
        pin(c, 0, 308, 69, 156, 4, RED, metal=PAPER)


def chorus_one(c, t):
    if t < 44 or t > 46.41:
        return
    f = S(43.92, 44.24, t) * (1 - S(45.83, 46.38, t))
    with tr(c, s=max(0.001, f)):
        ball(c, 485, INK)
        ball(c, 465, BLUE, 5)
        ball(c, 434, TEAL, 2)
        with tr(c, rot=50 * t):
            ticks(c, 451, 96, 14, MILK, 1.3, 4, 2.5)
        rect(c, -605, -121, 1210, 242, INK)
        for j in [-1, 1]:
            line(c, -603, j * 119, 603, j * 119, TEAL, 2)
            bearing(c, j * 574, 0, 14, RED, MILK)
        pair(c, t, 44.02, -13, -7, 0.97, PAPER, GOLD)
