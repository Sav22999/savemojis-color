"""SavEmojis Color 3D, version B — the second pass on the hands of the set `hands`: the side views and the fists
(👈 👉 ✊ 👊 🤛 🤜 🫵 🫹 🫺), each drawn on its own as ONE solid per hand (STYLE3D.md, "Hands"). The outlines are
written anchor by anchor in page coordinates (`Place()` = identity, `Place(128, 0, flip=True)` = the mirror)."""

import math

from kit3d import *  # noqa: F401,F403
from sets3d import _hands_new as HN
from sets3d._hands_pose import cuff_lite, cuff, cuff_shadow, Place, PH, capsule_side, _off, shade_col, el1, across, union, thin, finger_poly
from sets3d._hands3d import sleeve, sleeve_side


def keep(mode, parts):
    return [] if mode == 'shade' else parts


def finish(h, out, hl=.06, dots=0, rim=.3, edge=0, **kw):
    return out + h.glass(hl=hl, dots=dots, rim=rim, edge=edge, hl_size=kw.pop('hl_size', .5), **kw)


ID = Place(0, 0, 1)
MIRROR = Place(128, 0, 1, flip=True)


MOTION = '#3d94e3'


def motion(mode, x, ys, w, color=MOTION):
    """Short rounded motion dashes, bold (6.6 thick) so that they read at 20 px."""
    return keep(mode, [rect(x, y - 3.3, w, 6.6, 3.3, color) for y in ys])


# ----------------------------------------------------------------------------------------------- 👉 👈

POINT = [
    (22, 94), (20.4, 84), (20.4, 68), (22, 58),                                      # the wrist (in the cuff)
    (27, 46), (35, 38), (46, 32.4), (58, 30), (69, 30.2), (77, 32.2), (81.4, 36), (80.6, 40.4),  # back; the thumb
    (90, 41.6), (104, 41.6), (113.6, 42.4), (118.6, 45.2), (119.4, 49.4), (116.8, 53.4), (108, 55), (95, 55.4),
    (88, 56),                                                                        # the index, pointing
    (93, 60), (94, 66), (91, 71.4), (85, 73.4),                                      # the middle finger, curled
    (88.6, 77), (88, 83.4), (83, 88.4), (77, 89.6),                                  # the ring finger
    (79, 93), (76.6, 98.4), (68, 102),                                               # the little finger, tucked in
    (56, 104), (44, 103.4), (34, 100.6), (26.4, 97)]                                 # the heel, rounding to the wrist


def pointing(art, tone, mode='full', left=False):
    """👉 backhand index pointing right: the back of the hand to the viewer, the index straight out to the right (its
    nail at the tip), the thumb lying along the top of the hand with its nail, the middle, ring and little finger
    curled under the index as rounded steps getting smaller (little finger smallest, tucked in), the wrist in a cuff
    on the left. 👈 is the mirror (the other hand)."""
    m = skin_ramp(tone)
    P = MIRROR if left else ID
    h = PH(art, POINT, P, m, mode, light=(.4, .38), r=.82)
    out = keep(mode, [contact_shadow(art, *P.p(62, 103), 40, 2.6, .18)])
    out += h.body()
    # the curled fingers: grooves from the notches back into the fist, a light on top of each, a shade under each
    for pts, w in (([(87, 56), (78, 56.6), (68, 56)], 4.6), ([(84.6, 72.4), (76, 72.6), (66, 71.6)], 4.6),
                   ([(78, 88.2), (70, 88.6), (61, 88)], 4.2)):
        out += h.g(pts, w, .7, taper=(0, .6))
    for x, y, rx, ry in ((80, 60.6, 9, 2.8), (78, 76.4, 8, 2.6), (72, 91.8, 6.4, 2.4)):
        out += h.l(x, y, rx, ry, 0, .42)
    for x, y in ((89.4, 61), (85.6, 77), (78, 92)):
        out += h.l(x, y, 2.4, 2, 30, .5)                                              # the bent knuckles
    out += h.b(52, 92, 22, 8, 0, .16)                                                 # the heel turning away
    # the index: a light along its top, a shade along its underside, its nail
    out += h.l(98, 45.2, 15, 2.4, 0, .45)
    out += h.g([(84, 53), (98, 53.4), (112, 52.6)], 4.4, .4, taper=(.3, .3))
    out += h.n(112.6, 46.4, 4.2, 3.4, 0, .9, .3)
    out += h.l(82, 44.6, 3.4, 2.6, 0, .35)                                            # its knuckle
    # the thumb on top: its shadow on the hand and the index, a light along it, the nail at its end
    out += h.g([(40, 42), (56, 43.4), (70, 43.6), (80, 42)], 5.4, .7, taper=(.4, .1))
    out += h.l(57, 35, 16, 2.8, -2, .5)
    out += h.n(74.6, 35.4, 4, 3.2, -4, .9, .35)
    # the back of the hand: lit, a soft valley toward the wrist
    out += h.l(46, 60, 14, 12, 0, .26)
    cx, cy = P.p(21.6, 76)
    ax = 1 if left else -1
    out += cuff_shadow(h, cx, cy, ax, 0, 21)
    out = finish(h, out)
    out += keep(mode, cuff(art, cx, cy, ax, 0, 21, 128 - cx if left else cx))
    return out


# ----------------------------------------------------------------------------------------------- ✊

FIST = [
    (34, 126), (31, 110), (27.5, 94), (25.6, 80), (26, 66),                          # wrist, the thumb side
    (24.4, 56), (24, 44), (26.6, 34.4), (32, 30), (38.6, 31),                        # the index, curled
    (41.6, 27), (47.4, 23.6), (54, 24.4), (57.4, 27.4),                              # the middle finger
    (60.6, 24.6), (66.6, 23.4), (72.4, 25.6), (74.8, 29.4),                          # the ring finger
    (78.6, 28.4), (84, 30.4), (87.6, 36), (88.6, 46), (88.6, 58),                    # the little finger
    (89.6, 72), (90, 88), (87.4, 102), (82, 114), (79, 126)]                         # the outer side, wrist


