"""SavEmojis Color 3D (style B) — fruit. One maker per emoji, each drawn from the real fruit."""

from sets3d._food_k import *  # noqa: F401,F403
from sets3d._food_veg import rot_pts

LEAF_G = ramp('#5cb53a')
WOOD = ramp('#7a4a24')


def _stem_leaf(art, stem_pts, w0, w1, leaf_base, leaf_tip, leaf_w, bend=-.1, cut=True, leaf_m=None, veins=2):
    out = stem_c(art, stem_pts, w0, w1, WOOD)
    if cut:
        x, y = stem_pts[-1]
        out.append(ellipse(x, y, w1 * .5, w1 * .34, '#c8985a', rot=-25))
    if leaf_tip:
        out += leaf_c(art, leaf_base, leaf_tip, leaf_w, leaf_m or LEAF_G, bend=bend, asym=.18, veins=veins)
    return out


# ---------------------------------------------------------------- 🍇 grapes

def grapes(art):
    m = dict(hi='#d6b2e6', light='#a468c2', base='#73358f', shade='#521f6c', deep='#2f0f44', bounce='#62307e')
    pts = [(39, 47), (54, 42), (69, 44), (84, 43), (97, 51),
           (46, 60), (61, 57), (76, 58), (91, 63),
           (53, 74), (68, 71), (83, 76),
           (60, 88), (75, 89),
           (67, 102)]
    r = 11.2
    out = [shadow(art, 66, 120, 26, 3.5, .18)]
    out += stem_c(art, [(70, 36), (68, 26), (66, 17), (63, 10)], 5, 3.6, WOOD)
    out.append(ellipse(63, 10, 1.8, 1.2, '#c8985a', rot=-25))
    bunch = art.rad([(0, '#ffffff', 0), (.55, '#1a0628', 0), (1, '#1a0628', .45)], 52, 46, 70, user=True)
    for x, y in pts:
        out.append(circle(x + 1.4, y + 2.2, r + .6, art.fade('#1e0830', .5)))
        out.append(circle(x, y, r, art.ball(m, .36, .3, .75)))
        out.append(circle(x, y, r, bunch))
        out.append(circle(x - 1.5, y - 2.5, r * .75, art.fade('#c8d0f0', .28)))      # the bloom
        out.append(circle(x - r * .36, y - r * .42, 1.5, WHITE, .75))
    out += leaf_c(art, (72, 30), (114, 18), 22, LEAF_G, bend=-.12, asym=.2, veins=2)
    return out


# ---------------------------------------------------------------- 🍈 melon

def melon(art):
    skin = dict(hi='#dfe6b8', light='#bcc890', base='#9aaa6a', shade='#76864a', deep='#4c5c2a', bounce='#8a9a5c')
    body = ellipse_pts(54, 58, 46, 43, 40)
    out = [shadow(art, 62, 112, 52, 6, .25), path(poly_d(r1(body)), art.ball(skin, .38, .3, .78))]
    # the raised net of a cantaloupe: pale beige lines in irregular cells over the grey-green skin
    nodes = {}
    for i, la in enumerate(range(-78, 79, 13)):
        for j, lo in enumerate(range(-96, 97, 16)):
            h = (i * 37 + j * 61) % 11 - 5
            la2, lo2 = la + h * .9, lo + (8 if i % 2 else 0) + ((i * 13 + j * 29) % 7 - 3) * 1.4
            x = math.cos(math.radians(la2)) * math.sin(math.radians(lo2))
            y = math.sin(math.radians(la2))
            z = math.cos(math.radians(la2)) * math.cos(math.radians(lo2))
            nodes[i, j] = (54 + x * 44, 58 + y * 41, z)
    d = []
    for (i, j), (x0, y0, z0) in nodes.items():
        for nb in ((i, j + 1), (i + 1, j)) + (((i + 1, j + (1 if i % 2 else -1)),) if (i * 5 + j * 3) % 4 == 0 else ()):
            if nb not in nodes:
                continue
            x1, y1, z1 = nodes[nb]
            if z0 < .08 or z1 < .08 or all(math.hypot(x - 84, y - 64) < 36 and y > 64 for x, y in ((x0, y0), (x1, y1))):
                continue
            L = math.hypot(x1 - x0, y1 - y0) or 1
            w0, w1 = .5 + z0 * 1.1, .5 + z1 * 1.1
            nx, ny = -(y1 - y0) / L, (x1 - x0) / L
            d.append('M%s %sL%s %sL%s %sL%s %sZ' % tuple(num(v) for v in (
                x0 + nx * w0, y0 + ny * w0, x1 + nx * w1, y1 + ny * w1, x1 - nx * w1, y1 - ny * w1, x0 - nx * w0, y0 - ny * w0)))
    out.append(f'<path d="{"".join(d)}" fill="#f2ecd2" fill-opacity=".9"/>')
    out.append(coat(art, body, '#e8f0c0', poly=True, hl=.4, edge=.25))
    out.append(ellipse(54, 16, 4, 2.4, '#6e7a2a'))
    # a crescent slice in front: the orange flesh, the pale seed bed, the green rind
    cx, cy = 84, 64
    outer = [polar(cx, cy, 38, a) for a in range(6, 175, 8)]
    inner = [polar(cx, cy - 10, 31, a) for a in range(170, 9, -8)]
    sl = r1(outer + inner)
    out.append(shadow(art, 86, 104, 30, 3.5, .3))
    out.append(path(poly_d(sl), art.rad([(0, '#ffd08a'), (.5, '#ffaa4e'), (.85, '#f4862a'), (1, '#e06e1e')],
                                        cx, cy - 18, 52, user=True)))
    rind_o = [polar(cx, cy, 38.5, a) for a in range(6, 175, 8)]
    rind_i = [polar(cx, cy, 34, a) for a in range(174, 5, -8)]
    out.append(path(poly_d(r1(rind_o + rind_i)), art.lin([(0, '#d8e6a0'), (1, '#8aa646')], 0, 0, 0, 1)))
    seed = [polar(cx, cy - 10, 31, a) for a in range(12, 169, 8)] + [polar(cx, cy - 10, 35, a) for a in range(168, 11, -8)]
    out.append(path(poly_d(r1(seed)), '#ffe2a8', .7))
    out.append(coat(art, sl, '#ffe0b0', poly=True, hl=.35, edge=.3))
    return out


