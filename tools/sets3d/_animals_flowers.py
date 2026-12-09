"""SavEmojis Color 3D (style B) — flowers. Real petal counts and shapes, a gradient on every petal (one gradient shared
by the petals of a ring: each petal is drawn in its own rotated frame, so the objectBoundingBox gradient follows it),
matte materials (no specular dots), soft shadows where petals overlap."""

from sets3d._animals_k import *  # noqa: F401,F403

LEAF_M = mat('#4caf3a', hi='#c8f0a0', deep='#1e6a1a')
STEM_M = mat('#4f9a32', hi='#b8e08a', deep='#24561a')


def n1(v, dec=1):
    s = f'{v:.{dec}f}'
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s


def cd(pts, k=1.0, dec=1):
    """A compact smooth closed path (Catmull-Rom, one decimal, no spaces before minus signs)."""
    n = len(pts)
    d = f'M{n1(pts[0][0], dec)} {n1(pts[0][1], dec)}'
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6 * k, p1[1] + (p2[1] - p0[1]) / 6 * k)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6 * k, p2[1] - (p3[1] - p1[1]) / 6 * k)
        d += 'C' + ' '.join(n1(v, dec) for v in (c1[0], c1[1], c2[0], c2[1], p2[0], p2[1]))
    return (d + 'Z').replace(' -', '-')


@marked('petals', at=lambda art, cx, cy, *r, **k: dict(x=cx, y=cy))
def ring(art, cx, cy, petal, fill, n, a0=0, scale=1.0, shadow_op=.16, angles=None, sx=None):
    """n petals (anchors in a frame where the petal points up from the centre) around (cx, cy), one shared fill;
    each petal casts a soft shadow on what is under it."""
    d = cd([(x * 2, y * 2) for x, y in petal], dec=0)         # integers in a frame at twice the size: compact
    scale = scale / 2
    angs = angles or [a0 + i * 360 / n for i in range(n)]
    sc_ = num(scale)
    pt = '' if sx is None else f' scale({num(sx)} 1)'
    out = []
    if shadow_op:
        out.append(group([path(d, '#5a1a2a', shadow_op, transform=f'rotate({n1(a)}){pt}') for a in angs],
                         f'translate({num(cx + 1.2)} {num(cy + 2.2)}) scale({sc_})'))
    out.append(group([path(d, fill, transform=f'rotate({n1(a)}){pt}') for a in angs],
                     f'translate({num(cx)} {num(cy)}) scale({sc_})'))
    return out


@marked('leaf', at=lambda art, base, *r, **k: dict(x=base[0], y=base[1]))
def leaf2(art, base, tip, width, m=None, bend=.12, asym=.15, rib=True):
    """A matte leaf, compact: the organic outline with a gradient across it and a soft pale midrib."""
    m = m or LEAF_M
    pts = leaf_pts(base, tip, width, bend, asym)
    (bx, by), (tx, ty) = base, tip
    L = math.hypot(tx - bx, ty - by)
    ux, uy = (tx - bx) / L, (ty - by) / L
    nx, ny = -uy, ux
    out = [path(cd(pts), art.lin([(0, m['light']), (.5, m['base']), (1, m['shade'])], 0, 0, .8, 1))]
    if rib:
        mid = [(bx + ux * t * L + nx * bend * L * 4 * t * (1 - t), by + uy * t * L + ny * bend * L * 4 * t * (1 - t))
               for t in (.04, .35, .65, .92)]
        out.append(strip(art, mid, 1.8, .5, lighter(m['light'], .45), .7))
    return out


def stem2(art, pts, w0, w1, m=None):
    """A tapered, gently curving stem: one compact outline with a cylinder gradient across it (matte)."""
    m = m or STEM_M
    curve = smooth_pts(pts, 2, closed=False)
    outline = strip_pts(curve, w0, w1)
    return [path(cd(outline, k=.6), side_gradient(art, m, pts[0], pts[-1], max(w0, w1) / 2))]


def grow(pts, c, k):
    return [(c[0] + (x - c[0]) * k, c[1] + (y - c[1]) * k) for x, y in pts]


def petal_fill(art, tip, mid, base, mid_at=.55):
    """A petal gradient from the tip (top of its frame) to the base."""
    return art.lin([(0, tip), (mid_at, mid), (1, base)], 0, 0, 0, 1)


