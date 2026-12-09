"""SavEmojis Color 3D (style B) — the weather: clouds (each ONE soft solid), the sun with clouds (the sample sun),
rain, snow, lightning, tornado, fog, wind, cyclone, umbrellas, snowflake, snowmen, comet, meteor, droplet, wave."""

from sets3d._travel_k import *  # noqa: F401,F403

BIG = [(-.31, .12, .19), (-.1, -.12, .25), (.16, -.2, .26), (.35, .06, .18)]


def a_cloud(art, cx, cy, w, h, bumps=BIG, dark=False, tint=None):
    pts = cloud_shape(cx, cy, w, h, bumps)
    return cloud(art, pts, tint or ('#7a879c' if dark else '#98aeca'), dark=dark, puffs=cloud_puffs(cx, cy, w, h, bumps))


def rain(art, drops, s=6):
    out = []
    for x, y in drops:
        out += drop(art, x, y, s, rot=12)
    return out


def bolt_pts(x, y, s=1.0):
    pts = [(14, 0), (34, 0), (24, 21), (36, 21), (8, 60), (15, 31), (3, 31)]
    return [(x + px * s, y + py * s) for px, py in pts]


def bolt(art, x, y, s=1.0):
    """A lightning bolt with a little thickness (its deeper side offset down right), a lit face and the glass."""
    pts = bolt_pts(x, y, s)
    pts_r = rounded_pts(pts, 1.2 * s)
    m = dict(hi='#fff4a0', light='#ffe03a', base='#ffc21a', shade='#f5a50e', deep='#c87806', bounce='#f0a83a')
    out = [path(poly_d([(px + 1.8 * s, py + 2.6 * s) for px, py in pts_r]), art.lin([(0, '#e07a06'), (1, '#a85004')]))]
    out.append(path(poly_d(pts_r), art.lin([(0, m['hi']), (.4, m['light']), (1, m['base'])], 0, 0, .6, 1)))
    out.append(glass(art, pts_r, '#fff6a0', hl=.45, dots=1, edge=.3))
    return out


def flake(art, cx, cy, r, branches=True, rot=0):
    """A six-armed ice crystal as ONE solid (all arms in one path, one gradient)."""
    d = ''
    w = r * .13
    for i in range(6):
        a = i * 60 - 90 + rot
        tip = polar(cx, cy, r, a)
        d += capsule_d((cx, cy), tip, w, w * .8)
        if branches:
            for t, L in ((.55, .36), ):
                b = polar(cx, cy, r * t, a)
                for sgn in (-1, 1):
                    d += capsule_d(b, polar(b[0], b[1], r * L, a + sgn * 45), w * .8, w * .65)
    m = dict(hi='#ffffff', light='#bfe8ff', base='#6ac2f5', shade='#2f8ee0', deep='#1a64b8', bounce='#5aaee8')
    out = [path(d, art.rad([(0, m['light']), (.3, m['base']), (.75, m['shade']), (1, m['deep'])], cx, cy, r, user=True))]
    out.append(circle(cx, cy, w * 1.4, art.rad([(0, '#ffffff'), (1, m['light'])])))
    return out


# ---------------------------------------------------------------- clouds and sun

def just_cloud(art):
    return a_cloud(art, 64, 70, 116, 56)


def sun_behind_cloud(art):          # ⛅
    out = sun_disc(art, 82, 44, 24, ray_len=1.55)
    out += a_cloud(art, 54, 82, 98, 46)
    return out


def sun_small_cloud(art):           # 🌤️
    out = sun_disc(art, 56, 52, 30, ray_len=1.55)
    out += a_cloud(art, 88, 98, 62, 28, [(-.3, .12, .2), (-.06, -.14, .27), (.2, -.12, .24), (.38, .14, .16)])
    return out


def sun_large_cloud(art):           # 🌥️
    out = sun_disc(art, 92, 36, 20, ray_len=1.5)
    out += a_cloud(art, 64, 80, 108, 54, [(-.34, .16, .19), (-.12, -.12, .27), (.17, -.18, .28), (.38, .12, .18)])
    return out


