"""SavEmojis Color 3D (style B) — objects: musical instruments (🎷 🎺 🪊 🪗 🎸 🎹 🎻 🪕 🥁 🪘 🪇 🪈 🪉).

Brass is one bent tube (`pipe`), wood bodies are one silhouette with one volume and a glossy varnish; necks and
strings are drawn in the instrument's own frame and the whole is turned."""

from sets3d._objects_k import *  # noqa: F401,F403
from sets3d._objects_sound import cone

VARNISH = dict(hi='#ffd9a0', light='#f0a050', base='#d07428', shade='#a24e14', deep='#6a2c08', bounce='#b25a1a')
RED_VARNISH = dict(hi='#ffb890', light='#d8643a', base='#b0401c', shade='#84280e', deep='#521404', bounce='#94321a')
EBONY = dict(hi='#6a5a50', light='#3a302a', base='#24201c', shade='#16120e', deep='#080605', bounce='#1e1a16')


def _strings(xs, y0, y1, op=.75, w=.9):
    return [rect(x - w / 2, y0, w, y1 - y0, 0, '#fff6dc', op) for x in xs]


def saxophone(art):
    out = [shadow(art, 70, 118, 34, 4, .22)]
    # one brass body: the neck from the mouthpiece, the conical tube down, the U-bend, the bell rising and flaring
    out += pipe(art, [(36, 14), (46, 14), (54, 22)], 5, BRASS)
    out.append(path(capsule_d((26, 14), (37, 14), 3.4, 2.6), side_gradient(art, BLACK, (26, 14), (37, 14), 3.4)))
    body = [(54, 22), (56, 50), (58, 80), (62, 98), (72, 108), (86, 104), (92, 92)]
    out += pipe(art, body, 10, BRASS, w1=20, hi=.55)
    out += cone(art, (92, 92), 10, (102, 58), 22, BRASS, k=.32, inner=art.rad([(0, '#6a4208'), (1, '#e8b84a')], .5, .5, .6))
    # pearl keys along the body
    for x, y, r in ((55, 38, 3.4), (56.4, 50, 3.8), (57.6, 62, 4), (59, 74, 4.2), (61, 86, 4.2)):
        out.append(circle(x + 4, y, r, art.ball(M('#f6ece0'), .35, .3, .8)))
        out.append(circle(x + 4, y + .6, r + 1.2, '#7a5210', .3))
    return out


def trumpet(art):
    out = [shadow(art, 64, 104, 54, 5, .22)]
    # the lower loop of tubing, the lead pipe from the mouthpiece, the three valves and the flaring bell
    out += pipe(art, [(80, 54), (88, 64), (82, 78), (40, 78), (30, 66), (38, 58)], 6, BRASS)
    out += pipe(art, [(14, 54), (86, 54)], 6, BRASS, smooth=False)
    out.append(path(capsule_d((4, 54), (16, 54), 3.4, 2.4), side_gradient(art, CHROME, (4, 54), (16, 54), 3.4)))
    out += cone(art, (84, 54), 5, (118, 54), 24, BRASS, k=.3, inner=art.rad([(0, '#6a4208'), (1, '#e8b84a')], .5, .5, .6))
    for x in (46, 57, 68):
        out += cylinder(art, x, 44, 80, 4.6, 1.6, BRASS, coat=False)
        out += cylinder(art, x, 36, 44, 2, .8, CHROME, coat=False)
        out.append(ellipse(x, 35, 5.4, 2.4, art.ball(M('#f6ece0'))))
    return out


