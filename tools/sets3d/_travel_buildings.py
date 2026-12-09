"""SavEmojis Color 3D (style B) — buildings, all in the sample house's three-quarter view (front face lit, side face
receding to the right in shade, the same depth direction) with its light: houses, the derelict house, the hut, the
office block, the post offices, hospital, bank, hotels, shop, school, department store, factory, construction,
the classical building, and the building materials (brick, rock, wood)."""

from sets3d._travel_k import *  # noqa: F401,F403
from sets3d import _things3d

WALL = ('#fff6e6', '#f0dcc0', '#dcc4a0', '#b89c78')     # front light, front base, side light, side base (the house)
ROOF_RED = dict(hi='#ff9a7a', light='#f2643f', base='#d8462a', shade='#a8301c', deep='#6e1c10', bounce='#b83a22')


def lawn(art, cx=66, cy=114, rx=60, ry=12):
    return [ellipse(cx, cy, rx, ry, art.rad([(0, '#8ad45a'), (.7, '#5cb53a'), (1, '#3a8a2a', 0)])),
            contact_shadow(art, cx + 6, cy - 2, rx * .82, ry * .6, .3, '#1e3a10')]


def paving(art, cx=66, cy=114, rx=60, ry=11):
    return [ellipse(cx, cy, rx, ry, art.rad([(0, '#ecebe6'), (.7, '#d6d2ca'), (1, '#c4beb4', 0)])),
            contact_shadow(art, cx + 6, cy - 2, rx * .82, ry * .6, .3)]


def walls(art, front, side, wall=WALL):
    return [path(poly_d(front), art.lin([(0, wall[0]), (1, wall[1])], 0, 0, 1, 1)),
            path(poly_d(side), art.lin([(0, wall[2]), (1, wall[3])], 0, 0, 1, 1))]


def front_wall(art, base):
    return art.lin([(0, lighter(base, .4)), (.6, lighter(base, .1)), (1, base)], 0, 0, 1, 1)


def side_wall(art, base):
    return art.lin([(0, deeper(base, .1)), (1, deeper(base, .26))], 0, 0, 1, 1)


def tower_block(art, x0, x1, yt, yb, base, depth=1.0, roof='#d8dde4'):
    """A flat-roofed block: the lit front, the shaded side, the top with its parapet."""
    f, s, t = box_pts(x0, x1, yt, yb, depth)
    out = [path(poly_d(f), front_wall(art, base)), path(poly_d(s), side_wall(art, base))]
    out.append(path(poly_d(t), art.lin([(0, lighter(roof, .4)), (1, roof)], 0, 0, 1, 1)))
    dx, dy = D[0] * depth, D[1] * depth
    inner = [(x0 + 3, yt - .6), (x0 + 3 + dx * .86, yt - .6 + dy * .86), (x1 - 2 + dx * .86, yt - .6 + dy * .86), (x1 - 2, yt - .6)]
    out.append(path(poly_d(inner), deeper(roof, .2), .55))
    return out


def grid(art, x0, x1, y0, y1, cols, rows, gap=.38, frame=None):
    """Windows in a grid on a front face."""
    out = []
    cw = (x1 - x0) / cols
    rh = (y1 - y0) / rows
    for r in range(rows):
        for c in range(cols):
            w, h = cw * (1 - gap), rh * (1 - gap)
            out += window(art, x0 + c * cw + (cw - w) / 2, y0 + r * rh + (rh - h) / 2, w, h, frame=frame, r=1)
    return out


def side_grid(art, x1, u0, u1, y0, y1, cols, rows, depth=1.0, gap=.4, fill=None):
    out = []
    cw = (u1 - u0) / cols
    rh = (y1 - y0) / rows
    g = fill or art.lin([(0, '#a8d4f0'), (1, '#3e72a8')], 0, 0, 1, 1)
    for r in range(rows):
        for c in range(cols):
            ua = u0 + c * cw + cw * gap / 2
            ub = ua + cw * (1 - gap)
            ya = y0 + r * rh + rh * gap / 2
            yb_ = ya + rh * (1 - gap)
            out.append(path(poly_d(side_quad(x1, ua, ub, ya, yb_, depth)), g))
    return out


def door(art, x, y, w, h, color='#8a4a22', glass_=False):
    out = []
    if glass_:
        out.append(path(poly_d(rrect_pts(x - 1.5, y - 1.5, w + 3, h + 1.5, 1.5)), '#5a6474'))
        out.append(path(poly_d(rrect_pts(x, y, w, h, 1)), sky_glass(art, y, y + h)))
        out.append(rect(x + w / 2 - .6, y, 1.2, h, 0, '#5a6474'))
    else:
        out.append(path(poly_d(rounded_pts([(x, y + h), (x, y), (x + w, y), (x + w, y + h)], [0, w / 2, w / 2, 0])),
                        art.lin([(0, lighter(color, .25)), (.6, color), (1, deeper(color, .3))], 0, 0, 1, 1)))
        out.append(circle(x + w * .78, y + h * .55, 1.4, art.ball(GOLD)))
    return out


def roof_mount(art, elems, box, cx, roof_y, h, leg=5.0):
    """A sign standing ON the roof, on two short metal legs planted on the roof's top face (behind the front edge):
    the sign `elems`, drawn in the box (x, y, w, h), is scaled to height h and centred on cx, its legs ending at
    roof_y, with a soft shadow there."""
    bx, by, bw, bh = box
    s = h / bh
    w = bw * s
    nx, ny = cx - w / 2, roof_y - leg - h
    out = [ellipse(cx + 3, roof_y + .6, w * .42, 1.8, art.fade('#1e2228', .28))]
    for fx in (.27, .73):
        x = nx + w * fx
        out.append(path(capsule_d((x, ny + h - 3), (x, roof_y), 1.5), art.tube(METAL, x - 1.5, 0, x + 1.5, 0, user=True)))
    k = lambda v: round(v, 2)
    out.append(group(elems, f'translate({k(nx - bx * s)} {k(ny - by * s)}) scale({k(s)})'))
    return out


def sign_disc(art, cx, cy, r, color, glyph):
    """A round sign standing out from a facade (a disc with its rim and gloss) holding a glyph (list of elements)."""
    out = [circle(cx + 1, cy + 2, r, '#2a1a10', .18), circle(cx, cy, r, art.ball(m_of('#ffffff'), .35, .3, .8)),
           circle(cx, cy, r * .84, art.ball(m_of(color), .38, .32, .78))]
    out += glyph
    out.append(glass(art, circle_pts(cx, cy, r), '#ffffff', element=lambda f: circle(cx, cy, r, f), hl=.45, dots=1))
    return out


