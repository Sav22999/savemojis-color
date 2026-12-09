"""SavEmojis Color 3D (style B) — bread, pastry, cheese and meat. One maker per emoji, each drawn from the real food."""

from sets3d._food_k import *  # noqa: F401,F403
from sets3d._food_veg import rot_pts, scale_pts

CRUST = dict(hi='#ffe0a8', light='#f2b866', base='#d98f3e', shade='#b56a24', deep='#7a4012', bounce='#c27a34')
DARK_CRUST = dict(hi='#f6c890', light='#d8904a', base='#b4682a', shade='#8e4a18', deep='#5a2a0a', bounce='#9e5622')
CRUMB = dict(hi='#ffffff', light='#fffaf0', base='#fbefd8', shade='#ecd8b4', deep='#c8a878', bounce='#e0c89c')


def _rope(pts, w, per=6):
    """The outline of a round rope of width w along a smooth curve (closed=False)."""
    curve = smooth_pts(pts, per, closed=False)
    return r1(strip_pts(curve, w, w)), curve


# ---------------------------------------------------------------- 🍞 bread

def bread(art):
    D = (42, -24)                                     # the depth of the loaf, towards the back right

    def mv(pts, k=1.0, dx=4, dy=4):
        return [(x + D[0] * k + dx, y + D[1] * k + dy) for x, y in pts]
    # the front face: a rectangular body, the dome mushrooming slightly over the sides
    face = mv([(16, 106), (15, 66), (11, 63), (9, 54), (14, 42), (26, 34), (40, 32), (54, 34), (65, 42), (70, 54),
               (68, 63), (64, 66), (63, 106)], 0)
    back = mv(face, 1)
    out = [shadow(art, 70, 112, 54, 6, .3)]
    # the whole loaf: front face, both side walls and the dome swept back
    sil = [face[0], face[1], face[2], face[3], face[4], face[5], back[5], back[6], back[7], back[8], back[9], back[10],
           back[11], back[12], face[12]]
    out.append(path(sd(sil, .7), art.lin([(0, '#e8a050'), (1, '#9a5420')], 0, 0, 1, 1)))
    # the right side wall, in shade, under the overhanging lip
    side = [face[12], face[11], back[11], back[12]]
    out.append(path(poly_d(side), art.lin([(0, '#b46a28'), (.7, '#c88038'), (1, '#a05a20')], 0, 0, 1, 0)))
    out += line(art, [face[11], back[11]], 4, '#5a2a0a', .45)
    # the domed top crust, golden-brown and glossy
    top = face[2:12] + back[2:12][::-1]
    top = [face[2], face[3], face[4], face[5], face[6], face[7], face[8], face[9], face[10], face[11],
           back[11], back[10], back[9], back[8], back[7], back[6], back[5], back[4]]
    out.append(path(sd(top, .7), art.lin([(0, '#f4c070'), (.5, '#d88a3a'), (1, '#9a5018')], 0, 0, 1, 1)))
    out.append(rtone(art, top, '#ffe8b0', .7, mv([(40, 36)], .5)[0], 30, sx=1.6, sy=.6, rot=-30))
    out.append(coat(art, sil, '#ffd8a0', hl=0, dots=0, edge=.35, k=.7))
    # the cut face: a thin crust border round the pale crumb
    out.append(path(sd(face, .7), art.lin([(0, '#c87a34'), (1, '#8a4a18')], 0, 0, 1, 1)))
    crumb = scale_pts(face, .9, (face[0][0] + 23.5, face[0][1] - 34))
    out.append(path(sd(crumb, .7), art.rad([(0, '#fffdf6'), (.6, '#fbefd8'), (1, '#e6cc9c')], .42, .38, .8)))
    for x, y, r in ((26, 60, 1.6), (40, 70, 2), (32, 86, 1.4), (50, 82, 1.8), (24, 96, 1.2), (48, 54, 1.3), (56, 70, 1.2),
                    (38, 48, 1.2), (44, 96, 1.4), (58, 92, 1.1)):
        out.append(ellipse(x + 4, y + 4, r * 1.3, r, '#d8bc8a', .6))
    out.append(blob(art, 34, 50, 12, 6, '#ffffff', .5, -10))
    return out


