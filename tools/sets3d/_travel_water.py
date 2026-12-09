"""SavEmojis Color 3D (style B) — the water: boats and ships seen from the side (bow to the right) on the sea, the
anchor, the ring buoy, the lighthouse."""

from sets3d._travel_k import *  # noqa: F401,F403

NAVY = dict(hi='#6a8ac8', light='#3a5aa0', base='#1f3a7a', shade='#142a5a', deep='#0a1a3a', bounce='#1a3268')
WHITE_M = dict(hi='#ffffff', light='#ffffff', base='#eef2f7', shade='#c4ccd8', deep='#8a96a8', bounce='#b0bac8')
RED = dict(hi='#ffb0a8', light='#ff6a5e', base='#e8303a', shade='#b01826', deep='#760c18', bounce='#c42634')


def sea(art, y=100, x0=0, x1=128, foam=True):
    """The sea under a boat: a band of water with soft wave crests along its top and a light glint."""
    top = []
    n = 16
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        top.append((x, y + 2.5 * math.sin(i * 1.3)))
    pts = smooth_pts(top, 3, closed=False) + [(x1, 126), (x0, 126)]
    out = [path(poly_d(pts), art.lin([(0, '#6fd0f5'), (.4, '#2fa4e6'), (1, '#1a6ec0')], 0, y - 3, 0, 126, user=True))]
    if foam:
        crest = [(x, yy) for x, yy in smooth_pts(top, 3, closed=False)]
        out.append(path(poly_d(strip_pts(crest, 3, 3)), '#ffffff', .6))
    for x, yy, w in ((20, y + 12, 14), (70, y + 18, 18), (104, y + 10, 12)):
        out.append(path(capsule_d((x - w / 2, yy), (x + w / 2, yy), 1.4), '#ffffff', .45))
    return out


def hull(art, pts, m, y0, y1):
    return path(poly_d(pts), art.lin([(0, m['light']), (.35, m['base']), (1, m['shade'])], 0, y0, 0, y1, user=True))


# ---------------------------------------------------------------- sail and paddle

def sailboat(art):
    """⛵ a sailing boat: the white hull with a red band, the mast, the big mainsail and the jib bellied by the wind,
    a little pennant on top."""
    out = []
    out.append(path(capsule_d((62, 4), (62, 92), 2.2), art.tube(dict(WHITE_M, base='#c8a070', shade='#8a6030'), 0, 0, 1, 0)))
    out.append(path(poly_d([(62, 2), (78, 6.5), (62, 11)]), art.lin([(0, '#ff6a5e'), (1, '#c81a28')])))
    sail = dict(hi='#ffffff', light='#ffffff', base='#eef1f5', shade='#b4c0d0', deep='#8a98ae', bounce='#b8c2d0')
    # big sails bellied by the wind: the mainsail behind the mast, the jib ahead of it
    main = smooth_pts([(58, 8), (38, 40), (8, 86), (34, 85), (58, 86)], 6)
    out.append(path(poly_d([(x + 1.5, y + 2) for x, y in main]), '#1a2a4a', .14))
    out.append(path(poly_d(main), art.lin([(0, sail['deep']), (.35, sail['hi']), (.8, sail['base']), (1, sail['shade'])], 8, 0, 58, 0, user=True)))
    out += crease(art, [(54, 20), (42, 50), (26, 80)], 2.4, '#7a88a0', .3)
    jib = smooth_pts([(66, 12), (92, 50), (116, 86), (88, 86), (66, 86)], 6)
    out.append(path(poly_d([(x + 1.5, y + 2) for x, y in jib]), '#1a2a4a', .14))
    out.append(path(poly_d(jib), art.lin([(0, sail['hi']), (.55, sail['base']), (1, sail['deep'])], 66, 0, 116, 0, user=True)))
    out.append(path(poly_d(clip(main, [(0, 78), (128, 78), (128, 86), (0, 86)])), art.lin([(0, '#5a9aff'), (1, '#1a4ab8')])))
    out.append(path(poly_d(clip(jib, [(0, 78), (128, 78), (128, 86), (0, 86)])), art.lin([(0, '#5a9aff'), (1, '#1a4ab8')])))
    out.append(glass(art, main, '#ffffff', hl=.35, dots=0, edge=.25))
    out.append(glass(art, jib, '#ffffff', hl=.3, dots=0, edge=.25))
    h = smooth_pts([(6, 88), (122, 88), (112, 104), (96, 110), (24, 110), (14, 102)], 4)
    out.append(hull(art, h, WHITE_M, 88, 110))
    out.append(path(poly_d(clip(h, [(0, 95), (128, 95), (128, 100), (0, 100)])), art.lin([(0, '#ff6a5e'), (1, '#c81a28')])))
    out.append(glass(art, h, '#ffffff', hl=.4, dots=1))
    return sea(art, 102) + scale_about(out, .92, 64, 102)


