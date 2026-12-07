"""SavEmojis Color — bugs, spiders, worms and microbes."""

from sets._animals_kit import *  # noqa: F401,F403
from sets._animals_faces import solid

WINGS = '#d8eefc'


def snail():
    B, S, Sh, ShS, D = '#cfe08e', '#a8bc62', '#e8904a', '#c26a2a', '#a8521e'
    out = sp('M6 104C6 96 14 92 26 92H96C112 92 122 98 122 106C122 112 116 114 108 114H18C10 114 6 110 6 104Z', B, S)
    out += solid(lambda c: [path('M20 96C14 84 18 74 26 70L30 50L36 52L34 70C38 76 38 88 34 96Z', c), circle(30, 46, 5, c),
                            path('M30 72L18 52L24 50L34 68Z', c), circle(18, 48, 5, c)], B, S)
    out += eye(30, 46, 3, 3.8) + eye(18, 48, 3, 3.8) + smile(24, 82, 5, 2.6)
    out += sc(78, 62, 34, Sh, ShS)
    out += [band(80, 62, 22, 6, 100, 340, D), band(82, 60, 12, 5.5, 140, 420, D), circle(82, 60, 4, D)]
    out += [gloss(62, 40, 10, 5, -35, .5)]
    return out


def butterfly(W='#8a6cf0', WS='#6248c8', spot='#ff9ac8', edge=None, dots=None):
    upper = 'M60 56C50 30 32 12 14 14C4 16 4 32 10 44C16 56 34 62 58 62Z'
    lower = 'M60 66C40 66 22 74 20 90C18 106 32 112 44 104C54 96 60 82 62 70Z'
    out = []
    for d in (upper, lower):
        out += sp(d, W, WS) + [g(sp(d, W, WS), 'matrix(-1 0 0 1 128 0)')]
    if edge:
        out += edge
    else:
        for x, y, r in ((28, 34, 8), (36, 88, 6)):
            out += [circle(x, y, r, spot), circle(128 - x, y, r, spot)]
    if dots:
        out += dots
    out += [seg(60, 30, 50, 12, 2.6, '#3a2f4a'), seg(68, 30, 78, 12, 2.6, '#3a2f4a'), circle(50, 12, 3.4, '#3a2f4a'), circle(78, 12, 3.4, '#3a2f4a')]
    out += [rect(58, 30, 12, 66, 6, '#3a2f4a'), circle(64, 32, 7, '#3a2f4a'), gloss(22, 22, 7, 3.5, -40, .5)]
    return out


def monarch():
    K = '#2a2430'
    edge = []
    for x, y in ((12, 22), (8, 34), (14, 46), (22, 18), (26, 92), (22, 100), (34, 106)):
        edge += [circle(x, y, 2.4, WHITE), circle(128 - x, y, 2.4, WHITE)]
    veins = []
    for s in (1, -1):
        def X(v):
            return 64 - (64 - v) * s
        veins += [seg(X(58), 58, X(20), 24, 3, K), seg(X(56), 60, X(26), 50, 3, K), seg(X(58), 70, X(32), 96, 3, K)]
    return butterfly('#ff8a1c', '#d8640a', edge=veins + edge)


def caterpillar():
    G, GS, L = '#7cc84a', '#58a030', '#c8ec8a'
    segs = [(98, 74, 14), (82, 80, 15), (64, 82, 15), (46, 80, 15)]
    out = []
    for x, y, r in segs:
        out += [rect(x - 4, y + r - 4, 4, 10, 2, '#4a8a26'), rect(x + 2, y + r - 4, 4, 10, 2, '#4a8a26')]
    out += solid(lambda c: [circle(x, y, r, c) for x, y, r in segs] + [circle(26, 62, 20, c)], G, GS)
    for x, y, r in segs:
        out.append(circle(x, y - r * .4, 3.5, '#ffd23f'))
    out += [seg(20, 44, 12, 26, 3, '#4a8a26'), seg(32, 44, 38, 26, 3, '#4a8a26'), circle(12, 26, 4, '#ff7a3a'), circle(38, 26, 4, '#ff7a3a')]
    out += eye(19, 60, 3.6, 4.8) + eye(33, 60, 3.6, 4.8) + smile(26, 66, 6, 2.6)
    out += [gloss(20, 50, 6, 3, -30, .5)]
    return out


