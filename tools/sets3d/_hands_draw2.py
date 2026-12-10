"""SavEmojis Color 3D, version B — the second pass on the hands of the set `hands`: each emoji drawn on its own, from
its gesture and its meaning, as ONE solid per hand (STYLE3D.md, "Hands"), with the pose builder of _hands_pose.py.
Each function takes (art, tone[, mode]); `mode` 'flat' / 'shade' are the self-checks of _hands_new.Solid."""

import math
import re

from kit3d import *  # noqa: F401,F403
from sets3d import _hands_new as HN
from sets3d._hands_pose import (cuff_lite, cuff, cuff_shadow, Place, HandShape, PH, finger_carving, palm_carving, fpt, shade_col, digit,
                                   FING, tone, across, union, thin, finger_poly, capsule_side, _off)
from sets3d._hands3d import sleeve, sleeve_side, Thumb


def keep(mode, parts):
    return [] if mode == 'shade' else parts


def finish(h, out, hl=.06, dots=0, rim=.3, edge=0, **kw):
    return out + h.glass(hl=hl, dots=dots, rim=rim, edge=edge, hl_size=kw.pop('hl_size', .5), **kw)


# ----------------------------------------------------------------------------------------------- open hands

THUMB_OUT = dict(base=(-20, 28), joint=(-36, 12), tip=(-46, -2), wb=23, wj=14, wt=14.6, back=-1, bump=.5, dent=.3)
THUMB_WIDE = dict(base=(-21, 30), joint=(-37, 17), tip=(-50, 7), wb=21, wj=13.2, wt=14, back=-1, bump=.8, dent=.6)
THUMB_SIDE = dict(base=(-20, 30), joint=(-30, 12), tip=(-35, -4), wb=20, wj=13, wt=13.8, back=-1, bump=.7, dent=.5)


def thumb_palm(h, th, crease=0):
    """A thumb seen from its pad side (palm views), as soft overlays inside the hand's one outline: a soft shade along
    its inner side (toward the palm), a soft light along its outer side and on the pad of its tip, a very faint crease
    at the joint, the web with the index in a soft shade."""
    w = th.wj
    out = h.groove(th.line(.1, .92, -th.back, w * .3, 5), w * .36, .42, taper=(.3, .25))
    out += h.groove(th.line(.2, .9, th.back, w * .32, 6), w * .3, .45, color=WHITE, taper=(.35, .35))
    out += h.light_(*th.point(.93, th.back, w * .45), w * .3, w * .26, 0, .35)
    if crease:
        out += h.groove([th.point(.5, -th.back, .3), th.point(.5, -th.back, w * .32)], 2, crease, taper=(.2, .6))
    return out


def thumb_back(h, th):
    """A thumb seen from its nail side (back views): a soft shade along its inner side, a soft light along its outer
    side, a soft light on the knuckle, the nail near the end turned a little toward the viewer."""
    w = th.wj
    out = h.groove(th.line(.12, .92, -th.back, w * .3, 5), w * .36, .42, taper=(.3, .25))
    out += h.groove(th.line(.2, .85, th.back, w * .32, 6), w * .28, .4, color=WHITE, taper=(.35, .35))
    kx, ky = th.point(.5, th.back, w * .3)
    out += h.light_(kx, ky, w * .26, w * .2, 0, .35)
    (px, py) = th.point(.88, th.back, w * .36)
    ux, uy = th.tangent(.9)
    out += h.nail2(px, py, w * .26, w * .36, math.degrees(math.atan2(uy, ux)) + 90, .9, 0)
    return out


