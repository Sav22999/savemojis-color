"""SavEmojis Color 3D (style B) — scenes: Mount Fuji, camping, beach, desert, desert island, national park, foggy,
night with stars, cityscape, sunrise over mountains, sunrise, cityscape at dusk, sunset, bridge at night. The
scenes in a frame use the rounded tile of the set (a sky gradient, a soft glass coat)."""

from sets3d._travel_k import *  # noqa: F401,F403
from sets3d._travel_buildings import tower_block, grid, side_grid, paving

SKY_DAY = ['#5ab4f5', '#a8dcff', '#e4f4ff']


def hills(art, pts_list, colors, tile_pts, y0, y1):
    out = []
    for pts, (c0, c1) in zip(pts_list, colors):
        out.append(path(poly_d(clip(smooth_pts(pts, 5), tile_pts)), art.lin([(0, c0), (1, c1)], 0, y0, 0, y1, user=True)))
    return out


def pine(art, x, y, h, dark=False):
    """A fir tree: a tall cone of stacked boughs (one solid with soft tier shading) on a short trunk."""
    c = ('#2a6a3a', '#123a20') if dark else ('#5cbf5a', '#1f7a3a')
    w = h * .34
    pts = [(x, y - h)]
    for k in range(3):
        t = (k + 1) / 3
        pts += [(x + w * t * 1.05, y - h + h * t * .9), (x + w * t * .55, y - h + h * t * .9 - h * .06)]
    pts = pts[:-1] + [(x, y - h * .08)]
    left = [(2 * x - px, py) for px, py in pts[1:-1][::-1]]
    sil = pts + left
    out = [rect(x - 1.6, y - h * .12, 3.2, h * .14, .6, '#6a4424')]
    out.append(path(poly_d(sil), art.lin([(0, c[0]), (1, c[1])], x - w, 0, x + w, 0, user=True)))
    return out


def sky_tile(art, stops):
    return tile(art, stops, None)


def city_silhouette(art, tile_pts, y_base, color, lit=None, seed=0, dy=0, k=1.0):
    """A row of city buildings as flat dark shapes against the sky (towers of different heights, a few spires),
    with some windows lit."""
    out = []
    blocks0 = [(4, 22, 70), (20, 34, 52), (32, 46, 78), (44, 60, 40), (58, 70, 62), (68, 84, 30), (82, 94, 56), (92, 108, 46),
              (106, 124, 66)]
    blocks = [(x0, x1, 124 - (124 - top) * k + dy) for x0, x1, top in blocks0]
    for x0, x1, top in blocks:
        out.append(path(poly_d(clip([(x0, top), (x1, top), (x1, y_base + 30), (x0, y_base + 30)], tile_pts)), color))
    out.append(path(poly_d(clip([(74, blocks[5][2]), (76, blocks[5][2] - 16 * k), (78, blocks[5][2])], tile_pts)), color))
    if lit:
        k = seed
        for x0, x1, top in blocks:
            for yy in range(int(top) + 5, 118, 8):
                for xx in range(int(x0) + 3, int(x1) - 3, 5):
                    k = (k * 37 + 11) % 97
                    if k % 3 == 0:
                        out.append(rect(xx, yy, 2.4, 3, .4, lit, .9))
    return out


# ---------------------------------------------------------------- mountains and nature

