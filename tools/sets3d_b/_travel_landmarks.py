"""SavEmojis Color 3D (style B) — landmarks and religious places (castles, the wedding chapel, Tokyo Tower, the
Statue of Liberty, church, mosque, Hindu temple, synagogue, Shinto shrine, Kaaba) and the fun places (fountain,
tent, circus, carousel horse, slide, ferris wheel, roller coaster, barber pole, hot springs, stadium)."""

from sets3d_b._travel_k import *  # noqa: F401,F403
from sets3d_b._travel_buildings import (paving, lawn, tower_block, front_wall, side_wall, window, door, house_p, grid,
                                        side_grid, heart_shape)

STONE = dict(hi='#f4f0e6', light='#ddd6c6', base='#c4baa6', shade='#9a907c', deep='#6a604e', bounce='#a89e8a')


def cone_roof(art, cx, base_y, r, h, m):
    """A conical tower roof seen from the front: lit on the left, a soft dark edge at its base."""
    pts = [(cx - r - 2, base_y), (cx, base_y - h), (cx + r + 2, base_y)]
    pts = smooth_pts([(cx - r - 2, base_y), (cx - r * .4, base_y - h * .55), (cx, base_y - h), (cx + r * .4, base_y - h * .55),
                      (cx + r + 2, base_y), (cx, base_y + 3)], 4)
    return [path(poly_d(pts), art.lin([(0, m['light']), (.3, m['hi']), (.6, m['base']), (1, m['shade'])], cx - r, 0, cx + r, 0, user=True))]


def crenels(art, x0, x1, y, h=6, n=5, fill=None):
    out = []
    w = (x1 - x0) / (2 * n - 1)
    for i in range(n):
        out.append(rect(x0 + 2 * i * w, y - h, w, h + .5, .6, fill))
    return out


def castle(art):
    """🏰 a castle: the stone curtain wall with its battlements and the arched gate, two round towers with red
    conical roofs and flags, the taller keep behind."""
    red = dict(hi='#ffb0a0', light='#ff6a54', base='#e0402e', shade='#a82a1c', deep='#6e180e', bounce='#c03a28')
    out = slab(art, 12, 112, 114, .45, m=(4, 2, .55, .2))
    stone_f = art.lin([(0, STONE['hi']), (.5, STONE['light']), (1, STONE['base'])], 0, 0, 1, 1)
    tube = lambda x0, x1: art.tube(STONE, x0, 0, x1, 0, user=True)
    # the keep behind
    out.append(rect(48, 30, 32, 50, 0, tube(48, 80)))
    out += crenels(art, 47, 81, 30, 6, 4, tube(48, 80))
    out += cone_roof(art, 64, 24, 14, 22, red)[:0]
    out.append(path(poly_d(rrect_pts(60, 40, 8, 12, 4)), '#3a2e24'))
    # the wall
    out.append(rect(22, 60, 84, 54, 0, stone_f))
    out += crenels(art, 22, 106, 60, 7, 7, stone_f)
    out.append(path(smooth_d([(52, 114), (52, 88), (64, 78), (76, 88), (76, 114)], k=.8), art.lin([(0, '#5a4430'), (1, '#2a1a0e')])))
    for x in range(54, 76, 5):
        out.append(rect(x, 84, 1.4, 30, 0, '#8a929e', .7))
    # towers
    for cx in (20, 108):
        out.append(rect(cx - 13, 44, 26, 70, 2, tube(cx - 13, cx + 13)))
        out += crenels(art, cx - 14, cx + 14, 44, 5, 3, tube(cx - 14, cx + 14))
        out += cone_roof(art, cx, 40, 15, 30, red)
        out.append(path(poly_d(rrect_pts(cx - 3, 62, 6, 12, 3)), '#3a2e24'))
        out.append(path(capsule_d((cx, 2), (cx, 12), .9), '#5a626e'))
        out.append(path(poly_d([(cx, 2), (cx + 11, 5), (cx, 8)]), art.lin([(0, '#5a9aff'), (1, '#1a4ab8')])))
    out.append(glass(art, [(6, 44), (122, 44), (122, 114), (6, 114)], '#ffffff', hl=.3, dots=0, edge=0))
    return out


def jp_castle(art):
    """🏯 a Japanese castle: the sloping stone base, three white tiers stepping up, each under a dark curved roof
    with upturned eaves, the gold ornaments on the ridge."""
    out = slab(art, 20, 104, 115, .45, m=(4, 4, .5, .2), t=3.5)
    roof = dict(hi='#8aa0b8', light='#5a7088', base='#3a4c62', shade='#26364a', deep='#14202e', bounce='#2e4258')
    base = [(18, 116), (28, 82), (100, 82), (110, 116)]
    out.append(path(poly_d(base), art.lin([(0, '#c8c0b0'), (.5, '#9a9282'), (1, '#6a6252')], 0, 0, 1, 0)))
    for y in (92, 102, 112):
        out.append(path(poly_d(strip_pts([(28 - (y - 82) * .3, y), (100 + (y - 82) * .3, y)], 1)), '#5a5242', .45))
    tiers = [(32, 96, 64, 80), (40, 88, 44, 58), (48, 80, 26, 38)]
    for i, (x0, x1, yt, yb) in enumerate(tiers):
        out.append(rect(x0, yt, x1 - x0, yb - yt, 0, art.lin([(0, '#ffffff'), (1, '#dfe2e6')], 0, 0, 1, 1)))
        for k in range(2 if i < 2 else 1):
            wx = x0 + 6 + k * (x1 - x0 - 18)
            out.append(rect(wx, yt + 4, 6, 6, .6, '#2a3444'))
        # the roof over this tier: wide eaves curving up at the ends
        ex = 12 - i * 2
        rp = smooth_pts([(x0 - ex - 2, yt - 2), (x0 - ex * .3, yt + 2), ((x0 + x1) / 2, yt + 3), (x1 + ex * .3, yt + 2), (x1 + ex + 2, yt - 2),
                         (x1 - 2, yt - 10), ((x0 + x1) / 2, yt - 12), (x0 + 2, yt - 10)], 4)
        out.append(path(poly_d(rp), art.lin([(0, roof['hi']), (.4, roof['base']), (1, roof['shade'])], 0, 0, 0, 1)))
        out.append(glass(art, rp, '#c8d8e8', hl=.35, dots=0, edge=.15))
    # the top roof with its gable and gold fish ornaments
    top = smooth_pts([(42, 26), (52, 14), (64, 10), (76, 14), (86, 26), (64, 22)], 4)
    out.append(path(poly_d(top), art.lin([(0, roof['hi']), (1, roof['shade'])])))
    for x in (50, 78):
        out.append(path(smooth_d([(x - 3, 14), (x, 6), (x + 3, 14)], k=.6), art.ball(GOLD)))
    return out


