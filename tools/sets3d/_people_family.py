"""SavEmojis Color 3D (B) — people: family (holding hands, kiss, couple with heart, families) and person-symbol
(speaking head, busts in silhouette, people hugging, family, footprints, fingerprint), plus the two-tone sequences of
bunny ears and wrestling.

`group_or_none(art, name, units)` draws every sequence made of more than one person, each person with their own skin
tone (taken from the sequence, never drawn by hand)."""

import functools
import math

import cv2
import numpy as np

from sets3d._people_figure import *  # noqa: F401,F403
from sets3d._people_kit import lod, bd
from sets3d._people_engine import Who, bust, body, head, GENDER_CLOTH, cloth as cloth_
from sets3d import _people_activity as act
from sets3d import _people_sport as sport

SINGLE = {}

PERSON = {'1f9d1': ('n', 'adult'), '1f468': ('m', 'adult'), '1f469': ('w', 'adult'), '1f9d2': ('n', 'child'),
          '1f466': ('m', 'child'), '1f467': ('w', 'child')}
COUPLE = {'1f46b': ('w', 'm'), '1f46c': ('m', 'm'), '1f46d': ('w', 'w'), '1f48f': ('n', 'n'), '1f491': ('n', 'n')}
HAIR = {('n', 'adult'): 'person', ('m', 'adult'): 'man', ('w', 'adult'): 'wb', ('n', 'child'): 'kid', ('m', 'child'): 'boy',
        ('w', 'child'): 'girl'}
TOP = {'n': '#2fb59a', 'm': '#4a86e6', 'w': '#e8577a'}
TOP2 = {'n': '#7a62d8', 'm': '#3aa860', 'w': '#9a52c8'}       # a second adult of the same gender: another colour
KID_TOP = {'n': '#5cb84a', 'm': '#4ac0e6', 'w': '#ff79a6'}     # (no orange or yellow: it would melt into the skin)
KID_TOP2 = {'n': '#3a7ee0', 'm': '#6a6ee8', 'w': '#e2484e'}


def tops(people):
    """The shirt colour of each person of a group: the first of a gender and age in its own colour, the next one of
    the same gender and age in a second colour, so that two same-gender people never merge into one blob."""
    seen, out = {}, []
    for g, age in people:
        k = seen.get((g, age), 0)
        seen[(g, age)] = k + 1
        pal = (TOP, TOP2) if age == 'adult' else (KID_TOP, KID_TOP2)
        out.append(pal[min(k, 1)][g])
    return out


def reg(*keys):
    def f(fn):
        for k in keys:
            SINGLE[k] = fn
        return fn
    return f


def heart_d(cx, cy, s):
    """The heart as its own six cubic Béziers (exact and smooth, no traced or rounded wobble)."""
    from kit3d import HEART_SEG
    P = lambda p: f'{num(round(cx + p[0] * s, 1))} {num(round(cy + p[1] * s, 1))}'
    d = 'M' + P(HEART_SEG[0][0])
    for a, b, c, e in HEART_SEG:
        d += f'C{P(b)} {P(c)} {P(e)}'
    return d + 'Z'


def heart_shape(art, cx, cy, s, color='#f0384a'):
    return vol(art, heart_pts(cx, cy, s), ramp(color), '#ffb0b8', .36, .28, .8, edge=.3, hl=.45, d=heart_d(cx, cy, s))


# ---------------------------------------------------------------- holding hands

def hand_pose(cx, side, g):
    """A standing figure facing us at x = cx; side -1: the person on the left (their right hand, on the viewer's right,
    reaches to the middle), +1 the person on the right."""
    w = 1.0 if g != 'w' else .94
    sw, hw = 11.5 * w, 10 * w
    inner = (64 + side * 2.5, 76)
    a_left = (-1, (cx - 13, 56), (cx - 14, 72), 'open') if side < 0 else (-1, (cx - 15, 58), inner, 'open')
    a_right = (1, (cx + 15, 58), inner, 'open') if side < 0 else (1, (cx + 13, 56), (cx + 14, 72), 'open')
    return Pose(neck=(cx, 38), pelvis=(cx, 71), sw=sw, ww=8.4 * w, hw=hw, turn=0, near=1,
                arms=[a_left, a_right],
                legs=[(-1, (cx - 6, 93), (cx - 6, 112), (cx - 10.5, 116)), (1, (cx + 6, 93), (cx + 6, 112), (cx + 10.5, 116))])