def trombone(art):
    out = [shadow(art, 64, 104, 56, 5, .22)]
    # the long slide (two parallel tubes joined by a crook), the bell section above with its braces, the bell
    # (as played: the bell and the slide both point forward, to the right; the slide's crook is at the front
    # under the bell, the bell section bends back behind, and the mouthpiece is at the back, facing the player)
    out += pipe(art, [(22, 74), (100, 74), (108, 80), (100, 86), (22, 86)], 5, BRASS)
    out += pipe(art, [(96, 50), (38, 50), (30, 57), (37, 63.5), (43, 68), (44, 74)], 5, BRASS)
    out.append(bar(art, (82, 50), (82, 74), 3, BRASS))
    out += cone(art, (94, 50), 4, (122, 40), 22, BRASS, k=.3, inner=art.rad([(0, '#6a4208'), (1, '#e8b84a')], .5, .5, .6))
    out.append(path(capsule_d((10, 86), (23, 86), 3.4, 2.2), side_gradient(art, CHROME, (10, 86), (23, 86), 3.4)))
    out.append(rect(54, 72, 6, 16, 2, art.tube(CHROME, 54, 0, 60, 0, user=True)))
    return out


def accordion(art):
    out = [shadow(art, 64, 118, 58, 5, .25)]
    # the bellows open in a gentle fan: six pleats, each a lit face and a shaded face, edged with the
    # white binding at top and bottom; the two red end boxes, piano keys on the left, buttons on the right
    n = 6
    xl, xr = 34, 94
    for i in range(n):
        x0, x1 = xl + i * (xr - xl) / n, xl + (i + 1) * (xr - xl) / n
        xm = (x0 + x1) / 2
        dy = 4 * math.sin(math.pi * (i + .5) / n)
        t0, b0 = 24 - dy, 108 + dy
        out.append(path(poly_d([(x0, t0 + 2), (xm, t0 - 1), (xm, b0 + 1), (x0, b0 - 2)]), lg(art, [(0, '#6a707c'), (1, '#4a505a')], (x0, 0), (xm, 0))))
        out.append(path(poly_d([(xm, t0 - 1), (x1, t0 + 2), (x1, b0 - 2), (xm, b0 + 1)]), lg(art, [(0, '#2a2e35'), (1, '#1a1d22')], (xm, 0), (x1, 0))))
        out.append(path(poly_d([(x0, t0 + 2), (xm, t0 - 1), (x1, t0 + 2), (x1, t0 + 6), (xm, t0 + 3), (x0, t0 + 6)]), '#f2ede4'))
        out.append(path(poly_d([(x0, b0 - 2), (xm, b0 + 1), (x1, b0 - 2), (x1, b0 - 6), (xm, b0 - 3), (x0, b0 - 6)]), '#d8d2c6'))
        out.append(rect(xm - .6, t0 + 3, 1.2, b0 - t0 - 6, 0, '#ffffff', .25))
    red = M('#e8303a', '#ffb0b0')
    out += slab(art, rrect_pts(6, 18, 30, 96, 7), (2, 4), red, hl=.4, dots=1)
    out += slab(art, rrect_pts(92, 18, 30, 96, 7), (2, 4), red, hl=.4, dots=1)
    out.append(rect(12, 26, 19, 80, 3, '#1a1d22'))
    for k in range(7):
        out.append(rect(13, 27.5 + k * 11, 17, 10, 1.6, lg(art, [(0, '#ffffff'), (1, '#d8dce2')], (13, 0), (30, 0))))
    for k in range(6):
        out.append(rect(21, 34 + k * 11, 9, 6, 1.2, '#1a1d22'))
    for r in range(4):
        for c in range(2):
            x, y = 102 + c * 10, 34 + r * 18 + c * 9
            out.append(circle(x, y + .8, 3.8, '#5a0810', .35))
            out.append(circle(x, y, 3.6, art.ball(M('#f6ece0'))))
    return out


