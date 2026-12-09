"""SavEmojis Color 3D — food, objects, vehicles and places of the sample."""

import math

from kit3d import *  # noqa: F401,F403

METAL = dict(hi='#ffffff', light='#eef1f5', base='#c9ced6', shade='#949ca8', deep='#5e6672', bounce='#a8b0bc')
CHROME = dict(hi='#ffffff', light='#f4f6f9', base='#b8bec8', shade='#6e7684', deep='#3e4450', bounce='#9aa2ae')


def sparkle(x, y, s, op=.95):
    pts = []
    for i in range(8):
        r = s if i % 2 == 0 else s * .22
        pts.append(polar(x, y, r, i * 45 - 90))
    return path(poly_d(pts), WHITE, op)


# ---------------------------------------------------------------- food

def apple(art):
    skin = art.rad([(0, '#ff9c8a'), (.18, '#ff5a52'), (.45, '#e3233a'), (.75, '#b5122a'), (.93, '#7e0a1c'), (1, '#9a1a26')],
                   .38, .36, .72)
    body = smooth_pts([(64, 38), (78, 28), (98, 30), (112, 48), (114, 76), (104, 102), (88, 118), (74, 118), (64, 114),
                       (54, 118), (40, 118), (24, 102), (14, 76), (16, 48), (30, 30), (50, 28)], 8)
    out = [contact_shadow(art, 64, 121, 40, 5, .3), path(poly_d(body), skin)]
    # yellow-green flush on the shoulders and on the right side (real apples are never one red)
    out.append(ellipse(84, 40, 22, 12, art.fade('#d8c94a', .45), rot=15))
    out.append(ellipse(102, 82, 10, 22, art.fade('#e0b03a', .3), rot=-10))
    # lenticels: tiny pale dots
    for x, y in ((36, 64), (46, 84), (30, 88), (58, 100), (80, 92), (92, 68), (70, 74), (52, 56), (96, 98), (40, 104)):
        out.append(circle(x, y, .9, '#ffe0a0', .4))
    # the stem cavity
    out.append(ellipse(64, 38, 12, 6, art.fade('#5a0810', .6)))
    out.append(ellipse(64, 40, 7, 3, art.fade('#c8a03a', .5)))
    # gloss
    out.append(glass(art, body, '#ff8a6a', hl=.6, hl_shift=(0, 4)))
    out.append(spec(art, 98, 54, 4, 9, -20, .35))
    # stem (tapered, curving, with its cut end) and leaf (organic, veined)
    out += stem(art, [(63.5, 42), (62, 32), (63.5, 23), (67.5, 14)], 6.5, 4.4, ramp('#7a4a24'))
    out.append(ellipse(67.6, 14.2, 2.3, 1.5, '#c8985a', rot=-25))
    out += leaf(art, (66, 25), (108, 10), 19, ramp('#5cb53a'), bend=-.1, asym=.18)
    return out


def pizza(art):
    tip = (66, 122)
    left, right = (12, 30), (118, 30)
    slice_pts = rounded_pts([left, right, tip], [6, 6, 5])
    out = [contact_shadow(art, 64, 122, 30, 4, .2)]
    # thickness of the slice (side of the crust and cheese), seen at the bottom right
    out.append(path(poly_d([(x + 2, y + 4) for x, y in slice_pts]), art.lin([(0, '#d89a4a'), (1, '#a8662a')])))
    cheese = art.rad([(0, '#fff2a0'), (.4, '#ffd65a'), (.85, '#f5b032'), (1, '#e08e1e')], .45, .3, .8)
    out.append(path(poly_d(slice_pts), cheese))
    out.append(glass(art, slice_pts, '#fff0a0', hl=.45, dots=0, edge=.35))
    # molten cheese pools and a drip at the tip
    out.append(ellipse(52, 66, 12, 6, art.fade('#fff6c0', .6), rot=-20))
    out.append(ellipse(80, 84, 8, 4, art.fade('#e8962a', .45), rot=60))
    drip = smooth_pts([(60, 108), (70, 108), (70, 124), (66, 128), (62, 124)], 6)
    out.append(path(poly_d(drip), art.lin([(0, '#ffd65a'), (1, '#f0a42a')])))
    out.append(ellipse(64.5, 121, 1.4, 3, WHITE, .5))
    # pepperoni: cupped slices with a greasy shine
    for x, y, r in ((44, 52, 10), (82, 50, 10), (64, 78, 9), (56, 100, 6.5), (90, 72, 6)):
        out.append(circle(x + 1, y + 1.6, r, '#8a2a10', .35))
        out.append(circle(x, y, r, art.rad([(0, '#e8503a'), (.6, '#c22e1e'), (.88, '#8e1a10'), (1, '#b2301c')], .45, .4, .6)))
        out.append(glass(art, circle_pts(x, y, r, 24), '#ff8a6a', element=lambda f, x=x, y=y, r=r: circle(x, y, r, f), hl=.5, edge=.4))
        for a in (30, 150, 260):
            px, py = polar(x, y, r * .5, a)
            out.append(circle(px, py, r * .1, '#ffb090', .5))
    # basil
    leaf = smooth_pts([(70, 60), (78, 56), (86, 60), (78, 66)], 6)
    out.append(path(poly_d(leaf), art.lin([(0, '#7ac24a'), (1, '#2e7a24')])))
    # the crust
    crust = smooth_pts([(8, 30), (12, 18), (40, 12), (64, 10), (88, 12), (116, 18), (122, 30), (116, 38), (88, 34),
                        (64, 33), (40, 34), (14, 38)], 6)
    out.append(path(poly_d(crust), art.lin([(0, '#f6c77a'), (.35, '#e09a48'), (.75, '#b86a28'), (1, '#8a4a1a')])))
    out.append(path(poly_d(crust), art.lin([(0, WHITE, .15), (.5, WHITE, 0), (1, '#000000', .1)], 0, 0, 1, 0)))
    for x, y, r in ((30, 22, 3), (58, 18, 2.5), (90, 20, 3.2), (106, 26, 2)):
        out.append(ellipse(x, y, r * 1.4, r * .8, art.fade('#5a2a0a', .5)))
    out.append(glass(art, crust, '#ffd08a', hl=.5, edge=.3, dots=.8))
    return out