def holding_hands(art, p1, p2):
    out = [ground_shadow(art, 64, 117, 50, 3.2)]
    cols = tops([(p1[0], 'adult'), (p2[0], 'adult')])
    for (g, tone), cx, side, col in ((p1, 38, -1, cols[0]), (p2, 90, 1, cols[1])):
        who = Who(tone, g, hair=HAIR[(g, 'adult')])
        out += figure(art, who, hand_pose(cx, side, g), fit=False, top=col, bottom='#3b5a8c')
    return fit_top(out, -3.5, base=119)


# ---------------------------------------------------------------- kiss, couple with heart

def side_bust(art, who, turn, face, color):
    back, hd = head(art, who, face, turn=turn)
    return back + body(art, who, color, 'crew') + hd


def kiss(art, p1, p2):
    """💏 two people leaning in to kiss, seen as busts turned toward each other, a small red heart above."""
    out = []
    (g1, t1), (g2, t2) = p1, p2
    c1, c2 = tops([(g1, 'adult'), (g2, 'adult')])
    # the heads turned three-quarter toward each other and leaning in, the lips close
    a = side_bust(art, Who(t1, g1, hair=HAIR[(g1, 'adult')]), 1.0, 'kiss', c1)
    b = side_bust(art, Who(t2, g2, hair=HAIR[(g2, 'adult')]), -1.0, 'kiss', c2)
    out.append(tr(b, 46, 32, .72, rot=-13, cx=64, cy=100))
    out.append(tr(a, -10, 32, .72, rot=13, cx=64, cy=100))
    out += heart_shape(art, 64, 17, 15)
    return out


def couple(art, p1, p2):
    """💑 a couple side by side, smiling, a big red heart above between them."""
    out = []
    (g1, t1), (g2, t2) = p1, p2
    c1, c2 = tops([(g1, 'adult'), (g2, 'adult')])
    b = bust(art, Who(t2, g2, hair=HAIR[(g2, 'adult')]), c2, face='happy')
    a = bust(art, Who(t1, g1, hair=HAIR[(g1, 'adult')]), c1, face='happy')
    out += heart_shape(art, 64, 25, 21)
    out.append(tr(b, 54, 40, .68, rot=-4, cx=64, cy=100))
    out.append(tr(a, -18, 40, .68, rot=4, cx=64, cy=100))
    return out


# ---------------------------------------------------------------- families

def family(art, members):
    """A family: the adults behind, the children in front and lower, so that every face shows whole (no child's head
    over a parent's chin), all smiling."""
    adults = [m for m in members if m[1] == 'adult']
    kids = [m for m in members if m[1] == 'child']
    out = []
    na, nk = len(adults), len(kids)
    if na == 2:
        ax, s_a, ay = [38, 90], .56, (10 if nk else 30)
        kx = {0: [], 1: [64], 2: [40, 88]}[nk]
        s_k, ky = (.5, 62) if nk == 2 else (.54, 58)
    else:
        ax, s_a, ay = ([40] if nk else [64]), .62, 16
        kx = {0: [], 1: [94], 2: [78, 103]}[nk]
        s_k, ky = (.48, 62) if nk == 1 else (.42, 70)
    cols = tops([(g, age) for g, age, _ in adults + kids])
    for (g, age, tone), x, col in zip(adults, ax, cols):
        who = Who(tone, g, hair=HAIR[(g, age)])
        out.append(tr(bust(art, who, col, face='happy'), x - 64 * s_a, ay, s_a))
    for (g, age, tone), x, col in zip(kids, kx, cols[na:]):
        who = Who(tone, g, 'child')
        out.append(tr(bust(art, who, col, face='happy'), x - 64 * s_k, ky, s_k))
    return out


