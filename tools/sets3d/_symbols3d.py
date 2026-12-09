"""SavEmojis Color 3D — hearts, fire, stars, sky, gems, marks and flags of the sample."""

import math

from kit3d import *  # noqa: F401,F403


def red_heart(art):
    m = dict(hi='#ffb3b3', light='#ff5d68', base='#ec2340', shade='#c0122e', deep='#8a0a1f', bounce='#d6324a')
    return [heart3d(art, 64, 66, 57, m, gloss=True),
            spec(art, 92, 34, 9, 4.5, 32, .45)]


def flame_pts(scale=1.0, ox=64, oy=124):
    pts = [(64, 124), (40, 119), (24, 103), (19, 82), (24, 62), (33, 48), (36, 62), (44, 68), (42, 50), (48, 32),
           (60, 6), (68, 28), (75, 38), (80, 24), (86, 42), (98, 56), (107, 74), (108, 94), (99, 112), (86, 121)]
    return [(ox + (x - 64) * scale, oy + (y - 124) * scale) for x, y in pts]


def fire(art):
    outer = art.rad([(0, '#ff9a2a'), (.55, '#ff5a1c'), (.85, '#e2301a'), (1, '#b81a14')], cx=.5, cy=.78, r=.8)
    mid = art.lin([(0, '#ff6a1c'), (.5, '#ff9a24'), (1, '#ffc23a')])
    inner = art.lin([(0, '#ffc93a'), (.6, '#ffe46a'), (1, '#fff2b0')])
    pts_mid = [(64, 122), (44, 116), (34, 100), (35, 82), (42, 70), (48, 80), (54, 62), (62, 44), (68, 60),
               (74, 70), (80, 60), (88, 76), (94, 92), (90, 108), (80, 118)]
    pts_in = [(64, 121), (52, 116), (47, 104), (50, 90), (56, 80), (62, 70), (68, 82), (74, 92), (80, 100),
              (78, 112), (72, 118)]
    return [mark('flame1', path(smooth_d(flame_pts(), k=.9), outer)),
            mark('flame2', path(smooth_d(pts_mid, k=.9), mid)),
            mark('flame3', path(smooth_d(pts_in, k=.95), inner)),
            mark('flame3', ellipse(64, 110, 13, 9, art.fade('#ffffff', .6))),
            mark('flame1', glass(art, smooth_pts(flame_pts(), 6), '#ffd84a', hl=.4, rim=.6, edge=.5, dots=.8, hl_shift=(4, 14))),
            # a little hot spot of light on the left tongue (the flame is the light: no glossy highlight)
            mark('flame1', ellipse(30, 86, 4, 12, art.fade('#ffb84a', .55), rot=-10))]