def ant():
    R, RS = '#b8442a', '#8a2e1a'
    out = []
    for x0, x1, x2 in ((50, 38, 30), (60, 60, 58), (70, 84, 96)):
        out += [seg(x0, 70, x1, 86, 4, RS), seg(x1, 86, x2, 100, 3.6, RS)]
    out += [seg(28, 52, 18, 30, 3, RS), seg(18, 30, 8, 26, 3, RS), seg(34, 50, 36, 28, 3, RS), seg(36, 28, 46, 22, 3, RS)]
    out += solid(lambda c: [circle(30, 60, 14, c), ellipse(58, 66, 14, 10, c), ellipse(92, 64, 24, 18, c)], R, RS)
    out += eye(26, 58, 3.4, 4.4) + [gloss(86, 56, 8, 4, -20, .5), gloss(28, 52, 4, 2.5, -30, .5)]
    return out


def honeybee():
    Y, YS, K = '#ffd23f', '#f0a81c', '#2f2a26'
    out = []
    for x0, x1 in ((54, 50), (66, 70), (84, 92)):                                   # legs
        out += [seg(x0, 92, x1, 106, 3.4, K), seg(x1, 106, x1 + 4, 110, 3, K)]
    out += solid(lambda c: [ellipse(52, 32, 18, 26, c, rotate=-28), ellipse(82, 34, 15, 22, c, rotate=22)], '#eaf7ff', '#a9d4f0')
    out += [path('M56 52C52 40 48 26 42 14', 'none')]
    for (cx, cy, rot, ln) in ((52, 32, -28, 20), (82, 34, 22, 16)):
        out.append(path(f'M{cx} {cy + 18}L{cx} {cy - ln + 18}', 'none'))
        out.append(rect(cx - 1, cy - ln + 22, 2, ln, 1, '#a9d4f0', rotate=(rot, cx, cy)))
    out += [path('M106 70L126 76L106 84Z', K)]
    out += solid(lambda c: [ellipse(72, 76, 38, 26, c)], Y, YS)
    for x in (60, 76, 92):
        k = 1 - ((x - 72) / 38) ** 2
        h = 26 * math.sqrt(k) * .95
        out.append(path(f'M{x - 4} {num(76 - h)}C{x + 2} {num(76 - h * .5)} {x + 2} {num(76 + h * .5)} {x - 4} {num(76 + h)}H{x + 4}'
                        f'C{x + 10} {num(76 + h * .5)} {x + 10} {num(76 - h * .5)} {x + 4} {num(76 - h)}Z', K))
    out += solid(lambda c: [circle(32, 70, 19, c)], Y, YS)
    out += [path('M26 54C22 44 18 38 12 34', 'none'), seg(26, 53, 16, 34, 3, K), seg(36, 52, 40, 32, 3, K), circle(16, 34, 3.8, K), circle(40, 32, 3.8, K)]
    out += eye(25, 68, 3.8, 5) + eye(39, 68, 3.8, 5) + smile(32, 74, 6, 2.6) + [ellipse(20, 77, 3.5, 2.2, '#ff8a7a', .55), ellipse(44, 77, 3.5, 2.2, '#ff8a7a', .55)]
    out += [gloss(64, 58, 10, 4, -15, .5), gloss(46, 20, 5, 9, -30, .6), gloss(24, 58, 5, 2.5, -30, .5)]
    return [p for p in out if 'fill="none"' not in p]


def beetle_shape(B, S, head, spots=(), line='#000', legs='#2f2a26'):
    out = []
    for y, s in ((58, -1), (74, 0), (90, 1)):
        out += [seg(40, y, 18, y + 10 * s - 6, 4.5, legs), seg(88, y, 110, y + 10 * s - 6, 4.5, legs)]
    out += [seg(54, 28, 42, 10, 3.4, legs), seg(74, 28, 86, 10, 3.4, legs)]
    out += solid(lambda c: [ellipse(64, 34, 18, 14, c)], head, '#14121a')
    out += solid(lambda c: [ellipse(64, 76, 40, 44, c)], B, S)
    out += [rect(62.5, 40, 3, 78, 1.5, line, .55)]
    out += list(spots)
    out += [gloss(46, 52, 10, 6, -30, .5)]
    return out


