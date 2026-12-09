"""SavEmojis Color 3D (style B) — the other plants (plant-other): seedling, potted plant, trees, cactus, rice, herb,
shamrock and clover, leaves, nests, mushroom. Matte materials: leaves have at most a soft sheen; every leaf is ONE
outline with one gradient, its two halves split by a soft tone step along the midrib (never separate pieces)."""

import math

from sets3d_b._animals_k import *  # noqa: F401,F403

GREEN = mat('#4caf3a', hi='#c2ec8e')
FRESH = mat('#7cc84a', hi='#e0f8a8')
DARK_GREEN = mat('#2f8a3a', hi='#9ad88a')
BARK = mat('#8a5a34', hi='#c89a6a')
SOIL = mat('#6a4428', hi='#a8805a')


# ---------------------------------------------------------------- leaves

def leaf_outline(base, tip, width, bend=.12, asym=.12, blunt=.9, n=6):
    """An organic leaf from base to tip: (outline anchors, midrib function, unit vectors). blunt < .9 rounds the tip
    (cotyledons, clover-like), .9 is a normal pointed leaf."""
    (bx, by), (tx, ty) = base, tip
    L = math.hypot(tx - bx, ty - by)
    ux, uy = (tx - bx) / L, (ty - by) / L
    nx, ny = -uy, ux

    def mid(t):
        off = bend * L * 4 * t * (1 - t)
        return bx + ux * t * L + nx * off, by + uy * t * L + ny * off

    def P(t, side):
        w = width / 2 * (math.sin(math.pi * t ** .8) ** blunt) * (1 + side * asym)
        m = mid(t)
        return m[0] + nx * side * w, m[1] + ny * side * w
    ts = [(i + .5) / n for i in range(n)]
    ts = [.06] + [.12 + .82 * i / (n - 1) for i in range(n)]
    left = [P(t, -1) for t in ts]
    right = [P(t, 1) for t in ts[::-1]]
    return [base] + left + [tip] + right, mid, (ux, uy, nx, ny)


def leaf3(art, base, tip, width, m=GREEN, bend=.12, asym=.12, blunt=.9, rib=True, veins=0, gl=True, hl=.3, stops=None):
    """One leaf: one outline, a gradient across it, the half turned away from the light a tone deeper (a soft step
    along the midrib), a light midrib, a few side veins, the glass coat (gl)."""
    pts, mid, (ux, uy, nx, ny) = leaf_outline(base, tip, width, bend, asym, blunt)
    d = sd(pts)
    st = stops or [(0, m['light']), (.5, m['base']), (1, m['shade'])]
    out = [path(d, art.lin(st, 0, 0, .9, 1))]
    # the shaded half: the side whose normal points down/right
    side = 1 if nx + ny > 0 else -1
    n = (len(pts) - 2) // 2
    half = pts[1:n + 1] if side < 0 else pts[n + 2:]
    if side > 0:
        half = half[::-1]
    spine = [mid(t) for t in (1, .75, .5, .25, 0)]
    hp = [base] + half + [tip] + spine[1:-1] if side < 0 else [base] + half + [tip] + spine[1:-1]
    out.append(path(sd(hp, k=.8), m['deep'], .16))
    if gl:
        out.append(coat(art, pts, lighter(m['light'], .3), d, hl=hl, edge=.35))
    if rib:
        out.append(strip(art, [mid(t) for t in (.02, .35, .7, .95)], 1.6, .3, lighter(m['light'], .45), .6))
    for i in range(veins):
        t = .24 + .5 * i / max(1, veins - 1)
        p = mid(t)
        t2 = min(.95, t + .14)
        wt = width / 2 * (math.sin(math.pi * t2 ** .8) ** blunt) * .72
        for s in (-1, 1):
            m2 = mid(t2)
            q = (m2[0] + nx * s * wt * (1 + s * asym), m2[1] + ny * s * wt * (1 + s * asym))
            out.append(strip(art, [p, lerp(p, q, .5), q], 1.1, .2, lighter(m['light'], .4), .4))
    return out


def stem3(art, pts, w0, w1, m=GREEN):
    """A tapered stem along a smooth curve, shaded as a cylinder (no glass)."""
    curve = smooth_pts(pts, 5, closed=False)
    outline = strip_pts(curve, w0, w1)
    return [path(poly_d(r1(outline)), side_gradient(art, m, pts[0], pts[-1], max(w0, w1) / 2))]


