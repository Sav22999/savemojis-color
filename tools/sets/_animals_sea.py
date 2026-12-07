"""SavEmojis Color — reptiles and sea animals (the frog and the dragon face are in _animals_faces)."""

from sets._animals_kit import *  # noqa: F401,F403
from sets._animals_faces import solid


def teeth(xs, y, s=4, down=True, color=WHITE):
    k = 1 if down else -1
    return [path(f'M{x - s / 2} {y}L{x} {y + s * k}L{x + s / 2} {y}Z', color) for x in xs]


# ---------------------------------------------------------------- reptiles

def crocodile():
    B, S, L = '#5aa84a', '#3d8434', '#c4e08a'
    body = ('M4 72C4 64 12 60 26 60L44 58C56 48 82 46 98 52C110 56 118 64 124 76C112 72 102 76 92 82C72 88 50 86 40 82'
            'L26 82C12 82 4 80 4 72Z')
    out = [rect(54, 76, 10, 20, 5, S), rect(90, 74, 10, 18, 5, S)]
    out += sp(body, B, S)
    out += [rect(46, 78, 11, 20, 5.5, B), rect(80, 78, 11, 18, 5.5, B), ellipse(51, 98, 8, 3.5, B), ellipse(85, 96, 8, 3.5, B)]
    out += [path('M6 74C14 76 30 78 44 78C58 80 74 80 92 78C80 86 58 88 40 84L26 84C14 84 6 80 6 74Z', L)]
    out += teeth((10, 16, 22, 28, 34), 72, 4.5)
    out += [seg(6, 71, 40, 71, 2.6, '#2f6a28')]
    for x in range(56, 112, 9):
        out.append(circle(x, 52 + (x - 56) * .12, 3.4, '#3d8434'))
    out += sc(40, 54, 8, B, S) + eye(40, 54, 3.6, 4.6) + [circle(9, 62, 2.6, '#2f6a28')]
    out += [gloss(66, 54, 12, 3, -8, .45)]
    return out


def turtle():
    G, GS, H, HS, P = '#4f9a4a', '#357a32', '#9ad06a', '#74ae48', '#7cc06a'
    out = solid(lambda c: [ellipse(14, 70, 13, 11, c), rect(12, 64, 20, 14, 7, c), ellipse(36, 92, 9, 12, c),
                           ellipse(96, 92, 9, 12, c), path('M110 80L124 86L110 88Z', c)], H, HS)
    out += sp('M24 82C24 50 44 30 68 30C92 30 114 50 114 82Z', G, GS)
    out += [rect(18, 78, 100, 10, 5, '#a8784a')]
    for pts in ([(50, 40), (68, 36), (86, 40), (80, 56), (56, 56)], [(56, 62), (80, 62), (88, 76), (48, 76)],
                [(32, 76), (36, 60), (48, 62), (42, 76)], [(104, 76), (100, 60), (88, 62), (94, 76)]):
        out.append(path(rounded_polygon(pts, 3), P))
    out += eye(10, 66, 3.6, 4.6) + [band(8, 70, 5, 2.4, 50, 120, '#3d6a28')]
    out += [gloss(46, 42, 10, 4, -30, .45)]
    return out


def lizard():
    B, S, L, D = '#7cc84a', '#58a030', '#c8ec8a', '#4a8a26'
    pts = _cr([(30, 22), (44, 40), (58, 56), (66, 72), (74, 88), (88, 100), (104, 102), (114, 92), (110, 80), (100, 80)], 8)
    W = 26
    w = _lerp([(0, .75), (.06, .8), (.1, .55), (.2, .9), (.32, 1), (.42, .7), (.6, .35), (.85, .18), (1, .1)])
    def at(u, side):
        p, t, n = _frame(pts, u)
        return p[0] + n[0] * side * W / 2 * w(u), p[1] + n[1] * side * W / 2 * w(u)
    out = []
    for u, side, ang in ((.16, 1, -50), (.16, -1, 50), (.4, 1, -30), (.4, -1, 30)):
        p, t, n = _frame(pts, u)
        a = at(u, side * .7)
        k1 = (a[0] + n[0] * side * 14 - t[0] * (6 if u < .3 else -2), a[1] + n[1] * side * 14 - t[1] * (6 if u < .3 else -2))
        k2 = (k1[0] - t[0] * (10 if u < .3 else -10) + n[0] * side * 4, k1[1] - t[1] * (10 if u < .3 else -10) + n[1] * side * 4)
        out += [seg(a[0], a[1], k1[0], k1[1], 7, S), seg(k1[0], k1[1], k2[0], k2[1], 6, S)]
        base = math.degrees(math.atan2(k2[1] - k1[1], k2[0] - k1[0]))
        for d in (-50, -15, 20, 55):
            out.append(seg(k2[0], k2[1], *polar(k2[0], k2[1], 6, base + d), 3, S))
    out += sp(strip_d(pts, W, taper=w), B, S)
    p0, t0, n0 = _frame(pts, 0)
    out += sp(f'M{num(p0[0] - t0[0] * 12)} {num(p0[1] - t0[1] * 12)}' + ''.join(f'L{num(x)} {num(y)}' for x, y in (at(0, 1), at(.04, 1), at(.04, -1), at(0, -1))) + 'Z', B, S)
    out += [circle(p0[0] - t0[0] * 9, p0[1] - t0[1] * 9, 6.5, B)]
    stripe = [at(i / 30, 0) for i in range(4, 22)]
    out += [path(strip_d(stripe, 6, taper=_lerp([(0, .3), (.4, 1), (1, .2)])), L)]
    for u, s in ((.2, .5), (.28, -.5), (.36, .5), (.44, -.4), (.52, .3), (.6, -.2)):
        out.append(circle(*at(u, s), 2.6, D))
    for s in (1, -1):
        e = at(.03, .7 * s)
        out += eye(e[0], e[1], 3.4, 4.2)
    out += [gloss(*at(.25, .5), 6, 2.5, 50, .5)]
    return out


