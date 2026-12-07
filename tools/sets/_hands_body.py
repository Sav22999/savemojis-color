"""SavEmojis Color — body parts (see hands.py): arms, legs, ear, nose, brain, organs, teeth, eyes, mouth."""

import math

from kit import *  # noqa: F401,F403
from sets._hands_engine import I, R, S, T, chain, place, mix, render, skin, band_d, SHADE_OFF, FLIP_X
from sets._hands_closed import side_fist

SH = f'translate({SHADE_OFF[0]} {SHADE_OFF[1]})'
METAL = ('#b9c4d3', '#8896ab', '#dfe6ef', '#7a879c')
METAL_DARK = ('#6f7d93', '#55617a')
BRAIN = ('#f7a3b7', '#df7792')
ORGAN = ('#e2475a', '#b32c42')
VEIN = ('#5a8fe2', '#3d6cc2')
LUNG = ('#f58da2', '#d8647e')
TRACHEA = ('#f7d9de', '#dfb2bc')
IVORY = ('#fbf9f3', '#d6d9e2')
BONE = ('#f4ead6', '#d5c3a2')
LIPS = ('#ec4a5f', '#c22f46')
TONGUE_C = ('#f26b80', '#cf4660')
IRIS = ('#6a4120', '#4a2b12')


def sp(d, colors, opacity=None):
    """A path with its shade copy under it."""
    return [path(d, colors[1], transform=SH), path(d, colors[0], opacity)]


def scap(x0, y0, x1, y1, w, colors, shade=True):
    """A capsule from (x0, y0) to (x1, y1)."""
    L = math.hypot(x1 - x0, y1 - y0)
    ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
    out = []
    if shade:
        out.append(rect(x0 - w / 2 + SHADE_OFF[0], y0 - w / 2 + SHADE_OFF[1], L + w, w, w / 2, colors[1],
                        rotate=(ang, x0 + SHADE_OFF[0], y0 + SHADE_OFF[1])))
    out.append(rect(x0 - w / 2, y0 - w / 2, L + w, w, w / 2, colors[0], rotate=(ang, x0, y0)))
    return out


def sc(cx, cy, r, colors):
    return [circle(cx + SHADE_OFF[0], cy + SHADE_OFF[1], r, colors[1]), circle(cx, cy, r, colors[0])]


def se(cx, cy, rx, ry, colors, rot=0):
    return [ellipse(cx + SHADE_OFF[0], cy + SHADE_OFF[1], rx, ry, colors[1], rotate=rot), ellipse(cx, cy, rx, ry, colors[0], rotate=rot)]


def fist(colors, box):
    """The side fist (fingers towards the left, thumb folded over them), fitted in box."""
    h = side_fist('fold')
    return render(h, place(h, I, box), colors)


# ---------------------------------------------------------------- arms and legs

ARM_D = 'M4 98C16 96 26 72 50 70C68 68 80 78 86 88L108 100C118 108 112 123 98 123H4Z'


def biceps(tone='', metal=False):
    c = METAL if metal else skin(tone)
    out = scap(100, 108, 88, 48, 30, c) + sp(ARM_D, c)
    if metal:
        out += [path(band_d(54, 108, 30, 4, 205, 300), METAL_DARK[0]), rect(78, 70, 28, 6, 3, METAL_DARK[0], rotate=(-78, 92, 73))]
        out += sc(100, 102, 9, METAL_DARK) + [circle(97.5, 99.5, 3, WHITE, .5)]
    else:
        out += [path(band_d(52, 104, 22, 5, 215, 290), c[1], .7)]
    out += [gloss(40, 80, 12, 5, -25, .5), gloss(84, 70, 3.5, 9, 10, .4)]
    out += fist(c, (60, 4, 118, 54))
    if metal:
        out += [circle(66, 110, 3, METAL_DARK[1]), circle(26, 112, 3, METAL_DARK[1])]
    return out