def stamens(art, cx, cy, n, r0, r1, a0=0, fil='#f8e8ee', anther='#e8b830', w=1.2, dot=1.8):
    out = []
    for i in range(n):
        a = a0 + i * 360 / n
        r = r1 * (.85 + .15 * ((i * 7) % 3) / 2)
        p0, p1 = polar(cx, cy, r0, a), polar(cx, cy, r, a)
        out.append(path(poly_d(r1_(strip_pts([p0, p1], w, w * .6))), fil))
        out.append(circle(p1[0], p1[1], dot, art.rad([(0, lighter(anther, .5)), (1, deeper(anther, .25))], .4, .35, .7)))
    return out


def r1_(pts):
    return [(round(x, 1), round(y, 1)) for x, y in pts]


# ---------------------------------------------------------------- 🌸 cherry blossom

def cherry_blossom(art):
    petal = [(0, -4), (-10, -12), (-19, -26), (-19, -38), (-12, -46), (-4, -46), (0, -40), (4, -46), (12, -46), (19, -38),
             (19, -26), (10, -12)]
    petal[6] = (0, -36)                                           # the notch at the tip, deeper
    fill = petal_fill(art, '#ffd2e2', '#ff98b8', '#e4447e', .5)
    out = [shadow(art, 64, 122, 36, 4, .15)]
    out += ring(art, 64, 64, petal, fill, 5, 0, 1.26)
    # a soft vein down each petal and the deeper pink eye
    for i in range(5):
        a = i * 72 - 90
        p0, p1 = polar(64, 64, 10, a), polar(64, 64, 38, a)
        out.append(path(poly_d(r1(strip_pts([p0, p1], 2.2, .6))), '#ffffff', .35))
    out.append(circle(64, 64, 16, art.fade('#c8285a', .65, .5)))
    out += stamens(art, 64, 64, 11, 4, 18, 8, '#fff0f4', '#e09a20', 1.3, 2.5)
    out.append(circle(64, 64, 4, art.rad([(0, '#f8d070'), (1, '#c87a2a')], .4, .35, .7)))
    return out


# ---------------------------------------------------------------- 💮 white flower

def white_flower(art):
    petal = [(0, -6), (-9, -14), (-15, -29), (-14, -41), (-7, -48), (0, -49), (7, -48), (14, -41), (15, -29), (9, -14)]
    rim = [(x * 1.1, y * 1.08 - .5) for x, y in petal]
    out = [shadow(art, 64, 122, 36, 4, .15)]
    out += ring(art, 64, 64, rim, '#ec7aa0', 8, 0, 1.14, shadow_op=.14, sx=.96)
    out += ring(art, 64, 64, petal, petal_fill(art, '#ffe8ef', '#ffffff', '#e8dce0', .3), 8, 0, 1.14, shadow_op=0, sx=.96)
    for i in range(8):
        a = i * 45 - 90
        out.append(path(poly_d(r1(strip_pts([polar(64, 64, 14, a), polar(64, 64, 40, a)], 1.8, .5))), '#e8c8d2', .45))
    out.append(circle(64, 64, 15, art.fade('#c8a0b0', .3, .5)))
    out.append(circle(64, 64, 10, art.ball(mat('#f4d266', hi='#fff6c8'), .4, .35, .8)))
    out.append(circle(64, 64, 10, art.rad([(0, '#ffffff', 0), (.7, '#ffffff', 0), (1, '#c89a30', .5)])))
    return out


# ---------------------------------------------------------------- 🌼 blossom (a yellow daisy-like flower)

def blossom(art):
    petal = [(0, -10), (-6, -18), (-7, -36), (-4, -48), (0, -50), (4, -48), (7, -36), (6, -18)]
    out = [shadow(art, 64, 122, 34, 4, .15)]
    out += ring(art, 64, 64, petal, petal_fill(art, '#ffc22a', '#f29e08', '#d07004'), 14, 360 / 28, 1.16, 0)
    out += ring(art, 64, 64, petal, petal_fill(art, '#fff07a', '#ffd21a', '#f09a08', .6), 14, 0, 1.08, .16)
    out.append(circle(65, 66, 18, art.fade('#7a3a04', .4, .6)))
    disc = circle_pts(64, 64, 15)
    out.append(circle(64, 64, 15, art.ball(mat('#f08a14', hi='#ffd060', deep='#a04a04'), .4, .32, .8)))
    out.append(circle(64, 64, 9, art.fade('#ffe070', .35)))
    out.append(glass(art, disc, '#ffc060', element=lambda f: circle(64, 64, 15, f), hl=.35, rim=.2, edge=.3, dots=0))
    return out


