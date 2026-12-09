"""SavEmojis Color 3D (style B) — geography: the three globes (the real continents projected on a sphere), the globe
with meridians, the folded world map, the map of Japan, the compass, the mountains, the landslide, the volcano."""

from sets3d._travel_k import *  # noqa: F401,F403

# rough outlines of the land, (longitude, latitude)
LAND = {
    'africa': [(-17, 21), (-16, 12), (-8, 5), (5, 5), (9, 4), (10, -2), (13, -12), (12, -18), (15, -27), (19, -35), (26, -34),
               (33, -27), (36, -20), (40, -15), (40, -10), (39, -5), (43, 0), (51, 11), (43, 12), (38, 18), (33, 28), (32, 31),
               (20, 32), (10, 37), (-6, 36), (-10, 30)],
    'eurasia': [(-10, 36), (-9, 43), (-2, 44), (-5, 48), (2, 51), (8, 54), (9, 57), (5, 62), (15, 69), (28, 71), (45, 68),
                (60, 70), (80, 73), (100, 77), (120, 73), (140, 72), (160, 70), (178, 67), (170, 60), (160, 58), (156, 51),
                (140, 55), (135, 48), (130, 42), (122, 40), (121, 31), (118, 24), (108, 21), (105, 10), (100, 13), (100, 3),
                (104, 1), (98, 8), (95, 16), (91, 22), (80, 15), (77, 8), (72, 20), (67, 24), (57, 25), (52, 27), (48, 30),
                (50, 25), (56, 24), (59, 22), (52, 16), (44, 12), (42, 16), (35, 28), (34, 32), (36, 36), (28, 41), (26, 38),
                (22, 37), (16, 38), (12, 44), (8, 44), (3, 43), (-1, 37)],
    'australia': [(113, -22), (114, -34), (123, -34), (131, -31), (138, -35), (146, -39), (150, -37), (153, -28), (153, -25),
                  (146, -19), (142, -11), (136, -12), (130, -12), (122, -17)],
    'namerica': [(-168, 66), (-162, 70), (-140, 70), (-125, 70), (-95, 72), (-80, 73), (-62, 67), (-56, 52), (-66, 45),
                 (-70, 42), (-76, 35), (-81, 31), (-80, 25), (-82, 28), (-90, 30), (-97, 26), (-97, 22), (-92, 18), (-87, 21),
                 (-88, 16), (-83, 10), (-79, 9), (-82, 8), (-86, 12), (-92, 15), (-105, 20), (-110, 24), (-112, 30), (-117, 33),
                 (-124, 40), (-124, 48), (-130, 55), (-140, 60), (-152, 58), (-165, 60)],
    'greenland': [(-55, 60), (-45, 60), (-20, 70), (-20, 82), (-60, 82), (-70, 77), (-55, 70)],
    'samerica': [(-80, 9), (-72, 12), (-62, 11), (-52, 5), (-35, -6), (-39, -14), (-41, -23), (-48, -28), (-58, -38), (-65, -41),
                 (-68, -52), (-75, -50), (-73, -40), (-71, -30), (-70, -18), (-76, -14), (-81, -6), (-80, 0), (-77, 8)],
    'madagascar': [(44, -25), (47, -25), (50, -15), (49, -12), (44, -17)],
    'uk': [(-5, 50), (1, 51), (2, 53), (-3, 56), (-6, 58), (-5, 55), (-3, 54), (-5, 52)],
    'newguinea': [(131, -1), (141, -3), (150, -10), (143, -9), (138, -8), (132, -4)],
    'borneo': [(109, 1), (117, 7), (119, 1), (116, -4), (110, -3)],
    'sumatra': [(95, 5), (106, -6), (102, -4), (97, 2)],
    'japan': [(130, 31), (131, 34), (135, 35), (140, 38), (141, 42), (145, 44), (142, 45), (140, 41), (139, 36), (135, 34)],
}


def densify(poly, step=3.0):
    out = []
    for i in range(len(poly)):
        a, b = poly[i], poly[(i + 1) % len(poly)]
        n = max(1, int(max(abs(b[0] - a[0]), abs(b[1] - a[1])) / step))
        for k in range(n):
            out.append((a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n))
    return out


