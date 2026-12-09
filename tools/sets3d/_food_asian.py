"""SavEmojis Color 3D (style B) — Asian food. One maker per emoji, each drawn from the real dish as it is served."""

from sets3d._food_k import *  # noqa: F401,F403
from sets3d._food_veg import rot_pts, scale_pts
from sets3d._food_dishes import steam, CERAMIC, METAL, LETTUCE, _glass_c

RICE = dict(hi='#ffffff', light='#ffffff', base='#f6f4ee', shade='#dcd6c8', deep='#a8a090', bounce='#d0cabc')
NORI = dict(hi='#5a7a5a', light='#344a38', base='#1e2e22', shade='#141e16', deep='#060a08', bounce='#1a261c')


def grains(art, cx, cy, rx, ry, n=14, seed=1, op=.8):
    """A few rice grains suggested on a white mound: small pale ovals with a soft shade under each."""
    out = []
    for i in range(n):
        a = (i * 137.5 + seed * 40) % 360
        d = ((i * 53 + seed * 17) % 100) / 100
        x, y = cx + math.cos(math.radians(a)) * rx * d ** .6, cy + math.sin(math.radians(a)) * ry * d ** .6
        rot = (i * 71) % 180
        out.append(ellipse(x + .5, y + .8, 2.8, 1.4, '#b8b0a0', .35 * op, rot))
        out.append(ellipse(x, y, 2.6, 1.3, '#ffffff', op, rot))
    return out


def chopsticks(art, p0, p1, q0, q1, color='#c8823a'):
    m = ramp(color)
    out = []
    for a, b in ((p0, p1), (q0, q1)):
        out.append(path(poly_d(strip([a, b], 4.2, 2.6)), side_gradient(art, m, a, b, 2.4)))
    return out


# ---------------------------------------------------------------- 🍱 bento box

def bento(art):
    out = [shadow(art, 64, 114, 58, 6, .3)]
    T = [(10, 54), (70, 26), (120, 46), (60, 80)]           # left, back, right, front corners of the top
    h = 18
    lac = ('#3a2420', '#1a0e0c')
    out.append(path(poly_d(r1([T[0], T[3], (T[3][0], T[3][1] + h), (T[0][0], T[0][1] + h)])),
                    art.lin([(0, '#5a2a24'), (1, '#2a1410')], 0, 0, 1, 0)))
    out.append(path(poly_d(r1([T[3], T[2], (T[2][0], T[2][1] + h), (T[3][0], T[3][1] + h)])),
                    art.lin([(0, '#2a1410'), (1, '#120806')], 0, 0, 1, 0)))
    out.append(path(poly_d(r1([T[0], T[1], T[2], T[3]])), art.lin([(0, '#6a3a30'), (1, '#2a1410')], 0, 0, 1, 1)))
    inner = [T[1], T[2], T[3], T[0]]
    def Q(u0, u1, v0, v1):
        return sub_quad(inner, u0, u1, v0, v1)
    # red lacquer compartments: rice (big), salmon, tamagoyaki, broccoli and a prawn
    cells = [(.05, .5, .05, .62), (.55, .95, .05, .45), (.55, .95, .5, .95), (.05, .5, .66, .95)]
    for c in cells:
        out.append(path(poly_d(r1(Q(*c))), art.lin([(0, '#7a0e10'), (1, '#c42a22')], 0, 0, 0, 1)))
    # rice with an umeboshi and black sesame
    rq = Q(.08, .47, .08, .6)
    out.append(path(sd(rq, .4), art.ball(RICE, .4, .3, .8)))
    cx, cy = sum(p[0] for p in rq) / 4, sum(p[1] for p in rq) / 4
    out += grains(art, cx, cy, 16, 8, 9, 2)
    out += sphere(art, cx + 2, cy - 1, 4.4, ramp('#d82a3a'), hl=.5, dots=1, edge=.2)
    # salmon
    sq = Q(.6, .92, .1, .42)
    sx, sy = sum(p[0] for p in sq) / 4, sum(p[1] for p in sq) / 4
    sal = [(sx - 10, sy + 3), (sx - 4, sy - 5), (sx + 8, sy - 6), (sx + 11, sy), (sx + 4, sy + 6)]
    out += solid(art, sal, ramp('#ff8a5a'), hl=.4, edge=.2)
    out += line(art, [(sx - 6, sy + 1), (sx + 2, sy - 3), (sx + 8, sy - 2)], 1.4, '#fff0e0', .8)
    # tamagoyaki: rolled omelette slices
    eq = Q(.6, .92, .55, .9)
    ex, ey = sum(p[0] for p in eq) / 4, sum(p[1] for p in eq) / 4
    for dx in (-6, 2):
        out += box(art, [(ex + dx - 4, ey - 4), (ex + dx + 2, ey - 6), (ex + dx + 6, ey - 2), (ex + dx, ey)], 5,
                   (art.lin([(0, '#fff2a0'), (1, '#ffd84a')]), '#f0b828', '#d89a18'))
    # broccoli and a prawn
    bq = Q(.08, .47, .7, .92)
    bx, by = sum(p[0] for p in bq) / 4, sum(p[1] for p in bq) / 4
    for dx, dy in ((-6, 0), (0, -2), (6, 0)):
        out.append(circle(bx + dx - 6, by + dy, 4.2, art.rad([(0, '#a8e070'), (1, '#2e7a24')], .4, .35, .7)))
    out.append(path(poly_d(strip([(bx + 4, by + 2), (bx + 8, by - 3), (bx + 13, by - 1), (bx + 14, by + 3)], 4.4, 2.4)),
                    art.lin([(0, '#ffb07a'), (1, '#ee5a2a')])))
    # the rim of the box catching the light
    out.append(path(poly_d(r1([T[0], T[3], T[2], (T[2][0] - 1, T[2][1] + 1.6), (T[3][0], T[3][1] + 1.8),
                               (T[0][0] + 1, T[0][1] + 1.6)])), '#a86a5a', .6))
    return out


