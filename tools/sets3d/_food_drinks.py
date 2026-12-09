"""SavEmojis Color 3D (style B) — drinks. One maker per emoji, each drawn from the real drink in its real glass, cup or
bottle: clear glass is a light translucent body with darker edges and one streak, the drink seen through it."""

from sets3d._food_k import *  # noqa: F401,F403
from sets3d._food_veg import rot_pts, scale_pts
from sets3d._food_dishes import steam, CERAMIC, METAL, _glass_c

GLASS_EDGE = '#8fa8bc'


def _interp(prof, y):
    """The radius of a profile [(y, r), ...] at height y (linear)."""
    for (y0, r0), (y1, r1) in zip(prof, prof[1:]):
        if y0 <= y <= y1:
            return r0 + (r1 - r0) * (y - y0) / ((y1 - y0) or 1)
    return prof[-1][1] if y > prof[-1][0] else prof[0][1]


def glass_drink(art, cx, prof, level, liquid, e=.2, wall=2.2, surface=None, op=.32, streaks=((-.62, .55),), foam=None):
    """A clear glass with a drink: the drink (a lathe inset by the wall, from `level` down), its surface ellipse, the
    glass over it, the rim. prof: [(y, r), ...] top to bottom (straight segments). liquid: a ramp() dict."""
    out = []
    top_y, top_r = prof[0]
    bot_y = prof[-1][0]
    inner = [(y, max(1, r - wall)) for y, r in prof if y >= level]
    lr = _interp(prof, level) - wall
    inner = [(level, lr)] + [p for p in inner if p[0] > level]
    inner[-1] = (inner[-1][0] - wall * 1.5, inner[-1][1])
    if liquid:
        lp = lathe(cx, inner, e, smooth=False)
        rmax = max(r for _, r in inner)
        out.append(path(poly_d(lp), art.tube(liquid, cx - rmax, 0, cx + rmax, 0, user=True)))
        out.append(path(poly_d(lp), art.lin([(0, liquid['deep'], 0), (.6, liquid['deep'], 0), (1, liquid['deep'], .35)],
                                            0, level, 0, bot_y, user=True)))
        out.append(ellipse(cx, level, lr, lr * e, surface or art.lin([(0, liquid['light']), (1, liquid['base'])])))
    if foam:
        out += foam
    body, pts = glass_vessel(art, cx, prof, e=e, op=op, smooth=False)
    out += body
    rmax = max(r for _, r in prof)
    for u, o in streaks:
        x = cx + u * rmax
        y0 = top_y + 6
        out.append(streak(art, x, y0, bot_y - 6, max(2.4, rmax * .12), o))
    out.append(path(poly_d(r1(ellipse_pts(cx, top_y, top_r, top_r * e, 24, a0=180, a1=360) +
                              ellipse_pts(cx, top_y, top_r - 1.4, top_r * e - 1, 24, a0=360, a1=180))), GLASS_EDGE, .8))
    out.append(path(poly_d(r1(ellipse_pts(cx, top_y, top_r, top_r * e, 24, a0=0, a1=180) +
                              ellipse_pts(cx, top_y, top_r - 1.4, top_r * e - 1, 24, a0=180, a1=0))), '#ffffff', .9))
    return out, pts


BEER = dict(hi='#fff4b0', light='#ffd860', base='#f4b020', shade='#d88a0c', deep='#9a5a04', bounce='#e09a18')
MILK = dict(hi='#ffffff', light='#ffffff', base='#f8f8f6', shade='#e2e2de', deep='#b0b0aa', bounce='#d8d8d2')
WINE = dict(hi='#ff8a9a', light='#c8243e', base='#9a0e28', shade='#74081c', deep='#40020c', bounce='#880a22')
WHISKY = dict(hi='#ffe0a0', light='#f0a840', base='#c8741a', shade='#a0540e', deep='#5e2c04', bounce='#b06416')


def foam_head(art, cx, y, r, e=.2, h=10, drip=True):
    """A beer head: a white creamy cap with soft bubbles, spilling a little over the rim."""
    cap = ellipse_pts(cx, y, r + 2, (r + 2) * e, 20, a0=0, a1=180)
    top = [(cx - r - 3, y), (cx - r, y - h * .7), (cx - r * .5, y - h * 1.1), (cx, y - h * 1.2), (cx + r * .5, y - h),
           (cx + r + 1, y - h * .6), (cx + r + 3, y)]
    pts = top + cap[1:-1][::-1][::-1]
    pts = top + [(x, yy + (5 if drip and abs(x - (cx + r * .6)) < 5 else 0)) for x, yy in cap[1:-1]]
    out = [path(sd(pts, .8), art.ball(dict(hi='#ffffff', light='#ffffff', base='#fbf8f0', shade='#e6dcc8', deep='#b0a080',
                                          bounce='#d8ccb4'), .4, .3, .85))]
    for dx, dy, rr in ((-r * .5, -h * .6, 3), (r * .1, -h * .8, 2.4), (r * .5, -h * .4, 2.8), (-r * .1, -h * .2, 2)):
        out.append(circle(cx + dx, y + dy, rr, art.rad([(0, '#ffffff'), (.7, '#ffffff', .4), (1, '#d8ccb4', .6)])))
    return out


# ---------------------------------------------------------------- 🍼 baby bottle

