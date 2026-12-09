"""SavEmojis Color 3D (B) — people: family (holding hands, kiss, couple with heart, families) and person-symbol
(speaking head, busts in silhouette, people hugging, family, footprints, fingerprint), plus the two-tone sequences of
bunny ears and wrestling.

`group_or_none(art, name, units)` draws every sequence made of more than one person, each person with their own skin
tone (taken from the sequence, never drawn by hand)."""

import math

from sets3d._people_figure import *  # noqa: F401,F403
from sets3d._people_kit import lod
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
KID_TOP = {'n': '#ffb43a', 'm': '#4ac0e6', 'w': '#ff79a6'}


def reg(*keys):
    def f(fn):
        for k in keys:
            SINGLE[k] = fn
        return fn
    return f


def heart_shape(art, cx, cy, s, color='#f0384a'):
    return vol(art, heart_pts(cx, cy, s), ramp(color), '#ffb0b8', .36, .28, .8, edge=.3, hl=.45)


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
    for (g, tone), cx, side in ((p1, 38, -1), (p2, 90, 1)):
        who = Who(tone, g, hair=HAIR[(g, 'adult')])
        out += figure(art, who, hand_pose(cx, side, g), fit=False, top=TOP[g], bottom='#3b5a8c')
    return fit_top(out, -3.5, base=119)


# ---------------------------------------------------------------- kiss, couple with heart

def side_bust(art, who, turn, face, color):
    back, hd = head(art, who, face, turn=turn)
    return back + body(art, who, color, 'crew') + hd


def kiss(art, p1, p2):
    """💏 two people leaning in to kiss, seen as busts turned toward each other, a small red heart above."""
    out = []
    (g1, t1), (g2, t2) = p1, p2
    a = side_bust(art, Who(t1, g1, hair=HAIR[(g1, 'adult')]), .9, 'kiss', TOP[g1])
    b = side_bust(art, Who(t2, g2, hair=HAIR[(g2, 'adult')]), -.9, 'kiss', TOP[g2])
    out.append(tr(b, 50, 30, .72, rot=-8, cx=64, cy=100))
    out.append(tr(a, -14, 30, .72, rot=8, cx=64, cy=100))
    out += heart_shape(art, 64, 18, 16)
    return out


def couple(art, p1, p2):
    """💑 a couple side by side, smiling, a big red heart above between them."""
    out = []
    (g1, t1), (g2, t2) = p1, p2
    b = bust(art, Who(t2, g2, hair=HAIR[(g2, 'adult')]), TOP[g2], face='happy')
    a = bust(art, Who(t1, g1, hair=HAIR[(g1, 'adult')]), TOP[g1], face='happy')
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
        kx = {0: [], 1: [94], 2: [82, 108]}[nk]
        s_k, ky = (.48, 62) if nk == 1 else (.42, 70)
    for (g, age, tone), x in zip(adults, ax):
        who = Who(tone, g, hair=HAIR[(g, age)])
        out.append(tr(bust(art, who, TOP[g], face='happy'), x - 64 * s_a, ay, s_a))
    for (g, age, tone), x in zip(kids, kx):
        who = Who(tone, g, 'child')
        out.append(tr(bust(art, who, KID_TOP[g], face='happy'), x - 64 * s_k, ky, s_k))
    return out


@reg('1f46a')
def family_symbol(art, tone, g):
    """👪 family: a man, a woman and a child."""
    return family(art, [('m', 'adult', tone), ('w', 'adult', tone), ('m', 'child', tone)])


# ---------------------------------------------------------------- person-symbol

SIL = dict(hi='#e6eef8', light='#b8c8de', base='#8aa0c0', shade='#6a80a4', deep='#4e6488', bounce='#7a90b4')


def silhouette(art, m=SIL, tint='#e8f0ff'):
    """A bust in silhouette: one smooth shape for the head, the neck and the shoulders."""
    shapes = (('ell', 64, 50, 24, 27, 0), ('spoly', ((54, 70), (74, 70), (76, 88), (52, 88))),
              ('spoly', ((14, 128), (16, 110), (28, 96), (48, 88), (64, 87), (80, 88), (100, 96), (112, 110), (114, 128))))
    reg_ = biggest(outline(shapes, 2.0, .5))
    return vol(art, list(reg_[0]), m, tint, .4, .3, .85, edge=.4, hl=.35, bs=True)


@reg('1f464')
def bust_silhouette(art, tone, g):
    """👤 a bust in silhouette."""
    return silhouette(art)


@reg('1f465')
def busts_silhouette(art, tone, g):
    """👥 two busts in silhouette, one behind the other."""
    back = silhouette(art, dict(SIL, base='#7088ae', light='#a0b4d2', shade='#566c94'))
    return [tr(back, 34, 0, .82), tr(silhouette(art), -6, 20, .86)]


