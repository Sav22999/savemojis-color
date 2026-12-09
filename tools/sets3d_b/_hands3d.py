"""SavEmojis Color 3D, version B — hands and people of the sample.

The HANDS keep version A's rendering (the owner's choice: A is better for the hands, B for everything else): organic
outlines made with `finger()` (tapering fingers, knuckle bulges, soft tips), version A's full-contrast ball gradient
and full glass coat (`rich=True` in kit3d_b), soft creases, knuckle and pad highlights, organic nails.
On top of A's look they are built to read at 24 and 20 px: the fingers are separate organic parts with a small gap
(a soft cast shadow) and a tone step between them, the thumb is big and the lightest part, and there are no palm lines.
`hand_part()`, `hand_glass()` and `tone()` are the shared builders; `skin_ramp(tone)` gives every skin tone.
"""

import math

from kit3d_b import *  # noqa: F401,F403

M = SKIN
GAP = '#b05a0a'                     # the colour of the small gaps between fingers (a deep skin shadow)


def tone(m, k):
    """The skin ramp shifted by a tone step: k < 0 lighter (towards the light), k > 0 deeper (into the shade)."""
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


def hand_part(art, pts, m=M, k=0.0, light=(.38, .3), cast=(1.4, 2.0), cast_op=.55):
    """One organic part of a hand (palm, a finger, the thumb) in tone step k, with version A's ball gradient and a
    soft cast shadow under it (down right): the shadow is what draws the small gap between two fingers."""
    d = smooth_d(pts)
    out = []
    if cast:
        out.append(path(d, GAP, cast_op, transform=f'translate({num(cast[0])} {num(cast[1])})'))
    out.append(path(d, art.ball(tone(m, k), light[0], light[1], .85, rich=True)))
    return out


def hand_glass(art, pts, m=M, hl=.45, dots=.8, rim=.7, edge=.45, light=(-1, -1)):
    """Version A's glass coat on a hand (or on one part of it)."""
    return glass(art, smooth_pts(pts, 6), lighter(m['light'], .3), light=light, hl=hl, dots=dots, rim=rim, edge=edge,
                 rich=True)


def details(art, m=M, creases=(), knuckles=(), pads=(), nails=()):
    """creases: [(points, width, opacity)]; knuckles / pads: [(x, y, rx, ry, rot)] soft highlights;
    nails: [(tip, toward, w, l)]."""
    out = []
    shade = deeper(m['deep'], .12)
    for pts, w, op in creases:
        out += crease(art, pts, w, shade, op)
    for x, y, rx, ry, rot in knuckles:
        out.append(spec(art, x, y, rx, ry, rot, .45, rich=True))
    for x, y, rx, ry, rot in pads:
        out.append(spec(art, x, y, rx, ry, rot, .32, rich=True))
    for tip, toward, w, l in nails:
        out += nail_organic(art, tip, toward, w, l, m)
    return out


def curled(x0, y, x1, h, lift=1.2):
    """A curled finger of a fist seen from the side: an organic band, slightly narrower at the back (x0), its round
    end (the middle knuckle, facing the viewer) at x1."""
    t, b = y - h / 2, y + h / 2
    L = x1 - x0
    return [(x0, t + 1.6), (x0 + L * .4, t - lift * .3), (x0 + L * .75, t - lift * .2), (x1 - h * .3, t + h * .04),
            (x1 - h * .04, t + h * .3), (x1 + .4, y + h * .08), (x1 - h * .12, b - h * .2), (x1 - h * .45, b),
            (x0 + L * .6, b + lift * .15), (x0 + L * .25, b - .2), (x0, b - 1.4)]


def sleeve(art, x0, y0, x1, y1, color='#4f86e8', tilt=0.0):
    """A shirt cuff at the bottom of a hand (version A's): a soft fabric band with gently curved edges, a gentle glass
    coat and a fold crease. (x0, y0)–(x1, y1) is its box; tilt lifts its right end."""
    c = ramp(color)
    w = x1 - x0
    pts = [(x0 + 1.5, y0 + 2 + tilt * .5), (x0 + w * .35, y0 - 1.2 + tilt * .2), (x0 + w * .7, y0 - .6 - tilt * .2),
           (x1 - 1.5, y0 + 2 - tilt * .5), (x1 + 1, (y0 + y1) / 2), (x1, y1), (x0, y1), (x0 - 1, (y0 + y1) / 2)]
    out = [path(smooth_d(pts, k=.8), art.ball(c, .35, .2, .9, rich=True)),
           glass(art, smooth_pts(pts, 6), lighter(color, .4), hl=.3, dots=0, edge=.35, rich=True)]
    out += crease(art, [(x0 + 3, y0 + 8), (x0 + w * .5, y0 + 6.5), (x1 - 3, y0 + 8 - tilt * .3)], 1.6, deeper(color, .4), .35)
    return out


