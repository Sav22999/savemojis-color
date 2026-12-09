"""SavEmojis Color 3D (style B) — sweets. One maker per emoji, each drawn from the real sweet as it is served."""

from sets3d._food_k import *  # noqa: F401,F403
from sets3d._food_veg import rot_pts, scale_pts
from sets3d._food_dishes import CERAMIC, METAL, _glass_c

CONE = dict(hi='#ffe8b8', light='#f6c676', base='#e0a048', shade='#bc7a2a', deep='#7e4a12', bounce='#c8863a')
CREAM = dict(hi='#ffffff', light='#ffffff', base='#fbf7ee', shade='#e6dccb', deep='#b0a088', bounce='#d8ccb8')
STRAW = dict(hi='#ffa0a0', light='#ff5a5e', base='#e8203a', shade='#bc1028', deep='#7e0618', bounce='#c8202e')
CHOC = dict(hi='#b88a6a', light='#8a5a3a', base='#62361e', shade='#4a2412', deep='#261006', bounce='#542c18')


def berry(art, x, y, r, a=0):
    """A small strawberry (for cakes): a rounded cone with seeds and a green crown."""
    pts = rot_pts([(x, y - r * .9), (x + r * .9, y - r * .6), (x + r * .8, y + r * .3), (x, y + r * 1.15), (x - r * .8, y + r * .3),
                   (x - r * .9, y - r * .6)], a, (x, y))
    out = [path(sd(pts), art.ball(STRAW, .38, .32, .8))]
    for dx, dy in ((-.35, -.2), (.3, -.25), (0, .25), (-.3, .45), (.3, .4)):
        px, py = rot_pts([(x + dx * r, y + dy * r)], a, (x, y))[0]
        out.append(ellipse(px, py, r * .07, r * .11, '#ffe890'))
    out.append(coat(art, pts, '#ff9a9a', hl=.5, dots=1, edge=.3))
    top = rot_pts([(x - r * .8, y - r * .75), (x - r * .2, y - r * 1.05), (x, y - r * .8), (x + r * .3, y - r * 1.1),
                   (x + r * .85, y - r * .7), (x, y - r * .6)], a, (x, y))
    out.append(path(sd(top, .5), art.lin([(0, '#8ad44a'), (1, '#2e7a24')])))
    return out


def swirl_pts(cx, cy, w, tiers, h, tip):
    """The outline of a piped swirl (soft-serve, frosting): tiers stacked, each a little narrower, a curled tip."""
    left, right = [], []
    y = cy
    for i in range(tiers):
        ww = w * (1 - i / (tiers + .6))
        left += [(cx - ww, y), (cx - ww * .9, y - h * .55)]
        right += [(cx + ww, y - h * .25), (cx + ww * .88, y - h * .75)]
        y -= h
    right = right
    out = left + [(cx - w * .12, y + h * .2), (cx + tip[0], cy - tiers * h - tip[1]), (cx + w * .2, y + h * .3)] + right[::-1]
    return out


def piped(art, cx, base_y, w, tiers, h, m, tip=(6, 14), tint='#ffffff'):
    """A piped swirl: one silhouette, the grooves between the coils as soft shades, a light on each coil."""
    pts = swirl_pts(cx, base_y, w, tiers, h, tip)
    out = [path(sd(pts, .9), art.ball(m, .4, .3, .85))]
    y = base_y
    for i in range(tiers):
        ww = w * (1 - i / (tiers + .6))
        out += line(art, [(cx - ww * .9, y - h * .35), (cx, y - h * .1), (cx + ww * .95, y - h * .55)], 3.4, m['deep'], .3)
        out += line(art, [(cx - ww * .7, y - h * .7), (cx - ww * .1, y - h * .55), (cx + ww * .5, y - h * .8)], 3,
                    '#ffffff', .55)
        y -= h
    out.append(coat(art, pts, tint, hl=.4, edge=.25, k=.9))
    return out


# ---------------------------------------------------------------- 🍦 soft ice cream