def wedding(art):
    """💒 a wedding chapel: white walls, a pink roof, a little bell tower with a red heart on top."""
    pink = dict(hi='#ffd0e0', light='#ff9ac0', base='#f06a9a', shade='#c8487a', deep='#8a2a50', bounce='#d8508a')
    out = slab(art, 20, 88, 114, 1.0, m=(8, 4, 0.52, .12), walk=(44, 62))
    parts = house_p(art, pink, ('#ffffff', '#f2eef0', '#dcd4d8', '#b8aeb4'), chimney=False, door_c='#c8487a')
    out += parts
    # bell tower on the ridge
    tx = 54
    out.append(path(poly_d(rrect_pts(tx - 7, 16, 14, 18, 1)), art.lin([(0, '#ffffff'), (1, '#dcd4d8')], 0, 0, 1, 0)))
    out.append(path(smooth_d([(tx - 4, 34), (tx - 4, 26), (tx, 22), (tx + 4, 26), (tx + 4, 34)], k=.8), '#6a4a5a'))
    out.append(circle(tx, 30, 2.6, art.ball(GOLD)))
    out.append(path(poly_d([(tx - 10, 17), (tx, 6), (tx + 10, 17)]), art.lin([(0, pink['light']), (1, pink['shade'])], 0, 0, 1, 1)))
    out.append(glow(art, tx, 10, 15, '#ff6a9a', .5))
    out += heart3d(art, tx, 10, 8.4)
    return out


def tokyo_tower(art):
    """🗼 Tokyo Tower: a steel lattice tower painted in bands of international orange and white. Four legs spread
    wide at the foot with a big open arch between them; above it the lattice tapers in bays braced with crosses,
    the two-storey main deck a third of the way up, the small top deck, the striped antenna."""
    out = slab(art, 22, 100, 117, .45, STONE_GROUND, m=(4, 4, .45, .2), t=3.5)

    def hw(y):                                   # half width of the tower at height y
        if y <= 34:
            return 5 + (y - 22) * .2
        t = (y - 34) / (118 - 34)
        return 7.4 + 40 * t ** 1.9

    def leg(y):
        return 1.6 + 3 * (y - 22) / 96 + (6 * ((y - 80) / 38) ** 1.3 if y > 80 else 0)
    d = ''
    # the two legs (outer edges), as one strip each
    ys = list(range(22, 119, 4)) + [118]
    for s_ in (-1, 1):
        outer = [(64 + s_ * hw(y), y) for y in ys]
        inner = [(64 + s_ * (hw(y) - leg(y)), y) for y in ys][::-1]
        d += poly_d(outer + inner) if s_ < 0 else poly_d(outer[::-1] + inner[::-1])
    # bays: girders at these heights, a cross in each bay
    levels = [34, 40, 46, 52, 58, 68, 74, 80]
    web = []
    for y in levels:
        w = hw(y) - leg(y) * .5
        d += poly_d([(64 - w, y - 1), (64 + w, y - 1), (64 + w, y + 1), (64 - w, y + 1)])
    for y0, y1 in zip(levels, levels[1:]):
        a0, a1 = hw(y0) - leg(y0) * .6, hw(y1) - leg(y1) * .6
        t = 1 + (y1 - 34) / 70
        d += poly_d(strip_pts([(64 - a0, y0), (64 + a1, y1)], t))
        d += poly_d(strip_pts([(64 + a0, y0), (64 - a1, y1)], t))
    # the arch between the legs at the foot, with braces from the legs up to it
    arch = [(64 + (hw(104) - leg(104) + .5) * math.cos(math.radians(a)), 104 - 20 * math.sin(math.radians(a))) for a in range(0, 181, 10)]
    d += poly_d(strip_pts(arch, 2.8))
    for s_ in (-1, 1):
        for ya, yb, xb in ((80, 88, 20), (88, 96, 28)):
            d += poly_d(strip_pts([(64 + s_ * (hw(ya) - 2), ya), (64 + s_ * (hw(yb) - 3), yb)], 1.6))
            d += poly_d(strip_pts([(64 + s_ * (hw(ya) - 2), ya + 4), (64 + s_ * xb * .5, 84.5)], 1.3))
    # each leg is a lattice too: an inner chord and a zig-zag between the chords
    for s_ in (-1, 1):
        inner = [(64 + s_ * (hw(y) - leg(y) - 1.2), y) for y in range(84, 119, 2)]
        zz = []
        for i, y in enumerate(range(84, 119, 6)):
            zz.append((64 + s_ * (hw(y) - (leg(y) if i % 2 else 0) - .8), y))
        d += poly_d(strip_pts(zz, 1.1))
    # the web of the lattice seen through itself: a faint fill of the bays keeps the silhouette whole
    sil = [(64 - hw(y), y) for y in range(30, 81, 5)] + [(64 + hw(y), y) for y in range(80, 29, -5)]
    out.append(path(poly_d(sil), '#ff8a5a', .22))
    out.append(path(d, '#5a2a1a', .4, transform='translate(.8 .8)'))
    # orange and white bands (as on the real tower), one paint for the whole lattice, lit from the left
    bands = [(22, 'w'), (30, 'o'), (37, 'w'), (44, 'o'), (51, 'w'), (66, 'o'), (77, 'w'), (88, 'o'), (124, None)]
    stops = []
    for (y0, c), (y1, _) in zip(bands, bands[1:]):
        col = '#ff5a1e' if c == 'o' else '#f6f3f0'
        stops += [((y0 - 22) / 102, col), ((y1 - 22) / 102 - .0005, col)]
    out.append(path(d, art.lin(stops, 0, 22, 0, 124, user=True)))
    out.append(path(d, art.lin([(0, '#ffffff', .25), (.35, '#ffffff', 0), (.55, '#000000', 0), (1, '#3a0a00', .4)], 16, 0, 112, 0, user=True)))
    # the main deck (two storeys of glass) and the top deck
    for y, w, h in ((58, hw(58) + 5, 10), (30, hw(30) + 3.5, 6)):
        out.append(path(poly_d(rrect_pts(64 - w, y, 2 * w, h, 1.6)), art.lin([(0, '#ffffff'), (.5, '#e2e6ec'), (1, '#9aa4b2')], 64 - w, 0, 64 + w, 0, user=True)))
        for k in range(1 if h < 8 else 2):
            out.append(rect(64 - w + 1.6, y + 1.6 + k * 4.4, 2 * w - 3.2, 2.4, .6, art.lin([(0, '#bfe6ff'), (1, '#2f6aa8')], 0, 0, 1, 0)))
    # the antenna, striped
    ant = [(62.2, 30), (63.4, 2), (64.6, 2), (65.8, 30)]
    stops = []
    for i in range(7):
        col = '#ff5a1e' if i % 2 else '#fbfbfb'
        stops += [(i / 7, col), ((i + 1) / 7 - .001, col)]
    out.append(path(poly_d(ant), art.lin(stops, 0, 2, 0, 30, user=True)))
    out.append(path(poly_d(ant), art.lin([(0, '#ffffff', .2), (1, '#000000', .3)], 62, 0, 66, 0, user=True)))
    return out


