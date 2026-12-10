"""SavEmojis Color 3D, version B — the second pass on the two-hand emojis of the set `hands` (👏 🙌 👐 🤲 🤝 and the
mixed handshakes): each hand is ONE solid (STYLE3D.md, "Hands"), drawn with the pose builder of _hands_pose.py;
where two hands overlap, the one behind is a tone deeper (as in 🙏) and the join is a soft shadow."""

import math

from kit3d import *  # noqa: F401,F403
from sets3d import _hands_new as HN
from sets3d._hands_pose import deeper_skin, Place, PH, capsule_side, _off, union, thin, finger_poly, tone, shade_col, fpt, \
    HandShape, finger_carving, cuff_lite
from sets3d._hands3d import Thumb
from sets3d._hands_draw2 import open_hand, finish, keep, FLAT4, SIDE_THUMB, THUMB_OUT
from sets3d._hands3d import sleeve, sleeve_side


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
        out += mark('hand', finish(h, o, dots=0 if flip else .7), x=x, y=110)
    return out + mark('lines', marks(mode, 64, 70, 56, 69, (-148, -118, -90, -62, -32)))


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
        out = h.b(2, 26, 21, 19, 0, .36, h.m['deep'])    # the hollow of the cupped palm: a deeper warm skin tone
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
    # no thumb is drawn on the far hand: its socket left a dent in the left side (2026-12-10), set smooth here
    from sets3d._hands_draw2 import _smooth_left
    hf = PH(art, _smooth_left(shape.outline(None), -20, 26), Pf, deeper_skin(m, .26), mode, light=(.36, .3))
    out += hf.body() + finger_carving(hf, shape, 'palm', lights=.3) + hf.glass(hl=0, dots=0, rim=0, edge=0)
    out = mark('farhand', out)

    def knuckles(h, shape):
        out = []
        for k in 'imrl':
            x, y = fpt(shape.parts[k], .02)
            out += h.l(x - 1, y + 3, 4.6, 3.4, 0, .34)
        return out
    P = Place(80, 76, .72, 20, flip=True)
    h2, o2 = open_hand(art, tone_, mode, FLAT4, SIDE_THUMB, view='back', place=P, extra=knuckles)
    out += mark('hand', finish(h2, o2, rim=0, dots=0))
    return out + mark('lines', marks(mode, 62, 70, 54, 67, (-150, -122, -58, -30), '#f59a12'))


def handshake(art, t1, t2=None, mode='full'):
    """🤝 handshake: two right hands clasped, seen from the side, each person's hand as much in view as the other's:
    A (the left person, tone t1) comes in from the left, the back of the hand toward us; B (the right person, tone
    t2) comes in from the right, and B's four fingers come round A's hand from below and lie across its back,
    slanting up to the left (a groove between each, the nails at their tips); A's thumb lies over the top of B's hand,
    pointing right. Two
    solids, one per hand: A's thumb is A's own gradient painted over B (the "front part"), so each hand is one
    piece; soft shadows where they overlap."""
    same = t2 is None or t2 == t1
    t2 = t1 if t2 is None else t2
    ma, mb = skin_ramp(t1), skin_ramp(t2)
    if same:                                     # one tone: B a step deeper, so the two hands part
        mb = deeper_skin(mb, .2)
    out = []
    # A: forearm and the back of the hand, from the left cuff; its thumb (drawn last) over B
    ca = [(14, 54), (30, 51.4), (46, 50.6), (60, 50.6), (66.4, 55.4), (68, 68), (64, 80), (54, 86.4), (38, 87.6), (24, 87),
          (14, 87)]
    tax = [(46, 57.4), (56.4, 47.8), (70, 43.4), (84, 43)]   # the round base of the thumb just inside the back of the hand: no notch over it
    a = PH(art, thin(union(smooth_pts(ca, 3), capsule_side(tax, 12.6, 12.6)), .5), Place(0, 0, 1), ma, mode,
           light=(.36, .3), r=.86)
    out += a.body()
    out += a.l(30, 60, 14, 5, -3, .4)
    out += a.glass(hl=.06, dots=0, rim=.3, edge=0)
    # B: forearm and hand from the right cuff, its four fingers wrapping over A's back
    cb = [(114, 47), (98, 45.4), (84, 46), (72, 48.4), (63, 51), (62.4, 57), (68, 66), (74, 78), (86, 86), (100, 89),
          (114, 87.4)]
    # as in a real handshake the thumbs are on top and each hand's fingers go round the other hand from below (the
    # little-finger side): B's four fingers come up from under A's hand and lie across its back, slanting up to the
    # left, the nails at their tips (2026-12-09: they came down from the top before, which no handshake does)
    fingers = [([(68, 86), (59, 77.4), (54, 65.4)], 9.2, 10.4), ([(75.6, 86.6), (67, 76.4), (62.4, 63.4)], 9.6, 10.8),
               ([(83, 86), (75, 75.8), (70.6, 63.6)], 9.2, 10.4), ([(90, 84.6), (83, 75), (79, 65.6)], 8.4, 9.6)]
    polys = [capsule_side(ax, w, w0) for ax, w, w0 in fingers]
    # where the fingers bend round the bottom of A's hand: one smooth row of knuckles, not four separate ends
    bend = smooth_pts([(60, 82), (72, 80.4), (86, 80), (97, 79), (100.4, 84.6), (97, 90), (86, 92.4), (73, 92.6),
                       (63.4, 90.6), (59, 86.4)], 3)
    b = PH(art, thin(union(smooth_pts(cb, 3), bend, *polys), .5), Place(0, 0, 1), mb, mode, light=(.42, .3), r=.86)
    # B's shadow on A (the fingers stand off A's back a little)
    out += a.g([(50, 84), (45.6, 73), (46, 61)], 6, .5, taper=(.2, .2))
    out += b.body()
    for (pa, _, _), (pb, _, _) in zip(fingers, fingers[1:]):
        mid = [((x0 + x1) / 2, (y0 + y1) / 2) for (x0, y0), (x1, y1) in zip(pa, pb)]
        out += b.g(mid, 2.4, .42, taper=(.25, .3))
    for ax, w, w0 in fingers:
        tx, ty = ax[-1]
        out += b.n(tx + 1.2, ty + 1.6, 2.5, 3, -36, .7, 0)
    out += b.l(96, 56, 18, 5, -3, .35)
    out += b.glass(hl=.06, dots=0, rim=.3, edge=0)
    # A's thumb over B: its shadow on B, then the thumb in A's own gradient, its light and nail
    out += b.g(_off(tax[1:], 7), 6, .55, taper=(.3, .05))
    out += b.b(88, 46, 4, 5, 0, .4)
    out += a.front(capsule_side(tax, 12.6, 12.6))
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