def soft_ice_cream(art):
    out = [shadow(art, 64, 122, 18, 3, .25)]
    cone = [(40, 64), (88, 64), (66, 122), (62, 122)]
    out.append(path(poly_d(r1(rounded_pts(cone, [3, 3, 2, 2]))), art.tube(CONE, 40, 0, 88, 0, user=True)))
    for k in range(-3, 5):
        out.append(path(poly_d(r1(clip([(40 + k * 10, 62), (43 + k * 10, 62), (72 + k * 4, 124), (69 + k * 4, 124)], cone))),
                        '#9a5a1a', .4))
        out.append(path(poly_d(r1(clip([(88 - k * 10, 62), (85 - k * 10, 62), (56 - k * 4, 124), (59 - k * 4, 124)], cone))),
                        '#9a5a1a', .4))
    out.append(path(poly_d(r1([(38, 62), (90, 62), (89, 70), (39, 70)])), art.tube(CONE, 38, 0, 90, 0, user=True)))
    out += piped(art, 64, 68, 27, 4, 15.5, dict(hi='#ffffff', light='#ffffff', base='#f8f0dc', shade='#d6c09a',
                                               deep='#8a6e44', bounce='#ccb690'), tip=(8, 10), tint='#fff8ec')
    return out


# ---------------------------------------------------------------- 🍧 shaved ice

def shaved_ice(art):
    out = [shadow(art, 64, 120, 34, 4, .28)]
    # a glass dish on a foot, a tall mound of fine ice soaked with strawberry syrup at the top
    foot = lathe(64, [(98, 6), (110, 8), (116, 24)], e=.25, smooth=False)
    out.append(path(poly_d(foot), art.lin([(0, '#c8dcea', .9), (.5, '#ffffff', .6), (1, '#8ea8bc', .9)], 40, 0, 88, 0,
                                          user=True)))
    mound = [(20, 74), (24, 52), (38, 30), (56, 18), (72, 18), (90, 30), (104, 52), (108, 74)]
    out.append(path(sd(mound + [(64, 80)], .9), art.ball(dict(hi='#ffffff', light='#ffffff', base='#f4f8fc', shade='#d4dee8',
                                                               deep='#9aaabc', bounce='#c8d4e0'), .4, .3, .8)))
    syrup = [(28, 46), (40, 28), (58, 18), (74, 18), (92, 30), (100, 46), (92, 50), (86, 62), (80, 52), (66, 58), (58, 50),
             (48, 64), (42, 50)]
    out.append(path(sd(syrup, .8), art.lin([(0, '#ff6a7a', .95), (1, '#d81e3e', .9)], 0, 0, 0, 1)))
    for i in range(20):
        x, y = 30 + (i * 37) % 70, 30 + (i * 23) % 44
        if inside((x, y), smooth_pts(r1(mound), 3)):
            out.append(circle(x, y, 1.1, '#ffffff', .8))
    out.append(coat(art, mound + [(64, 80)], '#ffffff', hl=.45, edge=.2, dots=1, k=.9))
    bowl = lathe(64, [(70, 48), (82, 44), (96, 18)], e=.24)
    out.append(path(poly_d(bowl), art.lin([(0, '#9fb8cc', .7), (.15, '#d8ecf8', .35), (.5, '#ffffff', .2), (.85, '#d8ecf8', .4),
                                           (1, '#7f9cb4', .75)], 16, 0, 112, 0, user=True)))
    out.append(path(poly_d(r1(ellipse_pts(64, 70, 48, 11.5, 24, a0=0, a1=180) + ellipse_pts(64, 72, 46, 10.5, 24, a0=180,
                                                                                           a1=0))), '#ffffff', .7))
    out.append(streak(art, 30, 74, 90, 4, .6))
    return out


# ---------------------------------------------------------------- 🍨 ice cream