def sun_rain_cloud(art):            # 🌦️
    out = sun_disc(art, 88, 34, 22, ray_len=1.5)
    out += a_cloud(art, 58, 66, 100, 46, tint='#a8b8d0')
    out += rain(art, [(36, 104), (60, 112), (84, 102)], 9)
    return out


def rain_cloud(art):                # 🌧️
    out = a_cloud(art, 64, 54, 112, 52, dark=True)
    out += rain(art, [(32, 102), (56, 113), (80, 100), (104, 111)], 9)
    return out


def snow_cloud(art):                # 🌨️
    out = a_cloud(art, 64, 54, 112, 52, tint='#b0c0d8')
    for x, y, r in ((32, 102, 12), (64, 112, 12.5), (96, 100, 12)):
        out += flake(art, x, y, r, branches=False)
    return out


def lightning_cloud(art):           # 🌩️
    out = a_cloud(art, 64, 50, 112, 52, dark=True)
    out += bolt(art, 48, 66, 1.05)
    return out


def storm_cloud(art):               # ⛈️
    out = a_cloud(art, 64, 50, 112, 52, dark=True)
    out += rain(art, [(26, 100), (92, 106), (110, 94)], 8.4)
    out += bolt(art, 44, 58, 1.15)
    return out


# ---------------------------------------------------------------- tornado, fog, wind, cyclone

def tornado(art):
    """🌪️ a tornado: a funnel of whirling air, wide and open at the top, bending like a rope as it narrows down to
    the ground; its turns show as tilted rings of light and shade winding round it; dust and debris swirl at its
    foot."""
    out = [ellipse(78, 116, 34, 7, art.fade('#8a7a5a', .5))]
    N = 16
    T = [i / N for i in range(N + 1)]
    axis = [(62 - 10 * math.sin(t * 3.4) + 20 * t * t, 14 + 100 * t) for t in T]
    widths = [52 * (1 - t) ** 1.5 + 2.6 for t in T]
    left = [(x - w, y) for (x, y), w in zip(axis, widths)]
    right = [(x + w, y) for (x, y), w in zip(axis, widths)]
    outline = smooth_pts(left + right[::-1], 3)
    m = dict(hi='#eef1f6', light='#ccd4de', base='#9ca6b6', shade='#6c7688', deep='#465062', bounce='#5a6476')
    out.append(path(poly_d(outline), art.lin([(0, m['light']), (.22, m['hi']), (.55, m['base']), (.88, m['shade']), (1, m['deep'])], 10, 0, 118, 0, user=True)))
    # the open top of the whirl
    x, y = axis[0]
    out.append(ellipse(x, y, widths[0], 7, art.lin([(0, '#7a8496'), (1, '#c8d0dc')])))
    # tilted rings winding round it: a shade arc on the front of each turn and a light arc just above
    dd, dl = '', ''
    for i in range(1, N - 1, 2):
        (x, y), w = axis[i], widths[i]
        h = max(1.6, w * .2)
        dd += poly_d(strip_pts(ellipse_pts(x, y, w * .97, h, 8, rot=-10, a0=15, a1=165), max(.8, w * .08), max(.5, w * .03)))
        dl += poly_d(strip_pts(ellipse_pts(x, y - h - 2, w * .9, h, 8, rot=-10, a0=30, a1=140), max(.7, w * .06), .4))
    out.append(path(dd, '#3a4456', .38))
    out.append(path(dl, '#ffffff', .6))
    for x, y, r in ((60, 110, 2.6), (100, 108, 2.2), (68, 102, 1.8), (94, 117, 2), (54, 117, 1.6), (106, 114, 1.4)):
        out.append(circle(x, y, r, '#6a5a40', .85))
    out.append(glass(art, outline, '#ffffff', hl=.3, dots=0, edge=.2))
    return out


