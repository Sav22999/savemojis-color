"""SavEmojis Color 3D (style B) — the weather: clouds (each ONE soft solid), the sun with clouds (the sample sun),
rain, snow, lightning, tornado, fog, wind, cyclone, umbrellas, snowflake, snowmen, comet, meteor, droplet, wave."""

from sets3d_b._travel_k import *  # noqa: F401,F403

BIG = [(-.31, .12, .19), (-.1, -.12, .25), (.16, -.2, .26), (.35, .06, .18)]


def a_cloud(art, cx, cy, w, h, bumps=BIG, dark=False, tint=None):
    pts = cloud_shape(cx, cy, w, h, bumps)
    return cloud(art, pts, tint or ('#7a879c' if dark else '#b8c8e0'), dark=dark, puffs=cloud_puffs(cx, cy, w, h, bumps))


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
    m = dict(hi='#fffbe0', light='#ffef7a', base='#ffd21e', shade='#f5a50e', deep='#c87806', bounce='#f0a83a')
    out = [path(poly_d([(px + 1.6 * s, py + 2.4 * s) for px, py in pts_r]), art.lin([(0, '#e8900a'), (1, '#b86006')]))]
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
    m = dict(hi='#ffffff', light='#e8f8ff', base='#9fdcff', shade='#5ab4f0', deep='#2f86d0', bounce='#5aaee8')
    out = [path(d, art.rad([(0, m['hi']), (.35, m['light']), (.7, m['base']), (1, m['shade'])], cx, cy, r, user=True))]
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
    out += a_cloud(art, 60, 80, 118, 58, [(-.34, .16, .19), (-.12, -.12, .27), (.17, -.18, .28), (.38, .12, .18)])
    return out


def sun_rain_cloud(art):            # 🌦️
    out = sun_disc(art, 88, 34, 22, ray_len=1.5)
    out += a_cloud(art, 58, 66, 100, 46, tint='#a8b8d0')
    out += rain(art, [(38, 104), (60, 112), (82, 102)], 6.4)
    return out


def rain_cloud(art):                # 🌧️
    out = a_cloud(art, 64, 54, 112, 52, dark=True)
    out += rain(art, [(34, 102), (58, 112), (82, 100), (104, 110)], 6.4)
    return out


def snow_cloud(art):                # 🌨️
    out = a_cloud(art, 64, 54, 112, 52, tint='#b0c0d8')
    for x, y, r in ((34, 102, 9), (64, 112, 10), (96, 100, 9)):
        out += flake(art, x, y, r, branches=False)
    return out


def lightning_cloud(art):           # 🌩️
    out = a_cloud(art, 64, 50, 112, 52, dark=True)
    out += bolt(art, 48, 66, 1.05)
    return out


def storm_cloud(art):               # ⛈️
    out = a_cloud(art, 64, 50, 112, 52, dark=True)
    out += rain(art, [(30, 98), (92, 104), (108, 92)], 6)
    out += bolt(art, 50, 64, 1.0)
    return out


# ---------------------------------------------------------------- tornado, fog, wind, cyclone

