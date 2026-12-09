"""SavEmojis Color 3D — symbols: gender, math, punctuation, currency and the other symbols. Most are free-standing
3D blocks (`solid()`); ❎ ✳️ ✴️ ❇️ ☑️ are keys of the button family."""

import math

from sets3d_b._symbols_base import *  # noqa: F401,F403

RED_M = PAL['red']
SLATE_M = PAL['slate']
PALE_M = pal('#ffffff', '#dde3ed', '#a7b2c7', '#8e99b1', '#626d86', '#4c566c', '#ffffff')
GOLD_M = pal('#ffe47c', '#ffc22e', '#ee9914', '#d88611', '#9a5809', '#7a4606', '#fff1b4')
GREEN_M = PAL['green']
BLUE_M = PAL['blue']
PINK_M = PAL['pink']
PURPLE_M = PAL['purple']
ORANGE_M = PAL['orange']
BROWN_M = PAL['brown']


def loop_pts(fx, n=72):
    pts = [fx(2 * math.pi * i / n) for i in range(n + 1)]
    return pts + [pts[1]]


# ---------------------------------------------------------------- gender

def female(art):
    items = [('O', 64, 39, 24), ('L', 64, 64, 64, 110), ('L', 45, 90, 83, 90)]
    return solid_strokes(art, items, 14, PINK_M)


def male(art):
    d = ring_d((50, 76), 25, 7) + capsule_d((67, 59), (94, 32), 7)
    head = [(110, 16), (110, 50), (76, 16)]
    d += rpoly_d(head, 4)
    pd = ring_d((50, 76), 25, 3.5) + capsule_d((67, 59), (96, 30), 3.5)
    return solid(art, d, BLUE_M, 6, pd)


def transgender(art):
    cx, cy = 64, 68
    s2 = math.sqrt(2) / 2
    d = ring_d((cx, cy), 19, 5.5)
    pd = ring_d((cx, cy), 19, 2.5)
    along = lambda dist, sx: (cx + sx * dist * s2, cy - dist * s2)  # noqa: E731
    for sx in (-1, 1):
        d += capsule_d(along(22, sx), along(56, sx), 5)
        pd += capsule_d(along(22, sx), along(56, sx), 2.4)
        tip = along(76, sx)
        d += rpoly_d([tip, (tip[0] - sx * 25, tip[1]), (tip[0], tip[1] + 25)], 3)
    m = along(40, -1)
    d += capsule_d((m[0] - 10 * s2, m[1] + 10 * s2), (m[0] + 10 * s2, m[1] - 10 * s2), 5)
    d += capsule_d((cx, cy + 22), (cx, 118), 5) + capsule_d((cx - 14, 104), (cx + 14, 104), 5)
    pd += capsule_d((cx, cy + 22), (cx, 118), 2.4)
    return solid(art, d, PURPLE_M, 5, pd)


# ---------------------------------------------------------------- math

def heavy(items, t=24, m=SLATE_M, depth=7):
    return lambda art: solid_strokes(art, items, t, m, depth)


def divide(art):
    d = capsule_d((20, 62), (108, 62), 11) + dot_d((64, 28), 12.5) + dot_d((64, 96), 12.5)
    pd = capsule_d((20, 62), (108, 62), 5) + dot_d((64, 28), 6) + dot_d((64, 96), 6)
    return solid(art, d, SLATE_M, 7, pd)


def infinity(art):
    def fx(u):
        den = 1 + math.sin(u) ** 2
        return 64 + 48 * math.cos(u) / den, 62 + 48 * math.sin(u) * math.cos(u) / den
    pts = loop_pts(fx, 96)
    return solid(art, band_d(pts, 8), SLATE_M, 6, band_d(pts, 3.6))


# ---------------------------------------------------------------- punctuation

def bang_d(x, top=12, bottom=82, w=13, dot_y=None):
    d = rpoly_d([(x - w, top), (x + w, top), (x + w * .5, bottom), (x - w * .5, bottom)], w * .55)
    return d + dot_d((x, dot_y or bottom + 20), w * .88)