# ---------------------------------------------------------------- 🌷 tulip

def tulip(art):
    red = mat('#ec1e34', hi='#ff8a80', deep='#8a0618')
    out = [shadow(art, 64, 124, 26, 3.5, .18)]
    out += stem2(art, [(64, 72), (63, 94), (65, 112), (64, 126)], 5.5, 7, STEM_M)
    out += leaf2(art, (60, 124), (32, 70), 18, LEAF_M, bend=-.1, asym=.1)
    out += leaf2(art, (68, 124), (98, 82), 16, LEAF_M, bend=.12, asym=-.1)
    cup = []
    cup.append(path(cd([(64, 14), (73, 19), (78, 34), (64, 44), (50, 34), (55, 19)]), art.ball(red, .5, .6, .7)))
    for s in (-1, 1):
        side = X([(47, 17), (41, 29), (39, 46), (44, 60), (56, 68), (62, 60), (60, 40), (54, 26)], s)
        cup.append(path(cd(side), art.ball(red, .35 if s > 0 else .6, .35, .85)))
    front = [(64, 22), (72, 30), (77, 46), (73, 62), (64, 69), (55, 62), (51, 46), (56, 30)]
    cup.append(path(cd(front), art.ball(red, .42, .3, .85)))
    cup.append(path(cd([(64, 24), (68, 34), (66, 54), (64, 60), (62, 54), (60, 34)]), '#ffffff', .2))
    cup.append(coat(art, [(46, 16), (64, 14), (82, 16), (89, 46), (74, 68), (54, 68), (39, 46)], '#ffb0a0', hl=.3, edge=.2))
    out.append(group(cup, 'translate(64 66) scale(1.22) translate(-64 -64)'))
    return out


# ---------------------------------------------------------------- 🌹 rose and 🥀 wilted flower

ROSE = dict(base='#d40c22', hi='#ff5a5e', deep='#7a0614', inside='#4a0210')
DULL = dict(base='#82142a', hi='#a05448', deep='#3e0c14', inside='#2e060c')      # wine red, browning rims


def rose_bloom(art, pal, sepals=True, spread=1.0):
    """A rose bloom around (0, 0), seen from above and in front: three rings of cupped petals, each petal light on its
    curled rim and deep towards the heart, a tight spiral of petals in the centre; the sepals under it."""
    out = []
    for a in ((150, 210, 270) if sepals else ()):
        b = polar(0, 0, 36, a + 180)
        out.append(path(cd([polar(0, 0, 14, a + 165), polar(0, 0, 26, a + 175), b, polar(0, 0, 26, a + 185),
                            polar(0, 0, 14, a + 195)]), art.lin([(0, '#6ac040'), (1, '#2e7a1e')])))
    petal = [(0, -2), (-14, -10), (-22, -22), (-20, -32), (-10, -38), (0, -37), (10, -38), (20, -32), (22, -22), (14, -10)]
    rim, mid, heart = pal['hi'], pal['base'], pal['inside']
    g = []
    g += ring(art, 0, 0, petal, petal_fill(art, rim, mid, heart, .4), 5, 0, .9 * spread, .25)
    g += ring(art, 0, 0, petal, petal_fill(art, rim, mid, heart, .45), 5, 36, .64 * spread, .25)
    g += ring(art, 0, 0, petal, petal_fill(art, rim, mid, heart, .5), 4, 10, .42, .25)
    # the heart: small petals still curled round the bud, each one cupped (lit rim, deep base), and the bud itself
    g.append(circle(.8, 1.2, 10, art.fade(heart, .55, .5)))
    g += ring(art, 0, 0, petal, petal_fill(art, rim, mid, heart, .55), 3, 70, .27, .3)
    bud = [(-6, 1), (-5, -5), (0, -7.5), (5, -5), (6.5, 1), (2, 5), (-3, 5)]
    g.append(path(cd(bud), art.lin([(0, rim), (.45, mid), (1, heart)], .2, 0, .7, 1)))
    g.append(path(cd([(-6, 1), (-3, -2.4), (2, -2.6), (6.5, 1), (2, 5), (-3, 5)]), art.lin([(0, heart, .0), (1, heart, .75)], 0, 0, 0, 1)))
    out.append(group(g, 'scale(1 .84)'))
    return out