def baby_bottle(art):
    out = [shadow(art, 64, 120, 26, 4, .28)]
    g = []
    prof = [(46, 22), (112, 22)]
    gd, pts = glass_drink(art, 64, prof, 58, MILK, e=.22, op=.3)
    g += gd
    for k, y in enumerate((66, 78, 90, 102)):
        g.append(path(poly_d(r1([(46, y), (54 if k % 2 else 58, y), (54 if k % 2 else 58, y + 1.4), (46, y + 1.4)])),
                      '#6aa6dc', .8))
    # the screw collar and the soft silicone teat
    g.append(path(poly_d(lathe(64, [(32, 21), (46, 23.5)], .22, smooth=False)), art.tube(dict(hi='#d8f0ff', light='#8ad0f8',
                 base='#4aa8ec', shade='#2a7ac8', deep='#124a8a', bounce='#3a8ad8'), 40, 0, 88, 0, user=True)))
    for y in (36, 40):
        g.append(path(poly_d(r1(ellipse_pts(64, y, 23.4, 5, 16, a0=0, a1=180))), '#124a8a', .0))
    g.append(ellipse(64, 32, 21, 4.6, art.lin([(0, '#d8f0ff'), (1, '#2a7ac8')])))
    teat = [(48, 32), (52, 26), (58, 22), (59, 12), (62, 4), (66, 4), (69, 12), (70, 22), (76, 26), (80, 32)]
    g.append(path(sd(teat, .8), art.tube(dict(hi='#fff6e0', light='#ffe8c0', base='#f4d09a', shade='#d8aa6a', deep='#9a7038',
                                              bounce='#e0b880'), 48, 0, 80, 0, user=True)))
    g.append(coat(art, teat, '#fff6e0', hl=.4, edge=.2, k=.8))
    out.append(group(g, 'rotate(12 64 70)'))
    return out


# ---------------------------------------------------------------- 🥛 glass of milk

def glass_of_milk(art):
    out = [shadow(art, 64, 122, 34, 5, .28)]
    gd, pts = glass_drink(art, 64, [(16, 32), (118, 26)], 26, MILK, e=.2, op=.3, streaks=((-.62, .6), (.55, .3)))
    out += gd
    # a clearer glass edge and a cool shade down the milk's right side, so the white glass reads on white
    out.append(path(poly_d(r1(pts)), art.lin([(0, '#5a7896', .65), (.07, '#5a7896', .05), (.5, '#5a7896', 0),
                                              (.8, '#7890aa', .28), (1, '#4a6884', .75)], 36, 0, 92, 0, user=True)))
    out.append(path(poly_d(r1(ellipse_pts(64, 118, 26, 5.2, 20, a0=0, a1=180) + ellipse_pts(64, 113, 24, 4.6, 20, a0=180,
                                                                                         a1=0))), '#c8d8e4', .6))
    return out


# ---------------------------------------------------------------- 🫖 teapot

def teapot(art):
    glaze = dict(hi='#d8fff8', light='#7ae0d0', base='#2ab4a6', shade='#1a8a80', deep='#0a4e48', bounce='#22a094')
    out = [shadow(art, 64, 118, 52, 6, .3)]
    # the handle at the back right, the spout at the front left, the round body, the lid with its knob
    out.append(path(band_d(100, 72, 16, 8, -70, 80), art.lin([(0, glaze['light']), (.5, glaze['base']), (1, glaze['deep'])],
                                                            0, 0, 1, 1)))
    spout = [(30, 82), (20, 68), (12, 52), (6, 42), (14, 40), (24, 52), (36, 66), (40, 80)]
    out.append(path(sd(spout, .7), art.lin([(0, glaze['light']), (1, glaze['shade'])], 0, 0, 1, 1)))
    out.append(ellipse(10, 41, 4.4, 2.4, '#0a4e48', rot=-20))
    body = [(64, 44), (88, 48), (104, 64), (106, 86), (96, 104), (78, 114), (50, 114), (32, 104), (22, 86), (24, 64), (40, 48)]
    out += solid(art, body, glaze, lc=(.38, .32), r=.8, tint='#a0f0e4', hl=.55, dots=1, edge=.35)
    out.append(path(poly_d(r1(ellipse_pts(64, 76, 41, 9, 24, a0=0, a1=180) + ellipse_pts(64, 81, 41.5, 9, 24, a0=180,
                                                                                       a1=0))), '#ffffff', .75))
    out.append(ellipse(64, 46, 26, 6, art.lin([(0, '#8ae8da'), (1, '#0e5e56')])))
    lid = [(42, 46), (46, 38), (64, 34), (82, 38), (86, 46), (64, 50)]
    out += solid(art, lid, glaze, lc=(.38, .3), r=.85, hl=.4, edge=.3)
    out += sphere(art, 64, 28, 6, glaze, hl=.5, dots=1, edge=.3)
    return out


# ---------------------------------------------------------------- 🍵 teacup without handle

def teacup(art):
    clay = dict(hi='#f0f8e8', light='#cfe4c4', base='#a8c89a', shade='#7ea472', deep='#4a6e40', bounce='#90b484')
    out = [shadow(art, 64, 120, 42, 5, .3)]
    out += steam(art, ((48, 22, .4), (66, 28, 1.6), (82, 20, 2.8)), 44, 1)
    out += vbody(art, 64, [(46, 42), (80, 42), (112, 34), (118, 30)], clay, e=.22, hl=.4, dots=1)
    out.append(path(poly_d(r1(ellipse_pts(64, 92, 39, 8.6, 24, a0=0, a1=180) + ellipse_pts(64, 97, 37, 8.2, 24, a0=180,
                                                                                        a1=0))), '#4a6e40', .35))
    out.append(ellipse(64, 46, 42, 9.2, art.lin([(0, '#ffffff'), (1, '#7ea472')])))
    out.append(ellipse(64, 47, 38, 7.6, art.rad([(0, '#d8e87a'), (.6, '#a8c03a'), (1, '#6a8418')], .45, .4, .6)))
    out.append(ellipse(56, 46, 12, 2.2, '#f4f8c0', .6))
    return out


# ---------------------------------------------------------------- 🍶 sake