# ---------------------------------------------------------------- 🍉 watermelon

def watermelon(art):
    cx, cy, R = 64, 40, 56
    half = [polar(cx, cy, R, a) for a in range(0, 181, 6)]
    out = [shadow(art, 66, 104, 50, 5, .25)]
    # the thickness of the slice: the outside of the rind, striped
    side = r1([(x + 2.5, y + 6) for x, y in half])
    out.append(path(poly_d(side), art.lin([(0, '#2e7a2e'), (1, '#0e3a12')], 0, 0, 1, 1)))
    for a in range(20, 170, 24):
        p, q = polar(cx + 2.5, cy + 6, R, a - 5), polar(cx + 2.5, cy + 6, R, a + 5)
        out.append(path(poly_d(r1([p, q, (q[0] - 1, q[1] - 6), (p[0] - 1, p[1] - 6)])), '#173f18', .25))
    # the cut face: green rind, white-green pith, red flesh
    out.append(path(poly_d(r1(half)), art.lin([(0, '#3e9a36'), (1, '#1a5a1e')], 0, 0, 0, 1)))
    out.append(path(poly_d(r1([polar(cx, cy, R - 7, a) for a in range(0, 181, 6)])), '#eef8d4'))
    flesh = r1([polar(cx, cy, R - 12, a) for a in range(0, 181, 6)])
    out.append(path(poly_d(flesh), art.rad([(0, '#ff8a94'), (.5, '#f5485a'), (.9, '#de2a44'), (1, '#e64a5a')],
                                           .4, .1, .95)))
    out.append(path(poly_d(r1([(cx - R + 12, cy), (cx + R - 12, cy), (cx + R - 13, cy + 3), (cx - R + 13, cy + 3)])),
                    '#ffb0b8', .6))
    for x, y, a in ((40, 54, 25), (56, 62, 10), (74, 62, -10), (90, 54, -25), (48, 74, 18), (64, 80, 0), (80, 74, -18),
                    (64, 52, 0)):
        d = 'M0-4.6C2.2-2 2.8 1 2 3C1.2 4.6-1.2 4.6-2 3C-2.8 1-2.2-2 0-4.6Z'
        out.append(path(d, art.lin([(0, '#3a2418'), (1, '#0a0503')]), transform=f'translate({x} {y}) rotate({-a}) scale(1.45)'))
        out.append(circle(x - 1, y - 2.4, 1, WHITE, .75))
    out.append(coat(art, flesh, '#ffb0b8', poly=True, hl=.35, edge=.25))
    return out


# ---------------------------------------------------------------- citrus

def tangerine(art):
    m = dict(hi='#ffe0a0', light='#ffb24a', base='#ff8c1a', shade='#e86a0c', deep='#b84806', bounce='#f07a1e')
    body = [(64, 34), (84, 30), (106, 40), (118, 64), (112, 94), (90, 114), (64, 120), (38, 114), (16, 94), (10, 64),
            (22, 40), (44, 30)]
    out = [shadow(art, 64, 120, 46, 5, .28)]
    out += solid(art, body, m, lc=(.38, .32), r=.78, tint='#ffc070', hl=.5, dots=1, edge=.45)
    # a few pores of the peel, the soft dimple round the stem
    for x, y in ((40, 62), (52, 84), (80, 92), (94, 70), (70, 56), (36, 86), (96, 52)):
        out.append(circle(x, y, 1.3, '#d86a0a', .35))
    out.append(ellipse(64, 36, 11, 5, art.fade('#b84806', .45)))
    out.append(ellipse(64, 34, 4.5, 3, '#6a7a2a'))
    out.append(ellipse(64, 33, 2.4, 1.5, '#9aaa4a'))
    out += leaf_c(art, (64, 33), (100, 12), 18, LEAF_G, bend=-.12, asym=.2, veins=2)
    return out


LEMON_PTS = [(-57, 0), (-48, -9), (-30, -31), (0, -39), (30, -31), (48, -9), (57, 0), (48, 9), (30, 31), (0, 39),
             (-30, 31), (-48, 9)]