def ortho(lon, lat, lon0, lat0):
    lo, la, lo0, la0 = map(math.radians, (lon, lat, lon0, lat0))
    x = math.cos(la) * math.sin(lo - lo0)
    y = math.cos(la0) * math.sin(la) - math.sin(la0) * math.cos(la) * math.cos(lo - lo0)
    c = math.sin(la0) * math.sin(la) + math.cos(la0) * math.cos(la) * math.cos(lo - lo0)
    if c < 0:                      # behind: pushed onto the limb
        L = math.hypot(x, y) or 1
        x, y = x / L, y / L
    return x, y, c


OCEAN = dict(hi='#cfeeff', light='#6cc4f5', base='#2a8ee0', shade='#1a64b8', deep='#0e3e80', bounce='#1a5ab0')
LANDC = dict(hi='#d8f5a8', light='#8ad45a', base='#4cb04a', shade='#2e8a3a', deep='#1a5a28', bounce='#2a7a34')


def globe(art, lon0, lat0=18, cx=64, cy=64, r=56):
    out = [circle(cx + 2, cy + 4, r, art.fade('#0a2a5a', .22, .85))]
    out.append(circle(cx, cy, r, art.ball(OCEAN, .4, .34, .75)))
    land = art.lin([(0, LANDC['light']), (.5, LANDC['base']), (1, LANDC['shade'])], cx - r, cy - r, cx + r, cy + r, user=True)
    for name, poly in LAND.items():
        pts = [ortho(lon, lat, lon0, lat0) for lon, lat in densify(poly)]
        if all(c < 0 for _, _, c in pts):
            continue
        if sum(1 for *_, c in pts if c > 0) < 3:
            continue
        P = [(cx + x * r, cy - y * r) for x, y, c in pts]
        out.append(path(poly_d(P), land))
        if name in ('africa', 'australia'):
            # the dry interior in a sandy tone
            core = [(lon * .8 + (sum(p[0] for p in poly) / len(poly)) * .2, lat * .8 + (sum(p[1] for p in poly) / len(poly)) * .2)
                    for lon, lat in poly]
    # the sphere's shading over everything (the land turns into the shade with the ocean), a cool rim
    out.append(circle(cx, cy, r, art.rad([(0, '#ffffff', .25), (.4, '#ffffff', 0), (.75, '#0a2a5a', .1), (1, '#0a2a5a', .5)], .38, .32, .75)))
    out.append(glass(art, circle_pts(cx, cy, r), '#9fdcff', element=lambda f: circle(cx, cy, r, f), hl=.55, dots=1))
    return out


def globe_meridians(art):
    """🌐 a globe with meridians: a blue glass sphere crossed by lighter meridians and parallels."""
    cx, cy, r = 64, 64, 56
    out = [circle(cx + 2, cy + 4, r, art.fade('#0a2a5a', .22, .85))]
    out.append(circle(cx, cy, r, art.ball(OCEAN, .4, .34, .75)))
    line = '#d8f2ff'
    d = ''
    for k in (.5, .87):
        rx = r * k
        d += f'M{num(cx - rx)} {cy}a{num(rx)} {r} 0 1 0 {num(2 * rx)} 0a{num(rx)} {r} 0 1 0 {num(-2 * rx)} 0Z'
        d += f'M{num(cx - rx + 2.4)} {cy}a{num(rx - 2.4)} {r - 2.4} 0 1 1 {num(2 * (rx - 2.4))} 0a{num(rx - 2.4)} {r - 2.4} 0 1 1 {num(-2 * (rx - 2.4))} 0Z'
    out.append(path(d, line, .75, evenodd=True))
    out.append(rect(cx - 1.3, cy - r, 2.6, 2 * r, 1, line, .75))
    disc = circle_pts(cx, cy, r, 64)
    for yy in (-30, 0, 30):
        y = cy + yy
        h = math.sqrt(r * r - yy * yy)
        out.append(rect(cx - h, y - 1.3, 2 * h, 2.6, 1.3, line, .75))
    out.append(circle(cx, cy, r, art.rad([(0, '#ffffff', .2), (.4, '#ffffff', 0), (.75, '#0a2a5a', .08), (1, '#0a2a5a', .45)], .38, .32, .75)))
    out.append(glass(art, disc, '#9fdcff', element=lambda f: circle(cx, cy, r, f), hl=.55, dots=1))
    return out


