"""SavEmojis Color 3D (B) — people: person-sport and person-resting, each in the sport's real pose with its real
gear (fencing mask and foil, jockey's silks, skis and poles, the board, golf club, surfboard, rowing boat, swimming
cap and goggles, basketball, barbell, bicycles, cartwheel, wrestling, water polo, handball, juggling; the lotus
position, the bath, the bed)."""

import math

from sets3d._people_figure import *  # noqa: F401,F403
from sets3d._people_engine import Who, bust, head, HAIRS, hair_mass
from sets3d._people_hats import *  # noqa: F401,F403
from sets3d._people_props import METAL, DARK, WOOD, GOLD_M
from sets3d._people_activity import wheel, who_of, TOPS
from sets3d._people_hands import hand, tone_step

SINGLE = {}


def reg(*keys):
    def f(fn):
        for k in keys:
            SINGLE[k] = fn
        return fn
    return f


def helmet(art, color, y=36, visor=None):
    """A rounded sports helmet over the skull (head frame), with a short peak."""
    c = ramp(color)
    pts = [(28, y + 14), (28, y - 6), (36, y - 20), (52, y - 28), (64, y - 29), (78, y - 27), (92, y - 18), (100, y - 4), (100, y + 14),
           (90, y + 6), (64, y + 2), (38, y + 6)]
    out = [shade_on_head(art, y + 8, 32, .3)]
    out += vol(art, pts, c, lighter(color, .45), .36, .25, .85, edge=.35, hl=.4)
    out += pcrease(art, [(64, y - 28), (64, y - 10), (64, y + 1)], 2.4, lighter(color, .5), .5, soft=False)
    if visor:
        out += vol(art, [(26, y + 10), (64, y + 4), (102, y + 10), (104, y + 16), (64, y + 11), (24, y + 16)], ramp(visor), '#ffffff',
                   .4, .3, .9, edge=.3, hl=.2)
    return out


def cap_swim(art, color='#e2343a', y=38):
    c = ramp(color)
    pts = [(30, y + 10), (30, y - 8), (40, y - 22), (64, y - 29), (88, y - 22), (98, y - 8), (98, y + 10), (64, y + 2)]
    return vol(art, pts, c, lighter(color, .5), .36, .25, .85, edge=.35, hl=.5)


def goggles(art, y=58, color='#2a8ad6'):
    out = [path(pd(strip([(28, y - 1), (100, y - 1)], 3.2, .02)), '#22262f')]
    for x in (52.5, 75.5):
        out.append(ellipse(x, y, 8, 6.4, '#22262f'))
        out.append(ellipse(x, y, 6.4, 5, art.ball(ramp(color), .35, .3, .8)))
        out.append(ellipse(x - 2, y - 2, 2, 1.2, WHITE, .7, rot=-25))
    return out


def ski_goggles(art, y=50, color='#ffb020'):
    """Ski goggles: one wide curved lens in a dark frame across both eyes, on a broad strap round the helmet."""
    out = [path(pd(strip([(26, y + 1), (102, y + 1)], 5, .02)), '#2a2d36')]
    frame = [(36, y - 7), (64, y - 9), (92, y - 7), (96, y + 2), (90, y + 9), (72, y + 9), (64, y + 5), (56, y + 9), (38, y + 9), (32, y + 2)]
    out.append(path(cd(frame, k=.7), '#22262f'))
    lens = [(39, y - 4.6), (64, y - 6.4), (89, y - 4.6), (92, y + 2), (88, y + 6.4), (73, y + 6.4), (64, y + 2.6), (55, y + 6.4),
            (40, y + 6.4), (36, y + 2)]
    out.append(path(cd(lens, k=.7), art.lin([(0, lighter(color, .4)), (.5, color), (1, deeper(color, .35))], 0, 0, 0, 1)))
    out.append(path(pd([(44, y - 3), (58, y - 4.4), (52, y + 1), (42, y + 1.6)]), WHITE, .55))
    return out


def ball(art, cx, cy, r, color, lines='#3a2010', kind='basket'):
    out = [circle(cx, cy, r, art.ball(ramp(color), .36, .3, .8))]
    if kind == 'basket':
        out += pcrease(art, [(cx - r, cy), (cx, cy - r * .12), (cx + r, cy)], .9, lines, .8, soft=False)
        out += pcrease(art, [(cx, cy - r), (cx + r * .12, cy), (cx, cy + r)], .9, lines, .8, soft=False)
        out += pcrease(art, [(cx - r * .65, cy - r * .75), (cx - r * .3, cy), (cx - r * .65, cy + r * .75)], .8, lines, .7, soft=False)
        out += pcrease(art, [(cx + r * .65, cy - r * .75), (cx + r * .3, cy), (cx + r * .65, cy + r * .75)], .8, lines, .7, soft=False)
    elif kind == 'polo':
        out += pcrease(art, [(cx - r, cy - r * .2), (cx, cy + r * .1), (cx + r, cy - r * .2)], .9, lines, .7, soft=False)
        out += pcrease(art, [(cx - r * .3, cy - r), (cx, cy), (cx - r * .3, cy + r)], .9, lines, .7, soft=False)
    out.append(circle(cx - r * .35, cy - r * .4, r * .18, WHITE, .5))
    return out


def water(art, y, op=.92):
    pts = [(-2, y)]
    for i in range(9):
        pts.append((i * 16 + 8, y + (2.6 if i % 2 else -2.6)))
    pts += [(130, y), (130, 130), (-2, 130)]
    out = [path(cd(pts, k=.8), art.lin([(0, '#7ad8f8', op), (1, '#2a7ad0', op)]))]
    for x in (18, 60, 104):
        out += pcrease(art, [(x - 7, y + 8), (x, y + 6), (x + 7, y + 8)], 1.4, '#ffffff', .6, soft=False)
    return out