# ---------------------------------------------------------------- 🥐 croissant

def croissant(art):
    out = [shadow(art, 64, 114, 56, 6, .3)]
    C = (64, 104)

    def pl(r, a):                                     # seen a little from above: the crescent slightly flattened
        x, y = polar(0, 0, r, a)
        return C[0] + x, C[1] + y * .88

    def rm(a):                                        # the band's middle radius: the tips curl in
        return 47 - 9 * (abs(a + 90) / 90) ** 2

    def th(a):                                        # its thickness: full in the middle, small at the tips
        return 55 * (1 - .74 * (abs(a + 90) / 92) ** 1.4)

    def lf(x, y, t):
        return x + (y - x) * t

    def seg(a0, a1):
        sg = 1 if a1 > a0 else -1
        bump = .09 * th((a0 + a1) / 2)
        pts = []
        for i in range(5):
            t = i / 4
            a = lf(a0, a1, t)
            pts.append(pl(rm(a) + th(a) / 2 + bump * math.sin(math.pi * t), a))
        for i in range(1, 4):
            u = i / 4
            r = lf(rm(a1) + th(a1) / 2, rm(a1) - th(a1) / 2, u)
            pts.append(pl(r, a1 + sg * 3.5 * math.sin(math.pi * u)))
        for i in range(5):
            t = 1 - i / 4
            a = lf(a0, a1, t)
            pts.append(pl(rm(a) - th(a) / 2 - bump * .5 * math.sin(math.pi * t), a))
        for i in range(1, 4):
            u = i / 4
            r = lf(rm(a0) - th(a0) / 2, rm(a0) + th(a0) / 2, u)
            pts.append(pl(r, a0 - sg * 3.5 * math.sin(math.pi * u)))
        return pts
    edges = [14, 37, 58, 77, 93]
    segs = [(-90 - 14, -90 + 14)]
    for e0, e1 in zip(edges, edges[1:]):
        segs += [(-90 + e0, -90 + e1), (-90 - e0, -90 - e1)]
    for a0, a1 in segs[::-1]:
        pts = seg(a0, a1)
        am = (a0 + a1) / 2
        ctr = pl(rm(am), am)
        # the deep groove: each roll's shadow falls on the one tucked under it
        out.append(path(sd(scale_pts(pts, 1.07, (ctr[0], ctr[1] - 1))), art.fade('#4a1a02', .55)))
        out.append(path(sd(pts), art.rad([(0, '#ffdc96'), (.3, '#f2b058'), (.68, '#cc7426'), (1, '#7e380a')],
                                         .5, .42, .62)))
        # the crest of the roll: a deeper-baked brown ridge, a glossy streak beside it
        ridge = [pl(rm(am) + k * th(am) * .4, am) for k in (-1, 0, 1)]
        out += line(art, ridge, th(am) * .22 + 2, '#a8520f', .3)
        gl = [pl(rm(am) + k * th(am) * .28, am - (a1 - a0) * .2) for k in (-.2, .5, 1)]
        out += line(art, gl, th(am) * .06 + 1, '#fff4d6', .75)
    return out


# ---------------------------------------------------------------- 🥖 baguette