def ice_cream(art):
    out = [shadow(art, 64, 120, 34, 4, .28)]
    # a metal sundae coupe with three scoops (strawberry, vanilla, chocolate) and a wafer
    foot = lathe(64, [(92, 5), (108, 7), (116, 26)], e=.25, smooth=False)
    out.append(path(poly_d(foot), art.tube(METAL, 38, 0, 90, 0, user=True)))
    out.append(path(poly_d(r1(rounded_pts([(40, 22), (58, 46), (58, 60), (46, 52), (36, 28)], 2))),
                    art.lin([(0, '#ffe8b8'), (1, '#c8863a')], 0, 0, 1, 0)))
    for x, y, r, c in ((44, 60, 20, '#ff9ab0'), (84, 60, 20, '#7a4a2a'), (64, 44, 21, '#fbf3dc')):
        if c == '#fbf3dc':
            m = dict(hi='#ffffff', light='#fffef6', base='#fbf3dc', shade='#e6d6b0', deep='#b09a6a', bounce='#d8c8a0')
        elif c == '#7a4a2a':
            m = CHOC
        else:
            m = dict(ramp(c), hi='#fff0f4')
        lump = [polar(x, y, r * (1 if i % 2 else .94), i * 30) for i in range(12)]
        lump = [(px, max(py, py)) for px, py in lump]
        out.append(circle(x + 1.5, y + 3, r, art.fade('#3a2a1a', .3)))
        out.append(path(sd(lump), art.ball(m, .4, .32, .8)))
        out.append(coat(art, lump, lighter(m['light'], .3), hl=.42, edge=.25))
    bowl = lathe(64, [(66, 52), (80, 44), (94, 10)], e=.22)
    out.append(path(poly_d(bowl), art.tube(METAL, 12, 0, 116, 0, user=True)))
    out.append(ellipse(64, 66, 52, 11.5, art.lin([(0, '#ffffff'), (1, '#8e97a4')])))
    out.append(path(poly_d(r1(ellipse_pts(64, 66, 52, 11.5, 24, a0=180, a1=360))), '#c4cad3', .0))
    out.append(coat(art, bowl, '#ffffff', poly=True, hl=.45, edge=0, dots=1))
    out.append(berry(art, 66, 22, 7, 10)[0])
    out.append(circle(66, 22, 6.5, art.ball(ramp('#d81e3e'), .38, .3, .75)))
    out.append(circle(64, 19.5, 1.4, WHITE, .85))
    out += stem_c(art, [(66, 16), (70, 8), (76, 4)], 1.8, 1.4, ramp('#5a8a2a'))
    return out


# ---------------------------------------------------------------- 🍩 doughnut

def doughnut(art):
    dough = dict(hi='#ffe0a8', light='#f0b060', base='#d48a3a', shade='#ae6420', deep='#6e3a0e', bounce='#bc7430')
    cx, cy, rx, ry, h = 64, 58, 52, 32, 14
    out = [shadow(art, 64, 104, 54, 7, .3)]
    side = ellipse_pts(cx, cy, rx, ry, 30, a0=180, a1=360) + ellipse_pts(cx, cy + h, rx, ry, 30, a0=0, a1=180)
    out.append(path(poly_d(r1(side)), art.lin([(0, dough['light']), (.4, dough['base']), (1, dough['deep'])], 0, cy,
                                              0, cy + ry + h, user=True)))
    # the pink icing over the top, with soft drips over the edge
    ic = []
    for i in range(36):
        a = i * 10
        d = 3 + 4 * abs(math.sin(i * 1.7)) if 10 < a < 170 else 0
        ic.append((cx + (rx - 2) * math.cos(math.radians(a)), cy + (ry - 1.5) * math.sin(math.radians(a)) + d))
    out.append(path(sd(ic), art.rad([(0, '#ffd0e0'), (.55, '#ff8ab0'), (.85, '#f06090'), (1, '#c83a6a')], .45, .4, .6)))
    out.append(ellipse(cx, cy, rx - 2, ry - 1.5, art.rad([(0, '#e05a88'), (.3, '#ff8ab0'), (.65, '#ffb8d0'), (.82, '#ff9ab8'),
                                                          (1, '#f070a0')], .5, .5, .52)))
    out.append(ellipse(cx, cy + 1, 21, 12, art.lin([(0, '#5a2a08'), (.5, '#2a1004'), (1, '#8e4c18')])))
    out.append(ellipse(cx, cy + 5, 14, 6.5, '#ffffff'))
    out.append(ellipse(cx, cy + 1, 23, 14, art.lin([(0, '#c83a6a', .8), (1, '#c83a6a', 0)])))
    cols = ['#ffffff', '#5ac8fa', '#ffd23a', '#7ad65a', '#af52de', '#ff6a3a']
    for i in range(20):
        a = i * 18 + 7
        d = .6 + .28 * ((i * 7) % 3) / 2
        x, y = cx + (rx - 4) * d * math.cos(math.radians(a)), cy + (ry - 3) * d * math.sin(math.radians(a))
        out.append(path(poly_d(strip([(x - 3.6, y), (x + 3.6, y)], 3, 3)), cols[i % len(cols)],
                        transform=f'rotate({(i * 47) % 180} {num(x)} {num(y)})'))
    from kit3d import glass as g
    out.append(g(art, ellipse_pts(cx, cy, rx, ry, 32), '#ffc0d8', hl=.45, rim=.2, edge=.3, dots=1,
                 element=lambda f: ellipse(cx, cy, rx, ry, f)))
    return out


