"""SavEmojis Color 3D (style B) — arts and crafts: theatre masks, a framed picture, the palette, thread, needle, yarn,
knot."""

from sets3d._food_k import *  # noqa: F401,F403
from sets3d._food_veg import rot_pts, scale_pts
from sets3d._food_dishes import METAL
from sets3d._food_events import GOLD_M

WOOD = dict(hi='#ffe0b0', light='#e8b070', base='#c88a48', shade='#a06a30', deep='#5e3a12', bounce='#b47a3a')


# ---------------------------------------------------------------- 🎭 performing arts

def _mask(art, cx, cy, s, m, happy, angle):
    face = [(cx, cy - 34 * s), (cx + 24 * s, cy - 30 * s), (cx + 32 * s, cy - 12 * s), (cx + 28 * s, cy + 14 * s),
            (cx + 14 * s, cy + 34 * s), (cx, cy + 40 * s), (cx - 14 * s, cy + 34 * s), (cx - 28 * s, cy + 14 * s),
            (cx - 32 * s, cy - 12 * s), (cx - 24 * s, cy - 30 * s)]
    face = rot_pts(face, angle, (cx, cy))
    out = [path(sd([(x + 2, y + 3) for x, y in face]), '#1a1a2a', .3)]
    out.append(path(sd(face), art.ball(m, .4, .3, .85)))
    hole = '#1a1424'

    def R(pts):
        return rot_pts(pts, angle, (cx, cy))
    for sx in (-1, 1):
        if happy:
            eye = [(cx + sx * 6 * s, cy - 6 * s), (cx + sx * 13 * s, cy - 14 * s), (cx + sx * 21 * s, cy - 6 * s),
                   (cx + sx * 13 * s, cy - 9 * s)]
        else:
            eye = [(cx + sx * 6 * s, cy - 12 * s), (cx + sx * 13 * s, cy - 5 * s), (cx + sx * 21 * s, cy - 10 * s),
                   (cx + sx * 13 * s, cy - 8 * s)]
        out.append(path(sd(R(eye), .5), hole))
    if happy:
        mouth = [(cx - 15 * s, cy + 12 * s), (cx, cy + 16 * s), (cx + 15 * s, cy + 12 * s), (cx + 8 * s, cy + 26 * s),
                 (cx, cy + 28 * s), (cx - 8 * s, cy + 26 * s)]
    else:
        mouth = [(cx - 14 * s, cy + 26 * s), (cx - 8 * s, cy + 16 * s), (cx, cy + 14 * s), (cx + 8 * s, cy + 16 * s),
                 (cx + 14 * s, cy + 26 * s), (cx, cy + 21 * s)]
    out.append(path(sd(R(mouth), .5), hole))
    out.append(coat(art, face, lighter(m['light'], .3), hl=.5, dots=1, edge=.3))
    return out


def performing_arts(art):
    gold = GOLD_M
    blue = dict(hi='#d8e8ff', light='#8ab4ff', base='#4a7ae8', shade='#2e58c0', deep='#0e2a7a', bounce='#3a68d8')
    out = []
    # one red ribbon tying the masks together: it runs behind both, its ends fluttering out at either side
    rib = [(10, 118), (16, 104), (14, 94), (30, 80), (64, 62), (100, 60), (112, 50), (116, 36), (124, 26)]
    out.append(path(poly_d(strip(rib, 4.6, 4.6)), art.lin([(0, '#ff6a6a'), (.5, '#e8303a'), (1, '#a8141e')], 0, 0, 1, 1)))
    out += line(art, rib[:3], 1.4, '#ffb0b0', .7)
    out += line(art, rib[-3:], 1.4, '#ffb0b0', .7)
    out += _mask(art, 44, 54, 1.05, blue, False, -14)
    out += _mask(art, 84, 72, 1.05, gold, True, 12)
    return out


# ---------------------------------------------------------------- 🖼️ framed picture

