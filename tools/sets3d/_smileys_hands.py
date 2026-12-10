"""SavEmojis Color 3D — smileys: the faces with hands (🤗 🤭 🫢 🫣 🤫 🫡 🤧 😱 🥱). 🤔 is the approved sample drawing.

Every hand is built like the hands of _hands_new (STYLE3D.md, "Hands"): ONE solid (`Solid`: one silhouette, one
volume gradient, version A's rendering and glass), the fingers carved inside it with soft overlays, a tone deeper than
the skin of the hands alone so it separates from the yellow face, a soft shadow of the hand on the face. The
silhouettes are drawn in local coordinates (fingers up, wrist down) and placed with `Hand(..., at, rot, scale, flip)`:
the open hand is the approved 👋 outline; the flat hand (fingers together) and the pointing fist (from 🤔's hand) are
new outlines.
"""

import math

from sets3d._smileys_kit import *  # noqa: F401,F403
from sets3d._hands_new import Solid, SHADOW
from sets3d._hands3d import tone, open_hand_contour

FACE_PTS = circle_pts(64, 64, 58, 96)
FACE_SHADOW = '#b5600a'

# the flat hand, fingers together, palm to the viewer, thumb out on the left (local coordinates, wrist at y ≈ 42):
# four tapering fingers of different lengths whose rounded ends part in deep notches, so the silhouette says "fingers"
THUMB_OUT = [(-15, 42), (-20, 30), (-25, 20), (-31, 10), (-36.5, 1), (-38.5, -6), (-36, -11.5), (-31, -10.5), (-26, -4),
             (-21, 1), (-19, -6)]
THUMB_TUCKED = [(-15, 42), (-20, 28), (-21.6, 12), (-21, -4)]
FINGERS = [(-19.6, -20), (-19.4, -36), (-18.6, -45), (-16.4, -50), (-12.6, -52.2), (-8.8, -50.4), (-7.4, -45),   # index
           (-6.6, -37),                                                                                           # notch
           (-6, -48), (-4.4, -54.6), (-.4, -57.6), (3.6, -55.2), (5.4, -49),                                     # middle
           (6.2, -40),
           (7, -47), (9, -51.8), (12.8, -53.6), (16.6, -51.6), (18.2, -46),                                      # ring
           (19, -35),
           (19.8, -39.6), (22, -43), (25.4, -43.2), (28.4, -39.6), (29.6, -32),                                  # little
           (29.6, -18), (28.4, 0), (25, 22), (18, 42), (2, 45)]
FLAT = THUMB_OUT + FINGERS
FLAT_TUCK = THUMB_TUCKED + FINGERS
FLAT_NOTCH = [(-6.6, -37), (6.2, -40), (19, -35)]
FLAT_TIPS = [(-12.6, -52.2, -3), (-.4, -57.6, 0), (12.8, -53.6, 4), (25.2, -43.2, 8)]
FLAT_AXES = [(-13.2, -50, -14), (-.4, -55, -16), (12.6, -51, -14), (24.4, -40, -10)]     # finger axis: tip, knuckle y


def simplify(pts, eps):
    """Douglas-Peucker on a closed outline: fewer anchors for the same shape (the files stay small)."""
    def dp(seg):
        if len(seg) < 3:
            return seg
        (x0, y0), (x1, y1) = seg[0], seg[-1]
        L = math.hypot(x1 - x0, y1 - y0) or 1e-9
        best, bi = -1, 0
        for i in range(1, len(seg) - 1):
            x, y = seg[i]
            d = abs((x1 - x0) * (y0 - y) - (x0 - x) * (y1 - y0)) / L
            if d > best:
                best, bi = d, i
        if best <= eps:
            return [seg[0], seg[-1]]
        return dp(seg[:bi + 1])[:-1] + dp(seg[bi:])
    n = len(pts)
    half = n // 2
    return dp(pts[:half + 1])[:-1] + dp(pts[half:] + [pts[0]])[:-1]


# Trial (the owner: "let's try, and if needed we go back"): a thin soft darker warm rim around every hand on a face,
# so it stands out from the yellow. False switches it off everywhere (the hands, the cat paws and the rim of 🤔).
HAND_RIM = True


