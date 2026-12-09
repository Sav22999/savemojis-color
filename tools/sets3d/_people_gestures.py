"""SavEmojis Color 3D (B) — people: person-gesture (🙍 🙎 🙅 🙆 💁 🙋 🧏 🙇 🤦 🤷), each drawn from its own gesture.

The arms of a bust are part of the body: the shirt and the arms are ONE silhouette (the shoulders flow into the
sleeves), an arm crossing in front of the chest is carved inside it with a soft cast shadow; the hands are the
people hands (_people_hands: one solid each, version A's skin).
"""

import math

from sets3d._people_engine import *  # noqa: F401,F403
from sets3d._people_engine import SHIRT
from sets3d._people_figure import _carve, arm_marks
from sets3d._people_hands import hand, tone_step

SINGLE = {}


def reg(*keys):
    def f(fn):
        for k in keys:
            SINGLE[k] = fn
        return fn
    return f


def arm_widths(pts, r0, r1):
    """The radius at every joint of a bust arm: a full rounded shoulder, an eased taper to the wrist."""
    n = len(pts)
    ws = [r0 + (r1 - r0) * (i / (n - 1)) ** .8 for i in range(n)]
    ws[0] = r0 * 1.1
    return tuple(round(w, 2) for w in ws)


def arm_limb(pts, r0, r1):
    n = len(pts)
    bul = tuple((.9, .4) if i == 0 else (.6, .3) for i in range(n - 1))
    return ('limb', tuple(pts), arm_widths(pts, r0, r1), bul)


def arm_body(art, who, color, arms, kind='crew', front=()):
    """The shirt with arms, ONE silhouette: arms = [(points from the shoulder to the wrist, r at the shoulder, r at the
    wrist)], each an organic limb (a rounded shoulder cap growing out of the torso, soft bends, a taper to the wrist)
    in the shirt's own fabric. Every arm reads against the chest by carved shading (a soft fold along its inner edge, a
    fold in the elbow); front: indexes of the arms that cross in front of the chest (a soft cast shadow)."""
    c = cloth(color)
    col = c['base']
    t_pts = [(x, 150 if y > 130 else y) for x, y in SHIRT]
    torso = ('spoly', tuple(t_pts))
    limbs = [arm_limb(pts, r0, r1) for pts, r0, r1 in arms]
    regs = outline(tuple([torso] + limbs), 1.6, .45)
    out = neck(art, who)
    for reg_ in regs:
        out += vol(art, list(reg_[0]), c, lighter(col, .4), .36, .15, .95, edge=.35, hl=.3, bs=True,
                   holes=[list(h) for h in reg_[1]])
    sh = deeper(col, .35)
    if kind == 'crew':
        out += pcrease(art, [(48, 90), (57, 96), (64, 98.5), (71, 96), (80, 90)], 2.4, sh, .45)
    tp = smooth_pts(t_pts, 4)
    for i, (pts, r0, r1) in enumerate(arms):
        if i in front:
            continue
        L = limbs[i]
        out += arm_marks(art, L[1], L[2], L[3], tp, deeper(col, .5), .4, 2.6, t0=.18)
    for i in front:
        a = outline((limbs[i],), 1.6, .45)
        out += _carve(art, a, (torso,) + tuple(L for j, L in enumerate(limbs) if j != i), deeper(col, .45), .32, 3.2, 1.4)
    return out


def cuff(art, color, end, prev, r):
    """The end of a sleeve over a bare wrist: a soft fabric rim across the arm."""
    c = cloth(color)
    a = math.degrees(math.atan2(end[1] - prev[1], end[0] - prev[0]))
    return vol(art, ellipse_pts(end[0], end[1], 2.6, r + .6, 16, a), c, lighter(c['base'], .3), .4, .3, .9, edge=.15, hl=0)


def who_g(tone, g, styles):
    g = g or 'n'
    return Who(tone, g, hair=styles[g])