def clip_strip(shape, y0, y1):
    """The part of a (concave) silhouette between two heights, by keeping the points inside and the crossings."""
    out = []
    n = len(shape)
    for i in range(n):
        a, b = shape[i], shape[(i + 1) % n]
        ina = y0 <= a[1] <= y1
        if ina:
            out.append(a)
        for yc in (y0, y1):
            if (a[1] - yc) * (b[1] - yc) < 0:
                t = (yc - a[1]) / (b[1] - a[1])
                out.append((a[0] + (b[0] - a[0]) * t, yc))
    return out


def liberty(art):
    """🗽 the Statue of Liberty: the green copper figure in her long robe on a stone pedestal; her right arm raised
    high holding the torch with its golden flame, the crown of seven spikes, the tablet held against her left side."""
    cu = dict(hi='#d0f6e4', light='#86d8b8', base='#46b090', shade='#2a8a70', deep='#155a4a', bounce='#2a8a74')
    out = [contact_shadow(art, 64, 122, 34, 4, .3)]
    # pedestal
    out.append(path(poly_d([(42, 123), (46, 106), (82, 106), (86, 123)]), art.lin([(0, '#f4ead4'), (.55, '#d4c6a8'), (1, '#9a8c70')], 42, 0, 86, 0, user=True)))
    out.append(path(poly_d(rrect_pts(40, 102, 48, 6, 1.5)), art.lin([(0, '#fff8e8'), (1, '#c8b898')])))
    # the figure as ONE solid: robe, raised arm, forearm holding the tablet, head, crown spikes
    robe = smooth_pts([(46, 103), (48, 86), (50, 68), (52, 54), (55, 46), (60, 43), (68, 43), (74, 46), (78, 54), (80, 68),
                       (82, 86), (84, 103)], 5)
    parts = [robe, capsule_pts((56, 50), (45, 30), 5.4, 4.4), capsule_pts((45, 30), (41, 17), 4.4, 3.6),
             capsule_pts((76, 54), (82, 66), 4), capsule_pts((82, 66), (74, 74), 3.6), circle_pts(64, 33, 7.5, 32)]
    for i in range(7):
        a_ = -168 + i * 26
        parts.append([polar(64, 33, 6, a_ - 11), polar(64, 33, 17.5, a_), polar(64, 33, 6, a_ + 11)])
    d = solid_d(*parts)
    body = art.lin([(0, cu['light']), (.3, cu['hi']), (.55, cu['base']), (1, cu['shade'])], 40, 0, 88, 0, user=True)
    out.append(path(d, body))
    # folds of the robe
    out += crease(art, [(58, 54), (59, 76), (57, 102)], 1.6, cu['deep'], .35)
    out += crease(art, [(68, 56), (70, 80), (71, 102)], 1.4, cu['deep'], .3)
    # the tablet held against her left side: a slab with its thickness showing
    tab = [(73, 48), (85, 45), (91, 72), (79, 76)]
    out.append(path(poly_d([(85, 45), (88, 46), (94, 73), (91, 72)]), cu['deep']))
    out.append(path(poly_d(rounded_pts(tab, 1.2, 2)), art.lin([(0, cu['hi']), (.5, cu['light']), (1, cu['base'])], 0, 0, 1, 1)))
    out.append(path(capsule_d((88, 64), (76, 72), 3.4), art.tube(cu, 0, 60, 0, 76, user=True)))
    # the face: a soft shade on the side away from the light
    out.append(circle(66, 34, 6, art.fade(cu['deep'], .25)))
    # the torch: the handle in her hand, the gilded cup, the flame and its glow
    out.append(glow(art, 40, 7, 13, '#ffd23a', .55))
    out.append(path(poly_d([(35.5, 13), (44.5, 13), (42.5, 18), (37.5, 18)]), art.lin([(0, '#fff2a0'), (1, '#b88a1a')], 35, 0, 45, 0, user=True)))
    out.append(path(smooth_d([(35, 13), (35.5, 7), (38.5, 1.5), (40.5, 4.5), (42, 1), (45, 7), (45, 13)], k=.7),
                    art.lin([(0, '#fff8c0'), (.45, '#ffcc22'), (1, '#ff8a10')], 0, 0, 0, 1)))
    out.append(glass(art, robe, '#d0f6e4', hl=.35, dots=0, edge=.2))
    return out


# ---------------------------------------------------------------- religious places

def church(art):
    """⛪ a church: the white nave with a dark red roof, the bell tower at the front with its spire and a gold
    cross, the arched door and a round window."""
    roof = dict(hi='#d0a090', light='#b85a4a', base='#9a3a2e', shade='#6e2418', deep='#4a140c', bounce='#802a20')
    out = slab(art, 24, 80, 114, 1.33, m=(10, 3, 0.52, .06), walk=(44, 58))
    out += house_p(art, roof, chimney=False, win=False)[:0]
    # the nave (the sample house's body, longer) behind
    A, Bp, C, D_, E = (24, 70), (52, 46), (80, 70), (80, 114), (24, 114)
    F, G = (120, 54), (120, 98)
    out.append(path(poly_d([A, Bp, C, D_, E]), art.lin([(0, '#ffffff'), (1, '#e8e2d8')], 0, 0, 1, 1)))
    out.append(path(poly_d([C, F, G, D_]), art.lin([(0, '#d8d0c4'), (1, '#b0a698')], 0, 0, 1, 1)))
    plane = [(52, 42), (92, 26), (124, 52), (84, 72)]
    out.append(path(poly_d(plane), art.lin([(0, roof['light']), (.6, roof['base']), (1, roof['shade'])], 0, 0, 1, 1)))
    out.append(path(poly_d([(20, 73), (52, 42), (84, 70), (84, 75), (52, 47), (22, 76)]), art.lin([(0, roof['hi']), (1, roof['shade'])])))
    for u in (.3, .65):
        out.append(path(poly_d(side_quad(80, u, u + .15, 74, 92, 1.33)), art.lin([(0, '#a8d4f0'), (1, '#3e72a8')])))
    # the tower in front
    tx0, tx1 = 38, 64
    out.append(path(poly_d([(tx0, 46), (tx1, 46), (tx1, 116), (tx0, 116)]), art.lin([(0, '#ffffff'), (1, '#ebe6de')], 0, 0, 1, 1)))
    out.append(path(poly_d(side_quad(tx1, 0, 1, 46, 116, .4)), art.lin([(0, '#d8d0c4'), (1, '#b0a698')], 0, 0, 1, 1)))
    spire = [(tx0 - 2, 47), (51, 14), (tx1 + 2, 47)]
    out.append(path(poly_d([(51, 14), (tx1 + 2, 47), (tx1 + 14, 42)]), art.lin([(0, roof['base']), (1, roof['deep'])])))
    out.append(path(poly_d(spire), art.lin([(0, roof['hi']), (.5, roof['light']), (1, roof['shade'])], 0, 0, 1, 0)))
    out.append(path(solid_d(capsule_pts((51, 0), (51, 17), 2.6), capsule_pts((43.5, 6), (58.5, 6), 2.6)), art.lin([(0, '#fff2a0'), (.5, '#ffc21a'), (1, '#b07a08')], 44, 0, 58, 17, user=True)))
    out.append(circle(51, 62, 6, '#ffffff'))
    out.append(circle(51, 62, 4.6, art.lin([(0, '#a8d4f0'), (1, '#3e72a8')])))
    out.append(path(smooth_d([(44, 116), (44, 92), (51, 84), (58, 92), (58, 116)], k=.8), art.lin([(0, '#a0643a'), (1, '#5a3418')])))
    return out


