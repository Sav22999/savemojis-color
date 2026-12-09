"""SavEmojis Color 3D (style B) — prepared food and dishes (fries to canned food). One maker per emoji, each drawn from
the real dish, its real container and how it is served."""

from sets3d._food_k import *  # noqa: F401,F403
from sets3d._food_veg import rot_pts, scale_pts
from sets3d._food_bread import CRUST, CRUMB

METAL = dict(hi='#ffffff', light='#eef1f5', base='#c4cad3', shade='#8e97a4', deep='#59616e', bounce='#a4acb8')
IRON = dict(hi='#8a929e', light='#5a616c', base='#3a3f48', shade='#262a31', deep='#121418', bounce='#30353d')
CERAMIC = dict(hi='#ffffff', light='#ffffff', base='#f1f3f6', shade='#cdd3dc', deep='#8e98a8', bounce='#c4cbd6')
FRY = dict(hi='#fff6b8', light='#ffe07a', base='#f6c445', shade='#dc9e26', deep='#a86a10', bounce='#e2ac36')
LETTUCE = ramp('#62bb3c')
TOMATO_RED = ramp('#e8352c')


def frills(art, pts, w, m, op=1.0, amp=3.0):
    """A frilly leaf edge (lettuce) along a curve: a wavy band, one gradient."""
    curve = smooth_pts(pts, 6, closed=False)
    n = len(curve)
    top, bot = [], []
    for i, (x, y) in enumerate(curve):
        a, b = curve[max(i - 1, 0)], curve[min(i + 1, n - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        wave = amp * math.sin(i * 1.7)
        top.append((x + dy / L * (w / 2 + wave), y - dx / L * (w / 2 + wave)))
        bot.append((x - dy / L * w / 2, y + dx / L * w / 2))
    return path(sd(top + bot[::-1], .8), art.lin([(0, m['light']), (.5, m['base']), (1, m['deep'])], 0, 0, 0, 1), op)


def steam(art, xs, y0, h, w=5.5):
    out = []
    for x, hh, ph in xs:
        k0 = len(out)
        pts = [(x + 4.5 * math.sin(ph + t * 4.4), y0 - t * hh) for t in (i / 8 for i in range(9))]
        out.append(path(poly_d(r1(strip_pts(smooth_pts(pts, 2, closed=False), w, 1.5))),
                        art.lin([(0, '#c4d0de', 0), (.25, '#c4d0de', .75), (1, '#e4ecf4', 0)], 0, 1, 0, 0)))
        out.append(path(poly_d(r1(strip_pts(smooth_pts(pts, 2, closed=False), 2, .6))),
                        art.lin([(0, WHITE, 0), (.25, WHITE, .9), (1, WHITE, 0)], 0, 1, 0, 0)))
        out[k0:] = mark('steam', out[k0:])
    return out


# ---------------------------------------------------------------- 🍟 french fries

def fries(art):
    out = [shadow(art, 64, 120, 40, 5, .3)]
    # the fries: back row darker, front row lighter, each a crisp square-ended stick with a golden tube shading
    sticks = [(43, 18, -13), (55, 10, -6), (70, 12, 4), (84, 18, 11), (92, 28, 17), (37, 30, -18), (49, 24, -9),
              (63, 20, 0), (77, 24, 7), (90, 32, 14)]
    for i, (x, y, a) in enumerate(sticks):
        back = i < 5
        L = 60
        pts = rot_pts([(x - 4.5, y), (x + 4.5, y), (x + 4.5, y + L), (x - 4.5, y + L)], a, (x, y + L))
        m = dict(FRY, base=deeper(FRY['base'], .12), light=deeper(FRY['light'], .1)) if back else FRY
        out.append(path(poly_d(r1(rounded_pts(pts, 1.6, 2))), side_gradient(art, m, pts[0], pts[3], 5)))
        tip = rot_pts([(x - 4.5, y), (x + 4.5, y), (x + 4.5, y + 3), (x - 4.5, y + 3)], a, (x, y + L))
        out.append(path(poly_d(r1(tip)), '#c88a2a', .55))
    # the carton: a red scoop with a curved mouth, folded edges catching the light
    box_ = [(26, 64), (40, 70), (64, 74), (88, 70), (102, 64), (96, 116), (84, 121), (44, 121), (32, 116)]
    out.append(path(sd(box_, .5), art.tube(dict(hi='#ffa8a0', light='#ff5a50', base='#e2241e', shade='#b41414',
                                                 deep='#760808', bounce='#c81c1c'), 26, 0, 102, 0, user=True)))
    out.append(path(sd([(27, 64), (40, 70), (64, 74), (88, 70), (101, 64), (100, 70), (88, 77), (64, 81), (40, 77),
                        (28, 70)], .6), '#ff8a80', .6))
    out.append(path(sd([(36, 96), (64, 100), (92, 96), (90, 106), (64, 110), (38, 106)], .6), '#ffd23a', .95))
    out.append(coat(art, box_, '#ff9a90', hl=.4, dots=0, edge=.3, k=.5))
    return out


# ---------------------------------------------------------------- 🌭 hot dog

def hot_dog(art):
    bun = dict(hi='#ffe4b0', light='#f6c070', base='#e09a44', shade='#bc742a', deep='#7e4614', bounce='#c8843a')
    sausage = dict(hi='#ffa890', light='#e8604a', base='#c63a26', shade='#9a2414', deep='#5e1006', bounce='#ac2e1a')
    out = [shadow(art, 64, 110, 56, 5, .3)]
    back = rot_pts([(10, 66), (18, 50), (64, 44), (110, 50), (118, 66), (64, 66)], -14)
    out.append(path(sd(back, .7), art.lin([(0, bun['light']), (1, bun['shade'])], 0, 0, 0, 1)))
    out.append(path(sd(rot_pts([(16, 64), (24, 56), (64, 52), (104, 56), (112, 64), (64, 66)], -14), .7), '#fff2d8'))
    s = rot_pts([(4, 66), (8, 56), (20, 52), (64, 50), (108, 52), (120, 56), (124, 66), (120, 76), (108, 80), (64, 82),
                 (20, 80), (8, 76)], -14)
    out += solid(art, s, sausage, lc=(.4, .3), r=.8, hl=.55, dots=1, edge=.3)
    front = rot_pts([(8, 70), (24, 72), (64, 74), (104, 72), (120, 70), (116, 88), (100, 98), (64, 102), (28, 98), (12, 88)],
                    -14)
    out += solid(art, front, bun, lc=(.4, .25), r=.85, hl=.42, edge=.3)
    # the mustard: a soft zigzag along the sausage
    zz = rot_pts([(22, 62)] + [(28 + i * 9, 58 if i % 2 else 70) for i in range(9)] + [(110, 64)], -14)
    out.append(path(poly_d(strip(zz, 4.6, 4)), art.lin([(0, '#fff07a'), (1, '#f0b81e')], 0, 0, 0, 1)))
    out.append(path(poly_d(strip([(x - .6, y - 1) for x, y in zz], 1.4, 1)), '#fffbd0', .7))
    return out


# ---------------------------------------------------------------- 🥪 sandwich

def sandwich(art):
    out = [shadow(art, 66, 112, 54, 6, .3)]
    A, B, C = (10, 46), (90, 14), (118, 52)    # the triangle of the top slice: left, back, right corner
    h = 58
    # the cut face (front, A→C): the layers, top to bottom
    def band(y0, y1):
        return [(A[0], A[1] + y0), (C[0], C[1] + y0), (C[0], C[1] + y1), (A[0], A[1] + y1)]
    out.append(path(poly_d(r1(band(0, h))), '#f6e4c4'))
    layers = [(0, 11, art.lin([(0, '#fffaf0'), (1, '#f0dcb8')], 0, 0, 0, 1)),
              (11, 20, art.lin([(0, '#8ed65a'), (1, '#2e8a22')], 0, 0, 0, 1)),
              (20, 28, art.lin([(0, '#ff6a5a'), (1, '#c01818')], 0, 0, 0, 1)),
              (28, 35, art.lin([(0, '#ffe066'), (1, '#f0a010')], 0, 0, 0, 1)),
              (35, 45, art.lin([(0, '#ffb0b8'), (1, '#d8606e')], 0, 0, 0, 1)),
              (45, 58, art.lin([(0, '#fffaf0'), (1, '#e8d0a8')], 0, 0, 0, 1))]
    for y0, y1, f in layers:
        out.append(path(poly_d(r1(band(y0, y1))), f))
    # the lettuce frills and the cheese corner peek out of the side
    out.append(frills(art, [(A[0] - 3, A[1] + 15), lerp((A[0], A[1] + 15), (C[0], C[1] + 15), .5), (C[0] + 3, C[1] + 15)],
                      8, LETTUCE, amp=2))
    out.append(path(poly_d(r1([(C[0] - 2, C[1] + 28), (C[0] + 7, C[1] + 30), (C[0] + 2, C[1] + 36), (C[0] - 2, C[1] + 35)])),
                    '#f6c030'))
    # the crust of both slices along the edges of the cut
    for y0, y1 in ((0, 3), (55, 58)):
        out.append(path(poly_d(r1(band(y0, y1))), '#c8823a'))
    for p in (A, C):
        out.append(path(poly_d(r1([(p[0] - 1.5, p[1]), (p[0] + 1.5, p[1]), (p[0] + 1.5, p[1] + h), (p[0] - 1.5, p[1] + h)])),
                        '#b06a24'))
    # the top slice: crust round the edge, a soft crumb
    top = [A, B, C]
    out.append(path(poly_d(r1(rounded_pts(top, 4))), art.lin([(0, '#e0a050'), (1, '#a8601e')], 0, 0, 1, 1)))
    inner = scale_pts(top, .86, ((A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3))
    out.append(path(poly_d(r1(rounded_pts(inner, 3))), art.lin([(0, '#fffdf6'), (1, '#f4e2c0')], 0, 0, 1, 1)))
    out.append(coat(art, [A, B, C, (C[0], C[1] + h), (A[0], A[1] + h)], '#fff0d0', poly=True, hl=.35, edge=.2))
    return out


# ---------------------------------------------------------------- 🌮 taco

def taco(art):
    shell = dict(hi='#fff4b8', light='#ffd970', base='#f0b640', shade='#d09028', deep='#8e5a0e', bounce='#dca034')
    out = [shadow(art, 64, 114, 54, 6, .3)]
    # a corn tortilla folded in half and standing on its fold: seen from the side, the near half is a half-moon,
    # the far half rises just behind it, the fillings spill out along the open top edge
    def arc(cx, cy, rx, ry, a0=180, a1=360, n=18):
        return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n)))
                for i in range(n + 1)]
    far = arc(68, 104, 54, 72) + [(68, 108)]
    out.append(path(sd(far, .6), art.lin([(0, shell['shade']), (1, shell['deep'])], 0, 0, 1, 1)))
    # the meat in the middle, lettuce over it, tomato, cheese
    meat = arc(64, 104, 55, 70, 190, 350)
    out.append(path(poly_d(strip(meat, 14, 14)), art.lin([(0, '#9a5428'), (1, '#5a2a10')], 0, 0, 0, 1)))
    for i, p in enumerate(meat[1:-1:2]):
        out.append(circle(p[0], p[1] - 2, 5.5, art.rad([(0, '#b0683a'), (1, '#6a3414')], .4, .35, .7)))
    outer = [(64 + (63 + (3 if i % 2 else -1)) * math.cos(math.radians(190 + i * 4)),
              104 + (82 + (3 if i % 2 else -1)) * math.sin(math.radians(190 + i * 4))) for i in range(41)]
    leaf = outer + arc(64, 104, 52, 68, 350, 190, 10)
    out.append(path(sd(leaf, .7), art.lin([(0, LETTUCE['light']), (.5, LETTUCE['base']), (1, LETTUCE['deep'])], 0, 0, 0, 1)))
    tom = art.lin([(0, '#ff8a70'), (.5, '#e8352c'), (1, '#a01818')], 0, 0, 1, 1)
    for t, a in ((.14, 20), (.32, -15), (.5, 30), (.68, -25), (.86, 10)):
        x, y = arc(64, 104, 57, 74, 190 + t * 160, 190 + t * 160, 1)[0]
        q = rot_pts(rounded_pts([(x - 4.5, y - 4.5), (x + 4.5, y - 4.5), (x + 4.5, y + 4.5), (x - 4.5, y + 4.5)], 2, 2), a, (x, y))
        out.append(path(poly_d(r1(q)), tom))
        out.append(circle(x - 1.5, y - 1.5, 1.4, '#ffffff', .6))
    for t, a in ((.25, 30), (.44, -25), (.62, 35), (.78, -30), (.08, 60), (.94, -60)):
        x, y = arc(64, 104, 58, 78, 186 + t * 168, 186 + t * 168, 1)[0]
        out.append(path(poly_d(strip([(x - 6, y), (x + 6, y)], 2.6, 2)), '#ffd84a', transform=f'rotate({a} {num(x)} {num(y)})'))
    near = arc(64, 106, 54, 64) + [(64, 112)]
    out += solid(art, near, shell, lc=(.4, .3), r=.9, hl=.4, edge=.3, k=.6)
    # toasted spots of the corn tortilla and its crisp edge
    for x, y, r in ((40, 78, 3), (56, 64, 2.4), (78, 70, 3.2), (94, 86, 2.6), (64, 92, 2.2), (30, 96, 2.4), (86, 100, 2),
                    (48, 98, 2.8)):
        out.append(blob(art, x, y, r * 1.4, r, '#a8641a', .55))
    out += line(art, arc(64, 106, 52, 62, 186, 354, 12), 2.4, '#fff4c8', .7)
    return out