# ---------------------------------------------------------------- houses

def house_p(art, roof_m=ROOF_RED, wall=WALL, chimney=True, door_c='#8a4a22', win=True):
    """The sample house's geometry with other colours (for 🏘️, 🏡, 💒...)."""
    out = []
    A, Bp, C, D_, E = (20, 66), (54, 36), (88, 66), (88, 114), (20, 114)
    F, G = (118, 54), (118, 102)
    if chimney:
        out.append(path(poly_d([(95, 22.5), (102.5, 19.5), (102.5, 46), (95, 49)]), art.lin([(0, '#d8704a'), (1, '#b04a2a')], 0, 0, 1, 0)))
        out.append(path(poly_d([(102.5, 19.5), (108, 21.5), (108, 46), (102.5, 46)]), art.lin([(0, '#9a3c22'), (1, '#6e2814')], 0, 0, 1, 0)))
        out.append(path(poly_d([(93.6, 21.5), (102.6, 18), (109.6, 20.6), (100.6, 24.2)]), art.lin([(0, '#f2a080'), (1, '#d8704a')])))
    out += walls(art, [A, Bp, C, D_, E], [C, F, G, D_], wall)
    plane = [(54, 32), (84, 20), (124, 52), (92, 68)]
    out.append(path(poly_d(plane), art.lin([(0, roof_m['light']), (.6, roof_m['base']), (1, roof_m['shade'])], 0, 0, 1, 1)))
    out.append(glass(art, plane, lighter(roof_m['light'], .3), hl=.45, dots=.8))
    edge = [(14, 70), (54, 30), (92, 66), (92, 72), (54, 37), (18, 74)]
    out.append(path(poly_d(edge), art.lin([(0, lighter(roof_m['light'], .25)), (1, roof_m['shade'])], 0, 0, 0, 1)))
    out.append(path(poly_d([(14, 70), (18, 74), (21, 72)]), roof_m['deep']))
    out.append(path(poly_d([(22, 70), (54, 40), (86, 70), (86, 76), (54, 46), (22, 76)]), '#6a4a2a', .2))
    out.append(path(poly_d([(88, 66), (118, 54), (118, 60), (88, 72)]), '#4a3018', .25))
    out += door(art, 44, 88, 18, 26, door_c)
    out.append(path(poly_d([(40, 114), (66, 114), (68, 118), (38, 118)]), '#c8b8a0'))
    if win:
        out += window(art, 28, 84, 9, 9)
        out.append(path(poly_d([(95, 74), (111, 68), (111, 82), (95, 88)]), '#f0e6d8'))
        out.append(path(poly_d([(97, 76), (109, 71.5), (109, 80.5), (97, 85)]), pane_glass(art)))
        out.append(path(poly_d([(97, 76), (101, 74.5), (97, 82)]), WHITE, .45))
    return out


def houses(art):
    """🏘️ houses: two houses side by side, the one behind a little higher, smaller and in other colours."""
    blue = dict(hi='#a8c8ff', light='#6a9aec', base='#4a78d0', shade='#3458a8', deep='#1e3870', bounce='#3a62b8')
    back = house_p(art, blue, ('#f4f8ff', '#dfe8f4', '#c4d0e0', '#9aa8bc'), chimney=False)
    front = house_p(art, ROOF_RED, chimney=True)
    # both on one plot of grass: the second house to the right and a little further back
    out = slab(art, 6, 84, 112, 1.1, m=(4, 2, .52, .04), shadow='more', more=[(52, 89, 112, 1.05), (6, 48, 112, .62)])
    out.append(group(back, 'translate(56 43.3) scale(.55)'))
    out.append(group(front, 'translate(-6.4 41.3) scale(.62)'))
    return out


def house_garden(art):
    """🏡 a house with a garden: the sample house a little smaller, a round tree beside it, flowers and a fence."""
    out = slab(art, 6, 88.4, 111.2, .8, m=(4, 4, 0.52, .16), walk=(53.2, 67.6))
    out.append(group(house_p(art), 'translate(18 20) scale(.8)'))
    # the tree (one leafy crown, its trunk)
    out.append(path(poly_d(rounded_pts([(14, 76), (20, 76), (21, 112), (13, 112)], 2, 3)), art.lin([(0, '#a86e3a'), (1, '#5a3418')], 0, 0, 1, 0)))
    crown = smooth_pts([(17, 34), (30, 40), (34, 56), (30, 74), (17, 82), (4, 74), (0, 56), (4, 40)], 6)
    out.append(path(poly_d(crown), art.ball(m_of('#3cb04a'), .38, .3, .8)))
    out.append(glass(art, crown, '#9af0a8', hl=.4, dots=0))
    # fence
    wood = art.lin([(0, '#ffffff'), (1, '#d8d0c4')], 0, 0, 1, 0)
    for x in range(60, 118, 9):
        out.append(path(poly_d([(x, 118), (x, 104), (x + 2.5, 101), (x + 5, 104), (x + 5, 118)]), wood))
    out.append(rect(58, 108, 63, 3, 1, '#ffffff'))
    for x, y, c in ((30, 115, '#ff5a7a'), (40, 117, '#ffd21e'), (9, 115, '#ff8a3a')):     # little flower heads
        out.append(path(capsule_d((x, y + 2), (x, y + 6), .7), '#3a8a2a'))
        out.append(path(solid_d(*[circle_pts(*polar(x, y, 2.2, a), 1.9, 10) for a in range(-90, 270, 72)]), art.ball(m_of(c), .4, .35, .8)))
        out.append(circle(x, y, 1.3, '#ffe066'))
    return out