def compose(art, who, body_parts, face='smile', front=(), behind=(), on_head=(), extra_face=(), dx=0, dy=0, s=1.0):
    back, hd = head(art, who, face, extra_face=extra_face)
    parts = list(behind) + back + body_parts + hd + list(on_head) + list(front)
    if dx or dy or s != 1:
        return [tr(parts, dx, dy, s)]
    return parts


# ---------------------------------------------------------------- 🙍 🙎: the face says it

@reg('1f64d')
def frowning(art, tone, g):
    """🙍 a person frowning: the brows drawn together and down, the corners of the mouth down."""
    who = who_g(tone, g, {'n': 'person', 'm': 'man', 'w': 'wb'})
    return bust(art, who, GENDER_CLOTH[who.gender], face='frown')


@reg('1f64e')
def pouting(art, tone, g):
    """🙎 a person pouting: lowered brows, the lips pushed out in a small sulky pout."""
    who = who_g(tone, g, {'n': 'person', 'm': 'man', 'w': 'wa'})
    return bust(art, who, GENDER_CLOTH[who.gender], face='pout')


# ---------------------------------------------------------------- arms and hands

def limb(art, m, a, b, r0, r1, tint=None):
    """A forearm (or any limb) as one soft volume from a to b."""
    reg_ = biggest(outline((('cap', a, b, r0, r1),), 1.0, .4))
    return vol(art, list(reg_[0]), m, tint or lighter(m['light'], .3), .4, .25, .85, edge=.35, hl=0, bs=True)


def limb_shadow(art, a, b, r, color, op=.35):
    """The soft shadow a limb casts on what lies under it: a crease along its lower edge."""
    d = (b[0] - a[0], b[1] - a[1])
    L = math.hypot(*d) or 1
    n = (-d[1] / L, d[0] / L)
    if n[1] < 0:
        n = (-n[0], -n[1])
    k = r + 1.2
    return pcrease(art, [(a[0] + n[0] * k, a[1] + n[1] * k), ((a[0] + b[0]) / 2 + n[0] * k, (a[1] + b[1]) / 2 + n[1] * k),
                         (b[0] + n[0] * k, b[1] + n[1] * k)], 4.2, color, op)


@reg('1f645')
def gesturing_no(art, tone, g):
    """🙅 NO: the forearms crossed in a big X in front of the chest, the open hands up at their ends (palms out), a
    firm face. Short sleeves: each bare forearm and its hand are ONE solid coming out of the sleeve at the elbow."""
    who = who_g(tone, g, {'n': 'person', 'm': 'man', 'w': 'wc'})
    m = who.m
    col = GENDER_CLOTH[who.gender]
    # the upper arms hang from the shoulders inside the short sleeves down to the elbows, low at the sides
    arms = [([(24, 104), (29, 128)], 10, 8.6), ([(104, 104), (99, 128)], 10, 8.6)]
    body_ = arm_body(art, who, col, arms)
    cuffs = cuff(art, col, (29, 127), (24, 104), 8.6) + cuff(art, col, (99, 127), (104, 104), 8.6)
    el_l, wr_l = (27, 142), (92, 96)
    el_r, wr_r = (101, 142), (36, 96)
    # the left forearm under, the right one over it casting its soft shadow
    under = hand(art, m, 'open', *wr_l, 24, 1.0, spread=.35, arm=([el_l], 7.2, 5.8))
    d = (wr_r[0] - el_r[0], wr_r[1] - el_r[1])
    L = math.hypot(*d)
    nx, ny = -d[1] / L, d[0] / L
    if ny < 0:
        nx, ny = -nx, -ny
    shadow = pcrease(art, [(el_r[0] + d[0] * t + nx * 7.4, el_r[1] + d[1] * t + ny * 7.4) for t in (.3, .5, .72)], 3.2, m['deep'], .38)
    over = hand(art, m, 'open', *wr_r, -24, 1.0, flip=True, spread=.35, deep=.08, arm=([el_r], 7.2, 5.8))
    return [tr(compose(art, who, body_ + cuffs, 'focus') + under + shadow + over, 4, 2, .94)]