def mosque(art):
    """🕌 a mosque: the great onion dome in green with a gold crescent finial on a white drum, the arched entrance,
    two slender minarets with their balconies and pointed caps."""
    out = slab(art, 12, 108, 115, .45, STONE_GROUND, m=(4, 4, .5, .2), t=3.5)
    green = dict(hi='#b8f0c8', light='#5ad08a', base='#22a860', shade='#167a44', deep='#0c4e2a', bounce='#1a8a4e')
    white = dict(hi='#ffffff', light='#ffffff', base='#f2eee6', shade='#cfc8ba', deep='#a49c8c', bounce='#bab2a2')
    for x in (16, 112):
        out.append(path(poly_d(rrect_pts(x - 5, 30, 10, 86, 1)), art.tube(white, x - 5, 0, x + 5, 0, user=True)))
        out.append(path(poly_d(rrect_pts(x - 8, 50, 16, 4, 2)), art.tube(white, x - 8, 0, x + 8, 0, user=True)))
        out.append(path(poly_d(rrect_pts(x - 7, 26, 14, 5, 2)), art.tube(white, x - 7, 0, x + 7, 0, user=True)))
        out.append(path(smooth_d([(x - 7, 26), (x - 5, 18), (x, 8), (x + 5, 18), (x + 7, 26)], k=.8), art.tube(green, x - 7, 0, x + 7, 0, user=True)))
    body = rrect_pts(26, 66, 76, 50, 1)
    out.append(path(poly_d(body), art.lin([(0, white['hi']), (1, white['shade'])], 0, 0, 1, 1)))
    out.append(path(poly_d(rrect_pts(40, 58, 48, 10, 1)), art.tube(white, 40, 0, 88, 0, user=True)))
    dome = smooth_pts([(38, 62), (29, 46), (36, 29), (54, 19), (64, 12), (74, 19), (92, 29), (99, 46), (90, 62)], 6)
    out.append(path(poly_d(dome), art.ball(green, .38, .3, .8)))
    out.append(glass(art, dome, '#b8f0c8', hl=.5, dots=1))
    from sets3d_b._travel_sky import crescent_pts
    out.append(path(capsule_d((64, 9), (64, 14), 1.4), art.ball(GOLD)))
    out.append(path(poly_d(crescent_pts(64, 6, 5.6, 67.5, 3.6, 4.6, 16)), art.lin([(0, '#fff2a0'), (.5, '#ffc21a'), (1, '#b07a08')])))
    out.append(path(smooth_d([(54, 116), (54, 92), (64, 80), (74, 92), (74, 116)], k=.7), art.lin([(0, '#3a6a5a'), (1, '#143a2e')])))
    for x in (34, 86):
        out.append(path(smooth_d([(x - 4, 100), (x - 4, 86), (x, 80), (x + 4, 86), (x + 4, 100)], k=.7), art.lin([(0, '#a8d4f0'), (1, '#3e72a8')])))
    return out


def crescent_small(cx, cy, r):
    outer = [polar(cx, cy, r, a) for a in range(60, 301, 20)]
    inner = [polar(cx + r * .45, cy - r * .1, r * .8, a) for a in range(300, 59, -20)]
    return outer + inner


def hindu_temple(art):
    """🛕 a Hindu temple: the tall curving shikhara tower in tiers of warm orange stone, the amalaka disc and the
    finial with a flag on top, the porch with its pillars."""
    out = slab(art, 16, 104, 115, .45, STONE_GROUND, m=(4, 4, .5, .2), t=3.5)
    m = dict(hi='#ffe0b0', light='#ffb870', base='#f08a3a', shade='#c8601e', deep='#8a3a0e', bounce='#d06a26')
    # porch
    out.append(path(poly_d(rrect_pts(14, 74, 100, 8, 2)), art.lin([(0, m['hi']), (1, m['base'])])))
    out.append(rect(16, 82, 96, 34, 0, art.lin([(0, m['light']), (1, m['shade'])], 0, 0, 1, 1)))
    for x in (24, 40, 88, 104):
        out.append(path(poly_d(rrect_pts(x - 3, 84, 6, 30, 1)), art.tube(m_of('#ffd8a0'), x - 3, 0, x + 3, 0, user=True)))
    out.append(path(smooth_d([(54, 116), (54, 96), (64, 86), (74, 96), (74, 116)], k=.7), art.lin([(0, '#5a2a10'), (1, '#2a1004')])))
    # the shikhara: a curving tower in horizontal tiers
    def w(y):
        t = (y - 26) / (82 - 26)
        return 7 + 30 * math.sin(t * math.pi / 2) ** 1.4
    left = [(64 - w(y), y) for y in range(26, 83, 4)]
    right = [(64 + w(y), y) for y in range(82, 25, -4)]
    tw = left + right
    out.append(path(poly_d(tw), art.lin([(0, m['light']), (.3, m['hi']), (.6, m['base']), (1, m['shade'])], 28, 0, 100, 0, user=True)))
    out.append(path(''.join(poly_d(strip_pts([(64 - w(y), y), (64 + w(y), y)], 2.2)) for y in range(33, 82, 7)), m['deep'], .5))
    out += crease(art, [(64, 28), (64, 54), (64, 80)], 2.4, m['deep'], .3)
    out.append(glass(art, tw, '#ffd8a0', hl=.4, dots=0, edge=.2))
    out.append(ellipse(64, 25, 12, 4.6, art.lin([(0, m['hi']), (1, m['shade'])])))
    out.append(path(smooth_d([(58, 23), (59, 15), (64, 9), (69, 15), (70, 23)], k=.8), art.ball(GOLD)))
    out.append(path(capsule_d((64, 2), (64, 11), 1), '#8a5a2a'))
    out.append(path(poly_d([(64, 1.5), (82, 5.5), (64, 10)]), art.lin([(0, '#ffa04a'), (1, '#e84a10')])))
    return out


def star_of_david(cx, cy, r):
    a = [polar(cx, cy, r, -90 + i * 120) for i in range(3)]
    b = [polar(cx, cy, r, 90 + i * 120) for i in range(3)]
    return a, b