@reg('1f46a')
def family_symbol(art, tone, g):
    """👪 family: a man, a woman and a child."""
    return family(art, [('m', 'adult', tone), ('w', 'adult', tone), ('m', 'child', tone)])


# ---------------------------------------------------------------- person-symbol

SIL = dict(hi='#e6eef8', light='#b8c8de', base='#8aa0c0', shade='#6a80a4', deep='#4e6488', bounce='#7a90b4')


def silhouette_pts(bot=128):
    """The outline of a bust in silhouette, built from its own curves: the head's ellipse round from the neck over the
    crown, the neck, the sloping shoulders (smooth: no traced or rounded wobble)."""
    pts = []
    for i in range(23):
        a = math.radians(112 + (428 - 112) * i / 22)
        pts.append((64 + 24 * math.cos(a), 50 + 27 * math.sin(a)))
    pts += [(73, 80), (75, 86), (82, 88.5), (100, 95), (110, 106), (114, 120), (114.5, bot), (13.5, bot), (14, 120), (18, 106),
            (28, 95), (46, 88.5), (53, 86), (55, 80)]
    return [(round(x, 1), round(y, 1)) for x, y in pts]


def silhouette(art, m=SIL, tint='#e8f0ff', bot=128):
    """A bust in silhouette: one smooth shape for the head, the neck and the shoulders."""
    pts = silhouette_pts(bot)
    return vol(art, pts, m, tint, .4, .3, .85, edge=.4, hl=.35, d=smooth_d(pts, True, .9))


@reg('1f464')
def bust_silhouette(art, tone, g):
    """👤 a bust in silhouette."""
    return silhouette(art)


@reg('1f465')
def busts_silhouette(art, tone, g):
    """👥 two busts in silhouette, one behind the other."""
    back = silhouette(art, dict(SIL, base='#7088ae', light='#a0b4d2', shade='#566c94'), bot=170)
    # the rear bust's shoulder curves down inside the tile; the front one is cut only by the bottom (the bust crop)
    return [tr(back, 30, 2, .78), tr(silhouette(art), -8, 22, .86)]


@reg('1f5e3')
def speaking_head(art, tone, g):
    """🗣️ a speaking head: a head in profile facing left in silhouette, the mouth open, sound waves coming out."""
    shapes = (('spoly', ((40, 30), (56, 14), (80, 10), (100, 20), (110, 40), (108, 62), (100, 76), (102, 100), (110, 128), (40, 128),
                         (48, 108), (40, 100), (34, 98), (34, 90), (30, 86), (34, 80), (30, 76), (34, 68), (24, 60), (32, 52), (32, 42))),)
    pts = list(shapes[0][1])
    dark = dict(hi='#b8c4d8', light='#7e8ea8', base='#5a6a86', shade='#46546e', deep='#323e54', bounce='#505e7a')
    out = vol(art, pts, dark, '#c8d4e8', .45, .3, .85, edge=.4, hl=.35, d=smooth_d(pts, True, .8))
    out += pcrease(art, [(34, 78), (40, 79), (44, 78)], 1.6, dark['deep'], .6, soft=False)
    for i, r in enumerate((10, 18, 26)):
        a0, a1 = math.radians(150), math.radians(210)
        pts = [(28 + r * math.cos(a0 + (a1 - a0) * t / 8), 76 + r * math.sin(a0 + (a1 - a0) * t / 8)) for t in range(9)]
        out.append(path(pd(strip(pts, 3.4 - i * .5, .3)), '#5a7ad0'))
    return out


def mitten(art, m, wr, tip, w, grooves=3):
    """A silhouette hand seen from the back, fingers together: one rounded shape from the wrist to the fingertips,
    the finger grooves as faint lines."""
    d = (tip[0] - wr[0], tip[1] - wr[1])
    L = math.hypot(*d)
    u = (d[0] / L, d[1] / L)
    n = (-u[1], u[0])

    def P(a, b):
        return wr[0] + u[0] * a + n[0] * b, wr[1] + u[1] * a + n[1] * b
    pts = [P(0, -w * .45), P(L * .5, -w * .55), P(L * .9, -w * .42), P(L, 0), P(L * .9, w * .42), P(L * .5, w * .55),
           P(0, w * .45)]
    out = vol(art, pts, m, '#ffffff', .38, .3, .85, edge=.35, hl=0)
    for k in range(1, grooves + 1):
        b = -w * .5 + w * k / (grooves + 1)
        out += pcrease(art, [P(L * .5, b), P(L * .92, b * .9)], 1.1, m['deep'], .4, soft=False)
    return out


