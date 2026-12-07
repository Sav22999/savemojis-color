"""SavEmojis Color — flowers, plants, trees, leaves, nests, mushroom."""

from sets._animals_kit import *  # noqa: F401,F403
from sets._animals_faces import solid

LEAF = ('#5cb34a', '#3f8f34')
LEAF_L = '#8fd66e'
STEM = '#4a9a3a'
TRUNK = ('#9a6236', '#76461e')


def leaf_d(x0, y0, x1, y1, w=.42):
    """A pointed leaf from (x0, y0) to (x1, y1)."""
    dx, dy = x1 - x0, y1 - y0
    nx, ny = -dy * w, dx * w
    return (f'M{num(x0)} {num(y0)}Q{num(x0 + dx * .5 + nx)} {num(y0 + dy * .5 + ny)} {num(x1)} {num(y1)}'
            f'Q{num(x0 + dx * .5 - nx)} {num(y0 + dy * .5 - ny)} {num(x0)} {num(y0)}Z')


def leaf(x0, y0, x1, y1, w=.42, colors=LEAF, vein=True):
    out = sp(leaf_d(x0, y0, x1, y1, w), *colors)
    if vein:
        out.append(seg(x0 + (x1 - x0) * .12, y0 + (y1 - y0) * .12, x0 + (x1 - x0) * .75, y0 + (y1 - y0) * .75, 2.2, LEAF_L, .8))
    return out


def petals(cx, cy, n, r, rx, ry, color, start=-90, shade=None):
    def parts(c):
        return [ellipse(*polar(cx, cy, r, start + i * 360 / n), rx, ry, c, rotate=start + i * 360 / n) for i in range(n)]
    return solid(parts, color, shade) if shade else parts(color)


def cherry_blossom():
    P, PS, D = '#ffb3cc', '#f07aa2', '#e8508a'
    out = []
    def parts(c):
        r = []
        for i in range(5):
            a = -90 + i * 72
            x, y = polar(64, 64, 28, a)
            r.append(ellipse(x, y, 28, 22, c, rotate=a))
        return r
    out += solid(parts, P, PS)
    for i in range(5):
        a = -90 + i * 72
        x, y = polar(64, 64, 55, a)
        x1, y1 = polar(64, 64, 46, a)
        out.append(path(f'M{num(polar(x, y, 7, a - 90)[0])} {num(polar(x, y, 7, a - 90)[1])}L{num(x1)} {num(y1)}'
                        f'L{num(polar(x, y, 7, a + 90)[0])} {num(polar(x, y, 7, a + 90)[1])}Z', '#ffffff'))
        out.append(seg(64, 64, *polar(64, 64, 22, a + 36), 2.6, D))
        out.append(circle(*polar(64, 64, 22, a + 36), 3.2, '#ffd23f'))
    out += [circle(64, 64, 9, D), gloss(44, 30, 10, 5, -30, .5)]
    return out


def white_flower():
    W, WS = '#fffdfb', '#f0bfd0'
    out = petals(64, 64, 8, 30, 20, 13, W, -90, WS)
    out += petals(64, 64, 8, 18, 12, 8, '#ffe8f0', -67.5)
    out += [circle(64, 64, 10, '#ffd23f'), circle(61, 61, 3.5, WHITE, .6), gloss(48, 30, 9, 4, -30, .6)]
    return out


def lotus():
    P, PS, L = '#ff9ec4', '#e8709e', '#ffd0e2'
    out = sp('M8 98C8 88 30 84 64 84C98 84 120 88 120 98C120 108 98 112 64 112C30 112 8 108 8 98Z', '#5cb34a', '#3f8f34')
    out += sp('M64 96C40 96 18 84 10 60C30 62 48 74 64 96Z', P, PS) + sp('M64 96C88 96 110 84 118 60C98 62 80 74 64 96Z', P, PS)
    out += sp('M64 96C46 90 30 70 30 40C48 50 60 70 64 96Z', P, PS) + sp('M64 96C82 90 98 70 98 40C80 50 68 70 64 96Z', P, PS)
    out += sp('M64 96C52 80 48 50 64 18C80 50 76 80 64 96Z', L, PS)
    out += [gloss(58, 50, 3, 12, 10, .5)]
    return out


