"""SavEmojis Color 3D (style B) — objects: tools and weapons (🔨 🪓 ⛏️ ⚒️ 🛠️ 🗡️ ⚔️ 💣 🪃 🏹 🛡️ 🪚 🔧 🪛).

Hand tools are built standing in their own frame (handle down, x = 0) and turned; `rotate(45)` points them to the
top right and, in their frame, puts the light on the left, so wooden handles and steel parts are lit on that side."""

from sets3d._objects_k import *  # noqa: F401,F403
from sets3d._objects_office import tube_x

STEELB = dict(hi='#ffffff', light='#eef1f5', base='#b8bfca', shade='#7e8896', deep='#4a5260', bounce='#9aa3b0')


def handle(art, y0, y1, w0, w1=None, m=WOOD):
    w1 = w0 if w1 is None else w1
    return path(smooth_d([(-w1 / 2, y0), (w1 / 2, y0), (w0 / 2, y1), (w0 / 2 - 1, y1 + 2), (-w0 / 2 + 1, y1 + 2), (-w0 / 2, y1)], k=.3),
                tube_x(art, m, max(w0, w1) / 2))


def hammer_parts(art):
    g = [handle(art, -30, 58, 12, 9)]
    for y in (34, 42, 50):
        g.append(rect(-6, y, 12, 1.4, .7, '#5e3416', .35))
    head = [(-8, -54), (8, -54), (22, -52), (22, -34), (8, -32), (-8, -32), (-18, -34), (-30, -30), (-40, -22), (-38, -32), (-28, -44),
            (-16, -52)]
    hg = [path(smooth_d(head, k=.45), lg(art, [(0, '#ffffff'), (.35, '#c9ced6'), (1, '#3a414c')], (0, -56), (0, -30)))]
    hg.append(rect(20, -56, 9, 26, 3, lg(art, [(0, '#eef1f5'), (1, '#5e6672')], (20, 0), (29, 0))))
    hg.append(path(poly_d(strip_pts([(-30, -40), (-16, -48), (16, -50)], 1.6)), WHITE, .55))
    hg.append(rect(-8, -54, 16, 22, 2, '#3a414c', .3))
    # the head is the hammer: drawn a size larger than life
    g.append(group(hg, 'translate(0 -43) scale(1.28) translate(0 43)'))
    return g


def hammer(art):
    return [shadow(art, 60, 116, 40, 4, .2), group(hammer_parts(art), 'translate(60 66) rotate(45) scale(1.05)')]


def axe(art):
    g = [path(smooth_d([(-5, -52), (5, -52), (7, 0), (6, 50), (8, 58), (-6, 58), (-4, 50), (-5, 0)], k=.4), tube_x(art, WOOD, 7))]
    head = [(-4, -54), (6, -54), (10, -50), (32, -64), (40, -48), (42, -28), (34, -14), (10, -30), (6, -26), (-4, -26)]
    g.append(path(smooth_d([(x + 1.5, y + 2) for x, y in head], k=.35), '#000000', .25))
    g.append(path(smooth_d(head, k=.35), lg(art, [(0, '#8a929e'), (.5, '#5a626e'), (1, '#3a414c')], (-4, -60), (40, -20))))
    g.append(path(smooth_d([(30, -62), (36, -60), (42, -44), (41, -28), (35, -16), (30, -20), (34, -32), (34, -48)], k=.5),
                  lg(art, [(0, '#ffffff'), (1, '#b8c0cc')], (30, 0), (42, 0))))
    return [shadow(art, 60, 116, 40, 4, .2), group(g, 'translate(56 64) rotate(30) scale(1.1)')]


def pick_parts(art):
    g = [handle(art, -40, 58, 11, 9)]
    head = [(-52, -24), (-30, -40), (-8, -48), (0, -50), (8, -48), (30, -40), (52, -24), (30, -34), (8, -38), (0, -38), (-8, -38), (-30, -34)]
    g.append(path(smooth_d(head, k=.6), lg(art, [(0, '#ffffff'), (.35, '#c9ced6'), (1, '#4a5260')], (0, -52), (0, -32))))
    g.append(rect(-8, -50, 16, 16, 3, lg(art, [(0, '#c9ced6'), (1, '#4a5260')], (-8, 0), (8, 0))))
    return g


def pick(art):
    return [shadow(art, 60, 116, 40, 4, .2), group(pick_parts(art), 'translate(62 66) rotate(40) scale(1.05)')]


