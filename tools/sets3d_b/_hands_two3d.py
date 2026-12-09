"""SavEmojis Color 3D, version B — the second pass on the two-hand emojis of the set `hands` (👏 🙌 👐 🤲 🤝 and the
mixed handshakes): each hand is ONE solid (STYLE3D-B.md, "Hands"), drawn with the pose builder of _hands_pose.py;
where two hands overlap, the one behind is a tone deeper (as in 🙏) and the join is a soft shadow."""

import math

from kit3d_b import *  # noqa: F401,F403
from sets3d_b import _hands_new as HN
from sets3d_b._hands_pose import Place, PH, capsule_side, _off, union, thin, finger_poly, tone, shade_col, fpt, \
    HandShape, finger_carving, cuff_lite
from sets3d_b._hands3d import Thumb
from sets3d_b._hands_draw2 import open_hand, finish, keep, FLAT4, SIDE_THUMB, THUMB_OUT
from sets3d_b._hands3d import sleeve, sleeve_side


def marks(mode, cx, cy, r0, r1, angles, color='#3d94e3', w=6.4):
    """Short rounded dashes radiating from (cx, cy) between radii r0 and r1 (joy, a clap)."""
    out = []
    for a in angles:
        x, y = polar(cx, cy, (r0 + r1) / 2, a)
        L = r1 - r0
        out.append(group([rect(x - w / 2, y - L / 2, w, L, w / 2, color)], f'rotate({a + 90:.0f} {x:.1f} {y:.1f})'))
    return keep(mode, out)


PALM4 = {'i': ('up', -5, 1.0), 'm': ('up', -1.5, 1.0), 'r': ('up', 2.5, 1.0), 'l': ('up', 8, 1.0)}


TH_UP = dict(base=(-20, 28), joint=(-35, 12), tip=(-44, -1), wb=22.4, wj=14.2, wt=14.8, back=-1, bump=.5, dent=.3)


def raising(art, tone_, mode='full'):
    """🙌 raising hands (celebration, "hooray"): both hands raised high side by side, palms to the viewer, the
    fingers up and slightly spread, the thumbs out to the sides; the hands almost touching at the little fingers;
    dashes of joy above."""
    out = []
    f = {'i': ('up', -7, 1.0), 'm': ('up', -2, 1.0), 'r': ('up', 3, 1.0), 'l': ('up', 10, 1.0)}
    for flip, x in ((True, 84.6), (False, 43.4)):                 # the right-hand one (mirrored) first
        h, o = open_hand(art, tone_, mode, f, TH_UP, place=Place(x, 74, .66, 5 if flip else -5, flip=flip))
        out += finish(h, o, dots=0 if flip else .7)
    return out + marks(mode, 64, 70, 56, 69, (-148, -118, -90, -62, -32))


def open_hands(art, tone_, mode='full'):
    """👐 open hands (openness, a welcome, "jazz hands"): both hands open, palms to the viewer, leaning OUTWARD into
    a wide V, the fingers spread, the thumbs low on the outer sides, the heels of the hands touching low in the
    middle (not crossing)."""
    out = []
    f = {'i': ('up', -9, 1.0), 'm': ('up', -2, 1.0), 'r': ('up', 6, .98), 'l': ('up', 15, 1.0)}
    for flip, x, rot in ((True, 95, 44), (False, 33, -44)):
        h, o = open_hand(art, tone_, mode, f, TH_UP, place=Place(x, 70, .6, rot, flip=flip))
        out += finish(h, o, dots=0 if flip else .7)
    return out


def palms_up(art, tone_, mode='full'):
    """🤲 palms up together (the cupped hands of prayer, of dua, of receiving): both hands held out PALMS UP, tipped
    toward the viewer, pressed together along the little-finger edges into one shallow cup: we look into the palms
    (the hollow of the cup in shade), the fingers together and short (they curve up toward us, their pads lit at
    the top), the outer edges raised so the pair makes a bowl, the thumbs pointing out and up. (🙌: two tall raised
    hands, spread fingers, joy dashes; 👐: a wide open V.)"""
    out = []
    f = {'i': ('up', -3, .7), 'm': ('up', -1, .74), 'r': ('up', 1, .72), 'l': ('up', 3, .66)}
    th = dict(base=(-20, 30), joint=(-34, 14), tip=(-42, 0), wb=22, wj=13.6, wt=14.2, back=-1, bump=.5, dent=.3)

    def cup(h, shape):
        out = h.b(2, 26, 22, 20, 0, .3)                  # the hollow of the cupped palm
        out += h.g([(-18, 4), (-2, 8), (14, 8), (26, 6)], 5, .45, taper=(.2, .2))   # the fingers bending up
        for k in 'imrl':
            x, y = fpt(shape.parts[k], .88)
            out += h.l(x, y, 4.8, 3.6, 0, .55)            # the pads of the fingertips curving up toward us
        return out
    for flip, x in ((True, 80.4), (False, 47.6)):
        h, o = open_hand(art, tone_, mode, f, th, place=Place(x, 66, .76, -20 if flip else 20, flip=flip, sy=.66),
                         extra=cup)
        out += finish(h, o)
    return out