def mount_fuji(art):
    """🗻 Mount Fuji: the wide symmetrical cone in blue-violet under a clear sky, its top white with snow running down
    in streaks, a calm lake at its foot."""
    pts, sky = sky_tile(art, ['#6ab8f5', '#b8e0ff', '#f0f8ff'])
    out = [sky]
    cone = smooth_pts([(-10, 104), (30, 74), (52, 40), (58, 30), (70, 30), (76, 40), (98, 74), (138, 104)], 5)
    out.append(path(poly_d(clip(cone, pts)), art.lin([(0, '#8a9ad8'), (.45, '#5a6ab8'), (1, '#3a4890')], 10, 0, 118, 0, user=True)))
    out.append(path(poly_d(clip([(64, 30), (76, 40), (98, 74), (138, 104), (64, 104)], pts)), '#1a2050', .18))
    snow = [(52, 40), (58, 30), (70, 30), (76, 40), (82, 52), (76, 49), (72, 58), (67, 48), (62, 58), (57, 47), (51, 54), (47, 49)]
    out.append(path(smooth_d(snow, k=.5), art.lin([(0, '#ffffff'), (.7, '#eef4ff'), (1, '#c8d4f0')], 0, 0, 1, 1)))
    out.append(path(poly_d(clip([(0, 100), (128, 100), (128, 128), (0, 128)], pts)), art.lin([(0, '#7ad0f8'), (1, '#2f8ad8')], 0, 100, 0, 124, user=True)))
    out.append(path(poly_d(clip(smooth_pts([(0, 104), (30, 98), (60, 106), (96, 98), (128, 104), (128, 108), (0, 108)], 4), pts)), '#3a8a3a'))
    out += tile_coat(art, pts)
    return out


def camping(art):
    """🏕️ camping: an orange tent glowing under a deep evening sky with the moon and stars, dark fir trees around,
    a little campfire."""
    pts, sky = sky_tile(art, ['#1a2a5a', '#2a4a8a', '#6a7ab8'])
    out = [sky]
    out += stars_bg([(20, 18, 2.6), (44, 30, 1.8), (100, 22, 2), (80, 14, 1.6), (112, 44, 1.6)])
    out.append(circle(98, 26, 9, art.ball(dict(hi='#fffbe6', light='#fff0b8', base='#f6dc8a', shade='#e2bb5e', deep='#c4973a', bounce='#d8ae52'))))
    out.append(path(poly_d(clip([(0, 92), (128, 88), (128, 128), (0, 128)], pts)), art.lin([(0, '#2a6a3a'), (1, '#123a20')], 0, 88, 0, 124, user=True)))
    for x, y, h in ((14, 96, 46), (28, 92, 36), (112, 94, 48), (100, 92, 34)):
        out += pine(art, x, y, h, dark=True)
    o = dict(hi='#ffe0a8', light='#ffb24a', base='#ff8a1e', shade='#e0660e', deep='#a8440a', bounce='#e8701a')
    out.append(path(poly_d([(62, 56), (92, 50), (104, 96), (80, 104)]), art.lin([(0, o['base']), (1, o['deep'])], 0, 0, 1, 1)))
    out.append(path(poly_d([(38, 104), (62, 56), (82, 104)]), art.lin([(0, o['hi']), (.5, o['light']), (1, o['base'])], 0, 0, 1, 1)))
    out.append(path(poly_d([(54, 104), (62, 76), (70, 104)]), art.lin([(0, '#ffe066'), (1, '#ff9a1a')])))
    out.append(glow(art, 30, 108, 12, '#ffb02a', .6))
    out.append(path(smooth_d([(26, 110), (28, 102), (30, 96), (33, 103), (34, 110)], k=.7), art.lin([(0, '#fff2a0'), (1, '#ff6a1a')])))
    out += tile_coat(art, pts)
    return out


