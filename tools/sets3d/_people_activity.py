"""SavEmojis Color 3D (B) — people: person-activity (walking, standing, kneeling, running, the white cane and the
wheelchairs, dancing, levitating, bunny ears, the steamy room, climbing, massage, haircut).

The figures face LEFT (as Unicode shows them); the ➡️ sequences are mirrored by people.py."""

import math

from sets3d._people_figure import *  # noqa: F401,F403
from sets3d._people_engine import Who, GENDER_CLOTH, bust, body, head, HAIRS
from sets3d._people_hats import *  # noqa: F401,F403
from sets3d._people_props import METAL, DARK, WOOD, GOLD_M
from sets3d._people_hands import hand

SINGLE = {}


def reg(*keys):
    def f(fn):
        for k in keys:
            SINGLE[k] = fn
        return fn
    return f


def who_of(tone, g, w='pony', n='person', m='man', **kw):
    g = g or 'n'
    return Who(tone, g, hair={'n': n, 'm': m, 'w': w}[g], **kw)


TOPS = {'n': '#2fb59a', 'm': '#4a86e6', 'w': '#e8577a'}
JEANS = '#3b5a8c'


def stride_pose(arms=None):
    """Walking to the left in profile: the torso narrow and leaning a little forward, the near leg stepping forward on
    its heel, the far leg pushing off behind on its toes, the arms swinging the other way of the legs."""
    pose = Pose(neck=(59, 38), pelvis=(65, 70), sw=7.2, ww=6.2, hw=7.4, turn=-1, near=1, chest=2.4,
                arms=arms or [(-1, (50, 55), (41, 60), 'fist'), (1, (75, 56), (84, 62), 'fist')],
                legs=[(-1, (73, 91), (89, 106), (86.5, 115.5)), (1, (55, 89), (41, 107), (31, 104.5))])
    pose.hturn = -.95
    return pose


@reg('1f6b6')
def walking(art, tone, g):
    """🚶 walking to the left in profile: a long stride, the arms swinging the other way."""
    g = g or 'n'
    who = who_of(tone, g)
    return [ground_shadow(art, 62, 117, 28, 3.2)] + figure(art, who, stride_pose(), top=TOPS[g], bottom=JEANS)


@reg('1f9cd')
def standing(art, tone, g):
    """🧍 standing straight, seen from the front, the arms relaxed at the sides."""
    g = g or 'n'
    who = who_of(tone, g, 'wb')
    pose = Pose(neck=(64, 37), pelvis=(64, 71), sw=12, ww=9, hw=10.5, turn=0, near=1,
                arms=[(-1, (46, 57), (45, 76), 'open'), (1, (82, 57), (83, 76), 'open')],
                legs=[(-1, (58, 93), (58.5, 112), (54, 116)), (1, (70, 93), (69.5, 112), (74, 116))])
    return [ground_shadow(art, 64, 117, 24, 3)] + figure(art, who, pose, top=TOPS[g], bottom=JEANS)


@reg('1f9ce')
def kneeling(art, tone, g):
    """🧎 kneeling upright on both knees, seen from the side facing left, the hands resting on the thighs."""
    g = g or 'n'
    who = who_of(tone, g)
    pose = Pose(neck=(60, 48), pelvis=(64, 82), sw=9, ww=8, hw=9.4, turn=-1, near=1,
                arms=[(-1, (60, 66), (56, 80), 'none'), (1, (63, 66), (55, 83), 'open')],
                legs=[(-1, (58, 104), (78, 109), (88, 114)), (1, (54, 106), (76, 112), (88, 116))])
    # one hand resting flat on the thigh, fingers down (the far one behind it: no lump of two hands)
    return [ground_shadow(art, 70, 117, 30, 3)] + figure(art, who, pose, top=TOPS[g], bottom=JEANS, hide_far_hand=True)


@reg('1f3c3')
def running(art, tone, g):
    """🏃 running to the left: the body leaning into the stride, the front knee lifted, the back leg pushing off, the
    arms bent and pumping, fists closed."""
    g = g or 'n'
    who = who_of(tone, g)
    # in profile, leaning into the run; the arms bent at right angles and pumping in opposite phase: the far one
    # forward with the fist up in front, the near one back with the elbow behind
    pose = Pose(neck=(55, 38), pelvis=(67, 69), sw=7.6, ww=6.6, hw=7.8, turn=-1, near=1, tilt=-8, chest=2,
                arms=[(-1, (47, 57), (36, 49), 'fist'), (1, (76, 54), (82, 66), 'fist')],
                legs=[(-1, (82, 86), (98, 98), (101, 106)), (1, (50, 82), (56, 101), (47, 106))])
    pose.hturn = -.95
    return [ground_shadow(art, 66, 116, 30, 3)] + figure(art, who, pose, top=TOPS[g], bottom='#2c3a52', sleeves='short',
                                                         legs='shorts', face='small')