@reg('1f93a')
def fencing(art, tone, g):
    """🤺 fencing: the white fencing suit, the fencing mask (a dark mesh front, silver rim, white bib), the deep lunge
    to the left with the foil (its bell guard at the hand) thrust out straight, the back arm raised behind."""
    who = Who(tone, 'n', hair='none')
    mesh = ramp('#4a505c')
    mask = [path(cd([(28, 34), (36, 16), (64, 10), (92, 16), (100, 34), (100, 66), (90, 84), (64, 90), (38, 84), (28, 66)]),
                 art.lin([(0, '#d8dde4'), (1, '#9aa2ae')]))]
    mask += vol(art, [(34, 36), (42, 20), (64, 15), (86, 20), (94, 36), (94, 64), (86, 80), (64, 85), (42, 80), (34, 64)], mesh,
                '#9aa4b4', .38, .3, .85, edge=.3, hl=.35)
    for x in range(40, 92, 7):
        mask.append(path(pd(strip([(x, 20), (x, 82)], .9, .01)), '#2a2e36', .55))
    for y in range(26, 82, 7):
        mask.append(path(pd(strip([(36, y), (92, y)], .9, .01)), '#2a2e36', .45))
    mask += vol(art, [(36, 84), (64, 90), (92, 84), (96, 100), (64, 108), (32, 100)], ramp('#f6f7fa'), '#ffffff', .4, .3, .9, edge=.3,
                hl=0)
    pose = Pose(neck=(70, 40), pelvis=(78, 70), sw=10.5, ww=8.4, hw=9.8, turn=-1, near=1, tilt=-6,
                arms=[(-1, (56, 46), (40, 46), 'fist', 'front'), (1, (92, 34), (100, 18), 'open')],
                legs=[(-1, (54, 84), (44, 110), (32, 113)), (1, (96, 90), (108, 112), (116, 116))])
    foil = [path(pd(strip([(38, 46), (2, 44)], 1.8, .02)), art.lin([(0, '#f4f6f9'), (1, '#8a94a2')], 0, 0, 1, 0))]
    foil += vol(art, ellipse_pts(36, 46, 3, 7, 14), METAL, '#ffffff', .35, .3, .85, edge=.3, hl=.4)
    out = [ground_shadow(art, 72, 117, 44, 3.2)]
    out += figure(art, who, pose, fit=False, top='#f4f6f9', bottom='#f4f6f9', shoes='#f4f6f9', on_head=mask, front=foil, head_s=.5)
    return out


def racehorse(art):
    """A racehorse galloping to the left, ONE solid: the barrel, the deep chest, the round hindquarters, the arched
    neck, the long head with its muzzle, the legs with their joints (one fore reaching out, one tucked, the hinds
    pushing off), dark hooves; a dark mane and a flowing tail."""
    hc = dict(hi='#e8b080', light='#c88550', base='#9a5a2e', shade='#7a4220', deep='#542a12', bounce='#8a4e28')
    dk = ramp('#3a2414')
    body_ = (('ell', 70, 70, 27, 14, -4), ('ell', 46, 70, 13, 14.5, 0), ('ell', 94, 67, 15, 15, 0),
             ('cap', (42, 66), (27, 43), 10.5, 7.2), ('cap', (27, 42), (13, 53), 7, 5), ('ell', 12, 54, 5.6, 5, 30),
             ('poly', ((26, 36), (30, 26), (33, 36))),
             ('cap', (46, 80), (34, 94), 5.4, 3.8), ('cap', (34, 94), (19, 98), 3.6, 2.8),
             ('cap', (54, 81), (58, 98), 5.4, 3.8), ('cap', (58, 98), (49, 107), 3.4, 2.8),
             ('cap', (98, 76), (110, 92), 7, 4.2), ('cap', (110, 92), (123, 101), 3.8, 2.8),
             ('cap', (88, 78), (84, 96), 6.6, 4.2), ('cap', (84, 96), (92, 110), 3.8, 2.8))
    reg_ = biggest(outline(body_, 1.6, .5))
    out = vol(art, list(reg_[0]), hc, '#ffd8a8', .38, .25, .85, edge=.35, hl=.3, bs=True)
    # the muscles: shoulder, the line of the belly, the stifle, the jaw
    out += pcrease(art, [(38, 62), (44, 74), (50, 82)], 2.6, hc['deep'], .35)
    out += pcrease(art, [(56, 82), (72, 84), (86, 80)], 2.4, hc['deep'], .3)
    out += pcrease(art, [(84, 60), (90, 72), (92, 80)], 2.6, hc['deep'], .32)
    out += pcrease(art, [(20, 44), (22, 50), (18, 56)], 1.8, hc['deep'], .4)
    out.append(ellipse(22, 44, 1.7, 1.9, '#1a0e06'))
    out.append(circle(21.5, 43.4, .6, WHITE, .9))
    out.append(ellipse(9, 54, 1.2, 1, '#2a1608', .8))
    for x, y, r in ((18, 98.5, 3), (48, 107.5, 3), (123.5, 101.5, 3), (92.5, 110.5, 3)):
        out.append(ellipse(x, y, r, r * .8, art.ball(dk, .35, .3, .8)))
    mane = [(31, 30), (36, 34), (42, 44), (48, 56), (50, 62), (44, 60), (36, 50), (30, 40)]
    out = vol(art, [(108, 62), (118, 64), (126, 72), (126, 86), (120, 92), (120, 80), (112, 72)], dk, '#8a6448', .4, .3, .85, edge=.3,
              hl=.25) + out
    out += vol(art, mane, dk, '#8a6448', .4, .3, .85, edge=.3, hl=.2)
    return out