def beach(art):
    """🏖️ a beach with an umbrella: blue sky, the sea with a white line of surf, the golden sand, a striped parasol
    planted in it."""
    from sets3d._travel_weather import canopy
    pts, sky = sky_tile(art, SKY_DAY)
    out = [sky]
    out.append(path(poly_d(clip([(0, 56), (128, 56), (128, 84), (0, 84)], pts)), art.lin([(0, '#2a8ee0'), (1, '#5ad0f0')], 0, 56, 0, 84, user=True)))
    sand = clip(smooth_pts([(0, 84), (40, 78), (90, 82), (128, 76), (128, 130), (0, 130)], 5), pts)
    out.append(path(poly_d(sand), art.lin([(0, '#fff0c0'), (.5, '#f4d690'), (1, '#e0b868')], 0, 76, 0, 124, user=True)))
    out.append(path(poly_d(clip(strip_pts(smooth_pts([(0, 84), (40, 78), (90, 82), (128, 76)], 5, closed=False), 3), pts)), '#ffffff', .85))
    red = dict(hi='#ffb0a8', light='#ff6a5e', base='#ec3a3a', shade='#c0202a', deep='#86101c', bounce='#c42634')
    parts = [path(poly_d(strip_pts([(64, 36), (64, 110)], 3.4)), art.tube(CHROME, 0, 0, 1, 0))]
    c, _ = canopy(art, 66, 22, 46, 28, m=red, stripes=[0, 1], n=6)
    parts += c
    out.append(contact_shadow(art, 58, 110, 26, 4, .25, '#8a5a1a'))
    out.append(group(parts, 'rotate(-12 64 108)'))
    out += tile_coat(art, pts)
    return out


def cactus(art, x, y, h):
    g = dict(hi='#c8f0a0', light='#7ad05a', base='#3aa84a', shade='#257a34', deep='#145022', bounce='#2a8a3a')
    d = capsule_d((x, y), (x, y - h), h * .12)
    d += capsule_d((x - h * .3, y - h * .4), (x - h * .3, y - h * .7), h * .08) + capsule_d((x - h * .3, y - h * .4), (x, y - h * .4), h * .08)
    d += capsule_d((x + h * .28, y - h * .55), (x + h * .28, y - h * .8), h * .08) + capsule_d((x + h * .28, y - h * .55), (x, y - h * .55), h * .08)
    return [path(d, art.lin([(0, g['light']), (.3, g['hi']), (.6, g['base']), (1, g['shade'])], x - h * .4, 0, x + h * .4, 0, user=True))]


def desert(art):
    """🏜️ a desert: a hot pale sky with the sun, rolling sand dunes lit on one side and shaded on the other, a
    saguaro cactus."""
    pts, sky = sky_tile(art, ['#ffd27a', '#ffe8b0', '#fff6dc'])
    out = [sky]
    out += sun_disc(art, 92, 34, 12, ray_len=1.5)
    out += hills(art, [[(0, 80), (40, 66), (80, 78), (128, 70), (128, 130), (0, 130)], [(0, 100), (30, 86), (70, 96), (110, 86), (128, 92), (128, 130), (0, 130)]],
                 [('#f0c070', '#d8a050'), ('#ffd890', '#e8a858')], pts, 66, 124)
    out.append(path(poly_d(clip(smooth_pts([(30, 86), (50, 92), (70, 96), (52, 104), (36, 98)], 4), pts)), '#b07830', .35))
    out += cactus(art, 40, 108, 60)
    out += tile_coat(art, pts)
    return out


def palm(art, x, y, h, lean=10):
    trunk = [(x, y), (x + lean * .5, y - h * .5), (x + lean, y - h)]
    out = [path(poly_d(strip_pts(smooth_pts(trunk, 6, closed=False), 6, 3.6)), art.lin([(0, '#c8946a'), (1, '#7a4e2a')], 0, 0, 1, 0))]
    top = (x + lean, y - h)
    g = dict(hi='#c8f0a0', light='#7ad05a', base='#3aa84a', shade='#257a34', deep='#145022', bounce='#2a8a3a')
    for ang, L in ((-170, 34), (-130, 31), (-90, 23), (-50, 31), (-10, 34), (20, 24), (160, 24)):
        tip = polar(top[0], top[1], L, ang)
        mid = polar(top[0], top[1], L * .55, ang - 12 if ang < -90 else ang + 12)
        mid = (mid[0], mid[1] - 4)
        leaf_ = [top, mid, tip, (mid[0], mid[1] + 6)]
        out.append(path(smooth_d(leaf_, k=.7), art.lin([(0, g['light']), (1, g['shade'])], 0, 0, 1, 1)))
    for dx in (-2, 3):
        out.append(circle(top[0] + dx, top[1] + 4, 3, art.ball(dict(hi='#d8b080', light='#a8784a', base='#7a5030', shade='#5a3418', deep='#3a1e08', bounce='#6a4020'))))
    return out