@reg('1f9af')
def white_cane(art, tone, g):
    """🧑‍🦯 walking with a white cane: the arm reaching forward, the long white cane with its red tip sweeping the
    ground ahead."""
    g = g or 'n'
    who = who_of(tone, g)
    pose = stride_pose([(-1, (49, 56), (40, 62), 'fist'), (1, (75, 56), (84, 62), 'fist')])
    # a thick white cane with a cool grey shade side and edge (it reads on white), the long red band at the tip
    cane = [path(pd(strip([(41, 61), (12, 116)], 4.4, .02)), '#9aa6b4')]
    cane.append(path(pd(strip([(41, 61), (12, 116)], 3.4, .02)), art.lin([(0, '#ffffff'), (.55, '#eef1f5'), (1, '#c3ccd6')], 0, 0, 1, .3)))
    cane.append(path(pd(strip([(18.5, 103.5), (12, 116)], 4.2, .02)), art.lin([(0, '#f0484e'), (1, '#b81e26')], 0, 0, 1, .3)))
    cane.append(path(pd(strip([(42, 59), (37, 69)], 4.2, .05)), '#22262f'))
    return [ground_shadow(art, 60, 117, 34, 3.2)] + figure(art, who, pose, top=TOPS[g], bottom=JEANS, front=cane)


def wheel(art, cx, cy, r, tire='#2a2d36', hub=METAL, spokes=8, rim=None):
    """A wheel: a dark tyre with a rounded profile, a silver rim, spokes, a hub."""
    out = [path(ring_d(cx, cy, r, r - 3.2), art.ball(ramp(tire), .35, .3, .9), evenodd=True)]
    out.append(path(ring_d(cx, cy, r - 3.2, r - 5), art.ball(rim or hub, .35, .3, .9), evenodd=True))
    k0 = len(out)
    for i in range(spokes):
        a = math.pi * i / spokes
        out.append(path(pd(strip([(cx - (r - 4) * math.cos(a), cy - (r - 4) * math.sin(a)),
                                  (cx + (r - 4) * math.cos(a), cy + (r - 4) * math.sin(a))], .8, .02)), '#9aa2ae'))
    out[k0:] = mark('spokes', out[k0:], cx=cx, cy=cy)
    out.append(circle(cx, cy, max(2, r * .16), art.ball(hub, .35, .3, .8)))
    return mark('wheel', out, cx=cx, cy=cy, r=r)


def seated_pose(x=0, arm=None):
    """Sitting upright on a seat facing left: thighs forward, shins down."""
    return Pose(neck=(66 + x, 36), pelvis=(70 + x, 70), sw=10, ww=8, hw=9.6, turn=-1, near=1,
                arms=arm or [(-1, (64 + x, 56), (52 + x, 64), 'fist'), (1, (78 + x, 54), (72 + x, 68), 'fist')],
                legs=[(-1, (46 + x, 74), (44 + x, 98), (36 + x, 101)), (1, (48 + x, 76), (46 + x, 100), (37 + x, 103))])