def bang_pillow(x, top=12, bottom=82, w=13, dot_y=None):
    return capsule_d((x - 1, top + 6), (x, bottom - 6), w * .38) + dot_d((x - 1, (dot_y or bottom + 20) - 1), w * .4)


def question_items(cx, k=1.0, top=12):
    r = 25 * k
    return [('A', cx, top + r, r, 195, 450), ('L', cx, top + 2 * r, cx, top + 2 * r + 9 * k)]


def question_d(cx, k=1.0, t=20, top=12, dot_y=104):
    return strokes_d(question_items(cx, k, top), t) + dot_d((cx, dot_y), t * .6)


def question_pillow(cx, k=1.0, t=20, top=12, dot_y=104):
    return strokes_d(question_items(cx, k, top), t * .42) + dot_d((cx - .5, dot_y - 1), t * .26)


def exclamation(m):
    return lambda art: solid(art, bang_d(64, w=15), m, 7, bang_pillow(64, w=15))


def question(m):
    return lambda art: solid(art, question_d(64, 1.05, 22), m, 7, question_pillow(64, 1.05, 22))


def double_bang(art):
    d = bang_d(40, w=13) + bang_d(88, w=13)
    return solid(art, d, RED_M, 7, bang_pillow(40, w=13) + bang_pillow(88, w=13))


def bang_question(art):
    d = bang_d(30, w=12) + question_d(80, .8, 18, dot_y=102)
    pd = bang_pillow(30, w=12) + question_pillow(80, .8, 18, dot_y=102)
    return solid(art, d, RED_M, 7, pd)


def wavy(art):
    pts = [(14 + i * 2, 62 - 17 * math.sin((i * 2) / 100 * 3 * math.pi)) for i in range(51)]
    return solid(art, band_d(pts, 7.5), SLATE_M, 6, band_d(pts, 3.4))


# ---------------------------------------------------------------- currency

DOLLAR = (6, [('A', 3, 3, 2.3, 320, 90), ('A', 3, 7.6, 2.3, 270, 500), ('L', 3, -.8, 3, 10.8)])
EURO = (6.4, [('A', 4.2, 3.4, 3.4, 300, 180), ('L', .8, 3.4, .8, 6.6), ('A', 4.2, 6.6, 3.4, 180, 60),
              ('L', -.8, 4.2, 4, 4.2), ('L', -.8, 6.2, 3.6, 6.2)])


def dollar(art):
    g = {'$': DOLLAR}
    return solid(art, text_d('$', 64, 62, 98, 18, glyphs=g), GREEN_M, 7, text_d('$', 63.4, 60.8, 98 * .97, 8, glyphs=g))


def exchange(art):
    """💱: a green dollar and a blue euro swapping places, two orange arrows turning round them."""
    g = {'$': DOLLAR, '€': EURO}
    out = solid(art, text_d('$', 40, 42, 58, 11, glyphs=g), GREEN_M, 5, text_d('$', 39.5, 41.4, 57, 5, glyphs=g))
    out += solid(art, text_d('€', 88, 86, 56, 11, glyphs=g), BLUE_M, 5, text_d('€', 87.5, 85.4, 55, 5, glyphs=g))
    arrows = (curve_arrow_d(arc_pts(64, 64, 47, -76, -10, 4), 9, 12, 14)
              + curve_arrow_d(arc_pts(64, 64, 47, 104, 170, 4), 9, 12, 14))
    out += solid(art, arrows, ORANGE_M, 4, None)
    return out


# ---------------------------------------------------------------- other symbols