def heart_leaflet(art, c, ang, s, m=GREEN, gl=True):
    """A heart-shaped leaflet (clover, shamrock): its point at c, its notch outward along the angle ang."""
    rot = ang + 90
    dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    hc = (c[0] + dx * .95 * s, c[1] + dy * .95 * s)
    pts = heart_pts(hc[0], hc[1], s, rot)
    pts = pts[::3]
    d = sd(pts)
    out = [path(d, art.ball(m, .4, .32, .8))]
    if gl:
        out.append(coat(art, pts, lighter(m['light'], .3), d, hl=.3, edge=.35))
    # the fold along the midrib (point → notch) and a pale chevron band typical of clover
    notch = (c[0] + dx * 1.62 * s, c[1] + dy * 1.62 * s)
    out.append(strip(art, [lerp(c, notch, .08), lerp(c, notch, .5), lerp(c, notch, .92)], 1.8, .6,
                     lighter(m['light'], .45), .55))
    px, py = -dy, dx
    for side in (-1, 1):
        a = (c[0] + dx * s * .75 + px * side * s * .2, c[1] + dy * s * .75 + py * side * s * .2)
        b = (c[0] + dx * s * 1.05 + px * side * s * .62, c[1] + dy * s * 1.05 + py * side * s * .62)
        out.append(strip(art, [a, lerp(a, b, .5), b], 2.4, 1.2, lighter(m['light'], .5), .35))
    return out


# ---------------------------------------------------------------- seedling

def seedling(art):
    out = [shadow(art, 64, 118, 44, 5, .25)]
    mound = [(18, 116), (26, 104), (44, 97), (64, 95), (84, 97), (102, 104), (110, 116), (64, 121)]
    out += solid(art, mound, SOIL, (.4, .25), .8, '#c8a080', hl=.25)
    out.append(blob(art, 64, 99, 10, 3, '#3a2210', .4))
    out += stem3(art, [(64, 100), (62, 86), (64, 72), (66, 62)], 5.5, 4, FRESH)
    # two rounded cotyledons, opposite, tilted up
    out += leaf3(art, (65, 64), (20, 42), 30, FRESH, bend=-.1, asym=.1, blunt=.5, veins=0)
    out += leaf3(art, (66, 62), (110, 36), 32, FRESH, bend=.1, asym=.1, blunt=.5, veins=0)
    # the tiny new bud between them
    out += leaf3(art, (66, 62), (70, 46), 9, GREEN, bend=.15, rib=False, gl=False)
    return out


# ---------------------------------------------------------------- herb

def herb(art):
    """A sprig of basil-like herb: a curving stem, three pairs of broad soft leaves and a young pair at the top."""
    m = mat('#3e9e44', hi='#b6e69a')
    out = []
    out += stem3(art, [(34, 122), (42, 98), (56, 72), (72, 48), (84, 30)], 5, 2.4, m)
    pairs = [((42, 98), -20, 165, 36), ((55, 74), -35, 180, 33), ((70, 51), -55, 200, 28)]
    for (x, y), a1, a2, L in pairs:
        for a in (a1, a2):
            tip = polar(x, y, L, a)
            out += leaf3(art, (x, y), tip, L * .62, m, bend=.08 if a == a1 else -.08, asym=.08, blunt=.7,
                         gl=L > 34, veins=0)
    out += leaf3(art, (83, 32), (102, 10), 16, m, bend=.12, blunt=.7, gl=False)
    out += leaf3(art, (83, 32), (74, 8), 13, m, bend=-.12, blunt=.7, gl=False)
    return out


# ---------------------------------------------------------------- shamrock and clover

def shamrock(art):
    m = mat('#3fae3e', hi='#bdeb94')
    out = []
    out += stem3(art, [(60, 62), (64, 84), (72, 104), (84, 122)], 4.5, 3, m)
    c = (60, 58)
    for ang in (-90, 30, 150):
        out += heart_leaflet(art, c, ang, 23, m)
    return out


def four_leaf_clover(art):
    m = mat('#3aa83c', hi='#bfee96')
    out = []
    out += stem3(art, [(64, 64), (70, 88), (80, 106), (96, 122)], 4.5, 3, m)
    c = (62, 60)
    for ang in (-135, -45, 45, 135):
        out += heart_leaflet(art, c, ang, 20, m)
    return out


# ---------------------------------------------------------------- autumn and wind leaves

# the right half of a maple leaf (from the top tip down to the stem), mirrored for the left half: a tall centre lobe,
# two broad side lobes, two small lower lobes, deep sinuses, a few sharp teeth on every lobe
MAPLE_R = [(64, 5), (69, 18), (76, 14), (75, 30), (78, 40), (75, 50), (86, 44), (90, 32), (97, 38), (105, 27), (109, 33),
           (122, 30), (114, 47), (118, 53), (104, 60), (96, 66), (84, 70), (98, 74), (104, 88), (91, 86), (84, 92), (70, 84),
           (66.5, 86)]