def offset_pts(pts, d):
    """The closed outline pts pushed outward by d (along each point's normal)."""
    n = len(pts)
    area = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))
    sgn = 1 if area > 0 else -1
    out = []
    for i in range(n):
        (ax, ay), (bx, by) = pts[i - 1], pts[(i + 1) % n]
        tx, ty = bx - ax, by - ay
        l = math.hypot(tx, ty) or 1
        out.append((pts[i][0] + sgn * ty / l * d, pts[i][1] - sgn * tx / l * d))
    return out


def hand_rim(pts, color, k=1.0):
    """The rim under a hand: two soft layers of a darker warm tone just outside its silhouette (0.9 and 1.5 units, light)."""
    if not HAND_RIM:
        return []
    return [path(poly_d(offset_pts(pts, 1.5 * k)), color, .18), path(poly_d(offset_pts(pts, .9 * k)), color, .42)]


# the hands of the faces: the face's yellow a step warmer and deeper, so a hand in front of the face reads as a
# separate solid even when small
HAND_TONE = dict(hi='#ffe68e', light='#ffcd52', base='#f7ad2e', shade='#e68c1c', deep='#c2660e', bounce='#dc862a')


class Hand:
    """One hand placed on the page: local outline → page (scale, rotation, translation, optional mirror), wrapped in
    a `Solid` whose carving methods take local coordinates too."""

    def __init__(self, art, contour, at, rot=0, scale=1.0, flip=False, m=None, light=(.42, .34), r=.82, k=1.0):
        self.at, self.rot, self.s, self.flip = at, rot, scale, flip
        self.c, self.sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        contour = simplify(smooth_pts(contour, 6), .5 / max(scale, .3))
        self.local = contour
        self.page = [self.P(x, y) for x, y in contour]
        self.h = Solid(art, self.page, m or HAND_TONE, 'full', light=light, r=r, k=k)
        self.h.pts = smooth_pts(self.page, 3)          # enough for the glass and the clipping, and much lighter
        self.art = art

    def P(self, x, y):
        if self.flip:
            x = -x
        x, y = x * self.s, y * self.s
        return self.at[0] + x * self.c - y * self.sn, self.at[1] + x * self.sn + y * self.c

    def ang(self, a):
        return (180 - a if self.flip else a) + self.rot

    def body(self):
        return hand_rim(self.page, deeper(self.h.m['deep'], .15)) + self.h.body()

    def glass(self, **kw):
        kw.setdefault('hl', .22)
        kw.setdefault('dots', 0)
        kw.setdefault('rim', 0)
        kw.setdefault('edge', 0)          # no pale translucent edge: the wrist and the shade side end clean
        kw.setdefault('hl_size', .7)
        return self.h.glass(**kw)

    def groove(self, pts, w, op=.5, taper=(.25, .25), color=None):
        return self.h.groove([self.P(*p) for p in pts], w * self.s, op, color=color, taper=taper, step=max(2.2, w * self.s * 1.3))

    def blob(self, x, y, rx, ry, rot=0, op=.3, color=None):
        return self.h.blob(*self.P(x, y), rx * self.s, ry * self.s, self.ang(rot), color or SHADOW, op)

    def light(self, x, y, rx, ry, rot=0, op=.4):
        return self.h.light_(*self.P(x, y), rx * self.s, ry * self.s, self.ang(rot), op)

    def nail(self, x, y, rx, ry, rot=0):
        return self.h.nail(*self.P(x, y), rx * self.s, ry * self.s, self.ang(rot))

    def shadow_on_face(self, dx=1.8, dy=2.4, op=.32, color=FACE_SHADOW):
        """The soft shadow of the hand on the face (down right, away from the light): the silhouette offset in three
        widening, fading layers, clipped to the face."""
        ring = self.page
        out = []
        for k, o in ((1.3, op * .85),):
            pts = clip([(x + dx * k, y + dy * k) for x, y in ring], FACE_PTS)
            if len(pts) > 2:
                out.append(path(poly_d(pts), color, o))
        return out


# ---------------------------------------------------------------- the three hands