def canoe(art):
    """🛶 a wooden canoe on the water: the long hull curving up at both ends, its gunwale, a paddle across it."""
    out = []
    wood = dict(hi='#f0c890', light='#d8a060', base='#b8783e', shade='#8a5224', deep='#5a3212', bounce='#9a6230')
    out += sea(art, 98)
    h = smooth_pts([(4, 66), (16, 78), (40, 82), (88, 82), (112, 78), (124, 66), (120, 84), (104, 100), (24, 100), (8, 84)], 6)
    out.append(path(poly_d(h), art.lin([(0, wood['light']), (.4, wood['base']), (1, wood['shade'])], 0, 66, 0, 100, user=True)))
    out.append(path(smooth_d([(4, 66), (16, 78), (40, 82), (88, 82), (112, 78), (124, 66), (122, 72), (110, 82), (88, 86), (40, 86),
                              (18, 82), (6, 72)], k=.8), art.lin([(0, '#ffd8a0'), (1, wood['base'])])))
    out += crease(art, [(14, 90), (64, 94), (114, 90)], 1.6, wood['deep'], .35)
    out.append(glass(art, h, '#ffd090', hl=.4, dots=0))
    # the paddle held over the near side: the shaft in front of the hull, the blade dipping into the water in front
    out.append(path(capsule_d((30, 40), (94, 98), 2.4), art.tube(wood, 0, 0, 1, 0)))
    blade = smooth_pts([(88, 94), (100, 97), (110, 112), (103, 117), (92, 104)], 4)
    out.append(path(poly_d(blade), art.lin([(0, wood['light']), (1, wood['shade'])], 0, 0, 1, 1)))
    out.append(path(poly_d(clip(blade, [(80, 106), (128, 106), (128, 126), (80, 126)])), '#2fa4e6', .55))
    out.append(path(capsule_d((24, 34), (36, 46), 3), art.tube(wood, 0, 0, 1, 0)))
    return out[:5] + scale_about(out[5:], .93, 64, 98)


# ---------------------------------------------------------------- motor boats

def speedboat(art):
    """🚤 a speedboat skimming the water: the sleek white hull with a red stripe raised at the bow, the windscreen,
    the white spray and wake behind it."""
    out = sea(art, 96)
    # wake and spray
    out.append(path(smooth_d([(0, 92), (30, 88), (50, 96), (40, 104), (0, 104)], k=.7), art.lin([(0, '#ffffff', 0), (1, '#ffffff', .9)], 0, 0, 1, 0)))
    for x, y, r in ((30, 84, 4), (20, 80, 3), (40, 80, 3), (12, 86, 2.6)):
        out.append(circle(x, y, r, art.ball(dict(WHITE_M, shade='#bfe6fa'))))
    t = 'rotate(-7 64 80)'
    parts = []
    # the windscreen
    parts.append(path(poly_d(rounded_pts([(62, 64), (74, 50), (82, 50), (84, 64)], 2, 3)), art.lin([(0, '#cfeaff', .9), (1, '#4a8ac8', .9)])))
    parts.append(path(poly_d(strip_pts([(74, 50), (82, 50)], 2)), '#3a3f48'))
    h = smooth_pts([(30, 64), (102, 64), (124, 70), (112, 84), (40, 88), (32, 84)], 5)
    parts.append(hull(art, h, WHITE_M, 62, 88))
    parts.append(path(poly_d(clip(h, [(0, 74), (128, 74), (128, 79), (0, 79)])), art.lin([(0, '#ff6a5e'), (1, '#c81a28')])))
    parts.append(path(poly_d(rrect_pts(36, 62, 64, 4, 2)), art.lin([(0, '#5a606a'), (1, '#1e2228')])))
    parts.append(glass(art, h, '#ffffff', hl=.45, dots=1))
    out.append(group(parts, t))
    out.append(path(smooth_d([(40, 98), (70, 92), (110, 92), (122, 98), (90, 100)], k=.7), '#ffffff', .7))
    return out