def leg(tone=''):
    c = skin(tone)
    pts = [(28, 12), (62, 4), (78, 24), (92, 46), (95, 60), (88, 76), (78, 92), (74, 100), (92, 102), (108, 104), (118, 110),
           (115, 120), (72, 121), (52, 120), (45, 113), (50, 100), (53, 88), (51, 76), (57, 62), (52, 46), (38, 28)]
    d = smooth_d(pts)
    out = sp(d, c)
    out += [path('M84 52C90 56 92 64 88 70C86 64 84 58 80 54Z', c[1], .55),              # knee
            path('M50 104C52 100 56 99 58 102C56 104 52 105 50 104Z', c[1], .6),          # ankle bone
            ellipse(113, 113, 4, 3, c[2], rotate=-10),                                     # big toenail
            path('M92 104C96 108 96 114 92 118', 'none')]
    out += [gloss(44, 22, 6, 12, -35, .45), gloss(66, 72, 3, 9, 20, .35), gloss(76, 108, 6, 2.5, -5, .35)]
    return [p for p in out if 'fill="none"' not in p]


def mech_leg():
    c = METAL
    out = scap(42, 8, 72, 58, 32, c) + scap(72, 62, 56, 100, 18, METAL_DARK)
    foot = 'M40 98C46 94 58 94 66 98L104 104C116 106 118 120 106 121L44 121C34 121 34 104 40 98Z'
    out += sp(foot, c)
    out += sc(72, 60, 14, METAL_DARK) + sc(72, 60, 7, c)
    out += [rect(40, 18, 26, 5, 2.5, METAL_DARK[0], rotate=(58, 53, 20.5)), circle(48, 112, 3, METAL_DARK[1]),
            circle(96, 112, 3, METAL_DARK[1]), gloss(46, 20, 5, 12, -32, .5), circle(69, 57, 2.5, WHITE, .6)]
    return out


def foot(tone=''):
    """A foot seen from above: heel at the bottom, five toes at the top."""
    c = skin(tone)
    sole = 'M40 52C40 34 58 30 72 32C90 34 98 46 96 66C94 84 86 96 84 108C82 120 70 124 60 122C48 120 44 108 44 96C44 82 40 70 40 52Z'
    out = sp(sole, c)
    for x, y, r in ((47, 26, 11), (66, 18, 8.5), (80, 20, 7.5), (91, 27, 6.8), (99, 37, 6)):
        out += [circle(x + 2.5, y + 3, r, c[1]), circle(x, y, r, c[0]), ellipse(x, y - r * .25, r * .55, r * .45, c[2], .9)]
    out += [gloss(54, 58, 7, 16, 10, .45)]
    return out


# ---------------------------------------------------------------- head parts

EAR_D = ('M58 10C88 8 106 30 104 56C102 76 88 84 82 96C76 110 68 120 54 120C40 120 32 110 32 100C32 92 40 90 42 84'
         'C44 76 34 70 32 56C28 30 38 12 58 10Z')


def ear(tone='', aid=False):
    c = skin(tone)
    inner = 'M58 30C76 28 88 42 86 58C84 70 74 74 70 84C66 92 60 96 54 94C62 86 64 78 58 72C52 66 48 58 52 48C54 40 52 32 58 30Z'
    fold = 'M54 46C62 42 72 48 70 58C69 64 62 66 60 62C64 58 62 52 56 52C52 52 50 48 54 46Z'
    out = sp(EAR_D, c) + [path(inner, c[1]), path(fold, mix(c[1], '#000000', .12)), gloss(48, 26, 10, 5, -35, .5)]
    if aid:
        out += [path('M92 22C112 26 120 48 112 70L100 70C106 52 104 36 92 32Z', '#7d8ba3', transform=SH),
                path('M92 22C112 26 120 48 112 70L100 70C106 52 104 36 92 32Z', '#a8b6cc'),
                path(band_d(84, 72, 22, 5, 20, 120), '#7d8ba3'), circle(72, 90, 6, '#4f5d78'), circle(70.5, 88.5, 2, WHITE, .6),
                ellipse(104, 34, 3, 6, WHITE, .5, -20)]
    return out


def nose(tone=''):
    c = skin(tone)
    d = ('M57 10C61 6 67 6 71 10C75 32 80 52 88 66C104 76 108 100 92 106C84 114 72 114 64 110C56 114 44 114 36 106'
         'C20 100 24 76 40 66C48 52 53 32 57 10Z')
    hole = mix(c[1], '#3a1a08', .45)
    out = sp(d, c)
    out += [ellipse(51, 101, 7, 4.5, hole, rotate=-12), ellipse(77, 101, 7, 4.5, hole, rotate=12),
            path(band_d(42, 92, 13, 4.5, 190, 285), c[1]), path(band_d(86, 92, 13, 4.5, 255, 350), c[1]),
            gloss(60, 30, 3.5, 13, 10, .5), ellipse(62, 82, 9, 6, WHITE, .3, -20)]
    return out


