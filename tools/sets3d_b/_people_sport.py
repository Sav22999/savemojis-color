"""SavEmojis Color 3D (B) — people: person-sport and person-resting, each in the sport's real pose with its real
gear (fencing mask and foil, jockey's silks, skis and poles, the board, golf club, surfboard, rowing boat, swimming
cap and goggles, basketball, barbell, bicycles, cartwheel, wrestling, water polo, handball, juggling; the lotus
position, the bath, the bed)."""

import math

from sets3d_b._people_figure import *  # noqa: F401,F403
from sets3d_b._people_engine import Who, bust, head, HAIRS, hair_mass
from sets3d_b._people_hats import *  # noqa: F401,F403
from sets3d_b._people_props import METAL, DARK, WOOD, GOLD_M
from sets3d_b._people_activity import wheel, who_of, TOPS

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
    """🤺 fencing: the white fencing suit, the black mesh mask hiding the face, the lunge forward with the foil
    pointed ahead, the back arm raised behind."""
    who = Who(tone, 'n', hair='none')
    mask = [path(cd([(30, 30), (40, 16), (64, 12), (88, 16), (98, 30), (98, 70), (88, 86), (64, 92), (40, 86), (30, 70)]),
                 art.ball(ramp('#3a3f4c'), .38, .3, .85))]
    for x in range(38, 92, 6):
        mask.append(path(pd(strip([(x, 22), (x, 84)], .7, .01)), '#22262f', .7))
    mask += vol(art, [(36, 86), (64, 92), (92, 86), (94, 98), (64, 104), (34, 98)], ramp('#f4f6f9'), '#ffffff', .4, .3, .9, edge=.3, hl=.2)
    pose = Pose(neck=(66, 44), pelvis=(72, 74), sw=10, ww=8, hw=9.4, turn=-1, near=1, tilt=-4,
                arms=[(-1, (52, 52), (38, 54), 'fist', 'front'), (1, (86, 40), (92, 26), 'open')],
                legs=[(-1, (52, 90), (40, 112), (30, 114)), (1, (86, 92), (98, 112), (104, 116))])
    foil = [path(pd(strip([(36, 54), (2, 50)], 1.2, .02)), art.lin([(0, '#f4f6f9'), (1, '#9aa2ae')], 0, 0, 1, 0))]
    foil.append(path(cd(ellipse_pts(38, 54.5, 2, 5, 12)), art.ball(METAL, .35, .3, .8)))
    out = [ground_shadow(art, 66, 117, 40, 3.2)]
    return out + figure(art, who, pose, top='#f4f6f9', bottom='#f4f6f9', shoes='#f4f6f9', on_head=mask, front=foil)