# ---------------------------------------------------------------- 🍘 rice cracker

def rice_cracker(art):
    m = dict(hi='#ffd8a0', light='#e8a050', base='#c4762a', shade='#9a5418', deep='#5e2e08', bounce='#a8601e')
    out = [shadow(art, 64, 104, 54, 7, .3)]
    cx, cy, rx, ry, h = 64, 60, 52, 34, 9
    side = ellipse_pts(cx, cy, rx, ry, 30, a0=0, a1=180) + ellipse_pts(cx, cy + h, rx, ry, 30, a0=180, a1=0)
    out.append(path(poly_d(r1(ellipse_pts(cx, cy + h, rx, ry, 30, a0=0, a1=180) + ellipse_pts(cx, cy, rx, ry, 30, a0=180,
                                                                                            a1=0))),
                    art.lin([(0, m['shade']), (1, m['deep'])], 0, 0, 0, 1)))
    top = ellipse_pts(cx, cy, rx, ry, 36)
    out.append(ellipse(cx, cy, rx, ry, art.ball(m, .4, .32, .8)))
    for x, y in ((40, 50), (56, 44), (80, 46), (92, 60), (46, 70), (72, 76), (34, 62), (88, 74), (62, 60)):
        out.append(ellipse(x, y, 2.4, 1.4, '#7a3e0c', .45))
    out.append(_glass_e(art, cx, cy, rx, ry, '#ffc880', .45, 1))
    # the strip of nori wrapped round it
    band = [(54, cy - ry - 1), (78, cy - ry + 1), (80, cy + ry + h + .5), (56, cy + ry + h - .5)]
    nori = clip([(54, 20), (78, 20), (80, 110), (56, 110)], top + [(cx + rx, cy + h), (cx - rx, cy + h)])
    out.append(path(poly_d(r1(clip([(54, 20), (78, 20), (80, 110), (56, 110)], side))), '#0e1610'))
    out.append(path(poly_d(r1(clip([(54, 20), (78, 20), (80, 110), (56, 110)], top))),
                    art.lin([(0, '#3a5a40'), (.5, '#1e2e22'), (1, '#0e1610')], 0, 0, 1, 0)))
    out += line(art, [(58, 32), (59, 60), (60, 88)], 2, '#6a8a6a', .5)
    return out


def _glass_e(art, cx, cy, rx, ry, tint, hl=.42, dots=0):
    from kit3d import glass as g
    return g(art, ellipse_pts(cx, cy, rx, ry, 32), tint, hl=hl, rim=.2, edge=.3, dots=dots,
             element=lambda f: ellipse(cx, cy, rx, ry, f))


# ---------------------------------------------------------------- 🍙 rice ball

def rice_ball(art):
    out = [shadow(art, 64, 118, 48, 5, .3)]
    tri = [(64, 12), (80, 18), (106, 62), (114, 94), (104, 112), (64, 116), (24, 112), (14, 94), (22, 62), (48, 18)]
    out.append(path(sd(tri), art.ball(RICE, .4, .3, .85)))
    out += grains(art, 64, 58, 34, 34, 18, 3)
    out.append(coat(art, tri, '#ffffff', hl=.35, edge=.3))
    nori = [(36, 76), (92, 76), (98, 116), (64, 118), (30, 116)]
    nori = clip(smooth_pts(r1(tri), 4), [(0, 74), (128, 74), (128, 128), (0, 128)])
    nori = [(x, y) for x, y in nori if x > 34 and x < 94] or nori
    band = clip(smooth_pts(r1(tri), 4), [(36, 72), (92, 72), (96, 128), (32, 128)])
    out.append(path(poly_d(r1(band)), art.lin([(0, '#3a5a40'), (.45, '#1e2e22'), (1, '#0a120c')], 0, 0, 1, 1)))
    out += line(art, [(40, 80), (42, 96), (44, 110)], 2.2, '#6a8a6a', .5)
    return out