def maple_leaf(art):
    red = dict(hi='#ffb08a', light='#ff6a4a', base='#e8402c', shade='#c02a1e', deep='#8a1810', bounce='#d4402c')
    right = MAPLE_R
    left = [(128 - x, y) for x, y in right[::-1]]
    pts = right + left[:-1]
    out = [shadow(art, 66, 118, 30, 4, .2)]
    out += stem3(art, [(64, 82), (65, 100), (68, 112), (72, 122)], 4, 2.6, mat('#a8301e', hi='#e07050'))
    d = sd(pts, k=.55)
    out.append(path(d, art.rad([(0, '#ffc24a'), (.25, '#ff8a2a'), (.55, red['light']), (.85, red['base']), (1, red['shade'])],
                               .5, .6, .62)))
    out.append(coat(art, pts, '#ff9a7a', d, hl=.3, edge=.4, k=.55))
    # the five palmate veins from the base to the lobe tips, the far half of each lobe a tone deeper
    base = (64, 80)
    for tip in ((64, 10), (118, 32), (10, 32), (102, 86), (26, 86)):
        out.append(strip(art, [base, lerp(base, tip, .5), lerp(base, tip, .9)], 2.2, .4, '#ffd08a', .6))
    out.append(path(sd([(64, 80), (64, 12), (73, 34), (74, 52), (86, 46), (116, 34), (100, 58), (82, 70), (100, 84),
                        (66, 82)], k=.6), '#8a1810', .14))
    return out


def fallen_leaf(art):
    """Two fallen leaves lying on the ground: a golden one and a rust-brown one, curled a little, with stalks."""
    gold = mat('#e8a03a', hi='#ffe0a0')
    rust = mat('#c25a26', hi='#f0a070')
    out = [shadow(art, 66, 112, 50, 6, .22)]
    out += stem3(art, [(30, 104), (22, 112), (14, 118)], 3.6, 2, mat('#8a4a1a'))
    out += leaf3(art, (30, 104), (100, 34), 46, gold, bend=.05, asym=.08, veins=3)
    out += stem3(art, [(52, 110), (44, 118), (40, 124)], 3.6, 2, mat('#7a3a14'))
    out += leaf3(art, (52, 110), (120, 80), 40, rust, bend=-.06, asym=.08, veins=3)
    # a curled-up edge on the rust leaf (a lighter turned-over lip)
    out.append(blob(art, 98, 84, 10, 4, '#5a2008', .3, -25))
    return out


def leaf_fluttering(art):
    """Two green leaves tumbling in the wind, with three soft wind streaks behind them."""
    m1 = mat('#5cb83a', hi='#d4f4a0')
    m2 = mat('#3c9e3a', hi='#a8e08a')
    out = []
    wind = art.lin([(0, '#8fcff2', 0), (.4, '#7cc4ee', .9), (1, '#7cc4ee', .0)])
    for pts, w in (([(4, 54), (26, 44), (50, 42), (68, 46)], 5), ([(6, 84), (28, 74), (50, 74)], 4.4),
                   ([(22, 110), (40, 102), (60, 102)], 4)):
        out.append(strip(art, pts, w, w * .6, wind))
    out += stem3(art, [(66, 60), (58, 66), (54, 74)], 3, 1.8, m1)
    out += leaf3(art, (66, 60), (122, 14), 34, m1, bend=-.16, asym=.1, veins=2)
    out += stem3(art, [(52, 112), (44, 116), (40, 122)], 3, 1.8, m2)
    out += leaf3(art, (52, 112), (104, 72), 28, m2, bend=.18, asym=.1, veins=2)
    return out


# ---------------------------------------------------------------- mushroom

def mushroom(art):
    """A fly agaric: a red domed cap with white warts, a pale gill rim under it, a white stem with its drooping ring and
    a bulbous base."""
    red = dict(hi='#ff9a86', light='#ff5a48', base='#e4302a', shade='#b81e1e', deep='#7e1012', bounce='#c8302c')
    white = WHITE_FUR
    out = [shadow(art, 64, 120, 30, 4.5, .28)]
    stalk = [(55, 60), (73, 60), (73, 80), (75, 98), (82, 108), (80, 118), (64, 122), (48, 118), (46, 108), (53, 98),
             (55, 80)]
    out += solid(art, stalk, white, (.35, .3), .85, '#ffffff', hl=.25)
    out.append(blob(art, 64, 68, 11, 5, '#7a5a4a', .35))                       # the cap's shadow on the stem
    ring = [(54, 74), (64, 73), (74, 74), (79, 81), (75, 85), (64, 84), (53, 85), (49, 81)]
    out += solid(art, ring, white, (.4, .3), .85, glass=False)
    # gills: the pale underside showing below the rim
    out.append(path(sd([(16, 60), (40, 64), (64, 66), (88, 64), (112, 60), (100, 69), (64, 72), (28, 69)]),
                    art.lin([(0, '#efe2cc'), (1, '#c9b496')])))
    cap = [(10, 60), (15, 44), (28, 26), (46, 15), (64, 12), (82, 15), (100, 26), (113, 44), (118, 60), (104, 64), (84, 66),
           (64, 67), (44, 66), (24, 64)]
    out += solid(art, cap, red, (.38, .26), .8, '#ff9a8a', hl=.4, dots=1)
    for x, y, rx, ry, rot in ((40, 30, 6, 4.5, -25), (64, 21, 6.5, 4.5, 0), (88, 30, 6, 4.5, 25), (25, 49, 4.5, 3.5, -40),
                              (54, 43, 7, 5, -5), (80, 45, 6.5, 4.5, 10), (103, 50, 4.5, 3.5, 40)):
        out.append(blob(art, x + .6, y + 1.2, rx * 1.15, ry * 1.2, '#7e1012', .3, rot))
        out.append(ellipse(x, y, rx, ry, art.rad([(0, '#ffffff'), (.6, '#fbf4ee'), (1, '#e6d6cc')], .4, .35, .7), rot=rot))
    return out