def baguette(art):
    gold = dict(hi='#ffe8b0', light='#f4c070', base='#dc9442', shade='#b46a22', deep='#74380c', bounce='#c27a34')
    out = [shadow(art, 64, 114, 56, 5, .28)]
    A, B, W = (12, 114), (118, 14), 15
    L = math.dist(A, B)
    ux, uy = (B[0] - A[0]) / L, (B[1] - A[1]) / L
    nx, ny = -uy, ux

    def P(t, k):
        return A[0] + ux * L * t + nx * W * k, A[1] + uy * L * t + ny * W * k
    # a long slim loaf with tapered, rounded ends
    prof = [(.02 + .96 * t, (1 - (2 * t - 1) ** 4) ** .5) for t in (i / 14 for i in range(1, 14))]
    body = [P(0, 0)] + [P(t, w) for t, w in prof] + [P(1, 0)] + [P(t, -w) for t, w in prof[::-1]]
    out.append(path(sd(body, .7), art.tube(gold, *P(.5, -1), *P(.5, 1), user=True)))
    # five grignes along the top: a darker slash, its pale raised lip curling over it
    for i in range(5):
        t0 = .15 + i * .175
        c0, c1 = P(t0 - .085, .35), P(t0 + .085, -.35)
        mid = lerp(c0, c1, .5)
        slash = [c0, (mid[0] + nx * 4, mid[1] + ny * 4), c1, (mid[0] - nx * 2.4, mid[1] - ny * 2.4)]
        out.append(path(sd(slash, .6), art.lin([(0, '#8a4410'), (1, '#c87a32')], 0, 0, 1, 1)))
        lip = [c0, (mid[0] - nx * 2.4, mid[1] - ny * 2.4), c1, (mid[0] - nx * 7, mid[1] - ny * 7)]
        out.append(path(sd(lip, .6), art.lin([(0, '#fff4d8'), (1, '#f0d29a')], 0, 0, 1, 1)))
    # a dusting of flour
    for t, k in ((.12, -.5), (.3, .55), (.42, -.6), (.6, .5), (.74, -.45), (.86, .4), (.22, .1), (.52, -.2), (.68, .15)):
        x, y = P(t, k)
        out.append(blob(art, x, y, 4, 2.4, '#ffffff', .6))
    out.append(tone(art, body, [(0, '#4a1e04', 0), (.6, '#4a1e04', 0), (1, '#4a1e04', .28)], (50, 50), (80, 90)))
    out.append(coat(art, body, '#ffd8a0', hl=.42, dots=0, edge=.35))
    return out


# ---------------------------------------------------------------- 🫓 flatbread

def flatbread(art):
    m = dict(hi='#fff4d6', light='#fadc9c', base='#eec070', shade='#d09040', deep='#8a5420', bounce='#dca458')
    out = [shadow(art, 64, 108, 58, 6, .3)]
    # naan seen from above at an angle: a wide, thin, slightly irregular teardrop; a second one under it, offset
    tear = [(-62, 1), (-54, -7), (-40, -15), (-18, -25), (8, -32), (32, -31), (52, -22), (61, -6), (60, 9), (50, 23),
            (28, 31), (2, 29), (-22, 21), (-42, 13), (-55, 7)]

    def flat(cx, cy, k, rot):
        return rot_pts([(cx + x * k, cy + y * k * .8) for x, y in tear], rot, (cx, cy))
    under = flat(68, 72, .92, -6)
    top = flat(63, 62, .96, -10)
    for pts, dy in ((under, 3), (top, 3.2)):
        # the thin edge: a narrow band of darker crust below the face
        out.append(path(sd([(x, y + dy) for x, y in pts]), art.lin([(0, '#c88a44'), (1, '#8a5020')], 0, 0, 0, 1)))
        out.append(path(sd(pts), art.ball(m, .42, .32, .85)))
        # a slightly darker, crisper rim round the soft middle
        inner = scale_pts(pts, .9, (sum(x for x, _ in pts) / len(pts), sum(y for _, y in pts) / len(pts)))
        out.append(f'<path d="{sd(pts)}{sd(inner[::-1])}" fill="#b8722c" fill-opacity=".25" fill-rule="evenodd"/>')
    # the top naan's puffed pale bubbles, of all sizes, most toasted golden-brown in uneven patches on their crests
    for i, (x, y, rx, ry, a) in enumerate(((22, 62, 6, 4, -20), (40, 50, 10, 6, -15), (64, 42, 7, 4.5, 0), (86, 40, 9, 5, 10),
                                           (102, 52, 5, 3.6, 20), (38, 72, 8, 4.6, -5), (60, 62, 11, 6.5, -12),
                                           (84, 60, 7, 4.4, 15), (100, 70, 4.6, 3.4, 0), (52, 82, 6, 3.8, -20),
                                           (76, 80, 9, 5, 5), (28, 80, 4, 3, 0), (94, 84, 4, 2.8, 10))):
        out.append(blob(art, x + rx * .2, y + ry * .55, rx * 1.4, ry * 1.2, '#8a5420', .3, a, mid=.5))
        out.append(blob(art, x, y, rx * 1.3, ry * 1.25, '#fff8e8', .85, a, mid=.55))
        if i % 4 != 3:
            ox, oy = (i * 37 % 7 - 3) * rx * .08, -ry * .25
            out.append(blob(art, x + ox, y + oy, rx * 1.05, ry * .8, '#a85a18', .95, a + 25, mid=.65))
            out.append(blob(art, x + ox + rx * .25, y + oy - ry * .1, rx * .5, ry * .4, '#4a1e04', .85, a - 20, mid=.5))
    out.append(coat(art, top, '#fff0c8', hl=.4, dots=1, edge=.3))
    return out