def sleeve_side(art, x0, y0, x1, y1, color='#4f86e8'):
    """A cuff on the left of a hand that comes in from the side (👍): the same fabric, standing upright."""
    c = ramp(color)
    h = y1 - y0
    pts = [(x0 + 1, y0 + 1), (x0 + 6, y0 - .8), (x1 - 1.5, y0 + 1.2), (x1 + 1.2, y0 + h * .35), (x1 + .6, y0 + h * .7),
           (x1 - 1.5, y1 - 1), (x0 + 6, y1 + .8), (x0 + 1, y1 - 1), (x0 - 1, y0 + h * .5)]
    out = [path(smooth_d(pts, k=.8), art.ball(c, .3, .25, .95, rich=True)),
           glass(art, smooth_pts(pts, 6), lighter(color, .4), hl=.35, dots=0, edge=.35, rich=True)]
    out += crease(art, [(x1 - 6, y0 + 6), (x1 - 4.5, y0 + h * .5), (x1 - 6, y1 - 6)], 1.6, deeper(color, .4), .35)
    return out


class Thumb:
    """An anatomical thumb, the shared builder of every thumb.

    Its axis is a curve from `base` (at the fleshy thenar mound, low on the side of the palm) through `joint` (the
    knuckle between the two segments) to `tip` (where the rounded end starts). Widths: `wb` at the base (the mound
    widens it), `wj` at the joint (the narrowest point), `wt` just under the tip (a little wider than the joint).
    `back` is the side of the nail and of the knuckle bump (-1 = left of the axis going from base to tip).
    The joint gets a small bump on the back and a soft dent (the crease) on the front; the end is a rounded cap.
    `edge_back()` + `cap()` + `edge_front()` is the outline from the base round the tip back to the base, to be joined
    into the outline of the hand, so that the thumb grows out of it."""

    def __init__(self, base, joint, tip, wb, wj, wt, back=-1, bump=1.3, dent=.9, cap=1.0, flare_front=0.0):
        self.B, self.J, self.T = base, joint, tip
        self.C = (2 * joint[0] - (base[0] + tip[0]) / 2, 2 * joint[1] - (base[1] + tip[1]) / 2)
        self.wb, self.wj, self.wt = wb, wj, wt
        self.back, self.bump, self.dent, self.capk, self.flare = back, bump, dent, cap, flare_front

    def at(self, t):
        (bx, by), (cx, cy), (tx, ty) = self.B, self.C, self.T
        return ((1 - t) ** 2 * bx + 2 * (1 - t) * t * cx + t * t * tx, (1 - t) ** 2 * by + 2 * (1 - t) * t * cy + t * t * ty)

    def tangent(self, t):
        (bx, by), (cx, cy), (tx, ty) = self.B, self.C, self.T
        dx = 2 * (1 - t) * (cx - bx) + 2 * t * (tx - cx)
        dy = 2 * (1 - t) * (cy - by) + 2 * t * (ty - cy)
        L = math.hypot(dx, dy) or 1
        return dx / L, dy / L

    def normal(self, t):
        ux, uy = self.tangent(t)
        return -uy, ux

    def width(self, t):
        if t <= .5:
            s = t / .5
            s = s * s * (3 - 2 * s)
            return self.wb + (self.wj - self.wb) * s
        s = (t - .5) / .5
        return self.wj + (self.wt - self.wj) * math.sin(math.pi / 2 * min(1, s / .8))

    def half(self, t, side):
        h = self.width(t) / 2
        g = math.exp(-((t - .5) / .065) ** 2)
        if side == self.back:
            h += self.bump * g
        else:
            h -= self.dent * math.exp(-((t - .5) / .05) ** 2)
            h += self.flare * max(0, 1 - t / .3) ** 2
        return h

    def point(self, t, side, inset=0.0):
        """A point on the edge of `side` (self.back or -self.back) at t, moved `inset` towards the axis."""
        (px, py), (nx, ny) = self.at(t), self.normal(t)
        k = side * (self.half(t, side) - inset)
        return px + nx * k, py + ny * k

    def edge_back(self, t0=0.0, n=9):
        return [self.point(t0 + (1 - t0) * i / n, self.back) for i in range(n)]

    def edge_front(self, t0=0.0, n=9):
        return [self.point(1 - (1 - t0) * i / n, -self.back) for i in range(n)][1:] + [self.point(t0, -self.back)]

    def cap(self, n=6):
        (px, py), (nx, ny), (ux, uy) = self.at(1), self.normal(1), self.tangent(1)
        hb, hf = self.half(1, self.back), self.half(1, -self.back)
        out = []
        for i in range(n + 1):
            a = math.pi * i / n
            c, sn = math.cos(a), math.sin(a)
            h = hb if c >= 0 else hf
            k = self.back * h * c
            out.append((px + nx * k + ux * h * self.capk * sn, py + ny * k + uy * h * self.capk * sn))
        return out

    def outline(self, t0=0.0):
        return self.edge_back(t0) + self.cap() + self.edge_front(t0)

    def line(self, t0, t1, side, inset, n=8):
        return [self.point(t0 + (t1 - t0) * i / n, side, inset) for i in range(n + 1)]