def rose(art):
    out = [shadow(art, 64, 125, 24, 3, .18)]
    out += stem2(art, [(64, 66), (62, 92), (65, 112), (63, 127)], 5, 6.5, STEM_M)
    for x, y, s in ((62, 84, -1), (65, 104, 1), (63, 118, -1)):
        out.append(path(cd([(x, y - 3), (x + s * 7, y - 6), (x, y + 3)], k=.3), '#3e7a24'))
    out += leaf2(art, (63, 98), (34, 86), 15, LEAF_M, bend=-.15)
    out += leaf2(art, (64, 110), (94, 100), 14, LEAF_M, bend=.15)
    out.append(group(rose_bloom(art, ROSE), 'translate(64 45) scale(1.34)'))
    return out


def wilted(art):
    """The rose of 🌹, wilted: the stem rises, bends over at the top and the head hangs down from it, face to the
    ground, its petals dulled to wine red; the calyx where the neck meets the head, a drooping browning leaf, two
    fallen petals lying on the ground."""
    out = [shadow(art, 62, 122, 42, 3.5, .18)]
    dull_stem = mat('#6a7a32', hi='#b8c080', deep='#3a4416')
    leafm = mat('#7e8a36', hi='#c8cc88', deep='#454a16')
    out += stem2(art, [(84, 122), (87, 96), (86, 64), (80, 36), (68, 22), (55, 23), (47, 32)], 6.2, 5, dull_stem)
    # the wilted leaf hangs from the stem, its tip browning
    lp = leaf_pts((86, 84), (104, 114), 15, .18, .1)
    out += leaf2(art, (86, 84), (104, 114), 15, leafm, bend=.18, asym=.1)
    out.append(tone(art, lp, [(0, '#8a5a24', 0), (.6, '#8a5a24', .2), (1, '#7a4a1a', .85)], (87, 86), (104, 114)))
    # the head: the rose of 🌹 hanging from the bent neck, seen from below and in front (three-quarter): the cup of
    # the outer petals under the calyx, two outer petals limp and curling back (their paler undersides browning),
    # and the face of the bloom with its spiral of petals turned down towards the ground
    g = []
    cup = [(0, -2), (12, 2), (22, 10), (29, 21), (31, 31), (22, 36), (0, 38), (-22, 36), (-31, 31), (-29, 21), (-22, 10),
           (-12, 2)]
    g.append(path(cd(cup), art.lin([(0, '#5a0e1c'), (.5, DULL['base']), (1, DULL['deep'])], 0, 0, .3, 1)))
    g.append(path(cd(cup), art.lin([(0, '#ffffff', .16), (.55, '#ffffff', 0)], 0, 0, 1, .2)))
    for sgn in (-1, 1):                         # the outer petals curling back, crumpled at the tip
        pet = X([(-3, 5), (-14, 9), (-25, 17), (-31, 27), (-35, 33), (-37, 41), (-32, 39), (-29, 44), (-24, 37),
                 (-16, 27), (-8, 17)], sgn, 0)
        g.append(path(cd([(x + 1, y + 1.6) for x, y in pet]), '#2e060c', .28))
        g.append(path(cd(pet), art.lin([(0, '#6a1022'), (.45, DULL['base']), (.75, '#8a3236'), (1, '#9a5a3c')],
                                       .5 - .5 * sgn, 0, .5 + .5 * sgn, .9)))
        tip = X([(-30, 30), (-35, 33), (-37, 41), (-32, 39), (-29, 44), (-26, 37)], sgn, 0)      # the curled-back underside
        g.append(path(cd(tip), art.lin([(0, '#b07058'), (1, '#7a4430')], 0, 0, 0, 1)))
    front = [(-1, 3), (9, 6), (17, 15), (21, 27), (14, 33), (2, 35), (-11, 33), (-19, 27), (-16, 15), (-9, 6)]
    g.append(path(cd([(x + .8, y + 1.4) for x, y in front]), '#2e060c', .25))      # one more outer petal in front
    g.append(path(cd(front), art.lin([(0, '#5a0e1c'), (.5, DULL['base']), (.85, '#8a3236'), (1, '#9a5040')],
                                     .3, 0, .6, 1)))
    # the face, turned down: the rings of cupped petals round the tight heart (the rose's spiral), browning rims
    face = rose_bloom(art, DULL, sepals=False, spread=1.0)
    g.append(group(face, 'translate(0 37) scale(.9 .62)'))
    g.append(ellipse(0, 27, 25, 7, art.fade('#2e060c', .4, .45)))           # the shade of the cup on the face's top edge
    out.append(group(g, 'translate(44 38) rotate(10) scale(1.08)'))
    # the calyx: a small green cup where the neck meets the head, the sepals curled back up along the neck
    for pts in ([(40, 38), (31, 33), (27, 26), (35, 29), (43, 35)], [(50, 39), (59, 35), (63, 28), (56, 30), (48, 36)]):
        out.append(path(cd(pts), art.lin([(0, '#7a8a3a'), (1, '#4a5a1e')], 0, 0, 1, 1)))
    out.append(path(cd([(39, 37), (45, 30), (52, 32), (53, 38), (46, 42)]), art.ball(dull_stem, .4, .3, .85)))
    # two fallen petals lying flat on the ground
    for x, y, rot in ((28, 118, -10), (52, 121, 16)):
        pts = [(x - 8, y), (x - 3, y - 3.4), (x + 5, y - 3), (x + 8, y), (x, y + 2.4)]
        out.append(path(cd(pts), art.lin([(0, DULL['hi']), (.5, '#8a3036'), (1, DULL['deep'])], 0, 0, 1, 1),
                        transform=f'rotate({rot} {x} {y})'))
    return out