def desert_island(art):
    """🏝️ a desert island: a small round island of golden sand in the turquoise sea, a leaning palm tree."""
    pts, sky = sky_tile(art, SKY_DAY)
    out = [sky]
    out.append(path(poly_d(clip([(0, 60), (128, 60), (128, 130), (0, 130)], pts)), art.lin([(0, '#3ab0e8'), (1, '#1a78c8')], 0, 60, 0, 124, user=True)))
    out.append(ellipse(64, 96, 50, 14, art.fade('#9af0f0', .6)))
    isl = smooth_pts([(18, 96), (34, 86), (64, 82), (96, 86), (110, 96), (90, 104), (40, 104)], 5)
    out.append(path(poly_d(isl), art.lin([(0, '#fff2c8'), (.6, '#f4d690'), (1, '#d8a860')], 0, 82, 0, 104, user=True)))
    out += palm(art, 56, 94, 60, 16)
    out += tile_coat(art, pts)
    return out


def national_park(art):
    """🏞️ a national park: snowy mountains in the distance, green hills and fir trees, a blue lake reflecting the sky."""
    pts, sky = sky_tile(art, SKY_DAY)
    out = [sky]
    mt = [(-4, 74), (30, 34), (46, 50), (70, 24), (104, 60), (132, 44), (132, 80), (-4, 80)]
    out.append(path(poly_d(clip(mt, pts)), art.lin([(0, '#a8b8d8'), (1, '#6a7aa8')], 0, 0, 1, 0)))
    for x, y in ((30, 34), (70, 24)):
        out.append(path(poly_d([(x, y), (x + 10, y + 12), (x + 4, y + 10), (x, y + 14), (x - 5, y + 10), (x - 9, y + 11)]), '#ffffff'))
    out += hills(art, [[(0, 76), (40, 66), (80, 74), (128, 64), (128, 130), (0, 130)]], [('#7ad05a', '#3a9a3a')], pts, 64, 124)
    lake = clip(smooth_pts([(20, 100), (50, 88), (96, 90), (120, 102), (90, 114), (40, 114)], 5), pts)
    out.append(path(poly_d(lake), art.lin([(0, '#bfe6ff'), (1, '#3a90d8')], 0, 88, 0, 114, user=True)))
    out.append(ellipse(64, 96, 22, 2, '#ffffff', .5))
    for x, y, h in ((19, 94, 30), (31, 88, 24), (99, 88, 26), (110, 94, 32)):
        out += pine(art, x, y, h)
    out += tile_coat(art, pts)
    return out


# ---------------------------------------------------------------- city and sky scenes