def thumb_details(art, th, m=M, nail=3.2, light_side=None, crease_op=.32, t0=.1):
    """The volume of a thumb on top of the hand's shading: a cylinder that bends (a soft light along the lit side, a
    soft shade along the other), the joint crease on the front, a soft highlight on the knuckle and the nail seen
    from the side: a thin curved band on the back edge of the tip (nail = its thickness; 0 = no nail, palm side)."""
    lit = th.back if light_side is None else light_side
    out = []
    w = th.wj
    # the shade side: a crescent along the edge, thinning out at both ends, darkening towards the edge
    def inset(t):
        return w * .46 * math.sin(math.pi * (t - t0) / (1 - t0)) ** .6
    ts = [t0 + (1 - t0) * i / 12 for i in range(13)]
    crescent = [th.point(t, -lit) for t in ts] + [th.point(t, -lit, inset(t)) for t in ts[::-1]]
    p_in, p_out = th.point(.55, -lit, w * .46), th.point(.55, -lit)
    out.append(path(smooth_d(crescent, k=.7), art.lin([(0, m['deep'], 0), (.6, m['deep'], .22), (1, m['deep'], .5)],
                                                         p_in[0], p_in[1], p_out[0], p_out[1], user=True)))
    # the light side: a soft light streak along the axis, nearer the lit edge
    out += crease(art, th.line(t0 + .1, .9, lit, w * .3), w * .2, WHITE, .4, soft=False)
    f = -th.back
    out += crease(art, [th.point(.5, f, .3), th.point(.5, f, w * .3), th.point(.52, f, w * .45)], 1.4,
                  deeper(m['deep'], .12), crease_op)                                                    # joint crease
    kx, ky = th.point(.5, th.back, 2.2)
    out.append(spec(art, kx, ky, 3.2, 1.8, math.degrees(math.atan2(*th.tangent(.5)[::-1])), .4, rich=True))
    if nail:
        # sample the back edge of the distal segment and round the cap a little; each point goes inwards (towards
        # the axis, or towards the centre of the cap) by the thickness of the nail
        (px, py), (nx, ny), (ux, uy) = th.at(1), th.normal(1), th.tangent(1)
        hb = th.half(1, th.back)
        outer, inward = [], []
        for t in (.62, .68, .74, .8, .86, .92, .97):
            x, y = th.point(t, th.back, .6)
            ax, ay = th.at(t)
            L = math.hypot(ax - x, ay - y) or 1
            outer.append((x, y))
            inward.append(((ax - x) / L, (ay - y) / L))
        for a in (15, 32, 48):
            r = math.radians(a)
            k = th.back * (hb - .6) * math.cos(r)
            x, y = px + nx * k + ux * (hb - .6) * th.capk * math.sin(r), py + ny * k + uy * (hb - .6) * th.capk * math.sin(r)
            L = math.hypot(px - x, py - y) or 1
            outer.append((x, y))
            inward.append(((px - x) / L, (py - y) / L))
        n = len(outer)
        inner = []
        for i, ((x, y), (dx, dy)) in enumerate(zip(outer, inward)):
            u = i / (n - 1)
            k = nail * min(1, (u + .04) / .16) ** .5 * (1 - .55 * u)
            inner.append((x + dx * k, y + dy * k))
        band = outer + inner[::-1]
        nail_c = ('#fffaf0', mix(m['light'], '#ffc8b0', .45))
        out.append(path(smooth_d(band, k=.8), art.lin([(0, nail_c[0]), (1, nail_c[1])])))
        out += crease(art, inner[:-1], 1.2, m['deep'], .5, soft=False)                                  # its inner edge
        out += crease(art, outer[2:6], .9, WHITE, .75, soft=False)                                      # its shine
    return out


# ---------------------------------------------------------------- 👍

