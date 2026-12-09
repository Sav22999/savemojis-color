"""SavEmojis Color 3D (style B) — bread, pastry, cheese and meat. One maker per emoji, each drawn from the real food."""

from sets3d_b._food_k import *  # noqa: F401,F403
from sets3d_b._food_veg import rot_pts, scale_pts

CRUST = dict(hi='#ffe0a8', light='#f2b866', base='#d98f3e', shade='#b56a24', deep='#7a4012', bounce='#c27a34')
DARK_CRUST = dict(hi='#f6c890', light='#d8904a', base='#b4682a', shade='#8e4a18', deep='#5a2a0a', bounce='#9e5622')
CRUMB = dict(hi='#ffffff', light='#fffaf0', base='#fbefd8', shade='#ecd8b4', deep='#c8a878', bounce='#e0c89c')


def _rope(pts, w, per=6):
    """The outline of a round rope of width w along a smooth curve (closed=False)."""
    curve = smooth_pts(pts, per, closed=False)
    return r1(strip_pts(curve, w, w)), curve


# ---------------------------------------------------------------- 🍞 bread

def bread(art):
    out = [shadow(art, 66, 110, 54, 6, .3)]
    # the loaf: one silhouette from the cut end at the front left to the domed back end
    loaf = [(18, 106), (15, 72), (14, 56), (22, 42), (38, 34), (54, 26), (78, 18), (100, 20), (113, 30), (115, 44),
            (111, 56), (110, 86), (96, 96), (72, 106)]
    out.append(path(sd(loaf, .8), art.ball(CRUST, .5, .25, .9)))
    out.append(tone(art, loaf, [(0, '#5a2a08', 0), (.55, '#5a2a08', 0), (1, '#5a2a08', .3)], (60, 40), (100, 100), k=.8))
    out.append(coat(art, loaf, '#ffd090', hl=.42, edge=.35, k=.8, hl_shift=(14, -6)))
    # the cut end: the pale crumb inside a thin crust rim, domed at the top like the tin loaf
    face = [(20, 104), (19, 70), (18, 58), (24, 47), (38, 41), (52, 42), (62, 50), (66, 60), (72, 64), (73, 100)]
    out.append(path(sd(face, .8), art.lin([(0, '#c27a34'), (1, '#8e4a18')], 0, 0, 1, 1)))
    inner = [(24, 100), (23.5, 70), (23, 60), (28, 51), (39, 46), (50, 47), (58, 53), (61, 61), (68, 66), (68.5, 97)]
    out.append(path(sd(inner, .8), art.rad([(0, '#fffdf6'), (.6, '#fbefd8'), (1, '#e8d0a4')], .4, .35, .8)))
    for x, y, r in ((34, 64, 1.6), (48, 72, 2), (40, 86, 1.4), (58, 84, 1.8), (30, 92, 1.2), (54, 60, 1.3), (62, 74, 1.2)):
        out.append(ellipse(x, y, r * 1.3, r, '#d8bc8a', .6))
    return out


# ---------------------------------------------------------------- 🥐 croissant

def croissant(art):
    out = [shadow(art, 64, 110, 54, 6, .3)]
    # one crescent, the five rolls bulging on its outline, the tips tucked down
    body = [(9, 100), (11, 88), (18, 76), (28, 70), (34, 60), (44, 52), (52, 44), (64, 38), (76, 44), (84, 52), (94, 60),
            (100, 70), (110, 76), (117, 88), (119, 100), (110, 101), (100, 94), (90, 92), (78, 96), (64, 98), (50, 96),
            (38, 92), (28, 94), (18, 101)]
    out.append(path(sd(body), art.ball(CRUST, .45, .32, .85)))
    # the grooves between the rolls, deepest at the outline notches
    for top, bot in (((28, 70), (30, 94)), ((44, 52), (44, 94)), ((84, 52), (84, 94)), ((100, 70), (98, 94))):
        mid = ((top[0] + bot[0]) / 2 + (2 if top[0] < 64 else -2), (top[1] + bot[1]) / 2)
        out += line(art, [top, mid, bot], 5.6, '#5a2404', .72)
    # the crown of each roll catches the light
    for x, y, rx, ry, a in ((64, 60, 11, 16, 0), (40, 66, 6, 11, 25), (88, 66, 6, 11, -25), (20, 86, 5, 7, 40),
                            (108, 86, 5, 7, -40)):
        out.append(blob(art, x - 2, y - 3, rx, ry, '#fff0c0', .55, a))
    out.append(tone(art, body, [(0, '#4a1e04', 0), (.62, '#4a1e04', 0), (1, '#4a1e04', .35)], (64, 40), (64, 101)))
    out.append(coat(art, body, '#ffd090', hl=.45, dots=1, edge=.35))
    return out


