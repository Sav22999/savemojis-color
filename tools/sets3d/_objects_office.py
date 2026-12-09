"""SavEmojis Color 3D (style B) — objects: writing and office (✏️ ✒️ 🖋️ 🖊️ 🖌️ 🖍️ 📝 🪌 💼 📁 📂 🗂️ 📅 📆 🗒️ 🗓️ 📇 📈 📉
📊 📋 📌 📍 📎 🖇️ 📏 📐 ✂️ 🗃️ 🗄️ 🗑️).

Pens and pencils are built standing (tip down, x = 0) and turned 45° so the tip points to the bottom left; in their
own frame the light comes from the left, so their cylinders are lit on the left edge."""

from sets3d._objects_k import *  # noqa: F401,F403
from sets3d._objects_paper import text_lines

TILT = 'translate(64 64) rotate(45)'


def tube_x(art, m, w):
    """A cylinder across x from -w to w in the tool's own frame (lit from the left)."""
    sm = soft(m)
    return lg(art, [(0, sm['light']), (.25, sm['hi']), (.5, sm['base']), (.85, sm['shade']), (1, sm['deep'])], (-w, 0), (w, 0))


def tool_shadow(art):
    return contact_shadow(art, 64, 116, 44, 5, .2)


def pencil_parts(art, s=1.0, color='#ffc21e'):
    m = M(color)
    sm = soft(m)
    g = []
    # the hexagonal body: three facets in three tones
    w = 9
    g.append(rect(-w, -46, w * 2, 78, 0, sm['base']))
    g.append(rect(-w, -46, w * .66, 78, 0, sm['light']))
    g.append(rect(w * .34, -46, w * .66, 78, 0, sm['shade']))
    g.append(rect(-w * .6, -46, 1.6, 78, 0, WHITE, .35))
    # the sharpened wood and the graphite point
    g.append(path(smooth_d([(-w, 32), (w, 32), (2.6, 52), (-2.6, 52)], k=.15), lg(art, [(0, '#ffe0b0'), (.6, '#e8b878'), (1, '#b88a4a')], (-w, 0), (w, 0))))
    g.append(path(poly_d([(-w, 32), (-w * .34, 35), (w * .34, 33), (w, 32), (w, 31), (-w, 31)]), sm['deep'], .5))
    g.append(path(smooth_d([(-2.8, 51), (2.8, 51), (.6, 60), (-.6, 60)], k=.3), lg(art, [(0, '#6a707c'), (1, '#1a1d22')], (-3, 0), (3, 0))))
    # the metal ferrule and the pink eraser
    g.append(rect(-w - .4, -58, w * 2 + .8, 13, 1.5, tube_x(art, METAL, w)))
    for y in (-55, -50):
        g.append(rect(-w - .4, y, w * 2 + .8, 1.4, 0, '#6e7684', .5))
    g.append(path(smooth_d([(-w, -58), (w, -58), (w, -66), (6, -70), (-6, -70), (-w, -66)], k=.4), tube_x(art, M('#ff8aa0'), w)))
    return g


def pencil(art):
    return [tool_shadow(art), group(pencil_parts(art), TILT + ' scale(1.05)')]


def black_nib(art):
    m = BLACK
    g = []
    # the nib of a dip pen: shoulders at the top, the point at the bottom, the slit and the breather hole
    nib = [(0, 58), (6, 40), (16, 14), (20, -10), (22, -40), (12, -48), (-12, -48), (-22, -40), (-20, -10), (-16, 14), (-6, 40)]
    g.append(path(smooth_d(nib, k=.6), tube_x(art, M('#4a505a', '#9aa2ae'), 22)))
    g.append(path(smooth_d([(-14, -6), (-10, 18), (-3, 44), (-6, 20), (-9, -4)], k=.6), WHITE, .3))
    g.append(path(poly_d(strip_pts([(0, 12), (0, 57)], 1.6)), '#f3efe6'))
    g.append(circle(0, 8, 4.6, '#f3efe6'))
    g.append(circle(0, 8, 4.6, art.rad([(.6, '#000000', 0), (1, '#000000', .5)])))
    g.append(rect(-22, -50, 44, 8, 3, tube_x(art, M('#3a3f48'), 22)))
    g.append(glass(art, bez_pts(nib, .6), '#9aa2ae', hl=.35, dots=1, edge=0))
    return [tool_shadow(art), group(g, TILT + ' scale(.95)')]