def burger(art):
    bun = dict(hi='#ffe0a8', light='#f6b866', base='#e09040', shade='#b86a24', deep='#844214', bounce='#c27a34')
    out = [contact_shadow(art, 64, 120, 50, 5, .3)]
    # bottom bun
    out.append(path(poly_d(rounded_pts([(14, 96), (114, 96), (108, 118), (20, 118)], [8, 8, 10, 10])),
                    art.lin([(0, bun['light']), (.4, bun['base']), (1, bun['deep'])])))
    out.append(path(poly_d([(16, 96), (112, 96), (111, 100), (17, 100)]), '#fff0d0', .5))
    # patty
    out.append(path(poly_d(rounded_pts([(10, 80), (118, 80), (116, 100), (12, 100)], 9)),
                    art.lin([(0, '#8a4a28'), (.35, '#6a341a'), (1, '#2e140a')])))
    for x, y in ((24, 88), (40, 94), (58, 87), (76, 94), (94, 88), (106, 94), (32, 96), (86, 96), (66, 96)):
        out.append(circle(x, y, 1.6, '#a8683e', .6))
    # cheese with drips
    ch = [(12, 76), (116, 76), (116, 80), (104, 80), (98, 92), (92, 80), (60, 80), (52, 95), (44, 80), (24, 80), (20, 88), (14, 80)]
    out.append(path(smooth_d(ch, k=.4), art.lin([(0, '#ffe066'), (.6, '#ffc21e'), (1, '#e89a0e')])))
    # tomato
    out.append(path(poly_d(rounded_pts([(14, 64), (114, 64), (112, 80), (16, 80)], 7)),
                    art.lin([(0, '#ff6a5a'), (.5, '#e8343a'), (1, '#a8141e')])))
    # lettuce: a wavy frilled leaf
    top = [(10 + i * 4.5, 61 + 1.5 * math.sin(i * 1.3)) for i in range(25)]
    bot = [(10 + i * 4.5, 69 + 3 * math.sin(i * 1.7 + .5)) for i in range(25)][::-1]
    out.append(path(smooth_d(top + bot, k=.8), art.lin([(0, '#b8ea6a'), (.5, '#6cc23e'), (1, '#2e8a2a')])))
    # top bun: a dome
    dome = smooth_pts([(10, 64), (14, 42), (34, 22), (64, 15), (94, 22), (114, 42), (118, 64), (64, 70)], 8)
    out.append(path(poly_d(dome), art.rad([(0, bun['hi']), (.25, bun['light']), (.55, bun['base']), (.85, bun['shade']),
                                           (1, bun['deep'])], .4, .3, .8)))
    for x, y, a in ((42, 30, -30), (60, 24, 5), (78, 28, 30), (52, 42, -10), (72, 44, 20), (92, 40, 40), (34, 46, -40),
                    (88, 54, 10), (46, 56, -15), (66, 58, 5), (100, 50, 50)):
        out.append(ellipse(x + .8, y + 1.2, 3.2, 1.8, '#8a4a18', .35, a))
        out.append(ellipse(x, y, 3.2, 1.8, art.lin([(0, '#fffaf0'), (1, '#ead8b0')]), rot=a))
    out.append(glass(art, dome, '#ffc880', hl=.55, edge=.4, dots=1, hl_shift=(0, -4)))
    return out