# ---------------------------------------------------------------- 🥨 pretzel

def pretzel(art):
    m = dict(hi='#f0a868', light='#c87232', base='#9e4c18', shade='#7a3410', deep='#4a1c06', bounce='#8a4018')
    out = [shadow(art, 64, 116, 50, 5, .3)]
    loop = [(64, 54), (82, 36), (98, 30), (110, 42), (110, 66), (98, 92), (78, 106), (64, 108), (50, 106), (30, 92),
            (18, 66), (18, 42), (30, 30), (46, 36), (64, 54)]
    arm_l = [(64, 54), (54, 66), (46, 80), (40, 96)]
    arm_r = [(64, 54), (74, 66), (82, 80), (88, 96)]
    w = 16
    whole, c_loop = _rope(loop, w)
    fill = art.rad([(0, m['hi']), (.3, m['light']), (.62, m['base']), (.88, m['shade']), (1, m['deep'])], 46, 40, 82,
                   user=True)
    out.append(path(poly_d(whole), fill))
    out += line(art, [(p[0] - 3, p[1] - 3) for p in c_loop[4:-4:3]], 4, '#ffd0a0', .35, per=2)
    # the arms cross over the loop: a soft shadow under each, then the arm
    for arm, off in ((arm_r, 1), (arm_l, -1)):
        shp, ca = _rope(arm, w)
        out.append(path(poly_d(r1([(x + 1.5, y + 3) for x, y in shp])), '#2a0c02', .35))
        out.append(path(poly_d(shp), fill))
        out += line(art, [(p[0] - 3, p[1] - 2) for p in ca[1:-1]], 3.6, '#ffd0a0', .35, per=2)
        e = arm[-1]
        out.append(ellipse(e[0], e[1] + 1, w * .5, w * .32, m['base']))
    out.append(coat(art, whole, '#ffb070', poly=True, hl=.4, dots=1, edge=.3))
    # coarse salt
    for x, y, a in ((34, 40, 20), (24, 60, -30), (40, 98, 10), (70, 104, 40), (100, 82, -20), (104, 48, 30), (88, 36, -10),
                    (60, 62, 0), (50, 84, 30), (80, 84, -30), (96, 66, 15)):
        out.append(path(poly_d(r1(rot_pts([(x - 2, y - 1.6), (x + 2.2, y - 1.8), (x + 1.8, y + 1.8), (x - 2, y + 1.4)], a,
                                          (x, y)))), '#ffffff', .95))
    return out


# ---------------------------------------------------------------- 🥯 bagel

