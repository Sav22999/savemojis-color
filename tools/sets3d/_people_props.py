"""SavEmojis Color 3D (B) — people: the things people wear and hold (stethoscope, laptop, flask, microphone, palette,
gavel, wrench, chalkboard, wheat, frying pan, magnifying glass…), each a small real object with volume, drawn in the
bust frame (128 grid)."""

import math

from sets3d._people_kit import *  # noqa: F401,F403
from sets3d._people_engine import cloth

METAL = dict(hi='#ffffff', light='#eef1f5', base='#c9ced6', shade='#949ca8', deep='#5e6672', bounce='#a8b0bc')
DARK = dict(hi='#8a909c', light='#5e6470', base='#3a3f4c', shade='#2a2e38', deep='#16181e', bounce='#30343f')
WOOD = dict(hi='#e8b884', light='#c88a52', base='#a46a38', shade='#7e4c24', deep='#5a3214', bounce='#8e5a30')
GOLD_M = dict(hi='#fff7c2', light='#ffe25a', base='#ffc21a', shade='#f09a0c', deep='#c86e06', bounce='#f2a83a')


def tube_along(art, pts, w, m, op=None):
    """A soft tube along a polyline (a cable, a handle): a strip with a light along its upper edge."""
    curve = smooth_pts(pts, 5, closed=False) if len(pts) > 2 else pts
    out = [path(pd(strip(curve, w, .05)), m['shade'] if op is None else m['shade'], op)]
    off = [(x - w * .18, y - w * .22) for x, y in curve]
    out.append(path(pd(strip(off, w * .45, .3)), m['light'], .8 if op is None else op))
    return out


def stethoscope(art):
    """A stethoscope round the neck: the dark tube hanging on both sides of the collar, the silver chest piece on the
    right, the ear tubes on the left."""
    t = DARK
    out = []
    # bold: a thick tube in strong blue-black and a big shining chest piece (the emoji's sign)
    t = ramp('#2a3a5a')
    out += tube_along(art, [(45, 90), (40, 104), (44, 116), (54, 121)], 5, t)
    out += tube_along(art, [(83, 90), (88, 104), (84, 114), (76, 121)], 5, t)
    out += tube_along(art, [(54, 121), (64, 125), (74, 121)], 4.6, t)
    out.append(circle(75, 124, 9, '#3a2a1a', .25))
    out.append(circle(74, 123, 8.4, art.ball(METAL, .35, .3, .85)))
    out.append(circle(74, 123, 4.8, art.ball(ramp('#7a828e'), .6, .6, .9)))
    out.append(circle(71.6, 120.6, 1.8, WHITE, .9))
    return out


def laptop(art, logo='#e8577a', y=84):
    """The approved laptop of 👩‍💻 seen from behind: an aluminium lid with a heart, its edge and base below."""
    lid = rounded_pts([(18, y), (110, y), (110, y + 42), (18, y + 42)], 6, 3)
    out = [path(pd([(14, y + 44), (114, y + 44), (110, y + 40), (18, y + 40)]), '#8b929c')]
    out.append(path(pd(lid), art.lin([(0, '#f2f4f7'), (.45, '#d3d8df'), (1, '#9ea6b1')])))
    out.append(path(pd(lid), art.lin([(0, WHITE, .5), (.25, WHITE, 0), (.75, '#000000', 0), (1, '#000000', .12)], 0, 0, 1, 0)))
    out.append(path(pd([(24, y + 2), (40, y + 2), (26, y + 38), (20, y + 38)]), WHITE, .3))
    out.append(path(cd(heart_pts(64, y + 21, 6, 0)[::3]), art.ball(ramp(logo), .4, .3, .8)))
    return out


def flask(art, x, y, s=1.0, liquid='#5fd16a'):
    """An Erlenmeyer flask: clear glass, coloured liquid with a bright meniscus, a highlight down the side."""
    def P(a, b):
        return x + a * s, y + b * s
    glass_pts = [P(-4, -22), P(4, -22), P(4.5, -12), P(14, 6), P(14, 10), P(-14, 10), P(-14, 6), P(-4.5, -12)]
    out = [ellipse(x + 1, y + 11 * s, 15 * s, 3 * s, art.fade('#1a3a2a', .3))]
    out.append(path(cd(glass_pts, k=.4), '#dff4ff', .55))
    liq = [P(-10.2, -2), P(10.2, -2), P(14, 6), P(14, 10), P(-14, 10), P(-14, 6)]
    out += vol(art, liq, ramp(liquid), lighter(liquid, .5), .35, .2, .85, edge=.3, hl=0, k=.4)
    out.append(ellipse(x, y - 2 * s, 10.2 * s, 1.6 * s, lighter(liquid, .45)))
    out.append(path(cd([P(-4, -24), P(4, -24), P(5, -21), P(-5, -21)], k=.5), '#cfd8e2'))
    out.append(path(pd(strip([P(-2.6, -18), P(-4, -8), P(-10, 6)], 1.8 * s, .3)), WHITE, .75))
    out.append(circle(x + 4 * s, y + 3 * s, 1.4 * s, WHITE, .7))
    out.append(circle(x - 2 * s, y + 6 * s, 1 * s, WHITE, .6))
    return out