def world_map(art):
    """🗺️ a world map folded in four like a leaflet: the panels zig-zag (lit and shaded in turn), the sea in pale
    blue, the continents in green."""
    out = [contact_shadow(art, 64, 116, 56, 6, .25)]
    x0, x1 = 8, 120
    tops = [26, 18, 26, 18, 26]
    bots = [104, 112, 104, 112, 104]
    n = 4

    def to_xy(u, v):
        i = min(n - 1, int(u * n))
        t = u * n - i
        xa = x0 + (x1 - x0) * u
        top = tops[i] + (tops[i + 1] - tops[i]) * t
        bot = bots[i] + (bots[i + 1] - bots[i]) * t
        return xa, top + (bot - top) * v
    for i in range(n):
        u0, u1 = i / n, (i + 1) / n
        pane = [to_xy(u0, 0), to_xy(u1 - 1e-6, 0), to_xy(u1 - 1e-6, 1), to_xy(u0, 1)]
        light = i % 2 == 0
        out.append(path(poly_d(pane), art.lin([(0, '#e8f6ff' if light else '#c4e2f4'), (1, '#b8dcf2' if light else '#94c4e4')], 0, 0, 1, 1)))
    land = art.lin([(0, '#9ade6a'), (1, '#3a9a3a')], 0, 0, 1, 1)
    for name, poly in LAND.items():
        if name == 'japan':
            continue
        P = []
        for lon, lat in densify(poly, 4):
            u = (lon + 170) / 340
            v = (78 - lat) / 140
            P.append(to_xy(min(.999, max(0, u)), min(1, max(0, v))))
        out.append(path(poly_d(P), land))
    for i in range(n):
        u0, u1 = i / n, (i + 1) / n
        pane = [to_xy(u0, 0), to_xy(u1 - 1e-6, 0), to_xy(u1 - 1e-6, 1), to_xy(u0, 1)]
        if i % 2 == 1:
            out.append(path(poly_d(pane), '#1a3a5a', .16))
        else:
            out.append(path(poly_d(pane), art.lin([(0, '#ffffff', .25), (1, '#ffffff', 0)], 0, 0, 1, 0)))
    # a red dotted route
    for u, v in ((.24, .3), (.3, .36), (.36, .4), (.42, .4), (.48, .36)):
        x, y = to_xy(u, v)
        out.append(circle(x, y, 1.6, '#e8303a'))
    return out


def map_japan(art):
    """🗾 the map of Japan: the islands (Hokkaido, Honshu, Shikoku, Kyushu) in green, raised a little over a blue
    sea tile."""
    pts, sea_ = tile(art, ['#7ad0f8', '#3aa0e8', '#1f78c8'], None)
    out = [sea_]
    isl = {
        'hokkaido': [(140, 41.5), (141, 43), (141.5, 45.4), (143, 44.3), (145.5, 43.3), (143.5, 42), (141, 42.3)],
        'honshu': [(130.9, 34), (132, 35.4), (135, 35.6), (136, 36), (137.5, 37.4), (139, 38), (140, 40), (140, 41.3), (141.5, 40.5),
                   (142, 39), (141, 38), (140.8, 36), (140.8, 35.3), (139.8, 35), (139, 34.9), (137, 34.6), (136.8, 34.3),
                   (135.8, 33.5), (135, 34.3), (133, 34.2), (131.5, 33.9)],
        'kyushu': [(129.7, 33.5), (131, 33.9), (131.8, 32.5), (131.3, 31.4), (130.6, 31.1), (130.2, 32.3), (129.8, 32.8)],
        'shikoku': [(132.5, 33.2), (133.5, 34.2), (134.6, 34.2), (134.7, 33.8), (133.7, 33.4), (132.9, 32.8)],
    }
    k = 6.6

    def P(lon, lat):
        return 14 + (lon - 129.5) * k * .85, 118 - (lat - 30.8) * k
    land = art.lin([(0, '#b8f08a'), (.5, '#5cc04a'), (1, '#2e8a3a')], 0, 0, 1, 1)
    for name, poly in isl.items():
        pp = smooth_pts([P(*q) for q in poly], 4)
        out.append(path(poly_d([(x + 1.5, y + 3) for x, y in pp]), '#0a3a6a', .3))
        out.append(path(poly_d(pp), land))
        out.append(glass(art, pp, '#d8ffb0', hl=.35, dots=0, edge=.2))
    out += tile_coat(art, pts)
    return out