def foggy(art):
    """🌁 foggy: the Golden Gate in the morning fog. Its two orange towers (the near one big, the far one small,
    so the bridge runs away from us) rise out of a thick bank of mist that hides the water and swallows the deck;
    the main cable swings from tower to tower with its hangers."""
    pts, sky = sky_tile(art, ['#93a9c4', '#c9d4e2', '#eceef0'])
    out = [sky]
    orange = dict(hi='#ffb89a', light='#f0704a', base='#d04a2a', shade='#a0321a', deep='#6a1e0e', bounce='#b03c22')
    cl = lambda poly: poly_d(clip(poly, pts))
    # far tower
    for x in (91, 101):
        out.append(path(cl([(x - 1.8, 40), (x + 1.8, 40), (x + 2.2, 124), (x - 2.2, 124)]), art.tube(orange, x - 2, 0, x + 2, 0, user=True)))
    for y in (44, 54):
        out.append(rect(91, y, 10, 2, 0, orange['shade']))
    # the deck, running away from us
    out.append(path(cl([(0, 84), (128, 72), (128, 76), (0, 92)]), art.lin([(0, orange['light']), (1, orange['deep'])], 0, 72, 0, 92, user=True)))
    # the cable and its hangers
    cable = smooth_pts([(-6, 44), (35, 14), (66, 66), (96, 40), (134, 56)], 8, closed=False)
    hang = ''
    for x, y in cable[6::3]:
        if 4 < x < 124 and y < 80:
            deck_y = 84 - 12 * x / 128
            hang += poly_d([(x - .45, y), (x + .45, y), (x + .45, deck_y), (x - .45, deck_y)])
    out.append(path(hang, orange['base'], .8))
    out.append(path(cl(strip_pts(cable, 2.2, 1.2)), orange['shade']))
    # near tower: two legs, the stepped portal struts, the caps
    for x in (26, 44):
        out.append(path(cl([(x - 3.6, 14), (x + 3.6, 14), (x + 4.4, 130), (x - 4.4, 130)]), art.tube(orange, x - 4, 0, x + 4, 0, user=True)))
        out.append(path(poly_d(rrect_pts(x - 4.2, 10, 8.4, 5, 1.2)), art.lin([(0, orange['hi']), (1, orange['base'])])))
    for y, h in ((20, 4), (38, 4), (58, 4)):
        out.append(path(poly_d([(29, y), (41, y), (41, y + h), (29, y + h)]), art.lin([(0, orange['light']), (1, orange['shade'])])))
    # the fog: a thick bank below, a thin veil across the towers
    for ex, ey, rx, ry, c, op in ((64, 120, 90, 40, '#c8d1dc', 1), (24, 102, 44, 26, '#e2e8ef', 1), (100, 100, 46, 26, '#e2e8ef', 1),
                                  (60, 94, 50, 18, '#f4f6f9', 1), (36, 114, 50, 18, '#ffffff', 1), (96, 116, 44, 16, '#f6f8fa', 1),
                                  (34, 86, 30, 10, '#ffffff', .9),
                                  (70, 66, 64, 7, '#ffffff', .7), (30, 50, 40, 5, '#f4f6f9', .5)):
        out.append(mist(art, ex, ey, rx, ry, c, op, pts))
    out += tile_coat(art, pts)
    return out


