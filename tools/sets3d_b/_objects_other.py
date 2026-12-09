"""SavEmojis Color 3D (style B) — objects: other (🚬 ⚰️ 🪦 ⚱️ 🧿 🪬 🗿 🪧 🪪)."""

from sets3d_b._objects_k import *  # noqa: F401,F403
from sets3d_b._objects_office import tube_x

STONE = dict(hi='#ffffff', light='#d8dce2', base='#a4abb6', shade='#7a828e', deep='#4e5560', bounce='#8a929e')


def cigarette(art):
    g = []
    # the orange cork filter, the white paper, the glowing tip and a thread of smoke
    g.append(rect(-60, -7, 28, 14, 3, tube_x(art, M('#f0a040'), 7) if False else lg(art, [(0, '#ffd8a0'), (.4, '#f0a040'), (1, '#a86010')], (0, -7), (0, 7))))
    for x, y in ((-54, -2), (-46, 2), (-40, -3), (-50, 4)):
        g.append(circle(x, y, 1, '#a86010', .6))
    g.append(rect(-32, -7, 76, 14, 2, lg(art, [(0, '#ffffff'), (.5, '#f2f4f7'), (1, '#b8c0cc')], (0, -7), (0, 7))))
    g.append(rect(44, -7, 8, 14, 3, lg(art, [(0, '#8a929e'), (1, '#4a525e')], (0, -7), (0, 7))))
    g.append(path(smooth_d([(50, -7), (56, -6), (58, 0), (56, 6), (50, 7)], k=.6), lg(art, [(0, '#ffd23a'), (1, '#ff3a1a')], (50, -7), (58, 7))))
    out = [shadow(art, 64, 104, 50, 4, .2), group(g, 'translate(58 84) rotate(-25)')]
    smoke = [(108, 56), (100, 44), (110, 32), (102, 18), (108, 8)]
    out += pipe(art, smoke, 4, M('#c8d0dc', '#ffffff'), w1=7, hi=.3, lo=.1)
    return out


def coffin(art):
    out = [shadow(art, 64, 122, 40, 4, .28)]
    # the long hexagonal lid seen from above, its raised panel, the brass plate
    c = [(44, 4), (84, 4), (100, 32), (88, 122), (40, 122), (28, 32)]
    out += slab(art, c, (3, 4), DWOOD, face=lg(art, [(0, '#b07040'), (.6, '#8a4e24'), (1, '#5a3014')], (28, 4), (100, 122)), hl=.35, dots=1)
    inner = [(48, 12), (80, 12), (92, 34), (82, 114), (46, 114), (36, 34)]
    out.append(path(poly_d(inner), '#3a1c08', .3))
    out.append(path(poly_d([(x + 1.4, y + 1.4) for x, y in inner][:3] + [(x - 1.4, y - 1.4) for x, y in inner][3:]), lg(art, [(0, '#c8844a'), (1, '#7a4420')], (36, 12), (92, 114))))
    out.append(rect(50, 30, 28, 14, 3, art.ball(GOLD)))
    out.append(rect(55, 35, 18, 1.6, .8, '#9a6a10'))
    out.append(rect(55, 39, 12, 1.6, .8, '#9a6a10'))
    return out


def headstone(art):
    out = [shadow(art, 64, 118, 56, 5, .28)]
    stone = [(22, 116), (22, 44), (30, 22), (48, 10), (80, 10), (98, 22), (106, 44), (106, 116)]
    out += slab(art, stone, (5, 0), STONE, hl=.35, dots=1)
    for y, w in ((44, 44), (58, 52), (72, 36)):
        out.append(rect(64 - w / 2, y, w, 5, 2.5, '#5e6672', .55))
        out.append(rect(64 - w / 2, y + 4, w, 1.4, .7, '#ffffff', .4))
    grass = [(4, 118)]
    for k in range(14):
        x = 4 + k * 9
        grass += [(x + 3, 108 + (k % 3) * 2), (x + 6, 116), (x + 9, 106 + (k % 2) * 3)]
    grass += [(124, 118), (124, 124), (4, 124)]
    out.append(path(poly_d(grass), lg(art, [(0, '#8ad45a'), (1, '#3a8a2a')], (0, 104), (0, 124))))
    return out


def urn(art):
    out = [shadow(art, 64, 120, 34, 4, .28)]
    blue = M('#2f5ad8', '#c0d0ff')
    # the lid and knob, the narrow neck, the rounded body, the foot, with gold bands
    body = [(52, 30), (76, 30), (78, 40), (100, 60), (102, 80), (88, 104), (78, 108), (82, 118), (46, 118), (50, 108), (40, 104), (26, 80), (28, 60), (50, 40)]
    out += solid(art, body, blue, hl=.45, dots=1, lc=(.36, .3), r=.85, k=.5)
    for y, w in ((44, 22), (90, 62)):
        out.append(path(poly_d(strip_pts([(64 - w / 2, y), (64, y + 3), (64 + w / 2, y)], 4)), lg(art, [(0, '#fff2b0'), (.5, '#ffc21e'), (1, '#a86a06')], (64 - w / 2, 0), (64 + w / 2, 0))))
    out.append(path(poly_d(strip_pts([(40, 70), (64, 74), (88, 70)], 3)), '#ffd23a', .8))
    out.append(ellipse(64, 28, 16, 5, art.ball(blue)))
    out.append(circle(64, 20, 6, art.ball(GOLD)))
    return out