def medical(art):
    """⚕️ the rod of Asclepius: a wooden staff with a knob, a green snake coiled round it (in front of the staff where
    the coil comes towards us, behind it where it goes away), its head at the top."""
    n = 90
    turns = 2.75
    phase = lambda i: i / n * turns * 2 * math.pi + math.pi / 2  # noqa: E731
    amp = lambda i: 18 - 4 * i / n  # noqa: E731
    pts = [(64 + amp(i) * math.sin(phase(i)), 110 - i * .98) for i in range(n + 1)]
    front = lambda i: math.cos(phase(i)) > 0  # noqa: E731
    runs, cur, side = [], [pts[0]], front(0)
    for i in range(1, n + 1):
        cur.append(pts[i])
        if front(i) != side:
            runs.append((side, cur))
            cur, side = [pts[i]], front(i)
    runs.append((side, cur))
    snake_m = pal('#7fe08a', '#38b84f', '#228f3c', '#1d7d35', '#0f5222', '#0b4a1c', '#b4f5a8')
    back = ''.join(band_d(r, 5.5) for fr, r in runs if not fr)
    fronts = ''.join(band_d(r, 5.5) for fr, r in runs if fr)
    out = solid(art, back, deeper_m(snake_m), 3, None, sheen=.15)
    staff = capsule_d((64, 18), (64, 122), 6.5)
    wood = pal('#d9a06a', '#b4743f', '#8c552a', '#7a4824', '#4e2a12', '#3e220e', '#f0c79a')
    out += solid(art, staff + dot_d((64, 15), 9), wood, 3, capsule_d((62, 22), (62, 116), 2.2))
    out += solid(art, fronts, snake_m, 3, ''.join(band_d(r, 2.2) for fr, r in runs if fr), sheen=.3)
    hx, hy = pts[-1]
    head = (f'M{f(hx - 4)} {f(hy + 5)}C{f(hx - 7)} {f(hy - 5)} {f(hx + 6)} {f(hy - 11)} {f(hx + 14)} {f(hy - 7)}'
            f'C{f(hx + 19)} {f(hy - 4)} {f(hx + 16)} {f(hy + 4)} {f(hx + 7)} {f(hy + 5)}C{f(hx + 3)} {f(hy + 6)} '
            f'{f(hx - 2)} {f(hy + 7)} {f(hx - 4)} {f(hy + 5)}Z')
    out += solid(art, head, snake_m, 2.5, None, sheen=.3)
    out += [circle(hx + 9, hy - 3.5, 2, '#14301a'), circle(hx + 8.4, hy - 4.1, .7, WHITE)]
    return out


def deeper_m(m):
    return dict(light=m['base'], base=m['shade'], shade=m['side'][0], side=(m['side'][1], m['ink']), ink=m['ink'],
                tint=m['light'])


def recycling(art):
    """♻️: three folded arrows chasing each other round a triangle (the universal recycling symbol)."""
    cx, cy, r = 64, 68, 52
    v = [polar(cx, cy, r, a) for a in (-90, 30, 150)]
    lerp = lambda a, b, k: (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)  # noqa: E731
    d = pd = ''
    for i in range(3):
        a, b, c = v[i - 1], v[i], v[(i + 1) % 3]
        start = lerp(a, b, .56)
        ci, co = lerp(a, b, .88), lerp(b, c, .12)
        tip = lerp(b, c, .5)
        d += strokes_d([('L', *start, *ci, *co)], 15) + arrow_d(co, tip, 15, 17, 19)
        pd += strokes_d([('L', *start, *ci, *co)], 6)
    return solid(art, d, GREEN_M, 6, pd)


def fleur(art):
    petal = 'M64 6C83 26 85 52 64 82C43 52 45 26 64 6Z'
    left = 'M58 79C37 83 14 70 14 47C14 32 27 24 40 31C30 36 28 50 40 56C51 61 58 67 58 79Z'
    right = 'M70 79C91 83 114 70 114 47C114 32 101 24 88 31C98 36 100 50 88 56C77 61 70 67 70 79Z'
    foot = 'M55 88H73L71 104Q64 115 57 104Z'
    tails = strokes_d([('C', 48, 88, 44, 100, 34, 105, 27, 100), ('C', 80, 88, 84, 100, 94, 105, 101, 100)], 9)
    out = solid(art, petal + left + right + foot + tails, GOLD_M, 6,
                'M64 16C76 30 77 50 64 70C51 50 52 30 64 16Z')
    band = rrect_d(30, 74, 68, 15, 7.5)
    out += solid(art, band, pal('#ffd060', '#f5a822', '#de8810', '#c8780e', '#8a4e06', '#6e3e04', '#ffe3a0'), 4,
                 capsule_d((37, 80), (91, 80), 2.6))
    return out