# ---------------------------------------------------------------- 🌯 burrito

def burrito(art):
    tort = dict(hi='#fffaf0', light='#fbefd6', base='#f0dcb4', shade='#d8bc8a', deep='#a08058', bounce='#e0c8a0')
    foil_m = dict(hi='#ffffff', light='#f4f6f9', base='#c8ced6', shade='#8e96a2', deep='#555c68', bounce='#a8b0bc')
    out = [shadow(art, 70, 114, 50, 5, .3)]
    # a fat wrapped cylinder from the open end (top left) to the foil-wrapped end (bottom right)
    A, B, w = (36, 32), (100, 96), 27
    ux, uy = (B[0] - A[0]) / math.dist(A, B), (B[1] - A[1]) / math.dist(A, B)
    nx, ny = -uy, ux
    body = [(A[0] + nx * w, A[1] + ny * w), (B[0] + nx * w, B[1] + ny * w)]
    body += [(B[0] + ux * w * .55 * math.sin(math.radians(t)) + nx * w * math.cos(math.radians(t)),
              B[1] + uy * w * .55 * math.sin(math.radians(t)) + ny * w * math.cos(math.radians(t))) for t in range(20, 161, 20)]
    body += [(B[0] - nx * w, B[1] - ny * w), (A[0] - nx * w, A[1] - ny * w)]
    fill = art.tube(tort, A[0] - nx * w, A[1] - ny * w, A[0] + nx * w, A[1] + ny * w, user=True)
    out.append(path(poly_d(r1(body)), fill))
    for t, o in ((.15, .3), (.35, -.4), (.5, .5), (.25, .7)):
        p = lerp(A, B, t)
        out.append(blob(art, p[0] + nx * w * o, p[1] + ny * w * o, 4, 2.4, '#b88a4a', .5, 45))
    out += line(art, [lerp(A, B, .1), lerp(A, B, .45)], 3, '#a08058', .35)
    # the foil sleeve over the lower half, crinkled at its edge
    cut = lerp(A, B, .55)
    edge = []
    for i in range(9):
        k = -1 + i / 4
        j = 2.5 if i % 2 else -2.5
        edge.append((cut[0] + nx * w * 1.04 * k + ux * j, cut[1] + ny * w * 1.04 * k + uy * j))
    foil = edge + [(B[0] + nx * w * 1.04, B[1] + ny * w * 1.04)] + body[3:10] + [(B[0] - nx * w * 1.04, B[1] - ny * w * 1.04)]
    foil = edge + [p for p in body[1:-2]]
    out.append(path(poly_d(r1(edge + body[1:-2][::1])), art.tube(foil_m, cut[0] - nx * w, cut[1] - ny * w,
                                                                  cut[0] + nx * w, cut[1] + ny * w, user=True)))
    for t in (.66, .8, .92):
        p = lerp(A, B, t)
        out += line(art, [(p[0] + nx * w * .8, p[1] + ny * w * .8), (p[0] - nx * w * .8 + ux * 4, p[1] - ny * w * .8 + uy * 4)],
                    2.4, '#ffffff', .6)
    out.append(coat(art, body, '#fff6e0', poly=True, hl=.38, edge=.25))
    # the open end: the tortilla rim and the filling (rice, beans, meat, salad)
    out.append(ellipse(A[0], A[1], w * .55, w, '#dcc090', rot=math.degrees(math.atan2(uy, ux))))
    out.append(ellipse(A[0] + ux, A[1] + uy, w * .46, w * .86, '#fffaf0', rot=math.degrees(math.atan2(uy, ux))))
    for dx, dy, r, c in ((-4, -6, 6, '#6a3a1a'), (6, -10, 5, '#3a2a2a'), (2, 4, 5.5, '#62bb3c'), (-10, 6, 4.5, '#e8352c'),
                         (10, 4, 4, '#a8643a'), (-2, -16, 4, '#f6eed8'), (-12, -4, 4, '#f6eed8')):
        out.append(circle(A[0] + dx, A[1] + dy, r, art.rad([(0, lighter(c, .35)), (1, c)], .4, .35, .7)))
    return out