@marked('hand', at=lambda art, at, *r, **k: dict(x=at[0], y=at[1]))
def flat_hand(art, at, rot=0, scale=.6, flip=False, back=False, m=None, shadow=True, lite=False, tucked=False):
    """Fingers together. back=True: the back of the hand to the viewer (nails, knuckles); else the palm.
    tucked=True: the thumb folded along the palm (a salute). lite=True leaves out the finest carving."""
    contour = FLAT_TUCK if tucked else FLAT
    contour = contour[:-1] + [(13, 48), (2, 50.5), (-8.6, 48)]          # the wrist: a soft rounded end
    H = Hand(art, contour, at, rot, scale, flip, m)
    out = (H.shadow_on_face(color=shadow) if isinstance(shadow, str) else H.shadow_on_face()) if shadow else []
    out += H.body()
    # the fingers: deep soft grooves from the notches down to the knuckles, a light along the top of each finger
    for (nx, ny), x1 in zip(FLAT_NOTCH, (-7, 6.4, 19.4)):
        out += H.groove([(nx, ny + 1), (x1 + (nx - x1) * .5, ny + 12), (x1, ny + 26)], 4.2, .95, taper=(0, .75))
    for x, y0, y1 in FLAT_AXES:
        out += H.light(x - 1.6, (y0 + y1) / 2 + 2, 2.4, (y1 - y0) * .42, 0, .38)
    if back:
        for (x, y0, y1), w in zip(FLAT_AXES if not lite else (), (5.6, 5.8, 5.6, 4.8)):
            jy = y0 + (y1 - y0) * .45
            out += H.groove([(x - w * .5, jy), (x + w * .5, jy + .6)], 1.8, .55, taper=(.3, .3))      # the middle joint
        for x, y, rx, ry in ((-13, -14, 4.6, 3.2), (-.4, -16, 4.6, 3.2), (12.6, -14, 4.4, 3), (24, -8, 3.6, 2.8)):
            out += H.light(x, y, rx, ry, 0, .5)                                                     # the knuckles
        if not lite:
            out += H.blob(6, 18, 18, 14, 0, .16)
        for x, y, a in FLAT_TIPS:
            out += H.nail(x, y + 6.6, 3.2, 4.4, a)
        if not tucked:
            out += H.nail(-35.6, -6, 2.6, 3.4, -30)
    else:
        out += H.blob(5, 10, 15, 14, 0, .22)
        if tucked:
            out += H.groove([(-17, 34), (-15, 16), (-12, 0), (-9, -10)], 4, .5, taper=(.2, .4))   # the folded thumb's edge
            out += H.light(-19, 14, 3, 12, 6, .4)
        else:
            out += H.light(-22, 20, 7, 12, 25, .4)
            out += H.groove([(-20, 0), (-14, 14), (-8, 30)], 3.4, .45, taper=(.3, .4))
        for (x, y0, y1), w in zip(FLAT_AXES, (5.6, 5.8, 5.6, 4.8)):
            for k in (.32, .6):
                jy = y0 + (y1 - y0) * k
                out += H.groove([(x - w * .45, jy), (x + w * .45, jy)], 1.5, .4, taper=(.3, .3))   # finger creases
        for x, y, a in FLAT_TIPS:
            out += H.light(x, y + 4, 3.4, 2.8, a, .5)
    if not lite:
        out += H.groove([(26, -26), (27.6, -4), (24, 20)], 4, .35, taper=(.3, .3))     # the shade side of the palm
    out += H.glass()
    return out


@marked('hand', at=lambda art, at, *r, **k: dict(x=at[0], y=at[1]))
def open_hand(art, at, rot=0, scale=.42, flip=False, back=False, m=None, shadow=True):
    """The approved 👋 outline: four fingers spread, the thumb out to the side (local coordinates of
    _hands3d.open_hand_contour, wrist at y ≈ 64)."""
    contour = open_hand_contour()
    contour = list(contour) + [(11, 72), (0, 74.5), (-10.6, 72)]        # the wrist: a soft rounded end
    H = Hand(art, contour, at, rot, scale, flip, m, light=(.4, .3), r=.85)
    out = H.shadow_on_face() if shadow else []
    out += H.body()
    tips = [(-28.6, -43, -18), (-5.6, -54, 0), (18.8, -47, 14), (36.4, -27, 30)]
    if back:
        for x, y, a in tips:
            out += H.nail(x, y + 4, 4.4, 5.6, a)
        for x, y in ((-14, -4), (-2, -7), (10, -6), (20, 2)):
            out += H.light(x, y, 5, 3.6, 0, .4)
        out += H.nail(-45, 2, 4, 5, -55)
    else:
        out += H.blob(1, 26, 16, 14, 0, .3)
        out += H.light(-15, 40, 9, 13, 20, .45)
        for x, y, a in tips:
            out += H.light(x, y + 3, 4, 3.2, a, .5)
    for x0, y0, x1, y1 in ((-26, -18, -18, -4), (-4, -26, -3, -8), (15, -22, 11, -5)):
        out += H.groove([(x0 + 4, y0), (x1 + 4, y1)], 4, .3)
    out += H.glass(hl=.3)
    return out


