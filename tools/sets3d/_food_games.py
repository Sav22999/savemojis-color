"""SavEmojis Color 3D (style B) — games: targets, toys, cards, dice and the card suits."""

from sets3d._food_k import *  # noqa: F401,F403
from sets3d._food_veg import rot_pts, scale_pts
from sets3d._food_dishes import METAL
from sets3d._food_events import GOLD_M, RED_M
from sets3d._food_awards import digit

BLACK_M = dict(hi='#8a929e', light='#4a505a', base='#262a30', shade='#16181c', deep='#000000', bounce='#1e2126')
WHITE_M = dict(hi='#ffffff', light='#ffffff', base='#f6f6f2', shade='#d6d6ce', deep='#96968c', bounce='#c6c6be')
PLASTIC_RED = dict(hi='#ffb0b0', light='#ff5a5a', base='#e8202e', shade='#b81222', deep='#760814', bounce='#c81c2a')


# ---------------------------------------------------------------- 🎯 bullseye

def bullseye(art):
    out = [shadow(art, 60, 120, 44, 5, .3)]
    cx, cy, R = 58, 64, 52
    out.append(circle(cx + 2, cy + 3, R, '#3a0a0a', .25))
    rings = [(1, '#e8202e'), (.8, '#ffffff'), (.6, '#e8202e'), (.4, '#ffffff'), (.2, '#e8202e')]
    for k, c in rings:
        out.append(circle(cx, cy, R * k, art.ball(ramp(c) if c != '#ffffff' else WHITE_M, .4, .32, .85)))
    out.append(ball_shade(art, cx, cy, R, .25))
    # a dart in the centre, flights up to the right
    out.append(path(poly_d(strip([(cx + 1, cy - 1), (cx + 16, cy - 16)], 2, 4)), art.lin([(0, '#eef1f5'), (1, '#6a7280')], 0, 0, 1, 0)))
    out.append(path(poly_d(strip([(cx + 14, cy - 14), (cx + 34, cy - 34)], 8, 7)), art.lin([(0, '#5a606a'), (.4, '#1a1d22'),
                                                                                          (1, '#000000')], 0, 0, 1, 0)))
    out.append(path(poly_d(strip([(cx + 32, cy - 32), (cx + 46, cy - 46)], 4, 3)), '#ffc21a'))
    for a in (-45 + 32, -45 - 32):
        f = [(cx + 38, cy - 38), polar(cx + 38, cy - 38, 26, a), polar(cx + 54, cy - 54, 9, a), (cx + 56, cy - 56)]
        out.append(path(poly_d(r1(f)), art.lin([(0, '#7ae07a'), (1, '#1e8a3a')], 0, 0, 1, 1)))
    out.append(circle(cx, cy, 3.4, '#5a0410', .6))
    from kit3d import glass as g
    out.append(g(art, circle_pts(cx, cy, R, 40), '#ffd0d0', hl=.4, rim=.2, edge=.3, dots=0,
                 element=lambda f: circle(cx, cy, R, f)))
    return out


# ---------------------------------------------------------------- 🪀 yo-yo

def yo_yo(art):
    out = [shadow(art, 64, 122, 40, 4, .25)]
    cx, cy, rx, ry = 64, 74, 26, 44
    # seen three-quarter: the far half, the groove where the string is wound, the near half with its round face
    far = PLASTIC_RED
    out.append(path(poly_d(r1(ellipse_pts(cx - 22, cy, rx, ry, 30, a0=90, a1=270) + ellipse_pts(cx - 8, cy, rx, ry, 30, a0=270,
                                                                                                 a1=450))),
                    art.lin([(0, far['base']), (1, far['deep'])], 0, 0, 1, 0)))
    out.append(ellipse(cx - 8, cy, rx, ry, art.lin([(0, '#3a0208'), (1, '#8a0a18')], 0, 0, 1, 0)))
    out.append(path(poly_d(r1(ellipse_pts(cx - 6, cy, rx * .5, ry * .5, 20, a0=90, a1=270) + ellipse_pts(cx + 2, cy, rx * .5, ry * .5,
                                                                                                    20, a0=270, a1=450))),
                    '#e8dcc8'))
    out.append(path(poly_d(r1(ellipse_pts(cx - 2, cy, rx, ry, 30, a0=90, a1=270) + ellipse_pts(cx + 12, cy, rx, ry, 30, a0=270,
                                                                                                a1=450))),
                    art.lin([(0, far['light']), (.5, far['base']), (1, far['shade'])], 0, 0, 1, 0)))
    out.append(ellipse(cx + 12, cy, rx, ry, art.ball(PLASTIC_RED, .4, .3, .85)))
    out.append(ellipse(cx + 12, cy, rx * .62, ry * .62, art.lin([(0, '#ff7a7a'), (1, '#b01020')], 0, 0, 1, 1)))
    out.append(ellipse(cx + 12, cy, rx * .56, ry * .56, art.ball(PLASTIC_RED, .4, .3, .85)))
    out.append(ellipse(cx + 12, cy, 5, 8, art.lin([(0, '#ffffff'), (1, '#9aa2ae')], 0, 0, 1, 1)))
    out.append(path(poly_d(strip([(cx - 4, cy - ry * .5), (cx - 4, 2)], 1.8, 1.8, per=1)), '#e8dcc8'))
    out.append(coat(art, ellipse_pts(cx + 12, cy, rx, ry, 30), '#ff9a9a', poly=True, hl=.55, dots=1, edge=.3))
    return out


# ---------------------------------------------------------------- 🪁 kite