def fog(art):
    """Fog: a low bank of mist with no edges anywhere, thick and grey-blue at its heart and lit white on top, its
    upper part rolling in soft billows, its lower part drawn out into long drifting wisps that thin to nothing."""
    out = []
    # the body of the bank: soft billows, the lower and further ones cooler and darker, the upper ones lit
    for ex, ey, rx, ry, c, op in ((64, 84, 66, 38, '#7a8aa6', .6), (36, 74, 38, 30, '#8e9cb6', .75), (92, 70, 38, 32, '#8e9cb6', .75),
                                  (64, 58, 40, 28, '#aab6ca', .85), (28, 52, 26, 20, '#c4cedc', .85), (100, 46, 26, 22, '#c4cedc', .85),
                                  (60, 36, 28, 18, '#e2e8f0', .9), (86, 30, 20, 14, '#f4f7fa', .9), (40, 34, 20, 13, '#f4f7fa', .85),
                                  (64, 26, 16, 10, '#ffffff', .8)):
        out.append(mist(art, ex, ey, rx, ry, c, op))
    # long wisps drifting across it, light on the dark body
    for ex, ey, rx, ry, c, op in ((56, 66, 60, 6.4, '#f4f7fb', .9), (74, 84, 58, 6, '#e8edf3', .85), (48, 100, 50, 5, '#d8dee8', .8),
                                  (66, 50, 48, 5, '#ffffff', .75), (80, 114, 40, 4, '#b4bece', .7)):
        out.append(mist(art, ex, ey, rx, ry, c, op, mid=.4))
    return out


def wind_face(art):
    """A cloud blowing: closed eyes, a puffed pink cheek, rounded lips at its right edge, and the gust streaming out to
    the right as three ribbons of air, the middle one curling."""
    out = []
    air = art.lin([(0, '#3aa0f0'), (.6, '#7ac4ff'), (1, '#b8e2ff')], 76, 0, 126, 0, user=True)
    for pts, w0, w1 in (([(78, 42), (96, 37), (112, 40), (124, 35)], 8, 2.6), ([(82, 66), (100, 63), (114, 65), (122, 74), (115, 82), (108, 77)], 9, 3),
                        ([(78, 90), (98, 95), (112, 93), (124, 98)], 8, 2.6)):
        out.append(path(poly_d(strip_pts(smooth_pts(pts, 6, closed=False), w0, w1)), air))
    bumps = [(-.34, .12, .2), (-.12, -.14, .27), (.15, -.16, .25), (.34, .1, .2)]
    out += a_cloud(art, 46, 66, 86, 60, bumps)
    out += closed_eye(art, 31, 58, 7, 4, up=False)
    out += closed_eye(art, 54, 56, 7, 4, up=False)
    out.append(ellipse(56, 75, 13, 10, art.fade('#ff8a9a', .6)))
    out.append(ellipse(76, 70, 8, 7.4, art.lin([(0, '#d0808e'), (1, '#7a3a4a')])))
    out.append(ellipse(77.5, 70, 4, 3.8, '#3a1020'))
    return out


def cyclone(art):
    """A whirl seen from above: a tapering spiral arm, a tube lit on its outer side, deep blue to sky blue."""
    pts_o, pts_i = [], []
    turns = 2.35
    n = 90
    for i in range(n + 1):
        t = i / n
        a = math.radians(-90 + t * 360 * turns)
        r = 6 + 50 * t
        w = 3 + 9 * t
        pts_o.append((64 + (r + w / 2) * math.cos(a), 64 + (r + w / 2) * math.sin(a)))
        pts_i.append((64 + (r - w / 2) * math.cos(a), 64 + (r - w / 2) * math.sin(a)))
    arm = pts_o + pts_i[::-1]
    out = [path(poly_d([(x + 1.5, y + 2.5) for x, y in arm]), '#0e3a7a', .2)]
    out.append(path(poly_d(arm), art.rad([(0, '#cbeeff'), (.4, '#6cc4f5'), (.75, '#2f8fe0'), (1, '#1a5fb8')], 64, 64, 64,
                                         user=True)))
    out.append(path(poly_d(arm), art.lin([(0, '#ffffff', .45), (.45, '#ffffff', 0), (.6, '#0a3070', 0), (1, '#0a3070', .3)],
                                         0, 0, 1, 1)))
    return out


# ---------------------------------------------------------------- umbrellas

PURPLE = dict(hi='#e6d4ff', light='#b892f6', base='#8e5ce6', shade='#6c3ec8', deep='#4a2496', bounce='#7448d0')


