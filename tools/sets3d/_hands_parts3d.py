"""SavEmojis Color 3D, version B — the second pass on the body parts of the set `hands` that were flat pieces with
volume added (🦵 🦿 👄 🫦 👅 🦷 🫁): each is drawn again as a few real solids (STYLE3D.md), with the pose builder of
_hands_pose.py: one outline per part, its own gradient and glass, carved with soft shades, lights and grooves."""

from kit3d import *  # noqa: F401,F403
from sets3d._hands_pose import Place, PH, capsule_side, _off, union, thin, shade_col
from sets3d._hands_draw2 import finish, keep

ID = Place(0, 0, 1)
LIP = ramp('#e8475f')
LIP_IN = ramp('#c9324a')
TONGUE = ramp('#f2768a')
TOOTH = ramp('#f7f3e8')
DARK = '#5a1420'


# ---------------------------------------------------------------------------------------------------- 🦵

LEG = [(10, 22), (11, 12), (20, 5), (36, 3), (52, 5.4), (64, 12), (77, 23), (89, 35), (99, 45.6), (103, 55),
       (99.6, 64.4), (91, 75), (86, 86), (82, 96), (79.6, 101.4),                       # the knee, the shin, the ankle
       (86, 104.4), (98, 107), (110, 110), (118.4, 113.4), (121.4, 118),                # the top of the foot, the toes
       (119, 122.6), (110, 124), (90, 124), (70, 124.2), (56, 124.4), (47.4, 123), (43, 118.4), (43.6, 112),
       (47.6, 106), (52, 100.6),                                                       # the sole, the HEEL, the tendon
       (50, 93), (41.6, 83), (41.6, 72), (46, 65), (51, 61.6), (40, 50), (26, 37), (14, 30)]


def leg(art, tone='', mode='full'):
    """🦵 leg: a bent leg seen from the side, the person facing right: the thigh coming down from the top left, the
    round knee in front (right) with the kneecap, the shin going straight down to the slim ankle, the CALF bulging
    behind it (left) and thinning into the Achilles tendon, the heel, and the foot pointing right with the arch
    lifted underneath and the big toe at the end (its nail)."""
    m = skin_ramp(tone)
    h = PH(art, LEG, ID, m, mode, light=(.42, .3), r=.86)
    out = h.body()
    out += h.l(92, 52, 6, 9, 20, .6)                                            # the kneecap
    out += h.b(96, 66, 6, 4, 30, .2)                                            # under the kneecap
    out += h.g([(44, 56), (50, 62), (57, 66)], 5, .6, taper=(.2, .3))           # the back of the knee
    out += h.l(50, 80, 3.4, 10, 6, .4)                                          # the calf, rounded
    out += h.b(57, 92, 4.6, 12, 0, .2)
    out += h.l(84, 82, 2.4, 12, 22, .38)                                        # the shin bone
    out += h.l(62, 106, 3.4, 3, 0, .5)                                          # the ankle bone
    out += h.b(64, 111, 4, 3, 0, .24)
    out += h.b(48, 116, 4, 5, 0, .22)                                           # the round of the heel
    out += h.b(84, 122, 18, 2.6, 0, .28)                                        # the arch, lifted
    out += h.g([(108, 111), (110, 116.6), (109, 122)], 3, .45, taper=(.2, .2))  # the big toe
    out += h.n(116.4, 116.2, 3.4, 2.6, -12, .9, .35)
    out += h.l(92, 109.6, 10, 2.2, 8, .38)                                      # the top of the foot
    out += h.l(40, 16, 14, 5, 36, .4)                                           # the thigh, round on top
    out += h.b(30, 36, 6, 18, -48, .26)                                         # its underside, in shade
    out += h.b(76, 58, 8, 16, -40, .12)
    return finish(h, out, hl=.08)


# ---------------------------------------------------------------------------------------------------- 🦿

STEEL = ramp('#b9c4d4')
STEEL_D = ramp('#6d7c92')