@reg('1f9bc')
def motor_wheelchair(art, tone, g):
    """🦼 in a motorized wheelchair: a padded seat on a powered base, the battery box under it, small front casters,
    the hand on the joystick."""
    g = g or 'n'
    who = who_of(tone, g)
    pose = seated_pose(-2, [(-1, (62, 56), (52, 62), 'fist'), (1, (76, 54), (70, 66), 'fist')])
    out = [ground_shadow(art, 64, 119, 38, 3.4)]
    frame = ramp('#3a6ad0')
    out += vol(art, [(56, 84), (98, 84), (100, 96), (54, 96)], ramp('#2a2d36'), '#6a7080', .4, .3, .9, edge=.3, hl=.2, k=.5)
    out += vol(art, [(58, 66), (94, 64), (96, 76), (58, 78)], ramp('#454b58'), '#8a90a0', .4, .3, .9, edge=.3, hl=.25, k=.5)
    out += vol(art, [(86, 30), (94, 30), (96, 72), (88, 74)], ramp('#454b58'), '#8a90a0', .35, .2, .9, edge=.3, hl=.25, k=.5)
    out += figure(art, who, pose, fit=False, top=TOPS[g], bottom=JEANS, head_s=.46)
    out.append(path(pd(strip([(52, 64), (50, 72), (54, 80)], 2.4, .05)), '#22262f'))
    out.append(circle(52, 62, 2.6, '#e2343a'))
    out += vol(art, [(44, 76), (58, 76), (60, 80), (44, 80)], frame, '#9ac0ff', .4, .3, .9, edge=.3, hl=.2, k=.5)
    # the frame: a blue tube from under the seat down to the front caster and to the footrest under the feet, the
    # battery box with its light, the armrest under the hand on the joystick
    out.append(path(pd(strip([(60, 92), (50, 100), (41, 108)], 3.4, .05)), art.tube(frame, 0, 0, 1, 0)))
    out.append(path(pd(strip([(56, 84), (46, 96), (40, 103)], 3, .05)), art.tube(frame, 0, 0, 1, 0)))
    out += vol(art, [(22, 101), (46, 101), (47, 105), (21, 105)], ramp('#454b58'), '#8a90a0', .4, .3, .9, edge=.3, hl=.2, k=.5)
    out += vol(art, [(66, 98), (98, 98), (100, 112), (64, 112)], ramp('#2a2d36'), '#7a8090', .4, .3, .9, edge=.35, hl=.25, k=.5)
    out.append(circle(70, 102, 1.8, '#5ae07a'))
    out += vol(art, [(50, 66), (78, 66), (78, 70), (50, 70)], ramp('#454b58'), '#8a90a0', .4, .3, .9, edge=.3, hl=.2, k=.5)
    out += wheel(art, 40, 110, 7, rim=ramp('#5d6573'), spokes=0)
    out += wheel(art, 84, 102, 16, rim=ramp('#5d6573'), spokes=0)
    return fit_top(out, -3.5, base=119)


@reg('1f9bd')
def manual_wheelchair(art, tone, g):
    """🦽 in a manual wheelchair: the big rear wheel with its hand rim, the hand pushing it, a small front caster, the
    footrest."""
    g = g or 'n'
    who = who_of(tone, g)
    pose = seated_pose(-4, [(-1, (62, 56), (70, 72), 'fist'), (1, (74, 56), (76, 76), 'fist')])
    out = [ground_shadow(art, 64, 119, 38, 3.4)]
    out += vol(art, [(84, 30), (91, 30), (94, 72), (87, 74)], ramp('#454b58'), '#8a90a0', .35, .2, .9, edge=.3, hl=.25, k=.5)
    out += vol(art, [(56, 66), (92, 64), (94, 74), (56, 76)], ramp('#454b58'), '#8a90a0', .4, .3, .9, edge=.3, hl=.25, k=.5)
    out += figure(art, who, pose, fit=False, top=TOPS[g], bottom=JEANS, head_s=.46)
    out += wheel(art, 78, 94, 24, rim=METAL, spokes=6)
    out.append(path(ring_d(78, 94, 18.5, 16.6), '#c9ced6', evenodd=True))
    out += hand(art, who.m, 'fist', 72, 78, 30, .5)
    out.append(path(pd(strip([(40, 104), (52, 82)], 2.6, .02)), '#9aa2ae'))
    out.append(path(pd(strip([(34, 104), (46, 104)], 2.8, .02)), '#5d6573'))
    out += wheel(art, 44, 112, 6, rim=METAL, spokes=0)
    return fit_top(out, -3.5, base=119)