def rosette():
    O, OS, R, RS, Y = '#ff9a3a', '#d8641a', '#ef4a3c', '#b8302a', '#ffd23f'
    out = []
    for k, (r, n, rx, ry, c, sc_, off) in enumerate(((42, 12, 13, 18, O, OS, 0), (28, 10, 11, 14, R, RS, 18), (14, 8, 8, 10, Y, '#f0a81c', 0))):
        for i in range(n):
            a = -90 + off + i * 360 / n
            x, y = polar(64, 64, r, a)
            out.append(ellipse(x + 2, y + 2.5, rx, ry, sc_, rotate=a + 90))
        for i in range(n):
            a = -90 + off + i * 360 / n
            x, y = polar(64, 64, r, a)
            out += [ellipse(x, y, rx, ry, c, rotate=a + 90),
                    ellipse(*polar(64, 64, r - ry * .35, a), rx * .35, ry * .4, sc_, .45, rotate=a + 90)]
        out.append(circle(64, 64, r - ry * .55, c))
    for i in range(7):
        out.append(circle(*polar(64, 64, 5, i * 360 / 7), 1.8, '#d8641a'))
    out += [circle(64, 64, 2, '#d8641a'), gloss(38, 30, 9, 4.5, -35, .5)]
    return out


def rose_head(cx, cy, s, R=('#e8343c', '#b8202a'), inner='#c8202c'):
    out = solid(lambda c: [circle(cx, cy, 24 * s, c)], *R)
    out += [band(cx, cy + 2 * s, 15 * s, 5 * s, 160, 380, inner), band(cx + 2 * s, cy, 7 * s, 4.5 * s, 200, 470, inner)]
    out += [path(f'M{num(cx - 24 * s)} {num(cy)}C{num(cx - 22 * s)} {num(cy + 22 * s)} {num(cx + 22 * s)} {num(cy + 22 * s)} '
                 f'{num(cx + 24 * s)} {num(cy)}C{num(cx + 14 * s)} {num(cy + 10 * s)} {num(cx - 14 * s)} {num(cy + 10 * s)} {num(cx - 24 * s)} {num(cy)}Z', R[1], .55)]
    out += [gloss(cx - 10 * s, cy - 12 * s, 7 * s, 3.5 * s, -30, .5)]
    return out


def rose():
    out = [seg(64, 124, 64, 66, 6, STEM)]
    for y, m in ((108, 1), (92, -1), (78, 1)):
        out.append(path(f'M{64 + 2.5 * m} {y - 4}L{64 + 9 * m} {y - 7}L{64 + 2.5 * m} {y + 2}Z', STEM))
    out += leaf(64, 100, 28, 84, .45) + leaf(64, 86, 102, 70, .45)
    out += rose_bloom(64, 42, 1.25)
    return out


def wilted():
    R, RS = '#c8506a', '#9a3048'
    stem = [(60, 122), (60, 96), (64, 72), (74, 54), (88, 44), (100, 48)]
    out = [seg(*p0, *p1, 6, '#8a9a4a') for p0, p1 in zip(stem, stem[1:])]
    out += leaf(60, 98, 34, 90, .4, ('#9aaa5a', '#7a8a3a')) + leaf(62, 84, 86, 92, .4, ('#9aaa5a', '#7a8a3a'))
    out += solid(lambda c: [ellipse(104, 62, 14, 20, c, rotate=-15), ellipse(92, 66, 10, 16, c, rotate=25),
                            ellipse(112, 70, 9, 14, c, rotate=-40)], R, RS)
    out += [ellipse(100, 48, 10, 6, '#9aaa5a')]
    out += [ellipse(72, 112, 8, 5, R, rotate=30), ellipse(96, 104, 6, 4, R, rotate=-20)]
    out += [gloss(100, 56, 3, 7, -15, .4)]
    return out