def sake(art):
    out = [shadow(art, 64, 120, 50, 5, .3)]
    # a white porcelain tokkuri painted with a blue band, a small ochoko cup beside it
    prof = [(14, 7), (26, 9), (40, 22), (66, 30), (94, 28), (116, 22)]
    out += vbody(art, 52, prof, CERAMIC, e=.2, hl=.5, dots=1, per=4)
    for y0, y1, op in ((62, 72, .85), (77, 80, .7)):
        out.append(path(poly_d(r1(ellipse_pts(52, y0, 30.2, 6, 20, a0=0, a1=180)[::-1] +
                                  ellipse_pts(52, y1, 30.2, 6, 20, a0=0, a1=180))), '#2e58a0', op))
    out.append(ellipse(52, 14, 7, 1.6, '#c4cad6'))
    cup = [(98, 92), (116, 89), (108, 116), (90, 116)]
    out += vbody(art, 102, [(92, 16), (116, 10)], CERAMIC, e=.24, hl=.4, dots=0, smooth=False)
    out.append(ellipse(102, 92, 16, 3.8, art.lin([(0, '#ffffff'), (1, '#a8b0bc')])))
    out.append(ellipse(102, 92.5, 13.5, 2.8, art.rad([(0, '#fffbe8'), (1, '#e8dcb0')])))
    out.append(path(poly_d(r1(lathe(102, [(102, 14.4), (106, 13.6)], .24, smooth=False))), '#2e58a0', .8))
    return out


# ---------------------------------------------------------------- 🍾 bottle with popping cork

def popping_bottle(art):
    green = dict(hi='#8ad890', light='#2e8a3e', base='#165a26', shade='#0c4018', deep='#04200a', bounce='#12502a')
    gold = dict(hi='#fff8d0', light='#ffe07a', base='#e8b030', shade='#b07a10', deep='#6a4404', bounce='#c88a20')
    A, k, T = 35, .7, (32, 107)                      # the tilt, the size, where the bottom of the bottle stands
    ca, sa = math.cos(math.radians(A)), math.sin(math.radians(A))

    def W(p):                                         # the bottle's own coordinates (upright, x = 64) to the tile's
        x, y = (p[0] - 64) * k, (p[1] - 120) * k
        return T[0] + x * ca - y * sa, T[1] + x * sa + y * ca

    def rr(y):                                        # the bottle's radius: lip, long neck, rounded shoulder, body
        if y < 14:
            return 7.8
        if y < 42:
            return 6.4 + (y - 14) * .04
        if y < 68:
            t = (y - 42) / 26
            return 7.5 + 14.5 * (3 * t * t - 2 * t ** 3) ** .8
        return 22
    ys = [8, 10, 14, 16] + list(range(20, 69, 4)) + [80, 100, 118]
    left = [(64 - rr(y), y) for y in ys]
    right = [(64 + rr(y), y) for y in ys[::-1]]
    bottom = [(64 - 22 * math.cos(t / 10 * math.pi), 118 + 4.4 * math.sin(t / 10 * math.pi)) for t in range(1, 10)]
    bottle = left + bottom + right
    out = [shadow(art, 46, 121, 32, 4.5, .3)]
    g = [path(sd(bottle, .5), art.tube(green, 42, 0, 86, 0, user=True)),
         path(sd(bottle, .5), art.lin([(0, '#000000', 0), (.72, '#000000', 0), (1, '#000000', .45)], 0, 8, 0, 123, user=True))]
    # a hint of the punt at the base, one soft glass highlight down the body and up the neck
    g.append(ellipse(64, 117.5, 14, 2.6, art.fade('#000000', .35)))
    g.append(streak(art, 50, 70, 112, 5, .6))
    g.append(streak(art, 59.5, 20, 46, 2.2, .45))
    # the gold foil wrapping the neck down to the shoulder, its lower edge crinkled
    fy = [8, 10, 14, 16, 22, 30, 38, 44, 48, 52]
    crinkle = [(64 - rr(52) * math.cos(t / 12 * math.pi), 52 + 2.2 * math.sin(t / 12 * math.pi) + (1.6 if t % 2 else -1.2))
               for t in range(1, 12)]
    foil = [(64 - rr(y) - .5, y) for y in fy] + crinkle + [(64 + rr(y) + .5, y) for y in fy[::-1]]
    g.append(path(poly_d(r1(foil)), art.tube(gold, 50, 0, 78, 0, user=True)))
    for y in (24, 34, 44):
        g += line(art, [(64 - rr(y) + 1, y), (64, y + 1.2), (64 + rr(y) - 1, y)], 1.2, '#8a5a08', .5)
    g.append(ellipse(64, 8.4, 7.8, 1.8, art.lin([(0, '#fff2b0'), (1, '#c08a20')])))
    # the label: a cream oval with a thin gold border, a small red emblem and two gold lines of lettering
    g.append(ellipse(64, 92, 16, 15, art.lin([(0, '#fff0a0'), (1, '#b88418')], 0, 0, 1, 1)))
    g.append(ellipse(64, 92, 14.4, 13.4, art.tube(dict(hi='#ffffff', light='#fffcf0', base='#f6eedc', shade='#d8ccb0',
                                                       deep='#9a8a68', bounce='#c8b898'), 49.6, 0, 78.4, 0, user=True)))
    g.append(path(poly_d(r1([(60, 84), (68, 84), (68, 89), (64, 92.5), (60, 89)])), '#c8202e'))
    g.append(ellipse(64, 86.4, 2.4, 1.2, '#ffd84a'))
    for y, w in ((97, 9), (101, 6)):
        g += line(art, [(64 - w, y), (64 + w, y)], 1.6, '#b88418', .9)
    out.append(group(g, f'translate({num(T[0])} {num(T[1])}) rotate({A}) scale({k}) translate(-64 -120)'))
    k0 = len(out)
    # the spray: foam spurting from the mouth in the direction of the tilt, curved streams and rounded droplets
    M = W((64, 8))
    ux, uy = sa, -ca
    nx, ny = -uy, ux

    def F(d, s):                                      # d along the spray, s across it; the streams arc over a little
        return M[0] + ux * d + nx * s + d * d * .004, M[1] + uy * d + ny * s + d * d * .006
    for s0, s1, d1 in ((-1, -15, 28), (0, -5, 22), (1, 14, 26)):
        pts = [F(d, s0 + (s1 - s0) * (d / d1) ** 1.3) for d in (0, d1 * .35, d1 * .7, d1)]
        out.append(path(poly_d(strip(pts, 7.5, 2.2)), art.lin([(0, '#f2d070'), (.5, '#f8e4a4'), (1, '#fff6dc')], 0, 0, 1, 0)))
        out += line(art, [(x + .8, y + .8) for x, y in pts], 1.4, '#c8a040', .55)
    for d, s, r in ((5, 0, 5.4), (11, -5, 4.2), (11, 5, 4.2), (18, -11, 3.2), (20, 9, 3), (27, 15, 2.4), (30, -17, 2.4),
                    (34, -7, 2), (16, 1, 2.6), (24, -3, 1.8)):
        x, y = F(d, s)
        out.append(circle(x, y, r, art.rad([(0, '#ffffff'), (.55, '#fbf0d0'), (1, '#c8a860')], .38, .32, .7)))
        out.append(circle(x - r * .3, y - r * .32, r * .3, WHITE, .9))
    out[k0:] = mark('foam', out[k0:])
    # the mushroom cork in its wire cage, flying off with a clear gap, tilted, with motion marks behind it
    C = F(32, 2)
    cork = [group([path(sd([(-4.4, 6), (-4.8, -1), (-8.6, -3.6), (-8, -9), (0, -11.4), (8, -9), (8.6, -3.6), (4.8, -1), (4.4, 6)], .6),
                        art.lin([(0, '#f2d6a0'), (.55, '#c8985a'), (1, '#8a5a28')], 0, 0, 1, 0)),
                   ellipse(0, 6, 4.4, 1.5, '#a87a40'),
                   path(poly_d(r1(strip([(-7.6, -5), (0, -7.4), (7.6, -5)], 1, 1))), '#9aa2ae'),
                   path(poly_d(r1(strip([(-4.2, 2.5), (4.2, 2.5)], 1.1, 1.1))), '#9aa2ae'),
                   path(poly_d(r1(strip([(-3, -10.4), (-4.4, 2.6)], .9, .9))), '#b8c0cc'),
                   path(poly_d(r1(strip([(3, -10.4), (4.4, 2.6)], .9, .9))), '#b8c0cc'),
                   circle(0, -10.6, 1.6, '#c8d0da')],
                  f'translate({num(C[0])} {num(C[1])}) rotate(50) scale(1.1)')]
    k0 = len(out)
    out += cork
    for o, d0 in ((-7, 12), (0, 16), (7, 12)):
        p0 = (C[0] - ux * d0 + nx * o + 9, C[1] - uy * d0 + ny * o - 2)
        out.append(path(poly_d(r1(strip([p0, (p0[0] + 5, p0[1] - 3)], 1.3, 1.3))), '#a8b2c0', .75))
    out[k0:] = mark('cork', out[k0:])
    for x, y, s_ in ((C[0] - 14, C[1] - 6, 4.4), (C[0] + 14, C[1] + 6, 3.6), (M[0] - 14, M[1] - 8, 3.6), (M[0] + 26, M[1] + 10, 3)):
        out.append(sparkle(x, y, s_, .95, '#ffc21a'))
    out[1] = mark('bottle', out[1])
    return out


