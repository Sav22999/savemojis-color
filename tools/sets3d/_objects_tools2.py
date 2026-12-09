"""SavEmojis Color 3D (style B) — objects: hardware (🔩 ⚙️ 🗜️ ⚖️ 🦯 🔗 ⛓️‍💥 ⛓️ 🪝 🧰 🧲 🪜 🪏)."""

from sets3d._objects_k import *  # noqa: F401,F403
from sets3d._objects_office import tube_x
from sets3d._objects_tools import STEELB


def hexagon(cx, cy, r, rot=0, ky=1.0):
    return [(cx + r * math.cos(math.radians(a * 60 + rot)), cy + r * ky * math.sin(math.radians(a * 60 + rot))) for a in range(6)]


def nut_and_bolt(art):
    out = [shadow(art, 64, 116, 44, 5, .22)]
    g = []
    # the bolt standing: the threaded shank, the hex head on top; the nut screwed half way down
    g.append(rect(-9, -30, 18, 84, 2, tube_x(art, STEELB, 9)))
    for y in range(-24, 52, 6):
        g.append(path(poly_d([(-9, y), (9, y - 3), (9, y - 1.6), (-9, y + 1.4)]), '#4a5260', .45))
    head = [(-24, -46), (-12, -52), (12, -52), (24, -46), (24, -30), (12, -24), (-12, -24), (-24, -30)]
    g.append(path(poly_d(head), lg(art, [(0, '#ffffff'), (1, '#6e7684')], (-24, 0), (24, 0))))
    g.append(path(poly_d([(-12, -52), (12, -52), (12, -24), (-12, -24)]), lg(art, [(0, '#ffffff'), (1, '#c9ced6')], (-12, 0), (12, 0))))
    g.append(path(poly_d([(12, -52), (24, -46), (24, -30), (12, -24)]), lg(art, [(0, '#8a929e'), (1, '#4a5260')], (12, 0), (24, 0))))
    g.append(path(poly_d([(-24, -46), (-12, -52), (12, -52), (24, -46), (12, -42), (-12, -42)]), '#ffffff', .45))
    nut = [(-22, 14), (-11, 8), (11, 8), (22, 14), (22, 28), (11, 34), (-11, 34), (-22, 28)]
    g.append(path(poly_d(nut), lg(art, [(0, '#eef1f5'), (1, '#5e6672')], (-22, 0), (22, 0))))
    g.append(path(poly_d([(-11, 8), (11, 8), (11, 34), (-11, 34)]), lg(art, [(0, '#ffffff'), (1, '#b8bec8')], (-11, 0), (11, 0))))
    g.append(path(poly_d([(11, 8), (22, 14), (22, 28), (11, 34)]), lg(art, [(0, '#7e8896'), (1, '#3e4450')], (11, 0), (22, 0))))
    out.append(group(g, 'translate(64 64) rotate(-35) scale(1.18)'))
    return out


def gear_pts(cx, cy, r_out, r_in, n, ky=1.0, rot=0):
    pts = []
    for i in range(n):
        a0 = 360 / n * i + rot
        for a, r in ((a0 - 360 / n * .32, r_in), (a0 - 360 / n * .18, r_out), (a0 + 360 / n * .18, r_out), (a0 + 360 / n * .32, r_in)):
            pts.append((cx + r * math.cos(math.radians(a)), cy + r * ky * math.sin(math.radians(a))))
    return pts


def gear(art):
    out = [shadow(art, 66, 116, 48, 5, .22)]
    g = gear_pts(62, 60, 54, 42, 10, rot=8)
    out += slab(art, g, (3, 6), STEELB, face=art.rad([(0, '#ffffff'), (.5, '#d4d9e0'), (.85, '#9aa3b0'), (1, '#6e7684')], .38, .32, .75), hl=.4, dots=1)
    out.append(path(ring_d(62, 60, 30, 24), lg(art, [(0, '#7e8896'), (1, '#ffffff')], (32, 30), (92, 90)), .6))
    out.append(circle(62, 60, 15, lg(art, [(0, '#4a5260'), (1, '#c9ced6')], (47, 45), (77, 75))))
    out.append(circle(62, 60, 11, '#f3efe6'))
    out.append(circle(62, 60, 11, art.rad([(.5, '#3a414c', 0), (1, '#3a414c', .5)])))
    return out