# ---------------------------------------------------------------- 🍚 cooked rice

def cooked_rice(art):
    glaze = dict(hi='#ffffff', light='#e8f0fa', base='#b8cce6', shade='#7a98c8', deep='#3a5a98', bounce='#8aa4d0')
    out = [shadow(art, 64, 118, 46, 6, .3)]
    out += vbody(art, 64, [(62, 54), (96, 52), (114, 40), (120, 32)], glaze, e=.22, hl=.42, dots=1)
    out.append(path(poly_d(r1(ellipse_pts(64, 78, 52.5, 11.5, 24, a0=0, a1=180) + ellipse_pts(64, 86, 50, 11, 24, a0=180,
                                                                                            a1=0))), '#2e58a0', .8))
    out.append(ellipse(64, 62, 54, 12, art.lin([(0, '#c8d8ee'), (1, '#ffffff')])))
    # the heaped rice rising well above the rim, its foot hidden by the front lip
    mound = [(14, 64), (18, 46), (36, 30), (64, 24), (92, 30), (110, 46), (114, 64)] + \
        ellipse_pts(64, 62, 50, 10.5, 12, a0=0, a1=180)[1:-1]
    out.append(path(sd(mound, .9), art.ball(RICE, .4, .3, .8)))
    out += grains(art, 64, 44, 40, 16, 22, 4)
    out.append(coat(art, mound, '#ffffff', hl=.35, edge=.2, k=.9))
    out.append(path(poly_d(r1(ellipse_pts(64, 62, 54, 12, 24, a0=0, a1=180) + ellipse_pts(64, 60.5, 51.5, 10.8, 24, a0=180,
                                                                                         a1=0))), '#f4f8fd'))
    return out


# ---------------------------------------------------------------- 🍛 curry rice

def curry_rice(art):
    out = [shadow(art, 64, 112, 60, 7, .3)]
    out += plate(art, 64, 80, 60, 26, well=.78)
    # the curry: a glossy brown sauce with carrot and potato chunks, the rice mound beside it
    cur = [(40, 82), (52, 70), (76, 66), (104, 72), (114, 84), (100, 96), (72, 100), (48, 96)]
    out.append(path(sd(cur), art.rad([(0, '#d0883a'), (.6, '#a85a1a'), (1, '#6a3008')], .45, .4, .7)))
    for x, y, c in ((70, 78, '#ff8a2a'), (90, 84, '#f6e0b0'), (60, 88, '#f6e0b0'), (98, 76, '#ff8a2a'), (80, 92, '#8a3a1a')):
        out += box(art, [(x - 5, y - 3), (x + 2, y - 5), (x + 6, y - 1), (x - 1, y + 1)], 4,
                   (art.lin([(0, lighter(c, .3)), (1, c)]), deeper(c, .15), deeper(c, .3)))
    out.append(ellipse(84, 72, 14, 3, '#ffd8a0', .4))
    mound = [(14, 80), (20, 62), (34, 52), (52, 54), (64, 66), (62, 86), (40, 94), (20, 92)]
    out += solid(art, mound, RICE, lc=(.4, .3), r=.85, hl=.35, edge=.2)
    out += grains(art, 38, 70, 16, 12, 12, 5)
    out.append(path(sd([(56, 64), (64, 66), (66, 80), (62, 88), (54, 84)], .8), '#a85a1a', .9))
    return [group(out, 'translate(64 76) scale(1.12) translate(-64 -76)')]


# ---------------------------------------------------------------- 🍜 steaming bowl

def steaming_bowl(art):
    glaze = dict(hi='#ffa090', light='#e84a3a', base='#c42a20', shade='#961c14', deep='#5a0c08', bounce='#a82418')
    out = [shadow(art, 64, 126, 44, 6, .3)]
    out += steam(art, ((44, 24, 0), (64, 30, 1.2), (84, 24, 2.4)), 40, 1)
    out += chopsticks(art, (72, 52), (118, 12), (78, 54), (124, 20), '#c8823a')
    # the foot ring the bowl stands on
    out.append(path(poly_d(lathe(64, [(112, 25), (121, 24)], e=.22, smooth=False)), art.tube(glaze, 40, 0, 88, 0, user=True)))
    out += vbody(art, 64, [(56, 56), (90, 54), (110, 44), (116, 33)], glaze, e=.22, hl=.45, dots=1)
    out.append(path(poly_d(r1(ellipse_pts(64, 68, 52.5, 11.5, 24, a0=0, a1=180) + ellipse_pts(64, 71, 52, 11.4, 24, a0=180,
                                                                                            a1=0))), '#ffd27a', .9))
    out.append(ellipse(64, 56, 54, 12, art.lin([(0, '#ffb0a0'), (1, '#a01c14')])))
    # the broth, noodles, half an egg, a slice of narutomaki, green onion, nori
    out.append(ellipse(64, 57, 50, 10.5, art.rad([(0, '#ffd890'), (.6, '#e8a04a'), (1, '#9a5a1a')], .45, .4, .6)))
    for k in range(5):
        pts = [(26 + k * 6 + t * 50, 57 + 6 * math.sin(t * 9 + k) * (1 - abs(t - .5)) - 3 + k * 1.2) for t in
               (i / 10 for i in range(11))]
        out.append(path(poly_d(strip(pts, 2.4, 2.4)), '#fff0b0', .9))
    out.append(ellipse(46, 54, 10, 6, '#ffffff'))
    out.append(ellipse(47, 54, 5.5, 3.4, art.rad([(0, '#ffd84a'), (1, '#f08a10')], .45, .4, .6)))
    out.append(ellipse(80, 55, 8, 4.6, '#ffffff'))
    out.append(path(poly_d(strip([(80, 55), (82, 53), (84, 55), (82, 57), (78, 55), (80, 51), (86, 53)], 1.4, 1)),
                    '#f0608a'))
    for x, y in ((62, 52), (68, 60), (56, 61), (92, 58), (36, 60)):
        out.append(ellipse(x, y, 2.4, 1.6, '#62bb3c'))
        out.append(ellipse(x, y, 1, .6, '#d8f8b0'))
    out.append(path(poly_d(r1([(92, 40), (104, 44), (102, 58), (90, 55)])), '#1e2e22'))
    return out


