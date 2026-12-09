"""SavEmojis Color 3D (style B) — objects: money (🪙 💰 🪎 💴 💵 💶 💷 💸 💳 🧾 💹).

The banknotes are a small stack of paper notes, each currency in its own colour with its sign printed in the
central oval (💴 pink ¥, 💵 green $, 💶 blue €, 💷 purple £)."""

from sets3d_b._objects_k import *  # noqa: F401,F403


def glyph(sym, cx, cy, s, fill, op=None):
    """A currency sign drawn with shapes (no text), about s tall, centred on (cx, cy)."""
    def P(x, y):
        return cx + x * s, cy + y * s
    out = []

    def bar_(x0, y0, x1, y1):
        out.append(path(poly_d([P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)]), fill, op))

    def arc(x, y, r, t, a0, a1):
        out.append(path(band_d(P(x, y)[0], P(x, y)[1], r * s, t * s, a0, a1), fill, op))

    def diag(a, b, w):
        out.append(path(poly_d(strip_pts([P(*a), P(*b)], w * s)), fill, op))
    if sym == '$':
        arc(0, -.2, .19, .12, 90, 330)
        arc(0, .2, .19, .12, -90, 150)
        bar_(-.05, -.55, .05, .55)
    elif sym == '€':
        arc(.06, 0, .36, .12, 42, 318)
        bar_(-.44, -.12, .14, -.03)
        bar_(-.44, .06, .1, .15)
    elif sym == '£':
        arc(.07, -.2, .2, .12, 175, 345)
        bar_(-.19, -.22, -.07, .4)
        bar_(-.32, .36, .34, .47)
        bar_(-.32, -.04, .14, .06)
    elif sym == '¥':
        diag((-.32, -.46), (0, -.02), .13)
        diag((.32, -.46), (0, -.02), .13)
        bar_(-.06, -.04, .06, .48)
        bar_(-.26, .06, .26, .15)
        bar_(-.26, .22, .26, .31)
    return out


NOTES = {'¥': ('#f2a8bc', '#c8607a', '#fff0f4'), '$': ('#8fd47a', '#3a9a3a', '#effae8'), '€': ('#8ab8f4', '#2f6fd0', '#eef5ff'),
         '£': ('#bfa0ee', '#7a4ad0', '#f6f0ff')}