def motor_boat(art):
    """🛥️ a motor yacht: the long white hull with its dark band of windows, the cabin and flybridge stepped on top,
    the navy boot stripe."""
    out = sea(art, 100)
    h = smooth_pts([(6, 76), (118, 76), (126, 72), (116, 92), (100, 104), (16, 104), (8, 94)], 5)
    # superstructure: cabin, then flybridge with its windscreen and rail
    cab = rounded_pts([(20, 76), (24, 56), (84, 56), (100, 76)], [2, 4, 8, 2], 4)
    out.append(path(poly_d(cab), art.lin([(0, '#ffffff'), (1, '#c4ccd8')], 0, 56, 0, 76, user=True)))
    out += win_band(art, rounded_pts([(28, 60), (82, 60), (94, 72), (26, 72)], 2.5, 3), 60, 72)
    fly = rounded_pts([(32, 56), (36, 42), (66, 42), (74, 56)], [2, 4, 6, 2], 4)
    out.append(path(poly_d(fly), art.lin([(0, '#ffffff'), (1, '#c4ccd8')], 0, 42, 0, 56, user=True)))
    out += win_band(art, rounded_pts([(56, 44), (64, 44), (70, 54), (56, 54)], 2, 3), 44, 54)
    out.append(path(poly_d(strip_pts([(38, 36), (64, 36)], 2)), '#9aa2ae'))
    out.append(hull(art, h, WHITE_M, 74, 104))
    out.append(path(poly_d(clip(h, [(0, 92), (128, 92), (128, 98), (0, 98)])), art.lin([(0, '#3a5aa0'), (1, '#142a5a')])))
    for x in range(30, 100, 14):
        out.append(path(poly_d(rrect_pts(x, 81, 7, 4, 2)), '#2a4a7a'))
    out.append(glass(art, h, '#ffffff', hl=.4, dots=1))
    out.append(glass(art, cab, '#ffffff', hl=.3, dots=0))
    return out[:5] + scale_about(out[5:], 0.93, 64, 100)


def ferry(art):
    """⛴️ a ferry: a broad hull open at the car deck, the white passenger decks with their windows, the bridge and
    a single funnel."""
    out = sea(art, 102)
    # funnel
    out.append(path(poly_d(rounded_pts([(64, 40), (68, 22), (82, 22), (82, 40)], 2, 3)), art.lin([(0, '#ffd86a'), (1, '#e8a01a')], 0, 0, 1, 0)))
    out.append(path(poly_d(rrect_pts(67, 20, 16, 5, 1.5)), '#1e2228'))
    decks = rounded_pts([(16, 74), (20, 40), (100, 40), (112, 74)], [2, 4, 6, 2], 4)
    out.append(path(poly_d(decks), art.lin([(0, '#ffffff'), (1, '#c4ccd8')], 0, 40, 0, 74, user=True)))
    out.append(path(poly_d(rounded_pts([(84, 40), (88, 32), (104, 32), (108, 40)], 2, 3)), art.lin([(0, '#ffffff'), (1, '#c4ccd8')])))
    out += win_band(art, rrect_pts(90, 34, 14, 4, 1.5), 34, 38)
    for y in (46, 58):
        for x in range(26, 104, 10):
            out.append(path(poly_d(rrect_pts(x, y, 7, 7, 1.5)), sky_glass(art, y, y + 7)))
    h = smooth_pts([(6, 74), (122, 74), (114, 100), (104, 108), (16, 108), (10, 98)], 4)
    out.append(hull(art, h, dict(WHITE_M, base='#2f7fe6', light='#6fb2ff', shade='#1d5fc0'), 74, 108))
    out.append(path(poly_d(rrect_pts(36, 80, 56, 14, 3)), art.lin([(0, '#1a2a48'), (1, '#0a1428')])))
    out.append(path(poly_d(clip(h, [(0, 74), (128, 74), (128, 77), (0, 77)])), '#ffffff', .8))
    out.append(glass(art, h, '#9cd0ff', hl=.4, dots=1))
    return out[:5] + scale_about(out[5:], 0.93, 64, 102)