def kite(art):
    out = []
    # a diamond kite of nylon on a cross spar, with a tail of bows and the line
    out.append(path(poly_d(strip([(64, 94), (54, 108), (66, 116), (58, 126)], 1.4, 1.4)), '#8a929e'))
    for x, y in ((56, 106), (64, 116)):
        out.append(path(poly_d(r1([(x - 7, y - 4), (x, y), (x - 7, y + 4)])), '#ffc21a'))
        out.append(path(poly_d(r1([(x + 7, y - 4), (x, y), (x + 7, y + 4)])), '#ffc21a'))
    out.append(path(poly_d(strip([(64, 94), (110, 124)], 1, 1, per=1)), '#a8b0bc'))
    top, left, right, bot = (64, 6), (20, 42), (108, 42), (64, 96)
    for tri, c in (((top, left, (64, 42)), '#ff4a6a'), ((top, right, (64, 42)), '#ffc21a'), ((left, bot, (64, 42)), '#3aa8f0'),
                   ((right, bot, (64, 42)), '#5ad06a')):
        out.append(path(poly_d(r1(tri)), art.lin([(0, lighter(c, .35)), (1, deeper(c, .1))], 0, 0, 1, 1)))
    for a, b in ((top, bot), (left, right)):
        out.append(path(poly_d(strip([a, b], 2, 2, per=1)), '#6a4a2a', .7))
    out.append(coat(art, [top, right, bot, left], '#ffffff', poly=True, hl=.4, edge=.25))
    return out


# ---------------------------------------------------------------- 🔫 water pistol

def water_pistol(art):
    m = dict(hi='#e0ffb0', light='#9ae850', base='#62c82a', shade='#46a01c', deep='#20600a', bounce='#52b022')
    out = [shadow(art, 62, 120, 50, 4, .25)]
    # a toy squirt gun: rounded body, barrel, orange tank on top, the grip and trigger
    grip = [(70, 64), (92, 64), (100, 108), (78, 112)]
    out += solid(art, grip, m, lc=(.4, .3), r=.85, hl=.35, edge=.25, k=.6)
    out.append(path(band_d(66, 74, 9, 4, 0, 180), m['deep']))
    body = [(14, 46), (24, 36), (104, 36), (114, 44), (114, 64), (104, 72), (24, 70), (14, 62)]
    out += solid(art, body, m, lc=(.4, .3), r=.85, hl=.5, dots=1, edge=.3)
    out.append(path(poly_d(r1(rounded_pts([(4, 46), (16, 46), (16, 60), (4, 60)], 3))), art.lin([(0, '#ffd080'), (1, '#e07a10')], 0, 0, 0, 1)))
    out += vbody(art, 76, [(18, 16), (38, 16)], dict(hi='#fff0c0', light='#ffc060', base='#ff8a1a', shade='#e06a0a',
                                                      deep='#9a3a02', bounce='#f07a12'), e=.25, hl=.4, smooth=False)
    out.append(ellipse(76, 18, 16, 4, art.lin([(0, '#ffd080'), (1, '#e07a10')])))
    out.append(circle(2, 44, 2, '#7ad0ff'))
    out.append(circle(-2, 52, 1.6, '#7ad0ff'))
    return out


# ---------------------------------------------------------------- 🎱 pool 8 ball

def ring_d(cx, cy, ro, ri):
    d = ''
    for r in (ro, ri):
        d += f'M{r1v(cx - r)} {r1v(cy)}A{r1v(r)} {r1v(r)} 0 1 0 {r1v(cx + r)} {r1v(cy)}A{r1v(r)} {r1v(r)} 0 1 0 {r1v(cx - r)} {r1v(cy)}Z'
    return d


def r1v(v):
    return f'{round(v, 1):g}'


def pool_8_ball(art):
    cx, cy, R = 64, 62, 54
    out = [shadow(art, 66, 120, 44, 5, .32)]
    out.append(circle(cx, cy, R, art.ball(BLACK_M, .38, .32, .78)))
    P = sphere_proj(cx, cy, R, (math.radians(-22), math.radians(-18), 0))
    c, z = P((0, 0, 1))
    out.append(ellipse(c[0], c[1], 23, 21, art.lin([(0, '#ffffff'), (1, '#d8d8d0')], 0, 0, 1, 1), rot=-15))
    for yy, rr in ((-6.6, 5.6), (6.4, 6.8)):
        out.append(path(ring_d(c[0], c[1] + yy, rr + 1.7, rr - 1.7), '#1a1a1a', evenodd=True))
    from kit3d import glass as g
    out.append(g(art, circle_pts(cx, cy, R, 40), '#8a929e', hl=.6, rim=.2, edge=.35, dots=1,
                 element=lambda f: circle(cx, cy, R, f)))
    return out


# ---------------------------------------------------------------- 🔮 crystal ball