def hammer_and_pick(art):
    return [shadow(art, 64, 116, 48, 4, .2), group(pick_parts(art), 'translate(70 66) rotate(-40) scale(.9)'),
            group(hammer_parts(art), 'translate(58 66) rotate(40) scale(.9)')]


def wrench_parts(art):
    g = []
    sh = [(-7, -30), (7, -30), (8, 30), (-8, 30)]
    g.append(path(smooth_d([(-6, -30), (6, -30), (8, 36), (-8, 36)], k=.2), tube_x(art, STEELB, 8)))
    for cy, flip in ((-44, 1), (46, -1)):
        r = 16
        jaw = [(-r, cy), (-r * .8, cy - flip * r * .7), (-6, cy - flip * r), (-5, cy - flip * r * .3), (5, cy - flip * r * .3),
               (6, cy - flip * r), (r * .8, cy - flip * r * .7), (r, cy), (r * .7, cy + flip * r * .8), (0, cy + flip * r), (-r * .7, cy + flip * r * .8)]
        g.append(path(smooth_d(jaw, k=.6), lg(art, [(0, '#ffffff'), (.4, '#c9ced6'), (1, '#4a5260')], (-r, cy - r), (r, cy + r))))
    g.append(rect(-3, -12, 6, 30, 3, '#4a5260', .3))
    return g


def hammer_and_wrench(art):
    return [shadow(art, 64, 116, 48, 4, .2), group(wrench_parts(art), 'translate(66 64) rotate(-42) scale(.88)'),
            group(hammer_parts(art), 'translate(58 66) rotate(40) scale(.9)')]


def blade_parts(art, length=74, w=13):
    g = []
    tip = -length
    blade = [(-w / 2, 0), (-w / 2, tip + 18), (0, tip), (w / 2, tip + 18), (w / 2, 0)]
    g.append(path(poly_d([(x + 1.5, y + 1.5) for x, y in blade]), '#000000', .25))
    g.append(path(poly_d([(-w / 2, 0), (-w / 2, tip + 18), (0, tip), (0, 0)]), lg(art, [(0, '#ffffff'), (1, '#d4d9e0')], (-w / 2, 0), (0, 0))))
    g.append(path(poly_d([(0, 0), (0, tip), (w / 2, tip + 18), (w / 2, 0)]), lg(art, [(0, '#9aa3b0'), (1, '#5e6672')], (0, 0), (w / 2, 0))))
    g.append(rect(-15, 0, 30, 7, 3.5, tube_x(art, GOLD, 15) if False else lg(art, [(0, '#fff2b0'), (.5, '#e8b030'), (1, '#9a6a10')], (0, 0), (0, 7))))
    g.append(rect(-5, 7, 10, 24, 3, tube_x(art, M('#7a3a1a'), 5)))
    for y in (11, 17, 23):
        g.append(path(poly_d(strip_pts([(-5, y + 3), (5, y)], 1.6)), '#3a1808', .45))
    g.append(circle(0, 34, 6, art.ball(GOLD)))
    return g


def dagger(art):
    return [shadow(art, 60, 116, 40, 4, .2), group(blade_parts(art), 'translate(50 82) rotate(45) scale(1.2)')]


def crossed_swords(art):
    return [shadow(art, 64, 116, 48, 4, .2), group(blade_parts(art, 92, 11), 'translate(36 92) rotate(45)'),
            group(blade_parts(art, 92, 11), 'translate(92 92) rotate(-45)')]


def bomb(art):
    out = [shadow(art, 58, 118, 44, 5, .28)]
    out.append(circle(56, 74, 44, art.ball(BLACK, .36, .3, .8)))
    out.append(glass(art, circle_pts(56, 74, 44), '#8a929e', element=lambda f: circle(56, 74, 44, f), hl=.5, dots=1))
    # the cap and the fuse with its spark
    cap = [(70, 30), (90, 42), (84, 52), (64, 40)]
    out.append(path(smooth_d(cap, k=.3), lg(art, [(0, '#8a929e'), (1, '#2a2e35')], (64, 30), (90, 52))))
    out += pipe(art, [(80, 38), (88, 26), (98, 22), (104, 16)], 3.4, M('#c8a070'), hi=.3, lo=.2)
    out.append(circle(106, 14, 12, art.fade('#ffd25a', .7)))
    st = [polar(106, 14, 10 if i % 2 == 0 else 3.6, i * 30 - 90) for i in range(12)]
    out.append(path(poly_d(st), lg(art, [(0, '#fff6c0'), (1, '#ff8a1e')], (96, 4), (116, 24))))
    return out