def compass(art):
    """🧭 a compass: the brass case with its ring and loop, the white dial with the cardinal points, the red-and-white
    needle under the glass."""
    cx, cy, R = 64, 68, 52
    out = [contact_shadow(art, 66, 122, 46, 5, .25)]
    out.append(path(f'M56 16a8 8 0 1 1 16 0h-4a4 4 0 1 0 -8 0Z', art.lin([(0, '#fff2a0'), (1, '#a86e08')])))
    out.append(circle(cx, cy, R, art.ball(GOLD, .36, .3, .78)))
    out.append(circle(cx, cy, R * .84, art.rad([(0, '#ffffff'), (.8, '#f6f4ee'), (.95, '#d8d2c4'), (1, '#b8b0a0')], .55, .58, .6)))
    r = R * .84
    for i in range(16):
        a = i * 22.5 - 90
        p0, p1 = polar(cx, cy, r * .94, a), polar(cx, cy, r * (.8 if i % 4 == 0 else .87), a)
        out.append(path(capsule_d(p0, p1, r * (.035 if i % 4 == 0 else .02)), '#3a4560'))
    # the compass rose: a faint four-pointed star
    rose = []
    for i in range(8):
        rose.append(polar(cx, cy, r * (.62 if i % 2 == 0 else .16), i * 45 - 90))
    out.append(path(poly_d(rose), '#c8c0b0', .55))
    # the needle, turned a little
    a = -20
    n = [polar(cx, cy, r * .82, a - 90), polar(cx, cy, r * .2, a), polar(cx, cy, r * .82, a + 90), polar(cx, cy, r * .2, a + 180)]
    out.append(path(poly_d([n[0], n[1], (cx, cy), n[3]]), art.lin([(0, '#ff6a5e'), (1, '#b01826')], 0, 0, 1, 0)))
    out.append(path(poly_d([n[2], n[1], (cx, cy), n[3]]), art.lin([(0, '#ffffff'), (1, '#b8c0cc')], 0, 0, 1, 0)))
    out.append(circle(cx, cy, 4, art.ball(GOLD)))
    out.append(path(poly_d(clip(ellipse_pts(cx - r * .32, cy - r * .5, r * .55, r * .26, 30, -30), circle_pts(cx, cy, r * .96))),
                    art.lin([(0, WHITE, .45), (1, WHITE, 0)], 0, 0, 1, 1)))
    return out


# ---------------------------------------------------------------- mountains

ROCK_BLUE = dict(hi='#d8e2f0', light='#a8b8d0', base='#7a8cac', shade='#56688a', deep='#36466a', bounce='#5a6c90')
ROCK_BROWN = dict(hi='#e8d0b0', light='#c8a07a', base='#a07850', shade='#7a5634', deep='#4e341c', bounce='#8a6440')


def mountain_shape(art, peaks, m, snow=None, base_y=112, green=False):
    """A mountain as ONE solid: the silhouette through the peaks, the lit faces left of each ridge line and the
    shaded faces right of it as tone steps; snow caps with a jagged lower edge."""
    out = []
    sil = [(peaks[0][0] - 30, base_y)] + [p for p in peaks] + [(peaks[-1][0] + 30, base_y)]
    sil = [(4, base_y)]
    for i, (x, y) in enumerate(peaks):
        sil.append((x, y))
        if i < len(peaks) - 1:
            nx, ny = peaks[i + 1]
            sil.append(((x + nx) / 2, max(y, ny) + (base_y - max(y, ny)) * .35))
    sil.append((124, base_y))
    out.append(path(poly_d(sil), art.lin([(0, m['light']), (.5, m['base']), (1, m['shade'])], 0, 0, 1, 0)))
    for x, y in peaks:
        # the shaded face: from the peak down to the right along the silhouette, back up along a ridge line
        ridge = [(x, y), (x + 4, y + (base_y - y) * .4), (x - 2, base_y)]
        right = [p for p in sil if p[0] > x and p[0] <= x + (base_y - y) * 1.1]
        face = [(x, y)] + right[:1] + [(min(124, x + (base_y - y) * .9), base_y), (x - 2, base_y), (x + 4, y + (base_y - y) * .45)]
        out.append(path(poly_d(face), m['deep'], .32))
        out.append(path(poly_d([(x, y), (x - (base_y - y) * .3, y + (base_y - y) * .5), (x - 2, y + (base_y - y) * .6)]), '#ffffff', .18))
        if snow:
            h = (base_y - y) * snow
            cap = [(x, y - .5), (x + h * .62, y + h * .9), (x + h * .36, y + h * .78), (x + h * .2, y + h * 1.05), (x, y + h * .8),
                   (x - h * .22, y + h * 1.0), (x - h * .4, y + h * .74), (x - h * .62, y + h * .9)]
            out.append(path(poly_d(rounded_pts(cap, 1.2, 2)), art.lin([(0, '#ffffff'), (.6, '#f0f6fc'), (1, '#c8d8ec')], 0, 0, 1, 1)))
            out.append(path(poly_d([(x, y), (x + h * .62, y + h * .9), (x + h * .36, y + h * .78), (x + h * .2, y + h * 1.05), (x + 2, y + h * .5)]),
                            '#9ab0d0', .4))
    if green:
        out.append(path(poly_d(clip(sil, [(0, base_y - 22), (128, base_y - 22), (128, 130), (0, 130)])),
                        art.lin([(0, '#6ac04a', 0), (.35, '#5cb53a', .9), (1, '#3a8a2a')], 0, base_y - 22, 0, base_y, user=True)))
    out.append(glass(art, sil, '#ffffff', hl=.3, dots=0, edge=.2))
    return out