def crystal_ball(art):
    out = [shadow(art, 64, 122, 40, 4, .3)]
    # a carved wooden stand, the clear purple sphere with a swirl of light inside
    out += vbody(art, 64, [(96, 30), (108, 38), (120, 42)], dict(hi='#e8b080', light='#b0703a', base='#8a4a1e', shade='#6a3410',
                                                                  deep='#3a1a04', bounce='#7a3e16'), e=.2, hl=.3)
    out.append(ellipse(64, 120, 42, 6, '#3a1a04', .5))
    cx, cy, R = 64, 54, 46
    m = dict(hi='#f0e0ff', light='#c8a0ff', base='#9a62f0', shade='#7440d0', deep='#3e1a8a', bounce='#8a52e0')
    out.append(circle(cx, cy, R, art.rad([(0, m['hi']), (.4, m['light']), (.8, m['base']), (1, m['deep'])], .42, .38, .7)))
    swirl = [polar(cx + 2, cy + 4, 4 + k * 1.6, k * 32) for k in range(18)]
    out.append(path(poly_d(strip(swirl, 1.2, 5)), '#ffffff', .4))
    out.append(circle(cx + 2, cy + 4, 9, art.fade('#ffffff', .5)))
    out.append(sparkle(cx - 14, cy + 16, 5, .8, '#ffffff'))
    out.append(sparkle(cx + 18, cy - 10, 4, .7, '#ffffff'))
    from kit3d import glass as g
    out.append(g(art, circle_pts(cx, cy, R, 40), '#e0d0ff', hl=.6, rim=.3, edge=.4, dots=1,
                 element=lambda f: circle(cx, cy, R, f)))
    return out


# ---------------------------------------------------------------- 🪄 magic wand

def magic_wand(art):
    out = [shadow(art, 48, 120, 36, 4, .2)]
    a, b = (16, 118), (88, 40)
    out.append(path(poly_d(strip([a, b], 9, 8)), art.lin([(0, '#5a606a'), (.4, '#1a1d22'), (1, '#000000')], 0, 0, 1, 0)))
    for t0, t1 in ((0, .14), (.86, 1)):
        out.append(path(poly_d(strip([lerp(a, b, t0), lerp(a, b, t1)], 9.4, 9.4)), art.lin([(0, '#ffffff'), (1, '#b0b8c4')], 0, 0, 1, 0)))
    out += line(art, [lerp(a, b, .18), lerp(a, b, .82)], 2, '#ffffff', .35)
    out.append(sparkle(96, 32, 18, 1, '#ffc21a'))
    out.append(sparkle(96, 32, 9, 1, '#ffffff'))
    out.append(sparkle(70, 16, 7, .9, '#ffc21a'))
    out.append(sparkle(116, 58, 6, .9, '#ff8ad0'))
    out.append(sparkle(116, 12, 5, .9, '#7ad0ff'))
    return out


# ---------------------------------------------------------------- 🎮 video game

