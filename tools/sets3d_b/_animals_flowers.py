"""SavEmojis Color 3D (style B) — flowers. Real petal counts and shapes, a gradient on every petal (one gradient shared
by the petals of a ring: each petal is drawn in its own rotated frame, so the objectBoundingBox gradient follows it),
matte materials (no specular dots), soft shadows where petals overlap."""

from sets3d_b._animals_k import *  # noqa: F401,F403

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
    fill = petal_fill(art, '#ffe8f0', '#ffb8cc', '#ee6f98', .5)
    out = [shadow(art, 64, 120, 34, 4, .15)]
    out += ring(art, 64, 64, petal, fill, 5, -90 + 90, 1.18)
    # a soft vein down each petal and the deeper pink eye
    for i in range(5):
        a = i * 72 - 90
        p0, p1 = polar(64, 64, 10, a), polar(64, 64, 38, a)
        out.append(path(poly_d(r1(strip_pts([p0, p1], 2.2, .6))), '#ffffff', .35))
    out.append(circle(64, 64, 15, art.fade('#d8406a', .55, .5)))
    out += stamens(art, 64, 64, 11, 4, 17, 8, '#fff0f4', '#e8a83a', 1.1, 2)
    out.append(circle(64, 64, 4, art.rad([(0, '#f8d070'), (1, '#c87a2a')], .4, .35, .7)))
    return out


# ---------------------------------------------------------------- 💮 white flower

def white_flower(art):
    petal = [(0, -6), (-9, -14), (-15, -29), (-14, -41), (-7, -48), (0, -49), (7, -48), (14, -41), (15, -29), (9, -14)]
    rim = [(x * 1.07, y * 1.06 - .5) for x, y in petal]
    out = [shadow(art, 64, 122, 34, 4, .15)]
    out += ring(art, 64, 64, rim, '#f29ab4', 8, 0, 1.1, shadow_op=.12, sx=.98)
    out += ring(art, 64, 64, petal, petal_fill(art, '#ffe2ea', '#ffffff', '#ebe0e4', .3), 8, 0, 1.1, shadow_op=0, sx=.98)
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
    out += ring(art, 64, 64, petal, petal_fill(art, '#ffcc40', '#f2a810', '#d88008'), 14, 360 / 28, 1.08, 0)
    out += ring(art, 64, 64, petal, petal_fill(art, '#fff2a0', '#ffd83a', '#f0a010', .6), 14, 0, 1.0, .14)
    out.append(circle(65, 66, 18, art.fade('#7a3a04', .4, .6)))
    disc = circle_pts(64, 64, 15)
    out.append(circle(64, 64, 15, art.ball(mat('#f08a14', hi='#ffd060', deep='#a04a04'), .4, .32, .8)))
    out.append(circle(64, 64, 9, art.fade('#ffe070', .35)))
    out.append(glass(art, disc, '#ffc060', element=lambda f: circle(64, 64, 15, f), hl=.35, rim=.2, edge=.3, dots=0))
    return out


# ---------------------------------------------------------------- 🌷 tulip

def tulip(art):
    red = mat('#e8303e', hi='#ff9a8a', deep='#8a0a1e')
    out = [shadow(art, 64, 124, 26, 3.5, .18)]
    out += stem2(art, [(64, 64), (63, 90), (65, 112), (64, 126)], 5.5, 7, STEM_M)
    out += leaf2(art, (60, 124), (30, 62), 22, LEAF_M, bend=-.1, asym=.1)
    out += leaf2(art, (68, 124), (100, 76), 20, LEAF_M, bend=.12, asym=-.1)
    out.append(path(cd([(64, 14), (73, 19), (78, 34), (64, 44), (50, 34), (55, 19)]), art.ball(red, .5, .6, .7)))
    for s in (-1, 1):
        side = X([(47, 17), (41, 29), (39, 46), (44, 60), (56, 68), (62, 60), (60, 40), (54, 26)], s)
        out.append(path(cd(side), art.ball(red, .35 if s > 0 else .6, .35, .85)))
    front = [(64, 22), (72, 30), (77, 46), (73, 62), (64, 69), (55, 62), (51, 46), (56, 30)]
    out.append(path(cd(front), art.ball(red, .42, .3, .85)))
    out.append(path(cd([(64, 24), (68, 34), (66, 54), (64, 60), (62, 54), (60, 34)]), '#ffffff', .18))
    out.append(coat(art, [(46, 16), (64, 14), (82, 16), (89, 46), (74, 68), (54, 68), (39, 46)], '#ffb0a0', hl=.3, edge=.2))
    return out