@reg('1f3c7')
def horse_racing(art, tone, g):
    """🏇 horse racing: a galloping brown racehorse seen from the side, the jockey crouched high over its neck in
    bright silks, a helmet and white breeches, holding the reins."""
    out = [ground_shadow(art, 66, 116, 50, 3.2)]
    out += racehorse(art)
    out += vol(art, [(62, 56), (84, 54), (86, 66), (64, 68)], ramp('#f4f6f9'), '#ffffff', .4, .3, .9, edge=.3, hl=0, k=.6)
    who = Who(tone, 'n', hair='none')
    pose = Pose(neck=(52, 30), pelvis=(76, 46), sw=8.6, ww=7, hw=8, turn=-1, near=1, tilt=-28,
                arms=[(-1, (42, 40), (30, 50), 'fist'), (1, (48, 42), (32, 52), 'fist')],
                legs=[(-1, (60, 52), (70, 62), (63, 64)), (1, (62, 54), (72, 64), (65, 66))])
    out += figure(art, who, pose, fit=False, top='#e2343a', bottom='#f4f6f9', shoes='#22262f', on_head=helmet(art, '#2a62d0', 36),
                  head_s=.46)
    out += pcrease(art, [(30, 51), (22, 50), (16, 52)], 1.4, '#3a2010', .9, soft=False)
    return fit_top(out, -2.5, base=118)


@reg('26f7')
def skier(art, tone, g):
    """⛷️ a skier racing downhill: crouched, knees bent, poles tucked, long skis, helmet and goggles, a spray of
    snow behind."""
    who = Who(tone, 'n', hair='none')
    pose = Pose(neck=(54, 44), pelvis=(72, 64), sw=10, ww=8, hw=9.4, turn=-1, near=1, tilt=-18,
                arms=[(-1, (48, 62), (38, 66), 'fist'), (1, (60, 64), (46, 70), 'fist')],
                legs=[(-1, (52, 82), (66, 98), (58, 101)), (1, (56, 84), (72, 100), (64, 103))])
    out = [path(cd([(-2, 112), (60, 98), (130, 82), (130, 130), (-2, 130)], k=.6), art.lin([(0, '#ffffff'), (1, '#cfe2f4')]))]
    for x, y, r in ((110, 80, 6), (120, 72, 4), (102, 74, 3.4)):
        out.append(circle(x, y, r, '#ffffff', .9))
    # two thick skis with upturned tips at the front
    skis = []
    for dx, col in ((5, '#2a62d0'), (0, '#e2343a')):
        y0, y1 = 112 - dx * .3, 94 - dx * .3
        x0, x1 = 26 + dx, 108 + dx
        ski = [(x0 + 4, y0 - 2.6), (x1, y1 - 2.4), (x1 + 2, y1 + .4), (x0 + 4, y0 + 1.8), (x0 - 2, y0 + .6), (x0 - 5, y0 - 5),
               (x0 - 3, y0 - 6)]
        skis += vol(art, ski, ramp(col), lighter(col, .5), .4, .3, .9, edge=.3, hl=.3, k=.5)
    for x0, y0 in ((38, 66), (46, 70)):
        out.append(path(pd(strip([(x0, y0), (x0 + 50, y0 + 24)], 1.6, .02)), '#5d6573'))
    hat = helmet(art, '#3a7ae0', 36) + ski_goggles(art, 52, '#ffb020')
    # gloves: dark fists
    fig = figure(art, who, pose, fit=False, top='#e2343a', bottom='#22262f', shoes='#3a3f4c', on_head=hat, face='small')
    gloves = [circle(x, y, 4.6, art.ball(ramp('#2a2d36'), .35, .3, .8)) for x, y in ((37, 67), (45, 71))]
    return out + fig + skis + gloves


@reg('1f3c2')
def snowboarder(art, tone, g):
    """🏂 a snowboarder carving: side-on on the board, knees bent, the arms out for balance, a beanie and goggles,
    snow spraying from the edge."""
    who = Who(tone, 'n', hair='none')
    pose = Pose(neck=(58, 40), pelvis=(66, 66), sw=10, ww=8, hw=9.4, turn=-1, near=1, tilt=-8,
                arms=[(-1, (44, 50), (30, 46), 'open'), (1, (80, 56), (94, 60), 'open')],
                legs=[(-1, (52, 82), (52, 100), (46, 102)), (1, (78, 84), (80, 102), (86, 104))])
    out = [path(cd([(-2, 116), (64, 106), (130, 110), (130, 130), (-2, 130)], k=.6), art.lin([(0, '#ffffff'), (1, '#cfe2f4')]))]
    for x, y, r in ((106, 98, 5), (116, 92, 3.6), (98, 92, 3)):
        out.append(circle(x, y, r, '#ffffff', .95))
    out += vol(art, [(30, 104), (100, 100), (106, 104), (100, 109), (30, 112), (24, 108)], ramp('#7a4ad0'), '#d8c0ff', .4, .3, .9, edge=.3, hl=.4)
    hat = beanie(art, '#ff8a2b', 36) + goggles(art, 56, '#2a8ad6')
    return fit_top(out + figure(art, who, pose, fit=False, top='#2fb57a', bottom='#3a3f4c', shoes='#22262f', on_head=hat, face='small'), -2, base=112)