def clamp(art):
    out = [shadow(art, 60, 118, 44, 5, .25)]
    blue = M('#2f6fe0', '#b8d0ff')
    # the cast C frame, the threaded screw through its lower arm with a T handle, the swivel pad
    c = [(30, 14), (90, 14), (96, 20), (96, 34), (52, 34), (52, 94), (96, 94), (96, 108), (90, 114), (30, 114), (22, 106), (22, 22)]
    out += solid(art, c, blue, hl=.4, dots=1, k=.4, lc=(.35, .3), r=.85)
    out.append(rect(78, 34, 10, 52, 2, tube_x(art, STEELB, 5) if False else lg(art, [(0, '#ffffff'), (.5, '#c9ced6'), (1, '#5e6672')], (78, 0), (88, 0))))
    for y in range(40, 84, 5):
        out.append(rect(78, y, 10, 1.4, 0, '#4a5260', .45))
    out.append(rect(72, 34, 22, 7, 2, lg(art, [(0, '#ffffff'), (1, '#6e7684')], (0, 34), (0, 41))))
    out.append(rect(80, 94, 6, 22, 2, lg(art, [(0, '#ffffff'), (1, '#6e7684')], (80, 0), (86, 0))))
    out.append(rect(64, 114, 38, 7, 3.5, lg(art, [(0, '#ffffff'), (.5, '#c9ced6'), (1, '#5e6672')], (0, 114), (0, 121))))
    return out


def balance_scale(art):
    out = [shadow(art, 64, 118, 40, 5, .22)]
    gold = GOLD
    # the base and the column, the beam across the top, two pans hanging on their cords
    out.append(ellipse(64, 112, 26, 7, art.ball(gold, .4, .3, .8)))
    out.append(path(poly_d([(58, 26), (70, 26), (72, 108), (56, 108)]), tube_x(art, gold, 8) if False else lg(art, [(0, '#fff2b0'), (.4, '#ffd23a'), (1, '#b87a06')], (56, 0), (72, 0))))
    out += pipe(art, [(12, 30), (64, 24), (116, 30)], 6, gold)
    out.append(circle(64, 22, 7, art.ball(gold)))
    for x in (16, 112):
        for dx in (-14, 14):
            out.append(path(poly_d(strip_pts([(x, 30), (x + dx, 74)], 1.4)), '#a87010'))
        out.append(circle(x, 30, 4, art.ball(gold)))
        pan = [(x - 22, 74), (x + 22, 74), (x + 16, 86), (x, 90), (x - 16, 86)]
        out.append(path(smooth_d(pan, k=.6), lg(art, [(0, '#fff2b0'), (.4, '#ffd23a'), (1, '#b87a06')], (x - 22, 74), (x + 22, 90))))
        out.append(ellipse(x, 74, 22, 4, lg(art, [(0, '#c88a10'), (1, '#fff2a0')], (x - 22, 70), (x + 22, 78))))
    return out


def white_cane(art):
    out = [shadow(art, 64, 120, 30, 4, .2)]
    pts = [(74, 20), (70, 10), (58, 8), (52, 18), (52, 26)]
    out += pipe(art, [(52, 22), (54, 12), (64, 6), (74, 10), (76, 22), (66, 116)], 11.5, WHITEP, hi=.55)
    out += pipe(art, [(68.4, 92), (67, 106)], 11.7, M('#e8303a'), smooth=False)
    out.append(path(capsule_d((66.8, 107), (66, 118), 5.8), side_gradient(art, BLACK, (66.8, 107), (66, 118), 5.8)))
    out += pipe(art, [(52, 22), (54, 12), (64, 6), (74, 10), (76, 22), (75.5, 30)], 10.5, BLACK, hi=.35)
    return out


def link_pts(cx, cy, L, W, rot):
    r = W / 2
    pts = ellipse_pts(cx + L / 2 - r, cy, r, r, 10, a0=-90, a1=90) + ellipse_pts(cx - L / 2 + r, cy, r, r, 10, a0=90, a1=270)
    pts = tf(pts, rot=rot, c=(cx, cy))
    return pts + pts[:2]


def chain_link(art, cx, cy, L, W, rot, t, m):
    return pipe(art, link_pts(cx, cy, L, W, rot), t, m, smooth=False, hi=.55, lo=.4)


def link(art):
    out = [shadow(art, 64, 112, 48, 5, .2)]
    blue = M('#2f86e8', '#c0dcff')
    a = chain_link(art, 44, 70, 58, 30, -35, 10, blue)
    b = chain_link(art, 84, 54, 58, 30, -35, 10, blue)
    out += a + b
    # the first link passes over the second again where they hook together
    out += pipe(art, link_pts(44, 70, 58, 30, -35)[5:10], 10, blue, smooth=False, hi=.55, lo=.4)
    return out