# the pointing fist of 🤫: the outline of 🤔's hand (index straight up, the fist below, the short thumb across)
POINT = [(33.4, 62.6), (29, 65.6), (27.2, 72), (28, 82), (30.2, 92), (27, 101), (25.6, 112), (29.4, 121), (38, 126),
         (51, 126.4), (61, 123.4), (65.4, 119.6), (63.6, 116.2), (67.6, 113), (68.4, 107.6), (65.4, 104.4), (69.6, 101.2),
         (71, 96.4), (72.4, 93.6), (76.4, 91), (78.6, 87.4), (77.6, 83.6), (73.6, 82.2), (67, 83.4), (59, 85.6),
         (52, 87.6), (46, 86.6), (42.6, 80), (40.4, 71), (37.8, 64.6)]


@marked('hand', at=lambda art, at, *r, **k: dict(x=at[0], y=at[1]))
def pointing_fist(art, at, rot=0, scale=1.0):
    """The fist with the index finger up (the hand of 🤔), the index tip at `at`."""
    loc = [(x - 34.6, y - 62.6) for x, y in POINT]
    H = Hand(art, loc, at, rot, scale, False, None, light=(.46, .4), r=.72)
    out = H.shadow_on_face() + H.body()
    o = (34.6, 62.6)
    L = lambda pts: [(x - o[0], y - o[1]) for x, y in pts]
    for pts, w in (([(65.4, 104.4), (57, 104.6), (47, 103.6), (38, 101.4)], 4.6), ([(63.6, 116.2), (56, 116.4), (47, 115.4)], 4)):
        out += H.groove(L(pts), w, .75, taper=(0, .6))
    for x, y, rx, ry in ((60, 101.2, 9, 2.8), (59, 113, 8, 2.6), (55, 123, 9, 2.4)):
        out += H.blob(x - o[0], y - o[1], rx, ry, 0, .24)
    out += H.groove(L([(76, 90.4), (70, 92.6), (61, 92.8), (51, 91.6)]), 4.6, .6, taper=(.2, .5))
    out += H.groove(L([(40, 66), (42.4, 76), (45, 86)]), 5.6, .5, taper=(.3, .3))
    for x, y, rx, ry in ((54, 97.4, 10, 2.8), (55, 108.4, 9, 2.6), (52, 119, 7, 2.2), (68, 86.4, 6, 2)):
        out += H.light(x - o[0], y - o[1], rx, ry, 0, .42)
    out += H.nail(33.6 - o[0], 67.6 - o[1], 3.4, 4.6, -12)
    out += H.nail(75.2 - o[0], 85.4 - o[1], 2.6, 2.2, -8)
    out += H.glass(hl=.18, hl_size=.6, hl_shift=(10, 16))
    return out


# ---------------------------------------------------------------- the faces

def hugging(art):
    """🤗 smiling face with open hands: a warm, open-armed welcome: happy eyes, rosy cheeks, a big smile, both hands
    up and open at the sides, palms out."""
    out = [face(art), blush(art, 74, 37, 11, 7, .5), happy_pair(art, 50, 20, 10, 6), brows(art, 32, 20, 18, 0, -2.5, 4.2),
           mouth_open(art, 66, 94, 24, curve=2.4)]
    out += open_hand(art, (26, 88), -14, .42, flip=True)                # palms to us: the thumbs inward
    out += open_hand(art, (102, 88), 14, .42)
    return out


def hand_over_mouth(art):
    """🤭 face with hand over mouth: a giggle hidden behind the back of the hand: smiling eyes, blushing cheeks, the
    hand across the mouth, fingers pointing to the side."""
    out = [face(art), blush(art, 70, 36, 11, 7, .55), happy_pair(art, 50, 20, 10, 6), brows(art, 32, 20, 18, 0, -2, 4.2)]
    out += flat_hand(art, (68, 90), -38, .6, flip=True, back=True)        # the left hand, back to us: thumb on top
    return out