@reg('1f3c7')
def horse_racing(art, tone, g):
    """🏇 horse racing: a galloping brown racehorse seen from the side, the jockey crouched high in the saddle in
    bright silks and helmet."""
    out = [ground_shadow(art, 64, 120, 50, 3.4)]
    hc = ramp('#9a5a2e')
    body_ = (('ell', 64, 76, 30, 14, -4), ('cap', (30, 74), (14, 48), 8.5, 6), ('ell', 12, 46, 9, 6.4, -30),
             ('cap', (40, 82), (28, 100), 5, 3.6), ('cap', (28, 100), (14, 104), 3.6, 3),
             ('cap', (48, 84), (46, 104), 5, 3.6), ('cap', (46, 104), (40, 116), 3.6, 3),
             ('cap', (86, 82), (98, 100), 6, 3.6), ('cap', (98, 100), (110, 108), 3.6, 3),
             ('cap', (80, 84), (78, 104), 6, 3.6), ('cap', (78, 104), (86, 116), 3.6, 3))
    reg_ = biggest(outline(body_, 1.2, .5))
    out += vol(art, list(reg_[0]), hc, '#ffc890', .38, .25, .85, edge=.35, hl=.3, bs=True)
    mane = [(28, 60), (18, 42), (22, 38), (34, 54), (42, 64)]
    out += vol(art, mane, ramp('#3a2010'), '#8a6040', .4, .3, .85, edge=.3, hl=.2)
    out += vol(art, [(92, 70), (110, 64), (122, 76), (118, 90), (106, 80)], ramp('#3a2010'), '#8a6040', .4, .3, .85, edge=.3, hl=.2)
    out.append(circle(12, 44, 1.6, '#22262f'))
    out += vol(art, [(14, 34), (16, 26), (20, 34)], hc, '#ffc890', .4, .3, .85, edge=.3, hl=0)
    out += vol(art, [(56, 64), (78, 62), (80, 72), (58, 74)], ramp('#f4f6f9'), '#ffffff', .4, .3, .9, edge=.3, hl=.2)
    for x, y in ((14, 104), (40, 116), (110, 108), (86, 116)):
        out.append(ellipse(x, y, 3.4, 2, '#3a3f4c'))
    who = Who(tone, 'n', hair='none')
    pose = Pose(neck=(54, 34), pelvis=(70, 52), sw=8.6, ww=7, hw=8, turn=-1, near=1, tilt=-20,
                arms=[(-1, (44, 46), (32, 54), 'fist'), (1, (56, 48), (36, 56), 'fist')],
                legs=[(-1, (60, 62), (70, 72), (64, 74)), (1, (62, 64), (72, 74), (66, 76))])
    silks = [(c) for c in ('#ffc21a',)]
    out += figure(art, who, pose, top='#e2343a', bottom='#f4f6f9', shoes='#22262f', on_head=helmet(art, '#ffc21a', 36))
    out.append(path(pd(strip([(32, 54), (14, 50)], 1.2, .02)), '#3a2010'))
    return out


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
    for dx in (0, 4):
        out.append(path(pd(strip([(28 + dx, 110 - dx * .3), (104 + dx, 92 - dx * .3)], 2.4, .2)), art.lin([(0, '#3a7ae0'), (1, '#e2343a')], 0, 0, 1, 0)))
    for x0, y0 in ((38, 66), (46, 70)):
        out.append(path(pd(strip([(x0, y0), (x0 + 50, y0 + 24)], 1.4, .02)), '#5d6573'))
    hat = helmet(art, '#3a7ae0', 36) + goggles(art, 56, '#ffb020')
    return out + figure(art, who, pose, top='#e2343a', bottom='#22262f', shoes='#3a3f4c', on_head=hat, face='small')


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
    return out + figure(art, who, pose, top='#2fb57a', bottom='#3a3f4c', shoes='#22262f', on_head=hat, face='small')


