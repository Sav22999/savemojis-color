"""SavEmojis Color 3D, version B — the second pass on the hands of the set `hands`: the side views and the fists
(👈 👉 ✊ 👊 🤛 🤜 🫵 🫹 🫺), each drawn on its own as ONE solid per hand (STYLE3D-B.md, "Hands"). The outlines are
written anchor by anchor in page coordinates (`Place()` = identity, `Place(128, 0, flip=True)` = the mirror)."""

import math

from kit3d_b import *  # noqa: F401,F403
from sets3d_b import _hands_new as HN
from sets3d_b._hands_pose import cuff_lite, Place, PH, capsule_side, _off, shade_col, el1, across, union, thin, finger_poly
from sets3d_b._hands3d import sleeve, sleeve_side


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
    (20, 99), (19.5, 78), (20.5, 58), (23.5, 45), (30, 37), (40, 32), (52, 30), (64, 30), (73.5, 31.4), (79.5, 34),
    (81, 38), (78.6, 41.2),                                                          # the thumb on top, its end
    (92, 41.4), (105, 41.4), (113.6, 42.2), (118.6, 45), (119.4, 49.2), (116.8, 53.2), (109, 54.8), (96, 55.2),
    (87, 55.6),                                                                      # the index, pointing
    (91, 58.6), (92.4, 64.4), (90, 70), (84.6, 72),                                  # the middle finger, curled
    (87.6, 75.6), (87.4, 81.6), (83.4, 86.4), (78, 88),                              # the ring finger
    (80, 91.4), (78.6, 96.4), (72, 100), (60, 101.4), (44, 101.8), (30, 101)]        # the little finger, the heel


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
    out += h.g([(44, 41), (58, 42.6), (70, 42.8), (79, 41.6)], 5, .55, taper=(.4, .1))
    out += h.l(56, 34.4, 16, 2.6, -2, .45)
    out += h.n(74.4, 35.2, 3.8, 3, -4, .9, .3)
    # the back of the hand: lit, a soft valley toward the wrist
    out += h.l(46, 60, 14, 12, 0, .26)
    out = finish(h, out)
    out += keep(mode, cuff_lite(art, 110, 52, 126, 104, side='right') if left else cuff_lite(art, 2, 52, 18, 104))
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
        out += h.g([(x0 + 4, y + 39), (x, y + 41.4), (x1 - 4, y + 39)], 4, .4, taper=(.3, .3))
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
    in), the thumb folded down across the index and middle finger (its nail toward us); motion lines behind it.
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
    return motion(mode, 113 if left else 1, (58, 74, 90), 14) + out


# ----------------------------------------------------------------------------------------------- 🤏

