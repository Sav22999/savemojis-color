"""SavEmojis Color 3D (B) — people: person-fantasy (angel, the Clauses, heroes and villains, mage, fairy, vampire,
merpeople, elf, genie, zombie, troll, hairy creature), each from its own story."""

import math

from sets3d._people_engine import *  # noqa: F401,F403
from sets3d._people_hats import *  # noqa: F401,F403
from sets3d._people_props import *  # noqa: F401,F403
from sets3d._people_gestures import arm_body
from sets3d._people_hands import hand
from sets3d._people_gestures import cuff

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
                out += pcrease(art, [P(a, b), P((a + c) / 2, (b + d) / 2 + 1), P(c, d)], 1.6, '#98a8c0', .5)
        else:
            # sheer but clearly seen: a tinted membrane with a darker rim and veins, a soft shine
            up = [P(20, 10), P(28, -14), P(42, -34), P(60, -38), P(64, -22), P(56, -4), P(40, 8), P(26, 14)]
            lo = [P(22, 18), P(40, 16), P(56, 26), P(56, 40), P(44, 46), P(30, 38)]
            rim = deeper(tint, .35)
            for pts in (up, lo):
                q = pts if s > 0 else pts[::-1]
                c = sum(p[0] for p in q) / len(q), sum(p[1] for p in q) / len(q)
                big_ = [(c[0] + (x - c[0]) * 1.07, c[1] + (y - c[1]) * 1.07) for x, y in q]
                out.append(path(cd(big_), rim, .8))
                out.append(path(cd(q), art.lin([(0, '#ffffff', .95), (.5, tint, .9), (1, deeper(tint, .1), .9)], 0, 0, 1, 1)))
                out += pcrease(art, [pts[0], lerp(pts[0], pts[3], .5), pts[3]], 1.4, rim, .7, soft=False)
                out += pcrease(art, [pts[0], lerp(pts[0], pts[2], .5), pts[2]], 1.1, rim, .5, soft=False)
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
    # the halo floats clear above the curl (a gap); the white wings have a cool blue-grey shade and edge on white
    return fit_top(bust(art, who, '#f6f7fa', behind=wings(art, '#eef3fa', '#7f9cc8', y=88, span=.9), on_head=halo(art, 1, 22, 5.6),
                        face='happy'), -5.5)


@reg('1f385')
def santa(art, tone, g):
    """🎅 Santa Claus: the red hat with white fur and pompom, a long white beard and moustache, rosy cheeks, the red
    coat with a fur collar."""
    who = Who(tone, 'm', 'older', hair='person', color='white', beard='long')
    over = santa_coat(art)
    return fit_top(bust(art, who, '#e2343a', kind='none', over_body=over, on_head=santa_hat(art, 34), face='happy'), -4)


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
    return fit_top(bust(art, who, '#e2343a', kind='none', over_body=santa_coat(art), on_head=hat, face='smile'), -8)


@reg('1f384')
def mx_claus(art, tone, g):
    """🧑‍🎄 Mx Claus: the Santa hat, short white hair, the red coat; no beard."""
    who = Who(tone, 'n', hair='person', color='white')
    return fit_top(bust(art, who, '#e2343a', kind='none', over_body=santa_coat(art), on_head=santa_hat(art, 34), face='happy'), -4)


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
    who = Who(tone, g, 'older' if g == 'm' else 'adult', hair={'n': 'person', 'm': 'long_m', 'w': 'wb'}[g],
              color='white' if g == 'm' else ('grey' if g == 'n' else None), beard='long' if g == 'm' else False)
    staff = [path(pd(strip([(112, 134), (110, 70)], 4.4, .05)), art.tube(WOOD, 0, 0, 1, 0))]
    staff.append(glow(art, 110, 62, 13, '#8fd4ff', .6))
    staff.append(circle(110, 63, 6, art.ball(ramp('#4ab8ff'), .35, .3, .8)))
    staff.append(circle(108, 61, 1.6, WHITE, .9))
    # the tall hat must fit the tile: the whole bust a little smaller, the cone a little shorter
    return fit_top(bust(art, who, '#6a4ad0', kind='v', on_head=wizard_hat(art, '#5a3ab8', 30), front=staff), -30)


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
    return bust(art, who, '#5ac06a', kind='v', behind=wings(art, '#ffffff', '#9fe0f0', kind='sheer', y=82, span=.92),
                on_head=flowers, front=spark)