def fountain_pen(art):
    blue = M('#2f5fd0', '#b8ccff')
    g = []
    # the gold nib, the grip section, the barrel and the cap with its clip
    nib = [(0, 62), (5, 50), (9, 36), (-9, 36), (-5, 50)]
    g.append(path(smooth_d(nib, k=.5), tube_x(art, GOLD, 9)))
    g.append(path(poly_d(strip_pts([(0, 44), (0, 61)], 1)), '#7a4a06'))
    g.append(circle(0, 43, 1.6, '#7a4a06'))
    g.append(path(smooth_d([(-10, 22), (10, 22), (9, 38), (-9, 38)], k=.3), tube_x(art, BLACK, 10)))
    g.append(rect(-11, -40, 22, 64, 4, tube_x(art, blue, 11)))
    g.append(rect(-11.5, -14, 23, 5, 1, tube_x(art, GOLD, 11.5)))
    g.append(path(smooth_d([(-11, -40), (11, -40), (10, -58), (0, -62), (-10, -58)], k=.6), tube_x(art, blue, 11)))
    g.append(path(smooth_d([(9, -50), (14, -50), (14, -10), (12, -6), (10, -10)], k=.4), tube_x(art, GOLD, 4) if False else lg(art, [(0, '#fff2b0'), (1, '#a87010')], (9, 0), (14, 0))))
    return [tool_shadow(art), group(g, TILT + ' scale(1.05)')]


def pen(art):
    blue = M('#3aa6f0', '#c8e8ff')
    g = []
    # a ballpoint: the steel tip, the soft grip, the barrel, the clicker and its clip
    g.append(path(smooth_d([(-5, 44), (5, 44), (1.2, 60), (-1.2, 60)], k=.3), tube_x(art, METAL, 5)))
    g.append(path(smooth_d([(-9, 22), (9, 22), (7, 44), (-7, 44)], k=.3), tube_x(art, M('#2a62b0'), 9)))
    for y in (27, 32, 37):
        g.append(rect(-8.6, y, 17.2, 1.4, .7, '#12306a', .45))
    g.append(rect(-9, -50, 18, 74, 4, tube_x(art, blue, 9)))
    g.append(rect(-6, -60, 12, 12, 3, tube_x(art, METAL, 6)))
    g.append(path(smooth_d([(7, -48), (13, -48), (13, -12), (10, -8), (8, -12)], k=.4), lg(art, [(0, '#ffffff'), (1, '#6e7684')], (7, 0), (13, 0))))
    return [tool_shadow(art), group(g, TILT + ' scale(1.05)')]


def paintbrush(art):
    g = []
    # the lacquered red handle, the crimped ferrule, the bristles with paint on their tip
    g.append(path(smooth_d([(-6, -62), (6, -62), (9, -20), (8, 8), (-8, 8), (-9, -20)], k=.4), tube_x(art, M('#e8303a'), 9)))
    g.append(rect(-10, 6, 20, 18, 3, tube_x(art, METAL, 10)))
    g.append(rect(-10, 12, 20, 1.6, 0, '#6e7684', .55))
    br = [(-9, 24), (9, 24), (11, 40), (6, 54), (0, 62), (-6, 54), (-11, 40)]
    g.append(path(smooth_d(br, k=.6), lg(art, [(0, '#e8c890'), (.5, '#c89a5a'), (1, '#8a6030')], (-11, 0), (11, 0))))
    g.append(path(smooth_d([(-10.6, 42), (10.6, 42), (6, 54), (0, 62), (-6, 54)], k=.6), tube_x(art, M('#2f7ae8'), 11)))
    for x in (-5, 0, 5):
        g.append(path(poly_d(strip_pts([(x, 26), (x * 1.1, 46)], 1)), '#7a5a30', .4))
    return [tool_shadow(art), group(g, TILT + ' scale(1.05)')]


def crayon(art):
    red = M('#e8303a', '#ffb0b0')
    g = []
    # the wax stick: the cone tip, the paper wrapper with its bands, the flat end
    g.append(path(smooth_d([(-10, 22), (10, 22), (5, 46), (2, 54), (-2, 54), (-5, 46)], k=.4), tube_x(art, red, 10)))
    g.append(rect(-11, -50, 22, 74, 4, tube_x(art, M('#ee4a52'), 11)))
    for y in (-40, 10):
        g.append(rect(-11, y, 22, 5, 0, tube_x(art, M('#8a0a18'), 11)))
    g.append(rect(-7, -26, 14, 26, 3, '#ffffff', .85))
    for k in range(3):
        g.append(rect(-4, -21 + k * 7, 8, 2, 1, '#e8303a', .7))
    g.append(path(smooth_d([(-11, -48), (11, -48), (10, -56), (-10, -56)], k=.3), tube_x(art, red, 11)))
    return [tool_shadow(art), group(g, TILT + ' scale(1.1)')]