def _citrus_body(cx, cy, s, rot, sy=1.0):
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return [(cx + x * s * c - y * s * sy * sn, cy + x * s * sn + y * s * sy * c) for x, y in LEMON_PTS]


def lemon(art):
    m = dict(hi='#fffbd0', light='#fff07a', base='#ffd83a', shade='#f0b81e', deep='#c88a0c', bounce='#e8b42a')
    body = _citrus_body(62, 70, 1, -28)
    out = [shadow(art, 62, 118, 44, 5, .25)]
    out += solid(art, body, m, lc=(.4, .3), r=.78, tint='#fff4a0', hl=.5, dots=1, edge=.45, k=.9)
    for x, y in ((44, 76), (58, 92), (80, 74), (70, 58), (52, 60), (88, 56)):
        out.append(circle(x, y, 1.3, '#d8a00e', .35))
    tip = _citrus_body(62, 70, 1, -28)[6]
    out.append(ellipse(tip[0] - 1, tip[1] + 1, 3, 2.2, '#9a8a2a', rot=-28))
    out += leaf_c(art, (tip[0] - 2, tip[1] + 2), (116, 8), 16, LEAF_G, bend=.12, asym=.2, veins=2)
    return out


def lime(art):
    m = dict(hi='#e8f7b0', light='#a8dc5a', base='#6cb52e', shade='#4a9020', deep='#2c6214', bounce='#5aa22a')
    body = _citrus_body(50, 56, .78, -22, .95)
    out = [shadow(art, 66, 118, 52, 5, .25)]
    out += solid(art, body, m, lc=(.4, .3), r=.78, tint='#c8f080', hl=.5, dots=1, edge=.45, k=.9)
    for x, y in ((36, 60), (50, 72), (62, 48), (44, 44)):
        out.append(circle(x, y, 1.2, '#2c6214', .35))
    # a cut half in front: the peel seen edge-on below, the pith ring, the juicy segments
    cx, cy, rx, ry = 84, 86, 30, 25
    out.append(ellipse(cx + 1, cy + 6, rx + .5, ry + .5, art.lin([(0, '#5aa22a'), (1, '#24560e')], 0, 0, 1, 1)))
    out.append(ellipse(cx, cy, rx, ry, '#4a9020'))
    out.append(ellipse(cx, cy, rx - 2.5, ry - 2.2, '#f2f8d8'))
    out.append(ellipse(cx, cy, rx - 5, ry - 4.4, art.rad([(0, '#eefac0'), (.5, '#c8ec6a'), (1, '#9ad040')], .45, .4, .6)))
    for i in range(9):
        a = i * 40 + 10
        p = polar(0, 0, 1, a)
        q = (cx + p[0] * (rx - 6), cy + p[1] * (ry - 5.4))
        out.append(path(poly_d(r1(strip_pts([(cx + p[0] * 3, cy + p[1] * 2.5), q], 1.6, .8))), '#f6fde0', .9))
    out.append(ellipse(cx, cy, 3.5, 2.8, '#f6fde0'))
    for i in range(9):
        a = i * 40 + 30
        p = polar(0, 0, 1, a)
        out.append(ellipse(cx + p[0] * (rx - 13), cy + p[1] * (ry - 11), 4, 2.4, WHITE, .35, a))
    out.append(coat(art, ellipse_pts(cx, cy, rx, ry, 32), '#e8ffb0', poly=True, hl=.4, edge=.2, dots=1))
    return out


# ---------------------------------------------------------------- 🍌 banana

def banana(art):
    m = dict(hi='#fff8c0', light='#ffe86a', base='#ffd23a', shade='#f2b01e', deep='#c8840c', bounce='#e8a82a')
    body = [(93.5, 6), (100.5, 5.5), (101, 14), (103, 24), (108, 40), (110, 58), (105, 79), (91, 98), (70, 110), (46, 115),
            (26, 113), (15, 107), (13, 101), (24, 96), (42, 93), (62, 85), (78, 70), (86, 54), (89, 38), (92, 24), (93, 14)]
    out = [shadow(art, 62, 118, 50, 4.5, .26)]
    out += solid(art, body, m, lc=(.36, .4), r=.8, tint='#fff0a0', hl=.42, dots=0, edge=.45, k=.85)
    # the ridge along the banana: one facet edge lit, the far facet in shade
    ridge = [(98, 28), (100, 50), (95, 74), (80, 92), (58, 103), (34, 107)]
    out += line(art, ridge, 3.4, '#fff8d0', .5)
    out.append(tone(art, body, [(0, '#c8840c', 0), (.55, '#c8840c', 0), (1, '#b07208', .3)], (60, 60), (96, 100), k=.85))
    # green-tinged neck, the brown cut stem and the dark tip
    out.append(rtone(art, body, '#8aa83a', .75, (97, 18), 20, k=.85, mid=.6))
    out.append(rtone(art, body, '#6a5424', .9, (97, 6), 9, k=.85, mid=.6))
    out.append(ellipse(97, 6, 3.4, 1.5, '#3a2a10'))
    out.append(rtone(art, body, '#4a2a10', .9, (14, 104), 7, k=.85))
    return out