def tornado(art):
    """A funnel of whirling air: one bent cone (wide at the top, a thin tail at the ground), lit on the left,
    the turns of the whirl as soft light and shade bands, dust where it touches the ground."""
    out = [ellipse(70, 116, 30, 6, art.fade('#9a8a70', .45)), ellipse(70, 116, 18, 3.6, art.fade('#6a5a40', .35))]
    ys = [12 + i * 13 for i in range(8)]
    centre = [(64 + 10 * math.sin(i * .55) * (i / 7), y) for i, y in enumerate(ys)]
    widths = [54, 46, 38, 30, 23, 16, 10, 5]
    left = [(x - w, y) for (x, y), w in zip(centre, widths)]
    right = [(x + w, y) for (x, y), w in zip(centre, widths)]
    tail = (72, 116)
    outline = smooth_pts([left[0]] + left[1:] + [tail] + right[::-1][:-1] + [right[0]], 4, closed=True)
    m = dict(hi='#f4f6fa', light='#dde2ea', base='#b8c0cc', shade='#8a94a4', deep='#606a7a', bounce='#7a8494')
    out.append(path(poly_d(outline), art.lin([(0, m['light']), (.25, m['hi']), (.55, m['base']), (.9, m['shade']),
                                            (1, m['deep'])], 0, 0, 1, 0)))
    # the top: a soft rim of the whirl
    out.append(ellipse(centre[0][0], ys[0] + 1, widths[0], 7, art.lin([(0, '#ffffff'), (1, '#c8d0dc')])))
    for i in range(1, 7):
        (x, y), w = centre[i], widths[i]
        arc = ellipse_pts(x, y - 2, w * .96, max(2, w * .16), 4, a0=10, a1=170)
        out += crease(art, arc, max(1.4, w * .1), '#5a6474', .35)
        arc2 = ellipse_pts(x, y - 4.5, w * .9, max(2, w * .14), 4, a0=20, a1=150)
        out += crease(art, arc2, max(1.2, w * .08), '#ffffff', .5)
    out.append(glass(art, outline, '#ffffff', hl=.35, dots=0, edge=.2))
    return out


def fog(art):
    """Banks of mist: long soft wavy layers, lit on top, thinning out to nothing at their ends, drifting past each other."""
    out = []
    for x0, x1, y, h, ph in ((18, 116, 30, 15, 0), (6, 96, 52, 15, 1.5), (30, 124, 74, 15, 3), (10, 104, 96, 15, 4.5)):
        top = [(x0 + (x1 - x0) * i / 12, y - h / 2 + 2 * math.sin(i * .9 + ph)) for i in range(13)]
        bot = [(x, yy + h - 1.5 * math.sin(i * .7 + ph)) for i, (x, yy) in enumerate(top)][::-1]
        pts = smooth_pts(top, 3, closed=False) + smooth_pts(bot, 3, closed=False)
        fill = art.lin([(0, '#ffffff'), (.45, '#e8edf3'), (1, '#b4c0d0')], 0, y - h / 2, 0, y + h / 2, user=True)
        out.append(path(poly_d(pts), fill))
        out.append(path(poly_d(pts), art.lin([(0, '#ffffff', 1), (.18, '#ffffff', 0), (.82, '#ffffff', 0), (1, '#ffffff', 1)],
                                             x0, 0, x1, 0, user=True)))
    return out