@reg('1f9db')
def vampire(art, tone, g):
    """🧛 a vampire: slicked-back dark hair with a widow's peak, a black cape with a high red-lined collar, a white
    shirt, pointed fangs in a sly smile."""
    g = g or 'n'
    who = W(tone, g, 'wb', color='black')
    fangs = [path(pd([(57.5, 76.6), (61.5, 77.4), (59.6, 85.5)]), '#ffffff'), path(pd([(66.5, 77.4), (70.5, 76.6), (68.4, 85.5)]), '#ffffff')]
    peak = []
    if g == 'm':
        who.hair = 'none'
        hm = who.hm
        slick = [(34, 56), (32, 40), (38, 25), (50, 15), (64, 12), (78, 15), (90, 25), (96, 40), (94, 56), (90, 46), (82, 38), (72, 34),
                 (64, 44), (56, 34), (46, 38), (38, 46)]
        peak = vol(art, slick, hm, lighter(hm['light'], .35), .4, .22, .85, edge=.35, hl=.35)
        peak += pcrease(art, [(48, 22), (64, 18), (80, 22)], 1.6, lighter(hm['light'], .5), .4, soft=False)
    over = lapels(art, '#22202a', '#ffffff', bow='#c0283a')
    return bust(art, who, '#22202a', kind='none', behind=cape(art, '#22202a', True, '#c0283a'), over_body=over,
                extra_face=fangs + peak, face=('open', 'frown', 'smile'))