def bagel(art):
    m = dict(hi='#ffe0a8', light='#f0b060', base='#d48a3a', shade='#ae6420', deep='#6e3a0e', bounce='#bc7430')
    cx, cy, rx, ry, h = 64, 56, 52, 32, 16
    out = [shadow(art, 64, 102, 54, 7, .3)]
    side = ellipse_pts(cx, cy, rx, ry, 30, a0=180, a1=360) + ellipse_pts(cx, cy + h, rx, ry, 30, a0=0, a1=180)
    out.append(path(poly_d(r1(side)), art.lin([(0, m['shade']), (.4, m['base']), (1, m['deep'])], 0, cy, 0, cy + ry + h,
                                              user=True)))
    out.append(ellipse(cx, cy, rx, ry, art.rad([(0, m['shade']), (.3, m['base']), (.6, m['light']), (.78, m['hi']),
                                                (.92, m['base']), (1, m['shade'])], .5, .5, .52)))
    out.append(ellipse(cx, cy, rx, ry, art.lin([(0, '#ffffff', .15), (.5, '#ffffff', 0), (1, '#4a1e04', .25)], 0, 0, 1, 1)))
    # the hole: the far inner wall lit, the near one in shade
    out.append(ellipse(cx, cy + 1, 21, 12, art.lin([(0, '#5a2a08'), (.5, '#2a1004'), (1, '#8e4c18')])))
    out.append(ellipse(cx, cy + 5, 14, 6.5, '#ffffff'))
    out.append(ellipse(cx, cy + 5, 14, 6.5, art.lin([(0, '#7a4012', .6), (1, '#7a4012', 0)])))
    for x, y, a in ((34, 46, -20), (52, 36, 10), (78, 36, -10), (96, 46, 25), (40, 70, 30), (90, 70, -30), (64, 76, 0),
                    (30, 58, 60), (100, 58, -60), (64, 34, 0)):
        out.append(ellipse(x + .4, y + .8, 2.8, 1.5, '#7a4012', .4, a))
        out.append(ellipse(x, y, 2.6, 1.4, '#fff6e0', rot=a))
    out.append(_glass_e(art, cx, cy, rx, ry))
    return out


def _glass_e(art, cx, cy, rx, ry, tint='#ffd8a0', hl=.42, dots=0):
    from kit3d import glass as g
    return g(art, ellipse_pts(cx, cy, rx, ry, 32), tint, hl=hl, rim=.2, edge=.3, dots=dots,
             element=lambda f: ellipse(cx, cy, rx, ry, f))


# ---------------------------------------------------------------- 🥞 pancakes

def pancakes(art):
    m = dict(hi='#ffe4b0', light='#f6c070', base='#e09a44', shade='#bc742a', deep='#7e4614', bounce='#c8843a')
    out = [shadow(art, 64, 116, 58, 6, .3)]
    out += plate(art, 64, 104, 58, 14)
    for i in range(4):
        y = 92 - i * 13
        rx = 46 - i * .8
        side = ellipse_pts(64, y - 8, rx, 13, 24, a0=180, a1=360) + ellipse_pts(64, y, rx, 13, 24, a0=0, a1=180)
        out.append(path(poly_d(r1(side)), art.lin([(0, '#fff0c8'), (.35, '#f4d498'), (.75, '#d8a050'), (1, '#9a6020')],
                                                  0, y - 8, 0, y + 13, user=True)))
        out.append(path(poly_d(r1(ellipse_pts(64, y - 3, rx + .4, 13, 24, a0=10, a1=170))), '#a86a28', .25))
    top_y = 92 - 3 * 13 - 8
    out.append(ellipse(64, top_y, 45, 13, art.ball(m, .42, .35, .8)))
    # syrup over the top and running down the sides, the pat of butter
    syrup = [(28, top_y - 2), (40, top_y - 9), (64, top_y - 11), (88, top_y - 8), (100, top_y), (98, top_y + 14),
             (94, top_y + 26), (90, top_y + 14), (82, top_y + 10), (74, top_y + 24), (70, top_y + 12), (52, top_y + 11),
             (42, top_y + 30), (38, top_y + 10), (30, top_y + 6)]
    out.append(path(sd(syrup, .8), art.lin([(0, '#d87a1a', .92), (.6, '#a84a0c', .92), (1, '#7a2a04', .95)], 0, 0, 0, 1)))
    out.append(ellipse(56, top_y - 3, 14, 3, '#ffd090', .55))
    out += box(art, [(58, top_y - 14), (74, top_y - 16), (78, top_y - 10), (60, top_y - 8)], 6,
               (art.lin([(0, '#fffbd8'), (1, '#fff0a0')]), '#f6e078', '#e0c450'))
    out.append(coat(art, ellipse_pts(64, top_y + 10, 46, 36, 24), '#ffe0a0', poly=True, hl=.35, edge=0, dots=1))
    return out


# ---------------------------------------------------------------- 🧇 waffle