def derelict_house(art):
    """🏚️ a derelict house: the house gone grey and crooked, holes in the roof showing the rafters, boarded-up
    windows, a broken door, weeds."""
    roof = dict(hi='#b8a898', light='#98806a', base='#7a6250', shade='#5a4636', deep='#3a2a1e', bounce='#6a5242')
    wall = ('#e8e0d4', '#c8bca8', '#b0a28c', '#8a7c66')
    parts = house_p(art, roof, wall, chimney=True, door_c='#6a5a48', win=False)
    out = slab(art, 20, 88, 114, 1.0, DRY, m=(8, 4, 0.52, .12))
    out.append(group(parts, 'rotate(-3 60 114)'))
    # holes in the roof with rafters
    hole = [(78, 30), (92, 26), (104, 38), (96, 44), (84, 40)]
    out.append(path(poly_d(hole), '#1e140c'))
    for i in range(3):
        x = 82 + i * 7
        out.append(path(poly_d(strip_pts([(x, 28 + i * -1), (x + 8, 44 - i * 1.5)], 2)), '#8a6a4a'))
    # boarded windows
    out.append(path(poly_d([(26, 84), (40, 84), (40, 96), (26, 96)]), '#2a1e14'))
    for (a, b) in (((24, 86), (42, 94)), ((24, 94), (42, 86))):
        out.append(path(poly_d(strip_pts([a, b], 3.2)), art.lin([(0, '#c8a070'), (1, '#8a6a3a')])))
    out.append(path(poly_d([(95, 74), (111, 68), (111, 82), (95, 88)]), '#2a1e14'))
    out.append(path(poly_d(strip_pts([(93, 78), (113, 76)], 3.2)), art.lin([(0, '#c8a070'), (1, '#8a6a3a')])))
    # cracks, weeds
    out += crease(art, [(70, 70), (66, 80), (70, 88)], 1.2, '#4a3a2a', .5)
    for x in (14, 22, 80, 108):
        out.append(path(poly_d([(x - 4, 114), (x - 1, 102), (x, 112), (x + 2, 100), (x + 4, 114)]), '#6a8a2a'))
    return out


def hut(art):
    """🛖 a hut: round mud walls, a tall conical thatched roof with a soft fringe, the dark doorway."""
    out = slab(art, 14, 98, 113, .55)
    wall = art.tube(dict(hi='#f0d8b0', light='#e0c090', base='#c8a070', shade='#9a7448', deep='#6a4a28', bounce='#a07c50'), 20, 0, 108, 0, user=True)
    w = [(22, 70)] + [(64 - 42 * math.cos(math.radians(a)), 112 + 8 * math.sin(math.radians(a))) for a in range(0, 181, 15)] + [(106, 70)]
    w = [(22, 70), (22, 110)] + [(64 - 42 * math.cos(math.radians(a)), 110 + 8 * math.sin(math.radians(a))) for a in range(0, 181, 15)] + [(106, 110), (106, 70)]
    out.append(path(poly_d(w), wall))
    out.append(path(smooth_d([(54, 116), (54, 92), (64, 84), (74, 92), (74, 117)], k=.8), art.lin([(0, '#3a2414'), (1, '#140a04')])))
    thatch = dict(hi='#fff0b0', light='#f0d070', base='#d8a840', shade='#a87a24', deep='#6a4a10', bounce='#b88a30')
    roof = smooth_pts([(64, 8), (84, 34), (114, 72), (106, 80), (86, 78), (64, 82), (42, 78), (22, 80), (14, 72), (44, 34)], 6)
    out.append(path(poly_d(roof), art.lin([(0, thatch['hi']), (.35, thatch['light']), (.7, thatch['base']), (1, thatch['shade'])], 20, 10, 110, 80, user=True)))
    for x in (40, 56, 72, 88):
        out += crease(art, [(64, 14), ((64 + x) / 2, 46), (x, 76)], 1.4, thatch['deep'], .3)
    out.append(glass(art, roof, '#fff0a0', hl=.4, dots=0))
    out.append(path(poly_d([(60, 6), (64, 0), (68, 6), (66, 12), (62, 12)]), thatch['shade']))
    return out


# ---------------------------------------------------------------- city buildings

def office(art):
    """🏢 an office building: a tall tower with a blue glass curtain wall in bands, the floor slabs as light lines."""
    out = slab(art, 32, 82, 114, .85, STONE_GROUND, m=(8, 6, 0.52, .2))
    x0, x1, yt, yb, dep = 32, 82, 12, 114, .85
    f, s, t = box_pts(x0, x1, yt, yb, dep)
    out.append(path(poly_d(f), art.lin([(0, '#cfeeff'), (.45, '#6ab0ec'), (1, '#2a6ab8')], 0, 0, 1, 1)))
    out.append(path(poly_d(s), art.lin([(0, '#3a78c0'), (1, '#1a4280')], 0, 0, 1, 1)))
    out.append(path(poly_d(t), art.lin([(0, '#f4f6f8'), (1, '#c4ccd8')], 0, 0, 1, 1)))
    for i in range(1, 10):
        y = yt + (yb - yt) * i / 10
        out.append(rect(x0, y - .8, x1 - x0, 1.6, 0, '#e8f2fa', .75))
        out.append(path(poly_d(side_quad(x1, 0, 1, y - .8, y + .8, dep)), '#9ab8d8', .6))
    for x in (44.5, 57, 69.5):
        out.append(rect(x - .5, yt, 1, yb - yt, 0, '#e8f2fa', .45))
    # the sky reflected: one big soft diagonal sheen across the front
    out.append(path(poly_d(clip([(x0, 60), (x1, 20), (x1, 40), (x0, 84)], f)), WHITE, .22))
    out.append(path(poly_d(rrect_pts(52, 100, 12, 14, 1)), '#1e3a60'))
    out.append(path(poly_d(rrect_pts(53.5, 101.5, 9, 12.5, .8)), sky_glass(art, 100, 114)))
    return out


def civic(art, base, emblem, roof='#e8402a', cols=4, rows=2, x0=16, x1=86, yt=48, yb=112, depth=1.0, band=None):
    """A civic building (post office, hospital, bank...): a block with a coloured cornice, two rows of windows, the
    glass entrance in the middle, an emblem on the front."""
    out = slab(art, x0, x1, yb, depth, STONE_GROUND, m=(7, 4, 0.52, .12))
    out += tower_block(art, x0, x1, yt, yb, base, depth)
    # cornice band along the top of the front and side
    out.append(path(poly_d([(x0 - 1, yt), (x1 + 1, yt), (x1 + 1, yt + 6), (x0 - 1, yt + 6)]), art.lin([(0, lighter(roof, .3)), (1, roof)])))
    out.append(path(poly_d(side_quad(x1 + 1, 0, 1, yt, yt + 6, depth)), deeper(roof, .25)))
    if band:
        out.append(path(poly_d([(x0, yb - 26), (x1, yb - 26), (x1, yb - 22), (x0, yb - 22)]), band))
    out += grid(art, x0 + 4, x1 - 4, yt + 10, yb - 28, cols, rows)
    out += side_grid(art, x1, .12, .9, yt + 10, yb - 28, 2, rows, depth)
    cx = (x0 + x1) / 2
    out += door(art, cx - 9, yb - 20, 18, 20, glass_=True)
    out.append(path(poly_d([(cx - 13, yb), (cx + 13, yb), (cx + 15, yb + 3), (cx - 15, yb + 3)]), '#c8c0b4'))
    out += emblem
    return out