# ---------------------------------------------------------------- 🍝 spaghetti

def spaghetti(art):
    out = [shadow(art, 64, 112, 60, 7, .3)]
    out += plate(art, 64, 80, 60, 26, well=.78)
    # a nest of spaghetti: strands winding round the heap, tomato sauce on top, basil
    nest = [(18, 82), (24, 66), (44, 56), (64, 52), (86, 56), (106, 66), (110, 84), (96, 96), (64, 100), (32, 96)]
    out.append(path(sd(nest), art.ball(dict(hi='#fffbd0', light='#fff0a0', base='#f6d870', shade='#dcb048', deep='#a07a20',
                                           bounce='#e0b850'), .4, .3, .8)))
    for k in range(9):
        r0 = 10 + k * 4.5
        pts = [(64 + r0 * 1.15 * math.cos(math.radians(a + k * 40)), 76 + r0 * .5 * math.sin(math.radians(a + k * 40)))
               for a in range(0, 200, 25)]
        pts = [p for p in pts if inside(p, smooth_pts(r1(nest), 3))]
        if len(pts) > 2:
            out += line(art, pts, 2.2, '#c89a38', .5)
            out += line(art, [(x - .8, y - 1.2) for x, y in pts], 1.4, '#fffbe0', .6)
    sauce = [(40, 66), (52, 56), (70, 54), (88, 60), (92, 70), (80, 78), (60, 80), (44, 76)]
    out += solid(art, sauce, ramp('#d8301e'), lc=(.38, .3), r=.8, hl=.5, dots=1, edge=.2)
    for x, y in ((56, 62), (74, 66), (66, 72), (82, 62)):
        out.append(ellipse(x, y, 3, 2, '#a01810', .6))
    for b, t in (((62, 58), (74, 46)), ((64, 58), (52, 46))):
        out += leaf_c(art, b, t, 9, ramp('#3e9a2e'), bend=.1, veins=0, hl=.3)
    return out


# ---------------------------------------------------------------- 🍠 roasted sweet potato

def sweet_potato(art):
    skin = dict(hi='#e8a0b0', light='#b05a72', base='#8a3450', shade='#6a2238', deep='#3a0c1c', bounce='#7a2c44')
    flesh = dict(hi='#fff6c0', light='#ffe07a', base='#ffc23a', shade='#f09a1e', deep='#c0680a', bounce='#e89a2a')
    out = [shadow(art, 64, 112, 54, 5, .3)]
    out += steam(art, ((52, 22, 0), (72, 26, 1.4)), 46, 1)
    body = [(10, 84), (16, 70), (36, 58), (64, 52), (92, 54), (112, 62), (120, 76), (110, 92), (84, 102), (52, 104),
            (24, 100)]
    out.append(path(sd(body), art.ball(skin, .4, .3, .8)))
    out += line(art, [(30, 94), (60, 98), (96, 92)], 2.4, '#3a0c1c', .3)
    # split open along the top: the golden flesh, steaming
    split = [(24, 72), (40, 62), (64, 56), (90, 58), (106, 66), (96, 76), (64, 80), (36, 80)]
    out.append(path(sd(split), art.ball(flesh, .4, .4, .8)))
    out.append(path(sd([(26, 72), (40, 64), (64, 58), (90, 60), (104, 66), (90, 66), (64, 64), (40, 68)], .8), '#c0680a', .35))
    for x, y in ((48, 70), (70, 70), (86, 68)):
        out.append(ellipse(x, y, 5, 2, '#fff6c0', .6))
    out.append(coat(art, body, '#e890a8', hl=.35, edge=.3))
    return out


# ---------------------------------------------------------------- 🍢 oden

