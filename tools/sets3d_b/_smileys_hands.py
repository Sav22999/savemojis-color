"""SavEmojis Color 3D — smileys: the faces with hands (🤗 🤭 🫢 🫣 🤫 🫡 🤧 😱 🥱). 🤔 is the approved sample drawing.

Every hand is built like the hands of _hands_new (STYLE3D-B.md, "Hands"): ONE solid (`Solid`: one silhouette, one
volume gradient, version A's rendering and glass), the fingers carved inside it with soft overlays, a tone deeper than
the skin of the hands alone so it separates from the yellow face, a soft shadow of the hand on the face. The
silhouettes are drawn in local coordinates (fingers up, wrist down) and placed with `Hand(..., at, rot, scale, flip)`:
the open hand is the approved 👋 outline; the flat hand (fingers together) and the pointing fist (from 🤔's hand) are
new outlines.
"""

import math

from sets3d_b._smileys_kit import *  # noqa: F401,F403
from sets3d_b._hands_new import Solid, SHADOW
from sets3d_b._hands3d import tone, open_hand_contour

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
        return self.h.body()

    def glass(self, **kw):
        kw.setdefault('hl', .22)
        kw.setdefault('dots', 0)
        kw.setdefault('rim', 0)
        kw.setdefault('edge', .2)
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

    def shadow_on_face(self, dx=2.6, dy=3.4, op=.42, color=FACE_SHADOW):
        """The soft shadow of the hand on the face (down right, away from the light): the silhouette offset in three
        widening, fading layers, clipped to the face."""
        ring = [self.P(x, y) for x, y in smooth_pts(self.local, 2)]
        out = []
        for k, o in ((1.7, op * .55), (.8, op)):
            pts = clip([(x + dx * k, y + dy * k) for x, y in ring], FACE_PTS)
            if len(pts) > 2:
                out.append(path(poly_d(pts), color, o))
        return out


# ---------------------------------------------------------------- the three hands

def flat_hand(art, at, rot=0, scale=.6, flip=False, back=False, m=None, shadow=True, lite=False, tucked=False, arm=0):
    """Fingers together. back=True: the back of the hand to the viewer (nails, knuckles); else the palm.
    tucked=True: the thumb folded along the palm (a salute). lite=True leaves out the finest carving."""
    contour = FLAT_TUCK if tucked else FLAT
    if arm:                                   # the wrist goes on into the forearm, out of the picture
        contour = [(-13, 42 + arm)] + contour[:-1] + [(16, 42 + arm)]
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


def open_hand(art, at, rot=0, scale=.42, flip=False, back=False, m=None, shadow=True, arm=0):
    """The approved 👋 outline: four fingers spread, the thumb out to the side (local coordinates of
    _hands3d.open_hand_contour, wrist at y ≈ 64)."""
    contour = open_hand_contour()
    if arm:
        contour = [(-14, 66 + arm)] + list(contour) + [(15, 66 + arm)]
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
    out += open_hand(art, (22, 100), -14, .46, arm=40)
    out += open_hand(art, (106, 100), 14, .46, flip=True, arm=40)
    return out


def hand_over_mouth(art):
    """🤭 face with hand over mouth: a giggle hidden behind the back of the hand: smiling eyes, blushing cheeks, the
    hand across the mouth, fingers pointing to the side."""
    out = [face(art), blush(art, 70, 36, 11, 7, .55), happy_pair(art, 50, 20, 10, 6), brows(art, 32, 20, 18, 0, -2, 4.2)]
    out += flat_hand(art, (73, 97), -38, .62, back=True, arm=40)
    return out


def open_eyes_hand(art):
    """🫢 face with open eyes and hand over mouth: 'oh no!': eyes wide open in surprise, brows up, a hand clapped over
    the mouth, fingers up."""
    out = [face(art), eyes(art, 46, 19, 9.6, 12.8), brows(art, 26, 20, 18, 1, -3, 4.4)]
    out += flat_hand(art, (66, 104), 6, .6, back=True)
    return out


def peeking(art):
    """🫣 face with peeking eye: too scary to watch: both hands up in front of the face, fingers together, one
    covering an eye, the other lower so the other eye peeks out over the fingertips."""
    out = [face(art), eye_real(art, 42, 50, 9.6, 12.8, look=(1.8, .6)), brow(art, 30, 34, 52, 30, 5, -2.5)]
    out += flat_hand(art, (87, 78), 4, .6, flip=True, back=True, arm=60, lite=True)
    out += flat_hand(art, (44, 102), -6, .56, back=True, arm=40, lite=True)
    return out