def post_office(art):
    """🏤 a post office: the building with the big envelope sign on its front."""
    env = [path(poly_d(rrect_pts(32, 18, 38, 26, 3)), art.lin([(0, '#ffffff'), (1, '#d6dce6')], 0, 0, 1, 1)),
           path(poly_d([(33, 19.5), (51, 33), (69, 19.5)]), '#b8c2d0'),
           path(poly_d(strip_pts([(33, 19.5), (51, 33), (69, 19.5)], 2)), '#8a96aa')]
    sign = [path(poly_d(rrect_pts(25, 10, 52, 42, 6)), '#2a1a10', .2, transform='translate(1 2)'),
            path(poly_d(rrect_pts(25, 10, 52, 42, 6)), art.ball(m_of('#e8402a'), .35, .3, .85))] + env
    sign.append(glass(art, rrect_pts(25, 10, 52, 42, 6), '#ffffff', hl=.4, dots=0))
    return civic(art, '#f6ead8', roof_mount(art, sign, (25, 10, 52, 42), 64, 51, 38), '#e8402a', yt=56)


def jp_post_office(art):
    """🏣 a Japanese post office: a white building with a red band, the red 〒 postal mark on a round sign."""
    mark = [path(capsule_d((40, 24), (62, 24), 3.4) + capsule_d((40, 32), (62, 32), 3.4) + capsule_d((51, 32), (51, 50), 3.4), '#e8302a')]
    sign = sign_disc(art, 51, 34, 23, '#ffffff', mark)
    return civic(art, '#f4f6f8', roof_mount(art, sign, (28, 11, 46, 46), 64, 51, 40), '#e8302a', yt=56, band='#e8302a')


def hospital(art):
    """🏥 a hospital: a tall white building, the red cross standing on a white sign at the top of its front, rows of
    blue windows, the glass entrance."""
    cross = []
    red = art.lin([(0, '#ff6a6a'), (1, '#c81a28')], 0, 0, 1, 1)
    cross.append(path(poly_d(rrect_pts(30, 2, 42, 42, 6)), '#2a1a10', .18, transform='translate(1 2)'))
    cross.append(path(poly_d(rrect_pts(30, 2, 42, 42, 6)), art.ball(m_of('#ffffff'), .35, .3, .85)))
    cross.append(path(poly_d(rrect_pts(44.5, 7, 13, 32, 2)) + poly_d(rrect_pts(35, 16.5, 32, 13, 2)), red))
    cross.append(glass(art, rrect_pts(30, 2, 42, 42, 6), '#ffffff', hl=.4, dots=0))
    return civic(art, '#f4f6f9', roof_mount(art, cross, (30, 2, 42, 42), 64.5, 45, 37), '#2f7fe6', cols=4, rows=3, yt=50)


def bank(art):
    """🏦 a bank: a stone building with a pediment and four columns on its front, a golden coin in the pediment."""
    out = slab(art, 13, 89, 112, 1.0, STONE_GROUND, m=(4, 2, 0.52, .1))
    x0, x1, yt, yb = 16, 86, 46, 108
    base = '#efe6d4'
    out += tower_block(art, x0, x1, yt, yb, base, 1.0)
    # pediment (front) and its roof slope on the side
    ped = [(x0 - 3, yt), (51, 14), (x1 + 3, yt)]
    out.append(path(poly_d([(51, 14), (81, 2), (x1 + 33, yt - 12), (x1 + 3, yt)]), art.lin([(0, '#bfe0d4'), (1, '#6aa898')], 0, 0, 1, 1)))
    out.append(path(poly_d(ped), art.lin([(0, '#fffaf0'), (1, '#e0d4bc')], 0, 0, 1, 1)))
    out.append(path(poly_d(strip_pts([(x0 - 3, yt), (51, 14), (x1 + 3, yt)], 2.4)), '#c8b898', .8))
    out.append(path(poly_d(rrect_pts(x0 - 3, yt, x1 - x0 + 6, 5, 1)), art.lin([(0, '#ffffff'), (1, '#d8ccb4')])))
    out.append(circle(52, 34, 10.5, '#5a3a06', .25))
    out.append(circle(51, 33, 10.5, art.ball(GOLD, .35, .3, .8)))
    out.append(path(f'M44 33a7 7 0 1 0 14 0a7 7 0 1 0 -14 0ZM46 33a5 5 0 1 1 10 0a5 5 0 1 1 -10 0Z', '#b07a08', .7, evenodd=True))
    out.append(path(poly_d(rrect_pts(49.6, 28, 2.8, 10, 1)), '#b07a08', .8))
    # columns
    for x in (24, 40, 62, 78):
        out.append(path(poly_d(rrect_pts(x - 4, yt + 5, 8, yb - yt - 9, 1)), art.tube(dict(hi='#ffffff', light='#ffffff', base='#ebe2cf',
                                                                                     shade='#c4b496', deep='#9a8a6a', bounce='#b0a080'), 0, 0, 1, 0)))
        out.append(rect(x - 5.5, yt + 5, 11, 3, 1, '#fffaf0'))
    out += door(art, 45, 86, 12, 22, '#6a4a2a')
    out.append(path(poly_d([(x0 - 4, yb), (x1 + 4, yb), (x1 + 6, yb + 6), (x0 - 6, yb + 6)]), art.lin([(0, '#f4ecdc'), (1, '#c8bca4')])))
    out += side_grid(art, x1, .2, .85, yt + 12, yb - 10, 2, 2)
    return out