def mech_leg(art, tone='', mode='full'):
    """🦿 mechanical leg: a prosthetic leg bent like 🦵: a rounded thigh socket coming down from the top left, a
    round knee joint (a disc with a hub), a darker steel shin tube going straight down, and a foot block pointing
    right with a rubber sole; screws on the socket and the foot."""
    out = []
    # the shin tube, behind the knee and the foot
    s = PH(art, capsule_side([(68, 64), (62, 88), (58, 104)], 13, 13), ID, STEEL_D, mode, light=(.3, .3), r=.9)
    out += s.body() + s.l(60, 84, 2, 14, 12, .5) + s.b(69, 86, 2.6, 14, 12, .3)
    out += s.glass(hl=0, dots=0, rim=.3, edge=0)
    # the thigh socket
    t = PH(art, capsule_side([(22, 14), (46, 36), (68, 58)], 26, 28), ID, STEEL, mode, light=(.4, .3), r=.86)
    out += t.body()
    out += t.l(36, 26, 12, 3.6, 42, .5)
    out += t.g([(40, 21), (56, 37)], 6, .5, taper=(.3, .3))                     # the slot
    out += t.b(56, 52, 10, 6, 42, .2)
    out += finish(t, [], hl=.1, dots=.6)
    # the knee joint: a disc with a hub
    k = PH(art, ellipse_pts(70, 62, 13, 13, 24), ID, STEEL_D, mode, light=(.36, .3), r=.8)
    out += k.body() + k.b(74, 66, 8, 8, 0, .3)
    out += [circle(70, 62, 6, art.ball(STEEL, .36, .3, .8)), circle(68.4, 60.2, 1.8, '#ffffff', .7)]
    out += k.glass(hl=.1, dots=0, rim=.3, edge=0)
    # the foot block and its sole
    fpts = [(48, 102), (60, 99.6), (80, 103), (104, 108), (115, 113), (117, 119), (113, 124), (50, 124), (45.4, 118),
            (45.4, 108)]
    f = PH(art, fpts, ID, STEEL, mode, light=(.4, .3), r=.86)
    out += f.body()
    out += f.l(76, 107, 22, 2.6, 8, .45)
    out += [path(smooth_d([(46, 119), (114, 119), (113, 124.4), (50, 124.4)], k=.6), '#3d4757', .9)]
    out += finish(f, [], hl=.1, dots=0)
    for x, y in ((57, 111), (95, 113), (30, 22)):
        out += [circle(x, y, 2.4, '#4a5568'), circle(x - .6, y - .6, .8, '#ffffff', .6)]
    return out


# ---------------------------------------------------------------------------------------------------- 👄 🫦

UPPER = [(14, 62), (24, 55), (38, 46), (50, 42), (58, 43.4), (64, 47), (70, 43.4), (78, 42), (90, 46), (104, 55),
         (114, 62), (102, 63.4), (86, 63.6), (72, 64.4), (64, 66.6), (56, 64.4), (42, 63.6), (26, 63.4)]
LOWER = [(15, 62.6), (28, 63), (46, 63.4), (64, 64), (82, 63.4), (100, 63), (113, 62.6), (106, 74), (94, 84),
         (78, 90.4), (64, 91.6), (50, 90.4), (34, 84), (22, 74)]


def lips(art, upper=UPPER, lower=LOWER, mode='full', dent=None):
    """The two lips as two solids: the upper with its Cupid's bow and the small tubercle in the middle, the fuller
    lower lip; a dark line between them; gloss on each."""
    out = []
    lo = PH(art, lower, ID, LIP, mode, light=(.42, .3), r=.8)
    out += lo.body()
    out += lo.l(60, 76, 18, 4.6, -2, .55)
    out += lo.b(64, 87, 22, 3.4, 0, .2)
    for x in (44, 84):
        out += lo.g([(x, 70), (x + (2 if x > 64 else -2), 80)], 2.4, .25, taper=(.3, .3))
    if dent:
        out += dent(lo)
    out += finish(lo, [], hl=.25, dots=.8, rim=.4)
    art._lip_split = len(out)
    up = PH(art, upper, ID, LIP, mode, light=(.42, .3), r=.86)
    out += up.body()
    out += up.l(48, 50, 9, 3, -16, .5) + up.l(80, 50, 9, 3, 16, .5)
    out += up.b(64, 62, 30, 3, 0, .22)
    out += finish(up, [], hl=.2, dots=.6, rim=.4)
    return out


def mouth(art, tone='', mode='full'):
    """👄 mouth: closed lips seen from the front: the upper lip with its Cupid's bow (two peaks and the dip between),
    the fuller lower lip, a thin dark line where they meet, turned up a little at the corners."""
    line = [(16, 62.6), (40, 63.6), (56, 64.6), (64, 66.4), (72, 64.6), (88, 63.6), (112, 62.6), (88, 65.8),
            (64, 68.4), (40, 65.8)]
    return lips(art, mode=mode) + [path(smooth_d(line, k=.7), DARK, .85)]