def snake():
    B, S, D = '#6cc04a', '#4a9a2e', '#3f8a28'
    out = solid(lambda c: [ellipse(64, 102, 50, 16, c)], B, S)
    out += solid(lambda c: [ellipse(66, 82, 38, 13, c)], B, S)
    out += solid(lambda c: [ellipse(68, 64, 26, 10, c), seg(84, 62, 84, 40, 14, c), ellipse(70, 30, 20, 14, c)], B, S)
    for x, y in ((40, 102), (64, 106), (88, 102), (48, 82), (72, 84), (60, 64)):
        out.append(path(rounded_polygon([(x - 6, y), (x, y - 4), (x + 6, y), (x, y + 4)], 1.5), D))
    out += [rect(36, 35, 16, 3, 1.5, '#e8403c'), seg(38, 36, 32, 32, 2.6, '#e8403c'), seg(38, 36, 32, 40, 2.6, '#e8403c')]
    out += eye(64, 26, 4, 5.5) + eye(80, 26, 4, 5.5)
    out += [gloss(62, 22, 7, 3.5, -30, .5), gloss(36, 96, 10, 3, -15, .4)]
    return out


def dragon():
    B, S, L, Y, R = '#4cb45a', '#2f8a40', '#f6e27a', '#ff9a3a', '#e0603a'
    pts = _cr([(92, 34), (74, 42), (54, 36), (34, 44), (26, 62), (38, 78), (62, 78), (86, 84), (98, 100), (88, 116), (64, 118), (44, 112)], 8)
    W = 18
    w = _lerp([(0, 1.1), (.1, 1), (.7, .95), (.9, .6), (1, .35)])
    def at(u, side):
        p, t, n = _frame(pts, u)
        return p[0] + n[0] * side * W / 2 * w(u), p[1] + n[1] * side * W / 2 * w(u)
    out = []
    for i in range(3, 30):                                                       # the spines along the back
        u = i / 32
        a, b = at(u - .012, 1), at(u + .012, 1)
        p, t, n = _frame(pts, u)
        tip = (p[0] + n[0] * (W / 2 * w(u) + 7), p[1] + n[1] * (W / 2 * w(u) + 7))
        out.append(path(f'M{num(a[0])} {num(a[1])}L{num(tip[0])} {num(tip[1])}L{num(b[0])} {num(b[1])}Z', Y))
    for u in (.22, .62):                                                         # little legs with claws
        a = at(u, -.6)
        p, t, n = _frame(pts, u)
        k = (a[0] - n[0] * 14 + t[0] * 4, a[1] - n[1] * 14 + t[1] * 4)
        out += [seg(a[0], a[1], k[0], k[1], 6, S)]
        for d in (-40, 0, 40):
            out.append(seg(k[0], k[1], *polar(k[0], k[1], 5, math.degrees(math.atan2(-n[1], -n[0])) + d), 2.4, '#fff0c4'))
    T, t1, n1 = _frame(pts, 1)
    out += [path(rounded_polygon([at(1, 1), (T[0] + t1[0] * 14 + n1[0] * 8, T[1] + t1[1] * 14 + n1[1] * 8), (T[0] + t1[0] * 10, T[1] + t1[1] * 10),
                                  (T[0] + t1[0] * 14 - n1[0] * 8, T[1] + t1[1] * 14 - n1[1] * 8), at(1, -1)], 3), R)]
    out += sp(strip_d(pts, W, taper=w), B, S)
    belly = [at(i / 60, -.5) for i in range(4, 58)]
    out += [path(strip_d(belly, 6, taper=_lerp([(0, .5), (.5, 1), (1, .4)])), L)]
    for i in range(6, 56, 4):
        a, b = at(i / 60, -.2), at(i / 60, -.95)
        out.append(seg(a[0], a[1], b[0], b[1], 1.2, '#d8b84a'))
    # the head, looking right
    hx, hy = 100, 30
    out += [path(strip_d(bezier_pts((hx + 2, hy + 6), (hx - 6, hy + 20), (hx - 20, hy + 30), (hx - 30, hy + 44), 20), 3, taper=lambda u: 1 - .7 * u), Y),
            path(strip_d(bezier_pts((hx + 18, hy + 4), (hx + 26, hy + 18), (hx + 18, hy + 28), (hx + 26, hy + 40), 20), 2.6, taper=lambda u: 1 - .7 * u), Y)]
    out += sp(f'M{hx - 8} {hy - 6}L{hx - 22} {hy - 26}L{hx - 4} {hy - 12}Z', '#fff0c4', '#e0c47e')
    out += sp(f'M{hx} {hy - 8}L{hx - 4} {hy - 30}L{hx + 6} {hy - 10}Z', '#fff0c4', '#e0c47e')
    head = (f'M{hx - 14} {hy}C{hx - 14} {hy - 12} {hx - 4} {hy - 14} {hx + 6} {hy - 12}L{hx + 22} {hy - 6}C{hx + 28} {hy - 4} {hx + 28} {hy + 6} {hx + 22} {hy + 8}'
            f'L{hx + 8} {hy + 12}C{hx - 4} {hy + 16} {hx - 14} {hy + 12} {hx - 14} {hy}Z')
    out += sp(head, B, S)
    out += [path(f'M{hx + 4} {hy + 6}L{hx + 24} {hy + 4}C{hx + 22} {hy + 8} {hx + 14} {hy + 12} {hx + 4} {hy + 10}Z', R),
            path(f'M{hx + 8} {hy + 6}L{hx + 10} {hy + 9}L{hx + 12} {hy + 6}Z', WHITE), path(f'M{hx + 15} {hy + 5.5}L{hx + 17} {hy + 8}L{hx + 19} {hy + 5}Z', WHITE)]
    out += [path(f'M{hx - 16} {hy - 2}L{hx - 26} {hy - 8}L{hx - 22} {hy + 2}L{hx - 28} {hy + 8}L{hx - 16} {hy + 8}Z', R)]
    out += eye(hx + 2, hy - 4, 3, 3.8) + [ellipse(hx + 21, hy - 3, 1.6, 1.2, '#2a5e2a'),
                                          rect(hx - 4, hy - 11, 12, 3, 1.5, S, rotate=(15, hx + 2, hy - 9))]
    out += [gloss(*at(.3, .4), 6, 2.4, -20, .45), gloss(hx - 4, hy - 8, 4, 2, -20, .5)]
    return out