def video_game(art):
    m = dict(hi='#a8b0c0', light='#5a6274', base='#3a404e', shade='#262a34', deep='#0e1014', bounce='#30353f')
    out = [shadow(art, 64, 112, 54, 5, .3)]
    pad = [(30, 34), (98, 34), (116, 50), (124, 84), (116, 100), (100, 100), (86, 82), (42, 82), (28, 100), (12, 100), (4, 84),
           (12, 50)]
    out += solid(art, pad, m, lc=(.42, .3), r=.85, hl=.45, dots=1, edge=.3, k=.85)
    # the cross pad, four coloured buttons, two small buttons in the middle
    for (x0, y0, x1, y1) in ((20, 53, 46, 63), (28, 45, 38, 71)):
        out.append(path(poly_d(r1(rounded_pts([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 1.6))), '#0e1014'))
    out.append(path(poly_d(r1([(25, 55), (43, 55), (43, 57), (25, 57)])), '#5a6274', .7))
    for x, y, c in ((96, 47, '#5ad06a'), (108, 58, '#e8303a'), (84, 58, '#3aa8f0'), (96, 69, '#ffc21a')):
        out += sphere(art, x, y, 6.6, ramp(c), hl=.5, dots=0, edge=.2)
    for x in (56, 72):
        out.append(path(poly_d(r1(rounded_pts([(x - 5, 56), (x + 5, 56), (x + 5, 60), (x - 5, 60)], 2))), '#16181c'))
    return out


# ---------------------------------------------------------------- 🕹️ joystick

def joystick(art):
    out = [shadow(art, 64, 120, 54, 5, .3)]
    base = [(14, 92), (114, 92), (118, 98), (10, 98)]
    out += box(art, [(18, 82), (110, 82), (118, 96), (10, 96)], 16, (art.lin([(0, '#5a6274'), (1, '#262a34')], 0, 0, 1, 1),
                                                                  '#16181c', '#0e1014'))
    out.append(ellipse(64, 88, 16, 5, '#0e1014'))
    out.append(path(poly_d(strip([(64, 88), (64, 40)], 6, 5)), art.lin([(0, '#eef1f5'), (.5, '#8a929e'), (1, '#3a404e')], 0, 0, 1, 0)))
    out += sphere(art, 64, 32, 17, PLASTIC_RED, hl=.6, dots=1, edge=.35)
    for x, c in ((92, '#ffc21a'), (104, '#3aa8f0')):
        out.append(ellipse(x, 88, 6, 2.6, deeper(c, .3)))
        out.append(ellipse(x, 86.6, 6, 2.6, c))
    return out


# ---------------------------------------------------------------- 🎰 slot machine

def slot_machine(art):
    out = [shadow(art, 62, 122, 50, 5, .3)]
    body = [(14, 26), (100, 26), (100, 120), (14, 120)]
    out.append(path(poly_d(r1(rounded_pts(body, 8))), art.lin([(0, '#ff5a5a'), (.5, '#e01e2a'), (1, '#8a0814')], 0, 0, 1, 0)))
    out.append(path(poly_d(r1(rounded_pts([(20, 6), (94, 6), (94, 30), (20, 30)], 8))), art.lin([(0, '#fff2a0'), (1, '#e0a010')], 0, 0, 0, 1)))
    out.append(path(poly_d(r1(rounded_pts([(20, 40), (94, 40), (94, 80), (20, 80)], 5))), '#5a0410'))
    for i, x in enumerate((24, 48, 72)):
        out.append(path(poly_d(r1([(x, 44), (x + 18, 44), (x + 18, 76), (x, 76)])), art.lin([(0, '#c8ccd4'), (.5, '#ffffff'),
                                                                                       (1, '#c8ccd4')], 0, 0, 0, 1)))
        out.append(path(poly_d(r1(rounded_pts([(x + 3, 52), (x + 15, 52), (x + 11, 56), (x + 9, 70), (x + 6, 70),
                                               (x + 8, 56), (x + 3, 56)], 1, 2))), '#e8202e'))
    out.append(path(poly_d(r1(rounded_pts([(26, 92), (88, 92), (88, 108), (26, 108)], 4))), '#3a0208'))
    out.append(path(poly_d(r1([(30, 98), (84, 98), (84, 102), (30, 102)])), '#000000', .8))
    out.append(path(poly_d(strip([(104, 80), (114, 80), (114, 34)], 4, 4)), art.tube(METAL, 100, 0, 118, 0, user=True)))
    out += sphere(art, 114, 30, 7, PLASTIC_RED, hl=.6, dots=1, edge=.3)
    out.append(coat(art, body, '#ff9a9a', poly=True, hl=.38, edge=.3))
    return out


# ---------------------------------------------------------------- 🎲 game die

def game_die(art):
    out = [shadow(art, 64, 118, 48, 5, .3)]
    top = [(64, 12), (110, 32), (64, 54), (18, 32)]
    rgt = [(64, 54), (110, 32), (108, 86), (64, 114)]
    lft = [(18, 32), (64, 54), (64, 114), (20, 86)]
    out.append(path(poly_d(r1(rounded_pts(top + [], 5, 3))), art.lin([(0, '#ffffff'), (1, '#eeeeea')], 0, 0, 1, 1)))
    out.append(path(poly_d(r1(rounded_pts(lft, 5, 3))), art.lin([(0, '#e0e0da'), (1, '#c4c4bc')], 0, 0, 1, 1)))
    out.append(path(poly_d(r1(rounded_pts(rgt, 5, 3))), art.lin([(0, '#c8c8c0'), (1, '#9a9a90')], 0, 0, 1, 1)))

    def on(face, u, v):
        a, b, c, d = face
        p = lerp(a, b, u)
        q = lerp(d, c, u)
        return lerp(p, q, v)

    def pip(face, u, v, r, col='#e8202e'):
        x, y = on(face, u, v)
        x2, y2 = on(face, u + .01, v)
        return ellipse(x, y, r, r * .62, col, rot=math.degrees(math.atan2(y2 - y, x2 - x)))
    out.append(pip([top[3], top[0], top[1], top[2]], .5, .5, 10.5))
    # 1, 2 and 3 meet at one corner of a real die (opposite faces add up to 7)
    for u, v in ((.27, .27), (.73, .73)):
        out.append(pip([lft[0], lft[1], lft[2], lft[3]], u, v, 7, '#0e0e0e'))
    for u, v in ((.76, .24), (.5, .5), (.24, .76)):
        out.append(pip([rgt[0], rgt[1], rgt[2], rgt[3]], u, v, 6.6, '#0e0e0e'))
    out.append(coat(art, top + [rgt[2], rgt[3], lft[3]], '#ffffff', poly=True, hl=.3, edge=.2))
    return out


# ---------------------------------------------------------------- 🧩 puzzle piece

def puzzle_piece(art):
    m = dict(hi='#d8f8c0', light='#8ae070', base='#4ac03a', shade='#349a2a', deep='#145a10', bounce='#3eae32')
    pts = [(18, 34), (48, 34)]
    pts += [polar(64, 26, 14, a) for a in range(160, 380 + 1, 20)][::-1][::-1]
    knob_top = [polar(64, 24, 14, a) for a in range(200, 341, 20)]
    knob_right = [polar(104, 70, 14, a) for a in range(-70, 71, 20)]
    hole_bot = [polar(64, 112, 13, a) for a in range(-20, -161, -20)]
    hole_left = [polar(22, 70, 13, a) for a in range(70, -71, -20)]
    pts = [(18, 34), (52, 34)] + knob_top + [(76, 34), (96, 34), (96, 58)] + knob_right + [(96, 82), (96, 108), (76, 108)] + \
          hole_bot + [(52, 108), (18, 108), (18, 84)] + hole_left[::-1][::-1] + [(18, 58)]
    hole_left = [polar(18, 70, 12, a) for a in range(110, -111, -20)]
    hole_left = [(18 + 12 * math.cos(math.radians(a)), 70 - 12 * math.sin(math.radians(a))) for a in range(-90, 91, 20)]
    pts = [(18, 34), (52, 34)] + knob_top + [(76, 34), (96, 34), (96, 58)] + knob_right + [(96, 82), (96, 108), (76, 108)] + \
          [(64 + 12 * math.cos(math.radians(a)), 108 - 12 * math.sin(math.radians(a))) for a in range(0, 181, 20)] + \
          [(52, 108), (18, 108), (18, 82)] + hole_left[::-1] + [(18, 58)]
    out = [shadow(art, 60, 118, 44, 4, .25)]
    out += solid(art, rounded_pts(pts, 3, 2), m, lc=(.4, .3), r=.85, hl=.45, dots=1, edge=.3, poly=True)
    return out


# ---------------------------------------------------------------- 🧸 teddy bear

def teddy_bear(art):
    fur = dict(hi='#ffe0b0', light='#e8a860', base='#c47e3a', shade='#9a5a22', deep='#5a300c', bounce='#b06a2a')
    muzzle = dict(hi='#fff8e8', light='#fbe6c4', base='#ecc890', shade='#d0a462', deep='#8a6630', bounce='#dcb478')
    out = [shadow(art, 64, 122, 46, 5, .3)]
    # one plush silhouette: head with ears, the body sitting with paws and legs forward
    bear = [(64, 22), (82, 24), (90, 12), (104, 14), (106, 30), (96, 40), (96, 54), (86, 62), (102, 66), (114, 80), (108, 90),
            (98, 86), (100, 100), (112, 108), (108, 120), (84, 120), (76, 112), (52, 112), (44, 120), (20, 120), (16, 108),
            (28, 100), (30, 86), (20, 90), (14, 80), (26, 66), (42, 62), (32, 54), (32, 40), (22, 30), (24, 14), (38, 12), (46, 24)]
    out.append(path(sd(bear, .7), art.ball(fur, .42, .3, .9)))
    out.append(rtone(art, bear, fur['deep'], .35, (.5, .62), .32, mid=.5))
    for x, y in ((31, 22), (97, 22)):
        out.append(circle(x, y, 6, art.ball(muzzle, .45, .4, .9)))
    for x, y in ((24, 112), (104, 112)):
        out.append(circle(x, y, 7.5, art.ball(muzzle, .45, .4, .9)))
    out.append(ellipse(64, 92, 16, 14, art.ball(muzzle, .45, .35, .9)))
    out.append(ellipse(64, 48, 14, 10, art.ball(muzzle, .45, .35, .9)))
    out.append(ellipse(64, 44, 5.6, 4, '#2a1408'))
    out.append(ellipse(62.6, 42.8, 1.8, 1.1, '#ffffff', .7))
    out += line(art, [(64, 47), (64, 52)], 1.6, '#2a1408', .9, taper=1)
    out += line(art, [(58, 52), (64, 54), (70, 52)], 1.8, '#2a1408', .9, taper=1)
    for x in (52, 76):
        out.append(circle(x, 36, 3.8, '#1a0e06'))
        out.append(circle(x - 1, 35, 1.2, '#ffffff', .85))
    out.append(path(sd([(50, 62), (64, 66), (78, 62), (82, 70), (64, 72), (46, 70)], .7), art.lin([(0, '#ff5a5a'), (1, '#b01020')])))
    out.append(coat(art, bear, '#ffd8a0', hl=.35, edge=.3, k=.85))
    return out


# ---------------------------------------------------------------- 🪅 piñata

def pinata(art):
    out = [shadow(art, 60, 118, 46, 5, .25)]
    out.append(path(poly_d(strip([(60, 0), (60, 46)], 1.4, 1.4, per=1)), '#8a929e'))
    cols = ['#ff3a7a', '#ffc21a', '#2ea8f0', '#5ad06a', '#af52de', '#ff8a2a']
    # the tail: fringed streamers from the rump, behind the body
    for i, (dx, dy) in enumerate(((-12, 20), (-16, 10), (-14, 28))):
        out.append(path(poly_d(strip([(18, 58), (18 + dx * .5, 58 + dy * .4), (18 + dx, 58 + dy)], 3.4, 2)), cols[(i + 2) % 6]))
    # one paper donkey: a single silhouette covered in horizontal bands of fringed tissue paper
    sil = [(16, 56), (28, 46), (50, 44), (72, 44), (80, 38), (82, 26), (79, 12), (82, 3), (88, 8), (90, 20), (94, 8), (100, 5),
           (100, 18), (98, 24), (108, 28), (118, 36), (118, 45), (108, 49), (98, 49), (96, 60), (97, 80), (97, 113), (87, 113),
           (86, 90), (82, 90), (82, 110), (73, 110), (72, 84), (48, 84), (47, 113), (37, 113), (36, 90), (33, 90), (33, 110),
           (24, 110), (23, 82), (16, 74), (12, 64)]
    poly = r1(smooth_pts(sil, 3))
    out.append(path(poly_d(poly), cols[0]))
    for i, y in enumerate(range(0, 116, 9)):
        band_ = clip(poly, [(0, y), (128, y), (128, y + 9.4), (0, y + 9.4)])
        if len(band_) > 2:
            out.append(path(poly_d(r1(band_)), cols[i % 6]))
        edge = clip(poly, [(0, y + 7.4), (128, y + 7.4), (128, y + 9.4), (0, y + 9.4)])
        if len(edge) > 2:
            out.append(path(poly_d(r1(edge)), '#000000', .16))
    for x0, x1 in ((20, 34.5), (70, 84)):
        far = clip(poly, [(x0, 86), (x1, 86), (x1, 116), (x0, 116)])
        if len(far) > 2:
            out.append(path(poly_d(r1(far)), '#1a1030', .3))
    out.append(path(poly_d(poly), art.rad([(0, '#ffffff', .3), (.45, '#ffffff', 0), (.75, '#1a1030', 0), (1, '#1a1030', .35)],
                                          .4, .3, .8)))
    out.append(coat(art, poly, '#ffffff', poly=True, hl=.4, dots=1, edge=.3))
    out.append(circle(104, 32, 3.2, '#1a1a1a'))
    out.append(circle(103, 31, 1, '#ffffff', .9))
    out.append(ellipse(115, 40, 1.6, 1.2, '#1a1a1a', .7))
    return out


# ---------------------------------------------------------------- 🪩 mirror ball

def mirror_ball(art):
    cx, cy, R = 64, 66, 50
    out = [path(poly_d(strip([(64, 2), (64, 16)], 1.6, 1.6, per=1)), '#8a929e')]
    out.append(circle(cx, cy, R, art.ball(dict(hi='#ffffff', light='#e8eef6', base='#a8b4c4', shade='#6e7a8c', deep='#2e3644',
                                               bounce='#8894a6'), .4, .32, .8)))
    out += mark('tiles', [path(poly_d(r1(pts)), c) for pts, c in mirror_tiles(cx, cy, R)])
    out += ball_finish_simple(art, cx, cy, R)
    out.append(sparkle(cx - 20, cy - 22, 9, 1, '#ffffff'))
    out.append(sparkle(cx + 24, cy + 18, 5, .9, '#ffffff'))
    return out


def mirror_tiles(cx=64, cy=66, R=50, spin=0.0):
    """The mirror ball's little mirrors as (outline, colour), the ball turned `spin` degrees round its upright axis: the
    mirrors move round with it, the light on them stays where it is (each one's brightness from where it is on the
    picture). The animation draws them at a series of turns."""
    P = sphere_proj(cx, cy, R, (math.radians(-18), 0, 0))
    rows = 9
    out = []
    for i in range(rows):
        la0, la1 = -90 + i * 180 / rows, -90 + (i + 1) * 180 / rows
        n = max(4, int(18 * math.cos(math.radians((la0 + la1) / 2))))
        for j in range(n):
            lo0, lo1 = j * 360 / n + i * 7 + spin, (j + 1) * 360 / n + i * 7 + spin
            corners = []
            for la, lo in ((la0 + 1.2, lo0 + 1.2), (la0 + 1.2, lo1 - 1.2), (la1 - 1.2, lo1 - 1.2), (la1 - 1.2, lo0 + 1.2)):
                v = (math.cos(math.radians(la)) * math.sin(math.radians(lo)), math.sin(math.radians(la)),
                     math.cos(math.radians(la)) * math.cos(math.radians(lo)))
                corners.append(P(v))
            if min(z for _, z in corners) < .05:
                continue
            pts = [s for s, _ in corners]
            mx, my = sum(p[0] for p in pts) / 4, sum(p[1] for p in pts) / 4
            k = ((i * 7 + j * 3) % 5) / 4
            light = max(0, 1 - math.dist((mx, my), (cx - 18, cy - 20)) / 70)
            c = mix('#5a6678', '#ffffff', min(1, .25 + .6 * light + .25 * k))
            if (i * 5 + j * 11) % 9 == 0:
                c = mix(c, ['#ff8ad0', '#7ad0ff', '#ffe07a'][(i + j) % 3], .55)
            out.append((pts, c))
    return out


def ball_finish_simple(art, cx, cy, R):
    from kit3d import glass as g
    return [ball_shade(art, cx, cy, R, .3),
            g(art, circle_pts(cx, cy, R, 40), '#ffffff', hl=.3, rim=.2, edge=.3, dots=0, element=lambda f: circle(cx, cy, R, f))]


# ---------------------------------------------------------------- 🪆 nesting dolls

def _matryoshka(art, cx, base, h, robe, scarf):
    w = h * .42
    top = base - h
    body = [(cx, top), (cx + w * .55, top + h * .08), (cx + w * .62, top + h * .3), (cx + w * .5, top + h * .42),
            (cx + w, top + h * .7), (cx + w * .9, base), (cx - w * .9, base), (cx - w, top + h * .7), (cx - w * .5, top + h * .42),
            (cx - w * .62, top + h * .3), (cx - w * .55, top + h * .08)]
    out = solid(art, body, ramp(robe), lc=(.4, .3), r=.85, hl=.45, dots=1, edge=.3)
    face = (cx, top + h * .24)
    out.append(ellipse(face[0], face[1] + .5, w * .52, h * .14, ramp(scarf)['deep'], .5))
    out.append(ellipse(face[0], face[1], w * .46, h * .135, art.ball(dict(hi='#ffffff', light='#fff8f0', base='#fbe6d4',
                                                                          shade='#e8c8ae', deep='#a8826a', bounce='#d8b49a'),
                                                                     .45, .4, .9)))
    for s in (-1, 1):
        out.append(circle(cx + s * w * .2, face[1] - h * .01, max(.9, h * .016), '#2a1a10'))
        out.append(circle(cx + s * w * .3, face[1] + h * .05, h * .03, '#ff7a8a', .6))
    out.append(ellipse(cx, face[1] + h * .07, h * .025, h * .014, '#e8303a'))
    apron = (cx, top + h * .72)
    out.append(ellipse(apron[0], apron[1], w * .5, h * .18, '#fff4e0', .9))
    for a in range(0, 360, 72):
        p = polar(apron[0], apron[1], h * .07, a)
        out.append(circle(p[0], p[1], h * .035, '#ffc21a'))
    out.append(circle(apron[0], apron[1], h * .035, '#e8303a'))
    return out


def nesting_dolls(art):
    out = [shadow(art, 64, 120, 56, 5, .3)]
    out += _matryoshka(art, 98, 118, 50, '#3aa8f0', '#3aa8f0')
    out += _matryoshka(art, 40, 120, 104, '#e8202e', '#e8202e')
    return out


# ---------------------------------------------------------------- card suits

def heart_pts(cx, cy, s):
    return [(cx, cy + 40 * s), (cx - 22 * s, cy + 18 * s), (cx - 40 * s, cy - 4 * s), (cx - 38 * s, cy - 26 * s),
            (cx - 22 * s, cy - 36 * s), (cx - 6 * s, cy - 30 * s), (cx, cy - 20 * s), (cx + 6 * s, cy - 30 * s),
            (cx + 22 * s, cy - 36 * s), (cx + 38 * s, cy - 26 * s), (cx + 40 * s, cy - 4 * s), (cx + 22 * s, cy + 18 * s)]


def suit(art, pts, m, shadow_=True, k=.75, poly=False):
    ys = [y for _, y in pts]
    out = [shadow(art, 64, max(ys) + 2, 30, 4, .28)] if shadow_ else []
    out += solid(art, pts, m, lc=(.4, .3), r=.85, hl=.55, dots=1, edge=.35, k=k, poly=poly)
    return out


def spade(art):
    pts = [(64, 8), (84, 28), (106, 50), (108, 72), (96, 86), (80, 88), (70, 82), (76, 112), (52, 112), (58, 82), (48, 88),
           (32, 86), (20, 72), (22, 50), (44, 28)]
    return suit(art, pts, BLACK_M)


def heart(art):
    # the classic card heart: two round lobes and a straight-sided point, exactly symmetric
    pts = []
    for i in range(48):
        t = i / 48 * 2 * math.pi
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((64 + x * 3.3, 60 - y * 3.3))
    return suit(art, r1(pts), RED_M, poly=True)


def diamond(art):
    pts = [(64, 6), (84, 38), (106, 64), (84, 90), (64, 122), (44, 90), (22, 64), (44, 38)]
    return suit(art, pts, RED_M, k=.6)


def club(art):
    # one merged solid: three round lobes flowing into each other and into the flared stem (a smooth union of shapes)
    lobes = ((64, 34, 22), (37, 68, 22), (91, 68, 22))
    stem = [(60, 66), (68, 66), (72, 92), (82, 114), (46, 114), (56, 92)]

    def sd_poly(p):
        d, inside_ = 1e9, False
        for i in range(len(stem)):
            a, b = stem[i], stem[(i + 1) % len(stem)]
            ex, ey = b[0] - a[0], b[1] - a[1]
            t = max(0, min(1, ((p[0] - a[0]) * ex + (p[1] - a[1]) * ey) / (ex * ex + ey * ey)))
            d = min(d, math.hypot(p[0] - a[0] - ex * t, p[1] - a[1] - ey * t))
            if (a[1] > p[1]) != (b[1] > p[1]) and p[0] < a[0] + (p[1] - a[1]) * ex / ey:
                inside_ = not inside_
        return -d if inside_ else d

    def smin(a, b, k=7.0):
        h = max(k - abs(a - b), 0) / k
        return min(a, b) - h * h * k / 4

    def field(p):
        v = sd_poly(p)
        for x, y, r in lobes:
            v = smin(v, math.hypot(p[0] - x, p[1] - y) - r)
        return v
    C = (64, 66)
    pts = []
    for i in range(72):
        a = math.radians(i * 5)
        r = 70
        while r > 0 and field((C[0] + r * math.cos(a), C[1] + r * math.sin(a))) > 0:
            r -= .5
        pts.append((C[0] + r * math.cos(a), C[1] + r * math.sin(a)))
    out = [shadow(art, 64, 116, 30, 4, .28)]
    out += solid(art, r1(pts), BLACK_M, lc=(.4, .3), r=.85, hl=.5, dots=1, edge=.35, poly=True)
    for x, y, r in lobes:
        out.append(blob(art, x - r * .3, y - r * .35, r * .45, r * .35, '#ffffff', .22))
    return out


# ---------------------------------------------------------------- ♟️ chess pawn

def chess_pawn(art):
    out = [shadow(art, 64, 120, 40, 5, .3)]
    out += vbody(art, 64, [(90, 36), (104, 38), (114, 38)], BLACK_M, e=.2, hl=.45, dots=1, smooth=False)
    out += vbody(art, 64, [(56, 14), (74, 20), (90, 30)], BLACK_M, e=.2, hl=.45, dots=0)
    out.append(ellipse(64, 56, 22, 5, art.lin([(0, '#6a727e'), (1, '#16181c')])))
    out += sphere(art, 64, 34, 20, BLACK_M, hl=.6, dots=1, edge=.35)
    return out


# ---------------------------------------------------------------- 🃏 joker / 🎴 flower cards / 🀄 mahjong

def card(art, x, y, w, h, angle, c, face='#ffffff'):
    pts = rot_pts(rounded_pts([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], 7, 3), angle, (x + w / 2, y + h / 2))
    return [path(poly_d(r1([(px + 2, py + 3) for px, py in pts])), '#1a1a2a', .3),
            path(poly_d(r1(pts)), art.lin([(0, face), (1, mix(face, '#c8ccd4', .5))], 0, 0, 1, 1))], pts


def joker(art):
    out = []
    parts, pts = card(art, 16, 6, 96, 116, 0, None)
    out += parts
    # the jester fills the card: a big three-pointed cap in red, yellow and blue with gold bells, a white face with a
    # wide grin, a zigzag ruff; a red frame line round the card
    frame = rounded_pts([(22, 12), (106, 12), (106, 116), (22, 116)], 5, 2)
    out.append(path(poly_d(r1(frame + frame[:1])), '#000000', 0))
    out.append(path(poly_d(r1(strip_pts(frame + frame[:2], 1.6))), '#e8202e', .8))
    hat = [[(40, 58), (24, 22), (60, 46)], [(52, 48), (64, 12), (76, 48)], [(68, 46), (104, 22), (88, 58)]]
    for tri, c in zip(hat, ('#e8202e', '#ffc21a', '#2e64d8')):
        out.append(path(sd(tri, .4), art.lin([(0, lighter(c, .3)), (1, deeper(c, .1))], 0, 0, 1, 1)))
    for x, y in ((24, 22), (64, 12), (104, 22)):
        out += sphere(art, x, y, 6.4, GOLD_M, hl=.5, dots=0, edge=.2)
    out.append(path(sd([(38, 58), (64, 46), (90, 58), (90, 63), (38, 63)], .5), '#af52de'))
    out += sphere(art, 64, 78, 19, dict(hi='#ffffff', light='#fff8f0', base='#fde8d6', shade='#ecc8ac', deep='#a8826a',
                                        bounce='#d8b49a'), hl=.3, dots=0, edge=.2)
    for s_ in (-1, 1):
        out.append(ellipse(64 + s_ * 7.5, 74, 2.4, 3, '#2a1a10'))
        out.append(circle(64 + s_ * 13, 83, 3.6, '#ff6a7a', .55))
    out.append(path(sd([(52, 82), (64, 86), (76, 82), (72, 92), (64, 94), (56, 92)], .6), '#b0102a'))
    ruff = []
    for k in range(13):
        x = 30 + k * 5.66
        ruff.append((x, 98 if k % 2 == 0 else 110))
    out.append(path(poly_d(r1(ruff + [(98, 112), (30, 112)])), art.lin([(0, '#ffd84a'), (1, '#e8202e')], 0, 0, 0, 1)))
    out.append(coat(art, pts, '#ffffff', poly=True, hl=.3, edge=.2))
    return out


def mahjong(art):
    out = [shadow(art, 64, 122, 46, 4, .25)]
    # an ivory tile with a green back, the red dragon character painted as brush strokes
    back = [(22, 16), (102, 16), (106, 22), (106, 118), (26, 118), (22, 114)]
    out.append(path(poly_d(r1(rounded_pts([(26, 14), (108, 14), (108, 120), (26, 120)], 9))), art.lin([(0, '#3ab070'), (1, '#0e5a30')],
                                                                                              0, 0, 1, 0)))
    face = rounded_pts([(18, 8), (98, 8), (98, 116), (18, 116)], 9)
    out.append(path(poly_d(r1(face)), art.lin([(0, '#ffffff'), (.6, '#f8f4ea'), (1, '#dcd6c6')], 0, 0, 1, 1)))
    red = art.lin([(0, '#ff4a4a'), (1, '#b01020')], 0, 0, 1, 1)
    out.append(path(poly_d(strip([(32, 40), (32, 80)], 7, 6)), red))
    out.append(path(poly_d(strip([(30, 40), (84, 40), (84, 80)], 7, 6.4)), red))
    out.append(path(poly_d(strip([(32, 76), (84, 76)], 6, 6)), red))
    out.append(path(poly_d(strip([(58, 18), (58, 106)], 8, 6)), red))
    out.append(coat(art, face, '#ffffff', poly=True, hl=.4, edge=.25))
    return out


def flower_cards(art):
    out = []
    parts, pts = card(art, 14, 22, 62, 92, -14, None, '#2a2a3a')
    out += parts
    parts, pts = card(art, 48, 12, 66, 98, 8, None, '#ffffff')
    out += parts
    # a hanafuda card: a red sky band over a pine and a crane's red sun; here the bright red moon card with grasses
    inner = rot_pts([(54, 18), (108, 18), (108, 104), (54, 104)], 8, (81, 61))
    out.append(path(poly_d(r1(inner)), art.lin([(0, '#ff5a3a'), (1, '#c81c1c')], 0, 0, 0, 1)))
    c = rot_pts([(81, 44)], 8, (81, 61))[0]
    out += sphere(art, c[0], c[1], 15, dict(hi='#ffffff', light='#fffbe0', base='#fff0b0', shade='#f0d070', deep='#c8a040',
                                            bounce='#e8c860'), hl=.3, dots=0, edge=.2)
    hill = rot_pts([(54, 80), (66, 70), (80, 74), (96, 66), (108, 74), (108, 104), (54, 104)], 8, (81, 61))
    out.append(path(sd(hill, .5), '#1a1a2a'))
    for x in (62, 72, 86, 98):
        g = rot_pts([(x, 96), (x - 4, 72), (x + 4, 72)], 8, (81, 61))
        out.append(path(poly_d(r1(g)), '#3a3a4a'))
    out.append(coat(art, pts, '#ffffff', poly=True, hl=.3, edge=.2))
    return out


DRAW = {
    '1f3af': bullseye,
    '1fa80': yo_yo,
    '1fa81': kite,
    '1f52b': water_pistol,
    '1f3b1': pool_8_ball,
    '1f52e': crystal_ball,
    '1fa84': magic_wand,
    '1f3ae': video_game,
    '1f579': joystick,
    '1f3b0': slot_machine,
    '1f3b2': game_die,
    '1f9e9': puzzle_piece,
    '1f9f8': teddy_bear,
    '1fa85': pinata,
    '1faa9': mirror_ball,
    '1fa86': nesting_dolls,
    '2660': spade,
    '2665': heart,
    '2666': diamond,
    '2663': club,
    '265f': chess_pawn,
    '1f0cf': joker,
    '1f004': mahjong,
    '1f3b4': flower_cards,
}
