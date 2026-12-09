"""SavEmojis Color 3D (style B) — objects: science (⚗️ 🧪 🧫 🧬 🔬 🔭 📡) and medical (💉 🩸 💊 🩹 🩼 🩺 🩻).

Glass is pale and clear: a faint tint, a bright edge on the shade side, one clean reflection; the liquid inside
carries the colour."""

from sets3d._objects_k import *  # noqa: F401,F403
from sets3d._objects_office import tube_x
from sets3d._objects_tools import STEELB


def clear_glass(art, pts):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return [path(poly_d(pts), art.rad([(0, '#ffffff', .25), (.7, '#e2f4ff', .35), (1, '#9fd2f0', .7)], .4, .35, .75)),
            glass(art, pts, '#d8f2ff', hl=.55, dots=1, edge=.45)]


def alembic(art):
    out = [shadow(art, 52, 118, 40, 5, .25)]
    # the burner stand, the round glass body with its purple liquid, the head and the long beak going down right
    out.append(path(poly_d([(28, 104), (76, 104), (82, 116), (22, 116)]), lg(art, [(0, '#5a606a'), (1, '#1e2228')], (0, 104), (0, 116))))
    for x0, x1 in ((32, 26), (72, 78)):
        out.append(path(poly_d(strip_pts([(x0, 86), (x1, 106)], 3)), '#3a3f48'))
    out.append(path(poly_d(strip_pts([(24, 88), (80, 88)], 3)), '#3a3f48'))
    beak = [(56, 22), (80, 22), (102, 40), (116, 66)]
    out += pipe(art, beak, 6, M('#7abce0', '#e8f6ff'), w1=4, hi=.6, lo=.45)
    body = circle_pts(52, 70, 30, 48)
    neck = [(44, 44), (44, 20), (60, 20), (60, 44)]
    liquid = clip(circle_pts(52, 70, 29, 48), [(0, 66), (128, 66), (128, 128), (0, 128)])
    out.append(path(poly_d(liquid), lg(art, [(0, '#c08aff'), (.5, '#8a4ae8'), (1, '#5a20b8')], (22, 66), (82, 100))))
    out.append(ellipse(52, 66, 28.6, 4, lg(art, [(0, '#e0c8ff'), (1, '#a870f0')], (24, 62), (80, 70))))
    for x, y, r in ((44, 82, 2.6), (58, 76, 2), (52, 90, 1.6)):
        out.append(circle(x, y, r, '#ffffff', .6))
    out += clear_glass(art, body)
    out += clear_glass(art, neck)
    out.append(path(ring_d(52, 20, 10, 7, .3), '#bfe0f0'))
    out.append(rect(46, 18, 12, 6, 3, lg(art, [(0, '#c8a070'), (1, '#7a5a30')], (0, 18), (0, 24))))
    return out


def test_tube(art):
    g = []
    w = 12
    tube = [(-w, -52), (w, -52), (w, 40)] + ellipse_pts(0, 40, w, w, 12, a0=0, a1=180)[1:-1] + [(-w, 40)]
    liq = [(-w + 1, -4), (w - 1, -4), (w - 1, 40)] + ellipse_pts(0, 40, w - 1, w - 1, 12, a0=0, a1=180)[1:-1] + [(-w + 1, 40)]
    g.append(path(poly_d(liq), tube_x(art, M('#4cd05a', '#d0ffc0'), w)))
    g.append(ellipse(0, -4, w - 1, 3, lg(art, [(0, '#c8ffb0'), (1, '#4cc85a')], (-w, -7), (w, -1))))
    for y, r in ((10, 2.4), (24, 1.8), (34, 2.8)):
        g.append(circle(-3 + y % 7, y, r, '#ffffff', .6))
    g += clear_glass(art, tube)
    g.append(path(ring_d(0, -52, w + 3, w - 1, .3), lg(art, [(0, '#ffffff'), (1, '#9fd2f0')], (-w, -56), (w, -48))))
    return [shadow(art, 64, 116, 32, 4, .2), group(g, 'translate(64 62) rotate(35)')]