@reg('1f3cc')
def golfing(art, tone, g):
    """🏌️ golfing: at the top of the backswing, the club raised over the shoulder, the eyes on the ball on its tee, a
    cap, a polo shirt."""
    g = g or 'n'
    who = who_of(tone, g, 'pony')
    pose = Pose(neck=(62, 38), pelvis=(66, 70), sw=10.5, ww=8, hw=9.4, turn=-.6, near=1, tilt=-6,
                arms=[(-1, (68, 46), (82, 36), 'fist', 'front'), (1, (78, 48), (84, 38), 'fist')],
                legs=[(-1, (58, 92), (54, 112), (47, 116)), (1, (72, 92), (76, 112), (83, 116))])
    club = [path(pd(strip([(84, 36), (106, 10)], 2.4, .02)), '#3d4553'), path(cd([(101, 12), (114, 1), (122, 6), (110, 17)], k=.7), art.ball(METAL, .35, .3, .8))]
    out = [path(cd([(-2, 116), (64, 113), (130, 116), (130, 130), (-2, 130)], k=.6), art.lin([(0, '#7ad25a'), (1, '#3a9a3a')]))]
    out.append(path(pd([(36, 117), (38, 117), (37.4, 112), (36.6, 112)]), '#ffffff'))
    out.append(circle(37, 108.6, 4, art.ball(ramp('#f4f6f9'), .35, .3, .8)))
    cap = peaked_cap(art, '#f4f6f9', '#d8dde4', '#d8dde4', badge=False)
    return out + figure(art, who, pose, top='#2fa86a', bottom='#5d6573', shoes='#f4f6f9', sleeves='short', on_head=cap,
                        front=club)


@reg('1f3c4')
def surfing(art, tone, g):
    """🏄 surfing: crouched on the board riding the curl of a wave, the arms out wide for balance."""
    g = g or 'n'
    who = who_of(tone, g, 'pony')
    out = [path(cd([(-2, 40), (20, 22), (46, 18), (40, 34), (28, 52), (40, 80), (80, 96), (130, 98), (130, 130), (-2, 130)], k=.8),
                art.lin([(0, '#7ad8f8'), (1, '#1a6ac0')], 0, 0, 1, 1))]
    out += pcrease(art, [(22, 26), (40, 20), (44, 22)], 3, '#ffffff', .8, soft=False)
    out += pcrease(art, [(30, 56), (44, 82), (80, 96)], 2, '#ffffff', .5)
    pose = Pose(neck=(72, 36), pelvis=(78, 64), sw=10, ww=8, hw=9.4, turn=-1, near=1, tilt=-6,
                arms=[(-1, (58, 42), (46, 38), 'open'), (1, (92, 50), (104, 52), 'open')],
                legs=[(-1, (64, 78), (66, 94), (60, 96)), (1, (90, 80), (94, 96), (98, 98))])
    out += vol(art, [(40, 98), (90, 92), (116, 96), (110, 102), (60, 106), (36, 104)], ramp('#ff8a2b'), '#ffe0b0', .4, .3, .9,
               edge=.3, hl=.4)
    out += figure(art, who, pose, fit=False, top=TOPS[g], bottom='#2a8ad6', shoes=None, sleeves='short', legs='shorts')
    out += water(art, 106, .8)[:1]
    return fit_top(out, -4.5, base=128)


@reg('1f6a3')
def rowing(art, tone, g):
    """🚣 rowing a boat: sitting in a small wooden rowing boat on the water, pulling both oars."""
    g = g or 'n'
    who = who_of(tone, g, 'pony')
    pose = Pose(neck=(68, 42), pelvis=(74, 74), sw=10.5, ww=8, hw=9.4, turn=-1, near=1, tilt=6,
                arms=[(-1, (58, 60), (48, 66), 'fist'), (1, (78, 62), (56, 70), 'fist')],
                legs=[(-1, (52, 70), (42, 86), (36, 88)), (1, (54, 72), (44, 88), (38, 90))])
    out = figure(art, who, pose, fit=False, top=TOPS[g], bottom=JEANS_, shoes=None, sleeves='short')
    # the oar resting in its oarlock on the gunwale, the shaft out over the side, the blade dipping into the water
    oar = [path(pd(strip([(50, 66), (112, 106)], 2.6, .02)), art.tube(WOOD, 0, 0, 1, 0)),
           path(cd([(106, 101), (122, 104), (124, 111), (118, 113), (104, 108)], k=.7), art.ball(WOOD, .35, .3, .8))]
    oar += vol(art, [(71, 76), (75, 76), (77, 84), (69, 84)], METAL, '#ffffff', .4, .3, .9, edge=.3, hl=.3, k=.5)
    oar += pcrease(art, [(100, 110), (112, 113.5), (126, 112)], 2, '#ffffff', .8, soft=False)
    boat = vol(art, [(14, 82), (112, 82), (104, 100), (90, 106), (34, 106), (21, 100)], ramp('#b8743a'), '#ffd8a0', .4, .25, .9,
               edge=.3, hl=.3)
    boat += vol(art, [(14, 82), (112, 82), (110, 87), (16, 87)], ramp('#e8b060'), '#fff0c0', .4, .3, .9, edge=.25, hl=.2)
    boat += pcrease(art, [(20, 95), (64, 97), (106, 95)], 1.6, '#7a4418', .4, soft=False)
    return fit_top(out + boat + water(art, 104, .9) + oar, -1.5, base=104)


JEANS_ = '#3b5a8c'