# ---------------------------------------------------------------- 🫔 tamale

def tamale(art):
    husk = dict(hi='#f6eccc', light='#e2cc94', base='#c8aa66', shade='#a68844', deep='#5e4618', bounce='#b49650')
    masa = dict(hi='#fff4c0', light='#ffd86a', base='#f8b830', shade='#e0941e', deep='#9a5a08', bounce='#e8a228')
    out = [shadow(art, 64, 112, 56, 5, .3)]
    # a tamale laid in its corn husk, the husk opened along the top: the back of the husk, the log of masa with the
    # red chile filling showing at its seam, the near flap of husk, the ends gathered and tied with husk strips
    ang = -14
    C = (64, 70)

    def R(pts):
        return rot_pts(pts, ang, C)
    back = R([(6, 66), (20, 44), (40, 34), (88, 34), (108, 44), (122, 66), (108, 76), (20, 76)])
    out.append(path(sd(back, .7), art.lin([(0, husk['light']), (1, husk['shade'])], 0, 0, 0, 1)))
    log = R([(24, 58), (32, 42), (96, 42), (104, 58), (96, 82), (32, 82)])
    out.append(path(sd(log, .8), art.ball(masa, .4, .3, .8)))
    slit = R([(38, 56), (50, 50), (64, 52), (78, 49), (90, 54), (84, 60), (70, 58), (56, 61), (44, 61)])
    out.append(path(sd(slit, .6), art.lin([(0, '#c8301a'), (1, '#7a1006')], 0, 0, 0, 1)))
    for x, y, r in ((50, 55, 3), (62, 56, 3.4), (74, 54, 3), (84, 55, 2.4)):
        p = R([(x, y)])[0]
        out.append(circle(p[0], p[1], r, art.rad([(0, '#ff7a4a'), (1, '#b82010')], .4, .35, .7)))
    for x, y in ((44, 70), (56, 74), (70, 68), (82, 74), (50, 64), (78, 64), (62, 78), (90, 68)):
        p = R([(x, y)])[0]
        out.append(circle(p[0], p[1], 1.1, '#c89a3a', .6))
    front = R([(8, 72), (24, 64), (44, 70), (64, 72), (84, 70), (104, 64), (120, 72), (106, 92), (64, 100), (22, 92)])
    out += solid(art, front, husk, lc=(.4, .25), r=.9, hl=.35, edge=.25, k=.7)
    for k in range(-3, 4):
        out += line(art, R([(14 + abs(k) * 2, 80 + k * 1.6), (64, 86 + k * 3), (114 - abs(k) * 2, 80 + k * 1.6)]), 1.4,
                    husk['deep'], .3)
    # the gathered ends tied with strips of husk, the husk tips fanning out
    for x, s_ in ((14, -1), (114, 1)):
        fan = R([(x, 64), (x + s_ * 12, 56), (x + s_ * 14, 70), (x + s_ * 12, 84), (x, 78)])
        out.append(path(sd(fan, .6), art.lin([(0, husk['light']), (1, husk['shade'])], 0, 0, 1, 1)))
        out += line(art, R([(x, 71), (x + s_ * 12, 70)]), 1.2, husk['deep'], .4)
        tie = R([(x - 3, 62), (x + 3, 62), (x + 3, 82), (x - 3, 82)])
        out.append(path(poly_d(r1(rounded_pts(tie, 2, 2))), art.lin([(0, '#c8a860'), (1, '#7a5e24')], 0, 0, 1, 0)))
    return out