# ---------------------------------------------------------------- 🍍 pineapple

def pineapple(art):
    m = dict(hi='#ffe7a0', light='#ffcc4a', base='#f2a62a', shade='#cc7a14', deep='#8e4c0a', bounce='#d8862a')
    cx, cy, rx, ry = 64, 84, 33, 38
    body = ellipse_pts(cx, cy, rx, ry, 40)
    out = [shadow(art, 64, 122, 36, 4, .28)]
    # the crown: stiff spiky leaves fanned out, the middle ones tallest
    leaves = [(-36, 32, 30, '#4e9a34'), (34, 30, 30, '#3e8a2c'), (-24, 14, 34, '#5cae3c'), (24, 12, 34, '#4a9e34'),
              (-10, 4, 40, '#6cbe44'), (10, 2, 42, '#5cae3c'), (0, -2, 46, '#7ac84a')]
    for dx, top, L, c in leaves:
        base = (cx + dx * .25, 52)
        tip = (cx + dx, top)
        mm = ramp(c)
        pts = leaf_pts(base, tip, 11 if abs(dx) < 20 else 10, bend=.06 * (1 if dx >= 0 else -1), asym=.1)
        out.append(path(sd(pts, .8), art.lin([(0, mm['light']), (.6, mm['base']), (1, mm['deep'])], 0, 0, 1, 1)))
        out += line(art, [base, lerp(base, tip, .5), lerp(base, tip, .9)], 1.2, lighter(c, .45), .5)
    out.append(path(poly_d(r1(body)), art.ball(m, .38, .3, .78)))
    # the diamond pattern: two families of grooves, a little eye in every scale
    for fam in (1, -1):
        for k in range(-5, 6):
            p0 = (cx + k * 13 - fam * 60, cy - 60)
            p1 = (cx + k * 13 + fam * 60, cy + 60)
            seg = clip([p0, p1, (p1[0] + 2.2, p1[1]), (p0[0] + 2.2, p0[1])], ellipse_pts(cx, cy, rx - 1.5, ry - 1.5, 32))
            if len(seg) > 2:
                out.append(path(poly_d(r1(seg)), '#7a3e06', .8))
    for j in range(-4, 5):
        for i in range(-3, 4):
            x, y = cx + i * 13 + (j % 2) * 6.5, cy + j * 6.5 * 1.0 * 2 / 2 * 2 - 0
            y = cy + j * 13 / 2 * 1
            x = cx + i * 13 + (6.5 if j % 2 else 0)
            if ((x - cx) / (rx - 6)) ** 2 + ((y - cy) / (ry - 6)) ** 2 < 1:
                out.append(ellipse(x, y + 1, 2.6, 1.7, '#5a2a04', .8))
                out.append(ellipse(x - 1, y - 2.5, 3.5, 2, '#ffe8a0', .35))
    out.append(circle(cx, cy, 1, '#000000', 0))
    out.append(path(poly_d(r1(body)), art.lin([(0, '#ffffff', 0), (.6, '#5a2a04', 0), (1, '#5a2a04', .3)],
                                              cx - rx, cy - ry, cx + rx, cy + ry, user=True)))
    out.append(coat(art, body, '#ffd880', poly=True, hl=.4, edge=.4))
    return out


# ---------------------------------------------------------------- 🥭 mango

def mango(art):
    m = dict(hi='#fff6c0', light='#ffd860', base='#f8b030', shade='#e0861c', deep='#9a4a0a', bounce='#e89a2a')
    C, A = (64, 68), 28
    # a kidney-shaped oval: the back convex, the belly slightly hollow, a small pointed beak at the far end
    loc = [(-54, -4), (-47, -24), (-27, -37), (0, -40), (26, -35), (45, -22), (55, -6), (58, 8), (61, 19), (55, 23),
           (40, 29), (20, 31), (0, 29), (-20, 29), (-38, 25), (-50, 14)]
    body = rot_pts([(C[0] + x, C[1] + y) for x, y in loc], A, C)
    stem_end = rot_pts([(C[0] - 52, C[1] - 10)], A, C)[0]
    far = rot_pts([(C[0] + 54, C[1] + 16)], A, C)[0]
    out = [shadow(art, 66, 120, 46, 5, .26)]
    # the skin: green at the stem end, through yellow-orange, to a red blush on the far cheek
    out.append(path(sd(body), art.lin([(0, '#6aa82a'), (.28, '#c8c43a'), (.5, '#ffb830'), (.78, '#f47a28'), (1, '#e0402e')],
                                      stem_end[0], stem_end[1], far[0], far[1], user=True)))
    out.append(rtone(art, body, '#d8283a', .7, rot_pts([(C[0] + 26, C[1] - 6)], A, C)[0], 40, mid=.45))
    out.append(rtone(art, body, '#fff0a0', .45, rot_pts([(C[0] - 8, C[1] - 18)], A, C)[0], 26))
    out.append(tone(art, body, [(0, '#000000', 0), (.62, '#5a1a04', 0), (1, '#5a1a04', .32)], (30, 30), (106, 116)))
    for x, y in ((-30, -14), (-10, -22), (12, -16), (30, -4), (-18, 4), (4, 6), (24, 14), (40, 6), (-36, 6), (18, -28),
                 (-2, -6), (44, -8)):
        p = rot_pts([(C[0] + x, C[1] + y)], A, C)[0]
        out.append(circle(p[0], p[1], 1, '#fff6d0', .75))
    out.append(coat(art, body, '#ffd8a0', hl=.42, dots=1, edge=.35))
    # the short woody stem in a small dimple, a slim leaf
    out.append(ellipse(stem_end[0] + 2, stem_end[1] + 1, 5, 3, art.fade('#3a5a10', .5), rot=A))
    tip = (stem_end[0] - 6, stem_end[1] - 9)
    out += stem_c(art, [stem_end, tip], 4.4, 3.4, WOOD)
    out.append(ellipse(tip[0], tip[1], 1.8, 1.2, '#c8985a'))
    out += leaf_c(art, (tip[0] + 1, tip[1] + 2), (tip[0] + 50, tip[1] - 10), 15, ramp('#3e9a34'), bend=-.12, asym=.2, veins=2)
    return out


