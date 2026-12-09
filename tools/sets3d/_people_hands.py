"""SavEmojis Color 3D (B) — people: the hands of the people (raised palms, palms up, a pointing finger, a fist holding
a tool, a hand over the face).

Every hand follows the hand rules of STYLE3D.md: ONE continuous solid. Palm, fingers and thumb are strokes of a
skeleton unioned into one silhouette with soft webs (`_people_kit.outline`), filled with ONE gradient — version A's
rich skin ramp, as the owner chose for hands — and coated once with a stronger glass; the fingers are carved inside
it with soft grooves that fade out at both ends, the nails are small pale plates. A hand is described in its own
frame (wrist at 0, 0, fingers up, units of the bust) and placed with (x, y, rotation, scale): the points are moved,
not the light, which stays at the top left.
"""

import math

from sets3d._people_kit import *  # noqa: F401,F403


def tone_step(m, k):
    """The skin ramp a tone deeper (k > 0) or lighter (k < 0): a hand in front of a face is a tone deeper."""
    keys = ('hi', 'light', 'base', 'shade', 'deep')
    cols = [m[c] for c in keys]
    out = {}
    for i, key in enumerate(keys):
        if k >= 0:
            j = min(i + 1, 4)
            out[key] = mix(cols[i], cols[j] if j != i else deeper(cols[i], .12), k)
        else:
            j = max(i - 1, 0)
            out[key] = mix(cols[i], cols[j] if j != i else lighter(cols[i], .3), -k)
    out['bounce'] = mix(m['bounce'], out['deep'], max(0, k) * .5)
    return out


class Place:
    def __init__(self, x, y, rot=0, s=1.0, flip=False):
        self.x, self.y, self.s, self.flip = x, y, s, flip
        self.c, self.sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))

    def __call__(self, p):
        px = -p[0] if self.flip else p[0]
        px, py = px * self.s, p[1] * self.s
        return (round(self.x + px * self.c - py * self.sn, 2), round(self.y + px * self.sn + py * self.c, 2))

    def r(self, v):
        return round(v * self.s, 2)


def _shapes(spec, P):
    out = []
    for sh in spec:
        if sh[0] == 'line':
            out.append(('line', tuple(P(p) for p in sh[1]), P.r(sh[2]), P.r(sh[3])))
        elif sh[0] == 'spoly':
            out.append(('spoly', tuple(P(p) for p in sh[1])))
        elif sh[0] == 'ell':
            c = P((sh[1], sh[2]))
            out.append(('ell', c[0], c[1], P.r(sh[3]), P.r(sh[4]), sh[5]))
    return tuple(out)


def draw_hand(art, m, spec, P, grooves=(), nails=(), lights=(), shades=(), deep=0.0, hl=.5, blur=.7, extra=()):
    """A hand: spec = strokes in its own frame; grooves = soft shadow lines [(points, width, opacity)];
    nails = [(x, y, rx, ry, rot)]; lights / shades = soft spots [(x, y, rx, ry, rot, opacity)]."""
    mm = tone_step(m, deep) if deep else m
    regs = outline(_shapes(spec, P) + tuple(extra), blur, .4)
    out = []
    shade_c = deeper(mm['deep'], .15)
    for reg in regs:
        pts = list(reg[0])
        out += vol(art, pts, mm, lighter(mm['light'], .3), .4, .3, .85, edge=.3, hl=0, bs=True, rich=True,
                   holes=[list(h) for h in reg[1]])
    # the glass coat of the hand itself (with a forearm the solid is longer, but the highlight stays on the hand)
    for reg in (outline(_shapes(spec, P), blur, .4) if extra else regs):
        pts = list(reg[0])
        out += pglass(art, pts, lighter(mm['light'], .3), hl=hl * 1.4, edge=0, rim=0, hl_size=.9, d=bd(pts))
    for pts, w, op in grooves:
        out += pcrease(art, [P(p) for p in pts], P.r(w), shade_c, op)
    for x, y, rx, ry, rot, op in shades:
        c = P((x, y))
        out.append(soft_spot(art, c[0], c[1], P.r(rx), P.r(ry), shade_c, op, rot))
    for x, y, rx, ry, rot, op in lights:
        c = P((x, y))
        out.append(soft_spot(art, c[0], c[1], P.r(rx), P.r(ry), WHITE, op, rot))
    for x, y, rx, ry, rot in nails:
        c = P((x, y))
        out.append(ellipse(c[0], c[1], P.r(rx), P.r(ry), art.lin([(0, mix(mm['hi'], WHITE, .6)), (1, mix(mm['light'], '#ffd8c0', .3))]),
                           rot=rot + (math.degrees(math.atan2(P.sn, P.c)))))
    return out