def snow_mountain(art):
    """🏔️ a snow-capped mountain: two blue-grey rocky peaks, the big one in front, with white snow caps."""
    out = [contact_shadow(art, 64, 114, 60, 5, .25)]
    out += mountain_shape(art, [(40, 40), (82, 14)], ROCK_BLUE, snow=.52)
    return out


def mountain(art):
    """⛰️ a mountain: two rocky brown peaks without snow, each cut into clear faces (a lit face on the left, a shaded
    face on the right, a ridge between), on a clean green foot."""
    out = [contact_shadow(art, 64, 116, 50, 4, .25)]

    def peak(apex, bl, br, kink, rb, lit, shade, top):
        out.append(path(poly_d(rounded_pts([bl, apex, kink, rb], [2, 1, 2, 2], 2)), art.lin([(0, lit[0]), (1, lit[1])], 0, apex[1], 0, bl[1], user=True)))
        out.append(path(poly_d(rounded_pts([apex, br, rb, kink], [1, 2, 2, 2], 2)), art.lin([(0, shade[0]), (1, shade[1])], 0, apex[1], 0, br[1], user=True)))
        ax, ay = apex
        out.append(path(poly_d([apex, (ax - (ax - bl[0]) * .3, ay + (bl[1] - ay) * .34), kink]), top, .85))
        out.append(path(poly_d([(kink[0] - 8, kink[1] + 14), kink, (kink[0] + 1, kink[1] + 22)]), shade[1], .35))
    peak((44, 32), (9, 106), (84, 106), (50, 62), (56, 106), ('#c09a74', '#9a7450'), ('#7e5a3c', '#5e4028'), '#d8b894')
    peak((86, 20), (38, 110), (119, 110), (93, 56), (99, 110), ('#c8a27a', '#a27a54'), ('#7a5638', '#563a22'), '#e2c29c')
    foot = smooth_pts([(7, 98), (22, 92.5), (42, 98), (64, 93), (90, 99), (112, 93), (121, 96)], 4, closed=False) + [(121, 111), (7, 111)]
    out.append(path(poly_d(rounded_pts(foot, 4, 3)), art.lin([(0, '#8ad45a'), (.6, '#5cb53a'), (1, '#3a8a2a')], 0, 92, 0, 112, user=True)))
    out.append(path(poly_d(strip_pts(smooth_pts([(10, 98), (22, 93.5), (42, 99), (64, 94), (90, 100), (112, 94), (118, 96)], 3, closed=False), 1.6)), '#b8f08a', .6))
    return out