# ---------------------------------------------------------------- 🍏 green apple

def green_apple(art):
    skin = art.rad([(0, '#f2fbb8'), (.2, '#c8e86a'), (.48, '#94cc3c'), (.76, '#62a226'), (.93, '#3e7616'), (1, '#4e8a22')],
                   .38, .36, .72)
    body = smooth_pts([(64, 38), (79, 28), (99, 31), (113, 50), (114, 78), (103, 103), (87, 118), (74, 118), (64, 114),
                       (54, 118), (41, 118), (25, 103), (14, 78), (15, 50), (29, 31), (49, 28)], 8)
    out = [shadow(art, 64, 121, 40, 5, .3), path(poly_d(r1(body)), skin)]
    out.append(ellipse(86, 42, 22, 12, art.fade('#f0f080', .45), rot=15))
    out.append(ellipse(64, 38, 12, 6, art.fade('#2e5a0e', .55)))
    out.append(ellipse(64, 40, 7, 3, art.fade('#c8c050', .5)))
    out.append(coat(art, body, '#d8f090', poly=True, hl=.6, dots=1, hl_shift=(0, 4)))
    out.append(spec(art, 98, 56, 4, 9, -20, .35))
    out += stem_c(art, [(63.5, 42), (62, 32), (63.5, 23), (67.5, 14)], 6.5, 4.4, WOOD)
    out.append(ellipse(67.6, 14.2, 2.3, 1.5, '#c8985a', rot=-25))
    out += leaf_c(art, (66, 25), (106, 12), 18, ramp('#3e9e2e'), bend=-.1, asym=.18)
    return out


# ---------------------------------------------------------------- 🍐 pear

def pear(art):
    m = dict(hi='#fbfcc8', light='#e6ec7a', base='#c8d448', shade='#a2b02c', deep='#6a7a14', bounce='#b0bc3a')
    body = [(60, 28), (70, 27), (77, 36), (80, 50), (92, 64), (104, 84), (101, 106), (84, 120), (58, 121), (36, 113),
            (26, 94), (34, 70), (46, 54), (52, 38)]
    out = [shadow(art, 64, 121, 38, 5, .28)]
    out.append(path(sd(body), art.ball(m, .38, .5, .8)))
    out.append(rtone(art, body, '#f2803a', .5, (92, 96), 26, mid=.4))
    out.append(rtone(art, body, '#8a6a20', .25, (64, 30), 14))
    out.append(coat(art, body, '#f0f4a0', hl=.42, dots=0, edge=.4, hl_shift=(0, 8)))
    out.append(circle(48, 82, 1.6, WHITE, .8))
    out += _stem_leaf(art, [(65, 31), (64, 22), (67, 13), (72, 7)], 5, 3.6, (67, 18), (104, 10), 16, bend=-.12)
    return out


# ---------------------------------------------------------------- 🍑 peach

def peach(art):
    m = dict(hi='#ffe4c0', light='#ffc08a', base='#ffa060', shade='#f07444', deep='#c84a2a', bounce='#f08050')
    body = [(64, 34), (82, 26), (104, 34), (117, 58), (112, 90), (90, 112), (64, 119), (38, 112), (17, 90), (12, 58),
            (24, 34), (46, 26)]
    out = [shadow(art, 64, 120, 44, 5, .26)]
    out.append(path(sd(body), art.ball(m, .36, .34, .8)))
    out.append(rtone(art, body, '#e8384a', .7, (88, 54), 40, mid=.45))
    out.append(rtone(art, body, '#ffe08a', .55, (34, 92), 24))
    # the cleft: a soft groove from the stem down the front, its lit lip on the left
    cleft = [(64, 36), (70, 52), (73, 74), (70, 96)]
    out += crease(art, cleft, 3.2, '#a82a2a', .55)
    out += line(art, [(p[0] - 4, p[1]) for p in cleft[:-1]], 2.6, '#ffd8c0', .45)
    out.append(coat(art, body, '#ffc8a0', hl=.32, dots=0, edge=.45))
    out += stem_c(art, [(64, 36), (64, 28)], 4, 3.4, WOOD)
    out += leaf_c(art, (64, 30), (100, 12), 18, LEAF_G, bend=-.12, asym=.2, veins=2)
    out += leaf_c(art, (62, 31), (30, 14), 15, ramp('#4ea534'), bend=.12, asym=.2, veins=2)
    return out