def framed_picture(art):
    out = [shadow(art, 64, 120, 54, 4, .25)]
    frame = [(8, 14), (120, 14), (120, 114), (8, 114)]
    out.append(path(poly_d(r1([(x + 2, y + 3) for x, y in frame])), '#3a1a04', .3))
    # the gilded moulding: four bevelled sides lit from the top left
    outer, inner = frame, [(22, 28), (106, 28), (106, 100), (22, 100)]
    sides = [([outer[0], outer[1], inner[1], inner[0]], '#ffe27a'), ([outer[1], outer[2], inner[2], inner[1]], '#d08a14'),
             ([outer[2], outer[3], inner[3], inner[2]], '#a86a08'), ([outer[3], outer[0], inner[0], inner[3]], '#f4b82a')]
    for pts, c in sides:
        out.append(path(poly_d(r1(pts)), c))
    out.append(path(poly_d(r1([(14, 20), (114, 20), (114, 108), (14, 108)])), '#ffffff', 0))
    # the painting: a landscape with sky, hills and a sun
    out.append(path(poly_d(r1(inner)), art.lin([(0, '#7ac8ff'), (1, '#d8f0ff')], 0, 0, 0, 1)))
    out.append(circle(86, 46, 9, '#ffd23a'))
    out.append(path(sd([(22, 80), (44, 62), (64, 74), (82, 60), (106, 76), (106, 100), (22, 100)], .5),
                    art.lin([(0, '#7ad05a'), (1, '#2e8a2a')], 0, 0, 0, 1)))
    out.append(path(sd([(22, 92), (50, 80), (80, 90), (106, 84), (106, 100), (22, 100)], .5), '#3e9a32'))
    out.append(path(poly_d(r1([inner[0], inner[1], (104, 30), (24, 30), (24, 98), inner[3]])), '#3a2004', .25))
    out.append(coat(art, frame, '#fff2a0', poly=True, hl=.3, edge=.25))
    return out


# ---------------------------------------------------------------- 🎨 artist palette

def artist_palette(art):
    out = [shadow(art, 64, 116, 54, 5, .25)]
    pal = [(14, 66), (20, 38), (44, 18), (76, 14), (104, 26), (118, 52), (114, 78), (94, 98), (66, 108), (46, 104), (46, 92),
           (54, 84), (50, 76), (38, 76), (28, 84), (18, 80)]
    out.append(path(sd([(x + 2, y + 3) for x, y in pal], .7), '#3a1a04', .3))
    out.append(path(sd(pal, .7), art.ball(WOOD, .4, .3, .85)))
    out.append(ellipse(70, 62, 10, 8, art.lin([(0, '#3a2008'), (1, '#a06a30')], 0, 0, 1, 1)))
    out.append(ellipse(70, 62, 10, 8, '#ffffff', 0))
    # blobs of paint
    for x, y, c in ((36, 50, '#e8202e'), (52, 32, '#ffc21a'), (76, 28, '#5ad06a'), (98, 40, '#2e64d8'), (104, 64, '#af52de'),
                    (88, 88, '#ff8a1a')):
        blob_ = [polar(x, y, 10.5 + (2 if k % 2 else 0) - (k % 3), k * 45) for k in range(8)]
        out.append(path(sd([(px + 1, py + 2) for px, py in blob_], .7), deeper(c, .4), .4))
        out.append(path(sd(blob_, .7), art.ball(ramp(c) if c != '#ffffff' else dict(hi='#ffffff', light='#ffffff', base='#f2f2ee',
                                                                                   shade='#d0d0c8', deep='#8e8e84',
                                                                                   bounce='#c0c0b8'), .4, .3, .85)))
        out.append(circle(x - 2.4, y - 2.6, 1.8, '#ffffff', .7))
    out.append(coat(art, pal, '#ffe8c0', hl=.3, edge=.25))
    # a brush across it
    out.append(path(poly_d(strip([(30, 122), (66, 70)], 5, 3.4)), art.lin([(0, '#e8302a'), (1, '#8a1010')], 0, 0, 1, 0)))
    out.append(path(poly_d(strip([(66, 70), (74, 58)], 4, 4)), art.tube(METAL, 62, 0, 78, 0, user=True)))
    out.append(path(sd([(72, 60), (76, 54), (82, 46), (80, 56), (76, 62)], .6), '#2e64d8'))
    return out


