"""SavEmojis Color 3D (style B) — objects: household, part 2 (🧴 🧷 🧹 🧺 🧻 🪣 🧼 🫧 🪥 🧽 🧯 🛒)."""

from sets3d._objects_k import *  # noqa: F401,F403
from sets3d._objects_office import tube_x
from sets3d._objects_tools import STEELB


def lotion_bottle(art):
    out = [shadow(art, 64, 120, 34, 5, .25)]
    pink = M('#ff9ab8', '#ffe0ea')
    # the pump head and nozzle, the collar, the soft plastic bottle with a label and a drop printed on it
    out.append(path(smooth_d([(56, 18), (84, 16), (92, 20), (92, 26), (70, 26), (58, 28)], k=.4), lg(art, [(0, '#ffffff'), (1, '#9aa3b0')], (0, 16), (0, 28))))
    out.append(rect(58, 18, 14, 22, 3, tube_x(art, WHITEP, 7) if False else lg(art, [(0, '#ffffff'), (1, '#9aa3b0')], (58, 0), (72, 0))))
    out.append(rect(50, 38, 30, 12, 4, lg(art, [(0, '#ffffff'), (1, '#9aa3b0')], (50, 0), (80, 0))))
    body = [(36, 52), (64, 46), (92, 52), (98, 70), (98, 110), (64, 118), (30, 110), (30, 70)]
    out += solid(art, body, pink, hl=.45, dots=1, lc=(.38, .28), r=.85, k=.6)
    out.append(rect(40, 70, 48, 34, 4, '#ffffff', .85))
    d = [(64, 74), (70, 84), (70, 90), (64, 96), (58, 90), (58, 84)]
    out.append(path(smooth_d(d, k=.8), lg(art, [(0, '#ff9ab8'), (1, '#e0507a')], (58, 74), (70, 96))))
    return out


def safety_pin(art):
    g = []
    st = STEELB
    # the clasp head at the top, the two wires, the coil spring at the bottom; the pin closed in the clasp
    g += pipe(art, [(0, -52), (0, 40)], 5.6, st, smooth=False)
    g += pipe(art, [(14, -46), (14, 30), (12, 42), (4, 50), (-6, 46), (-6, 38), (2, 34), (8, 42)], 5.6, st)
    g.append(path(poly_d(rrect_pts(-6, -62, 26, 20, 6)), lg(art, [(0, '#fff2b0'), (.5, '#ffc21e'), (1, '#a86a06')], (-6, -62), (20, -42))))
    g.append(rect(-2, -56, 18, 4, 2, '#a86a06', .45))
    return [shadow(art, 64, 116, 30, 4, .2), group(g, 'translate(60 62) rotate(35) scale(1.15)')]


def broom(art):
    out = [shadow(art, 54, 118, 44, 5, .22)]
    g = []
    g.append(rect(-4.5, -66, 9, 80, 4, tube_x(art, M('#e8403a'), 4.5)))
    g.append(path(smooth_d([(-10, 10), (10, 10), (12, 24), (-12, 24)], k=.3), tube_x(art, M('#e8b030'), 12)))
    bristle = [(-12, 22), (12, 22), (26, 48), (30, 66), (-30, 66), (-26, 48)]
    g.append(path(smooth_d(bristle, k=.35), lg(art, [(0, '#ffe08a'), (.5, '#f0b84a'), (1, '#b88020')], (-30, 0), (30, 0))))
    for x in (-18, -8, 2, 12, 22):
        g.append(path(poly_d(strip_pts([(x * .4, 26), (x, 64)], 1.4)), '#a87020', .5))
    for y in (32, 40):
        g.append(path(poly_d(strip_pts([(-18 + (40 - y) * .3, y), (18 - (40 - y) * .3, y)], 2.4)), '#c8402a', .9))
    out.append(group(g, 'translate(62 58) rotate(-30)'))
    return out