def hotel(art, love=False):
    """🏨 a hotel: a tall block with many windows and a big sign with an H on its top. 🏩 a love hotel: the same
    block in pink with a heart on the sign."""
    out = slab(art, 24, 80, 114, .9, STONE_GROUND, m=(8, 6, 0.52, .16))
    base = '#ffd0e0' if love else '#e8f0f8'
    x0, x1, yt, yb = 24, 80, 40, 114
    out += tower_block(art, x0, x1, yt, yb, base, .9)
    out += grid(art, x0 + 4, x1 - 4, yt + 6, yb - 22, 4, 4, gap=.42)
    out += side_grid(art, x1, .12, .9, yt + 6, yb - 22, 2, 4, .9)
    out += door(art, 43, yb - 16, 18, 16, glass_=True)
    out.append(path(poly_d(rrect_pts(38, yb - 20, 28, 4, 1.5)), '#e8402a' if not love else '#c8306a'))
    # the sign on the roof
    sx, sy = 52, 15
    col = '#ff4a8a' if love else '#e8402a'
    board = rrect_pts(sx - 22, sy - 13, 44, 30, 7)
    sign = [path(poly_d(board), '#2a1a10', .2, transform='translate(1 2)'), path(poly_d(board), art.ball(m_of(col), .35, .3, .85))]
    if love:
        sign += heart_shape(art, sx, sy + 2, 13)
    else:
        h = art.lin([(0, '#ffffff'), (1, '#e6eaf0')], 0, 0, 0, 1)
        sign += [path(capsule_d((sx - 8, sy - 6), (sx - 8, sy + 10), 3.4) + capsule_d((sx + 8, sy - 6), (sx + 8, sy + 10), 3.4)
                      + capsule_d((sx - 8, sy + 2), (sx + 8, sy + 2), 3), h)]
    sign.append(glass(art, board, '#ffffff', hl=.45, dots=1))
    out += roof_mount(art, sign, (sx - 22, sy - 13, 44, 30), 64, yt - 5, 28)
    return out


def heart_shape(art, cx, cy, s, color='#ffffff'):
    t = f'translate({num(cx)} {num(cy)}) scale({num(s)})'
    d = ('M0 .95C-.16 .8-1 .26-1-.3C-1-.76-.62-.96-.33-.96C-.15-.96-.04-.86 0-.7C.04-.86 .15-.96 .33-.96'
         'C.62-.96 1-.76 1-.3C1 .26 .16 .8 0 .95Z')
    return [path(d, art.lin([(0, '#ffffff'), (1, '#ffd6e4')]), transform=t)]


def store(art):
    """🏪 a convenience store: a low wide shop with a big glass front and door, the long coloured sign band over
    it, a striped awning."""
    out = slab(art, 10, 88, 112, 1.0, STONE_GROUND, m=(5, 3, 0.52, .1))
    x0, x1, yt, yb = 10, 88, 54, 112
    out += tower_block(art, x0, x1, yt, yb, '#f4f6f8', 1.0)
    for y, h, c in ((yt + 1, 8, '#1fa856'), (yt + 9, 5, '#ff8a1e'), (yt + 14, 6, '#e8303a')):
        out.append(rect(x0, y, x1 - x0, h, 0, art.lin([(0, lighter(c, .2)), (1, c)])))
        out.append(path(poly_d(side_quad(x1, 0, 1, y, y + h)), deeper(c, .25)))
    # shopfront glass and door
    out.append(path(poly_d(rrect_pts(x0 + 4, yt + 22, 46, 32, 2)), '#5a6474'))
    out.append(path(poly_d(rrect_pts(x0 + 6, yt + 24, 42, 28, 1.5)), sky_glass(art, yt + 24, yt + 52)))
    out.append(path(poly_d(clip([(x0 + 14, yt + 24), (x0 + 24, yt + 24), (x0 + 16, yt + 52), (x0 + 6, yt + 52)],
                                rrect_pts(x0 + 6, yt + 24, 42, 28, 1.5))), WHITE, .3))
    for x in (x0 + 20, x0 + 34):
        out.append(rect(x, yt + 24, 1.4, 28, 0, '#5a6474'))
    out += door(art, x1 - 24, yt + 24, 16, yb - yt - 24, glass_=True)
    out += side_grid(art, x1, .2, .8, yt + 24, yt + 44, 2, 1)
    return out


def school(art):
    """🏫 a school: a long red-brick building, the clock tower rising from the middle of its roof with a little
    pitched roof and a bell, rows of white-framed windows, the front door."""
    out = slab(art, 10, 92, 112, .9, STONE_GROUND, m=(5, 3, 0.52, .1))
    x0, x1, yt, yb = 10, 92, 58, 112
    brick = '#d8603a'
    out += tower_block(art, x0, x1, yt, yb, brick, .9, roof='#a8a49c')
    # two rows of windows; on the ground floor the door takes the place of the two middle ones
    out += grid(art, x0 + 4, x1 - 4, yt + 8, yt + 29, 6, 1, gap=.45, frame='#ffffff')
    out += grid(art, x0 + 4, x0 + 28.7, yt + 29, yb - 4, 2, 1, gap=.45, frame='#ffffff')
    out += grid(art, x1 - 28.7, x1 - 4, yt + 29, yb - 4, 2, 1, gap=.45, frame='#ffffff')
    out += door(art, 43, yb - 21, 16, 21, '#5a3418')
    # the clock tower
    tx0, tx1 = 40, 62
    out += tower_block(art, tx0, tx1, 30, yt + 2, brick, .45, roof='#a8a49c')[:2]
    rf = [(tx0 - 3, 30), (51, 14), (tx1 + 3, 30)]
    out.append(path(poly_d([(51, 14), (58, 11), (tx1 + 16, 24.6), (tx1 + 3, 30)]), art.lin([(0, '#6a8ac8'), (1, '#2a4a8a')])))
    out.append(path(poly_d(rf), art.lin([(0, '#8ab0f0'), (1, '#3a62b0')], 0, 0, 1, 1)))
    out.append(circle(51, 42, 10, art.ball(GOLD, .35, .3, .8)))
    out.append(circle(51, 42, 8, art.rad([(0, '#ffffff'), (1, '#dfe4ea')])))
    out.append(path(capsule_d((51, 42), (51, 36), 1.3) + capsule_d((51, 42), (55.5, 44), 1.3), '#1f2a44'))
    return out