def raised_fist(art, tone, mode='full'):
    """✊ raised fist: a fist held up, the palm side to the viewer: the four curled fingers side by side on top (the
    backs of their middle segments, rounded, the index biggest, each parted by a soft groove), the thumb folded
    across the index and middle finger below them (its nail toward us), the wrist going down."""
    m = skin_ramp(tone)
    h = PH(art, FIST, Place(4, 0, 1), m, mode, light=(.42, .34), r=.84)
    out = h.body()
    # the curled fingers: soft grooves between them, from the notches down to the thumb
    for x0, x1 in ((39.4, 40), (57.4, 57), (74.8, 73.6)):
        out += h.g([(x0, 32), (x0 + .2, 44), (x1, 56)], 4.4, .65, taper=(.1, .4))
    for x, y in ((32, 42), (48.4, 36), (65.6, 35.6), (81.4, 39)):
        out += h.l(x, y, 4.4, 7, 0, .42)                                              # each finger's roundness
    for x in (37, 54.6, 72.2, 87):
        out += h.b(x, 46, 2.4, 9, 0, .26)
    # the fingertips tucked into the palm under the curled fingers (their shade) and the heel of the hand
    out += h.b(70, 64, 16, 5, 0, .26)
    # the thumb folded across: its shadow, then the thumb in the hand's own gradient, its light and nail
    out += across(h, [(34, 82), (42, 70), (55, 64), (69, 62.6)], 14.6, w0=15)
    out += h.b(60, 100, 18, 14, 0, .14)
    out += h.l(40, 96, 7, 14, 10, .3)
    return finish(h, out)


# ----------------------------------------------------------------------------------------------- 👊

KNUCKLES = [
    (25.6, 96), (22, 80), (21, 60), (21.6, 44),                           # the thumb side
    (24, 32), (30.6, 25), (39, 24.4), (43, 27),                                      # the index's knuckle
    (47.4, 21.8), (55, 20), (62.6, 22), (66, 25.6),                                  # the middle finger's
    (70.4, 22), (78, 21.4), (84.6, 24.6), (87, 28.6),                                # the ring finger's
    (91.4, 27.4), (98, 29.8), (102.4, 36), (104, 48),                                # the little finger's
    (104.4, 64), (103, 80), (99, 94), (92, 104), (78, 110.6), (60, 112.4), (42, 110.6), (32, 105)]


def oncoming_fist(art, tone, mode='full'):
    """👊 oncoming fist: a fist punching straight at the viewer: the four big knuckles in a row on top (rounded
    bumps lit from above), under them the curled fingers' middle segments facing us (four rounded blocks parted by
    soft grooves, the little finger smallest), the thumb folded across the bottom; impact marks around."""
    m = skin_ramp(tone)
    h = PH(art, KNUCKLES, Place(2, 2, 1), m, mode, light=(.42, .34), r=.84)
    out = keep(mode, [contact_shadow(art, 64, 118, 34, 2.6, .18)])
    out += h.body()
    # each finger: its big knuckle on top (lit), a soft fold where it bends, its middle segment facing us (a rounded
    # block, lit in the middle), the grooves between the fingers bowing a little, deepest between the blocks
    fingers = ((33, 32, 6.4, 22.6, 43), (54.6, 28, 6.6, 43.8, 65.4), (76.4, 29, 6.2, 65.6, 87), (95, 36, 5.2, 87.4, 103))
    for x, y, rx, x0, x1 in fingers:
        out += h.l(x, y, rx, 4.4, 0, .5)
        out += h.g([(x0 + 3, y + 13), (x, y + 15.4), (x1 - 3, y + 13)], 4, .4, taper=(.3, .3))
        out += h.l(x - 1, y + 27, rx * .8, 8, 0, .36)
    for x0 in (43.4, 65.4, 87.2):
        out += h.g([(x0, 28), (x0 + .8, 48), (x0, 70)], 4.6, .65, taper=(.12, .2))
    # the thumb folded across the bottom
    out += across(h, [(32, 96), (43, 85), (59, 80), (77, 79)], 16, w0=16.4)
    out = finish(h, out)
    for a in (-150, -112, -68, -30):                  # bold impact dashes, readable at 20 px
        x, y = polar(64, 66, 58.5, a)
        out += keep(mode, [group([rect(x - 3.2, y - 6, 6.4, 12, 3.2, '#f59a12')], f'rotate({a + 90} {x:.1f} {y:.1f})')])
    return out


# ----------------------------------------------------------------------------------------------- 🤜 🤛

SIDE_FIST = [
    (17, 93), (15, 76), (16.4, 58), (23, 53), (34, 50.4), (44, 45), (54, 39.6), (66, 37.6), (78, 38.6),  # wrist, back
    (90, 39.6), (101, 41.6), (107.4, 47), (108.6, 55), (106, 60.6), (101.6, 63),                       # the index
    (106.6, 66.6), (108, 73.4), (105, 79), (100, 80.6),                                                # the middle
    (103.4, 84), (103.6, 90), (99.6, 94.4), (94, 95.6),                                                # the ring
    (95.6, 98.8), (93.6, 103.4), (86, 106.4), (72, 107.4), (58, 105), (46, 99.4), (34, 96.6), (23, 96.4)]  # little, palm


def side_fist(art, tone, mode='full', left=False):
    """🤜 right-facing fist: a fist punching to the right, seen from the thumb side, the cuff on the left: the curled
    fingers are rounded steps down the front of the fist (index biggest and highest, little finger smallest, tucked
    in), the thumb folded down across the index and middle finger (its nail toward us); the sleeve on the wrist.
    🤛 is the mirror (the left hand, punching left)."""
    m = skin_ramp(tone)
    P = MIRROR if left else ID
    h = PH(art, SIDE_FIST, P, m, mode, light=(.42, .36), r=.82)
    out = keep(mode, [contact_shadow(art, *P.p(66, 109), 38, 2.4, .16)])
    out += h.body()
    for pts, w in (([(101.6, 63.2), (92, 63.6), (82, 63)], 5), ([(100, 80.8), (91, 81.2), (80, 80.4)], 4.8),
                   ([(94, 95.8), (86, 96.2), (76, 95.4)], 4.4)):
        out += h.g(pts, w, .75, taper=(0, .6))
    for x, y, rx, ry in ((92, 46.6, 12, 3.2), (96, 68.4, 9, 2.8), (92, 85.6, 8, 2.6), (86, 100, 7, 2.4)):
        out += h.l(x, y, rx, ry, -2, .42)
    for x, y in ((106, 52), (106.4, 71), (101.6, 88)):
        out += h.l(x, y, 2.6, 2.2, 30, .5)
    out += h.b(58, 96, 22, 8, 0, .16)
    out += h.l(50, 52, 12, 5, -10, .32)                                             # the back of the hand lit
    out += h.b(30, 86, 12, 5, 0, .18)
    # the thumb folded down across the front: its shadow, the thumb, its light and nail
    out += across(h, [(54, 47), (66, 54), (78, 60.6), (89, 65.6)], 13.6, w0=15)
    out = finish(h, out)
    # the sleeve on the wrist (the arm the punch comes from), over the cut of the wrist; it took the place of the motion
    # lines, which stood there and read as a broken cuff (2026-12-09, the owner): the punch moves in the animation
    if left:
        return out + keep(mode, HN.sleeve_side_r(art, 107, 50, 126, 98))
    return out + keep(mode, sleeve_side(art, 2, 50, 21, 98))