def memo(art):
    out = [shadow(art, 60, 120, 44, 4, .2)]
    sheet = rrect_pts(14, 10, 84, 106, 3)
    out += slab(art, sheet, (2, 3), PAPER, hl=.3, edge=.2)
    out.append(rect(28, 10, 1.4, 106, 0, '#ff8a8a', .8))
    for k in range(9):
        out.append(rect(14, 26 + k * 10, 84, 1, 0, '#a8c8ec', .9))
    for k, w in enumerate((44, 52, 36, 48, 30)):
        y = 23 + k * 10
        pts = [(34 + i * w / 8, y - 2 + 3 * math.sin(i * 1.7 + k)) for i in range(9)]
        out.append(path(poly_d(strip_pts(smooth_pts(pts, 3, closed=False), 1.8)), '#3a5aa8', .85))
    out.append(group(pencil_parts(art), 'translate(96 72) rotate(30) scale(.72)'))
    return out


def eraser(art):
    out = [shadow(art, 64, 108, 56, 6, .25)]
    # a rubber eraser lying in three-quarter view, half of it in a blue paper sleeve, its rounded worn end
    pink = M('#ff8aa8', '#ffd6e0')
    T, L, R, B = (40, 40), (8, 56), (88, 30), (56, 70)
    h = 26
    top = [L, T, R, B]
    out.append(path(poly_d(rounded_pts([L, B, (B[0], B[1] + h), (L[0], L[1] + h)], 4)), lg(art, [(0, soft(pink)['light']), (1, soft(pink)['base'])], L, (B[0], B[1] + h))))
    out.append(path(poly_d(rounded_pts(top, 4)), lg(art, [(0, '#ffe6ee'), (1, '#ffb6c8')], L, R)))
    sl0 = [lerp(L, B, .0), lerp(T, R, .0)]
    # the sleeve covers the far half
    s = .45
    pT, pL = lerp(T, R, s), lerp(L, B, s)
    sleeve_top = [pL, pT, (R[0] + 32 * 0, R[1]), B]
    sT, sR, sB = lerp(T, R, s), (R[0] + 32, R[1] + 16), (B[0] + 32, B[1] + 16)
    # draw the long block to the right: front, side, top
    L2, T2, R2, B2 = (56, 70), (88, 30), (120, 46), (88, 86)
    out.append(path(poly_d([B2, R2, (R2[0], R2[1] + h), (B2[0], B2[1] + h)]), lg(art, [(0, '#1a5ec0'), (1, '#0e3a8a')], B2, (R2[0], R2[1] + h))))
    out.append(path(poly_d([L2, B2, (B2[0], B2[1] + h), (L2[0], L2[1] + h)]), lg(art, [(0, '#5aaaf4'), (1, '#2f7ae8')], L2, (B2[0], B2[1] + h))))
    out.append(path(poly_d([L2, T2, R2, B2]), lg(art, [(0, '#a8d4ff'), (1, '#5aaaf4')], L2, R2)))
    out.append(path(poly_d(strip_pts([(64, 82), (82, 90)], 3)), '#ffffff', .8))
    out.append(glass(art, [L, T, R2, (R2[0], R2[1] + h), (B2[0], B2[1] + h), (L[0], L[1] + h)], '#ffffff', hl=.3, dots=0))
    return out


def briefcase(art):
    leather = M('#8a4a22', '#e8b07a')
    out = [shadow(art, 64, 118, 56, 6, .28)]
    out.append(path(band_d(64, 36, 16, 7, 190, 350), lg(art, [(0, '#a86030'), (1, '#4a2008')], (48, 20), (80, 36))))
    out.append(rect(42, 30, 8, 10, 2, art.ball(GOLD)))
    out.append(rect(78, 30, 8, 10, 2, art.ball(GOLD)))
    body = rrect_pts(8, 36, 112, 76, 10)
    out += slab(art, body, (3, 5), leather, hl=.4, dots=1)
    out += fold(art, [(10, 60), (64, 62), (118, 60)], 2.4, '#3a1808', .45)
    for x in (30, 98):
        out.append(rect(x - 6, 54, 12, 14, 2.5, lg(art, [(0, '#fff2b0'), (.5, '#e8b030'), (1, '#9a6a10')], (x - 6, 54), (x + 6, 68))))
        out.append(rect(x - 2, 60, 4, 4, 1, '#7a4a06', .6))
    return out


def _folder_back(art, m):
    sm = soft(m)
    back = [(10, 20), (46, 20), (54, 30), (118, 30), (118, 108), (10, 108)]
    return [path(poly_d(rounded_pts(back, 5)), lg(art, [(0, sm['shade']), (1, sm['deep'])], (10, 20), (118, 108)))]


def file_folder(art):
    m = M('#ffc84a', '#fff0c0')
    out = [shadow(art, 66, 116, 54, 5, .22)] + _folder_back(art, m)
    front = rounded_pts([(10, 40), (118, 40), (118, 110), (10, 110)], 5)
    out += slab(art, front, (2, 3), m, hl=.4, dots=1)
    out += fold(art, [(12, 42), (64, 43), (116, 42)], 1.6, '#a86a06', .35)
    return out