def basket(art):
    out = [shadow(art, 64, 118, 52, 5, .28)]
    wick = M('#d8a060', '#fff0c8')
    sm = soft(wick)
    # the arched handle, the woven body (rows of strands crossing the uprights), the thick rim
    out += pipe(art, [(26, 54), (28, 30), (44, 12), (64, 8), (84, 12), (100, 30), (102, 54)], 7, wick)
    body = [(10, 52), (118, 52), (106, 112), (22, 112)]
    out.append(path(poly_d(rounded_pts(body, 6)), lg(art, [(0, sm['light']), (.6, sm['base']), (1, sm['deep'])], (10, 52), (118, 112))))
    for r in range(5):
        y = 62 + r * 10
        t = (y - 52) / 60
        xl, xr = 10 + 12 * t, 118 - 12 * t
        for c in range(9):
            x0 = xl + (xr - xl) * c / 9
            x1 = xl + (xr - xl) * (c + 1) / 9
            if (r + c) % 2 == 0:
                out.append(path(smooth_d([(x0 + 1, y - 3), (x1 - 1, y - 3), (x1 - 1, y + 4), (x0 + 1, y + 4)], k=.5), lighter(wick['base'], .3), .7))
        out.append(rect(xl, y + 4.6, xr - xl, 1, 0, sm['deep'], .5))
    out += ring_pipe(art, 64, 54, 56, 6, 7, wick)
    out.append(glass(art, body, '#fff0c8', hl=.3, dots=0, edge=.2))
    return out


def roll_of_paper(art):
    out = [shadow(art, 62, 118, 50, 5, .22)]
    # the roll lying on its side, its visible end (with the cardboard core) on the right; the paper unrolls from
    # the front and hangs down, with its perforations
    body = [(36, 22), (92, 22), (92, 90), (36, 90)]
    out.append(ellipse(36, 56, 18, 34, lg(art, [(0, '#ffffff'), (1, '#c8d0dc')], (18, 22), (54, 90))))
    out.append(path(poly_d(body), lg(art, [(0, '#ffffff'), (.45, '#f2f4f7'), (1, '#b8c0cc')], (0, 22), (0, 90))))
    sheet = [(28, 70), (80, 70), (80, 120), (28, 120)]
    out.append(path(poly_d(sheet), lg(art, [(0, '#d8dee6'), (.2, '#ffffff'), (1, '#eef1f5')], (0, 70), (0, 120))))
    out.append(path(poly_d([(28, 70), (80, 70), (80, 74), (28, 74)]), '#b8c0cc', .6))
    for y in (88, 106):
        for x in range(32, 80, 6):
            out.append(circle(x, y, .9, '#9aa3b0'))
    out.append(ellipse(92, 56, 18, 34, art.ball(WHITEP, .38, .32, .8)))
    out.append(path(ring_d(92, 56, 14, 11.6, 34 / 18), '#e2e6ec'))
    out.append(ellipse(92, 56, 8, 15, lg(art, [(0, '#8a6a3a'), (1, '#d8b080')], (84, 41), (100, 71))))
    out.append(ellipse(93, 57, 5.4, 11, '#3a2a1a'))
    return out


def bucket(art):
    out = [shadow(art, 64, 118, 44, 5, .28)]
    blue = M('#3aa6f0', '#c8e8ff')
    # the wire handle, the tapered pail with its ribs, the rim and the water seen inside
    out += pipe(art, [(20, 40), (30, 14), (64, 6), (98, 14), (108, 40)], 4, STEELB)
    body = [(16, 40), (34, 112)] + ellipse_pts(64, 112, 30, 7, 16, a0=180, a1=0)[1:-1] + [(94, 112), (112, 40)]
    out.append(path(poly_d(body), art.tube(blue, 16, 0, 112, 0, user=True)))
    for y in (60, 92):
        t = (y - 40) / 72
        out.append(path(poly_d(strip_pts([(16 + 18 * t, y), (64, y + 6), (112 - 18 * t, y)], 3)), deeper(blue['base'], .3), .35))
    out.append(glass(art, body, '#c8e8ff', hl=.4, dots=1, edge=.25))
    out.append(ellipse(64, 40, 48, 12, lg(art, [(0, '#1a5ea8'), (1, '#8ad0ff')], (16, 28), (112, 52))))
    out.append(ellipse(64, 43, 42, 8, lg(art, [(0, '#bfe8ff'), (1, '#3a9af0')], (22, 35), (106, 51))))
    out += ring_pipe(art, 64, 40, 48, 12, 4, blue)
    for x in (18, 110):
        out.append(circle(x, 40, 3.4, art.ball(STEELB)))
    return out