def passenger_ship(art):
    """🛳️ a cruise ship: the tall white hull, many decks of windows stepped back, the blue funnel aft, the bow
    rising at the right."""
    out = sea(art, 104)
    out.append(path(poly_d(rounded_pts([(26, 30), (30, 14), (46, 14), (48, 30)], 2, 3)), art.lin([(0, '#5a9aff'), (1, '#1a4ab8')], 0, 0, 1, 0)))
    out.append(path(poly_d(rrect_pts(29, 12, 18, 5, 1.5)), '#1e2228'))
    tiers = [((12, 64), (104, 64), 52), ((18, 52), (92, 52), 41), ((22, 41), (80, 41), 30)]
    for (x0, yb), (x1, _), yt in tiers[::-1]:
        tp = rounded_pts([(x0, yb), (x0 + 3, yt), (x1 - 6, yt), (x1, yb)], [1, 3, 6, 1], 4)
        out.append(path(poly_d(tp), art.lin([(0, '#ffffff'), (1, '#cfd6e0')], 0, yt, 0, yb, user=True)))
        out.append(path(poly_d(rrect_pts(x0 + 4, yt + 4, x1 - x0 - 12, 4, 2)), sky_glass(art, yt + 4, yt + 8)))
    h = smooth_pts([(4, 64), (110, 64), (126, 56), (118, 90), (108, 108), (14, 108), (6, 96)], 4)
    out.append(hull(art, h, WHITE_M, 56, 108))
    for y in (72, 82):
        for x in range(14, 112, 8):
            out.append(circle(x, y, 1.9, '#2a4a7a'))
    out.append(path(poly_d(clip(h, [(0, 96), (128, 96), (128, 110), (0, 110)])), art.lin([(0, '#3a5aa0'), (1, '#142a5a')])))
    out.append(glass(art, h, '#ffffff', hl=.4, dots=1))
    return out[:5] + scale_about(out[5:], 0.93, 64, 104)


def ship(art):
    """🚢 an ocean liner of the old kind: the long black hull with a red waterline, the white superstructure with its
    portholes, two red funnels with black tops."""
    out = sea(art, 104)
    for x in (40, 70):
        out.append(path(poly_d(rounded_pts([(x, 52), (x + 3, 24), (x + 17, 24), (x + 18, 52)], 2, 3)),
                        art.lin([(0, '#ff6a5e'), (.6, '#e8303a'), (1, '#a8141e')], x, 0, x + 18, 0, user=True)))
        out.append(path(poly_d(rounded_pts([(x + 2.6, 30), (x + 3, 22), (x + 17, 22), (x + 17.4, 30)], 1.5, 3)), '#1e2228'))
    sup = rounded_pts([(20, 70), (24, 50), (98, 50), (104, 70)], [2, 3, 3, 2], 4)
    out.append(path(poly_d(sup), art.lin([(0, '#ffffff'), (1, '#cfd6e0')], 0, 50, 0, 70, user=True)))
    for x in range(30, 98, 9):
        out.append(path(poly_d(rrect_pts(x, 56, 5, 6, 1.5)), sky_glass(art, 56, 62)))
    h = smooth_pts([(8, 68), (114, 68), (124, 60), (117, 92), (108, 108), (16, 108), (9, 96)], 4)
    blk = dict(hi='#8a929e', light='#5a606a', base='#2a2e36', shade='#1a1d22', deep='#0a0c10', bounce='#22262c')
    out.append(hull(art, h, blk, 60, 108))
    out.append(path(poly_d(clip(h, [(0, 98), (128, 98), (128, 110), (0, 110)])), art.lin([(0, '#e8303a'), (1, '#8a0e18')])))
    out.append(path(poly_d(clip(h, [(0, 68), (128, 68), (128, 71), (0, 71)])), '#ffffff', .85))
    for x in range(16, 112, 10):
        out.append(circle(x, 80, 1.9, '#fff2b0', .9))
    out.append(glass(art, h, '#9aa2ae', hl=.35, dots=1))
    return out[:5] + scale_about(out[5:], 0.94, 64, 104)


# ---------------------------------------------------------------- anchor, buoy, lighthouse