# ---------------------------------------------------------------- 🧵 thread

def thread(art):
    out = [shadow(art, 64, 122, 40, 5, .3)]
    # a wooden spool with flanges, wound with red thread, the loose end trailing
    for y in (14, 106):
        pass
    out += vbody(art, 64, [(104, 40), (116, 40)], WOOD, e=.22, hl=.3, smooth=False)
    out.append(ellipse(64, 104, 40, 8.8, art.lin([(0, WOOD['light']), (1, WOOD['shade'])], 0, 0, 1, 1)))
    red = dict(hi='#ffb0b0', light='#ff5a5a', base='#e01e2a', shade='#b01020', deep='#6a0610', bounce='#c01826')
    out += vbody(art, 64, [(26, 32), (104, 32)], red, e=.22, hl=.4, smooth=False)
    for k in range(12):
        y = 32 + k * 6
        out.append(path(poly_d(r1(ellipse_pts(64, y, 32, 7, 16, a0=10, a1=170) + ellipse_pts(64, y + 1.6, 31.6, 7, 16, a0=170,
                                                                                             a1=10))), red['deep'], .35))
    out += vbody(art, 64, [(12, 40), (26, 40)], WOOD, e=.22, hl=.35, smooth=False)
    out.append(ellipse(64, 12, 40, 8.8, art.lin([(0, WOOD['hi']), (1, WOOD['base'])], 0, 0, 1, 1)))
    out.append(ellipse(64, 12, 8, 2.2, '#3a2008'))
    out.append(path(poly_d(strip([(96, 70), (110, 86), (104, 104), (118, 118)], 2.6, 2.2)), red['base']))
    return out


# ---------------------------------------------------------------- 🪡 sewing needle

def sewing_needle(art):
    out = [shadow(art, 60, 120, 44, 3, .2)]
    a, b = (14, 120), (100, 16)
    L = math.dist(a, b)
    ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
    nx, ny = -uy, ux
    ang = math.degrees(math.atan2(uy, ux))
    thread = art.lin([(0, '#ff6a5a'), (.5, '#e01e2a'), (1, '#9a0a18')], 0, 0, 1, 1)
    eye = lerp(a, b, .87)
    # the thread behind the needle: the long end looping down
    back = [eye, (eye[0] + 14, eye[1] + 2), (118, 48), (104, 74), (78, 82), (62, 94), (62, 112), (72, 120)]
    out.append(path(poly_d(strip(back, 5, 3.6)), thread))
    # polished steel: sharp point, round shaft, a rounded head with the long eye cut through it
    head = lerp(a, b, 1.0)
    shaft = [a, (head[0] + nx * 5, head[1] + ny * 5)]
    body = [a, lerp(a, b, .25)]
    pts = [(a[0] + ux * 0, a[1])]
    pts = [a]
    for t, w in ((.2, 3.2), (.5, 4.2), (.8, 5), (.95, 5)):
        p = lerp(a, b, t)
        pts.append((p[0] + nx * w, p[1] + ny * w))
    pts += [polar(b[0], b[1], 5, ang + 90 - k * 30) for k in range(7)]
    for t, w in ((.95, 5), (.8, 5), (.5, 4.2), (.2, 3.2)):
        p = lerp(a, b, t)
        pts.append((p[0] - nx * w, p[1] - ny * w))
    out.append(path(poly_d(r1([(x + 1, y + 2) for x, y in pts])), '#2a3040', .25))
    out.append(path(poly_d(r1(pts)), art.lin([(0, '#ffffff'), (.35, '#d4dae2'), (.7, '#7a8494'), (1, '#3a4250')],
                                             a[0] - nx * 5, a[1] - ny * 5, a[0] + nx * 5, a[1] + ny * 5, user=True)))
    out += line(art, [lerp(a, b, .12), lerp(a, b, .8)], 1.8, '#ffffff', .85)
    out.append(ellipse(eye[0], eye[1], 7, 1.9, '#3a4250', rot=ang))
    out.append(ellipse(eye[0] + .3, eye[1] + .3, 6, 1.2, '#ffffff', rot=ang))
    # the thread in front: through the eye and the short tail
    front = [(eye[0] - 14, eye[1] - 4), (eye[0] - 6, eye[1] - 1), eye]
    out.append(path(poly_d(strip([(eye[0] - 18, eye[1] - 10), (eye[0] - 8, eye[1] - 2), eye], 4, 5)), thread))
    out.append(circle(eye[0], eye[1], 2.5, '#c81424'))
    return out