def _chain(art, n, x0, y0, dx, dy, rot, m):
    out = []
    for i in range(n):
        cx, cy = x0 + dx * i, y0 + dy * i
        if i % 2 == 0:
            out += chain_link(art, cx, cy, 36, 22, rot, 8, m)
        else:
            out.append(path(capsule_d(tf([(cx - 17, cy)], rot=rot, c=(cx, cy))[0], tf([(cx + 17, cy)], rot=rot, c=(cx, cy))[0], 6),
                            side_gradient(art, m, (cx - 17, cy), (cx + 17, cy), 5)))
            out.append(path(capsule_d(tf([(cx - 12, cy)], rot=rot, c=(cx, cy))[0], tf([(cx + 12, cy)], rot=rot, c=(cx, cy))[0], 1.4), WHITE, .45))
    return out


def chains(art):
    out = [shadow(art, 64, 116, 50, 4, .2)]
    out += _chain(art, 5, 26, 102, 19, -19, -45, STEELB)
    return out


def broken_chain(art):
    out = [shadow(art, 64, 116, 52, 4, .2)]
    st = STEELB
    # built along x and turned: on each side a face-on link and an edge-on link, then the broken link, a U
    # snapped open with its two bright raw ends facing the gap; the spark flashes in the gap between them
    g = []
    for sg in (-1, 1):
        h = []
        h += chain_link(art, sg * 56, 0, 36, 22, 0, 8, st)
        a, b = (sg * 44, 0), (sg * 18, 0)
        h.append(path(capsule_d(a, b, 5.5), side_gradient(art, st, a, b, 5.5)))
        h.append(path(capsule_d((sg * 40, -1.5), (sg * 22, -1.5), 1.4), WHITE, .5))
        u = [((x if sg > 0 else -x), y) for x, y in ([(10, -9)] + ellipse_pts(24, 0, 9, 9, 8, a0=270, a1=450) + [(10, 9)])]
        h += pipe(art, u, 7, st, hi=.55, lo=.4)
        for y in (-9, 9):
            h.append(circle(sg * 10, y, 3.6, '#fff2c8'))
        g.append(group(h, f'translate({sg * 13} {sg * -3}) rotate({sg * 10})'))
    g.append(circle(0, 0, 24, art.fade('#ffd25a', .6)))
    st_ = [polar(0, 0, 17 if i % 2 == 0 else 6.5, i * 30 - 90) for i in range(12)]
    g.append(path(poly_d(st_), lg(art, [(0, '#fff6c0'), (.5, '#ffc21e'), (1, '#ff7a1a')], (-13, -13), (13, 13))))
    for x, y, r in ((-3, -22, 2.2), (4, 21, 2), (8, -17, 1.6), (-8, 18, 1.6)):
        g.append(circle(x, y, r, '#ffb43a'))
    out.append(group(g, 'translate(64 62) rotate(-40) scale(.72)'))
    return out


def hook(art):
    out = [shadow(art, 60, 118, 30, 4, .2)]
    # the eye at the top, the shank, the J bend with its pointed barb
    out.append(path(ring_d(66, 18, 12.5, 6), lg(art, [(0, '#ffffff'), (1, '#5e6672')], (55, 7), (77, 29))))
    out += pipe(art, [(66, 28), (66, 80), (62, 100), (48, 108), (34, 100), (30, 86)], 12, STEELB, w1=8, hi=.6)
    out.append(path(poly_d([(23, 90), (32, 70), (37, 90)]), lg(art, [(0, '#ffffff'), (1, '#6e7684')], (25, 74), (35, 88))))
    return out


def toolbox(art):
    out = [shadow(art, 64, 118, 56, 6, .28)]
    red = M('#e8303a', '#ffb0b0')
    out += pipe(art, [(40, 40), (40, 24), (88, 24), (88, 40)], 7, DARK, smooth=True)
    body = [(8, 50), (120, 50), (116, 112), (12, 112)]
    lid = [(10, 38), (118, 38), (120, 56), (8, 56)]
    out += slab(art, rounded_pts(body, 5), (0, 4), red, hl=.4, dots=1)
    out += slab(art, rounded_pts(lid, 4), (0, 2), red, face=lg(art, [(0, '#ff8a8a'), (1, '#c81a2a')], (0, 38), (0, 56)), hl=.3)
    out += fold(art, [(10, 57), (64, 58), (118, 57)], 1.8, '#5a0810', .5)
    for x in (22, 106):
        out.append(rect(x - 5, 52, 10, 12, 2, lg(art, [(0, '#ffffff'), (1, '#6e7684')], (x - 5, 0), (x + 5, 0))))
    out.append(rect(52, 70, 24, 8, 3, '#7a0a14', .5))
    return out