def oden(art):
    out = [shadow(art, 60, 122, 34, 4, .25)]
    A, B = (24, 124), (100, 4)
    out.append(path(poly_d(strip([A, B], 4.4, 3.4)), art.lin([(0, '#f6dcae'), (.5, '#d8b07a'), (1, '#9a7040')], 0, 0, 1, 0)))
    # simmered in dashi, bottom to top: a thick disc of daikon, a fish ball, a triangle of konjac
    daikon = dict(hi='#fff4d8', light='#f4dca8', base='#e2bc78', shade='#c89a52', deep='#8a6024', bounce='#d4a860')
    c = lerp(A, B, .2)
    out.append(path(poly_d(r1(ellipse_pts(c[0] + 2, c[1] + 6, 23, 19, 24, a0=0, a1=180) +
                              ellipse_pts(c[0], c[1], 23, 19, 24, a0=180, a1=0))),
                    art.lin([(0, daikon['shade']), (1, daikon['deep'])], 0, 0, 1, 0)))
    out.append(ellipse(c[0], c[1], 23, 19, art.ball(daikon, .4, .35, .85)))
    out.append(ellipse(c[0], c[1], 17, 13.5, '#fff4d0', .25))
    out += line(art, [(c[0] - 12, c[1] - 2), (c[0] - 4, c[1] - 8)], 2.4, '#ffffff', .6)
    out.append(path(poly_d(strip([lerp(A, B, .11), lerp(A, B, .29)], 4.4, 4.4)), '#9a7040', .0))
    c = lerp(A, B, .5)
    out += sphere(art, c[0], c[1], 18, dict(hi='#f4cc98', light='#d49a5a', base='#ae6e2e', shade='#86501c', deep='#4a2a0a',
                                            bounce='#985c24'), hl=.45, dots=1, edge=.3)
    for dx, dy in ((-6, 4), (5, -6), (8, 6), (-2, 10), (-9, -5)):
        out.append(circle(c[0] + dx, c[1] + dy, 1.2, '#5a3210', .5))
    c = lerp(A, B, .79)
    tri = rounded_pts([(c[0] - 4, c[1] - 26), (c[0] + 26, c[1] + 14), (c[0] - 26, c[1] + 12)], 7, 3)
    konjac = dict(hi='#d0ccc8', light='#9a948e', base='#6e6862', shade='#544e48', deep='#2a2622', bounce='#625c56')
    out += solid(art, tri, konjac, lc=(.38, .3), r=.85, hl=.45, dots=1, edge=.3, poly=True)
    for dx, dy in ((-10, 8), (-3, -10), (4, 2), (12, 10), (-6, 0), (2, 12), (-14, 12), (8, -2), (-1, -3), (16, 13)):
        out.append(circle(c[0] + dx, c[1] + dy, 1.1, '#2a2420', .7))
    out.append(path(poly_d(strip([lerp(A, B, .93), B], 3.6, 3.4)), '#c8a070'))
    return out


# ---------------------------------------------------------------- 🍣 sushi

def sushi(art):
    out = [shadow(art, 64, 112, 56, 6, .3)]
    # a salmon nigiri: an oval block of rice, the slice of salmon draped over it, the white lines of fat
    rice = [(16, 86), (22, 72), (50, 60), (96, 58), (114, 68), (112, 88), (96, 100), (48, 104), (24, 100)]
    out += solid(art, rice, RICE, lc=(.4, .3), r=.85, hl=.3, edge=.25)
    out += grains(art, 64, 92, 40, 8, 14, 6)
    fish = [(8, 72), (20, 56), (50, 44), (88, 40), (114, 48), (122, 62), (112, 70), (84, 70), (50, 76), (22, 82)]
    out.append(path(sd(fish), art.ball(dict(hi='#ffd0b0', light='#ffa070', base='#ff7a44', shade='#e8582a', deep='#a83414',
                                            bounce='#f0683a'), .4, .3, .85)))
    for t in (.15, .32, .5, .68, .85):
        a = lerp((14, 70), (116, 52), t)
        out += line(art, [(a[0] - 6, a[1] - 10), (a[0], a[1]), (a[0] + 4, a[1] + 8)], 3.6, '#ffffff', .95)
    out.append(coat(art, fish, '#ffb090', hl=.5, dots=1, edge=.3))
    return out


# ---------------------------------------------------------------- 🍤 fried shrimp