def hibiscus():
    P, PS, D = '#ff5a7a', '#d8385a', '#a8203e'
    def parts(c):
        return [ellipse(*polar(64, 64, 28, -90 + i * 72), 28, 25, c, rotate=-90 + i * 72) for i in range(5)]
    out = solid(parts, P, PS)
    for i in range(5):
        a = -90 + i * 72
        out.append(seg(64, 64, *polar(64, 64, 34, a), 3, D, .6))
    out += [circle(64, 64, 14, D), seg(64, 64, 94, 30, 4.5, '#ffd23f')]
    for x, y in ((92, 26), (98, 32), (90, 34), (96, 24)):
        out.append(circle(x, y, 3.2, '#ff9a2e'))
    out += [gloss(40, 36, 10, 5, -30, .5)]
    return out


def sunflower():
    """🌻 a sunflower as it grows: a big head facing us on a green stem with two broad leaves; around the head two rings
    of long pointed golden petals, the back ring darker, in between; a large brown disc of seeds packed in spirals
    (the golden angle), lighter in the middle where the florets are still young."""
    cx, cy = 64, 50
    out = []
    # stem and leaves
    out += solid(lambda c: [seg(64, 124, 63, 84, 8, c)], STEM, '#3a7a2e')
    out += leaf(63, 108, 26, 92, .36) + leaf(64, 102, 102, 84, .36)
    # petals: the back ring between the front ones, both pointed and a little uneven
    def ring(n, r0, r1, w, start):
        return lambda c: [path(leaf_d(*polar(cx, cy, r0, start + k * 360 / n), *polar(cx, cy, r1 + (k % 3 - 1) * 1.2,
                                                                                     start + k * 360 / n), w), c)
                          for k in range(n)]
    out += solid(ring(16, 16, 45, .27, -78.75), '#f2a812', '#d08000')
    out += solid(ring(16, 16, 43, .3, -90), '#ffd12e', '#f0a810')
    out += [path(leaf_d(*polar(cx, cy, 21, -90 + k * 22.5), *polar(cx, cy, 38, -90 + k * 22.5), .09), '#ffe680', .7)
            for k in range(16)]
    # the disc of seeds
    out += sc(cx, cy, 21, '#6e3f1a', '#4a2810')
    out += [circle(cx, cy, 19, '#7c4a20')]
    for k in range(1, 90):
        r = 1.95 * k ** .5
        if r > 18.2:
            break
        x, y = polar(cx, cy, r, k * 137.508)
        out.append(circle(x, y, .9 + r * .045, '#4f2a10' if k % 2 else '#9a6430'))
    out += [circle(cx, cy, 5.5, '#8a6a2a', .55), gloss(52, 40, 6, 3, -35, .35)]
    return out


def blossom():
    Y, YS = '#ffd84a', '#f0a81c'
    def parts(c):
        return [circle(*polar(64, 64, 30, -90 + i * 72), 24, c) for i in range(5)]
    out = solid(parts, Y, YS)
    out += [circle(64, 64, 18, '#ff9a2e'), circle(64, 64, 12, '#ffb84a')]
    out += [gloss(50, 28, 9, 5, -30, .55)]
    return out


def tulip():
    R, RS = '#ff4a6a', '#d02a4a'
    out = [seg(64, 122, 64, 70, 6, STEM)]
    out += leaf(62, 120, 30, 64, .3) + leaf(66, 120, 98, 70, .3)
    out += sp('M38 30L52 42L64 24L76 42L90 30C94 56 84 76 64 76C44 76 34 56 38 30Z', R, RS)
    out += [path('M64 24L76 42L70 74C66 64 64 44 64 24Z', '#ff7a90')]
    out += [gloss(46, 48, 4, 10, 10, .5)]
    return out


def hyacinth():
    P, PS, L = '#9a6cf0', '#7248c8', '#c4a8ff'
    out = [seg(64, 122, 64, 40, 6, STEM)]
    out += leaf(62, 122, 34, 74, .25) + leaf(66, 122, 94, 74, .25)
    rows = ((64, 14, 1), (52, 26, 2), (64, 30, 1), (48, 42, 2), (64, 46, 1), (52, 58, 2), (64, 62, 1), (56, 74, 2))
    florets = []
    for x, y, n in rows:
        if n == 1:
            florets.append((x, y))
        else:
            florets += [(x, y), (128 - x, y)]
    out += solid(lambda c: [circle(x, y, 10, c) for x, y in florets], P, PS)
    for x, y in florets:
        out += [circle(x, y, 4.5, L), circle(x, y, 1.8, '#5a38a8')]
    out += [gloss(50, 20, 4, 2.5, -30, .5)]
    return out