def sparkle_set():
    return [sparkle(120, 40, 5, .9, '#ffd84a'), sparkle(80, 6, 4, .9, '#ffd84a')]


# ---------------------------------------------------------------- 🍷 wine glass

def wine_glass(art):
    out = [shadow(art, 64, 120, 30, 4, .28)]
    # the foot and the stem
    out.append(path(poly_d(lathe(64, [(114, 4), (118, 26)], .24, smooth=False)), art.lin([(0, '#a8bccc', .7),
                (.5, '#ffffff', .4), (1, '#8ea8bc', .8)], 38, 0, 90, 0, user=True)))
    out.append(path(poly_d(r1([(62, 74), (66, 74), (66.5, 114), (61.5, 114)])), art.lin([(0, '#a8bccc'), (.4, '#ffffff'),
                                                                                    (1, '#7f9cb4')], 0, 0, 1, 0)))
    prof = [(12, 28), (30, 34), (50, 33), (64, 24), (74, 6)]
    gd, pts = glass_drink(art, 64, prof, 46, WINE, e=.22, op=.3, streaks=((-.6, .6),))
    out += gd
    return out


def _bowl_drink(art, cx, prof, level, m, e=.22):
    pass


# ---------------------------------------------------------------- 🍸 cocktail glass

def cocktail(art):
    out = [shadow(art, 64, 120, 30, 4, .28)]
    out.append(path(poly_d(lathe(64, [(114, 4), (118, 26)], .24, smooth=False)), art.lin([(0, '#a8bccc', .7),
                (.5, '#ffffff', .4), (1, '#8ea8bc', .8)], 38, 0, 90, 0, user=True)))
    out.append(path(poly_d(r1([(62, 66), (66, 66), (66.5, 114), (61.5, 114)])), art.lin([(0, '#a8bccc'), (.4, '#ffffff'),
                                                                                    (1, '#7f9cb4')], 0, 0, 1, 0)))
    # the olive on its pick, then the cone of the glass with a pale clear drink
    liquid = dict(hi='#f4fdff', light='#c8f0f8', base='#8edcec', shade='#56bcd4', deep='#2a86a4', bounce='#6ccade')
    gd, pts = glass_drink(art, 64, [(22, 50), (68, 4)], 30, liquid, e=.18, wall=1.2, op=.3, streaks=((-.5, .55),))
    out += gd
    out.append(path(poly_d(strip([(90, 6), (60, 48)], 2.4, 2)), '#c8302a'))
    out += sphere(art, 68, 38, 8, ramp('#8a9c32'), hl=.5, dots=1, edge=.3)
    out.append(circle(72, 34, 2.4, '#e84a2a'))

    return out