def guitar(art):
    # built standing (neck up, centre x=0), then turned 40° to the right
    body = [(0, -26), (14, -28), (22, -16), (20, 0), (18, 10), (30, 24), (32, 44), (22, 60), (0, 66), (-22, 60), (-32, 44),
            (-30, 24), (-18, 10), (-20, 0), (-22, -16), (-14, -28)]
    p = [shadow(art, 60, 118, 40, 4, .22)]
    g = []
    g.append(path(smooth_d([(x + 2, y + 3) for x, y in body]), deeper(VARNISH['deep'], .2)))
    g += solid(art, body, VARNISH, hl=.45, dots=1, lc=(.3, .35), r=.85)
    g.append(path(smooth_d([(x * .92, y * .92 + 1.5) for x, y in body]), '#ffffff', 0))
    g.append(circle(0, 6, 10, '#2a1408'))
    g.append(path(ring_d_(0, 6, 12.5, 10), '#3a1a08', .55))
    g.append(rect(-11, 40, 22, 6, 2, lg(art, [(0, '#4a2a14'), (1, '#1e0e04')], (0, 40), (0, 46))))
    # the neck with frets, the headstock with its pegs
    g.append(rect(-5, -104, 10, 86, 2, art.tube(EBONY, -5, 0, 5, 0, user=True)))
    for k in range(7):
        g.append(rect(-5, -94 + k * 11, 10, 1.2, 0, '#c8ccd2', .8))
    g.append(path(smooth_d([(-8, -100), (8, -100), (9, -122), (0, -126), (-9, -122)], k=.4), art.tube(DWOOD, -9, 0, 9, 0, user=True)))
    for y in (-106, -114, -121):
        for s in (-1, 1):
            g.append(circle(s * 11, y, 2.6, art.ball(CHROME)))
    g += _strings((-2.6, -.9, .9, 2.6), -100, 43)
    p.append(group(g, 'translate(53 77) rotate(40) scale(.7)'))
    return p


def ring_d_(cx, cy, ro, ri):
    return (f'M{num(cx + ro)} {num(cy)}A{num(ro)} {num(ro)} 0 1 1 {num(cx - ro)} {num(cy)}A{num(ro)} {num(ro)} 0 1 1 {num(cx + ro)} {num(cy)}Z'
            f'M{num(cx + ri)} {num(cy)}A{num(ri)} {num(ri)} 0 1 0 {num(cx - ri)} {num(cy)}A{num(ri)} {num(ri)} 0 1 0 {num(cx + ri)} {num(cy)}Z')


def musical_keyboard(art):
    out = [shadow(art, 64, 112, 60, 5, .25)]
    # the case seen from the front and a little above: the keys on a slanted plane, black keys at the back
    case = [(4, 52), (124, 52), (124, 104), (4, 104)]
    out += slab(art, rrect_pts(4, 34, 120, 70, 8), (2, 5), M('#d8303a', '#ffa8a8'), hl=.35, dots=1)
    out.append(rect(10, 40, 108, 10, 3, '#2a2e35'))
    for k, col in enumerate(('#4cd05a', '#ffc21e', '#3aa6f0')):
        out.append(circle(98 + k * 7, 45, 2.2, col))
    out.append(rect(14, 43, 30, 4, 1.5, '#7ac8ff', .8))
    n = 14
    x0, x1, yb, yf = 10, 118, 54, 98
    w = (x1 - x0) / n
    for i in range(n):
        out.append(path(poly_d(rrect_pts(x0 + i * w + .5, yb, w - 1, yf - yb, 1.4, 3)),
                        lg(art, [(0, '#ffffff'), (.8, '#f2f4f6'), (1, '#c8ccd4')], (0, yb), (0, yf))))
    for i in range(n - 1):
        if i % 7 in (2, 6):
            continue
        x = x0 + (i + 1) * w
        out.append(rect(x - 2.9 + 1, yb + 1.5, 5.8, 27, 1, '#000000', .25))
        out.append(rect(x - 2.9, yb, 5.8, 26, 1.2, lg(art, [(0, '#5a606a'), (.2, '#2a2e35'), (1, '#0c0d10')], (x - 3, 0), (x + 3, 0))))
    out.append(glass(art, [(10, 54), (118, 54), (118, 98), (10, 98)], '#ffffff', hl=.25, dots=0, edge=0))
    return out