def coffee(art):
    cup = dict(hi='#ff9a8a', light='#f05a50', base='#d43a36', shade='#a82628', deep='#6e1418', bounce='#b83234')
    out = [contact_shadow(art, 62, 118, 44, 6, .3)]
    # saucer
    out.append(ellipse(62, 112, 50, 11, art.lin([(0, '#ffffff'), (.6, '#e8ebf0'), (1, '#a8b0bc')])))
    out.append(glass(art, ellipse_pts(62, 112, 50, 11), '#ffffff', element=lambda f: ellipse(62, 112, 50, 11, f), hl=0, edge=0, dots=0))
    out.append(ellipse(62, 110, 36, 7, art.lin([(0, '#d0d6de'), (1, '#f6f8fa')])))
    # handle (behind the body on the right)
    out.append(path(band_d(96, 74, 15, 9, -75, 95), art.lin([(0, cup['light']), (.5, cup['base']), (1, cup['deep'])], 0, 0, 1, 1)))
    # body: a tapering cylinder
    body = [(24, 48)] + ellipse_pts(62, 48, 38, 10, 24, a0=180, a1=0)[::-1][1:] + [(100, 48), (90, 104)] + \
        ellipse_pts(62, 104, 28, 7, 24, a0=0, a1=180)[1:] + [(34, 104)]
    out.append(path(poly_d(body), art.tube(cup, 24, 0, 100, 0, user=True)))
    out.append(path(poly_d(body), art.lin([(0, WHITE, 0), (.7, WHITE, 0), (1, '#000000', .2)])))
    out.append(glass(art, body, '#ff8a7a', hl=.6, dots=1, hl_shift=(-2, 6)))
    # rim, inner wall and the coffee with its crema
    out.append(ellipse(62, 48, 38, 10, art.lin([(0, '#ffb0a0'), (1, cup['shade'])])))
    out.append(ellipse(62, 49, 34.5, 8.4, art.lin([(0, cup['deep']), (1, cup['shade'])])))
    out.append(ellipse(62, 51, 32, 7, art.rad([(0, '#d89a5a'), (.5, '#b06a32'), (.85, '#6a3a18'), (1, '#3a1e0a')], .5, .5, .5)))
    out.append(ellipse(56, 50, 10, 2.2, art.fade('#ffe2b8', .5)))
    # steam
    for x, h, ph in ((50, 34, 0), (66, 40, 1.2), (80, 30, 2.4)):
        pts = [(x + 5 * math.sin(ph + t * 4.4), 40 - t * h) for t in (i / 14 for i in range(15))]
        sh = strip_pts(pts, 5.5, 1.5)
        out.append(path(poly_d(sh), art.lin([(0, '#b8c6d6', .0), (.25, '#b8c6d6', .8), (1, '#dfe8f2', 0)], 0, 1, 0, 0)))
        out.append(path(poly_d(strip_pts(pts, 2.2, .6)), art.lin([(0, WHITE, 0), (.25, WHITE, .9), (1, WHITE, 0)], 0, 1, 0, 0)))
    return out


def cake(art):
    out = [contact_shadow(art, 64, 120, 54, 6, .3)]
    out.append(ellipse(64, 108, 56, 14, art.lin([(0, '#ffffff'), (.6, '#e6eaf0'), (1, '#a8b0bc')])))       # plate
    sponge = dict(hi='#fff4e0', light='#ffe4c0', base='#f6caa0', shade='#dca070', deep='#a86a3a', bounce='#c48450')
    body = [(18, 62)] + ellipse_pts(64, 102, 46, 12, 24, a0=180, a1=0)[::-1] + [(110, 62)]
    body = [(18, 62)] + [(18, 102)] + ellipse_pts(64, 102, 46, 12, 24, a0=180, a1=0)[::-1][1:] + [(110, 62)]
    # pink cake body
    pink = dict(hi='#ffe4ee', light='#ffb6cf', base='#ff86ad', shade='#e05a88', deep='#a83060', bounce='#d05080')
    out.append(path(poly_d([(18, 62)] + ellipse_pts(64, 102, 46, 12, 24, a0=180, a1=0) + [(110, 62)]),
                    art.tube(pink, 18, 0, 110, 0, user=True)))
    # cream band
    band = ellipse_pts(64, 86, 46, 12, 24, a0=180, a1=0)
    out.append(path(poly_d(band + [(x, y - 7) for x, y in band[::-1]]), art.tube(dict(sponge, base='#fff6ea', light='#ffffff',
                                                                                     shade='#ead8c0'), 18, 0, 110, 0, user=True)))
    # frosting top with drips
    drips = []
    for i in range(25):
        a = 180 - i * 7.5
        x, y = polar(64, 62, 46, a)[0], 62 + 12 * math.sin(math.radians(180 - a))
        drop = (6 + 6 * abs(math.sin(i * 1.9))) if 1 < i < 23 else 0
        drips.append((x, y + drop))
    top = ellipse_pts(64, 62, 46, 12, 48)
    frost = smooth_pts([(17.5, 61)] + drips[1:-1] + [(110.5, 61)], 6, closed=False) + ellipse_pts(64, 62, 46.5, 12.5, 30, a0=360, a1=180)[1:-1]
    out.append(path(poly_d(frost), art.tube(dict(pink, base='#fff0f5', light='#ffffff', shade='#f4c2d4', deep='#d890aa'),
                                            18, 0, 110, 0, user=True)))
    out.append(ellipse(64, 60, 46, 12, art.lin([(0, '#ffffff'), (1, '#ffd6e4')])))
    out.append(glass(art, ellipse_pts(64, 62, 46, 30), '#ffd0e0', hl=.55, edge=0, dots=.8, hl_shift=(0, -6)))
    # candles with flames
    for x, y, c in ((44, 58, '#5cb0ff'), (64, 54, '#ffd23a'), (84, 58, '#7ad65a')):
        out.append(ellipse(x + 3, y + 1, 5, 2, art.fade('#a05070', .4)))
        body = [(x - 3.1, y + .5), (x + 3.1, y + .5), (x + 3.1, y - 14), (x + 3.6, y - 18), (x + 3.2, y - 22), (x + 3, y - 24.5),
                (x + 1.6, y - 26.4), (x - .2, y - 25.6), (x - 2, y - 26.6), (x - 3.1, y - 24.5), (x - 3.1, y - 10)]
        out.append(path(smooth_d(body, k=.6), art.tube(ramp(c), x - 3.6, 0, x + 3.6, 0, user=True)))
        cand = smooth_pts(body, 4)
        for k in range(3):
            band = clip([(x - 5, y - 21 + k * 8), (x + 5, y - 25 + k * 8), (x + 5, y - 22 + k * 8), (x - 5, y - 18 + k * 8)],
                        [(x - 3.1, y), (x + 3.1, y), (x + 3.1, y - 26), (x - 3.1, y - 26)])
            out.append(path(poly_d(band), WHITE, .55))
        out.append(glass(art, cand, lighter(c, .5), hl=.35, dots=0, edge=.3, rim=.6))
        out += crease(art, [(x, y - 25.6), (x - .4, y - 28), (x + .6, y - 30.5)], 1.4, '#2a1a0e', 1, soft=False)
        out.append(circle(x, y - 34, 9, art.fade('#ffd25a', .45)))
        out.append(path(smooth_d([(x, y - 44), (x + 3.6, y - 34), (x, y - 29), (x - 3.6, y - 34)], k=.8),
                        art.lin([(0, '#ff8a1e'), (.5, '#ffc83a'), (1, '#fff6c0')])))
    return out