def synagogue(art):
    """🕍 a synagogue: a stone building with two towers crowned by small domes, the big arched window holding the
    Star of David over the door."""
    out = slab(art, 12, 106, 115, .45, STONE_GROUND, m=(4, 4, .5, .2), t=3.5)
    gold = dict(hi='#fff4c8', light='#ffd86a', base='#e8b02a', shade='#c08a14', deep='#8a5a06', bounce='#d09a20')
    stone_f = art.lin([(0, '#fbf4e4'), (.6, '#efe2c8'), (1, '#d8c8a8')], 0, 0, 1, 1)
    out.append(rect(28, 50, 72, 66, 0, stone_f))
    out.append(path(poly_d([(26, 52), (64, 36), (102, 52)]), art.lin([(0, '#fff6e4'), (1, '#c8b898')], 0, 0, 1, 1)))
    for cx in (20, 108):
        out.append(rect(cx - 10, 40, 20, 76, 1, art.tube(dict(STONE, hi='#fffaf0', light='#f4ead4', base='#e2d4b4'), cx - 10, 0, cx + 10, 0, user=True)))
        out.append(path(smooth_d([(cx - 11, 40), (cx - 9, 30), (cx, 22), (cx + 9, 30), (cx + 11, 40)], k=.8), art.ball(gold, .35, .3, .8)))
        out.append(path(poly_d(rrect_pts(cx - 3, 56, 6, 14, 3)), art.lin([(0, '#a8d4f0'), (1, '#3e72a8')])))
    win = smooth_pts([(42, 98), (42, 70), (64, 48), (86, 70), (86, 98)], 6)
    out.append(path(poly_d(win), art.lin([(0, '#5a9ae8'), (1, '#1a3a8a')], 0, 0, 1, 1)))
    gold_f = art.lin([(0, '#fff4c8'), (.45, '#ffcc33'), (1, '#b07a08')], 46, 56, 82, 96, user=True)
    for k in (0, 1):
        o = [polar(64, 77, 19, -90 + k * 180 + i * 120) for i in range(3)]
        n = [polar(64, 77, 12.2, -90 + k * 180 + i * 120) for i in range(3)]
        out.append(path(poly_d(o) + poly_d(n[::-1]), gold_f))
    out.append(path(smooth_d([(57, 116), (57, 104), (64, 99), (71, 104), (71, 116)], k=.7), art.lin([(0, '#8a5a2a'), (1, '#4a2a0e')])))
    return out


def torii(art):
    """⛩️ a Shinto shrine gate (torii): two red pillars, the black-capped top beam curving up at its ends, the
    straight tie beam below it with the small central post."""
    red = dict(hi='#ffb0a0', light='#ff6a4a', base='#e83a22', shade='#b02414', deep='#701408', bounce='#c4301c')
    out = slab(art, 20, 100, 115, .5, STONE_GROUND, m=(4, 4, .5, .2), t=3.5)
    for x in (34, 94):
        out.append(path(poly_d([(x - 5, 34), (x + 5, 34), (x + 7, 116), (x - 7, 116)]), art.tube(red, x - 7, 0, x + 7, 0, user=True)))
        out.append(path(poly_d(rrect_pts(x - 9, 110, 18, 8, 2)), art.lin([(0, '#4a505a'), (1, '#16181c')])))
    out.append(path(poly_d(rrect_pts(20, 40, 88, 8, 1.5)), art.tube(red, 0, 40, 0, 48, user=True)))
    out.append(path(poly_d(rrect_pts(60, 28, 8, 12, 1)), art.tube(red, 60, 0, 68, 0, user=True)))
    top = smooth_pts([(4, 16), (30, 22), (64, 24), (98, 22), (124, 16), (122, 24), (98, 30), (64, 32), (30, 30), (6, 24)], 5)
    out.append(path(poly_d(top), art.lin([(0, red['light']), (.5, red['base']), (1, red['shade'])], 0, 16, 0, 32, user=True)))
    cap = smooth_pts([(2, 12), (30, 17), (64, 19), (98, 17), (126, 12), (124, 18), (98, 22), (64, 24), (30, 22), (4, 18)], 5)
    out.append(path(poly_d(cap), art.lin([(0, '#5a606a'), (1, '#14171c')], 0, 12, 0, 24, user=True)))
    out.append(glass(art, top, '#ff9a8a', hl=.4, dots=0, edge=.2))
    return out


def kaaba(art):
    """🕋 the Kaaba: a black cube in three-quarter view draped in its cloth, the gold band of calligraphy near the
    top running round it, the golden door."""
    out = slab(art, 18, 78, 112, 1.25, STONE_GROUND, m=(8, 4, 0.52, .1))
    x0, x1, yt, yb, dep = 18, 78, 34, 112, 1.25
    f, s, t = box_pts(x0, x1, yt, yb, dep)
    out.append(path(poly_d(f), art.lin([(0, '#4a4e58'), (.5, '#26282e'), (1, '#14161a')], 0, 0, 1, 1)))
    out.append(path(poly_d(s), art.lin([(0, '#1e2026'), (1, '#0a0b0e')], 0, 0, 1, 1)))
    out.append(path(poly_d(t), art.lin([(0, '#5a5e68'), (1, '#2a2c32')], 0, 0, 1, 1)))
    gold = art.lin([(0, '#fff2a0'), (.5, '#e8b02a'), (1, '#a8780a')], 0, 0, 1, 1)
    out.append(rect(x0, yt + 14, x1 - x0, 8, 0, gold))
    out.append(path(poly_d(side_quad(x1, 0, 1, yt + 14, yt + 22, dep)), art.lin([(0, '#c8901a'), (1, '#7a5206')])))
    for x in range(int(x0) + 4, int(x1) - 2, 7):
        out.append(rect(x, yt + 16.5, 4, 3, 1, '#8a5a06', .55))
    out.append(path(poly_d(rrect_pts(30, 66, 16, 34, 2)), gold))
    out.append(path(poly_d(rrect_pts(33, 70, 10, 26, 1.5)), '#a8780a', .5))
    out.append(glass(art, f, '#8a8e98', hl=.3, dots=0, edge=.15))
    return out


# ---------------------------------------------------------------- fun places

def fountain(art):
    """⛲ a fountain: the round stone basin full of water, the column with an upper bowl, the jets of water arching
    up from the top and falling into the basins."""
    out = [contact_shadow(art, 64, 118, 56, 6, .3)]
    water = art.lin([(0, '#8ad8ff'), (.5, '#2f9ae8'), (1, '#1666c0')], 0, 0, 0, 1)
    jet = art.lin([(0, '#bfeaff'), (.5, '#5ab8f5'), (1, '#2f8ae0', .8)], 0, 0, 0, 1)
    # jets
    for s in (-1, 1):
        out.append(path(poly_d(strip_pts(bezier_pts((64, 16), (64 + s * 28, -4), (64 + s * 44, 36), n=16), 6.4, 3.4)), jet))
        out.append(path(poly_d(strip_pts(bezier_pts((64 + s * 16, 52), (64 + s * 36, 42), (64 + s * 50, 84), n=16), 5, 2.6)), jet))
    out.append(path(capsule_d((64, 4), (64, 24), 4.4), jet))
    out.append(path(capsule_d((62.5, 6), (62.5, 20), 1.2), '#ffffff', .8))
    # the basin
    out.append(path(poly_d([(8, 92)] + [(64 - 56 * math.cos(math.radians(a)), 92 + 14 * math.sin(math.radians(a))) for a in range(0, 181, 12)] + [(120, 92), (118, 108)] +
                           [(64 + 54 * math.cos(math.radians(a)), 108 + 12 * math.sin(math.radians(a))) for a in range(0, 181, 12)] + [(10, 108)]),
                    art.tube(STONE, 8, 0, 120, 0, user=True)))
    out.append(ellipse(64, 92, 56, 14, art.lin([(0, '#f4f0e6'), (1, '#b8ae9a')])))
    out.append(ellipse(64, 93, 50, 11, water))
    out.append(ellipse(50, 90, 14, 3, '#ffffff', .4))
    # the column and the upper bowl
    out.append(path(poly_d(rrect_pts(58, 50, 12, 44, 2)), art.tube(STONE, 58, 0, 70, 0, user=True)))
    bowl = [(36, 50)] + [(64 - 28 * math.cos(math.radians(a)), 50 + 12 * math.sin(math.radians(a))) for a in range(0, 181, 15)] + [(92, 50)]
    out.append(path(poly_d(bowl), art.tube(STONE, 36, 0, 92, 0, user=True)))
    out.append(ellipse(64, 50, 28, 6, art.lin([(0, '#f4f0e6'), (1, '#b8ae9a')])))
    out.append(ellipse(64, 50.5, 24, 4.4, water))
    out.append(path(poly_d(rrect_pts(61, 22, 6, 28, 2)), art.tube(STONE, 61, 0, 67, 0, user=True)))
    for x, y in ((30, 92), (98, 94), (64, 98)):
        out.append(ellipse(x, y, 5, 1.6, '#ffffff', .6))
    return out