def waffle(art):
    m = dict(hi='#ffe8b8', light='#f8c878', base='#e6a24a', shade='#c27e2c', deep='#86501a', bounce='#cc8a3a')
    out = [shadow(art, 64, 112, 56, 6, .3)]
    T = [(12, 58), (62, 30), (116, 56), (66, 86)]       # left, back, right, front corners of the top face
    face = [T[3], T[0], T[1], T[2]]
    h = 12
    out.append(path(poly_d(r1([T[0], T[3], (T[3][0], T[3][1] + h), (T[0][0], T[0][1] + h)])),
                    art.lin([(0, m['base']), (1, m['shade'])], 0, 0, 1, 0)))
    out.append(path(poly_d(r1([T[3], T[2], (T[2][0], T[2][1] + h), (T[3][0], T[3][1] + h)])),
                    art.lin([(0, m['shade']), (1, m['deep'])], 0, 0, 1, 0)))
    out.append(path(poly_d(r1([T[0], T[1], T[2], T[3]])), art.lin([(0, m['hi']), (.6, m['light']), (1, m['base'])],
                                                              0, 0, 1, 1)))
    n = 5
    grid = [T[1], T[2], T[3], T[0]]
    for i in range(n):
        for j in range(n):
            u0, u1 = (i + .18) / n, (i + .82) / n
            v0, v1 = (j + .18) / n, (j + .82) / n
            q = sub_quad(grid, u0, u1, v0, v1)
            out.append(path(poly_d(r1(q)), art.lin([(0, '#8a4e14'), (.5, '#b06a24'), (1, '#e6a24a')], 0, 0, 0, 1)))
            out.append(path(poly_d(r1([q[3], q[2], lerp(q[2], q[1], .25), lerp(q[3], q[0], .25)])), '#ffe0a0', .55))
    out.append(coat(art, [T[0], T[1], T[2], T[3]], '#ffe0a0', poly=True, hl=.38, edge=.2))
    out += box(art, [(56, 50), (70, 47), (76, 53), (60, 56)], 6, (art.lin([(0, '#fffbd8'), (1, '#fff0a0')]), '#f6e078',
                                                               '#e0c450'))
    return out


# ---------------------------------------------------------------- 🧀 cheese wedge

def cheese(art):
    m = dict(hi='#fff6c0', light='#ffe27a', base='#ffcc3a', shade='#f0aa1e', deep='#c4800c', bounce='#e8a82a')
    out = [shadow(art, 64, 110, 56, 6, .3)]
    A, B, C = (14, 70), (110, 44), (100, 66)        # the top triangle: tip at the left, back and front of the rind
    h = 38
    front = [A, C, (C[0], C[1] + h), (A[0], A[1] + h - 6)]
    rind = [C, B, (B[0], B[1] + h), (C[0], C[1] + h)]
    out.append(path(poly_d(r1(rounded_pts(front, 2.5))), art.lin([(0, m['light']), (.6, m['base']), (1, m['shade'])],
                                                              0, 0, 1, 1)))
    out.append(path(poly_d(r1(rounded_pts(rind, 2.5))), art.lin([(0, '#f0a82a'), (1, '#c47c10')], 0, 0, 1, 0)))
    out.append(path(poly_d(r1(rounded_pts([A, B, C], 3))), art.lin([(0, m['hi']), (1, m['light'])], 0, 0, 1, 1)))
    # the holes of an Emmental: oval hollows, the shade at the top inner edge, the light at the bottom
    for x, y, r in ((34, 90, 8), (62, 86, 10), (86, 98, 7.5), (50, 100, 4), (88, 80, 5), (22, 82, 3.6)):
        out.append(ellipse(x, y, r, r * .85, art.lin([(0, '#8a5206'), (.55, '#d08a14'), (1, '#ffe27a')])))
    for x, y, r in ((50, 62, 7), (80, 56, 5.5), (98, 52, 3.6)):
        out.append(ellipse(x, y, r, r * .45, art.lin([(0, '#a0640a'), (1, '#ffe27a')])))
    for x, y, r in ((104, 64, 4), (106, 92, 5)):
        out.append(ellipse(x, y, r * .45, r * .9, art.lin([(0, '#a0640a'), (1, '#f0b84a')], 0, 0, 1, 0)))
    out.append(path(poly_d(r1([A, C, (C[0], C[1] + 1.8), (A[0] + 2, A[1] + 1.8)])), WHITE, .45))
    out.append(coat(art, front + [], '#fff0a0', poly=True, hl=.38, edge=.25))
    return out


