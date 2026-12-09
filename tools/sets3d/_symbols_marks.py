"""SavEmojis Color 3D — symbols: gender, math, punctuation, currency and the other symbols. Most are free-standing
3D blocks (`solid()`); ❎ ✳️ ✴️ ❇️ ☑️ are keys of the button family."""

import math

from sets3d._symbols_base import *  # noqa: F401,F403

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
    return solid_strokes(art, items, 17, PINK_M)


def poly_sdf(X, Y, pts):
    """The signed distance to a convex polygon (numpy arrays), negative inside."""
    import numpy as np
    dist = np.full(X.shape, 1e9)
    inside = np.ones(X.shape, bool)
    a = parea(pts) > 0
    for (ax, ay), (bx, by) in zip(pts, pts[1:] + pts[:1]):
        dx, dy = bx - ax, by - ay
        u = np.clip(((X - ax) * dx + (Y - ay) * dy) / (dx * dx + dy * dy), 0, 1)
        dist = np.minimum(dist, np.hypot(X - ax - u * dx, Y - ay - u * dy))
        cr = dx * (Y - ay) - dy * (X - ax)
        inside &= (cr > 0) if a else (cr < 0)
    return np.where(inside, -dist, dist)


def male(art):
    """♂️: the ring, the shaft and the arrowhead as ONE outline (a distance field, smooth joins), so no seam shows
    where the shaft meets the ring and the head has clean barbs; the pillow is the same skeleton thinner."""
    import numpy as np
    head = [(110, 16), (110, 50), (76, 16)]
    ic, rin = (110 - 9.96, 16 + 9.96), 9.96                    # the head's incircle
    inset = [(ic[0] + (x - ic[0]) * (rin - 3) / rin, ic[1] + (y - ic[1]) * (rin - 3) / rin) for x, y in head]

    def field(hw, with_head=True):
        def sdf(X, Y):
            ring = np.abs(np.hypot(X - 50, Y - 76) - 25) - hw
            ax, ay, bx, by = 67, 59, 96, 30
            u = np.clip(((X - ax) * (bx - ax) + (Y - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2), 0, 1)
            shaft = np.hypot(X - ax - u * (bx - ax), Y - ay - u * (by - ay)) - hw
            out = np.minimum(ring, shaft)
            if with_head:      # the right-angled head, its corners rounded 3 units
                out = np.minimum(out, poly_sdf(X, Y, inset) - 3)
            return out
        return sdf
    d = trace_d(field(8.5), 10, 8, 118, 116, .3, .12)
    return solid(art, d, BLUE_M, 6, lambda k: trace_d(field(8.5 * k, False), 10, 8, 118, 116, .5, .2), evenodd=True)


def transgender(art):
    cx, cy = 64, 68
    s2 = math.sqrt(2) / 2
    d = ring_d((cx, cy), 19, 6.8)
    along = lambda dist, sx: (cx + sx * dist * s2, cy - dist * s2)  # noqa: E731
    for sx in (-1, 1):
        d += capsule_d(along(22, sx), along(56, sx), 6.2)
        tip = along(76, sx)
        d += rpoly_d([tip, (tip[0] - sx * 25, tip[1]), (tip[0], tip[1] + 25)], 3)
    m = along(40, -1)
    d += capsule_d((m[0] - 11 * s2, m[1] + 11 * s2), (m[0] + 11 * s2, m[1] - 11 * s2), 6.2)
    d += capsule_d((cx, cy + 22), (cx, 118), 6.2) + capsule_d((cx - 15, 104), (cx + 15, 104), 6.2)

    def pd(k):
        out = ring_d((cx, cy), 19, 6.8 * k) + capsule_d((cx, cy + 22), (cx, 118), 6.2 * k)
        return out + ''.join(capsule_d(along(22, sx), along(56, sx), 6.2 * k) for sx in (-1, 1))
    return solid(art, d, PURPLE_M, 5, pd)


# ---------------------------------------------------------------- math

def heavy(items, t=24, m=SLATE_M, depth=7):
    return lambda art: solid_strokes(art, items, t, m, depth)


def divide(art):
    d = capsule_d((20, 62), (108, 62), 11) + dot_d((64, 28), 12.5) + dot_d((64, 96), 12.5)
    pd = lambda k: capsule_d((20, 62), (108, 62), 11 * k) + dot_d((64, 28), 12.5 * k) + dot_d((64, 96), 12.5 * k)  # noqa
    return solid(art, d, SLATE_M, 7, pd)


def infinity(art):
    def fx(u):
        den = 1 + math.sin(u) ** 2
        return 64 + 48 * math.cos(u) / den, 62 + 48 * math.sin(u) * math.cos(u) / den
    pts = loop_pts(fx, 96)
    return solid(art, band_d(pts, 8), SLATE_M, 6, lambda k: band_d(pts, 8 * k))


# ---------------------------------------------------------------- punctuation

def bang_d(x, top=12, bottom=82, w=13, dot_y=None):
    d = rpoly_d([(x - w, top), (x + w, top), (x + w * .5, bottom), (x - w * .5, bottom)], w * .55)
    return d + dot_d((x, dot_y or bottom + 20), w * .88)


def bang_pillow(x, top=12, bottom=82, w=13, dot_y=None):
    def pd(k):
        i = w * (1 - k)
        quad = [(x - w * k, top + i), (x + w * k, top + i), (x + w * .5 * k, bottom - i * .5), (x - w * .5 * k, bottom - i * .5)]
        return rpoly_d(quad, w * .55 * k) + dot_d((x, dot_y or bottom + 20), w * .88 * k)
    return pd


def question_items(cx, k=1.0, top=12):
    r = 25 * k
    return [('A', cx, top + r, r, 195, 450), ('L', cx, top + 2 * r, cx, top + 2 * r + 9 * k)]


def question_d(cx, k=1.0, t=20, top=12, dot_y=104):
    return strokes_d(question_items(cx, k, top), t) + dot_d((cx, dot_y), t * .6)


def question_pillow(cx, k=1.0, t=20, top=12, dot_y=104):
    return lambda w: strokes_d(question_items(cx, k, top), t * w) + dot_d((cx, dot_y), t * .6 * w)


def rim(d, m, w=1.3):
    """A soft grey outline round a white solid (copies of its shape just outside it, under the face), so its top
    and sides still read on a white page."""
    if m is not PALE_M:
        return []
    return [path(d, '#a9b3c6', transform=f'translate({num(x)} {num(y)})') for x, y in ((-w, 0), (w, 0), (0, -w))]


def with_rim(parts, d, m):
    return parts[:1] + rim(d, m) + parts[1:]


def exclamation(m):
    return lambda art: with_rim(solid(art, bang_d(64, w=19), m, 7, bang_pillow(64, w=19)), bang_d(64, w=19), m)


def question(m):
    return lambda art: with_rim(solid(art, question_d(64, 1.05, 27), m, 7, question_pillow(64, 1.05, 27)),
                                question_d(64, 1.05, 27), m)


def double_bang(art):
    d = bang_d(40, w=16) + bang_d(88, w=16)
    a, b = bang_pillow(40, w=16), bang_pillow(88, w=16)
    return solid(art, d, RED_M, 7, lambda k: a(k) + b(k))


def bang_question(art):
    d = bang_d(30, w=12) + question_d(80, .8, 18, dot_y=102)
    a, b = bang_pillow(30, w=12), question_pillow(80, .8, 18, dot_y=102)
    return solid(art, d, RED_M, 7, lambda k: a(k) + b(k))


def wavy(art):
    pts = [(14 + i * 2, 62 - 17 * math.sin((i * 2) / 100 * 3 * math.pi)) for i in range(51)]
    return solid(art, band_d(pts, 7.5), SLATE_M, 6, lambda k: band_d(pts, 7.5 * k))


# ---------------------------------------------------------------- currency

DOLLAR = (6, [('A', 3, 3, 2.3, 320, 90), ('A', 3, 7.6, 2.3, 270, 500), ('L', 3, -.8, 3, 10.8)])
EURO = (6.4, [('A', 4.2, 3.4, 3.4, 300, 180), ('L', .8, 3.4, .8, 6.6), ('A', 4.2, 6.6, 3.4, 180, 60),
              ('L', -.7, 3.6, 4, 3.6), ('L', -.7, 6.4, 3.6, 6.4)])


def dollar(art):
    return text_solid(art, '$', 64, 62, 98, pen(98), GREEN_M, 7, glyphs={'$': DOLLAR})


def exchange(art):
    """💱: a green dollar and a blue euro side by side, a two-way arrow under them (the sign of a bureau de change)."""
    g = {'$': DOLLAR, '€': EURO}
    out = text_solid(art, '$', 36, 46, 70, pen(70), GREEN_M, 4, glyphs=g)
    out += text_solid(art, '€', 92, 46, 66, pen(66), BLUE_M, 4, glyphs=g)      # thinner: its bars stay two bars
    out += solid(art, arrow_d((18, 104), (110, 104), 10, 14, 16, both=True), ORANGE_M, 4,
                 lambda k: capsule_d((30, 104), (98, 104), 5 * k))
    return out


# ---------------------------------------------------------------- other symbols

def medical(art):
    """⚕️ the rod of Asclepius: a thick wooden staff with a knob, one green snake coiled round it in less than two
    turns (in front of the staff where the coil comes towards us, behind it where it goes away), its head at the top.
    Thick and few, so it reads at 20 px."""
    n = 60
    turns = 1.75
    phase = lambda i: i / n * turns * 2 * math.pi + math.pi / 2  # noqa: E731
    amp = lambda i: 23 - 5 * i / n  # noqa: E731
    pts = [(64 + amp(i) * math.sin(phase(i)), 106 - i * 1.15) for i in range(n + 1)]
    front = lambda i: math.cos(phase(i)) > 0  # noqa: E731
    runs, cur, side = [], [pts[0]], front(0)
    for i in range(1, n + 1):
        cur.append(pts[i])
        if front(i) != side:
            runs.append((side, cur))
            cur, side = [pts[i]], front(i)
    runs.append((side, cur))
    snake_m = pal('#86e48e', '#3cbc52', '#239040', '#1d7d35', '#0f5222', '#0b4a1c', '#b4f5a8')
    hw = 7
    back = ''.join(band_d(r, hw) for fr, r in runs if not fr)
    fronts = [r for fr, r in runs if fr]
    out = solid(art, back, deeper_m(snake_m), 3, None, sheen=.12)
    wood = pal('#dca46c', '#b4743f', '#8c552a', '#7a4824', '#4e2a12', '#3e220e', '#f0c79a')
    staff = capsule_d((64, 22), (64, 120), 8) + dot_d((64, 16), 11)
    out += solid(art, staff, wood, 4, lambda k: capsule_d((64, 22), (64, 120), 8 * k) + dot_d((64, 16), 11 * k))
    out += solid(art, ''.join(band_d(r, hw) for r in fronts), snake_m, 4,
                 lambda k: ''.join(band_d(r, hw * k) for r in fronts), sheen=.3)
    hx, hy = pts[-1]
    head = (f'M{f(hx - 6)} {f(hy + 7)}C{f(hx - 9)} {f(hy - 6)} {f(hx + 8)} {f(hy - 14)} {f(hx + 18)} {f(hy - 9)}'
            f'C{f(hx + 25)} {f(hy - 5)} {f(hx + 21)} {f(hy + 5)} {f(hx + 9)} {f(hy + 7)}C{f(hx + 4)} {f(hy + 8)} '
            f'{f(hx - 3)} {f(hy + 9)} {f(hx - 6)} {f(hy + 7)}Z')
    out += solid(art, head, snake_m, 3, None, sheen=.3)
    out += [circle(hx + 12, hy - 4.5, 2.6, '#14301a'), circle(hx + 11.2, hy - 5.3, .9, WHITE)]
    return out


def deeper_m(m):
    return dict(light=m['base'], base=m['shade'], shade=m['side'][0], side=(m['side'][1], m['ink']), ink=m['ink'],
                tint=m['light'])


def recycling(art):
    """♻️: three folded arrows chasing each other round a triangle (the universal recycling symbol)."""
    cx, cy, r = 64, 68, 52
    v = [polar(cx, cy, r, a) for a in (-90, 30, 150)]
    lerp = lambda a, b, k: (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)  # noqa: E731
    d, pd = '', []
    for i in range(3):
        a, b, c = v[i - 1], v[i], v[(i + 1) % 3]
        start = lerp(a, b, .6)
        ci, co = lerp(a, b, .88), lerp(b, c, .12)
        tip = lerp(b, c, .47)              # a clear gap between each head and the next arrow's tail
        d += strokes_d([('L', *start, *ci, *co)], 15) + arrow_d(co, tip, 15, 17, 18, rr=3)
        pd.append([('L', *start, *ci, *co)])
    return solid(art, d, GREEN_M, 6, lambda k: ''.join(strokes_d(it, 15 * k) for it in pd))


def fleur(art):
    petal = 'M64 6C83 26 85 52 64 82C43 52 45 26 64 6Z'
    left = 'M58 79C37 83 14 70 14 47C14 32 27 24 40 31C30 36 28 50 40 56C51 61 58 67 58 79Z'
    right = 'M70 79C91 83 114 70 114 47C114 32 101 24 88 31C98 36 100 50 88 56C77 61 70 67 70 79Z'
    foot = 'M55 88H73L71 104Q64 115 57 104Z'
    tails = strokes_d([('C', 48, 88, 44, 100, 34, 105, 27, 100), ('C', 80, 88, 84, 100, 94, 105, 101, 100)], 9)
    out = solid(art, petal + left + right + foot + tails, GOLD_M, 6, None)
    hi = lighter(GOLD_M['light'], .35)
    for k, dx, dy, op in PILLOW:          # the soft pillow of light on the middle petal only
        ks = 1 - .3 * (1 - k) / .48 - .08
        out.append(path(petal, art.lin([(0, hi, op), (.55, hi, op * .55), (1, hi, 0)], 0, 0, .3, 1),
                        transform=f'matrix({num(ks)} 0 0 {num(ks)} {num(64 * (1 - ks) + dx)} {num(44 * (1 - ks) + dy)})'))
    band = rrect_d(30, 74, 68, 15, 7.5)
    out += solid(art, band, pal('#ffd060', '#f5a822', '#de8810', '#c8780e', '#8a4e06', '#6e3e04', '#ffe3a0'), 4,
                 lambda k: capsule_d((37.5, 81.5), (90.5, 81.5), 7.5 * k))
    return out


def trident(art):
    items = [('L', 64, 30, 64, 120), ('A', 64, 46, 30, 0, 180), ('L', 34, 46, 34, 30), ('L', 94, 46, 94, 30)]
    d = strokes_d(items, 10)
    for x, y in ((64, 6), (34, 12), (94, 12)):
        d += rpoly_d([(x, y), (x + 12, y + 22), (x - 12, y + 22)], 3)
    d += rrect_d(49, 84, 30, 12, 6)
    return solid(art, d, GOLD_M, 6, lambda k: strokes_d(items, 10 * k))


def name_badge(art):
    """📛: the tulip-shaped name tag of Japanese kindergartens: a tulip flower, three rounded petals on top (the
    middle one highest), the two notches between them running down as soft folds, a white label on the cup."""
    d = ('M14 84L14 52C14 36 18 22 25 12C35 17 42 25 46 36C50 24 56 14 64 7C72 14 78 24 82 36C86 25 93 17 103 12'
         'C110 22 114 36 114 52L114 84Q114 118 64 118Q14 118 14 84Z')
    m = pal('#ff8a8e', '#f2445a', '#d22a44', '#bb2440', '#7e1428', '#661020', '#ffb8c0')
    out = solid(art, d, m, 6, (64, 70, .8), sheen=.3)
    for x0, x1 in ((46, 43), (82, 85)):     # the folds below the notches: soft tone steps, no hairline
        out.append(path(capsule_d((x0, 38), (x1, 56), 4.5), art.lin([(0, m['shade'], .4), (1, m['shade'], 0)])))
    out += emboss(art, rrect_d(28, 60, 72, 38, 10), m, dx=1.5, dy=3, op=.4)
    return out


def beginner(art):
    """🔰 the shoshinsha mark: a chevron-shaped shield, yellow on the left, green on the right."""
    left = rpoly_d([(62, 32), (16, 8), (16, 78), (62, 120)], 7)
    right = rpoly_d([(66, 32), (112, 8), (112, 78), (66, 120)], 7)
    yellow = pal('#ffe36a', '#ffcb22', '#f3a90f', '#d9910c', '#9c6406', '#7a4e04', '#fff2a6')
    return (solid(art, left, yellow, 6, (39, 58, .72), sheen=.3)
            + solid(art, right, GREEN_M, 6, (89, 58, .72), sheen=.25))


def hollow(art):
    return solid(art, ring_d((64, 62), 43, 12), RED_M, 7, lambda k: ring_d((64, 62), 43, 12 * k))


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
    """➰ / ➿: a cursive loop (two loops): the stroke rises, turns over in a round loop, crosses itself and goes on.
    The stroke is drawn in pieces split where it passes under itself, each piece over the one before, so at every
    crossing the later strand lies on top with its own thickness and shadow; one light over all the pieces."""
    def draw(art):
        if two:
            fx = lambda s: (64 + 7.5 * (s - math.pi) - 27 * math.sin(s), 70 - 30 * math.cos(s))  # noqa: E731
            hw, s0, s1, splits = 6.5, -math.pi, 3 * math.pi, (-2.33, 2 * math.pi - 2.33)
        else:
            fx = lambda s: (64 + 12 * s - 36 * math.sin(s), 70 - 33 * math.cos(s))  # noqa: E731
            hw, s0, s1, splits = 7.5, -math.pi, math.pi, (-2.28,)
        bounds = [s0, *splits, s1]
        pieces = []
        for a, b in zip(bounds, bounds[1:]):
            n = max(2, int((b - a) / .09))
            pieces.append([fx(a + (b - a) * i / n) for i in range(n + 1)])
        xs = [x for p in pieces for x, _ in p]
        ys = [y for p in pieces for _, y in p]
        box = (min(xs) - hw, min(ys) - hw, max(xs) + hw, max(ys) + hw)
        out = []
        for p in pieces:
            out += solid(art, band_d(p, hw), SLATE_M, 6, lambda k, p=p: band_d(p, hw * k), box=box)
        return out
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
        t = pen(56, .15)
        d = ring_d((64, 62), 50, 7.5) + text_d(letter, 64, 62, 56, t)
        pd = lambda k: ring_d((64, 62), 50, 7.5 * k) + text_d(letter, 64, 62, 56, t, weight=t * k)  # noqa: E731
        return solid(art, d, SLATE_M, 6, pd)
    return draw


def trade_mark(art):
    """™️: T and M as one clean solid word, its pillow the same letters (no shifted ghost copy)."""
    return text_solid(art, 'TM', 64, 60, 52, pen(52, .17), SLATE_M, 6, max_w=112)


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

# every free-standing symbol fills the square boldly (the keys ❎ ✳️ ✴️ ❇️ ☑️ fit themselves)
for _code in [c for c in DRAW if c not in ('274e', '2733', '2734', '2747', '2611')]:
    DRAW[_code] = (lambda fn: lambda art: auto_fit(fn(art)))(DRAW[_code])
