"""SavEmojis Color 3D (style B) — the sky: the moon and its phases (one sphere, the right terminator per phase), the
moons with a face, the sun with a face, the ringed planet, the stars, the milky way, the thermometer."""

from sets3d_b._travel_k import *  # noqa: F401,F403
from sets3d_b import _symbols3d

MOON_LIT = dict(hi='#fffbe6', light='#fff0b8', base='#f6dc8a', shade='#e2bb5e', deep='#c4973a', bounce='#d8ae52')
MOON_DARK = dict(hi='#7a849a', light='#5c667c', base='#454e63', shade='#333a4c', deep='#222735', bounce='#3a4254')
CRATERS = [(-.34, -.3, .17), (.3, -.38, .11), (.18, .12, .2), (-.3, .32, .13), (.44, .44, .08), (-.06, -.02, .07)]


def craters(art, cx, cy, r, lit=True, op=1.0, which=CRATERS):
    """Soft craters: a shaded hollow (darker on the side towards the light) and a light rim on the far side."""
    out = []
    for dx, dy, s in which:
        x, y, rr = cx + dx * r, cy + dy * r, s * r
        if lit:
            out.append(ellipse(x, y, rr, rr * .92, art.rad([(0, '#c8a04e', .5 * op), (.7, '#d8b264', .3 * op),
                                                            (1, '#d8b264', 0)], .42, .4, .6)))
            out.append(ellipse(x + rr * .22, y + rr * .26, rr * .8, rr * .72, art.rad([(.6, '#fff8dc', 0), (.9, '#fff8dc', .55 * op),
                                                                                    (1, '#fff8dc', 0)])))
        else:
            out.append(ellipse(x, y, rr, rr * .92, art.rad([(0, '#1a1f2c', .45 * op), (.7, '#1a1f2c', .25 * op),
                                                            (1, '#1a1f2c', 0)], .42, .4, .6)))
            out.append(ellipse(x + rr * .22, y + rr * .26, rr * .8, rr * .72, art.rad([(.6, '#8a94aa', 0), (.9, '#8a94aa', .4 * op),
                                                                                    (1, '#8a94aa', 0)])))
    return out