def sauropod():
    """🦕 a long-necked dinosaur walking to the left: the long neck rising to the small head, the heavy body, the long
    tail tapering behind, and thick column legs on round feet with blunt toes."""
    from sets._animals_mammals import fleg, hleg, toenails
    B, S, L = '#4f9fb0', '#357a8c', '#a8dce4'
    tail = strip_d(bezier_pts((102, 62), (120, 70), (124, 92), (127, 108), 20), 16, taper=lambda u: 1 - .88 * u)
    out = [g(fleg(62, 80, 112, 12, S, 'pad') + hleg(92, 78, 112, 12, S, 'pad'), 'translate(0 0)')]
    out += solid(lambda c: [path(smooth_d([(44, 70), (56, 56), (80, 50), (100, 54), (112, 66), (110, 80), (94, 88), (70, 90),
                                           (52, 86)]), c), path(tail, c),
                            path('M44 70C36 52 28 34 22 20L36 13C42 28 52 46 62 58Z', c), ellipse(27, 15, 13, 8, c, rotate=-15),
                            *fleg(50, 80, 113, 13, c, 'pad'), *hleg(100, 78, 113, 13, c, 'pad')], B, S)
    out += toenails(50, 113, 13, '#cdeef2') + toenails(100, 113, 13, '#cdeef2')
    out += [ellipse(78, 84, 22, 4.5, L)]
    for x, y in ((66, 58), (80, 55), (94, 58)):
        out.append(circle(x, y, 3.4, S))
    out += eye(26, 12, 3, 4) + [band(19, 17, 6, 2, 60, 130, '#24606e')]
    out += [gloss(70, 55, 10, 2.6, -6, .4), gloss(24, 9, 4.5, 2, -15, .5)]
    return out


def t_rex():
    B, S, L = '#62b04a', '#44902e', '#c8ec8a'
    out = [path('M70 82L76 114H88L84 82Z', S), rect(68, 108, 22, 7, 3.5, S)]
    out += solid(lambda c: [path('M44 40C58 40 66 50 70 60C80 60 100 66 112 80C118 88 124 100 124 108C112 98 100 96 88 94C80 100 66 100 58 92C48 82 44 66 44 56Z', c),
                            path('M20 18C34 10 54 14 58 26C62 38 56 50 46 52H34C26 52 20 48 18 42C14 34 12 24 20 18Z', c),
                            rect(54, 86, 13, 28, 6.5, c), rect(48, 108, 24, 7, 3.5, c)], B, S)
    out += [path('M18 40C28 42 40 42 52 40C50 48 44 52 36 52H32C26 52 20 48 18 40Z', L)]
    out += [path('M44 60C52 72 60 84 70 90C64 92 56 88 50 80Z', L)]
    out += teeth((22, 28, 34, 40, 46), 40, 4.5)
    out += [seg(58, 66, 50, 74, 4, S), seg(50, 74, 46, 72, 3, S)]
    for x, y in ((70, 64), (84, 66), (98, 72)):
        out.append(circle(x, y - 6, 3.2, '#44902e'))
    out += eye(42, 26, 4, 5.5) + [rect(32, 18, 16, 4, 2, '#3a7a28', rotate=(10, 40, 20)), circle(20, 26, 2.4, '#2f6a1e')]
    out += [gloss(30, 18, 7, 3.5, -20, .5)]
    return out


# ---------------------------------------------------------------- sea