class _Tilt(Place):
    """The page itself, tilted about the centre of the tile (a mouth a little askew reads more expressive)."""

    def p(self, x, y):
        return super().p(x - 64, y - 64)


MOUTH_IN = '#4a0f1c'


def biting_lip(art, tone='', mode='full'):
    """🫦 biting lip: the upper teeth sinking into the lower lip, a little left of centre, the mouth tilted ~6°.
    The upper lip with its Cupid's bow lifted, so the two big upper front teeth and the next ones show under it;
    their edges vanish INTO the plump lower lip, which bulges up round them (a scalloped edge) with a soft dent of
    shade under the teeth; its outer part rolls forward with one soft light. At the far corner, away from the bite,
    the lower lip drops off the upper one: a small dark wine gap (the mouth open there) over the lip's moist inner
    edge. One light from the top left, no glassy bands."""
    P = _Tilt(64, 64, 1.0, -6)
    out = [path(smooth_d(P.ps([(18, 60), (40, 55), (64, 55), (90, 56), (111, 59.6), (104, 67), (84, 70), (60, 69),
                               (30, 63)]), k=.7), MOUTH_IN)]
    # the upper teeth (behind both lips): canine, lateral, the two big centrals, lateral, canine
    cuts = [34, 41.5, 50, 60, 70, 78.5, 86]
    teeth = [(33, 53), (87, 53), (87.4, 62), (86, 66.4), (82.2, 68.6), (78.5, 67.6), (74.2, 70.4), (70, 69.4),
             (65, 71.6), (60, 70.6), (55, 71.6), (50, 69.4), (45.8, 70.4), (41.5, 67.6), (37.8, 68.6), (34, 66.4),
             (32.6, 62)]
    t = PH(art, teeth, P, TOOTH, mode, light=(.4, .22), r=.95)
    out += t.body()
    for x in cuts[1:-1]:
        out += t.g([(x, 55), (x, 61), (x + .2, 68)], 1.8, .85, color='#8a7a62', taper=(.05, .1))
    for a, b in zip(cuts, cuts[1:]):
        out += t.l(a + (b - a) * .38, 61, (b - a) * .2, 3.6, 0, .75 if b - a > 9 else .5)
    out += t.b(36, 61, 3.4, 8, 0, .4) + t.b(84.6, 61, 3.4, 8, 0, .4)          # the canines, further back
    out += t.b(60, 56.4, 28, 2.4, 0, .4)                                      # the upper lip's shadow on them
    out += finish(t, [], hl=.06, dots=0, rim=.25)
    # the lower lip: its edge scalloped round the teeth sinking into it; off the bite it drops from the upper lip
    lower = [(14, 60.4), (20, 60), (26, 59), (31, 59), (34.4, 61.6), (37.8, 63.4), (41.5, 63), (45.8, 64.4),
             (50, 63.8), (55, 65.2), (60, 64.6), (65, 65.4), (70, 64.4), (74.2, 64.8), (78.5, 63.6), (82.2, 63.8),
             (86, 62.8), (90, 64.2), (96, 66.6), (103, 67.2), (109, 65), (115.4, 59.6),
             (113, 70), (105, 80.4), (92, 88.4), (78, 93.6), (64, 95.2), (50, 93.6), (36, 88.4), (24, 79.4), (17, 69)]
    lo = PH(art, lower, P, LIP, mode, light=(.4, .34), r=.86)
    out += lo.body()
    out += lo.g([(36, 63.6), (50, 65), (60, 65.6), (72, 65.2), (84, 64)], 2.2, .5, color=LIP['deep'],
                taper=(.3, .3))                                               # the teeth's contact in the lip
    out += lo.b(60, 70, 22, 3, 0, .4, LIP['deep'])                            # the dent where they press
    out += lo.l(32.4, 66, 4.6, 2.2, 14, .4) + lo.l(88.4, 67.4, 4, 2, -14, .35)  # the lip bulging round them
    out += lo.l(58, 81.6, 17, 4.4, -3, .5)                                    # the outer part rolling forward
    out += lo.b(66, 91, 24, 3, 0, .3, LIP['deep']) + lo.b(108, 72, 5, 8, -30, .25, LIP['deep'])
    # the moist inner edge in the open corner
    out += lo.g([(90, 65.4), (96, 67.8), (103, 68.4), (109, 66.2)], 2.6, .45, color=LIP_IN['deep'], taper=(.3, .5))
    out += lo.g([(94, 69.4), (101, 70.2), (106, 69.2)], 1.4, .4, color=WHITE, taper=(.3, .3))
    out += finish(lo, [], hl=.05, dots=0, rim=.25)
    # the upper lip, lifted, with its Cupid's bow
    upper = [(12, 60), (24, 52), (38, 44), (50, 39.4), (58, 40.6), (64, 44.6), (70, 40.6), (78, 39.4), (90, 44),
             (104, 52), (116.6, 59), (106, 60.6), (96, 59.8), (88, 57.8), (80, 56.2), (70, 55.6), (64, 57.2),
             (58, 55.6), (48, 55.4), (38, 56.4), (28, 58.4), (20, 60.2)]
    up = PH(art, upper, P, LIP, mode, light=(.4, .3), r=.86)
    out += up.body()
    out += up.l(47, 46.4, 9, 2.8, -16, .55) + up.l(80, 46.4, 7, 2.2, 16, .35)
    out += up.g([(57, 43.4), (64, 47.6), (71, 43.4)], 2.6, .3, taper=(.3, .3))  # the dip of the bow
    out += up.b(64, 55, 30, 2.4, 0, .25)
    out += finish(up, [], hl=.14, dots=0, rim=.3)
    out += [path(smooth_d(P.ps([(12.4, 60.2), (22, 60.8), (30, 61.8), (22, 61.8)]), k=.6), DARK, .6)]  # the corner
    return out


