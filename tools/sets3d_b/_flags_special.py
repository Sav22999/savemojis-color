"""SavEmojis Color 3D (style B) — the symbol flags: 🏁 🚩 🎌 🏴 🏳️ 🏳️‍🌈 🏳️‍⚧️ 🏴‍☠️.

The same waving cloth as every flag (`_flags_cloth.Cloth`, the cloth of 🇮🇹: folds, shading, weak glass), a little
smaller and hung on a pole: a grey metal tube lit from the left with a gold ball on top. 🎌 is two small Japanese
flags on crossed poles, flying outwards.
"""

import math

from kit3d_b import WHITE, GOLD, circle, ellipse, rect, path, poly_d, group
from sets3d_b._flags_cloth import Cloth

# the cloth on a pole: hoist along the pole, the folds of 🇮🇹 (scaled to the width)
POLE_X = 20.5           # centre of the pole
POLE_CLOTH = Cloth(x0=24.5, y0=13, W=92, H=62, w=108, h=72)

METAL = dict(hi='#f4f6f9', light='#d7dce3', base='#aab2bd', shade='#7d8693', deep='#5b6470', bounce='#8a929e')


def pole(art, x=POLE_X, top=9, bottom=123, r=3.6, ball=5.6):
    """A metal pole (a tube lit from the left) with a gold ball on top."""
    tube = art.tube(METAL, 0, 0, 1, 0)
    gold = art.ball(GOLD, .36, .3, .75)
    return [rect(x - r, top, 2 * r, bottom - top, r, tube),
            circle(x, top, ball, gold),
            circle(x - ball * .35, top - ball * .38, ball * .22, WHITE, .75)]


def on_pole(art, elements, cloth=POLE_CLOTH, outline=None, rigid_size=64, bottom=123):
    """Pole, then the cloth (design and shading). The cloth is drawn after the pole: its hoist covers the pole's
    edge a little, as a sleeve would."""
    return pole(art, bottom=bottom) + cloth.flag(art, elements, outline_local=outline, rigid_size=rigid_size)


def field(c, w=108, h=72):
    return [rect(0, 0, w, h, 0, c)]


def stripes(cols, w=108, h=72):
    n = len(cols)
    return [rect(0, h * k / n, w, h / n + (.4 if k < n - 1 else 0), 0, c) for k, c in enumerate(cols)]


# ---------------------------------------------------------------- the flags

def chequered(art):
    """🏁 a chequered racing flag: 6 x 4 squares, black and white."""
    out = field('#f4f4f1')
    nu, nv = 6, 4
    for i in range(nu):
        for j in range(nv):
            if (i + j) % 2 == 0:
                out.append(rect(108 * i / nu, 72 * j / nv, 108 / nu, 72 / nv, 0, '#26272d'))
    return on_pole(art, out)


def triangular(art):
    """🚩 a red triangular flag on a post."""
    tri = [(0, 0), (108, 36), (0, 72)]
    cloth = Cloth(x0=24.5, y0=13, W=90, H=60, w=108, h=72)
    return on_pole(art, [path(poly_d(tri), '#ec2f45')], cloth, outline=tri)


def black(art):
    return on_pole(art, field('#2c2e35'))


def white(art):
    return on_pole(art, field('#f5f5f2'))


def rainbow(art):
    return on_pole(art, stripes(['#e8403b', '#f68b2a', '#fcd23b', '#35a84d', '#2f6fd0', '#7a46b0']))


def transgender(art):
    return on_pole(art, stripes(['#5bcefa', '#f5a9b8', '#ffffff', '#f5a9b8', '#5bcefa']))


def pirate(art):
    """🏴‍☠️ a black flag with a white skull over crossed bones."""
    bk, wh = '#2c2e35', '#f4f4f0'
    cx, cy = 54, 33
    out = field(bk)
    for a in (32, -32):
        out.append(rect(cx - 30, cy + 12, 60, 7, 3.5, wh, rot=(a, cx, cy + 15.5)))
        for side in (-1, 1):
            ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
            px, py = cx + side * 29 * ca, cy + 15.5 + side * 29 * sa
            ox, oy = -sa * 3, ca * 3
            out += [circle(px + ox, py + oy, 4, wh), circle(px - ox, py - oy, 4, wh)]
    out += [circle(cx, cy - 3, 16, wh), rect(cx - 10, cy + 6, 20, 12, 4, wh),
            ellipse(cx - 6.2, cy - 2, 4.8, 5.4, bk), ellipse(cx + 6.2, cy - 2, 4.8, 5.4, bk),
            path(f'M{cx} {cy + 4}L{cx + 2.6} {cy + 9}H{cx - 2.6}Z', bk),
            rect(cx - 3.7, cy + 12, 1.8, 6.5, .9, bk), rect(cx + 1.9, cy + 12, 1.8, 6.5, .9, bk)]
    return on_pole(art, out, rigid_size=110)


def crossed(art):
    """🎌 two Japanese flags on crossed poles, flying outwards (each lit from the top left)."""
    out = []
    jp = [rect(0, 0, 108, 72, 0, '#f6f6f2'), circle(54, 36, 21.5, '#bc002d')]
    for side in (-1, 1):
        # the pole in its own frame: upright, foot at (0, 0), top at (0, -100); the cloth flies away from the centre
        cloth = Cloth(x0=side * 3, y0=-98, W=side * 50, H=34, w=108, h=72)
        tube = art.tube(METAL, 0, 0, 1, 0)
        gold = art.ball(GOLD, .36, .3, .75)
        parts = [rect(-2.6, -101, 5.2, 104, 2.6, tube)] + cloth.flag(art, jp)
        parts += [circle(0, -102, 4.2, gold), circle(-1.5, -103.6, 1, WHITE, .75)]
        out.append(group(parts, f'translate({64 - side * 30} 121) rotate({side * 24})'))
    return out


DRAW = {
    '1f3c1': chequered,
    '1f6a9': triangular,
    '1f38c': crossed,
    '1f3f4': black,
    '1f3f3': white,
    '1f3f3-200d-1f308': rainbow,
    '1f3f3-200d-26a7': transgender,
    '1f3f4-200d-2620': pirate,
}