@reg('1fac2')
def hugging(art, tone, g):
    """🫂 people hugging: two faceless silhouettes (the family of 👤 👥) holding each other close, in two clearly
    different colours. The coral one is in front, seen from BEHIND (its back and shoulders), its head leaning in to
    the blue head; the blue one is behind, facing us over the coral one's shoulder, the heads side by side. The
    coral arm wraps round the blue one on the left, one solid with its body. The blue arm wraps round the coral
    one: its forearm comes out from behind the coral one's right side, round the ribs, onto the back, and ends in a
    flat hand between the shoulder blades (one tapered solid, cut by the coral silhouette's edge where it comes
    out). The coral figure casts a soft shadow on the blue one, the blue arm a soft shadow on the coral back."""
    a = dict(hi='#d6e6fa', light='#8ab2ec', base='#3a7bd5', shade='#2c64b8', deep='#1c468a', bounce='#3470c8')
    b = dict(hi='#ffe6d4', light='#f9b48a', base='#f08a4b', shade='#d86e32', deep='#a24a1a', bounce='#e47c40')
    out = []
    left = (('ell', 46, 42, 17.5, 19.5, 10), ('cap', (49, 58), (51, 74), 8, 9),
            ('spoly', ((4, 128), (6, 98), (16, 80), (38, 72), (60, 76), (70, 92), (72, 128))))
    reg_ = biggest(outline(left, 2.0, .5))
    out += vol(art, list(reg_[0]), a, '#f0f6ff', .38, .28, .85, edge=.4, hl=.3, bs=True)
    # the coral figure: body (seen from behind), the head leaning in, the arm round the blue one and its flat hand
    d = (13 - 30, 87 - 93)
    L = math.hypot(*d)
    u = (d[0] / L, d[1] / L)
    n = (-u[1], u[0])

    def P(p, q):
        return 30 + u[0] * p + n[0] * q, 93 + u[1] * p + n[1] * q
    hand_pts = (P(-3, -5.6), P(L * .5, -6.6), P(L * .9, -5), P(L, 0), P(L * .9, 5), P(L * .5, 6.6), P(-3, 5.6))
    body_b = (('ell', 79, 48, 17.5, 19.5, -18), ('cap', (77, 64), (78, 78), 8, 9),
              ('spoly', ((48, 128), (50, 100), (60, 84), (80, 78), (102, 82), (118, 100), (122, 128))))
    right = body_b + (('limb', ((66, 92), (46, 96), (30, 93)), (8.6, 7.2, 6.2), ((.8, .4), (.6, .3))), ('spoly', hand_pts))
    out += pcrease(art, [(60, 86), (58, 104), (60, 124)], 4.4, a['deep'], .38)
    out += pcrease(art, [(62, 102), (44, 105), (28, 101)], 3.6, a['deep'], .42)
    reg_ = biggest(outline(right, 1.6, .5))
    out += vol(art, list(reg_[0]), b, '#fff4ec', .38, .28, .85, edge=.4, hl=.3, bs=True)
    out += pcrease(art, [(64, 99), (50, 101), (36, 99)], 1.8, b['deep'], .35)
    for k in (-2.2, 0, 2.2):
        out += pcrease(art, [P(L * .5, k), P(L * .92, k * .9)], 1.1, b['deep'], .4, soft=False)
    # the back: a faint spine groove
    out += pcrease(art, [(84, 92), (85, 108), (85, 124)], 1.6, b['deep'], .22)
    # the blue arm round the coral one: out from behind its right side (the part outside the coral silhouette is
    # cut away: the arm comes round the ribs from behind), across the back to the flat hand, fingers up and in
    wr, tip = (95, 96), (80, 86)
    d = (tip[0] - wr[0], tip[1] - wr[1])
    L2 = math.hypot(*d)
    u2 = (d[0] / L2, d[1] / L2)
    n2 = (-u2[1], u2[0])

    def Q(p, q):
        return round(wr[0] + u2[0] * p + n2[0] * q, 1), round(wr[1] + u2[1] * p + n2[1] * q, 1)
    hand2 = (Q(-4, -5.4), Q(L2 * .45, -6.8), Q(L2 * .88, -5.4), Q(L2, -1), Q(L2 * .95, 3.6), Q(L2 * .5, 6.4), Q(-4, 5.4))
    arm2 = (('limb', ((132, 116), (114, 106), wr), (8.2, 7, 5.6), ((.5, .3), (.5, .3))), ('spoly', hand2))
    reg2 = outline_ops(arm2, (), body_b, 1.4, .5)
    out += pcrease(art, [(124, 113), (110, 106), (98, 101), (84, 95)], 4.2, b['deep'], .36)
    for r_ in reg2:
        out += vol(art, list(r_[0]), a, '#f0f6ff', .3, .28, .9, edge=.4, hl=.25, bs=True)
    for k in (-2.2, 0, 2.2):
        out += pcrease(art, [Q(L2 * .5, k), Q(L2 * .9, k * .9)], 1.1, a['deep'], .4, soft=False)
    return out


