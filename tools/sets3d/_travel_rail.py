"""SavEmojis Color 3D (style B) — trains: the steam locomotive, the coach, the high-speed and bullet trains, the
commuter, metro, light-rail and tram fronts, the station, the monorail, the mountain railway, the tram car."""

from sets3d._travel_k import *  # noqa: F401,F403

RED = dict(hi='#ffb0a8', light='#ff6a5e', base='#e8303a', shade='#b01826', deep='#760c18', bounce='#c42634')


def rail(art, y=112, x0=0, x1=128):
    return [path(poly_d(rrect_pts(x0, y, x1 - x0, 4, 1.5)), art.lin([(0, '#e6eaf0'), (.5, '#9aa2ae'), (1, '#4a525e')])),
            path(poly_d(rrect_pts(x0, y + 4, x1 - x0, 4, 1)), '#6a5a48', .5)]


def bogie(art, x, y=104, r=7, gap=18):
    out = [path(poly_d(rrect_pts(x - gap / 2 - 4, y - 6, gap + 8, 6, 2)), art.lin([(0, '#5a606a'), (1, '#1e2228')]))]
    for dx in (-gap / 2, gap / 2):
        out += small_wheel(art, x + dx, y, r, '#c9ced6')
    return out


def locomotive(art):
    """🚂 a steam locomotive: the long black boiler with red bands, the flared chimney puffing smoke, the steam dome,
    the cab at the back, three big red driving wheels with their coupling rod, the cowcatcher at the front."""
    out = rail(art)
    blk = dict(hi='#8a929e', light='#5a606a', base='#353a44', shade='#22262e', deep='#121418', bounce='#2a2e36')
    # smoke from the chimney
    for x, y, r, op in ((101, 18, 9, 1), (85, 14, 11.5, .95), (66, 14, 10, .85), (49, 17, 7.5, .7)):
        out += mark('steam', [circle(x, y, r, art.rad([(0, '#ffffff', op), (.6, '#d8e0ea', op), (.9, '#a8b4c4', op * .8), (1, '#a8b4c4', 0)], .4, .35, .6))])
    # the chimney and dome
    out.append(path(poly_d(rounded_pts([(94, 48), (96, 34), (92, 26), (110, 26), (106, 34), (108, 48)], 2, 3)), art.tube(blk, 0, 0, 1, 0)))
    out.append(path(poly_d(rrect_pts(90, 23, 22, 5, 2)), art.tube(RED, 0, 0, 0, 1)))
    out.append(path(smooth_d([(62, 48), (64, 38), (72, 34), (80, 38), (82, 48)], k=.9), art.ball(GOLD, .35, .3, .8)))
    # the boiler: a horizontal cylinder
    boiler = rrect_pts(36, 46, 82, 32, 14)
    out.append(path(poly_d(boiler), art.tube(blk, 0, 46, 0, 78, user=True)))
    for x in (54, 88):
        out.append(rect(x, 46, 5, 32, 1, art.tube(RED, 0, 46, 0, 78, user=True)))
    out.append(ellipse(118, 62, 5, 15, art.lin([(0, '#5a606a'), (1, '#1e2228')], 0, 0, 1, 0)))
    out.append(circle(120, 56, 5, art.rad([(0, '#ffffff'), (.6, '#fff2b0'), (1, '#c8a050')], .4, .4, .6)))
    # the cab
    cab = rounded_pts([(6, 30), (42, 30), (42, 88), (8, 88)], [3, 3, 1, 1], 4)
    out.append(path(poly_d(rrect_pts(2, 24, 44, 8, 3)), art.lin([(0, '#5a606a'), (1, '#1e2228')])))
    out.append(path(poly_d(cab), art.lin([(0, RED['light']), (.4, RED['base']), (1, RED['shade'])], 0, 0, 1, 1)))
    out.append(path(poly_d(rrect_pts(14, 38, 20, 18, 3)), sky_glass(art, 38, 56)))
    out.append(glass(art, cab, '#ff9a8a', hl=.4, dots=0))
    # the frame, cowcatcher
    out.append(path(poly_d(rrect_pts(6, 80, 112, 8, 2)), art.lin([(0, '#5a606a'), (1, '#1e2228')])))
    # the cowcatcher: a wedge sloping forward and down from the front of the frame, with its grille bars
    cc = [(106, 82), (118, 82), (126, 109), (108, 110)]
    out.append(path(poly_d(rounded_pts(cc, 1.4, 2)), art.lin([(0, RED['light']), (.6, RED['base']), (1, RED['shade'])], 0, 0, 1, 1)))
    out.append(path(''.join(poly_d(strip_pts([(110 + k * 3.6, 84), (113 + k * 3.4, 109)], .9)) for k in range(4)), '#5a0a10', .55))
    out.append(path(poly_d(rrect_pts(104, 80, 16, 5, 1.5)), art.lin([(0, '#5a606a'), (1, '#1e2228')])))
    # wheels: red spoked drivers, a small leading wheel
    for x, r in ((28, 15), (62, 15), (100, 10)):
        out.append(circle(x, 98, r, art.rad([(0, '#ff8a7a'), (.7, '#c81a28'), (.9, '#7a0a14'), (1, '#9a1a26')], .4, .35, .65)))
        out.append(circle(x, 98, r * .78, art.rad([(0, '#e8303a'), (1, '#9a1020')])))
        out.append(circle(x, 98, r * .3, art.ball(CHROME)))
    out.append(path(capsule_d((28, 104), (62, 104), 2.2), art.tube(CHROME, 0, 0, 0, 1)))
    out.append(glass(art, boiler, '#9aa2ae', hl=.45, dots=1, edge=.2))
    return out