def open_eyes_hand(art):
    """🫢 face with open eyes and hand over mouth: 'oh no!': eyes wide open in surprise, brows up, a hand clapped over
    the mouth, fingers up."""
    out = [face(art), eyes(art, 46, 19, 9.6, 12.8), brows(art, 26, 20, 18, 1, -3, 4.4)]
    out += flat_hand(art, (66, 95), 6, .56, back=True)
    return out


def peeking(art):
    """🫣 face with peeking eye: too scary to watch: both hands up in front of the face, fingers together, one
    covering an eye, the other lower so the other eye peeks out over the fingertips."""
    out = [face(art), eye_real(art, 42, 50, 9.6, 12.8, look=(1.8, .6)), brow(art, 30, 34, 52, 30, 5, -2.5)]
    out += flat_hand(art, (87, 78), 4, .6, flip=True, back=True, lite=True)
    out += flat_hand(art, (44, 96), -6, .54, back=True, lite=True)
    return out


# the "shh" hand: a fist seen from the back, under the lips, the index finger straight up from its left; the knuckles
# of the three folded fingers in a row along its top, the thumb hidden (local coordinates, index tip at 0, -36)
SHH = [(-5.2, -33), (-3.6, -36), (0, -37.2), (3.6, -36), (5.2, -33), (5.6, -20), (6, -12),               # the index
       (8.4, -14.6), (12, -15.4), (15, -13.6),                                                         # middle knuckle
       (17.6, -14.4), (20.6, -13.2), (22.4, -10),                                                      # ring knuckle
       (24.4, -9.6), (26.8, -7), (27.6, -2), (27, 8), (24.6, 17), (19, 24),                             # little, side
       (11, 28.6), (1, 29.6), (-9, 27.4), (-15.6, 21), (-18.6, 11), (-18.6, 0), (-15.6, -8),            # wrist, back
       (-10.6, -12), (-6.4, -14), (-5.6, -22)]


@marked('hand', at=lambda art, at, *r, **k: dict(x=at[0], y=at[1]))
def shushing_hand(art, at, scale=.8):
    """The fist with the index finger straight up, back of the hand to the viewer (`at`: the middle of the fist)."""
    H = Hand(art, SHH, at, 0, scale, False, None, light=(.42, .3), r=.8)
    out = H.shadow_on_face() + H.body()
    for x in (7.4, 16.6, 23.4):                                       # the folded fingers, side by side
        out += H.groove([(x, -11), (x - .6, 0), (x - 1.6, 12)], 3.6, .6, taper=(.2, .5))
    out += H.groove([(-6, -12), (-3, -3), (2, 4), (8, 10)], 3.4, .4, taper=(.3, .5))   # the base of the index
    for x, y in ((10.4, -12.4), (18.4, -11.4), (24.6, -6.6)):
        out += H.light(x, y, 3, 2, 0, .5)                               # the knuckles
    out += H.light(-1.6, -24, 2.2, 9, 0, .45)
    out += H.nail(0, -32.4, 3.4, 4.2, 0)
    out += H.glass()
    return out


def shushing(art):
    """🤫 shushing face: 'shh!': the index finger held straight up against the middle of the puckered lips (the lips
    showing on both sides of it), the fist below the chin, the eyes glancing aside."""
    out = [face(art), eyes(art, 48, 19, 9.2, 12.2, look=(-2.4, -1)), brows(art, 31, 20, 18, 1, -2, 4.6)]
    out += [ellipse(64, 86, 15, 10, art.fade('#e86a50', .3))] + o_mouth(art, 64, 86, 10, 6.6, tongue=False)
    out += shushing_hand(art, (64, 101), .68)
    return out


def saluting(art):
    """🫡 saluting face: at your service: a firm look and a straight mouth, the right hand raised in a crisp salute:
    fingers straight and together, the thumb tucked, the edge of the hand at the brow, the forearm going down and
    out of the picture."""
    out = [face(art), eyes(art, 58, 19, 8.6, 11.4, look=(.6, 0)), brow(art, 74, 41, 94, 42, 4.8, -.5),
           ink(art, [(48, 92), (64, 93.5), (80, 92)], 6)]
    out += flat_hand(art, (28, 44), 48, .58, tucked=True)
    return out