def whale_body(B, S, L):
    body = 'M8 66C8 42 32 30 60 32C88 34 104 52 108 72L122 56C126 62 124 76 116 84C104 98 80 104 56 104C28 104 8 90 8 66Z'
    out = sp(body, B, S)
    out += [path('M10 74C18 92 40 100 64 98C86 96 100 90 108 80C96 84 70 86 48 84C30 82 18 80 10 74Z', L)]
    for y in (86, 92):
        out.append(rect(20, y, 36, 2.5, 1.25, '#ffffff', .55))
    out += [path('M58 82C66 82 74 88 74 96C68 94 62 90 58 82Z', S)]
    return out


def spouting_whale():
    B, S, L = '#4f8fe0', '#2f6ac0', '#c9e4fa'
    out = whale_body(B, S, L)
    out += eye(30, 64, 4.5, 6) + [band(30, 72, 10, 3.4, 40, 140, '#1f4a8a'), ellipse(42, 74, 6, 4, BLUSH, .45)]
    for x, a in ((44, -30), (52, 0), (60, 30)):
        out.append(drop(*polar(52, 24, 14, -90 + a), 7, TEAR, rotate=a))
    out += [rect(48, 14, 8, 18, 4, '#7fcaf5'), gloss(34, 42, 10, 5, -25, .5)]
    return out


def whale():
    B, S, L = '#3a6fc0', '#24509a', '#b4d2f2'
    body = 'M4 60C4 46 22 40 50 42C78 44 100 52 112 62L124 48C126 56 124 70 118 78C108 90 84 96 56 94C24 92 4 78 4 60Z'
    out = sp(body, B, S)
    out += [path('M6 66C14 82 36 90 60 88C84 86 100 80 112 72C96 76 70 78 48 76C28 74 14 72 6 66Z', L)]
    for y in (78, 83):
        out.append(rect(14, y, 40, 2.4, 1.2, '#ffffff', .55))
    out += [path('M50 76C60 76 70 84 72 94C64 92 56 86 50 76Z', S)]
    out += eye(24, 60, 3.6, 4.8) + [gloss(40, 48, 12, 4, -10, .45)]
    return out


def dolphin():
    B, S, L = '#7ab4e0', '#4f8cc0', '#eaf5fc'
    pts = [(x, y) for x, y in bezier_pts((22, 104), (24, 58), (64, 18), (114, 32), 48)]
    W = 40
    w = _lerp([(0, .16), (.22, .5), (.55, 1), (.78, .84), (.87, .5), (.92, .3), (1, .22)])
    def at(u, side):
        p, t, n = _frame(pts, u)
        return p[0] + n[0] * side * W / 2 * w(u), p[1] + n[1] * side * W / 2 * w(u)
    # dorsal fin on the back (the outer side of the arc) and the flukes at the tail
    p, t, n = _frame(pts, .5)
    base0, base1 = at(.44, 1), at(.58, 1)
    tip = (p[0] + n[0] * 36 - t[0] * 14, p[1] + n[1] * 36 - t[1] * 14)
    fin = f'M{num(base0[0])} {num(base0[1])}Q{num(tip[0] + t[0] * 8)} {num(tip[1] + t[1] * 8)} {num(tip[0])} {num(tip[1])}Q{num(base1[0] - n[0] * 2)} {num(base1[1] - n[1] * 2)} {num(base1[0])} {num(base1[1])}Z'
    out = sp(fin, S, '#3a6f9e')
    T, t0, n0 = _frame(pts, 0)
    fl = [(T[0] + t0[0] * 6, T[1] + t0[1] * 6), (T[0] + n0[0] * 18 - t0[0] * 10, T[1] + n0[1] * 18 - t0[1] * 10),
          (T[0] - t0[0] * 3, T[1] - t0[1] * 3), (T[0] - n0[0] * 18 - t0[0] * 10, T[1] - n0[1] * 18 - t0[1] * 10)]
    out += sp(rounded_polygon(fl, 4), S, '#3a6f9e')
    body = strip_d(pts, W, taper=w)
    out += sp(body, B, S)
    tipc = pts[-1]
    out += [circle(tipc[0], tipc[1], W * .13, B)]
    # the pale belly on the inner side
    belly = [at(u, -.55) for u in [i / 40 for i in range(4, 39)]]
    out += [path(strip_d(belly, 9, taper=_lerp([(0, .2), (.4, 1), (.9, .7), (1, .3)])), L)]
    # pectoral fin
    a, b = at(.6, -.9), at(.66, -.9)
    pf = (a[0] - 4, a[1] + 16)
    out += [path(f'M{num(a[0])} {num(a[1])}Q{num(pf[0] - 6)} {num(pf[1] - 4)} {num(pf[0])} {num(pf[1])}Q{num(b[0] + 2)} {num(b[1] + 8)} {num(b[0])} {num(b[1])}Z', S)]
    # eye, smile, blowhole, shine
    e = at(.82, .05)
    m0, m1 = at(.87, -.35), at(.97, -.2)
    out += eye(e[0], e[1], 3.4, 4.4) + [seg(m0[0], m0[1], m1[0], m1[1], 2.2, '#2f5f8a'), circle(*at(.74, .85), 1.8, '#3a6f9e')]
    out += [gloss(*at(.62, .55), 10, 3.5, -40, .5)]
    for x, y, r in ((40, 118, 3), (52, 122, 2.4), (8, 120, 2)):
        out.append(drop(x, y, r * 2, '#7cc8f2'))
    return out


