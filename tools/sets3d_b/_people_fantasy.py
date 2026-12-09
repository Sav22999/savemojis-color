"""SavEmojis Color 3D (B) — people: person-fantasy (angel, the Clauses, heroes and villains, mage, fairy, vampire,
merpeople, elf, genie, zombie, troll, hairy creature), each from its own story."""

import math

from sets3d_b._people_engine import *  # noqa: F401,F403
from sets3d_b._people_hats import *  # noqa: F401,F403
from sets3d_b._people_props import *  # noqa: F401,F403
from sets3d_b._people_gestures import arm_body
from sets3d_b._people_hands import hand

SINGLE = {}


def reg(*keys):
    def f(fn):
        for k in keys:
            SINGLE[k] = fn
        return fn
    return f


def W(tone, g, w='wb', n='person', m='man', **kw):
    g = g or 'n'
    return Who(tone, g, hair={'n': n, 'm': m, 'w': w}[g], **kw)


def wings(art, color='#ffffff', tint='#d8e8ff', op=1.0, y=70, span=1.0, kind='feather'):
    """A pair of wings behind the shoulders: feathered (angel) or sheer veined (fairy)."""
    out = []
    for s in (-1, 1):
        def P(a, b):
            return 64 + s * a * span, y + b
        if kind == 'feather':
            pts = [P(26, 30), P(34, 6), P(46, -14), P(60, -26), P(62, -12), P(58, 2), P(62, 8), P(56, 18), P(58, 24), P(48, 32), P(38, 36)]
            out += vol(art, pts if s > 0 else pts[::-1], ramp(color), tint, .4 if s < 0 else .3, .25, .9, edge=.35, hl=.3)
            for a, b, c, d in ((40, 4, 56, -8), (40, 16, 54, 8), (40, 26, 50, 22)):
                out += pcrease(art, [P(a, b), P((a + c) / 2, (b + d) / 2 + 1), P(c, d)], 1.6, '#b8c4d4', .45)
        else:
            up = [P(22, 12), P(30, -10), P(46, -26), P(60, -24), P(58, -8), P(44, 6), P(30, 14)]
            lo = [P(24, 18), P(40, 18), P(52, 30), P(46, 40), P(32, 36)]
            for pts in (up, lo):
                out.append(path(cd(pts if s > 0 else pts[::-1]), art.lin([(0, '#ffffff', .75 * op), (1, tint, .55 * op)], 0, 0, 1, 1)))
                out += pcrease(art, [pts[0], lerp(pts[0], pts[3], .5), pts[3]], 1.2, deeper(tint, .2), .5)
    return out


def halo(art, y=6, rx=24, ry=6):
    out = [path(cd(ellipse_pts(64, y, rx, ry, 24)) + cd(ellipse_pts(64, y, rx - 4.6, ry - 2.4, 24)), art.lin([(0, '#fff6b0'), (.5, '#ffd23a'), (1, '#f0a020')]),
                evenodd=True)]
    out.append(path(cd(ellipse_pts(64, y, rx + 4, ry + 3, 24)) + cd(ellipse_pts(64, y, rx - 8, ry - 3.6, 24)), '#fff2a0', .25, evenodd=True))
    return out


def cape(art, color, collar_up=False, lining=None):
    """A cape hanging from the shoulders behind the body (the high collar of a villain or a vampire)."""
    c = cloth(color)
    out = vol(art, [(18, 98), (30, 90), (64, 86), (98, 90), (110, 98), (120, 134), (8, 134)], c, lighter(c['base'], .4), .38, .2, .9,
              edge=.3, hl=.2)
    if collar_up:
        for s in (-1, 1):
            col = [(64 + s * 16, 92), (64 + s * 26, 64), (64 + s * 38, 54), (64 + s * 40, 70), (64 + s * 34, 92), (64 + s * 26, 98)]
            inner = lining or c['shade']
            out += vol(art, col if s > 0 else col[::-1], ramp(inner), lighter(inner, .4), .35, .25, .9, edge=.3, hl=.25)
    return out