def note(art, sym, x, y, w=96, h=50, rot=0, top=True):
    base, ink, paper = NOTES[sym]
    pts = tf(rrect_pts(x, y, w, h, 4), rot=rot, c=(x + w / 2, y + h / 2))
    out = [path(poly_d(pts), lg(art, [(0, lighter(base, .25)), (.6, base), (1, deeper(base, .12))], pts[0], pts[len(pts) // 2]))]
    if top:
        g = []
        g.append(path(poly_d(rrect_pts(x + 5, y + 5, w - 10, h - 10, 3)) + poly_d(rrect_pts(x + 8, y + 8, w - 16, h - 16, 2)[::-1]), ink, .45))
        g.append(ellipse(x + w / 2, y + h / 2, 15, 15, '#ffffff', .85))
        g.append(ellipse(x + w / 2, y + h / 2, 15, 15, art.rad([(.75, ink, 0), (1, ink, .45)])))
        g += glyph(sym, x + w / 2, y + h / 2, 22, ink)
        for cx_ in (x + 16, x + w - 16):
            g.append(circle(cx_, y + h / 2, 5, ink, .3))
        out.append(group(g, f'rotate({num(rot)} {num(x + w / 2)} {num(y + h / 2)})'))
        out.append(glass(art, pts, '#ffffff', hl=.3, dots=0, edge=0))
    return out


def banknotes(art, sym):
    base, ink, paper = NOTES[sym]
    out = [shadow(art, 66, 104, 56, 6, .22)]
    for k, (dx, dy, r) in enumerate(((10, 18, 8), (4, 9, 4))):
        pts = tf(rrect_pts(12 + dx, 34 + dy, 96, 50, 4), rot=r, c=(60 + dx, 59 + dy))
        out.append(path(poly_d(pts), deeper(base, .1 + k * .05)))
        out.append(path(poly_d([(px, py) for px, py in pts]), lg(art, [(0, base), (1, deeper(base, .2))], (0, 30), (0, 110))))
        out += fold(art, [pts[2], pts[len(pts) // 2 - 3]], 1.4, deeper(base, .4), .35) if False else []
    out += note(art, sym, 12, 30, rot=-3)
    return out


def yen_note(art):
    return banknotes(art, '¥')


def dollar_note(art):
    return banknotes(art, '$')


def euro_note(art):
    return banknotes(art, '€')


def pound_note(art):
    return banknotes(art, '£')


def money_wings(art):
    out = [shadow(art, 64, 112, 40, 5, .18)]
    # a dollar bill flying away on two white feathered wings
    for s in (-1, 1):
        x0 = 64 + s * 30
        wing = [(x0, 60), (x0 + s * 6, 40), (x0 + s * 20, 22), (x0 + s * 34, 12), (x0 + s * 34, 24), (x0 + s * 30, 34), (x0 + s * 34, 38),
                (x0 + s * 26, 48), (x0 + s * 28, 54), (x0 + s * 16, 62)]
        out += solid(art, wing, WHITEP, hl=.35, k=.7, edge=.25)
        for k in range(2):
            out += fold(art, [(x0 + s * 4, 58 - k * 6), (x0 + s * (24 + k * 4), 44 - k * 12)], 1.6, '#9aa3b0', .4)
    g = note(art, '$', 18, 50, w=92, h=46, rot=-10)
    out += g
    out += fold(art, [(40, 52), (46, 74), (42, 98)], 2.4, '#1e5a1e', .25)
    return out


def coin(art):
    out = [shadow(art, 66, 114, 46, 7, .25)]
    gold = GOLD
    # a thick gold coin turned a little: its milled edge, the raised rim and a star struck in the middle
    out.append(ellipse(68, 66, 50, 50, lg(art, [(0, '#e09a0a'), (1, '#8a5206')], (18, 16), (118, 116))))
    for k in range(5):
        out.append(path(band_d(68, 66, 49 - k * .1, 1.2, 10 + k * 18, 16 + k * 18), '#5a3404', .4))
    out.append(circle(62, 62, 50, art.ball(gold, .38, .3, .8)))
    out.append(circle(62, 62, 40, lg(art, [(0, '#c87a06'), (1, '#fff2a0')], (22, 22), (102, 102))))
    out.append(circle(62, 62, 38, art.ball(gold, .4, .35, .8)))
    st = [polar(62, 62, 22 if i % 2 == 0 else 9, i * 36 - 90) for i in range(10)]
    out.append(path(poly_d([(x + 1.4, y + 2) for x, y in st]), '#a86206', .55))
    out.append(path(poly_d(st), lg(art, [(0, '#fff6c0'), (1, '#f0a40c')], (40, 40), (84, 84))))
    out.append(glass(art, circle_pts(62, 62, 50), '#fff2a0', element=lambda f: circle(62, 62, 50, f), hl=.55, dots=1))
    return out


def money_bag(art):
    sack = M('#c8925a', '#f6dcb0')
    out = [shadow(art, 64, 118, 46, 6, .25)]
    # one burlap sack, gathered at the neck, the ruffled top above the cord, the dollar sign printed on it
    top = [(42, 14), (52, 22), (64, 12), (76, 22), (88, 14), (84, 32), (64, 36), (44, 32)]
    out += solid(art, top, sack, hl=.3, k=.6, edge=.2)
    body = [(52, 32), (76, 32), (82, 42), (104, 62), (114, 88), (106, 110), (64, 118), (22, 110), (14, 88), (24, 62), (46, 42)]
    out += solid(art, body, sack, hl=.4, lc=(.4, .3), r=.85, k=.8)
    out += fold(art, [(54, 38), (50, 50), (40, 64)], 2.4, '#7a4a20', .3)
    out += fold(art, [(74, 38), (80, 52), (92, 66)], 2.4, '#7a4a20', .3)
    out.append(path(smooth_d([(44, 30), (64, 34), (84, 30), (84, 38), (64, 42), (44, 38)], k=.5), lg(art, [(0, '#8a4a20'), (1, '#4a2208')], (0, 30), (0, 42))))
    out += glyph('$', 64, 82, 40, '#6a3a12', .85)
    return out


def treasure_chest(art):
    out = [shadow(art, 64, 118, 56, 6, .28)]
    wood = WOOD
    # the box (front and side), the rounded lid, iron bands, the lock, gold glinting out under the lid
    front = [(10, 62), (96, 62), (96, 112), (10, 112)]
    side = [(96, 62), (118, 52), (118, 100), (96, 112)]
    out.append(path(poly_d(side), lg(art, [(0, '#8a4e22'), (1, '#5a2e10')], (96, 52), (118, 112))))
    out.append(path(poly_d(front), lg(art, [(0, '#d8945a'), (.6, '#b8743a'), (1, '#8a4e22')], (10, 62), (96, 112))))
    for y in (78, 94):
        out.append(rect(10, y, 86, 1.2, 0, '#5a2e10', .5))
    out.append(path(smooth_d([(14, 60), (40, 54), (96, 54), (116, 50), (96, 62), (12, 62)], k=.4), '#ffd23a'))
    for x in (30, 52, 70):
        out.append(circle(x, 56, 6, art.ball(GOLD)))
    lid = [(8, 58), (8, 40), (20, 22), (90, 22), (100, 36), (100, 58)]
    out.append(path(poly_d([(98, 58), (98, 34), (110, 18), (120, 32), (120, 50)]), lg(art, [(0, '#8a4e22'), (1, '#5a2e10')], (98, 18), (120, 58))))
    out += solid(art, lid, wood, hl=.4, lc=(.38, .25), r=.85, k=.5)
    band = lg(art, [(0, '#c8ccd4'), (.5, '#7a828e'), (1, '#3e4450')], (0, 0), (0, 120))
    for x in (22, 80):
        out.append(path(poly_d([(x, 26), (x + 8, 24), (x + 8, 112), (x, 112)]), band))
    out.append(path(poly_d([(8, 56), (100, 56), (100, 62), (8, 62)]), band))
    out.append(path(poly_d(rrect_pts(46, 54, 16, 22, 4)), art.ball(GOLD)))
    out.append(circle(54, 63, 2.6, '#5a3a08'))
    out.append(rect(53, 64, 2, 6, 1, '#5a3a08'))
    out.append(sparkle(104, 16, 8))
    return out


def credit_card(art):
    out = [shadow(art, 64, 108, 56, 6, .22)]
    card = tf(rrect_pts(8, 28, 112, 72, 9), rot=-6)
    m = M('#2f6fe0', '#b8d4ff')
    out += slab(art, card, (2, 4), m, face=lg(art, [(0, '#5a9af4'), (.5, '#2f6fe0'), (1, '#1a4aa8')], (8, 28), (120, 100)), hl=.4, dots=1)
    g = [path(poly_d([(8, 70), (120, 46), (120, 60), (8, 84)]), '#ffffff', .12)]
    g.append(rect(20, 46, 22, 17, 3, lg(art, [(0, '#fff2b0'), (.5, '#e8b030'), (1, '#a87010')], (20, 46), (42, 63))))
    g.append(path(poly_d([(20, 54.5), (42, 54.5), (42, 55.5), (20, 55.5)]), '#8a5a08', .6))
    g.append(rect(30.5, 46, 1, 17, 0, '#8a5a08', .6))
    for k in range(4):
        g.append(rect(20 + k * 22, 74, 16, 4, 2, '#ffffff', .8))
    g.append(rect(20, 86, 40, 3, 1.5, '#ffffff', .55))
    g.append(circle(92, 88, 8, '#ff5a5a', .95))
    g.append(circle(104, 88, 8, '#ffc21e', .85))
    out.append(group(g, 'rotate(-6 64 64)'))
    return out


def receipt(art):
    out = [shadow(art, 64, 120, 34, 4, .2)]
    zig = [(30, 6), (98, 6)]
    for k in range(9):
        x = 98 - k * 68 / 8
        zig.append((x, 114 if k % 2 == 0 else 108))
    zig = [(30, 6), (98, 6)] + [(98 - k * 68 / 8, 116 if k % 2 == 0 else 110) for k in range(9)]
    out += slab(art, zig, (2, 3), PAPER, hl=.3, edge=.2)
    out.append(rect(30, 6, 68, 4, 0, '#d8d0c0', .7))
    out += text_lines_(40, 20, 48, 6)
    out.append(rect(40, 72, 48, 1.4, 0, '#8a8478', .7))
    out.append(rect(40, 80, 22, 4, 2, '#6a645a'))
    out.append(rect(70, 80, 18, 4, 2, '#6a645a'))
    for k in range(8):
        out.append(rect(42 + k * 6, 92, 3 if k % 3 else 1.6, 10, 0, '#4a443a', .8))
    return out


def text_lines_(x, y, w, n):
    out = []
    for k in range(n):
        out.append(rect(x, y + k * 8, w * (.6 if k % 2 else .45), 2.6, 1.3, '#a8a29a'))
        out.append(rect(x + w * .78, y + k * 8, w * .22, 2.6, 1.3, '#a8a29a'))
    return out


def chart_yen(art):
    out = [shadow(art, 64, 118, 54, 5, .2)]
    board = rrect_pts(10, 12, 108, 100, 8)
    out += slab(art, board, (2, 4), WHITEP, hl=.3, edge=.2)
    for y in (36, 56, 76, 96):
        out.append(rect(18, y, 92, 1.2, 0, '#c8d0dc'))
    line = [(18, 98), (38, 80), (54, 86), (74, 60), (88, 66), (108, 30)]
    out.append(path(poly_d(strip_pts([(x + 1, y + 2.5) for x, y in line], 6)), '#1e5a1e', .2))
    out += pipe(art, line, 6, M('#2fb04a'), smooth=False, hi=.4, lo=0)
    out.append(path(poly_d([(98, 26), (112, 22), (110, 38)]), '#2fb04a'))
    out += glyph('¥', 34, 36, 30, '#2fb04a')
    return out


DRAW = {
    '1fa99': coin, '1f4b0': money_bag, '1fa8e': treasure_chest, '1f4b4': yen_note, '1f4b5': dollar_note,
    '1f4b6': euro_note, '1f4b7': pound_note, '1f4b8': money_wings, '1f4b3': credit_card, '1f9fe': receipt,
    '1f4b9': chart_yen,
}