@reg('1f3ca')
def swimming(art, tone, g):
    """🏊 swimming the crawl: the body flat in the water, one arm reaching over in a stroke, a swimming cap and
    goggles, a splash."""
    g = g or 'n'
    who = Who(tone, g or 'n', hair='none')
    out = []
    back, hd = head(art, who, 'small', turn=-1)
    cap = cap_swim(art, {'n': '#2fb59a', 'm': '#3a7ae0', 'w': '#e8577a'}[g]) + goggles(art, 56)
    m = who.m
    # the stroke arm: up out of the water from the shoulder, bent at the elbow high over the head, the forearm reaching
    # forward and down, the hand with the fingers together entering the water (one solid with the arm)
    out += hand(art, m, 'open', 40, 66, -132, .5, spread=0, arm=([(88, 76), (74, 34), (58, 40)], 7, 4.4))
    out = [group(back + hd + cap, 'translate(58 66) rotate(-8) scale(.5) translate(-64 -56)')] + out
    out += water(art, 74)
    for x, y, r in ((22, 68, 4), (14, 62, 3), (30, 62, 2.6), (106, 70, 3)):
        out.append(circle(x, y, r, '#ffffff', .85))
    return out


@reg('26f9')
def bouncing_ball(art, tone, g):
    """⛹️ bouncing a basketball: dribbling mid-stride, the hand above the orange ball, a sleeveless jersey and
    shorts."""
    g = g or 'n'
    who = who_of(tone, g, 'pony')
    pose = Pose(neck=(62, 36), pelvis=(66, 68), sw=10.5, ww=8, hw=9.4, turn=-1, near=1, tilt=-6,
                arms=[(-1, (50, 54), (40, 68), 'open'), (1, (78, 52), (86, 62), 'fist')],
                legs=[(-1, (58, 88), (46, 104), (38, 108)), (1, (74, 90), (80, 108), (88, 112))])
    out = [ground_shadow(art, 62, 117, 34, 3)]
    out += figure(art, who, pose, fit=False, top='#2a6ad8', bottom='#2a6ad8', shoes='#f4f6f9', sleeves='none', legs='shorts')
    out += ball(art, 30, 96, 13, '#ff8a2b')
    out.append(ellipse(32, 117, 8, 2, '#000000', .15))
    return fit_top(out, -5, base=119)


@reg('1f3cb')
def lifting(art, tone, g):
    """🏋️ lifting weights: standing square, the barbell pressed overhead with both arms straight, big plates at the
    ends, a determined face."""
    g = g or 'n'
    who = who_of(tone, g, 'pony')
    pose = Pose(neck=(64, 44), pelvis=(64, 76), sw=12, ww=8.6, hw=10, turn=0, near=1,
                arms=[(-1, (45, 26), (42, 6), 'fist'), (1, (83, 26), (86, 6), 'fist')],
                legs=[(-1, (52, 96), (48, 114), (42, 118)), (1, (76, 96), (80, 114), (86, 118))])
    out = [ground_shadow(art, 64, 119, 34, 3)]
    out += figure(art, who, pose, fit=False, top='#e2343a', bottom='#22262f', shoes='#3a3f4c', sleeves='none', legs='shorts', face='focus')
    # the bar locked out high above the head (the arms almost straight), the big plates at its ends
    out.append(path(pd(strip([(6, 3), (122, 3)], 2.6, .02)), art.tube(METAL, 0, 0, 1, 0)))
    for x in (14, 114):
        out += vol(art, [(x - 7, -14), (x + 7, -14), (x + 7, 20), (x - 7, 20)], ramp('#2a2d36'), '#6a7080', .4, .3, .9, edge=.3, hl=.3, k=.6)
    return fit_top(out, -16.5, base=119)


def bicycle(art, frame='#e2343a', mtb=False):
    out = []
    r = 17
    out += wheel(art, 28, 100, r, spokes=0 if mtb else 6, tire='#2a2d36' if not mtb else '#3a2d26')
    out += wheel(art, 100, 100, r, spokes=0 if mtb else 6, tire='#2a2d36' if not mtb else '#3a2d26')
    k0 = len(out)
    f = art.tube(ramp(frame), 0, 0, 1, 0)
    for a, b in (((28, 100), (54, 100)), ((54, 100), (88, 70)), ((54, 100), (48, 66)), ((48, 66), (90, 66)), ((90, 66), (100, 100)),
                 ((28, 100), (48, 66)), ((88, 60), (92, 70))):
        out.append(path(pd(strip([a, b], 2.4, .02)), f))
    out += vol(art, [(40, 62), (54, 60), (54, 65), (42, 66)], ramp('#22262f'), '#6a7080', .4, .3, .9, edge=.3, hl=.2, k=.6)
    out.append(path(pd(strip([(84, 58), (94, 56)], 2.4, .02)), '#22262f'))
    out.append(circle(54, 100, 4, art.ball(METAL, .35, .3, .8)))
    out[k0:] = mark('bike', out[k0:])
    return out


def rider_pose(dx=0):
    # the body leans forward to the right (the way the bike goes); the head sits up on the neck, the face looking
    # ahead along the road in a three-quarter view
    return Pose(neck=(78 + dx, 38), pelvis=(54 + dx, 58), sw=10, ww=8, hw=9.4, turn=1, near=1, tilt=12, head=(84 + dx, 23),
                arms=[(-1, (84 + dx, 52), (90 + dx, 58), 'fist'), (1, (90 + dx, 48), (92 + dx, 58), 'fist')],
                legs=[(-1, (72 + dx, 76), (60 + dx, 96), (66 + dx, 100)), (1, (68 + dx, 70), (56 + dx, 90), (62 + dx, 94))])