def open_folder(art):
    m = M('#ffc84a', '#fff0c0')
    out = [shadow(art, 64, 116, 56, 5, .22)] + _folder_back(art, m)
    for k in range(2):
        out.append(path(poly_d(rrect_pts(24 + k * 6, 14 + k * 8, 74, 70, 2)), lg(art, [(0, '#ffffff'), (1, '#e2dcd0')], (0, 14), (0, 90))))
        out += text_lines(34 + k * 6, 24 + k * 8, 50, 2, 7, '#b8b0a4')
    front = [(22, 52), (124, 52), (114, 110), (8, 110)]
    out += slab(art, rounded_pts(front, 5), (0, 3), m, hl=.4, dots=1)
    out.append(path(poly_d([(22, 52), (124, 52), (123, 55), (21.4, 55)]), WHITE, .5))
    return out


def card_dividers(art):
    out = [shadow(art, 64, 118, 56, 5, .25)]
    # cards with coloured tabs standing in an open wooden tray
    out.append(path(poly_d([(24, 54), (112, 54), (110, 62), (26, 62)]), '#5a3418'))
    for k, col in enumerate(('#ee3a4a', '#ffc21e', '#2fb04a', '#2f86e8')):
        y = 26 + k * 9
        out.append(path(poly_d(rrect_pts(18 + k * 4, y, 88, 50, 3)), lg(art, [(0, '#ffffff'), (1, '#e2dcd0')], (0, y), (0, y + 50))))
        tx = 26 + k * 20
        out.append(path(poly_d(rrect_pts(tx, y - 8, 18, 12, 3)), lg(art, [(0, lighter(col, .3)), (1, col)], (0, y - 8), (0, y + 4))))
    front = [(8, 66), (120, 66), (114, 112), (14, 112)]
    out += slab(art, rounded_pts(front, 5), (0, 4), WOOD, hl=.35, dots=1)
    out.append(path(smooth_d([(50, 72), (78, 72), (74, 80), (54, 80)], k=.6), '#5a3418', .7))
    return out


def _cal_page(art, x, y, w, h, rings=True, spiral=False, header='#ee3a4a'):
    out = []
    page = rrect_pts(x, y, w, h, 6)
    out += slab(art, page, (2, 4), WHITEP, hl=.3, edge=.2)
    out.append(path(poly_d(rrect_pts(x, y, w, 24, 6)[:12] + [(x + w, y + 24), (x, y + 24)]), lg(art, [(0, lighter(header, .2)), (1, deeper(header, .15))], (0, y), (0, y + 24))))
    if spiral:
        for k in range(9):
            cx = x + 10 + k * (w - 20) / 8
            out.append(path(band_d(cx, y + 2, 4, 2, 150, 390), lg(art, [(0, '#ffffff'), (1, '#6e7684')], (cx - 4, y - 4), (cx + 4, y + 6))))
    elif rings:
        for cx in (x + w * .28, x + w * .72):
            out.append(circle(cx, y + 6, 3, '#7a0a14'))
            out.append(rect(cx - 2, y - 6, 4, 14, 2, tube_x(art, METAL, 2) if False else lg(art, [(0, '#ffffff'), (1, '#6e7684')], (cx - 2, 0), (cx + 2, 0))))
    return out


def _grid(art, x, y, w, h, mark=(3, 2)):
    out = []
    for r in range(4):
        for c in range(5):
            if (c, r) != mark:
                out.append(rect(x + c * w / 5 + 1.5, y + r * h / 4 + 1.5, w / 5 - 3, h / 4 - 3, 2, '#c8ced8'))
    # the marked day stands out: a bigger red square overflowing its cell
    cx, cy = x + (mark[0] + .5) * w / 5, y + (mark[1] + .5) * h / 4
    a = h / 4 * 1.35
    out.append(rect(cx - a / 2 + 1, cy - a / 2 + 2, a, a, 4, '#5a0a10', .3))
    out.append(rect(cx - a / 2, cy - a / 2, a, a, 4, lg(art, [(0, '#ff7a7a'), (.5, '#ee3a4a'), (1, '#b01a28')], (cx, cy - a / 2), (cx, cy + a / 2))))
    out.append(rect(cx - a / 2 + 3, cy - a / 2 + 2.4, a - 6, 3, 1.5, WHITE, .5))
    return out


def calendar(art):
    out = [shadow(art, 64, 120, 52, 5, .22)]
    out += _cal_page(art, 12, 14, 104, 100)
    out += _grid(art, 20, 44, 88, 62)
    return out