# ---------------------------------------------------------------- 🍹 tropical drink

def tropical(art):
    out = [shadow(art, 64, 120, 30, 4, .28)]
    # the umbrella and the straw behind the rim
    out.append(path(poly_d(strip([(70, 40), (90, 6)], 4, 4)), art.lin([(0, '#ff8ab0'), (1, '#e0407a')], 0, 0, 1, 0)))
    out.append(path(poly_d(strip([(56, 40), (40, 18)], 1.6, 1.4)), '#c8a070'))
    umb = [(18, 22), (26, 12), (40, 6), (54, 10), (62, 20), (40, 24)]
    out.append(path(sd(umb, .7), art.lin([(0, '#7ad0ff'), (1, '#2a7ac8')], 0, 0, 1, 1)))
    for x in (30, 40, 50):
        out += line(art, [(40, 7), (x, 22)], 1.4, '#ffffff', .6)
    # the hurricane glass with an orange-to-red sunrise drink
    sunrise = dict(hi='#fff0a0', light='#ffc04a', base='#ff8a2a', shade='#e8501e', deep='#b02010', bounce='#f0602a')
    prof = [(36, 30), (56, 26), (80, 18), (100, 24), (110, 16), (116, 22)]
    gd, pts = glass_drink(art, 64, prof, 44, sunrise, e=.2, op=.28, streaks=((-.55, .55),))
    out += gd
    inner = lathe(64, [(78, 16), (98, 22), (108, 14)], .2, smooth=False)
    out.append(path(poly_d(inner), art.lin([(0, '#e8301e', 0), (1, '#c8201a', .75)], 0, 78, 0, 112, user=True)))
    # a slice of orange on the rim
    out.append(path(sd([(80, 36), (88, 22), (100, 18), (110, 24), (108, 30), (96, 30), (88, 36)], .8), '#ff9a1e'))
    out.append(path(sd([(84, 34), (90, 25), (100, 22), (106, 26), (96, 28), (88, 34)], .8), '#ffe08a'))
    return out


# ---------------------------------------------------------------- 🍺 beer mug

def _mug(art, cx, top, bot, r, tilt=0):
    out = []
    prof = [(top, r), (bot, r)]
    # the handle: a thick glass loop at the right
    hr = (bot - top) * .26
    out.append(path(band_d(cx + r - 2, (top + bot) / 2 + 2, hr, 9, -108, 108), art.lin([(0, '#b4ccdc', .95), (.5, '#f2f8fc', .8),
                                                                                    (1, '#5e7c94', .95)], 0, 0, 1, 1)))
    gd, pts = glass_drink(art, cx, prof, top + 8, BEER, e=.2, wall=3, op=.35, streaks=((-.62, .55), (.45, .3)))
    out += gd
    for k in range(-2, 3):
        x = cx + k * r * .38
        out.append(path(poly_d(r1([(x - 2, top + 10), (x + 2, top + 10), (x + 2, bot - 6), (x - 2, bot - 6)])), '#ffffff', .18))
    for x, y in ((cx - 8, bot - 20), (cx + 6, bot - 34), (cx - 2, bot - 46), (cx + 10, bot - 14)):
        out.append(circle(x, y, 1.6, '#fff6c0', .8))
    out.append(path(poly_d(r1(ellipse_pts(cx, bot, r, r * .2, 20, a0=0, a1=180) +
                              ellipse_pts(cx, bot - 6, r - 2, r * .2 - .5, 20, a0=180, a1=0))), '#c8d8e4', .55))
    out += foam_head(art, cx, top + 1, r - 1, e=.2, h=14)
    return out


def beer_mug(art):
    out = [shadow(art, 66, 120, 42, 5, .28)]
    out += _mug(art, 58, 34, 116, 36)
    return out


def clinking_mugs(art):
    out = [shadow(art, 64, 120, 54, 5, .28)]
    # two mugs, handles on the outer sides, tilted so their rims meet at the top
    out.append(group(_mug(art, 96, 46, 114, 20), 'translate(128 0) scale(-1 1) rotate(-10 96 114)'))
    out.append(group(_mug(art, 96, 46, 114, 20), 'rotate(-10 96 114)'))
    # the clink: a splash of beer foam where the rims meet, beer droplets flying off
    splash = [(64 + 13 * (.62 + .38 * abs(math.cos(math.radians(a) * 2.5))) * math.cos(math.radians(a)),
               30 + 10 * (.62 + .38 * abs(math.cos(math.radians(a) * 2.5))) * math.sin(math.radians(a))) for a in range(0, 360, 12)]
    out.append(path(sd(splash, .8),
                    art.ball(dict(hi='#ffffff', light='#fffdf6', base='#f8efd8', shade='#e0cfa8', deep='#a8905c',
                                  bounce='#d4c09a'), .4, .35, .85)))
    for x, y, r in ((50, 18, 2.6), (78, 16, 2.4), (58, 10, 2), (72, 8, 1.8), (46, 28, 2), (84, 26, 2)):
        out.append(circle(x, y, r, art.rad([(0, '#fff2a0'), (.6, '#ffc21a'), (1, '#d88a08')], .4, .35, .7)))
        out.append(circle(x - r * .3, y - r * .3, r * .35, WHITE, .8))
    for x, y, r in ((64, 14, 2.2), (54, 22, 1.6), (76, 22, 1.6)):
        out.append(circle(x, y, r, art.rad([(0, '#ffffff'), (1, '#e6d8b8')], .4, .35, .7)))
    return out