@reg('1fa70')
def ballet(art, tone, g):
    """🧑‍🩰 a ballet dancer on pointe: the arms raised in a soft oval above the head, a pink tutu, one leg turned out
    in retiré."""
    who = Who(tone, 'n', hair='bun')
    pose = Pose(neck=(64, 40), pelvis=(64, 72), sw=11, ww=7.4, hw=9, turn=0, near=1,
                arms=[(-1, (42, 24), (56, 6), 'open'), (1, (86, 24), (72, 6), 'open')],
                legs=[(-1, (62, 94), (64, 114), (64.5, 119)), (1, (82, 88), (66, 96), None)])
    tutu = [(34, 74), (46, 66), (64, 64), (82, 66), (94, 74), (84, 80), (64, 82), (44, 80)]
    tut = vol(art, tutu, ramp('#ffb0cc'), '#ffe0ec', .38, .3, .9, edge=.35, hl=.3)
    for x in (44, 56, 72, 84):
        tut += pcrease(art, [(64 + (x - 64) * .5, 68), (x, 78)], 1.4, '#e07aa0', .4, soft=False)
    # a leotard with long pink sleeves: the arms make a clear oval above the bun (no skin on skin); deeper pink tights
    # and shoes, matt (no shine on the fabric)
    return [ground_shadow(art, 64, 120, 14, 2.4)] + figure(art, who, pose, top='#ff7aae', bottom='#f59cc0', sleeves='long',
                                                           legs='long', shoes='#e2669a', top_extra=tut, face='serene',
                                                           bottom_hl=0)


@reg('1f483')
def woman_dancing(art, tone, g):
    """💃 a woman dancing: a red flamenco dress swirling out, one arm raised high, the other hand on the hip, a step
    to the side."""
    who = Who(tone, 'w', hair='bun')
    pose = Pose(neck=(62, 34), pelvis=(64, 64), sw=10.5, ww=7, hw=8.6, turn=-.5, near=1, tilt=-6,
                arms=[(-1, (42, 26), (36, 10), 'open'), (1, (78, 52), (70, 62), 'fist')],
                legs=[(-1, (54, 90), (46, 110), (40, 114)), (1, (70, 90), (76, 111), (82, 115))])
    out = [ground_shadow(art, 62, 117, 30, 3)]
    dress = [(56, 58), (70, 58), (82, 74), (100, 92), (108, 102), (94, 104), (80, 100), (64, 104), (44, 100), (28, 104), (24, 96),
             (40, 84), (52, 70)]
    d = ramp('#e2343a')
    skirt_ = vol(art, dress, d, '#ff9a9a', .38, .25, .9, edge=.35, hl=.3)
    for pts in (([(60, 70), (50, 90), (40, 100)]), ([(66, 70), (68, 88), (64, 102)]), ([(72, 70), (84, 88), (96, 100)])):
        skirt_ += pcrease(art, pts, 2, '#9a1222', .35)
    # a red flower with a leaf set in the hair (it reads on every skin, the yellow one melted into the face)
    flower = [ellipse(47, 24, 4.4, 2, art.ball(ramp('#3aa04a'), .35, .3, .8), rot=-35)]
    for k in range(5):
        a_ = math.radians(k * 72 - 90)
        flower.append(circle(53 + 2.6 * math.cos(a_), 21 + 2.6 * math.sin(a_), 2.6, art.ball(ramp('#e8283c'), .35, .3, .8)))
    flower.append(circle(53, 21, 1.5, '#ffd23a'))
    return out + figure(art, who, pose, top='#e2343a', bottom='#e2343a', sleeves='none', legs='bare', shoes='#22262f',
                        top_extra=skirt_) + flower


@reg('1f57a')
def man_dancing(art, tone, g):
    """🕺 a man dancing (disco): one arm pointing up to the sky, the other hand on the hip, the legs apart, a white
    suit with a black shirt."""
    who = Who(tone, 'm', hair='man')
    pose = Pose(neck=(64, 36), pelvis=(64, 68), sw=11, ww=8, hw=9.4, turn=-.4, near=1, tilt=-4,
                arms=[(-1, (46, 32), (34, 14), 'point'), (1, (82, 54), (72, 64), 'fist')],
                legs=[(-1, (54, 90), (44, 110), (36, 114)), (1, (72, 90), (78, 112), (86, 115))])
    out = [ground_shadow(art, 62, 117, 30, 3)]
    shirt = [path(cd([(58, 36), (64, 48), (70, 36), (66, 34), (64, 38), (62, 34)], k=.7), '#22262f')]
    return out + figure(art, who, pose, top='#f4f6f9', bottom='#f4f6f9', shoes='#22262f', top_extra=shirt)