def canopy(art, cx, top, w, h, m=PURPLE, stripes=None, n=4):
    """An open umbrella canopy seen a little from below: a dome whose ribs curve over it like meridians, a scalloped
    rim, the panels as tone steps (lit on the left, shaded on the right), optional alternate stripes, a finial."""
    rim_y = top + h
    xs = [cx - w + 2 * w * i / n for i in range(n + 1)]

    def rib(i, k=8):
        return [(cx + (xs[i] - cx) * math.sin(math.pi / 2 * j / k), rim_y - h * math.cos(math.pi / 2 * j / k)) for j in range(k + 1)]

    def scallop(i0, i1, k=8):
        return [(xs[i0] + (xs[i1] - xs[i0]) * j / k, rim_y - math.sin(math.pi * j / k) * h * .17) for j in range(k + 1)]
    outline = []
    for i in range(n):
        outline += scallop(i, i + 1)[:-1]
    outline += rib(n)[::-1] + rib(0)[1:-1]
    out = [path(poly_d(outline), art.ball(m, .35, .2, .9))]
    for i in range(n):
        panel = rib(i) + scallop(i, i + 1)[1:-1] + rib(i + 1)[::-1]
        if stripes and stripes[i % len(stripes)]:
            out.append(path(poly_d(panel), art.lin([(0, '#ffffff'), (.6, '#f4f6f8'), (1, '#d4dae2')], 0, 0, 1, 1)))
        u = (i + .5) / n
        white = stripes and stripes[i % len(stripes)]
        if u < .5:
            out.append(path(poly_d(panel), WHITE, .12 * (1 - u * 2)))
        else:
            out.append(path(poly_d(panel), '#4a5468' if white else m['deep'], (.22 if white else .32) * (u - .5) * 2))
    for i in range(1, n):
        r = rib(i)
        out += crease(art, [r[0], r[4], r[8]], 1.2, deeper(m['base'], .45), .3)
    out.append(glass(art, outline, lighter(m['light'], .3), hl=.5, dots=1))
    out.append(path(capsule_d((cx, top - 7), (cx, top + 2), 2), art.tube(CHROME, 0, 0, 1, 0)))
    return out, outline


def clip_poly_to(sub, outline):
    return [p for p in sub]


def j_handle(art, x, y0, y1, r=7, color='#6a3a1a'):
    """The shaft and the hooked handle (a curved cane)."""
    shaft = [(x, y0), (x, y1)]
    hook = [(x, y1)] + [polar(x - r, y1, r, a) for a in range(0, 181, 20)]
    out = [path(poly_d(strip_pts(shaft, 3.2)), art.tube(CHROME, 0, 0, 1, 0))]
    out.append(path(poly_d(strip_pts(hook, 5.2)), art.lin([(0, lighter(color, .35)), (1, color)], 0, 0, 1, 1)))
    return out


def umbrella(art):
    out = j_handle(art, 64, 56, 108)
    c, _ = canopy(art, 64, 14, 56, 44)
    return c + out


def umbrella_rain(art):
    out = j_handle(art, 64, 60, 110)
    c, _ = canopy(art, 64, 22, 52, 40)
    out = c + out
    out += rain(art, [(16, 20), (44, 14), (84, 13), (112, 20), (14, 88), (114, 90), (30, 112), (100, 114)], 9)
    return out