def coach_body(art, base, x0=4, x1=124, y0=30, y1=98, nose=False, windows=True, stripe=None, shade=None):
    """A railway carriage side: a long box with a rounded roof, the band of windows, a door near each end."""
    out = []
    if nose:
        top = [(x0, y1), (x0, y0 + 8), (x0 + 4, y0 + 2), (x0 + 12, y0), (x1 - 40, y0), (x1 - 18, y0 + 8), (x1 - 4, y0 + 30),
               (x1, y0 + 50), (x1, y1)]
        pts = rounded_pts(top, [2, 4, 4, 4, 10, 14, 14, 6, 2], 5)
    else:
        pts = rounded_pts([(x0, y0 + 2), (x1, y0 + 2), (x1, y1), (x0, y1)], [8, 8, 2, 2], 5)
    out.append(path(poly_d(pts), flat_paint(art, base, y0, y1 + 6, shade)))
    if stripe:
        out.append(path(poly_d(clip(pts, [(0, stripe[0]), (128, stripe[0]), (128, stripe[1]), (0, stripe[1])])), stripe[2]))
    out.append(glass(art, pts, lighter(base, .35), hl=.4, dots=0, hl_shift=(0, -10)))
    return out, pts


def railway_car(art):
    """🚃 a passenger coach: a green carriage with a rounded roof, a row of windows, the doors, two bogies."""
    base = '#2fa860'
    out = rail(art)
    for x in (30, 98):
        out += bogie(art, x)
    b, pts = coach_body(art, base, y0=28, y1=96)
    out += b
    out.append(path(poly_d(rrect_pts(6, 26, 116, 6, 3)), art.lin([(0, '#9aa2ae'), (1, '#4a525e')])))
    for x in (22, 42, 62, 82):
        out += win_band(art, rrect_pts(x, 40, 15, 22, 3), 40, 62)
    for x in (6, 104):
        out.append(path(poly_d(rrect_pts(x + 3, 38, 14, 54, 2)), deeper(base, .3)))
        out += win_band(art, rrect_pts(x + 5, 42, 10, 18, 2), 42, 60)
    out += crease(art, [(6, 70), (60, 69), (122, 70)], 2.2, '#ffffff', .45, soft=False)
    return out