# ---------------------------------------------------------------- the soccer ball

def _rot(v, ax, ay, az):
    x, y, z = v
    c, s = math.cos(ax), math.sin(ax)
    y, z = y * c - z * s, y * s + z * c
    c, s = math.cos(ay), math.sin(ay)
    x, z = x * c + z * s, -x * s + z * c
    c, s = math.cos(az), math.sin(az)
    x, y = x * c - y * s, x * s + y * c
    return x, y, z


def _norm(v):
    L = math.sqrt(sum(a * a for a in v))
    return tuple(a / L for a in v)


def soccer(art):
    R, C = 54, (64, 62)
    phi = (1 + 5 ** .5) / 2
    V = [_norm(v) for v in [(0, 1, phi), (0, -1, phi), (0, 1, -phi), (0, -1, -phi), (1, phi, 0), (-1, phi, 0), (1, -phi, 0),
                            (-1, -phi, 0), (phi, 0, 1), (-phi, 0, 1), (phi, 0, -1), (-phi, 0, -1)]]
    edge = min(math.dist(V[0], V[j]) for j in range(1, 12)) + 1e-6
    nb = {i: [j for j in range(12) if j != i and math.dist(V[i], V[j]) <= edge] for i in range(12)}
    faces = sorted({tuple(sorted((i, j, k))) for i in range(12) for j in nb[i] for k in nb[i] if k in nb[j] and j < k})

    def tpoint(a, b, t):
        return tuple(V[a][k] + (V[b][k] - V[a][k]) * t for k in range(3))

    def order(pts, center):
        # sort points around the centre direction
        n = _norm(center)
        ref = _norm(tuple(pts[0][k] - center[k] for k in range(3)))
        cr = (n[1] * ref[2] - n[2] * ref[1], n[2] * ref[0] - n[0] * ref[2], n[0] * ref[1] - n[1] * ref[0])
        def ang(p):
            d = tuple(p[k] - center[k] for k in range(3))
            return math.atan2(sum(d[k] * cr[k] for k in range(3)), sum(d[k] * ref[k] for k in range(3)))
        return sorted(pts, key=ang)
    patches = []
    for i in range(12):
        pts = [tpoint(i, j, 1 / 3) for j in nb[i]]
        patches.append(('p', order(pts, V[i]), V[i]))
    for f in faces:
        a, b, c = f
        pts = [tpoint(a, b, 1 / 3), tpoint(b, a, 1 / 3), tpoint(b, c, 1 / 3), tpoint(c, b, 1 / 3), tpoint(c, a, 1 / 3), tpoint(a, c, 1 / 3)]
        cen = tuple(sum(V[x][k] for x in f) / 3 for k in range(3))
        patches.append(('h', order(pts, cen), cen))
    rot = (math.radians(-20), math.radians(25), math.radians(8))
    # orient so that a pentagon faces the viewer a little up-left
    white = art.rad([(0, '#ffffff'), (.45, '#f4f6f8'), (.8, '#c9d0da'), (.96, '#8e98a8'), (1, '#a8b2c0')],
                    C[0] - R * .2, C[1] - R * .26, R * 1.2, user=True)
    black = art.rad([(0, '#6a707c'), (.45, '#2c3038'), (1, '#0a0b0e')], C[0] - R * .2, C[1] - R * .26, R * 1.2, user=True)
    out = [contact_shadow(art, 64, 120, 40, 5, .3),
           circle(C[0], C[1], R, art.rad([(0, '#9aa2ae'), (1, '#3a404a')], .4, .35, .7))]
    for kind, pts, cen in patches:
        # shrink a little towards the centre (the seams show between the patches), subdivide the edges on the sphere
        cen = _norm(cen)
        sp = []
        n = len(pts)
        for e in range(n):
            p, q = pts[e], pts[(e + 1) % n]
            for t in (0, .25, .5, .75):
                m = tuple(p[k] + (q[k] - p[k]) * t for k in range(3))
                m = tuple(cen[k] + (m[k] - cen[k]) * .93 for k in range(3))
                sp.append(_norm(m))
        sp = [_rot(v, *rot) for v in sp]
        # keep the front half (z > 0 is towards the viewer)
        clipped = []
        for e in range(len(sp)):
            p, q = sp[e - 1], sp[e]
            if q[2] >= 0:
                if p[2] < 0:
                    t = p[2] / (p[2] - q[2])
                    clipped.append(_norm(tuple(p[k] + (q[k] - p[k]) * t for k in range(3))))
                clipped.append(q)
            elif p[2] >= 0:
                t = p[2] / (p[2] - q[2])
                clipped.append(_norm(tuple(p[k] + (q[k] - p[k]) * t for k in range(3))))
        if len(clipped) < 3:
            continue
        screen = [(C[0] + v[0] * R, C[1] - v[1] * R) for v in clipped]
        out.append(path(poly_d(screen), black if kind == 'p' else white))
    out.append(glass(art, circle_pts(C[0], C[1], R), '#e0ecff', element=lambda f: circle(C[0], C[1], R, f), hl=.55))
    return out