# ---------------------------------------------------------------- 🍪 cookie

def cookie(art):
    m = dict(hi='#ffe0a8', light='#f0b866', base='#d8954a', shade='#b4702c', deep='#764210', bounce='#c07e38')
    out = [shadow(art, 64, 110, 54, 6, .3)]
    edge = [polar(64, 62, 50 + (3 if i % 3 == 0 else 0) - (2 if i % 4 == 1 else 0), i * 20) for i in range(18)]
    edge = [(x, 62 + (y - 62) * .86) for x, y in edge]
    out.append(path(sd([(x + 1, y + 6) for x, y in edge]), art.lin([(0, m['shade']), (1, m['deep'])], 0, 0, 0, 1)))
    out.append(path(sd(edge), art.ball(m, .4, .32, .8)))
    for x, y in ((40, 48), (62, 40), (86, 50), (50, 70), (76, 70), (30, 66), (96, 70), (64, 88), (42, 88), (86, 88),
                 (62, 58)):
        lump = [polar(x, y, 6.6 * (1 if i % 2 else .8), i * 60 + x) for i in range(6)]
        out.append(path(sd([(px + .8, py + 1.6) for px, py in lump]), '#4a2004', .5))
        out.append(path(sd(lump), art.ball(CHOC, .38, .3, .8)))
    for x, y in ((52, 54), (72, 82), (88, 60), (36, 78)):
        out += line(art, [(x - 6, y), (x, y - 2), (x + 6, y + 1)], 1.8, '#9a5a1e', .45)
    out.append(coat(art, edge, '#ffd8a0', hl=.38, edge=.3))
    return out


# ---------------------------------------------------------------- 🍰 shortcake

def shortcake(art):
    sponge = dict(hi='#fff8e0', light='#ffecbc', base='#f8d890', shade='#e0b868', deep='#a8823a', bounce='#e8c478')
    out = [shadow(art, 64, 114, 58, 6, .3)]
    out += plate(art, 64, 102, 58, 16)
    A, B, C = (14, 66), (80, 40), (112, 64)    # the triangle of the top: tip at the left, back, front-right
    h = 36
    front = [A, C, (C[0], C[1] + h), (A[0], A[1] + h)]
    side = [C, B, (B[0], B[1] + h), (C[0], C[1] + h)]
    out.append(path(poly_d(r1(side)), art.lin([(0, '#f2eee6'), (1, '#c8bfb0')], 0, 0, 1, 0)))
    # the cut face: sponge, cream and strawberry layers
    def band(y0, y1):
        return [(A[0], A[1] + y0), (C[0], C[1] + y0), (C[0], C[1] + y1), (A[0], A[1] + y1)]
    out.append(path(poly_d(r1(band(0, h))), art.lin([(0, sponge['light']), (1, sponge['shade'])], 0, 0, 0, 1)))
    out.append(path(poly_d(r1(band(0, 4))), '#ffffff'))
    out.append(path(poly_d(r1(band(15, 22))), art.lin([(0, '#ffffff'), (1, '#efe6d8')], 0, 0, 0, 1)))
    for t in (.2, .45, .7, .92):
        p = lerp((A[0], A[1] + 18.5), (C[0], C[1] + 18.5), t)
        out.append(ellipse(p[0], p[1], 5, 3, art.rad([(0, '#ff8a8a'), (1, '#d81e3e')], .4, .35, .7)))
        out.append(ellipse(p[0], p[1], 2.4, 1.4, '#fff0f0', .8))
    out.append(path(poly_d(r1(band(h - 3, h))), '#e0b868', .6))
    # the cream top, a rosette and the strawberry
    out.append(path(poly_d(r1(rounded_pts([A, B, C], 3))), art.lin([(0, '#ffffff'), (1, '#eee6da')], 0, 0, 1, 1)))
    out.append(path(poly_d(r1([A, C, (C[0], C[1] + 2), (A[0], A[1] + 2)])), '#ffffff'))
    out.append(coat(art, [A, B, C, (C[0], C[1] + h), (A[0], A[1] + h)], '#ffffff', poly=True, hl=.35, edge=.2))
    out += piped(art, 80, 56, 11, 2, 7, CREAM, tip=(3, 6))
    out += berry(art, 62, 46, 11, -10)
    return out


