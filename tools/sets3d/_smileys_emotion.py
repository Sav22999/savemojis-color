"""SavEmojis Color 3D — smileys: the emotion symbols (💋 💯 💢 🫯 💥 💫 💦 💨 🕳️ 💬 👁️‍🗨️ 🗨️ 🗯️ 💭 💤)."""

import math

from sets3d._smileys_kit import *  # noqa: F401,F403
from sets3d._smileys_hands import Hand
from sets3d._faces3d import zee
from sets3d._symbols3d import faceted_star

LIP = dict(hi='#ff9aa6', light='#ff4a62', base='#e0193c', shade='#b80e2e', deep='#7e061c', bounce='#c8183a')
BUBBLE = dict(hi='#ffffff', light='#ffffff', base='#f2f5fa', shade='#cfd8e6', deep='#8e9cb4', bounce='#b4c0d4')
STAR = dict(hi='#fff8c8', light='#ffe45a', base='#ffc81e', shade='#f59f0e', deep='#c87006', bounce='#f0a83a')


def kiss_mark(art):
    """💋 kiss mark: a print of red lipstick lips: full upper lip with its cupid's bow, a rounder lower lip, the soft
    line where they meet."""
    upper = [(8, 66), (24, 50), (44, 40), (56, 42), (64, 48), (72, 42), (84, 40), (104, 50), (120, 66), (96, 66), (64, 70), (32, 66)]
    lower = [(8, 66), (32, 70), (64, 72), (96, 70), (120, 66), (106, 86), (84, 98), (64, 101), (44, 98), (22, 86)]
    out = []
    for pts in (lower, upper):
        out += [path(smooth_d([(x + 1, y + 2.5) for x, y in pts], k=.9), '#6a0414', .25),
                path(smooth_d(pts, k=.9), art.ball(LIP, .4, .3, .85))]
    out += crease(art, [(12, 66), (40, 68.6), (64, 71), (88, 68.6), (116, 66)], 2.4, '#5a0412', .7)
    for x0, x1, y in ((30, 46, 52), (80, 96, 52), (40, 58, 86), (70, 88, 86)):
        out += crease(art, [(x0, y), ((x0 + x1) / 2, y - 2), (x1, y)], 1.4, '#ffb0bc', .55, soft=False)
    out += [spec(art, 46, 84, 14, 5, -8, .6), spec(art, 42, 48, 9, 3.4, -20, .5)]
    return out


def hundred(art):
    """💯 hundred points: a bold red '100' written with a slant, underlined twice."""
    col = ('#ff5a5a', '#c8102a')
    out = []
    g = []
    g += ink(art, [(22, 30), (26, 26), (30, 22), (26, 52), (22, 82)], 15, .85, .0, col, k=4)
    for cx in (58, 96):
        ring = [polar(cx, 52, 1, a) for a in range(-30, 391, 20)]      # past a full turn: no seam
        ring = [(cx + (x - cx) * 15, 52 + (y - 52) * 27) for x, y in ring]
        g += ink(art, ring, 14, 1, 0, col, k=3)
    g += mark('underline', ink(art, [(22, 98), (70, 94), (118, 90)], 11, .7, 0, col) + ink(art, [(30, 114), (72, 110), (114, 106)], 10, .7, 0, col))
    out.append(group(g, 'skewX(-12) translate(10 0)'))
    out.append(spec(art, 30, 34, 4, 9, 10, .5))
    return out