def violin(art):
    # built standing (centre x=0), turned -36° (scroll to the upper left); a full, wide body with deep waists,
    # dark f-holes and fingerboard, three visible strings; the bow lies across below it
    body = [(0, -32), (14, -34), (24, -26), (25, -10), (16, 0), (15, 10), (28, 22), (31, 42), (20, 58), (0, 62),
            (-20, 58), (-31, 42), (-28, 22), (-15, 10), (-16, 0), (-25, -10), (-24, -26), (-14, -34)]
    p = [shadow(art, 66, 118, 40, 4, .22)]
    g = [path(smooth_d([(x + 2, y + 3) for x, y in body]), '#3a1404')]
    g += solid(art, body, RED_VARNISH, hl=.45, dots=1, lc=(.35, .3), r=.85)
    for s_ in (-1, 1):
        g.append(path(smooth_d([(s_ * 10, 6), (s_ * 14, 10), (s_ * 12.4, 28), (s_ * 16, 36), (s_ * 10.6, 33), (s_ * 7.6, 20), (s_ * 9, 9)], k=.6), '#1e0a02'))
        g.append(circle(s_ * 11.4, 6, 2.6, '#1e0a02'))
        g.append(circle(s_ * 13.6, 35.4, 2.6, '#1e0a02'))
    g.append(rect(-9, 32, 18, 4, 1.5, '#f0dcb0'))
    g.append(path(smooth_d([(-7, 42), (7, 42), (5, 60), (-5, 60)], k=.4), art.tube(EBONY, -7, 0, 7, 0, user=True)))
    g.append(path(smooth_d([(-5.5, -78), (5.5, -78), (7, 22), (-7, 22)], k=.2), art.tube(EBONY, -7, 0, 7, 0, user=True)))
    g.append(path(smooth_d([(-5, -78), (5, -78), (6, -92), (2, -102), (-5, -100), (-7, -90)], k=.7), art.tube(RED_VARNISH, -7, 0, 7, 0, user=True)))
    g.append(circle(-1, -98, 5, art.ball(RED_VARNISH)))
    for y in (-82, -90):
        for s_ in (-1, 1):
            g.append(rect(s_ * 5 - (5 if s_ < 0 else 0), y - 1.6, 5, 3.2, 1.4, '#2a1408'))
    g += _strings((-2.6, 0, 2.6), -78, 34, .8, 1.3)
    p.append(group(g, 'translate(70 74) rotate(-36) scale(.78)'))
    a, b = (14, 110), (112, 52)
    p.append(path(poly_d(strip_pts([(a[0] + 3, a[1] + 3), (b[0] + 3, b[1] + 3)], 3)), '#f6efe0'))
    p.append(bar(art, a, b, 4.6, DWOOD))
    p.append(rect(10, 106, 10, 8, 2, '#1e1a16', rot=(-31, 15, 110)))
    return p


def banjo(art):
    p = [shadow(art, 58, 118, 40, 4, .22)]
    g = []
    # a big round pot (chrome rim, a few brackets, pale drum head with the bridge), the long dark neck with
    # three visible strings and a small headstock
    g.append(rect(-6, -92, 12, 100, 2.5, art.tube(DWOOD, -6, 0, 6, 0, user=True)))
    g.append(circle(2, 33, 36, '#3a3f48', .35))
    g += [path(ring_d_(0, 30, 36, 29), art.lin([(0, '#ffffff'), (.4, '#c9ced6'), (1, '#5e6672')], 0, 0, 1, 1))]
    g.append(circle(0, 30, 29, art.ball(M('#f6eedc'), .38, .32, .8)))
    for k in range(10):
        x, y = polar(0, 30, 32.5, k * 36 + 18)
        g.append(circle(x, y, 2.4, art.ball(CHROME)))
    g.append(rect(-11, 34, 22, 4, 1.5, '#7a4a20'))
    g.append(path(smooth_d([(-7, 48), (7, 48), (4, 62), (-4, 62)], k=.4), art.tube(CHROME, -7, 0, 7, 0, user=True)))
    for k in range(5):
        g.append(rect(-6, -82 + k * 13, 12, 1.6, 0, '#c8ccd2', .85))
    g.append(path(smooth_d([(-8, -90), (8, -90), (10, -108), (0, -114), (-10, -108)], k=.4), art.tube(DWOOD, -10, 0, 10, 0, user=True)))
    for y in (-97, -107):
        for s_ in (-1, 1):
            g.append(circle(s_ * 12, y, 3.2, art.ball(CHROME)))
    g += _strings((-2.8, 0, 2.8), -90, 50, .85, 1.3)
    g.append(glass(art, circle_pts(0, 30, 36), '#ffffff', element=lambda f: circle(0, 30, 36, f), hl=.35, dots=1, edge=0))
    p.append(group(g, 'translate(58 76) rotate(36) scale(.74)'))
    return p