TISSUE = dict(hi='#ffffff', light='#ffffff', base='#f6f8fb', shade='#d2dce8', deep='#9eb0c6', bounce='#c4d0de')


def tissue_sheet(art, corners, ctrls, pinch):
    """A paper tissue crumpled in the hand: a white square sheet gathered at the pinch, its corners sticking out as
    soft points, the edges between them sagging; folds run from the pinch to the corners, shaded pale blue-grey."""
    pts = []
    n = len(corners)
    for i in range(n):
        pts += bezier_pts(corners[i], ctrls[i], corners[(i + 1) % n], n=9)[:-1]
    px, py = pinch
    out = [path(poly_d([(x + 1.2, y + 2.4) for x, y in pts]), '#8a5a1a', .3),
           path(poly_d(pts), art.rad([(0, TISSUE['hi']), (.45, TISSUE['base']), (.8, TISSUE['shade']), (1, TISSUE['deep'])],
                                     .3, .25, .95))]
    for cx, cy in corners:                                     # each fold: from the pinch toward a corner
        mx, my = px + (cx - px) * .55, py + (cy - py) * .55
        bend = ((cy - py) * .08, -(cx - px) * .08)
        out += crease(art, [(px, py), (mx + bend[0], my + bend[1]), (cx + (px - cx) * .18, cy + (py - cy) * .18)],
                      2.6, '#8a9cb6', .55)
        out += crease(art, [(px - 1.5, py - 1.5), (mx + bend[0] - 1.6, my + bend[1] - 1.6)], 1.4, '#ffffff', .9, soft=False)
    out.append(glass(art, pts, '#ffffff', hl=.35, dots=0, edge=.2))
    return out


def sneezing(art):
    """🤧 sneezing face: 'achoo!': eyes screwed shut, brows up, a white paper tissue crumpled in one hand and held
    against the nose, its corners sticking out, a little spray of droplets."""
    out = [face(art), squint_pair(art, 42, 22, 14, 7.6), brows(art, 23, 22, 17, 5, 0, 4.6)]
    out += tissue_sheet(art, [(24, 64), (50, 46), (92, 52), (74, 108), (32, 98)],
                        [(40, 58), (70, 54), (90, 82), (52, 96), (34, 80)], (80, 84))
    out += flat_hand(art, (94, 96), -52, .5, flip=True, back=True)
    # the spray flies out from the nose behind the tissue: each drop's round head leads, its point trails back towards
    # the nose (the first drawing had them all pointing out, at -70 deg, as if flying in)
    for x, y, sz in ((14, 70, 5.5), (10, 86, 4.4), (18, 102, 4.8), (22, 54, 4)):
        out.append(tear3d(art, x, y, sz, math.degrees(math.atan2(46 - x, -(76 - y)))))
    return out


def screaming(art):
    """😱 face screaming in fear: terrified: the face drained blue, eyes huge, the mouth a long scream, both hands
    pressed to the cheeks."""
    out = [face(art), fear_wash(art, end=84), eyes(art, 44, 21, 12, 15.6), brows(art, 22, 21, 17, 7, 1, 4.8),
           o_mouth(art, 64, 92, 12, 21, tongue=True)]
    # the palms pressed flat on the cheeks, the spread fingers reaching up the sides of the face
    out += open_hand(art, (29, 87), 18, .42, back=True)
    out += open_hand(art, (99, 87), -18, .42, flip=True, back=True)
    return out


def yawning(art):
    """🥱 yawning face: sleepy: eyes closed tight, the mouth stretched wide open in a yawn, a hand lifted to cover it."""
    out = [face(art), calm_pair(art, 50, 20, 10, 5.4, 8), brows(art, 34, 20, 18, 3, 0, 4.2)]
    out += o_mouth(art, 58, 86, 14, 17)
    out += flat_hand(art, (86, 96), -30, .54, flip=True, back=True)
    return out


DRAW = {
    '1f917': hugging, '1f92d': hand_over_mouth, '1fae2': open_eyes_hand, '1fae3': peeking, '1f92b': shushing,
    '1fae1': saluting, '1f927': sneezing, '1f631': screaming, '1f971': yawning,
}