def fried_shrimp(art):
    batter = dict(hi='#fff4c0', light='#ffd87a', base='#f2b440', shade='#d08a20', deep='#8a5208', bounce='#dc9a2a')
    out = [shadow(art, 62, 114, 50, 5, .3)]
    A, K, B = (16, 100), (78, 106), (90, 42)

    def P(t, k=0):
        x = (1 - t) ** 2 * A[0] + 2 * t * (1 - t) * K[0] + t * t * B[0]
        y = (1 - t) ** 2 * A[1] + 2 * t * (1 - t) * K[1] + t * t * B[1]
        dx = 2 * (1 - t) * (K[0] - A[0]) + 2 * t * (B[0] - K[0])
        dy = 2 * (1 - t) * (K[1] - A[1]) + 2 * t * (B[1] - K[1])
        n = math.hypot(dx, dy)
        return x - dy / n * k, y + dx / n * k, dx / n, dy / n
    # the tail: a short bare shell segment coming out of the batter, then the red fan
    bx, by, ux, uy = P(1)
    nx, ny = -uy, ux
    seg = [(bx + nx * 5 - ux * 2, by + ny * 5 - uy * 2), (bx + nx * 4.4 + ux * 9, by + ny * 4.4 + uy * 9),
           (bx - nx * 4.4 + ux * 9, by - ny * 4.4 + uy * 9), (bx - nx * 5 - ux * 2, by - ny * 5 - uy * 2)]
    out.append(path(poly_d(r1(rounded_pts(seg, 2, 2))), art.lin([(0, '#ffb08a'), (1, '#e0603a')], 0, 0, 1, 1)))
    out += line(art, [(bx + nx * 4 + ux * 4, by + ny * 4 + uy * 4), (bx - nx * 4 + ux * 4, by - ny * 4 + uy * 4)], 1.4,
                '#a83a1a', .5)
    fx, fy = bx + ux * 8, by + uy * 8
    fan = [(fx + nx * 3.5, fy + ny * 3.5), (fx + nx * 16 + ux * 17, fy + ny * 16 + uy * 17),
           (fx + nx * 6 + ux * 25, fy + ny * 6 + uy * 25), (fx + ux * 18, fy + uy * 18),
           (fx - nx * 6 + ux * 25, fy - ny * 6 + uy * 25), (fx - nx * 16 + ux * 17, fy - ny * 16 + uy * 17),
           (fx - nx * 3.5, fy - ny * 3.5)]
    out.append(path(sd(fan, .5), art.lin([(0, '#ff8a5a'), (.5, '#e83a1e'), (1, '#9a1a0a')], 0, 0, 1, 1)))
    for sg in (1, -1):
        out += line(art, [(fx + ux * 2, fy + uy * 2), (fx + nx * 8 * sg + ux * 14, fy + ny * 8 * sg + uy * 14)], 1.4,
                    '#ffc0a0', .6)
    # the body curled in a crisp, bumpy panko batter, thickest at the head end
    side = []
    for sg in (1, -1):
        row = []
        for i in range(41):
            t = i / 40
            w = (14.5 - 5 * t) * (max(0, 1 - ((.12 - t) / .12) ** 2) ** .5 if t < .12 else 1)
            if t > .9:
                w *= 1 - (t - .9) * 3.5
            w *= 1 + .1 * abs(math.sin(t * 46 + (0 if sg > 0 else 1.3)))
            x, y, _, _ = P(t, w * sg)
            row.append((x, y))
        side.append(row)
    body = side[0] + side[1][::-1]
    out.append(path(poly_d(r1(body)), art.ball(batter, .38, .3, .8)))
    for i in range(26):
        t = .06 + .84 * i / 26
        x, y, _, _ = P(t, ((i * 7) % 5 - 2) * 3.4)
        out.append(ellipse(x, y, 2.6, 1.8, '#fff6d0' if i % 2 else '#b87414', .6, i * 37))
    out.append(coat(art, body, '#ffe0a0', hl=.38, edge=.3, poly=True))
    return out


# ---------------------------------------------------------------- 🍥 fish cake with swirl

def fish_cake(art):
    out = [shadow(art, 64, 104, 54, 7, .3)]
    cx, cy, R = 64, 58, 50
    # a slice of narutomaki: a white disc with a scalloped rim and the pink spiral
    def scal(r, yk, oy=0):
        return [(cx + (r + (2.6 if i % 2 else 0)) * math.cos(math.radians(i * 10)),
                 cy + oy + (r + (2.6 if i % 2 else 0)) * yk * math.sin(math.radians(i * 10))) for i in range(36)]
    out.append(path(sd(scal(R, .7, 10), .8), art.lin([(0, '#e8e2dc'), (1, '#a8a098')], 0, 0, 0, 1)))
    top = scal(R, .7)
    out.append(path(sd(top, .8), art.ball(dict(hi='#ffffff', light='#ffffff', base='#f8f4f0', shade='#ddd4cc', deep='#a8a098',
                                              bounce='#d0c8c0'), .4, .3, .8)))
    sp = []
    for i in range(60):
        t = i / 59
        a = t * 2.4 * 360
        r = 4 + t * 30
        sp.append((cx + r * math.cos(math.radians(a)), cy + r * .7 * math.sin(math.radians(a))))
    out.append(path(poly_d(strip(sp, 3.5, 8, per=1)), art.lin([(0, '#ff8ab0'), (1, '#e0407a')], 0, 0, 1, 1)))
    out.append(_glass_e(art, cx, cy, R, R * .7, '#ffffff', .4, 0))
    return out


# ---------------------------------------------------------------- 🥮 moon cake