def clapping(art, tone_, mode='full'):
    """👏 clapping hands: two open hands meeting palm to palm, seen at an angle: the far hand (a tone deeper,
    plainly carved) upright behind, its fingers peeking out on the left; the near hand leaning across it, its back to
    the viewer (nails, knuckles); a soft shadow where they meet; dashes of the clap."""
    m = skin_ramp(tone_)
    out = []
    far_f = {'i': ('up', -3, 1.0), 'm': ('up', -1, 1.0), 'r': ('up', 1.5, 1.0), 'l': ('up', 4, 1.0)}
    shape = HandShape(far_f)
    Pf = Place(52, 72, .72, -14)
    hf = PH(art, shape.outline(None), Pf, tone(tone(m, 1), .25), mode, light=(.36, .3))
    out += hf.body() + finger_carving(hf, shape, 'palm', lights=.3) + hf.glass(hl=0, dots=0, rim=0, edge=0)

    def knuckles(h, shape):
        out = []
        for k in 'imrl':
            x, y = fpt(shape.parts[k], .02)
            out += h.l(x - 1, y + 3, 4.6, 3.4, 0, .34)
        return out
    P = Place(80, 76, .72, 20, flip=True)
    h2, o2 = open_hand(art, tone_, mode, FLAT4, SIDE_THUMB, view='back', place=P, extra=knuckles)
    out += finish(h2, o2, rim=0, dots=0)
    return out + marks(mode, 62, 70, 54, 67, (-150, -122, -58, -30), '#f59a12')


def handshake(art, t1, t2=None, mode='full'):
    """🤝 handshake: two right hands clasped, seen from the side, each person's hand as much in view as the other's:
    A (the left person, tone t1) comes in from the left, the back of the hand toward us; B (the right person, tone
    t2) comes in from the right, and B's four fingers wrap over the back of A's hand, slanting down to the left
    (a groove between each, the nails at their ends); A's thumb lies over the top of B's hand, pointing right. Two
    solids, one per hand: A's thumb is A's own gradient painted over B (the "front part"), so each hand is one
    piece; soft shadows where they overlap."""
    same = t2 is None or t2 == t1
    t2 = t1 if t2 is None else t2
    ma, mb = skin_ramp(t1), skin_ramp(t2)
    if same:                                     # one tone: B a shade deeper, so the two hands part
        mb = tone(mb, .18)
    out = []
    # A: forearm and the back of the hand, from the left cuff; its thumb (drawn last) over B
    ca = [(14, 54), (30, 51.4), (46, 50.6), (58, 52), (66, 57), (68, 68), (64, 80), (54, 86.4), (38, 87.6), (24, 87),
          (14, 87)]
    tax = [(44, 55), (56, 47.6), (70, 43.4), (84, 43)]
    a = PH(art, thin(union(smooth_pts(ca, 3), capsule_side(tax, 12.6, 15)), .5), Place(0, 0, 1), ma, mode,
           light=(.36, .3), r=.86)
    out += a.body()
    out += a.l(30, 60, 14, 5, -3, .4)
    out += a.glass(hl=.06, dots=0, rim=.3, edge=0)
    # B: forearm and hand from the right cuff, its four fingers wrapping over A's back
    cb = [(114, 47), (98, 45.4), (84, 46), (72, 48.4), (66, 52), (68, 66), (74, 78), (86, 84.4), (100, 85.4),
          (114, 85)]
    fingers = [([(66, 50), (55, 60), (47.6, 74)], 10.4, 11.6), ([(73, 51), (63, 63), (56.6, 78)], 10.8, 12),
               ([(80, 53), (71, 65.4), (65.6, 80.6)], 10.4, 11.6), ([(87, 56), (80, 68), (75, 82)], 9.6, 10.8)]
    polys = [capsule_side(ax, w, w0) for ax, w, w0 in fingers]
    b = PH(art, thin(union(smooth_pts(cb, 3), *polys), .5), Place(0, 0, 1), mb, mode, light=(.42, .3), r=.86)
    # B's shadow on A (the fingers stand off A's back a little)
    out += a.g([(44, 60), (46, 74), (52, 84)], 6, .5, taper=(.2, .2))
    out += b.body()
    for (pa, _, _), (pb, _, _) in zip(fingers, fingers[1:]):
        mid = [((x0 + x1) / 2, (y0 + y1) / 2) for (x0, y0), (x1, y1) in zip(pa, pb)]
        out += b.g(mid, 3.4, .62, taper=(.2, .2))
    for ax, w, w0 in fingers:
        tx, ty = ax[-1]
        out += b.n(tx + 1.2, ty - 2.2, 3, 3.6, 30, .85, 0)
    out += b.l(96, 56, 18, 5, -3, .35)
    out += b.glass(hl=.06, dots=0, rim=.3, edge=0)
    # A's thumb over B: its shadow on B, then the thumb in A's own gradient, its light and nail
    out += b.g(_off(tax[1:], 7), 6, .55, taper=(.3, .05))
    out += b.b(88, 46, 4, 5, 0, .4)
    out += a.front(capsule_side(tax, 12.6, 15))
    out += a.n(80.4, 40.6, 4.2, 3, -2, .9, 0)
    out += keep(mode, cuff_lite(art, 2, 46, 17, 95))
    out += keep(mode, cuff_lite(art, 111, 40, 126, 92, '#8a63d2', 'right'))
    return out


DRAW = {
    '1f91d': lambda art, tone, mode='full': handshake(art, tone, None, mode),
    'handshake': lambda art, t1, t2: handshake(art, t1, t2),
    '1f64c': raising,
    '1f450': open_hands,
    '1f932': palms_up,
    '1f44f': clapping,
}