def tent(art):
    """⛺ a tent: an orange ridge tent in three-quarter view, the front triangle with its door flaps open on the
    dark inside, the long side going back, the guy ropes and pegs."""
    out = slab(art, 8, 80, 108, 1.4, m=(4, 0, .55, .08))
    o = dict(hi='#ffe0a8', light='#ffb24a', base='#ff8a1e', shade='#e0660e', deep='#a8440a', bounce='#e8701a')
    apex, back = (44, 20), (96, 8)
    fl, fr = (8, 108), (80, 108)
    br = (120, 90)
    out.append(path(poly_d([apex, back, br, fr]), art.lin([(0, o['base']), (1, o['deep'])], 0, 0, 1, 1)))
    out.append(path(poly_d([fl, apex, fr]), art.lin([(0, o['hi']), (.5, o['light']), (1, o['base'])], 0, 0, 1, 1)))
    out.append(path(poly_d([(30, 108), (44, 40), (58, 108)]), art.lin([(0, '#4a2a10'), (1, '#1a0a04')])))
    out.append(path(poly_d([(44, 40), (22, 108), (30, 108)]), art.lin([(0, o['light']), (1, o['shade'])])))
    out.append(path(poly_d([(44, 40), (58, 108), (68, 108)]), art.lin([(0, o['base']), (1, o['deep'])])))
    out.append(path(poly_d(strip_pts([apex, back], 2.4)), o['hi']))
    for a, b in ((apex, (2, 60)), (back, (126, 46))):
        out.append(path(poly_d(strip_pts([a, b], .9)), '#7a6a5a', .8))
    out.append(glass(art, [fl, apex, fr], '#ffd090', hl=.35, dots=0, edge=.2))
    return out


def circus_tent(art):
    """🎪 a circus tent: the big top with red and white stripes rising to the pole and its pennant, the scalloped
    valance, the open entrance."""
    out = slab(art, 14, 104, 113, .45, m=(4, 4, .55, .2))
    out.append(path(capsule_d((64, 4), (64, 22), 1.4), '#8a929e'))
    out.append(path(poly_d([(64, 4), (78, 8), (64, 12)]), art.lin([(0, '#ffd23a'), (1, '#e8a01a')])))
    # walls (drum), stripes
    drum_top, drum_bot = 64, 112
    n = 8
    for i in range(n):
        a0, a1 = 180 - i * 180 / n, 180 - (i + 1) * 180 / n
        x0, x1 = 64 + 52 * math.cos(math.radians(a0)), 64 + 52 * math.cos(math.radians(a1))
        col = '#e8303a' if i % 2 == 0 else '#ffffff'
        out.append(path(poly_d([(x0, drum_top), (x1, drum_top), (x1, drum_bot), (x0, drum_bot)]), art.lin([(0, lighter(col, .1)), (1, deeper(col, .15))], 0, 0, 1, 1)))
    out.append(path(poly_d([(12, 64), (116, 64), (116, 112), (12, 112)]), art.lin([(0, '#ffffff', .15), (.4, '#ffffff', 0), (.7, '#000000', 0), (1, '#000000', .3)], 0, 0, 1, 0)))
    out.append(path(smooth_d([(52, 112), (52, 88), (64, 78), (76, 88), (76, 112)], k=.8), art.lin([(0, '#4a1a10'), (1, '#1a0604')])))
    # the roof cone: stripes from the top
    for i in range(n):
        x0, x1 = 8 + 112 * i / n, 8 + 112 * (i + 1) / n
        col = '#e8303a' if i % 2 == 0 else '#ffffff'
        out.append(path(poly_d([(64, 16), (x0, 64), (x1, 64)]), art.lin([(0, lighter(col, .15)), (1, deeper(col, .12))], 0, 0, 1, 1)))
    out.append(path(poly_d([(64, 16), (8, 64), (120, 64)]), art.lin([(0, '#ffffff', .2), (.45, '#ffffff', 0), (.6, '#000000', 0), (1, '#000000', .3)], 0, 0, 1, 0)))
    # valance
    val = [(6, 62)]
    for i in range(8):
        xa = 6 + i * 14.5
        val += [(xa + 14.5 * j / 6, 66 + math.sin(math.pi * j / 6) * 6) for j in range(1, 7)]
    val += [(122, 62)]
    out.append(path(poly_d(val), art.lin([(0, '#ffd23a'), (1, '#d8900a')])))
    out.append(glass(art, [(64, 16), (8, 64), (120, 64)], '#ffffff', hl=.4, dots=0, edge=0))
    return out