def drum(art):
    out = [shadow(art, 64, 118, 52, 6, .25)]
    red = M('#e8303a', '#ffb0b0')
    cx, top, bot, rx, ry = 64, 56, 102, 50, 14
    out += cylinder(art, cx, top, bot, rx, ry, red, top=False, hl=.4, dots=1)
    # the gold tension cords zig-zagging round the shell, the white rims, the head
    pts = []
    for i in range(9):
        a = 180 - i * 22.5
        x = cx + rx * math.cos(math.radians(a))
        yo = ry * math.sin(math.radians(a))
        pts.append((x, (top + 6 if i % 2 == 0 else bot - 6) + yo))
    out.append(path(poly_d(strip_pts(pts, 3)), '#ffd23a'))
    out.append(path(poly_d(strip_pts([(x, y + 1.2) for x, y in pts], 1)), '#b07a10', .6))
    out += ring_pipe(art, cx, bot - 1, rx, ry, 6, WHITEP, a0=0, a1=180)
    out.append(ellipse(cx, top, rx + 1, ry + 1.5, lg(art, [(0, '#ffffff'), (1, '#9aa3b0')], (cx, top - ry), (cx, top + ry))))
    out.append(ellipse(cx, top - .5, rx - 3, ry - 2.4, art.rad([(0, '#ffffff'), (.7, '#f4efe4'), (1, '#d8d0c0')], .45, .4, .6)))
    # two sticks crossing above
    for a, b in (((30, 14), (76, 50)), ((98, 14), (52, 50))):
        out.append(path(capsule_d(a, b, 3.4, 2.6), side_gradient(art, WOOD, a, b, 3.4)))
        out.append(circle(a[0], a[1], 4.4, art.ball(WOOD)))
    return out


def long_drum(art):
    out = [shadow(art, 64, 120, 30, 5, .25)]
    wood = M('#b8743a', '#f0c890')
    # a goblet drum: the wide shell narrowing to the waist and the flared foot, the skin head laced with cords
    shell = [(32, 26), (96, 26), (92, 54), (78, 76), (76, 92), (86, 116), (42, 116), (52, 92), (50, 76), (36, 54)]
    out += solid(art, shell, wood, hl=.4, dots=1, lc=(.36, .3), r=.85, k=.6)
    for k in range(6):
        x0 = 36 + k * 11.2
        x1 = 52 + k * 5
        out.append(path(poly_d(strip_pts([(x0, 30), (x1, 76)], 1.6)), '#f6e8d0', .9))
    out.append(path(smooth_d([(48, 72), (64, 76), (80, 72), (79, 80), (64, 84), (49, 80)], k=.5), lg(art, [(0, '#ff6a5a'), (1, '#a8141e')], (0, 72), (0, 84))))
    out.append(path(smooth_d([(44, 104), (64, 108), (84, 104), (86, 112), (64, 116), (42, 112)], k=.5), '#ffd23a', .9))
    out += ring_pipe(art, 64, 26, 33, 8, 4.5, M('#e8d0a0'))
    out.append(ellipse(64, 26, 31, 7, art.rad([(0, '#fffaf0'), (.7, '#f2e2c4'), (1, '#c8aa80')], .45, .4, .6)))
    return out