@reg('1f5e3')
def speaking_head(art, tone, g):
    """🗣️ a speaking head: a head in profile facing left in silhouette, the mouth open, sound waves coming out."""
    shapes = (('spoly', ((40, 30), (56, 14), (80, 10), (100, 20), (110, 40), (108, 62), (100, 76), (102, 100), (110, 128), (40, 128),
                         (48, 108), (40, 100), (34, 98), (34, 90), (30, 86), (34, 80), (30, 76), (34, 68), (24, 60), (32, 52), (32, 42))),)
    reg_ = biggest(outline(shapes, 2.2, .5))
    out = vol(art, list(reg_[0]), SIL, '#e8f0ff', .45, .3, .85, edge=.4, hl=.35, bs=True)
    out += pcrease(art, [(34, 78), (40, 79), (44, 78)], 1.6, SIL['deep'], .6, soft=False)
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
    """🫂 people hugging: two faceless silhouettes (the family of 👤 👥) holding each other close, the heads leaning
    together, in two clearly different colours: a clear blue one behind, a warm coral one in front. The front one's
    arm wraps round the other's back, one solid with its body, the hand flat on the back; the blue one's hand comes
    over the coral one's shoulder from behind. The front figure casts a soft shadow on the one behind."""
    a = dict(hi='#d6e6fa', light='#8ab2ec', base='#3a7bd5', shade='#2c64b8', deep='#1c468a', bounce='#3470c8')
    b = dict(hi='#ffe6d4', light='#f9b48a', base='#f08a4b', shade='#d86e32', deep='#a24a1a', bounce='#e47c40')
    out = []
    left = (('ell', 47, 44, 18, 20, 14), ('cap', (50, 60), (52, 74), 8, 9),
            ('spoly', ((6, 128), (8, 98), (18, 80), (40, 72), (62, 76), (72, 92), (74, 128))))
    reg_ = biggest(outline(left, 2.0, .5))
    out += vol(art, list(reg_[0]), a, '#f0f6ff', .38, .28, .85, edge=.4, hl=.3, bs=True)
    # the coral figure: body, head, the arm round the blue one's back and its flat hand, ONE silhouette
    d = (13 - 30, 87 - 93)
    L = math.hypot(*d)
    u = (d[0] / L, d[1] / L)
    n = (-u[1], u[0])

    def P(p, q):
        return 30 + u[0] * p + n[0] * q, 93 + u[1] * p + n[1] * q
    hand_pts = (P(-3, -5.6), P(L * .5, -6.6), P(L * .9, -5), P(L, 0), P(L * .9, 5), P(L * .5, 6.6), P(-3, 5.6))
    right = (('ell', 81, 48, 18, 20, -14), ('cap', (78, 64), (78, 78), 8, 9),
             ('spoly', ((50, 128), (52, 100), (62, 84), (80, 78), (102, 82), (116, 100), (120, 128))),
             ('limb', ((66, 92), (46, 96), (30, 93)), (8.6, 7.2, 6.2), ((.8, .4), (.6, .3))),
             ('spoly', hand_pts))
    # its soft shadow on the blue figure: along the body's edge and under the arm
    out += pcrease(art, [(60, 86), (58, 104), (60, 124)], 4.4, a['deep'], .38)
    out += pcrease(art, [(62, 102), (44, 105), (28, 101)], 3.6, a['deep'], .42)
    reg_ = biggest(outline(right, 1.6, .5))
    out += vol(art, list(reg_[0]), b, '#fff4ec', .38, .28, .85, edge=.4, hl=.3, bs=True)
    out += pcrease(art, [(64, 99), (50, 101), (36, 99)], 1.8, b['deep'], .35)
    for k in (-2.2, 0, 2.2):
        out += pcrease(art, [P(L * .5, k), P(L * .92, k * .9)], 1.1, b['deep'], .4, soft=False)
    out += mitten(art, a, (108, 74), (101, 94), 13)
    return out


@reg('1f463')
def footprints(art, tone, g):
    """👣 footprints: two bare footprints, one ahead of the other, the soles and toes pressed in."""
    m = dict(hi='#d8d0c8', light='#b8aca0', base='#8a7c70', shade='#6a5c50', deep='#4a3e34', bounce='#7a6c60')
    out = []
    for cx, cy, rot in ((46, 78, -10), (84, 46, 8)):
        sole = [(0, -18), (8, -14), (10, 0), (8, 14), (4, 22), (-4, 22), (-8, 12), (-6, 0), (-8, -12)]
        r = math.radians(rot)

        def P(x, y):
            return (cx + x * math.cos(r) - y * math.sin(r), cy + x * math.sin(r) + y * math.cos(r))
        out += vol(art, [P(*q) for q in sole], m, '#f0e8e0', .4, .3, .85, edge=.3, hl=.3)
        for i, (tx, ty, tr_) in enumerate(((-6, -26, 3.6), (0, -28, 3), (5, -27, 2.6), (9, -24, 2.2), (12, -20, 1.9))):
            x, y = P(tx, ty)
            out.append(circle(x, y, tr_, art.ball(m, .35, .3, .8)))
    return out


@reg('1fac6')
def fingerprint(art, tone, g):
    """🫆 a fingerprint: concentric looping ridges in a rounded oval, like an ink print."""
    out = [path(cd(ellipse_pts(64, 64, 40, 50, 28)), art.ball(ramp('#e8e0f6'), .38, .3, .85))]
    col = '#6a4ac0'
    for i in range(7):
        rx, ry = 6 + i * 5, 8 + i * 6
        pts = []
        gap = .45 - i * .03
        for t in range(25):
            a = math.pi / 2 + gap + (2 * math.pi - 2 * gap) * t / 24
            pts.append((64 + rx * math.cos(a), 66 + ry * math.sin(a) * (1 if math.sin(a) < 0 else .8)))
        out.append(path(pd(strip(pts, 2.6, .25)), col, .9))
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