# ---------------------------------------------------------------- the hands (own frame: wrist at 0, 0; fingers up)

def open_palm(spread=1.0):
    """An open hand, palm to the viewer: four fingers (slightly apart at the tips), the thumb out to the left."""
    k = spread
    spec = [('spoly', ((-8, 1), (-9.5, -7), (-8.5, -14.5), (-3, -16.5), (4, -16.5), (8.6, -14), (9, -6), (7.5, 1), (0, 3))),
            ('line', ((-6.2, -14), (-7.6 - 1.6 * k, -22), (-8.6 - 2.6 * k, -27.5)), 2.5, 2.1),      # index
            ('line', ((-1.8, -15.5), (-2.2 - .4 * k, -24.5), (-2.4 - .6 * k, -30.5)), 2.6, 2.2),     # middle
            ('line', ((2.6, -15), (3.4 + .8 * k, -23.5), (4 + 1.4 * k, -28.6)), 2.5, 2.1),            # ring
            ('line', ((6.6, -12.5), (8.2 + 1.4 * k, -19), (9.4 + 2.4 * k, -23)), 2.2, 1.8),          # little
            ('line', ((-6.5, -2), (-12, -7.5), (-15.5, -12.5), (-17, -15.5)), 3.4, 2.4)]             # thumb
    grooves = [([(-4.2 - .4 * k, -24), (-4, -18.5), (-4, -15)], 1.4, .38), ([(.6 + .2 * k, -24.5), (.4, -19), (.4, -15.5)], 1.4, .38),
               ([(5.2 + .9 * k, -21), (4.8, -16.5), (4.6, -13.5)], 1.3, .36), ([(-9, -5), (-6, -7), (-4, -6)], 1.6, .3)]
    shades = [(1, -7, 6, 5, 0, .25)]
    lights = [(-12.5, -9.5, 3, 2, -40, .35), (-2.5, -27, 1.8, 1.4, 0, .3)]
    return spec, grooves, shades, lights, []


def back_palm(spread=1.0):
    """An open hand seen from the back (nails visible): the thumb out to the right."""
    spec, grooves, shades, lights, _ = open_palm(spread)
    k = spread
    nails = [(-8.4 - 2.6 * k, -26, 1.5, 1.9, -10 * k), (-2.4 - .6 * k, -28.8, 1.6, 2.0, 0), (3.9 + 1.4 * k, -27, 1.5, 1.9, 8 * k),
             (9.2 + 2.4 * k, -21.6, 1.3, 1.6, 15 * k)]
    lights = [(-3, -15.5, 2, 1.4, 0, .3), (2.5, -15, 2, 1.4, 0, .3), (-7, -13.5, 1.8, 1.3, 0, .28)]
    return spec, grooves[:3], [(0, -6, 7, 6, 0, .12)], lights, nails


def palm_up():
    """A hand held out flat, palm up, seen from the side a little from above: the fingers to the right, slightly
    curved up at the tips, the thumb along the top edge."""
    spec = [('spoly', ((-1, -3.5), (8, -5), (15, -4.6), (16.5, 1.2), (8, 3.4), (0, 3.6), (-2, 0))),
            ('line', ((14, -2.2), (21, -2.6), (26, -4.6), (28.4, -6.8)), 2.6, 2.0),
            ('line', ((14, .6), (21.5, .2), (26.5, -1.8)), 2.5, 1.9),
            ('line', ((5, -4.5), (11, -8.5), (15, -10)), 2.8, 2.1)]          # the thumb
    grooves = [([(16, -.7), (21, -1.2), (25.5, -3.2)], 1.3, .38), ([(4, -3.2), (9, -6), (13.5, -7.2)], 1.3, .32)]
    shades = [(9, -1.5, 6, 2.6, 0, .22)]
    lights = [(10, -7.6, 3, 1.4, -20, .35), (21, -4.2, 3, 1.1, -10, .3)]
    return spec, grooves, shades, lights, []