def beetle():
    return beetle_shape('#2f9a8a', '#1f7466', '#1f3a40', [ellipse(44, 80, 6, 18, '#5cc8b4', .6), ellipse(84, 80, 6, 18, '#5cc8b4', .6)], '#123a36')


def lady_beetle():
    K = '#2a2430'
    spots = [circle(x, y, r, K) for x, y, r in ((44, 60, 7), (84, 60, 7), (40, 88, 6), (88, 88, 6), (64, 100, 6))]
    out = beetle_shape('#e8403c', '#bb2a28', K, spots, K)
    out += [circle(56, 32, 3, WHITE), circle(72, 32, 3, WHITE)]
    return out


def cricket():
    """🦗 a cricket from the side, facing left: the long body under folded wings, the long antennae, the front and
    middle legs bent under it, and the big jumping hind leg: a thick femur rising to the knee, the thin spiny tibia
    folded back down to the foot."""
    G, GS, L = '#7cc84a', '#58a030', '#c8ec8a'
    femur = strip_d(bezier_pts((78, 74), (90, 62), (100, 50), (110, 40), 18), 11, taper=lambda u: 1 - .62 * u)
    out = [seg(30, 60, 4, 30, 2.4, GS), seg(34, 58, 30, 18, 2.4, GS)]
    out += [seg(48, 76, 42, 90, 3.2, GS), seg(42, 90, 46, 102, 2.8, GS), seg(62, 78, 60, 92, 3.2, GS), seg(60, 92, 66, 102, 2.8, GS)]
    out += solid(lambda c: [ellipse(72, 70, 40, 15, c, rotate=-6), circle(34, 66, 14, c)], G, GS)
    out += [path('M48 60C68 52 96 54 116 64C96 68 70 70 50 68Z', '#5aa838')]
    out += solid(lambda c: [seg(44, 76, 36, 90, 3.6, c), seg(36, 90, 40, 104, 3.2, c), ellipse(38, 105, 4, 2, c),
                            seg(58, 80, 54, 94, 3.6, c), seg(54, 94, 60, 104, 3.2, c), ellipse(58, 105, 4, 2, c)], G, GS, 1.5, 1.5)
    out += solid(lambda c: [path(femur, c), seg(110, 40, 104, 96, 3.6, c), seg(104, 96, 96, 104, 3, c), ellipse(94, 105, 4.5, 2, c)],
                 G, GS, 2, 2.5)
    out += [path(strip_d(bezier_pts((82, 70), (92, 60), (100, 50), (108, 42), 12), 3, taper=lambda u: 1 - .5 * u), L, .7)]
    for y in (54, 64, 74, 84):                                                      # the spines of the tibia
        x = 110 - (y - 40) * 6 / 56
        out.append(seg(x, y, x + 4, y + 3, 1.6, GS))
    out += eye(30, 62, 3.6, 4.8) + [gloss(66, 60, 10, 3, -8, .45)]
    return out


def cockroach():
    B, S = '#8a4a24', '#683214'
    out = beetle_shape(B, S, '#4a2a16', [], '#4a2a16', '#5a3418')
    out += [seg(54, 26, 26, 4, 2.4, '#5a3418'), seg(74, 26, 102, 4, 2.4, '#5a3418')]
    out += [path('M64 40C48 44 30 60 28 84C40 70 52 60 64 56C76 60 88 70 100 84C98 60 80 44 64 40Z', '#a86234', .7)]
    return out


def spider():
    K, KS = '#3a3442', '#211d28'
    out = []
    for s in (1, -1):
        for y0, x1, y1, x2, y2 in ((56, 26, 40, 12, 58), (64, 22, 56, 6, 76), (72, 24, 76, 10, 98), (80, 32, 94, 22, 116)):
            X = lambda v: 64 - (64 - v) * s
            out += [seg(X(54), y0, X(x1), y1, 5, KS), seg(X(x1), y1, X(x2), y2, 4.5, KS)]
    out += solid(lambda c: [ellipse(64, 84, 22, 24, c), circle(64, 54, 16, c)], K, KS)
    out += eye(58, 52, 3.6, 4.8) + eye(70, 52, 3.6, 4.8)
    out += [path(rounded_polygon([(56, 80), (72, 80), (64, 96)], 3), '#e8403c')]
    out += [gloss(56, 44, 5, 3, -30, .45), gloss(54, 70, 6, 4, -30, .35)]
    return out