def open_hand(art, tone_, mode='full', fingers=None, thumb=THUMB_OUT, view='palm', place=None, front_t=.3,
              nails=None, extra=None, light=(.42, .36), fold=None, hide=(), skip=(), m=None, **shape_kw):
    """An open hand (palm or back view) from a finger spec: one solid, the shared carving.
    fold: (axis, width) of a thumb folded across the palm (then `thumb` is None). m: a skin ramp to use instead of
    the tone's (a far hand a tone deeper)."""
    m = m or skin_ramp(tone_)
    polys = shape_kw.pop('polys', None)
    valley = shape_kw.pop('valley', True)
    nail_kw = {k: shape_kw.pop(k) for k in ('nail_rim', 'nail_k') if k in shape_kw}
    hole = shape_kw.pop('hole', None)
    loc_fn = shape_kw.pop('loc_fn', None)
    shape = HandShape(fingers, thumb=thumb, front_t=front_t, **shape_kw)
    P = place or Place(71, 60, .9)
    th = P.thumb(**thumb) if thumb else None
    loc = shape.outline(Thumb(**thumb) if thumb else None)
    if polys:            # extra parts joined into the one outline (crossed fingers, a curled index...)
        loc = thin(union(smooth_pts(loc, 4), *polys), .3)
    if loc_fn:           # a last touch on the outline (local coordinates)
        loc = loc_fn(loc)
    h = PH(art, loc, P, m, mode, light=light, hole=P.ps(hole) if hole else None)
    out = h.body()
    out += palm_carving(h, shape, view, valley=valley)
    out += finger_carving(h, shape, view, nails=nails, hide=hide, skip=skip, **nail_kw)
    if fold:
        out += across(h, fold[0], fold[1], mound=len(fold) > 2 and fold[2])
    if th is not None:
        out += thumb_back(h, th) if view == 'back' else thumb_palm(h, th)
    if extra:
        out += extra(h, shape)
    return h, out


def raised_hand(art, tone, mode='full'):
    """✋ raised hand: the palm to the viewer, the four fingers straight up and together (a small notch between the
    tips, soft grooves down to the knuckles), the thumb relaxed out to the side: "stop" / "high five"."""
    f = {'i': ('up', -5, 1.0), 'm': ('up', -1.5, 1.0), 'r': ('up', 2.5, 1.0), 'l': ('up', 8, 1.0)}
    h, out = open_hand(art, tone, mode, f, THUMB_OUT)
    return finish(h, out)


def raised_back(art, tone, mode='full'):
    """🤚 raised back of hand: the same raised hand turned round, the BACK to the viewer (the back of a right hand:
    thumb on the left): five clear nails (bigger than on the other hands, with a soft rim), a rounded knuckle bump at
    the base of each finger, two soft tendon lights running from the knuckles toward the wrist, no palm hollow; the
    thumb rests closer along the side, its nail seen from the side."""
    f = {'i': ('up', -5, 1.0), 'm': ('up', -1.5, 1.0), 'r': ('up', 2.5, 1.0), 'l': ('up', 8, 1.0)}
    th = dict(base=(-20, 28), joint=(-33, 11), tip=(-41, -4), wb=22, wj=13.6, wt=14.2, back=-1, bump=.5, dent=.3)

    def knuckles(h, shape):
        out = []
        for k in 'imrl':
            x, y = fpt(shape.parts[k], .02)
            out += h.l(x - 1, y + 2, 5, 3.8, 0, .5)                       # the knuckle bump, lit
            out += h.b(x + 1, y + 7.4, 4.6, 2.4, 0, .22)                  # its soft underside
        for x0, x1 in ((-8, -5), (6, 7)):
            out += h.gl([(x0, 4), (x0 + (x1 - x0) * .5, 22), (x1, 40)], 3.4, .26)  # the tendons
        return out
    h, out = open_hand(art, tone, mode, f, th, view='back', extra=knuckles, nail_rim=.4, nail_k=1.18)
    return finish(h, out)


def splayed(art, tone, mode='full'):
    """🖐️ hand with fingers splayed: the palm to the viewer, all five fingers spread wide apart (the background shows
    between every finger, rounded webs low down), the thumb stretched far out."""
    f = {'i': ('up', -17, .98), 'm': ('up', -4, 1.0), 'r': ('up', 10, .98), 'l': ('up', 26, 1.0)}
    th = dict(base=(-20, 29), joint=(-38, 16), tip=(-52, 6), wb=22, wj=13.4, wt=14.2, back=-1, bump=.5, dent=.3)
    h, out = open_hand(art, tone, mode, f, th, place=Place(70, 61, .86))
    return finish(h, out)