def orca():
    K, KS, W = '#2b2f3a', '#16181f', '#fbfbfb'
    body = 'M6 66C6 48 28 38 56 40C82 42 100 52 110 64L124 50C126 58 124 72 118 80C108 92 84 98 56 96C26 94 6 84 6 66Z'
    out = [path('M56 42C58 24 62 10 70 4C72 20 72 32 76 44Z', KS)]
    out += sp(body, K, KS)
    out += [path('M8 72C18 88 40 94 64 92C80 90 92 84 98 78C84 80 60 80 44 78C28 76 16 74 8 72Z', W)]
    out += [ellipse(38, 56, 10, 5, W, rotate=-10), ellipse(82, 58, 12, 5, '#9aa0ae', rotate=-6)]
    out += [path('M50 80C58 80 66 88 66 96C58 94 52 88 50 80Z', KS)]
    out += eye(26, 60, 3.4, 4.4)[0:1] + [circle(27.5, 58.5, 1.4, WHITE, .9)]
    out += [gloss(42, 46, 10, 3.5, -10, .35)]
    return out


def seal():
    B, S, L = '#9aa3b0', '#78818f', '#d6dce4'
    body = 'M18 62C18 46 28 36 42 36C56 36 62 50 66 64C78 78 98 86 114 88C122 90 122 100 114 102C90 108 60 108 40 100C26 94 18 80 18 62Z'
    out = sp('M108 92C116 82 124 82 126 88C124 94 118 98 110 100Z', B, S)
    out += sp(body, B, S) + sc(40, 44, 24, B, S)
    out += [path('M24 76C36 80 54 92 70 102C56 104 40 100 30 94C24 88 22 82 24 76Z', L)]
    out += [ellipse(54, 102, 14, 5, S, rotate=-15)]
    out += eye(30, 40, 4.5, 6) + eye(50, 40, 4.5, 6)
    out += [ellipse(40, 54, 10, 7, L)] + nose(40, 51, 4, 3) + wsmile(40, 56, 3.6, 2.4)
    out += [seg(32, 55, 14, 50, 2, '#5a6270', .7), seg(32, 58, 14, 62, 2, '#5a6270', .7), seg(48, 55, 66, 50, 2, '#5a6270', .7),
            seg(48, 58, 66, 62, 2, '#5a6270', .7)]
    out += [gloss(30, 28, 8, 4, -30, .5), gloss(80, 84, 10, 3, 20, .35)]
    return out


def fish(B='#5b8def', S='#3a68c8', F='#ffb547', L='#cfe0fb'):
    body = 'M8 64C20 40 44 30 66 32C84 34 96 46 102 56L122 38C126 54 126 74 122 90L102 72C96 84 84 94 66 96C44 98 20 88 8 64Z'
    out = [path('M44 34C52 20 70 16 80 22C74 28 70 32 70 36Z', F), path('M52 92C58 102 70 106 78 104C72 98 70 94 68 90Z', F)]
    out += sp(body, B, S)
    out += [path('M10 66C24 84 46 92 66 90C80 88 92 80 98 72C82 78 60 80 42 76C28 74 18 70 10 66Z', L)]
    out += [band(50, 64, 16, 3.6, -60, 60, S)]
    out += eye(26, 58, 5, 6.5) + [band(14, 66, 6, 2.4, 20, 90, '#24448a')]
    out += [gloss(44, 44, 12, 4, -20, .5)]
    return out


def tropical_fish():
    Y, YS, B, O = '#ffd23f', '#f0a81c', '#3b6fd6', '#ff7a3a'
    out = [path('M44 30C50 14 68 6 82 10C76 18 72 26 72 34Z', O), path('M44 98C50 112 66 118 78 116C72 108 70 102 70 96Z', O),
           path('M96 64L122 44C126 56 126 72 122 84Z', O)]
    out += solid(lambda c: [path('M10 64C20 40 44 26 64 28C84 30 98 46 100 64C98 82 84 98 64 100C44 102 20 88 10 64Z', c)], Y, YS)
    out += [path('M34 38C40 34 46 32 50 32C54 50 54 78 50 96C46 96 40 94 34 90C38 74 38 54 34 38Z', B),
            path('M70 30C76 32 80 34 84 38C88 54 88 74 84 90C80 94 76 96 70 98C74 76 74 52 70 30Z', B)]
    out += eye(24, 58, 4.5, 6) + [band(16, 68, 5, 2.4, 20, 90, '#8a5a10')]
    out += [gloss(52, 40, 4, 8, 10, .4)]
    return out


def blowfish():
    B, S, L = '#f2c46a', '#d29f40', '#fff1d0'
    out = []
    for i in range(14):
        a = i * 360 / 14
        x0, y0 = polar(62, 64, 40, a - 6)
        x1, y1 = polar(62, 64, 52, a)
        x2, y2 = polar(62, 64, 40, a + 6)
        out.append(path(f'M{num(x0)} {num(y0)}L{num(x1)} {num(y1)}L{num(x2)} {num(y2)}Z', '#c9853a'))
    out += [path('M96 64L122 48C124 58 124 70 122 80Z', '#ff9a2e')]
    out += solid(lambda c: [circle(62, 64, 42, c)], B, S)
    out += [ellipse(60, 84, 32, 18, L)]
    for x, y in ((44, 40), (62, 34), (80, 40), (88, 58), (36, 60)):
        out.append(circle(x, y, 2.4, '#b8782a'))
    out += eye(42, 56, 5, 6.5) + eye(66, 56, 5, 6.5)
    out += [ellipse(28, 72, 6, 7, '#e8605e'), ellipse(28, 72, 3, 4, '#a83a3a')]
    out += [ellipse(80, 76, 10, 6, '#ff9a2e', rotate=-30), gloss(42, 34, 10, 5, -30, .5)]
    return out