# ---------------------------------------------------------------- 🌺 hibiscus

def hibiscus(art):
    petal = [(0, -4), (-11, -13), (-24, -29), (-29, -43), (-21, -53), (-9, -51), (0, -55), (9, -51), (21, -53), (29, -43),
             (24, -29), (11, -13)]
    out = []
    out += leaf2(art, (70, 80), (116, 100), 26, LEAF_M, bend=.1)
    out += leaf2(art, (56, 84), (16, 112), 24, LEAF_M, bend=-.12)
    fill = petal_fill(art, '#ff7a7a', '#f0182e', '#8a0020', .55)
    out += ring(art, 62, 66, petal, fill, 5, 20, 1.06, .2)
    for i in range(5):
        a = 20 + i * 72 - 90
        out.append(path(poly_d(r1(strip_pts([polar(62, 66, 8, a), polar(62, 66, 40, a)], 2, .5))), '#ffb0b0', .35))
    out.append(circle(62, 66, 16, art.fade('#6a0016', .6, .5)))
    # the long stamen column with the pollen and the five red stigma pads at its tip
    out.append(strip(art, [(62, 64), (74, 46), (88, 30), (96, 22)], 5.6, 3.4, '#ffd8c4'))
    for x, y in ((80, 40), (84, 35), (77, 43), (86, 31), (82, 38)):
        out.append(circle(x + 3, y - 1, 2.8, art.ball(mat('#ffc020', hi='#fff0a0'), .4, .3, .8)))
        out.append(circle(x - 3, y + 1, 2.5, art.ball(mat('#ffc020', hi='#fff0a0'), .4, .3, .8)))
    for a in range(5):
        p = polar(97, 20, 4.6, a * 72)
        out.append(circle(p[0], p[1], 2.8, '#b80a26'))
    return out


# ---------------------------------------------------------------- 🪷 lotus