# ----------------------------------------------------------------------------------------------- 🤏

PINCH = [
    (98, 31.4), (86, 26.6), (72, 25.4), (58, 26.2), (45, 28.4), (35, 31.6), (27.6, 36.4), (23.2, 42),
    (23.4, 47.4), (27.6, 49.2),                                                      # the index, curving down
    (34, 46.4), (44, 45), (54, 46.6), (62.4, 51),                                    # its underside; the web
    (52, 54.8), (40, 55), (32, 53.6), (27.2, 53.4), (24.2, 57.2), (26.4, 61.6),      # the thumb, its tip up
    (34, 63.6), (46, 64.4), (56, 66.6), (61.6, 72),
    (56.6, 77), (55.4, 83), (59.2, 87.4),                                            # the middle finger, curled
    (55.4, 90.6), (55.8, 96.4), (60.2, 99.8),                                        # the ring finger
    (57.6, 103), (59, 108), (64.6, 110.4),                                           # the little finger
    (74, 116.4), (88, 118.6), (101, 114.4), (108.6, 105), (112, 92), (112, 76), (109.4, 60), (104.4, 44)]


def pinching(art, tone, mode='full'):
    """🤏 pinching hand ("a tiny bit"): the hand seen from the thumb side facing left, the index on top and the
    thumb under it both pointing left, their tips held a small, clear gap apart (the background shows between them
    back to the web); the other three fingers curled below as rounded steps, the back of the hand on the right."""
    m = skin_ramp(tone)
    h = PH(art, PINCH, Place(2, 0, 1), m, mode, light=(.4, .36), r=.84)
    out = h.body()
    # the curled fingers
    for pts, w in (([(61.6, 74.4), (70, 75), (80, 74)], 4.4), ([(59.2, 88.6), (68, 89), (78, 88)], 4.2),
                   ([(60.2, 101), (68, 101.4), (78, 100.6)], 4)):
        out += h.g(pts, w, .7, taper=(0, .6))
    for x, y in ((62, 81), (61.4, 94.6), (63, 106)):
        out += h.l(x, y, 4.4, 2.6, 0, .4)
    # the index: lit along its top, shaded underneath, its nail along the top near the tip
    out += h.l(58, 30, 22, 2.6, -3, .42)
    out += h.g([(34, 43.4), (46, 42.4), (58, 46)], 3.6, .4, taper=(.3, .3))
    out += h.n(31, 36.6, 4, 2.6, -28, .9, .3)
    # the thumb: lit along its top, the shade under it on the curled fingers, its nail
    out += h.l(44, 58.6, 13, 2.4, 0, .4)
    out += h.g([(36, 68.6), (48, 70), (58, 72)], 4.6, .55, taper=(.3, .2))
    out += h.n(29.6, 56.6, 3.8, 2.6, -10, .9, .3)
    # the back of the hand: lit, rounding away on the right
    out += h.b(104, 82, 7, 24, 0, .2)
    out = finish(h, out)
    # the wrist goes on into its sleeve at the right (2026-12-09: the back of the hand ended in a round lump)
    return out + keep(mode, HN.sleeve_side_r(art, 108, 57, 126, 105))


# ----------------------------------------------------------------------------------------------- 🫰

def heart_mark(art, cx, cy, s, mode):
    if mode == 'shade':
        return []
    return [path(poly_d(heart_pts(cx + 1.2, cy + 1.6, s)), '#b8203a', .35)] + heart3d(art, cx, cy, s)


def finger_heart(art, tone, mode='full'):
    """🫰 hand with index finger and thumb crossed (the "finger heart"): the index rises leaning left, the thumb lies
    across IN FRONT of it near its tip, their crossing making a small heart shape; the other fingers curled below;
    a small heart beside it."""
    m = skin_ramp(tone)
    mass = [(66, 62), (80, 54), (95, 52.6), (106, 58), (111, 70), (112.4, 86), (110.4, 102), (106.6, 114), (104.4, 125.4), (80, 125.4),
            (73, 118),   # the wrist down to the bottom, cut like the other hands (not a round lump)
            (67.6, 114), (63, 112), (61.4, 106), (65, 101.6), (61, 98.6), (59.6, 92.6), (63.4, 88.4),
            (59.6, 85), (58.6, 79), (62, 74.6), (61.6, 68)]
    ix = [(76, 70), (64, 48), (54, 26)]
    index = capsule_side(ix, 12.6, 16)
    tx = [(100, 70), (82, 63.4), (62, 57.4), (44, 55.4)]
    thumb = capsule_side(tx, 13.2, 18)
    loc = thin(union(smooth_pts(mass, 4), index, thumb), .3)
    h = PH(art, loc, Place(0, 0, 1), m, mode, light=(.42, .36), r=.84)
    out = h.body()
    for pts, w in (([(61.6, 74.6), (70, 75), (80, 74)], 4.2), ([(63.4, 88.6), (72, 89), (82, 88)], 4.2),
                   ([(65, 101.8), (73, 102.2), (82, 101.4)], 4)):
        out += h.g(pts, w, .7, taper=(0, .6))
    for x, y in ((61, 81), (62.4, 95), (64, 107)):
        out += h.l(x, y, 4.2, 2.6, 0, .4)
    # the index, behind the thumb: its light, its nail (seen from the back) at the tip
    out += h.l(61, 46, 2.6, 12, 26, .4)
    out += h.b(66, 50, 2.6, 12, 26, .3)
    out += h.n(55, 30.4, 3.8, 4.6, -27, .9, .3)
    # the thumb lying across in front: its shadow on the index and the hand, the thumb, its light and nail
    out += h.g(_off(tx[1:], 6.6), 7, .8, taper=(.3, .02))
    out += h.g(_off(tx[1:], -6.4), 4, .55, taper=(.3, .05))
    out += h.b(39, 57, 3.6, 6, 0, .5)
    out += h.front(capsule_side(tx, 13.2, 16))
    out += h.gl(_off(tx[1:-1], -2.2), 4.4, .5)
    out += h.n(47.6, 54.4, 4, 3.2, 0, .95, .3)
    out += h.l(92, 92, 10, 18, 0, .24)
    out = finish(h, out)
    return heart_mark(art, 31, 29, 17, mode) + out