# ---------------------------------------------------------------- 🍒 cherries

def cherries(art):
    m = dict(hi='#ff9aa0', light='#f04a5a', base='#c8142e', shade='#9a0a22', deep='#600414', bounce='#a8182c')
    stem_m = ramp('#6a9a2a')
    out = [shadow(art, 62, 120, 50, 4.5, .26)]
    out += stem_c(art, [(42, 78), (52, 50), (66, 28), (78, 16)], 3.4, 2.8, stem_m)
    out += stem_c(art, [(88, 82), (88, 54), (84, 32), (78, 16)], 3.4, 2.8, stem_m)
    out += leaf_c(art, (78, 16), (116, 20), 17, LEAF_G, bend=.14, asym=.2, veins=2)
    for cx, cy, r in ((40, 92, 23), (88, 97, 22)):
        body = [(cx, cy - r * .78), (cx + r * .55, cy - r * .98), (cx + r * .98, cy - r * .45), (cx + r, cy + r * .2),
                (cx + r * .7, cy + r * .78), (cx, cy + r), (cx - r * .7, cy + r * .78), (cx - r, cy + r * .2),
                (cx - r * .98, cy - r * .45), (cx - r * .55, cy - r * .98)]
        out.append(path(sd(body), art.ball(m, .38, .34, .75)))
        out.append(ellipse(cx + 2, cy - r * .74, r * .3, r * .14, art.fade('#3a0008', .55)))
        out.append(coat(art, body, '#ff8a90', hl=.6, dots=1, edge=.4))
    return out


# ---------------------------------------------------------------- 🍓 strawberry

def strawberry(art):
    m = dict(hi='#ffa0a0', light='#ff5a5e', base='#e8203a', shade='#bc1028', deep='#7e0618', bounce='#c8202e')
    body = [(64, 36), (88, 30), (110, 40), (116, 60), (106, 86), (86, 108), (66, 121), (46, 108), (24, 86), (12, 60),
            (18, 40), (40, 30)]
    out = [shadow(art, 64, 122, 30, 4, .26)]
    out.append(path(sd(body), art.ball(m, .38, .32, .8)))
    # the seeds: small pale achenes, each in its own little pit
    seeds = [(36, 52), (54, 50), (74, 50), (92, 52), (28, 70), (46, 68), (64, 68), (82, 68), (100, 70), (40, 86), (58, 86),
             (76, 86), (92, 86), (52, 102), (70, 102)]
    for x, y in seeds:
        out.append(ellipse(x + .5, y + .8, 3.6, 4.6, '#6a0412', .5))
        out.append(ellipse(x, y, 2.4, 3.4, art.lin([(0, '#fffad0'), (1, '#f0c840')])))
    out.append(coat(art, body, '#ff8a8a', hl=.55, dots=1, edge=.4))
    # the calyx: green sepals spread over the shoulders, the short stem
    sep = []
    for i, a in enumerate((-178, -142, -108, -72, -38, -4, 34, 146)):
        L = 25 if i % 2 else 30

        def E(r, b):
            x, y = polar(0, 0, r, b)
            return 64 + x * 1.15, 35 + y * .5 + r * .16
        sep += [E(5, a - 22), E(L * .55, a - 17), E(L, a), E(L * .55, a + 17)]
    out.append(path(sd(sep, .45), art.lin([(0, '#8ad44a'), (.6, '#4ea534'), (1, '#2a7020')], 0, 0, 1, 1)))
    out.append(ellipse(66, 36, 18, 4, art.fade('#1e5014', .35)))
    out += stem_c(art, [(64, 34), (63, 24), (66, 14)], 5, 3.6, ramp('#5aa234'))
    return out


# ---------------------------------------------------------------- 🫐 blueberries

def blueberries(art):
    m = dict(hi='#b8c8f0', light='#6a82cc', base='#3a4f9e', shade='#28387a', deep='#141e4a', bounce='#34478a')
    out = [shadow(art, 64, 118, 52, 5, .26)]
    for cx, cy, r, crown in ((66, 54, 24, (70, 44)), (38, 84, 26, (44, 74)), (90, 88, 25, (94, 78))):
        out.append(circle(cx + 2, cy + 3, r, art.fade('#0a0e28', .4)))
        out.append(circle(cx, cy, r, art.ball(m, .36, .32, .75)))
        out.append(circle(cx - 3, cy - 4, r * .82, art.fade('#c8d4f4', .35)))       # the dusty bloom
        x, y = crown
        star = star_pts(x, y, 10, 4.4, 5, -80)
        out.append(path(poly_d(r1([(px, y + (py - y) * .6 + .8) for px, py in star])), '#9aaae0', .7))
        out.append(path(poly_d(r1([(px, y + (py - y) * .6) for px, py in star])), '#0e1230'))
        out.append(ellipse(x, y + .3, 3.6, 2.2, '#5a4a6a'))
        out.append(_glass_ball(art, cx, cy, r))
    out += leaf_c(art, (66, 32), (104, 12), 15, LEAF_G, bend=-.12, asym=.2, veins=2)
    return out


