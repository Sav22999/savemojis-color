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
    # the blue one's upper arm, behind the coral head and neck (it comes out over the far shoulder below)
    up = biggest(outline((('limb', ((80, 56), (92, 62), (100, 67)), (7, 6.8, 6.6), ((.5, .3), (.5, .3))),), 1.4, .5))
    out += vol(art, list(up[0]), a, '#f0f6ff', .38, .28, .85, edge=.4, hl=0, bs=True)
    reg_ = biggest(outline(right, 1.6, .5))
    out += vol(art, list(reg_[0]), b, '#fff4ec', .38, .28, .85, edge=.4, hl=.3, bs=True)
    out += pcrease(art, [(64, 99), (50, 101), (36, 99)], 1.8, b['deep'], .35)
    for k in (-2.2, 0, 2.2):
        out += pcrease(art, [P(L * .5, k), P(L * .92, k * .9)], 1.1, b['deep'], .4, soft=False)
    # the blue one's arm comes from behind the coral head over the far shoulder, the forearm and the rounded hand
    # resting on the back: ONE solid (no loose mitten)
    wr, tip = (108, 79), (103, 98)
    d = (tip[0] - wr[0], tip[1] - wr[1])
    L2 = math.hypot(*d)
    u2 = (d[0] / L2, d[1] / L2)
    n2 = (-u2[1], u2[0])

    def Q(p, q):
        return round(wr[0] + u2[0] * p + n2[0] * q, 1), round(wr[1] + u2[1] * p + n2[1] * q, 1)
    hand2 = (Q(-3, -5.4), Q(L2 * .5, -6.4), Q(L2 * .9, -4.8), Q(L2, 0), Q(L2 * .9, 4.8), Q(L2 * .5, 6.4), Q(-3, 5.4))
    arm2 = (('limb', ((94, 64), (102, 68), wr), (6.6, 6.2, 5.6), ((.5, .3), (.5, .3))), ('spoly', hand2))
    out += pcrease(art, [(96, 76), (110, 84), (110, 100)], 4, b['deep'], .38)
    reg_ = biggest(outline(arm2, 1.4, .5))
    out += vol(art, list(reg_[0]), a, '#f0f6ff', .38, .28, .85, edge=.4, hl=.25, bs=True)
    for k in (-2, 0, 2):
        out += pcrease(art, [Q(L2 * .5, k), Q(L2 * .92, k * .9)], 1.1, a['deep'], .4, soft=False)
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


@reg('1fac6')
def fingerprint(art, tone, g):
    """🫆 a fingerprint: a fingertip-shaped pad and its ridges in a loop pattern: a small core, open U-shaped ridges
    round it, the outer ones broken here and there, strong and thick enough to read at 20 px."""
    pad = [(64, 10), (88, 16), (102, 36), (104, 64), (98, 92), (84, 112), (64, 120), (44, 112), (30, 92), (24, 64), (26, 36), (40, 16)]
    out = [contact_shadow(art, 64, 122, 34, 3.4, .18)]
    out += vol(art, pad, ramp('#cbbcf2'), '#f4efff', .38, .28, .85, edge=.4, hl=.35, d=smooth_d(pad, True, 1.0))
    col = '#4a2eb0'
    cx, cy = 64, 58
    # (rx, ry, leg length, gaps as (from, to) in 0..1 along the ridge)
    ridges = [(5, 6, 9, ()), (10.5, 12, 14, ()), (16, 18, 20, ((.12, .2),)), (21.5, 24, 26, ((.7, .78),)),
              (27, 30, 30, ((.3, .36), (.9, .95))), (32.5, 36, 31, ((.55, .61),))]
    for rx, ry, leg, gaps in ridges:
        line = [(cx - rx, cy + leg)]
        for t in range(13):
            a = math.pi + math.pi * t / 12
            line.append((cx + rx * math.cos(a), cy + ry * .9 * math.sin(a)))
        line.append((cx + rx, cy + leg * .85))
        pts = smooth_pts(line, 6, closed=False)
        n = len(pts)
        cuts = [0] + [int(n * g) for gp in gaps for g in gp] + [n]
        for i in range(0, len(cuts), 2):
            seg = pts[cuts[i]:cuts[i + 1]]
            if len(seg) > 3:
                out.append(path(pd(strip(seg, 3.6, .25)), col, .92))
    # the lower ridges arch across the pad under the loop
    for y0, w, gap in ((98, 31, (.62, .7)), (106, 25, None), (113, 15, (.3, .4))):
        pts = smooth_pts([(64 - w, y0 + 2), (64 - w * .5, y0 - 2.4), (64, y0 - 3.4), (64 + w * .5, y0 - 2.4), (64 + w, y0 + 2)], 6,
                         closed=False)
        n = len(pts)
        segs = [pts] if not gap else [pts[:int(n * gap[0])], pts[int(n * gap[1]):]]
        for seg in segs:
            if len(seg) > 3:
                out.append(path(pd(strip(seg, 3.4, .25)), col, .92))
    # the core: a short hooked ridge in the middle
    out.append(path(pd(strip(smooth_pts([(61, 66), (61, 58), (64, 55), (67, 58), (67, 63)], 6, closed=False), 3.4, .3)), col, .92))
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
