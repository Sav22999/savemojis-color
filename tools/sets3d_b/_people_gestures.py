"""SavEmojis Color 3D (B) — people: person-gesture (🙍 🙎 🙅 🙆 💁 🙋 🧏 🙇 🤦 🤷), each drawn from its own gesture.

The arms of a bust are part of the body: the shirt and the arms are ONE silhouette (the shoulders flow into the
sleeves), an arm crossing in front of the chest is carved inside it with a soft cast shadow; the hands are the
people hands (_people_hands: one solid each, version A's skin).
"""

from sets3d_b._people_engine import *  # noqa: F401,F403
from sets3d_b._people_engine import SHIRT
from sets3d_b._people_figure import _carve
from sets3d_b._people_hands import hand, tone_step

SINGLE = {}


def reg(*keys):
    def f(fn):
        for k in keys:
            SINGLE[k] = fn
        return fn
    return f


def arm_body(art, who, color, arms, kind='crew', front=()):
    """The shirt with arms: arms = [(points from the shoulder to the wrist, r at the shoulder, r at the wrist)].
    front: indexes of the arms that cross in front of the chest (carved with a soft shadow)."""
    c = cloth(color)
    col = c['base']
    torso = ('spoly', tuple((x, 150 if y > 130 else y) for x, y in SHIRT))
    shapes = [torso] + [('line', tuple(pts), r0, r1) for pts, r0, r1 in arms]
    regs = outline(tuple(shapes), 1.6, .45)
    out = neck(art, who)
    for reg_ in regs:
        out += vol(art, list(reg_[0]), c, lighter(col, .4), .36, .15, .95, edge=.35, hl=.3, bs=True,
                   holes=[list(h) for h in reg_[1]])
    sh = deeper(col, .35)
    if kind == 'crew':
        out += pcrease(art, [(48, 90), (57, 96), (64, 98.5), (71, 96), (80, 90)], 2.4, sh, .45)
    for i in front:
        pts, r0, r1 = arms[i]
        a = outline((('line', tuple(pts), r0, r1),), 1.6, .45)
        out += _carve(art, a, (torso,) + tuple(('line', tuple(p), q0, q1) for j, (p, q0, q1) in enumerate(arms) if j != i),
                      deeper(col, .45), .32, 3.2, 1.4)
    return out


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

@reg('1f645')
def gesturing_no(art, tone, g):
    """🙅 NO: the forearms crossed in a big X in front of the chest, the open hands up at the ends (palms out), a
    firm face."""
    who = who_g(tone, g, {'n': 'person', 'm': 'man', 'w': 'wc'})
    m = who.m
    col = GENDER_CLOTH[who.gender]
    arms = [([(20, 112), (40, 136), (64, 118), (98, 90)], 9.5, 7),      # the left arm, its hand up on the right
            ([(108, 112), (88, 136), (64, 118), (30, 90)], 9.5, 7)]      # the right arm crossing in front
    body_ = arm_body(art, who, col, arms, front=(1,))
    hands = (hand(art, m, 'open', 100, 88, 34, 1.05, spread=.3, deep=.15) +
             hand(art, m, 'open', 28, 88, -34, 1.05, flip=True, spread=.3))
    return [tr(compose(art, who, body_, 'focus') + hands, 4, 0, .94)]


@reg('1f646')
def gesturing_ok(art, tone, g):
    """🙆 OK: both arms raised over the head, bent so that they draw a big O, the hands meeting on top."""
    who = who_g(tone, g, {'n': 'person', 'm': 'man', 'w': 'wb'})
    m = who.m
    col = GENDER_CLOTH[who.gender]
    arms = [([(24, 104), (8, 74), (12, 40), (36, 14), (56, 6)], 9, 6.4),
            ([(104, 104), (120, 74), (116, 40), (92, 14), (72, 6)], 9, 6.4)]
    body_ = arm_body(art, who, col, arms)
    hands = (hand(art, m, 'back', 40, 13, 66, .82, spread=0) + hand(art, m, 'back', 88, 13, -66, .82, flip=True, spread=0, deep=.2))
    return [tr(compose(art, who, body_, 'happy') + hands, 8, 14, .875)]