def _glass_ball(art, cx, cy, r, tint='#c8d8ff', hl=.4, dots=0):
    from kit3d import glass as g
    return g(art, circle_pts(cx, cy, r, 32), tint, hl=hl, rim=.2, edge=.4, dots=dots,
             element=lambda f: circle(cx, cy, r, f))


# ---------------------------------------------------------------- 🥝 kiwi

def kiwi(art):
    fuzz = dict(hi='#d8b88a', light='#b88a5a', base='#94683a', shade='#74502a', deep='#4a3018', bounce='#7e5a32')
    out = [shadow(art, 66, 118, 52, 5, .26)]
    whole = [(polar(48, 56, 1, a)[0] - 48) * 40 + 48 for a in range(0, 360, 30)]
    body = ellipse_pts(50, 56, 40, 32, 36, rot=-20)
    out.append(path(poly_d(r1(body)), art.ball(fuzz, .38, .32, .78)))
    for i in range(14):
        a = i * 26
        x, y = polar(50, 56, 22 + (i % 3) * 5, a)
        out.append(ellipse(x, y, 2.4, 1, '#6a4422', .3, a + 90))
    out.append(coat(art, body, '#d8b88a', poly=True, hl=.25, edge=.3))
    # a cut half in front: the thin brown skin, the green flesh with its ring of black seeds and the pale core
    cx, cy, rx, ry = 80, 82, 40, 36
    out.append(ellipse(cx + 1.5, cy + 5, rx, ry, art.lin([(0, '#94683a'), (1, '#4a3018')], 0, 0, 1, 1)))
    out.append(ellipse(cx, cy, rx, ry, '#8a6a34'))
    out.append(ellipse(cx, cy, rx - 2, ry - 1.8, art.rad([(0, '#e6f6a0'), (.3, '#b2dc4e'), (.75, '#7cbc2c'), (1, '#5a9a1e')],
                                                         .5, .5, .5)))
    for i in range(16):
        a = i * 22.5
        p = polar(0, 0, 1, a)
        out.append(path(poly_d(r1(strip_pts([(cx + p[0] * 9, cy + p[1] * 8), (cx + p[0] * (rx - 6), cy + p[1] * (ry - 6))],
                                            1.6, .6))), '#e8f8b0', .45))
    for i in range(14):
        a = i * 25.7 + 8
        p = polar(0, 0, 1, a)
        for kk in (15.5, 20):
            x, y = cx + p[0] * kk, cy + p[1] * kk * .9
            out.append(ellipse(x, y, 1.5, 2.8, '#0e0a04', rot=a + 90 + (kk - 15) * 3))
    out.append(ellipse(cx, cy, 10, 8.6, art.rad([(0, '#fffbe0'), (1, '#e6eeb0')])))
    out.append(coat(art, ellipse_pts(cx, cy, rx, ry, 32), '#e8ffb0', poly=True, hl=.4, edge=.2, dots=1))
    return out


# ---------------------------------------------------------------- 🍅 tomato

def tomato(art):
    m = dict(hi='#ffb0a0', light='#ff6a54', base='#ec3a2c', shade='#c4221c', deep='#86100e', bounce='#d02a22')
    body = [(64, 38), (86, 33), (108, 44), (118, 68), (111, 96), (89, 114), (64, 118), (39, 114), (17, 96), (10, 68),
            (20, 44), (42, 33)]
    out = [shadow(art, 64, 120, 46, 5, .28)]
    out.append(path(sd(body), art.ball(m, .38, .34, .78)))
    out.append(rtone(art, body, '#ff9a3a', .35, (64, 42), 22))
    out += crease(art, [(44, 40), (36, 60), (34, 84)], 3, '#a81812', .25)
    out += crease(art, [(84, 40), (94, 60), (96, 84)], 3, '#a81812', .25)
    out.append(coat(art, body, '#ff9a8a', hl=.58, dots=1, edge=.4, hl_shift=(0, 4)))
    # the calyx: five slender curling sepals and a short stem
    sep = []
    for a in (-160, -95, -30, 30, 150):
        tip = (64 + 26 * math.cos(math.radians(a)), 40 + 12 * math.sin(math.radians(a)) + 5)
        sep += [polar(64, 39, 4.5, a - 30), tip]
    out.append(path(sd(sep, .55), art.lin([(0, '#8ad44a'), (.6, '#4ea534'), (1, '#2a7020')], 0, 0, 1, 1)))
    out.append(ellipse(65, 42, 18, 4, art.fade('#5a0a04', .3)))
    out += stem_c(art, [(64, 40), (63, 32), (66, 25)], 5, 4, ramp('#5aa234'))
    out.append(ellipse(66, 25, 2, 1.3, '#b8d880'))
    return out


# ---------------------------------------------------------------- 🫒 olive