# ---------------------------------------------------------------- 🥖 baguette

def baguette(art):
    out = [shadow(art, 64, 112, 56, 5, .28)]
    body = [(14, 114), (7, 104), (10, 92), (36, 66), (68, 38), (98, 14), (110, 8), (121, 13), (121, 26), (96, 54),
            (64, 84), (34, 110), (23, 117)]
    out.append(path(sd(body), art.ball(CRUST, .4, .3, .85)))
    # the scores (grignes): pale, open cuts with a raised lip of crust
    for t in (.18, .36, .54, .72):
        c = lerp((18, 100), (112, 22), t)
        a, b = (c[0] - 10, c[1] - 2), (c[0] + 4, c[1] - 14)
        cut = [a, lerp(a, b, .5), b]
        out += line(art, [(p[0] + 2.4, p[1] + 2.6) for p in cut], 7, '#7a3a0a', .4)
        out += line(art, cut, 6.4, '#f8e4b8', .95)
        out += line(art, [(p[0] - 1.6, p[1] - 1.4) for p in cut], 2.2, '#fff6e0', .8)
    out.append(tone(art, body, [(0, '#4a1e04', 0), (.55, '#4a1e04', 0), (1, '#4a1e04', .3)], (50, 50), (80, 90)))
    out.append(coat(art, body, '#ffd090', hl=.42, dots=0, edge=.35))
    return out


# ---------------------------------------------------------------- 🫓 flatbread

def flatbread(art):
    m = dict(hi='#fff0c8', light='#f6d08a', base='#e4a854', shade='#c47e30', deep='#7e4a16', bounce='#d4944a')
    out = [shadow(art, 64, 108, 58, 6, .28)]
    # naan fresh from the tandoor: a teardrop puffed in big bubbles, each bubble charred dark on top, brushed with
    # butter and scattered with chopped coriander; a second naan under it
    tear = [(-60, 6), (-54, -14), (-36, -28), (-8, -34), (24, -32), (48, -20), (62, -2), (56, 16), (32, 28), (0, 32),
            (-32, 28), (-52, 18)]
    under = rot_pts([(72 + x * .9, 50 + y * .66) for x, y in tear], 12, (72, 50))
    out.append(path(sd([(x + .5, y + 4) for x, y in under]), '#8a5420'))
    out.append(path(sd(under), art.ball(m, .42, .32, .85)))
    top = rot_pts([(62 + x, 72 + y * .74) for x, y in tear], -8, (62, 72))
    out.append(path(sd([(x + .5, y + 4.5) for x, y in top]), art.lin([(0, '#c8904a'), (1, '#7a4418')], 0, 0, 0, 1)))
    out.append(path(sd(top), art.ball(m, .42, .32, .85)))
    for x, y, r, a in ((30, 70, 7, -10), (50, 58, 6, 15), (78, 60, 8, 20), (44, 86, 6.5, -20), (70, 86, 5, 10),
                       (96, 72, 6, -15), (62, 72, 4.5, 0), (22, 84, 4, 10), (88, 90, 4, 0)):
        out.append(blob(art, x, y, r * 1.9, r * 1.1, '#a85e1e', .65, a, mid=.65))
        out.append(blob(art, x - r * .5, y + r * .45, r * .9, r * .45, '#fff4d8', .7, a))
        out.append(blob(art, x + r * .25, y - r * .2, r * 1.15, r * .7, '#3a1604', .95, a + 15, mid=.5))
    for x, y, a in ((40, 66, 30), (58, 82, -20), (86, 68, 50), (72, 54, -40), (34, 80, 10), (98, 84, -30), (54, 70, 70)):
        out.append(ellipse(x, y, 2.6, 1.4, '#3e8a2a', rot=a))
    out.append(coat(art, top, '#fff0c8', hl=.45, dots=1, edge=.3))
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
    from kit3d_b import glass as g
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
    # the fat cap along one side and the marbling
    fat = [(16, 76), (12, 58), (22, 38), (46, 26), (76, 24), (78, 30), (50, 32), (30, 42), (22, 58), (26, 76)]
    out.append(path(sd(fat, .8), art.lin([(0, '#ffffff'), (1, '#f0dccc')], 0, 0, 1, 1)))
    for pts in (((40, 52), (56, 58), (70, 54)), ((60, 70), (78, 66), (96, 70)), ((84, 44), (96, 50), (104, 60)),
                ((36, 70), (46, 76))):
        out += line(art, list(pts), 2.6, '#ffd8d8', .7)
    # the bone of a T-bone? no: a plain sirloin, glossy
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
        out.append(path(poly_d(r1([(x + 1, y + 3) for x, y in strip_])), '#5a1408', .3))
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