def trident(art):
    items = [('L', 64, 30, 64, 120), ('A', 64, 46, 30, 0, 180), ('L', 34, 46, 34, 30), ('L', 94, 46, 94, 30)]
    d = strokes_d(items, 10)
    for x, y in ((64, 6), (34, 12), (94, 12)):
        d += rpoly_d([(x, y), (x + 12, y + 22), (x - 12, y + 22)], 3)
    d += rrect_d(49, 84, 30, 12, 6)
    return solid(art, d, GOLD_M, 6, strokes_d(items, 4))


def name_badge(art):
    """📛: the tulip-shaped name tag of Japanese kindergartens: three petal tips on top, a white label on it."""
    d = ('M12 82V44Q12 26 22 12Q34 22 43 33Q52 18 64 6Q76 18 85 33Q94 22 106 12Q116 26 116 44V82'
         'Q116 117 64 117Q12 117 12 82Z')
    m = pal('#ff8a5e', '#f75d32', '#d9431c', '#c23a18', '#82230c', '#6a1c0a', '#ffb898')
    out = solid(art, d, m, 6, (64, 68, .8), sheen=.3)
    out += emboss(art, rrect_d(28, 56, 72, 40, 10), m, dx=1.5, dy=3, op=.4)
    return out


def beginner(art):
    """🔰 the shoshinsha mark: a chevron-shaped shield, yellow on the left, green on the right."""
    left = rpoly_d([(62, 32), (16, 8), (16, 78), (62, 120)], 7)
    right = rpoly_d([(66, 32), (112, 8), (112, 78), (66, 120)], 7)
    yellow = pal('#ffe36a', '#ffcb22', '#f3a90f', '#d9910c', '#9c6406', '#7a4e04', '#fff2a6')
    return (solid(art, left, yellow, 6, (39, 58, .72), sheen=.3)
            + solid(art, right, GREEN_M, 6, (89, 58, .72), sheen=.25))


def hollow(art):
    return solid(art, ring_d((64, 62), 43, 12), RED_M, 7, ring_d((63.4, 61.2), 43, 5.4))


def check_box(art):
    """☑️: a light check box with a dark tick going past its frame, as ticked by hand."""
    out = button(art, 'white', hl=.4)
    out.insert(2, rect(9, 8, 110, 108, 26, art.rad([(0, '#ffffff', 0), (.78, '#ffffff', 0), (1, '#8f99b0', .35)], .45, .4, .7)))
    frame = rrect_d(28, 30, 66, 66, 10) + rrect_hole_d(36, 38, 50, 50, 5)
    out += [path(frame, art.lin([(0, '#b9c2d3'), (1, '#9aa5ba')]))]
    tick = strokes_d([('L', 40, 60, 57, 78, 100, 26)], 15)
    out += emboss(art, tick, 'white', color='#3c4660', dx=1.6, dy=3.5, op=.35)
    return out


def heavy_check(art):
    items = [('L', 18, 64, 46, 94, 110, 26)]
    return solid_strokes(art, items, 24, SLATE_M, 7)


def cross_button(art):
    d = strokes_d([('L', 38, 36, 90, 88), ('L', 90, 36, 38, 88)], 17)
    return button(art, 'green') + emboss(art, d, 'green')


def curly(two=False):
    def draw(art):
        if two:
            fx = lambda s: (64 + 8 * (s - math.pi) - 22 * math.sin(s), 66 - 26 * math.cos(s))  # noqa: E731
            ss = [-math.pi + 4 * math.pi * i / 80 for i in range(81)]
        else:
            fx = lambda s: (64 + 13 * s - 34 * math.sin(s), 64 - 30 * math.cos(s))  # noqa: E731
            ss = [-math.pi + 2 * math.pi * i / 48 for i in range(49)]
        pts = [fx(s) for s in ss]
        return solid(art, band_d(pts, 7.5), SLATE_M, 6, band_d(pts, 3.2))
    return draw