def spider_web():
    C = '#7f8a9c'
    out = []
    cx, cy = 64, 64
    angles = [i * 45 + 22.5 for i in range(8)]
    for a in angles:
        out.append(seg(cx, cy, *polar(cx, cy, 58, a), 2.6, C))
    for r in (14, 28, 42, 56):
        pts = [polar(cx, cy, r, a) for a in angles]
        for p0, p1 in zip(pts, pts[1:] + pts[:1]):
            mid = polar(cx, cy, r * .86, (math.degrees(math.atan2(p0[1] - cy, p0[0] - cx)) + 22.5))
            out += [seg(*p0, *mid, 2.4, C), seg(*mid, *p1, 2.4, C)]
    out += [circle(cx, cy, 3.5, C)]
    return out


def scorpion():
    """🦂 a scorpion from the side, walking to the left: the flat segmented body, four legs a side, the big pincers
    held forwards, and the tail arching up and over the back, segment after segment, the sting at its tip pointing
    forwards and down."""
    B, S, D = '#d8853c', '#a85e1e', '#5a3418'
    far = '#b8692a'
    out = []
    for x, k in ((40, -1), (52, -.4), (64, .3), (76, 1)):                          # the legs on the far side
        out += [seg(x + 4, 90, x + 4 + 7 * k, 98, 3.4, far), seg(x + 4 + 7 * k, 98, x + 6 + 12 * k, 108, 3, far)]
    out += [seg(30, 84, 22, 70, 5.5, far), seg(22, 70, 18, 58, 5, far)]            # the far arm and pincer
    out += [g([path('M20 60C10 58 4 50 6 42C12 46 16 46 20 44C20 40 24 36 30 38C30 46 28 56 20 60Z', far)], 'translate(4 -2)')]
    tail = [(84, 82), (92, 74), (98, 64), (100, 52), (97, 41), (90, 33), (80, 29)]
    out += solid(lambda c: [ellipse(60, 86, 27, 10, c), ellipse(32, 86, 12, 9, c)]
                 + [circle(x, y, 7.4 - i * .5, c) for i, (x, y) in enumerate(tail)]
                 + [path('M76 22C68 22 64 28 64 34C66 32 70 34 72 38C80 38 84 32 82 26Z', c)], B, S)
    out += [path('M66 34C62 38 60 42 60 46C63 43 66 40 70 38Z', D)]               # the sting
    for x in (50, 60, 70, 80):
        out.append(band(x - 8, 86, 9, 1.8, -50, 50, S))
    for i, (x, y) in enumerate(tail):
        out.append(circle(x - 2, y - 2.5, 1.8, WHITE, .4))
    for x, k in ((38, -1), (50, -.4), (62, .3), (74, 1)):                          # the legs on our side
        out += solid(lambda c, x=x, k=k: [seg(x, 92, x + 7 * k - 2, 100, 3.8, c), seg(x + 7 * k - 2, 100, x + 12 * k - 2, 112, 3.2, c)],
                     B, S, 1.5, 1.5)
    out += solid(lambda c: [seg(26, 88, 18, 76, 6, c), seg(18, 76, 12, 64, 5.5, c),
                            path('M14 66C4 64 -2 56 0 48C6 52 10 52 14 50C14 46 18 42 24 44C24 52 22 62 14 66Z', c)], B, S, 2, 2.5)
    out += eye(30, 80, 2.2, 2.8) + eye(35, 79, 2, 2.6)
    out += [gloss(52, 81, 9, 2.4, -4, .45), gloss(10, 52, 3, 1.6, -40, .5)]
    return out