THUMBS_UP = {      # the thumb variants tried for 👍 (preview/thumbs-variants.png); 'a' is the one used
    'a': dict(base=(47, 61), joint=(49.5, 34), tip=(45.5, 15), wb=33, wj=21, wt=22.5, bump=1.3),        # bent back
    'b': dict(base=(48, 61), joint=(50.5, 35), tip=(51, 15), wb=35, wj=23, wt=24, bump=.8),             # straight
    'c': dict(base=(46, 61), joint=(44.5, 35), tip=(37, 16), wb=33, wj=21, wt=22.5, bump=1.6),          # leaning back
    'd': dict(base=(48, 61), joint=(49.5, 39), tip=(47, 23), wb=36, wj=24, wt=26, bump=1.2, cap=1.05),   # short, chunky
    'e': dict(base=(47, 61), joint=(51.5, 35), tip=(55, 16), wb=33, wj=21.5, wt=23, bump=1.1),         # leaning forward
}


THUMBS_UP_NOTES = {'a': 'bent back at the joint', 'b': 'straight and thick', 'c': 'leaning back',
                   'd': 'short and chunky', 'e': 'leaning forward'}
THUMB_USED = 'a'


def thumbs_up(art, m=M, variant=None):
    variant = variant or THUMB_USED
    out = [contact_shadow(art, 66, 124, 46, 3.6, .22)]
    th = Thumb(back=-1, dent=.9, **THUMBS_UP[variant])
    # ONE organic outline: the back of the hand, the thumb growing out of its top (from the thenar), the palm side
    body = ([(28, 122), (26.5, 98), (27.5, 78), (29.5, 68)] + th.outline(.06)
            + [(68, 59), (80, 59.5), (86, 64), (88, 86), (86, 112), (76, 123.5), (46, 125)])
    out.append(path(smooth_d([(x + 1.6, y + 2.2) for x, y in body]), GAP, .35))
    out.append(path(smooth_d(body), art.ball(m, .3, .3, .9, rich=True)))
    out.append(hand_glass(art, body, m, hl=0, dots=0, rim=.75, edge=.45))
    out += thumb_details(art, th, m, nail=4.2)
    out.append(glass(art, smooth_pts(th.outline(.35), 5), lighter(m['light'], .3), hl=.32, rim=0, edge=0, dots=.7, rich=True,
                     dot_at=(-.05, .05)))
    # the soft shadow of the index finger wrapping under the base of the thumb
    out += crease(art, [(36, 58), (46, 55.6), (56, 55), (63, 55.6)], 3.6, GAP, .4, soft=False)
    # the four curled fingers in front, stacked, knuckles to the right: a small gap and a tone step between them
    bands = ((63.5, 105, 16.5), (81, 109.5, 16.5), (98, 107, 16), (113, 98, 12.5))
    for i in (3, 2, 1, 0):
        y, x1, h = bands[i]
        pts = curled(40 + i * 3, y, x1, h)
        out += hand_part(art, pts, m, -.35 + i * .3, light=(.42, .25), cast=(.8, 1.9), cast_op=.7)
        out.append(hand_glass(art, pts, tone(m, -.35 + i * .3), hl=.28, dots=0, rim=.55, edge=.35))
    out += details(art, m, knuckles=[(x1 - 6.5, y - h * .22, 4.6, 2.6, -15) for y, x1, h in bands[:3]])
    out += sleeve_side(art, 10, 56, 31, 124)
    return out


# ---------------------------------------------------------------- 👋

WAVE_THUMB = Thumb((-22, 29), (-36.5, 12), (-48, .5), 22, 13.5, 14.5, back=-1, bump=.8, dent=.6)


def open_hand_contour():
    """An open right hand, palm to the viewer: four fingers spread so the background shows between them (concave webs
    low down), the thumb well out to the side, growing out of the fleshy mound at the bottom of the palm
    (local coordinates, wrist down at y ≈ 64)."""
    th = WAVE_THUMB
    return ([(-16, 66), (-22, 53), (-27.5, 43)]
            + th.edge_back(0) + th.cap() + th.edge_front(.32)
            + [(-20, 6.5)]
            + finger((-15, -4), (-30, -47), 15.5, 12, bend=.03, knuckle=.04)
            + [(-9, -2.5)]
            + finger((-3, -8), (-6, -58), 16, 12.5, bend=.01, knuckle=.04, skew=.1)
            + [(4, -5.5)]
            + finger((10, -6), (20, -51), 15, 11.5, bend=-.02, knuckle=.04)
            + [(16.5, -.5)]
            + finger((21, 4), (39, -30), 13, 10, bend=-.03, knuckle=.04)
            + [(27, 14), (27.5, 30), (23, 47), (17, 66)])