def soap(art):
    out = [shadow(art, 64, 108, 54, 6, .25)]
    pink = M('#ff8ab0', '#ffe0ea')
    bar_ = [(16, 54), (34, 40), (100, 40), (114, 52), (112, 86), (98, 98), (28, 98), (14, 86)]
    out += solid(art, bar_, pink, hl=.45, dots=1, lc=(.4, .25), r=.85, k=.55)
    out.append(path(smooth_d([(24, 52), (38, 44), (98, 44), (106, 52), (98, 62), (30, 62)], k=.6), lighter(pink['base'], .3), .7))
    for x, y, r in ((30, 32, 9), (46, 22, 6), (88, 26, 7), (100, 14, 5), (62, 30, 5)):
        out.append(circle(x, y, r, art.rad([(0, '#ffffff', .1), (.75, '#e8f6ff', .25), (1, '#9adfff', .7)], .45, .45, .55)))
        out.append(circle(x - r * .35, y - r * .4, r * .22, WHITE, .9))
    return out


def bubble(art, x, y, r):
    return [circle(x, y, r, art.rad([(0, '#ffffff', .08), (.65, '#d8f0ff', .3), (.86, '#8ad0ff', .7), (1, '#3a9ae8', .9)], .5, .5, .5)),
            path(band_d(x, y, r * .82, r * .1, 200, 250), '#ff9ad8', .5),
            path(band_d(x, y, r * .82, r * .1, 20, 70), '#9affd8', .5),
            ellipse(x - r * .38, y - r * .42, r * .22, r * .13, WHITE, .9, -35),
            circle(x + r * .4, y + r * .38, r * .07, WHITE, .7)]


def bubbles(art):
    out = []
    for x, y, r in ((50, 70, 34), (96, 38, 20), (98, 94, 14), (22, 26, 12), (104, 66, 7)):
        out += bubble(art, x, y, r)
    return out


def toothbrush(art):
    g = []
    # the handle with a soft grip, the neck, the head with white and blue tufts
    g.append(path(smooth_d([(-7, 62), (7, 62), (8, 20), (5, -30), (5, -54), (-5, -54), (-5, -30), (-8, 20)], k=.4), tube_x(art, M('#2fb8a0', '#c8fff0'), 8)))
    g.append(rect(-7, 26, 14, 26, 6, tube_x(art, M('#ffffff'), 7)))
    g.append(rect(-6, -64, 12, 26, 4, tube_x(art, M('#2fb8a0'), 6)))
    # one dense block of bristles standing on the head: rows of white and blue tufts packed together
    tufts = [rect(1, -65, 17, 28, 3, '#3a8ad0')]
    for k in range(5):
        y = -64 + k * 5.2
        tufts.append(rect(2, y, 15.4, 5.6, 2.2, lg(art, [(0, '#ffffff'), (1, '#d8e2ec')], (2, 0), (17, 0)) if k % 2 else lg(art, [(0, '#8ad0ff'), (1, '#3a9ae8')], (2, 0), (17, 0))))
    for y in (-60, -54, -48, -42):
        tufts.append(rect(4, y, 13, .8, .4, '#5a7a9a', .35))
    tufts.append(rect(15, -64, 2, 26, 1, '#ffffff', .6))
    g = tufts + [g[0], g[1], g[2]]
    out = [shadow(art, 64, 116, 30, 4, .2), group(g, 'translate(62 62) rotate(40) scale(1.05)')]
    return out