# ---------------------------------------------------------------- objects

def gift(art):
    box_l = dict(hi='#ff9aa0', light='#ff5a64', base='#e8283c', shade='#b81428', deep='#7a0a18', bounce='#c42034')
    gold = dict(hi='#fffad0', light='#ffe46a', base='#ffc21e', shade='#e0960a', deep='#a86206', bounce='#e8a42a')
    T, L, Rr, B = (64, 30), (12, 46), (116, 46), (64, 62)
    h = 56
    out = [contact_shadow(art, 66, 120, 52, 6, .3)]
    left = [L, B, (B[0], B[1] + h), (L[0], L[1] + h)]
    right = [B, Rr, (Rr[0], Rr[1] + h), (B[0], B[1] + h)]
    top = [L, T, Rr, B]
    out.append(path(poly_d(left), art.lin([(0, box_l['light']), (1, box_l['base'])], 0, 0, 1, 1)))
    out.append(path(poly_d(right), art.lin([(0, box_l['shade']), (1, box_l['deep'])], 0, 0, 1, 1)))
    out.append(path(poly_d(top), art.lin([(0, box_l['hi']), (1, box_l['light'])], 0, 0, 1, 1)))
    # ribbons: down the middle of each side face and across the top
    def quad(p, q, u0, u1, v0=0, v1=1, face=None):
        a, b, c, d = face
        def at(u, v):
            top_ = lerp(a, b, u)
            bot = lerp(d, c, u)
            return lerp(top_, bot, v)
        return [at(u0, v0), at(u1, v0), at(u1, v1), at(u0, v1)]
    out.append(path(poly_d(quad(0, 0, .42, .58, face=left)), art.lin([(0, gold['light']), (.5, gold['hi']), (1, gold['base'])], 0, 0, 1, 0)))
    out.append(path(poly_d(quad(0, 0, .42, .58, face=right)), art.lin([(0, gold['base']), (.5, gold['shade']), (1, gold['deep'])], 0, 0, 1, 0)))
    out.append(path(poly_d(quad(0, 0, .42, .58, face=[L, T, Rr, B])), art.lin([(0, gold['hi']), (1, gold['base'])], 0, 0, 1, 1)))
    out.append(path(poly_d(quad(0, 0, .42, .58, face=[T, Rr, B, L])), art.lin([(0, gold['hi']), (1, gold['base'])], 0, 0, 1, 1)))
    # the edges catch light
    out.append(path(poly_d([L, B, (B[0], B[1] + 1.5), (L[0], L[1] + 1.5)]), WHITE, .35))
    out.append(glass(art, [L, T, Rr, (Rr[0], Rr[1] + h), (B[0], B[1] + h), (L[0], L[1] + h)], '#ff8a90', hl=.45, dots=0))
    # bow: two loops, a knot and two tails
    cx, cy = 64, 44
    for s in (-1, 1):
        loop = smooth_pts([(cx, cy), (cx + s * 12, cy - 18), (cx + s * 28, cy - 22), (cx + s * 30, cy - 10), (cx + s * 18, cy - 2)], 6)
        out.append(path(poly_d(loop), art.lin([(0, gold['hi']), (.5, gold['base']), (1, gold['shade'])], 0, 0, 1 if s < 0 else 0, 1)))
        hole = smooth_pts([(cx + s * 8, cy - 6), (cx + s * 16, cy - 15), (cx + s * 24, cy - 15), (cx + s * 18, cy - 7)], 6)
        out.append(path(poly_d(hole), art.lin([(0, gold['deep']), (1, gold['shade'])])))
        tail = [(cx, cy), (cx + s * 6, cy + 12), (cx + s * 16, cy + 22), (cx + s * 12, cy + 12), (cx + s * 4, cy + 2)]
        out.append(path(smooth_d(tail, k=.6), art.lin([(0, gold['light']), (1, gold['shade'])])))
    out.append(ellipse(cx, cy - 2, 7, 6, art.ball(gold, .4, .3, .8)))
    out.append(glass(art, circle_pts(cx, cy - 2, 6.5), '#fff2a0', element=lambda f: ellipse(cx, cy - 2, 7, 6, f), hl=.6, edge=.3))
    return out