def lotus(art):
    out = []
    # the floating leaf under the flower, with its notch
    pad = [(64, 96), (92, 94), (116, 100), (120, 108), (104, 116), (64, 119), (24, 116), (8, 108), (12, 100), (36, 94)]
    out.append(path(cd(pad), art.rad([(0, '#8ad860'), (.6, '#4caf3a'), (1, '#2a7a22')], .45, .3, .7)))
    out.append(path(cd([(64, 106), (76, 96), (84, 97), (66, 107)]), '#2a6a1e', .5))
    petal = [(0, 0), (-9, -10), (-12.5, -25), (-8, -39), (0, -49), (8, -39), (12.5, -25), (9, -10)]
    cx, cy = 64, 98
    out += ring(art, cx, cy, petal, petal_fill(art, '#de3a78', '#f498bc', '#fde8ee', .5), 0, angles=[-58, -30, 0, 30, 58],
                scale=1.24, shadow_op=.14)
    out.append(ellipse(64, 66, 12, 5, art.ball(mat('#f2c440', hi='#fff2a0'), .4, .3, .8)))
    out += ring(art, cx, cy, petal, petal_fill(art, '#e44884', '#f8a8c8', '#fff2f6', .5), 0, angles=[-44, -15, 15, 44],
                scale=1.08, shadow_op=.18)
    out += ring(art, cx, cy, petal, petal_fill(art, '#e85a90', '#fab8d2', '#fff6f8', .45), 0, angles=[-74, 74],
                scale=.88, shadow_op=.18, sx=1.25)
    out += ring(art, cx, cy, petal, petal_fill(art, '#ec6a9a', '#fcc6da', '#ffffff', .45), 0, angles=[0], scale=.8,
                shadow_op=.2, sx=1.25)
    return out


# ---------------------------------------------------------------- 🏵️ rosette

def rosette(art):
    petal = [(0, -6), (-8, -14), (-9, -27), (0, -34), (9, -27), (8, -14)]
    out = [shadow(art, 64, 124, 34, 4, .15)]
    out += ring(art, 64, 64, petal, petal_fill(art, '#ff9a30', '#ec6406', '#b43c02', .5), 14, 0, 1.8, .16)
    out += ring(art, 64, 64, petal, petal_fill(art, '#ffe680', '#ffbe22', '#e88a0c', .5), 12, 15, 1.26, .18)
    out.append(circle(65, 66, 22, art.fade('#7a3404', .35, .6)))
    out.append(circle(64, 64, 18, art.ball(mat('#f5a020', hi='#ffe28a', deep='#a85a06'), .4, .32, .8)))
    for i in range(12):
        p = polar(64, 64, 13, i * 30)
        out.append(circle(p[0], p[1], 2, art.rad([(0, '#fff2b0'), (1, '#e0a020')], .4, .35, .7)))
    out.append(circle(64, 64, 6, art.ball(mat('#e07a10', hi='#ffd070'), .4, .32, .8)))
    out.append(glass(art, circle_pts(64, 64, 18), '#ffd070', element=lambda f: circle(64, 64, 18, f), hl=.35, rim=.2,
                     edge=.3, dots=0))
    return out


# ---------------------------------------------------------------- 🪻 hyacinth

def hyacinth(art):
    out = [shadow(art, 64, 124, 24, 3, .18)]
    out += leaf2(art, (60, 124), (36, 66), 12, LEAF_M, bend=-.08, asym=.05)
    out += leaf2(art, (68, 124), (94, 72), 11, LEAF_M, bend=.1, asym=-.05)
    out += stem2(art, [(64, 84), (64, 104), (64, 126)], 5.5, 6.5, STEM_M)
    # florets: little bells hanging out from the spike, their six tips curling back (three show from the side);
    # the ones in the middle face us and show the open star of the tips
    bell = [(0, -13), (6, -11), (8, -2), (10, 5), (14, 8), (13, 12), (8, 11), (3.5, 14), (0, 12), (-3.5, 14), (-8, 11),
            (-13, 12), (-14, 8), (-10, 5), (-8, -2), (-6, -11)]
    db = cd(bell, dec=0)
    star = [polar(0, 0, 14 if i % 2 == 0 else 10.5, -90 + i * 30) for i in range(12)]     # six rounded tepals
    ds = cd(star, k=1.0, dec=0)
    bfill = art.lin([(0, '#5a28a8'), (.5, '#8a56e2'), (.78, '#b896f4'), (1, '#e4d4ff')], 0, 0, 0, 1)
    sfill = art.rad([(0, '#3e1888'), (.2, '#5a2aa8'), (.32, '#ecdcff'), (.7, '#a070ee'), (1, '#6a36c0')], .5, .5, .55)
    for j, y in enumerate(range(88, 10, -9)):
        half = 20 - (88 - y) * .16
        sw = 1 if j % 2 else -1
        for x, rot in ((64 - half, 40 + sw * 6), (64 + half, -40 + sw * 6)):
            out.append(path(db, bfill, transform=f'translate({n1(x)} {n1(y)}) rotate({rot}) scale(.6)'))
        xs = [64 + sw * 3] if j % 2 == 0 else [64 - 8, 64 + 8]
        for x in xs:
            out.append(path(ds, '#3a1a6a', .15, transform=f'translate({n1(x + 1)} {n1(y + 2)}) scale(.6)'))
            out.append(path(ds, sfill, transform=f'translate({n1(x)} {n1(y)}) scale(.6)'))
    return out