def carousel_horse(art):
    """🎠 a carousel horse: a white wooden horse caught mid-leap, its head and neck raised, the front legs tucked up,
    the hind legs stretched back; a flowing golden mane and tail, a red saddle with gold trim and the reins; the
    striped brass pole runs right through it."""
    out = [contact_shadow(art, 62, 122, 30, 4, .25)]
    # the pole (behind: it shows above and below the horse, so it seems to pass through)
    out.append(path(capsule_d((58, 2), (58, 124), 3.2), art.tube(GOLD, 54, 0, 62, 0, user=True)))
    d = ''.join(poly_d(strip_pts([(55, y), (61, y + 5)], 1.4)) for y in range(4, 122, 9))
    out.append(path(d, '#b07a08', .5))
    white = dict(hi='#ffffff', light='#ffffff', base='#f0ebe4', shade='#cdc3b6', deep='#968a7a', bounce='#b4a898')
    # the far legs, a step darker
    far = solid_d(capsule_pts((76, 70), (90, 76), 4), capsule_pts((90, 76), (86, 88), 3.4),
                  capsule_pts((44, 72), (34, 90), 4.4), capsule_pts((34, 90), (30, 104), 3.2))
    out.append(path(far, art.lin([(0, '#d8d0c4'), (1, '#a89c8c')], 0, 0, 1, 1)))
    # the horse as ONE solid: barrel, chest, neck, head, near legs
    horse = solid_d(ellipse_pts(60, 64, 27, 13.5, 36), capsule_pts((78, 62), (92, 34), 10, 7.4), capsule_pts((90, 32), (108, 42), 7.4, 5.2),
                    capsule_pts((80, 70), (94, 82), 4.6), capsule_pts((94, 82), (86, 94), 3.6),
                    capsule_pts((40, 68), (24, 84), 5), capsule_pts((24, 84), (12, 92), 3.6))
    out.append(path(horse, art.rad([(0, white['hi']), (.45, white['base']), (.8, white['shade']), (1, white['deep'])], 60, 50, 60, user=True)))
    # hooves, ear, eye, nostril
    for x, y in ((86, 95), (11, 93)):
        out.append(circle(x, y, 3.4, art.ball(GOLD)))
    out.append(path(poly_d([(88, 28), (90, 18), (95, 27)]), art.lin([(0, '#ffffff'), (1, '#cdc3b6')])))
    out.append(circle(97, 34, 2.2, '#2a1a10'))
    out.append(circle(106, 42, 1.2, '#8a7a6a'))
    # the mane and tail, gold, flowing back
    mane = smooth_pts([(90, 24), (86, 34), (82, 46), (76, 56), (72, 52), (76, 40), (80, 28)], 4)
    out.append(path(poly_d(mane), art.lin([(0, '#fff2a0'), (.5, '#ffc21a'), (1, '#c88a0a')], 0, 0, 1, 1)))
    tail = smooth_pts([(36, 56), (24, 58), (12, 70), (8, 82), (18, 72), (28, 66), (36, 64)], 4)
    out.append(path(poly_d(tail), art.lin([(0, '#fff2a0'), (.5, '#ffc21a'), (1, '#c88a0a')], 0, 0, 1, 1)))
    # the saddle with its gold trim, the stirrup strap, the reins
    out.append(path(poly_d(smooth_pts([(46, 52), (56, 48), (70, 50), (72, 64), (60, 68), (48, 64)], 4)), art.ball(m_of('#e8303a'), .35, .3, .8)))
    out.append(path(poly_d(strip_pts(smooth_pts([(46, 54), (58, 50), (72, 52)], 4, closed=False), 1.8)), art.ball(GOLD)))
    out.append(path(poly_d(strip_pts([(62, 66), (62, 80)], 1.2)), '#c88a0a'))
    out.append(path(poly_d(rrect_pts(58.5, 80, 7, 3, 1)), art.ball(GOLD)))
    out.append(path(poly_d(strip_pts(smooth_pts([(104, 44), (90, 48), (74, 52)], 4, closed=False), 1.4)), '#c88a0a'))
    out.append(glass(art, ellipse_pts(60, 64, 27, 13.5, 36), '#ffffff', hl=.4, dots=0, edge=.2))
    return out


def playground_slide(art):
    """🛝 a playground slide: the ladder with its rails climbing to the little platform, the yellow slide curving
    down to the ground."""
    out = slab(art, 10, 102, 114, .5, m=(4, 4, .55, .2))
    blue = m_of('#2f7fe6')
    for x in (16, 32):
        out.append(path(capsule_d((x, 22), (x - 4, 114), 2.6), art.tube(blue, 0, 0, 1, 0)))
    for y in range(32, 112, 14):
        out.append(path(capsule_d((16 - (y - 22) * .043, y), (32 - (y - 22) * .043, y), 1.8), art.tube(CHROME, 0, 0, 0, 1)))
    out.append(path(poly_d(rrect_pts(14, 30, 36, 6, 2)), art.lin([(0, '#ff6a5e'), (1, '#c81a28')])))
    out.append(path(capsule_d((48, 34), (52, 112), 2.4), art.tube(blue, 0, 0, 1, 0)))
    slide = smooth_pts([(44, 28), (60, 36), (82, 66), (100, 94), (124, 102), (124, 112), (96, 106), (74, 78), (54, 48), (42, 40)], 5)
    yel = dict(hi='#fff6c0', light='#ffe066', base='#ffc21a', shade='#e09a0a', deep='#a86e06', bounce='#e8a020')
    out.append(path(poly_d(slide), art.lin([(0, yel['hi']), (.4, yel['light']), (1, yel['shade'])], 0, 0, 1, 1)))
    out.append(path(smooth_d([(42, 40), (54, 48), (74, 78), (96, 106), (124, 112), (124, 116), (94, 110), (72, 82), (52, 52), (40, 44)], k=.8),
                    art.lin([(0, yel['shade']), (1, yel['deep'])])))
    out.append(glass(art, slide, '#fff6a0', hl=.45, dots=1))
    return out


def ferris_wheel(art):
    """🎡 a ferris wheel: the big rim with its spokes on an A-shaped stand, coloured gondolas hanging around it."""
    out = slab(art, 28, 94, 117, .45, STONE_GROUND, m=(4, 4, .45, .2), t=3.5)
    cx, cy, R = 64, 54, 44
    for s in (-1, 1):
        out.append(path(capsule_d((cx, cy), (cx + s * 32, 118), 4.2), art.tube(dict(CHROME, base='#9aa4b4', shade='#4e5a6e'), 0, 0, 1, 0)))
    ring = f'M{cx - R} {cy}a{R} {R} 0 1 0 {2 * R} 0a{R} {R} 0 1 0 {-2 * R} 0ZM{cx - R + 6} {cy}a{R - 6} {R - 6} 0 1 1 {2 * (R - 6)} 0a{R - 6} {R - 6} 0 1 1 {-2 * (R - 6)} 0Z'
    out.append(path(ring, art.lin([(0, '#ff8ab0'), (.5, '#e83a7a'), (1, '#9a1a4a')], 0, 0, 1, 1), evenodd=True))
    d = ''
    for k in range(8):
        d += poly_d(strip_pts([(cx, cy), polar(cx, cy, R - 3, k * 45)], 2.2))
    out.append(path(d, '#6e7a8e'))
    out.append(circle(cx, cy, 6, art.ball(CHROME)))
    cols = ['#e8303a', '#ffc21a', '#2fa860', '#2f7fe6', '#e8303a', '#ffc21a', '#2fa860', '#2f7fe6']
    for k in range(8):
        x, y = polar(cx, cy, R, k * 45 + 22.5)
        out.append(path(capsule_d((x, y), (x, y + 4), .8), '#5a626e'))
        out.append(path(poly_d(rrect_pts(x - 8.5, y + 3, 17, 13, 4.4)), art.ball(m_of(cols[k]), .35, .3, .85)))
        out.append(rect(x - 5, y + 6, 10, 3.4, 1, '#ffffff', .6))
    return out