def mask_band(art, color='#2a2c36', y=58):
    """A domino mask across the eyes, the eyes showing through."""
    pts = [(34, y - 2), (44, y - 9), (58, y - 7), (64, y - 4), (70, y - 7), (84, y - 9), (94, y - 2), (90, y + 7), (78, y + 9), (68, y + 5),
           (64, y + 3), (60, y + 5), (50, y + 9), (38, y + 7)]
    holes = [ellipse_pts(52.5, 59, 5.6, 4.6, 14)[::-1], ellipse_pts(75.5, 59, 5.6, 4.6, 14)[::-1]]
    return vol(art, pts, cloth(color), lighter(color, .4), .4, .3, .85, edge=.3, hl=.35, holes=holes)


@reg('1f47c')
def baby_angel(art, tone, g):
    """👼 a baby angel: a cherub with a golden halo and small white feathered wings."""
    who = Who(tone, 'n', 'baby')
    return bust(art, who, '#f6f7fa', behind=wings(art, '#ffffff', '#cfe0ff', y=88, span=.9), on_head=halo(art, 10, 22, 5.6), face='happy')


@reg('1f385')
def santa(art, tone, g):
    """🎅 Santa Claus: the red hat with white fur and pompom, a long white beard and moustache, rosy cheeks, the red
    coat with a fur collar."""
    who = Who(tone, 'm', 'older', hair='person', color='white', beard='long')
    over = santa_coat(art)
    return bust(art, who, '#e2343a', kind='none', over_body=over, on_head=santa_hat(art, 34), face='happy')


def santa_coat(art):
    fur = (('spoly', ((40, 96), (64, 104), (88, 96), (90, 104), (64, 112), (38, 104))),) + tuple(
        ('ell', x, 102 + (2 if i % 2 else 0), 4.4, 4.2, 0) for i, x in enumerate(range(40, 90, 7)))
    reg_ = biggest(outline(fur, 1.0, .5))
    out = vol(art, list(reg_[0]), ramp('#f6f7fa'), '#ffffff', .4, .25, .85, edge=.25, hl=.25, bs=True)
    out.append(path(pd([(60, 110), (68, 110), (68, 134), (60, 134)]), '#f6f7fa'))
    out += buttons(art, [64], [118, 128], 1.8, ramp('#22262f'))
    return out


@reg('1f936')
def mrs_claus(art, tone, g):
    """🤶 Mrs. Claus: white hair in a bun under a little Santa hat, round glasses, a red dress with a white fur
    collar."""
    who = Who(tone, 'w', 'older', hair='old_w', color='white', glasses=True)
    hat = santa_hat(art, 30)
    return bust(art, who, '#e2343a', kind='none', over_body=santa_coat(art), on_head=[tr(hat, 0, 0, 1)], face='smile')


@reg('1f384')
def mx_claus(art, tone, g):
    """🧑‍🎄 Mx Claus: the Santa hat, short white hair, the red coat; no beard."""
    who = Who(tone, 'n', hair='person', color='white')
    return bust(art, who, '#e2343a', kind='none', over_body=santa_coat(art), on_head=santa_hat(art, 34), face='happy')


@reg('1f9b8')
def superhero(art, tone, g):
    """🦸 a superhero: a blue suit with a gold emblem, a red cape, a domino mask, a confident smile."""
    who = W(tone, g, 'wa')
    emblem = []
    pts = [(64, 104), (78, 108), (74, 124), (64, 130), (54, 124), (50, 108)]
    emblem += vol(art, pts, GOLD_M, '#fff2a0', .38, .3, .85, edge=.3, hl=.4, k=.7)
    emblem.append(path(pd([(66, 108), (58, 118), (64, 118), (60, 127), (70, 115), (64, 115), (68, 108)]), '#e2343a'))
    behind = cape(art, '#e2343a')
    return bust(art, who, '#3a6ad0', kind='crew', behind=behind, over_body=emblem, extra_face=mask_band(art, '#2a4aa8'), face='smile')


@reg('1f9b9')
def supervillain(art, tone, g):
    """🦹 a supervillain: a dark purple suit, a black cape with a high red-lined collar, a mask and a sly grin."""
    who = W(tone, g, 'wa')
    over = []
    pts = [(64, 104), (76, 112), (64, 128), (52, 112)]
    over += vol(art, pts, ramp('#7ae04a'), '#d0ffb0', .38, .3, .85, edge=.3, hl=.4, k=.5)
    face = ('open', 'frown', 'small')
    return bust(art, who, '#5a3a8a', kind='crew', behind=cape(art, '#22202a', True, '#c0283a'), over_body=over,
                extra_face=mask_band(art, '#1c1a22'), face=face)