def microphone(art, x, y, rot=0, s=1.0):
    """A hand-held microphone: the round mesh head (with a light) on a dark tapered handle."""
    def P(a, b):
        c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        return x + (a * c - b * sn) * s, y + (a * sn + b * c) * s
    out = [path(cd([P(-3.2, 0), P(3.2, 0), P(2.4, 22), P(-2.4, 22)], k=.4), art.tube(DARK, 0, 0, 1, 0))]
    out.append(path(cd([P(-4.2, -1), P(4.2, -1), P(4, 2.4), P(-4, 2.4)], k=.5), art.tube(METAL, 0, 0, 1, 0)))
    hx, hy = P(0, -7)
    out.append(circle(hx, hy, 7.4 * s, art.ball(ramp('#8a929e'), .38, .32, .85)))
    for a in (-4, 0, 4):
        q0, q1 = P(a, -13.5), P(a, -.5)
        out.append(path(pd(strip([q0, q1], .9 * s, .3)), '#4a505c', .4))
    out.append(spec(art, hx - 2.4 * s, hy - 2.6 * s, 2.6 * s, 1.8 * s, -30, .8))
    return out


def palette(art, x, y, s=1.0):
    """An artist's palette: a wooden kidney shape with a thumb hole and blobs of paint."""
    def P(a, b):
        return x + a * s, y + b * s
    pts = [P(-20, -4), P(-12, -14), P(4, -16), P(18, -10), P(22, 0), P(16, 10), P(2, 13), P(-6, 8), P(-12, 12), P(-20, 8)]
    hole = ellipse_pts(x - 10 * s, y + 3 * s, 3.4 * s, 2.8 * s, 12)[::-1]
    out = [path(cd([(px + 1, py + 2) for px, py in pts]), '#3a2010', .25)]
    out += vol(art, pts, dict(hi='#fff0d6', light='#f2d4a8', base='#e0b47e', shade='#c08e58', deep='#92643a', bounce='#c89a64'),
               '#fff0d0', .36, .25, .9, edge=.3, hl=.3, holes=[hole])
    for (a, b), col in (((-8, -8), '#e8344a'), ((2, -10), '#ffc21a'), ((11, -6), '#3a7ae0'), ((14, 3), '#2fb57a'), ((4, 5), '#ffffff')):
        cx, cy = P(a, b)
        out.append(ellipse(cx, cy, 3.6 * s, 3 * s, art.ball(ramp(col), .35, .3, .8)))
    return out


def brush(art, x0, y0, x1, y1, tip='#3a7ae0'):
    """A paint brush from the handle end (x0, y0) to the tip (x1, y1)."""
    out = [path(pd(strip([(x0, y0), (x1, y1)], 3, .05)), art.tube(WOOD, 0, 0, 1, 0))]
    mx, my = x0 + (x1 - x0) * .72, y0 + (y1 - y0) * .72
    out.append(path(pd(strip([(mx, my), (x0 + (x1 - x0) * .82, y0 + (y1 - y0) * .82)], 3.4, .02)), '#c9ced6'))
    out.append(path(cd([(x0 + (x1 - x0) * .82 - 1.8, y0 + (y1 - y0) * .82), (x1, y1), (x0 + (x1 - x0) * .82 + 1.8, y0 + (y1 - y0) * .82)], k=.6),
                    tip))
    return out


def gavel(art, x, y, rot=-30, s=1.0):
    """A judge's gavel: a wooden barrel head with two gold bands on a turned handle."""
    def P(a, b):
        c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        return x + (a * c - b * sn) * s, y + (a * sn + b * c) * s
    out = [path(pd(strip([P(0, 0), P(0, 30)], 3.4 * s, .05)), art.tube(WOOD, 0, 0, 1, 0))]
    head = [P(-12, -5), P(12, -5), P(13, 0), P(12, 5), P(-12, 5), P(-13, 0)]
    out += vol(art, head, WOOD, '#f0c090', .38, .25, .85, edge=.3, hl=.35, k=.6)
    for a in (-8, 8):
        out.append(path(pd([P(a - 1.2, -5.2), P(a + 1.2, -5.2), P(a + 1.2, 5.2), P(a - 1.2, 5.2)]), art.lin([(0, '#ffe25a'), (1, '#c87a06')])))
    return out