def tear_off_calendar(art):
    out = [shadow(art, 64, 120, 52, 5, .22)]
    out += _cal_page(art, 12, 14, 104, 100)
    ink = lg(art, [(0, '#3a3f48'), (1, '#14171c')], (0, 46), (0, 100))
    # the day number 17: a 1 and a 7 drawn as bold strokes
    out.append(path(poly_d([(36, 52), (48, 46), (54, 46), (54, 100), (44, 100), (44, 58), (36, 62)]), ink))
    out.append(path(poly_d([(62, 46), (94, 46), (94, 54), (76, 100), (65, 100), (83, 56), (62, 56)]), ink))
    out.append(path(smooth_d([(116, 96), (116, 114), (98, 114), (106, 108)], k=.4), lg(art, [(0, '#c8ced8'), (1, '#ffffff')], (98, 96), (116, 114))))
    return out


def spiral_notepad(art):
    out = [shadow(art, 64, 120, 46, 5, .22)]
    out += _cal_page(art, 18, 14, 92, 102, spiral=True, header='#f6efdf')
    for k in range(8):
        out.append(rect(24, 44 + k * 8.6, 80, 1.2, 0, '#8ab8e8'))
    return out


def spiral_calendar(art):
    out = [shadow(art, 64, 120, 52, 5, .22)]
    out += _cal_page(art, 12, 14, 104, 100, spiral=True)
    out += _grid(art, 20, 44, 88, 62, (2, 1))
    return out


def card_index(art):
    out = [shadow(art, 64, 120, 56, 5, .28)]
    # a rotary card file: the dark wire frame and its two round side knobs on a base, the cream index cards
    # fanned round the axle, each with a crisp edge and a few coloured tabs
    out.append(path(smooth_d([(22, 98), (106, 98), (116, 116), (12, 116)], k=.3), lg(art, [(0, '#5a606a'), (1, '#14171c')], (0, 98), (0, 116))))
    tabs = {0: '#ee3a3a', 1: '#2fb04a', 3: '#ffc21e', 6: '#3aa6f0'}
    for k, a in enumerate((-44, 44, -29, 29, -14, 14, 0)):
        g = [path(poly_d(rrect_pts(-31.5, -64.5, 63, 53, 4)), '#6a5c48', .7)]
        g.append(path(poly_d(rrect_pts(-30, -63, 60, 50, 3)), lg(art, [(0, '#fffdf6'), (.7, '#f4ecdc'), (1, '#dccdb0')], (0, -63), (0, -13))))
        if k in tabs:
            x = (-24, 8, 0, -20, 0, 0, 8)[k]
            g.append(rect(x - 1.2, -71.2, 18.4, 10, 2.5, '#6a5c48', .6))
            g.append(rect(x, -70, 16, 9, 2, tabs[k]))
        if k == 6:
            g += text_lines(-22, -52, 40, 3, 9, '#a89c88')
        out.append(group(g, f'translate(64 98) rotate({a})'))
    out.append(rect(18, 92, 92, 11, 5.5, lg(art, [(0, '#e2e6ec'), (1, '#4a525e')], (0, 92), (0, 103))))
    for x in (16, 112):
        out.append(circle(x, 97, 10, art.ball(DARK)))
        out.append(circle(x - 3, 94, 2.4, WHITE, .5))
    return out


def _chart_board(art):
    out = [shadow(art, 64, 120, 52, 5, .2)]
    board = rrect_pts(10, 12, 108, 102, 8)
    out += slab(art, board, (2, 4), WHITEP, hl=.3, edge=.2)
    for y in (34, 56, 78, 100):
        out.append(rect(20, y, 90, 1.2, 0, '#c8d0dc'))
    return out


def chart_increasing(art):
    out = _chart_board(art)
    line = [(20, 96), (42, 76), (58, 84), (80, 52), (94, 60), (108, 26)]
    out.append(path(poly_d(strip_pts([(x + 1, y + 2.5) for x, y in line], 9)), '#5a0a0a', .2))
    out += pipe(art, line, 9, M('#ee3a3a'), smooth=False, hi=.4, lo=0)
    out.append(path(poly_d([(92, 24), (116, 12), (114, 38)]), '#ee3a3a'))
    return out


def chart_decreasing(art):
    out = _chart_board(art)
    line = [(20, 28), (40, 46), (56, 40), (76, 72), (92, 66), (106, 98)]
    out.append(path(poly_d(strip_pts([(x + 1, y + 2.5) for x, y in line], 9)), '#0a2a5a', .2))
    out += pipe(art, line, 9, M('#2f86e8'), smooth=False, hi=.4, lo=0)
    out.append(path(poly_d([(92, 98), (114, 112), (114, 84)]), '#2f86e8'))
    return out