def city3d(art, tile_pts, rows, pal, seed=1):
    """A city of 3D blocks in the set's three-quarter view (the house's projection): each row of buildings stands
    on its own line, the back rows paler and smaller (air between us and them), the front rows full colour; each
    block has its lit front, its shaded side and its top, and a grid of windows, some of them lit."""
    out = []
    k = seed
    for row in rows:
        depth, ybot, haze, blocks = row['depth'], row['ybot'], row.get('haze', 0), row['blocks']
        front_c = mix(pal['front'], pal['haze'], haze)
        side_c = mix(pal['side'], pal['haze'], haze)
        top_c = mix(pal['top'], pal['haze'], haze)
        for x0, x1, ytop in blocks:
            f, sd, t = box_pts(x0, x1, ytop, ybot, depth)
            for poly, fill in ((sd, art.lin([(0, side_c), (1, deeper(side_c, .25))], 0, ytop, 0, ybot, user=True)),
                               (t, top_c),
                               (f, art.lin([(0, lighter(front_c, pal.get('front_lift', .12))), (1, deeper(front_c, .2))], 0, ytop, 0, ybot, user=True))):
                q = clip(poly, tile_pts)
                if len(q) > 2:
                    out.append(path(poly_d(q), fill))
            lit, dark = '', ''
            ww = 3.2 if depth > .3 else 2.4
            cols = max(1, int((x1 - x0 - 3) // (ww + 2.6)))
            gap = (x1 - x0 - cols * ww) / (cols + 1)
            y = ytop + 4
            while y + 4 < min(ybot, 124) - 2:
                for c_ in range(cols):
                    k = (k * 1103515245 + 12345) % 2147483648
                    x = x0 + gap + c_ * (ww + gap)
                    q = clip([(x, y), (x + ww, y), (x + ww, y + 4), (x, y + 4)], tile_pts)
                    if len(q) < 3:
                        continue
                    if (k >> 8) % 100 < pal['lit'] * 100 * (1 - haze * .5):
                        lit += poly_d(q)
                    else:
                        dark += poly_d(q)
                y += 7
            if dark:
                out.append(path(dark, pal['win'], 1 - haze * .6))
            if lit:
                out.append(path(lit, pal['lit_c'], 1 - haze * .5))
    return out


def night_stars(art):
    """🌃 night with stars: a deep blue night full of stars and a crescent moon over a city of 3D blocks, dark
    blue-violet, their windows lit warm yellow; the glow of the streets on the horizon."""
    pts, sky = sky_tile(art, ['#0a1030', '#16245a', '#2e3a7e'])
    out = [sky]
    out += stars_bg([(16, 14, 4.4), (38, 26, 3), (58, 12, 3.6), (78, 28, 2.6), (28, 42, 2.4), (62, 38, 2), (116, 46, 2.4)])
    out.append(glow(art, 100, 24, 18, '#fff6c0', .25))
    from sets3d._travel_sky import crescent_pts
    pc = crescent_pts(100, 24, 11, 106, 20, 10, 24)
    out.append(path(poly_d(pc), art.lin([(0, '#fffbe0'), (1, '#ffd23a')])))
    out.append(mist(art, 64, 120, 70, 30, '#6a5aa8', .5, pts))
    pal = dict(front='#3a4a8a', side='#232c5a', top='#5a6aa8', haze='#3a4886', win='#1a2248', lit_c='#ffd86a', lit=.42, front_lift=.1)
    rows = [dict(depth=.22, ybot=96, haze=.55, blocks=[(4, 18, 60), (30, 42, 50), (56, 66, 64), (82, 94, 46), (104, 116, 58)]),
            dict(depth=.35, ybot=124, haze=0, blocks=[(-4, 18, 70), (20, 40, 54), (44, 58, 76), (62, 80, 60), (86, 100, 80), (104, 128, 66)])]
    out += city3d(art, pts, rows, pal, seed=3)
    out += tile_coat(art, pts)
    return out


def cityscape(art):
    """🏙️ a cityscape: a cluster of tall city buildings in daylight, glass towers and blocks of different heights
    standing together."""
    ground = slab(art, 4, 108, 116, .66, STONE_GROUND)
    out = tower_block(art, 70, 96, 30, 114, '#c8d8ec', .7)
    out += grid(art, 73, 93, 36, 108, 2, 6, gap=.45)
    out += tower_block(art, 8, 34, 44, 114, '#f2e2c8', .7)
    out += grid(art, 11, 31, 50, 108, 2, 5, gap=.45)
    f, s, t = box_pts(32, 66, 10, 116, .7)
    out.append(path(poly_d(f), art.lin([(0, '#cfeeff'), (.45, '#6ab0ec'), (1, '#2a6ab8')], 0, 0, 1, 1)))
    out.append(path(poly_d(s), art.lin([(0, '#3a78c0'), (1, '#1a4280')], 0, 0, 1, 1)))
    out.append(path(poly_d(t), '#e6eaf0'))
    for i in range(1, 11):
        y = 10 + 106 * i / 11
        out.append(rect(32, y - .7, 34, 1.4, 0, '#e8f2fa', .7))
    out.append(path(poly_d(clip([(32, 60), (66, 26), (66, 44), (32, 80)], f)), WHITE, .22))
    out += tower_block(art, 94, 118, 62, 116, '#f4d4c4', .6)
    out += grid(art, 97, 115, 68, 110, 2, 3, gap=.45)
    return ground + fit_x(out, 7, 137, 116, 3, 126)


def sunrise_mountains(art):
    """🌄 sunrise over mountains: the sun coming up between two dark violet mountains, the dawn sky in pink and
    orange."""
    pts, sky = sky_tile(art, ['#7a8ae0', '#ff9aa8', '#ffc880'])
    out = [sky]
    out += sun_disc(art, 64, 90, 21, ray_len=1.6)
    out += hills(art, [[(-4, 94), (22, 52), (42, 84), (54, 94), (132, 100), (132, 130), (-4, 130)],
                       [(-4, 130), (-4, 106), (60, 96), (82, 92), (104, 48), (132, 86), (132, 130)]],
                 [('#7a5aa8', '#3a2a6a'), ('#5a4a98', '#2a1e58')], pts, 46, 124)
    out += tile_coat(art, pts)
    return out


def sunrise(art):
    """🌅 sunrise: the sun half risen over the sea horizon, the sky glowing orange and pink, its path of light on
    the water."""
    pts, sky = sky_tile(art, ['#ff8aa0', '#ffb070', '#ffe08a'])
    out = [sky]
    out += sun_disc(art, 64, 78, 24, ray_len=1.6)
    out.append(path(poly_d(clip([(0, 78), (128, 78), (128, 130), (0, 130)], pts)), art.lin([(0, '#3a8ae0'), (1, '#1a4a9a')], 0, 78, 0, 124, user=True)))
    for y, w in ((84, 40), (92, 30), (100, 22), (108, 16), (116, 10)):
        out.append(path(capsule_d((64 - w / 2, y), (64 + w / 2, y), 1.6), '#ffe08a', .8))
    out += tile_coat(art, pts)
    return out


def dusk(art):
    """🌆 a cityscape at dusk: the sun has just gone; the sky runs from violet overhead to pink and a band of orange
    on the horizon behind the city. The 3D blocks stand against it in mauve, their sides already in shade, the
    first windows lighting up; down in the street the evening traffic draws streaks of white and red light."""
    pts, sky = sky_tile(art, ['#3e3486', '#9a5aa0', '#f08a7a', '#ffb870'])
    out = [sky]
    out += stars_bg([(20, 16, 1.8), (46, 10, 1.2)])
    out.append(mist(art, 64, 80, 70, 20, '#ffc890', .6, pts))
    pal = dict(front='#7a5a9a', side='#4a3a6e', top='#b08ab8', haze='#c88aa8', win='#3a2e5a', lit_c='#ffd27a', lit=.22, front_lift=.18)
    rows = [dict(depth=.22, ybot=96, haze=.5, blocks=[(6, 20, 54), (34, 46, 44), (60, 72, 58), (84, 96, 40), (106, 120, 52)]),
            dict(depth=.35, ybot=104, haze=0, blocks=[(-4, 16, 64), (18, 38, 50), (42, 56, 70), (60, 80, 56), (84, 98, 72), (102, 128, 60)])]
    out += city3d(art, pts, rows, pal, seed=7)
    # the street and its light trails
    out.append(path(poly_d(clip([(0, 104), (128, 104), (128, 130), (0, 130)], pts)), art.lin([(0, '#3a3050'), (1, '#1e1a30')], 0, 104, 0, 124, user=True)))
    for y, c, op in ((108, '#fff2c8', .9), (112, '#ffe08a', .7), (116, '#ff5a4a', .85), (119.5, '#ff3a3a', .6)):
        out.append(path(poly_d(clip(strip_pts([(0, y), (128, y - 1.5)], .9), pts)), c, op))
    for x in (14, 54, 94):
        out.append(glow(art, x, 100, 7, '#ffd27a', .7))
        out.append(circle(x, 100, 1.4, '#fff6d0'))
    out += tile_coat(art, pts)
    return out


def sunset(art):
    """🌇 sunset: the big orange sun going down in the gap between two tall towers, its rays fanning over the warm
    sky; the towers' sides that face it glow orange, their fronts in shadow, and they throw long shadows down the
    street towards us."""
    pts, sky = sky_tile(art, ['#ff7a4a', '#ffa45a', '#ffd88a'])
    out = [sky]
    for i in range(9):                                   # soft rays fanning out from the sun
        a = -180 + i * 22.5
        p1, p2 = polar(64, 80, 90, a - 4), polar(64, 80, 90, a + 4)
        out.append(path(poly_d(clip([(64, 80), p1, p2], pts)), '#fff2b0', .18))
    out += sun_disc(art, 64, 78, 22, rays=False)
    # the street, the long shadows towards us
    out.append(path(poly_d(clip([(0, 100), (128, 100), (128, 130), (0, 130)], pts)), art.lin([(0, '#e88a5a'), (1, '#a84a3a')], 0, 100, 0, 124, user=True)))
    out.append(path(poly_d(clip([(64, 100), (112, 100), (128, 112), (128, 130), (100, 130)], pts)), '#5a1a2a', .25))
    # two towers framing the sun (lit sides face the gap), smaller blocks in front
    pal = dict(front='#7a3a4a', side='#ff9a5a', top='#ffc890', haze='#ffb07a', win='#4a1a2a', lit_c='#ffe08a', lit=.12, front_lift=.1)
    rows = [dict(depth=.22, ybot=100, haze=.55, blocks=[(84, 96, 70), (100, 114, 76)]),
            dict(depth=.42, ybot=100, haze=0, blocks=[(4, 36, 18), (92, 120, 30)])]
    out += city3d(art, pts, rows, pal, seed=11)
    out.append(path(poly_d(clip([(16, 100), (40, 100), (28, 124), (0, 124), (0, 112)], pts)), '#5a1a2a', .22))
    out += tile_coat(art, pts)
    return out


def bridge_night(art):
    """🌉 a bridge at night: a suspension bridge with its tall towers and lit cables over dark water, the night sky
    with stars."""
    pts, sky = sky_tile(art, ['#0e1638', '#1a2a5a', '#3a3a7a'])
    out = [sky]
    out += stars_bg([(16, 16, 2.4), (50, 12, 1.8), (82, 18, 2), (112, 12, 2.4)])
    out.append(path(poly_d(clip([(0, 86), (128, 86), (128, 130), (0, 130)], pts)), art.lin([(0, '#1a3a7a'), (1, '#0a1838')], 0, 86, 0, 124, user=True)))
    tower = art.lin([(0, '#e86a4a'), (1, '#8a2a14')], 0, 0, 1, 0)
    for x in (32, 96):
        out.append(path(poly_d([(x - 4, 28), (x + 4, 28), (x + 5, 96), (x - 5, 96)]), tower))
        out.append(rect(x - 5, 40, 10, 3, 0, '#8a2a14'))
        out.append(path(capsule_d((x, 98), (x, 120), 2), '#e86a4a', .25))
    cable = [(0, 58), (32, 28), (64, 60), (96, 28), (128, 58)]
    out.append(path(poly_d(clip(strip_pts(smooth_pts(cable, 6, closed=False), 1.6), pts)), '#ffb04a'))
    out.append(path(poly_d(clip([(0, 72), (128, 72), (128, 77), (0, 77)], pts)), '#c84a2a'))
    for x in range(8, 124, 10):
        out.append(circle(x, 71, 1.6, '#fff2a0'))
        out.append(path(capsule_d((x, 92), (x, 100), .8), '#fff2a0', .35))
    out += tile_coat(art, pts)
    return out


DRAW = {
    '1f5fb': mount_fuji,
    '1f3d5': camping,
    '1f3d6': beach,
    '1f3dc': desert,
    '1f3dd': desert_island,
    '1f3de': national_park,
    '1f301': foggy,
    '1f303': night_stars,
    '1f3d9': cityscape,
    '1f304': sunrise_mountains,
    '1f305': sunrise,
    '1f306': dusk,
    '1f307': sunset,
    '1f309': bridge_night,
}