def pointing(up=True):
    """A fist with the index finger stretched (seen from the back of the hand): the curled fingers as soft steps,
    the thumb folded over them."""
    spec = [('spoly', ((-7, 1), (-8.5, -6), (-7.5, -12), (-2, -14), (5, -13.5), (8.5, -10), (9, -3), (7, 2), (0, 3))),
            ('line', ((-5, -12), (-5.6, -21), (-6, -28)), 2.6, 2.2),                       # index
            ('ell', 1, -13.5, 4.4, 3.4, 0), ('ell', 5.6, -11.5, 3.6, 3.2, 0),               # curled middle, ring
            ('line', ((-6.5, -1), (-10.5, -6), (-10, -10.5)), 3.2, 2.5)]                    # thumb
    grooves = [([(-2.4, -18), (-2.4, -14), (-1.4, -10.5)], 1.3, .35), ([(3.4, -14.5), (3.2, -11), (3.6, -8)], 1.3, .32),
               ([(-9.6, -4), (-7.6, -8.6), (-5, -9.6)], 1.4, .3)]
    nails = [(-6, -26.4, 1.5, 2, 0)]
    lights = [(1, -15.5, 2.4, 1.4, 0, .3), (5.8, -13.5, 2, 1.2, 0, .28)]
    return spec, grooves, [(0, -5, 6, 5, 0, .14)], lights, nails


def fist(hold=True):
    """A fist seen from the thumb side, holding something upright (the handle passes through it): four curled fingers
    as rounded steps on the right, the thumb wrapped over the top on the left."""
    spec = [('spoly', ((-6.5, 3), (-8, -4), (-6.6, -10.5), (-1, -12.5), (5.5, -11.5), (9.5, -8), (10.5, -2), (9, 3.5), (1, 5))),
            ('line', ((-6, -6), (-2, -12), (3.2, -13)), 2.9, 2.4)]
    grooves = [([(4, -9), (8.6, -7.8)], 1.3, .32), ([(4.6, -4.6), (9.6, -3.2)], 1.3, .32), ([(4.4, -.5), (9.2, .6)], 1.2, .3),
               ([(-5.4, -8.4), (-1.6, -10.6), (2.6, -10.8)], 1.3, .3)]
    lights = [(-1, -12.6, 3, 1.3, -10, .35), (8.6, -9.5, 1.8, 1.4, 0, .3)]
    return spec, grooves, [(1, -2, 5, 4, 0, .16)], lights, [(3.6, -12.6, 1.4, 1.1, -10)]


def hand(art, m, kind, x, y, rot=0, s=1.0, flip=False, deep=0.0, spread=1.0, hl=.5, arm=None, nails_on=True):
    """A people hand placed with its wrist at (x, y). arm = (points from the elbow (or the cuff) to the wrist, radius at
    the first point, radius at the wrist): the bare forearm becomes part of the hand's own solid, so the hand flows
    out of the wrist with no ring or step."""
    P = Place(x, y, rot, s, flip)
    builders = {'open': lambda: open_palm(spread), 'back': lambda: back_palm(spread), 'up': palm_up, 'point': pointing,
                'fist': fist}
    spec, grooves, shades, lights, nails = builders[kind]()
    extra = ()
    if arm:
        pts, r0, r1 = arm
        pts = list(pts) + [P((0, -1.5))]
        ws = [r0 + (r1 - r0) * i / (len(pts) - 1) for i in range(len(pts))]
        extra = (('limb', tuple(pts), tuple(ws), ((.7, .3),) * (len(pts) - 1)),)
    return draw_hand(art, m, spec, P, grooves, nails if nails_on else (), lights, shades, deep=deep, hl=hl, extra=extra)