def petri_dish(art):
    out = [shadow(art, 64, 102, 58, 7, .22)]
    cx, cy = 64, 70
    out.append(ellipse(cx, cy + 6, 56, 22, lg(art, [(0, '#e8f6ff'), (1, '#9fc8e0')], (8, 54), (120, 98))))
    out.append(ellipse(cx, cy, 54, 20, lg(art, [(0, '#fff6c8'), (1, '#f0d070')], (10, 50), (118, 90))))
    for x, y, r, col in ((42, 66, 8.5, '#ff5a4a'), (70, 61, 7, '#3cbc4a'), (86, 74, 9.5, '#ff9a1a'), (58, 79, 6, '#9a4ae8'), (28, 74, 5, '#2a96e8'),
                         (100, 63, 5, '#3cbc4a')):
        out.append(ellipse(x, y, r, r * .55, art.ball(M(col), .4, .3, .8)))
    out.append(path(ring_d(cx, cy, 56, 52, .38), lg(art, [(0, '#ffffff'), (1, '#9fd2f0')], (8, 48), (120, 92)), .9))
    out.append(path(poly_d(clip([(16, 66), (60, 50), (76, 50), (24, 76)], ellipse_pts(cx, cy, 54, 20, 40))), WHITE, .45))
    return out


def dna(art):
    out = [shadow(art, 64, 118, 36, 4, .16)]
    # a double helix running from the bottom left to the top right: two ribbons crossing, rungs between them
    n = 60
    ax0, ax1 = (24, 108), (104, 20)
    L = math.dist(ax0, ax1)
    ux, uy = (ax1[0] - ax0[0]) / L, (ax1[1] - ax0[1]) / L
    nx, ny = -uy, ux
    A = 20

    def strand(ph):
        pts = []
        for i in range(n + 1):
            t = i / n
            o = A * math.sin(t * math.pi * 3 + ph)
            z = math.cos(t * math.pi * 3 + ph)
            pts.append((ax0[0] + (ax1[0] - ax0[0]) * t + nx * o, ax0[1] + (ax1[1] - ax0[1]) * t + ny * o, z))
        return pts
    s1, s2 = strand(0), strand(math.pi)
    for i in range(3, n, 5):
        a, b = s1[i], s2[i]
        out.append(path(poly_d(strip_pts([a[:2], b[:2]], 3.4)), '#ffd23a' if (i // 5) % 2 else '#4cc85a', .9))
    red, blue = M('#ee3a4a'), M('#2f86e8')

    def runs(s, front):
        segs, cur = [], []
        for p in s:
            if (p[2] >= 0) == front:
                cur.append(p[:2])
            elif cur:
                segs.append(cur)
                cur = []
        if cur:
            segs.append(cur)
        return [sg for sg in segs if len(sg) > 1]
    for s, m in ((s1, red), (s2, blue)):
        for sg in runs(s, False):
            out += pipe(art, sg, 7, dict(m, base=deeper(m['base'], .25)), smooth=False, hi=.2, lo=.2)
    for s, m in ((s1, red), (s2, blue)):
        for sg in runs(s, True):
            out += pipe(art, sg, 8, m, smooth=False, hi=.5, lo=.3)
    return out


def microscope(art):
    out = [shadow(art, 66, 118, 48, 5, .28)]
    dark = DARK
    # the heavy base, the curved arm, the stage with a slide, the objective and the angled eyepiece tube
    out += solid(art, [(28, 104), (104, 104), (108, 116), (24, 116)], dark, hl=.3, k=.4, edge=0)
    out += pipe(art, [(88, 104), (92, 80), (88, 56), (76, 40)], 14, dark)
    out.append(path(poly_d([(30, 78), (90, 78), (92, 84), (28, 84)]), lg(art, [(0, '#6a707c'), (1, '#1e2228')], (0, 78), (0, 84))))
    out.append(rect(40, 74, 30, 4, 1, '#d8f0ff', .9))
    tube = [(54, 20), (70, 12), (82, 46), (66, 54)]
    out.append(path(poly_d(tube), lg(art, [(0, '#ffffff'), (.5, '#d4d9e0'), (1, '#7e8896')], (54, 12), (82, 54))))
    out.append(path(poly_d([(51, 14), (69, 5), (72, 12), (54, 21)]), lg(art, [(0, '#3a3f48'), (1, '#0c0d10')], (51, 5), (72, 21))))
    out.append(path(poly_d([(62, 52), (74, 50), (72, 66), (64, 68)]), lg(art, [(0, '#e2e6ec'), (1, '#5e6672')], (62, 0), (74, 0))))
    out.append(circle(88, 70, 6, art.ball(STEELB)))
    return out


def telescope(art):
    out = [shadow(art, 64, 120, 42, 4, .22)]
    for a, b in (((64, 72), (36, 118)), ((64, 72), (92, 118)), ((64, 72), (64, 120))):
        out.append(path(poly_d(strip_pts([a, b], 4, 3)), lg(art, [(0, '#8a929e'), (1, '#3a3f48')], a, b)))
    g = []
    g.append(rect(-50, -12, 86, 24, 4, lg(art, [(0, '#8ac0ff'), (.3, '#4a8af0'), (.7, '#2a5ac8'), (1, '#123a8a')], (0, -12), (0, 12))))
    g.append(rect(-62, -9, 14, 18, 3, lg(art, [(0, '#c9ced6'), (1, '#4a525e')], (0, -9), (0, 9))))
    g.append(rect(34, -15, 14, 30, 4, lg(art, [(0, '#c9ced6'), (1, '#4a525e')], (0, -15), (0, 15))))
    g.append(ellipse(48, 0, 4, 14, art.rad([(0, '#bfe8ff'), (.5, '#3a7ad8'), (1, '#14204a')], .4, .4, .6)))
    g.append(rect(-44, -9, 76, 3, 1.5, WHITE, .45))
    g.append(rect(-10, 10, 18, 8, 2, '#3a3f48'))
    out.append(group(g, 'translate(62 54) rotate(-28)'))
    return out


def satellite_antenna(art):
    out = [shadow(art, 60, 118, 36, 5, .25)]
    # the stand, the dish turned up to the right, the feed arm and its receiver, the signal waves
    out += solid(art, [(40, 106), (80, 106), (84, 116), (36, 116)], DARK, hl=.3, k=.4, edge=0)
    out.append(path(poly_d([(56, 70), (64, 70), (66, 106), (54, 106)]), tube_x(art, STEELB, 6) if False else lg(art, [(0, '#e2e6ec'), (1, '#5e6672')], (54, 0), (66, 0))))
    dish = tf(ellipse_pts(0, 0, 40, 18, 40), 56, 56, 1, -40, c=(0, 0))
    out.append(path(poly_d(dish), lg(art, [(0, '#ffffff'), (.5, '#d4d9e0'), (1, '#8a96a8')], (20, 20), (90, 90))))
    inner = tf(ellipse_pts(0, 0, 34, 13, 40), 57, 55, 1, -40, c=(0, 0))
    out.append(path(poly_d(inner), lg(art, [(0, '#9aa3b0'), (1, '#f2f4f7')], (24, 24), (88, 88))))
    out.append(path(poly_d(strip_pts([(58, 56), (82, 32)], 3)), '#4a525e'))
    out.append(circle(84, 30, 5, art.ball(M('#ee3a3a'))))
    for r in (12, 20):
        out.append(path(band_d(84, 30, r, 3.4, 280, 350), lg(art, [(0, '#8ad0ff'), (1, '#2f8af0')], (84, 10), (110, 30))))
    return out


def syringe(art):
    g = []
    # the needle, the clear barrel with red liquid and its scale, the finger flange and the plunger
    g.append(path(poly_d([(-2.4, 30), (2.4, 30), (.6, 64), (0, 72), (-.6, 64)]), lg(art, [(0, '#ffffff'), (.5, '#b8c0cc'), (1, '#4a525e')], (-2.4, 0), (2.4, 0))))
    g.append(path(smooth_d([(-6, 22), (6, 22), (3, 32), (-3, 32)], k=.3), tube_x(art, STEELB, 6)))
    w = 12
    g.append(rect(-w + 1.5, -12, (w - 1.5) * 2, 34, 2, tube_x(art, M('#ee3a4a', '#ffb0b0'), w)))
    g.append(rect(-w, -46, w * 2, 68, 3, art.lin([(0, '#ffffff', .35), (.3, '#ffffff', .6), (.7, '#d8eef8', .3), (1, '#9fd2f0', .7)], 0, 0, 1, 0)))
    for k in range(6):
        g.append(rect(-w + 2, -36 + k * 9, 8 if k % 2 else 5, 1.4, .7, '#3a3f48', .6))
    g.append(rect(-20, -50, 40, 6, 3, lg(art, [(0, '#ffffff'), (1, '#8a96a8')], (0, -50), (0, -44))))
    g.append(rect(-4, -70, 8, 24, 2, tube_x(art, STEELB, 4)))
    g.append(rect(-12, -74, 24, 6, 3, lg(art, [(0, '#5a606a'), (1, '#1e2228')], (0, -74), (0, -68))))
    g.append(rect(-w + 1.5, -14, (w - 1.5) * 2, 4, 1, '#2a2e35'))
    return [shadow(art, 64, 116, 40, 4, .2), group(g, 'translate(66 60) rotate(45) scale(1.02)')]


def blood_drop(art):
    m = M('#e8203a', '#ffb0b0')
    pts = [(64, 10), (80, 36), (96, 62), (100, 84), (90, 106), (64, 118), (38, 106), (28, 84), (32, 62), (48, 36)]
    out = [shadow(art, 64, 120, 30, 4, .25)]
    out.append(path(smooth_d(pts, k=.85), art.ball(m, .4, .55, .7)))
    out.append(glass(art, smooth_pts(pts, 6), '#ff8a9a', hl=.6, dots=1.2, edge=.4, hl_shift=(0, 10)))
    return out


def pill(art):
    g = []
    w = 22
    g.append(path(f'M{-w} 0L{-w} -26A{w} {w} 0 0 1 {w} -26L{w} 0Z', tube_x(art, M('#ee3a4a', '#ffb0b0'), w)))
    g.append(path(f'M{-w} 0L{w} 0L{w} 26A{w} {w} 0 0 1 {-w} 26Z', tube_x(art, WHITEP, w)))
    g.append(rect(-w, -2, w * 2, 3, 0, '#8a96a8', .45))
    pts = [(-w, -26), (-w, 26), (0, 48), (w, 26), (w, -26), (0, -48)]
    g.append(glass(art, smooth_pts(pts, 6), '#ffffff', hl=.5, dots=1, edge=.2))
    return [shadow(art, 64, 112, 36, 5, .22), group(g, 'translate(64 60) rotate(45) scale(1.2)')]


def bandage(art):
    g = []
    skin = M('#f2c08a', '#fff0d8')
    strip = rrect_pts(-62, -18, 124, 36, 18)
    g.append(path(poly_d([(x + 1.5, y + 3) for x, y in strip]), '#7a4a20', .25))
    g.append(path(poly_d(strip), lg(art, [(0, '#ffe0b8'), (.5, '#f2c08a'), (1, '#d89a5a')], (0, -18), (0, 18))))
    g.append(rect(-20, -16, 40, 32, 4, lg(art, [(0, '#fffaf2'), (1, '#e8d8c0')], (0, -16), (0, 16))))
    for x in (-48, -38, 34, 44):
        for y in (-7, 5):
            g.append(circle(x, y, 1.6, '#b8844a', .6))
    g.append(glass(art, strip, '#fff0d8', hl=.35, dots=0, edge=0))
    return [shadow(art, 64, 112, 46, 5, .2), group(g, 'translate(64 62) rotate(-40)')]


def crutch(art):
    g = []
    al = STEELB
    # an aluminium underarm crutch: the padded top, the two side rails meeting below the hand grip, the leg and tip
    g.append(path(poly_d(strip_pts([(-14, -50), (-4, 10)], 7)), tube_x(art, al, 14)))
    g.append(path(poly_d(strip_pts([(14, -50), (4, 10)], 7)), tube_x(art, al, 14)))
    g.append(rect(-5.5, 6, 11, 52, 3, tube_x(art, al, 5.5)))
    for y in (18, 26, 34, 42):
        g.append(circle(0, y, 1.4, '#4a5260'))
    g.append(rect(-24, -62, 48, 14, 7, tube_x(art, M('#5a606a'), 24)))
    g.append(rect(-14, -22, 28, 8, 4, tube_x(art, M('#5a606a'), 14)))
    g.append(rect(-6, 56, 12, 10, 3, tube_x(art, BLACK, 6)))
    return [shadow(art, 64, 118, 30, 4, .2), group(g, 'translate(64 62) rotate(18) scale(.88)')]


def stethoscope(art):
    out = [shadow(art, 64, 118, 44, 4, .2)]
    dark = DARK
    # the binaural ear tubes at the top, the Y, the long tube looping down to the chest piece
    out += pipe(art, [(38, 14), (36, 30), (44, 52), (60, 62)], 5, STEELB)
    out += pipe(art, [(78, 14), (80, 30), (72, 52), (60, 62)], 5, STEELB)
    for x in (38, 78):
        out.append(circle(x, 13, 4.5, art.ball(BLACK)))
    out += pipe(art, [(60, 62), (58, 84), (48, 104), (30, 110), (18, 98), (24, 82), (44, 80), (70, 92), (88, 100)], 7, dark)
    out.append(circle(98, 100, 15, art.ball(STEELB, .36, .3, .8)))
    out.append(circle(98, 100, 10, lg(art, [(0, '#5a606a'), (1, '#c9ced6')], (88, 90), (108, 110))))
    out.append(glass(art, circle_pts(98, 100, 15), '#ffffff', element=lambda f: circle(98, 100, 15, f), hl=.5, dots=1))
    return out


def xray(art):
    out = [shadow(art, 64, 120, 50, 4, .2)]
    film = rrect_pts(12, 8, 104, 110, 8)
    out += slab(art, film, (2, 4), BLACK, face=lg(art, [(0, '#3a4a5e'), (1, '#121820')], (12, 8), (116, 118)), hl=.3, dots=0)
    bone = '#e8f2ff'
    out.append(rect(60, 16, 8, 94, 3, lg(art, [(0, '#ffffff'), (1, '#b8c8dc')], (60, 0), (68, 0))))
    for k in range(6):
        y = 30 + k * 13
        w = 30 + k * 3 - (k > 3) * (k - 3) * 6
        for s in (-1, 1):
            pts = [(64 + s * 5, y), (64 + s * w * .55, y - 4), (64 + s * w, y + 4), (64 + s * w * .9, y + 9), (64 + s * w * .5, y + 4), (64 + s * 5, y + 5)]
            out.append(path(smooth_d(pts, k=.6), bone, .85))
    out.append(path(smooth_d([(40, 22), (56, 18), (60, 22), (44, 26)], k=.6), bone, .7))
    out.append(path(smooth_d([(88, 22), (72, 18), (68, 22), (84, 26)], k=.6), bone, .7))
    out.append(path(poly_d(clip([(12, 60), (70, 8), (90, 8), (12, 82)], film)), WHITE, .08))
    return out


DRAW = {
    '2697': alembic, '1f9ea': test_tube, '1f9eb': petri_dish, '1f9ec': dna, '1f52c': microscope, '1f52d': telescope,
    '1f4e1': satellite_antenna, '1f489': fitted(syringe, 'translate(64 68) scale(0.92) translate(-64 -64)'), '1fa78': blood_drop, '1f48a': pill, '1fa79': bandage,
    '1fa7c': crutch, '1fa7a': stethoscope, '1fa7b': xray,
}