def bouquet():
    out = []
    # stems and greens behind the flowers
    for x1, y1 in ((36, 34), (92, 34), (64, 22), (50, 30), (78, 30)):
        out.append(seg(64, 92, x1, y1, 4, STEM))
    out += leaf(62, 70, 14, 52, .4) + leaf(66, 70, 114, 52, .4) + leaf(64, 60, 40, 14, .35) + leaf(64, 60, 90, 12, .35)
    # flowers: a daisy, blue blooms, a tulip and a rose in front
    out += solid(lambda c: [ellipse(*polar(94, 38, 10, -90 + i * 40), 4.5, 9, c, rotate=i * 40) for i in range(9)], '#ffffff', '#cfd6e2')
    out += [circle(94, 38, 6, '#ffc83a'), circle(93, 37, 3, '#ffe27a')]
    out += solid(lambda c: [circle(*polar(34, 40, 8, -90 + i * 72), 7, c) for i in range(5)], '#7cc4ff', '#4a94d8')
    out += [circle(34, 40, 4.5, '#ffffff')]
    out += sp('M54 24C54 12 58 8 64 4C70 8 74 12 74 24C74 32 70 36 64 36C58 36 54 32 54 24Z', '#ff7eb0', '#e0558c')
    out += [path('M64 4C60 12 60 24 64 36C68 24 68 12 64 4Z', '#e0558c', .6)]
    out += rose_bloom(64, 50, .85)
    # the paper cone with a fold, and the bow
    out += sp('M22 66L106 66L78 124H50Z', '#c9a8f0', '#9a78d0')
    out += [path('M22 66L106 66L97 80L64 73L31 80Z', '#dcc4fa'), path('M64 73L97 80L78 124H64Z', '#b592e6', .7)]
    out += [path('M50 94L64 102L78 94L76 110L64 102L52 110Z', '#ff5a8a'), path('M64 102L58 118L63 116L64 104Z', '#e8407a'),
            path('M64 102L70 118L65 116Z', '#e8407a'), circle(64, 102, 5, '#e8407a')]
    out += [gloss(42, 73, 8, 3, -10, .5)]
    return out


def seedling():
    out = sp('M14 112C14 98 36 90 64 90C92 90 114 98 114 112Z', '#a8723e', '#86542a')
    out += [seg(64, 104, 64, 58, 7, STEM)]
    out += leaf(64, 62, 18, 40, .5) + leaf(64, 56, 108, 26, .5)
    out += [gloss(36, 98, 10, 3, -10, .4)]
    return out


def potted_plant():
    out = leaf(64, 70, 22, 30, .4) + leaf(64, 70, 106, 30, .4) + leaf(64, 70, 46, 8, .36) + leaf(64, 70, 84, 8, .36)
    out += leaf(64, 74, 14, 62, .32) + leaf(64, 74, 114, 62, .32)
    out += sp('M30 70H98L90 120H38Z', '#e2703a', '#bc5020')
    out += sr(26, 64, 76, 14, 6, '#f08a4a', '#c8602a')
    out += [gloss(42, 92, 4, 12, 0, .4)]
    return out


def evergreen():
    G, GS = '#3faa5a', '#2a8442'
    out = sr(56, 98, 16, 24, 4, *TRUNK)
    out += sp(rounded_polygon([(64, 50), (112, 104), (16, 104)], 8), G, GS)
    out += sp(rounded_polygon([(64, 26), (102, 74), (26, 74)], 8), G, GS)
    out += sp(rounded_polygon([(64, 4), (92, 46), (36, 46)], 7), G, GS)
    out += [gloss(50, 30, 4, 9, 30, .45), gloss(42, 62, 4, 9, 35, .35)]
    return out