# ----------------------------------------------------------------------------------------------- 🫶

HEART_HAND = [
    (65, 47.6),                                                                      # the fingertips touching
    (64.4, 43.4), (62.6, 38.2), (59.4, 32.6), (54, 27.4), (50.6, 26.6), (47, 24.6), (40.4, 24.6), (34.6, 27), (28, 29.6),
    (24.2, 35.6), (20, 42), (19, 50), (19.8, 58), (20, 66), (18.6, 80), (15.6, 94), (12.4, 106), (9.4, 118),
    (8.6, 124.4),                                                                    # the lobe, the outer side
    (20, 125.4), (31, 124.4),                                                        # the wrist
    (32.4, 117.4), (35, 112.6), (39.4, 110.4), (46.4, 108.4), (54, 106.8), (60, 105), (63.6, 101.8),
    (65, 97.4),                                                                      # the thumb; its tip touching
    (64.2, 93.8), (62, 90.6), (59, 86), (53, 78.4), (47.4, 71), (43, 63.4), (40.8, 56.4), (41.2, 49.6),
    (44.4, 43.6), (49.6, 40.8), (55.6, 41.6), (60.4, 45.6), (63.4, 50), (64.8, 50.2)]  # the edge of the hole


def heart_hands(art, tone_, mode='full'):
    """🫶 heart hands: two hands make a heart, each ONE solid (the right one the mirror of the left): the four curled
    fingers of each hand arch over the top into one of the heart's rounded lobes (grooves between the fingers, the
    fingertips meeting the other hand's at the notch in the middle), the palm curves down the side, the THUMB lies
    along the bottom (a rounded tip with its nail) and meets the other thumb at the heart's point; the wrists go
    down apart. A soft groove where the two hands meet; the heart's hole shows the background."""
    m = skin_ramp(tone_)
    out = []
    for flip in (False, True):
        P = Place(128, 0, 1, flip=True) if flip else Place(0, 0, 1)
        h = PH(art, HEART_HAND, P, m, mode, light=(.42, .3), r=.86)
        o = h.body()
        o += h.b(63.4, 47.6, 2.6, 3.4, 0, .45)            # the soft shadow where the tips touch
        o += h.b(63.4, 97.4, 2.6, 3.4, 0, .45)
        # the curled fingers over the lobe: grooves from the hole's edge out to the outline, deepest at the outline
        for pts in ([(44, 47.6), (34, 41.6), (24.4, 35.8)], [(48.6, 41.6), (41.6, 33.4), (34.8, 27.2)],
                    [(55.6, 42), (53.6, 34), (50.8, 26.8)]):
            o += h.g(pts, 4.2, .8, taper=(.5, .02))
        for x, y, rx, ry, rot in ((25.6, 46, 3.4, 7, 30), (33.6, 33, 3.2, 6.4, 55), (44, 28, 3, 6, 80),
                                  (56, 33, 2.8, 6, 110)):
            o += h.l(x, y, rx, ry, rot, .42)                   # the lit back of each curled finger
        for x, y, rot in ((60.6, 47.6, 40), (55, 43.6, 75), (48.4, 42.8, 100), (43.4, 47, 140)):
            o += h.b(x, y, 2.4, 4, rot, .34)                   # the fingertips curling into the hole
        # the palm down the side: lit on the outside, the inner side (toward the hole) in shade
        o += h.l(26, 70, 5, 14, 4, .3)
        o += h.g([(43.4, 58), (46.6, 68.6), (54, 78.6), (60, 86)], 5, .42, taper=(.3, .3))
        # the thumb along the bottom: the groove over it, its roundness, its nail near the tip
        o += h.g([(33, 108), (41, 100.6), (50, 97), (59.4, 95.4)], 4.6, .66, taper=(.1, .25))
        o += h.gl([(40, 106.4), (50, 101.6), (58, 100.4)], 3.4, .34)
        o += h.b(50, 106.6, 10, 2.2, -4, .3)
        o += h.n(59.4, 97.8, 3.6, 2.2, -8, .72, .3)
        o += h.b(22, 112, 6, 10, 4, .22)                       # the wrist turning away
        out += finish(h, o)
    return out


DRAW['1faf6'] = heart_hands