@reg('1f9d9')
def mage(art, tone, g):
    """🧙 a mage: the tall starry hat, a long white beard (the man), long hair, a purple robe, a staff with a glowing
    gem."""
    g = g or 'n'
    who = Who(tone, g, 'older' if g == 'm' else 'adult', hair={'n': 'long_m', 'm': 'long_m', 'w': 'wb'}[g],
              color='white' if g == 'm' else ('grey' if g == 'n' else None), beard='long' if g == 'm' else False)
    staff = [path(pd(strip([(112, 134), (110, 70)], 4.4, .05)), art.tube(WOOD, 0, 0, 1, 0))]
    staff.append(glow(art, 110, 62, 13, '#8fd4ff', .6))
    staff.append(circle(110, 63, 6, art.ball(ramp('#4ab8ff'), .35, .3, .8)))
    staff.append(circle(108, 61, 1.6, WHITE, .9))
    return bust(art, who, '#6a4ad0', kind='v', on_head=wizard_hat(art, '#5a3ab8', 30), front=staff)


@reg('1f9da')
def fairy(art, tone, g):
    """🧚 a fairy: sheer pale wings behind the shoulders, a crown of flowers, a leafy green dress, a sparkle."""
    who = W(tone, g, 'wa')
    flowers = []
    for i, x in enumerate(range(40, 92, 10)):
        y = 25 - 6 * (1 - ((x - 64) / 28) ** 2)
        flowers.append(circle(x, y, 4.2, art.ball(ramp(('#ff8ab8', '#ffd23a', '#b48aff')[i % 3]), .35, .3, .85)))
        flowers.append(circle(x, y, 1.4, '#fff6c0'))
    spark = []
    for x, y, r in ((108, 34, 6), (100, 18, 3.6), (116, 52, 3)):
        spark.append(path(pd([(x, y - r), (x + r * .25, y - r * .25), (x + r, y), (x + r * .25, y + r * .25), (x, y + r), (x - r * .25, y + r * .25),
                              (x - r, y), (x - r * .25, y - r * .25)]), '#ffe25a'))
    return bust(art, who, '#5ac06a', kind='v', behind=wings(art, '#ffffff', '#b8f0e0', kind='sheer', y=78, span=1.05),
                on_head=flowers, front=spark)


@reg('1f9db')
def vampire(art, tone, g):
    """🧛 a vampire: slicked-back dark hair with a widow's peak, a black cape with a high red-lined collar, a white
    shirt, pointed fangs in a sly smile."""
    g = g or 'n'
    who = W(tone, g, 'wb', color='black')
    fangs = [path(pd([(58.5, 77), (61, 77.6), (60, 82.5)]), '#ffffff'), path(pd([(67, 77.6), (69.5, 77), (68, 82.5)]), '#ffffff')]
    peak = []
    if g != 'w':
        who.hair = 'none'
        hm = who.hm
        slick = [(34, 56), (32, 40), (38, 25), (50, 15), (64, 12), (78, 15), (90, 25), (96, 40), (94, 56), (90, 46), (82, 38), (72, 34),
                 (64, 44), (56, 34), (46, 38), (38, 46)]
        peak = vol(art, slick, hm, lighter(hm['light'], .35), .4, .22, .85, edge=.35, hl=.35)
        peak += pcrease(art, [(48, 22), (64, 18), (80, 22)], 1.6, lighter(hm['light'], .5), .4, soft=False)
    over = lapels(art, '#22202a', '#ffffff', bow='#c0283a')
    return bust(art, who, '#22202a', kind='none', behind=cape(art, '#22202a', True, '#c0283a'), over_body=over,
                extra_face=fangs + peak, face=('open', 'frown', 'smile'))