def _split_index(art, els):
    """The index where the upper lip starts in lips()'s output: lips() marks it."""
    return art._lip_split if hasattr(art, '_lip_split') else len(els) // 2


# ---------------------------------------------------------------------------------------------------- 👅

def tongue(art, tone='', mode='full'):
    """👅 tongue: an open mouth seen from the front with the tongue stuck out and down over the lower lip: the dark
    inside of the mouth, the upper lip as an arch, the lower lip behind the tongue (showing at the corners), the
    tongue wide and rounded with its middle groove fading toward the tip, glossy."""
    out = [path(smooth_d([(22, 30), (64, 24), (106, 30), (100, 44), (64, 50), (28, 44)], k=.8), '#6b1626')]
    upper = [(12, 34), (26, 24), (42, 17), (54, 15.4), (64, 19), (74, 15.4), (86, 17), (102, 24), (116, 34),
             (106, 34.6), (92, 30), (76, 27.4), (64, 27), (52, 27.4), (36, 30), (22, 34.6)]
    lower = [(12, 35), (30, 42), (64, 46), (98, 42), (116, 35), (112, 48), (98, 60), (64, 66), (30, 60), (16, 48)]
    lo = PH(art, lower, ID, LIP, mode, light=(.42, .3), r=.86)
    out += lo.body() + lo.l(24, 49, 6, 3, 30, .45) + lo.l(104, 49, 6, 3, -30, .45)
    out += finish(lo, [], hl=.1, dots=0, rim=.3)
    tp = [(36, 36), (50, 32), (64, 31), (78, 32), (92, 36), (95, 60), (95, 84), (92.6, 102), (85, 115), (75, 122),
          (64, 123.6), (53, 122), (43, 115), (35.4, 102), (33, 84), (33, 60)]
    t = PH(art, tp, ID, TONGUE, mode, light=(.38, .3), r=.84)
    out += t.b(64, 44, 34, 6, 0, .0)
    out += t.body()
    out += t.b(64, 38, 28, 6, 0, .3)                                            # the tongue going into the mouth
    out += t.g([(64, 42), (64.4, 64), (64, 90)], 6, .55, taper=(.2, .7))        # the middle groove
    out += t.l(46, 72, 7, 20, 0, .5) + t.l(82, 74, 6, 18, 0, .35)
    out += t.b(64, 116, 22, 5, 0, .2)
    out += finish(t, [], hl=.28, dots=.9, rim=.4)
    up = PH(art, upper, ID, LIP, mode, light=(.42, .3), r=.86)
    out += up.body() + up.l(48, 21, 9, 2.6, -14, .5) + up.l(80, 21, 9, 2.6, 14, .5)
    out += finish(up, [], hl=.2, dots=.6, rim=.4)
    return out


# ---------------------------------------------------------------------------------------------------- 🦷

