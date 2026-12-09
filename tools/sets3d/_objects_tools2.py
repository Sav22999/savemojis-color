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
    # (mid-grey steel: every face of the hex reads on white, the lit one included)
    g.append(path(poly_d(head), '#3e4450'))
    g.append(path(poly_d([(-23, -45.4), (-12, -51), (-12, -25), (-23, -30.6)]), lg(art, [(0, '#c4cad3'), (1, '#9aa3b0')], (-24, 0), (-12, 0))))
    g.append(path(poly_d([(-12, -51), (12, -51), (12, -25), (-12, -25)]), lg(art, [(0, '#e4e8ed'), (1, '#a8b0bc')], (-12, 0), (12, 0))))
    g.append(path(poly_d([(12, -51), (23, -45.4), (23, -30.6), (12, -25)]), lg(art, [(0, '#7e8896'), (1, '#4a5260')], (12, 0), (24, 0))))
    g.append(path(poly_d([(-23, -45.4), (-12, -51), (12, -51), (23, -45.4), (12, -43), (-12, -43)]), '#ffffff', .35))
    nut = [(-22, 14), (-11, 8), (11, 8), (22, 14), (22, 28), (11, 34), (-11, 34), (-22, 28)]
    g.append(path(poly_d(nut), '#3e4450'))
    g.append(path(poly_d([(-21, 14.6), (-11, 9), (-11, 33), (-21, 27.4)]), lg(art, [(0, '#c4cad3'), (1, '#9aa3b0')], (-22, 0), (-11, 0))))
    g.append(path(poly_d([(-11, 9), (11, 9), (11, 33), (-11, 33)]), lg(art, [(0, '#e4e8ed'), (1, '#a8b0bc')], (-11, 0), (11, 0))))
    g.append(path(poly_d([(11, 9), (21, 14.6), (21, 27.4), (11, 33)]), lg(art, [(0, '#7e8896'), (1, '#3e4450')], (11, 0), (22, 0))))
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
    out += solid(art, c, blue, hl=.4, dots=1, k=.4, lc=(.35, .3), r=.85, rim=.25)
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
    # (the wire itself tapers to the point; a small barb turns inward just below it)
    out.append(path(poly_d([(31.5, 76), (40, 86), (34, 86.5)]), lg(art, [(0, '#e4e8ed'), (1, '#6e7684')], (31, 76), (40, 86))))
    out += pipe(art, [(66, 28), (66, 80), (62, 100), (48, 108), (34, 100), (30, 86), (30.5, 70)], 12, STEELB, w1=1.5, hi=.6)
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


def _inside(pt, poly):
    x, y = pt
    c = False
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i], poly[i - 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            c = not c
    return c


def magnet(art):
    """The classic horseshoe magnet as a real one is made: a flat U cut from a thick plate (a flat front face, its
    side thickness going back to the upper right), tilted so the open end points to the lower right. Half red,
    half blue, split at the middle of the bend; the pole tips are bare steel of the same piece, each with its flat
    end face and a thin dark seam where the paint stops."""
    ro, ri, arm, tip = 42, 13, 52, 36           # outer and inner radius, arm end, where the steel starts
    rot, sc, cx, cy = -38, .88, 56, 60
    ca, sa = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    T = lambda pts: [(cx + sc * (x * ca - y * sa), cy + sc * (x * sa + y * ca)) for x, y in pts]
    d = (8, -4)                                 # the depth of the plate, seen going back to the upper right

    def half(sg, y0, y1, bend=True):
        """One arm (sg -1 left, +1 right) between y0 and y1 (down is +y), with half the bend if asked."""
        if bend:
            a0, a1 = (180, 270) if sg < 0 else (270, 360)
            outer = ellipse_pts(0, 0, ro, ro, 12, a0=a0, a1=a1)
            inner = ellipse_pts(0, 0, ri, ri, 6, a0=a1, a1=a0)
            if sg < 0:
                return [(-ro, y1)] + outer + inner + [(-ri, y1)]
            return outer + [(ro, y1), (ri, y1)] + inner
        return [(sg * ro, y0), (sg * ro, y1), (sg * ri, y1), (sg * ri, y0)][::(-1 if sg > 0 else 1)]

    def sides(pts, col, op=1):
        dd = ''
        n = len(pts)
        for i in range(n):
            p, q = pts[i], pts[(i + 1) % n]
            mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
            if not _inside((mx + d[0] * .1, my + d[1] * .1), pts):
                quad = [p, q, (q[0] + d[0], q[1] + d[1]), (p[0] + d[0], p[1] + d[1])]
                dd += poly_d(quad if area(quad) > 0 else quad[::-1])
        return [path(dd, col, op)]

    out = [contact_shadow(art, 64, 114, 42, 5.5, .28)]
    parts = [(T(half(-1, 0, tip)), M('#e8303a', '#ffb0b0')), (T(half(1, 0, tip)), M('#2f6fe0', '#b8d0ff')),
             (T(half(-1, tip, arm, False)), STEELB), (T(half(1, tip, arm, False)), STEELB)]
    for pts, m in parts:                        # the side faces first, a deeper shade of each colour
        out += sides(pts, soft(m)['deep'])
    for (pts, m), steel in zip(parts, (False, False, True, True)):
        sm = soft(m)
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        out.append(path(poly_d(pts), lg(art, [(0, sm['hi'] if steel else sm['light']), (.5, sm['base']), (1, sm['shade'])],
                                         (min(xs), min(ys)), (max(xs), max(ys)))))
    for sg in (-1, 1):                          # the paint seam and the light flat end of each pole
        out.append(path(poly_d(strip_pts(T([(sg * ro, tip), (sg * ri, tip)]), 1.6)), '#1e2128', .7))
        e = T([(sg * ro, arm), (sg * ri, arm)])
        out.append(path(poly_d([e[0], e[1], (e[1][0] + d[0], e[1][1] + d[1]), (e[0][0] + d[0], e[0][1] + d[1])]), '#f4f6f9'))
    out.append(path(poly_d(strip_pts(T(ellipse_pts(0, 0, ro - 5, ro - 5, 14, a0=190, a1=300)), 3)), WHITE, .5))
    out.append(path(poly_d(strip_pts(T([(-ro + 5, 6), (-ro + 5, tip - 4)]), 3)), WHITE, .4))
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
    '1f529': nut_and_bolt, '2699': gear, '1f5dc': clamp, '2696': fitted(balance_scale, 'translate(64 64) scale(.86) translate(-64 -64)'), '1f9af': fitted(white_cane, 'translate(64 66) scale(0.92) translate(-64 -64)'), '1f517': link,
    '26d3-200d-1f4a5': broken_chain, '26d3': chains, '1fa9d': hook, '1f9f0': toolbox, '1f9f2': magnet, '1fa9c': ladder,
    '1fa8f': shovel,
}