# ----------------------------------------------------------------------------------------------- 🫵

def rsquare(cx, cy, a, b, n=4.0, k=24):
    """A rounded square (a superellipse of exponent n) with half-sizes a, b."""
    pts = []
    for i in range(k):
        t = 2 * math.pi * i / k
        c, s_ = math.cos(t), math.sin(t)
        pts.append((cx + a * math.copysign(abs(c) ** (2 / n), c), cy + b * math.copysign(abs(s_) ** (2 / n), s_)))
    return pts


VIEWER = [
    (23, 84), (21.4, 72), (23.6, 60), (29, 48), (40, 38), (54, 31.4), (70, 28.6), (86, 30.4), (99, 37.6),
    (106.6, 50), (109.4, 63),                                                        # the back of the hand: a dome
    (115, 74), (118, 86), (116, 95.4), (111.4, 100.8), (106, 104),                   # the thumb tucked on the right
    (103, 109.6), (97, 114.6), (90, 117.4), (82, 117.4), (74.6, 114.4), (68, 108.4), (64.2, 100.6), (63.6, 92),
    (60.6, 88.8), (58.8, 86.4), (56.8, 88.8), (50, 89.6), (43.2, 88.8), (41.2, 86.4), (39.2, 88.8), (32.4, 89.2),
    (26.4, 87.6)]                                                                    # the tip; the curled fingers
FINGER_COL = [(64.4, 64), (67.4, 56), (75, 51.6), (86, 50.4), (97, 51.6), (104.6, 56), (107.4, 64), (107.8, 80),
              (106.4, 96),
              (103, 109.6), (97, 114.6), (90, 117.4), (82, 117.4), (74.6, 114.4), (68, 108.4), (64.2, 100.6),
              (63.4, 84)]                                                            # the index column, foreshortened


def at_viewer(art, tone, mode='full'):
    """🫵 index pointing at the viewer, FRONTAL (the owner's design): a right hand, palm down, seen from the front
    and a little from above, no sleeve. A compact fist, wider than tall: the back of the hand a broad, low dome; the
    knuckle row, and under it the middle, ring and little fingers curled, seen end-on as three short rounded blocks
    (left of the index) turning under into shadow; the thumb tucked low on the right; and the index coming AT us,
    foreshortened to a short column ending in a big round tip at the lower right: on the tip the NAIL (seen from a
    little above: a curved cap with a pale free edge, its cuticle fading into the skin) and under it the fleshy pad.
    One clean silhouette in one opaque skin ramp (no white washes); light from the top left."""
    m = skin_ramp(tone)
    h = PH(art, VIEWER, ID, m, mode, light=(.38, .3), r=.88)
    out = h.body()
    if mode != 'full':
        return out
    out += h.b(64, 76, 40, 13, 0, .22)                                      # the fist under the dome, a step darker
    # the knuckle row and the curled fingers end-on
    for x, w in ((32.4, 17.4), (50, 18.2)):
        out += h.l(x - 1, 70, w * .3, 2.8, 0, .36)
        out += h.b(x, 86, w * .42, 3.2, 0, .4)
    for x in (41.2, 58.8):
        out += h.g([(x, 68), (x, 78), (x, 88)], 3.6, .7, taper=(.1, .2))
    # the thumb tucked low on the right: its soft shade inside, the shadow of the tip on it
    out += h.g([(108, 66), (113, 80), (111, 94)], 4.4, .36, taper=(.3, .3))
    out += h.l(112, 76, 2.6, 6, -20, .3)
    # the soft shadow round the index column on the fingers and the thumb behind it
    out += h.g([(62, 106), (60.6, 94), (61.6, 78), (64, 66)], 9, .8, taper=(.12, .5))
    out += h.g([(108.4, 66), (110.4, 80), (108.6, 98), (104, 108)], 7, .6, taper=(.4, .2))
    # the index column painted again in the hand's own gradient (no seam), then its roundness
    out += h.front(FINGER_COL)
    out += h.g([(68, 54), (86, 49), (104, 54)], 4.4, .3, taper=(.3, .3))     # the soft fold into the back of the hand
    out += h.g([(67.6, 60), (66.6, 74), (66.6, 88)], 3.4, .3, taper=(.15, .3))  # its soft side edges
    out += h.g([(104, 60), (105, 74), (104.4, 88)], 4, .42, taper=(.15, .3))
    out += h.l(80, 64, 8, 5, 0, .22)                                          # the top of the column
    # the round tip: lit from the top left, turning into shade at the lower right
    out += h.g([(72, 110.6), (84, 114.4), (96, 111.6), (103, 103)], 6, .3, taper=(.3, .2))
    out += h.l(81, 104, 13, 7, -6, .2)                                        # the pad, the nearest form
    # the nail: a curved cap on the upper half of the tip, the cuticle fading into the skin, a pale free edge
    nc0 = mix(mix(m['light'], m['hi'], .4), '#f4b0aa', .3)
    nc1 = mix(m['base'], '#d98a84', .3)
    cap = [(71.4, 80.4), (78, 76.6), (86, 75.4), (94, 76.6), (100.6, 80.4), (100.4, 86), (98.2, 90.4), (92.4, 93.6),
           (86, 94.4), (79.6, 93.6), (73.8, 90.4), (71.6, 86)]
    out += h.g([(72, 91.4), (86, 96.6), (100, 91.4)], 3.6, .5, taper=(.2, .2))   # the shadow under the free edge
    nf = art.lin([(0, nc1, .2), (.3, nc0, .92), (.82, nc0, .95), (1, mix(nc0, '#ffffff', .45), 1)], 0, 0, 0, 1)
    out += [path(smooth_d(cap, k=.9), nf)]
    out += h.g([(72.6, 80.6), (86, 76.4), (99.4, 80.6)], 2.6, .32, taper=(.2, .2))  # the cuticle fold
    out += h.l(80, 81.4, 4, 1.8, -8, .5)                                      # one soft shine on the nail
    return finish(h, out, hl=.03, rim=.22)