def shark():
    B, S, L = '#8f9aab', '#6c788c', '#f2f4f7'
    body = 'M4 66C10 50 32 42 56 42C80 42 100 50 110 60L124 42C124 58 124 74 122 92L108 74C96 84 76 90 56 90C30 90 10 80 4 66Z'
    out = [path('M50 44C54 30 62 16 72 10C74 24 74 36 78 46Z', S), path('M70 86L80 102L84 86Z', S)]
    out += sp(body, B, S)
    out += [path('M6 68C14 80 34 86 56 86C76 86 92 80 104 72C86 76 66 76 46 74C28 72 14 70 6 68Z', L)]
    out += [path('M10 70C18 72 28 72 36 70C30 76 18 76 10 70Z', '#5a2a3a')] + teeth((16, 22, 28), 70.5, 3.5)
    for x in (40, 46, 52):
        out.append(rect(x, 56, 2.6, 12, 1.3, S))
    out += eye(22, 56, 3.6, 4.8) + [gloss(52, 48, 12, 3.5, -8, .45)]
    return out


def octopus():
    B, S, L = '#f2785a', '#d05438', '#ffc2ae'
    out = []
    legs = [(36, 70, 18, 104, 10, 96), (50, 76, 40, 112, 30, 112), (64, 78, 64, 116, 56, 116), (78, 76, 88, 112, 98, 112),
            (92, 70, 110, 104, 118, 96)]
    def tent(c):
        r = []
        for x0, y0, x1, y1, x2, y2 in legs:
            r += [seg(x0, y0, x1, y1, 11, c), seg(x1, y1, x2, y2, 9, c)]
        return r
    out += solid(tent, B, S)
    for x0, y0, x1, y1, x2, y2 in legs:
        for t in (.45, .75):
            out.append(circle(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, 2.2, L))
    out += solid(lambda c: [ellipse(64, 50, 38, 38, c), ellipse(64, 70, 34, 14, c)], B, S)
    out += eyes(54, 15, rx=5.5, ry=7.5) + smile(64, 62, 8, 3.6) + [ellipse(40, 66, 6, 4, BLUSH, .45), ellipse(88, 66, 6, 4, BLUSH, .45)]
    for x, y in ((46, 28), (80, 26), (88, 40)):
        out.append(circle(x, y, 3, L))
    out += [gloss(46, 24, 10, 5, -30, .5)]
    return out


def spiral_shell():
    B, S, L, D = '#f6c9a0', '#d9a070', '#fff0e0', '#c97a4a'
    out = sp('M14 108C8 80 18 48 44 28C70 10 104 16 114 44C122 68 108 92 84 100C60 108 40 110 14 108Z', B, S)
    out += [band(78, 62, 30, 7, 100, 330, D), band(80, 60, 18, 6, 140, 420, D), band(80, 58, 7, 5, 200, 470, D)]
    out += [path('M14 108C26 96 40 92 56 96C44 102 30 106 14 108Z', L)]
    out += [gloss(46, 36, 12, 5, -35, .5)]
    return out


def coral():
    C, CS = '#f26a7a', '#c94a5c'
    def br(c):
        r = [seg(64, 118, 64, 70, 14, c), seg(64, 80, 38, 54, 11, c), seg(38, 54, 30, 24, 10, c), seg(38, 56, 16, 46, 9, c),
             seg(64, 76, 92, 50, 11, c), seg(92, 50, 98, 20, 10, c), seg(92, 52, 114, 44, 9, c), seg(64, 72, 64, 30, 10, c),
             seg(64, 44, 52, 26, 8, c), seg(64, 44, 76, 22, 8, c)]
        return r
    out = solid(br, C, CS)
    for x, y in ((30, 24), (16, 46), (98, 20), (114, 44), (52, 26), (76, 22), (64, 30)):
        out.append(circle(x, y, 3, '#ffd0d6'))
    for x, y in ((50, 70), (76, 66), (64, 96)):
        out.append(circle(x, y, 2.2, '#ffd0d6'))
    out += [gloss(58, 60, 2.5, 12, 0, .4)]
    return out


def jellyfish():
    B, S, L = '#c79af2', '#a072d8', '#ead8ff'
    out = []
    for i, x in enumerate((30, 46, 64, 82, 98)):
        pts = [(x + 6 * math.sin(k * 1.3 + i), 66 + k * 9) for k in range(7)]
        color = '#b98ae8' if i % 2 == 0 else '#dcb4f8'
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            out.append(seg(x0, y0, x1, y1, 6 if i % 2 == 0 else 4.5, color))
    out += solid(lambda c: [path('M14 66C14 34 36 14 64 14C92 14 114 34 114 66C104 72 96 66 89 72C82 66 72 72 64 68C56 72 46 66 39 72C32 66 24 72 14 66Z', c)], B, S, 3, 3)
    out += [path('M24 58C26 38 42 24 64 22C50 30 40 44 38 60Z', L, .8)]
    out += eyes(46, 14, rx=4.5, ry=6) + smile(64, 50, 6, 3)
    out += [gloss(40, 30, 10, 5, -30, .55)]
    return out