# ---------------------------------------------------------------- 🥙 stuffed flatbread

def stuffed_flatbread(art):
    pita = dict(hi='#fffaf0', light='#fbe8c4', base='#f0d098', shade='#d4ac6a', deep='#9a7038', bounce='#e0bc80')
    out = [shadow(art, 64, 118, 40, 5, .3)]
    # a pita pocket standing on its rounded side, opened at the top and stuffed full
    back = [(18, 52), (40, 36), (64, 32), (90, 36), (110, 52), (64, 58)]
    out.append(path(sd(back, .8), art.lin([(0, pita['shade']), (1, pita['deep'])], 0, 0, 0, 1)))
    for x, y in ((40, 46), (60, 42), (80, 44), (94, 52), (52, 54), (72, 52)):
        out.append(path(poly_d(strip([(x - 8, y + 2), (x + 8, y - 2)], 5, 4)), art.lin([(0, '#b06a3a'), (1, '#6a3414')],
                                                                                   0, 0, 0, 1)))
    out.append(frills(art, [(14, 50), (40, 30), (64, 24), (90, 30), (114, 48)], 9, LETTUCE, amp=3))
    for x, y in ((34, 40), (58, 30), (84, 34), (100, 44)):
        out.append(ellipse(x, y, 6, 4, art.rad([(0, '#ff8a7a'), (.7, '#e8352c'), (1, '#a01818')], .4, .35, .7)))
        out.append(ellipse(x, y, 3.5, 2.2, '#ffb0a0', .7))
    for x, y in ((46, 36), (72, 30), (92, 40)):
        out.append(ellipse(x, y, 5, 2.5, '#f8f6f0'))
    near = [(12, 52), (40, 58), (64, 60), (88, 58), (116, 52), (112, 82), (96, 104), (64, 114), (32, 104), (16, 82)]
    out += solid(art, near, pita, lc=(.4, .2), r=.9, hl=.35, edge=.3)
    for x, y in ((38, 80), (60, 94), (84, 86), (96, 70), (50, 70)):
        out.append(blob(art, x, y, 5, 3, '#b8823a', .45))
    return out


# ---------------------------------------------------------------- 🧆 falafel

def falafel(art):
    m = dict(hi='#e8b070', light='#c47e3a', base='#9e5a1e', shade='#7a4012', deep='#4a2206', bounce='#8a4c18')
    out = [shadow(art, 64, 116, 58, 6, .3)]
    out += plate(art, 64, 96, 58, 20)
    for x, y, r in ((44, 70, 19), (84, 70, 19), (64, 56, 18), (30, 90, 18), (64, 92, 20), (98, 90, 18)):
        out.append(circle(x + 2, y + 4, r, art.fade('#2a1a0a', .45)))
        out.append(circle(x, y, r, art.ball(m, .38, .32, .78)))
        for i in range(9):
            a = i * 40 + (x * 7) % 30
            d = r * (.25 + .55 * ((i * 37) % 10) / 10)
            px, py = polar(x, y, d, a)
            out.append(circle(px, py, 1.5 + (i % 3) * .5, '#5a2e0a' if i % 3 else '#e8b878', .55))
        for i in range(3):
            px, py = polar(x, y, r * .5, i * 120 + x)
            out.append(ellipse(px, py, 1.8, 1, '#4e8a2a', .8, i * 60))
        out.append(_glass_c(art, x, y, r, '#e8a870', .3))
    return out


def _glass_c(art, cx, cy, r, tint, hl=.4, dots=0):
    from kit3d import glass as g
    return g(art, circle_pts(cx, cy, r, 28), tint, hl=hl, rim=.2, edge=.3, dots=dots,
             element=lambda f: circle(cx, cy, r, f))


# ---------------------------------------------------------------- 🥚 egg