# ---------------------------------------------------------------- 🥂 clinking glasses

def _flute(art, cx):
    out = []
    out.append(path(poly_d(lathe(cx, [(116, 3), (119, 16)], .24, smooth=False)), art.lin([(0, '#a8bccc', .7),
                (.5, '#ffffff', .4), (1, '#8ea8bc', .8)], cx - 16, 0, cx + 16, 0, user=True)))
    out.append(path(poly_d(r1([(cx - 1.6, 78), (cx + 1.6, 78), (cx + 2, 116), (cx - 2, 116)])),
                    art.lin([(0, '#a8bccc'), (.4, '#ffffff'), (1, '#7f9cb4')], 0, 0, 1, 0)))
    champ = dict(hi='#fffbe0', light='#fff0a8', base='#f4d870', shade='#d8b040', deep='#9a7a18', bounce='#e0c050')
    gd, pts = glass_drink(art, cx, [(16, 16), (50, 15), (70, 10), (80, 3)], 26, champ, e=.22, wall=1.4, op=.3,
                          streaks=((-.55, .55),))
    out += gd
    for x, y in ((cx - 4, 64), (cx + 3, 54), (cx - 2, 44), (cx + 4, 36), (cx, 70)):
        out.append(circle(x, y, 1.3, '#ffffff', .85))
    return out


def clinking_glasses(art):
    out = [shadow(art, 64, 120, 54, 5, .28)]
    out += mark('glass', [group(_flute(art, 40), 'rotate(14 40 118)')], x=40, y=118, side=-1)
    out += mark('glass', [group(_flute(art, 88), 'rotate(-14 88 118)')], x=88, y=118, side=1)
    out.append(sparkle(64, 12, 14, 1, '#ffd84a'))
    k0 = len(out)
    for a in (-160, -125, -55, -20):
        p0, p1 = polar(64, 14, 16, a), polar(64, 14, 24, a)
        out.append(path(poly_d(strip([p0, p1], 2.6, .8)), '#ffc21a'))
    out[k0:] = mark('clink', out[k0:], x=64, y=14)
    out.append(sparkle(46, 6, 4, .9, '#ffd84a'))
    out.append(sparkle(84, 4, 3.4, .9, '#ffd84a'))
    return out


# ---------------------------------------------------------------- 🥃 tumbler glass

def tumbler(art):
    out = [shadow(art, 64, 118, 46, 6, .3)]
    prof = [(40, 44), (116, 40)]
    ice = []
    for x, y, a in ((50, 62, 12), (76, 58, -14), (62, 76, 4)):
        q = rot_pts([(x - 12, y - 10), (x + 12, y - 10), (x + 12, y + 12), (x - 12, y + 12)], a, (x, y))
        ice.append(path(poly_d(r1(rounded_pts(q, 4, 2))), art.lin([(0, '#ffffff', .85), (.5, '#e8f6ff', .5), (1, '#a8d0ec', .7)],
                                                                0, 0, 1, 1)))
        ice.append(path(poly_d(r1(rounded_pts(scale_pts(q, .55, (x - 2, y - 2)), 2, 2))), '#ffffff', .45))
    gd, pts = glass_drink(art, 64, prof, 60, WHISKY, e=.2, wall=3.5, op=.35, streaks=((-.62, .6), (.5, .3)), foam=ice)
    out += gd
    # the thick base of a rocks glass
    out.append(path(poly_d(r1(ellipse_pts(64, 116, 40, 8, 20, a0=0, a1=180) + ellipse_pts(64, 106, 38, 7.6, 20, a0=180,
                                                                                         a1=0))), '#c8dcea', .55))
    for k in range(-3, 4):
        x = 64 + k * 11
        out.append(path(poly_d(r1([(x - 1, 96), (x + 1, 96), (x + 1, 112), (x - 1, 112)])), '#ffffff', .35))
    return out


# ---------------------------------------------------------------- 🫗 pouring liquid