def anchor(art):
    """⚓ an anchor in dark steel: the ring, the stock across the shank, the curved arms ending in pointed flukes,
    all ONE solid."""
    d = 'M51 15a13 13 0 1 0 26 0a13 13 0 1 0 -26 0ZM57.5 15a6.5 6.5 0 1 1 13 0a6.5 6.5 0 1 1 -13 0Z'
    d += capsule_d((36, 36), (92, 36), 5.6)
    d += capsule_d((64, 27), (64, 114), 7.4, 6)
    arm = [polar(64, 70, 46, a) for a in range(160, 19, -8)]
    d += poly_d(rounded_pts(strip_pts(arm, 13, 13), 2, 2))
    for a, sgn in ((22, 1), (158, -1)):      # each arm ends in a clean arrow-shaped fluke, the two mirrored
        tip = polar(64, 70, 46, a)
        ux, uy = .37 * sgn, -.93
        nx, ny = -uy * sgn, ux * sgn
        apex = (tip[0] + ux * 19, tip[1] + uy * 19)
        d += poly_d([apex, (tip[0] - ux * 5 + nx * 11, tip[1] - uy * 5 + ny * 11), (tip[0] + ux * 2, tip[1] + uy * 2),
                     (tip[0] - ux * 5 - nx * 11, tip[1] - uy * 5 - ny * 11)])
    m = dict(hi='#9fb4d0', light='#6a82a8', base='#3a5480', shade='#243a60', deep='#14223e', bounce='#2a426c')
    out = [path(d, '#0a1428', .18, transform='translate(2 3)')]
    out.append(path(d, art.lin([(0, m['hi']), (.3, m['light']), (.65, m['base']), (1, m['shade'])], 20, 10, 108, 118, user=True)))
    out.append(path(d, art.lin([(0, '#ffffff', .0), (.45, '#ffffff', .0), (.5, '#ffffff', .25), (.6, '#ffffff', 0)], 40, 0, 88, 0, user=True)))
    return out


def ring_buoy(art):
    """🛟 a life ring: a thick torus in red and white quarters, the rope looped round it."""
    cx, cy, R, r = 64, 64, 54, 26
    ring0 = 1
    ring = f'M{cx - R} {cy}a{R} {R} 0 1 0 {2 * R} 0a{R} {R} 0 1 0 {-2 * R} 0ZM{cx - r} {cy}a{r} {r} 0 1 1 {2 * r} 0a{r} {r} 0 1 1 {-2 * r} 0Z'
    out = [path(ring, '#0a1a3a', .18, transform='translate(2 4)', evenodd=True)]
    out.append(path(ring, art.rad([(0, '#ff6a5e'), (1, '#c81a28')]), evenodd=True))
    # white quarters
    for a0 in (0, 180):
        a1 = a0 + 90
        pts = ellipse_pts(cx, cy, R, R, 12, a0=a0 - 45 + 0, a1=a0 + 45) + ellipse_pts(cx, cy, r, r, 12, a0=a0 + 45, a1=a0 - 45)
        out.append(path(poly_d(pts), art.lin([(0, '#ffffff'), (1, '#d6dce4')], 0, 0, 1, 1)))
    # the torus shading: light on the outer top left and the inner bottom right, shade opposite
    out.append(path(ring, art.rad([(0, '#000000', 0), (r / R * .98, '#000000', .25), (r / R + .12, '#ffffff', .35), (.8, '#ffffff', 0),
                                   (.93, '#000000', .1), (1, '#000000', .3)], .5, .5, .5, fx=.42, fy=.4), evenodd=True))
    out.append(path(ring, art.lin([(0, '#ffffff', .35), (.45, '#ffffff', 0), (.6, '#000000', 0), (1, '#000000', .25)], 0, 0, 1, 1), evenodd=True))
    # the rope running round the ring, and its loops
    rope = f'M{cx - R + 5.2} {cy}a{R - 5.2} {R - 5.2} 0 1 0 {2 * (R - 5.2)} 0a{R - 5.2} {R - 5.2} 0 1 0 {-2 * (R - 5.2)} 0Z' + \
           f'M{cx - R + 7.8} {cy}a{R - 7.8} {R - 7.8} 0 1 1 {2 * (R - 7.8)} 0a{R - 7.8} {R - 7.8} 0 1 1 {-2 * (R - 7.8)} 0Z'
    out.append(path(rope, art.lin([(0, '#f4e2c0'), (1, '#b8955a')], 0, 0, 1, 1), evenodd=True))
    for a in (0, 90, 180, 270):
        p0, p1 = polar(cx, cy, R - 3, a - 8), polar(cx, cy, R - 3, a + 8)
        out.append(path(poly_d(strip_pts(smooth_pts([p0, polar(cx, cy, R + 4, a), p1], 4, closed=False), 3)),
                        art.lin([(0, '#f4e2c0'), (1, '#b8955a')])))
    out.append(glass(art, circle_pts(cx, cy, R), '#ffb0a8', element=lambda f: path(ring, f, evenodd=True), hl=.45, dots=1))
    return out