@reg('1f574')
def levitating(art, tone, g):
    """🕴️ a person in a suit levitating: a black suit and hat, hovering upright above their own shadow."""
    who = Who(tone, 'n', hair='man')
    pose = Pose(neck=(64, 38), pelvis=(64, 71), sw=12, ww=9, hw=10, turn=0, near=1,
                arms=[(-1, (51, 55), (50, 70), 'open'), (1, (77, 55), (78, 70), 'open')],
                legs=[(-1, (58.5, 92), (58.5, 108), (55, 111)), (1, (69.5, 92), (69.5, 108), (73, 111))])
    shirt = [path(cd([(60, 37), (64, 50), (68, 37)], k=.7), '#ffffff'), path(cd([(63, 40), (65, 40), (65.6, 50), (64, 52), (62.4, 50)], k=.7), '#22262f')]
    hat = [tr(fedora(art, '#22262f', 32), 0, 0, 1)]
    return [contact_shadow(art, 64, 122, 18, 2.6, .3)] + figure(art, who, pose, top='#2a2d36', bottom='#2a2d36', shoes='#16181e',
                                                               top_extra=shirt, on_head=hat)


@reg('1f46f')
def bunny_ears(art, tone, g, tone2=None):
    """👯 people with bunny ears: two dancers side by side in black outfits with bunny-ear headbands (tone2: the
    second person's skin tone in the two-tone sequences)."""
    g = g or 'n'
    out = []
    for x, t in ((-24, tone), (24, tone if tone2 is None else tone2)):
        who = who_of(t, g, 'wb')
        with lod(.6):
            parts = bust(art, who, '#2a2d36', kind='v', on_head=bunny_band(art))
        out.append(tr(parts, 64 + x - 64 * .62, 34, .62))
    return out


def bunny_band(art):
    out = []
    for s in (-1, 1):
        ear = [(64 + s * 12, 18), (64 + s * 16, 0), (64 + s * 24, -18), (64 + s * 30, -14), (64 + s * 26, 4), (64 + s * 20, 20)]
        out += vol(art, ear if s > 0 else ear[::-1], ramp('#2a2d36'), '#6a7080', .4, .3, .9, edge=.3, hl=.3)
        inner = [(64 + s * 16, 14), (64 + s * 19, 0), (64 + s * 24, -12), (64 + s * 26, -9), (64 + s * 23, 4), (64 + s * 19, 15)]
        out.append(path(cd(inner if s > 0 else inner[::-1]), '#ff9ab8'))
    out.append(path(pd(strip(smooth_pts([(34, 32), (64, 18), (94, 32)], 5, False), 3, .1)), '#2a2d36'))
    return out


@reg('1f9d6')
def steamy(art, tone, g):
    """🧖 in a steamy room: a towel wrapped round the head, eyes closed in bliss, wisps of steam rising."""
    g = g or 'n'
    # the hair shows under the towel: the person's tousled cut at the temples, the man's short sideburns, the woman's
    # long locks falling onto the shoulders
    who = who_of(tone, g, 'wb', n='person', m='man')
    towel = ramp('#f6f7fa')
    t = [(30, 46), (28, 28), (38, 12), (56, 4), (76, 5), (94, 14), (102, 30), (100, 46), (86, 40), (64, 38), (42, 40)]
    on_head = vol(art, t, towel, '#a8b8cc', .38, .25, .85, edge=.4, hl=.3)
    on_head += pcrease(art, [(36, 36), (60, 22), (92, 30)], 2.2, '#b8c0cc', .45) + pcrease(art, [(44, 14), (70, 12), (90, 22)], 2, '#b8c0cc', .4)
    steam = []
    for x, y in ((14, 40), (114, 50), (20, 80)):
        steam.append(path(pd(strip(smooth_pts([(x, y + 18), (x - 4, y + 9), (x + 4, y), (x, y - 9)], 5, False), 4, .3)), '#c8d4e2', .7))
    return bust(art, who, '#f4f6f9', kind='none', on_head=on_head, face='serene', front=steam)