def closed_umbrella(art):
    """A furled umbrella leaning to the right: the tight folded canopy (a long cone with soft folds), its strap, the
    tip, the hooked handle at the bottom left."""
    out = []
    t = 'rotate(30 64 64)'
    parts = []
    body = smooth_pts([(64, 6), (70, 18), (75, 56), (77, 80), (68, 84), (60, 84), (51, 80), (53, 56), (58, 18)], 6)
    parts.append(path(poly_d(body), art.lin([(0, PURPLE['light']), (.25, PURPLE['hi']), (.5, PURPLE['base']), (.85, PURPLE['shade']),
                                           (1, PURPLE['deep'])], 51, 0, 77, 0, user=True)))
    parts += crease(art, [(63, 14), (60, 50), (58, 82)], 1.6, PURPLE['deep'], .35)
    parts += crease(art, [(66, 14), (69, 50), (71, 80)], 1.6, PURPLE['deep'], .3)
    parts.append(rect(52, 56, 25, 6, 2, art.tube(dict(PURPLE, base='#6c3ec8'), 0, 0, 1, 0)))
    parts.append(circle(64, 59, 2, art.ball(GOLD)))
    parts.append(glass(art, body, PURPLE['light'], hl=.45, dots=1))
    parts.append(path(capsule_d((64, 84), (64, 102), 2.6), art.tube(CHROME, 0, 0, 1, 0)))
    hook = [(64, 100)] + [polar(56, 104, 8, a) for a in range(-30, 181, 20)]
    parts.append(path(poly_d(strip_pts([(64, 100), (64, 106)] + [polar(56, 106, 8, a) for a in range(0, 181, 20)], 6)),
                      art.lin([(0, '#a0643a'), (1, '#5a2e12')], 0, 0, 1, 1)))
    out.append(group(parts, t))
    return out


def beach_umbrella(art):
    """⛱️ a striped beach parasol planted in a mound of sand, the pole leaning."""
    out = [ellipse(70, 112, 52, 11, art.rad([(0, '#ffe7b0'), (.7, '#f4cf86'), (1, '#e8b860', 0)]))]
    out.append(contact_shadow(art, 54, 110, 40, 6, .22, '#8a5a1a'))
    red = dict(hi='#ffb0a8', light='#ff6a5e', base='#ec3a3a', shade='#c0202a', deep='#86101c', bounce='#c42634')
    t = 'rotate(-16 64 64)'
    parts = [path(poly_d(strip_pts([(64, 44), (64, 116)], 3.6)), art.tube(dict(CHROME, base='#e0e4ea'), 0, 0, 1, 0))]
    c, outline = canopy(art, 64, 14, 58, 34, m=red, stripes=[0, 1], n=6)
    parts += c
    # white stripes on alternate panels
    out.append(group(parts, t))
    return out


# ---------------------------------------------------------------- ice and snow

def snowflake(art):
    out = [glow(art, 64, 64, 62, '#9fd8ff', .4)]
    out += flake(art, 64, 64, 57)
    return out


def snowman(art, snowing):
    """Two balls of snow made into one figure (one outline, a soft fold at the neck), a black hat, a red scarf,
    coal eyes, a carrot nose, stick arms."""
    out = [ellipse(64, 116, 50, 9, art.rad([(0, '#ffffff'), (.7, '#e6f0fa'), (1, '#d0e0f0', 0)]))]
    out.append(contact_shadow(art, 66, 114, 36, 5, .2, '#2a4a7a'))
    wood = '#6a4424'
    for p0, p1, p2 in (((40, 76), (22, 62), (16, 54)), ((88, 76), (106, 60), (112, 50))):
        out.append(path(poly_d(strip_pts([p0, p1, p2], 3.4, 2)), wood))
        out.append(path(poly_d(strip_pts([p1, (p1[0] + (8 if p0[0] < 64 else -8), p1[1] - 10)], 2.4, 1.5)), wood))
    body = circle_pts(64, 86, 30, 48)
    head = circle_pts(64, 44, 21, 48)
    sil = [p for p in body if not inside(p, head)]
    hp = [p for p in head if not inside(p, body)]
    # join the two outlines into one (the head's lower part is hidden in the body)
    i0 = max(range(len(sil)), key=lambda i: -sil[i][1] if abs(sil[i][0] - 64) < 30 else -999)
    snow = dict(hi='#ffffff', light='#ffffff', base='#eef4fa', shade='#c4d4e8', deep='#9ab0cc', bounce='#b4c6de')
    out.append(circle(64, 86, 30, art.ball(snow, .38, .3, .78)))
    out.append(circle(64, 44, 21, art.ball(snow, .38, .3, .78)))
    out += crease(art, [(46, 62), (64, 67), (82, 62)], 3, '#8aa2c4', .3)
    # buttons, scarf
    for y in (80, 94):
        out.append(circle(64, y, 3, art.ball(DARK)))
    scarf = dict(hi='#ffb0a8', light='#ff6a5e', base='#e8303a', shade='#b01826', deep='#760c18', bounce='#c42634')
    out.append(path(smooth_d([(44, 60), (64, 66), (84, 60), (84, 67), (64, 73), (44, 67)], k=.6), art.tube(scarf, 0, 0, 0, 1)))
    out.append(path(poly_d(rounded_pts([(70, 66), (79, 66), (82, 86), (73, 86)], 2)), art.tube(scarf, 0, 0, 1, 0)))
    # face
    for x in (57, 71):
        out.append(circle(x, 41, 2.6, art.ball(DARK)))
    out.append(path(smooth_d([(63, 46), (80, 50), (63, 51)], k=.4), art.lin([(0, '#ffb04a'), (1, '#e86a10')])))
    for x in (56, 61, 67, 72):
        out.append(circle(x, 54 - (2 if x in (61, 67) else 0) * -1, 1.4, '#2a2e36'))
    # the hat
    out.append(ellipse(64, 28, 21, 4.5, art.lin([(0, '#4a505a'), (1, '#16181c')])))
    out.append(path(poly_d(rounded_pts([(51, 28), (52, 6), (76, 6), (77, 28)], [1, 3, 3, 1])), art.tube(DARK, 0, 0, 1, 0)))
    out.append(rect(51.6, 22, 24.8, 4, 1, '#c02a30'))
    out.append(glass(art, body, '#e0f0ff', element=lambda f: circle(64, 86, 30, f), hl=.4, dots=0))
    out.append(glass(art, head, '#e0f0ff', element=lambda f: circle(64, 44, 21, f), hl=.4, dots=0))
    if snowing:
        for x, y, s in ((16, 20, 5), (110, 18, 6), (22, 96, 4), (108, 92, 5), (96, 36, 3.5), (28, 50, 3.5)):
            out += flake(art, x, y, s, branches=False)
    return out