@reg('1f463')
def footprints(art, tone, g):
    """👣 footprints: two bare footprints, one ahead of the other, the soles and toes pressed in."""
    m = dict(hi='#d8d0c8', light='#b8aca0', base='#8a7c70', shade='#6a5c50', deep='#4a3e34', bounce='#7a6c60')
    out = []
    # a LEFT print (behind, lower left) and a RIGHT print (ahead, upper right): each big toe on the inner side, each
    # sole with the waist of the inner arch and a round heel
    for cx, cy, rot, f in ((44, 80, -8, -1), (84, 44, 8, 1)):
        # f = 1: a right foot (the inner side, with the big toe and the arch, towards -x); f = -1: a left foot (mirrored)
        sole = [(0, -18), (7, -15.5), (9.6, -6), (8.4, 4), (7.2, 13), (5, 20), (0, 23), (-4.6, 20.5), (-5.8, 13), (-3.2, 6),
                (-3.6, -1), (-7.6, -9), (-6.4, -16)]
        toes = ((-5.2, -24.6, 3.9), (.4, -26.6, 2.9), (4.6, -25.4, 2.5), (8, -22.6, 2.1), (10.4, -18.8, 1.8))
        r = math.radians(rot)

        def P(x, y):
            x = -x if f < 0 else x
            return (round(cx + x * math.cos(r) - y * math.sin(r), 1), round(cy + x * math.sin(r) + y * math.cos(r), 1))
        pts = [P(*q) for q in (sole if f > 0 else sole[::-1])]
        out += vol(art, pts, m, '#f0e8e0', .4, .3, .85, edge=.3, hl=.3)
        for tx, ty, tr_ in toes:
            x, y = P(tx, ty)
            out.append(circle(x, y, tr_, art.ball(m, .35, .3, .8)))
    return [tr(out, -16, -15, 1.25)]


FP_S = 4                      # raster pixels per unit of the fingerprint field


def _fp_spline(pts, per=12):
    """An open Catmull-Rom curve through the anchors, as dense points."""
    P = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(per):
            t = k / per
            out.append(tuple(.5 * (2 * p1[j] + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t
                                   + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)))
    out.append(pts[-1])
    return out


def fingertip(n=96, cx=64, cy=65, a=39, b=55):
    """The outline of a fingertip: an upright oval, a little narrower at the top."""
    return [(cx + a * math.sin(2 * math.pi * i / n) * (1 - .13 * math.cos(2 * math.pi * i / n)),
             cy - b * math.cos(2 * math.pi * i / n)) for i in range(n)]