# ---------------------------------------------------------------- 🍖 meat on bone

BONE = dict(hi='#ffffff', light='#fffdf6', base='#f4ead8', shade='#d8c6a8', deep='#a08868', bounce='#c8b494')
ROAST = dict(hi='#f8a878', light='#d06a3a', base='#a8441e', shade='#843012', deep='#4e1606', bounce='#923a18')


def _bone_end(art, x, y, a, s=1.0):
    pts = rot_pts([(x - 6 * s, y), (x - 10 * s, y - 7 * s), (x - 4 * s, y - 13 * s), (x + 4 * s, y - 9 * s),
                   (x + 10 * s, y - 13 * s), (x + 16 * s, y - 6 * s), (x + 12 * s, y + 2 * s), (x + 16 * s, y + 9 * s),
                   (x + 10 * s, y + 15 * s), (x + 3 * s, y + 10 * s), (x - 4 * s, y + 13 * s), (x - 10 * s, y + 7 * s)],
                  a, (x, y))
    return solid(art, pts, BONE, lc=(.35, .3), r=.85, hl=.4, edge=.3, k=.9)


def meat_on_bone(art):
    out = [shadow(art, 64, 112, 54, 5, .3)]
    out += stem_c(art, [(22, 86), (64, 64), (106, 42)], 12, 12, BONE)
    out += _bone_end(art, 104, 40, -28, .95)
    out += _bone_end(art, 22, 88, 152, .95)
    meat = [(30, 72), (36, 52), (52, 36), (72, 30), (90, 36), (98, 50), (96, 68), (84, 86), (64, 98), (42, 100), (30, 92)]
    out.append(path(sd(meat), art.ball(ROAST, .38, .3, .8)))
    out += line(art, [(44, 50), (62, 42), (80, 42)], 4, '#ffb080', .35)
    out += line(art, [(40, 84), (60, 82), (82, 70)], 3, '#4e1606', .3)
    out.append(coat(art, meat, '#f08a5a', hl=.48, dots=1, edge=.35))
    return out


# ---------------------------------------------------------------- 🍗 poultry leg

def poultry_leg(art):
    m = dict(hi='#ffd8a0', light='#f0a850', base='#d47e26', shade='#ac5a14', deep='#6a3006', bounce='#ba6a1e')
    out = [shadow(art, 60, 114, 50, 5, .3)]
    out += stem_c(art, [(76, 62), (94, 38), (104, 26)], 10, 9, BONE)
    knob = rot_pts([(100, 30), (98, 20), (104, 12), (112, 14), (118, 10), (124, 18), (120, 26), (122, 34), (114, 38),
                    (106, 36)], 0, (110, 24))
    out += solid(art, knob, BONE, lc=(.35, .3), r=.85, hl=.4, edge=.3, k=.9)
    leg = [(14, 92), (14, 70), (26, 50), (46, 38), (66, 40), (80, 52), (82, 66), (72, 82), (56, 98), (36, 108), (20, 104)]
    out.append(path(sd(leg), art.ball(m, .38, .3, .8)))
    # the crispy skin: a few bumps of crust, darker roasted patches
    for x, y, r in ((36, 58, 6), (54, 52, 5), (30, 80, 5), (50, 74, 6), (66, 64, 4.5), (42, 94, 4.5), (24, 68, 3.5)):
        out.append(blob(art, x + 1, y + 1.5, r, r * .8, '#7a3806', .35))
        out.append(blob(art, x - 1, y - 1.5, r * .7, r * .55, '#ffe0a8', .55))
    out.append(coat(art, leg, '#ffc070', hl=.45, dots=1, edge=.35))
    return out


# ---------------------------------------------------------------- 🥩 cut of meat