def part_alt(art):
    items = [('L', 14, 98, 38, 40, 58, 80, 86, 16, 112, 110)]
    return solid_strokes(art, items, 14, ORANGE_M, 6)


def spokes(art):
    d = ''.join(capsule_d(polar(64, 62, 38, a), polar(64, 62, 38, a + 180), 6.5) for a in (0, 45, 90, 135))
    return on_button(art, 'green', d)


def eight_star(art):
    pts = star_pts(64, 62, 46, 20, 8, -90)
    return on_button(art, 'orange', rpoly_d(pts, 3))


def sparkle(art):
    d = 'M64 16Q68 58 110 62Q68 66 64 108Q60 66 18 62Q60 58 64 16Z'
    for a in (45, 135, 225, 315):
        d += dot_d(polar(64, 62, 37, a), 5.5)
    return on_button(art, 'green', d)


def circled(letter):
    def draw(art):
        d = ring_d((64, 62), 50, 7.5) + text_d(letter, 64, 62, 56, 13)
        pd = ring_d((63.4, 61), 50, 3.2) + text_d(letter, 63.4, 61, 54, 5.5)
        return solid(art, d, SLATE_M, 6, pd)
    return draw


def trade_mark(art):
    return solid(art, text_d('TM', 64, 60, 52, 13, 112), SLATE_M, 6, text_d('TM', 63.4, 59, 50, 5.5, 110))


def splatter(art):
    """🫟: a splash of glossy magenta paint, drops flung round it."""
    pts = []
    for i in range(72):
        a = 2 * math.pi * i / 72
        r = 36 + 8 * math.sin(5 * a + .6) + 5 * math.sin(9 * a + 2) + 2.5 * math.sin(13 * a)
        pts.append((62 + r * math.cos(a), 62 + r * math.sin(a)))
    d = smooth_d(pts[::2])
    for x, y, r in ((106, 28, 7), (114, 54, 4), (22, 98, 8), (13, 74, 4), (100, 104, 6), (30, 20, 5), (64, 116, 4)):
        d += dot_d((x, y), r)
    d += capsule_d((92, 38), (104, 30), 4) + capsule_d((34, 90), (24, 98), 4)
    m = pal('#ff7ad0', '#ef3aa8', '#cc1f88', '#b51a78', '#7a0f50', '#600c40', '#ffb0e4')
    out = solid(art, d, m, 4, (60, 60, .62), sheen=.3)
    out += [ellipse(46, 44, 7, 4, art.fade(WHITE, .7), rot=-35), circle(103.5, 25.5, 1.8, WHITE, .8),
            circle(19.5, 95.5, 2, WHITE, .8)]
    return out


DRAW = {
    '2640': female,
    '2642': male,
    '26a7': transgender,
    '2716': heavy([('L', 30, 28, 98, 96), ('L', 98, 28, 30, 96)]),
    '2795': heavy([('L', 64, 18, 64, 106), ('L', 20, 62, 108, 62)]),
    '2796': heavy([('L', 18, 62, 110, 62)], 26),
    '2797': divide,
    '1f7f0': heavy([('L', 22, 44, 106, 44), ('L', 22, 82, 106, 82)], 23),
    '267e': infinity,
    '203c': double_bang,
    '2049': bang_question,
    '2753': question(RED_M),
    '2754': question(PALE_M),
    '2755': exclamation(PALE_M),
    '2757': exclamation(RED_M),
    '3030': wavy,
    '1f4b1': exchange,
    '1f4b2': dollar,
    '2695': medical,
    '267b': recycling,
    '269c': fleur,
    '1f531': trident,
    '1f4db': name_badge,
    '1f530': beginner,
    '2b55': hollow,
    '2611': check_box,
    '2714': heavy_check,
    '274c': heavy([('L', 26, 24, 102, 100), ('L', 102, 24, 26, 100)], 26, RED_M),
    '274e': cross_button,
    '27b0': curly(),
    '27bf': curly(True),
    '303d': part_alt,
    '2733': spokes,
    '2734': eight_star,
    '2747': sparkle,
    'a9': circled('C'),
    'ae': circled('R'),
    '2122': trade_mark,
    '1fadf': splatter,
}