def bar_chart(art):
    out = _chart_board(art)
    for x, h, col in ((24, 26, '#2fb04a'), (46, 50, '#2f86e8'), (68, 38, '#ffa21e'), (90, 68, '#ee3a4a')):
        m = M(col)
        out.append(path(poly_d([(x + 16, 104 - h), (x + 20, 100 - h), (x + 20, 100), (x + 16, 104)]), soft(m)['deep']))
        out.append(path(poly_d([(x, 104 - h), (x + 4, 100 - h), (x + 20, 100 - h), (x + 16, 104 - h)]), lighter(col, .35)))
        out.append(rect(x, 104 - h, 16, h, 0, art.tube(m, x, 0, x + 16, 0, user=True)))
    return out


def clipboard(art):
    out = [shadow(art, 64, 120, 48, 5, .25)]
    board = rrect_pts(16, 14, 96, 104, 8)
    out += slab(art, board, (3, 5), M('#b8743a', '#f0c890'), hl=.35, dots=1)
    out.append(path(poly_d(rrect_pts(24, 26, 80, 86, 3)), lg(art, [(0, '#ffffff'), (1, '#ebe5d8')], (0, 26), (0, 112))))
    for k in range(4):
        y = 44 + k * 16
        out.append(rect(32, y - 4, 9, 9, 2, '#ffffff'))
        out.append(rect(32, y - 4, 9, 9, 2, art.rad([(.6, '#2fb04a', 0), (1, '#2fb04a', .7)])))
        out.append(path(poly_d(strip_pts([(33.5, y), (36, y + 3), (41, y - 4)], 2.2)), '#2fb04a'))
        out.append(rect(48, y - 1, 44 - k * 4, 3, 1.5, '#a8a29a'))
    clip_ = [(42, 18), (52, 10), (76, 10), (86, 18), (86, 30), (42, 30)]
    out += solid(art, clip_, CHROME, hl=.45, dots=1, k=.4, edge=.2)
    out.append(rect(56, 13, 16, 5, 2.5, '#5a6270'))
    return out


def pushpin(art):
    out = [shadow(art, 52, 112, 26, 4, .22)]
    red = M('#e8303a', '#ffb0b0')
    # the steel needle going down-left, the red plastic head: a flared base, a waist and a round top
    out.append(path(poly_d([(52, 74), (62, 82), (22, 118)]), lg(art, [(0, '#ffffff'), (1, '#5e6672')], (40, 80), (60, 100))))
    g = []
    g.append(path(smooth_d([(-20, 22), (20, 22), (18, 30), (-18, 30)], k=.4), tube_x(art, red, 20)))
    g.append(path(smooth_d([(-9, -6), (9, -6), (6, 10), (12, 22), (-12, 22), (-6, 10)], k=.5), tube_x(art, red, 12)))
    g.append(path(smooth_d([(-16, -30), (16, -30), (17, -14), (12, -4), (-12, -4), (-17, -14)], k=.5), tube_x(art, red, 17)))
    g.append(ellipse(0, -30, 16, 5, lg(art, [(0, '#ffb0b0'), (1, '#e8303a')], (-16, 0), (16, 0))))
    out.append(group(g, 'translate(76 46) rotate(45)'))
    return out


def round_pushpin(art):
    out = [shadow(art, 58, 116, 22, 4, .22)]
    out.append(path(poly_d(strip_pts([(64, 60), (58, 118)], 3.2, 1)), lg(art, [(0, '#ffffff'), (1, '#6e7684')], (56, 0), (66, 0))))
    out.append(circle(66, 42, 30, art.ball(M('#e8303a', '#ffb0b0'), .36, .3, .8)))
    out.append(glass(art, circle_pts(66, 42, 30), '#ff9a9a', element=lambda f: circle(66, 42, 30, f), hl=.6, dots=1))
    return out


def clip_pts(s=1.0):
    """The centre line of a paperclip (standing, its long outer loop at the bottom)."""
    return [(8, -26), (8, 30), (0, 38), (-8, 30), (-8, -36), (2, -46), (14, -36), (14, 40), (0, 54), (-14, 40), (-14, -20)]


def paperclip_parts(art, m, rot, at, s=1.0):
    pts = tf(clip_pts(), at[0], at[1], s, rot, c=(0, 0))
    return pipe(art, pts, 6.2 * s, m, hi=.55, lo=.4)


def paperclip(art):
    return [shadow(art, 64, 116, 36, 4, .18)] + paperclip_parts(art, M('#a4adba', '#f4f6f9'), 35, (64, 60), 1.15)


def linked_paperclips(art):
    out = [shadow(art, 64, 118, 48, 4, .18)]
    blue = M('#2f86e8', '#c0dcff')
    # two clips in a line, like a short chain: the blue clip's lower loop goes through the grey clip's top loop
    s_, w = .68, 5.4
    grey = tf(clip_pts(), 0, 30, s_, 0, c=(0, 0))
    bl = tf(clip_pts(), 0, -30, s_, 0, c=(0, 0))
    g = pipe(art, grey, w, METAL, hi=.55, lo=.35)
    g += pipe(art, bl, w, blue, hi=.55, lo=.35)
    # the grey wire passes over the blue one on the right side of the hook
    g += pipe(art, tf([(4, -44), (10, -42), (14, -36), (14, -28)], 0, 30, s_, 0, c=(0, 0)), w, METAL, hi=.55, lo=.35)
    out.append(group(g, 'translate(64 62) rotate(42)'))
    return out