# ---------------------------------------------------------------- nests

def _nest(art, eggs):
    straw = mat('#a8763e', hi='#e4c08a')
    out = [shadow(art, 64, 114, 50, 6, .28)]
    bowl = [(8, 62), (14, 54), (34, 48), (64, 46), (94, 48), (114, 54), (120, 62), (116, 78), (104, 96), (86, 108), (64, 112),
            (42, 108), (24, 96), (12, 78)]
    out += solid(art, bowl, straw, (.4, .3), .8, '#e8c08a', hl=.25)
    # the woven twigs: a few long bands following the round of the bowl, alternately lighter and darker
    for y0, dy, col, op, w in ((70, 14, '#e8c690', .75, 4.5), (80, 18, '#6a4220', .5, 3.5), (88, 16, '#e0b878', .7, 4.2),
                               (97, 11, '#6a4220', .45, 3.2), (66, 10, '#6a4220', .4, 3)):
        x0 = 16 + (y0 - 62) * .4
        out.append(strip(art, [(x0, y0 - 4), (40, y0 + dy * .6), (64, y0 + dy * .8), (88, y0 + dy * .6),
                               (128 - x0, y0 - 4)], w, w * .5, col, op))
    for a, b, col in (((24, 70), (56, 100), '#5a3818'), ((70, 104), (104, 76), '#e8c690'), ((40, 66), (66, 88), '#e8c690')):
        out.append(strip(art, [a, lerp(a, b, .5), b], 3.2, 1.4, col, .5))
    # the hollow, deep and shaded, seen from above
    out.append(ellipse(64, 58, 46, 11.5, art.rad([(0, '#3a2210'), (.7, '#5a361a'), (1, '#8a5a30')], .5, .7, .6)))
    if eggs:
        blue = mat('#9fd4e6', hi='#f2fcff')
        for x, y, r in ((44, 58, 12), (84, 58, 12), (64, 54, 12.5)):
            out.append(blob(art, x + 3, y + 8, r * 1.1, 5, '#2a1606', .5))
            out.append(path(sd([(x, y - r * 1.22), (x + r * .72, y - r * .78), (x + r, y + r * .15), (x + r * .7, y + r * .85),
                                (x, y + r * 1.08), (x - r * .7, y + r * .85), (x - r, y + r * .15), (x - r * .72, y - r * .78)]),
                            art.ball(blue, .38, .3, .8)))
            out.append(spec(art, x - r * .35, y - r * .5, r * .22, r * .36, -20, .7))
    # the twisted rim in front (drawn over the hollow and the eggs)
    rim = [(10, 60), (22, 64), (40, 68), (64, 70), (88, 68), (106, 64), (118, 60), (116, 70), (100, 76), (64, 80), (28, 76),
           (12, 70)]
    out += solid(art, rim, mat('#b8864a', hi='#f0d098'), (.4, .25), .8, glass=False)
    for a, b in (((16, 66), (40, 74)), ((46, 74), (78, 76)), ((84, 74), (110, 66))):
        out.append(strip(art, [a, (lerp(a, b, .5)[0], lerp(a, b, .5)[1] + 2), b], 3, 1.2, '#f2d8a4', .7))
    # a few twig ends sticking out of the rim
    for pts in (((14, 56), (6, 50), (0, 48)), ((110, 54), (120, 46), (126, 44)), ((100, 94), (112, 98), (120, 104)),
                ((26, 92), (16, 100), (10, 102)), ((36, 50), (30, 42), (22, 38)), ((94, 50), (102, 42), (108, 36))):
        out.append(strip(art, list(pts), 3, 1.2, '#8a5a2a'))
    return out


def empty_nest(art):
    return _nest(art, False)


def nest_with_eggs(art):
    return _nest(art, True)


# ---------------------------------------------------------------- trees