def brain():
    c = BRAIN
    d = ('M30 40C30 22 48 14 60 20C68 10 88 12 92 24C108 22 120 36 116 52C124 62 120 80 108 84C108 98 94 106 82 102'
         'C76 112 58 112 52 104C40 108 26 100 26 88C12 82 10 62 20 54C16 46 22 40 30 40Z')
    out = sp(d, c)
    k = c[1]
    for cx, cy, r, a0, a1 in ((44, 44, 12, 160, 320), (82, 40, 12, 200, 350), (40, 76, 12, 110, 270), (90, 74, 13, 270, 420),
                              (64, 92, 10, 20, 160), (100, 56, 8, 240, 380)):
        out.append(path(band_d(cx, cy, r, 5, a0, a1), k))
    out += [rect(61, 22, 6, 80, 3, k), gloss(44, 30, 12, 6, -30, .5)]
    return out


def anatomical_heart():
    def tube(pts, w, c, open_end=True):
        d = strip_d(bezier_like(pts), w)
        res = [path(d, c[1], transform=SH), path(d, c[0])]
        if open_end:
            (x0, y0), (x1, y1) = pts[-2], pts[-1]
            ang = math.degrees(math.atan2(y1 - y0, x1 - x0)) + 90
            res.append(ellipse(x1, y1, w / 2, w / 5, c[1], rotate=ang))
        return res

    def bezier_like(pts):
        out, n = [], len(pts)
        for i in range(n - 1):
            p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, n - 1)]
            for k in range(8):
                u = k / 8
                out.append(tuple(.5 * (2 * p1[j] + (-p0[j] + p2[j]) * u + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * u * u
                                       + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * u ** 3) for j in (0, 1)))
        return out + [pts[-1]]
    out = []
    out += tube([(36, 62), (34, 34), (32, 12)], 14, VEIN)                              # superior vena cava (behind)
    out += tube([(66, 20), (64, 6)], 8, ORGAN) + tube([(78, 16), (80, 4)], 8, ORGAN) + tube([(90, 18), (96, 7)], 8, ORGAN)
    out += tube([(62, 56), (60, 34), (68, 18), (84, 14), (98, 22), (104, 40)], 18, ORGAN, False)   # aorta arch
    d = 'M40 46C26 54 22 74 30 92C38 108 56 118 70 124C86 114 104 98 110 78C116 58 108 42 92 40C80 38 72 42 64 46C56 42 48 42 40 46Z'
    out += sp(d, ORGAN)
    out += tube([(76, 60), (64, 44), (52, 36), (40, 32)], 16, VEIN)                     # pulmonary artery, in front
    out += [path(band_d(96, 92, 34, 3.4, 196, 232), '#9a1f35'), path(band_d(20, 84, 46, 3.4, -38, 6), '#9a1f35'),
            path(band_d(110, 54, 46, 3, 150, 176), '#9a1f35'),
            gloss(48, 70, 10, 6, -35, .45), gloss(74, 20, 6, 3, -20, .5), gloss(56, 38, 5, 2.5, -30, .5)]
    return out


def lungs():
    out = scap(64, 6, 64, 50, 12, TRACHEA) + scap(64, 48, 48, 62, 10, TRACHEA) + scap(64, 48, 80, 62, 10, TRACHEA)
    left = 'M50 34C30 30 14 56 14 86C14 108 24 120 38 118C50 116 56 106 56 92L56 48C56 40 54 35 50 34Z'
    right = 'M78 34C98 30 114 56 114 86C114 108 104 120 90 118C78 116 72 106 72 92L72 48C72 40 74 35 78 34Z'
    out = sp(left, LUNG) + sp(right, LUNG) + out
    out += [path(band_d(30, 92, 16, 4, 300, 360), LUNG[1]), path(band_d(98, 92, 16, 4, 180, 240), LUNG[1]),
            gloss(30, 54, 6, 12, 25, .5), gloss(94, 54, 5, 10, 25, .4)]
    return out