# ---------------------------------------------------------------- 🧁 cupcake

def cupcake(art):
    out = [shadow(art, 64, 120, 40, 5, .3)]
    cup = lathe(64, [(70, 42), (118, 32)], e=.2, smooth=False)
    out.append(path(poly_d(cup), art.tube(dict(hi='#d8f4ff', light='#9ad8f6', base='#5ab4e8', shade='#3a8ac8',
                                                deep='#1e5a98', bounce='#4a9ad8'), 22, 0, 106, 0, user=True)))
    for i in range(-5, 6):
        u = i / 6
        x0, x1 = 64 + 42 * u, 64 + 32 * u
        y0 = 70 + 8.4 * (1 - u * u) ** .5
        y1 = 118 + 6.4 * (1 - u * u) ** .5
        out.append(path(poly_d(strip([(x0, y0), (x1, y1)], 2.6, 2)), '#1e5a98', .3))
        out.append(path(poly_d(strip([(x0 - 2.5, y0), (x1 - 2, y1)], 1.6, 1.2)), '#ffffff', .45))
    out.append(path(poly_d(cup), art.lin([(0, '#ffffff', 0), (.6, '#ffffff', 0), (1, '#0a2a4a', .3)], 0, 70, 0, 126,
                                         user=True)))
    # the cake dome just over the paper, the pink buttercream swirl, sprinkles and a cherry
    out.append(path(sd([(20, 72), (30, 60), (64, 54), (98, 60), (108, 72), (64, 80)], .8),
                    art.lin([(0, '#e8b070'), (1, '#a8682a')], 0, 0, 0, 1)))
    out += piped(art, 64, 70, 42, 3, 15, dict(hi='#fff0f6', light='#ffc2d8', base='#ff94b8', shade='#ec6a98',
                                               deep='#b83a6a', bounce='#e06090'), tip=(4, 8), tint='#ffd0e0')
    cols = ['#ffffff', '#5ac8fa', '#ffd23a', '#7ad65a', '#af52de']
    for i, (x, y) in enumerate(((40, 60), (56, 50), (76, 52), (90, 62), (48, 40), (70, 36), (84, 44), (60, 64), (34, 66),
                                (96, 52), (62, 26))):
        out.append(path(poly_d(strip([(x - 2.4, y), (x + 2.4, y)], 2, 2)), cols[i % len(cols)],
                        transform=f'rotate({(i * 53) % 180} {x} {y})'))
    out += sphere(art, 66, 16, 8, ramp('#d81e3e'), hl=.55, dots=1, edge=.3)
    out += stem_c(art, [(67, 9), (70, 3), (76, 0)], 1.8, 1.4, ramp('#5a8a2a'))
    return out


# ---------------------------------------------------------------- 🥧 pie