def boomerang(art):
    out = [shadow(art, 64, 112, 50, 5, .22)]
    pts = [(10, 34), (20, 26), (64, 72), (108, 26), (118, 34), (72, 96), (64, 100), (56, 96)]
    out += solid(art, pts, M('#d8904a', '#ffd8a8'), hl=.4, lc=(.4, .3), r=.85, k=.55)
    # painted bands wrapping right across each arm
    for sg in (-1, 1):
        arm = [(64 + sg * x, y) for x, y in ((54, 34), (44, 26), (-2, 74), (6, 94))]
        if area(arm) < 0:
            arm = arm[::-1]
        for t in (.22, .42):
            c = lerp((64 + sg * 49, 30), (64 + sg * 4, 86), t)
            n = (.78 * -sg, -.627)
            band = [(c[0] - n[0] * 12 - 2.4 * .627 * -sg, c[1] - n[1] * 12 - 2.4 * .78), (c[0] + n[0] * 12 - 2.4 * .627 * -sg, c[1] + n[1] * 12 - 2.4 * .78),
                    (c[0] + n[0] * 12 + 2.4 * .627 * -sg, c[1] + n[1] * 12 + 2.4 * .78), (c[0] - n[0] * 12 + 2.4 * .627 * -sg, c[1] - n[1] * 12 + 2.4 * .78)]
            cl = clip(band, arm)
            if cl:
                out.append(path(poly_d(cl), '#e8303a', .92))
    out.append(circle(64, 88, 4, '#ffffff', .9))
    return out


def bow_and_arrow(art):
    out = [shadow(art, 66, 118, 50, 4, .2)]
    # the curved wooden bow, its string drawn back to the nock of the arrow (so it is ready to shoot), the arrow
    # resting on the bow's grip and pointing to the top right; symmetric fletching and a nock at the tail
    top, bot, nock = (24, 20), (108, 104), (36, 92)
    for a_, b_ in ((top, nock), (nock, bot)):
        out.append(path(poly_d(strip_pts([a_, b_], 2.8)), '#7a6a50'))
        out.append(path(poly_d(strip_pts([a_, b_], 1.5)), '#fffaf0'))
    out += pipe(art, [top, (40, 15), (70, 26), (98, 56), (112, 86), (108, 104)], 7.5, WOOD, w1=7.5)
    tip = (110, 18)
    L = math.dist(nock, tip)
    d = ((tip[0] - nock[0]) / L, (tip[1] - nock[1]) / L)
    n = (-d[1], d[0])
    P = lambda t, o=0: (nock[0] + d[0] * t + n[0] * o, nock[1] + d[1] * t + n[1] * o)
    out.append(path(poly_d(strip_pts([P(2), P(L - 12)], 3.2)), lg(art, [(0, '#d8aa6a'), (1, '#8a6030')], P(0, -2), P(0, 2))))
    out.append(path(poly_d([P(L - 16, -6), P(L, 0), P(L - 16, 6), P(L - 13, 0)]), lg(art, [(0, '#ffffff'), (1, '#5e6672')], P(L - 16, -6), P(L, 6))))
    out.append(rect(80, 41, 11, 15, 3, '#5a2e10', rot=(45, 85, 48)))
    # the vanes: one each side, a soft curved feather from the shaft, the third one seen edge-on in the middle
    for side in (-1, 1):
        vane = [P(5, side * 1.4), P(7, side * 6), P(14, side * 9), P(24, side * 7.5), P(28, side * 1.4)]
        out.append(path(smooth_d(vane, k=.5), lg(art, [(0, '#ff7a6a'), (1, '#c81a2a')], P(5, 0), P(28, side * 9))))
        out.append(path(poly_d(strip_pts([P(8, side * 3), P(24, side * 4.5)], .9)), '#8a0a14', .4))
    out.append(path(poly_d(strip_pts([P(6), P(27)], 2.4)), '#ffb0a0'))
    out.append(path(capsule_d(P(-2), P(5), 2.6), '#2a2e35'))
    out.append(path(poly_d([P(-3, -1.2), P(0.5, 0), P(-3, 1.2)]), '#fffaf0'))
    return out