def deciduous():
    G, GS = '#5cb34a', '#3f8f34'
    out = [path('M56 122L58 80L44 66L50 62L62 72L66 56L72 58L70 80L84 70L88 74L72 88L74 122Z', TRUNK[0])]
    out += solid(lambda c: [circle(64, 40, 30, c), circle(34, 60, 24, c), circle(94, 60, 24, c), circle(64, 70, 24, c)], G, GS)
    out += [circle(48, 34, 4, '#8fd66e'), circle(84, 50, 3.5, '#8fd66e'), circle(40, 66, 3.5, '#8fd66e')]
    out += [gloss(48, 22, 12, 6, -30, .5)]
    return out


def palm():
    G, GS = '#4fb04a', '#368a34'
    out = sp('M60 124C60 96 62 70 70 44H78C72 70 72 96 74 124Z', '#c08a50', '#9a6834')
    for y in (60, 76, 92, 108):
        out.append(rect(62, y, 12, 2.6, 1.3, '#8a5a2e', rotate=(-6, 68, y)))
    for x1, y1, bend in ((14, 46, 1), (24, 18, 1), (66, 6, 0), (108, 18, -1), (118, 48, -1)):
        out += leaf(72, 40, x1, y1, .26, (G, GS))
    out += sc(64, 46, 7, '#7a4a22', '#5a3214') + sc(80, 46, 7, '#7a4a22', '#5a3214')
    return out


def cactus():
    G, GS, L = '#4fae5a', '#2f8a40', '#8fd696'
    out = solid(lambda c: [rect(50, 14, 28, 102, 14, c), rect(18, 40, 18, 40, 9, c), rect(18, 66, 40, 16, 8, c),
                           rect(92, 30, 18, 40, 9, c), rect(72, 56, 38, 16, 8, c)], G, GS)
    out += [rect(62, 24, 4, 84, 2, GS, .6)]
    for x, y in ((56, 30), (72, 44), (56, 62), (72, 86), (24, 50), (100, 40), (56, 96)):
        out += [seg(x - 2, y - 2, x + 2, y + 2, 2, L), seg(x - 2, y + 2, x + 2, y - 2, 2, L)]
    out += sp('M34 112H94L90 124H38Z', '#e2703a', '#bc5020')
    out += [circle(64, 12, 7, '#ff6f9a'), gloss(58, 24, 3, 10, 0, .45)]
    return out


def rice():
    Y, YS = '#f2c44a', '#d4a02a'
    out = []
    for x0, x1, y1 in ((64, 30, 18), (64, 64, 8), (64, 98, 18)):
        out += [seg(x0, 120, x0 + (x1 - x0) * .4, 60, 4.5, '#c8a040'), seg(x0 + (x1 - x0) * .4, 60, x1, y1, 4, '#c8a040')]
        for k in range(5):
            t = .2 + k * .16
            px = x0 + (x1 - x0) * (.4 + .6 * t)
            py = 60 + (y1 - 60) * t
            out += [ellipse(px - 5, py, 5, 3, Y, rotate=-30), ellipse(px + 5, py, 5, 3, YS, rotate=30)]
    out += [rect(48, 88, 32, 10, 5, '#d8542a')]
    out += leaf(62, 110, 30, 96, .3, ('#9aaa5a', '#7a8a3a'), False)
    return out


def herb():
    out = [seg(40, 118, 76, 30, 5, STEM)]
    for t, side in ((.15, 1), (.3, -1), (.45, 1), (.6, -1), (.75, 1)):
        x0, y0 = 40 + 36 * t, 118 - 88 * t
        x1, y1 = x0 + 30 * side, y0 - 12
        out += leaf(x0, y0, x1, y1, .45)
    out += leaf(76, 30, 84, 6, .45)
    return out