def faceted_star(art, cx, cy, ro, ri, m, round_r=5, height=.55, rot=-90):
    """A five-pointed star with ten bevelled facets, lit from the top left."""
    tips = []
    for i in range(10):
        r = ro if i % 2 == 0 else ri
        tips.append(polar(cx, cy, r, rot + i * 36))
    # rounded outline (quadratic corners), sampled
    outline = []
    for i in range(10):
        p0, p1, p2 = tips[i - 1], tips[i], tips[(i + 1) % 10]
        rr = round_r if i % 2 == 0 else round_r * .6

        def toward(a, b, d):
            L = math.hypot(b[0] - a[0], b[1] - a[1])
            return a[0] + (b[0] - a[0]) * d / L, a[1] + (b[1] - a[1]) * d / L
        a, b = toward(p1, p0, rr), toward(p1, p2, rr)
        for k in range(7):
            t = k / 6
            outline.append(((1 - t) ** 2 * a[0] + 2 * (1 - t) * t * p1[0] + t * t * b[0],
                            (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * p1[1] + t * t * b[1]))
    base = art.ball(m, .4, .35, .75)
    out = [path(poly_d(outline), base)]
    light = (-.55, -.65, .55)
    for i in range(10):
        a0 = rot + i * 36
        a1 = a0 + 36
        # facet = centre + outline points whose angle is between a0 and a1
        def ang(p):
            return (math.degrees(math.atan2(p[1] - cy, p[0] - cx)) - a0) % 360
        seg = [p for p in outline if ang(p) <= 36]
        seg.sort(key=ang)
        e0, e1 = polar(cx, cy, 200, a0), polar(cx, cy, 200, a1)
        poly = [(cx, cy)] + seg
        # the facet normal: outward normal of the edge between its tip and its inner corner, tilted up
        p, q = tips[i], tips[(i + 1) % 10]
        ex, ey = q[0] - p[0], q[1] - p[1]
        L = math.hypot(ex, ey)
        nx, ny = ey / L, -ex / L
        if (p[0] + q[0]) / 2 - cx < 0 and nx > 0 or (nx * ((p[0] + q[0]) / 2 - cx) + ny * ((p[1] + q[1]) / 2 - cy)) < 0:
            nx, ny = -nx, -ny
        n3 = (nx * height, ny * height, 1)
        nl = math.sqrt(sum(v * v for v in n3))
        d = sum(a * b for a, b in zip(n3, light)) / nl
        if d > .62:
            fill = art.lin([(0, WHITE, .55), (1, WHITE, .1)], cx, cy, (p[0] + q[0]) / 2, (p[1] + q[1]) / 2, user=True)
        elif d > .45:
            fill = art.lin([(0, WHITE, .3), (1, WHITE, 0)], cx, cy, (p[0] + q[0]) / 2, (p[1] + q[1]) / 2, user=True)
        elif d > .3:
            fill = art.lin([(0, m['deep'], .05), (1, m['deep'], .25)], cx, cy, (p[0] + q[0]) / 2, (p[1] + q[1]) / 2, user=True)
        else:
            fill = art.lin([(0, m['deep'], .2), (1, m['deep'], .5)], cx, cy, (p[0] + q[0]) / 2, (p[1] + q[1]) / 2, user=True)
        out.append(path(poly_d(poly), fill))
    return out, outline


def star(art):
    m = dict(hi='#fff8c8', light='#ffe45a', base='#ffc81e', shade='#f59f0e', deep='#c87006', bounce='#f0a83a')
    parts, outline = faceted_star(art, 64, 68, 60, 27, m, 6)
    return parts + [glass(art, outline, '#fff27a', hl=.55, hl_shift=(0, 4))]


def check_button(art):
    green = dict(hi='#b8f5a8', light='#5fe07a', base='#2cbc52', shade='#1a9a42', deep='#0f7232', bounce='#1d8a3e')
    out = [rect(9, 13, 110, 110, 26, art.lin([(0, '#178a3a'), (1, '#0c5c26')])),           # the thickness (side)
           rect(9, 8, 110, 108, 26, art.lin([(0, green['light']), (.5, green['base']), (1, green['shade'])])),
           glass(art, rounded_pts([(9, 8), (119, 8), (119, 116), (9, 116)], 26), '#9af07a', hl=.6,
                 element=lambda f: rect(9, 8, 110, 108, 26, f))]
    # the check: a white raised stroke with its shadow
    a, b, c = (34, 64), (54, 84), (94, 40)
    for dx, dy, fill in ((2, 5, art.lin([(0, '#0b5a24', .45), (1, '#0b5a24', .2)])),):
        out += [path(capsule_d((a[0] + dx, a[1] + dy), (b[0] + dx, b[1] + dy), 8.5), fill),
                path(capsule_d((b[0] + dx, b[1] + dy), (c[0] + dx, c[1] + dy), 8.5), fill)]
    white = art.lin([(0, WHITE), (.7, '#f1f5f2'), (1, '#d6e4da')], 0, 36, 0, 92, user=True)
    out += [path(capsule_d(a, b, 8.5), white), path(capsule_d(b, c, 8.5), white)]
    return out


def cloud(art, puffs, tint='#dfe8f4'):
    m = dict(hi='#ffffff', light='#ffffff', base='#f6f9fd', shade=tint, deep=deeper(tint, .12), bounce=tint)
    return [circle(x, y, r, art.ball(m, .4, .3, .75)) for x, y, r in puffs]


def rainbow(art):
    cx, cy = 64, 98
    colors = ['#f2333f', '#ff8a1e', '#ffd21e', '#3cc35a', '#2f8ff0', '#7a4ee0']
    out = []
    ro = 58
    w = 8.2
    for i, c in enumerate(colors):
        r_out = ro - i * w
        r_in = r_out - w
        mid = (r_out + r_in) / 2
        g = art.rad([(0, deeper(c, .3)), (r_in / r_out, deeper(c, .25)), ((r_in + w * .35) / r_out, lighter(c, .35)),
                     ((r_in + w * .6) / r_out, c), (1, deeper(c, .2))], cx, cy, r_out, user=True)
        out += mark('band', [path(band_d(cx, cy, mid, w + .4, 180, 360), g)])
    arch = ellipse_pts(cx, cy, ro, ro, 40, a0=180, a1=360) + ellipse_pts(cx, cy, ro - 6 * w, ro - 6 * w, 40, a0=360, a1=180)
    out.append(glass(art, arch, '#ffffff', hl=.5, edge=0, dots=.8, hl_shift=(0, 8)))
    out += mark('cloud', cloud(art, [(18, 100, 11), (30, 94, 13), (42, 102, 10), (10, 108, 8), (24, 108, 11), (38, 109, 9)]))
    out += mark('cloud', cloud(art, [(110, 100, 11), (98, 94, 13), (86, 102, 10), (118, 108, 8), (104, 108, 11), (90, 109, 9)]))
    return out


def sun(art):
    out = mark('glow', [glow(art, 64, 64, 64, '#ffb020', .35)])
    for i in range(12):
        a = i * 30 - 90
        long = 58 if i % 2 == 0 else 51
        p0, p1, p2 = polar(64, 64, 34, a - 9), polar(64, 64, long, a), polar(64, 64, 34, a + 9)
        out += mark('rays', [path(smooth_d([p0, p1, p2], k=.25), art.lin([(0, '#ff9a1a'), (1, '#ffd23a')], *polar(64, 64, 34, a), *p1, user=True))],
                    x=64, y=64)
    m = dict(hi='#fffbe0', light='#ffe866', base='#ffc928', shade='#ff9f1a', deep='#f07a12', bounce='#ffa630')
    out += mark('sun', [circle(64, 64, 36, art.ball(m, .4, .35, .72)),
                        glass(art, circle_pts(64, 64, 36), '#fff07a', element=lambda f: circle(64, 64, 36, f))])
    return out


def gem(art):
    """A brilliant-cut diamond seen from the side: crown facets above the girdle, long pavilion facets below."""
    top_y, gird_y, culet = 24, 50, (64, 118)
    T = [36, 50, 64, 78, 92]
    G = [8, 24, 44, 64, 84, 104, 120]
    pal = ['#e8fbff', '#bdeeff', '#8fdcff', '#5cc3f5', '#38a2e6', '#1f7fcc', '#15609e']

    def facet(pts, tone, lighten=0.0):
        c0 = pal[max(0, min(6, tone))]
        c1 = pal[max(0, min(6, tone + 1))]
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        return path(poly_d(pts), art.lin([(0, lighter(c0, lighten)), (1, c1)], min(xs), min(ys), max(xs), max(ys), user=True))
    out = [contact_shadow(art, 64, 122, 26, 4, .18, '#1a4a7a')]
    # crown
    out.append(facet([(T[0], top_y), (T[-1], top_y), (G[-1], gird_y), (G[0], gird_y)], 2))
    crown = [
        ([(T[0], top_y), (G[1], gird_y), (G[0], gird_y)], 1),
        ([(T[0], top_y), (T[1], top_y), (G[1], gird_y)], 0),
        ([(T[1], top_y), (G[2], gird_y), (G[1], gird_y)], 2),
        ([(T[1], top_y), (T[2], top_y), (G[2], gird_y)], 1),
        ([(T[2], top_y), (G[3], gird_y), (G[2], gird_y)], 3),
        ([(T[2], top_y), (T[3], top_y), (G[4], gird_y), (G[3], gird_y)], 2),
        ([(T[3], top_y), (G[5], gird_y), (G[4], gird_y)], 4),
        ([(T[3], top_y), (T[4], top_y), (G[5], gird_y)], 3),
        ([(T[4], top_y), (G[6], gird_y), (G[5], gird_y)], 5),
    ]
    for pts, tone in crown:
        out.append(facet(pts, tone, .1))
    # pavilion: long facets to the culet, each split in two tones
    pav_tones = [2, 1, 3, 4, 5, 6]
    for i in range(6):
        a, b = (G[i], gird_y), (G[i + 1], gird_y)
        mid = ((a[0] + b[0]) / 2 * .55 + culet[0] * .45, gird_y + (culet[1] - gird_y) * .45)
        out.append(facet([a, mid, culet], pav_tones[i]))
        out.append(facet([mid, b, culet], min(6, pav_tones[i] + 1)))
        out.append(facet([a, b, mid], max(0, pav_tones[i] - 1), .15))
    # girdle edge and table
    out += crease(art, [(G[0] + 2, gird_y), (64, gird_y), (G[-1] - 2, gird_y)], 1.2, '#ffffff', .7, soft=False)
    # sparkles
    def sparkle(x, y, s):
        pts = []
        for i in range(8):
            r = s if i % 2 == 0 else s * .22
            pts.append(polar(x, y, r, i * 45 - 90))
        return path(poly_d(pts), WHITE, .95)
    outline = [(T[0], top_y), (T[-1], top_y), (G[-1], gird_y), culet, (G[0], gird_y)]
    out += [glass(art, outline, '#c8f6ff', hl=.45, edge=.4, dots=0, hl_shift=(0, -6)), sparkle(32, 36, 8)]
    return out


def flag_it(art):
    x0, x1, y0, y1 = 10, 118, 28, 100

    def wave(x):
        u = max(0, (x - x0) / (x1 - x0))
        return 7 * u ** .7 * math.sin(u * math.pi * 3 + .3) + 3 * u

    def slope(x):
        return (wave(x + .5) - wave(x - .5))

    def band(xa, xb):
        n = 18
        top = [(xa + (xb - xa) * i / n, y0 + wave(xa + (xb - xa) * i / n)) for i in range(n + 1)]
        bot = [(x, y + (y1 - y0) - (x - x0) * .04) for x, y in top[::-1]]
        return top + bot
    out = [path(poly_d([(x + 2, y + 4) for x, y in band(x0, x1)]), art.fade('#000000', .0))]
    cols = [('#1fa356', '#0d7a3c'), ('#ffffff', '#e4e6e0'), ('#e8354a', '#b51c30')]
    w = (x1 - x0) / 3
    for i, (c0, c1) in enumerate(cols):
        out.append(path(poly_d(band(x0 + i * w - (.3 if i else 0), x0 + (i + 1) * w + (.3 if i < 2 else 0))),
                        art.lin([(0, c0), (1, c1)], 0, y0, 0, y1 + 10, user=True)))
    # the folds of the cloth: light where it faces the top left, shade where it turns away
    hi, lo = [], []
    for k in range(25):
        x = x0 + (x1 - x0) * k / 24
        s = slope(x)
        hi.append((k / 24, WHITE, min(.6, max(0, -s) * .9)))
        lo.append((k / 24, '#000000', min(.45, max(0, s) * .7)))
    shape = band(x0, x1)
    out.append(path(poly_d(shape), art.lin(hi, x0, 0, x1, 0, user=True)))
    out.append(path(poly_d(shape), art.lin(lo, x0, 0, x1, 0, user=True)))
    out.append(path(poly_d(shape), art.lin([(0, WHITE, .25), (.4, WHITE, 0), (1, '#000000', .12)], 0, y0, 0, y1, user=True)))
    out.append(glass(art, shape, '#ffffff', hl=.12, rim=.3, edge=0, dots=0))
    return mark('cloth', out, x0=x0, W=x1 - x0, amp=7, waves=3, phase=.3)


DRAW = {
    '2764': red_heart,
    '1f525': fire,
    '2b50': star,
    '2705': check_button,
    '1f308': rainbow,
    '2600': sun,
    '1f48e': gem,
    '1f1ee-1f1f9': flag_it,
}