def shield(art):
    out = [shadow(art, 64, 120, 38, 5, .25)]
    sh = [(64, 8), (88, 16), (112, 16), (112, 56), (100, 88), (64, 120), (28, 88), (16, 56), (16, 16), (40, 16)]
    out += solid(art, sh, STEELB, hl=.45, dots=1, k=.55, lc=(.38, .28), r=.85)
    inner = [(64, 17), (86, 24), (104, 24), (104, 56), (94, 84), (64, 110), (34, 84), (24, 56), (24, 24), (42, 24)]
    out += solid(art, inner, M('#2f6fe0', '#b8d0ff'), hl=.4, dots=0, k=.55, lc=(.38, .28), r=.85, edge=.3)
    out += fold(art, [(64, 20), (64, 64), (64, 106)], 3, WHITE, .14)
    st = [polar(64, 58, 20 if i % 2 == 0 else 8, i * 36 - 90) for i in range(10)]
    out.append(path(poly_d([(x + 1, y + 2) for x, y in st]), '#0a2a6a', .3))
    out.append(path(poly_d(st), lg(art, [(0, '#fff2a0'), (1, '#e8a81a')], (44, 38), (84, 78))))
    return out


def saw(art):
    out = [shadow(art, 64, 112, 54, 5, .22)]
    # the steel blade tapering to the left with its teeth below, the wooden handle with a hand hole on the right
    blade = [(8, 64), (84, 40), (84, 86), (10, 80)]
    teeth = [(10, 80)]
    for k in range(13):
        x = 10 + k * 5.7
        y = 80 + (86 - 80) * k / 13
        teeth += [(x + 2.8, y + 5), (x + 5.7, y + .4)]
    teeth.append((84, 86))
    out.append(path(poly_d([(8, 64), (84, 40), (84, 86)] + teeth[::-1]), lg(art, [(0, '#ffffff'), (.4, '#c9ced6'), (1, '#6e7684')], (8, 40), (84, 92))))
    out.append(path(poly_d([(10, 66), (84, 43), (84, 47), (10, 70)]), WHITE, .45))
    out.append(circle(24, 70, 2.4, '#5e6672', .6))
    hd = [(78, 34), (110, 30), (122, 44), (120, 92), (104, 100), (80, 94)]
    hole = [(92, 50), (108, 48), (110, 74), (94, 76)]
    out.append(path(smooth_d(hd, k=.5) + smooth_d(hole[::-1], k=.6), lg(art, [(0, '#ff8a6a'), (.5, '#e8403a'), (1, '#8a1a14')], (78, 30), (122, 100))))
    out.append(glass(art, smooth_pts(hd, 5), '#ffb0a0', hl=.35, dots=1, edge=.2))
    for y in (46, 82):
        out.append(circle(84, y, 2.6, art.ball(BRASS)))
    return out


def wrench(art):
    return [shadow(art, 60, 116, 40, 4, .2), group(wrench_parts(art), 'translate(64 64) rotate(45) scale(1.15)')]


def screwdriver(art):
    g = []
    g.append(path(smooth_d([(-3, -60), (3, -60), (3.4, -10), (-3.4, -10)], k=.2), tube_x(art, STEELB, 3.4)))
    g.append(path(smooth_d([(-4, -60), (4, -60), (2, -70), (-2, -70)], k=.3), lg(art, [(0, '#eef1f5'), (1, '#6e7684')], (-4, 0), (4, 0))))
    hd = [(-10, -12), (10, -12), (13, 6), (13, 44), (10, 54), (-10, 54), (-13, 44), (-13, 6)]
    g.append(path(smooth_d(hd, k=.5), tube_x(art, M('#ffc21e'), 13)))
    for x in (-6, 0, 6):
        g.append(rect(x - 1.4, 0, 2.8, 44, 1.4, '#a86a06', .35))
    g.append(rect(-13, 30, 26, 10, 0, tube_x(art, BLACK, 13)))
    return [shadow(art, 60, 116, 40, 4, .2), group(g, 'translate(56 70) rotate(45) scale(1.1)')]


DRAW = {
    '1f528': fitted(hammer, 'translate(60 64) scale(0.9) translate(-64 -64)'), '1fa93': axe, '26cf': pick, '2692': hammer_and_pick, '1f6e0': hammer_and_wrench,
    '1f5e1': dagger, '2694': crossed_swords, '1f4a3': bomb, '1fa83': boomerang, '1f3f9': bow_and_arrow,
    '1f6e1': shield, '1fa9a': saw, '1f527': wrench, '1fa9b': screwdriver,
}