def pie(art):
    out = [shadow(art, 64, 112, 58, 7, .3)]
    cx, cy, rx, ry = 64, 62, 54, 32
    # the dish, the fluted crust rim, the lattice over the red cherry filling
    dish = ellipse_pts(cx, cy + 8, rx + 2, ry + 2, 30, a0=0, a1=180) + ellipse_pts(cx, cy, rx + 2, ry + 2, 30, a0=180, a1=0)
    out.append(path(poly_d(r1(dish)), art.lin([(0, '#f0f2f6'), (1, '#8e98a8')], 0, 0, 0, 1)))
    out.append(path(poly_d(r1(ellipse_pts(cx, cy + 9, rx - 2, ry - 1, 30, a0=0, a1=180) +
                              ellipse_pts(cx, cy + 2, rx - 2, ry - 1, 30, a0=180, a1=0))), '#5a6474', .0))
    rim_pts = [(cx + (rx + (2 if i % 2 else -1)) * math.cos(math.radians(i * 10)),
                cy + (ry + (1.6 if i % 2 else -.6)) * math.sin(math.radians(i * 10))) for i in range(36)]
    out.append(path(sd(rim_pts, .8), art.ball(CONE, .4, .32, .8)))
    out.append(ellipse(cx, cy + 1, rx - 9, ry - 6, art.rad([(0, '#e8405a'), (.7, '#b0142e'), (1, '#6a0814')], .45, .4, .6)))
    for x, y in ((48, 56), (74, 60), (62, 72), (86, 70), (40, 70)):
        out.append(circle(x, y, 2.4, '#ff6a7a', .6))
    filling = ellipse_pts(cx, cy + 1, rx - 9, ry - 6, 32)
    for k in (-2, -1, 0, 1, 2):
        for dirn in (1, -1):
            if dirn == 1:
                strp = [(cx + k * 15 - 4 - 30, cy - 40), (cx + k * 15 + 4 - 30, cy - 40), (cx + k * 15 + 4 + 30, cy + 40),
                        (cx + k * 15 - 4 + 30, cy + 40)]
                strp = [(cx + k * 18 - 5, cy - 40), (cx + k * 18 + 5, cy - 40), (cx + k * 18 + 5, cy + 40),
                        (cx + k * 18 - 5, cy + 40)]
            else:
                strp = [(cx - 60, cy + k * 11 - 3.4), (cx + 60, cy + k * 11 - 3.4), (cx + 60, cy + k * 11 + 3.4),
                        (cx - 60, cy + k * 11 + 3.4)]
            seg = clip(strp, filling)
            if len(seg) > 2:
                out.append(path(poly_d(r1([(x + 1, y + 2) for x, y in seg])), '#4a0810', .35))
                out.append(path(poly_d(r1(seg)), art.lin([(0, '#ffe0a8'), (.5, '#f0b866'), (1, '#c8843a')], 0, 0, 1, 1)))
    out.append(_glass_e(art, cx, cy, rx, ry, '#ffd8a0', .38))
    return out


def _glass_e(art, cx, cy, rx, ry, tint, hl=.42, dots=0):
    from kit3d import glass as g
    return g(art, ellipse_pts(cx, cy, rx, ry, 32), tint, hl=hl, rim=.2, edge=.3, dots=dots,
             element=lambda f: ellipse(cx, cy, rx, ry, f))


# ---------------------------------------------------------------- 🍫 chocolate bar

def chocolate_bar(art):
    out = [shadow(art, 64, 116, 50, 5, .3)]
    g = []
    # the bar of squares in its thick edge, half out of the red paper wrapper and the gold foil
    g.append(path(poly_d(r1([(30, 4), (98, 4), (102, 8), (102, 118), (34, 118), (30, 114)])), '#2a1006'))
    g.append(path(poly_d(r1([(26, 6), (98, 6), (98, 116), (26, 116)])), art.lin([(0, '#7a4a2a'), (1, '#4a2412')], 0, 0, 1, 1)))
    for i in range(2):
        for j in range(3):
            x, y = 30 + i * 34, 10 + j * 22
            sq = [(x, y), (x + 30, y), (x + 30, y + 18), (x, y + 18)]
            g.append(path(poly_d(r1(sq)), art.lin([(0, '#a8704a'), (.3, '#7a4a2a'), (1, '#4a2412')], 0, 0, 1, 1)))
            g.append(path(poly_d(r1([(x + 4, y + 4), (x + 26, y + 4), (x + 26, y + 14), (x + 4, y + 14)])),
                          art.lin([(0, '#5a3018'), (1, '#8a5a3a')], 0, 0, 1, 1)))
    g.append(path(poly_d(r1([(22, 70), (102, 66), (104, 120), (24, 122)])), art.lin([(0, '#fff2b0'), (.3, '#e8b030'),
                                                                                (.6, '#ffe07a'), (1, '#b07a10')], 0, 0, 1, 0)))
    for x in (36, 56, 78, 94):
        g += line(art, [(x, 70), (x + 2, 96), (x - 1, 120)], 1.6, '#fff8d0', .6)
    wrap = [(20, 78), (106, 74), (108, 124), (22, 126)]
    g.append(path(poly_d(r1(wrap)), art.lin([(0, '#ff6a5a'), (.4, '#d8241e'), (1, '#8a0e0a')], 0, 0, 1, 0)))
    g.append(path(poly_d(r1([(20, 84), (106, 80), (106, 86), (20, 90)])), '#ffd23a', .9))
    g.append(path(poly_d(r1([(20, 78), (106, 74), (106, 76), (20, 80)])), '#ffffff', .5))
    out.append(group(g, 'rotate(-14 64 64) translate(64 64) scale(.86) translate(-64 -64)'))
    return out