def tooth():
    d = ('M30 22C42 12 54 16 64 22C74 16 86 12 98 22C112 34 108 62 98 78C94 100 92 118 82 118C74 118 72 104 70 92'
         'C68 84 60 84 58 92C56 104 54 118 46 118C36 118 34 100 30 78C20 62 16 34 30 22Z')
    return sp(d, IVORY) + [gloss(40, 36, 10, 6, -30, .9), path(band_d(64, 8, 20, 4, 60, 120), IVORY[1], .8)]


def bone():
    import math as m
    d = ('M-30 -8H30C30 -8 28 -24 40 -24C52 -24 56 -12 50 0C56 12 52 24 40 24C28 24 30 8 30 8H-30'
         'C-30 8 -28 24 -40 24C-52 24 -56 12 -50 0C-56 -12 -52 -24 -40 -24C-28 -24 -30 -8 -30 -8Z')
    tr = 'translate(64 64) rotate(-40) scale(1.0 1.25)'
    a = m.radians(40)
    sx, sy = SHADE_OFF[0] * m.cos(a) - SHADE_OFF[1] * m.sin(a), SHADE_OFF[0] * m.sin(a) + SHADE_OFF[1] * m.cos(a)
    out = [path(d, BONE[1], transform=tr + f' translate({num(sx)} {num(sy)})'), path(d, BONE[0], transform=tr)]
    out += [path('M-28 -4H28', 'none'),
            f'<g transform="{tr}">' + rect(-26, -5, 52, 3.5, 1.75, WHITE, .55) + ellipse(-42, -15, 6, 3.5, WHITE, .6, -20)
            + ellipse(38, -15, 5, 3, WHITE, .5, -20) + rect(-26, 4, 52, 3, 1.5, BONE[1], .45) + '</g>']
    return [p for p in out if 'fill="none"' not in p]


def eyeball(cx, cy, look=(5, 0), rx=21, ry=28):
    return se(cx, cy, rx, ry, IVORY) + [ellipse(cx + look[0], cy + look[1], 11, 13, IRIS[0]), ellipse(cx + look[0], cy + look[1], 6, 7, '#1e130a'),
                                        circle(cx + look[0] + 4, cy + look[1] - 5, 3.4, WHITE, .95), ellipse(cx - 9, cy - 13, 6, 3.5, WHITE, .8, -35)]


def eyes():
    return eyeball(40, 64, (7, 2)) + eyeball(88, 64, (7, 2))


def eye():
    lid = 'M8 64C26 34 48 24 64 24C80 24 102 34 120 64C102 94 80 104 64 104C48 104 26 94 8 64Z'
    out = sp(lid, IVORY)
    out += [circle(64, 64, 26, '#4f8fd8'), circle(64, 64, 26, '#3b72b8', .4), circle(66, 66, 21, '#5aa0e6'), circle(64, 64, 12, '#152030'),
            circle(72, 54, 5.5, WHITE, .95), circle(56, 74, 2.5, WHITE, .6),
            path(band_d(64, 100, 78, 6, 237, 303), INK)]
    return out


def tongue():
    lip, inside = ('#e2475a', '#b32c42'), '#5a1626'
    lips = 'M8 30C16 18 34 8 48 8C56 8 60 12 64 14C68 12 72 8 80 8C94 8 112 18 120 30C112 42 90 48 64 48C38 48 16 42 8 30Z'
    out = [path(lips, lip[1], transform='translate(0 3)'), path(lips, lip[0]),
           path('M22 30C22 24 42 20 64 20C86 20 106 24 106 30C106 34 86 38 64 38C42 38 22 34 22 30Z', inside),
           path('M30 18C40 13 52 11 64 11C76 11 88 13 98 18C88 16 76 15 64 15C52 15 40 16 30 18Z', WHITE, .3)]
    t = 'M30 30C30 24 46 22 64 22C82 22 98 24 98 30C100 52 104 78 98 96C92 112 80 122 64 122C48 122 36 112 30 96C24 78 28 52 30 30Z'
    out += sp(t, TONGUE_C)
    out += [path('M30 30C30 24 46 22 64 22C82 22 98 24 98 30C98 36 82 40 64 40C46 40 30 36 30 30Z', '#c83c56'),
            path('M61 40C61 60 60 80 62 96C63 99 65 99 66 96C68 80 67 60 67 40Z', TONGUE_C[1]),
            gloss(44, 66, 7, 16, 8, .45), gloss(84, 92, 4, 7, 20, .25)]
    for x, y in ((46, 52), (54, 84), (80, 56), (76, 78), (44, 98), (86, 104), (72, 108)):
        out.append(circle(x, y, 1.6, '#ff9aab', .8))
    return out


