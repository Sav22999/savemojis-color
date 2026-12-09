"""SavEmojis Color 3D (style B) — objects: money (🪙 💰 🪎 💴 💵 💶 💷 💸 💳 🧾 💹).

The banknotes are a small stack of paper notes, each currency in its own colour with its sign printed in the
central oval (💴 pink ¥, 💵 green $, 💶 blue €, 💷 purple £)."""

from sets3d._objects_k import *  # noqa: F401,F403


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
        g.append(ellipse(x + w / 2, y + h / 2, 18, 18, '#ffffff', .92))
        g.append(ellipse(x + w / 2, y + h / 2, 18, 18, art.rad([(.75, ink, 0), (1, ink, .5)])))
        g += glyph(sym, x + w / 2, y + h / 2, 28, deeper(ink, .15))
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
    # a dollar bill flying away on two feathered wings (white, with a cool grey-blue shade and edge so they read on
    # a white page)
    wm = dict(WHITEP, light='#f2f6fb', shade='#a8b8cc', deep='#6a7e98')
    for s in (-1, 1):
        x0 = 64 + s * 30
        wing = [(x0, 60), (x0 + s * 6, 40), (x0 + s * 20, 22), (x0 + s * 34, 12), (x0 + s * 34, 24), (x0 + s * 30, 34), (x0 + s * 34, 38),
                (x0 + s * 26, 48), (x0 + s * 28, 54), (x0 + s * 16, 62)]
        out.append(path(smooth_d([(x + .9, y + .9) for x, y in wing], k=.7), '#6a7e98', .8))
        out.append(path(smooth_d([(x - .7, y - .7) for x, y in wing], k=.7), '#8a9cb4', .6))
        out += solid(art, wing, wm, hl=.35, k=.7, edge=.25)
        for k in range(3):
            out += fold(art, [(x0 + s * 4, 58 - k * 6), (x0 + s * (22 + k * 4), 46 - k * 11)], 1.8, '#6a7e98', .5)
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
    out.append(circle(64, 82, 25, '#fff0c8', .55))
    out += glyph('$', 65, 84, 50, '#3a1e08', .35)
    out += glyph('$', 64, 82, 50, '#2f9a3a')
    return out


def treasure_chest(art):
    out = [shadow(art, 64, 118, 56, 6, .28)]
    band = lg(art, [(0, '#d8dce2'), (.5, '#7a828e'), (1, '#3e4450')], (0, 10), (0, 116))
    # three-quarter view: the lid thrown open behind (its dark inside facing us, iron-edged), the heap of gold
    # coins and a gem bulging out of the box, the wooden box (front and right side) with iron bands and the lock
    lid = [(34, 58), (116, 56), (120, 30), (110, 12), (46, 14), (34, 30)]
    out.append(path(smooth_d(lid, k=.35), lg(art, [(0, '#b8743a'), (1, '#6a3a16')], (34, 12), (120, 58))))
    inner = [(40, 56), (110, 54), (113, 32), (105, 20), (50, 21), (40, 34)]
    out.append(path(smooth_d(inner, k=.35), lg(art, [(0, '#3a1c08'), (1, '#7a4a20')], (40, 20), (40, 56))))
    out.append(path(poly_d(strip_pts(smooth_pts([(36, 32), (46, 16), (110, 14), (118, 30)], 4, closed=False), 4)), band))
    gold = [(12, 68), (18, 54), (34, 44), (56, 40), (82, 40), (104, 46), (116, 58), (92, 68)]
    out.append(path(smooth_d(gold, k=.5), lg(art, [(0, '#fff6c0'), (.4, '#ffd23a'), (1, '#c88a06')], (30, 38), (90, 70))))
    for x, y, r in ((28, 54, 7), (46, 46, 7.5), (66, 44, 7), (86, 46, 7), (102, 52, 6), (38, 60, 6.5), (58, 56, 7), (78, 56, 6.5)):
        out.append(ellipse(x, y, r, r * .8, art.ball(GOLD, .38, .3, .8)))
        out.append(ellipse(x, y, r * .6, r * .45, '#c88a06', .35))
    out.append(path(poly_d([(62, 34), (72, 34), (76, 40), (67, 50), (58, 40)]), lg(art, [(0, '#ff9ab8'), (1, '#c8104a')], (58, 34), (76, 50))))
    out.append(path(poly_d([(62, 34), (72, 34), (70, 40), (64, 40)]), '#ffd8e4'))
    front = [(10, 66), (94, 66), (94, 114), (10, 114)]
    side = [(94, 66), (118, 56), (118, 104), (94, 114)]
    out.append(path(poly_d(side), lg(art, [(0, '#8a4e22'), (1, '#5a2e10')], (94, 56), (118, 114))))
    out.append(path(poly_d(front), lg(art, [(0, '#e0a060'), (.6, '#b8743a'), (1, '#8a4e22')], (10, 66), (94, 114))))
    for y in (82, 98):
        out.append(rect(10, y, 84, 1.2, 0, '#5a2e10', .5))
    for x in (22, 76):
        out.append(rect(x, 66, 8, 48, 0, band))
    out.append(path(poly_d([(10, 64), (94, 64), (118, 54), (118, 60), (94, 70), (10, 70)]), band))
    out.append(path(poly_d([(108, 58), (113, 56), (113, 106), (108, 108)]), band))
    out.append(path(poly_d(rrect_pts(44, 64, 18, 24, 4)), art.ball(GOLD)))
    out.append(circle(53, 74, 3, '#5a3a08'))
    out.append(rect(51.8, 75, 2.4, 7, 1, '#5a3a08'))
    out.append(sparkle(26, 34, 8))
    out.append(sparkle(100, 32, 6))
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
    '1f4b6': euro_note, '1f4b7': pound_note, '1f4b8': fitted(money_wings, 'translate(64 66) scale(.9) translate(-64 -64)'), '1f4b3': credit_card, '1f9fe': receipt,
    '1f4b9': chart_yen,
}