def egg(art):
    m = dict(hi='#fffaf0', light='#fbefdc', base='#f0dcc0', shade='#d0b490', deep='#94744e', bounce='#c4a682')
    body = [(64, 20), (81, 27), (93, 48), (97, 74), (92, 97), (78, 109), (64, 112), (50, 109), (36, 97), (31, 74), (35, 48),
            (47, 27)]
    out = [shadow(art, 66, 112, 30, 4.5, .34)]
    out += solid(art, body, m, lc=(.36, .32), r=.8, tint='#ffffff', hl=.45, dots=0, edge=.3)
    out.append(rtone(art, body, '#8a6a44', .38, (98, 84), 40, mid=.4))
    return out


# ---------------------------------------------------------------- 🍳 cooking

def cooking(art):
    out = [shadow(art, 60, 108, 56, 7, .3)]
    # the handle, then the pan: a black cast-iron skillet with its raised rim
    out.append(path(poly_d(strip([(92, 82), (106, 96), (122, 112)], 10, 8)),
                    art.lin([(0, '#6a7280'), (.5, '#2a2e36'), (1, '#121418')], 0, 0, 1, 1)))
    out.append(ellipse(120, 110, 3, 3, '#f3efe6'))
    cx, cy, rx, ry = 56, 62, 52, 40
    out.append(ellipse(cx, cy + 6, rx, ry, art.lin([(0, '#3a3f48'), (1, '#0c0e12')], 0, 0, 0, 1)))
    out.append(ellipse(cx, cy, rx, ry, art.lin([(0, '#8a929e'), (.4, '#3a3f48'), (1, '#1a1d22')], 0, 0, 1, 1)))
    out.append(ellipse(cx + 1, cy + 2, rx - 6, ry - 5.5, art.rad([(0, '#4a505a'), (.7, '#2a2e36'), (1, '#16181d')],
                                                                   .45, .4, .6)))
    # the fried egg: frilly white, the yolk a glossy dome
    white = [(28, 58), (34, 42), (52, 34), (72, 38), (84, 50), (86, 66), (76, 82), (56, 88), (38, 82), (28, 72)]
    wav = [lerp((56, 62), p, 1.04 if i % 2 else .95) for i, p in enumerate(smooth_pts(white, 2))]
    out.append(path(sd(wav), art.rad([(0, '#ffffff'), (.75, '#fbfaf6'), (1, '#e6e2da')], .45, .4, .6)))
    out.append(path(sd([(x + 1.5, y + 2) for x, y in [(48, 50), (58, 46), (68, 50), (70, 62), (60, 70), (48, 66)]]),
                    '#c8b8a0', .4))
    yolk = [(44, 52), (54, 42), (68, 44), (74, 58), (66, 72), (50, 72), (42, 62)]
    out += solid(art, yolk, dict(hi='#fff6b0', light='#ffd24a', base='#ffb01e', shade='#f08a10', deep='#c06006',
                                 bounce='#e88a1e'), lc=(.38, .3), r=.8, hl=.6, dots=1, edge=.3)
    out.append(ellipse(cx - 20, cy - 26, 22, 5, WHITE, .18, -20))
    return out


# ---------------------------------------------------------------- 🥘 shallow pan of food

def shallow_pan(art):
    out = [shadow(art, 64, 110, 60, 7, .3)]
    cx, cy, rx, ry = 64, 64, 50, 30
    for s in (-1, 1):
        out.append(ellipse(cx + s * 54, cy + 4, 9, 5, art.lin([(0, '#6a7280'), (1, '#1a1d22')], 0, 0, 0, 1)))
        out.append(ellipse(cx + s * 54, cy + 3, 5, 2.4, '#f3efe6'))
    out.append(ellipse(cx, cy + 8, rx, ry, art.lin([(0, '#3a3f48'), (1, '#0c0e12')], 0, 0, 0, 1)))
    out.append(ellipse(cx, cy, rx, ry, art.lin([(0, '#a8b0bc'), (.4, '#4a505a'), (1, '#1a1d22')], 0, 0, 1, 1)))
    # the paella: saffron rice, prawns, mussels, peas, red pepper, a lemon wedge
    out.append(ellipse(cx, cy + 1, rx - 5, ry - 3.5, art.rad([(0, '#ffe07a'), (.6, '#f4b830'), (1, '#c87e14')],
                                                             .45, .4, .6)))
    for i in range(22):
        a, d = i * 47, ((i * 29) % 10) / 10
        x, y = cx + math.cos(math.radians(a)) * (rx - 10) * d, cy + math.sin(math.radians(a)) * (ry - 7) * d
        out.append(ellipse(x, y, 1.6, 1, '#fff2b0', .7, a))
    for x, y in ((40, 70), (88, 58), (60, 50)):
        out.append(ellipse(x + 1, y + 1.5, 8, 4.5, '#4a2a0a', .35))
        out.append(ellipse(x, y, 8, 4.5, art.lin([(0, '#3a3a5a'), (1, '#0e0e1a')]), rot=-15))
        out.append(ellipse(x - 1, y - .5, 5, 2.4, '#ffb070', rot=-15))
    for x, y, a in ((70, 66, 0), (50, 58, 30), (84, 74, -20), (34, 60, 50)):
        out.append(path(poly_d(r1(rot_pts(strip([(x - 8, y + 2), (x - 4, y - 4), (x + 4, y - 4), (x + 7, y + 2)], 5, 3),
                                         a, (x, y)))), art.lin([(0, '#ffb07a'), (1, '#ee5a2a')])))
    for x, y in ((56, 76), (76, 52), (44, 50), (94, 66), (66, 82), (30, 70)):
        out.append(circle(x, y, 2.6, art.rad([(0, '#b8f070'), (1, '#3e9a2e')], .4, .35, .7)))
    for x, y, a in ((60, 68, 20), (82, 64, -30), (46, 78, -10)):
        out.append(path(poly_d(strip([(x - 5, y), (x + 5, y - 1)], 2.6, 2)), '#e8352c', transform=f'rotate({a} {x} {y})'))
    out.append(path(poly_d(r1([(92, 46), (106, 52), (96, 58)])), art.lin([(0, '#fff6a0'), (1, '#f0c020')])))
    out.append(path(poly_d(r1([(92, 46), (106, 52), (105, 54), (92, 48)])), '#e8b018'))
    return out


# ---------------------------------------------------------------- 🍲 pot of food