def high_speed(art):
    """🚄 a high-speed train from the side: the long white body with the sleek pointed nose, a blue stripe, the
    band of windows and the driver's window on the nose."""
    ground = rail(art)
    out = []
    for x in (24, 74):
        out += bogie(art, x, gap=16, r=6.5)
    b, pts = coach_body(art, '#f2f5f9', x0=-4, x1=128, y0=40, y1=98, nose=True, stripe=(80, 86, '#2f6fe6'), shade='#8a96aa')
    out += b
    for x in (6, 26, 46, 66):
        out += win_band(art, rrect_pts(x, 54, 15, 14, 3), 54, 68)
    ws = rounded_pts([(92, 46), (104, 50), (118, 66), (100, 66)], 3, 3)
    out += win_band(art, ws, 46, 66)
    out += crease(art, [(0, 74), (60, 73.5), (112, 75), (126, 84)], 2.2, '#9aa6ba', .4)
    out.append(headlight(art, [(116, 86), (124, 88), (124, 92), (117, 91)]))
    return ground + fit_x(out, -5, 129, 112)


def bullet_train(art):
    """🚅 a bullet train (Shinkansen), side view facing right like every vehicle of the set: the front car with its
    very long, low aerodynamic nose that slopes from the roof down to a rounded tip just over the rails, the
    cockpit window set into the slope, the white body with the blue stripe sweeping down along the nose, the small
    passenger windows, the skirt hiding the bogies; soft speed streaks trail behind it."""
    ground = rail(art)
    out = []
    for x in (22, 64):
        out += bogie(art, x, gap=16, r=6)
    prof = [(0, 99), (-4, 95), (-4, 48), (0, 43), (44, 43), (58, 44), (76, 49), (96, 60), (112, 74), (122, 86), (126, 93), (124, 97), (116, 99), (60, 99.5)]
    pts = smooth_pts(prof, 6)
    out.append(path(poly_d([(x + 1, y + 2.4) for x, y in pts]), '#1a2a40', .18))
    out.append(path(poly_d(pts), art.lin([(0, '#cfd7e2'), (.08, '#ffffff'), (.45, '#f2f5f9'), (.8, '#d4dbe6'), (1, '#9aa6ba')], 0, 43, 0, 100, user=True)))
    # skirt
    out.append(path(poly_d(clip(pts, [(-8, 94), (130, 94), (130, 104), (-8, 104)])), art.lin([(0, '#8a96aa'), (1, '#4a5466')])))
    # the blue stripe along the side, sweeping down the nose to the tip; a thin second line under it
    def along(y0, y1):
        band = [(-8, y0), (70, y0), (96, y0 + 4), (118, y0 + 12), (130, y0 + 16), (130, y1 + 16), (118, y1 + 12), (96, y1 + 4), (70, y1), (-8, y1)]
        return clip(smooth_pts(band, 4), prof)
    out.append(path(poly_d(along(76, 81)), art.lin([(0, '#3a7aff'), (1, '#1a44b0')], 0, 76, 0, 82, user=True)))
    out.append(path(poly_d(along(84.5, 86.2)), '#2a5ad8'))
    # the cockpit window in the slope of the nose, and the passenger windows
    ws = smooth_pts([(72, 50), (84, 51), (96, 58), (100, 63), (88, 63), (76, 58)], 5)
    out.append(path(poly_d(ws), art.lin([(0, '#a8d0f0'), (.4, '#3a6a9a'), (1, '#16304e')], 0, 0, 1, 1)))
    out.append(path(poly_d(clip([(80, 50), (85, 50), (80, 63), (76, 63)], ws)), WHITE, .35))
    for x in (2, 15, 28, 41):
        out += win_band(art, rrect_pts(x, 54, 9, 10, 2.4), 54, 64)
    out.append(rect(54, 50, 9, 24, 2, '#c4ccd8', .6))
    out.append(ellipse(117, 87, 3.4, 1.8, art.rad([(0, '#ffffff'), (.6, '#fff2b0'), (1, '#b89a5a')]), rot=35))
    out.append(glass(art, pts, '#c8d6ea', hl=.4, dots=0, edge=.3, hl_shift=(0, -8)))
    return ground + fit_x(out, -6.5, 128, 112)