@reg('1f9dc')
def merperson(art, tone, g):
    """🧜 a merperson: a fish tail with shimmering scales curling up out of the sea beside the body, long flowing hair
    (a crown and a trident for the merman), a shell top for the mermaid."""
    g = g or 'n'
    who = W(tone, g, 'wa', n='long_m', m='long_m')
    tail_c = {'n': '#2fb5a0', 'm': '#3a8ad8', 'w': '#2fb5a0'}[g]
    t = ramp(tail_c)
    tail = [(36, 134), (44, 112), (64, 104), (88, 108), (104, 98), (108, 82), (100, 70), (112, 66), (124, 74), (126, 60), (116, 56),
            (100, 62), (110, 52), (102, 46), (94, 64), (96, 86), (82, 98), (66, 98), (40, 104), (24, 120), (20, 134)]
    behind = vol(art, tail, t, lighter(tail_c, .5), .38, .3, .9, edge=.35, hl=.35)
    for x, y in ((90, 92), (98, 80), (52, 108), (40, 118)):
        behind += pcrease(art, [(x - 5, y), (x, y + 3), (x + 5, y)], 1.4, deeper(tail_c, .35), .4, soft=False)
    sea = [path(cd([(0, 120), (20, 116), (40, 121), (64, 117), (88, 121), (108, 116), (128, 120), (128, 128), (0, 128)], k=.8),
                art.lin([(0, '#6ad0f6', .9), (1, '#2a8ad6', .9)]))]
    over = []
    if g == 'w':
        for s in (-1, 1):
            over += vol(art, [(64 + s * 4, 116), (64 + s * 10, 106), (64 + s * 20, 106), (64 + s * 24, 116), (64 + s * 14, 120)],
                        ramp('#b48aff'), '#e8d8ff', .38, .3, .85, edge=.3, hl=.3)
    on_head = crown(art, 22, 20, 14) if g == 'm' else []
    front = sea
    if g == 'm':
        front = [path(pd(strip([(110, 134), (110, 40)], 3.4, .05)), art.tube(GOLD_M, 0, 0, 1, 0))]
        for dx in (-7, 0, 7):
            front.append(path(pd([(110 + dx - 2, 44), (110 + dx, 30), (110 + dx + 2, 44)]), art.lin([(0, '#ffe25a'), (1, '#e0960c')])))
        front.append(path(pd(strip([(102, 44), (118, 44)], 3, .05)), '#e0960c'))
        front += sea
    m = who.m
    return bust(art, who, m, kind='none', behind=behind, over_body=over, on_head=on_head, front=front)


@reg('1f9dd')
def elf(art, tone, g):
    """🧝 an elf: long pointed ears, long straight hair, a circlet of leaves, a green tunic with a leaf clasp."""
    g = g or 'n'
    who = W(tone, g, 'wb', n='long_m', m='long_m')
    m = who.m
    ears_ = []
    for s in (-1, 1):
        ear = [(64 + s * 28, 52), (64 + s * 36, 46), (64 + s * 48, 30), (64 + s * 44, 50), (64 + s * 37, 66), (64 + s * 29, 70)]
        ears_ += vol(art, ear if s > 0 else ear[::-1], m, lighter(m['light'], .3), .4 if s < 0 else .2, .3, .85, edge=.3, hl=0)
        ears_ += pcrease(art, [(64 + s * 33, 56), (64 + s * 40, 46), (64 + s * 43, 38)], 1.6, m['deep'], .45)
    leaves = []
    for i, x in enumerate(range(38, 94, 8)):
        y = 30 - 6 * (1 - ((x - 64) / 28) ** 2)
        leaves.append(ellipse(x, y, 4.4, 2.4, art.ball(ramp('#4fb24a'), .35, .3, .85), rot=-30 if i % 2 else 30))
    over = [path(cd([(58, 98), (64, 92), (70, 98), (64, 106)], k=.7), art.ball(GOLD_M, .4, .3, .8))]
    back, hd = head(art, who, 'smile')
    body_ = body(art, who, '#3a9a52', 'v')
    return back + ears_ + body_ + over + hd + leaves