def straight_ruler(art):
    out = [shadow(art, 64, 114, 50, 4, .2)]
    g = [rect(-60, -14, 120, 28, 3, lg(art, [(0, '#fff2a0'), (.4, '#ffd23a'), (1, '#e0a01a')], (0, -14), (0, 14)))]
    g.append(rect(-60, 12, 120, 4, 2, '#b07a10'))
    for k in range(23):
        x = -55 + k * 5
        g.append(rect(x - .5, -14, 1, 10 if k % 2 == 0 else 6, 0, '#7a5210'))
    g.append(glass(art, [(-60, -14), (60, -14), (60, 14), (-60, 14)], '#fff6c0', hl=.3, dots=1, edge=0))
    out.append(group(g, 'translate(64 62) rotate(-40)'))
    return out


def triangular_ruler(art):
    out = [shadow(art, 64, 116, 50, 4, .2)]
    tri = [(14, 12), (14, 114), (116, 114)]
    hole = [(30, 50), (30, 98), (78, 98)]
    d = poly_d(rounded_pts(tri, 4)) + poly_d(rounded_pts(hole, 3)[::-1])
    out.append(path(poly_d([(x + 2, y + 3) for x, y in tri]), '#0a3a6a', .25))
    out.append(path(d, lg(art, [(0, '#8ad0ff', .9), (.5, '#3aa6f0', .9), (1, '#1f6ec8', .95)], (14, 12), (116, 114))))
    for k in range(18):
        y = 20 + k * 5
        out.append(rect(14, y, 6 if k % 2 else 9, 1, 0, '#0e3a6a', .8))
    for k in range(18):
        x = 22 + k * 5
        out.append(rect(x, 105 if k % 2 else 102, 1, 9 if k % 2 == 0 else 6, 0, '#0e3a6a', .8))
    out.append(path(poly_d([(16, 16), (16, 60), (20, 60), (20, 22)]), WHITE, .5))
    out.append(glass(art, tri, '#c0e8ff', hl=.4, dots=1, edge=.3))
    return out


def scissors(art):
    out = [shadow(art, 64, 116, 46, 5, .22)]
    # two steel blades opening towards the top right, the pivot screw, the two red handle loops
    # (each blade tapers to its point and runs on through the pivot into its handle; mid-grey steel)
    out.append(path(smooth_d([(54, 60), (64, 54), (98, 42), (123, 39), (100, 51), (68, 72)], k=.35),
                    lg(art, [(0, '#d4d9e0'), (.5, '#8a929e'), (1, '#3e4450')], (56, 36), (122, 72))))
    out.append(path(smooth_d([(54, 72), (58, 58), (88, 28), (114, 6), (96, 34), (70, 74)], k=.35),
                    lg(art, [(0, '#eef1f5'), (.5, '#a8b0bc'), (1, '#4a525e')], (54, 6), (118, 74))))
    out.append(path(poly_d(strip_pts([(60, 60), (88, 31), (110, 10)], 2, .6)), WHITE, .75))
    out.append(path(poly_d(strip_pts([(66, 70), (96, 37), (113, 8)], 1.4, .4)), '#2a2e35', .5))
    red = M('#e8303a', '#ffb0b0')
    for c, rot in (((34, 70), -10), ((50, 98), 20)):
        out.append(path(ring_d(c[0], c[1], 18, 9), lg(art, [(0, '#ff8a8a'), (.5, '#e8303a'), (1, '#8a0a14')], (c[0] - 17, c[1] - 17), (c[0] + 17, c[1] + 17))))
        out.append(path(band_d(c[0], c[1], 14.5, 2.6, 190, 260), WHITE, .45))
    out.append(path(capsule_d((46, 70), (62, 64), 5), side_gradient(art, red, (46, 70), (62, 64), 5)))
    out.append(path(capsule_d((54, 86), (64, 68), 5), side_gradient(art, red, (54, 86), (64, 68), 5)))
    out.append(circle(62, 64, 4.4, art.ball(CHROME)))
    return out