def front_train(art, base, kind='train', shade=None):
    """A train coming towards us: the flat front with its big windscreen, the destination sign, the headlights,
    the coupler and the rails. kind: train (🚆), metro (🚇, in the tunnel mouth), light (🚈, with its
    pantograph), tram (🚊, a rounder front with a pantograph on the wire)."""
    out = []
    if kind == 'metro':
        tun = rounded_pts([(4, 124), (4, 40), (64, 4), (124, 40), (124, 124)], [0, 30, 60, 30, 0], 8)
        tun = [(4, 124)] + [polar(64, 64, 60, a) for a in range(180, 361, 10)] + [(124, 124)]
        out.append(path(poly_d(tun), art.lin([(0, '#8a929e'), (1, '#4a525e')])))
        inner = [(14, 124)] + [polar(64, 66, 50, a) for a in range(180, 361, 10)] + [(114, 124)]
        out.append(path(poly_d(inner), art.rad([(0, '#3a3f48'), (1, '#0e1014')], .5, .6, .7)))
    if kind in ('light', 'tram'):
        out.append(rect(0, 4, 128, 2.4, 1.2, '#3a3f48'))
        out.append(path(poly_d(strip_pts([(48, 26), (64, 6), (80, 26)], 2.4)), '#3a3f48'))
        out.append(path(poly_d(strip_pts([(52, 6), (76, 6)], 3)), '#3a3f48'))
    # rails
    out.append(path(poly_d([(40, 112), (46, 112), (30, 126), (22, 126)]), art.lin([(0, '#e6eaf0'), (1, '#6e7684')])))
    out.append(path(poly_d([(82, 112), (88, 112), (106, 126), (98, 126)]), art.lin([(0, '#e6eaf0'), (1, '#6e7684')])))
    out.append(contact_shadow(art, 64, 116, 44, 5, .35))
    if kind == 'tram':
        shell = smooth_pts([(30, 26), (98, 26), (110, 40), (112, 100), (106, 112), (22, 112), (16, 100), (18, 40)], 6)
    elif kind == 'metro':
        shell = rounded_pts([(26, 30), (102, 30), (106, 112), (22, 112)], [12, 12, 4, 4], 5)
    else:
        shell = rounded_pts([(22, 24), (106, 24), (112, 112), (16, 112)], [14, 14, 5, 5], 5)
    xs = [p[0] for p in shell]
    out.append(path(poly_d(shell), art.lin([(0, lighter(base, .2)), (.25, lighter(base, .38)), (.55, base), (.9, dk(base, .2, shade)),
                                          (1, dk(base, .32, shade))], min(xs), 0, max(xs), 0, user=True)))
    out.append(glass(art, shell, lighter(base, .35), hl=.45, dots=1))
    ys = [p[1] for p in shell]
    top = min(ys)
    # destination sign and windscreen
    out.append(path(poly_d(rrect_pts(40, top + 5, 48, 8, 2.5)), '#1e2228'))
    out.append(path(poly_d(rrect_pts(44, top + 7, 40, 4, 1.5)), art.lin([(0, '#ffd86a'), (1, '#ff9a1a')])))
    ws = rounded_pts([(28, top + 18), (100, top + 18), (102, top + 52), (26, top + 52)], 5, 4)
    out.append(path(poly_d(ws), sky_glass(art, top + 18, top + 52)))
    out.append(path(poly_d(clip([(40, top + 14), (54, top + 14), (38, top + 56), (24, top + 56)], ws)), WHITE, .3))
    out.append(rect(62.5, top + 18, 3, 34, 1, dk(base, .3, shade)))
    for s in (-1, 1):
        cx = 64 + s * 30
        out.append(ellipse(cx, 96, 8, 6, art.rad([(0, '#ffffff'), (.6, '#fff2b0'), (1, '#c8a050')], .4, .4, .6)))
        out.append(glint(cx - 2.5, 94, 1.8))
        out.append(ellipse(64 + s * 30, 84, 4, 2.6, art.lin([(0, '#ff8a6a'), (1, '#b81a10')])))
    out.append(path(poly_d(rrect_pts(54, 100, 20, 8, 2)), art.lin([(0, '#6a7280'), (1, '#2a2e36')])))
    out.append(path(poly_d(rrect_pts(14, 108, 100, 6, 3)), art.lin([(0, '#4a505a'), (1, '#16181c')])))
    return out