@reg('1f6b4')
def biking(art, tone, g):
    """🚴 biking: a road cyclist leaning low over the handlebars of a red racing bike, a streamlined helmet."""
    g = g or 'n'
    who = who_of(tone, g, 'pony')
    out = [ground_shadow(art, 64, 119, 52, 3)]
    out += bicycle(art, '#e2343a')
    out += figure(art, who, rider_pose(-2), fit=False, top=TOPS[g], bottom='#22262f', shoes='#3a3f4c', sleeves='short', legs='shorts',
                  on_head=helmet(art, '#e2343a', 36), face='focus')
    return fit_top(out, -2.2, base=119)


@reg('1f6b5')
def mountain_biking(art, tone, g):
    """🚵 mountain biking: riding a sturdy green mountain bike with knobbly tyres down a rocky brown trail."""
    g = g or 'n'
    who = who_of(tone, g, 'pony')
    out = [path(cd([(-2, 108), (30, 112), (70, 116), (130, 112), (130, 130), (-2, 130)], k=.6), art.lin([(0, '#b8865a'), (1, '#7a5230')]))]
    for x, y, r in ((12, 114, 4), (118, 112, 3.4)):
        out.append(ellipse(x, y, r * 1.4, r, art.ball(ramp('#9aa2ae'), .35, .3, .8)))
    out += bicycle(art, '#2fb57a', mtb=True)
    out += figure(art, who, rider_pose(-2), fit=False, top='#ff8a2b', bottom='#3a3f4c', shoes='#3a3f4c', sleeves='short', legs='shorts',
                  on_head=helmet(art, '#3a7ae0', 36, visor='#2a2d36'), face='focus')
    return fit_top(out, -2.2, base=119)


@reg('1f938')
def cartwheel(art, tone, g):
    """🤸 doing a cartwheel: upside down on one hand, the body tilted, the legs flung wide in a V."""
    g = g or 'n'
    who = who_of(tone, g, 'pony')
    # the body tilted sideways, upside down on both straight arms planted wide on the ground, the head clear between
    # them, the legs flung wide in a V
    pose = Pose(neck=(60, 70), pelvis=(72, 43), sw=10, ww=8, hw=9.2, turn=0, near=1, tilt=203,
                arms=[(-1, (44, 92), (34, 110), 'open'), (1, (78, 86), (88, 106), 'open')],
                legs=[(-1, (56, 24), (40, 10), (33, 6)), (1, (90, 34), (106, 24), (113, 21))])
    out = [ground_shadow(art, 62, 119, 26, 2.6)]
    return out + figure(art, who, pose, fit=False, top=TOPS[g], bottom='#3a3f4c', shoes='#f4f6f9', sleeves='short')


@reg('1f93c')
def wrestling(art, tone, g, tone2=None):
    """🤼 people wrestling: two wrestlers face to face, gripping each other's shoulders, in singlets of two
    colours."""
    g = g or 'n'
    out = [ground_shadow(art, 64, 119, 50, 3)]
    for side, col in ((-1, '#e2343a'), (1, '#3a7ae0')):
        who = who_of(tone if side < 0 or tone2 is None else tone2, g, 'pony')
        if side > 0 and (tone2 is None or tone2 == tone):
            who.m = tone_step(who.m, .14)          # the same skin a step deeper on the right: the arms stay apart
        s = side
        # the heads apart (each face whole), each one's near hand gripping the other's shoulder, the other hand
        # holding the other's upper arm lower down
        pose = Pose(neck=(64 + s * 22, 44), pelvis=(64 + s * 28, 73), sw=10, ww=8, hw=9.4, turn=-s, near=1 if s < 0 else -1, tilt=s * 14,
                    arms=[(-s, (64 + s * 6, 46), (64 - s * 12, 46), 'fist', 'front'), (s, (64 + s * 12, 64), (64 - s * 6, 62), 'fist')],
                    legs=[(-s, (64 + s * 20, 93), (64 + s * 14, 114), (64 + s * 6, 116)), (s, (64 + s * 34, 93), (64 + s * 40, 112), (64 + s * 32, 116))])
        fig = figure(art, who, pose, fit=False, top=col, bottom=col, shoes='#3a3f4c', sleeves='none', legs='shorts', face='focus')
        out += fig
    return out


@reg('1f93d')
def water_polo(art, tone, g):
    """🤽 playing water polo: head and shoulders above the water, one arm raised throwing the yellow ball, a
    swimming cap."""
    g = g or 'n'
    who = Who(tone, g, hair='none')
    m = who.m
    out = []
    # the throwing arm bent at the elbow, the open hand under the ball with the fingers spread round it
    out += hand(art, m, 'open', 99, 40, 6, .66, spread=1.0, arm=([(84, 104), (106, 70)], 7.4, 4.6))
    out += ball(art, 101, 21, 12.5, '#ffd23a', '#2a5ad0', 'polo')
    capc = {'n': '#2fb59a', 'm': '#3a7ae0', 'w': '#e8577a'}[g]
    parts = bust(art, who, m, kind='none', on_head=cap_swim(art, capc), face='focus')
    out.append(tr(parts, 6, 16, .82))
    out += water(art, 100)
    return out