def clover(n):
    G, GS = '#4fb04a', '#368a34'
    out = [path('M62 70C60 90 52 108 40 122L46 124C58 110 66 92 68 70Z', STEM)]
    angles = [-90, 30, 150] if n == 3 else [-135, -45, 45, 135]
    size = 26 if n == 3 else 23
    def parts(c):
        return [heart(*polar(64, 64, size * .95, a), size, c, rotate=a + 90) for a in angles]
    out += solid(parts, G, GS)
    for a in angles:
        out.append(seg(64, 64, *polar(64, 64, size * 1.1, a), 2.4, LEAF_L, .6))
    out += [gloss(*polar(58, 58, size, angles[0]), 6, 3, -30, .5)]
    return out


MAPLE = [(64, 4), (73, 26), (86, 18), (82, 46), (102, 32), (98, 48), (120, 50), (104, 64), (110, 72), (84, 76), (90, 94),
         (68, 84), (66, 116), (62, 116), (60, 84), (38, 94), (44, 76), (18, 72), (24, 64), (8, 50), (30, 48), (26, 32), (46, 46),
         (42, 18), (55, 26)]


def maple():
    R, RS = '#e8483a', '#bc2e22'
    out = sp(rounded_polygon(MAPLE, 2.5), R, RS)
    for a in (-90, -30, -150, 20, 160):
        out.append(seg(64, 80, *polar(64, 80, 38, a), 2.4, '#ff8a6a', .7))
    out += [seg(64, 80, 64, 122, 4, '#a8301e'), gloss(46, 40, 8, 4, -30, .45)]
    return out


def fallen_leaf():
    out = leaf(26, 110, 90, 30, .5, ('#e88a2a', '#c0601a'))
    out += leaf(54, 116, 116, 72, .45, ('#c85a2a', '#9a3e1a'))
    out += [seg(26, 110, 14, 122, 3.5, '#a8501a')]
    out += [gloss(48, 60, 8, 4, -45, .45)]
    return out


def fluttering():
    out = []
    out += [rect(6, 40, 50, 4, 2, '#9adcff', rotate=(-8, 6, 42)), rect(16, 70, 40, 4, 2, '#9adcff', rotate=(-6, 16, 72)),
            rect(30, 100, 34, 4, 2, '#9adcff', rotate=(-6, 30, 102))]
    out += leaf(60, 64, 118, 20, .45) + leaf(40, 110, 96, 84, .45, ('#8fd66e', '#5cb34a'))
    out += [seg(60, 64, 52, 72, 3, STEM), seg(40, 110, 32, 116, 3, STEM)]
    return out


def nest(eggs):
    B, BS, D = '#b07a44', '#8a5a2a', '#7a4a20'
    out = [ellipse(64, 62, 56, 12, '#6a4220')]
    if eggs:
        for x, y, c in ((44, 40, '#8fd0f0'), (84, 40, '#8fd0f0'), (64, 34, '#b8e4f8')):
            out += sp(f'M{x} {y - 22}C{x + 14} {y - 22} {x + 18} {y} {x + 16} {y + 12}C{x + 13} {y + 24} {x - 13} {y + 24} {x - 16} {y + 12}'
                      f'C{x - 18} {y} {x - 14} {y - 22} {x} {y - 22}Z', c, '#5ab0d8')
            out.append(gloss(x - 6, y - 6, 3.5, 7, 15, .6))
    out += sp('M8 64C30 72 98 72 120 64C120 96 96 114 64 114C32 114 8 96 8 64Z', B, BS)
    for y, a in ((76, 3), (88, -3), (100, 2)):
        out.append(rect(16, y, 96, 4, 2, D, rotate=(a, 64, y)))
    for x, y, a in ((20, 66, -30), (100, 70, 30), (40, 102, 20), (86, 102, -20), (8, 62, -10), (116, 62, 15)):
        out.append(rect(x - 12, y, 24, 3.6, 1.8, '#c8925a', rotate=(a, x, y)))
    return out


def mushroom():
    R, RS = '#e8403c', '#bb2a28'
    out = sp('M50 70C48 90 46 108 48 116C54 122 74 122 80 116C82 108 80 90 78 70Z', '#fbf3e4', '#dcc8a8')
    out += sp('M8 72C8 38 34 14 64 14C94 14 120 38 120 72C120 80 112 82 104 80C84 76 44 76 24 80C16 82 8 80 8 72Z', R, RS)
    for x, y, r in ((40, 36, 9), (76, 28, 7), (96, 54, 8), (60, 56, 7), (24, 60, 5)):
        out.append(circle(x, y, r, '#fff8ec'))
    out += [gloss(36, 28, 10, 5, -35, .45)]
    return out