# ---------------------------------------------------------------- comet, meteor, drop, wave

def comet(art):
    """☄️ a comet: the bright icy head at the bottom left in its blue halo, the long tail of gas and dust streaming
    away to the top right, wide and blue on the outside, a white-gold core streak down the middle."""
    out = []
    x0, y0 = 36, 92
    for (x1, y1), w, stops in (((126, 2), 60, [(0, '#6ac4ff', .95), (.45, '#2f8ae8', .55), (1, '#2f8ae8', 0)]),
                               ((120, 10), 34, [(0, '#e8f8ff', 1), (.45, '#9fdcff', .7), (1, '#9fdcff', 0)]),
                               ((110, 22), 14, [(0, '#ffffff', 1), (.5, '#fff2b0', .8), (1, '#ffe08a', 0)])):
        L = math.hypot(x1 - x0, y1 - y0)
        nx, ny = -(y1 - y0) / L, (x1 - x0) / L
        pts = [(x0 + nx * w / 2, y0 + ny * w / 2), ((x0 + x1) / 2 + nx * w * .32, (y0 + y1) / 2 + ny * w * .32), (x1, y1),
               ((x0 + x1) / 2 - nx * w * .32, (y0 + y1) / 2 - ny * w * .32), (x0 - nx * w / 2, y0 - ny * w / 2)]
        out.append(path(smooth_d(pts, k=.6), art.lin(stops, x0, y0, x1, y1, user=True)))
    out.append(glow(art, x0, y0, 36, '#5ab4f0', .75))
    out.append(circle(x0, y0, 19, art.rad([(0, '#ffffff'), (.45, '#fffbe6'), (.8, '#ffe08a'), (1, '#ffb02a')], .4, .38, .62)))
    out.append(glass(art, circle_pts(x0, y0, 19), '#ffffff', element=lambda f: circle(x0, y0, 19, f), hl=.5, dots=1))
    for x, y, s_ in ((96, 70, 4), (70, 22, 3), (112, 46, 2.6)):
        out.append(sparkle(x, y, s_))
    return out