def shushing(art):
    """🤫 shushing face: 'shh!': the index finger held up against the pursed lips, the eyes glancing aside."""
    out = [face(art), eyes(art, 50, 19, 8.8, 11.6, look=(-2.4, -1)), brows(art, 33, 20, 18, 1, -2, 4.4)]
    out += o_mouth(art, 64, 89, 5, 6, tongue=False)
    out += pointing_fist(art, (67, 70), 0, .92)
    return out


def saluting(art):
    """🫡 saluting face: at your service: a firm look and a straight mouth, the right hand raised in a crisp salute:
    fingers straight and together, the thumb tucked, the edge of the hand at the brow, the forearm going down and
    out of the picture."""
    out = [face(art), eyes(art, 58, 19, 8.6, 11.4, look=(.6, 0)), brow(art, 74, 41, 94, 42, 4.8, -.5),
           ink(art, [(48, 92), (64, 93.5), (80, 92)], 6)]
    out += flat_hand(art, (26, 37), 66, .6, tucked=True)
    return out


def tissue(art, cx, cy, k=1.0):
    """A crumpled paper tissue: one soft white puff with a few folds."""
    pts = puff_pts(cx, cy, 20 * k, 16 * k, 6, .14, .6)
    m = soft(dict(hi='#ffffff', light='#ffffff', base='#f6f8fb', shade='#d8e0ea', deep='#b8c4d2', bounce='#cdd6e2'), .2)
    out = [path(poly_d(pts), art.rad([(0, m['hi']), (.5, m['base']), (.85, m['shade']), (1, m['deep'])], .4, .3, .72))]
    for p in ([(-12, -4), (-3, 2), (4, 10)], [(2, -10), (8, -2), (14, 2)], [(-10, 8), (-2, 12)]):
        out += crease(art, [(cx + x * k, cy + y * k) for x, y in p], 1.6 * k, '#94a4b8', .6)
    out.append(glass(art, pts, '#ffffff', hl=.3, dots=0, edge=.2))
    return out


def sneezing(art):
    """🤧 sneezing face: 'achoo!': eyes screwed shut, brows up, a crumpled tissue held to the nose with one hand,
    a spray of droplets."""
    out = [face(art), squint_pair(art, 44, 22, 14, 7.6), brows(art, 24, 22, 17, 5, 0, 4.6)]
    out += flat_hand(art, (98, 104), -36, .56, back=True, arm=30)
    out += tissue(art, 70, 80, 1.45)
    for x, y, s in ((28, 82, 6.5), (20, 96, 5), (34, 102, 5.5)):
        out.append(tear3d(art, x, y, s, -60))
    return out


def screaming(art):
    """😱 face screaming in fear: terrified: the face drained blue, eyes huge, the mouth a long scream, both hands
    pressed to the cheeks."""
    out = [face(art), fear_wash(art, end=84), eyes(art, 44, 21, 12, 15.6), brows(art, 22, 21, 17, 7, 1, 4.8),
           o_mouth(art, 64, 92, 12, 21, tongue=True)]
    # the palms pressed flat on the cheeks, the spread fingers reaching up the sides of the face
    out += open_hand(art, (25, 92), 20, .46, back=True, arm=50)
    out += open_hand(art, (103, 92), -20, .46, flip=True, back=True, arm=50)
    return out


def yawning(art):
    """🥱 yawning face: sleepy: eyes closed tight, the mouth stretched wide open in a yawn, a hand lifted to cover it."""
    out = [face(art), calm_pair(art, 50, 20, 10, 5.4, 8), brows(art, 34, 20, 18, 3, 0, 4.2)]
    out += o_mouth(art, 58, 86, 14, 17)
    out += flat_hand(art, (90, 108), -30, .55, back=True)
    return out


DRAW = {
    '1f917': hugging, '1f92d': hand_over_mouth, '1fae2': open_eyes_hand, '1fae3': peeking, '1f92b': shushing,
    '1fae1': saluting, '1f927': sneezing, '1f631': screaming, '1f971': yawning,
}