def waving(art, m=M):
    contour = open_hand_contour()
    parts = [path(smooth_d([(x + 1.6, y + 2.2) for x, y in contour]), GAP, .35),
             path(smooth_d(contour), art.ball(m, .4, .3, .85, rich=True)),
             ellipse(1, 26, 15, 13, art.fade(m['shade'], .45)),                       # the hollow of the palm
             ellipse(-15, 40, 9, 13, art.fade(m['hi'], .5), rot=20),                  # the light on the thumb's mound
             hand_glass(art, contour, m, hl=.45, dots=.8)]
    parts += thumb_details(art, WAVE_THUMB, m, nail=0, light_side=-1, t0=.18)
    parts += details(art, m, pads=[(-27, -40, 4, 3, -20), (-5.5, -51, 4, 3, 0), (17, -44, 3.6, 2.8, 15),
                                   (33.5, -24, 3, 2.4, 30)],
                     creases=[([(-27, -22), (-21, -24)], 1.2, .3), ([(-8, -30), (-2, -31)], 1.2, .3),
                              ([(11, -26), (17, -24)], 1.2, .3), ([(26, -12), (31, -10)], 1.1, .3)])
    out = [group(parts, 'translate(66 62) rotate(-16) scale(.95)')]
    for pts, w in (([(7, 46), (9, 32), (17, 20)], 5), ([(15, 52), (16, 41), (22, 32)], 4.4),
                   ([(104, 114), (114, 106), (119, 94)], 5), ([(99, 107), (106, 101), (111, 92)], 4.4)):
        out += crease(art, pts, w, '#3aa3ec', 1, soft=False)
    return out


# ---------------------------------------------------------------- 🙏

def folded(art, m=M):
    """Two hands pressed together into a clear point: the fingers touch along the middle up to the tips, the palms open
    a little towards the wrists, a dark line where they meet, the thumbs in front (a tone lighter), cuffs below."""
    out = [contact_shadow(art, 64, 124, 36, 3.5, .2)]
    for s, k in ((1, .55), (-1, -.15)):                  # the right hand (in shade) first, then the left one, lighter
        def X(pts):
            return [(64 + s * (64 - x), y) for x, y in pts]
        palm = X([(36, 124), (29, 102), (30, 84), (33, 70), (35, 60), (38.5, 55), (41, 50), (43, 42), (46.5, 37.5), (49, 32),
                  (52, 24), (56, 19), (58.5, 13), (62, 9.5), (64.8, 8.5), (64.8, 30), (64.6, 56), (62.5, 76), (60, 100), (58, 124)])
        lit = s == -1
        out += hand_part(art, palm, m, k, light=(.45, .25) if lit else (.2, .3), cast=None)
        out.append(hand_glass(art, palm, tone(m, k), hl=.45 if lit else .2, dots=.8 if lit else 0, rim=.7 if lit else .3,
                              edge=.45))
        out += details(art, tone(m, k), creases=[(X([(41, 50), (43.5, 60), (45, 70)]), 1.6, .3),
                                                 (X([(49, 32), (51, 46), (52, 60)]), 1.6, .3),
                                                 (X([(58.5, 13), (59.5, 30), (60, 48)]), 1.6, .3)],
                       knuckles=[(64 + s * (64 - x), y, 3.4, 2, 0) for x, y in ((37, 72), (44, 60))] if lit else [])
        # the thumb in front along the inner edge, growing out of its mound at the bottom of the palm, a tone lighter,
        # with its shadow; the nail seen from the side on its outer edge
        th = Thumb(X([(54, 116)])[0], X([(58.2, 86)])[0], X([(58.8, 65)])[0], 20, 11, 11.6, back=-s, bump=.7, dent=.5)
        thumb = th.outline(0)
        out += hand_part(art, thumb, m, k - .55, light=(.5, .25) if lit else (.25, .25), cast=(-s * 1.6, 2.2), cast_op=.5)
        out.append(hand_glass(art, thumb, tone(m, k - .55), hl=.35 if lit else 0, dots=0, rim=.5, edge=.35))
        out += thumb_details(art, th, tone(m, k - .55), nail=2.6, t0=.15)
        out += sleeve(art, 26, 110, 62, 130) if lit else sleeve(art, 66, 110, 102, 130, color='#3f74d4')
    # the line where the fingers touch, from the point down to the thumbs
    out.append(path(smooth_d([(63.2, 10), (64.8, 10), (65, 36), (64.7, 58), (63.3, 58), (63, 36)]), '#9a5008', .75))
    for a in (-152, -128, -52, -28):
        p0, p1 = polar(64, 62, 48, a), polar(64, 62, 58, a)
        out += crease(art, [p0, p1], 4.5, '#ffb52e', 1, soft=False)
    return out