def meteor(art):
    """🪋 a rock falling through the air, on fire: the flames trail behind it to the top right."""
    out = []
    flame = [(30, 82), (40, 64), (66, 44), (96, 22), (124, 6), (100, 34), (114, 34), (84, 62), (98, 64), (66, 90), (46, 104)]
    out.append(path(smooth_d(flame, k=.7), art.lin([(0, '#ffd23a'), (.4, '#ff8a1e'), (.8, '#f2333f', .6), (1, '#f2333f', 0)],
                                                  40, 90, 120, 10, user=True)))
    inner = [(36, 84), (48, 66), (70, 52), (100, 30), (80, 58), (90, 62), (66, 82), (50, 96)]
    out.append(path(smooth_d(inner, k=.7), art.lin([(0, '#fffbe0'), (.5, '#ffe066'), (1, '#ffb02a', 0)], 40, 90, 100, 30, user=True)))
    rock = smooth_pts([(20, 84), (34, 70), (52, 72), (60, 88), (54, 106), (36, 112), (22, 104)], 6)
    m = dict(hi='#b8a090', light='#8a7262', base='#6a5446', shade='#4a382c', deep='#2e2018', bounce='#5a4436')
    out.append(path(poly_d(rock), art.ball(m, .38, .3, .8)))
    out.append(ellipse(34, 98, 6, 5, art.fade('#2e2018', .45)))
    out.append(ellipse(46, 86, 4, 3.5, art.fade('#2e2018', .4)))
    out.append(path(poly_d(rock), art.lin([(0, '#ff8a1e', 0), (.6, '#ff8a1e', 0), (1, '#ffb02a', .55)], 0, 1, 1, 0)))
    out.append(glass(art, rock, '#ffb07a', hl=.3, dots=0, edge=.3))
    return out


def droplet(art):
    out = [contact_shadow(art, 64, 120, 30, 4, .2, '#1a4a8a')]
    out += drop(art, 64, 68, 52, dict(hi='#f0fbff', light='#8ad8ff', base='#2fa4f0', shade='#1478d0', deep='#0c52a0', bounce='#2a8ae0'))
    return out