def moon_cake(art):
    m = dict(hi='#ffe0a8', light='#eab066', base='#c8843a', shade='#a2621e', deep='#64360a', bounce='#b0702a')
    out = [shadow(art, 64, 108, 56, 7, .3)]
    cx, cy, rx, ry, h = 64, 54, 50, 30, 22
    def scal(oy):
        return [(cx + (rx + (2.4 if i % 2 else -.6)) * math.cos(math.radians(i * 15)),
                 cy + oy + (ry + (1.5 if i % 2 else -.4)) * math.sin(math.radians(i * 15))) for i in range(24)]
    front = [p for p in scal(0) if p[1] >= cy - .5]
    front.sort(key=lambda p: p[0])
    sideband = [(x, y + h) for x, y in front[::-1]] + front
    out.append(path(sd(sideband, .6), art.tube(m, cx - rx, 0, cx + rx, 0, user=True)))
    out.append(path(sd(sideband, .6), art.lin([(0, '#64360a', 0), (1, '#64360a', .35)], 0, cy, 0, cy + ry + h, user=True)))
    for i in range(12):
        x = cx - rx + 6 + i * 8
        yy = cy + ry * (1 - ((x - cx) / rx) ** 2) ** .5
        out += line(art, [(x, yy + 3), (x, yy + h - 2)], 2.4, '#64360a', .25)
    out.append(path(sd(scal(0), .8), art.ball(m, .42, .34, .8)))
    # the pressed pattern on top: a ring of petals round a square seal
    out.append(ellipse(cx, cy, rx - 8, ry - 5, '#a2621e', .4))
    out.append(ellipse(cx - .8, cy - .6, rx - 10, ry - 6.5, art.ball(m, .45, .38, .8)))
    for i in range(12):
        a = i * 30
        x, y = cx + (rx - 15) * math.cos(math.radians(a)), cy + (ry - 9) * math.sin(math.radians(a))
        out.append(ellipse(x + .6, y + .8, 4.6, 2.8, '#7a4210', .4, a))
        out.append(ellipse(x, y, 4.2, 2.4, '#f6c880', .7, a))
    sq = [(cx - 12, cy), (cx, cy - 8), (cx + 12, cy), (cx, cy + 8)]
    out.append(path(poly_d(r1([(x + .8, y + 1) for x, y in sq])), '#7a4210', .45))
    out.append(path(poly_d(r1(sq)), art.lin([(0, '#ffe0a8'), (1, '#c8843a')], 0, 0, 1, 1)))
    out.append(path(poly_d(r1(scale_pts(sq, .45, (cx, cy)))), '#a2621e', .6))
    out.append(_glass_e(art, cx, cy, rx, ry, '#ffd8a0', .38, 0))
    return out


# ---------------------------------------------------------------- 🍡 dango

def dango(art):
    out = [shadow(art, 64, 120, 30, 4, .25)]
    out.append(path(poly_d(strip([(28, 124), (100, 4)], 3.6, 3)), art.lin([(0, '#f0d0a0'), (1, '#b88a5a')], 0, 0, 1, 0)))
    for (x, y), c in (((48, 90), '#8ad06a'), ((64, 63), '#fbf6ea'), ((80, 36), '#ff9ab8')):
        m = dict(ramp(c), hi=lighter(c, .7))
        if c == '#fbf6ea':
            m = dict(hi='#ffffff', light='#ffffff', base='#f6f0e2', shade='#dcd0bc', deep='#a8987c', bounce='#d0c4ae')
        out.append(circle(x + 1.5, y + 3, 17, art.fade('#3a2a1a', .35)))
        out += sphere(art, x, y, 17, m, hl=.45, dots=0, edge=.3)
    return out


# ---------------------------------------------------------------- 🥟 dumpling

def dumpling(art):
    dough = dict(hi='#ffffff', light='#fff6e2', base='#f0dcb4', shade='#d0b07c', deep='#8a6a3a', bounce='#c8a874')
    out = [shadow(art, 64, 110, 58, 6, .3)]
    # a gyoza: a plump crescent, the sealed edge folded into pleats along the top ridge, the pleats fanning down the
    # near side, the flat bottom crisp and golden from the pan

    def ridge(t):
        return 10 + 108 * t, 80 - 40 * math.sin(math.pi * t) ** .8
    top = []
    for i in range(29):
        t = i / 28
        x, y = ridge(t)
        bump = 3.6 * abs(math.sin(7 * math.pi * t))
        top.append((x, y - bump))
    body = top + [(120, 84), (108, 98), (64, 106), (20, 98), (8, 84)]
    out.append(path(sd(body, .8), art.ball(dough, .42, .32, .85)))
    out.append(tone(art, body, [(0, '#d07a20', 0), (.62, '#d07a20', 0), (.8, '#c8701a', .75), (1, '#8a4808', 1)],
                    (64, 40), (64, 106), k=.8))
    for k in range(1, 7):
        t = k / 7
        x, y = ridge(t)
        end = lerp((x, y), (64 + (x - 64) * .5, 104), .5)
        mid = lerp((x, y), end, .5)
        out += line(art, [(x, y - 1), (mid[0] + (x - 64) * .04, mid[1]), end], 3.6, '#9a8058', .7)
        out += line(art, [(x - 4, y + 1), (mid[0] - 4 + (x - 64) * .04, mid[1]), (end[0] - 3, end[1] - 2)], 2.4, '#ffffff', .8)
    out.append(coat(art, body, '#ffffff', hl=.35, edge=.3, k=.8))
    return out