# ---------------------------------------------------------------- 💐 bouquet

def bouquet(art):
    out = []
    # leaves fanning out behind the flowers
    for base, tip, w, b in (((58, 66), (14, 44), 14, -.12), ((70, 66), (116, 44), 14, .12)):
        out += leaf2(art, base, tip, w, LEAF_M, bend=b)
    # a pink tulip, a yellow daisy and the red rose in front
    tul = mat('#f2608a', hi='#ffc0d0', deep='#a01e48')
    c_ = (89, 38)
    out.append(path(cd(grow([(86, 22), (94, 18), (100, 30), (98, 44), (88, 50), (80, 42), (79, 30)], c_, 1.3)),
                    art.ball(tul, .4, .3, .85)))
    out.append(path(cd(grow([(90, 20), (94, 30), (92, 46), (88, 50), (84, 44), (85, 30)], c_, 1.3)), tul['light'], .55))
    petal = [(0, -4), (-3.5, -9), (-4, -17), (0, -21), (4, -17), (3.5, -9)]
    out += ring(art, 32, 40, petal, petal_fill(art, '#fff07a', '#ffd21a', '#f09a08', .6), 12, 0, 1.3, .12)
    out.append(circle(32, 40, 7.5, art.ball(mat('#f08a14', hi='#ffd060'), .4, .32, .8)))
    out.append(group(rose_bloom(art, ROSE, sepals=False), 'translate(62 44) scale(.9)'))
    # the paper cone, folded open at the top, and the ribbon bow
    paper = mat('#c9a8ee', hi='#f2e6ff', deep='#7a58b0')
    cone = [(22, 60), (64, 70), (106, 60), (98, 76), (76, 122), (64, 126), (52, 122), (30, 76)]
    out += solid(art, cone, paper, (.42, .3), .85, '#f0e0ff', hl=.3)
    out.append(path(cd([(64, 70), (106, 60), (98, 76), (76, 122), (64, 126)], k=.4), paper['deep'], .22))
    out.append(path(cd([(22, 60), (64, 70), (106, 60), (64, 76)], k=.6), paper['hi'], .7))
    rib = mat('#f04a7a', hi='#ffb0c8', deep='#a01848')
    for sgn in (-1, 1):
        out.append(path(cd(X([(64, 96), (52, 88), (44, 92), (46, 102), (56, 100)], sgn)), art.ball(rib, .4, .3, .85)))
        out.append(path(cd(X([(62, 100), (54, 112), (50, 120), (56, 118), (64, 104)], sgn)), art.ball(rib, .4, .3, .85)))
    out.append(ellipse(64, 98, 5, 4.5, art.ball(rib, .4, .3, .8)))
    return out


# drawings that touched the tile edge: moved or scaled to sit about 2 units inside it (animals.py merges this)
FIT = {
    '1f940': (1, 6, 0),
    '1f33a': (.96, 2.5, 2.4),
}

DRAW = {
    '1f338': cherry_blossom,
    '1f4ae': white_flower,
    '1f33c': blossom,
    '1f337': tulip,
    '1f339': rose,
    '1f940': wilted,
    '1f33a': hibiscus,
    '1fab7': lotus,
    '1f3f5': rosette,
    '1fabb': hyacinth,
    '1f490': bouquet,
}