# ---------------------------------------------------------------- 🤔 (used by the thinking face)

THINK_THUMB = Thumb((57, 109), (62.5, 101.5), (66, 96), 13, 9.4, 10, back=1, bump=.6, dent=.5)


def thinking_hand(art, m=M):
    """A hand cradling the chin, fully inside the picture: the index finger up along the jaw, resting on the cheek
    (away from the mouth), the thumb under the chin pointing at the face and half hidden by the fist, the other
    fingers curled into a small fist below (back of the hand to the viewer)."""
    th = THINK_THUMB
    thumb = th.outline(0)
    index = [(36, 112), (33.5, 104)] + finger((38, 102), (22, 77), 15, 11.5, bend=-.08, knuckle=.06, skew=.12) + \
            [(47, 102), (46, 109)]
    fist = [(28, 104), (40, 98.5), (56, 100), (66, 107), (67, 117), (60, 125), (42, 126.5), (29, 122.5), (24, 113)]
    out = [ellipse(48, 110, 32, 17, art.fade('#9a4c08', .45))]
    for part in (index, thumb, fist):
        out.append(path(smooth_d([(x + 3, y + 3.5) for x, y in part]), '#b85c08', .35))
    out += hand_part(art, thumb, m, -.1, light=(.3, .3), cast=None)
    out.append(hand_glass(art, thumb, m, hl=.3, dots=0, rim=.5, edge=.35))
    out += thumb_details(art, th, m, nail=2.4, light_side=-1, t0=.3)
    out += hand_part(art, fist, m, .35, light=(.35, .25), cast=(1.2, 1.8), cast_op=.45)
    for i, (y, x1, h) in enumerate(((106.5, 63, 9.5), (115, 65.5, 9.5), (122.5, 60, 7.5))):
        pts = curled(27 + i, y, x1, h, .8)
        out += hand_part(art, pts, m, -.2 + i * .3, light=(.4, .25), cast=(.7, 1.6), cast_op=.65)
    out.append(hand_glass(art, fist, m, hl=.3, dots=0, rim=.5, edge=.4))
    out += details(art, m, knuckles=[(x1 - 4, y - 2, 3, 1.8, -15) for y, x1, h in ((106.5, 63, 0), (115, 65.5, 0))])
    out += hand_part(art, index, m, -.5, light=(.4, .3), cast=(1.6, 2.2), cast_op=.5)
    out.append(hand_glass(art, index, m, hl=.45, dots=.8, rim=.7, edge=.4))
    out += details(art, m, nails=[((22.5, 78), (29.5, 90), 7.5, 10)], creases=[([(27.5, 93.5), (33, 91)], 1.2, .3)])
    return [group(out, 'translate(46 118) scale(1.1) translate(-46 -118)')]


# ---------------------------------------------------------------- people

HAIR = dict(hi='#c08a58', light='#94603a', base='#6e4022', shade='#4c2a14', deep='#2e1708', bounce='#5e3618')


def neck_and_shirt(art, color, m=M):
    """Neck, shoulders and arms as continuous curves: the neck grows out under the jaw and flows into the trapezius
    and the round shoulders; the shirt follows them with a soft crew neckline."""
    c = ramp(color)
    neck = [(54, 70), (55, 84), (51, 92), (64, 96), (77, 92), (73, 84), (74, 70)]
    out = [path(smooth_d(neck), art.lin([(0, m['deep']), (.35, m['shade']), (1, m['base'])]))]
    shirt = [(50, 88), (38, 92), (25, 98), (16, 108), (12, 120), (11, 134), (117, 134), (116, 120), (112, 108),
             (103, 98), (90, 92), (78, 88), (71, 94), (64, 96.5), (57, 94)]
    out.append(path(smooth_d(shirt), art.ball(c, .36, .15, .95)))
    out.append(glass(art, smooth_pts(shirt, 6), lighter(color, .4), hl=.3, dots=0, edge=.35))
    out += crease(art, [(48, 90), (57, 96), (64, 98.5), (71, 96), (80, 90)], 2.4, deeper(color, .35), .45)  # neckline
    out += crease(art, [(30, 104), (34, 116), (33, 128)], 2, deeper(color, .3), .3)                          # fabric folds
    out += crease(art, [(98, 104), (95, 116), (96, 128)], 2, deeper(color, .3), .3)
    return out