# ----------------------------------------------------------------------------------------------- 🫹 🫺 (thumb signs)

def thumb_sign(art, tone, mode='full', right=False):
    """1FAF9 leftwards thumb sign / 1FAFA rightwards thumb sign: the approved 👍 (variant a2, the owner's thumb) turned
    so that the thumb points left (1FAFA: its mirror, pointing right): the cuff at the bottom, the curled fingers on
    top. The solid is drawn turned, with its gradient and glass placed so the light still comes from the top left of
    the page, and the cuff is drawn upright."""
    m = skin_ramp(tone)
    th = HN.V2_THUMB
    contour = ([(31, 120), (30.5, 100), (31.2, 80), (31, 66)] + th.edge_back(.06, 6) + th.cap(5) + th.edge_front(.22, 6)
               + [(68, 48.4), (76, 47.6), (88, 48.6), (98, 52), (103.6, 59), (103.6, 67), (100, 72.6), (95.6, 75.2),
                  (101.6, 78.6), (104.2, 85.6), (101.4, 91.8), (96.2, 94.6),
                  (100.6, 98), (101.4, 104.4), (98, 109.4), (93, 111.4),
                  (96, 114.6), (95, 119.6), (89, 123.4), (76, 125.2), (60, 125.4), (46, 124.4), (36, 122.6)])
    light, glight = ((.56, .54), (1, 1)) if right else ((.56, .46), (1, -1))
    h = PH(art, contour, ID, m, mode, light=light, r=.8)
    out = h.body()
    for pts, w in (([(96.5, 75), (88, 74.6), (76, 73.4), (63, 71)], 5.6),
                   ([(97, 94.4), (88, 93.8), (76, 92.2), (64, 89.4)], 5.2),
                   ([(94, 111.2), (86, 110.8), (75, 109.2), (65, 106.6)], 4.6)):
        out += h.groove(pts, w, .8, taper=(0, .6))
    for x, y, rx, ry in ((92, 70.5, 11, 3.4), (93, 90.4, 9.5, 3), (91, 107.4, 8, 2.6), (86, 120.6, 9, 2.6)):
        out += h.blob(x, y, rx, ry, 4, HN.SHADOW, .2)
    out += h.blob(55, 98, 9, 26, 0, HN.SHADOW, .12)
    out += h.groove([(38, 57), (48, 56.4), (58, 54), (67, 50.6)], 4.4, .55, taper=(.5, .3))
    out += HN.thumb_soft(h, th)
    for x, y, rx, ry in ((84, 55.4, 14, 4.2), (88, 81.4, 12, 3.4), (87, 99.6, 10, 3), (85, 115.6, 7, 2.4)):
        out += h.light_(x, y, rx, ry, -2, .45)
    for x, y in ((99.5, 58.5), (101, 82), (98, 100)):
        out += h.light_(x, y, 3, 2.3, 35, .55)
    out += h.glass(hl=.12, dots=0, rim=.4, edge=0, hl_size=.7, hl_shift=(4, -8) if not right else (4, 8),
                   light=glight)
    t = 'translate(64 62) scale(.9) rotate(-90) translate(-64 -64)'
    if right:
        t = 'translate(64 62) scale(-.9 .9) rotate(-90) translate(-64 -64)'
    # the wrist (the left side of 👍's fist) now faces down: the matte sleeve wraps it and runs down out of the tile
    cf = cuff(art, 38 if right else 90, 91.4, 0, 1, 26, 36)
    return [group(out, t)] + keep(mode, cf)


# ----------------------------------------------------------------------------------------------- 🤌

PINCHED = [
    (30.6, 124.6), (26.6, 114), (24.8, 102.6), (27, 88), (33, 74), (41, 60.4), (49.6, 47), (58, 34.6), (65, 24),
    (71, 17), (75.6, 12.6),                                                  # the wrist; the thumb's outer edge
    (80, 11.2), (83.4, 12.6), (86.6, 10.6), (91.4, 11.8), (94.4, 15.6), (97.8, 19.6),   # the tips drawn together
    (101.2, 34), (103.8, 51.3), (102.9, 70.2), (96.8, 87.6), (86, 99.6), (72, 109), (62, 114),  # fingers, back
    (57, 118.6), (55, 125), (43, 126.8)]                                     # the wrist
PINCH_HOLE = [(73.8, 27.7), (68.6, 38), (65, 51.3), (67.7, 60.8), (76.5, 63.9), (82.7, 54.5), (80.9, 38.8)]
PINCH_THUMB = [(29, 92), (36, 75), (45.3, 60), (56.4, 39.4), (63.5, 23.2), (68.4, 18.6), (73.4, 20.4), (74.6, 26),
               (69.3, 43.6), (60.3, 66.3), (53.6, 81.3), (44, 92)]


def _arc(cx, cy, r, a0, a1, n=6):
    return [polar(cx, cy, r, a0 + (a1 - a0) * k / (n - 1)) for k in range(n)]