# ---------------------------------------------------------------- 🌹 rose and 🥀 wilted flower

ROSE = dict(base='#cc1024', hi='#ff6466', deep='#7a0614', inside='#520210')
DULL = dict(base='#8e3438', hi='#c8807a', deep='#4a1418', inside='#3a0e10')


def rose_bloom(art, pal):
    """A rose bloom around (0, 0), seen from above and in front: three rings of cupped petals, each petal light on its
    curled rim and deep towards the heart, a tight spiral of petals in the centre; the sepals under it."""
    out = []
    for a in (150, 210, 270):
        b = polar(0, 0, 36, a + 180)
        out.append(path(cd([polar(0, 0, 14, a + 165), polar(0, 0, 26, a + 175), b, polar(0, 0, 26, a + 185),
                            polar(0, 0, 14, a + 195)]), art.lin([(0, '#6ac040'), (1, '#2e7a1e')])))
    petal = [(0, -2), (-14, -10), (-22, -22), (-20, -32), (-10, -38), (0, -37), (10, -38), (20, -32), (22, -22), (14, -10)]
    rim, mid, heart = pal['hi'], pal['base'], pal['inside']
    g = []
    g += ring(art, 0, 0, petal, petal_fill(art, rim, mid, heart, .4), 5, 0, .9, .25)
    g += ring(art, 0, 0, petal, petal_fill(art, rim, mid, heart, .45), 5, 36, .64, .25)
    g += ring(art, 0, 0, petal, petal_fill(art, rim, mid, heart, .5), 4, 10, .42, .25)
    # the tight spiral in the heart: arcs of petal edges, light rims over dark gaps
    for r, a0, a1 in ((8.5, 200, 480), (4.5, 40, 320)):
        g.append(path(band_d(.6, .8, r, 2.6, a0, a1), heart, .7))
        g.append(path(band_d(0, 0, r, 1.6, a0, a1), rim))
    out.append(group(g, 'scale(1 .84)'))
    return out


def rose(art):
    out = [shadow(art, 64, 125, 24, 3, .18)]
    out += stem2(art, [(64, 66), (62, 92), (65, 112), (63, 127)], 5, 6.5, STEM_M)
    for x, y, s in ((62, 84, -1), (65, 104, 1), (63, 118, -1)):
        out.append(path(cd([(x, y - 3), (x + s * 7, y - 6), (x, y + 3)], k=.3), '#3e7a24'))
    out += leaf2(art, (63, 96), (30, 80), 18, LEAF_M, bend=-.15)
    out += leaf2(art, (64, 108), (98, 96), 16, LEAF_M, bend=.15)
    out.append(group(rose_bloom(art, ROSE), 'translate(64 42) scale(1.25)'))
    return out