def stroke_pts(pts, t, ends=.3, k=8):
    """The outline of a tapered stroke through pts (thick in the middle, thin at the ends)."""
    curve = smooth_pts(pts, k, closed=False)
    n = len(curve)
    left, right = [], []
    for i, (x, y) in enumerate(curve):
        u = i / (n - 1)
        w = t * (ends + (1 - ends) * math.sin(math.pi * u)) / 2
        a, b = curve[max(i - 1, 0)], curve[min(i + 1, n - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        l = math.hypot(dx, dy) or 1
        left.append((x - dy / l * w, y + dx / l * w))
        right.append((x + dy / l * w, y - dx / l * w))
    return left + right[::-1]


def anger(art):
    """💢 anger symbol: the throbbing-vein mark: four bold red strokes, each bowed like a bracket with its rounded corner
    toward the centre and its arms curving out, a gap between them."""
    out = []
    for i in range(4):
        a = 45 + i * 90
        pts = stroke_pts([polar(64, 64, 57, a - 37), polar(64, 64, 42, a - 22), polar(64, 64, 30, a - 9), polar(64, 64, 26, a),
                          polar(64, 64, 30, a + 9), polar(64, 64, 42, a + 22), polar(64, 64, 57, a + 37)], 14, .25)
        out += mark('vein', [path(poly_d([(x + 1.4, y + 2.4) for x, y in pts]), '#7a0a14', .3), path(poly_d(pts), art.ball(LIP, .4, .3, .9))])
    out.append(spec(art, 40, 40, 6, 3, -45, .5))
    return out


FIST = [(-12, -9), (-7.6, -12.4), (-2.6, -11.6), (1.4, -12.6), (5.6, -11.8), (9.4, -12.6), (13, -9.6), (14.4, -3),
        (13.6, 5), (9, 12), (8, 24), (-8, 24), (-10, 12), (-13.4, 4), (-14, -3)]   # knuckles up, the wrist down


def fist(art, at, rot, s=1.0):
    """A cartoon fist (the knuckles forward, the wrist trailing off behind): one solid, three soft finger grooves."""
    H = Hand(art, FIST, at, rot, s, False, None, light=(.4, .3), r=.8)
    out = H.body()
    for x in (-5, 0, 5):
        out += H.groove([(x - .4, -12.4), (x, -3)], 3, .85, taper=(.1, .5))
    out += H.groove([(-9, 4), (0, 6), (9, 4)], 2.6, .45, taper=(.3, .3))
    out += H.light(-2, -8, 8, 2.6, 0, .5)
    out += H.glass()
    return out


def fight_cloud(art):
    """🫯 fight cloud: a cartoon brawl: a billowing cloud of dust with fists punching out of it, stars of pain popping
    out and motion marks."""
    dust = dict(hi='#ffffff', light='#f6f2ec', base='#e2dcd2', shade='#bfb6a8', deep='#968c7c', bounce='#aca290')
    out = []
    for p, q in (((6, 62), (16, 64)), ((116, 70), (124, 66)), ((44, 118), (40, 124)), ((80, 10), (84, 4))):
        out += ink(art, [p, q], 4, .4, 0, ('#a8a090', '#7a7060'))
    # the brawlers' fists punching out of the dust (their wrists inside the cloud)
    out += fist(art, (24, 34), -50, 1.15) + fist(art, (106, 102), 130, 1.15) + fist(art, (108, 34), 50, 1.0)
    out += puff(art, 62, 72, 44, 32, 8, .16, .4, m=dust)
    out += puff(art, 48, 60, 19, 14, 5, .18, .2, m=dust, gloss=False)
    for x, y, r in ((40, 70, 13), (82, 62, 12), (64, 92, 10)):
        parts, outline = faceted_star(art, x, y, r, r * .45, STAR, 1.2)
        out += parts
    out += sparkle4(art, 62, 22, 7) + sparkle4(art, 18, 100, 6)
    return out


def collision(art):
    """💥 collision: a bang: a jagged burst of fire, red outside, orange, then a hot yellow-white core."""
    def burst(r0, r1, n, rot, jitter):
        pts = []
        for i in range(n * 2):
            r = r0 if i % 2 == 0 else r1
            r *= 1 + jitter * ((i * 37 % 11) / 11 - .5)
            pts.append(polar(64, 63, r, rot + i * 180 / n))
        return pts
    out = []
    for (r0, r1, n, rot, j), stops in (((60, 36, 9, -90, .3), [(0, '#ff8a1a'), (1, '#d41a14')]),
                                       ((46, 27, 9, -80, .3), [(0, '#ffd23a'), (1, '#ff6a14')]),
                                       ((28, 16, 7, -70, .25), [(0, '#ffffff'), (.5, '#fff6b0'), (1, '#ffd23a')])):
        pts = burst(r0, r1, n, rot, j)
        out += mark('burst', [path(smooth_d(pts, k=.25), art.rad(stops, .5, .5, .55))], x=64, y=63)
    out.append(glass(art, burst(60, 36, 9, -90, .3), '#ffb04a', hl=.35, dots=0, edge=.25))
    return out


def dizzy(art):
    """💫 dizzy: a shining star whirling round on a curved trail."""
    out = []
    trail = [polar(58, 70, 40, a) for a in range(60, 330, 15)]
    out += mark('trail', ink(art, [(x, y) for x, y in trail], 11, .1, 0, ('#ffd23a', '#e8900a')))
    parts, outline = faceted_star(art, 90, 36, 34, 15.5, STAR, 3, rot=-80)
    out += mark('star', parts + [glass(art, outline, '#fff27a', hl=.5)], x=90, y=36)
    out += sparkle4(art, 24, 30, 6) + sparkle4(art, 108, 96, 5)
    return out


def drops(art):
    """💦 sweat droplets: three drops of water splashing out, glassy blue."""
    return tear3d(art, 38, 76, 36, -30) + tear3d(art, 90, 42, 27, 25) + tear3d(art, 98, 100, 20, 40)


def dash(art):
    """💨 dashing away: a puff of air left behind by something zooming off, with speed lines."""
    return [group(dash_parts(art), 'translate(64 66) scale(.86) translate(-64 -66)')]


def dash_parts(art):
    out = []
    smoke = dict(hi='#ffffff', light='#f4f8fc', base='#dfe8f2', shade='#b4c4d8', deep='#7e94b0', bounce='#a2b4cc')
    for y, x0, x1, w in ((46, 2, 42, 8), (66, 8, 36, 7), (86, 0, 40, 8)):
        out += mark('speed', ink(art, [(x0, y), (x1, y)], w, .4, 0, ('#9ab4d0', '#5a7a9e')), x=x1, y=y)
    out += puff(art, 78, 66, 44, 30, 6, .2, .5, m=smoke)
    out += puff(art, 113, 54, 15, 12, 4, .2, .2, m=smoke)
    return out


def hole(art):
    """🕳️ hole: a deep round hole in the ground, seen at an angle: the lit far wall, the dark throat, the rim."""
    out = [ellipse(64, 76, 58, 26, art.rad([(0, '#3a2a1a', .4), (.7, '#3a2a1a', .2), (1, '#3a2a1a', 0)])),
           ellipse(64, 72, 52, 22, art.lin([(0, '#7a6a5a'), (1, '#4a3a2c')])),
           ellipse(64, 74, 47, 18.5, art.lin([(0, '#3a2c22'), (.45, '#1a120c'), (1, '#050302')])),
           ellipse(64, 80, 34, 10, art.fade('#000000', .6))]
    out += crease(art, ellipse_pts(64, 72, 50, 21, 16, a0=200, a1=340), 1.6, '#c8b8a4', .5, soft=False)
    return out


BUB = [(64, 14), (98, 18), (118, 40), (118, 64), (104, 84), (78, 94), (58, 95), (38, 108), (22, 118), (30, 102),
       (32, 90), (14, 76), (8, 54), (16, 32), (36, 18)]


def bubble(art, pts=BUB, k=1.0):
    p = smooth_pts(pts, 6)
    return [path(smooth_d([(x + 1.5, y + 3) for x, y in pts], k=k), '#4a5a74', .45),
            path(smooth_d(pts, k=k), art.ball(BUBBLE, .4, .25, .9)),
            glass(art, p, '#ffffff', hl=.5, dots=1, edge=.3)]


def speech(art):
    """💬 speech balloon: a white glossy speech bubble with three dots of 'typing…'."""
    out = bubble(art)
    for x in (39, 63, 87):
        out += mark('dot', [circle(x, 56, 10, art.ball(ramp('#5a6880'), .4, .3, .8))])
    return out


def eye_bubble(art):
    """👁️‍🗨️ eye in speech bubble: a witness: a speech bubble with a big open eye inside."""
    out = bubble(art)
    out += [ellipse(63, 56, 30, 18, art.lin([(0, '#e2d9cc'), (.35, '#fdfbf8'), (1, '#ece6de')])),
            circle(63, 56, 15, art.rad([(0, '#8ad0ff'), (.55, '#2a8ae0'), (1, '#0e4a90')], .45, .5, .55)),
            circle(63, 56, 7, '#0a0e14'), glint(57.5, 50.5, 4), glint(68, 61, 1.8, .8)]
    out.append(path(poly_d(ellipse_pts(63, 56, 30, 18, 40)) + poly_d(ellipse_pts(63, 56, 33, 21, 40)[::-1]), '#3a4656', .8))
    return out


def left_bubble(art):
    """🗨️ left speech bubble: an empty white speech bubble, its tail at the lower left."""
    return bubble(art)


ANGER_B = [(64, 8), (74, 22), (92, 10), (94, 28), (118, 24), (106, 44), (124, 58), (104, 68), (114, 88), (92, 84),
           (96, 108), (106, 124), (80, 100), (64, 112), (54, 94), (34, 104), (36, 84), (12, 86), (24, 66), (4, 52),
           (26, 42), (16, 20), (38, 28), (46, 8)]


def anger_bubble(art):
    """🗯️ right anger bubble: a shouting balloon: a jagged spiky bubble, its tail at the lower right."""
    return bubble(art, ANGER_B, k=.25)


def thought(art):
    """💭 thought balloon: a cloud-shaped bubble with a trail of small puffs leading down to the thinker."""
    out = []
    pts = puff_pts(66, 50, 51, 37, 9, .14, .3)
    out += mark('cloud', [path(poly_d([(x + 1.5, y + 3) for x, y in pts]), '#4a5a74', .45), path(poly_d(pts), art.ball(BUBBLE, .4, .25, .9)),
                          glass(art, pts, '#ffffff', hl=.5, dots=1, edge=.3)])
    for x, y, r in ((30, 98, 9), (16, 116, 5.5)):
        out += mark('bubble', [circle(x + 1, y + 2, r, '#4a5a74', .45), circle(x, y, r, art.ball(BUBBLE, .4, .25, .9))])
    return out


def zzz(art):
    """💤 ZZZ: sleep: three blue Z's floating up, getting smaller."""
    return [zee(art, 6, 62, 52, '#3a5ce8'), zee(art, 62, 28, 34, '#4a6cf0'), zee(art, 100, 6, 22, '#5b7cf0')]


DRAW = {
    '1f48b': kiss_mark, '1f4af': hundred, '1f4a2': anger, '1faef': fight_cloud, '1f4a5': collision, '1f4ab': dizzy,
    '1f4a6': drops, '1f4a8': dash, '1f573': hole, '1f4ac': speech, '1f441-200d-1f5e8': eye_bubble,
    '1f5e8': left_bubble, '1f5ef': anger_bubble, '1f4ad': thought, '1f4a4': zzz,
}