@reg('1f646')
def gesturing_ok(art, tone, g):
    """🙆 OK: both arms raised over the head in a big round O, the elbows out, the hands meeting on top, fingertips
    together. Each arm is one organic limb out of the shoulder, curving without a corner."""
    who = who_g(tone, g, {'n': 'person', 'm': 'man', 'w': 'wb'})
    m = who.m
    col = GENDER_CLOTH[who.gender]
    arms = [([(26, 106), (12, 82), (9, 56), (16, 32), (30, 16), (44, 9)], 10, 6.4),
            ([(102, 106), (116, 82), (119, 56), (112, 32), (98, 16), (84, 9)], 10, 6.4)]
    body_ = arm_body(art, who, col, arms)
    # the hands: the backs seen, fingers together, pointing to each other, the fingertips touching over the head
    hands = (hand(art, m, 'back', 47, 9, 98, .84, spread=0, arm=([(40, 10)], 5.6, 5.2)) +
             hand(art, m, 'back', 81, 9, -98, .84, flip=True, spread=0, deep=.12, arm=([(88, 10)], 5.6, 5.2)))
    return [tr(compose(art, who, body_, 'happy') + hands, 8, 16, .86)]


@reg('1f481')
def tipping_hand(art, tone, g):
    """💁 tipping hand: one hand held up flat beside the shoulder, palm up (as at an information desk), the head a
    little tilted, a knowing smile. The arm bends at the elbow out of the shoulder, the bare wrist flows into the
    hand."""
    who = who_g(tone, g, {'n': 'person', 'm': 'man', 'w': 'wa'})
    m = who.m
    col = GENDER_CLOTH[who.gender]
    arms = [([(100, 106), (118, 124), (114, 98)], 9.8, 7)]
    body_ = arm_body(art, who, col, arms)
    # the hand under the sleeve's end: the bare wrist comes out of the cuff
    hands = hand(art, m, 'up', 106, 90, -18, 1.45, arm=([(115, 102)], 6.2, 5.6))
    back, hd = head(art, who, 'smile')
    hd = [tr(hd, 0, 0, 1, -8, 64, 92)]
    back = [tr(back, 0, 0, 1, -8, 64, 92)]
    return [tr(back + hands + body_ + hd, -2, 10, .86)]


@reg('1f64b')
def raising_hand(art, tone, g):
    """🙋 raising hand: one arm up beside the head (out of the shoulder, a soft bend at the elbow, slimmer at the
    wrist), the open palm to the viewer, a happy face."""
    who = who_g(tone, g, {'n': 'person', 'm': 'man', 'w': 'pony'})
    m = who.m
    col = GENDER_CLOTH[who.gender]
    arms = [([(98, 106), (114, 80), (113, 54)], 9.8, 6.6)]
    body_ = arm_body(art, who, col, arms)
    # the hand under the sleeve's end: the bare wrist comes out of the cuff
    hands = hand(art, m, 'open', 112, 44, 4, 1.32, spread=.6, arm=([(113, 56)], 5.8, 5.4))
    return [tr(compose(art, who, body_, 'joy', behind=hands), -8, 8, .94)]


@reg('1f9cf')
def deaf(art, tone, g):
    """🧏 deaf person: the index finger pointing to the ear (the sign for deaf), the ear well in view."""
    who = who_g(tone, g, {'n': 'man', 'm': 'man', 'w': 'bun'})
    if (g or 'n') == 'n':
        who = Who(tone, 'n', hair='man')
    m = who.m
    col = GENDER_CLOTH[who.gender]
    # a short sleeve: the bare forearm rises from the elbow (low at the side) to the hand, one solid; the index
    # finger leans in to touch the ear
    arms = [([(102, 110), (118, 132)], 9.8, 8.6)]
    body_ = arm_body(art, who, col, arms)
    hands = hand(art, m, 'point', 115, 88, -25, 1.05, arm=([(120, 136)], 7.4, 5.8))
    return [tr(compose(art, who, body_, 'small') + hands, 2, 2, .97)]