def pot_of_food(art):
    enamel = dict(hi='#ffb0a0', light='#f06a54', base='#d4402e', shade='#a82a1e', deep='#6a140c', bounce='#b83424')
    out = [shadow(art, 64, 118, 52, 6, .3)]
    out += steam(art, ((44, 22, 0), (64, 28, 1.2), (84, 20, 2.4)), 40, 1)
    for s in (-1, 1):
        out.append(path(poly_d(r1(rounded_pts([(64 + s * 44, 52), (64 + s * 58, 50), (64 + s * 58, 60), (64 + s * 44, 64)],
                                             3))), art.lin([(0, '#4a505a'), (1, '#1a1d22')], 0, 0, 0, 1)))
    out += vbody(art, 64, [(50, 48), (80, 47), (106, 42), (114, 36)], enamel, e=.24, hl=.45, dots=1, top_shade=.0)
    out.append(ellipse(64, 50, 48, 11.5, art.lin([(0, '#ffffff'), (1, '#c8ccd2')])))
    # the stew: a rich orange broth with chunks of carrot, potato, meat and greens
    out.append(ellipse(64, 51, 44, 9.5, art.rad([(0, '#f2a050'), (.6, '#d4702a'), (1, '#8a3e12')], .45, .4, .6)))
    for x, y, c, r in ((44, 50, '#ff8a2a', 4.2), (58, 47, '#f6e0b0', 4.6), (74, 52, '#7a3a1a', 4.4), (88, 49, '#ff8a2a', 3.6),
                       (66, 54, '#5aa834', 3), (50, 54, '#7a3a1a', 3.4), (82, 45, '#f6e0b0', 3.2), (36, 52, '#5aa834', 2.6)):
        out.append(ellipse(x, y, r * 1.3, r * .7, art.rad([(0, lighter(c, .35)), (1, c)], .4, .35, .7)))
    return out


# ---------------------------------------------------------------- 🫕 fondue

def fondue(art):
    pot_m = dict(hi='#ffb0a0', light='#f06a54', base='#cc3a2a', shade='#a02a1e', deep='#601208', bounce='#b03424')
    out = [shadow(art, 64, 120, 50, 6, .3)]
    # the stand and the little burner
    out.append(path(poly_d(strip([(26, 118), (34, 88)], 4, 4)), '#3a3f48'))
    out.append(path(poly_d(strip([(102, 118), (94, 88)], 4, 4)), '#3a3f48'))
    out.append(path(sd([(56, 112), (64, 96), (72, 112)], .7), art.lin([(0, '#ffe07a'), (1, '#ff7a1e', .4)], 0, 0, 0, 1)))
    out += vbody(art, 64, [(56, 44), (86, 42), (100, 32)], pot_m, e=.28, hl=.45, dots=1)
    out.append(ellipse(64, 58, 44, 12, art.lin([(0, '#ff9a8a'), (1, '#a02a1e')])))
    out.append(ellipse(64, 59, 40, 10, art.rad([(0, '#fff2a0'), (.6, '#ffd84a'), (1, '#e0a020')], .45, .4, .6)))
    out.append(ellipse(54, 57, 14, 3, WHITE, .5))
    # the long forks with a cube of bread dipped in the cheese
    for x0, y0, x1, y1 in ((22, 6, 50, 58), (106, 4, 78, 58)):
        out.append(path(poly_d(strip([(x0, y0), (x1, y1)], 2.6, 2.2)), art.lin([(0, '#eef1f5'), (1, '#8e97a4')], 0, 0, 1, 0)))
        out.append(path(poly_d(strip([lerp((x0, y0), (x1, y1), -.02), lerp((x0, y0), (x1, y1), .22)], 5.5, 5)), '#2a2e36'))
        cx, cy = lerp((x0, y0), (x1, y1), .82)
        out += box(art, [(cx - 7, cy - 6), (cx + 3, cy - 9), (cx + 9, cy - 3), (cx - 1, cy)], 9,
                   (art.lin([(0, '#fffaf0'), (1, '#f0dcb8')]), '#e0b878', '#b8823a'))
        out.append(path(sd([(cx - 7, cy + 2), (cx + 9, cy - 1), (cx + 9, cy + 6), (cx + 2, cy + 12), (cx - 1, cy + 7),
                            (cx - 7, cy + 9)], .7), '#ffd84a'))
    return out


# ---------------------------------------------------------------- 🥣 bowl with spoon

def bowl_with_spoon(art):
    glaze = dict(hi='#ffffff', light='#e4f2ff', base='#a8d0f4', shade='#6aa6dc', deep='#2e6aa8', bounce='#7ab0e0')
    out = [shadow(art, 64, 118, 48, 6, .3)]
    # the spoon handle behind the rim
    out.append(path(poly_d(strip([(70, 56), (96, 22), (108, 8)], 6, 8)), art.lin([(0, '#ffffff'), (.5, '#c4cad3'),
                                                                               (1, '#6a7280')], 0, 0, 1, 1)))
    out += vbody(art, 64, [(56, 56), (90, 54), (112, 44), (118, 36)], glaze, e=.24, hl=.48, dots=1)
    out.append(ellipse(64, 56, 54, 13, art.lin([(0, '#ffffff'), (1, '#d8e8f6')])))
    # porridge with a few berries, the spoon bowl in it
    out.append(ellipse(64, 58, 49, 10.5, art.rad([(0, '#fffaf0'), (.6, '#f4e6cc'), (1, '#c8b08a')], .45, .4, .6)))
    for x, y, c in ((40, 58, '#3a4f9e'), (48, 61, '#c8142e'), (86, 60, '#3a4f9e'), (92, 57, '#c8142e'), (58, 63, '#3a4f9e')):
        out.append(circle(x, y, 3, art.rad([(0, lighter(c, .5)), (1, c)], .4, .35, .7)))
    out.append(ellipse(72, 58, 10, 5, art.lin([(0, '#ffffff'), (.6, '#c4cad3'), (1, '#8e97a4')]), rot=-30))
    return out


# ---------------------------------------------------------------- 🥗 green salad

def _lettuce(art, cx, cy, r, a, m, bumps=9):
    """A ruffled lettuce leaf seen from above: a fan with a wavy edge, a pale midrib from its base."""
    pts = [(cx, cy)]
    n = 28
    for i in range(n + 1):
        t = -75 + 150 * i / n
        rr = r * (.91 + .09 * math.cos(i * 2 * math.pi / 4)) * (1 - .15 * abs(t) / 75)
        pts.append(polar(cx, cy, rr, a + t))
    base = polar(cx, cy, r * .1, a + 180)
    pts[0] = base
    out = [path(sd(pts, .8), art.rad([(0, m['deep']), (.35, m['base']), (.8, m['light']), (1, m['hi'])], base[0], base[1], r * 1.05,
                                     user=True))]
    out += line(art, [base, polar(cx, cy, r * .5, a), polar(cx, cy, r * .85, a + 4)], 3, '#f4ffd8', .55)
    return out