def fish_tail(art, color, base=(70, 132), up=((84, 108), (100, 84), (102, 58)), fluke=(102, 44)):
    """A fish tail rising out of the water: a tapering scaly body curving up, ending in a big forked fluke."""
    t = ramp(color)
    pts = [base] + list(up)
    curve = smooth_pts(pts, 6, closed=False)
    n = len(curve)
    left, right = [], []
    for i, (x, y) in enumerate(curve):
        u = i / (n - 1)
        hw = 15 * (1 - u) + 4 * u
        a, b = curve[max(i - 1, 0)], curve[min(i + 1, n - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        left.append((x - dy / L * hw, y + dx / L * hw))
        right.append((x + dy / L * hw, y - dx / L * hw))
    body_ = left + right[::-1]
    fx, fy = fluke
    fl = [(fx - 3, fy + 16), (fx - 22, fy - 2), (fx - 26, fy - 16), (fx - 12, fy - 8), (fx, fy - 2), (fx + 10, fy - 14),
          (fx + 21, fy - 19), (fx + 17, fy - 2), (fx + 5, fy + 16)]
    out = vol(art, fl, t, lighter(color, .5), .38, .3, .85, edge=.35, hl=.3)
    for a_, b_ in (((fx - 2, fy + 10), (fx - 20, fy - 10)), ((fx + 2, fy + 10), (fx + 18, fy - 14)), ((fx, fy + 10), (fx + 2, fy - 2))):
        out += pcrease(art, [a_, lerp(a_, b_, .5), b_], 1.3, deeper(color, .3), .5, soft=False)
    out += vol(art, body_, t, lighter(color, .5), .38, .3, .85, edge=.35, hl=.35)
    # scales: rows of small arcs along the body
    for i in range(2, n - 2, 2):
        x, y = curve[i]
        w = 10 * (1 - i / (n - 1)) + 3
        for k in (-.5, 0, .5):
            cx, cy = x + k * w, y + abs(k) * 2
            out += pcrease(art, [(cx - 3, cy), (cx, cy + 2.4), (cx + 3, cy)], 1.1, deeper(color, .3), .45, soft=False)
    return out


@reg('1f9dc')
def merperson(art, tone, g):
    """🧜 a merperson in the sea: the head and shoulders out of the water and, beside, the fish tail rising out of the
    waves with its scales and its big forked fin; long flowing hair (a crown and a trident for the merman), a shell
    top for the mermaid."""
    g = g or 'n'
    who = W(tone, g, 'wa', n='person', m='man')
    tail_c = {'n': '#22b0a0', 'm': '#2a7ad8', 'w': '#22b0a0'}[g]
    m = who.m
    over = []
    if g == 'w':
        for s_ in (-1, 1):
            over += vol(art, [(64 + s_ * 4, 116), (64 + s_ * 10, 104), (64 + s_ * 22, 104), (64 + s_ * 27, 116), (64 + s_ * 15, 121)],
                        ramp('#b48aff'), '#e8d8ff', .38, .3, .85, edge=.3, hl=0)
    on_head = crown(art, 20, 24, 17) if g == 'm' else []
    person = bust(art, who, m, kind='none', over_body=over, on_head=on_head)
    out = fish_tail(art, tail_c)
    out.append(tr(person, 2, 20, .74))
    if g == 'm':
        out += trident(art, 15.5, 124, 16)
    water = [path(cd([(0, 112), (20, 108), (40, 113), (64, 109), (88, 113), (108, 108), (128, 112), (128, 128), (0, 128)], k=.8),
                  art.lin([(0, '#6ad0f6', .95), (1, '#2a8ad6', .95)]))]
    if g == 'm':
        # the arm: down from the shoulder into the water, the forearm rising out of it to the fist round the shaft
        arm = (('limb', ((26, 100), (10, 116), (15, 96)), (6.4, 5.0, 4.4), ((.6, .4), (.6, .3))),)
        reg_ = biggest(outline(arm, 1.2, .45))
        out += vol(art, list(reg_[0]), m, lighter(m['light'], .3), .4, .25, .9, edge=.35, hl=0, bs=True)
        out += hand(art, m, 'fist', 14.5, 95, 0, .86)
    out += water
    out += pcrease(art, [(30, 118), (40, 116), (50, 118)], 1.6, '#ffffff', .6, soft=False)
    out += pcrease(art, [(84, 120), (96, 118), (108, 120)], 1.6, '#ffffff', .6, soft=False)
    return out


def trident(art, x, y0, y1):
    """A bold gold trident held upright: a thick shaft from y0 up to the head at y1 + 26, a crossbar, three strong
    prongs (the middle one taller), each with a barb; the head is ONE gold solid."""
    out = [path(pd([(x - 2.7, y1 + 28), (x + 2.7, y1 + 28), (x + 2.7, y0), (x - 2.7, y0)]), art.tube(GOLD_M, 0, 0, 1, 0))]
    yb = y1 + 26                     # the crossbar
    w = 9.5
    shapes = [('cap', (x - w, yb), (x + w, yb), 3.0, 3.0), ('cap', (x, yb + 6), (x, yb), 3.6, 3.0),
              ('line', ((x - w, yb), (x - w - 1, yb - 10), (x - w, y1 + 4)), 2.6, 1.8),
              ('line', ((x + w, yb), (x + w + 1, yb - 10), (x + w, y1 + 4)), 2.6, 1.8),
              ('line', ((x, yb), (x, y1)), 2.8, 1.9)]
    for px, top in ((x - w, y1 + 4), (x + w, y1 + 4), (x, y1)):
        # an arrow-like tip with its two barbs
        shapes.append(('poly', ((px, top - 4), (px + 4.6, top + 5), (px + 1.6, top + 3.6), (px, top + 6), (px - 1.6, top + 3.6),
                                (px - 4.6, top + 5))))
    reg_ = biggest(outline(tuple(shapes), .7, .35))
    out += vol(art, list(reg_[0]), GOLD_M, '#fff6b0', .36, .25, .85, edge=.3, hl=.45, bs=True)
    out += pcrease(art, [(x - w + 2, yb + 1.2), (x + w - 2, yb + 1.2)], 1.2, '#a8640a', .5, soft=False)
    return out


@reg('1f9dd')
def elf(art, tone, g):
    """🧝 an elf: long pointed ears, long straight hair, a circlet of leaves, a green tunic with a leaf clasp."""
    g = g or 'n'
    who = W(tone, g, 'wb', n='person', m='man')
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
    if g == 'w':
        # a long ponytail falling from the topknot down the back to the shoulder
        tail = [(70, 4), (84, 8), (96, 24), (104, 48), (106, 74), (100, 96), (92, 100), (96, 76), (94, 50), (86, 28), (74, 16)]
        behind += vol(art, tail, HAIRS['black'], '#8a8290', .4, .25, .85, edge=.35, hl=.3)
    # the upper arms bare down the sides, an open purple vest wrapping the torso
    arms = [([(24, 104), (26, 128)], 10, 8.6), ([(104, 104), (102, 128)], 10, 8.6)]
    body_ = arm_body(art, who, blue, arms, kind='none')
    vest = []
    for s_ in (-1, 1):
        pan = [(64 + s_ * 9, 92), (64 + s_ * 26, 93), (64 + s_ * 40, 102), (64 + s_ * 44, 136), (64 + s_ * 16, 136), (64 + s_ * 12, 110)]
        vest += vol(art, pan if s_ > 0 else pan[::-1], ramp('#8a3ac8'), '#e0b0ff', .3 if s_ < 0 else .2, .2, .9, edge=.3, hl=.2)
    # the forearms folded across the chest (blue, with blue hands tucked at the far elbows), thin gold bands at the
    # wrists; the upper one casts a soft shadow on the lower
    from sets3d._people_gestures import limb_shadow
    folded = hand(art, blue, 'back', 92, 116, 40, .78, spread=0, arm=([(28, 128)], 7.8, 6), nails_on=False)
    folded += cuff(art, '#ffc83a', (82, 118.4), (28, 128), 6.2)
    folded += limb_shadow(art, (100, 126), (40, 113), 6.6, blue['deep'], .4)
    folded += hand(art, blue, 'back', 36, 110, -40, .78, flip=True, spread=0, deep=.08, arm=([(100, 126)], 7.8, 6), nails_on=False)
    folded += cuff(art, '#ffc83a', (46, 112.2), (100, 126), 6.2)
    return fit_top(bust(art, who, body_parts=behind + body_, over_body=vest + folded, face='smile'), -1.5)


@reg('1f9df')
def zombie(art, tone, g):
    """🧟 a zombie: grey-green skin, sunken blank eyes, a slack open mouth, torn clothes, arms reaching forward."""
    g = g or 'n'
    green = dict(hi='#e2f2c8', light='#bcdc96', base='#94c070', shade='#6e9a50', deep='#4a7034', bounce='#80aa5e')
    who = W('', g, 'wb', n='person', m='man', color='dark')
    who.m = green
    # torn sleeves to the elbows, the bare forearms reaching forward and up to the hands (one solid each, no pale
    # nail beads)
    arms = [([(22, 108), (30, 130), (36, 120)], 9.5, 7.8), ([(106, 108), (98, 130), (92, 120)], 9.5, 7.8)]
    body_ = arm_body(art, who, '#7a7f8c', arms, kind='none', front=(0, 1))
    tears = [path(pd([(30, 126), (36, 118), (40, 128), (46, 120), (50, 134), (24, 134)]), '#5a5f6a')]
    hands = (hand(art, green, 'back', 40, 100, -6, .95, spread=.4, arm=([(36, 121)], 6.6, 5.4), nails_on=False) +
             hand(art, green, 'back', 88, 100, 6, .95, flip=True, spread=.4, arm=([(92, 121)], 6.6, 5.4), nails_on=False))
    for x0, s_ in ((36, -1), (92, 1)):
        rag = [(x0 - 8, 118), (x0 - 4, 125), (x0, 119), (x0 + 4, 126), (x0 + 8, 119), (x0 + 7, 128), (x0 - 7, 128)]
        hands += vol(art, rag, ramp('#7a7f8c'), '#b8bcc6', .4, .3, .9, edge=.3, hl=0, k=.6)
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
    far_fur = dict(fur, light='#8a6038', base='#664222', shade='#4a2e16', hi='#a87c54')
    face = dict(hi='#f0d8bc', light='#d8b48e', base='#b88e66', shade='#94704c', deep='#6e4e30', bounce='#a07a56')

    def furry(shapes, every=11, size=4.2):
        """The union of the shapes with big fur locks standing out along its outline (soft pointed tufts)."""
        base = biggest(outline(shapes, 1.2, .6))
        pts = list(base[0])
        cx = sum(p[0] for p in pts) / len(pts)
        cy = sum(p[1] for p in pts) / len(pts)
        locks, acc = [], 0
        for i in range(len(pts)):
            a, b = pts[i - 1], pts[i]
            acc += math.hypot(b[0] - a[0], b[1] - a[1])
            if acc < every or b[1] > 112:
                continue
            acc = 0
            t = (b[0] - a[0], b[1] - a[1])
            L = math.hypot(*t) or 1
            t = (t[0] / L, t[1] / L)
            n = (-t[1], t[0])
            if (b[0] - cx) * n[0] + (b[1] - cy) * n[1] < 0:
                n = (-n[0], -n[1])
            # a tuft leaning down (fur hangs)
            tip = (b[0] + n[0] * size + 0 * t[0], b[1] + n[1] * size + 2.2)
            locks.append(('poly', ((round(b[0] - t[0] * 3.4, 1), round(b[1] - t[1] * 3.4, 1)), (round(tip[0], 1), round(tip[1], 1)),
                                   (round(b[0] + t[0] * 3.4, 1), round(b[1] + t[1] * 3.4, 1)))))
        return biggest(outline(tuple(shapes) + tuple(locks), .9, .5))

    out = [contact_shadow(art, 64, 120, 40, 3.6, .25)]
    # the far arm and leg behind, a tone deeper
    far = furry((('limb', ((78, 46), (90, 72), (96, 96)), (9, 7.4, 7.6), ((.6, .4), (.6, .3))), ('ell', 97, 100, 6.4, 7, -10),
                 ('limb', ((74, 82), (84, 100), (90, 114)), (10, 8, 7), ((.6, .4), (.5, .3))), ('ell', 93, 116, 8.4, 4, 0)))
    out += vol(art, list(far[0]), far_fur, '#c09070', .4, .25, .85, edge=.35, hl=0, bs=True)
    # the body hunched forward (walking to the left), the head low in front, the near arm swinging long, the near
    # leg striding forward: ONE furry silhouette
    near = furry((('ell', 68, 60, 25, 30, -20), ('ell', 48, 30, 15, 16, 0), ('cap', (50, 40), (60, 50), 11, 13),
                  ('limb', ((50, 48), (38, 74), (32, 98)), (9.6, 7.6, 7.8), ((.6, .4), (.6, .3))), ('ell', 31, 102, 6.6, 7.4, 10),
                  ('limb', ((58, 84), (50, 100), (42, 114)), (10.4, 8.2, 7.2), ((.6, .4), (.5, .3))), ('ell', 38, 116, 8.6, 4, 0)))
    out += vol(art, list(near[0]), fur, '#e0b890', .4, .25, .85, edge=.35, hl=.3, bs=True)
    for pts in (([(60, 44), (70, 56), (78, 74)]), ([(44, 56), (38, 76), (34, 92)]), ([(54, 90), (48, 104)]), ([(70, 40), (82, 52)]),
                ([(64, 68), (66, 82)])):
        out += pcrease(art, pts, 2.2, fur['deep'], .4)
    # the bare face low in front of the head
    fc = [(42, 20), (52, 21), (56, 30), (53, 40), (44, 43), (36, 39), (34, 30), (37, 23)]
    out += vol(art, fc, face, '#ffe8d0', .42, .32, .8, edge=.3, hl=.3)
    for x in (40.5, 49.5):
        out.append(ellipse(x, 28, 2.2, 2.6, art.rad([(0, '#6b4424'), (.55, '#3b2210'), (1, '#140a04')], .42, .6, .6)))
        out.append(circle(x - .6, 27.2, .7, WHITE, .9))
    out += pcrease(art, [(36.5, 24), (40.5, 22.8), (44.5, 24.2)], 2.2, '#3a240e', .75, soft=False)
    out += pcrease(art, [(46, 24.2), (50, 22.8), (54, 24)], 2.2, '#3a240e', .75, soft=False)
    out.append(ellipse(44.5, 34, 3.4, 2.2, face['shade']))
    out += pcrease(art, [(40, 39), (44.5, 40.2), (49, 39)], 1.6, '#4a2a18', .7, soft=False)
    return out