def magnet(art):
    out = [shadow(art, 64, 118, 46, 5, .24)]
    # the classic horseshoe magnet: ONE thick U, its left arm and half the bend glossy red, the right arm and the
    # other half blue, meeting at the middle of the bend; steel pole tips at both ends with the dark gap between
    cx, cy, ro, ri = 64, 66, 60, 32
    k = ri / ro
    for a0, a1, col, hi in ((180, 270, '#e8303a', '#ffb0b0'), (270, 360, '#2f6fe0', '#b8d0ff')):
        m = soft(M(col, hi))
        pts = ellipse_pts(cx, cy, ro, ro, 18, a0=a0, a1=a1) + ellipse_pts(cx, cy, ri, ri, 12, a0=a1, a1=a0)
        out.append(path(poly_d([(x + 1.5, y + 3) for x, y in pts]), '#2a0a10', .2))
        out.append(path(poly_d(pts), rg(art, [(k, m['deep']), (k + .08, m['shade']), (k + .22, m['light']), (k + .3, m['hi']),
                                              (.86, m['base']), (1, m['shade'])], cx, cy, ro)))
    out.append(path(band_d(cx, cy, 50, 5, 200, 255), WHITE, .45))
    out.append(path(band_d(cx, cy, 50, 5, 285, 330), WHITE, .3))
    for x in (18, 110):
        out.append(path(poly_d(rrect_pts(x - 14, 64, 28, 38, 4)), lg(art, [(0, '#ffffff'), (.45, '#c9ced6'), (1, '#4a525e')], (x - 14, 0), (x + 14, 0))))
        out.append(rect(x - 14, 64, 28, 3.6, 1.5, '#2a2e35', .55))
        out.append(rect(x - 9.5, 70, 4, 27, 2, WHITE, .75))
    return out


def ladder(art):
    out = [shadow(art, 64, 120, 40, 4, .22)]
    # a wooden step ladder leaning: two rails converging a little towards the top, the rungs
    l0, l1, r0, r1 = (30, 118), (44, 6), (98, 118), (84, 6)
    for k in range(7):
        t = .1 + k * .13
        a, b = lerp(l0, l1, t), lerp(r0, r1, t)
        out.append(path(poly_d(strip_pts([(a[0], a[1] + 2), (b[0], b[1] + 2)], 6)), '#5a3418', .35))
        out.append(path(poly_d(strip_pts([a, b], 6)), lg(art, [(0, '#f2cc98'), (1, '#a86e3a')], (0, a[1] - 3), (0, a[1] + 3))))
    for a, b in ((l0, l1), (r0, r1)):
        out.append(path(poly_d(strip_pts([a, b], 9, 7)), side_gradient(art, WOOD, a, b, 5)))
    return out


def shovel(art):
    out = [shadow(art, 60, 116, 40, 5, .22)]
    g = []
    # the D grip, the wooden shaft, the steel spade with its pointed tip and rolled top edge
    g += pipe(art, [(-10, -58), (-12, -70), (0, -76), (12, -70), (10, -58)], 5, DARK)
    g.append(rect(-12, -60, 24, 6, 3, tube_x(art, DARK, 12)))
    g.append(path(smooth_d([(-4.5, -56), (4.5, -56), (5, 20), (-5, 20)], k=.2), tube_x(art, WOOD, 5)))
    g.append(path(smooth_d([(-6, 14), (6, 14), (7, 26), (-7, 26)], k=.3), tube_x(art, STEELB, 7)))
    blade = [(-20, 24), (20, 24), (22, 48), (14, 64), (0, 74), (-14, 64), (-22, 48)]
    g += solid(art, blade, STEELB, hl=.45, dots=1, k=.6, lc=(.3, .3), r=.85)
    g.append(rect(-20, 23, 40, 5, 2.5, lg(art, [(0, '#ffffff'), (1, '#6e7684')], (0, 23), (0, 28))))
    out.append(group(g, 'translate(60 64) rotate(40) scale(.9)'))
    return out


DRAW = {
    '1f529': nut_and_bolt, '2699': gear, '1f5dc': clamp, '2696': fitted(balance_scale, 'translate(64 64) scale(.86) translate(-64 -64)'), '1f9af': white_cane, '1f517': link,
    '26d3-200d-1f4a5': broken_chain, '26d3': chains, '1fa9d': hook, '1f9f0': toolbox, '1f9f2': magnet, '1fa9c': ladder,
    '1fa8f': shovel,
}