def water_wave(art):
    """🌊 a breaking wave, the classic composition, ONE water mass: the back of the wave sweeps up from the sea at
    the lower left to the crest, which curls over to the right and down, so the lip hangs over the hollow; the
    hollow is the inside of the wave, a deep teal concave wall you look into, lighter where it opens and the water
    thins; the lip thins out to a translucent turquoise tip; soft claw-like foam fingers ride the crest and curl
    forward over the lip, with a few drops of spray flying off it; the sea runs along the bottom."""
    out = []
    # the crest line: the back of the wave from the sea up and over, to the tip of the lip
    crest = [(14, 100), (24, 88), (32, 70), (42, 50), (56, 32), (74, 20), (92, 17), (107, 22), (117, 33), (121, 47), (118, 60), (111, 68)]
    # under the lip: from its tip back into the curl, then the inner wall down to the sea
    under = [(106, 62), (106, 52), (100, 43), (90, 40), (81, 45), (76, 56), (77, 70), (83, 82), (95, 91), (110, 96), (126, 98)]
    mass = smooth_pts([(2, 107), (8, 104)] + crest + under + [(127, 105), (127, 118), (124, 121), (4, 121), (1, 118)], 5)
    mass = [(min(127.5, max(.5, x)), y) for x, y in mass]
    out.append(path(poly_d([(x + 1.2, y + 2) for x, y in mass]), '#08285a', .16))
    out.append(path(poly_d(mass), art.lin([(0, '#c8f6ff'), (.18, '#62d8f6'), (.45, '#22a6e4'), (.72, '#166ccc'), (1, '#0c3c8e')], 0, 16, 0, 121, user=True)))
    # the hollow: the inside of the curl, deep at the back under the lip, lighter towards its open mouth
    hol = smooth_pts([(106, 56), (100, 43), (90, 40), (81, 45), (76, 56), (77, 70), (83, 82), (95, 91), (110, 96), (122, 98),
                      (110, 102), (88, 99), (70, 90), (60, 74), (59, 56), (66, 40), (80, 30), (96, 29), (106, 38)], 5)
    out.append(path(poly_d(hol), art.rad([(0, '#04405c'), (.3, '#0a5a78'), (.55, '#12809e', .85), (.8, '#1c98c0', .4), (1, '#2aa8d0', 0)],
                                         90, 50, 44, user=True)))
    # the far side of the hollow seen under the lip: deep teal at the back, fading out towards the open mouth
    notch = smooth_pts([(108, 64), (106, 52), (100, 43), (90, 40), (81, 45), (76, 56), (77, 70), (83, 82), (95, 91), (108, 95),
                        (113, 86), (113, 74)], 5)
    out.append(path(poly_d(notch), art.rad([(0, '#0a5a7c'), (.4, '#13789a', .95), (.72, '#36aacc', .7), (1, '#a4ecf8', .45)], 90, 50, 46, user=True)))
    # the lip: thin water, translucent and lighter turquoise towards its tip
    lip = smooth_pts([(98, 34), (110, 36), (118, 46), (117, 58), (111, 67), (106, 62), (107, 52), (101, 43)], 4)
    out.append(path(poly_d(lip), art.lin([(0, '#7ae8f0', 0), (.5, '#8ef0f4', .55), (1, '#c8fbff', .9)], 98, 36, 114, 66, user=True)))
    # the sea surface: a soft lighter crest line along it
    out.append(path(poly_d(smooth_pts([(5, 109), (30, 105.5), (60, 107.5), (92, 104.5), (123, 106), (123, 108.5), (92, 108), (60, 111), (30, 109), (5, 112)], 4)),
                    '#c8f4ff', .6))
    # a glossy streak along the face
    out.append(path(poly_d(smooth_pts([(30, 86), (38, 64), (50, 44), (62, 33), (56, 42), (44, 62), (36, 84)], 4)), WHITE, .45))
    # foam: a band riding the crest with claw-like fingers curling forward and down over the lip
    band = smooth_pts([(46, 46), (56, 33), (74, 21), (92, 18), (107, 23), (117, 34), (121, 47), (114, 46), (106, 38), (94, 33),
                       (80, 33), (66, 38), (54, 46)], 4)
    claws = []
    for (bx, by), ang, L in (((62, 36), 34, 21), ((88, 26), 52, 22), ((111, 36), 96, 20)):
        c, s_ = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        loc = [(-8, -6), (2, -8.5), (L * .62, -7), (L, 0), (L * .97, 8), (L * .74, 11.5), (L * .8, 5), (L * .5, 3.5), (0, 7)]
        claws.append(smooth_pts([(bx + x * c - y * s_, by + x * s_ + y * c) for x, y in loc], 4))
    out.append(path(solid_d(*[[(x + .8, y + 2.2) for x, y in p] for p in [band] + claws]), '#7ab0d4', .7))
    out.append(path(solid_d(band, *claws), art.lin([(0, '#ffffff'), (.6, '#f4fbff'), (1, '#d6eefa')], 50, 18, 110, 70, user=True)))
    # spray flying off the lip
    for x, y, r in ((123, 28, 3.2), (119, 16, 2.4), (109, 9, 2.6), (125, 40, 2)):
        out.append(circle(x, y, r, art.ball(dict(hi='#ffffff', light='#ffffff', base='#eaf8ff', shade='#bfe6fa', deep='#8acef0',
                                                 bounce='#a8dcf5'))))
    return out


DRAW = {
    '2601': just_cloud,
    '26c5': sun_behind_cloud,
    '26c8': storm_cloud,
    '1f324': sun_small_cloud,
    '1f325': sun_large_cloud,
    '1f326': sun_rain_cloud,
    '1f327': rain_cloud,
    '1f328': snow_cloud,
    '1f329': lightning_cloud,
    '1f32a': tornado,
    '1f32b': fog,
    '1f32c': wind_face,
    '1f300': cyclone,
    '1f302': closed_umbrella,
    '2602': umbrella,
    '2614': umbrella_rain,
    '26f1': beach_umbrella,
    '26a1': lambda art: bolt(art, 30, 6, 2.0),
    '2744': snowflake,
    '2603': lambda art: snowman(art, True),
    '26c4': lambda art: snowman(art, False),
    '2604': comet,
    '1fa8b': meteor,
    '1f4a7': droplet,
    '1f30a': water_wave,
}