@reg('1f647')
def bowing(art, tone, g):
    """🙇 bowing: the head bowed deeply towards the viewer, so we see the top of the head and the closed eyes, the
    shoulders rounded forward."""
    who = who_g(tone, g, {'n': 'person', 'm': 'man', 'w': 'bun'})
    m = who.m
    col = GENDER_CLOTH[who.gender]
    body_ = body(art, who, col, 'crew')
    back, hd = head(art, who, 'serene', face_skip=('brows', 'mouth', 'blush'))
    # the head bowed: lowered and foreshortened (squashed), the crown of the hair towards us
    t = 'translate(0 22) translate(64 60) scale(1 .78) translate(-64 -60)'
    hd = [group(hd, t)]
    back = [group(back, t)]
    crown = hair_crown(art, who)
    return back + body_ + hd + [group(crown, t)]


def hair_crown(art, who):
    """The crown of the head seen from above (bowing): the hair covers the head down to the brows."""
    hm = who.hm
    pts = [(35, 58), (34, 42), (40, 28), (52, 19), (64, 17), (76, 19), (88, 28), (94, 42), (93, 58), (87, 50), (78, 46), (64, 45),
           (50, 46), (41, 50)]
    out = vol(art, pts, hm, lighter(hm['light'], .35), .4, .25, .85, edge=.35, hl=.35)
    out += pcrease(art, [(64, 21), (63, 32), (64, 43)], 2.4, hm['deep'], .6)
    out += pcrease(art, [(56, 22), (46, 30), (40, 44)], 1.6, hm['deep'], .4) + pcrease(art, [(72, 22), (82, 30), (88, 44)], 1.6, hm['deep'], .4)
    return out


@reg('1f926')
def facepalming(art, tone, g):
    """🤦 facepalm: the palm pressed on the forehead and the eyes, the fingers spread over the brow, the mouth a flat
    line of exasperation; the arm comes up from the shoulder, the wrist out of the cuff."""
    who = who_g(tone, g, {'n': 'person', 'm': 'man', 'w': 'wb'})
    m = who.m
    col = GENDER_CLOTH[who.gender]
    # a short sleeve: the bare forearm rises from the elbow (low at the side) to the hand on the face, one solid
    arms = [([(102, 110), (112, 134)], 9.8, 8.6)]
    body_ = arm_body(art, who, col, arms)
    back, hd = head(art, who, 'flat', face_skip=('eyes', 'brows'))
    hands = hand(art, m, 'back', 78, 86, -48, 1.32, deep=.45, spread=.5, arm=([(110, 138)], 8.2, 6.6))
    shadow = [ellipse(60, 64, 22, 12, art.fade(m['deep'], .35), rot=-25)]
    return back + body_ + hd + shadow + hands


@reg('1f937')
def shrugging(art, tone, g):
    """🤷 shrugging: the shoulders raised, the upper arms close to the body in short sleeves, the bare forearms out
    to the sides with the palms up (each forearm and its hand one solid out of the sleeve), the brows raised and a
    lopsided half smile: who knows?"""
    who = who_g(tone, g, {'n': 'person', 'm': 'man', 'w': 'wc'})
    m = who.m
    col = GENDER_CLOTH[who.gender]
    # the upper arms in the sleeves, out from the raised shoulders down to the elbows at the sides
    arms = [([(32, 100), (16, 122)], 9.8, 8.4), ([(96, 100), (112, 122)], 9.8, 8.4)]
    body_ = arm_body(art, who, col, arms)
    cuffs = cuff(art, col, (17, 121), (32, 100), 8.4) + cuff(art, col, (111, 121), (96, 100), 8.4)
    # the forearms rise out to the sides from the elbows, the palms up at their ends
    hands = (hand(art, m, 'up', 118, 102, -40, 1.0, arm=([(111, 123)], 7, 5.4)) +
             hand(art, m, 'up', 10, 102, 40, 1.0, flip=True, arm=([(17, 123)], 7, 5.4)))
    return [tr(compose(art, who, body_ + cuffs, ('open', 'up', 'flat'), dy=-3) + hands, 13, 12, .8)]