def station(art):
    """🚉 a railway station: the platform under a red canopy on slim posts, the round station clock hanging
    from it, a blue train waiting alongside."""
    ground = rail(art, 112)
    out = []
    # the train beside the platform
    b, pts = coach_body(art, '#2f7fe6', x0=-2, x1=130, y0=48, y1=104)
    out += b
    for x in (6, 30, 54, 78, 102):
        out += win_band(art, rrect_pts(x, 60, 18, 16, 3), 60, 76)
    out.append(path(poly_d(rrect_pts(-2, 84, 132, 4, 1)), '#ffffff', .8))
    # the canopy: a red roof seen from below the front edge, on posts
    for x in (16, 112):
        out.append(path(capsule_d((x, 30), (x, 112), 2.6), art.tube(POLE_M, 0, 0, 1, 0)))
    roof = [(2, 30), (64, 10), (126, 30), (126, 36), (64, 18), (2, 36)]
    out.append(path(poly_d(rounded_pts(roof, 2, 3)), art.lin([(0, '#ff7a5e'), (.5, '#e8402a'), (1, '#a8281a')], 0, 0, 1, 1)))
    out.append(path(poly_d([(2, 36), (64, 18), (126, 36), (126, 40), (64, 23), (2, 40)]), '#5a2014', .35))
    # the clock
    out.append(path(capsule_d((64, 20), (64, 30), 1.2), '#3a3f48'))
    out.append(circle(64, 38, 9, art.ball(CHROME)))
    out.append(circle(64, 38, 7, '#ffffff'))
    out.append(path(capsule_d((64, 38), (64, 33), .9), '#1f2a44'))
    out.append(path(capsule_d((64, 38), (68, 39.5), .9), '#1f2a44'))
    return ground + fit_x(out, -3, 131, 112)


POLE_M = dict(hi='#ffffff', light='#e6eaf0', base='#b4bcc8', shade='#7e8896', deep='#4e5664', bounce='#8e98a6')


def monorail(art):
    """🚝 a monorail: a red-and-white train riding on top of a single concrete beam, the beam on a T-shaped pillar."""
    out = [contact_shadow(art, 64, 122, 30, 4, .3)]
    concrete = dict(hi='#ffffff', light='#eceae6', base='#d0ccc4', shade='#a8a298', deep='#7a746a', bounce='#9a9488')
    out.append(path(poly_d(rounded_pts([(56, 84), (72, 84), (74, 122), (54, 122)], 2, 3)), art.tube(concrete, 0, 0, 1, 0)))
    out.append(path(poly_d(rrect_pts(0, 76, 128, 12, 2)), art.lin([(0, concrete['light']), (1, concrete['shade'])])))
    out.append(path(poly_d(rrect_pts(0, 76, 128, 3, 1)), '#ffffff', .7))
    top = [(4, 74), (4, 40), (8, 34), (96, 34), (112, 40), (122, 54), (124, 74)]
    pts = rounded_pts(top, [2, 6, 6, 10, 10, 6, 2], 5)
    out.append(path(poly_d(pts), flat_paint(art, '#f2f5f9', 34, 80, '#8a96aa')))
    out.append(path(poly_d(clip(pts, [(0, 62), (128, 62), (128, 74), (0, 74)])), art.lin([(0, '#ff6a5e'), (1, '#c81a28')])))
    out.append(glass(art, pts, '#ffffff', hl=.4, dots=0, hl_shift=(0, -6)))
    for x in (10, 34, 58, 82):
        out += win_band(art, rrect_pts(x, 42, 18, 14, 3), 42, 56)
    out += win_band(art, rounded_pts([(104, 42), (112, 44), (120, 56), (104, 56)], 2.5, 3), 42, 56)
    out.append(headlight(art, [(118, 64), (123, 64), (123.5, 69), (119, 69)]))
    return out