def wrench(art, x, y, rot=-35, s=1.0):
    """An open-end spanner: a long flat steel shaft, at the top a round head with its open jaw (a U notch) and, at
    the bottom, a ring end; one solid piece."""
    def P(a, b):
        c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        return x + (a * c - b * sn) * s, y + (a * sn + b * c) * s
    plus = (('cap', P(0, -12), P(0, 26), 3.4 * s, 3.4 * s), ('ell', *P(0, -15), 8 * s, 8 * s, 0), ('ell', *P(0, 28), 6 * s, 6 * s, 0))
    minus = (('poly', (P(-3.6, -14), P(3.6, -14), P(4.2, -30), P(-4.2, -30))), ('ell', *P(0, 28), 2.8 * s, 2.8 * s, 0))
    regs = outline_ops(plus, minus, (), .8, .35)
    out = []
    for reg in regs:
        out += vol(art, list(reg[0]), METAL, '#ffffff', .38, .3, .85, edge=.3, hl=.4, holes=[list(h) for h in reg[1]], bs=True)
    out += pcrease(art, [P(0, -6), P(0, 8), P(0, 20)], 1.6 * s, '#6e7684', .45, soft=False)
    return out


def bottle(art, x0, y0, x1, y1, w=8.0, milk='#fff6e0', ring='#ffb43a'):
    """A baby bottle from its teat (x0, y0) to its bottom (x1, y1): a rounded clear body with the milk inside, a
    coloured screw ring, the soft teat."""
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    px, py = -uy, ux

    def P(a, b):
        return x0 + ux * a + px * b, y0 + uy * a + py * b
    out = []
    teat = [P(0, 0), P(2, -2.2), P(5, -2.4), P(7, -3.2), P(7, 3.2), P(5, 2.4), P(2, 2.2)]
    out.append(path(cd(teat, k=.7), art.ball(ramp('#f2c48a'), .35, .3, .8)))
    body_ = [P(11, -w / 2), P(L - 2, -w / 2), P(L, -w / 2 + 2), P(L, w / 2 - 2), P(L - 2, w / 2), P(11, w / 2)]
    out.append(path(cd(body_, k=.5), art.lin([(0, '#eef6ff'), (1, '#a8c4e0')], 0, 0, 1, 1)))
    m_ = [P(L * .45, -w / 2 + 1), P(L - 2.4, -w / 2 + 1), P(L - 1, -w / 2 + 2.6), P(L - 1, w / 2 - 2.6), P(L - 2.4, w / 2 - 1), P(L * .45, w / 2 - 1)]
    out.append(path(cd(m_, k=.5), milk))
    out += vol(art, [P(6.5, -w / 2 - .6), P(12, -w / 2 - .6), P(12, w / 2 + .6), P(6.5, w / 2 + .6)], ramp(ring), lighter(ring, .5),
               .4, .3, .9, edge=.3, hl=0, k=.4)
    for k in (.55, .7, .85):
        out.append(path(pd(strip([P(L * k, -w / 2 + .6), P(L * k, -w / 2 + 2.2)], .8, .02)), '#9aa8b8', .7))
    out.append(path(pd(strip([P(14, -w / 2 + 1.4), P(L - 4, -w / 2 + 1.4)], 1.2, .3)), '#ffffff', .8))
    return out


def chalkboard(art):
    """A green chalkboard on the wall behind, in a wooden frame, with chalk marks (a sum and a curve)."""
    out = [rect(4, 6, 120, 74, 5, art.lin([(0, '#c88a52'), (1, '#8e5a30')]))]
    out.append(rect(8, 10, 112, 66, 3, art.lin([(0, '#3f7a5a'), (1, '#2a5a40')], 0, 0, 1, 1)))
    ch = '#eef6ee'
    for pts, w in (([(14, 24), (22, 24)], 2.2), ([(18, 20), (18, 28)], 2.2), ([(26, 24), (34, 24)], 2.2),
                   ([(98, 22), (104, 16), (110, 22), (116, 16)], 2.2), ([(14, 36), (30, 36)], 2), ([(100, 32), (114, 32)], 2)):
        out.append(path(pd(strip(smooth_pts(pts, 4, False) if len(pts) > 2 else pts, w, .15)), ch, .75))
    out.append(rect(10, 72, 28, 3, 1.5, '#f6f6f0'))
    return out