def olive(art):
    m = dict(hi='#e8eca0', light='#b8c45a', base='#8a9a2e', shade='#66761e', deep='#3c4a0e', bounce='#7a8a28')
    twig = ramp('#8a7a5a')
    leaf_m = dict(hi='#d8e8c8', light='#9ab88a', base='#6a8e5a', shade='#4e6e42', deep='#2e4a26', bounce='#5a7a4a')
    out = [shadow(art, 66, 118, 46, 5, .26)]
    out += stem_c(art, [(116, 12), (94, 22), (72, 34), (52, 42)], 4.2, 3, twig)
    out += leaf_c(art, (100, 19), (114, 48), 9, leaf_m, bend=.1, asym=.1, veins=0)
    out += leaf_c(art, (82, 28), (60, 6), 9, leaf_m, bend=-.1, asym=.1, veins=0)
    out += leaf_c(art, (60, 39), (24, 30), 9, leaf_m, bend=.1, asym=.1, veins=0)
    out += stem_c(art, [(66, 36), (60, 48), (54, 58)], 2.6, 2.2, twig)
    out += stem_c(art, [(86, 25), (90, 40), (90, 56)], 2.6, 2.2, twig)
    for cx, cy, rx, ry, rot in ((48, 84, 21, 28, -22), (90, 86, 20, 27, 14)):
        body = ellipse_pts(cx, cy, rx, ry, 32, rot=rot)
        out.append(path(poly_d(r1(body)), art.ball(m, .38, .3, .76)))
        top = polar(cx, cy, ry - 2, -90 + rot)
        out.append(ellipse(top[0], top[1], 4, 2.4, art.fade('#3c4a0e', .5), rot=rot))
        out.append(coat(art, body, '#e0e890', poly=True, hl=.5, dots=1, edge=.4))
    return out


# ---------------------------------------------------------------- 🥥 coconut

def coconut(art):
    shell = dict(hi='#c89a6a', light='#a06a3a', base='#7a4a22', shade='#5a3416', deep='#36200c', bounce='#6a4020')
    out = [shadow(art, 66, 118, 52, 5, .28)]
    body = ellipse_pts(46, 54, 38, 37, 36)
    out.append(path(poly_d(r1(body)), art.ball(shell, .38, .3, .78)))
    for i in range(16):
        a = i * 22 + 5
        p0 = polar(46, 54, 12 + (i % 4) * 5, a)
        p1 = polar(46, 54, 24 + (i % 4) * 5, a + 18)
        out.append(path(poly_d(strip([p0, p1], 1.6, .4)), '#d0a070' if i % 2 else '#3a220e', .45))
    for x, y in ((36, 40), (48, 38), (42, 50)):
        out.append(ellipse(x, y, 3.6, 3, art.lin([(0, '#1e1006'), (1, '#4a2e14')])))
    out.append(coat(art, body, '#c89a6a', poly=True, hl=.25, edge=.3))
    # a half in front: the brown shell cup, the thick white flesh, the hollow inside
    cx, cy, rx, ry = 84, 84, 36, 16
    cup = ellipse_pts(cx, cy, rx, ry, 24, a0=180, a1=360)[::-1] + ellipse_pts(cx, cy + 6, rx, rx * .92, 24, a0=0, a1=180)
    cup = [(x, min(y, cy + 30)) for x, y in ellipse_pts(cx, cy, rx, ry, 24, a0=180, a1=360)]
    lower = [(cx + rx * math.cos(math.radians(a)), cy + 30 * math.sin(math.radians(a))) for a in range(0, 181, 10)]
    shell_pts = r1(lower + [(cx - rx, cy)] + cup[1:])
    out.append(path(poly_d(r1(lower)), art.ball(shell, .35, .1, .9)))
    for i in range(7):
        a = 20 + i * 22
        p0 = (cx + rx * .8 * math.cos(math.radians(a)), cy + 6 + 20 * math.sin(math.radians(a)))
        p1 = (cx + rx * .95 * math.cos(math.radians(a + 6)), cy + 2 + 27 * math.sin(math.radians(a + 6)))
        out.append(path(poly_d(strip([p0, p1], 1.6, .4)), '#3a220e', .4))
    out.append(ellipse(cx, cy, rx, ry, '#5a3416'))
    out.append(ellipse(cx, cy, rx - 2.5, ry - 1.6, art.lin([(0, '#ffffff'), (1, '#efe8dc')])))
    out.append(ellipse(cx + 1, cy + 2, rx - 10, ry - 6, art.lin([(0, '#cfc6b8'), (.6, '#f4efe6'), (1, '#ffffff')])))
    out.append(ellipse(cx - 8, cy - 4, 10, 2.4, WHITE, .6))
    return out


DRAW = {
    '1f347': grapes,
    '1f348': melon,
    '1f349': watermelon,
    '1f34a': tangerine,
    '1f34b': lemon,
    '1f34b-200d-1f7e9': lime,
    '1f34c': banana,
    '1f34d': pineapple,
    '1f96d': mango,
    '1f34f': green_apple,
    '1f350': pear,
    '1f351': peach,
    '1f352': cherries,
    '1f353': strawberry,
    '1fad0': blueberries,
    '1f95d': kiwi,
    '1f345': tomato,
    '1fad2': olive,
    '1f965': coconut,
}