def vulcan(art, tone, mode='full'):
    """🖖 vulcan salute: the palm to the viewer, index and middle finger pressed together leaning one way, ring and
    little finger together leaning the other, a deep V between the middle and the ring finger down to the knuckles;
    the thumb out wide."""
    f = {'i': ('up', -13, 1.0), 'm': ('up', -9.5, 1.0), 'r': ('up', 13, 1.0), 'l': ('up', 17, 1.05)}
    th = dict(base=(-20, 29), joint=(-37, 15), tip=(-49, 3), wb=22, wj=13.4, wt=14.2, back=-1, bump=.5, dent=.3)
    h, out = open_hand(art, tone, mode, f, th, place=Place(70, 61, .88))
    return finish(h, out)


SIDE_THUMB = dict(base=(-20, 28), joint=(-31, 10), tip=(-37, -6), wb=22, wj=13.4, wt=14, back=-1, bump=.5, dent=.3)
FLAT4 = {'i': ('up', -3, 1.0), 'm': ('up', -1, 1.0), 'r': ('up', 1.5, 1.0), 'l': ('up', 4.5, 1.0)}


def wrist_cuff(art, h, P, mode, hw=17.4, y=57.0, color='#4f86e8'):
    """The shared matte cuff on the wrist of a hand built in local coordinates (the wrist at local y ≈ 62, going down):
    the opening at local (0, y), the sleeve running on out of the tile along the arm; its soft shadow on the wrist."""
    cx, cy = P.p(0, y)
    ex, ey = P.p(0, y + 10)
    ax, ay = ex - cx, ey - cy
    L = math.hypot(ax, ay) or 1
    ax, ay = ax / L, ay / L
    k = hw * P.k
    t = []
    for v, e in ((ax, cx), (ay, cy)):
        if v < -1e-6:
            t.append((e - .5) / -v)
        elif v > 1e-6:
            t.append((127.5 - e) / v)
    length = max(6.0, min(t) - k * min(abs(ax), abs(ay)) * 1.1)
    return cuff_shadow(h, cx, cy, ax, ay, k), keep(mode, cuff(art, cx, cy, ax, ay, k, length, color))


def _side_hand(art, tone, mode, place, view, fingers=FLAT4, thumb=None, extra=None, sleeve=True):
    def knuckles(h, shape):
        out = []
        if view == 'back':
            for k in 'imrl':
                x, y = fpt(shape.parts[k], .02)
                out += h.l(x - 1, y + 3, 4.6, 3.4, 0, .34)
        if extra:
            out += extra(h, shape)
        return out
    h, out = open_hand(art, tone, mode, fingers, thumb or SIDE_THUMB, view=view, place=place, extra=knuckles)
    if not sleeve:
        return finish(h, out)
    sh, cf = wrist_cuff(art, h, place, mode)
    return finish(h, out + sh) + cf


def rightwards(art, tone, mode='full'):
    """🫱 rightwards hand: a hand held out flat to the right as if to shake hands: the fingers together pointing right,
    the back of the hand to the viewer (nails, knuckles), the thumb along the top."""
    return _side_hand(art, tone, mode, Place(62, 66, .78, 90), 'back')


def leftwards(art, tone, mode='full'):
    """🫲 leftwards hand: the mirror of 🫱 (the other hand): fingers pointing left, the back to the viewer, thumb on top."""
    return _side_hand(art, tone, mode, Place(66, 66, .78, -90, flip=True), 'back')


FAN = {'i': ('up', -7, .98), 'm': ('up', -1.5, 1.0), 'r': ('up', 4, .98), 'l': ('up', 10, .92)}
THUMB_NEAR = dict(base=(-20, 28), joint=(-32, 13), tip=(-39, -1), wb=22, wj=13.4, wt=14, back=-1, bump=.5, dent=.3)


def palm_down(art, tone, mode='full'):
    """🫳 palm down hand: the hand held out flat, palm DOWN, seen from above: the broad back of the hand fills the
    view (knuckles, five nails), the fingers fanned a little and drooping to the lower right, the thumb at the NEAR
    (bottom) edge. (🫱 is the hand on edge, thumb on top.)"""
    return _side_hand(art, tone, mode, Place(64, 58, .8, 104, flip=True, sx=1.06), 'back', FAN, THUMB_NEAR)