def wind_face(art):
    """A cloud blowing: closed eyes, a puffed pink cheek, rounded lips at its right edge, and the gust streaming out to
    the right as three ribbons of air, the middle one curling."""
    out = []
    air = art.lin([(0, '#8ccfff'), (.6, '#bfe6ff'), (1, '#e6f6ff')], 76, 0, 126, 0, user=True)
    for pts, w0, w1 in (([(80, 44), (96, 40), (112, 42), (122, 38)], 6, 2), ([(84, 66), (100, 64), (114, 66), (120, 74), (114, 80), (108, 76)], 7, 2.4),
                        ([(80, 88), (98, 92), (112, 90), (122, 94)], 6, 2)):
        out.append(path(poly_d(strip_pts(smooth_pts(pts, 6, closed=False), w0, w1)), air))
    bumps = [(-.34, .12, .2), (-.12, -.14, .27), (.15, -.16, .25), (.34, .1, .2)]
    out += a_cloud(art, 46, 66, 86, 60, bumps)
    out += closed_eye(art, 32, 58, 5.5, 3.2, up=False)
    out += closed_eye(art, 54, 56, 5.5, 3.2, up=False)
    out.append(ellipse(56, 74, 11, 9, art.fade('#ff9aa8', .45)))
    out.append(ellipse(76, 70, 6.5, 6, art.lin([(0, '#c07a8a'), (1, '#7a3a4a')])))
    out.append(ellipse(77, 70, 3.2, 3, '#4a1a2a'))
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
    out += rain(art, [(18, 14), (44, 6), (84, 4), (110, 14), (14, 90), (114, 92)], 5.6)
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
    out = [glow(art, 64, 64, 60, '#bfe8ff', .35)]
    out += flake(art, 64, 64, 54)
    out.append(glass(art, circle_pts(64, 64, 20), '#ffffff', hl=.3, dots=1, edge=0))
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
    """☄️ a glowing icy nucleus at the bottom left and its long tail of gas and dust streaming to the top right."""
    out = []
    for (x1, y1), w, stops in (((124, 2), 54, [(0, '#9fdcff', .9), (.5, '#5ab4f0', .45), (1, '#5ab4f0', 0)]),
                               ((118, 14), 30, [(0, '#ffffff', 1), (.4, '#fff2b0', .7), (1, '#ffd86a', 0)])):
        x0, y0 = 38, 90
        L = math.hypot(x1 - x0, y1 - y0)
        nx, ny = -(y1 - y0) / L, (x1 - x0) / L
        pts = [(x0 + nx * w / 2, y0 + ny * w / 2), ((x0 + x1) / 2 + nx * w * .3, (y0 + y1) / 2 + ny * w * .3), (x1, y1),
               ((x0 + x1) / 2 - nx * w * .3, (y0 + y1) / 2 - ny * w * .3), (x0 - nx * w / 2, y0 - ny * w / 2)]
        out.append(path(smooth_d(pts, k=.6), art.lin(stops, x0, y0, x1, y1, user=True)))
    out.append(glow(art, 36, 92, 34, '#9fdcff', .7))
    out.append(circle(36, 92, 17, art.rad([(0, '#ffffff'), (.5, '#fff6d0'), (.85, '#ffd86a'), (1, '#ffb02a')], .4, .38, .62)))
    out.append(glass(art, circle_pts(36, 92, 17), '#ffffff', element=lambda f: circle(36, 92, 17, f), hl=.5, dots=1))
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
    out += drop(art, 64, 70, 46)
    return out


def water_wave(art):
    """🌊 a breaking wave: the blue wall of water rising to a curl, the hollow under the lip, white foam on the crest."""
    out = []
    body = [(4, 120), (4, 96), (14, 78), (24, 56), (38, 34), (58, 18), (82, 12), (104, 18), (118, 32), (120, 46), (110, 54),
            (98, 50), (92, 40), (82, 36), (72, 42), (68, 56), (76, 72), (96, 84), (124, 92), (124, 120)]
    sp = smooth_pts(body, 6)
    out.append(path(poly_d(sp), art.lin([(0, '#6fd0f5'), (.35, '#2fa4e6'), (.7, '#1a78c8'), (1, '#0f4e98')], 0, 10, 0, 120,
                                        user=True)))
    # the face of the wave: lighter, translucent where it is thin under the curl
    out.append(path(smooth_d([(70, 54), (76, 72), (96, 84), (124, 92), (124, 104), (90, 96), (66, 80), (60, 62)], k=.8),
                    art.lin([(0, '#9fe6ff', .6), (1, '#9fe6ff', 0)], 0, 0, 1, 1)))
    # the hollow under the lip
    out.append(path(smooth_d([(72, 42), (82, 36), (92, 40), (98, 50), (90, 50), (80, 46), (74, 50)], k=.8), '#0a3a78', .45))
    # foam along the crest and the curl tip
    foam = [(20, 62), (30, 44), (46, 28), (64, 18), (84, 14), (104, 20), (116, 32), (119, 44), (112, 50), (108, 40), (98, 30),
            (84, 26), (66, 30), (50, 40), (36, 56), (26, 72)]
    out.append(path(smooth_d(foam, k=.8), art.lin([(0, '#ffffff'), (.7, '#eaf8ff'), (1, '#bfe6fa')], 0, 0, 1, 1)))
    out.append(glass(art, sp, '#bff0ff', hl=.45, dots=1, edge=.3))
    for x, y, r in ((114, 54, 3), (106, 60, 2.2), (120, 60, 1.8)):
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