def wheat(art, x, y, s=1.0, n=3):
    """Ears of wheat: golden grains along bent stalks."""
    out = []
    g = dict(hi='#fff4c0', light='#f6d880', base='#e2b44a', shade='#c08c2a', deep='#906214', bounce='#cc9a38')
    for i, ang in enumerate((-18, 0, 18)[:n]):
        c, sn = math.cos(math.radians(ang)), math.sin(math.radians(ang))

        def P(a, b):
            return x + (a * c - b * sn) * s, y + (a * sn + b * c) * s
        out.append(path(pd(strip([P(0, 30), P(.6, 10), P(0, -6)], 1.8 * s, .1)), '#c8a040'))
        for k in range(5):
            for side in (-1, 1):
                gx, gy = P(side * 2.6, -8 - k * 4.6)
                out.append(ellipse(gx, gy, 2 * s, 3.4 * s, art.ball(g, .35, .3, .85), rot=ang + side * 25))
        tx, ty = P(0, -31)
        out.append(ellipse(tx, ty, 1.8 * s, 3.2 * s, art.ball(g, .35, .3, .85), rot=ang))
    return out


def frying_pan(art, x, y, s=1.0, handle=(34, -6)):
    """A frying pan seen a little from above, with a fried egg in it, a dark handle."""
    def P(a, b):
        return x + a * s, y + b * s
    hx, hy = handle
    out = [path(pd(strip([P(14, hy * 14 / hx), P(hx, hy)], 4.4 * s, .1)), art.tube(DARK, 0, 0, 0, 1))]
    out.append(ellipse(x, y + 1.5 * s, 18 * s, 9.5 * s, '#1c1e24'))
    out.append(ellipse(x, y, 18 * s, 9 * s, art.lin([(0, '#6a707c'), (1, '#2a2e36')])))
    out.append(ellipse(x, y + .8 * s, 15 * s, 7 * s, art.rad([(0, '#3e434e'), (1, '#20232a')], .45, .4, .6)))
    egg = [P(-9, 0), P(-6, -4.6), P(1, -5.6), P(8, -3), P(9, 2), P(3, 5), P(-5, 4.4)]
    out.append(path(cd(egg), art.ball(ramp('#fbfbf6'), .4, .3, .9)))
    out.append(circle(x - .5 * s, y - .4 * s, 3.4 * s, art.ball(GOLD_M, .35, .3, .8)))
    out.append(circle(x - 1.6 * s, y - 1.5 * s, 1 * s, WHITE, .8))
    return out


def magnifier(art, x, y, r=12, rot=40):
    """A magnifying glass: a gold rim round a pale lens with a reflection, a dark handle."""
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    hx, hy = x + (r + 1) * sn, y + (r + 1) * c
    tx, ty = x + (r + 20) * sn, y + (r + 20) * c
    out = [path(pd(strip([(hx, hy), (tx, ty)], 5.2, .1)), art.tube(DARK, 0, 0, 1, 0))]
    out.append(path(cd(ellipse_pts(x, y, r + 2.6, r + 2.6, 20)) + cd(ellipse_pts(x, y, r - .4, r - .4, 20)), art.ball(GOLD_M, .35, .3, .8),
                    evenodd=True))
    out.append(circle(x, y, r - .4, art.rad([(0, '#ffffff', .55), (1, '#bfe4ff', .45)], .4, .35, .7)))
    out.append(path(pd([(x - r * .6, y - r * .1), (x - r * .1, y - r * .65), (x + r * .15, y - r * .6), (x - r * .55, y + r * .15)]), WHITE, .6))
    return out


def briefcase(art, x, y, s=1.0, color='#7a4a26'):
    def P(a, b):
        return x + a * s, y + b * s
    c = cloth(color)
    out = [path(pd(strip([P(-6, -12), P(-6, -16), P(6, -16), P(6, -12)], 2.4 * s, .02)), '#3a2412')]
    out += vol(art, rounded_pts([P(-17, -12), P(17, -12), P(17, 12), P(-17, 12)], 3 * s, 3), c, lighter(c['base'], .4), .38, .25, .9,
               edge=.3, hl=.3, k=.5)
    out.append(rect(x - 17 * s, y - 2 * s, 34 * s, 2 * s, 0, deeper(c['base'], .3)))
    out.append(rect(x - 3 * s, y - 4 * s, 6 * s, 5 * s, 1, art.lin([(0, '#ffe25a'), (1, '#c87a06')])))
    return out


def star_badge(art, x, y, r=7):
    pts = []
    for i in range(10):
        a = math.radians(-90 + i * 36)
        rr = r * (1 if i % 2 == 0 else .45)
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    return [path(pd([(px + .6, py + 1) for px, py in pts]), '#5a3a06', .3), path(pd(pts), art.ball(GOLD_M, .35, .3, .8)),
            circle(x - r * .2, y - r * .25, r * .16, WHITE, .8)]


def buttons(art, xs, ys, r=2.2, color=None):
    g = color or GOLD_M
    return [circle(x, y, r, art.ball(g, .35, .3, .8)) for x in xs for y in ys]


def stripe_band(art, pts, color, op=1.0):
    return [path(cd(pts, k=.6), color, op)]