def wilted(art):
    out = [shadow(art, 64, 124, 40, 3.5, .18)]
    dull_stem = mat('#6a7a32', hi='#b8c080', deep='#3a4416')
    out += stem2(art, [(70, 126), (72, 96), (75, 66), (70, 44), (56, 36)], 6, 5, dull_stem)
    out += leaf2(art, (73, 90), (100, 112), 16, mat('#8a8a3a', hi='#d0d090', deep='#4a4a16'), bend=.2)
    # the bloom hangs head down from the bent stem: a side view of the cup (drawn opening up, then turned over),
    # its petals dull and darkening, the outer ones drooping
    m = mat(DULL['base'], hi=DULL['hi'], deep=DULL['deep'])
    g = []
    for a in (-1, 1):
        g.append(path(cd([(a * 3, 17), (a * 12, 19), (a * 20, 24), (a * 10, 23)]), art.lin([(0, '#7a8a3a'), (1, '#4a5a1e')])))
    g.append(path(cd([(0, -22), (14, -19), (23, -7), (0, 4), (-23, -7), (-14, -19)]), art.ball(m, .6, .7, .8)))
    g.append(ellipse(0, -15, 13, 3.6, DULL['deep'], .8))
    for a in (-1, 1):
        g.append(path(cd(X([(-25, -14), (-28, -2), (-21, 13), (-6, 20), (-2, 8), (-10, -6)], a, 0)),
                      art.ball(m, .7 if a < 0 else .4, .7, .85)))
    g.append(path(cd([(-15, -9), (0, -5), (15, -9), (17, 5), (9, 18), (0, 21), (-9, 18), (-17, 5)]), art.ball(m, .6, .7, .85)))
    g.append(path(cd([(-14, -8), (0, -4), (14, -8), (0, -6.5)]), DULL['hi'], .7))
    out.append(group(g, 'translate(57 55) rotate(160)'))
    for x, y, rot in ((30, 116, -20), (50, 121, 30)):
        out.append(path(cd([(x - 7, y), (x, y - 4), (x + 7, y), (x, y + 2.5)]),
                        art.ball(mat(DULL['base'], hi=DULL['hi']), .4, .3, .8), transform=f'rotate({rot} {x} {y})'))
    return out


# ---------------------------------------------------------------- 🌺 hibiscus

def hibiscus(art):
    petal = [(0, -4), (-11, -13), (-24, -29), (-29, -43), (-21, -53), (-9, -51), (0, -55), (9, -51), (21, -53), (29, -43),
             (24, -29), (11, -13)]
    out = []
    out += leaf2(art, (70, 80), (116, 100), 26, LEAF_M, bend=.1)
    out += leaf2(art, (56, 84), (16, 112), 24, LEAF_M, bend=-.12)
    fill = petal_fill(art, '#ff8a86', '#f0283e', '#9a0626', .55)
    out += ring(art, 62, 66, petal, fill, 5, 20, .98, .2)
    for i in range(5):
        a = 20 + i * 72 - 90
        out.append(path(poly_d(r1(strip_pts([polar(62, 66, 8, a), polar(62, 66, 40, a)], 2, .5))), '#ffb0b0', .35))
    out.append(circle(62, 66, 16, art.fade('#6a0016', .6, .5)))
    # the long stamen column with the pollen and the five red stigma pads at its tip
    out.append(strip(art, [(62, 64), (74, 46), (88, 30), (96, 22)], 4, 2.6, '#f8d0c0'))
    for x, y in ((80, 40), (84, 35), (77, 43), (86, 31), (82, 38)):
        out.append(circle(x + 2.5, y - 1, 2.2, art.ball(mat('#f8c430', hi='#fff0a0'), .4, .3, .8)))
        out.append(circle(x - 2.5, y + 1, 2, art.ball(mat('#f8c430', hi='#fff0a0'), .4, .3, .8)))
    for a in range(5):
        p = polar(97, 20, 4, a * 72)
        out.append(circle(p[0], p[1], 2, '#c8102a'))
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
    out += ring(art, cx, cy, petal, petal_fill(art, '#e8558a', '#f6a8c4', '#fde8ee', .5), 0, angles=[-58, -30, 0, 30, 58],
                scale=1.12, shadow_op=.14)
    out.append(ellipse(64, 70, 12, 5, art.ball(mat('#f2c440', hi='#fff2a0'), .4, .3, .8)))
    out += ring(art, cx, cy, petal, petal_fill(art, '#ee5f92', '#fbb8d0', '#fff2f6', .5), 0, angles=[-44, -15, 15, 44],
                scale=.98, shadow_op=.18)
    out += ring(art, cx, cy, petal, petal_fill(art, '#f2709c', '#fcc4d8', '#fff6f8', .45), 0, angles=[-74, 74],
                scale=.8, shadow_op=.18, sx=1.25)
    out += ring(art, cx, cy, petal, petal_fill(art, '#f27ea6', '#fdd0e0', '#ffffff', .45), 0, angles=[0], scale=.74,
                shadow_op=.2, sx=1.25)
    return out