def lit_region(cx, cy, r, k, right=True, n=36):
    """The lit part of the moon: the bright limb (a half circle) closed by the terminator, a half ellipse of
    x-radius k*r (k = 1: nothing lit, 0: half, -1: full)."""
    s = 1 if right else -1
    limb = [(cx + s * r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in
            [-90 + 180 * i / n for i in range(n + 1)]]
    term = [(cx + s * k * r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in
            [90 - 180 * i / n for i in range(1, n)]]
    return limb + term


def moon_phase(art, k, right=True, cx=64, cy=64, r=56):
    out = [circle(cx + 2, cy + 3, r, art.fade('#0e1830', .2, .85))]
    if k > -1:
        out.append(circle(cx, cy, r, art.ball(MOON_DARK, .4, .34, .75)))
        out += craters(art, cx, cy, r, lit=False, op=.8)
    if k < 1:
        if k <= -1:
            lit = circle_pts(cx, cy, r, 72)
            out.append(circle(cx, cy, r, art.ball(MOON_LIT, .4, .34, .75)))
        else:
            # a soft terminator: a faint wider band first, then the lit part
            out.append(path(poly_d(lit_region(cx, cy, r, k - .09, right)), MOON_LIT['light'], .16))
            lit = lit_region(cx, cy, r, k, right)
            lx = .7 if right else .3
            out.append(path(poly_d(lit), art.rad([(0, MOON_LIT['hi']), (.35, MOON_LIT['light']), (.75, MOON_LIT['base']),
                                                  (1, MOON_LIT['shade'])], lx, .32, .9 if k < 0 else 1.1)))
        out += clip_craters(art, cx, cy, r, lit)
    out.append(glass(art, circle_pts(cx, cy, r), '#fff2c0', element=lambda f: circle(cx, cy, r, f), hl=.35, dots=0,
                     edge=.25))
    return out


def clip_craters(art, cx, cy, r, region):
    """The lit craters, kept inside the lit region (each crater is cut to the region's convex hull piece it lies in)."""
    out = []
    for dx, dy, s in CRATERS:
        x, y, rr = cx + dx * r, cy + dy * r, s * r
        e = ellipse_pts(x, y, rr, rr * .92, 24)
        inside_pts = [p for p in e if inside(p, region)]
        if len(inside_pts) < 6:
            continue
        if len(inside_pts) == len(e):
            out += craters(art, cx, cy, r, True, 1, [(dx, dy, s)])
        else:
            out.append(path(poly_d(inside_pts), '#d2aa58', .3))
    return out


# ---------------------------------------------------------------- crescents and moon faces

def crescent_pts(cx, cy, R, ox, oy, r, n=40):
    """The crescent left when the circle (ox, oy, r) is cut out of the circle (cx, cy, R)."""
    d = math.hypot(ox - cx, oy - cy)
    a = (R * R - r * r + d * d) / (2 * d)
    h = math.sqrt(max(0, R * R - a * a))
    ux, uy = (ox - cx) / d, (oy - cy) / d
    px, py = cx + a * ux, cy + a * uy
    p1 = (px - h * uy, py + h * ux)
    p2 = (px + h * uy, py - h * ux)

    def arc(x0, y0, rad, q1, q2, through):
        a1 = math.degrees(math.atan2(q1[1] - y0, q1[0] - x0))
        a2 = math.degrees(math.atan2(q2[1] - y0, q2[0] - x0))
        f = math.degrees(math.atan2(through[1] - y0, through[0] - x0))
        sweep = (a2 - a1) % 360
        if (f - a1) % 360 > sweep:          # the other way round
            sweep -= 360
        return [polar(x0, y0, rad, a1 + sweep * i / n) for i in range(n + 1)]
    far = (cx - ux * R, cy - uy * R)
    outer = arc(cx, cy, R, p1, p2, far)
    inner = arc(ox, oy, r, p2, p1, (ox - ux * r, oy - uy * r))
    return outer + inner[1:-1]


GOLD_MOON = dict(hi='#fff8d0', light='#ffe680', base='#ffcf3a', shade='#f0a820', deep='#c8800e', bounce='#e8a030')


def crescent_moon(art):
    pts = crescent_pts(60, 64, 54, 90, 46, 42)
    out = [path(poly_d([(x + 2, y + 3) for x, y in pts]), '#0e1830', .12)]
    out.append(path(poly_d(pts), art.ball(GOLD_MOON, .3, .45, .8)))
    out.append(ellipse(34, 74, 6, 5.5, art.fade('#c8800e', .35)))
    out.append(ellipse(46, 98, 4, 3.6, art.fade('#c8800e', .3)))
    out.append(glass(art, pts, '#fff0a0', hl=.45, dots=0, hl_shift=(-8, 6)))
    return out


def profile_moon(art, mirror=False):
    """🌛: a crescent whose inner edge is a face in profile (forehead, nose, lips, chin) looking right; 🌜 is the
    same face looking left (the points are mirrored, the light stays at the top left)."""
    outer = [polar(72, 64, 55, a) for a in [292 - 224 * i / 36 for i in range(37)]]
    prof = [(87, 115), (74, 108), (66, 101), (62, 95), (67, 90.5), (62, 87), (66, 83), (61, 80), (75, 72), (62, 63),
            (58, 54), (57, 44), (62, 32), (74, 20), (86, 13.5)]
    inner = smooth_pts(prof, 5, closed=False)
    pts = outer + inner[1:-1]
    eye = (46, 57)
    mouth = [(49, 85), (54, 88.5), (59, 87.5)]
    cheek = (43, 74)
    if mirror:
        pts = [(128 - x, y) for x, y in pts]
        eye = (128 - eye[0], eye[1])
        mouth = [(128 - x, y) for x, y in mouth]
        cheek = (128 - cheek[0], cheek[1])
    out = [path(poly_d([(x + 2, y + 3) for x, y in pts]), '#0e1830', .12)]
    out.append(path(poly_d(pts), art.ball(GOLD_MOON, .34, .3, .85)))
    out.append(ellipse(cheek[0], cheek[1], 10, 6.4, art.fade(BLUSH, .6, .4)))
    out += closed_eye(art, eye[0], eye[1], 9, 5, up=False)
    out += mouth_line(art, mouth, 4.8)
    out.append(glass(art, pts, '#fff0a0', hl=.45, dots=0))
    return out


def moon_face(art, full=True):
    """🌝 the full moon with a calm smiling face; 🌚 the new moon, dark, with a sly sideways look."""
    cx, cy, r = 64, 64, 56
    out = [circle(cx + 2, cy + 3, r, art.fade('#0e1830', .2, .85))]
    if full:
        out.append(circle(cx, cy, r, art.ball(MOON_LIT, .4, .34, .75)))
        out += craters(art, cx, cy, r, True, .55, [(-.5, -.5, .12), (.52, -.42, .1), (.55, .5, .1), (-.58, .45, .09)])
        out += closed_eye(art, 43, 57, 11, 5.6, up=False)
        out += closed_eye(art, 85, 57, 11, 5.6, up=False)
        out += cheeks(art, 76, 33, 11, 7, .55)
        out += smile_line(art, 64, 72, 17, 5.4, 32, 148)
    else:
        out.append(circle(cx, cy, r, art.ball(MOON_DARK, .4, .34, .75)))
        out += craters(art, cx, cy, r, False, .6, [(-.5, -.5, .12), (.52, -.42, .1), (.55, .5, .1), (-.58, .45, .09)])
        for ex in (44, 84):
            out.append(ellipse(ex, 56, 12, 9.6, art.lin([(0, '#ffffff'), (1, '#c8cfdc')])))
            out.append(ellipse(ex + 5.6, 57, 6.4, 7.6, '#0e1218'))
            out.append(glint(ex + 3.8, 54, 2))
            out.append(path(poly_d(strip_pts([(ex - 13, 48.5), (ex + 13, 47.5)], 3.4)), '#14181f'))
        out += mouth_line(art, [(52, 85), (66, 86), (80, 80)], 5)
    out.append(glass(art, circle_pts(cx, cy, r), '#fff2c0' if full else '#a8b4d0', element=lambda f: circle(cx, cy, r, f),
                     hl=.35, dots=0, edge=.25))
    return out


def sun_face(art):
    out = sun_disc(art, 64, 64, 36, ray_len=1.62)[:-1]
    out += closed_eye(art, 51, 59, 8, 4.4, up=True)
    out += closed_eye(art, 77, 59, 8, 4.4, up=True)
    out += cheeks(art, 72, 22, 7.5, 4.6, .6)
    out += smile_line(art, 64, 67, 11.5, 4.4, 28, 152)
    out.append(glass(art, circle_pts(64, 64, 36), '#fff07a', element=lambda f: circle(64, 64, 36, f)))
    return out


# ---------------------------------------------------------------- planet, stars

def ringed_planet(art):
    cx, cy, r = 64, 64, 38
    tilt = -18
    m = dict(hi='#ffe8c4', light='#ffc888', base='#f0a050', shade='#d07a30', deep='#9a5018', bounce='#c46e2a')
    ring_m = ['#f6e2c0', '#d8b888', '#efd4a8']

    def ring(front):
        out = []
        for i, (ro, ri, col) in enumerate(((61, 50, ring_m[0]), (49.5, 44, ring_m[1]))):
            a0, a1 = (0, 180) if front else (180, 360)
            o = ellipse_pts(cx, cy, ro, ro * .34, 36, tilt, a0, a1)
            inn = ellipse_pts(cx, cy, ri, ri * .34, 36, tilt, a1, a0)
            out.append(path(poly_d(o + inn), art.lin([(0, lighter(col, .3)), (1, deeper(col, .12 if front else .3))],
                                                     0, 0, 1, 0)))
        return out
    out = ring(False)
    out.append(circle(cx, cy, r, art.ball(m, .36, .3, .76)))
    disc = circle_pts(cx, cy, r, 48)
    for dy, h, col, op in ((-18, 5, '#ffe6c0', .55), (-4, 6.5, '#b85a20', .4), (9, 4, '#ffe0b0', .5), (21, 5.5, '#a85018', .35)):
        band = clip(ellipse_pts(cx, cy + dy, r * 1.3, h, 24, tilt), disc)
        if len(band) > 2:
            out.append(path(poly_d(band), col, op))
    out.append(glass(art, disc, '#ffd090', element=lambda f: circle(cx, cy, r, f), hl=.5, dots=1))
    # the ring's shadow on the planet, then the front half of the ring
    sh = clip(ellipse_pts(cx + 2, cy + 9, 61, 8, 36, tilt), disc)
    if len(sh) > 2:
        out.append(path(poly_d(sh), '#6a3410', .25))
    out += ring(True)
    return out


def glowing_star(art):
    out = [glow(art, 64, 66, 66, '#ffc21a', .8)]
    rays = ''
    for i in range(16):
        a = i * 22.5 - 90
        L = 62 if i % 2 == 0 else 46
        rays += poly_d([polar(64, 66, 20, a - 5), polar(64, 66, L, a), polar(64, 66, 20, a + 5)])
    out.append(path(rays, art.rad([(0, '#fff6b0', .95), (.6, '#ffd23a', .6), (1, '#ffb02a', 0)], 64, 66, 62, user=True)))
    out.append(group(_symbols3d.star(art), 'translate(64 66) scale(.78) translate(-64 -68)'))
    out += [sparkle(16, 20, 10, color='#ffb81a'), sparkle(112, 22, 8, color='#ffb81a'), sparkle(110, 108, 7, color='#ffb81a'),
            sparkle(18, 106, 6, color='#ffb81a')]
    return out


def shooting_star(art):
    out = []
    # three streaks of light trailing to the top right, the main one golden
    for (x0, y0), (x1, y1), w, col, op in (((44, 84), (122, 6), 22, '#ffd23a', .9), ((32, 70), (92, 10), 8, '#ffb02a', .55),
                                          ((58, 96), (118, 40), 8, '#ffe07a', .55)):
        L = math.hypot(x1 - x0, y1 - y0)
        nx, ny = -(y1 - y0) / L, (x1 - x0) / L
        pts = [(x0 + nx * w / 2, y0 + ny * w / 2), (x1, y1), (x0 - nx * w / 2, y0 - ny * w / 2)]
        out.append(path(smooth_d(pts, k=.3), art.lin([(0, col, op), (1, col, 0)], x0, y0, x1, y1, user=True)))
    out.append(group(_symbols3d.star(art), 'translate(40 88) rotate(-14) scale(.56) translate(-64 -68)'))
    out += [sparkle(98, 72, 6), sparkle(76, 20, 5)]
    return out


def milky_way(art):
    pts, bg = tile(art, ['#2a1f5c', '#1a1640', '#0c1028'], None)
    out = [bg]
    # the band of the galaxy across the tile: one soft gradient across it (glow, bright core, a dark dust lane)
    out.append(path(poly_d(pts), art.lin([(0, '#7a5ad0', 0), (.2, '#9a7ae0', .3), (.36, '#d8c0f6', .7), (.44, '#fff6ff', .85),
                                         (.5, '#6a5a9a', .5), (.56, '#fff2f6', .8), (.65, '#b8d0fa', .55), (.8, '#6a8ae0', .2),
                                         (1, '#6a8ae0', 0)], 22, 22, 104, 104, user=True)))
    for x, y, s in ((22, 24, 4), (100, 92, 5), (34, 52, 2.5), (88, 40, 3), (108, 60, 2.5), (60, 100, 3), (18, 78, 2.2),
                    (76, 70, 2.2), (54, 30, 2.4)):
        out.append(sparkle(x, y, s))
    # hills at the bottom
    hills = clip(smooth_pts([(0, 104), (30, 94), (60, 102), (92, 90), (128, 100), (128, 130), (0, 130)], 6), pts)
    out.append(path(poly_d(hills), art.lin([(0, '#1a2a3e'), (1, '#0a1220')], 0, 90, 0, 124, user=True)))
    out += tile_coat(art, pts)
    return out


def thermometer(art):
    """A glass thermometer: the tube with its red column and scale marks, the round bulb at the bottom."""
    cx = 64
    out = [contact_shadow(art, 66, 122, 22, 3.5, .2)]
    red = dict(hi='#ffb0a8', light='#ff6a5e', base='#e8303a', shade='#b01826', deep='#760c18', bounce='#c42634')
    tube = capsule_pts((cx, 14), (cx, 92), 12, 12, 10)
    out.append(path(poly_d(tube), art.lin([(0, '#cfe0ee'), (.25, '#ffffff'), (.6, '#e6eef6'), (1, '#9fb4c8')], 0, 0, 1, 0)))
    for i in range(7):
        y = 26 + i * 9
        out.append(rect(cx + 4, y - 1, 7 if i % 2 == 0 else 4.5, 2, 1, '#5a6a80', .8))
    out.append(path(capsule_d((cx - 2, 40), (cx - 2, 96), 4.4), art.tube(red, 0, 0, 1, 0)))
    out.append(circle(cx - 1, 102, 17, art.rad([(0, '#ffffff', .6), (1, '#c8dcec', .9)])))
    out.append(circle(cx - 1, 102, 13.5, art.ball(red, .36, .3, .76)))
    out.append(glass(art, tube, '#ffffff', hl=.6, dots=1, hl_shift=(-4, 0)))
    out.append(glass(art, circle_pts(cx - 1, 102, 17), '#ffffff', element=lambda f: circle(cx - 1, 102, 17, f), hl=.5, dots=1))
    return out


DRAW = {
    '1f311': lambda art: moon_phase(art, 1),
    '1f312': lambda art: moon_phase(art, .5, True),
    '1f313': lambda art: moon_phase(art, 0, True),
    '1f314': lambda art: moon_phase(art, -.5, True),
    '1f315': lambda art: moon_phase(art, -1),
    '1f316': lambda art: moon_phase(art, -.5, False),
    '1f317': lambda art: moon_phase(art, 0, False),
    '1f318': lambda art: moon_phase(art, .5, False),
    '1f319': crescent_moon,
    '1f31a': lambda art: moon_face(art, False),
    '1f31b': lambda art: profile_moon(art, False),
    '1f31c': lambda art: profile_moon(art, True),
    '1f31d': lambda art: moon_face(art, True),
    '1f31e': sun_face,
    '1fa90': ringed_planet,
    '2b50': _symbols3d.star,
    '1f31f': glowing_star,
    '1f320': shooting_star,
    '1f30c': milky_way,
    '1f321': thermometer,
}