@reg('1f9de')
def genie(art, tone, g):
    """🧞 a genie: blue skin, a topknot (a beard for the man), gold cuffs, arms folded, and instead of legs a swirl of
    smoke rising out of the lamp's spout."""
    g = g or 'n'
    blue = dict(hi='#d8f0ff', light='#9ad4ff', base='#5aa7e8', shade='#3a82c4', deep='#24609e', bounce='#4a90d0')
    who = Who('', g, hair={'n': 'bun', 'm': 'bun', 'w': 'bun'}[g], color='black', beard='full' if g == 'm' else False)
    who.m = blue
    smoke = [(40, 134), (46, 118), (60, 110), (80, 112), (92, 120), (104, 116), (112, 106), (118, 112), (112, 124), (96, 130), (88, 134)]
    behind = vol(art, smoke, blue, '#e0f4ff', .38, .3, .9, edge=.35, hl=.3)
    arms = [([(22, 106), (34, 128), (92, 114)], 9.5, 7.6), ([(106, 106), (94, 128), (36, 114)], 9.5, 7.6)]
    body_ = arm_body(art, who, blue, arms, kind='none', front=(1,))
    cuffs = [ellipse(92, 114, 6, 8, art.ball(GOLD_M, .35, .3, .8)), ellipse(36, 114, 6, 8, art.ball(GOLD_M, .35, .3, .8))]
    vest = []
    for s in (-1, 1):
        vest += vol(art, [(64 + s * 12, 92), (64 + s * 30, 94), (64 + s * 36, 110), (64 + s * 16, 108)], ramp('#9a3ad0'), '#e0b0ff',
                    .35, .25, .9, edge=.3, hl=.2)
    return bust(art, who, body_parts=behind + body_, over_body=vest + cuffs, face='smile')


@reg('1f9df')
def zombie(art, tone, g):
    """🧟 a zombie: grey-green skin, sunken blank eyes, a slack open mouth, torn clothes, arms reaching forward."""
    g = g or 'n'
    green = dict(hi='#e2f2c8', light='#bcdc96', base='#94c070', shade='#6e9a50', deep='#4a7034', bounce='#80aa5e')
    who = W('', g, 'wb', n='person', m='man', color='dark')
    who.m = green
    arms = [([(22, 108), (30, 128), (40, 100)], 9.5, 7.6), ([(106, 108), (98, 128), (88, 100)], 9.5, 7.6)]
    body_ = arm_body(art, who, '#7a7f8c', arms, kind='none', front=(0, 1))
    tears = [path(pd([(30, 126), (36, 118), (40, 128), (46, 120), (50, 134), (24, 134)]), '#5a5f6a')]
    hands = hand(art, green, 'back', 40, 100, -6, .95, spread=.4) + hand(art, green, 'back', 88, 100, 6, .95, flip=True, spread=.4)
    face = (('open', 'sad', 'o'))
    blank = []
    for x in (52.5, 75.5):
        blank.append(ellipse(x + .4, 60, 6, 6.4, art.fade('#3a5a28', .45)))
        blank.append(ellipse(x, 59, 4, 4.6, art.ball(ramp('#f2f4e0'), .4, .35, .8)))
        blank.append(circle(x, 60, 1.4, '#3a3a2a'))
    return bust(art, who, body_parts=body_ + tears, face=face, face_skip=('eyes', 'blush'), extra_face=blank, front=hands)