def tree_outline(br):
    """ONE closed outline for a branching structure. br = (points, widths, kids): a polyline with a width at every point
    and the branches that start at its end. Up the left side, round every kid from left to right (with a crotch between
    two kids), down the right side; a bare end gets a rounded tip."""
    pts, ws, kids = br
    n = len(pts)

    def normal(i):
        a, b = pts[max(i - 1, 0)], pts[min(i + 1, n - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        return dy / L, -dx / L                      # the left of the direction of travel (y down)
    left = [(pts[i][0] + normal(i)[0] * ws[i] / 2, pts[i][1] + normal(i)[1] * ws[i] / 2) for i in range(n - 1)]
    right = [(pts[i][0] - normal(i)[0] * ws[i] / 2, pts[i][1] - normal(i)[1] * ws[i] / 2) for i in range(n - 1)]
    (x0, y0), (x1, y1) = pts[-2], pts[-1]
    L = math.hypot(x1 - x0, y1 - y0) or 1
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    out = list(left)
    if not kids:
        nx, ny = uy, -ux
        out += [(x1 + nx * ws[-1] / 2, y1 + ny * ws[-1] / 2), (x1 + ux * ws[-1] * .6, y1 + uy * ws[-1] * .6),
                (x1 - nx * ws[-1] / 2, y1 - ny * ws[-1] / 2)]
    else:
        def cross(k):
            (a, b) = k[0][0], k[0][1]
            kx, ky = b[0] - a[0], b[1] - a[1]
            return ux * ky - uy * kx
        ks = sorted(kids, key=cross)
        for i, k in enumerate(ks):
            if i:
                out.append((x1 + ux * ws[-1] * .25, y1 + uy * ws[-1] * .25))
            out += tree_outline(k)
    return out + right[::-1]


def leafless_tree(art):
    """A bare tree in winter: trunk with a flaring base, three limbs forking into thinner branches and twigs, all ONE
    silhouette with one bark gradient."""
    def tw(a, b, w0=2.2):
        return ([a, lerp(a, b, .5), b], [w0, w0 * .75, 1.3], [])
    A1 = ([(40, 52), (28, 44), (14, 36)], [4.6, 3.2, 1.4], [tw((22, 41), (14, 24))])
    A2 = ([(40, 52), (38, 36), (30, 20)], [4.4, 3, 1.3], [])
    A = ([(64, 80), (52, 64), (40, 52)], [9, 7, 5.5], [A1, A2])
    B1 = ([(64, 40), (56, 24), (50, 8)], [4, 2.8, 1.2], [])
    B2 = ([(64, 40), (74, 26), (80, 12)], [4, 2.8, 1.2], [tw((76, 20), (90, 12), 1.8)])
    B = ([(64, 80), (66, 60), (64, 40)], [8, 6.5, 5], [B1, B2])
    C1 = ([(94, 54), (100, 38), (104, 22)], [4.4, 3, 1.3], [])
    C2 = ([(94, 54), (108, 50), (122, 42)], [4, 2.8, 1.2], [tw((112, 47), (118, 32), 1.8)])
    C = ([(64, 80), (80, 66), (94, 54)], [8.5, 7, 5.5], [C1, C2])
    trunk = ([(64, 124), (64, 116), (63, 100), (64, 80)], [30, 18, 14, 11], [A, B, C])
    pts = tree_outline(trunk)
    out = [shadow(art, 64, 122, 34, 4.5, .3)]
    out += solid(art, pts, mat('#7a5034', hi='#c8a07a'), (.4, .45), .7, '#d8b090', hl=.25, k=.6)
    # bark: a few soft vertical furrows on the trunk, a deeper shade on the right of the trunk
    out.append(rtone(art, pts, '#3a2210', .35, (72, 104), 14, sx=.6, k=.6))
    for x0, x1 in ((58, 59), (66, 66.5)):
        out.append(strip(art, [(x0, 120), (x0 + .5, 106), (x1, 90)], 1.6, .6, '#4a2c18', .35))
    return out


def _lobes(cx, cy, rx, ry, radii, a0, notch):
    pts = []
    step = 360 / len(radii)
    for i, r in enumerate(radii):
        a = math.radians(a0 + i * step)
        for da, dr in ((-.3, -.06), (0, 0), (.3, -.06), (.5, -notch)):
            aa = a + math.radians(step) * da
            rr = r + dr
            pts.append((cx + math.cos(aa) * rx * rr, cy + math.sin(aa) * ry * rr))
    return pts


def deciduous_tree(art):
    """A broad tree in leaf: a short trunk with root flare forking into the canopy, the canopy ONE soft mass of a few
    big rounded clumps, light on the top left clumps and shade under them."""
    leaves = mat('#4fae3c', hi='#c6ee90')
    out = [shadow(art, 64, 122, 36, 4.5, .3)]
    trunk = ([(64, 124), (64, 116), (63, 98), (64, 80)], [26, 16, 12, 10],
             [([(64, 80), (54, 66), (46, 56)], [7, 5, 4], []), ([(64, 80), (66, 64), (68, 52)], [7, 5.5, 4], []),
              ([(64, 80), (76, 68), (84, 60)], [7, 5, 4], [])])
    tp = tree_outline(trunk)
    out += solid(art, tp, BARK, (.4, .4), .7, '#d8b090', hl=0, k=.6)
    out.append(rtone(art, tp, '#3a2210', .35, (72, 108), 12, sx=.6, k=.6))
    canopy = _lobes(64, 48, 56, 42, [1, .95, 1, .94, 1, .96, .95, .98], -100, .2)
    out += solid(art, canopy, leaves, (.4, .3), .8, '#c8f0a0', hl=.35)
    out.append(rtone(art, canopy, '#1a5a1a', .45, (70, 92), 40, sy=.5, mid=.6))
    # the clumps: soft light on their tops, soft shade under them (tone steps, no outlines)
    for x, y, rx, ry, col, op in ((46, 28, 18, 13, '#e2f8b0', .5), (80, 24, 16, 11, '#d8f4a8', .4),
                                  (32, 56, 14, 10, '#d8f4a8', .35), (66, 50, 16, 10, '#d8f4a8', .3),
                                  (60, 40, 26, 6, '#1e6a1e', .28), (40, 70, 18, 5, '#1e6a1e', .3), (90, 58, 18, 6, '#1e6a1e', .32),
                                  (64, 82, 34, 6, '#1e5a1a', .35)):
        out.append(blob(art, x, y, rx, ry, col, op))
    return out


def evergreen_tree(art):
    """A conifer: ONE silhouette of three drooping tiers of foliage over the bottom skirt, each tier lit on its top
    left and shaded under the tier above; a short trunk."""
    green = mat('#2f8e4a', hi='#9edc9a')
    out = [shadow(art, 64, 122, 30, 4, .3)]
    out += solid(art, [(57, 100), (71, 100), (72, 122), (56, 122)], BARK, (.35, .4), .8, glass=False)
    right = [(64, 4), (70, 16), (78, 30), (88, 40), (76, 39), (86, 54), (100, 68), (82, 66), (94, 82), (112, 98), (96, 102),
             (80, 104)]
    pts = right + [(128 - x, y) for x, y in right[::-1]][:-1]
    pts = [(64, 106)] + pts[1:] if False else pts
    pts = right + [(64, 106)] + [(128 - x, y) for x, y in right[::-1]][:-1]
    out += solid(art, pts, green, (.4, .3), .8, '#a8e8b0', hl=.35, k=.85)
    for y, w in ((42, 16), (69, 24), (101, 32)):
        out.append(blob(art, 64, y, w, 4.5, '#0e4a22', .4))
    for x, y, rx, ry in ((56, 22, 6, 9), (52, 50, 10, 7), (48, 80, 14, 8)):
        out.append(blob(art, x, y, rx, ry, '#c8f0c0', .35, -30))
    return out


def palm_tree(art):
    """A coconut palm: a gently curved trunk with soft ring tones; a crown of six arching fronds, each ONE outline along
    a drooping rachis with a few bold soft-tipped leaflet lobes (the two behind a tone deeper); coconuts under the crown."""
    front_m = mat('#3fa83e', hi='#bfea90')
    back_m = mat('#2c8434', hi='#8ccc7a')
    out = [shadow(art, 74, 122, 26, 4, .3)]
    trunk = [(68, 124), (70, 100), (67, 74), (61, 46)]
    curve = smooth_pts(trunk, 5, closed=False)
    tpts = strip_pts(curve, 15, 9)
    out.append(path(poly_d(r1(tpts)), side_gradient(art, mat('#b8844a', hi='#ecc890'), (68, 124), (61, 46), 8)))
    for i, (x, y) in enumerate(((69.6, 112), (69.8, 98), (68.6, 85), (66.4, 72), (63.6, 60))):
        w = 7 - i * .5
        out.append(path(sd([(x - w, y), (x, y + 2.6), (x + w, y - .5), (x, y + 4.4)], k=.8), '#6a4420', .4))

    def frond(base, ctrl, tip, width, m, lobes=4):
        def at(t):
            return tuple((1 - t) ** 2 * base[k] + 2 * (1 - t) * t * ctrl[k] + t * t * tip[k] for k in (0, 1))

        def nrm(t):
            dx = 2 * (1 - t) * (ctrl[0] - base[0]) + 2 * t * (tip[0] - ctrl[0])
            dy = 2 * (1 - t) * (ctrl[1] - base[1]) + 2 * t * (tip[1] - ctrl[1])
            L = math.hypot(dx, dy) or 1
            return -dy / L, dx / L
        # the lower side (towards the ground) carries the deeper lobes: the leaflets hang down
        n0 = nrm(.5)
        down = 1 if n0[1] > 0 else -1
        sides = {}
        for side in (-1, 1):
            arr = []
            k = lobes * 2
            depth = .5 if side == down else .78
            for j in range(k + 1):
                t = .1 + .84 * j / k
                w = width / 2 * math.sin(math.pi * t ** .75) ** .7 * (1 if j % 2 == 0 else depth)
                tt = min(.98, t + (.05 if j % 2 == 0 else 0))
                p, nn = at(tt), nrm(tt)
                arr.append((p[0] + nn[0] * side * w, p[1] + nn[1] * side * w))
            sides[side] = arr
        pts = [base] + sides[-1] + [tip] + sides[1][::-1]
        d = sd(pts, k=.85)
        o = [path(d, art.lin([(0, m['light']), (.55, m['base']), (1, m['shade'])], 0, 0, .7, 1))]
        o.append(path(d, art.rad([(0, m['deep'], .0), (.7, m['deep'], 0), (1, m['deep'], .35)], .45, .35, .7)))
        o.append(strip(art, [at(t) for t in (.02, .3, .6, .9, .99)], 2.2, .5, lighter(m['light'], .45), .6))
        return o
    crown = (61, 44)
    for ctrl, tip in (((44, 6), (20, 18)), ((82, 4), (106, 16))):
        out += frond(crown, ctrl, tip, 24, back_m)
    for ctrl, tip, w in (((26, 22), (4, 62), 27), ((100, 22), (124, 60), 27), ((36, 46), (26, 92), 22),
                         ((88, 46), (100, 92), 22)):
        out += frond(crown, ctrl, tip, w, front_m)
    nut = mat('#7a4a22', hi='#c08a5a')
    out.append(blob(art, 61, 50, 13, 7, '#1a4a10', .4))
    for x, y in ((55, 52), (67, 52), (61, 58)):
        out.append(circle(x, y, 6.3, art.ball(nut, .38, .3, .8)))
    return out


# ---------------------------------------------------------------- cactus

def cactus(art):
    """A saguaro on a little sand mound: trunk and arms are ONE organic outline (the trunk swelling a little and
    narrowing, domed tops, the arms bending up from the trunk with a soft elbow, each of its own thickness and height);
    the ribs are soft tone bands following the curves; a few small spine tufts."""
    green = mat('#3f9e4e', hi='#b0e4a0')
    sand = mat('#e8c88a', hi='#fff2d0')
    out = [shadow(art, 64, 120, 46, 5, .25)]
    out += solid(art, [(14, 120), (24, 110), (44, 106), (64, 105), (84, 106), (104, 110), (114, 120), (64, 123)], sand,
                 (.4, .25), .8, glass=False)
    body = [(64, 7), (72, 9), (77, 16), (79, 30), (80, 46), (84, 51), (89, 50), (93, 45), (94.5, 36), (95, 27), (97, 20),
            (101.5, 17.5), (106, 19.5), (108.5, 27), (108.5, 42), (106, 53), (100, 61), (91, 65.5), (82, 67), (81.5, 84),
            (80.5, 100), (82.5, 110), (64, 112.5), (45.5, 110), (47.5, 100), (47.5, 90), (45, 86), (37, 86), (28, 82),
            (21.5, 73), (19, 61), (19, 49), (21, 41), (26, 37.5), (31, 39.5), (33.5, 47), (33.5, 60), (35.5, 68),
            (40.5, 71.5), (47, 71), (48, 54), (49, 30), (51, 16), (56, 9)]
    out += solid(art, body, green, (.4, .3), .78, '#b8f0b0', hl=.35, k=.9)
    # ribs: soft light and dark bands bowing with the trunk and running round the elbows of the arms
    rib_l, rib_d = '#c8f0b8', '#1e6a2a'
    for x, bow in ((56, -1.6), (65, 0)):
        out.append(strip(art, [(x + 1.5, 13), (x + bow, 40), (x + bow, 76), (x + 1, 108)], 2.2, 2, rib_l, .32))
        out.append(strip(art, [(x + 5, 12), (x + 4.5 + bow * .5, 40), (x + 4.5 + bow * .5, 76), (x + 5, 108)], 2.2, 2,
                         rib_d, .22))
    out.append(strip(art, [(46, 79), (36, 78.5), (27.5, 71), (25.5, 58), (26, 43)], 2.4, 1.8, rib_l, .35))
    out.append(strip(art, [(82, 59.5), (92, 58.5), (100, 50), (101.5, 38), (101.5, 24)], 2.2, 1.6, rib_l, .35))
    out.append(rtone(art, body, '#0e4a1a', .35, (80, 92), 20, sx=.6, k=.9))
    for x, y in ((57, 28), (66, 46), (56, 64), (66, 84), (24, 54), (102, 36)):
        for ang in (-40, 0, 40):
            q = polar(x, y, 3, ang - 90)
            out.append(strip(art, [(x, y), q], 1, .3, '#fffbe8', .9))
    return out


# ---------------------------------------------------------------- sheaf of rice

def sheaf_of_rice(art):
    """A sheaf of ripe rice: five stalks tied together in the middle with a straw band, the cut ends fanning out below,
    the heavy golden grain heads arching over and drooping above."""
    stalk = mat('#c49a3a', hi='#f0dc90')
    grain = mat('#e8b84a', hi='#fff0b0')
    out = [shadow(art, 64, 122, 24, 3.5, .25)]
    g = art.ball(grain, .38, .3, .8)             # one gradient for every grain (bounding-box units)
    stalks = [((50, 122), (60, 96), (40, 50), (24, 34), [(24, 34), (14, 40), (10, 58)]),
              ((78, 122), (68, 96), (88, 50), (104, 34), [(104, 34), (114, 40), (118, 58)]),
              ((58, 123), (62, 96), (54, 46), (46, 18), [(46, 18), (34, 16), (28, 30), (28, 44)]),
              ((70, 123), (66, 96), (74, 46), (82, 18), [(82, 18), (94, 16), (100, 30), (100, 44)]),
              ((64, 124), (64, 96), (64, 40), (64, 10), [(64, 10), (70, 4), (76, 12), (78, 28)])]
    for base, tie, mid_, top, head in stalks:
        out += stem3(art, [base, tie, mid_, top], 4, 2.6, stalk)
    for base, tie, mid_, top, head in stalks:
        curve = smooth_pts(head, 4, closed=False)
        out.append(strip(art, head, 2, 1, '#a88030'))
        n = len(curve)
        for i in range(1, n, 2):
            (x0, y0), (x1, y1) = curve[i - 1], curve[min(i + 1, n - 1)]
            ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
            nx, ny = -math.sin(math.radians(ang)), math.cos(math.radians(ang))
            r = 4.2 * (1 - .3 * i / n)
            for side in (-1, 1):
                x, y = curve[i]
                out.append(ellipse(x + nx * side * r * .9, y + ny * side * r * .9, r * 1.45, r, g, rot=ang + side * 25))
    # the straw tie
    out += solid(art, [(52, 92), (64, 90), (76, 92), (77, 99), (64, 101), (51, 99)], mat('#d8b058', hi='#fff0b0'),
                 (.4, .3), .9, glass=False)
    out.append(strip(art, [(52, 95.5), (64, 94), (76, 95.5)], 1.4, 1.4, '#9a7428', .6))
    return out


# ---------------------------------------------------------------- potted plant

def potted_plant(art):
    """A leafy houseplant in a terracotta pot: a fan of broad glossy-matte leaves on short stalks, the pot with its
    rolled rim, dark soil."""
    terra = mat('#d0683a', hi='#ffb488')
    out = [shadow(art, 64, 122, 34, 4.5, .3)]
    m1 = mat('#3e9e44', hi='#b6e69a')
    m2 = mat('#2e8a3c', hi='#9ad88a')
    leaves = [((60, 80), (10, 58), 30, -.14, m2, False), ((68, 80), (118, 56), 30, .14, m2, False),
              ((62, 80), (28, 20), 34, -.1, m1, True), ((66, 80), (100, 18), 34, .1, m1, True),
              ((64, 80), (62, 4), 30, .06, m1, True)]
    for base, tip, w, bend, m, g in leaves:
        out += leaf3(art, base, tip, w, m, bend=bend, asym=.08, blunt=.7, gl=g)
    for x0, x1 in ((56, 46), (72, 82)):
        out += stem3(art, [(64, 84), ((x0 + 64) / 2, 80), (x1, 66)], 3, 2, m2)
    pot = [(30, 84), (98, 84), (92, 112), (86, 120), (42, 120), (36, 112)]
    out += solid(art, pot, terra, (.4, .3), .8, '#ffb08a', hl=.3, k=.6)
    rim = [(24, 76), (104, 76), (104, 88), (24, 88)]
    out += solid(art, rim, mat('#dc7444', hi='#ffc098'), (.4, .3), .9, glass=False, k=.35)
    out.append(blob(art, 64, 90, 34, 3, '#6a2a10', .45))
    out.append(ellipse(64, 77, 38, 3.2, art.lin([(0, '#2a1608'), (1, '#4a2c14')])))
    return out


DRAW = {
    '1f331': seedling,
    '1f33f': herb,
    '2618': shamrock,
    '1f340': four_leaf_clover,
    '1f341': maple_leaf,
    '1f342': fallen_leaf,
    '1f343': leaf_fluttering,
    '1f344': mushroom,
    '1fab9': empty_nest,
    '1faba': nest_with_eggs,
    '1fabe': leafless_tree,
    '1f333': deciduous_tree,
    '1f332': evergreen_tree,
    '1f334': palm_tree,
    '1f335': cactus,
    '1f33e': sheaf_of_rice,
    '1fab4': potted_plant,
}