def crab():
    R, RS, L = '#e8503c', '#bb3424', '#ff9a86'
    out = []
    for s in (1, -1):
        for i, y in enumerate((70, 82, 94)):
            x0 = 64 - 34 * s
            out += [seg(x0, y, x0 - 18 * s, y + 6, 6, RS), seg(x0 - 18 * s, y + 6, x0 - 24 * s, y + 18, 5, RS)]
    claw = 'M30 20C16 22 8 34 12 46C16 54 26 56 34 52L28 44C24 40 26 34 32 34L38 40C42 32 40 22 30 20Z'
    out += [seg(36, 60, 26, 46, 8, R), seg(92, 60, 102, 46, 8, R)]
    out += sp(claw, R, RS) + [g(sp(claw, R, RS), 'matrix(-1 0 0 1 128 0)')]
    out += [seg(54, 56, 50, 40, 4, R), seg(74, 56, 78, 40, 4, R)]
    out += solid(lambda c: [ellipse(64, 76, 36, 26, c)], R, RS)
    out += [circle(50, 38, 7, WHITE), circle(78, 38, 7, WHITE)] + eye(50, 38, 4, 5) + eye(78, 38, 4, 5)
    out += smile(64, 80, 9, 3.6) + [ellipse(44, 84, 6, 4, '#ff9aa8', .5), ellipse(84, 84, 6, 4, '#ff9aa8', .5)]
    out += [gloss(48, 62, 10, 4.5, -25, .5), gloss(20, 28, 4, 2.5, -30, .5)]
    return out


def lobster():
    R, RS = '#d63a2a', '#a8261a'
    out = [seg(56, 30, 40, 4, 2.4, RS), seg(72, 30, 88, 4, 2.4, RS)]
    for s in (1, -1):
        for y in (52, 62, 72):
            out.append(seg(64 - 12 * s, y, 64 - 28 * s, y + 8, 4, RS))
    claw = 'M44 46C36 40 22 40 14 30C10 22 14 12 22 12C30 12 32 20 28 24C26 28 30 30 34 26C40 22 44 28 40 32C46 34 50 40 48 46Z'
    out += sp(claw, R, RS) + [g(sp(claw, R, RS), 'matrix(-1 0 0 1 128 0)')]
    out += solid(lambda c: [ellipse(64, 44, 15, 18, c)] + [ellipse(64, 68 + i * 11, 13 - i, 7, c) for i in range(4)] +
                 [path('M64 106L46 120C52 124 58 122 64 118C70 122 76 124 82 120Z', c)], R, RS)
    for i in range(4):
        out.append(rect(54 + i, 70 + i * 11, 20 - 2 * i, 2, 1, '#ff8a76', .6))
    out += eye(58, 34, 3, 4) + eye(70, 34, 3, 4)
    out += [gloss(58, 40, 4, 7, 10, .45), gloss(22, 18, 4, 2.5, -30, .5)]
    return out


def shrimp():
    O, OS, L = '#ff8a5a', '#e0663a', '#ffc6a8'
    cx, cy, R = 66, 62, 34
    pts = [polar(cx, cy, R, a) for a in range(196, 470, 6)]
    W = 34
    w = _lerp([(0, .9), (.22, 1), (.5, .72), (.8, .46), (1, .32)])
    def at(u, side):
        p, t, n = _frame(pts, u)
        return p[0] + n[0] * side * W / 2 * w(u), p[1] + n[1] * side * W / 2 * w(u)
    out = []
    # antennae sweeping back over the body, and the legs on the inner side
    h0 = at(0, 0)
    for k, (c1, c2, e) in enumerate((((10, 10), (40, -6), (96, 6)), ((14, 18), (50, 2), (110, 22)))):
        out.append(path(strip_d(bezier_pts(h0, c1, c2, e, 30), 2.4, taper=lambda u: 1 - .6 * u), OS))
    for u in (.08, .16, .24, .34, .44, .54, .64):
        a = at(u, -.8)
        p, t, n = _frame(pts, u)
        end = (a[0] - n[0] * 12 - t[0] * 4, a[1] - n[1] * 12 - t[1] * 4)
        out.append(seg(a[0], a[1], end[0], end[1], 3, OS))
    # the tail fan
    T, t1, n1 = _frame(pts, 1)
    for ang in (-34, 0, 34):
        a = math.radians(ang)
        dx, dy = t1[0] * math.cos(a) - t1[1] * math.sin(a), t1[0] * math.sin(a) + t1[1] * math.cos(a)
        out += sp(rounded_polygon([(T[0] - n1[0] * 4, T[1] - n1[1] * 4), (T[0] + dx * 22 - dy * 6, T[1] + dy * 22 + dx * 6),
                                   (T[0] + dx * 24 + dy * 6, T[1] + dy * 24 - dx * 6), (T[0] + n1[0] * 4, T[1] + n1[1] * 4)], 4), O, OS)
    out += sp(strip_d(pts, W, taper=w), O, OS)
    # rostrum spike and the carapace
    p0, t0, n0 = _frame(pts, 0)
    out += [path(rounded_polygon([at(0, .6), (p0[0] - t0[0] * 16 + n0[0] * 6, p0[1] - t0[1] * 16 + n0[1] * 6), at(0, -.1)], 1.5), O)]
    out += [circle(*at(0, 0), W * w(0) / 2, O)]
    car = [at(u / 20, .95) for u in range(0, 7)] + [at(u / 20, -.95) for u in range(6, -1, -1)]
    out += [path(smooth_d(car), '#ff9d72')]
    # the shell bands
    for u in (.34, .45, .56, .67, .78, .89):
        a, b = at(u, 1), at(u, -1)
        out.append(seg(a[0], a[1], b[0], b[1], 2.2, OS))
        a2, b2 = at(u - .04, .9), at(u - .04, .1)
        out.append(seg(a2[0], a2[1], b2[0], b2[1], 2.6, L, .8))
    e = at(.03, .45)
    out += [circle(e[0] + 1, e[1] + 1, 5.5, OS), circle(e[0], e[1], 5, '#2f2a26'), circle(e[0] + 1.6, e[1] - 1.8, 1.7, WHITE)]
    out += [gloss(*at(.3, .5), 8, 3, 30, .5)]
    return out