def nazar(art):
    out = [shadow(art, 64, 120, 40, 4, .22)]
    cx, cy = 64, 62
    out.append(circle(cx, cy, 54, art.ball(M('#1a4ac8', '#a8c0ff'), .38, .32, .85)))
    out.append(circle(cx, cy, 36, lg(art, [(0, '#ffffff'), (1, '#c8d8f0')], (28, 26), (100, 98))))
    out.append(circle(cx, cy, 24, art.ball(M('#3aa6f0', '#d0ecff'), .4, .35, .8)))
    out.append(circle(cx, cy, 13, '#0a1428'))
    out.append(glass(art, circle_pts(cx, cy, 54), '#a8c0ff', element=lambda f: circle(cx, cy, 54, f), hl=.55, dots=1.2))
    return out


def hamsa(art):
    out = [shadow(art, 64, 120, 38, 4, .25)]
    blue = M('#3a7af0', '#c8dcff')
    # a symmetrical hand: three middle fingers, two outward-curving thumbs, the eye in the palm
    hand = [(28, 112), (18, 92), (14, 62), (20, 56), (28, 62), (32, 76), (34, 40), (34, 22), (42, 18), (48, 24), (50, 44), (52, 16), (58, 8),
            (66, 8), (72, 16), (74, 44), (76, 24), (82, 18), (90, 22), (90, 40), (92, 76), (96, 62), (104, 56), (110, 62), (106, 92), (96, 112)]
    out += solid(art, hand, blue, hl=.45, dots=1, k=.55, lc=(.38, .3), r=.85)
    for a in ((48, 46, 50, 70), (74, 46, 72, 70)):
        out += fold(art, [(a[0], a[1]), (a[2], a[3])], 1.6, '#0e2a8a', .3)
    out.append(path(smooth_d([(38, 86), (64, 70), (90, 86), (64, 102)], k=.7), '#ffffff'))
    out.append(circle(64, 86, 9, art.ball(M('#3aa6f0'))))
    out.append(circle(64, 86, 4.4, '#0a1428'))
    out.append(circle(61.4, 83.4, 2, WHITE, .9))
    for x, y in ((42, 104), (64, 112), (86, 104), (64, 60)):
        out.append(circle(x, y, 2.4, art.ball(GOLD)))
    return out


def moai(art):
    out = [shadow(art, 64, 122, 46, 4, .3)]
    st = M('#8a7a6a', '#d8ccbc')
    # a stone head in profile three quarters: heavy brow, long nose, tight lips, long ears, a chin block
    head = [(30, 122), (26, 70), (26, 24), (36, 8), (72, 4), (94, 12), (100, 40), (102, 84), (98, 122)]
    out += solid(art, head, st, hl=.3, dots=0, k=.4, lc=(.38, .28), r=.85)
    out.append(path(poly_d([(30, 30), (96, 28), (96, 40), (30, 42)]), lg(art, [(0, '#a8988a'), (1, '#4a3e34')], (0, 28), (0, 44))))
    out.append(path(poly_d([(34, 42), (52, 42), (52, 50), (34, 48)]), '#3a2e24', .6))
    out.append(path(poly_d([(72, 42), (92, 42), (92, 48), (72, 50)]), '#3a2e24', .6))
    nose = [(56, 40), (68, 40), (72, 76), (64, 80), (52, 76)]
    out += solid(art, nose, st, hl=.25, dots=0, k=.4, edge=.2)
    out.append(path(poly_d([(52, 76), (72, 76), (64, 82)]), '#3a2e24', .5))
    out.append(rect(46, 90, 34, 5, 2.5, '#3a2e24', .65))
    out.append(path(poly_d([(28, 46), (34, 46), (34, 86), (28, 86)]), '#5a4a3e', .5))
    out.append(path(poly_d([(94, 46), (100, 46), (100, 86), (94, 86)]), '#5a4a3e', .5))
    return out


def placard(art):
    out = [shadow(art, 64, 122, 30, 4, .25)]
    out.append(rect(59, 70, 10, 52, 3, tube_x(art, WOOD, 5)))
    board = rrect_pts(10, 14, 108, 64, 6)
    out += slab(art, board, (2, 4), WHITEP, hl=.35, dots=1)
    out.append(rect(22, 28, 64, 8, 4, '#ee3a3a'))
    for y, w in ((46, 84), (58, 64)):
        out.append(rect(22, y, w, 5, 2.5, '#9aa3b0'))
    return out


def id_card(art):
    out = [shadow(art, 64, 112, 54, 5, .25)]
    card = rrect_pts(8, 26, 112, 80, 9)
    out += slab(art, card, (2, 4), M('#3a86f0', '#c8e0ff'), hl=.4, dots=1)
    out.append(rect(8, 26, 112, 18, 0, '#ffffff', .0))
    out.append(path(poly_d(rrect_pts(14, 38, 100, 62, 5)), '#ffffff', .95))
    out.append(rect(54, 18, 20, 12, 4, lg(art, [(0, '#ffffff'), (1, '#8a96a8')], (0, 18), (0, 30))))
    out.append(rect(58, 22, 12, 4, 2, '#3e4450'))
    out.append(rect(20, 46, 30, 38, 4, lg(art, [(0, '#d8ecff'), (1, '#9ac4f0')], (0, 46), (0, 84))))
    out.append(circle(35, 59, 7, '#3a86f0'))
    out.append(path(smooth_d([(24, 84), (26, 74), (35, 70), (44, 74), (46, 84)], k=.6), '#3a86f0'))
    for y, w in ((50, 52), (62, 40), (74, 46)):
        out.append(rect(58, y, w, 5, 2.5, '#9aa3b0' if y > 50 else '#3a86f0'))
    return out


DRAW = {
    '1f6ac': cigarette, '26b0': coffin, '1faa6': headstone, '26b1': urn, '1f9ff': nazar, '1faac': hamsa,
    '1f5ff': moai, '1faa7': placard, '1faaa': id_card,
}