# ---------------------------------------------------------------- 🏵️ rosette

def rosette(art):
    petal = [(0, -6), (-8, -14), (-9, -27), (0, -34), (9, -27), (8, -14)]
    out = [shadow(art, 64, 124, 34, 4, .15)]
    out += ring(art, 64, 64, petal, petal_fill(art, '#ffa84a', '#f07a18', '#c84e08', .5), 14, 0, 1.72, .14)
    out += ring(art, 64, 64, petal, petal_fill(art, '#ffd870', '#ffb02a', '#e07a10', .5), 12, 15, 1.22, .16)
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
    out += leaf2(art, (60, 124), (34, 56), 15, LEAF_M, bend=-.08, asym=.05)
    out += leaf2(art, (68, 124), (96, 64), 14, LEAF_M, bend=.1, asym=-.05)
    out += stem2(art, [(64, 80), (64, 104), (64, 126)], 5, 6, STEM_M)
    # florets: little bells hanging out from the spike, their six tips curling back (three show from the side);
    # the ones in the middle face us and show the open star of the tips
    bell = [(0, -12), (9, -10), (11, 2), (17, 12), (10, 11), (6, 17), (0, 12), (-6, 17), (-10, 11), (-17, 12), (-11, 2),
            (-9, -10)]
    db = cd(bell, dec=0)
    star = [polar(0, 0, 15 if i % 2 == 0 else 9, -90 + i * 30) for i in range(12)]
    ds = cd(star, k=1.1, dec=0)
    bfill = art.lin([(0, '#5a2ea0'), (.45, '#9a6ae0'), (1, '#e6d4ff')], 0, 0, 0, 1)
    sfill = art.rad([(0, '#4a2290'), (.25, '#f0e4ff'), (.65, '#ae84ec'), (1, '#6a3ab8')], .5, .5, .55)
    for j, y in enumerate(range(86, 14, -9)):
        half = 17 - (86 - y) * .14
        sw = 1 if j % 2 else -1
        for x, rot in ((64 - half, 40 + sw * 6), (64 + half, -40 + sw * 6)):
            out.append(path(db, bfill, transform=f'translate({n1(x)} {n1(y)}) rotate({rot}) scale(.5)'))
        xs = [64 + sw * 3] if j % 2 == 0 else [64 - 7, 64 + 7]
        for x in xs:
            out.append(path(ds, '#3a1a6a', .15, transform=f'translate({n1(x + 1)} {n1(y + 2)}) scale(.5)'))
            out.append(path(ds, sfill, transform=f'translate({n1(x)} {n1(y)}) scale(.5)'))
    return out


# ---------------------------------------------------------------- 💐 bouquet

def bouquet(art):
    out = []
    # leaves fanning out behind the flowers
    for base, tip, w, b in (((58, 66), (18, 40), 14, -.12), ((70, 66), (112, 36), 14, .12), ((62, 60), (40, 14), 11, -.1),
                            ((66, 60), (92, 12), 11, .1)):
        out += leaf2(art, base, tip, w, LEAF_M, bend=b)
    # a pink tulip, a yellow daisy and the red rose in front
    tul = mat('#f2608a', hi='#ffc0d0', deep='#a01e48')
    out.append(path(cd([(86, 22), (94, 18), (100, 30), (98, 44), (88, 50), (80, 42), (79, 30)]), art.ball(tul, .4, .3, .85)))
    out.append(path(cd([(90, 20), (94, 30), (92, 46), (88, 50), (84, 44), (85, 30)]), tul['light'], .55))
    petal = [(0, -4), (-3.5, -9), (-4, -17), (0, -21), (4, -17), (3.5, -9)]
    out += ring(art, 36, 40, petal, petal_fill(art, '#fff2a0', '#ffd83a', '#f0a010', .6), 12, 0, 1.0, .12)
    out.append(circle(36, 40, 6, art.ball(mat('#f08a14', hi='#ffd060'), .4, .32, .8)))
    out.append(group(rose_bloom(art, ROSE), 'translate(62 46) scale(.72)'))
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