def pouring(art):
    water = dict(hi='#e8f8ff', light='#8fd4ff', base='#3aa3ec', shade='#1f78c8', deep='#0e4a8a', bounce='#2a8ad8')
    out = [shadow(art, 66, 122, 34, 4, .25)]
    ang, off = -64, (18, -2)
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))

    def W(p):                                         # the glass's own coordinates to the tile's
        x, y = p[0] + off[0] - 64, p[1] + off[1] - 64
        return 64 + x * ca - y * sa, 64 + x * sa + y * ca
    # the water left in the tipped glass: its surface level with the lip it pours over
    lip = max((W((64 + 26 * math.cos(t / 12 * math.pi), 30 + 5.2 * math.sin(t / 12 * math.pi))) for t in range(24)),
              key=lambda q: q[1])
    inner = [W(q) for q in lathe(64, [(31, 23.6), (97, 19.6)], e=.2, smooth=False)]
    ys = lip[1] - 1.5
    liquid = clip(inner, [(0, ys), (128, ys), (128, 128), (0, 128)])
    if liquid:
        out.append(path(poly_d(r1(liquid)), art.lin([(0, water['light']), (.5, water['base']), (1, water['shade'])],
                                                    0, 0, 0, 1)))
        xs = [x for x, y in liquid if abs(y - ys) < .6]
        if len(xs) > 1:
            out += line(art, [(min(xs) + 2, ys + .8), (max(xs) - 2, ys + .8)], 2, '#e8f8ff', .9)
    # the stream falling from the lip, a splash at the bottom
    stream = [(lip[0] + 1, lip[1] - 1), (lip[0] - 1, lip[1] + 14), (lip[0] + 3, lip[1] + 34), (lip[0] + 8, 118)]
    out.append(path(poly_d(strip(stream, 8, 5)), art.lin([(0, water['light']), (.5, water['base']), (1, water['shade'])],
                                                         0, 0, 1, 0)))
    out.append(path(poly_d(strip([(x - 1.8, y) for x, y in stream], 2.2, 1.4)), '#ffffff', .7))
    sx = lip[0] + 8
    for x, y, r in ((sx - 12, 116, 3), (sx + 12, 116, 2.6), (sx - 16, 108, 2), (sx + 16, 108, 1.8), (sx, 111, 1.6)):
        out.append(path(sd([(x, y - r * 1.6), (x + r, y), (x, y + r), (x - r, y)], .9), art.lin([(0, water['light']),
                                                                                              (1, water['base'])])))
    out.append(ellipse(sx, 120, 18, 3.4, water['base'], .5))
    gd, pts = glass_drink(art, 64, [(30, 26), (100, 22)], 56, None, e=.2, wall=2.2, op=.45)
    out.append(group(gd, f'rotate({ang} 64 64) translate({off[0]} {off[1]})'))
    return out


# ---------------------------------------------------------------- 🥤 cup with straw

def cup_with_straw(art):
    out = [shadow(art, 64, 120, 34, 5, .3)]
    # the straw, the waxed paper cup with a stripe, the domed plastic lid
    out.append(path(poly_d(strip([(70, 34), (84, 2)], 6, 6)), art.lin([(0, '#ffffff'), (.5, '#ff6a5a'), (1, '#c8201a')],
                                                                 0, 0, 1, 0)))
    out.append(path(poly_d(strip([(70, 34), (84, 2)], 1.4, 1.4)), '#ffffff', .6))
    red = dict(hi='#ffb0a0', light='#ff5a50', base='#e2241e', shade='#b41414', deep='#760808', bounce='#c81c1c')
    out += vbody(art, 64, [(36, 36), (118, 27)], red, e=.2, hl=.45, dots=0, smooth=False)
    out.append(path(poly_d(r1(lathe(64, [(66, 33.4), (82, 31.6)], .2, smooth=False))), art.tube(dict(hi='#ffffff',
                 light='#ffffff', base='#f6f4f0', shade='#d8d4cc', deep='#a09a90', bounce='#c8c2b8'), 30, 0, 98, 0, user=True)))
    lid = [(24, 38), (26, 32), (40, 26), (64, 24), (88, 26), (102, 32), (104, 38), (64, 46)]
    out += solid(art, lid, dict(hi='#ffffff', light='#ffffff', base='#eef1f5', shade='#c4cad3', deep='#8e97a4',
                                bounce='#b8c0cc'), lc=(.4, .3), r=.85, hl=.4, edge=.2, k=.8)
    out.append(ellipse(70, 31, 7, 2.6, '#8e97a4'))
    return out


# ---------------------------------------------------------------- 🧋 bubble tea