@functools.lru_cache(maxsize=1)
def fingerprint_mask(p=7.0, core=(62, 52), axis=((50, 58), (36, 64), (20, 70), (0, 77)), delta=(86, 94), C=(64, -60),
                     dir3=(.45, 1), lowleft=(-20, 84), disl=(), cuts=(), t0=.2, fade=7.0, iters=6):
    """The ridges of a LOOP fingerprint as a mask (FP_S px per unit).
    The rough field: the loop ridges are the offsets of an axis that runs from the core out to the lower left (they
    come up from the lower left, turn round the core and go back down the same side); under the loop, past the
    delta, the ridges are gentle arcs (circles round C, far above). The seams of that rough field are then healed
    by a few passes of oriented Gabor filters (the classic synthetic-fingerprint method): the orientation is the
    rough one smoothed, so where the three ridge systems meet a natural delta forms. disl = (x, y, ±1): a ridge
    splits in two there (a bifurcation); cuts = (x, y, r): a short gap (two ridge endings). Near the outline the
    ridges thin out to nothing (no hard edge)."""
    S = FP_S
    N = 128 * S
    yy, xx = np.mgrid[0:N, 0:N].astype(np.float32) / S

    def dist_to(poly):
        img = np.full((N, N), 255, np.uint8)
        cv2.polylines(img, [np.int32(np.array(_fp_spline(poly)) * S)], False, 0, 1)
        return cv2.distanceTransform(img, cv2.DIST_L2, cv2.DIST_MASK_PRECISE) / S
    D = dist_to([core] + list(axis))
    R = float(D[int(delta[1] * S), int(delta[0] * S)])
    phb = R + np.hypot(xx - C[0], yy - C[1]) - math.hypot(delta[0] - C[0], delta[1] - C[1])
    reg = np.zeros((N, N), np.uint8)
    L = math.hypot(*dir3)
    far = (delta[0] + dir3[0] / L * 200, delta[1] + dir3[1] / L * 200)
    cv2.fillPoly(reg, [np.int32(np.array([lowleft, delta, far, (-50, 300)]) * S)], 1)
    ph = np.where((reg > 0) & (D > R), phb, D).astype(np.float32)
    ang = 2 * np.pi * ph / p
    for bx, by, sg in disl:
        ang = ang + sg * np.arctan2(yy - by, xx - bx)
    img = np.cos(ang).astype(np.float32)
    gx = cv2.Sobel(ph, cv2.CV_32F, 1, 0, ksize=3)
    gy = cv2.Sobel(ph, cv2.CV_32F, 0, 1, ksize=3)
    a2 = np.arctan2(gy, gx) * 2
    k = int(5 * S * 3) | 1
    c2 = cv2.GaussianBlur(np.cos(a2).astype(np.float32), (k, k), 5 * S)
    s2 = cv2.GaussianBlur(np.sin(a2).astype(np.float32), (k, k), 5 * S)
    th = np.mod(np.arctan2(s2, c2) / 2 + np.pi / 2, np.pi)
    K = 18
    idx = np.round(th / np.pi * K).astype(int) % K
    sig = p * S * .42
    ks = int(sig * 3) | 1
    kernels = []
    for kk in range(K):
        g = cv2.getGaborKernel((ks, ks), sig, kk * np.pi / K + np.pi / 2, p * S, 1.0, 0).astype(np.float32)
        kernels.append(g - g.mean())
    for it in range(iters):
        out = np.zeros_like(img)
        for kk in range(K):
            sel = idx == kk
            if sel.any():
                out[sel] = cv2.filter2D(img, -1, kernels[kk])[sel]
        out /= np.percentile(np.abs(out), 97) + 1e-6
        img = np.clip(out * (1.6 if it < iters - 1 else 1), -1, 1)
    pad = np.zeros((N, N), np.uint8)
    cv2.fillPoly(pad, [np.int32(np.array(fingertip()) * S)], 255)
    de = cv2.distanceTransform(pad, cv2.DIST_L2, 5) / S
    t = t0 + (1 - t0) * np.clip(1 - de / fade, 0, 1) ** 1.5
    m = ((img > t) & (pad > 0)).astype(np.uint8) * 255
    for cx, cy, r in cuts:
        cv2.circle(m, (int(cx * S), int(cy * S)), int(r * S), 0, -1)
    return m