def mountain_railway(art):
    """🚞 a mountain railway: a small red train climbing the green slope of a mountain on its track."""
    tp, sky = tile(art, ['#7ec0f2', '#cfeafc'], None)          # the scene in a rounded tile, like 🏞️
    out = [sky]
    mt = clip(smooth_pts([(-8, 130), (-8, 80), (30, 62), (70, 30), (86, 18), (100, 24), (136, 44), (136, 130)], 6), tp)
    out.append(path(poly_d(mt), art.lin([(0, '#9ade6a'), (.5, '#4cb04a'), (1, '#2a7a34')], 0, 20, 0, 124, user=True)))
    snow = smooth_pts([(66, 34), (76, 25), (86, 17.5), (100, 23.5), (122, 39), (112, 42), (102, 36), (92, 44), (84, 37), (74, 40)], 3)
    out.append(path(poly_d(clip(snow, tp)), art.lin([(0, '#ffffff'), (1, '#dceaf4')])))
    # the track up the slope
    out.append(path(poly_d(clip(strip_pts([(-8, 124), (136, 52)], 4), tp)), art.lin([(0, '#e6eaf0'), (1, '#6e7684')])))
    t = f'rotate({num(math.degrees(math.atan2(-64, 128)))} 60 92)'
    parts = []
    car = rounded_pts([(26, 60), (94, 60), (94, 90), (26, 90)], [8, 8, 2, 2], 4)
    parts.append(path(poly_d(car), flat_paint(art, '#e8303a', 60, 94)))
    parts.append(path(poly_d(rrect_pts(28, 56, 64, 6, 3)), art.lin([(0, '#f4f6f8'), (1, '#9aa2ae')])))
    for x in (32, 52, 72):
        parts += win_band(art, rrect_pts(x, 66, 14, 12, 3), 66, 78)
    parts.append(glass(art, car, '#ff9a8a', hl=.4, dots=0))
    for x in (38, 82):
        parts += small_wheel(art, x, 92, 6)
    out.append(group(parts, t))
    out += tile_coat(art, tp)
    return out


def tram_car(art):
    """🚋 a tram car from the side: a cream-and-yellow carriage with a rounded roof, open-looking windows, its
    trolley pole up to the overhead wire, small wheels."""
    out = rail(art)
    out.append(rect(0, 4, 128, 2.4, 1.2, '#3a3f48'))
    out.append(path(poly_d(strip_pts([(40, 30), (84, 6)], 2.4)), art.lin([(0, '#6a7280'), (1, '#2a2e36')])))
    out.append(rect(32, 27, 18, 5, 2, '#3a3f48'))
    for x in (30, 98):
        out += bogie(art, x)
    b, pts = coach_body(art, '#ffc21a', x0=6, x1=122, y0=30, y1=96, stripe=(66, 96, '#e8402a'), shade='#c86400')
    out += b
    out.append(path(poly_d(rrect_pts(10, 28, 108, 6, 3)), art.lin([(0, '#9aa2ae'), (1, '#4a525e')])))
    for x in (14, 36, 58, 80, 102):
        out += win_band(art, rrect_pts(x, 40, 14, 20, 3), 40, 60)
    out += crease(art, [(8, 66), (60, 66), (120, 66)], 1.6, '#ffffff', .6, soft=False)
    return out


DRAW = {
    '1f682': locomotive,
    '1f683': railway_car,
    '1f684': high_speed,
    '1f685': bullet_train,
    '1f686': lambda art: front_train(art, '#2fa860', 'train'),
    '1f687': lambda art: front_train(art, '#e8303a', 'metro'),
    '1f688': lambda art: front_train(art, '#1fb0a0', 'light'),
    '1f689': station,
    '1f68a': lambda art: front_train(art, '#ff8a1e', 'tram', shade='#b04a00'),
    '1f69d': monorail,
    '1f69e': mountain_railway,
    '1f68b': tram_car,
}