def cut_of_meat(art):
    m = dict(hi='#ffa0a0', light='#f05a5e', base='#cc2a3a', shade='#a41a2c', deep='#6a0a18', bounce='#b42234')
    out = [shadow(art, 64, 110, 56, 6, .3)]
    top = [(12, 58), (22, 38), (46, 26), (76, 24), (104, 32), (118, 50), (114, 70), (96, 84), (66, 90), (36, 86), (16, 76)]
    out.append(path(sd([(x + 1, y + 11) for x, y in top]), art.lin([(0, '#a41a2c'), (1, '#5a0812')], 0, 0, 0, 1)))
    out.append(path(sd([(x + 1, y + 11) for x, y in top[5:]] + [(x + 1, y + 2) for x, y in top[5:][::-1]]),
                    art.lin([(0, '#fff6ec'), (1, '#e8d0b8')], 0, 0, 0, 1), .0))
    out.append(path(sd(top), art.ball(m, .4, .35, .82)))
    # a thick fat cap along the outer edge (on the top and down the side wall) and a fine marbling
    rim_o = top[8:] + top[:6]
    rim_i = [lerp(p, (70, 62), .2) for p in rim_o[::-1]]
    out.append(path(sd([(x + 1, y + 11) for x, y in top[8:] + top[:6]] + [(x, y) for x, y in rim_o[::-1]], .8),
                    art.lin([(0, '#f6e8da'), (1, '#c8a890')], 0, 0, 0, 1)))
    out.append(path(sd(rim_o + rim_i, .8), art.lin([(0, '#ffffff'), (1, '#f0dccc')], 0, 0, 1, 1)))
    for pts in (((40, 50), (50, 56), (62, 52), (70, 56)), ((56, 72), (68, 66), (80, 70), (92, 66)),
                ((80, 42), (92, 48), (100, 58)), ((36, 66), (46, 72), (54, 70)), ((52, 42), (60, 44)),
                ((92, 70), (104, 64)), ((70, 80), (84, 78)), ((62, 52), (64, 62), (58, 68)), ((88, 52), (84, 60), (88, 66))):
        out += line(art, list(pts), 1.8, '#ffe2e2', .8)
    out.append(coat(art, top, '#ff8a8a', hl=.45, dots=1, edge=.3))
    return out


# ---------------------------------------------------------------- 🥓 bacon

def bacon(art):
    out = [shadow(art, 64, 112, 54, 5, .26)]
    for dy, dx in ((-18, -4), (14, 4)):
        def wave(t, off):
            x = 10 + dx + t * 108
            y = 64 + dy + 8 * math.sin(t * math.pi * 2.6 + .4) + off - t * 6
            return x, y
        top = [wave(i / 16, -12) for i in range(17)]
        bot = [wave(i / 16, 12) for i in range(17)][::-1]
        strip_ = top + bot
        out.append(shadow(art, 66 + dx, 64 + dy + 18, 50, 4, .14))
        out.append(path(poly_d(r1(strip_)), art.lin([(0, '#e8504a'), (1, '#a8241e')], 0, 0, 0, 1)))
        for off, w, c in ((-6, 4, '#fff2e6'), (3, 2.6, '#ffd8cc'), (8.5, 2.2, '#fff2e6')):
            pts = [wave(i / 16, off) for i in range(17)]
            out.append(path(poly_d(strip(pts[::2], w, w * .8)), c, .9))
        for off in (-10, 10):
            pts = [wave(i / 16, off) for i in range(17)]
            out.append(path(poly_d(strip(pts[::2], 3.4, 3)), '#7a1810', .35))
        out.append(path(poly_d(r1(strip_)), art.lin([(0, '#ffffff', .25), (.4, '#ffffff', 0), (1, '#3a0804', .2)], 0, 0, 0, 1)))
    return out


DRAW = {
    '1f35e': bread,
    '1f950': croissant,
    '1f956': baguette,
    '1fad3': flatbread,
    '1f968': pretzel,
    '1f96f': bagel,
    '1f95e': pancakes,
    '1f9c7': waffle,
    '1f9c0': cheese,
    '1f356': meat_on_bone,
    '1f357': poultry_leg,
    '1f969': cut_of_meat,
    '1f953': bacon,
}