def roller_coaster(art):
    """🎢 a roller coaster: the red track dipping and looping on its white supports, a train of cars rushing down."""
    out = slab(art, 8, 100, 117, .45, STONE_GROUND, m=(4, 4, .45, .2), t=3.5)
    track = [(0, 40), (20, 30), (38, 36), (56, 84), (72, 100), (88, 92), (98, 70), (92, 50), (78, 48), (74, 62), (86, 76), (110, 82), (128, 70)]
    curve = smooth_pts(track, 8, closed=False)
    for x, y in curve[::7]:
        if y < 108:
            out.append(path(poly_d(strip_pts([(x, y + 3), (x, 118)], 2.8)), art.lin([(0, '#c8d4e6'), (1, '#6a7a94')], 0, 0, 1, 0)))
    out.append(path(poly_d(strip_pts(curve, 9)), art.lin([(0, '#ff6a5e'), (.5, '#e8202e'), (1, '#9a0c1a')], 0, 0, 0, 1)))
    out.append(path(poly_d(strip_pts([(x, y - 2.6) for x, y in curve], 2)), '#ffd0c8', .7))
    # the cars on the drop
    for i, t in enumerate((.135, .18, .225)):
        idx = int(t * (len(curve) - 1))
        (x, y), (x2, y2) = curve[idx], curve[idx + 1]
        ang = math.degrees(math.atan2(y2 - y, x2 - x))
        car = [circle(-1, -17, 4.4, art.ball(m_of('#ffb08a'))),
               rect(-9, -15, 18, 12, 3.4, art.ball(m_of('#2f7fe6'), .35, .3, .85)), rect(-6.5, -13, 13, 3.4, 1.2, '#ffffff', .65)]
        out.append(group(car, f'translate({num(x)} {num(y)}) rotate({num(ang)})'))
    return out


def barber_pole(art):
    """💈 a barber pole: the glass cylinder with red, white and blue spiral stripes between two chrome caps."""
    out = [contact_shadow(art, 64, 122, 26, 4, .25)]
    x0, x1, y0, y1 = 46, 82, 22, 104
    cyl = rrect_pts(x0, y0, x1 - x0, y1 - y0, 3)
    out.append(path(poly_d(cyl), '#ffffff'))
    for k in range(-6, 8):
        for col, off in (('#e8303a', 0), ('#2f6fe6', 9)):
            yb = y0 + k * 18 + off
            st = clip([(x0, yb + 12), (x1, yb), (x1, yb + 6), (x0, yb + 18)], cyl)
            if len(st) > 2:
                out.append(path(poly_d(st), col))
    out.append(path(poly_d(cyl), art.lin([(0, '#ffffff', .3), (.25, '#ffffff', .55), (.45, '#ffffff', 0), (.75, '#000000', .1), (1, '#000000', .35)], x0, 0, x1, 0, user=True)))
    out.append(glass(art, cyl, '#ffffff', hl=.45, dots=1, light=(-1, 0)))
    for y, h in ((10, 14), (104, 12)):
        out.append(path(poly_d(rrect_pts(x0 - 4, y, x1 - x0 + 8, h, 5)), art.tube(CHROME, x0 - 4, 0, x1 + 4, 0, user=True)))
    out.append(circle(64, 8, 5, art.ball(CHROME)))
    return out


def hot_springs(art):
    """♨️ hot springs: three red wavy plumes of steam rising from a round pool of hot water."""
    out = []
    red = art.lin([(0, '#ff7a6a'), (.5, '#e8303a'), (1, '#b01826')], 0, 0, 1, 0)
    pool = [(12, 82)] + [(64 - 52 * math.cos(math.radians(a)), 82 + 30 * math.sin(math.radians(a))) for a in range(0, 181, 10)] + [(116, 82)]
    ring = f'M12 84a52 30 0 1 0 104 0a52 30 0 1 0 -104 0ZM24 84a40 20 0 1 1 80 0a40 20 0 1 1 -80 0Z'
    out.append(path(ring, art.lin([(0, '#ff8a7a'), (1, '#b01826')], 0, 0, 1, 1), evenodd=True))
    out.append(ellipse(64, 84, 40, 20, art.lin([(0, '#bfeaff'), (1, '#5ab4f0')])))
    for x in (40, 64, 88):
        wave = [(x + 6 * math.sin(t * .9), 74 - t * 6) for t in range(0, 11)]
        out.append(path(poly_d(strip_pts(smooth_pts(wave, 4, closed=False), 9, 5)), red))
        out.append(path(poly_d(strip_pts(smooth_pts([(px - 2, py) for px, py in wave], 4, closed=False), 2.2, 1)), '#ffffff', .4))
    return out


def stadium(art):
    """🏟️ a stadium: the oval bowl seen from above at an angle, the tiers of seats round the green pitch with its
    white lines, the floodlights."""
    out = [contact_shadow(art, 64, 104, 60, 12, .3)]
    out.append(ellipse(64, 74, 60, 32, art.lin([(0, '#e6eaf0'), (1, '#8a929e')])))
    out.append(path('M4 74a60 32 0 0 0 120 0v10a60 32 0 0 1 -120 0Z', art.lin([(0, '#c4ccd8'), (1, '#6a7280')], 0, 0, 1, 0)))
    out.append(ellipse(64, 72, 52, 26, art.lin([(0, '#e8303a'), (1, '#9a1020')])))
    out.append(ellipse(64, 72, 46, 22, art.lin([(0, '#2f6fe6'), (1, '#1a3a8a')])))
    out.append(ellipse(64, 72, 38, 16, art.lin([(0, '#8ad45a'), (1, '#3a9a3a')])))
    out.append(path(poly_d(strip_pts([(64, 57), (64, 87)], 1.2)), '#ffffff', .85))
    out.append(path('M58 72a6 3 0 1 0 12 0a6 3 0 1 0 -12 0Z', '#ffffff', .0))
    out.append(path('M57 72a7 3.6 0 1 0 14 0a7 3.6 0 1 0 -14 0ZM58.6 72a5.4 2.2 0 1 1 10.8 0a5.4 2.2 0 1 1 -10.8 0Z', '#ffffff', .85))
    for x, y in ((14, 30), (114, 30)):
        out.append(path(capsule_d((x, y), (x, y + 44), 1.6), '#8a929e'))
        out.append(path(poly_d(rrect_pts(x - 7, y - 6, 14, 7, 2)), art.lin([(0, '#ffffff'), (1, '#9aa2ae')])))
        out.append(glow(art, x, y - 2, 10, '#fff6a0', .5))
    out.append(glass(art, ellipse_pts(64, 74, 60, 32, 40), '#ffffff', hl=.3, dots=0, edge=.15))
    return out


DRAW = {
    '1f3f0': castle,
    '1f3ef': jp_castle,
    '1f492': wedding,
    '1f5fc': tokyo_tower,
    '1f5fd': liberty,
    '26ea': church,
    '1f54c': mosque,
    '1f6d5': hindu_temple,
    '1f54d': synagogue,
    '26e9': torii,
    '1f54b': kaaba,
    '26f2': fountain,
    '26fa': tent,
    '1f3aa': circus_tent,
    '1f3a0': carousel_horse,
    '1f6dd': playground_slide,
    '1f3a1': ferris_wheel,
    '1f3a2': roller_coaster,
    '1f488': barber_pole,
    '2668': hot_springs,
    '1f3df': stadium,
}