@reg('1f3cc')
def golfing(art, tone, g):
    """🏌️ golfing: at the top of the backswing, the club raised over the shoulder, the eyes on the ball on its tee, a
    cap, a polo shirt."""
    g = g or 'n'
    who = who_of(tone, g, 'pony')
    pose = Pose(neck=(62, 38), pelvis=(66, 70), sw=10.5, ww=8, hw=9.4, turn=-.6, near=1, tilt=-6,
                arms=[(-1, (68, 46), (82, 36), 'fist', 'front'), (1, (78, 48), (84, 38), 'fist')],
                legs=[(-1, (58, 92), (54, 112), (47, 116)), (1, (72, 92), (76, 112), (83, 116))])
    club = [path(pd(strip([(84, 36), (108, 8)], 1.6, .02)), '#5d6573'), path(cd([(104, 10), (114, 2), (120, 6), (110, 14)], k=.7), art.ball(METAL, .35, .3, .8))]
    out = [path(cd([(-2, 116), (64, 113), (130, 116), (130, 130), (-2, 130)], k=.6), art.lin([(0, '#7ad25a'), (1, '#3a9a3a')]))]
    out.append(path(pd([(36, 117), (38, 117), (37.4, 112), (36.6, 112)]), '#ffffff'))
    out.append(circle(37, 109.6, 2.8, art.ball(ramp('#ffffff'), .35, .3, .8)))
    cap = peaked_cap(art, '#f4f6f9', '#d8dde4', '#d8dde4', badge=False)
    return out + figure(art, who, pose, top='#ffc21a', bottom='#5d6573', shoes='#f4f6f9', sleeves='short', on_head=cap,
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
    out += figure(art, who, pose, top=TOPS[g], bottom='#2a8ad6', shoes=None, sleeves='short', legs='shorts')
    out += water(art, 106, .8)[:1]
    return out


@reg('1f6a3')
def rowing(art, tone, g):
    """🚣 rowing a boat: sitting in a small wooden rowing boat on the water, pulling both oars."""
    g = g or 'n'
    who = who_of(tone, g, 'pony')
    pose = Pose(neck=(68, 42), pelvis=(74, 74), sw=10.5, ww=8, hw=9.4, turn=-1, near=1, tilt=6,
                arms=[(-1, (58, 60), (48, 66), 'fist'), (1, (78, 62), (56, 70), 'fist')],
                legs=[(-1, (52, 70), (42, 86), (36, 88)), (1, (54, 72), (44, 88), (38, 90))])
    out = figure(art, who, pose, top=TOPS[g], bottom=JEANS_, shoes=None, sleeves='short')
    oar = [path(pd(strip([(50, 66), (110, 108)], 2.2, .02)), art.tube(WOOD, 0, 0, 1, 0)),
           path(cd([(104, 102), (124, 112), (122, 118), (102, 110)], k=.7), art.ball(WOOD, .35, .3, .8))]
    boat = vol(art, [(4, 82), (124, 82), (114, 100), (96, 106), (30, 106), (14, 100)], ramp('#b8743a'), '#ffd8a0', .4, .25, .9,
               edge=.3, hl=.3)
    boat += vol(art, [(4, 82), (124, 82), (122, 87), (6, 87)], ramp('#e8b060'), '#fff0c0', .4, .3, .9, edge=.25, hl=.2)
    boat += pcrease(art, [(16, 95), (64, 97), (112, 95)], 1.6, '#7a4418', .4, soft=False)
    return out + boat + oar + water(art, 104, .9)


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
    arm = (('cap', (86, 74), (72, 34), 6.2, 5), ('cap', (72, 34), (36, 30), 5, 4.2), ('ell', 30, 32, 6.4, 4.6, -10))
    reg_ = biggest(outline(arm, 1.1, .5))
    out += vol(art, list(reg_[0]), m, lighter(m['light'], .3), .4, .25, .9, edge=.35, hl=0, bs=True)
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
    out += figure(art, who, pose, top='#ff8a2b', bottom='#ff8a2b', shoes='#f4f6f9', sleeves='none', legs='shorts')
    out += ball(art, 32, 96, 10, '#ff8a2b')
    out.append(ellipse(32, 117, 8, 2, '#000000', .15))
    return out


@reg('1f3cb')
def lifting(art, tone, g):
    """🏋️ lifting weights: standing square, the barbell pressed overhead with both arms straight, big plates at the
    ends, a determined face."""
    g = g or 'n'
    who = who_of(tone, g, 'pony')
    pose = Pose(neck=(64, 44), pelvis=(64, 76), sw=12, ww=8.6, hw=10, turn=0, near=1,
                arms=[(-1, (44, 34), (38, 18), 'fist'), (1, (84, 34), (90, 18), 'fist')],
                legs=[(-1, (52, 96), (48, 114), (42, 118)), (1, (76, 96), (80, 114), (86, 118))])
    out = [ground_shadow(art, 64, 119, 34, 3)]
    out += figure(art, who, pose, top='#e2343a', bottom='#22262f', shoes='#3a3f4c', sleeves='none', legs='shorts', face='focus')
    out.append(path(pd(strip([(6, 17), (122, 17)], 2.6, .02)), art.tube(METAL, 0, 0, 1, 0)))
    for x in (14, 114):
        out += vol(art, [(x - 5, 2), (x + 5, 2), (x + 5, 32), (x - 5, 32)], ramp('#2a2d36'), '#6a7080', .4, .3, .9, edge=.3, hl=.3, k=.6)
    return out


def bicycle(art, frame='#e2343a', mtb=False):
    out = []
    r = 17
    out += wheel(art, 28, 100, r, spokes=0 if mtb else 6, tire='#2a2d36' if not mtb else '#3a2d26')
    out += wheel(art, 100, 100, r, spokes=0 if mtb else 6, tire='#2a2d36' if not mtb else '#3a2d26')
    f = art.tube(ramp(frame), 0, 0, 1, 0)
    for a, b in (((28, 100), (54, 100)), ((54, 100), (88, 70)), ((54, 100), (48, 66)), ((48, 66), (90, 66)), ((90, 66), (100, 100)),
                 ((28, 100), (48, 66)), ((88, 60), (92, 70))):
        out.append(path(pd(strip([a, b], 2.4, .02)), f))
    out += vol(art, [(40, 62), (54, 60), (54, 65), (42, 66)], ramp('#22262f'), '#6a7080', .4, .3, .9, edge=.3, hl=.2, k=.6)
    out.append(path(pd(strip([(84, 58), (94, 56)], 2.4, .02)), '#22262f'))
    out.append(circle(54, 100, 4, art.ball(METAL, .35, .3, .8)))
    return out


def rider_pose(dx=0):
    return Pose(neck=(78 + dx, 38), pelvis=(54 + dx, 58), sw=10, ww=8, hw=9.4, turn=-1, near=1, tilt=-30,
                arms=[(-1, (84 + dx, 52), (90 + dx, 58), 'fist'), (1, (90 + dx, 48), (92 + dx, 58), 'fist')],
                legs=[(-1, (72 + dx, 76), (60 + dx, 96), (66 + dx, 100)), (1, (68 + dx, 70), (56 + dx, 90), (62 + dx, 94))])


@reg('1f6b4')
def biking(art, tone, g):
    """🚴 biking: a road cyclist leaning low over the handlebars of a red racing bike, a streamlined helmet."""
    g = g or 'n'
    who = who_of(tone, g, 'pony')
    out = [ground_shadow(art, 64, 119, 52, 3)]
    out += bicycle(art, '#e2343a')
    out += figure(art, who, rider_pose(-2), top=TOPS[g], bottom='#22262f', shoes='#3a3f4c', sleeves='short', legs='shorts',
                  on_head=helmet(art, '#ffc21a', 36), face='focus')
    return out


@reg('1f6b5')
def mountain_biking(art, tone, g):
    """🚵 mountain biking: riding a sturdy green mountain bike with knobbly tyres down a rocky brown trail."""
    g = g or 'n'
    who = who_of(tone, g, 'pony')
    out = [path(cd([(-2, 108), (30, 112), (70, 116), (130, 112), (130, 130), (-2, 130)], k=.6), art.lin([(0, '#b8865a'), (1, '#7a5230')]))]
    for x, y, r in ((12, 114, 4), (118, 112, 3.4)):
        out.append(ellipse(x, y, r * 1.4, r, art.ball(ramp('#9aa2ae'), .35, .3, .8)))
    out += bicycle(art, '#2fb57a', mtb=True)
    out += figure(art, who, rider_pose(-2), top='#ff8a2b', bottom='#3a3f4c', shoes='#3a3f4c', sleeves='short', legs='shorts',
                  on_head=helmet(art, '#3a7ae0', 36, visor='#2a2d36'), face='focus')
    return out


@reg('1f938')
def cartwheel(art, tone, g):
    """🤸 doing a cartwheel: upside down on one hand, the body tilted, the legs flung wide in a V."""
    g = g or 'n'
    who = who_of(tone, g, 'pony')
    pose = Pose(neck=(60, 82), pelvis=(66, 52), sw=10, ww=8, hw=9.2, turn=0, near=1, tilt=176,
                arms=[(-1, (50, 100), (46, 116), 'open'), (1, (76, 98), (88, 108), 'open')],
                legs=[(-1, (54, 32), (40, 14), (34, 8)), (1, (80, 36), (96, 22), (102, 16))])
    out = [ground_shadow(art, 62, 119, 26, 2.6)]
    return out + figure(art, who, pose, top=TOPS[g], bottom='#3a3f4c', shoes='#f4f6f9', sleeves='short')


@reg('1f93c')
def wrestling(art, tone, g, tone2=None):
    """🤼 people wrestling: two wrestlers face to face, gripping each other's shoulders, in singlets of two
    colours."""
    g = g or 'n'
    out = [ground_shadow(art, 64, 119, 50, 3)]
    for side, col in ((-1, '#e2343a'), (1, '#3a7ae0')):
        who = who_of(tone if side < 0 or tone2 is None else tone2, g, 'pony')
        s = side
        pose = Pose(neck=(64 + s * 18, 42), pelvis=(64 + s * 26, 72), sw=10, ww=8, hw=9.4, turn=-s, near=1 if s < 0 else -1, tilt=s * 12,
                    arms=[(-s, (64 + s * 8, 50), (64 - s * 4, 42), 'fist', 'front'), (s, (64 + s * 10, 60), (64 - s * 2, 58), 'fist')],
                    legs=[(-s, (64 + s * 18, 92), (64 + s * 12, 114), (64 + s * 4, 116)), (s, (64 + s * 32, 92), (64 + s * 38, 112), (64 + s * 30, 116))])
        fig = figure(art, who, pose, top=col, bottom=col, shoes='#3a3f4c', sleeves='none', legs='shorts', face='focus')
        out += fig
    return out


@reg('1f93d')
def water_polo(art, tone, g):
    """🤽 playing water polo: head and shoulders above the water, one arm raised throwing the yellow ball, a
    swimming cap."""
    g = g or 'n'
    who = Who(tone, g, hair='none')
    m = who.m
    arm = [(['cap', (82, 100), (96, 62), 6, 5], ['cap', (96, 62), (100, 36), 5, 4.2])]
    out = []
    shapes = (('cap', (84, 102), (98, 64), 6.4, 5), ('cap', (98, 64), (100, 40), 5, 4.2), ('ell', 100, 36, 5.6, 6, 0))
    reg_ = biggest(outline(shapes, 1.1, .5))
    out += vol(art, list(reg_[0]), m, lighter(m['light'], .3), .4, .25, .9, edge=.35, hl=0, bs=True)
    out += ball(art, 102, 22, 10, '#ffd23a', '#2a5ad0', 'polo')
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
    out += figure(art, who, pose, top='#3a7ae0', bottom='#22262f', shoes='#f4f6f9', sleeves='short', legs='shorts', face='focus')
    out += ball(art, 96, 14, 8, '#ffd23a', '#e2343a', 'polo')
    return out


@reg('1f939')
def juggling(art, tone, g):
    """🤹 juggling: three coloured balls arcing above the hands, the eyes looking up, a bright top."""
    g = g or 'n'
    who = who_of(tone, g, 'pony')
    pose = Pose(neck=(64, 42), pelvis=(64, 74), sw=11.5, ww=8.6, hw=10, turn=0, near=1,
                arms=[(-1, (46, 62), (38, 52), 'open'), (1, (82, 62), (90, 52), 'open')],
                legs=[(-1, (57, 96), (56, 114), (51, 118)), (1, (71, 96), (72, 114), (77, 118))])
    out = [ground_shadow(art, 64, 119, 26, 3)]
    out += figure(art, who, pose, top='#9a4ad0', bottom='#3a3f4c', face='happy')
    for x, y, c in ((30, 30, '#e2343a'), (64, 8, '#ffc21a'), (98, 28, '#2fb57a')):
        out.append(circle(x, y, 7, art.ball(ramp(c), .35, .3, .8)))
        out.append(circle(x - 2.4, y - 2.6, 1.6, WHITE, .7))
    return out


@reg('1f9d8')
def lotus(art, tone, g):
    """🧘 in lotus position: sitting cross-legged facing us, the back straight, the hands resting on the knees in a
    mudra, eyes closed in calm."""
    g = g or 'n'
    who = who_of(tone, g, 'bun')
    pose = Pose(neck=(64, 44), pelvis=(64, 80), sw=11.5, ww=8.6, hw=10.5, turn=0, near=1,
                arms=[(-1, (46, 72), (34, 94), 'open'), (1, (82, 72), (94, 94), 'open')],
                legs=[(-1, (30, 100), (70, 106), None), (1, (98, 100), (58, 108), None)])
    out = [ground_shadow(art, 64, 114, 40, 3.4)]
    out += vol(art, [(20, 112), (64, 106), (108, 112), (104, 120), (64, 124), (24, 120)], ramp('#8a5ad0'), '#d8c0ff', .4, .3, .9,
               edge=.3, hl=.2)
    return out + figure(art, who, pose, top='#2fb59a', bottom='#f4f6f9', shoes=None, face='serene')


@reg('1f6c0')
def bath(art, tone, g):
    """🛀 taking a bath: lying back in a white tub full of foam bubbles, the head and a hand out of the water."""
    who = Who(tone, 'n', hair='person')
    with lod(.6):
        parts = bust(art, who, who.m, kind='none', face='serene')
    out = [tr(parts, 14, 6, .62)]
    out += vol(art, [(10, 70), (118, 70), (114, 104), (100, 112), (28, 112), (14, 104)], ramp('#f4f6f9'), '#ffffff', .4, .25, .9,
               edge=.3, hl=.3)
    for x in (24, 104):
        out += vol(art, [(x - 4, 110), (x + 4, 110), (x + 3, 120), (x - 3, 120)], GOLD_M, '#fff2a0', .4, .3, .9, edge=.3, hl=.2, k=.6)
    out.append(path(cd(ellipse_pts(64, 72, 52, 6, 20)), art.lin([(0, '#bfe8fb'), (1, '#7ccaf2')])))
    for x, y, r in ((22, 70, 8), (34, 64, 9), (90, 64, 9), (104, 68, 8), (114, 66, 6), (78, 68, 7), (48, 70, 6)):
        out.append(circle(x, y, r, art.ball(ramp('#eef6fc'), .35, .3, .85)))
        out.append(circle(x - r * .35, y - r * .4, r * .2, '#ffffff', .9))
    out += vol(art, [(10, 70), (118, 70), (118, 76), (10, 76)], ramp('#e8edf3'), '#ffffff', .4, .3, .9, edge=.3, hl=.2, k=.6)
    out.append(path(pd(strip([(112, 70), (112, 36), (100, 30)], 3, .05)), art.tube(METAL, 0, 0, 1, 0)))
    for x, y in ((100, 40), (104, 48)):
        out.append(circle(x, y, 2, '#8fd0f5', .8))
    return out


@reg('1f6cc')
def in_bed(art, tone, g):
    """🛌 in bed: asleep under a blue blanket, the head on a white pillow, eyes closed."""
    who = Who(tone, 'n', hair='person')
    out = []
    out += vol(art, [(4, 60), (14, 52), (20, 60), (20, 112), (8, 112)], ramp('#b8743a'), '#ffd8a0', .4, .3, .9, edge=.3, hl=.3, k=.6)
    out += vol(art, [(14, 82), (122, 82), (124, 104), (14, 104)], ramp('#e8edf3'), '#ffffff', .4, .3, .9, edge=.3, hl=.2, k=.6)
    out += vol(art, [(18, 60), (50, 58), (54, 76), (20, 80)], ramp('#ffffff'), '#ffffff', .4, .3, .9, edge=.3, hl=.3)
    with lod(.6):
        parts = bust(art, who, who.m, kind='none', face='sleep')
    out.append(group([tr(parts, 0, 0, 1)], 'translate(10 30) rotate(-14) scale(.46)'))
    out += vol(art, [(42, 74), (70, 66), (100, 68), (124, 74), (124, 100), (40, 100)], ramp('#3a7ae0'), '#b8d4ff', .4, .25, .9,
               edge=.3, hl=.3)
    out += pcrease(art, [(46, 78), (80, 76), (120, 80)], 2, '#ffffff', .6, soft=False)
    out += vol(art, [(6, 104), (124, 104), (124, 116), (6, 116)], ramp('#9a5a2e'), '#ffd8a0', .4, .3, .9, edge=.3, hl=.2, k=.6)
    out.append(path(pd(strip([(14, 116), (14, 124)], 4, .02)), '#7a4418'))
    out.append(path(pd(strip([(116, 116), (116, 124)], 4, .02)), '#7a4418'))
    for x, y, s in ((60, 40, 7), (72, 28, 5.5), (82, 18, 4.4)):
        out.append(path(pd(strip([(x, y), (x + s, y), (x, y + s), (x + s, y + s)], 1.4, .02)), '#7a8aa0'))
    return out