@reg('1f481')
def tipping_hand(art, tone, g):
    """💁 tipping hand: one hand held up flat beside the shoulder, palm up (as at an information desk), the head a
    little tilted, a knowing smile."""
    who = who_g(tone, g, {'n': 'person', 'm': 'man', 'w': 'wa'})
    m = who.m
    col = GENDER_CLOTH[who.gender]
    arms = [([(102, 108), (120, 126), (116, 90)], 9.5, 7)]
    body_ = arm_body(art, who, col, arms)
    hands = hand(art, m, 'up', 113, 88, -18, 1.35)
    back, hd = head(art, who, 'smile')
    hd = [tr(hd, 0, 0, 1, -8, 64, 92)]
    back = [tr(back, 0, 0, 1, -8, 64, 92)]
    return [tr(back + body_ + hd + hands, -6, 8, .88)]


@reg('1f64b')
def raising_hand(art, tone, g):
    """🙋 raising hand: one arm straight up beside the head, the open palm to the viewer, a happy face."""
    who = who_g(tone, g, {'n': 'person', 'm': 'man', 'w': 'pony'})
    m = who.m
    col = GENDER_CLOTH[who.gender]
    arms = [([(100, 108), (112, 76), (113, 44)], 9.2, 6.6)]
    body_ = arm_body(art, who, col, arms)
    hands = hand(art, m, 'open', 113, 42, 8, 1.15, spread=.6)
    return [tr(compose(art, who, body_, 'joy') + hands, -8, 6, .95)]


@reg('1f9cf')
def deaf(art, tone, g):
    """🧏 deaf person: the index finger pointing to the ear (the sign for deaf), the ear well in view."""
    who = who_g(tone, g, {'n': 'man', 'm': 'man', 'w': 'bun'})
    if (g or 'n') == 'n':
        who = Who(tone, 'n', hair='man')
    m = who.m
    col = GENDER_CLOTH[who.gender]
    arms = [([(104, 112), (124, 126), (110, 98)], 9.5, 7)]
    body_ = arm_body(art, who, col, arms)
    hands = hand(art, m, 'point', 109, 95, 4, 1.1)
    return compose(art, who, body_, 'small') + hands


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
    line of exasperation."""
    who = who_g(tone, g, {'n': 'person', 'm': 'man', 'w': 'wb'})
    m = who.m
    col = GENDER_CLOTH[who.gender]
    arms = [([(104, 110), (110, 128), (86, 98)], 9.5, 7.2)]
    body_ = arm_body(art, who, col, arms)
    back, hd = head(art, who, 'flat', face_skip=('eyes', 'brows'))
    hands = hand(art, m, 'back', 78, 86, -48, 1.32, deep=.45, spread=.5)
    shadow = [ellipse(60, 64, 22, 12, art.fade(m['deep'], .35), rot=-25)]
    return back + body_ + hd + shadow + hands


@reg('1f937')
def shrugging(art, tone, g):
    """🤷 shrugging: the shoulders raised, the forearms out to the sides with the palms up, the brows raised and a
    lopsided half smile: who knows?"""
    who = who_g(tone, g, {'n': 'person', 'm': 'man', 'w': 'wc'})
    m = who.m
    col = GENDER_CLOTH[who.gender]
    arms = [([(28, 100), (22, 126), (6, 110)], 9, 6.8), ([(100, 100), (106, 126), (122, 110)], 9, 6.8)]
    body_ = arm_body(art, who, col, arms)
    hands = hand(art, m, 'up', 118, 108, -26, 1.2) + hand(art, m, 'up', 10, 108, 26, 1.2, flip=True)
    return [tr(compose(art, who, body_, ('open', 'up', 'flat'), dy=-3) + hands, 13, 10, .8)]