def face_person(art, m=M):
    """A natural head: wider cranium, soft cheeks, a narrower jaw; organic ears; small features."""
    out = []
    for s in (-1, 1):
        ear = [(64 + s * 28, 52), (64 + s * 34, 49), (64 + s * 37, 56), (64 + s * 35, 66), (64 + s * 30, 71), (64 + s * 27, 66)]
        out.append(path(smooth_d(ear), art.ball(m, .4 if s < 0 else .2, .3, .85)))
        out += crease(art, [(64 + s * 33, 54), (64 + s * 34.5, 60), (64 + s * 32, 66)], 1.6, m['deep'], .45)
    head = [(64, 22), (82, 26), (92, 40), (93, 56), (89, 70), (81, 81), (72, 87.5), (64, 89), (56, 87.5), (47, 81), (39, 70),
            (35, 56), (36, 40), (46, 26)]
    out.append(path(smooth_d(head), art.ball(m, .42, .32, .78)))
    out.append(glass(art, smooth_pts(head, 6), lighter(m['light'], .3), hl=.4, dots=0, rim=.6, edge=.45))
    # features
    for x in (52.5, 75.5):
        out.append(ellipse(x + .4, 60, 5, 5.6, art.fade(m['deep'], .3)))
        out.append(ellipse(x, 59, 3.6, 4.6, art.rad([(0, '#6b4424'), (.55, '#3b2210'), (1, '#140a04')], .42, .6, .6)))
        out += [glint(x - 1.1, 57.2, 1.4), glint(x + 1.2, 60.6, .6, .7)]
    out += crease(art, [(47, 50), (52, 48), (58, 49.5)], 2.4, '#5a3418', .8, soft=False)
    out += crease(art, [(70, 49.5), (76, 48), (81, 50)], 2.4, '#5a3418', .8, soft=False)
    out += crease(art, [(61, 69), (64, 70.5), (67, 69)], 1.6, m['deep'], .5)                # under the nose
    out.append(spec(art, 63, 66, 2.4, 1.6, 0, .45))                                          # tip of the nose
    out += [ellipse(46, 71, 6, 3.6, art.fade(BLUSH, .4)), ellipse(82, 71, 6, 3.6, art.fade(BLUSH, .4))]
    out += crease(art, [(56, 75.5), (64, 79.5), (72, 75.5)], 2.6, '#6e3a16', .9, soft=False)  # smile
    out.append(spec(art, 64, 82.5, 4, 1.4, 0, .35))                                          # light on the lower lip
    return out


def hair_locks(art, flows, lights):
    out = []
    for pts, w in flows:
        out += crease(art, pts, w, HAIR['deep'], .5)
    for pts, w in lights:
        out += crease(art, pts, w, '#e8b888', .35, soft=False)
    return out


def person(art):
    back = [(34, 60), (31, 42), (38, 26), (52, 16), (68, 14), (84, 18), (95, 31), (97, 47), (94, 62), (88, 46), (64, 38), (40, 46)]
    out = [path(smooth_d(back), art.ball(HAIR, .4, .25, .85))]
    out += neck_and_shirt(art, '#2fb59a') + face_person(art)
    front = [(35, 63), (33, 47), (36, 32), (44, 22), (55, 15.5), (69, 13), (84, 17), (94, 28), (97, 44), (94.5, 60), (92, 65),
             (89.5, 53), (87, 43), (80, 40), (73, 44.5), (67, 37.5), (59, 39), (52.5, 45), (50, 35), (45.5, 38.5), (41, 47),
             (38.5, 56)]
    out.append(path(smooth_d(front), art.ball(HAIR, .4, .22, .85)))
    out.append(glass(art, smooth_pts(front, 6), '#d8a070', hl=.4, dots=.7, edge=.4))
    out += crease(art, [(55, 16), (53.5, 24), (52, 32)], 2.6, HAIR['deep'], .7)                # the parting
    out += hair_locks(art, [([(57, 19), (70, 21), (84, 28), (90, 38)], 1.8)],
                      [([(60, 17), (72, 18), (84, 23)], 2.2)])
    return out


WOMAN_HAIR_OUTER = [(34, 102), (29, 84), (27.5, 62), (29, 40), (37, 22), (50, 12), (64, 9), (78, 11.5), (90, 20.5), (98.5, 38),
                    (100.5, 62), (99.5, 84), (94, 102)]