@reg('1f93e')
def handball(art, tone, g):
    """🤾 playing handball: leaping into a jump shot, the throwing arm cocked back high with the ball, the other
    arm forward, one knee lifted."""
    g = g or 'n'
    who = who_of(tone, g, 'pony')
    pose = Pose(neck=(60, 38), pelvis=(66, 68), sw=10.5, ww=8, hw=9.4, turn=-1, near=1, tilt=-4,
                arms=[(-1, (46, 48), (36, 42), 'open'), (1, (82, 38), (92, 22), 'open')],
                legs=[(-1, (54, 82), (58, 100), (50, 104)), (1, (74, 90), (84, 106), (92, 108))])
    out = [ground_shadow(art, 66, 120, 24, 2.4, .15)]
    out += figure(art, who, pose, fit=False, top='#3a7ae0', bottom='#22262f', shoes='#f4f6f9', sleeves='short', legs='shorts', face='focus')
    out += ball(art, 98, 15, 11, '#ffd23a', '#e2343a', 'polo')
    return fit_top(out, -2.5, base=120)


@reg('1f939')
def juggling(art, tone, g):
    """🤹 juggling: three coloured balls arcing above the hands, the eyes looking up, a bright top."""
    g = g or 'n'
    who = who_of(tone, g, 'pony')
    pose = Pose(neck=(64, 42), pelvis=(64, 74), sw=11.5, ww=8.6, hw=10, turn=0, near=1,
                arms=[(-1, (46, 62), (38, 52), 'open'), (1, (82, 62), (90, 52), 'open')],
                legs=[(-1, (57, 96), (56, 114), (51, 118)), (1, (71, 96), (72, 114), (77, 118))])
    out = [ground_shadow(art, 64, 119, 26, 3)]
    out += figure(art, who, pose, fit=False, top='#9a4ad0', bottom='#3a3f4c', face='happy')
    for x, y, c in ((20, 44, '#e2343a'), (36, 14, '#ffc21a'), (106, 34, '#2fb57a')):
        out.append(circle(x, y, 9.5, art.ball(ramp(c), .35, .3, .8)))
        out.append(circle(x - 3.2, y - 3.4, 2.2, WHITE, .7))
    return out


@reg('1f9d8')
def lotus(art, tone, g):
    """🧘 in lotus position: sitting facing us, the back straight, the knees wide apart, the two shins clearly
    crossed in front (one over the other, the feet resting soles up on the opposite thighs), the hands on the knees,
    the eyes closed in calm, on a mat."""
    from sets3d._people_gestures import limb_shadow
    g = g or 'n'
    who = who_of(tone, g, 'bun')
    m = who.m
    pants = '#5a6ac8'
    pc = cloth(pants)
    pose = Pose(neck=(64, 42), pelvis=(64, 80), sw=11.5, ww=8.6, hw=11, turn=0, near=1,
                arms=[(-1, (44, 66), (30, 92), 'open'), (1, (84, 66), (98, 92), 'open')],
                legs=[(-1, (28, 100), (29, 101), None), (1, (100, 100), (99, 101), None)])
    out = [ground_shadow(art, 64, 116, 44, 3.4)]
    out += vol(art, [(14, 112), (64, 106), (114, 112), (110, 120), (64, 124), (18, 120)], ramp('#a88ad8'), '#e0d4f4', .4, .3, .9,
               edge=.3, hl=0)
    shins = []
    # the far shin (from the left knee to the right ankle), then the near one over it, each with its shadow
    a1, b1 = (28, 102), (80, 108)
    a2, b2 = (100, 102), (48, 110)
    reg1 = biggest(outline((('cap', a1, b1, 6.4, 4.6),), 1.0, .4))
    shins += vol(art, list(reg1[0]), pc, lighter(pants, .4), .4, .25, .85, edge=.35, hl=0, bs=True)
    shins += vol(art, [(80, 101), (92, 99), (98, 103), (90, 108), (80, 110)], m, lighter(m['light'], .3), .4, .3, .85, edge=.3, hl=0)
    shins += limb_shadow(art, a2, b2, 5.6, pc['deep'], .45)
    reg2 = biggest(outline((('cap', a2, b2, 6.4, 4.6),), 1.0, .4))
    shins += vol(art, list(reg2[0]), pc, lighter(pants, .4), .4, .25, .85, edge=.35, hl=0, bs=True)
    shins += vol(art, [(48, 103), (36, 101), (30, 105), (38, 110), (48, 112)], m, lighter(m['light'], .3), .4, .3, .85, edge=.3, hl=0)
    out += figure(art, who, pose, fit=False, top='#2fb59a', bottom=pants, shoes=None, face='serene', bottom_extra=[], front=[])
    # the shins in front of the thighs, the hands back on top of the knees
    out += shins
    out += hand_shape(art, m, (30, 92), (44, 66), 'open', 1.0) + hand_shape(art, m, (98, 92), (84, 66), 'open', 1.0)
    return fit_top(out, -2.5, base=124)