def maracas(art):
    out = [shadow(art, 64, 118, 40, 4, .22)]
    for (h0, h1, c, col, dot) in (((84, 112), (70, 58), (60, 40), '#2fb04a', '#ffffff'), ((40, 114), (54, 60), (66, 42), '#e8303a', '#ffd23a')):
        out.append(path(capsule_d(h0, h1, 4.4, 3.4), side_gradient(art, WOOD, h0, h1, 4.4)))
    for (cx, cy, col, rot, mk) in ((86, 40, '#2fb04a', 20, 'stripe'), (42, 44, '#e8303a', -20, 'dot')):
        pts = tf([(cx, cy - 26), (cx + 18, cy - 18), (cx + 22, cy), (cx + 14, cy + 18), (cx + 4, cy + 24), (cx - 4, cy + 24),
                  (cx - 14, cy + 18), (cx - 22, cy), (cx - 18, cy - 18)], rot=rot, c=(cx, cy))
        out += solid(art, pts, M(col), hl=.45, dots=1, lc=(.36, .3), r=.85)
        if mk == 'dot':
            for x, y in ((36, 34), (48, 30), (44, 46), (32, 50), (54, 44)):
                out.append(circle(x, y, 2.6, '#ffd23a'))
        else:
            for k in range(3):
                sp = tf([(cx - 21, cy - 8 + k * 10), (cx, cy - 6 + k * 10), (cx + 21, cy - 8 + k * 10)], rot=rot, c=(cx, cy))
                out.append(path(poly_d(strip_pts(smooth_pts(sp, 6, closed=False), 3)), '#ffffff', .85))
    return out


def flute(art):
    out = [shadow(art, 64, 118, 44, 4, .2)]
    a, b = (16, 110), (112, 18)
    bamboo = M('#c8904a', '#f6d8a0')
    out.append(path(capsule_d((a[0] + 2, a[1] + 3), (b[0] + 2, b[1] + 3), 8), '#3a2008', .2))
    out.append(path(capsule_d(a, b, 8), side_gradient(art, bamboo, a, b, 8)))
    # the bamboo nodes (light bands) and the finger holes (dark, with a soft rim)
    for t in (.12, .45, .9):
        p = lerp(a, b, t)
        out.append(path(poly_d(strip_pts([lerp(a, b, t - .006), lerp(a, b, t + .006)], 15.6)), '#8a5a20', .5))
    for t in (.24, .32, .4, .54, .62, .7, .83):
        x, y = lerp(a, b, t)
        out.append(ellipse(x - 1, y - 1, 3.2, 2.4, '#3a1e08', rot=-44))
    return out


def harp(art):
    out = [shadow(art, 64, 120, 40, 4, .22)]
    gold = GOLD
    # the strings between the curved neck and the slanted soundbox
    neck = [(26, 24), (44, 14), (64, 22), (84, 30), (104, 22), (110, 30)]
    nc = smooth_pts(neck, 10, closed=False)
    for k in range(9):
        x = 34 + k * 8.5
        ytop = min((y for xx, y in nc if abs(xx - x) < 3), default=24) + 3
        t = (x - 30) / 80
        ybot = 112 - t * 80
        out.append(rect(x - .6, ytop, 1.2, ybot - ytop, 0, '#fff2d0' if k % 3 else '#e8303a', .9))
    # the soundbox (a wide tapering slab), the neck and the carved pillar
    box = [(28, 116), (36, 108), (108, 30), (116, 30), (118, 40), (46, 118)]
    out += solid(art, box, gold, hl=.4, dots=1, k=.5)
    out += pipe(art, neck, 8, gold)
    out += pipe(art, [(24, 20), (22, 60), (24, 100), (24, 116)], 8, gold, w1=10)
    out.append(ellipse(26, 116, 10, 4, art.ball(gold)))
    out.append(circle(26, 20, 6, art.ball(gold)))
    return out


DRAW = {
    '1f3b7': saxophone, '1f3ba': trumpet, '1fa8a': fitted(trombone, 'translate(64 64) scale(.88) translate(-64 -64)'), '1fa97': accordion, '1f3b8': guitar,
    '1f3b9': musical_keyboard, '1f3bb': violin, '1fa95': banjo, '1f941': drum, '1fa98': long_drum, '1fa87': maracas,
    '1fa88': flute, '1fa89': harp,
}