# women's hairstyles tried (preview/hair-variants.png): the inner edge of the front hair from the right cheek, across the
# forehead, to the left cheek (the hairline at a third of the face height), the flow lines and the light locks
WOMAN_HAIR = {
    'a': dict(note='side-swept fringe',
              inner=[(92.5, 86), (92, 68), (91.5, 54), (89, 45.5), (83, 40.5), (75, 37.5), (66, 35.5), (58, 33.5), (52.5, 30.5),
                     (50, 26.5), (46.5, 32), (41.5, 41), (38, 53), (36.5, 68), (35.5, 88)],
              flows=[([(52, 16), (64, 20), (78, 28), (88, 40)], 1.8), ([(51, 25), (62, 29), (75, 34.5)], 1.5),
                     ([(47, 19), (38, 34), (33, 60), (32, 90)], 1.8), ([(80, 17), (91, 32), (96, 62), (96, 90)], 1.8)],
              lights=[([(56, 13.5), (70, 15.5), (84, 23)], 2.2), ([(42, 22), (36, 34)], 1.6)]),
    'b': dict(note='lower centre parting',
              inner=[(92.5, 86), (92, 68), (91, 54), (88, 44), (82, 37), (74, 32.5), (67, 30.5), (64, 26), (61, 30.5), (54, 32.5),
                     (46, 37), (40, 44), (37, 54), (36, 68), (35.5, 88)],
              flows=[([(62, 14), (50, 20), (40, 34), (34, 62), (33, 90)], 1.8),
                     ([(66, 14), (78, 20), (88, 34), (94, 62), (95, 90)], 1.8)],
              lights=[([(54, 15), (43, 23), (36, 38)], 2.2), ([(75, 15), (85, 22)], 1.6)]),
    'c': dict(note='soft bangs',
              inner=[(92.5, 86), (92, 68), (91.5, 54), (90, 45), (85, 40.5), (78, 40), (71, 38.2), (64, 39.5), (57, 38.2), (50, 40),
                     (43, 40.5), (38, 45), (36.5, 56), (36, 70), (35.5, 88)],
              flows=[([(56, 18), (55.5, 30), (57, 37)], 1.5), ([(71, 18), (71.5, 30), (70.5, 37)], 1.5),
                     ([(46, 20), (38, 36), (33, 62), (32, 90)], 1.8), ([(82, 20), (90, 36), (95, 62), (96, 90)], 1.8)],
              lights=[([(50, 15), (64, 12.5), (78, 15)], 2.2), ([(42, 24), (37, 36)], 1.6)]),
}
WOMAN_HAIR_USED = 'a'


def woman_technologist(art, hair=None):
    style = WOMAN_HAIR[hair or WOMAN_HAIR_USED]
    back = [(30, 52), (29, 30), (40, 14), (64, 7.5), (88, 14), (99, 30), (98, 52), (100, 74), (104, 94), (98, 104), (90, 98),
            (78, 104), (50, 104), (38, 98), (30, 104), (24, 94), (28, 74)]
    out = [path(smooth_d(back), art.ball(HAIR, .35, .2, .9))]
    out.append(glass(art, smooth_pts(back, 6), '#d8a070', hl=0, dots=0, edge=.35, rim=.5))
    out += neck_and_shirt(art, '#e8577a') + face_person(art)
    front = WOMAN_HAIR_OUTER + style['inner']
    out.append(path(smooth_d(front), art.ball(HAIR, .4, .22, .85)))
    out.append(glass(art, smooth_pts(front, 6), '#d8a070', hl=.4, dots=.7, edge=.4))
    out += hair_locks(art, style['flows'], style['lights'])
    # the laptop seen from behind: an aluminium lid
    lid = rounded_pts([(18, 84), (110, 84), (110, 126), (18, 126)], 6)
    out.append(path(poly_d([(14, 128), (114, 128), (110, 124), (18, 124)]), '#8b929c'))
    out.append(path(poly_d(lid), art.lin([(0, '#f2f4f7'), (.45, '#d3d8df'), (1, '#9ea6b1')])))
    out.append(path(poly_d(lid), art.lin([(0, WHITE, .5), (.25, WHITE, 0), (.75, '#000000', 0), (1, '#000000', .12)], 0, 0, 1, 0)))
    out.append(path(poly_d([(24, 86), (40, 86), (26, 122), (20, 122)]), WHITE, .3))
    out.append(path(smooth_d(heart_pts(64, 105, 6)), art.ball(ramp('#e8577a'), .4, .3, .8)))
    out.append(glass(art, lid, '#ffffff', hl=0, edge=.3, dots=.8))
    return out


DRAW = {
    '1f44d': thumbs_up,
    '1f44b': waving,
    '1f64f': folded,
    '1f9d1': person,
    '1f469-200d-1f4bb': woman_technologist,
}