def sponge(art):
    out = [shadow(art, 64, 110, 54, 6, .25)]
    T, L, R, B = (48, 30), (10, 48), (114, 38), (76, 58)
    yel = M('#ffd23a', '#fff6c0')
    sm = soft(yel)
    h1, h2 = 38, 14
    out.append(path(poly_d([L, B, (B[0], B[1] + h1), (L[0], L[1] + h1)]), lg(art, [(0, sm['light']), (1, sm['base'])], L, (B[0], B[1] + h1))))
    out.append(path(poly_d([B, R, (R[0], R[1] + h1), (B[0], B[1] + h1)]), lg(art, [(0, sm['shade']), (1, sm['deep'])], B, (R[0], R[1] + h1))))
    out.append(path(poly_d([L, T, R, B]), lg(art, [(0, '#fff6c0'), (1, '#ffd23a')], L, R)))
    gm = M('#4cc85a')
    y0 = h1 - h2
    out.append(path(poly_d([(L[0], L[1] + y0), (B[0], B[1] + y0), (B[0], B[1] + h1), (L[0], L[1] + h1)]), lg(art, [(0, '#6ad86a'), (1, '#2e9a3a')], L, B)))
    out.append(path(poly_d([(B[0], B[1] + y0), (R[0], R[1] + y0), (R[0], R[1] + h1), (B[0], B[1] + h1)]), lg(art, [(0, '#2e9a3a'), (1, '#1a6a2a')], B, R)))
    for x, y, r in ((30, 46, 3), (52, 40, 2.4), (74, 46, 3.2), (92, 40, 2.4), (62, 52, 2), (40, 64, 2.4), (58, 72, 3), (24, 62, 2), (88, 64, 2.4), (100, 54, 2)):
        out.append(ellipse(x, y, r, r * .7, sm['deep'], .55))
    return out


def fire_extinguisher(art):
    out = [shadow(art, 64, 120, 30, 4, .28)]
    red = M('#e8303a', '#ffb0b0')
    # the black hose and nozzle, the valve head with its lever, the red cylinder with a label
    out += pipe(art, [(72, 24), (94, 28), (106, 50), (104, 76)], 9, BLACK, hi=.35)
    out.append(path(poly_d([(98, 72), (110, 72), (116, 94), (92, 94)]), lg(art, [(0, '#6a707c'), (1, '#14171c')], (92, 0), (116, 0))))
    out.append(ellipse(104, 94, 12, 3.4, '#0a0b0d'))
    out.append(path(poly_d([(44, 14), (78, 8), (80, 12), (46, 20)]), lg(art, [(0, '#ffffff'), (1, '#6e7684')], (0, 8), (0, 20))))
    out.append(rect(54, 16, 20, 18, 3, tube_x(art, STEELB, 10) if False else lg(art, [(0, '#ffffff'), (1, '#6e7684')], (54, 0), (74, 0))))
    body = [(40, 40), (52, 32), (76, 32), (88, 40), (90, 112), (64, 118), (38, 112)]
    out += solid(art, body, red, hl=.45, dots=1, lc=(.35, .28), r=.85, k=.5)
    out.append(rect(46, 62, 36, 28, 3, '#ffffff', .9))
    for k in range(3):
        out.append(rect(51, 68 + k * 7, 26 - k * 6, 3, 1.5, '#e8303a', .8))
    return out


def shopping_cart(art):
    out = [shadow(art, 66, 120, 52, 4, .25)]
    st = STEELB
    # the handle, the wire basket (a frame and a grid), the chassis, four wheels
    out += pipe(art, [(6, 18), (18, 18), (30, 28)], 5, M('#e8303a'))
    basket = [(28, 30), (118, 30), (104, 78), (40, 78)]
    for k in range(1, 8):
        a, b = lerp((28, 30), (118, 30), k / 8), lerp((40, 78), (104, 78), k / 8)
        out.append(path(poly_d(strip_pts([a, b], 2)), '#5e6672'))
    for k in range(1, 4):
        a, b = lerp((28, 30), (40, 78), k / 4), lerp((118, 30), (104, 78), k / 4)
        out.append(path(poly_d(strip_pts([a, b], 2)), '#5e6672'))
    out += pipe(art, basket + basket[:2], 4.6, st, smooth=False)
    out += pipe(art, [(40, 78), (44, 96), (110, 96)], 4.6, st, smooth=False)
    for x in (48, 102):
        out.append(circle(x, 108, 8, art.rad([(0, '#5a5f68'), (.7, '#2a2d33'), (1, '#141518')], .4, .35, .65)))
        out.append(circle(x, 108, 3, art.ball(st)))
    return out


DRAW = {
    '1f9f4': lotion_bottle, '1f9f7': safety_pin, '1f9f9': fitted(broom, 'translate(64 64) scale(0.88) translate(-64 -64)'), '1f9fa': basket, '1f9fb': roll_of_paper,
    '1faa3': bucket, '1f9fc': soap, '1fae7': bubbles, '1faa5': toothbrush, '1f9fd': sponge,
    '1f9ef': fire_extinguisher, '1f6d2': shopping_cart,
}