def tooth(art, tone='', mode='full'):
    """🦷 tooth: a molar: the crown on top with its two rounded cusps (a soft groove between them), the waist of the
    neck, and the two roots going down to rounded tips with the gap between them; ivory, glossy enamel on the crown."""
    pts = [(28, 22), (36, 13), (48, 10.6), (58, 13), (64, 17), (70, 13), (80, 10.6), (92, 13), (100, 22), (102, 36),
           (100, 52), (95, 64), (92, 80), (89, 98), (85, 112), (80, 118), (74, 116.6), (71, 106), (69, 92), (66.4, 84),
           (64, 82), (61.6, 84), (59, 92), (57, 106), (54, 116.6), (48, 118), (43, 112), (39, 98), (36, 80), (33, 64),
           (28, 52), (26, 36)]
    t = PH(art, pts, ID, TOOTH, mode, light=(.38, .3), r=.86)
    # a soft rim a little deeper than the enamel all round (and a contact shade): white on white reads at 20 px
    out = keep(mode, [path(t.d, '#b8a684', .55, transform='translate(64 64) scale(1.035) translate(-64 -64)')])
    out += t.body()
    out += t.g([(54, 22), (64, 26), (74, 22)], 6, .35, taper=(.3, .3))          # between the cusps
    out += t.l(46, 20, 9, 5, -10, .6) + t.l(82, 20, 8, 4.6, 10, .45)
    out += t.b(94, 50, 6, 22, 0, .2)
    out += t.g([(36, 62), (64, 66), (94, 62)], 5, .16, taper=(.2, .2))          # the neck
    out += t.b(64, 88, 6, 10, 0, .3)                                            # the gap between the roots
    out += t.l(44, 96, 3, 12, 6, .4) + t.l(76, 96, 2.6, 12, 6, .3)
    return finish(t, out, hl=.2, dots=.8, rim=.35)


# ---------------------------------------------------------------------------------------------------- 🫁

LUNG = ramp('#f2899e')
AIRWAY = ramp('#f6c4cf')


def lungs(art, tone='', mode='full'):
    """🫁 lungs: the two lungs side by side, rounded at the base and narrowing to a rounded apex at the top, their
    flat inner sides facing each other; the right lung (on the viewer's left) has three lobes, the left two and the
    notch for the heart low on its inner side; the windpipe comes down between them, its cartilage rings as soft
    grooves, and splits into the two bronchi that go into the lungs."""
    out = []
    L = [(44, 22), (52, 28), (56, 44), (57, 62), (56, 84), (54, 104), (46, 112), (32, 114), (18, 108), (12, 94),
         (13, 70), (20, 46), (30, 28), (38, 21)]
    R = [(84, 22), (92, 21.4), (100, 28), (109, 46), (116, 70), (116, 94), (110, 108), (96, 114), (84, 113),
         (76.4, 106), (77, 98), (73.6, 90), (71, 80), (72, 62), (73, 44), (77, 28)]
    for pts, fis, li in ((L, [[(16, 60), (34, 66), (55, 64)], [(20, 92), (36, 84), (54, 74)]], (30, 46)),
                         (R, [[(112, 64), (94, 72), (74, 66)]], (96, 46))):
        h = PH(art, pts, ID, LUNG, mode, light=(.38, .28), r=.86)
        out += h.body()
        for f in fis:
            out += h.g(f, 3.4, .45, taper=(.25, .25))
        out += h.l(li[0], li[1], 7, 13, 12 if li[0] < 64 else -12, .45)
        out += h.b(64 + (64 - li[0]) * .2, 100, 16, 7, 0, .18)
        out += finish(h, [], hl=.1, dots=.6, rim=.35)
    air = thin(union(capsule_side([(64, 2), (64, 30), (64, 48)], 12, 12),
                     capsule_side([(64, 46), (54, 54), (44, 66)], 9.6, 11),
                     capsule_side([(64, 46), (74, 54), (84, 66)], 9.6, 11)), .3)
    a = PH(art, air, ID, AIRWAY, mode, light=(.36, .2), r=.9)
    out += a.b(64, 56, 20, 7, 0, .0)
    out += a.body()
    for y in (10, 18, 26, 34):
        out += a.g([(58.6, y - .8), (64, y + 1), (69.4, y - .8)], 2.4, .4, taper=(.2, .2))
    out += a.l(61, 22, 1.8, 16, 0, .5)
    out += finish(a, [], hl=.08, dots=0, rim=.3)
    return out


OWN = {'1f9b5': leg, '1f9bf': mech_leg, '1f444': mouth, '1fae6': biting_lip, '1f445': tongue, '1f9b7': tooth,
       '1fac1': lungs}
DRAW = {k: (lambda art, tone, _f=f: _f(art, tone)) for k, f in OWN.items()}