def leafless():
    B, BS = '#8a5a34', '#6a4020'
    branches = [(64, 124, 64, 70, 14), (64, 76, 36, 44, 9), (64, 70, 92, 38, 9), (64, 80, 64, 24, 9), (36, 44, 20, 30, 6),
                (36, 44, 34, 18, 6), (92, 38, 108, 24, 6), (92, 38, 96, 12, 6), (64, 40, 50, 14, 5), (64, 40, 78, 10, 5),
                (64, 104, 40, 122, 8), (64, 104, 90, 122, 8)]
    out = solid(lambda c: [seg(*b[:4], b[4], c) for b in branches], B, BS)
    out += [gloss(60, 90, 2.5, 10, 0, .3)]
    return out


def plants():
    return {
        '1f490': bouquet(), '1f338': cherry_blossom(), '1f4ae': white_flower(), '1fab7': lotus(), '1f3f5': rosette(),
        '1f339': rose(), '1f940': wilted(), '1f33a': hibiscus(), '1f33b': sunflower(), '1f33c': blossom(), '1f337': tulip(),
        '1fabb': hyacinth(), '1f331': seedling(), '1fab4': potted_plant(), '1f332': evergreen(), '1f333': deciduous(),
        '1f334': palm(), '1f335': cactus(), '1f33e': rice(), '1f33f': herb(), '2618': clover(3), '1f340': clover(4),
        '1f341': maple(), '1f342': fallen_leaf(), '1f343': fluttering(), '1fab9': nest(False), '1faba': nest(True),
        '1f344': mushroom(), '1fabe': leafless(),
    }
def rose_bloom(cx, cy, s, R=('#ef3b47', '#b81f2c'), deep='#8f1420'):
    """A rose from the side: a cup of petals around a closed bud, green sepals under it."""
    import re
    def P(d):
        return re.sub(r'(-?\d+(?:\.\d+)?) (-?\d+(?:\.\d+)?)', lambda m: f'{num(cx + float(m.group(1)) * s)} {num(cy + float(m.group(2)) * s)}', d)
    out = []
    for a in (-38, 0, 38):
        tip = polar(cx, cy + 22 * s, 16 * s, 90 + a)
        out.append(path(rounded_polygon([(cx - 5 * s, cy + 20 * s), tip, (cx + 5 * s, cy + 20 * s)], 2 * s), LEAF[1]))
    out += [path(P('M-24 -4C-26 -22 -12 -30 0 -26C12 -30 26 -22 24 -4Z'), deep)]                          # back petals
    out += [path(P('M-12 -12C-12 -24 12 -24 12 -12C8 -6 -8 -6 -12 -12Z'), R[1]),
            path(P('M-4 -20C2 -24 8 -20 6 -14C2 -18 -2 -18 -4 -20Z'), deep)]                               # the bud in the middle
    for m in (1, -1):                                                                                     # side petals
        out += [path(P(f'M{-27 * m} -10C{-32 * m} 8 {-20 * m} 24 {-2 * m} 26C{-12 * m} 14 {-14 * m} 0 {-8 * m} -14C{-16 * m} -18 {-23 * m} -16 {-27 * m} -10Z'), R[1] if m > 0 else R[0])]
    front = P('M-20 0C-14 -6 -6 -4 0 -8C6 -4 14 -6 20 0C21 14 12 26 0 26C-12 26 -21 14 -20 0Z')
    out += [path(front, R[1], transform=f'translate({num(2 * s)} {num(2.5 * s)})'), path(front, R[0]),
            path(P('M-20 0C-14 -6 -6 -4 0 -8C6 -4 14 -6 20 0C14 -2 6 -1 0 -4C-6 -1 -14 -2 -20 0Z'), '#ff7a84'),
            gloss(cx - 9 * s, cy + 6 * s, 5 * s, 2.6 * s, -30, .45)]
    return out