def car(art):
    paint = art.lin([(0, '#ff8a8a'), (.18, '#ff4a52'), (.42, '#e01c30'), (.5, '#ff7a80'), (.53, '#b0101f'),
                     (.8, '#8a0a18'), (1, '#c8303c')], 0, 34, 0, 104, user=True)
    out = [contact_shadow(art, 64, 112, 58, 6, .35)]
    for x in (32, 96):                                       # wheel wells, seen through the arches
        out.append(circle(x, 95, 17.5, art.rad([(0, '#0e0406'), (1, '#3a0c12')])))
    body = [(11, 97), (7, 88), (7.5, 76), (13, 67), (28, 62.5), (41, 60.5), (50, 41), (60, 35.5), (81, 35.5), (93, 43),
            (104, 57.5), (117, 61.5), (122.5, 68), (123.5, 82), (121.5, 93), (115, 97), (112.5, 96.5), (110.5, 86), (104, 79),
            (96, 76.5), (88, 79), (82, 86), (79.5, 96.5), (48.5, 96.5), (46, 86), (40, 79), (32, 76.5), (24, 79), (18, 86),
            (15.5, 96.5)]
    out.append(path(smooth_d(body, k=.9), paint))
    body_pts = smooth_pts(body, 6)
    out.append(glass(art, body_pts, '#ff7a80', hl=.45, dots=1, hl_shift=(0, -8)))
    # windows following the roof (a sky reflected in the glass)
    glass_f = art.lin([(0, '#d8f0ff'), (.45, '#7ab8e8'), (.5, '#3a6a9a'), (1, '#24486e')], 0, 40, 0, 62, user=True)
    w1 = smooth_pts([(46, 59.5), (52.5, 44), (60.5, 39.5), (68.5, 39.5), (68.5, 59.5)], 6)
    w2 = smooth_pts([(72, 59.5), (72, 39.5), (80.5, 39.5), (90, 44.5), (99.5, 58.5)], 6)
    out += [path(smooth_d(w1[::3], k=.5), glass_f), path(smooth_d(w2[::3], k=.5), glass_f)]
    out.append(path(poly_d(clip([(54, 38), (61, 38), (50, 62), (43, 62)], w1)), WHITE, .3))
    out.append(path(poly_d(clip([(82, 38), (87, 38), (77, 62), (72, 62)], w2)), WHITE, .25))
    # door seams, handle, the light on the shoulder line
    out += crease(art, [(70.2, 60), (70.6, 76), (70.2, 93)], 1.3, '#5a0610', .6)
    out += crease(art, [(100, 62), (101.5, 74), (100, 84)], 1.2, '#5a0610', .45)
    out.append(path(smooth_d([(76, 68.4), (84, 67.8), (85, 69.6), (77, 70.4)], k=.7), art.lin([(0, '#ffffff'), (1, '#9aa2ae')])))
    out += crease(art, [(12, 70), (40, 65.5), (70, 64.5), (118, 67)], 2.4, '#ffffff', .55, soft=False)
    # lights and chrome trims (shaped, not boxes)
    out.append(path(smooth_d([(113, 66), (120, 66.5), (122.3, 72), (117, 74.5)], k=.7),
                    art.lin([(0, '#ffffff'), (.6, '#fff2b0'), (1, '#e8b03a')])))
    out.append(path(smooth_d([(8.4, 72), (13, 69.5), (14, 76), (8.6, 78)], k=.7), art.lin([(0, '#ff8a6a'), (1, '#b81a10')])))
    chrome = art.lin([(0, '#f0f3f6'), (.5, '#9aa2ae'), (1, '#4a525e')])
    out.append(path(smooth_d([(7.5, 87), (16, 87.5), (16.5, 92.5), (9.5, 93)], k=.7), chrome))
    out.append(path(smooth_d([(112, 87.5), (123, 86), (122, 92.5), (113, 92.5)], k=.7), chrome))
    # wheels: tyres and alloy rims (wheels are round)
    for x in (32, 96):
        out.append(circle(x, 96, 14.5, art.rad([(0, '#5a5f68'), (.7, '#2a2d33'), (.9, '#141518'), (1, '#2e3138')], .4, .35, .65)))
        out.append(circle(x, 96, 8.5, art.rad([(0, '#ffffff'), (.5, '#c9ced6'), (.85, '#7a828e'), (1, '#4a525e')], .4, .35, .65)))
        for a_ in range(0, 360, 72):
            p = polar(x, 96, 5.8, a_ - 90)
            out.append(path(smooth_d([polar(x, 96, 2.6, a_ - 104), polar(x, 96, 7.6, a_ - 98), polar(x, 96, 7.6, a_ - 82),
                                      polar(x, 96, 2.6, a_ - 76)], k=.5), '#5a626e', .75))
        out.append(circle(x, 96, 2.4, art.ball(CHROME)))
        out.append(glass(art, circle_pts(x, 96, 14.5, 32), '#9aa2ae', element=lambda f, x=x: circle(x, 96, 14.5, f), hl=.3, dots=.6, edge=.3))
    return out


def rocket(art):
    """Built pointing up, then turned 45° to the top right. In the local frame the light comes from the left."""
    body_m = dict(hi='#ffffff', light='#f6f8fb', base='#dfe4ec', shade='#a6afbe', deep='#6e7888', bounce='#9aa4b4')
    red = dict(hi='#ffb0a8', light='#ff6a5e', base='#e8303a', shade='#b01826', deep='#760c18', bounce='#c42634')
    def tube(m, w):
        return art.lin([(0, m['light']), (.2, m['hi']), (.45, m['base']), (.8, m['shade']), (.95, m['deep']), (1, m['bounce'])],
                       -w, 0, w, 0, user=True)
    out = []
    # flame
    out.append(path(smooth_d([(-11, 34), (11, 34), (8, 52), (0, 74), (-8, 52)], k=.8), art.lin([(0, '#ff6a1c'), (1, '#ff3a1c', 0)], 0, 34, 0, 76, user=True)))
    out.append(path(smooth_d([(-7, 34), (7, 34), (5, 46), (0, 60), (-5, 46)], k=.8), art.lin([(0, '#fff6c0'), (.5, '#ffd23a'), (1, '#ff9a1a', 0)], 0, 34, 0, 60, user=True)))
    # fins
    for s in (-1, 1):
        fin = rounded_pts([(s * 14, 2), (s * 30, 26), (s * 30, 40), (s * 14, 30)], [2, 4, 3, 2])
        out.append(path(poly_d(fin), tube(red, 30) if s > 0 else art.lin([(0, red['light']), (1, red['base'])], -30, 0, -14, 0, user=True)))
    # nozzle
    out.append(path(poly_d(rounded_pts([(-10, 28), (10, 28), (12, 38), (-12, 38)], 2)), tube(METAL, 12)))
    # body
    body = smooth_pts([(0, -54), (12, -38), (16, -14), (16, 14), (13, 30), (-13, 30), (-16, 14), (-16, -14), (-12, -38)], 8)
    out.append(path(poly_d(body), tube(body_m, 16)))
    nose = clip(body, [(-30, -70), (30, -70), (30, -30), (-30, -30)])
    out.append(path(poly_d(nose), tube(red, 14)))
    out.append(path(poly_d([(-15.5, -31), (15.5, -31), (15.8, -28), (-15.8, -28)]), art.lin([(0, '#ffffff'), (1, '#6e7888')], -16, 0, 16, 0, user=True)))
    # middle fin seen edge-on
    out.append(path(poly_d(rounded_pts([(-2.5, 12), (2.5, 12), (3, 38), (-3, 38)], 1.5)), tube(red, 3)))
    # porthole
    out.append(circle(0, -8, 10, art.lin([(0, '#ffffff'), (.5, '#c9ced6'), (1, '#5e6672')], -10, -18, 10, 2, user=True)))
    out.append(circle(0, -8, 7.2, art.rad([(0, '#a8e8ff'), (.4, '#3aa3ec'), (1, '#0f3c7a')], .4, .35, .7)))
    out.append(ellipse(-2.6, -10.6, 2.6, 1.6, WHITE, .8, -40))
    out.append(glass(art, body, '#d8e4ff', light=(-1, 0), hl=.6, dots=1))
    return [group(out, 'translate(66 62) rotate(45) scale(1.02)')]