# ---------------------------------------------------------------- 🧶 yarn

def yarn(art):
    m = dict(hi='#d8f0ff', light='#7ac0ff', base='#3a8ae8', shade='#2268c0', deep='#0e3a7a', bounce='#2a78d0')
    cx, cy, R = 60, 62, 48
    out = [shadow(art, 62, 118, 44, 5, .3)]
    out.append(circle(cx, cy, R, art.ball(m, .38, .32, .8)))
    # strands wound in bands at different angles, drawn as curved grooves on the ball
    P = sphere_proj(cx, cy, R, (math.radians(-20), math.radians(25), 0))
    for axis, offs in (((1, 0, 0), (-.5, -.25, 0, .25, .5)), ((.3, 1, .2), (-.45, -.15, .15, .45))):
        L = math.sqrt(sum(c * c for c in axis))
        n = tuple(c / L for c in axis)
        # two vectors orthogonal to n
        t = (0, 0, 1) if abs(n[2]) < .9 else (1, 0, 0)
        u = (n[1] * t[2] - n[2] * t[1], n[2] * t[0] - n[0] * t[2], n[0] * t[1] - n[1] * t[0])
        Lu = math.sqrt(sum(c * c for c in u))
        u = tuple(c / Lu for c in u)
        v = (n[1] * u[2] - n[2] * u[1], n[2] * u[0] - n[0] * u[2], n[0] * u[1] - n[1] * u[0])
        for d in offs:
            r = math.sqrt(1 - d * d)
            pts = [tuple(n[k] * d + r * (u[k] * math.cos(a) + v[k] * math.sin(a)) for k in range(3))
                   for a in [i * 2 * math.pi / 60 for i in range(61)]]
            out += curve_on_ball(P, pts, 2.6, m['deep'])
            out += curve_on_ball(P, [(x * .985, y * .985 + .02, z) for x, y, z in pts], 1.4, m['hi'])
    out.append(ball_shade(art, cx, cy, R, .3))
    from kit3d import glass as g
    out.append(g(art, circle_pts(cx, cy, R, 40), '#c8e4ff', hl=.3, rim=.2, edge=.3, dots=0,
                 element=lambda f: circle(cx, cy, R, f)))
    out.append(path(poly_d(strip([(96, 92), (108, 108), (98, 116), (118, 122)], 3.4, 3)), m['base']))
    # two knitting needles through it
    for a_, b_ in (((20, 24), (100, 104)), ((96, 14), (30, 112))):
        out.append(path(poly_d(strip([a_, b_], 3.4, 3.4)), art.tube(METAL, a_[0], 0, b_[0], 0, user=True)))
        out += sphere(art, a_[0], a_[1], 5, GOLD_M, hl=.5, dots=0, edge=.2)
    return out


# ---------------------------------------------------------------- 🪢 knot