def green_salad(art):
    bowl = dict(hi='#ffffff', light='#ffffff', base='#f2f4f7', shade='#ccd2dc', deep='#8a94a6', bounce='#c2c9d4')
    out = [shadow(art, 64, 120, 50, 5, .3)]
    # a mound of mixed leaves (green leaf lettuce, darker rocket, a purple radicchio leaf) heaped well above a
    # shallow white bowl, cherry tomatoes and cucumber slices tucked among them
    out.append(ellipse(64, 82, 50, 11, art.lin([(0, '#7a8494'), (1, '#c8ced8')], 0, 0, 0, 1)))
    leaves = ((36, 82, 40, -128, '#3e9a2e'), (92, 82, 40, -52, '#3e9a2e'), (64, 84, 54, -90, '#4ea534'),
              (48, 80, 40, -106, '#62bb3c'), (80, 80, 40, -74, '#62bb3c'), (56, 70, 26, -100, '#8a2a5a'),
              (72, 82, 34, -84, '#7ac84a'))
    for x, y, r, a, c in leaves:
        out += _lettuce(art, x, y, r, a, ramp(c) if c != '#8a2a5a' else dict(hi='#f8d0e8', light='#c85a96', base='#9a2a66',
                                                                             shade='#701a48', deep='#3e0624', bounce='#80204e'))
    for x, y in ((42, 58), (88, 54), (68, 44)):
        out += sphere(art, x, y, 8.5, TOMATO_RED, hl=.5, dots=1, edge=.3)
    for x, y, a in ((24, 68, -20), (104, 66, 25), (54, 42, 10)):
        out.append(ellipse(x, y, 8, 6, '#2e7a24', rot=a))
        out.append(ellipse(x, y, 6.6, 4.8, '#d8f0a8', rot=a))
        out.append(ellipse(x, y, 3, 2, '#f4fbe0', .9, rot=a))
    # the shallow bowl, only its lower part below the leaves
    body = lathe(64, [(82, 50), (94, 46), (106, 32), (112, 26)], .22)
    out.append(path(poly_d(body), art.tube(bowl, 14, 0, 114, 0, user=True)))
    out.append(path(poly_d(r1(ellipse_pts(64, 82, 50, 11, 30, a0=0, a1=180) + ellipse_pts(64, 84.5, 49, 10.6, 30, a0=180, a1=0))),
                    '#ffffff', .9))
    out.append(coat(art, body, '#ffffff', poly=True, hl=.4, edge=.3))
    return out


# ---------------------------------------------------------------- 🍿 popcorn

def popcorn(art):
    out = [shadow(art, 64, 120, 42, 5, .3)]
    pop = dict(hi='#ffffff', light='#fffcf0', base='#fbeecc', shade='#ead096', deep='#b8944c', bounce='#dcc08a')
    # the heap of popped kernels: lumpy white puffs with a buttery tinge
    for x, y, r in ((36, 40, 12), (56, 30, 13), (78, 32, 13), (96, 42, 12), (46, 50, 11), (68, 46, 12), (88, 52, 11),
                    (28, 54, 10), (102, 56, 10), (60, 20, 10), (40, 26, 9), (84, 18, 9)):
        lump = [polar(x, y, r * (1.04 if i % 2 else .84) * (1 - .1 * (i % 3 == 0)), i * 36 + x * 3) for i in range(10)]
        out += mark('kernel', [path(sd(lump), art.ball(pop, .38, .3, .8)),
                               blob(art, x + r * .3, y + r * .4, r * .45, r * .35, '#f0c040', .5)], x=x, y=y + r)
    # the striped paper bucket
    prof = [(54, 44), (118, 34)]
    pts = lathe(64, prof, e=.18, smooth=False)
    out.append(path(poly_d(pts), '#ffffff'))
    for k in range(-4, 5):
        if k % 2:
            continue
        u0, u1 = (k - .5) / 5, (k + .5) / 5
        strp = [(64 + 44 * math.sin(u0 * 1.4), 54), (64 + 44 * math.sin(u1 * 1.4), 54),
                (64 + 34 * math.sin(u1 * 1.4), 118), (64 + 34 * math.sin(u0 * 1.4), 118)]
        out.append(path(poly_d(r1(clip(strp, pts))), '#e8302a'))
    out.append(path(poly_d(pts), art.lin([(0, '#ffffff', .2), (.25, '#ffffff', 0), (.7, '#3a0a04', .05), (1, '#3a0a04', .4)],
                                         20, 0, 108, 0, user=True)))
    out.append(coat(art, pts, '#ffd0c8', poly=True, hl=.4, edge=.3))
    out.append(path(poly_d(r1(ellipse_pts(64, 54, 44, 7.9, 24, a0=0, a1=180) + ellipse_pts(64, 57.5, 44, 7.9, 24, a0=180,
                                                                                         a1=0))), '#d82a24'))
    for x, y, r in ((40, 56, 9), (60, 58, 10), (82, 56, 9), (98, 50, 7), (28, 50, 7)):
        lump = [polar(x, y, r * (1.04 if i % 2 else .84) * (1 - .1 * (i % 3 == 0)), i * 36 + x * 3) for i in range(10)]
        out.append(path(sd(lump), art.ball(pop, .38, .3, .8)))
        out.append(blob(art, x + r * .3, y + r * .4, r * .45, r * .35, '#f0c040', .5))
    return out


# ---------------------------------------------------------------- 🧈 butter