def department_store(art):
    """🏬 a department store: a big block with tall display windows under coloured awnings at street level, rows of
    windows above, a banner and flags on the roof."""
    out = slab(art, 12, 86, 112, 1.0, STONE_GROUND, m=(6, 4, 0.52, .1))
    x0, x1, yt, yb = 12, 86, 34, 112
    out += tower_block(art, x0, x1, yt, yb, '#f2e6d4', 1.0)
    out += grid(art, x0 + 4, x1 - 4, yt + 6, yb - 38, 5, 3, gap=.4)
    out += side_grid(art, x1, .12, .9, yt + 6, yb - 38, 2, 3)
    for i, c in enumerate(('#e8303a', '#2f7fe6', '#ffb81a')):
        xa = x0 + 3 + i * 24.6
        out.append(path(poly_d(rrect_pts(xa, yb - 28, 21, 26, 1.5)), sky_glass(art, yb - 28, yb - 2)))
        aw = [(xa - 2, yb - 34), (xa + 23, yb - 34), (xa + 25, yb - 26), (xa - 4, yb - 26)]
        out.append(path(poly_d(aw), art.lin([(0, lighter(c, .3)), (1, deeper(c, .15))])))
        for k in range(1, 4):
            sx = xa - 2 + k * 6.2
            out.append(path(poly_d([(sx, yb - 34), (sx + 3, yb - 34), (sx + 3.6, yb - 26), (sx + .4, yb - 26)]), '#ffffff', .8))
    for x, c in ((26, '#e8303a'), (72, '#2f7fe6')):
        out.append(path(capsule_d((x, yt - 22), (x, yt), 1.2), '#6a7280'))
        out.append(path(smooth_d([(x, yt - 22), (x + 12, yt - 20), (x + 11, yt - 15), (x, yt - 14)], k=.6), art.lin([(0, lighter(c, .3)), (1, c)])))
    return out


def factory(art):
    """🏭 a factory: a long hall with a saw-tooth roof of north lights, two tall chimneys with white smoke, big
    doors."""
    out = slab(art, 8, 84, 112, 1.0, STONE_GROUND, m=(4, 4, 0.52, .1))
    x0, x1, yt, yb = 8, 84, 66, 112
    base = '#c8ccd2'
    # chimneys at the back with smoke
    for x, h in ((92, 18), (106, 26)):
        out.append(path(poly_d(rrect_pts(x, h, 9, 60, 1)), art.tube(m_of('#c8604a'), 0, 0, 1, 0)))
        for y in (h + 6, h + 16):
            out.append(rect(x, y, 9, 3, 0, '#ffffff', .9))
    for x, y, r, op in ((97, 13, 7, 1), (88, 9, 6, .85), (111, 17, 7.5, 1), (118, 10, 6, .85)):
        out.append(circle(x, y, r, art.rad([(0, '#ffffff', op), (.6, '#d8e0ea', op), (.9, '#a8b4c4', op * .8), (1, '#a8b4c4', 0)], .4, .35, .6)))
    out += tower_block(art, x0, x1, yt, yb, base, 1.0)
    # saw-tooth roof seen from the front: three teeth with glazed vertical faces
    for i in range(3):
        xa = x0 + i * (x1 - x0) / 3
        xb = xa + (x1 - x0) / 3
        out.append(path(poly_d([(xa, yt), (xa, yt - 18), (xb, yt)]), art.lin([(0, '#e8eaee'), (1, '#9aa2ae')], 0, 0, 1, 1)))
        out.append(path(poly_d([(xa + 1.4, yt - 1), (xa + 1.4, yt - 15), (xa + 9, yt - 11), (xa + 9, yt - 1)]), art.lin([(0, '#a8d4f0'), (1, '#3e72a8')])))
    out.append(path(poly_d([(x1, yt), (x1 - (x1 - x0) / 3, yt - 18), (x1 - (x1 - x0) / 3 + 30, yt - 30), (x1 + 30, yt - 12)]),
                    art.lin([(0, '#d8dce2'), (1, '#8a929e')], 0, 0, 1, 1)))
    for xa in (16, 46):
        out.append(path(poly_d(rrect_pts(xa, yb - 26, 20, 26, 1.5)), art.lin([(0, '#8a929e'), (1, '#4a525e')], 0, 0, 0, 1)))
        for y in range(int(yb - 23), int(yb), 5):
            out.append(rect(xa + 1, y, 18, 1.2, 0, '#2a2e36', .4))
    out += side_grid(art, x1, .15, .85, yt + 8, yt + 24, 2, 1)
    return out


def construction_site(art):
    """🏗️ building construction: the steel frame of a building going up in orange girders, the tall tower crane
    with its jib and hook over it."""
    out = slab(art, 14, 102, 112, .5, STONE_GROUND, m=(10, 8, 0.52, .5))
    girder = art.lin([(0, '#ffb84a'), (1, '#e8780a')], 0, 0, 1, 1)
    girder_s = art.lin([(0, '#d8780a'), (1, '#a85006')], 0, 0, 1, 1)
    # the frame: columns and floors (front) and their side
    x0, x1, yt, yb = 16, 70, 50, 112
    # the building going up: two concrete storeys already cast, with the dark openings of their windows
    out += tower_block(art, x0 + 1, x1 - 1, yt + 20, yb, '#c4c6c8', .6, roof='#d8dadc')
    for y in (yt + 26, yt + 46):
        for x in (x0 + 7, (x0 + x1) / 2 + 3):
            out.append(path(poly_d(rrect_pts(x, y, 14, 9, 1)), '#3a3e44'))
        out.append(path(poly_d(side_quad(x1 - 1, .25, .65, y, y + 9, .6)), '#2a2e34'))
    for y in (yt, yt + 20, yt + 40):
        out.append(path(poly_d(side_quad(x1, 0, .6, y, y + 4)), girder_s))
        out.append(rect(x0, y, x1 - x0, 4, .5, girder))
    for x in (x0, (x0 + x1) / 2 - 2, x1 - 4):
        out.append(rect(x, yt, 4, yb - yt, .5, girder))
    out.append(path(poly_d(side_quad(x1, .56, .6, yt, yb)), girder_s))
    for y in (yt + 4, yt + 24, yt + 44):
        out.append(path(poly_d(strip_pts([(x0 + 4, y), ((x0 + x1) / 2 - 2, y + 16)], 2)), '#c86a0a', .7))
    # the tower crane: a lattice mast, the jib, counter-jib, cab, hook
    mx = 96
    out.append(path(poly_d(rrect_pts(mx - 4, 14, 8, 98, 1)), art.tube(m_of('#ffc21a'), 0, 0, 1, 0)))
    for y in range(18, 102, 10):
        out.append(path(poly_d(strip_pts([(mx - 4, y), (mx + 4, y + 10)], 1.2)), '#a86e08', .7))
    out.append(path(poly_d(rrect_pts(14, 12, 112, 6, 1)), art.lin([(0, '#ffd84a'), (1, '#d8900a')])))
    for x in range(18, 124, 8):
        out.append(path(poly_d(strip_pts([(x, 12), (x + 4, 18)], 1)), '#a86e08', .6))
    out.append(path(poly_d(rrect_pts(110, 18, 14, 10, 1.5)), art.lin([(0, '#8a929e'), (1, '#3a3f48')])))
    out.append(path(poly_d(rrect_pts(mx - 7, 18, 14, 10, 2)), art.lin([(0, '#ffd84a'), (1, '#c8800a')])))
    out.append(path(poly_d(rrect_pts(mx - 4, 20, 6, 5, 1)), sky_glass(art, 20, 25)))
    out.append(path(poly_d(strip_pts([(36, 18), (36, 40)], 1)), '#3a3f48'))
    out.append(path(poly_d(rrect_pts(32.5, 39, 7, 5, 1.2)), art.lin([(0, '#ffd84a'), (1, '#c8800a')])))
    out.append(path(poly_d(strip_pts(smooth_pts([(36, 44), (36, 50), (34.5, 53), (31.5, 53), (30, 50.5)], 3, closed=False), 1.8)), '#3a3f48'))
    return out