def pinched(art, tone, mode='full'):
    """🤌 pinched fingers (the Italian "ma che vuoi?"), as in the flat set: the hand rising from the wrist at the
    bottom left, the palm toward us, leaning right: the four fingers curl up and the thumb rises from the palm, all
    the tips converge into ONE pinched tip pointing up; the thumb lies in FRONT along the left edge (its nail near
    the tip), the index curls behind it with the cupped palm leaving a narrow opening between them (the background
    shows), the middle, ring and little finger behind on the right; the back of the hand rounds into the wrist.
    Curved motion marks on both sides (the hand shakes up and down)."""
    m = skin_ramp(tone)
    h = PH(art, PINCHED, ID, m, mode, light=(.38, .34), r=.86, hole=PINCH_HOLE)
    out = h.body()
    # the fingers on the right: grooves from the tips down, the index curling into the palm round the opening
    out += h.g([(86.6, 14), (92, 32), (94, 52), (92, 72)], 3.6, .62, taper=(.12, .5))
    out += h.g([(94.4, 17), (99, 34), (100.4, 52)], 3.4, .55, taper=(.12, .5))
    out += h.g([(83.6, 36), (86.4, 52), (84.4, 68), (78, 80)], 4.4, .5, taper=(.3, .4))
    out += h.gl([(89.6, 24), (89, 44), (88, 64)], 3.4, .3)
    out += h.gl([(97.4, 30), (98, 48)], 3, .3)
    out += h.b(98, 74, 6, 16, 10, .22)                                              # the back turning away
    out += h.g([(66, 64.6), (72, 68.4), (79, 67)], 4, .5, taper=(.2, .2))           # the palm under the opening
    # the thumb in front: its shadow on the palm and on the index, then the thumb in the hand's own gradient
    out += h.g([(48, 93), (57, 84), (63.4, 70), (70.8, 50), (76.4, 30)], 6.4, .7, taper=(.2, .12))
    out += h.b(76, 22, 3.6, 4.4, 30, .45)
    out += h.front(PINCH_THUMB)
    out += h.gl([(36, 82), (46, 62), (56, 43), (64, 28)], 4.4, .4)
    out += h.g([(52, 80), (60, 62), (67, 44)], 3.6, .3, taper=(.3, .2))               # its own shade side
    out += h.n(68.6, 24.4, 3.4, 4.8, 33, .92, .3)
    out += h.g([(40, 100), (54, 95), (66, 86)], 4, .3, taper=(.4, .4))              # the crease at its base
    for x, y, rot in ((82.4, 15.6, 10), (90, 15.4, 30)):
        out += h.n(x, y, 2.4, 2.2, rot, .8, 0)                                      # the fingertips' nails
    out += h.l(78, 92, 12, 8, -30, .2)                                             # the palm
    out = finish(h, out)
    marks = []
    for r in (48, 55):
        marks += crease(None, _arc(66, 46, r, 162, 198), 4.6, MOTION, 1, soft=False)
        marks += crease(None, _arc(66, 46, r, -18, 18), 4.6, MOTION, 1, soft=False)
    return out + keep(mode, marks)


# ----------------------------------------------------------------------------------------------- 💅 ✍️

POLISH = ramp('#e8264a')


def nail_polish(art, tone, mode='full'):
    """💅 nail polish: the back of a raised hand, fingers a little spread and leaning left, every nail painted a
    glossy RED (bigger than a plain nail, so that it reads at 20 px), and a bottle of the same polish standing at the
    bottom right: a red glass body with a black cap."""
    import math
    from sets3d._hands_draw2 import open_hand
    from sets3d._hands_pose import fpt
    f = {'i': ('up', -10, 1.0), 'm': ('up', -3, 1.0), 'r': ('up', 5, 1.0), 'l': ('up', 13, 1.0)}
    th = dict(base=(-20, 28), joint=(-33, 11), tip=(-41, -4), wb=22, wj=13.6, wt=14.2, back=-1, bump=.5, dent=.3)
    P = Place(52, 64, .8, -12)
    fill = art.ball(POLISH, .35, .25, .8) if mode == 'full' else POLISH['base']

    def painted(h, shape):
        out = []
        for k in 'imrl':
            part = shape.parts[k]
            kind, base, ang, L, w = part
            nx, ny = P.p(*fpt(part, .9 - 3.4 / L, -w * .04))
            rx, ry, a = w * .36 * P.k, w * .46 * P.k, P.a(ang)
            out += [ellipse(nx, ny, rx, ry, fill, 1, a)]
        t = P.thumb(**th)
        px, py = t.point(.88, t.back, t.wj * .36)
        ux, uy = t.tangent(.9)
        a = math.degrees(math.atan2(uy, ux)) + 90
        out += [ellipse(px, py, t.wj * .3, t.wj * .4, fill, 1, a), ellipse(px - 1, py - 1.4, 1.4, 2, '#ffffff', .6, a)]
        return out
    h, out = open_hand(art, tone, mode, f, th, view='back', place=P, extra=painted, nails=False)
    out = finish(h, out, dots=0)
    # the bottle: the red glass body, then the black cap
    body = [(90, 88), (114, 88), (118.6, 93), (119, 112), (115, 119.4), (89, 119.4), (85, 112), (85.4, 93)]
    b = PH(art, body, ID, POLISH, mode, light=(.36, .3), r=.84)
    bo = b.body() + b.l(92, 104, 2.6, 10, 0, .7) + b.b(112, 106, 3, 10, 0, .3)
    bo += finish(b, [], hl=.25, dots=0, rim=.3)
    cap = [(94, 70), (110, 70), (112, 74), (112, 90), (92, 90), (92, 74)]
    c = PH(art, cap, ID, ramp('#2b303b'), mode, light=(.36, .3), r=.84)
    bo += c.body() + c.l(96.6, 80, 1.6, 7, 0, .5) + finish(c, [], hl=.1, dots=0, rim=0)
    return out + bo


PEN = ramp('#3f74e0')