def _fp_paths(m, eps=.28, min_area=1.2):
    """The outlines of a fingerprint mask as one path data (smooth, one decimal)."""
    from sets3d._people_kit import RS, OFF, trace
    big_ = np.zeros(((128 + 2 * OFF) * RS,) * 2, np.uint8)
    o = OFF * RS
    big_[o:o + m.shape[0], o:o + m.shape[1]] = m
    d = ''
    holes = False
    for outer, hs in trace(big_, eps, min_area):
        d += bd(list(outer), fine=True)
        for h in hs:
            d += bd(list(h), fine=True)
            holes = True
    return d, holes


FP_ARGS = dict(core=(64, 54), axis=((52, 60), (40, 68), (26, 78), (8, 90)), delta=(82, 90), lowleft=(-20, 100), C=(64, -20),
               dir3=(.8, 1), t0=0.0, iters=10,
               disl=((44, 42, -1), (68, 30, -1), (50, 94, -1), (88, 62, 1), (34, 74, 1), (66, 104, 1)))


@reg('1fac6')
def fingerprint(art, tone, g):
    """🫆 a fingerprint: the impression of one fingertip, a LOOP pattern (the commonest): fine evenly spaced ridges
    come up from the lower left, turn round a core a little above the middle and go back down the same side; a delta
    on the lower right; gentle arcs under the loop; a few ridge endings and bifurcations; the ridges thin out at the
    fingertip outline. One deep indigo-violet ink, lighter at the top left, each ridge with a faint raised light."""
    m = fingerprint_mask(**FP_ARGS)
    out = [path(smooth_d(fingertip(32), True, 1.0), art.rad([(0, '#efeafc', .55), (.8, '#efeafc', .35), (1, '#efeafc', 0)],
                                                            .45, .4, .6))]
    d, eo = _fp_paths(m)
    ink = art.rad([(0, '#7a5ae6'), (.45, '#4a2cb8'), (.85, '#2e1a8a'), (1, '#2e1a8a', .6)], .5, .5, .62, fx=.3, fy=.25)
    out.append(path(d, ink, evenodd=eo))
    # the raised light: each ridge's top-left edge, thin
    e = cv2.erode(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
    hi = cv2.bitwise_and(e, cv2.bitwise_not(np.roll(np.roll(e, 3, 0), 3, 1)))
    d2, eo2 = _fp_paths(hi, .35, .6)
    if d2:
        out.append(path(d2, art.rad([(0, '#ffffff', .25), (1, '#ffffff', .05)], .5, .5, .62, fx=.3, fy=.25), evenodd=eo2))
    return out


# ---------------------------------------------------------------- the dispatcher

def group_or_none(art, name, units):
    with lod(.6):
        return _group(art, name, units)


def _group(art, name, units):
    codes = [u[0] for u in units]
    tones = [u[1] for u in units]
    if len(units) == 1 and codes[0] in COUPLE:
        g1, g2 = COUPLE[codes[0]]
        p1, p2 = (g1, tones[0]), (g2, tones[0])
        if codes[0] == '1f48f':
            return kiss(art, p1, p2)
        if codes[0] == '1f491':
            return couple(art, p1, p2)
        return holding_hands(art, p1, p2)
    persons = [(PERSON[c][0], PERSON[c][1], t) for c, t in units if c in PERSON]
    if len(persons) < 2:
        return None
    pairs = [(g, t) for g, a, t in persons]
    if '1f91d' in codes:
        return holding_hands(art, pairs[0], pairs[1])
    if '1f48b' in codes:
        return kiss(art, pairs[0], pairs[1])
    if '2764' in codes:
        return couple(art, pairs[0], pairs[1])
    if '1f430' in codes:
        return act.bunny_ears(art, pairs[0][1], pairs[0][0], pairs[1][1])
    if '1faef' in codes:
        return sport.wrestling(art, pairs[0][1], pairs[0][0], pairs[1][1])
    if all(c in PERSON for c in codes):
        return family(art, persons)
    return None