@reg('1f9cc')
def troll(art, tone, g):
    """🧌 a troll: a big lumpy head with a huge round nose, long droopy ears, small eyes under heavy brows, two
    lower fangs, a shaggy tuft of hair, grey-green skin."""
    sk = dict(hi='#d8dcc0', light='#b0b894', base='#8a9670', shade='#687454', deep='#48523a', bounce='#7a8662')
    who = Who('', 'n', hair='none', color='dark')
    who.m = sk
    out = body(art, who, '#8a6a3e', 'crew')
    for s in (-1, 1):
        ear = [(64 + s * 26, 50), (64 + s * 40, 42), (64 + s * 60, 44), (64 + s * 52, 56), (64 + s * 38, 68), (64 + s * 28, 70)]
        out += vol(art, ear if s > 0 else ear[::-1], sk, '#e0e8c8', .4 if s < 0 else .2, .3, .85, edge=.3, hl=0)
    head_ = [(64, 18), (84, 22), (96, 38), (98, 58), (94, 76), (84, 88), (64, 94), (44, 88), (34, 76), (30, 58), (32, 38), (44, 22)]
    out += vol(art, head_, sk, '#e8f0d0', .42, .32, .8, edge=.4, hl=.35)
    out.append(ellipse(64, 70, 13, 11, art.fade(sk['deep'], .35)))
    out += vol(art, [(52, 64), (56, 52), (64, 48), (72, 52), (76, 64), (72, 74), (64, 76), (56, 74)], sk, '#f0f6d8', .4, .3, .8, edge=.3, hl=.45)
    for x in (52, 76):
        out.append(ellipse(x, 50, 3, 3.4, art.rad([(0, '#6b4424'), (.55, '#3b2210'), (1, '#140a04')], .42, .6, .6)))
        out.append(circle(x - .8, 49, 1, WHITE, .9))
    out += pcrease(art, [(44, 44), (52, 41), (60, 45)], 3.4, '#3a4228', .7, soft=False) + pcrease(art, [(68, 45), (76, 41), (84, 44)], 3.4, '#3a4228', .7, soft=False)
    out += pcrease(art, [(50, 82), (64, 86), (78, 82)], 2.6, '#3a2a1a', .8, soft=False)
    for x in (54, 74):
        out.append(path(pd([(x - 2.4, 84), (x + 2.4, 84), (x, 77)]), '#fbf6e0'))
    tuft = [(50, 24), (46, 12), (54, 16), (58, 4), (64, 14), (72, 2), (74, 16), (82, 10), (80, 24), (64, 22)]
    out += vol(art, tuft, HAIRS['dark'], '#8a6a52', .4, .3, .85, edge=.3, hl=.3, k=.8)
    return out


@reg('1fac8')
def hairy_creature(art, tone, g):
    """🫈 a hairy creature: a big shaggy ape-like figure covered in brown fur from head to foot, a bare face with
    small dark eyes, long arms hanging down."""
    fur = dict(hi='#c89a70', light='#a07448', base='#7a5230', shade='#5a3a1e', deep='#3a240e', bounce='#6a4626')
    face = dict(hi='#f0d8bc', light='#d8b48e', base='#b88e66', shade='#94704c', deep='#6e4e30', bounce='#a07a56')
    shapes = (('spoly', ((64, 6), (84, 10), (94, 26), (96, 40), (110, 50), (116, 70), (120, 100), (114, 112), (108, 104), (104, 84),
                         (100, 100), (98, 118), (82, 122), (78, 106), (64, 104), (50, 106), (46, 122), (30, 118), (28, 100), (24, 84),
                         (20, 104), (14, 112), (8, 100), (12, 70), (18, 50), (32, 40), (34, 26), (44, 10))),) + tuple(
        ('ell', 64 + 52 * math.cos(a) * .9, 64 + 56 * math.sin(a) * .95, 3.6, 3.6, 0) for a in [i * .42 for i in range(15)])
    reg_ = biggest(outline(shapes, 1.2, .5))
    out = [contact_shadow(art, 64, 122, 40, 4, .25)]
    out += vol(art, list(reg_[0]), fur, '#e0b890', .4, .25, .85, edge=.35, hl=.3, bs=True)
    for pts in (([(40, 60), (36, 80), (32, 100)]), ([(88, 60), (92, 80), (96, 100)]), ([(56, 70), (54, 90)]), ([(72, 70), (74, 90)]),
                ([(64, 50), (64, 64)])):
        out += pcrease(art, pts, 2.2, fur['deep'], .4)
    fc = [(64, 20), (78, 24), (82, 36), (78, 48), (64, 52), (50, 48), (46, 36), (50, 24)]
    out += vol(art, fc, face, '#ffe8d0', .42, .32, .8, edge=.3, hl=.3)
    for x in (57, 71):
        out.append(ellipse(x, 33, 2.6, 3, art.rad([(0, '#6b4424'), (.55, '#3b2210'), (1, '#140a04')], .42, .6, .6)))
        out.append(circle(x - .7, 32, .8, WHITE, .9))
    out += pcrease(art, [(52, 28), (57, 26.5), (62, 28)], 2.2, '#3a240e', .7, soft=False) + pcrease(art, [(66, 28), (71, 26.5), (76, 28)], 2.2, '#3a240e', .7, soft=False)
    out.append(ellipse(64, 40, 4, 2.6, face['shade']))
    out += pcrease(art, [(58, 46), (64, 47.5), (70, 46)], 1.6, '#4a2a18', .7, soft=False)
    return out