def house(art):
    wall_f = art.lin([(0, '#fff6e6'), (1, '#f0dcc0')], 0, 0, 1, 1)
    wall_s = art.lin([(0, '#dcc4a0'), (1, '#b89c78')], 0, 0, 1, 1)
    roof_m = dict(hi='#ff9a7a', light='#f2643f', base='#d8462a', shade='#a8301c', deep='#6e1c10', bounce='#b83a22')
    out = [ellipse(66, 114, 60, 12, art.rad([(0, '#8ad45a'), (.7, '#5cb53a'), (1, '#3a8a2a', 0)]))]
    out.append(contact_shadow(art, 72, 112, 50, 7, .3, '#1e3a10'))
    A, Bp, C, D, E = (20, 66), (54, 36), (88, 66), (88, 114), (20, 114)
    F, G = (118, 54), (118, 102)
    # chimney behind the roof
    out.append(path(poly_d([(95, 22.5), (102.5, 19.5), (102.5, 46), (95, 49)]), art.lin([(0, '#d8704a'), (1, '#b04a2a')], 0, 0, 1, 0)))
    out.append(path(poly_d([(102.5, 19.5), (108, 21.5), (108, 46), (102.5, 46)]), art.lin([(0, '#9a3c22'), (1, '#6e2814')], 0, 0, 1, 0)))
    out.append(path(poly_d([(93.6, 21.5), (102.6, 18), (109.6, 20.6), (100.6, 24.2)]), art.lin([(0, '#f2a080'), (1, '#d8704a')])))
    out.append(path(poly_d([(93.6, 21.5), (100.6, 24.2), (100.6, 26.2), (93.6, 23.5)]), '#a8462a'))
    out.append(path(poly_d([(100.6, 24.2), (109.6, 20.6), (109.6, 22.6), (100.6, 26.2)]), '#7a3018'))
    out.append(path(poly_d([A, Bp, C, D, E]), wall_f))
    out.append(path(poly_d([C, F, G, D]), wall_s))
    # roof: the right plane and the thick edge over the gable
    plane = [(54, 32), (84, 20), (124, 52), (92, 68)]
    out.append(path(poly_d(plane), art.lin([(0, roof_m['light']), (.6, roof_m['base']), (1, roof_m['shade'])], 0, 0, 1, 1)))
    for k in range(1, 5):                      # rows of tiles
        p, q = lerp((54, 32), (92, 68), k / 5), lerp((84, 20), (124, 52), k / 5)
        out.append(path(poly_d(strip_pts([p, q], 1.6)), roof_m['deep'], .35))
    out.append(glass(art, plane, '#ffa080', hl=.45, dots=.8))
    edge = [(14, 70), (54, 30), (92, 66), (92, 72), (54, 37), (18, 74)]
    out.append(path(poly_d(edge), art.lin([(0, '#ffb08a'), (1, roof_m['shade'])], 0, 0, 0, 1)))
    out.append(path(poly_d([(14, 70), (18, 74), (21, 72)]), roof_m['deep']))
    # soft shade under the eaves
    out.append(path(poly_d([(22, 70), (54, 40), (86, 70), (86, 76), (54, 46), (22, 76)]), '#6a4a2a', .2))
    out.append(path(poly_d([(88, 66), (118, 54), (118, 60), (88, 72)]), '#4a3018', .25))
    # door
    out.append(path(poly_d(rounded_pts([(44, 114), (44, 88), (62, 88), (62, 114)], [0, 8, 8, 0])),
                    art.lin([(0, '#b06a3a'), (.6, '#8a4a22'), (1, '#5a2c10')], 0, 0, 1, 1)))
    out.append(circle(58, 102, 1.6, art.ball(GOLD)))
    out.append(path(poly_d([(40, 114), (66, 114), (68, 118), (38, 118)]), '#c8b8a0'))
    # windows: glass with the sky in it, white frames
    glass_f = art.lin([(0, '#e0f4ff'), (.5, '#8ac8f0'), (1, '#4a8ac8')], 0, 0, 1, 1)
    out.append(rect(26, 82, 13, 13, 1.5, '#ffffff'))
    out.append(rect(28, 84, 9, 9, 1, glass_f))
    for quad_ in ([(95, 74), (111, 68), (111, 82), (95, 88)],):
        out.append(path(poly_d(quad_), '#f0e6d8'))
        inner = [(97, 76), (109, 71.5), (109, 80.5), (97, 85)]
        out.append(path(poly_d(inner), glass_f))
        out.append(path(poly_d([(97, 76), (101, 74.5), (97, 82)]), WHITE, .45))
    out.append(path(poly_d([(28, 84), (32, 84), (28, 89)]), WHITE, .5))
    return out