def lighthouse(art):
    """🛙 a lighthouse on its rocks: the tapering tower in red and white bands, the gallery, the glass lantern
    room with the light shining out, the dark cap."""
    out = [glow(art, 64, 24, 36, '#fff2a0', .5)]
    for s in (-1, 1):
        beam = [(64 + s * 8, 20), (64 + s * 62, 6), (64 + s * 62, 40), (64 + s * 8, 28)]
        out.append(path(poly_d(beam), art.lin([(0, '#fff6c0', .7), (1, '#fff6c0', 0)], 64 + s * 8, 0, 64 + s * 62, 0, user=True)))
    out += [path(poly_d(p), art.lin([(0, '#6fd0f5'), (1, '#1a6ec0')], 0, 104, 0, 126, user=True))
            for p in [[(0, 110), (128, 108), (128, 126), (0, 126)]]]
    rock = smooth_pts([(20, 116), (30, 100), (52, 94), (80, 94), (100, 100), (110, 116)], 4)
    out.append(path(poly_d(rock), art.ball(dict(hi='#a8a49a', light='#8a8478', base='#6a6458', shade='#4a4438', deep='#2a2418',
                                                  bounce='#5a5448'), .38, .3, .8)))
    tower = [(50, 40), (78, 40), (86, 100), (42, 100)]
    out.append(path(poly_d(tower), art.lin([(0, '#e6eaf0'), (.3, '#ffffff'), (.7, '#dfe4ea'), (1, '#9aa4b4')], 42, 0, 86, 0, user=True)))
    for y0, y1 in ((52, 64), (76, 88)):
        band = clip([(0, y0), (128, y0), (128, y1), (0, y1)], tower)
        out.append(path(poly_d(band), art.lin([(0, '#ff6a5e'), (.3, '#ff8a7a'), (.7, '#e8303a'), (1, '#a8141e')], 42, 0, 86, 0, user=True)))
    out.append(path(poly_d(rrect_pts(40, 92, 48, 8, 2)), art.lin([(0, '#e6eaf0'), (1, '#8a929e')])))
    out.append(path(poly_d(rrect_pts(60, 82, 8, 12, 3)), art.lin([(0, '#5a3a20'), (1, '#2a1a0a')])))
    out.append(glass(art, tower, '#ffffff', hl=.4, dots=0))
    # gallery, lantern, cap
    out.append(path(poly_d(rrect_pts(44, 36, 40, 6, 2)), art.lin([(0, '#5a606a'), (1, '#1e2228')])))
    out.append(path(poly_d(rrect_pts(53, 16, 22, 20, 2)), art.rad([(0, '#ffffff'), (.5, '#fff2a0'), (1, '#ffc21a')])))
    for x in (59, 64, 69):
        out.append(rect(x - .7, 16, 1.4, 20, .5, '#3a3f48', .6))
    out.append(path(poly_d([(50, 17), (64, 4), (78, 17)]), art.lin([(0, '#ff6a5e'), (1, '#a8141e')], 0, 0, 1, 1)))
    out.append(circle(64, 4, 2.2, art.ball(DARK)))
    return out


DRAW = {
    '26f5': sailboat,
    '1f6f6': canoe,
    '1f6a4': speedboat,
    '1f6e5': motor_boat,
    '26f4': ferry,
    '1f6f3': passenger_ship,
    '1f6a2': ship,
    '2693': anchor,
    '1f6df': ring_buoy,
    '1f6d9': lighthouse,
}