def writing_hand_v1(art, tone, mode='full'):   # rejected 2026-12-10: two straight fingers read as a claw
    """✍️ writing hand: the hand seen from the thumb side, writing toward the bottom left: the index lies on top of a
    long, BOLD pen and reaches further along it, the shorter thumb presses it from under, a deep web between them so
    they read as two fingers, not one claw (2026-12-10); the pen passes behind the fingers and comes out over the
    back of the hand at the top right; its dark nib touches a line at the bottom left; the curled fingers below."""
    hand = [
        (96, 30), (84, 26.6), (70, 25.8), (56, 27), (42, 29.4), (29, 32), (20, 35), (15.6, 39.4), (17.6, 43.8),
        (24, 44.4), (36, 43.6), (48, 44.6), (57, 48.4),                              # the index, on top of the pen
        (61.4, 52.6),                                                                # the web, deep: two fingers
        (53, 54.4), (45, 55.6), (39.4, 57.6), (37.4, 61.6), (40, 65.2),              # the thumb, shorter, under it
        (48, 66.2), (56, 68.4), (61.6, 72),
        (56.6, 76), (55.4, 82), (59.2, 86.4), (55.4, 89.6), (55.8, 95.4), (60.2, 98.8),
        (57.6, 102), (59, 107.4), (64.6, 110),
        (72, 116), (86, 119), (100, 116.6), (109, 107), (112.4, 90), (112, 70), (109.6, 50), (104, 36)]
    P0 = Place(0, 0, .8, -26)
    nx, ny = P0.p(-12, 62.6)
    P = Place(12 - nx, 106 - ny, .8, -26)
    m = skin_ramp(tone)
    out = [rect(4, 108, 62, 6.4, 3.2, '#6b5642', .85)]
    # the pen, behind the hand: the body, then the nib
    axis = [(-2, 58), (40, 46.6), (82, 35.2), (124, 23.6)]
    pen = PH(art, capsule_side(axis, 13.4, 13.4), P, PEN, mode, light=(.4, .3), r=.86)
    out += pen.body() + pen.gl(_off(axis[1:3], -3.4), 3, .75) + finish(pen, [], hl=.1, dots=0, rim=.3)
    nib = [(-.6, 51.2), (2.4, 64.2), (-14, 63.6)]
    nb = PH(art, nib, P, ramp('#2b303b'), mode, light=(.4, .3), r=.8)
    out += nb.body() + finish(nb, [], hl=0, dots=0, rim=0)
    h = PH(art, hand, P, m, mode, light=(.42, .3), r=.84)
    ho = h.body()
    for pts, w in (([(61.6, 72.4), (70, 73), (80, 72)], 4.4), ([(59.2, 86.6), (68, 87), (78, 86)], 4.2),
                   ([(60.2, 99), (68, 99.4), (78, 98.6)], 4)):
        ho += h.g(pts, w, .7, taper=(0, .6))
    ho += h.l(56, 34, 22, 2.6, -3, .45)
    ho += h.n(22.4, 37.4, 4, 2.6, -8, .9, .3)
    ho += h.l(50, 59, 9, 2.2, 0, .4)
    ho += h.g([(36, 65), (48, 66.4), (58, 69)], 4.6, .55, taper=(.3, .2))
    ho += h.n(42, 59.6, 3.4, 2.4, -6, .9, .3)
    ho += h.b(104, 84, 6, 22, 0, .2)
    ho += h.g([(40, 56.6), (48, 56.4), (56, 55.6)], 3.4, .55, taper=(.2, .3))      # the pen's shadow on the thumb
    ho += h.g([(22, 42.4), (36, 41.8), (50, 43.2)], 3, .4, taper=(.2, .3))         # and under the index
    ho += h.g([(55, 50.6), (58.6, 51.6), (60.6, 53.4)], 3.2, .5, taper=(.2, .2))   # the deep web between them
    out += finish(h, ho)
    # the wrist goes on into its sleeve at the top right, in the hand's own frame (2026-12-09: the back of the hand
    # ended in a round lump)
    out += keep(mode, [group(HN.sleeve_side_r(art, 106, 50, 126, 104),
                             f'translate({P.x:.2f} {P.y:.2f}) rotate({P.rot:g}) scale({P.s:g})')])
    return out

def writing_hand(art, tone, mode='full'):
    """✍️ writing hand, as the other makers draw it (Apple's is the model): the hand seen from its back, the wrist at
    the right; the index BENT in an arch on the left, a solid of its own, its last joint pressing the pen from above;
    the pen lies over the back of the hand across the web (hiding the index's root) and runs down to the nib at the
    bottom left, on a line; the other fingers curled in a row along the bottom (2026-12-10: two straight fingers
    read as a claw, then a lump)."""
    m = skin_ramp(tone)
    I = Place(0, 0, 1)
    out = [rect(2, 117, 50, 5.6, 2.8, '#6b5642', .85)]
    # the hand: the back, the curled middle, ring and little finger in a row along the bottom
    back = smooth_pts([(122, 44), (110, 38), (92, 34.6), (74, 35.6), (60, 39), (46, 42), (32, 48), (24, 58),
                       (23, 72), (28, 84), (38, 89.6), (48, 91), (70, 91), (96, 92), (114, 94), (122, 92)], 3)
    curl = [capsule_side([(56, 84), (44, 92), (34, 95)], 11.4, 13),
            capsule_side([(70, 86), (60, 96), (50, 100.6)], 11, 13),
            capsule_side([(86, 88), (76, 98), (66, 103)], 10.4, 12.6)]
    h = PH(art, thin(union(back, *curl), .5), I, m, mode, light=(.42, .3), r=.84)
    ho = h.body()
    ho += h.g([(38, 89.6), (48, 88), (58, 84)], 2.8, .55, taper=(.2, .5))     # between the curled fingers
    ho += h.g([(50, 95.4), (62, 92.6), (72, 87)], 2.8, .55, taper=(.2, .5))
    ho += h.g([(64, 98.6), (76, 95), (86, 89)], 2.6, .5, taper=(.2, .5))
    ho += h.l(90, 48, 18, 6, -6, .4)
    ho += h.b(104, 84, 14, 8, 0, .18)
    out += finish(h, ho)
    # the index in its three bones, each one straight, bent only at the joints (2026-12-10: one rubbery arch before):
    # the first from the knuckle (its root hidden under the pen) to the left, the second down, the last turned in so
    # its pad presses the pen; lengths about 1 : .65 : .5
    def bone(a, b, w0, w1):
        mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        return union(capsule_side([a, mid, b], w1, w0), capsule_side([b, mid, a], w0, w1))
    K, J1, J2, T = (57.6, 45), (31, 44.4), (17.4, 61.6), (26, 79.4)
    f = PH(art, smooth_pts(thin(union(bone(K, J1, 15, 14.4), bone(J1, J2, 14.4, 13.8)), .4), 2), I, m, mode, light=(.42, .3), r=.84)
    fo = f.body() + f.g([(28.6, 42.4), (31.6, 45.6), (34.4, 49.6)], 2.4, .45, taper=(.3, .3))   # the middle joint
    fo += f.l(46, 40, 12, 2.2, -1, .5) + f.l(13.6, 54, 1.8, 6, 35, .35)
    out += finish(f, fo, dots=0)
    out += keep(mode, h.g([(56, 52.6), (36, 52), (26, 62), (24, 70)], 3, .4, taper=(.3, .2)))
    # the pen, over the back of the hand (it hides the index's root) and down to the nib
    axis = [(16, 106), (40, 72.6), (64, 39), (86, 8)]
    pen = PH(art, capsule_side(axis[::-1], 10.6, 10.6), I, PEN, mode, light=(.4, .3), r=.86)
    out += pen.body() + pen.gl(_off(axis[1:3], -3), 2.4, .7) + finish(pen, [], hl=.1, dots=0, rim=.3)
    nib = [(11.2, 102.6), (20.8, 109.4), (8.4, 117)]
    nb = PH(art, nib, I, ramp('#2b303b'), mode, light=(.4, .3), r=.8)
    out += nb.body() + finish(nb, [], hl=0, dots=0, rim=0)
    out += keep(mode, h.g([(46, 70), (56, 54), (66, 42), (72, 36)], 3.6, .3, taper=(.3, .3)))   # its shadow
    # the last bone, in front of the pen, its pad pressing it; the crease of the joint at its root
    tp = PH(art, thin(bone(J2, T, 13.8, 12.8), .4), I, m, mode, light=(.42, .3), r=.84)
    to = tp.body() + tp.l(16.6, 70, 1.6, 5, -28, .35)
    out += finish(tp, to, dots=0)
    out += keep(mode, tp.g([(11, 63.6), (17.4, 61.6), (23.6, 58.6)], 2.4, .5, taper=(.3, .3)))
    # the wrist into its sleeve at the right
    out += keep(mode, HN.sleeve_side_r(art, 112, 40, 128, 98))
    return out