def classical(art):
    """🏛️ a classical building: a marble temple front on its steps, six fluted columns under the entablature and the
    triangular pediment, the roof running back."""
    marble = dict(hi='#ffffff', light='#ffffff', base='#eeeae2', shade='#c8c0b2', deep='#9a9282', bounce='#b0a898')
    out = slab(art, 10, 92, 106, .9, STONE_GROUND, m=(5, 3, 0.52, .1))
    x0, x1, yt, yb = 10, 92, 50, 104
    # side wall and roof going back
    out.append(path(poly_d(side_quad(x1, 0, .9, yt + 6, yb)), side_wall(art, '#e8e2d6')))
    out.append(path(poly_d([(51, 22), (78, 11.2), (x1 + 4 + 27, yt - 10.8), (x1 + 4, yt)]), art.lin([(0, '#f4f0e8'), (1, '#b8b0a2')], 0, 0, 1, 1)))
    # the cella wall in shade behind the colonnade, and pilasters along the side wall
    out.append(path(poly_d(rrect_pts(x0 + 4, yt + 6, x1 - x0 - 8, yb - yt - 6, 0)), art.lin([(0, '#c8c0b0'), (.5, '#a8a092'), (1, '#8a8274')], 0, 0, 0, 1)))
    for u in (.25, .5, .75):
        out.append(path(poly_d(side_quad(x1, u - .035, u + .035, yt + 8, yb - 1, .9)), '#fffaf2', .7))
        out.append(path(poly_d(side_quad(x1, u + .035, u + .07, yt + 8, yb - 1, .9)), '#8a8274', .35))
    for i in range(6):
        x = x0 + 8 + i * 13.2
        out.append(path(poly_d(rrect_pts(x - 4, yt + 8, 8, yb - yt - 10, 1)), art.tube(marble, 0, 0, 1, 0)))
        for k in (-1.6, 1.6):
            out.append(rect(x + k - .4, yt + 10, .8, yb - yt - 14, 0, '#a8a090', .35))
        out.append(rect(x - 5.5, yt + 6, 11, 3, 1, '#ffffff'))
        out.append(rect(x - 5.5, yb - 3, 11, 3, 1, '#e8e2d6'))
    out.append(path(poly_d(rrect_pts(x0 - 2, yt, x1 - x0 + 4, 7, 1)), art.lin([(0, '#ffffff'), (1, '#d8d0c2')])))
    out.append(path(poly_d([(x0 - 4, yt), (51, 22), (x1 + 4, yt)]), art.lin([(0, '#ffffff'), (1, '#ddd6c8')], 0, 0, 1, 1)))
    out.append(path(poly_d([(x0 + 8, yt - 2.5), (51, 27), (x1 - 8, yt - 2.5)]), '#c8c0b2', .6))
    for i, (dy, ins) in enumerate(((0, 0), (5, 3), (10, 6))):
        out.append(path(poly_d([(x0 - 4 - ins * .8, yb + dy), (x1 + 4 + ins * .8, yb + dy), (x1 + 4 + ins * .8, yb + dy + 5), (x0 - 4 - ins * .8, yb + dy + 5)]),
                        art.lin([(0, '#ffffff'), (1, '#cfc8ba')])))
    return out


# ---------------------------------------------------------------- materials