PINCH = [
    (96, 30), (84, 26), (70, 25.4), (56, 26.4), (42, 27.6), (30, 28.4), (22.4, 30.6), (19.6, 35.4), (22.4, 40),
    (30, 41.4), (42, 42), (52, 43.6), (60, 46.6), (65, 51),                          # the index; the web
    (58, 55.4), (45, 56.4), (33, 57), (26, 59.2), (23.6, 63.6), (26.4, 67.6),        # the thumb
    (34, 69), (46, 69.4), (56, 71), (61.6, 74),
    (56.6, 78), (55.4, 84), (59.2, 88.4),                                            # the middle finger, curled
    (55.4, 91.6), (55.8, 97.4), (60.2, 100.8),                                       # the ring finger
    (57.6, 104), (59, 109), (64.6, 111.4),                                           # the little finger
    (72, 116.6), (86, 119.4), (100, 116.6), (109, 107), (112.4, 90), (112, 70), (109.6, 50), (104, 36)]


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
    out += h.l(56, 30, 22, 2.6, -3, .45)
    out += h.g([(36, 40), (48, 41.4), (58, 44)], 4, .4, taper=(.3, .3))
    out += h.n(27, 32, 4.2, 2.8, -8, .9, .3)
    # the thumb: lit along its top, the shade under it on the curled fingers, its nail
    out += h.l(44, 60.6, 14, 2.4, 0, .4)
    out += h.g([(36, 70), (48, 71.4), (58, 73)], 4.6, .55, taper=(.3, .2))
    out += h.n(28.6, 61.4, 3.8, 2.6, -6, .9, .3)
    # the back of the hand: lit, turning away on the right
    out += h.b(104, 84, 6, 22, 0, .2)
    out = finish(h, out)
    return out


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
    mass = [(66, 62), (80, 54), (96, 53), (107, 60), (111.6, 78), (111.6, 100), (107, 116), (96, 123.4), (82, 123.6),
            (72, 118.4), (67.6, 114), (63, 112), (61.4, 106), (65, 101.6), (61, 98.6), (59.6, 92.6), (63.4, 88.4),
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
    return heart_mark(art, 25, 26, 22, mode) + out


# ----------------------------------------------------------------------------------------------- 🫵

def rsquare(cx, cy, a, b, n=4.0, k=24):
    """A rounded square (a superellipse of exponent n) with half-sizes a, b."""
    pts = []
    for i in range(k):
        t = 2 * math.pi * i / k
        c, s_ = math.cos(t), math.sin(t)
        pts.append((cx + a * math.copysign(abs(c) ** (2 / n), c), cy + b * math.copysign(abs(s_) ** (2 / n), s_)))
    return pts


def at_viewer(art, tone, mode='full'):
    """🫵 index pointing at the viewer, FRONTAL: a right hand, palm down, seen from the front and a little from above.
    A compact fist, wider than tall: the back of the hand a broad, low dome, the wrist going back up out of the tile
    (into shadow), no sleeve; the knuckle row, and under it the middle, ring and little fingers curled, seen end-on
    as three short rounded blocks (left of the index) turning under into shadow; the thumb tucked low on the right;
    and the index coming AT us: a finger shaft that tapers back to its knuckle (soft side edges, darker as it
    recedes) ending in a big round tip, offset at the lower right, the LIGHTEST form of all (the nearest): the shaft and
    tip carry their own light, centred on the pad, while the fist behind is a little darker; the nail a large, pale
    pink cap over the upper half of the tip, curved with it (soft darker cuticle arc and side grooves, light free
    edge); a soft shadow round the finger on the fingers behind. One silhouette; light from the top left."""
    m = skin_ramp(tone)
    dome = [(22, 72), (24, 58), (30, 46), (42, 36), (56, 30), (72, 28), (88, 31), (100, 40), (106, 53), (108, 66),
            (106, 76), (70, 78), (24, 80)]                                 # the back of the hand: a broad low dome
    blocks = [(32.4, 17.4), (50, 18.2), (67.4, 18.6)]                      # little, ring, middle: centre x, width
    colp = [rsquare(x, 77, w / 2, 11, 2.6, 18) for x, w in blocks]
    tc, tr = (86, 95), 22.6
    tip = ellipse_pts(tc[0], tc[1], tr, tr - 1, 26, 0)
    band = capsule_side([(86, 54), (86, 76), (86, 92)], 42, 38)             # the shaft: nearly as wide as the tip
    thumb_ax = [(104, 72), (115, 88), (103, 104)]
    thumb = capsule_side(thumb_ax, 15, 19)
    finger = union(band, tip)
    loc = thin(union(smooth_pts(dome, 3), *colp, finger, thumb), .4)
    h = PH(art, loc, ID, m, mode, light=(.36, .3), r=.9)
    h.STEP_MIN, h.STEP_K = 6.4, 2.0
    out = h.body()
    if mode != 'full':
        return out
    out += h.b(64, 46, 40, 16, 0, .16)                                      # the back of the hand, behind
    out += h.l(50, 44, 16, 6, -8, .25)
    out += h.b(56, 70, 40, 16, 0, .3)                                       # the fist behind: a little darker
    # the knuckle row and the curled fingers end-on
    for x, w in blocks:
        out += h.l(x - 1, 68, w * .3, 2.8, 0, .42)
        out += h.b(x, 88, w * .42, 3.4, 0, .45)
    for x in (41.2, 58.8):
        out += h.g([(x, 67), (x, 77), (x, 89)], 3.6, .7, taper=(.1, .2))
    # the thumb tucked low on the right, its nail seen from the side
    out += h.g([(103, 76), (108, 90), (100, 100)], 4, .55, taper=(.2, .2))
    out += h.n(109, 101, 3.6, 4.6, 60, .95, 0)
    # the soft shadow round the finger on the fingers and the back behind it
    out += h.g([(60, 108), (60, 90), (62, 72), (66, 58)], 11, .9, taper=(.15, .45))
    # the finger: its own light, centred low on the pad (the nearest point), darker back toward the knuckle
    out += h.front(finger)                                                  # the hand's own volume: no seam
    out += h.l(85, 92, 23, 24, 0, .8)                                       # the tip, nearest: the lightest form
    out += h.g([(68, 56), (66.4, 70), (66, 84)], 3.4, .35, taper=(.15, .3))   # the shaft's soft side edges
    out += h.g([(104, 56), (105.6, 70), (106, 84)], 3.4, .4, taper=(.15, .3))
    out += h.g([(70, 50), (86, 46.4), (102, 50)], 4.4, .3, taper=(.25, .25))   # the soft fold into the back of the hand
    out += h.l(85, 66, 8, 5, 0, .3)                                          # the top of the shaft
    out += h.l(83, 104, 12, 6.4, 0, .8)                                     # the pad: the brightest area
    # the nail: a large pale pink cap over the upper half of the tip, curved with it
    nc0 = mix(mix(m['light'], m['hi'], .5), '#f2aca6', .36)        # a few steps lighter and pinker than the tip
    nc1 = mix(m['light'], '#e0968e', .38)
    nf = art.rad([(0, nc0, 1), (.75, nc1, 1), (.92, nc1, .6), (1, nc1, 0)], .48, .62, .62)
    out += h.g([(70, 79), (86, 73.6), (102, 79)], 3.4, .6, taper=(.15, .15))   # the soft cuticle arc (knuckle side)
    out += h.g([(70.2, 81), (71.4, 89)], 3, .45, taper=(.2, .2))              # the side grooves
    out += h.g([(101.8, 81), (100.6, 89)], 3, .45, taper=(.2, .2))
    out += [el1(86, 83.4, 16, 9.6, nf)]
    out += h.gl([(74, 90.6), (86, 93), (98, 90.6)], 2.4, .45)                 # the lighter free edge, toward us
    out += h.l(81, 79.6, 2.6, 1.4, -6, .45)                                   # one small specular light
    return finish(h, out, hl=.04)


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
        cuff = cuff_lite(art, 10, 89, 66, 109, side='top')
    else:
        cuff = cuff_lite(art, 62, 89, 118, 109, side='top')
    return [group(out, t)] + keep(mode, cuff)


# ----------------------------------------------------------------------------------------------- 🤌

def pinched(art, tone, mode='full'):
    """🤌 pinched fingers (the Italian "ma che vuoi?"): the hand upright, a little tilted, seen from the thumb side:
    all five fingertips drawn together into one bunch at the top; the thumb along the left curving up to the tips,
    the index, middle, ring and little finger side by side on the right, each a ridge curving in; between the thumb
    and the index the cupped hand leaves an elongated opening (the background shows); small motion marks."""
    m = skin_ramp(tone)
    o = lambda pts: [(x - 64, y - 64) for x, y in pts]
    palm = o([(52, 124), (45, 112), (50, 98), (64, 90), (84, 89), (98, 96), (101, 112), (95, 124)])
    fingers = [
        ([(62, 98), (60, 62), (60, 42), (60, 23)], 12.4, 14),
        ([(74, 98), (74, 60), (70.4, 39), (64, 21)], 12.4, 14),
        ([(86, 100), (86.6, 66), (80.6, 44), (69, 25)], 11.6, 13.4),
        ([(95, 106), (96.6, 77), (90.6, 55), (77, 34)], 10.6, 12.4)]
    tx = o([(56, 112), (40, 90), (37.6, 66), (44, 42), (56, 22)])
    tips = [(51, 25), (59, 17.6), (68, 16.4), (76, 20.4), (82.4, 29)]           # thumb, index ... little: the bunch
    polys = [capsule_side(o(a), w, w0) for a, w, w0 in fingers] + [capsule_side(tx, 12.4, 17)]
    polys += [o(ellipse_pts(x, y, 7.6, 7.6, 12, 0)) for x, y in tips]
    loc = thin(union(smooth_pts(palm, 4), *polys), .4)
    P = Place(68, 66, .94, 14)
    h = PH(art, loc, P, m, mode, light=(.42, .34), r=.84)
    out = h.body()
    # the fingers: grooves where they meet, deepest up at the bunched tips, fading toward the palm
    for (pa, _, _), (pb, _, _) in zip(fingers, fingers[1:]):
        mid = [((x0 + x1) / 2 - 64, (y0 + y1) / 2 - 64) for (x0, y0), (x1, y1) in zip(pa, pb)]
        out += h.g(mid[1:], 3.6, .75, taper=(.05, .4))
    for ax, w, w0 in fingers:
        out += h.l(ax[2][0] - 2 - 64, ax[2][1] - 64, 2.4, 9, 0, .4)
    # the hollow of the cupped hand between the thumb and the index, in deep shade
    out += h.g(o([(55.6, 34), (55, 52), (55.6, 74)]), 4.4, .7, taper=(.1, .4))
    out += h.g(o([(42, 50), (41, 64), (42.6, 80)]), 4, .4, taper=(.3, .3))
    out += h.gl(o([(33, 84), (30, 66), (33, 48)]), 4, .45)
    # the five fingertips pressed together on top: each a lit round end, the nails of the thumb, index, middle
    for (x, y), rot in zip(tips, (40, 14, -6, -24, -40)):
        out += h.b(x - 64, y - 64 + 6, 5, 2.4, rot, .45)                            # the crease under each tip
        out += h.n(x - 64, y - 64 + .6, 4, 5, rot, .95, .4)
        out += h.l(x - 64 - 1.4, y - 64 - 3.4, 3, 2, rot, .6)
    out += h.b(30, 34, 7, 18, 0, .18)                                               # the back turning away
    out = finish(h, out)
    marks = [rect(10, 48, 6.4, 22, 3.2, MOTION), rect(1, 54, 6.4, 10, 3.2, MOTION),
             rect(112, 48, 6.4, 22, 3.2, MOTION), rect(121, 54, 6.4, 10, 3.2, MOTION)]
    return out + keep(mode, marks)


# ----------------------------------------------------------------------------------------------- 💅 ✍️

POLISH = ramp('#e8264a')


def nail_polish(art, tone, mode='full'):
    """💅 nail polish: the back of a raised hand, fingers a little spread and leaning left, every nail painted a
    glossy RED (bigger than a plain nail, so that it reads at 20 px), and a bottle of the same polish standing at the
    bottom right: a red glass body with a black cap."""
    import math
    from sets3d_b._hands_draw2 import open_hand
    from sets3d_b._hands_pose import fpt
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


def writing_hand(art, tone, mode='full'):
    """✍️ writing hand: the hand seen from the thumb side, writing toward the bottom left: the index on top and the
    thumb under it hold a long, BOLD pen between their tips; the pen passes behind the fingers and comes out over the
    back of the hand at the top right; its dark nib touches a line at the bottom left; the curled fingers below."""
    hand = [
        (96, 30), (84, 27), (70, 27.4), (56, 29), (42, 31.6), (30, 34), (23.4, 37), (21, 41.6), (23.4, 46),
        (30, 47), (42, 47.4), (52, 48.4), (58, 50),                                  # the index; the web
        (50, 52), (40, 52.4), (31, 52.6), (25.4, 54.6), (23.6, 59), (26.4, 63),     # the thumb
        (34, 64.4), (46, 65.4), (56, 68), (61.6, 72),
        (56.6, 76), (55.4, 82), (59.2, 86.4), (55.4, 89.6), (55.8, 95.4), (60.2, 98.8),
        (57.6, 102), (59, 107.4), (64.6, 110),
        (72, 116), (86, 119), (100, 116.6), (109, 107), (112.4, 90), (112, 70), (109.6, 50), (104, 36)]
    P0 = Place(0, 0, .8, -26)
    nx, ny = P0.p(-12, 60)
    P = Place(12 - nx, 106 - ny, .8, -26)
    m = skin_ramp(tone)
    out = [rect(4, 108, 62, 6.4, 3.2, '#6b5642', .85)]
    # the pen, behind the hand: the body, then the nib
    axis = [(-2, 55.4), (40, 44), (82, 32.6), (124, 21)]
    pen = PH(art, capsule_side(axis, 13.4, 13.4), P, PEN, mode, light=(.4, .3), r=.86)
    out += pen.body() + pen.gl(_off(axis[1:3], -3.4), 3, .75) + finish(pen, [], hl=.1, dots=0, rim=.3)
    nib = [(-.6, 48.6), (2.4, 61.6), (-14, 61)]
    nb = PH(art, nib, P, ramp('#2b303b'), mode, light=(.4, .3), r=.8)
    out += nb.body() + finish(nb, [], hl=0, dots=0, rim=0)
    h = PH(art, hand, P, m, mode, light=(.42, .3), r=.84)
    ho = h.body()
    for pts, w in (([(61.6, 72.4), (70, 73), (80, 72)], 4.4), ([(59.2, 86.6), (68, 87), (78, 86)], 4.2),
                   ([(60.2, 99), (68, 99.4), (78, 98.6)], 4)):
        ho += h.g(pts, w, .7, taper=(0, .6))
    ho += h.l(56, 34, 22, 2.6, -3, .45)
    ho += h.n(28, 38.6, 4, 2.6, -8, .9, .3)
    ho += h.l(44, 56.6, 14, 2.4, 0, .4)
    ho += h.g([(36, 65), (48, 66.4), (58, 69)], 4.6, .55, taper=(.3, .2))
    ho += h.n(29, 56.8, 3.6, 2.4, -6, .9, .3)
    ho += h.b(104, 84, 6, 22, 0, .2)
    ho += h.g([(24, 50), (40, 50), (56, 50.6)], 4, .55, taper=(.2, .3))            # the pen's shadow in the grip
    out += finish(h, ho)
    return out


DRAW = {
    '1f485': nail_polish,
    '270d': writing_hand,
    '1f90c': pinched,
    '1faf9': thumb_sign,
    '1fafa': lambda art, tone, mode='full': thumb_sign(art, tone, mode, True),
    '1f90f': pinching,
    '1faf0': finger_heart,
    '1faf5': at_viewer,
    '1f449': pointing,
    '1f448': lambda art, tone, mode='full': pointing(art, tone, mode, True),
    '270a': raised_fist,
    '1f44a': oncoming_fist,
    '1f91c': side_fist,
    '1f91b': lambda art, tone, mode='full': side_fist(art, tone, mode, True),
}