def knot(art):
    m = dict(hi='#fff0cc', light='#f2d08a', base='#d8aa58', shade='#b08436', deep='#5e4212', bounce='#c49a48')
    out = [shadow(art, 64, 110, 54, 4, .22)]
    # a rope tied in an overhand knot (a trefoil opened at the bottom), the strands twisted, crossings over and under
    W = 15
    N = 100
    t0 = math.radians(40)
    pts = []
    for i in range(N + 1):
        t = math.pi + t0 + (2 * math.pi - 2 * t0) * i / N
        x = math.sin(t) + 2 * math.sin(2 * t)
        y = math.cos(t) - 2 * math.cos(2 * t)
        pts.append((64 + 17 * x, 60 - 17 * y))
    # the two ends hang down and out
    s_, e_ = pts[0], pts[-1]
    ks, ke = (1 if s_[0] > 64 else -1), (1 if e_[0] > 64 else -1)
    def ext(p, q, k):
        d = math.dist(p, q)
        tx, ty = (p[0] - q[0]) / d, (p[1] - q[1]) / d
        c = (p[0] + tx * 20, p[1] + ty * 20)
        E = (64 + k * 62, p[1] + 22)
        return [((1 - u) ** 2 * p[0] + 2 * u * (1 - u) * c[0] + u * u * E[0], (1 - u) ** 2 * p[1] + 2 * u * (1 - u) * c[1] + u * u * E[1])
                for u in (.15, .35, .6, 1)]
    pts = ext(s_, pts[3], ks)[::-1] + pts[::3] + ext(e_, pts[-4], ke)
    pts = smooth_pts(pts, 3, closed=False)
    fill = art.lin([(0, m['light']), (.5, m['base']), (1, m['shade'])], 10, 20, 118, 110, user=True)

    def seg(sub, over=False):
        rim_ = sub[3:-3] if over else sub
        o = [path(poly_d(r1(strip_pts(rim_, W + 2.6))), m['deep'], .75), path(poly_d(r1(strip_pts(sub, W))), fill)]
        acc = 0
        for i in range(1, len(sub) - 1):
            acc += math.dist(sub[i - 1], sub[i])
            if acc >= 6.5:
                acc = 0
                (x, y), (x2, y2) = sub[i - 1], sub[i + 1]
                L = math.hypot(x2 - x, y2 - y) or 1
                ux, uy = (x2 - x) / L, (y2 - y) / L
                nx, ny = -uy, ux
                p0 = (sub[i][0] + nx * W * .45 - ux * 2.4, sub[i][1] + ny * W * .45 - uy * 2.4)
                p1 = (sub[i][0] - nx * W * .45 + ux * 2.4, sub[i][1] - ny * W * .45 + uy * 2.4)
                o.append(path(poly_d(r1(strip_pts([p0, p1], 1.4, 1.4))), m['shade'], .7))
        hl = [(x - 1.2, y - 2) for x, y in sub]
        o.append(path(poly_d(r1(strip_pts(hl, 2.2, 2.2))), m['hi'], .45))
        return o
    out += seg(pts)
    # find the crossings and redraw every other passage on top
    n = len(pts)
    events = []
    for i in range(n - 1):
        for j in range(i + 6, n - 1):
            p, q, r, s2 = pts[i], pts[i + 1], pts[j], pts[j + 1]
            d = (q[0] - p[0]) * (s2[1] - r[1]) - (q[1] - p[1]) * (s2[0] - r[0])
            if abs(d) < 1e-9:
                continue
            ta = ((r[0] - p[0]) * (s2[1] - r[1]) - (r[1] - p[1]) * (s2[0] - r[0])) / d
            tb = ((r[0] - p[0]) * (q[1] - p[1]) - (r[1] - p[1]) * (q[0] - p[0])) / d
            if 0 <= ta <= 1 and 0 <= tb <= 1:
                events += [(i, j), (j, i)]
    events.sort()
    for k, (i, j) in enumerate(events):
        if k % 2 == 0:
            out += seg(pts[max(0, i - 9):min(n, i + 10)], True)
    for end, a in ((pts[0], 160), (pts[-1], 20)):
        out.append(ellipse(end[0], end[1], 3, W / 2, art.lin([(0, m['light']), (1, m['shade'])]), rot=a + 90 - 180 * (a > 90)))
    return out


DRAW = {
    '1f3ad': performing_arts,
    '1f5bc': framed_picture,
    '1f3a8': artist_palette,
    '1f9f5': thread,
    '1faa1': sewing_needle,
    '1f9f6': yarn,
    '1faa2': knot,
}