def mosquito():
    B, S = '#6a5a52', '#4a3c36'
    out = solid(lambda c: [ellipse(78, 40, 24, 9, c, rotate=-35), ellipse(88, 54, 22, 8, c, rotate=-10)], WINGS, '#a9c8e0')
    for x0, x1, y1, x2, y2 in ((52, 36, 84, 22, 112), (60, 62, 88, 58, 116), (68, 92, 84, 112, 110)):
        out += [seg(x0, 66, x1, y1, 2.6, S), seg(x1, y1, x2, y2, 2.4, S)]
    out += solid(lambda c: [ellipse(86, 70, 26, 7, c, rotate=20), ellipse(56, 62, 10, 8, c), circle(38, 54, 9, c)], B, S)
    for x in (80, 88, 96):
        out.append(rect(x, 64 + (x - 80) * .35, 2.4, 12, 1.2, '#d8c8b8', rotate=(20, x, 70)))
    out += [seg(32, 58, 6, 78, 2.4, S), seg(36, 46, 30, 36, 2, S), seg(40, 46, 44, 36, 2, S)]
    out += [circle(36, 52, 4.5, '#e8403c'), circle(37.5, 50.5, 1.5, WHITE, .9)]
    return out


def fly():
    K, KS = '#3a3f4a', '#22262e'
    out = solid(lambda c: [ellipse(42, 40, 24, 13, c, rotate=-50), ellipse(86, 40, 24, 13, c, rotate=50)], WINGS, '#a9c8e0')
    out += [rect(32, 36, 22, 2, 1, '#a9c8e0', rotate=(-50, 43, 37)), rect(74, 36, 22, 2, 1, '#a9c8e0', rotate=(50, 85, 37))]
    for s in (1, -1):
        X = lambda v: 64 - (64 - v) * s
        for y, x1, y1, x2, y2 in ((66, 40, 72, 30, 90), (76, 42, 86, 36, 104), (86, 48, 100, 46, 114)):
            out += [seg(X(56), y, X(x1), y1, 3.4, KS), seg(X(x1), y1, X(x2), y2, 3, KS)]
    out += solid(lambda c: [ellipse(64, 84, 16, 22, c), circle(64, 60, 15, c)], K, KS)
    out += [circle(54, 56, 9, '#c8302a'), circle(74, 56, 9, '#c8302a'), circle(51, 52, 3, WHITE, .7), circle(71, 52, 3, WHITE, .7)]
    for y in (82, 92):
        out.append(rect(52, y, 24, 2.6, 1.3, '#5a606e'))
    out += [gloss(32, 30, 6, 3, -50, .6)]
    return out


def worm():
    P, PS, L = '#f59ab0', '#d87090', '#ffc8d6'
    pts = [(104, 100), (90, 104), (76, 98), (66, 86), (60, 72), (52, 60), (40, 54), (28, 54)]
    out = solid(lambda c: [seg(*p0, *p1, 16, c) for p0, p1 in zip(pts, pts[1:])] + [circle(24, 52, 12, c)], P, PS)
    for x, y in pts[1:6]:
        out.append(ellipse(x, y, 5, 2, PS, .7, rotate=40))
    out += eye(18, 48, 3, 4) + eye(28, 48, 3, 4) + smile(23, 54, 4, 2.4) + [gloss(20, 42, 4, 2.4, -30, .5)]
    return out


def microbe():
    G, GS, N = '#6cc04a', '#4a9a2e', '#3f8a28'
    out = []
    for i in range(12):
        a = i * 30
        x0, y0 = polar(64, 64, 40, a)
        x1, y1 = polar(64, 64, 54, a + 8)
        out += [seg(x0, y0, x1, y1, 3.6, GS), circle(x1, y1, 4, GS)]
    blob = 'M64 22C84 20 104 34 104 58C106 84 90 106 64 106C40 106 22 90 24 64C26 40 42 24 64 22Z'
    out += sp(blob, G, GS)
    out += [circle(52, 72, 12, '#a6e08a'), circle(52, 72, 6, N), circle(80, 50, 7, '#a6e08a'), circle(82, 82, 5, '#a6e08a'),
            circle(70, 96, 3.5, '#a6e08a')]
    out += [gloss(46, 38, 10, 5, -35, .5)]
    return out


def bugs():
    return {
        '1f40c': snail(), '1f98b': butterfly(), '1facc': monarch(), '1f41b': caterpillar(), '1f41c': ant(),
        '1f41d': honeybee(), '1fab2': beetle(), '1f41e': lady_beetle(), '1f997': cricket(), '1fab3': cockroach(),
        '1f577': spider(), '1f578': spider_web(), '1f982': scorpion(), '1f99f': mosquito(), '1fab0': fly(),
        '1fab1': worm(), '1f9a0': microbe(),
    }