def card_file_box(art):
    out = [shadow(art, 64, 118, 56, 5, .25)]
    grey = M('#9aa2ae', '#eef1f5')
    sm = soft(grey)
    out.append(path(poly_d([(14, 46), (106, 46), (118, 38), (26, 38)]), sm['deep']))
    for k, col in enumerate(('#ee3a4a', '#ffc21e', '#2fb04a', '#3aa6f0')):
        x = 24 + k * 20
        out.append(path(poly_d(rrect_pts(x, 26 - (k % 2) * 4, 22, 30, 2)), lg(art, [(0, '#ffffff'), (1, '#dfd8cc')], (0, 22), (0, 56))))
        out.append(rect(x + 4, 22 - (k % 2) * 4, 10, 8, 2, col))
    front = [(10, 48), (110, 48), (110, 112), (10, 112)]
    out.append(path(poly_d([(110, 48), (122, 40), (122, 104), (110, 112)]), lg(art, [(0, sm['shade']), (1, sm['deep'])], (110, 40), (122, 112))))
    out += slab(art, rounded_pts(front, 4), (0, 0), grey, hl=.35, dots=1)
    out.append(rect(46, 70, 28, 12, 3, lg(art, [(0, '#ffffff'), (1, '#6e7684')], (0, 70), (0, 82))))
    out.append(rect(50, 74, 20, 4, 2, '#3a3f48'))
    return out


def file_cabinet(art):
    out = [shadow(art, 66, 120, 50, 5, .28)]
    grey = M('#a8b0bc', '#f2f4f7')
    sm = soft(grey)
    out.append(path(poly_d([(98, 12), (114, 4), (114, 110), (98, 118)]), lg(art, [(0, sm['shade']), (1, sm['deep'])], (98, 4), (114, 118))))
    out.append(path(poly_d([(22, 12), (38, 4), (114, 4), (98, 12)]), lg(art, [(0, '#ffffff'), (1, sm['light'])], (22, 4), (114, 12))))
    out += slab(art, [(22, 12), (98, 12), (98, 118), (22, 118)], (0, 0), grey, hl=.35, dots=1)
    for k in range(3):
        y = 18 + k * 33
        out.append(rect(28, y, 64, 28, 3, lg(art, [(0, sm['light']), (1, sm['shade'])], (0, y), (0, y + 28))))
        out += fold(art, [(29, y + 28), (60, y + 28.5), (91, y + 28)], 1.6, sm['deep'], .5)
        out.append(rect(48, y + 8, 24, 7, 3.5, lg(art, [(0, '#ffffff'), (1, '#5e6672')], (0, y + 8), (0, y + 15))))
        out.append(rect(52, y + 18, 16, 6, 1, '#ffffff', .9))
    return out


def wastebasket(art):
    out = [shadow(art, 64, 118, 40, 5, .28)]
    # a tapered steel mesh bin: the dark inside seen at the top, ribs going down, the rolled rim
    top_rx, bot_rx = 42, 30
    body = [(64 - top_rx, 22), (64 - bot_rx, 112)] + ellipse_pts(64, 112, bot_rx, 7, 16, a0=180, a1=0)[1:-1] + [(64 + bot_rx, 112), (64 + top_rx, 22)]
    out.append(path(poly_d(body), art.tube(METAL, 64 - top_rx, 0, 64 + top_rx, 0, user=True)))
    for k in range(1, 9):
        t = k / 9
        x0 = 64 - top_rx + 2 * top_rx * t
        x1 = 64 - bot_rx + 2 * bot_rx * t
        out.append(path(poly_d(strip_pts([(x0, 26), (x1, 114 - 6 * math.sin(math.pi * t))], 2)), '#5e6672', .4))
    out.append(ellipse(64, 22, top_rx, 10, art.lin([(0, '#3e4450'), (1, '#9aa2ae')], 0, 0, 0, 1)))
    out += ring_pipe(art, 64, 22, top_rx, 10, 4.5, CHROME)
    out.append(glass(art, body, '#ffffff', hl=.35, dots=1, edge=0))
    return out


DRAW = {
    '270f': pencil, '2712': black_nib, '1f58b': fountain_pen, '1f58a': pen, '1f58c': paintbrush, '1f58d': crayon,
    '1f4dd': memo, '1fa8c': eraser, '1f4bc': briefcase, '1f4c1': file_folder, '1f4c2': open_folder,
    '1f5c2': card_dividers, '1f4c5': calendar, '1f4c6': tear_off_calendar, '1f5d2': spiral_notepad,
    '1f5d3': spiral_calendar, '1f4c7': fitted(card_index, 'translate(64 64) scale(.9) translate(-64 -64)'), '1f4c8': chart_increasing, '1f4c9': chart_decreasing,
    '1f4ca': bar_chart, '1f4cb': clipboard, '1f4cc': pushpin, '1f4cd': round_pushpin, '1f4ce': paperclip,
    '1f587': linked_paperclips, '1f4cf': straight_ruler, '1f4d0': triangular_ruler, '2702': scissors,
    '1f5c3': card_file_box, '1f5c4': file_cabinet, '1f5d1': wastebasket,
}
