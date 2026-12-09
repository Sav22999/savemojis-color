"""SavEmojis Color 3D (style B) — scenes: Mount Fuji, camping, beach, desert, desert island, national park, foggy,
night with stars, cityscape, sunrise over mountains, sunrise, cityscape at dusk, sunset, bridge at night. The
scenes in a frame use the rounded tile of the set (a sky gradient, a soft glass coat)."""

from sets3d_b._travel_k import *  # noqa: F401,F403
from sets3d_b._travel_buildings import tower_block, grid, side_grid, paving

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
    from sets3d_b._travel_weather import canopy
    pts, sky = sky_tile(art, SKY_DAY)
    out = [sky]
    out.append(path(poly_d(clip([(0, 56), (128, 56), (128, 84), (0, 84)], pts)), art.lin([(0, '#2a8ee0'), (1, '#5ad0f0')], 0, 56, 0, 84, user=True)))
    sand = clip(smooth_pts([(0, 84), (40, 78), (90, 82), (128, 76), (128, 130), (0, 130)], 5), pts)
    out.append(path(poly_d(sand), art.lin([(0, '#fff0c0'), (.5, '#f4d690'), (1, '#e0b868')], 0, 76, 0, 124, user=True)))
    out.append(path(poly_d(clip(strip_pts(smooth_pts([(0, 84), (40, 78), (90, 82), (128, 76)], 5, closed=False), 3), pts)), '#ffffff', .85))
    red = dict(hi='#ffb0a8', light='#ff6a5e', base='#ec3a3a', shade='#c0202a', deep='#86101c', bounce='#c42634')
    parts = [path(poly_d(strip_pts([(64, 40), (64, 110)], 3)), art.tube(CHROME, 0, 0, 1, 0))]
    c, _ = canopy(art, 64, 24, 40, 24, m=red, stripes=[0, 1], n=6)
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
    out += cactus(art, 38, 104, 44)
    out += tile_coat(art, pts)
    return out


def palm(art, x, y, h, lean=10):
    trunk = [(x, y), (x + lean * .5, y - h * .5), (x + lean, y - h)]
    out = [path(poly_d(strip_pts(smooth_pts(trunk, 6, closed=False), 6, 3.6)), art.lin([(0, '#c8946a'), (1, '#7a4e2a')], 0, 0, 1, 0))]
    top = (x + lean, y - h)
    g = dict(hi='#c8f0a0', light='#7ad05a', base='#3aa84a', shade='#257a34', deep='#145022', bounce='#2a8a3a')
    for ang, L in ((-170, 26), (-130, 24), (-90, 18), (-50, 24), (-10, 26), (20, 18), (160, 18)):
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
    out += palm(art, 58, 92, 52, 14)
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
    for x, y, h in ((12, 92, 34), (24, 86, 26), (108, 86, 30), (118, 92, 36)):
        out += pine(art, x, y, h)
    out += tile_coat(art, pts)
    return out


# ---------------------------------------------------------------- city and sky scenes

def foggy(art):
    """🌁 foggy: a suspension bridge's red towers rising out of soft grey banks of fog."""
    pts, sky = sky_tile(art, ['#b8c4d4', '#d8e0ea', '#eef2f6'])
    out = [sky]
    red = art.lin([(0, '#e86a4a'), (1, '#a83a20')], 0, 0, 1, 0)
    for x in (34, 94):
        out.append(path(poly_d(clip([(x - 4, 22), (x + 4, 22), (x + 5, 124), (x - 5, 124)], pts)), red))
        for y in (30, 46):
            out.append(rect(x - 5, y, 10, 3, 0, '#a83a20'))
    cable = [(0, 50), (34, 22), (64, 52), (94, 22), (128, 50)]
    out.append(path(poly_d(clip(strip_pts(smooth_pts(cable, 6, closed=False), 1.6), pts)), '#a83a20'))
    out.append(path(poly_d(clip([(0, 70), (128, 70), (128, 76), (0, 76)], pts)), '#a83a20'))
    for y, op in ((56, .75), (78, .85), (98, .95)):
        band = clip(smooth_pts([(0, y), (30, y - 6), (64, y - 2), (96, y - 8), (128, y - 2), (128, y + 16), (0, y + 16)], 5), pts)
        out.append(path(poly_d(band), art.lin([(0, '#ffffff', op), (1, '#e6ecf2', op)], 0, y - 8, 0, y + 16, user=True)))
    out += tile_coat(art, pts)
    return out


def night_stars(art):
    """🌃 night with stars: a deep blue night sky full of stars and a crescent moon over the dark city with its
    lit windows."""
    pts, sky = sky_tile(art, ['#0e1638', '#1a2a5a', '#2a3a7a'])
    out = [sky]
    out += stars_bg([(18, 16, 3), (40, 26, 2), (58, 12, 2.4), (86, 30, 1.8), (110, 16, 2.6), (30, 44, 1.6), (70, 40, 1.6)])
    pc = [polar(98, 32, 12, a) for a in range(60, 301, 15)] + [polar(103, 30, 10, a) for a in range(300, 59, -15)]
    out.append(path(poly_d(pc), art.lin([(0, '#fff6c0'), (1, '#ffd23a')])))
    out += city_silhouette(art, pts, 90, art.lin([(0, '#2a3458'), (1, '#121a30')], 0, 40, 0, 124, user=True), '#ffd86a')
    out += tile_coat(art, pts)
    return out


def cityscape(art):
    """🏙️ a cityscape: a cluster of tall city buildings in daylight, glass towers and blocks of different heights
    standing together."""
    out = paving(art, 64, 118, 62, 8)
    out += tower_block(art, 70, 96, 30, 114, '#c8d8ec', .7)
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
    return out


def sunrise_mountains(art):
    """🌄 sunrise over mountains: the sun coming up between two dark violet mountains, the dawn sky in pink and
    orange."""
    pts, sky = sky_tile(art, ['#7a8ae0', '#ff9aa8', '#ffc880'])
    out = [sky]
    out += sun_disc(art, 64, 70, 18, ray_len=1.7)
    out += hills(art, [[(-4, 110), (34, 50), (60, 90), (64, 92), (132, 110), (132, 130), (-4, 130)],
                       [(-4, 130), (-4, 106), (60, 98), (94, 46), (132, 96), (132, 130)]],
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
    """🌆 a cityscape at dusk: the sky turning from violet to orange behind the dark city, the first windows lit."""
    pts, sky = sky_tile(art, ['#4a3a8a', '#b86aa0', '#ffa86a'])
    out = [sky]
    out += stars_bg([(20, 18, 1.8), (100, 14, 1.6)])
    out += city_silhouette(art, pts, 90, art.lin([(0, '#4a3a6a'), (1, '#1e1a34')], 0, 40, 0, 124, user=True), '#ffd86a', seed=5)
    out += tile_coat(art, pts)
    return out


def sunset(art):
    """🌇 sunset: the big orange sun going down behind the buildings of the city, the warm sky."""
    pts, sky = sky_tile(art, ['#ff8a5a', '#ffb05a', '#ffe08a'])
    out = [sky]
    out += sun_disc(art, 64, 62, 26, rays=False)
    out += city_silhouette(art, pts, 92, art.lin([(0, '#8a3a3a'), (1, '#3a1420')], 0, 60, 0, 124, user=True), '#ffc86a', seed=3, k=.62)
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