def palm_up(art, tone, mode='full'):
    """🫴 palm up hand: the hand held out flat, palm up, as if offering or asking: we see the palm (no nails) cupped a
    little (its hollow in shade, the pads of the fingertips lit as they curve up), the fingers pointing right and
    slightly up, the thumb on the far (top) side."""
    def cup(h, shape):
        out = []
        for k in 'imrl':
            out += h.l(*fpt(shape.parts[k], .9), 4.4, 3.4, 0, .4)
        return out
    return _side_hand(art, tone, mode, Place(63, 68, .78, 82, sx=.84), 'palm', extra=cup)


MOTION = '#3d94e3'                 # the blue of the motion dashes: bold enough to read at 20 px


def _motion(x, ys, w):
    return [crease(None, [(x, y), (x + w, y)], 6.4, MOTION, 1, soft=False) for y in ys]


def pushing(art, tone, mode='full', mirror=False):
    """🫷 leftwards pushing hand: a hand pushing to the left, fingers up and together, the back of the hand to the
    viewer (nails, knuckles; the left hand, so its thumb is on the right), tilted into the push; motion lines behind
    it on the right. 🫸 (mirror): the right hand pushing right, lines on the left."""
    f = FLAT4
    place = Place(58, 58, .8, -12) if not mirror else Place(70, 58, .8, 12, flip=True)
    th = SIDE_THUMB

    def knuckles(h, shape):
        out = []
        for k in 'imrl':
            x, y = fpt(shape.parts[k], .02)
            out += h.l(x - 1, y + 3, 4.6, 3.4, 0, .34)
        return out
    h, out = open_hand(art, tone, mode, f, th, view='back', place=place, extra=knuckles)
    out = finish(h, out)
    marks = []
    for y, w in ((40, 16), (60, 20), (80, 16)):          # bold motion dashes (the push), readable at 20 px
        x0 = 104 if not mirror else 24 - w
        marks.append(rect(x0, y - 3.3, w, 6.6, 3.3, MOTION))
    return out + keep(mode, marks)


# ----------------------------------------------------------------------------------------------- partly open

def victory(art, tone, mode='full'):
    """✌️ victory hand: the palm to the viewer, index and middle finger up in a V (the background between them down to
    the knuckles), the ring and little finger curled into the palm, held down by the thumb folded across them (its
    nail toward us)."""
    f = {'i': ('up', -13, 1.0), 'm': ('up', 7, 1.0), 'r': ('curl', 0), 'l': ('curl', -1)}
    fold = ([(-34, 50), (-20, 37), (-5, 24), (7, 16), (19, 12)], 13.5, True)   # from the mound
    h, out = open_hand(art, tone, mode, f, None, fold=fold, hide='rl', place=Place(68, 61, .92), loc_fn=lambda loc: _smooth_left(loc, -3, 22))
    return finish(h, out)


def index_up(art, tone, mode='full'):
    """☝️ index pointing up: the palm to the viewer, the index straight up, the other three fingers curled into the
    palm, the thumb folded across the middle and ring finger (its nail toward us). (👆 is the back of the hand.)"""
    f = {'i': ('up', -2, 1.02), 'm': ('curl', 1), 'r': ('curl', 0), 'l': ('curl', -1)}
    fold = ([(-34, 50), (-20, 37), (-6, 23), (5, 14.6), (15, 10)], 13.5, True)   # from the mound
    h, out = open_hand(art, tone, mode, f, None, fold=fold, hide='mr', place=Place(70, 64, .92), loc_fn=lambda loc: _smooth_left(loc, -3, 22))
    return finish(h, out)


def horns(art, tone, mode='full'):
    """🤘 sign of the horns: the palm to the viewer, the index and the little finger up (leaning a little apart), the
    middle and ring finger curled into the palm and held by the thumb folded across them."""
    f = {'i': ('up', -9, 1.0), 'm': ('curl', 0), 'r': ('curl', 0), 'l': ('up', 12, 1.12)}
    fold = ([(-34, 50), (-20, 37), (-6, 23), (4, 14.6), (14, 10)], 13.5, True)   # from the mound
    h, out = open_hand(art, tone, mode, f, None, fold=fold, hide='mr', place=Place(68, 61, .92), loc_fn=lambda loc: _smooth_left(loc, -3, 22))
    return finish(h, out)