def butter(art):
    out = [shadow(art, 64, 112, 56, 6, .3)]
    out += plate(art, 64, 92, 58, 20, well=.75)
    # a block of butter (top, left end and front faces meeting at its edges) with one slice cut off its right end
    fl0, U, D, h = (36, 72), (1, -.3), (22, 11), 22

    def pt(l, d=0, z=0):
        return fl0[0] + U[0] * l - D[0] * d, fl0[1] + U[1] * l - D[1] * d + z

    def slab(l0, l1, cut):
        top = [pt(l0, 1), pt(l1, 1), pt(l1), pt(l0)]
        end = [pt(l0, 1), pt(l0), pt(l0, 0, h), pt(l0, 1, h)]
        front = [pt(l0), pt(l1), pt(l1, 0, h), pt(l0, 0, h)]
        return [path(poly_d(r1(rounded_pts(end, 1.2, 2))), art.lin([(0, '#fff6c8' if cut else '#fff0a8'), (1, '#f2d870')], 0, 0, 1, 1)),
                path(poly_d(r1(rounded_pts(front, 1.2, 2))), art.lin([(0, '#f8dc68'), (1, '#e0b838')], 0, 0, 0, 1)),
                path(poly_d(r1(rounded_pts(top, 1.2, 2))), art.lin([(0, '#fffde8'), (1, '#fff0a0')], 0, 0, 1, 1))]
    out.append(shadow(art, *pt(30, .5, h + 1), 46, 6, .3))
    out += slab(0, 46, False)
    out += line(art, [pt(0, 1), pt(46, 1)], 1.6, WHITE, .7)
    out += line(art, [pt(0), pt(46)], 1.4, WHITE, .6)
    # the cut slice, tipped a little away from the block
    out += slab(51, 58, True)
    out += line(art, [pt(51, 1), pt(51), pt(51, 0, h)], 1.2, WHITE, .5)
    out.append(coat(art, [pt(0, 1), pt(46, 1), pt(46), pt(46, 0, h), pt(0, 0, h), pt(0, 1, h)], '#fff8c0', poly=True,
                    hl=.38, edge=.2))
    return out


# ---------------------------------------------------------------- 🧂 salt

def salt(art):
    out = [shadow(art, 64, 120, 34, 5, .3)]
    # a glass shaker full of white salt, a chrome cap with holes, a few grains spilt
    prof = [(44, 30), (60, 34), (90, 36), (114, 30)]
    body, pts = glass_vessel(art, 64, prof, e=.22, op=.6)
    salt_pts = lathe(64, [(60, 32), (90, 34), (111, 28)], e=.22)
    out.append(path(poly_d(salt_pts), art.tube(dict(hi='#ffffff', light='#fbfcfe', base='#e0e5ec', shade='#a4aebc',
                                                     deep='#646e7e', bounce='#aab2c0'), 30, 0, 98, 0, user=True)))
    for i in range(14):
        x, y = 40 + (i * 37) % 48, 68 + (i * 23) % 40
        out.append(circle(x, y, 1, '#9aa4b2', .5))
    out.append(ellipse(64, 60, 32, 7, art.lin([(0, '#ffffff'), (1, '#d4dae2')])))
    out += body
    out.append(streak(art, 42, 50, 104, 5, .55))
    out.append(coat(art, pts, '#e8f4ff', poly=True, hl=.3, edge=0, dots=1))
    cap = lathe(64, [(18, 22), (24, 30), (44, 31)], e=.22)
    out.append(path(poly_d(cap), art.tube(METAL, 33, 0, 95, 0, user=True)))
    out.append(ellipse(64, 18, 22, 4.8, art.lin([(0, '#ffffff'), (1, '#a4acb8')])))
    for x, y in ((54, 17), (64, 16), (74, 17), (59, 20.5), (69, 20.5)):
        out.append(ellipse(x, y, 2.3, 1.3, '#2a3038'))
    return out


# ---------------------------------------------------------------- 🥫 canned food

def canned_food(art):
    out = [shadow(art, 64, 118, 40, 5, .3)]
    prof = [(24, 38), (114, 38)]
    out += vbody(art, 64, prof, METAL, e=.22, hl=0, dots=0, glass=False, smooth=False)
    # the paper label: red with a white band and a ripe tomato printed on it
    lab = lathe(64, [(36, 38.5), (102, 38.5)], e=.22, smooth=False)
    out.append(path(poly_d(lab), art.tube(dict(hi='#ffb0a0', light='#ff5a50', base='#d8281e', shade='#a81814',
                                                deep='#600808', bounce='#bc2018'), 25.5, 0, 102.5, 0, user=True)))
    band_ = lathe(64, [(62, 38.6), (84, 38.6)], e=.22, smooth=False)
    out.append(path(poly_d(band_), art.tube(dict(hi='#ffffff', light='#ffffff', base='#f6f2e8', shade='#d8d0c0',
                                                  deep='#a09888', bounce='#c8c0b0'), 25.4, 0, 102.6, 0, user=True)))
    out += sphere(art, 56, 76, 10, TOMATO_RED, hl=.4, dots=1, edge=.3)
    out.append(path(poly_d(r1(star_pts(56, 66.5, 5, 2, 5))), '#3e9a2e'))
    out.append(ellipse(56, 66.5, 1.4, 1, '#2a6a1e'))
    for y in (40, 108):
        out.append(path(poly_d(r1(ellipse_pts(64, y, 38.5, 8.4, 20, a0=0, a1=180))), '#5a616e', .3))
    out.append(coat(art, lathe(64, prof, e=.22, smooth=False), '#ffffff', poly=True, hl=.38, edge=0, dots=1))
    # the lid: rims, ridges and the ring pull
    out.append(ellipse(64, 24, 38, 8.4, art.lin([(0, '#ffffff'), (1, '#8e97a4')])))
    out.append(ellipse(64, 25, 34, 7, art.lin([(0, '#8e97a4'), (.5, '#c4cad3'), (1, '#eef1f5')])))
    out.append(ellipse(64, 25, 28, 5.6, art.lin([(0, '#a4acb8'), (1, '#e4e8ee')])))
    out.append(ellipse(70, 22, 10, 3, art.lin([(0, '#ffffff'), (1, '#8e97a4')])))
    out.append(ellipse(70, 22, 6, 1.6, '#6e7684'))
    return out


DRAW = {
    '1f35f': fries,
    '1f32d': hot_dog,
    '1f96a': sandwich,
    '1f32e': taco,
    '1f32f': burrito,
    '1fad4': tamale,
    '1f959': stuffed_flatbread,
    '1f9c6': falafel,
    '1f95a': egg,
    '1f373': cooking,
    '1f958': shallow_pan,
    '1f372': pot_of_food,
    '1fad5': fondue,
    '1f963': bowl_with_spoon,
    '1f957': green_salad,
    '1f37f': popcorn,
    '1f9c8': butter,
    '1f9c2': salt,
    '1f96b': canned_food,
}