def bubble_tea(art):
    out = [shadow(art, 64, 120, 34, 5, .3)]
    tea = dict(hi='#fff4e0', light='#f2d8b0', base='#dcb482', shade='#bc905a', deep='#7a5428', bounce='#c8a06a')
    pearls = []
    for i in range(16):
        x = 40 + (i % 6) * 9.6 + (4 if (i // 6) % 2 else 0)
        y = 110 - (i // 6) * 8 - (i % 2) * 2
        pearls.append(circle(x, y, 4.4, art.rad([(0, '#6a4a3a'), (.5, '#2a1a12'), (1, '#120a06')], .38, .32, .7)))
        pearls.append(circle(x - 1.4, y - 1.6, 1.2, WHITE, .7))
    out.append(path(poly_d(strip([(72, 40), (82, 2)], 9, 9)), art.lin([(0, '#ffffff', .9), (.5, '#ff9ab8', .9),
                                                                  (1, '#e0507a', .9)], 0, 0, 1, 0)))
    gd, pts = glass_drink(art, 64, [(30, 34), (118, 26)], 40, tea, e=.2, wall=2, op=.28, foam=pearls)
    out += gd
    out.append(path(poly_d(strip([(70, 116), (72, 40)], 8, 8)), art.lin([(0, '#ff9ab8', .45), (1, '#e0507a', .45)], 0, 0, 1, 0)))
    out.append(ellipse(64, 30, 34, 6.8, art.lin([(0, '#ffffff', .8), (1, '#d8e4ee', .8)])))
    out.append(path(poly_d(r1(lathe(64, [(26, 35), (32, 34.4)], .2, smooth=False))), art.lin([(0, '#ffffff'), (1, '#a8b4c0')],
                                                                                         0, 0, 1, 0)))
    return out


# ---------------------------------------------------------------- 🧃 beverage box

def beverage_box(art):
    out = [shadow(art, 64, 118, 44, 6, .3)]
    # a juice carton: green front with an orange printed on it, the side in shade, a bent straw
    out.append(path(poly_d(strip([(76, 30), (80, 8), (92, 2)], 4.4, 4.4)), art.lin([(0, '#ffffff'), (.6, '#f0f0f0'),
                                                                                 (1, '#b8b8b8')], 0, 0, 1, 0)))
    T = [(56, 24), (100, 30), (74, 40), (28, 32)]
    out += box(art, T, 78, (art.lin([(0, '#ffffff'), (1, '#d8e8d0')], 0, 0, 1, 1),
                            art.lin([(0, '#7ad65a'), (.5, '#4aa83a'), (1, '#2e7a24')], 0, 0, 1, 1),
                            art.lin([(0, '#2e8a2a'), (1, '#1a5a18')], 0, 0, 1, 0)))
    face = [T[3], T[0], (T[0][0], T[0][1] + 78), (T[3][0], T[3][1] + 78)]
    out += sphere(art, 50, 74, 14, ramp('#ff9a1e'), hl=.45, dots=1, edge=.3)
    out += leaf_c(art, (52, 60), (64, 52), 7, ramp('#3e9a2e'), veins=0, hl=.3)
    out.append(path(poly_d(r1([(32, 98), (70, 106), (70, 112), (32, 104)])), '#ffffff', .85))
    out.append(ellipse(76, 28, 4, 1.6, '#c4cad3'))
    out.append(coat(art, [T[0], T[1], T[2], (T[2][0], T[2][1] + 78), (T[3][0], T[3][1] + 78), (T[0][0], T[0][1] + 78)],
                    '#ffffff', poly=True, hl=.3, edge=0))
    return out


# ---------------------------------------------------------------- 🧉 mate

def mate(art):
    gourd = dict(hi='#f0c890', light='#c88a4a', base='#9a5e26', shade='#7a4418', deep='#42220a', bounce='#8a5220')
    out = [shadow(art, 64, 120, 40, 5, .3)]
    # the metal bombilla straw, the gourd with its silver rim, the green yerba heaped inside
    out.append(path(poly_d(strip([(70, 44), (96, 6)], 4, 3.4)), art.tube(METAL, 66, 0, 100, 0, user=True)))
    out.append(path(poly_d(strip([(94, 9), (104, 4)], 4, 4)), art.tube(METAL, 90, 0, 106, 0, user=True)))
    body = [(30, 46), (34, 38), (64, 34), (94, 38), (98, 46), (110, 70), (106, 98), (88, 116), (64, 120), (40, 116), (22, 98),
            (18, 70)]
    out += solid(art, body, gourd, lc=(.38, .32), r=.8, hl=.4, dots=0, edge=.3)
    for y in (70, 92):
        out += line(art, [(22, y - 6), (64, y + 6), (106, y - 6)], 2.4, '#5a3010', .35)
    out.append(ellipse(64, 42, 34, 8, art.lin([(0, '#ffffff'), (.5, '#c4cad3'), (1, '#6a7280')])))
    out.append(ellipse(64, 42, 30, 6.4, art.rad([(0, '#a8d070'), (.6, '#6aa03a'), (1, '#3a6a1a')], .45, .4, .6)))
    for x, y in ((50, 41), (60, 44), (74, 40), (82, 43), (56, 39)):
        out.append(circle(x, y, 1.2, '#c8e898', .8))
    return out


# ---------------------------------------------------------------- 🧊 ice

def ice(art):
    out = [shadow(art, 64, 114, 52, 6, .25)]
    # two clear ice cubes: each with a lit top, two side faces, rounded melting edges and a cloudy core
    for (cx, cy, s) in ((44, 80, 30), (82, 56, 34)):
        T = [(cx - s * .9, cy - s * .3), (cx, cy - s * .7), (cx + s * .9, cy - s * .35), (cx, cy + s * .05)]
        h = s * 1.0
        left = [T[0], T[3], (T[3][0], T[3][1] + h), (T[0][0], T[0][1] + h)]
        right = [T[3], T[2], (T[2][0], T[2][1] + h), (T[3][0], T[3][1] + h)]
        sil = [T[0], T[1], T[2], (T[2][0], T[2][1] + h), (T[3][0], T[3][1] + h), (T[0][0], T[0][1] + h)]
        out.append(path(poly_d(r1(rounded_pts(left, 4, 2))), art.lin([(0, '#cdeafc', .95), (1, '#6ab4ea', .95)], 0, 0, 1, 1)))
        out.append(path(poly_d(r1(rounded_pts(right, 4, 2))), art.lin([(0, '#7cc0f0', .95), (1, '#2a80cc', .95)], 0, 0, 1, 1)))
        out.append(path(poly_d(r1(rounded_pts(T, 4, 2))), art.lin([(0, '#ffffff'), (1, '#c4e6fa')], 0, 0, 1, 1)))
        out.append(path(poly_d(r1(rounded_pts(scale_pts(sil, .45, (cx, cy + h * .3)), 6, 2))), '#ffffff', .4))
        out.append(path(poly_d(r1([(T[0][0] + 3, T[0][1] + 4), (T[3][0] - 2, T[3][1] + 3), (T[3][0] - 2, T[3][1] + 7),
                                   (T[0][0] + 3, T[0][1] + 8)])), '#ffffff', .7))
        out.append(path(poly_d(r1([(T[3][0] + 2, T[3][1] + 4), (T[3][0] + 4, T[3][1] + 4), (T[3][0] + 4, T[3][1] + h - 4),
                                   (T[3][0] + 2, T[3][1] + h - 4)])), '#ffffff', .6))
    return out


DRAW = {
    '1f37c': baby_bottle,
    '1f95b': glass_of_milk,
    '1fad6': teapot,
    '1f375': teacup,
    '1f376': sake,
    '1f37e': popping_bottle,
    '1f377': wine_glass,
    '1f378': cocktail,
    '1f379': tropical,
    '1f37a': beer_mug,
    '1f37b': clinking_mugs,
    '1f942': clinking_glasses,
    '1f943': tumbler,
    '1fad7': pouring,
    '1f964': cup_with_straw,
    '1f9cb': bubble_tea,
    '1f9c3': beverage_box,
    '1f9c9': mate,
    '1f9ca': ice,
}