def mouth():
    top = 'M10 64C24 50 38 34 52 36C58 37 62 42 64 42C66 42 70 37 76 36C90 34 104 50 118 64C96 66 80 62 64 66C48 62 32 66 10 64Z'
    bottom = 'M10 66C32 68 48 66 64 70C80 66 96 68 118 66C108 88 86 102 64 102C42 102 20 88 10 66Z'
    return (sp(bottom, LIPS) + sp(top, LIPS) + [rect(14, 63, 100, 5, 2.5, '#8a1e33'), gloss(40, 82, 12, 5, -10, .45),
                                               gloss(38, 46, 7, 3.5, -25, .4)])


def biting_lip():
    """🫦 the upper teeth biting the left side of the lower lip, drawn from how a bite works. The upper teeth are an arch
    seen from the front (big central incisors, smaller laterals, short pointed canines, the premolars almost hidden in
    the corners). On the left the tips rest on the lower lip and press it into the mouth: the lip curls inward under
    them, so its bright outer surface ends in a rounded edge a little below the tips, and between that edge and the
    teeth we see the darker side of the lip turning away from us; above the tips, in the corner and between the teeth,
    the inside of the mouth is in the shadow. On the right the lip is free: a dark gap between it and the tips, and
    where it comes out from under the teeth its wet inner side shows for a moment."""
    upper = ('M10 62C24 48 38 32 52 34C58 35 62 40 64 40C66 40 70 35 76 34C90 32 104 48 118 62'
             'C102 57 86 55 64 57C44 55 28 58 10 62Z')
    inside = 'M9.5 62C30 52.5 98 50.5 121 65.5C116 82 88 84 70 82C52 79 30 71 9.5 62Z'

    def edge(x):                                            # the lower edge of the upper lip, where the teeth come out
        return 57 + ((x - 64) / 48) ** 2 * 5

    tips = [(10, 62), (20, 63.4), (28, 65.6), (31, 66.4), (38.6, 68.4), (47.3, 70.1), (58, 72.1), (66, 72.2), (74, 72)]

    def tip(x):                                             # the line of the tips of the upper teeth
        for (x0, y0), (x1, y1) in zip(tips, tips[1:]):
            if x <= x1:
                return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
        return tips[-1][1]

    def depth(x):                                           # how far below the tips the lip curls in: most in the middle
        return 5.2 * math.sin(math.pi * max(0.0, min(1.0, (x - 10) / 62))) ** .6

    def crest(x):                                           # the rounded edge of the outer surface of the lower lip
        return tip(x) + depth(x)

    def curve(pts):                                         # a smooth line through the points (Catmull-Rom)
        d = ''
        for i in range(len(pts) - 1):
            p0, p1, p2 = pts[max(i - 1, 0)], pts[i], pts[i + 1]
            p3 = pts[min(i + 2, len(pts) - 1)]
            c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
            c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
            d += f'C{num(c1[0])} {num(c1[1])} {num(c2[0])} {num(c2[1])} {num(p2[0])} {num(p2[1])}'
        return d

    def band(xs, top, bottom):                              # the area between two lines, given as functions of x
        up = [(x, top(x)) for x in xs]
        down = [(x, bottom(x)) for x in reversed(xs)]
        return (f'M{num(up[0][0])} {num(up[0][1])}' + curve(up) + f'L{num(down[0][0])} {num(down[0][1])}'
                + curve(down) + 'Z')

    xs = [10, 13, 16, 22, 28, 34, 40, 46, 52, 58, 64, 70]
    # the outer surface of the lower lip: on the left its edge is the crest under the teeth, on the right it is free
    rim = [(x, crest(x)) for x in xs] + [(78, 76.4), (88, 76.8)]
    lower = (f'M10 62' + curve(rim) + 'C100 76.6 109 70 118 62C112 86 92 104 66 104C40 104 22 92 10 62Z')

    out = [path(inside, '#3f1220')] + sp(lower, LIPS)
    # above the tips: the inside of the mouth, in the shadow (it shows in the corner and between the teeth)
    out += [path(band(xs[1:], lambda x: max(edge(x) + .4, tip(x) - 6), lambda x: tip(x) - .3), '#4a1020')]
    # the side of the lip that curls in under the teeth, darker near the tips where it turns away; on the right it
    # comes out from under them, its wet inner side showing above the free lip
    turn = [(x, tip(x) - .6) for x in xs] + [(78, 74.4), (88, 76.8)]
    out += [path(f'M10 62' + curve(turn) + curve([(88, 76.8)] + rim[::-1][1:]) + 'Z', '#b0263e'),
            path(band(xs, lambda x: tip(x) - .6, lambda x: tip(x) + depth(x) * .45), '#861a2e', .8),
            path('M70 72.6C76 73.4 82 74.8 87 76.2C81 75.6 76 74.6 70 73.6Z', '#ff9aa8', .6)]
    # the rounded edge catches the light
    out += [path(band(xs[2:-1], lambda x: crest(x) + .5, lambda x: crest(x) + .5 + depth(x) * .45), WHITE, .38)]

    def tooth(x0, x1, h, kind, dx=0.0, dy=0.0):
        x0, x1 = x0 + dx, x1 + dx
        top, b = 50 + dy, edge((x0 + x1) / 2) + h + dy
        c = (x0 + x1) / 2
        if kind == 'canine':                                # short, with a rounded point
            return (f'M{num(x0)} {num(top)}V{num(b - 4)}Q{num(x0)} {num(b - 1.6)} {num(c)} {num(b)}'
                    f'Q{num(x1)} {num(b - 1.6)} {num(x1)} {num(b - 4)}V{num(top)}Z')
        r = min(3.2, (x1 - x0) * .32)                       # incisors and premolars: a flat edge, round corners
        return (f'M{num(x0)} {num(top)}V{num(b - r)}Q{num(x0)} {num(b)} {num(x0 + r)} {num(b)}'
                f'H{num(x1 - r)}Q{num(x1)} {num(b)} {num(x1)} {num(b - r)}V{num(top)}Z')

    # x from, x to, length, kind, colour (a little greyer as they turn away)
    teeth = [(28, 34.2, 7, 'premolar', '#e6e9ef'), (35, 42.2, 10, 'canine', '#f1f2f5'), (43, 51.6, 12.5, 'incisor', '#f8f8f6'),
             (52.4, 63.6, 15, 'incisor', IVORY[0]), (64.4, 75.6, 15, 'incisor', IVORY[0]),
             (76.4, 85, 12.5, 'incisor', '#f8f8f6'), (85.8, 93, 10, 'canine', '#f1f2f5'), (93.8, 100, 7, 'premolar', '#e6e9ef')]
    out += [path(tooth(x0, x1, h, k, .5, 1.2), IVORY[1]) for x0, x1, h, k, _ in teeth]
    out += [path(tooth(x0, x1, h, k), c) for x0, x1, h, k, c in teeth]
    out += sp(upper, LIPS)
    out += [gloss(92, 90, 11, 4.4, 12, .42), gloss(38, 46, 8, 3.4, -25, .4)]
    return out

TONED = {
    '1f4aa': biceps,
    '1f9b5': lambda t: fit(leg(t), .9, 0, 4),
    '1f9b6': foot,
    '1f442': ear,
    '1f9bb': lambda t: ear(t, aid=True),
    '1f443': nose,
}

PLAIN = {
    '1f9be': lambda: biceps(metal=True),
    '1f9bf': lambda: fit(mech_leg(), .9, 0, 4),
    '1f9e0': brain,
    '1fac0': anatomical_heart,
    '1fac1': lungs,
    '1f9b7': tooth,
    '1f9b4': bone,
    '1f440': eyes,
    '1f441': eye,
    '1f445': tongue,
    '1f444': mouth,
    '1fae6': biting_lip,
}