@reg('1f9d7')
def climbing(art, tone, g):
    """🧗 climbing a rock wall: reaching up to a hold, the feet on lower holds, a harness."""
    g = g or 'n'
    who = who_of(tone, g)
    wall = [path(cd([(70, 0), (128, 0), (128, 128), (84, 128), (80, 100), (86, 70), (78, 40)], k=.8), art.lin([(0, '#c8a880'), (1, '#8a6a48')], 0, 0, 1, 0))]
    # many colourful holds; the climber a little smaller and lower (the hair clear of the top), on a rope
    for x, y, c in ((80, 21, '#e2343a'), (88, 55, '#3a7ae0'), (89, 91, '#ffc21a'), (92, 108, '#2fb57a'), (108, 30, '#9a52c8'),
                    (116, 64, '#ff8a2b'), (104, 84, '#e2343a'), (118, 112, '#3a7ae0'), (112, 8, '#2fb57a')):
        wall.append(ellipse(x, y, 5, 3.6, art.ball(ramp(c), .35, .3, .8)))
    rope = [path(pd(strip([(100, -2), (90, 30), (78, 62), (70, 76)], 2.6, .02)), art.lin([(0, '#3aa0f0'), (1, '#1a6ac0')], 0, 0, 1, 0))]
    slack = [path(pd(strip([(70, 76), (64, 96), (66, 114), (60, 130)], 2.6, .02)), art.lin([(0, '#3aa0f0'), (1, '#1a6ac0')], 0, 0, 1, 0))]
    pose = Pose(neck=(66, 40), pelvis=(70, 72), sw=10, ww=8, hw=9, turn=.8, near=1, tilt=8,
                arms=[(-1, (68, 22), (82, 12), 'fist'), (1, (82, 52), (90, 50), 'fist')],
                legs=[(-1, (64, 92), (86, 90), (92, 90)), (1, (78, 96), (84, 114), (92, 108))])
    fig = figure(art, who, pose, fit=False, top='#ff8a2b', bottom='#5d6573', belt='#22262f')
    return wall + rope + [tr(fig, 6, 10, .9)] + slack


@reg('1f486')
def massage(art, tone, g):
    """💆 getting a massage: eyes closed in bliss, two hands (of the masseur, a tone deeper) pressing the temples."""
    g = g or 'n'
    who = who_of(tone, g, 'wb')
    m = who.m
    # the masseur's hands a tone deeper than the face, but a step LIGHTER on the darkest tones (on black hair a
    # deeper hand would vanish)
    dp = {'': .5, '1f3fb': .5, '1f3fc': .45, '1f3fd': .2, '1f3fe': -.35, '1f3ff': -.5}[tone]
    hands = hand(art, m, 'back', 30, 40, 40, 1.05, deep=dp, spread=.3) + hand(art, m, 'back', 98, 40, -40, 1.05, flip=True, deep=dp, spread=.3)
    return bust(art, who, '#f4f6f9', kind='crew', face='serene', front=hands)


@reg('1f487')
def haircut(art, tone, g):
    """💇 getting a haircut: a hairdresser's cape over the shoulders, scissors and a comb at the hair."""
    g = g or 'n'
    who = who_of(tone, g, 'wb')
    # big scissors open round a lock at the side of the head, about to snip it; a big comb stuck in the hair
    sc = []
    pv = (106, 44)
    for tip, ring in (((86, 47), (118, 31)), ((88, 58), (121, 44))):
        d = (tip[0] - pv[0], tip[1] - pv[1])
        L = math.hypot(*d)
        n = (-d[1] / L, d[0] / L)
        blade = [(pv[0] + n[0] * 2.6, pv[1] + n[1] * 2.6), tip, (pv[0] - n[0] * 2.2, pv[1] - n[1] * 2.2)]
        sc.append(path(pd(blade), art.lin([(0, '#f4f6f9'), (1, '#8a94a2')], 0, 0, 0, 1)))
        sc.append(path(pd(strip([pv, ring], 3, .05)), art.tube(METAL, 0, 0, 1, 0)))
        sc.append(path(cd(circle_pts(ring[0], ring[1], 6, 14)) + cd(circle_pts(ring[0], ring[1], 3.4, 14)), art.ball(ramp('#e2343a'), .35, .3, .8),
                       evenodd=True))
    sc.append(circle(pv[0], pv[1], 2.2, art.ball(METAL, .35, .3, .8)))
    comb = [path(cd([(18, 34), (44, 18), (47, 23), (21, 39)], k=.4), art.lin([(0, '#4a5060'), (1, '#22262f')], 0, 0, 0, 1))]
    for i in range(8):
        x, y = 21 + i * 3.1, 38 - i * 1.9
        comb.append(path(pd(strip([(x, y), (x + 2.2, y + 7)], 1.6, .02)), '#22262f'))
    cape_ = [path(cd([(18, 100), (40, 90), (64, 96), (88, 90), (110, 100), (124, 134), (4, 134)]), art.ball(ramp('#8fd0f5'), .4, .2, .9))]
    return bust(art, who, '#8fd0f5', kind='none', over_body=cape_, front=sc + comb)