def brick(art):
    """🧱 bricks: a short stretch of wall in three-quarter view, the red bricks in courses with pale mortar, each
    brick a block with its lit top and front."""
    out = [contact_shadow(art, 66, 118, 56, 6, .3)]
    m = dict(hi='#ffb090', light='#f0805a', base='#d05a36', shade='#a83e22', deep='#6e2412', bounce='#b84a2a')
    x0, x1, y0, rows = 10, 96, 40, 5
    h = (112 - y0) / rows
    d = (24, -12)
    out.append(path(poly_d([(x0, y0), (x1, y0), (x1, 112), (x0, 112)]), '#e8dcc8'))
    out.append(path(poly_d([(x1, y0), (x1 + d[0], y0 + d[1]), (x1 + d[0], 112 + d[1]), (x1, 112)]), '#c8b8a0'))
    out.append(path(poly_d([(x0, y0), (x0 + d[0], y0 + d[1]), (x1 + d[0], y0 + d[1]), (x1, y0)]), '#f4ece0'))
    for r in range(rows):
        y = y0 + r * h
        off = 0 if r % 2 == 0 else -14
        x = x0 + off
        while x < x1:
            xa, xb = max(x0, x) + 1.2, min(x1, x + 28) - 1.2
            if xb - xa > 3:
                out.append(path(poly_d(rrect_pts(xa, y + 1.2, xb - xa, h - 2.4, 1.2)), art.lin([(0, m['light']), (.6, m['base']), (1, m['shade'])], 0, 0, 1, 1)))
            x += 28
        # the bricks on the side face
        for u0, u1 in (((0, .48), (.52, 1)) if r % 2 == 0 else ((0, .2), (.24, .72), (.76, 1))):
            q = [(x1 + d[0] * u0 + .6, y + 1.2 + d[1] * u0), (x1 + d[0] * u1 - .6, y + 1.2 + d[1] * u1),
                 (x1 + d[0] * u1 - .6, y + h - 1.2 + d[1] * u1), (x1 + d[0] * u0 + .6, y + h - 1.2 + d[1] * u0)]
            out.append(path(poly_d(q), art.lin([(0, m['shade']), (1, m['deep'])], 0, 0, 1, 1)))
    # top bricks
    for i in range(3):
        xa = x0 + i * 28 + 1.2
        q = [(xa, y0 - .5), (xa + d[0] * .45, y0 - .5 + d[1] * .45), (xa + 25.6 + d[0] * .45, y0 - .5 + d[1] * .45), (xa + 25.6, y0 - .5)]
        out.append(path(poly_d(q), art.lin([(0, m['hi']), (1, m['light'])], 0, 0, 1, 1)))
        q = [(xa + d[0] * .5, y0 - .5 + d[1] * .5), (xa + d[0], y0 - .5 + d[1]), (xa + 25.6 + d[0], y0 - .5 + d[1]),
             (xa + 25.6 + d[0] * .5, y0 - .5 + d[1] * .5)]
        out.append(path(poly_d(q), art.lin([(0, m['hi']), (1, m['light'])], 0, 0, 1, 1)))
    return out


def rock(art):
    """🪨 a rock: a grey boulder cut into flat facets with chipped edges: light planes on the top left, shade on
    the bottom right, a soft shadow under it."""
    m = dict(hi='#eceae4', light='#c4c0b8', base='#9e9a90', shade='#76726a', deep='#545048')
    out = [contact_shadow(art, 66, 112, 56, 7, .35)]
    sil = [(12, 98), (10, 74), (24, 46), (50, 28), (82, 26), (106, 40), (120, 70), (114, 100), (86, 112), (36, 112)]
    out.append(path(poly_d(rounded_pts(sil, 3, 3)), m['deep']))
    T1, T2, F, R, B = (54, 50), (86, 46), (62, 80), (98, 76), (78, 100)
    faces = [([(24, 46), (50, 28), (82, 26), (106, 40), T2, T1], m['hi']),
             ([(10, 74), (24, 46), T1, F, (40, 84)], mix(m['hi'], m['light'], .55)),
             ([T1, T2, R, F], m['light']),
             ([T2, (106, 40), (120, 70), R], m['shade']),
             ([(12, 98), (10, 74), (40, 84), F, B, (86, 112), (36, 112)], mix(m['base'], m['shade'], .3)),
             ([F, R, B], m['base']),
             ([R, (120, 70), (114, 100), (86, 112), B], m['deep'])]
    for pts, col in faces:
        out.append(path(poly_d(rounded_pts(pts, 1.6, 2)), col))
    out.append(path(poly_d([(30, 50), (50, 32), (78, 30), (60, 40)]), WHITE, .35))
    return out


def wood(art):
    """🪵 wood: a log lying at three-quarters: the brown bark along it, the pale cut end with its growth rings
    and a crack."""
    bark = dict(hi='#c8946a', light='#a8724a', base='#865430', shade='#643a1e', deep='#3e220e', bounce='#704424')
    out = [contact_shadow(art, 64, 112, 58, 7, .35)]
    cx, cy, rx, ry = 96, 66, 22, 30
    body = [(26, 40)] + [(cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a))) for a in range(-110, 111, 10)] + [(26, 92)]
    body = [(20, 38), (cx - 8, 36)] + [(cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a))) for a in range(-90, 91, 10)] + [(cx - 8, 96), (20, 94)]
    pts = rounded_pts(body[:2], 1) if False else body
    log = smooth_pts([(18, 40), (60, 36), (96, 36), (96, 96), (60, 96), (18, 92), (8, 66)], 6)
    out.append(path(poly_d(log), art.lin([(0, bark['light']), (.3, bark['hi']), (.55, bark['base']), (.85, bark['shade']), (1, bark['deep'])], 0, 36, 0, 96, user=True)))
    for y in (48, 62, 78):
        out += crease(art, [(16, y + 2), (50, y), (90, y + 1)], 1.6, bark['deep'], .4)
    out.append(ellipse(cx, cy, rx, ry, art.rad([(0, '#f4dcb0'), (.7, '#e8c48a'), (1, '#c89a5a')], .45, .45, .6)))
    for k in (.72, .48, .26):
        e = ellipse_pts(cx, cy, rx * k, ry * k, 30)
        out += crease(art, e[::5] + [e[0]], 1.2, '#b0804a', .45)
    out.append(path(poly_d(strip_pts([(cx + 2, cy - 2), (cx + 14, cy - 18)], 1.8)), '#8a5a2a', .6))
    out.append(path(f'M{cx - rx} {cy}a{rx} {ry} 0 1 0 {2 * rx} 0a{rx} {ry} 0 1 0 {-2 * rx} 0ZM{cx - rx + 3} {cy}a{rx - 3} {ry - 3} 0 1 1 {2 * (rx - 3)} 0a{rx - 3} {ry - 3} 0 1 1 {-2 * (rx - 3)} 0Z',
                    art.lin([(0, bark['base']), (1, bark['deep'])]), evenodd=True))
    out.append(glass(art, log, '#e8b080', hl=.3, dots=0, edge=.2))
    return out


DRAW = {
    '1f3d8': houses,
    '1f3e1': house_garden,
    '1f3da': derelict_house,
    '1f6d6': hut,
    '1f3e2': office,
    '1f3e4': post_office,
    '1f3e3': jp_post_office,
    '1f3e5': hospital,
    '1f3e6': bank,
    '1f3e8': hotel,
    '1f3e9': lambda art: hotel(art, True),
    '1f3ea': store,
    '1f3eb': school,
    '1f3ec': department_store,
    '1f3ed': factory,
    '1f3d7': construction_site,
    '1f3db': classical,
    '1f9f1': brick,
    '1faa8': rock,
    '1fab5': wood,
}