def squid():
    B, S, L = '#f4a08a', '#d8786a', '#ffd6c8'
    out = []
    legs = [(46, 76, 34, 112), (56, 80, 52, 118), (64, 80, 64, 120), (72, 80, 76, 118), (82, 76, 94, 112)]
    out += solid(lambda c: [seg(x0, y0, x1, y1, 7, c) for x0, y0, x1, y1 in legs] +
                 [seg(50, 78, 18, 100, 5, c), seg(78, 78, 110, 100, 5, c), ellipse(16, 102, 6, 4, c), ellipse(112, 102, 6, 4, c)], B, S)
    out += solid(lambda c: [path('M64 4C80 18 88 40 88 60C88 72 78 82 64 82C50 82 40 72 40 60C40 40 48 18 64 4Z', c),
                            path('M48 20L26 42L44 46Z', c), path('M80 20L102 42L84 46Z', c)], B, S)
    out += eyes(64, 11, rx=4.5, ry=6) + smile(64, 70, 5, 2.8)
    for x, y in ((56, 30), (70, 40), (60, 48)):
        out.append(circle(x, y, 2.4, L))
    out += [gloss(56, 24, 4, 9, 15, .5)]
    return out


def oyster():
    T, TS, B, BS, P = '#9a8f86', '#776c64', '#c4b8ad', '#a0948a', '#f4e8ec'
    out = solid(lambda c: [path('M14 50C20 24 44 12 64 12C84 12 108 24 114 50C100 44 82 42 64 42C46 42 28 44 14 50Z', c)], T, TS)
    for x in (34, 50, 64, 78, 94):
        out.append(path(f'M64 40L{x - 3} 20L{x + 3} 20Z', '#b0a59c', .6))
    out += solid(lambda c: [path('M10 74C10 62 30 54 64 54C98 54 118 62 118 74C118 100 94 116 64 116C34 116 10 100 10 74Z', c)], B, BS)
    out += [ellipse(64, 72, 46, 14, '#f2ccd2')]
    out += sc(64, 68, 13, P, '#cdb8c2') + [circle(59, 63, 4, WHITE, .85)]
    out += [band(64, 74, 46, 3, 30, 150, '#a0948a', .6), gloss(40, 26, 10, 4, -15, .4)]
    return out


def sea():
    return {
        '1f40a': crocodile(), '1f422': turtle(), '1f98e': lizard(), '1f40d': snake(), '1f409': dragon(), '1f995': sauropod(),
        '1f996': t_rex(), '1f433': spouting_whale(), '1f40b': whale(), '1f42c': dolphin(), '1facd': orca(), '1f9ad': seal(),
        '1f41f': fish(), '1f420': tropical_fish(), '1f421': blowfish(), '1f988': shark(), '1f419': octopus(),
        '1f41a': spiral_shell(), '1fab8': coral(), '1fabc': jellyfish(), '1f980': crab(), '1f99e': lobster(),
        '1f990': shrimp(), '1f991': squid(), '1f9aa': oyster(),
    }
def _cr(pts, n=10):
    """Catmull-Rom points through pts."""
    out = []
    for i in range(len(pts) - 1):
        p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, len(pts) - 1)]
        for k in range(n):
            u = k / n
            out.append(tuple(.5 * (2 * p1[j] + (-p0[j] + p2[j]) * u + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * u * u
                                   + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * u ** 3) for j in (0, 1)))
    return out + [pts[-1]]


def _lerp(table):
    """A function of u (0..1) through the (u, value) pairs."""
    def f(u):
        for (u0, v0), (u1, v1) in zip(table, table[1:]):
            if u <= u1:
                return v0 + (v1 - v0) * (u - u0) / ((u1 - u0) or 1)
        return table[-1][1]
    return f


def _frame(pts, u):
    """Point, unit tangent and unit normal (left of travel) at u along the polyline."""
    i = min(int(u * (len(pts) - 1)), len(pts) - 2)
    (x0, y0), (x1, y1) = pts[i], pts[i + 1]
    k = u * (len(pts) - 1) - i
    L = math.hypot(x1 - x0, y1 - y0) or 1
    tx, ty = (x1 - x0) / L, (y1 - y0) / L
    return (x0 + (x1 - x0) * k, y0 + (y1 - y0) * k), (tx, ty), (ty, -tx)