def landslide(art):
    """🛘 a landslide: a steep brown hillside whose slope has given way: a ragged scar of exposed earth, angular
    stones tumbling down to the right in a cloud of dust."""
    out = []
    hill = smooth_pts([(4, 116), (4, 30), (20, 22), (40, 30), (60, 60), (84, 92), (110, 112), (124, 116)], 5)
    out.append(path(poly_d(hill), art.lin([(0, '#7ac04a'), (.2, '#a07850'), (1, '#6a4a2a')], 0, 20, 0, 116, user=True)))
    out.append(path(poly_d(clip(hill, [(0, 0), (128, 0), (128, 40), (0, 40)])), art.lin([(0, '#8ad45a'), (1, '#4c9a3a')])))
    scar = [(28, 34), (37, 32), (43, 38), (50, 44), (55, 52), (61, 57), (65, 66), (72, 71), (76, 80), (83, 86), (88, 96),
            (80, 94), (73, 97), (67, 90), (60, 86), (56, 77), (50, 70), (46, 61), (39, 55), (36, 45)]
    out.append(path(poly_d(scar), art.lin([(0, '#7a5230'), (.5, '#5e3c1e'), (1, '#4a2e14')], 0, 0, 1, 1)))
    out.append(path(poly_d([(36, 36), (42, 40), (48, 47), (52, 55), (46, 50), (40, 44)]), '#c8a070', .55))
    for x, y in ((70, 74), (80, 90), (58, 64)):
        out.append(path(poly_d([(x, y), (x + 4, y + 1), (x + 2, y + 4)]), '#3a2410', .5))
    for (x, y, r), sd in (((78, 66, 9), 1), ((97, 84, 11), 2), ((64, 87, 7), 3), ((108, 101, 8), 4), ((87, 104, 6), 5), ((58, 51, 5), 6)):
        out += facet_stone(art, x, y, r, sd)
    for x, y, r in ((100, 70, 10), (114, 84, 8), (84, 52, 7)):
        out.append(circle(x, y, r, art.rad([(0, '#d8c4a8', .7), (.7, '#c8b090', .5), (1, '#c8b090', 0)])))
    out.append(glass(art, hill, '#ffffff', hl=.25, dots=0, edge=.15))
    return out


def volcano(art):
    """🌋 a volcano erupting: the brown cone with its crater, red-hot lava pouring down from the top, a dark plume
    of smoke and glowing sparks above."""
    out = [contact_shadow(art, 64, 116, 60, 5, .25)]
    for x, y, r, c in ((52, 25, 12, '#8a8a92'), (70, 18, 14, '#9a9aa2'), (87, 27, 10, '#7a7a82'), (64, 32, 10, '#a0a0a8')):
        out.append(circle(x, y, r, art.rad([(0, lighter(c, .3)), (.7, c), (1, deeper(c, .2), 0)], .4, .35, .65)))
    out.append(glow(art, 64, 44, 26, '#ff6a1a', .5))
    cone = [(4, 114), (46, 46), (54, 42), (74, 42), (82, 46), (124, 114)]
    cone = rounded_pts(cone, [2, 6, 3, 3, 6, 2], 4)
    out.append(path(poly_d(cone), art.lin([(0, ROCK_BROWN['light']), (.45, ROCK_BROWN['base']), (1, ROCK_BROWN['deep'])], 0, 0, 1, 0)))
    out.append(path(poly_d([(64, 44), (124, 114), (70, 114)]), ROCK_BROWN['deep'], .25))
    out.append(ellipse(64, 44, 13, 4, art.lin([(0, '#ffb04a'), (1, '#e8401a')])))
    lava = art.lin([(0, '#fff2a0'), (.3, '#ffb02a'), (.7, '#ff5a1a'), (1, '#c81a10')], 0, 40, 0, 110, user=True)
    for pts in ([(56, 44), (62, 44), (58, 62), (52, 80), (44, 96), (38, 100), (42, 84), (48, 64)],
                [(66, 44), (72, 44), (76, 60), (86, 78), (92, 92), (84, 88), (76, 72), (68, 58)]):
        out.append(path(smooth_d(pts, k=.7), lava))
    for x, y in ((54, 30), (74, 28), (64, 22), (80, 36), (46, 36)):
        out.append(circle(x, y, 2, '#ffd23a'))
    out.append(glass(art, cone, '#ffc090', hl=.3, dots=0, edge=.15))
    return out


DRAW = {
    '1f30d': lambda art: globe(art, 18, 18),
    '1f30e': lambda art: globe(art, -80, 12),
    '1f30f': lambda art: globe(art, 118, 0),
    '1f310': globe_meridians,
    '1f5fa': world_map,
    '1f5fe': map_japan,
    '1f9ed': compass,
    '1f3d4': snow_mountain,
    '26f0': mountain,
    '1f6d8': landslide,
    '1f30b': volcano,
}