# ---------------------------------------------------------------- 🥠 fortune cookie

def fortune_cookie(art):
    m = dict(hi='#fff0b8', light='#f8d078', base='#e8aa44', shade='#c8822a', deep='#86500e', bounce='#d08e32')
    out = [shadow(art, 64, 110, 54, 6, .3)]
    # the folded cookie: two rounded wings bent round a crease, the slip of paper sticking out
    body = [(10, 74), (18, 52), (40, 38), (64, 50), (88, 38), (110, 52), (118, 74), (100, 94), (78, 98), (64, 86), (50, 98),
            (28, 94)]
    out.append(path(sd(body), art.ball(m, .4, .3, .8)))
    out += line(art, [(64, 52), (62, 70), (64, 86)], 5, '#86500e', .45)
    out.append(blob(art, 40, 64, 18, 14, '#fff6d0', .45))
    out.append(blob(art, 90, 64, 16, 13, '#fff6d0', .35))
    out.append(path(poly_d(r1([(54, 72), (114, 92), (112, 102), (52, 80)])), art.lin([(0, '#ffffff'), (1, '#e4e2dc')], 0, 0, 0, 1)))
    out.append(path(poly_d(r1([(80, 84), (98, 90), (97, 92), (79, 86)])), '#d84a4a', .7))
    out.append(path(poly_d(r1([(80, 82), (94, 86)] + [(93, 87), (79, 83)])), '#d84a4a', 0))
    out.append(path(sd(body[5:10], .8), m['base']))
    out.append(coat(art, body, '#ffd890', hl=.4, edge=.3))
    return out


# ---------------------------------------------------------------- 🥡 takeout box

def takeout_box(art):
    out = [shadow(art, 64, 120, 46, 6, .3)]
    # the wire handle
    hp = [(30, 44)] + [(64 - 34 * math.cos(math.radians(a)), 44 - 36 * math.sin(math.radians(a))) for a in range(10, 171, 20)] + [(98, 44)]
    out.append(path(poly_d(strip(hp, 2.6, 2.6)), art.lin([(0, '#eef1f5'), (1, '#6a7280')], 0, 0, 1, 0)))
    # white folded paperboard: a box widening to the top, the four flaps folded in
    L, R = [(26, 46), (60, 56), (60, 118), (36, 110)], [(60, 56), (104, 44), (94, 108), (60, 118)]
    out.append(path(poly_d(r1(L)), art.lin([(0, '#ffffff'), (1, '#e6e8ec')], 0, 0, 1, 1)))
    out.append(path(poly_d(r1(R)), art.lin([(0, '#d8dce2'), (1, '#a8b0bc')], 0, 0, 1, 1)))
    out.append(path(poly_d(r1([(26, 46), (52, 26), (60, 50), (60, 56)])), art.lin([(0, '#ffffff'), (1, '#e0e4ea')], 0, 0, 1, 1)))
    out.append(path(poly_d(r1([(60, 56), (60, 50), (82, 20), (104, 44)])), art.lin([(0, '#eef0f4'), (1, '#c4cad2')], 0, 0, 1, 1)))
    out.append(path(poly_d(r1([(52, 26), (82, 20), (70, 36), (60, 50)])), '#bfc6d0'))
    # the red pagoda stamp
    pg = [(76, 78), (86, 74), (84, 70), (88, 64), (80, 66), (78, 62), (74, 66), (68, 68), (72, 72), (70, 76)]
    out.append(path(sd(pg, .5), '#d8302a', .9))
    for y in (82, 90):
        out.append(path(poly_d(r1([(68, y), (88, y - 6), (88, y - 4), (68, y + 2)])), '#d8302a', .9))
    out.append(path(poly_d(r1([(60, 56), (61, 56), (61, 118), (60, 118)])), '#ffffff', .8))
    return out


DRAW = {
    '1f371': bento,
    '1f358': rice_cracker,
    '1f359': rice_ball,
    '1f35a': cooked_rice,
    '1f35b': curry_rice,
    '1f35c': steaming_bowl,
    '1f35d': spaghetti,
    '1f360': sweet_potato,
    '1f362': oden,
    '1f363': sushi,
    '1f364': fried_shrimp,
    '1f365': fish_cake,
    '1f96e': moon_cake,
    '1f361': dango,
    '1f95f': dumpling,
    '1f960': fortune_cookie,
    '1f961': takeout_box,
}