def bulb(art):
    out = [glow(art, 64, 50, 56, '#ffd84a', .55)]
    glass_pts = smooth_pts([(64, 12), (90, 22), (98, 46), (90, 66), (80, 80), (78, 92), (50, 92), (48, 80), (38, 66), (30, 46), (38, 22)], 8)
    out.append(path(poly_d(glass_pts), art.rad([(0, '#ffffff'), (.25, '#fff6c0'), (.6, '#ffe066'), (.9, '#ffc93a'), (1, '#f5a623')],
                                           .45, .42, .62)))
    # filament on its wires
    wire = '#8a6a3a'
    out.append(path(poly_d(strip_pts([(58, 92), (56, 62)], 1.6)), wire))
    out.append(path(poly_d(strip_pts([(70, 92), (72, 62)], 1.6)), wire))
    coil = [(56, 62)] + [(56 + i * 2, 58 + (4 if i % 2 else 0)) for i in range(1, 8)] + [(72, 62)]
    out.append(path(poly_d(strip_pts(coil, 3)), '#fff2b0', .8))
    out.append(path(poly_d(strip_pts(coil, 1.6)), '#ff9a1a'))
    out.append(circle(64, 60, 10, art.fade('#ffffff', .8)))
    # glass reflections
    out.append(glass(art, glass_pts, '#fff6c0', hl=.65, dots=1.2))
    # screw base
    m = METAL
    for i, y in enumerate((94, 101, 108)):
        out.append(rect(48 - (i == 2) * -2, y, 32 - (i == 2) * 4, 7, 3.5, art.tube(m, 0, 0, 1, 0)))
        out.append(rect(49, y + 5, 30, 2, 1, m['deep'], .45))
    out.append(path(poly_d(rounded_pts([(52, 115), (76, 115), (70, 124), (58, 124)], 3)), art.lin([(0, '#5a5f68'), (1, '#1e2126')], 0, 0, 1, 0)))
    out.append(rect(46, 92, 36, 4, 2, art.tube(dict(m, base='#e2e6ec'), 0, 0, 1, 0)))
    return out


def phone(art):
    out = [contact_shadow(art, 68, 122, 30, 4, .25)]
    t = 'rotate(-8 64 64)'
    parts = []
    # the side of the body (thickness)
    parts.append(rect(36, 10, 60, 112, 14, art.lin([(0, '#5a606c'), (1, '#1e2228')], 0, 0, 1, 0)))
    parts.append(rect(33, 7, 60, 112, 14, art.lin([(0, '#8a929e'), (.15, '#e0e4ea'), (.5, '#5a606c'), (1, '#2a2e36')], 0, 0, 1, 1)))
    parts.append(rect(35.5, 9.5, 55, 107, 11.5, '#0c0e12'))
    screen = art.lin([(0, '#7ab8ff'), (.5, '#7a5af0'), (1, '#e85a9a')], 0, 0, .4, 1)
    parts.append(rect(37.5, 11.5, 51, 103, 9.5, screen))
    parts.append(rect(55, 15, 16, 4.5, 2.25, '#05060a'))
    # app icons
    cols = ['#ffffff', '#4cd964', '#ffcc00', '#ff6a5a', '#5ac8fa', '#ff9500', '#af52de', '#34c759', '#ff2d55', '#007aff',
            '#ffd60a', '#64d2ff']
    k = 0
    for r in range(4):
        for c in range(3):
            x, y = 42 + c * 15, 26 + r * 16
            col = cols[k % len(cols)]
            k += 1
            parts.append(rect(x, y, 11, 11, 3, art.lin([(0, lighter(col, .35)), (1, col)])))
    for c in range(3):
        parts.append(rect(42 + c * 15, 98, 11, 11, 3, art.lin([(0, '#ffffff', .7), (1, '#ffffff', .35)])))
    parts.append(rect(40, 95, 46, 17, 6, '#ffffff', .18))
    # glass reflection
    scr = [(37.5, 11.5), (88.5, 11.5), (88.5, 114.5), (37.5, 114.5)]
    parts.append(path(poly_d(clip([(37, 60), (89, 11), (89, 40), (37, 90)], scr)), WHITE, .12))
    parts.append(path(poly_d(clip([(37, 22), (52, 11), (60, 11), (37, 34)], scr)), WHITE, .2))
    parts.append(glass(art, rounded_pts([(33, 7), (93, 7), (93, 119), (33, 119)], 14), '#c8d0ff', hl=0, edge=.3, dots=.8))
    out.append(group(parts, t))
    return out


DRAW = {
    '1f34e': apple,
    '1f355': pizza,
    '1f354': burger,
    '2615': coffee,
    '1f382': cake,
    '26bd': soccer,
    '1f381': gift,
    '1f697': car,
    '1f680': rocket,
    '1f3e0': house,
    '1f4a1': bulb,
    '1f4f1': phone,
}