# ----------------------------------------------------------------------------------------------- 🤏 (side view)

PINCH_SIDE = [
    (34, 126), (30.6, 108), (29.4, 88), (31.4, 68), (37.4, 52), (47.4, 40.4), (59, 34),     # wrist, the back
    (72, 31), (86, 30.4), (100, 31.4), (109.4, 33.6), (115.6, 37.2), (117.4, 42), (114.6, 46),  # the index, top
    (104, 46.2), (92, 46.8), (83, 48.6),                                                    # its underside
    (79.4, 52.4),                                                                           # the web
    (84, 54.4), (95, 53), (105.4, 52.2), (111.6, 53.2), (115, 56.4), (113.4, 60.4),         # the thumb, top; tip
    (104, 62.6), (94, 64.4), (87, 66.4),                                                    # its pad
    (88.6, 71.4), (87.6, 78), (82.4, 81.6),                                                 # the middle finger, curled
    (84, 86), (82.4, 92.4), (76.4, 95.6),                                                   # the ring finger
    (75, 104), (74.6, 116), (75, 126)]                                                      # the heel, wrist


def pinch_side(art, tone, mode='full'):
    """🤏 pinching hand ("a tiny bit"), seen from the side like the other makers draw it: the hand rises from the
    wrist at the bottom, the index and the thumb reach out to the right one above the other, nearly parallel, and stop
    with a small clear gap between their pads; the other fingers are curled behind the thumb, only their knuckles
    showing under it. The index nail on top of its tip, the thumb nail on the top of its tip, a soft shade in the web.
    (2026-12-10, after the owner rejected the palm views as "almost an OK".)"""
    m = skin_ramp(tone)
    h = PH(art, PINCH_SIDE, ID, m, mode, light=(.42, .3), r=.84)
    out = h.body()
    # the index: lit along the top, a shade along its underside, its knuckle, the nail on top of the tip
    out += h.l(92, 35.6, 17, 2.6, 1, .45)
    out += h.g([(82, 46.2), (96, 44), (110, 43.2)], 4, .42, taper=(.3, .3))
    out += h.l(70, 37, 4, 3, -20, .35)
    out += h.n(110.6, 36.4, 4.2, 2.4, 6, .9, .3)
    # the web between them, in shade, and the line where the index meets the hand
    out += h.g([(70, 56), (76, 53), (81, 51.4)], 4.4, .55, taper=(.3, .1))
    out += h.g([(58, 50), (66, 46), (74, 44.8)], 3, .3, taper=(.3, .3))
    # the thumb: lit along its top, the pad rounded under it, the nail on top of the tip
    out += h.l(98, 55.8, 13, 2.2, -2, .42)
    out += h.g([(84, 64.4), (96, 61.2), (108, 59.8)], 3.6, .4, taper=(.3, .3))
    out += h.n(110.4, 55.2, 3.8, 2.2, 4, .9, .3)
    out += h.g([(68, 72), (76, 68), (84, 66.4)], 3.4, .36, taper=(.3, .3))           # the thumb's base crease
    # the curled fingers just showing under the thumb: a groove between them, a light on each knuckle
    out += h.g([(84.6, 83.6), (78, 84), (71, 82.4)], 3.6, .55, taper=(0, .6))
    out += h.g([(86, 68.4), (80, 70), (73, 70)], 3, .4, taper=(0, .6))
    out += h.l(83, 74.6, 3.4, 2.6, 30, .45)
    out += h.l(79, 89, 3, 2.4, 30, .42)
    # the back of the hand lit, the heel turning away
    out += h.l(46, 70, 12, 16, 8, .26)
    out += h.b(58, 104, 12, 14, 0, .16)
    return finish(h, out)


DRAW = {
    '1f485': nail_polish,
    '270d': writing_hand,
    '1f90c': pinched,
    '1faf9': thumb_sign,
    '1fafa': lambda art, tone, mode='full': thumb_sign(art, tone, mode, True),
    # '1f90f': pinching,   # the side view lump, rejected on 2026-12-09
    '1f90f': pinch_side,
    '1faf0': finger_heart,
    '1faf5': at_viewer,
    '1f449': pointing,
    '1f448': lambda art, tone, mode='full': pointing(art, tone, mode, True),
    '270a': raised_fist,
    '1f44a': oncoming_fist,
    '1f91c': side_fist,
    '1f91b': lambda art, tone, mode='full': side_fist(art, tone, mode, True),
}