@reg('1f6c0')
def bath(art, tone, g):
    """🛀 taking a bath: lying back in a white tub, the head resting on the rim at one end, one arm draped over the
    side, the knees showing out of the foamy water at the other end; bubbles."""
    from sets3d._people_gestures import limb
    who = Who(tone, 'n', hair='person')
    m = who.m
    tub = ramp('#f4f6f9')
    out = []
    # the inside of the tub (its far wall) and its rim
    out.append(path(cd(ellipse_pts(64, 70, 55, 11, 28)), art.lin([(0, '#c8d2de'), (1, '#e8edf3')])))
    # the head lying back against the rim at the left end, the knees at the right end
    with lod(.6):
        back, hd = head(art, who, 'serene')
    out.append(tr(back + hd, 30 - 64 * .46, 47 - 56 * .46, .46, rot=-16, cx=64 * .46, cy=56 * .46))
    # the feet up at the tap end: soles to us, the toes in a row on top
    for x, y in ((90, 63), (101, 61)):
        out += vol(art, [(x - 4.6, y + 6), (x - 5, y - 2), (x - 3, y - 6), (x + 3, y - 6.4), (x + 5, y - 2), (x + 4.2, y + 6), (x, y + 8)],
                   m, lighter(m['light'], .3), .4, .3, .85, edge=.35, hl=0)
        for i, (tx, ty, tr_) in enumerate(((-3.6, -7, 2.2), (-.8, -8.4, 1.9), (1.6, -8.2, 1.7), (3.6, -7.2, 1.5), (5, -5.6, 1.3))):
            out.append(circle(x + tx, y + ty, tr_, art.ball(m, .35, .3, .8)))
    # the water and its foam: bluish bubbles heaped above the rim (they read on the white tub)
    out.append(path(cd(ellipse_pts(64, 72, 50, 6.5, 24)), art.lin([(0, '#cdeefc'), (1, '#8fd2f2')])))
    for x, y, r in ((22, 68, 6), (40, 66, 7.5), (56, 69, 5.5), (74, 67, 7), (112, 68, 6), (96, 70, 5.5), (64, 64, 4.5), (30, 62, 4)):
        out.append(circle(x, y, r, art.ball(dict(hi='#ffffff', light='#eef8ff', base='#cfe8fa', shade='#9ccbec', deep='#6aa6d4',
                                                 bounce='#b4daf4'), .35, .3, .85)))
        out.append(circle(x - r * .35, y - r * .4, r * .22, '#ffffff', .9))
    # the front wall of the tub (a cool grey edge so it reads on white), its rolled rim, the feet
    out += vol(art, [(8, 72), (120, 72), (116, 100), (100, 110), (28, 110), (12, 100)], tub, '#a8b8cc', .4, .25, .9, edge=.45, hl=.3)
    out += vol(art, [(8, 70), (120, 70), (121, 76), (64, 80), (7, 76)], ramp('#e8edf3'), '#a8b8cc', .4, .3, .9, edge=.4, hl=0)
    for x in (26, 102):
        out += vol(art, [(x - 4, 108), (x + 4, 108), (x + 3, 119), (x - 3, 119)], GOLD_M, '#fff2a0', .4, .3, .9, edge=.3, hl=0, k=.6)
    # the arm draped over the side
    out += limb(art, m, (44, 70), (52, 84), 4.6, 3.8)
    out += hand_shape(art, m, (52, 86), (44, 70), 'open', 1.15)
    # the tap
    out.append(path(pd(strip([(116, 70), (116, 40), (104, 34)], 3.2, .05)), art.tube(METAL, 0, 0, 1, 0)))
    for x, y in ((104, 42), (106, 50)):
        out.append(circle(x, y, 2, '#8fd0f5', .8))
    # the whole tub inside the tile
    return [tr(out, 8, 10, .88)]


@reg('1f6cc')
def in_bed(art, tone, g):
    """🛌 in bed: lying asleep on one side, the head sideways on a white pillow, the blanket pulled up to the
    shoulder, a hand on top of it; a wooden bed, Zs rising."""
    who = Who(tone, 'n', hair='person')
    m = who.m
    out = []
    out += vol(art, [(4, 52), (12, 44), (20, 52), (20, 114), (6, 114)], ramp('#b8743a'), '#ffd8a0', .4, .3, .9, edge=.3, hl=0, k=.6)
    out += vol(art, [(14, 84), (124, 84), (124, 104), (14, 104)], ramp('#e8edf3'), '#ffffff', .4, .3, .9, edge=.3, hl=0, k=.6)
    out += vol(art, [(16, 66), (34, 60), (54, 64), (56, 82), (34, 86), (16, 84)], ramp('#ffffff'), '#ffffff', .4, .3, .9, edge=.3, hl=0)
    out += pcrease(art, [(22, 80), (36, 82), (52, 80)], 2.6, '#aab4c2', .4)
    # the head lying sideways on the pillow (the face to us, turned on its side)
    with lod(.6):
        back, hd = head(art, who, 'sleep')
    out.append(tr(back + hd, 34 - 64 * .46, 60 - 56 * .46, .46, rot=-62, cx=64 * .46, cy=56 * .46))
    # the blanket over the body, its edge folded down at the shoulder, the hand on it
    bl = [(46, 70), (60, 64), (86, 62), (110, 66), (124, 74), (124, 102), (40, 102), (42, 84)]
    out += vol(art, bl, ramp('#3a7ae0'), '#b8d4ff', .4, .25, .9, edge=.3, hl=.3)
    out += vol(art, [(46, 70), (60, 64), (66, 68), (58, 86), (44, 88), (42, 80)], ramp('#f4f6f9'), '#ffffff', .4, .3, .9, edge=.3, hl=0)
    out += pcrease(art, [(64, 70), (86, 74), (118, 76)], 2.6, '#2a5ab0', .35)
    out += hand_shape(art, m, (70, 76), (84, 80), 'open', 1.2)
    out += vol(art, [(6, 102), (124, 102), (124, 114), (6, 114)], ramp('#9a5a2e'), '#ffd8a0', .4, .3, .9, edge=.3, hl=0, k=.6)
    out.append(path(pd(strip([(14, 114), (14, 122)], 4, .02)), '#7a4418'))
    out.append(path(pd(strip([(116, 114), (116, 122)], 4, .02)), '#7a4418'))
    for x, y, sz in ((62, 40, 8), (76, 26, 6.4), (88, 14, 5)):
        out.append(path(pd(strip([(x, y), (x + sz, y), (x, y + sz), (x + sz, y + sz)], 1.6, .02)), '#7a8aa0'))
    return [tr(out, 5.1, 9, .92)]