# ---------------------------------------------------------------- 🍬 candy

def candy(art):
    out = [shadow(art, 64, 102, 54, 6, .3)]
    g = []
    # a round sweet in a striped wrapper twisted at both ends
    for s in (-1, 1):
        tw = [(64 + s * 30, 60), (64 + s * 46, 46), (64 + s * 60, 40), (64 + s * 56, 64), (64 + s * 60, 88), (64 + s * 46, 82),
              (64 + s * 30, 68)]
        g.append(path(sd(tw, .7), art.lin([(0, '#ffb0c0'), (.5, '#ff6a8a'), (1, '#c8284a')], 0, 0, 0, 1)))
        for k in (-1, 0, 1):
            g += line(art, [(64 + s * 34, 64 + k * 2), (64 + s * 56, 64 + k * 18)], 1.6, '#ffffff', .55)
    body = ellipse_pts(64, 64, 32, 26, 32)
    g.append(path(poly_d(r1(body)), art.ball(dict(hi='#ffe0e8', light='#ff9ab0', base='#ff5a7e', shade='#e0305a',
                                                  deep='#9a1034', bounce='#e83a62'), .38, .32, .78)))
    for k in range(-3, 4):
        st = clip([(64 + k * 12 - 8, 30), (64 + k * 12 - 2, 30), (64 + k * 12 + 10, 98), (64 + k * 12 + 4, 98)], body)
        if len(st) > 2:
            g.append(path(poly_d(r1(st)), '#ffffff', .85))
    g.append(path(poly_d(r1(body)), art.lin([(0, '#ffffff', .2), (.45, '#ffffff', 0), (1, '#6a0820', .3)], 0, 0, 1, 1)))
    g.append(coat(art, body, '#ffc0d0', poly=True, hl=.55, dots=1, edge=.3))
    out.append(group(g, 'rotate(-18 64 64)'))
    return out


# ---------------------------------------------------------------- 🍭 lollipop

def lollipop(art):
    out = [shadow(art, 70, 122, 16, 3, .25)]
    out.append(path(poly_d(strip([(66, 76), (72, 122)], 6, 6)), art.lin([(0, '#ffffff'), (.6, '#e8e8e8'), (1, '#a8a8a8')],
                                                                    0, 0, 1, 0)))
    cx, cy, R = 62, 46, 40
    out.append(circle(cx, cy, R, '#ffffff'))
    cols = ['#ff4a5a', '#ffb02a', '#ffe24a', '#5ad06a', '#4aa8ff', '#b05ae0']
    for k, c in enumerate(cols):
        pts = []
        for i in range(40):
            t = i / 39
            a = t * 520 + k * 60
            r = 4 + t * (R - 3)
            pts.append((cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))))
        out.append(path(poly_d(r1(clip(strip(pts, 2, 10, per=1), circle_pts(cx, cy, R - .5, 40)))), c))
    out.append(circle(cx, cy, R, art.rad([(0, '#ffffff', .25), (.4, '#ffffff', 0), (.8, '#3a0a2a', 0), (1, '#3a0a2a', .35)],
                                        .38, .32, .78)))
    out.append(_glass_c(art, cx, cy, R, '#ffffff', .55, 1))
    return out


# ---------------------------------------------------------------- 🍮 custard

def custard(art):
    flan = dict(hi='#fffbe0', light='#fff0a8', base='#fadc78', shade='#e8bc4a', deep='#a87c18', bounce='#f0c860')
    out = [shadow(art, 64, 116, 58, 6, .3)]
    out += plate(art, 64, 102, 58, 16)
    out.append(ellipse(64, 102, 48, 10, '#a8500e', .85))
    body = [(22, 96), (30, 48), (40, 40), (64, 37), (88, 40), (98, 48), (106, 96), (64, 106)]
    out.append(path(sd(body, .6), art.tube(flan, 22, 0, 106, 0, user=True)))
    out.append(path(sd(body, .6), art.lin([(0, '#ffffff', 0), (.7, '#a87c18', 0), (1, '#a87c18', .25)], 0, 40, 0, 106,
                                          user=True)))
    out.append(coat(art, body, '#fff8d0', hl=.42, edge=.3, k=.6))
    # the caramel: a glossy amber cap running down the sides
    car = [(30, 50), (38, 38), (64, 34), (90, 38), (98, 50), (96, 58), (90, 56), (86, 70), (80, 58), (66, 60), (58, 74),
           (52, 60), (42, 60), (36, 66), (32, 58)]
    out.append(path(sd(car, .7), art.lin([(0, '#d8701a'), (.5, '#a8460a'), (1, '#6a2604')], 0, 0, 0, 1)))
    out.append(ellipse(64, 42, 30, 7, art.lin([(0, '#f0a050'), (1, '#c05a10')])))
    out.append(ellipse(52, 40, 12, 2.4, '#ffe0b0', .7))
    return out