def love_you(art, tone, mode='full'):
    """🤟 love-you gesture (I L Y in sign language): the palm to the viewer, the thumb stretched out to the side, the
    index and the little finger up, the middle and ring finger curled into the palm (their nails show)."""
    f = {'i': ('up', -9, 1.0), 'm': ('curl', 0), 'r': ('curl', 0), 'l': ('up', 13, 1.12)}
    th = dict(base=(-20, 29), joint=(-37, 16), tip=(-50, 5), wb=22, wj=13.4, wt=14.2, back=-1, bump=.5, dent=.3)
    h, out = open_hand(art, tone, mode, f, th, place=Place(72, 62, .9))
    return finish(h, out)


def call_me(art, tone, mode='full'):
    """🤙 call me hand: the thumb and the little finger stretched out (like a phone receiver), the index, middle and
    ring finger curled into the palm (their nails show); the palm to the viewer, the hand tilted."""
    f = {'i': ('curl', 0), 'm': ('curl', 0), 'r': ('curl', 0), 'l': ('up', 40, 1.12)}
    th = dict(base=(-20, 29), joint=(-37, 14), tip=(-50, 0), wb=22, wj=13.4, wt=14.2, back=-1, bump=.5, dent=.3)
    h, out = open_hand(art, tone, mode, f, th, place=Place(70, 64, .9, -14))
    return finish(h, out)


# ----------------------------------------------------------------------------------------------- one finger

def _back_fist(art, tone, mode, up, place, ang=-1.5, lk=1.04):
    """The back of a right hand (thumb side on the left), one finger up, the other three curled: their knuckles a row
    of rounded steps (a light on each bump, a soft groove between them), the thumb folded behind (only its base shows
    on the left edge). No band across the fist."""
    f = {k: ('curl', 0) for k in 'imrl'}
    f[up] = ('up', ang, lk)

    def extra(h, shape):
        out = []
        names = 'imrl'
        for i, k in enumerate(names):
            x, y = fpt(shape.parts[k], .02)
            if k == up:
                out += h.l(x - 1, y + 3, 4.6, 3.4, 0, .3)
                continue
            w = shape.parts[k][4]
            kx, ky = fpt(shape.parts[k], .55)
            out += h.l(kx - 1, ky - 1, w * .3, w * .22, 0, .4)                # the top of the knuckle bump
            out += h.b(kx + .5, ky + 9, w * .5, 4.4, 0, .14)                 # its round underside
        for a, b in zip(names, names[1:]):
            if up in (a, b):
                continue
            (ax_, ay_), (bx_, by_) = fpt(shape.parts[a], .5), fpt(shape.parts[b], .5)
            mx, my = (ax_ + bx_) / 2, (ay_ + by_) / 2
            out += h.g([(mx, my - 4), (mx + .4, my + 4), (mx + 1, my + 12)], 3.6, .55, taper=(.1, .6))
        out += h.l(-19, 28, 5, 16, 6, .3)                    # the base of the thumb on the edge
        out += h.g([(-21, 2), (-18, 14), (-14, 26)], 5, .22)
        return out
    h, out = open_hand(art, tone, mode, f, None, view='back', place=place, extra=extra, mound=.8, valley=False,
                       loc_fn=lambda loc: _smooth_left(_densify(loc), *((-3, 22) if up == 'i' else (-1, 20))))
    return finish(h, out)


def _densify(loc, step=6.0, only=12.0):
    """Points added along the long straight runs of an outline (a raised finger's sides are one long segment each):
    the smoothing of the outline then follows them, instead of swinging out where a side meets the round tip (the
    tip read as a cap with two shoulders, narrower than the finger)."""
    out = []
    n = len(loc)
    for i in range(n):
        (xa, ya), (xb, yb) = loc[i], loc[(i + 1) % n]
        d = math.hypot(xb - xa, yb - ya)
        k = int(d // step) if d > only else 0        # only the long runs: the short ones keep their rounding
        out += [(xa + (xb - xa) * j / (k + 1), ya + (yb - ya) * j / (k + 1)) for j in range(k + 1)]
    return out


def backhand_up(art, tone, mode='full'):
    """👆 backhand index pointing up: the BACK of the hand to the viewer (the nail on the raised index, the knuckles
    of the three curled fingers in a row), the thumb folded behind. (☝️ is the palm side.)"""
    return _back_fist(art, tone, mode, 'i', Place(70, 64, .92))


def backhand_down(art, tone, mode='full'):
    """👇 backhand index pointing down: 👆 turned upside down (the same hand rotated, so the thumb side is now on
    the right); the light still from the top left."""
    out = _back_fist(art, tone, mode, 'i', Place(59, 68, .88, 180))
    return out + keep(mode, cuff_lite(art, 40, 0, 78, 17, side='top'))


def middle_finger(art, tone, mode='full'):
    """🖕 middle finger: the back of the hand, the middle finger straight up with its nail, the index, ring and little
    finger curled (a row of knuckles), the thumb folded behind."""
    return _back_fist(art, tone, mode, 'm', Place(68, 64, .92), ang=0, lk=1.0)


def _smooth_left(loc, y0=-20.0, y1=9.0, keep=None):
    """🤞: the curled index stand-in's knuckle stuck out of the left side of the hand (a knob with a step above and
    below, between the thenar mound and the crossed index): the left contour between local y0 and y1 is set on a
    gentle convex curve from one end to the other (every point of the side there put on it), so the side runs smooth
    from the wrist up to the fingers. keep: a dict that receives the curve, side(y) -> x, for the parts painted in
    front (they must not poke past it)."""
    def x_at(y):        # the left contour's x at height y (the leftmost crossing)
        xs = []
        n = len(loc)
        for i in range(n):
            (xa, ya), (xb, yb) = loc[i], loc[(i + 1) % n]
            if (ya - y) * (yb - y) <= 0 and ya != yb:
                xs.append(xa + (xb - xa) * (y - ya) / (yb - ya))
        return min(xs)
    xa, xb = x_at(y0), x_at(y1)

    def side(y):
        t = (y - y0) / (y1 - y0)
        return xa + (xb - xa) * t - 1.2 * math.sin(math.pi * t)
    if keep is not None:
        keep['side'], keep['span'] = side, (y0, y1)
    return [(side(y) if (x < -8 and y0 < y < y1) else x, y) for x, y in loc]


def crossed(art, tone, mode='full'):
    """🤞 crossed fingers: the palm to the viewer, the middle finger crossed over the back of the index (so from the
    palm the index is in front, leaning right across the middle finger that leans left behind it); the ring and
    little finger curled, held by the folded thumb.
    So that the two read as two crossed fingers even on the darkest tone: the finger behind (the middle) is a step
    deeper than the hand, it takes a soft contact shadow where the index passes over it, and the index in front has
    a thin darker warm rim (as the hands on the smileys) wherever it lies over the middle finger; the two tips part
    above the crossing; a thin crease where each finger leaves the palm."""
    from sets3d._hands_pose import skin_shade
    from sets3d._smileys_hands import offset_pts
    from sets3d._flags_cloth import clip_convex
    # the curled index and middle stand-ins flattened to the knuckle line (they filled the space under the crossing)
    f = {'i': ('curl', -9), 'm': ('curl', -9), 'r': ('curl', 0), 'l': ('curl', -1)}
    # an X: the index from the palm on the left (a little lower) leaning right, the middle from the right leaning
    # left; their axes cross about 40% up, above the palm, so two shafts show under the crossing and two tips above
    # the set's own finger widths and lengths (as on ✌️ 🤟: FING), with their natural taper and round tips
    (_, il, iw, iwt), (_, ml, mw, mwt) = FING['i'], FING['m']
    # leaning only ±18° from close bases: they cross high, the overlap runs a long stretch and the two tips above it
    # stay close, almost parallel (a wide V read as 🫰)
    il, ml = il * 1.03, ml * 1.03
    ib, ia = (-14, 1), 18
    mb, ma = (1, -3), -18
    index = finger_poly(ib, ia, il, iw, iwt)
    middle = finger_poly(mb, ma, ml, mw, mwt)
    # the index painted again in front: a hair inside its outline, so its base never pokes past the hand's side
    ip, mp = ('up', ib, ia, il, iw), ('up', mb, ma, ml, mw)
    front_index = offset_pts(finger_poly((ib[0], ib[1] + 1.5), ia, il + 1.5, iw, iwt), -.8)
    fold = ([(-34, 50), (-20, 37), (-5, 24), (7, 16), (19, 12)], 13.5, True)   # from the mound
    side = {}

    def extra(h, shape):
        out = []
        P = h.P
        rim_col = mix(h.m['shade'], skin_shade(h.m), .5)     # a soft warm edge, as hand_rim on the smileys
        out += h.l(*fpt(mp, .72, -mw * .1), mw * .17, ml * .18, ma, .34)          # its roundness
        out += h.l(*fpt(mp, .93, -mw * .1), mw * .22, mw * .2, ma, .28)           # the pad of its tip
        out += h.b(*fpt(mp, .6, mw * .3), mw * .16, ml * .3, ma, .14)
        # the index in front: its contact shadow on the middle finger, its rim, then the index itself
        over = lambda d: clip_convex(offset_pts(front_index, d), middle)
        for d, op in ((2.6, .07),):
            ring = over(d)
            if len(ring) > 2:
                out += [path(poly_d(P.ps(ring)), rim_col, op)]
        for d, op in ((1.5, .18), (.9, .42)):
            ring = over(d)
            if len(ring) > 2:
                out += [path(poly_d(P.ps(ring)), rim_col, op)]
        if mode == 'full':      # (h.front's smooth_d overshot at the base corners: a knob out of the hand's side)
            y0, y1 = side['span']
            fi = [(max(x, side['side'](y) + .5) if y0 < y < y1 else x, y) for x, y in smooth_pts(front_index, 3)]
            out += [path(poly_d(P.ps(fi)), h.user_fill())]
        out += h.l(*fpt(ip, .55, -iw * .12), iw * .16, il * .28, ia, .3)
        out += h.b(*fpt(ip, .5, iw * .26), iw * .15, il * .32, ia, .16)
        out += h.l(*fpt(ip, .9, -iw * .1), iw * .22, iw * .2, ia, .3)
        # a thin crease where each finger leaves the palm
        for part, w in ((ip, iw), (mp, mw)):
            out += h.g([fpt(part, .06, -w * .36), fpt(part, .03, 0), fpt(part, .06, w * .36)], 2, .4, taper=(.3, .3))
        # the ring and little fingers curled into the palm: from the palm side their middle segments and knuckles
        # show, their tips tucked under the thumb (no nails): a soft crease at each middle joint
        for k in 'rl':
            part = shape.parts[k]
            w = part[4]
            out += h.g([fpt(part, -.15, -w * .34), fpt(part, -.2, 0), fpt(part, -.15, w * .34)], 2.4, .5,
                       taper=(.3, .3))
        return out
    # the index and middle are the crossed fingers drawn as polys: their curled stand-ins in the HandShape get no
    # carving at all (they used to put two nails on the middle of the palm)
    h, out = open_hand(art, tone, mode, f, None, fold=fold, hide='rlim', skip='im', place=Place(68, 62, .92),
                       polys=[index, middle], extra=extra, light=(.5, .48),
                       loc_fn=lambda loc: _smooth_left(loc, keep=side))
    return finish(h, out, hl=.04)


def ok_hand(art, tone, mode='full'):
    """👌 OK hand: the palm to the viewer, the index curled round so that its pad meets the pad of the thumb, making a
    ring with a hole through it (the background shows); the middle, ring and little finger up, fanning out. The ring
    is in the hand's own skin ramp (the light centre sits on the palm, so the ring never fades to white): its outer
    arch lit, the inside of the hole in a soft shade, flowing into the index and thumb bases."""
    f = {'i': ('curl', -3), 'm': ('up', -4, 1.0), 'r': ('up', 8, .98), 'l': ('up', 20, 1.04)}
    th = dict(base=(-20, 28), joint=(-33, 11), tip=(-39, -3), wb=22, wj=13.4, wt=14, back=-1, bump=.5, dent=.3)
    ix = [(-14, -2), (-17, -17), (-23.5, -29), (-33, -32), (-40.5, -25), (-42, -13)]
    index = capsule_side(ix, 11, 13.5)
    hole = ellipse_pts(-29.5, -15.6, 7, 8.4, 14, 15)

    def extra(h, shape):
        out = []
        out += h.g(_off(ix[1:], 3.6), 3.6, .5, taper=(.2, .3))                   # the inside of the ring in shade
        out += h.g([(-34, -4.4), (-25, -6), (-21, -12), (-21.6, -20)], 3.4, .42, taper=(.3, .3))
        out += h.g([(-35, -2), (-29, -4.5), (-23, -8)], 4, .36)                    # the web under the ring
        out += h.gl(_off(ix[1:-1], -3), 3.4, .3)                                  # the arch of the index lit
        out += h.l(-41, -14, 3.2, 3, 0, .26)                                      # the two pads meeting
        out += h.g([(-45, -8.5), (-40, -8), (-36, -9)], 2.6, .45, taper=(.3, .3))
        return out
    h, out = open_hand(art, tone, mode, f, th, place=Place(72, 64, .9), polys=[index], hole=hole, extra=extra,
                       skip='i', light=(.54, .46))
    return finish(h, out, dots=0, hl=.04)


def pinching(art, tone, mode='full'):
    """🤏 pinching hand ("a tiny bit"): the palm to the viewer, the wrist at the bottom; the index bends forward and
    points to the left, the thumb comes up and points to the left as well, the two nearly PARALLEL, one above the
    other, with a small clear gap between their pads (the background shows): the size of something tiny; the middle,
    ring and little finger curled into the palm. (2026-12-10: the owner rejected an arched index meeting the thumb,
    which read as 👌.)"""
    f = {'i': ('curl', -3), 'm': ('curl', 0), 'r': ('curl', 0), 'l': ('curl', 0)}
    th = dict(base=(-20, 28), joint=(-31, 1), tip=(-47, -7.6), wb=22, wj=13.4, wt=13, back=-1, bump=.5, dent=.3)
    ix = [(-14, -2), (-17, -15), (-24, -22.6), (-35, -25), (-48, -25.4)]
    index = capsule_side(ix, 12, 14)

    def extra(h, shape):
        out = []
        out += h.g(_off(ix[1:], 4), 3.4, .5, taper=(.2, .3))                     # the underside of the index in shade
        out += h.g([(-33, 2), (-27, -1.6), (-22, -6)], 4, .36)                     # the web between them
        out += h.gl(_off(ix[1:-1], -3.4), 3.4, .32)                               # the top of the index lit
        out += h.n(-45.6, -27.6, 3.4, 2.6, 0, .85, .3)                             # the index nail, seen from the side
        for k in 'mrl':                                                            # the curled fingers: soft pads
            x, y = fpt(shape.parts[k], .5)
            out += h.b(x, y + 5, shape.parts[k][4] * .36, 3, 0, .22)
        for a, b in zip('mr', 'rl'):
            (ax_, ay_), (bx_, by_) = fpt(shape.parts[a], .5), fpt(shape.parts[b], .5)
            mx, my = (ax_ + bx_) / 2, (ay_ + by_) / 2
            out += h.g([(mx, my - 3), (mx + .3, my + 4), (mx + .6, my + 9)], 3, .45, taper=(.1, .6))
        return out
    h, out = open_hand(art, tone, mode, f, th, place=Place(80, 64, .94), polys=[index], extra=extra,
                       skip='imrl', light=(.54, .46), nails=False)
    return finish(h, out, dots=0, hl=.04)


DRAW = {
    '1f44c': ok_hand,
    # '1f90f': pinching,   # palm view, rejected 2026-12-10 (the owner wants the side view): _hands_draw3.pinch_side
    '1f446': backhand_up,
    '1f447': backhand_down,
    '1f595': middle_finger,
    '1f91e': crossed,
    '270c': victory,
    '261d': index_up,
    '1f918': horns,
    '1f91f': love_you,
    '1f919': call_me,
    '270b': raised_hand,
    '1f91a': raised_back,
    '1f590': splayed,
    '1f596': vulcan,
    '1faf1': rightwards,
    '1faf2': leftwards,
    '1faf3': palm_down,
    '1faf4': palm_up,
    '1faf7': pushing,
    '1faf8': lambda art, tone, mode='full': pushing(art, tone, mode, True),
}