# ---------------------------------------------------------------- 🍯 honey pot

def honey_pot(art):
    clay = dict(hi='#ffd8a0', light='#f0a050', base='#d07a2a', shade='#a85a18', deep='#663008', bounce='#b86a22')
    out = [shadow(art, 64, 120, 46, 6, .3)]
    # the honey dipper leaning out of the pot
    out.append(path(poly_d(strip([(78, 40), (110, 6)], 5, 4)), art.lin([(0, '#e8b878'), (1, '#9a6a3a')], 0, 0, 1, 0)))
    out += vbody(art, 64, [(40, 34), (56, 46), (86, 50), (114, 36)], clay, e=.22, hl=.45, dots=1)
    out.append(ellipse(64, 40, 36, 8, art.lin([(0, '#ffd8a0'), (1, '#8a4410')])))
    out.append(ellipse(64, 41, 32, 6.5, art.rad([(0, '#ffe07a'), (.6, '#f0a818'), (1, '#b86a08')], .45, .4, .6)))
    # honey running down from the rim
    drip = [(30, 44), (44, 46), (64, 48), (84, 46), (98, 44), (100, 52), (94, 56), (90, 72), (86, 58), (74, 60), (70, 82),
            (64, 60), (52, 58), (46, 70), (40, 56), (32, 52)]
    out.append(path(sd(drip, .7), art.lin([(0, '#ffd84a', .95), (.6, '#f0a010', .95), (1, '#c87808', .95)], 0, 0, 0, 1)))
    for x, y in ((50, 50), (88, 52), (72, 64)):
        out.append(ellipse(x, y, 3.4, 1.4, '#fff6c0', .7))
    # the honey dipper's head: a round wooden head ringed with grooves, coated and dripping honey
    hx, hy, ang = 82, 32, -48
    ux, uy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    out.append(ellipse(hx + 1, hy + 2, 12, 9, art.fade('#5a2a04', .35), rot=ang))
    out.append(ellipse(hx, hy, 12, 9, art.rad([(0, '#f8d498'), (.6, '#d49a58'), (1, '#8a5a2a')], .4, .35, .7), rot=ang))
    for k in (-6, -2, 2, 6):
        cx, cy = hx + ux * k, hy + uy * k
        r = 8.6 * (1 - (k / 12) ** 2) ** .5
        out += line(art, [(cx - uy * r, cy + ux * r), (cx + ux * 1.2, cy + uy * 1.2), (cx + uy * r, cy - ux * r)], 1.8,
                    '#6a3a14', .65)
    out.append(path(sd([(hx - 9, hy + 2), (hx - 2, hy + 6), (hx + 6, hy + 4), (hx + 4, hy + 9), (hx + 1, hy + 16),
                        (hx - 2, hy + 9), (hx - 8, hy + 7)], .7), art.lin([(0, '#ffd84a', .9), (1, '#e09010', .95)], 0, 0, 0, 1)))
    out.append(ellipse(hx + 1, hy + 18.5, 2.2, 2.8, '#f0a818'))
    out.append(ellipse(hx - 3, hy - 3, 3.4, 2, '#fff6dc', .7, rot=ang))
    return out


DRAW = {
    '1f366': soft_ice_cream,
    '1f367': shaved_ice,
    '1f368': ice_cream,
    '1f369': doughnut,
    '1f36a': cookie,
    '1f370': shortcake,
    '1f9c1': cupcake,
    '1f967': pie,
    '1f36b': chocolate_bar,
    '1f36c': candy,
    '1f36d': lollipop,
    '1f36e': custard,
    '1f36f': honey_pot,
}
