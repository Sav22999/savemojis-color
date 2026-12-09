"""SavEmojis Color 3D (style B) — sport: the balls with their real patterns (the seams projected on the sphere), the
equipment in its real materials."""

from sets3d._food_k import *  # noqa: F401,F403
from sets3d._food_veg import rot_pts, scale_pts
from sets3d._food_dishes import METAL
from sets3d._food_dishware import steel_fill
from sets3d._food_events import GOLD_M, RED_M

WOOD_L = dict(hi='#fff4d8', light='#f6dcaa', base='#e6c080', shade='#c49a58', deep='#8a6630', bounce='#d4ac6a')


def tennis_curve(t, b=.28):
    """The seam of a tennis ball or a baseball: a closed curve on the unit sphere (t in 0..1)."""
    a = 1 - b
    th = t * 2 * math.pi
    x = a * math.cos(th) + b * math.cos(3 * th)
    y = a * math.sin(th) - b * math.sin(3 * th)
    z = 2 * math.sqrt(a * b) * math.sin(2 * th)
    L = math.sqrt(x * x + y * y + z * z)
    return x / L, y / L, z / L


def seam_points(P, f, n=120):
    """The visible runs of a curve on the ball: lists of (screen point, depth, 3D point)."""
    runs, cur = [], []
    for i in range(n + 1):
        v = f(i / n)
        s, z = P(v)
        if z > .03:
            cur.append((s, z, v))
        elif cur:
            runs.append(cur)
            cur = []
    if cur:
        runs.append(cur)
    if len(runs) > 1 and runs[0] and runs[-1] and math.dist(runs[0][0][0], runs[-1][-1][0]) < 3:
        runs[0] = runs[-1] + runs[0]
        runs.pop()
    return runs


def ball_base(art, cx, cy, R, m, shadow_y=None):
    out = []
    if shadow_y:
        out.append(shadow(art, cx + 2, shadow_y, R * .8, 5, .3))
    out.append(circle(cx, cy, R, art.ball(m, .38, .32, .75)))
    return out


def ball_finish(art, cx, cy, R, tint, hl=.5, dots=1, terminator=.35):
    from kit3d import glass as g
    return [ball_shade(art, cx, cy, R, terminator),
            g(art, circle_pts(cx, cy, R, 40), tint, hl=hl, rim=.2, edge=.35, dots=dots, element=lambda f: circle(cx, cy, R, f))]


def stitched_seam(art, P, f, w, color, stitch=None, n=140, ticks=26):
    """A seam (a band) with V stitches across it on both sides, like a baseball's. Every piece is clipped to the ball's
    outline, so nothing runs past its edge."""
    out = []
    (cx, cy), _ = P((0, 0, 0))
    R = math.sqrt(sum((P(e)[0][0] - cx) ** 2 + (P(e)[0][1] - cy) ** 2 for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))) / 2)
    disc = circle_pts(cx, cy, R - .6, 64)

    def inside_ball(poly):
        q = clip(poly, disc)
        return r1(q) if len(q) > 2 else None
    for run in seam_points(P, f, n):
        pts = [s for s, _, _ in run]
        if len(pts) < 2:
            continue
        zs = [z for _, z, _ in run]
        left, right = [], []
        for i, (x, y) in enumerate(pts):
            a, b = pts[max(i - 1, 0)], pts[min(i + 1, len(pts) - 1)]
            dx, dy = b[0] - a[0], b[1] - a[1]
            L = math.hypot(dx, dy) or 1
            ww = w * (.35 + .65 * min(1, zs[i] * 1.5)) / 2
            left.append((x - dy / L * ww, y + dx / L * ww))
            right.append((x + dy / L * ww, y - dx / L * ww))
        q = inside_ball(left + right[::-1])
        if q:
            out.append(path(poly_d(q), color))
        if stitch:
            step = max(1, len(pts) // max(1, int(ticks * len(pts) / n)))
            for i in range(1, len(pts) - 1, max(2, int(n / ticks / 1.0))):
                (x, y), z = pts[i], zs[i]
                a, b = pts[i - 1], pts[i + 1]
                dx, dy = b[0] - a[0], b[1] - a[1]
                L = math.hypot(dx, dy) or 1
                ux, uy = dx / L, dy / L
                k = 4.2 * (.35 + .65 * min(1, z * 1.5))
                for sgn in (-1, 1):
                    p0 = (x - uy * sgn * w * .3, y + ux * sgn * w * .3)
                    p1 = (x - uy * sgn * (w * .3 + k) - ux * k * .6, y + ux * sgn * (w * .3 + k) - uy * k * .6)
                    q = inside_ball(strip_pts([p0, p1], 2 * (.4 + .6 * z), 1.6 * (.4 + .6 * z)))
                    if q:
                        out.append(path(poly_d(q), stitch))
    return out


# ---------------------------------------------------------------- ⚾ baseball

def baseball(art):
    cx, cy, R = 64, 62, 54
    leather = dict(hi='#ffffff', light='#ffffff', base='#f6f2ea', shade='#d8d0c2', deep='#9a9282', bounce='#c8c0b0')
    out = ball_base(art, cx, cy, R, leather, 120)
    P = sphere_proj(cx, cy, R, (math.radians(2), math.radians(0), math.radians(118)))
    out += stitched_seam(art, P, tennis_curve, 2.6, '#e06a60', stitch='#c8101e', ticks=30)
    out += ball_finish(art, cx, cy, R, '#ffffff', hl=.45, dots=0, terminator=.3)
    return out


# ---------------------------------------------------------------- 🥎 softball

def softball(art):
    cx, cy, R = 64, 62, 54
    optic = dict(hi='#fbffd0', light='#f2fa7a', base='#e2ee3a', shade='#c0cc22', deep='#7e8a0c', bounce='#ccd82a')
    out = ball_base(art, cx, cy, R, optic, 120)
    P = sphere_proj(cx, cy, R, (math.radians(-2), math.radians(0), math.radians(28)))
    out += stitched_seam(art, P, tennis_curve, 3, '#d8202e', stitch='#a00a18', ticks=24)
    out += ball_finish(art, cx, cy, R, '#f8ffa0', hl=.45, dots=0, terminator=.3)
    return out


# ---------------------------------------------------------------- 🎾 tennis

def tennis(art):
    cx, cy, R = 64, 62, 52
    felt = dict(hi='#f0ffc0', light='#d8f05a', base='#c2e02a', shade='#9cbc18', deep='#5e7a08', bounce='#a8c820')
    out = ball_base(art, cx, cy, R, felt, 118)
    P = sphere_proj(cx, cy, R, (math.radians(-20), math.radians(20), math.radians(40)))
    out += stitched_seam(art, P, lambda t: tennis_curve(t, .32), 7, '#ffffff')
    for i in range(18):
        a, d = i * 47, ((i * 31) % 10) / 10
        x, y = cx + math.cos(math.radians(a)) * R * .8 * d, cy + math.sin(math.radians(a)) * R * .8 * d
        out.append(circle(x, y, 1.2, '#eaff9a', .5))
    out += ball_finish(art, cx, cy, R, '#e8ffa0', hl=.3, dots=0, terminator=.3)
    return out


# ---------------------------------------------------------------- 🏀 basketball

def basketball(art):
    cx, cy, R = 64, 62, 54
    m = dict(hi='#ffd0a0', light='#ff9a4a', base='#f2741e', shade='#cc5410', deep='#863006', bounce='#d8601a')
    out = ball_base(art, cx, cy, R, m, 120)
    for i in range(40):
        a, d = i * 137.5, ((i * 37) % 100) / 100
        x, y = cx + math.cos(math.radians(a)) * R * .9 * d ** .5, cy + math.sin(math.radians(a)) * R * .9 * d ** .5
        out.append(circle(x, y, 1, '#a84408', .35))
    P = sphere_proj(cx, cy, R, (math.radians(-18), math.radians(-24), math.radians(12)))
    ink = '#2a1408'
    out += stitched_seam(art, P, lambda t: (math.sin(t * 2 * math.pi), 0, math.cos(t * 2 * math.pi)), 4.4, ink)
    out += stitched_seam(art, P, lambda t: (0, math.sin(t * 2 * math.pi), math.cos(t * 2 * math.pi)), 4.4, ink)
    for s in (-1, 1):
        k = .72
        out += stitched_seam(art, P, lambda t, s=s: (s * k, math.sqrt(1 - k * k) * math.sin(t * 2 * math.pi),
                                                     math.sqrt(1 - k * k) * math.cos(t * 2 * math.pi)), 4.4, ink)
    out += ball_finish(art, cx, cy, R, '#ffb070', hl=.4, dots=0, terminator=.3)
    return out


# ---------------------------------------------------------------- 🏐 volleyball

def _front_poly(P, pts3):
    """The front-facing part of a closed polygon on the sphere, on screen (clipped at z = 0)."""
    sp = []
    n = len(pts3)
    for i in range(n):
        p, q = pts3[i - 1], pts3[i]
        sp_p, zp = P(p)
        sp_q, zq = P(q)
        if zq >= 0:
            if zp < 0:
                t = zp / (zp - zq)
                v = tuple(p[k] + (q[k] - p[k]) * t for k in range(3))
                L = math.sqrt(sum(c * c for c in v))
                sp.append(P(tuple(c / L for c in v))[0])
            sp.append(sp_q)
        elif zp >= 0:
            t = zp / (zp - zq)
            v = tuple(p[k] + (q[k] - p[k]) * t for k in range(3))
            L = math.sqrt(sum(c * c for c in v))
            sp.append(P(tuple(c / L for c in v))[0])
    return sp


def volleyball(art):
    cx, cy, R = 64, 62, 54
    out = [shadow(art, 66, 120, 43, 5, .3), circle(cx, cy, R, '#5a6478')]
    P = sphere_proj(cx, cy, R, (math.radians(-30), math.radians(38), math.radians(10)))
    cols = {0: '#ffffff', 1: '#2e64d8', 2: '#ffd23a'}
    fills = {c: art.rad([(0, lighter(c, .5)), (.5, c), (.85, deeper(c, .12)), (1, deeper(c, .3))], cx - R * .25, cy - R * .3,
                        R * 1.25, user=True) for c in sorted(set(cols.values()))}
    faces = [(0, 1), (0, -1), (1, 1), (1, -1), (2, 1), (2, -1)]
    for fi, (k, s) in enumerate(faces):
        j = (k + 1 + (fi % 2)) % 3          # the strips run along axis j, alternating between faces
        l = 3 - k - j
        for strip_i in range(3):
            v0, v1 = -1 + strip_i * 2 / 3 + .03, -1 + (strip_i + 1) * 2 / 3 - .03
            ring = []
            for u in [-.97 + i * .194 for i in range(11)]:
                ring.append((u, v0))
            for u in [.97 - i * .194 for i in range(11)]:
                ring.append((u, v1))
            pts3 = []
            for u, v in ring:
                c = [0, 0, 0]
                c[k], c[j], c[l] = s, u, v
                L = math.sqrt(sum(a * a for a in c))
                pts3.append(tuple(a / L for a in c))
            sp = _front_poly(P, pts3)
            if len(sp) > 2:
                col = cols[(strip_i + fi) % 3] if strip_i != 1 else cols[0]
                col = [cols[1], cols[0], cols[2]][strip_i] if fi % 2 == 0 else [cols[2], cols[0], cols[1]][strip_i]
                out.append(path(poly_d(r1(sp)), fills[col]))
    out += ball_finish(art, cx, cy, R, '#ffffff', hl=.45, dots=1, terminator=.25)
    return out


# ---------------------------------------------------------------- 🏈 american football

def _prolate(cx, cy, L, W, a, n=28, point=.7):
    pts = []
    for i in range(n):
        t = i / n * 2 * math.pi
        x = math.cos(t) * L / 2
        y = math.sin(t) * W / 2 * (1 - point * 0) * abs(math.sin(t)) ** .0
        y = math.sin(t) * W / 2 * (1 - (abs(math.cos(t)) ** 3) * .25)
        pts.append((x, y))
    return rot_pts([(cx + x, cy + y) for x, y in pts], a, (cx, cy))


def american_football(art):
    m = dict(hi='#e8a070', light='#b8642e', base='#8a4018', shade='#6a2c0e', deep='#3a1404', bounce='#7a3614')
    cx, cy, a = 64, 64, -32
    out = [shadow(art, 64, 116, 48, 5, .3)]
    tips = [(-56, 0), (-48, -14), (-30, -30), (0, -38), (30, -30), (48, -14), (56, 0), (48, 14), (30, 30), (0, 38), (-30, 30),
            (-48, 14)]
    body = rot_pts([(cx + x, cy + y) for x, y in tips], a, (cx, cy))
    out += solid(art, body, m, lc=(.38, .3), r=.8, tint='#e09a70', hl=.45, dots=1, edge=.3, k=.85)
    # the white stripes near the ends and the laces along the top
    for s in (-1, 1):
        stp = [(cx + s * 34, cy - 26), (cx + s * 38, cy - 24), (cx + s * 40, cy + 24), (cx + s * 36, cy + 26)]
        stp = rot_pts([(cx + s * 32 + s * u, cy + v) for u, v in ((-2, -27), (3, -24), (5, 24), (0, 27))], a, (cx, cy))
        out.append(path(sd(stp, .6), '#f6f2ea', .95))
    seam = rot_pts([(cx - 26, cy - 22), (cx, cy - 26), (cx + 26, cy - 22)], a, (cx, cy))
    out += line(art, seam, 2.6, '#3a1404', .5)
    lace = rot_pts([(cx - 18, cy - 24), (cx, cy - 27), (cx + 18, cy - 24)], a, (cx, cy))
    out.append(path(poly_d(strip(lace, 3.2, 3.2)), '#ffffff'))
    for k in range(-3, 4):
        p = rot_pts([(cx + k * 5.4, cy - 26.2 + abs(k) * .4)], a, (cx, cy))[0]
        q = rot_pts([(cx + k * 5.4, cy - 21), (cx + k * 5.4, cy - 31)], a, (cx, cy))
        out.append(path(poly_d(strip(q, 2.6, 2.6)), '#ffffff'))
    return out


# ---------------------------------------------------------------- 🏉 rugby football

def rugby(art):
    m = dict(hi='#ffffff', light='#ffffff', base='#f2eee6', shade='#d4ccbc', deep='#948a78', bounce='#c4bcaa')
    cx, cy, a = 64, 64, -28
    out = [shadow(art, 64, 118, 50, 5, .3)]
    shape = [(-58, 0), (-50, -18), (-30, -36), (0, -42), (30, -36), (50, -18), (58, 0), (50, 18), (30, 36), (0, 42), (-30, 36),
             (-50, 18)]
    body = rot_pts([(cx + x, cy + y) for x, y in shape], a, (cx, cy))
    out.append(path(sd(body, .9), art.ball(m, .38, .3, .8)))
    # the panel seams running tip to tip, a red band of the design
    for k in (-.45, .2):
        seam = rot_pts([(cx - 56, cy + k * 6), (cx - 30, cy + k * 34), (cx, cy + k * 40), (cx + 30, cy + k * 34),
                        (cx + 56, cy + k * 6)], a, (cx, cy))
        out += line(art, seam, 2, '#8a8070', .55)
    bnd = rot_pts([(cx - 10, cy - 40), (cx + 6, cy - 41), (cx + 8, cy + 41), (cx - 8, cy + 41)], a, (cx, cy))
    out.append(path(poly_d(r1(clip(bnd, smooth_pts(r1(body), 3))) if False else r1(bnd)), '#e8303a', 0))
    band_pts = []
    for t in range(-40, 41, 8):
        band_pts.append((cx - 12 + 0 * t, cy + t))
    for s, c in ((-14, '#e8303a'), (2, '#2e58c8')):
        st = []
        for t in range(-40, 41, 8):
            w = (1 - (t / 42) ** 2) ** .5
            st.append((cx + s + 2 * w, cy + t * 1.0))
        st2 = [(x + 9, y) for x, y in st][::-1]
        poly = rot_pts([(x, y) for x, y in st + st2], a, (cx, cy))
        poly = clip(poly, smooth_pts(r1(body), 3)) if False else poly
        out.append(path(poly_d(r1([p for p in poly if inside(p, smooth_pts(r1(body), 3))])), c, .9))
    out.append(ball_shade_poly(art, body))
    out.append(coat(art, body, '#ffffff', hl=.42, dots=1, edge=.3, k=.9))
    return out


def ball_shade_poly(art, pts):
    return path(sd(pts, .9), art.rad([(0, '#ffffff', .15), (.5, '#ffffff', 0), (.75, '#1a2030', 0), (1, '#1a2030', .3)],
                                     .36, .3, .8))


# ---------------------------------------------------------------- 🥏 flying disc

def flying_disc(art):
    m = dict(hi='#d8f0ff', light='#7ac8ff', base='#2a9af0', shade='#1a74c8', deep='#0a3e7a', bounce='#2286d8')
    cx, cy, rx, ry = 64, 58, 54, 26
    out = [shadow(art, 66, 112, 46, 5, .25)]
    rim = ellipse_pts(cx, cy, rx, ry, 36, a0=0, a1=180) + ellipse_pts(cx, cy + 12, rx - 2, ry - 1, 36, a0=180, a1=0)
    rim = ellipse_pts(cx, cy + 10, rx - 1, ry, 36, a0=0, a1=180) + ellipse_pts(cx, cy, rx, ry, 36, a0=180, a1=0)
    out.append(path(poly_d(r1(rim)), art.lin([(0, m['base']), (1, m['deep'])], 0, cy, 0, cy + ry + 10, user=True)))
    out.append(ellipse(cx, cy, rx, ry, art.lin([(0, m['hi']), (.4, m['light']), (1, m['shade'])], 0, 0, 1, 1)))
    for k, rr in enumerate((.82, .7)):
        out.append(path(poly_d(r1(ellipse_pts(cx, cy + 2, rx * rr, ry * rr, 30, a0=0, a1=360))), m['shade'] if k == 0 else m['light'],
                        .45))
    out.append(ellipse(cx, cy + 1, rx * .62, ry * .62, art.lin([(0, m['light']), (1, m['base'])], 0, 0, 1, 1)))
    out.append(path(poly_d(r1(star_pts(cx, cy + 1, 12, 5))), '#ffffff', .0))
    out.append(ellipse(cx - 2, cy, 14, 6, '#ffffff', .5))
    from kit3d import glass as g
    out.append(g(art, ellipse_pts(cx, cy, rx, ry, 32), '#c8e8ff', hl=.5, rim=.2, edge=.3, dots=1,
                 element=lambda f: ellipse(cx, cy, rx, ry, f)))
    return out


# ---------------------------------------------------------------- 🎳 bowling

def bowling(art):
    out = [shadow(art, 66, 120, 56, 5, .3)]
    # the pins are the sign: two white pins with bold red neck stripes, the ball rolling in at the front left
    base = [(84, 8), (92, 12), (95, 28), (90, 40), (90, 48), (98, 64), (102, 86), (98, 108), (90, 120), (78, 120), (70, 108),
            (66, 86), (70, 64), (78, 48), (78, 40), (73, 28), (76, 12)]
    white = dict(hi='#ffffff', light='#ffffff', base='#f4f4f2', shade='#d2d2cc', deep='#94948c', bounce='#c4c4bc')
    for dx, dy, k in ((22, -2, .94), (-8, 2, 1.0)):
        pin = [(84 + dx + (x - 84) * k * 1.1, 8 + dy + (y - 8) * k) for x, y in base]
        out.append(path(sd([(x + 2, y + 2) for x, y in pin]), '#3a3a40', .2))
        out += solid(art, pin, white, lc=(.38, .3), r=.85, hl=.45, dots=1, edge=.3)
        sp = smooth_pts(r1(pin), 4)
        for y0, y1 in ((30, 35.5), (38.5, 44)):
            yy0, yy1 = 8 + dy + (y0 - 8) * k, 8 + dy + (y1 - 8) * k
            band_ = clip(sp, [(20, yy0), (128, yy0), (128, yy1), (20, yy1)])
            out.append(path(poly_d(r1(band_)), art.lin([(0, '#ff5a5a'), (1, '#b81020')], 0, 0, 1, 0)))
    m = dict(hi='#8aa8ff', light='#3a5ad8', base='#1e2e9a', shade='#141e6e', deep='#060a30', bounce='#18268a')
    cx, cy, R = 36, 96, 26
    out.append(circle(cx, cy, R, art.ball(m, .38, .32, .75)))
    for x, y, r in ((28, 86, 3.8), (38, 82, 3.8), (33, 94, 4.4)):
        out.append(ellipse(x, y, r, r * .85, art.lin([(0, '#000000'), (1, '#3a4a8a')])))
    from kit3d import glass as g
    out.append(g(art, circle_pts(cx, cy, R, 40), '#8aa0ff', hl=.6, rim=.2, edge=.35, dots=1,
                 element=lambda f: circle(cx, cy, R, f)))
    return out


# ---------------------------------------------------------------- 🏏 cricket game

def cricket(art):
    out = [shadow(art, 64, 120, 54, 5, .25)]
    g = []
    # the willow blade with its raised spine, the handle with a rubber grip, a red leather ball
    blade = [(48, 52), (80, 52), (82, 116), (64, 124), (46, 116)]
    g.append(path(sd(blade, .4), art.tube(WOOD_L, 46, 0, 82, 0, user=True)))
    g += line(art, [(64, 58), (64, 90), (64, 118)], 5, '#fff8e8', .5)
    g.append(path(poly_d(r1([(46, 66), (82, 66), (82, 70), (46, 70)])), '#c49a58', .5))
    g.append(path(poly_d(r1(rounded_pts([(58, 6), (70, 6), (70, 54), (58, 54)], 4))), art.lin([(0, '#3a3a3a'), (.4, '#1a1a1a'),
                                                                                  (1, '#000000')], 0, 0, 1, 0)))
    for y in range(12, 52, 6):
        g.append(path(poly_d(r1([(58, y), (70, y - 2), (70, y), (58, y + 2)])), '#5a5a5a', .7))
    out.append(group(g, 'rotate(-36 64 64) translate(-6 0)'))
    out.append(group([path(sd(rot_pts(blade, -36, (64, 64)), .4), '#000000', 0)], 'translate(0 0)'))
    cx, cy, R = 96, 98, 17
    out += sphere(art, cx, cy, R, dict(hi='#ffa090', light='#e84a3a', base='#b81c1c', shade='#8a1010', deep='#4e0606',
                                       bounce='#a01818'), hl=.55, dots=1, edge=.3)
    out += line(art, [(cx - 12, cy - 12), (cx - 2, cy - 2), (cx + 12, cy + 12)], 3, '#fff0e0', .8)
    return out


# ---------------------------------------------------------------- 🏑 field hockey

def field_hockey(art):
    out = [shadow(art, 64, 120, 54, 5, .25)]
    shaft = [(84, 4), (94, 8), (52, 104), (46, 114), (34, 120), (22, 118), (18, 110), (26, 106), (36, 108), (42, 100)]
    out.append(path(sd(shaft, .5), art.lin([(0, '#7ad0ff'), (.5, '#2a8ae0'), (1, '#0e4a9a')], 0, 0, 1, 1)))
    out.append(path(poly_d(strip([(86, 8), (70, 44)], 9, 9)), art.lin([(0, '#3a3a3a'), (1, '#0e0e0e')], 0, 0, 1, 0)))
    out += line(art, [(80, 14), (52, 80)], 2, '#ffffff', .5)
    out += sphere(art, 88, 104, 13, dict(hi='#ffffff', light='#ffffff', base='#f6f6f0', shade='#d0d0c4', deep='#8e8e80',
                                         bounce='#c0c0b4'), hl=.5, dots=1, edge=.3)
    for x, y in ((84, 100), (92, 102), (86, 108), (94, 108)):
        out.append(circle(x, y, 1.3, '#b0b0a4', .7))
    return out


# ---------------------------------------------------------------- 🏒 ice hockey

def ice_hockey(art):
    out = [shadow(art, 64, 120, 54, 5, .25)]
    stick = [(86, 2), (96, 6), (54, 96), (46, 104), (14, 112), (10, 104), (36, 94), (44, 88)]
    out.append(path(sd(stick, .4), art.lin([(0, '#f0d8a8'), (.5, '#c89a58'), (1, '#8a6630')], 0, 0, 1, 0)))
    tape = [(52, 92), (46, 100), (16, 108), (13, 104), (36, 95), (44, 89)]
    out.append(path(sd(tape, .4), '#1a1a1a'))
    for x in (20, 28, 36):
        out.append(path(poly_d(r1([(x, 104), (x + 2, 99), (x + 3, 99), (x + 1, 104)])), '#4a4a4a', .8))
    out.append(path(poly_d(strip([(88, 6), (76, 30)], 9, 9)), '#2a2a2a'))
    out += line(art, [(82, 12), (54, 80)], 2, '#fff8e0', .55)
    # the black rubber puck
    cx, cy = 92, 100
    side = ellipse_pts(cx, cy, 20, 7, 20, a0=0, a1=180) + ellipse_pts(cx, cy - 8, 20, 7, 20, a0=180, a1=0)
    out.append(path(poly_d(r1(ellipse_pts(cx, cy, 20, 7, 20, a0=0, a1=180) + ellipse_pts(cx, cy - 8, 20, 7, 20, a0=180,
                                                                                       a1=0))),
                    art.lin([(0, '#3a3e46'), (.3, '#16181c'), (1, '#000000')], cx - 20, 0, cx + 20, 0, user=True)))
    out.append(ellipse(cx, cy - 8, 20, 7, art.lin([(0, '#5a606a'), (1, '#1e2126')], 0, 0, 1, 1)))
    out.append(ellipse(cx - 5, cy - 10, 8, 2, '#ffffff', .2))
    return out


# ---------------------------------------------------------------- 🥍 lacrosse

def lacrosse(art):
    out = [shadow(art, 64, 120, 50, 5, .25)]
    out.append(path(poly_d(strip([(22, 122), (70, 56)], 6, 6)), art.lin([(0, '#eef1f5'), (.5, '#a4acb8'), (1, '#4a525e')],
                                                                    0, 0, 1, 0)))
    out.append(path(poly_d(strip([(22, 122), (34, 106)], 7, 7)), '#2a2a2a'))
    # the head: a narrow V-shaped (shovel) frame, open wide at the scoop, with a deep mesh pocket
    T, ux, uy = (70, 58), .59, -.81
    nx, ny = -uy, ux

    def H(u, v):
        return T[0] + ux * u + nx * v, T[1] + uy * u + ny * v
    prof = [(0, 4), (10, 6.5), (24, 11), (38, 15.5), (48, 18), (55, 17), (59, 12), (61, 0)]
    head = [H(u, w) for u, w in prof] + [H(u, -w) for u, w in prof[::-1][1:-1]]
    inner = [H(u, w * .74) for u, w in prof[1:-1]] + [H(60 * .96, 0)] + [H(u, -w * .74) for u, w in prof[::-1][2:-1]]
    pocket = smooth_pts(r1(inner), 3)
    out.append(path(poly_d(r1(pocket)), art.lin([(0, '#f4ead8', .55), (1, '#c8b494', .55)], 0, 0, 1, 1)))
    for k in range(-5, 6):
        for sgn in (1, -1):
            l0, l1 = H(-4, k * 5 - 26 * sgn), H(64, k * 5 + 26 * sgn)
            seg = clip([l0, l1, (l1[0] + 1.1, l1[1]), (l0[0] + 1.1, l0[1])], pocket)
            if len(seg) > 2:
                out.append(path(poly_d(r1(seg)), '#b89a70', .9))
    out.append(path(poly_d(r1(pocket)), art.lin([(0, '#3a2a1a', .45), (.5, '#3a2a1a', .15), (1, '#3a2a1a', 0)],
                                               *H(4, 0), *H(50, 0), user=True)))
    ring = smooth_pts(r1(head), 3)
    out.append(path(poly_d(strip(ring + [ring[0], ring[1]], 4.6, 4.6, per=1)), art.lin([(0, '#ffffff'), (1, '#a8b0bc')],
                                                                                      0, 0, 1, 1)))
    out += sphere(art, 98, 100, 12, dict(hi='#fff8d0', light='#ffe066', base='#ffc81e', shade='#e8a00c', deep='#a86a04',
                                         bounce='#f0b02a'), hl=.5, dots=1, edge=.3)
    return out


# ---------------------------------------------------------------- 🏓 ping pong

def ping_pong(art):
    out = [shadow(art, 60, 120, 50, 5, .25)]
    g = []
    g.append(path(poly_d(r1(rounded_pts([(56, 72), (72, 72), (74, 120), (54, 120)], 5))), art.tube(WOOD_L, 54, 0, 74, 0,
                                                                                          user=True)))
    g.append(path(poly_d(r1([(55, 96), (73, 96), (73, 99), (55, 99)])), '#8a6630', .5))
    g.append(circle(64, 44, 40, art.lin([(0, '#e8c890'), (1, '#8a6630')], 0, 0, 1, 1)))
    g.append(circle(62, 42, 38, art.ball(dict(hi='#ffa0a0', light='#ff5a5a', base='#e01e2a', shade='#b01020', deep='#6a0610',
                                               bounce='#c01826'), .38, .32, .8)))
    for i in range(30):
        a, d = i * 137.5, ((i * 37) % 100) / 100
        g.append(circle(62 + math.cos(math.radians(a)) * 34 * d ** .5, 42 + math.sin(math.radians(a)) * 34 * d ** .5, .9,
                        '#a00a18', .4))
    out.append(group(g, 'rotate(-30 64 80)'))
    from kit3d import glass as gl
    c = rot_pts([(62, 42)], -30, (64, 80))[0]
    out.append(gl(art, circle_pts(c[0], c[1], 38, 32), '#ff9090', hl=.4, rim=.2, edge=.3, dots=0,
                  element=lambda f: circle(c[0], c[1], 38, f)))
    out += sphere(art, 100, 100, 11, dict(hi='#ffffff', light='#ffffff', base='#f8f6f0', shade='#dcd8cc', deep='#9a968a',
                                          bounce='#ccc8bc'), hl=.5, dots=1, edge=.3)
    return out


# ---------------------------------------------------------------- 🏸 badminton

def badminton(art):
    out = [shadow(art, 64, 120, 54, 5, .25)]
    # the racket: a slim shaft, the oval frame strung with a grid
    out.append(path(poly_d(strip([(18, 124), (52, 74)], 3, 3)), art.tube(METAL, 14, 0, 56, 0, user=True)))
    out.append(path(poly_d(strip([(16, 126), (28, 108)], 7, 7)), '#2a2a3a'))
    cx, cy, rx, ry, a = 72, 44, 24, 34, 35
    frame = ellipse_pts(cx, cy, rx, ry, 40, rot=a)
    inner = ellipse_pts(cx, cy, rx - 3.4, ry - 3.4, 40, rot=a)
    for k in range(-6, 7):
        for (u0, v0, u1, v1) in ((k * 3.6, -40, k * 3.6, 40), (-40, k * 5, 40, k * 5)):
            l = rot_pts([(cx + u0, cy + v0), (cx + u1, cy + v1), (cx + u1 + .8, cy + v1), (cx + u0 + .8, cy + v0)], a, (cx, cy))
            seg = clip(l, inner)
            if len(seg) > 2:
                out.append(path(poly_d(r1(seg)), '#d8dce4', .9))
    out.append(path(poly_d(r1(frame + inner[::-1])), art.lin([(0, '#ff8a5a'), (.5, '#e83a1e'), (1, '#8a1a0a')], 0, 0, 1, 1),
                    evenodd=True))
    # the shuttlecock: a cork nose and a skirt of white feathers
    sx, sy = 100, 100
    skirt = rot_pts([(sx - 4, sy - 2), (sx - 16, sy - 26), (sx - 6, sy - 30), (sx + 6, sy - 30), (sx + 16, sy - 26), (sx + 4, sy - 2)],
                    -30, (sx, sy))
    out.append(path(sd(skirt, .5), art.lin([(0, '#ffffff'), (1, '#c8ccd4')], 0, 0, 1, 0)))
    for u in (-8, 0, 8):
        l = rot_pts([(sx + u * .2, sy - 3), (sx + u, sy - 28)], -30, (sx, sy))
        out += line(art, l, 1.4, '#a8b0bc', .7)
    out += sphere(art, *rot_pts([(sx, sy + 2)], -30, (sx, sy))[0], 6.5, dict(hi='#fff8e8', light='#f6e8c8', base='#e0c898',
                                                                           shade='#c4a46a', deep='#8a6a38', bounce='#d0b480'),
                  hl=.4, dots=0, edge=.2)
    return out


# ---------------------------------------------------------------- 🥊 boxing glove

def boxing_glove(art):
    m = dict(hi='#ffa0a0', light='#ff5050', base='#e01a24', shade='#b00c18', deep='#6a040c', bounce='#c0141e')
    out = [shadow(art, 64, 120, 46, 5, .3)]
    # the cuff, then one padded mitt with the thumb laid along its side
    cuff = [(40, 92), (90, 92), (94, 120), (36, 120)]
    out.append(path(poly_d(r1(rounded_pts(cuff, 5))), art.tube(dict(hi='#ffffff', light='#ffffff', base='#f2f2ee',
                 shade='#cfcfc6', deep='#8e8e84', bounce='#c0c0b6'), 36, 0, 94, 0, user=True)))
    out.append(path(poly_d(r1([(38, 106), (92, 106), (93, 110), (37, 110)])), '#e01a24'))
    # the mitt and its thumb in one padded solid, a soft crease where the thumb lies against the fist
    mitt = [(38, 94), (28, 87), (18, 73), (15, 57), (20, 44), (30, 38), (31, 26), (44, 14), (62, 8), (84, 10), (102, 24),
            (110, 48), (106, 76), (94, 94)]
    out.append(path(sd(mitt), art.ball(m, .4, .3, .82)))
    out += line(art, [(31, 40), (40, 52), (43, 68), (38, 86)], 4, '#6a040c', .45)
    out += line(art, [(28, 44), (36, 54), (38, 68), (33, 82)], 2.4, '#ffb0b0', .5)
    out.append(blob(art, 25, 60, 6, 12, '#ffc0c0', .45, 10))
    out += line(art, [(46, 30), (70, 22), (94, 30)], 3, '#6a040c', .3)
    out.append(coat(art, mitt, '#ff8a8a', hl=.55, dots=1, edge=.35))
    return out


# ---------------------------------------------------------------- 🥋 martial arts uniform

def martial_arts(art):
    cloth = dict(hi='#ffffff', light='#ffffff', base='#f4f4f0', shade='#d4d4cc', deep='#9a9a90', bounce='#c8c8c0')
    out = [shadow(art, 64, 122, 48, 4, .25)]
    # the jacket laid out: wide sleeves, the crossed lapels, a black belt tied with hanging ends
    body = [(40, 10), (64, 22), (88, 10), (116, 22), (124, 56), (106, 62), (98, 46), (100, 118), (28, 118), (30, 46), (22, 62),
            (4, 56), (12, 22)]
    out += solid(art, body, cloth, lc=(.42, .3), r=.85, hl=.35, edge=.25, k=.6)
    out.append(path(poly_d(r1([(40, 10), (64, 22), (88, 10), (80, 8), (64, 16), (48, 8)])), '#c8c8c0'))
    out.append(path(poly_d(r1([(40, 10), (50, 10), (80, 80), (70, 80)])), art.lin([(0, '#ffffff'), (1, '#d8d8d0')], 0, 0, 1, 0)))
    out.append(path(poly_d(r1([(88, 10), (78, 10), (56, 70), (64, 74)])), '#e6e6e0'))
    out += line(art, [(30, 50), (34, 90), (30, 116)], 3, '#a8a8a0', .35)
    out += line(art, [(98, 50), (94, 90), (98, 116)], 3, '#a8a8a0', .35)
    out.append(path(poly_d(r1([(29, 76), (99, 76), (99, 86), (29, 86)])), art.lin([(0, '#3a3a3a'), (1, '#0a0a0a')], 0, 0, 0, 1)))
    out.append(path(poly_d(r1(rounded_pts([(56, 74), (70, 74), (70, 88), (56, 88)], 2))), '#1a1a1a'))
    for pts in (((60, 86), (54, 108), (50, 120)), ((66, 86), (74, 106), (80, 118))):
        out.append(path(poly_d(strip(list(pts), 8, 7)), art.lin([(0, '#3a3a3a'), (1, '#0a0a0a')], 0, 0, 1, 0)))
    return out


# ---------------------------------------------------------------- 🥅 goal net

def goal_net(art):
    out = [shadow(art, 64, 116, 58, 5, .2)]
    # the back of the net in perspective, the white posts and crossbar in front
    F = [(10, 30), (118, 30), (118, 110), (10, 110)]
    B = [(26, 18), (102, 18), (102, 96), (26, 96)]
    net = [B[0], B[1], F[1], F[2], F[3], F[0]]
    for k in range(13):
        x = 10 + k * 9
        xb = 26 + k * 76 / 12
        out.append(path(poly_d(strip([(xb, 18), (xb, 96), (x, 110)], .9, .9, per=1)), '#a8b4c4', .9))
    for k in range(1, 10):
        y = 18 + k * 8.6
        out.append(path(poly_d(strip([(26, y), (102, y)], .9, .9, per=1)), '#a8b4c4', .9))
        out.append(path(poly_d(strip([(26, y), (10, y + 13 * (y - 18) / 78 + 12)], .9, .9, per=1)), '#a8b4c4', .9))
        out.append(path(poly_d(strip([(102, y), (118, y + 13 * (y - 18) / 78 + 12)], .9, .9, per=1)), '#a8b4c4', .9))
    for p, q in ((B[0], F[0]), (B[1], F[1]), (B[0], B[1])):
        out.append(path(poly_d(strip([p, q], 2, 2, per=1)), '#c8d0dc'))
    for a, b in (((10, 112), (10, 30)), ((118, 112), (118, 30)), ((10, 30), (118, 30))):
        out.append(path(poly_d(strip([a, b], 7, 7, per=1)), art.lin([(0, '#ffffff'), (.6, '#eef1f5'), (1, '#a4acb8')], 0, 0, 1, 1)))
    return out


# ---------------------------------------------------------------- ⛳ flag in hole

def flag_in_hole(art):
    out = []
    out.append(ellipse(64, 104, 58, 18, art.rad([(0, '#8ad45a'), (.7, '#4caf3a'), (1, '#2e8a2a', 0)])))
    out.append(ellipse(54, 104, 14, 5, art.lin([(0, '#0e2a08'), (1, '#3a6a2a')])))
    out.append(path(poly_d(strip([(56, 104), (56, 8)], 3.6, 3.6)), art.lin([(0, '#ffffff'), (1, '#a4acb8')], 0, 0, 1, 0)))
    flag = [(58, 8), (100, 18), (104, 26), (58, 38)]
    flag = [(58, 8), (78, 12), (102, 16), (96, 24), (102, 32), (78, 34), (58, 40)]
    out += solid(art, flag, RED_M, lc=(.35, .3), r=.85, hl=.35, edge=.25, k=.6)
    out += sphere(art, 88, 100, 8, dict(hi='#ffffff', light='#ffffff', base='#f6f6f2', shade='#d0d0c8', deep='#8e8e84',
                                        bounce='#c0c0b8'), hl=.5, dots=1, edge=.2)
    out.append(shadow(art, 90, 108, 8, 2, .3))
    return out


# ---------------------------------------------------------------- ⛸️ ice skate

def ice_skate(art):
    leather = dict(hi='#ffffff', light='#ffffff', base='#f2eee8', shade='#d0c8bc', deep='#8e8474', bounce='#c4bcae')
    out = [shadow(art, 64, 122, 54, 4, .25)]
    # the steel blade on its supports, then the white boot with laces and a heel
    blade = [(14, 112), (16, 106), (110, 106), (118, 110), (112, 116), (20, 116)]
    out.append(path(sd(blade, .4), steel_fill(art, 0, 0) if False else art.lin([(0, '#ffffff'), (.5, '#c4cad3'), (1, '#59616e')],
                                                                              0, 0, 0, 1)))
    out.append(path(poly_d(r1([(16, 113), (114, 113), (112, 116), (20, 116)])), '#ffffff', .8))
    for x in (34, 92):
        out.append(path(poly_d(r1([(x - 5, 92), (x + 5, 92), (x + 3, 106), (x - 3, 106)])), art.lin([(0, '#eef1f5'), (1, '#6a7280')],
                                                                                         0, 0, 1, 0)))
    boot = [(26, 94), (24, 60), (28, 20), (34, 8), (62, 8), (64, 30), (70, 52), (96, 66), (112, 78), (112, 94)]
    out += solid(art, boot, leather, lc=(.4, .3), r=.85, hl=.4, edge=.25, k=.7)
    out.append(path(poly_d(r1([(26, 86), (112, 86), (112, 94), (26, 94)])), art.lin([(0, '#8a6a4a'), (1, '#4a3420')], 0, 0, 0, 1)))
    for i in range(6):
        y = 22 + i * 9
        x = 60 + i * 2.4
        out.append(path(poly_d(strip([(x - 8, y), (x + 8, y + 4)], 2, 2, per=1)), '#c8c0b4'))
        out.append(path(poly_d(strip([(x - 8, y + 4), (x + 8, y)], 2, 2, per=1)), '#ffffff'))
    out.append(path(poly_d(strip([(30, 10), (64, 10)], 4, 4, per=1)), '#e6e0d6'))
    return out


# ---------------------------------------------------------------- 🎣 fishing pole

def fishing_pole(art):
    out = [shadow(art, 70, 122, 40, 4, .2)]
    # the rod bending under the weight, the reel, the line running down to a fish on the hook
    rod = [(10, 120), (40, 80), (70, 40), (96, 14), (112, 8)]
    out.append(path(poly_d(strip(rod, 6, 2)), art.lin([(0, '#3a2a1a'), (.4, '#8a5a2a'), (1, '#c89a58')], 0, 1, 1, 0)))
    out.append(path(poly_d(strip([(10, 120), (24, 102)], 8, 7)), '#1a1a1a'))
    out += sphere(art, 30, 100, 7, METAL, hl=.4, dots=1, edge=.2)
    out.append(path(poly_d(strip([(112, 8), (112, 64)], 1, 1, per=1)), '#6a7280'))
    fish = [(112, 64), (122, 76), (124, 92), (116, 104), (122, 116), (108, 110), (100, 98), (98, 80), (104, 68)]
    fish = [(110, 66), (120, 78), (120, 94), (112, 104), (120, 118), (100, 114), (104, 104), (98, 92), (100, 76)]
    m = ramp('#3aa8d8')
    out += solid(art, fish, m, lc=(.38, .3), r=.85, hl=.45, dots=1, edge=.3)
    out.append(circle(110, 76, 2.6, '#ffffff'))
    out.append(circle(110.4, 76.4, 1.4, '#1a1a1a'))
    out += line(art, [(104, 88), (112, 86), (116, 92)], 1.6, '#ffffff', .5)
    return out


# ---------------------------------------------------------------- 🤿 diving mask

def diving_mask(art):
    out = [shadow(art, 64, 116, 50, 4, .2)]
    # the snorkel behind, the strap, the frame and skirt, the tempered glass lens with a reflection
    out.append(path(poly_d(strip([(100, 104), (110, 70), (110, 10)], 8, 8)), art.lin([(0, '#ffd23a'), (1, '#c88a06')], 0, 0, 1, 0)))
    out.append(path(poly_d(r1(rounded_pts([(104, 4), (116, 4), (116, 12), (104, 12)], 2))), '#e8302a'))
    out.append(path(poly_d(strip([(4, 56), (20, 52)], 8, 8)), '#1a1a1a'))
    out.append(path(poly_d(strip([(108, 52), (124, 56)], 8, 8)), '#1a1a1a'))
    skirt = [(14, 44), (40, 30), (64, 34), (88, 30), (114, 44), (112, 76), (92, 90), (72, 86), (64, 74), (56, 86), (36, 90),
             (16, 76)]
    out += solid(art, skirt, ramp('#2a8ad8'), lc=(.4, .3), r=.85, hl=.35, edge=.25)
    lens = [(24, 48), (42, 40), (64, 44), (86, 40), (104, 48), (102, 70), (88, 80), (72, 76), (64, 66), (56, 76), (40, 80),
            (26, 70)]
    out.append(path(sd(lens), art.lin([(0, '#d8f4ff'), (.4, '#8ad0f0'), (1, '#2a7ab8')], 0, 0, .4, 1)))
    out.append(path(poly_d(r1(clip([(30, 44), (52, 44), (36, 80), (24, 80)], smooth_pts(r1(lens), 3)))), '#ffffff', .55))
    out.append(path(poly_d(r1(clip([(70, 44), (78, 44), (66, 80), (58, 80)], smooth_pts(r1(lens), 3)))), '#ffffff', .35))
    return out


# ---------------------------------------------------------------- 🎽 running shirt

def running_shirt(art):
    m = dict(hi='#d8f0ff', light='#7ac0f8', base='#3a8ae8', shade='#2268c0', deep='#0e3a7a', bounce='#2a78d0')
    out = [shadow(art, 64, 122, 40, 4, .25)]
    # a running singlet: narrow shoulder straps, a scooped neck, deep scooped armholes; the back seen inside the neck
    out.append(path(sd([(48, 8), (64, 20), (80, 8), (80, 30), (48, 30)], .6), art.lin([(0, '#1a4a9a'), (1, '#0e3a7a')],
                                                                                      0, 0, 0, 1)))
    shirt = [(39, 7), (49, 7), (52, 22), (64, 38), (76, 22), (79, 7), (89, 7), (88, 28), (91, 42), (98, 50), (107, 55),
             (108, 70), (105, 118), (23, 118), (20, 70), (21, 55), (30, 50), (37, 42), (40, 28)]
    spts = smooth_pts(shirt, 4)
    out += solid(art, shirt, m, lc=(.4, .3), r=.85, hl=.35, edge=.25, k=.6)
    # the diagonal sash from the left shoulder to the right hip, red edges along it
    for quad, fill in (([(36, 6), (50, 6), (112, 96), (112, 112)], art.lin([(0, '#ffffff'), (1, '#dde2ea')], 0, 0, 1, 1)),
                       ([(36, 6), (39, 6), (112, 108), (112, 112)], '#e8302a'),
                       ([(47, 6), (50, 6), (112, 96), (112, 99)], '#e8302a')):
        q = clip(spts, quad)
        if len(q) > 2:
            out.append(path(poly_d(r1(q)), fill))
    out += line(art, [(25, 66), (25, 90), (27, 116)], 3, m['deep'], .22)
    out += line(art, [(52, 24), (64, 37), (76, 24)], 2, '#ffffff', .35)
    return out


# ---------------------------------------------------------------- 🎿 skis

def skis(art):
    out = [shadow(art, 64, 120, 54, 5, .25)]
    for (a, b), c in ((((30, 120), (96, 6)), '#e8302a'), (((50, 124), (112, 16)), '#2a7ae8')):
        ux, uy = (b[0] - a[0]) / math.dist(a, b), (b[1] - a[1]) / math.dist(a, b)
        tip = (b[0] + ux * 8 - uy * 4, b[1] + uy * 8 + ux * 4)
        ski = strip([a, b], 10, 9) + []
        pts = [a, b, tip]
        out.append(path(poly_d(strip([a, lerp(a, b, .5), b, tip], 10, 6)), art.lin([(0, lighter(c, .3)), (.5, c), (1, deeper(c, .3))],
                                                                                0, 0, 1, 0)))
        mid = lerp(a, b, .45)
        out.append(path(poly_d(strip([lerp(a, b, .38), lerp(a, b, .52)], 13, 13)), art.lin([(0, '#6a7280'), (1, '#1a1d22')], 0, 0, 1, 0)))
        out += line(art, [lerp(a, b, .05), lerp(a, b, .95)], 2, '#ffffff', .5)
    for a, b in (((18, 40), (70, 118)), ((44, 30), (88, 120))):
        out.append(path(poly_d(strip([a, b], 3, 2.4)), art.tube(METAL, a[0], 0, b[0], 0, user=True)))
        out.append(ellipse(*lerp(a, b, .93), 6, 2, '#1a1a1a', rot=-60))
        out.append(path(poly_d(strip([a, lerp(a, b, .14)], 6, 6)), '#1a1a1a'))
    return out


# ---------------------------------------------------------------- 🛷 sled

def sled(art):
    out = [shadow(art, 64, 116, 56, 5, .3)]
    wood = dict(hi='#ffd8a8', light='#e8a060', base='#c87838', shade='#a05a22', deep='#5e300c', bounce='#b0682a')
    # the runners curling up at the front, the slats of the seat, a rope
    for dy in (0, 10):
        run = [(16, 96 + dy), (96, 96 + dy), (110, 92 + dy), (116, 80 + dy), (110, 72 + dy)]
        out.append(path(poly_d(strip(run, 4.4, 4.4)), art.lin([(0, '#ff6a5a'), (1, '#9a1010')], 0, 0, 0, 1)))
        for x in (34, 60, 86):
            out.append(path(poly_d(r1([(x - 2, 82 + dy), (x + 2, 82 + dy), (x + 2, 96 + dy), (x - 2, 96 + dy)])), '#a01410'))
    top = [(10, 70), (100, 66), (112, 76), (22, 82)]
    out += box(art, top, 6, (art.lin([(0, wood['light']), (1, wood['base'])], 0, 0, 1, 1), wood['shade'], wood['deep']))
    for t in (.25, .5, .75):
        a, b = lerp(top[0], top[1], t), lerp(top[3], top[2], t)
        out.append(path(poly_d(strip([a, b], 1.4, 1.4, per=1)), wood['deep'], .5))
    out.append(path(poly_d(strip([(110, 74), (122, 60), (118, 44)], 2.4, 2.4)), '#e8d8b0'))
    return out


# ---------------------------------------------------------------- 🥌 curling stone

def curling_stone(art):
    granite = dict(hi='#f0f2f6', light='#c8ccd4', base='#9aa0aa', shade='#727882', deep='#3e434a', bounce='#848a94')
    out = [shadow(art, 64, 116, 54, 6, .32)]
    cx, cy = 64, 76
    # the polished granite: a squat round stone, a band of rougher stone at its waist, the red handle on top
    side = ellipse_pts(cx, cy, 52, 18, 30, a0=0, a1=180) + ellipse_pts(cx, cy - 24, 52, 18, 30, a0=180, a1=0)
    body = ellipse_pts(cx, cy + 10, 52, 18, 30, a0=0, a1=180) + ellipse_pts(cx, cy - 24, 52, 18, 30, a0=180, a1=0)
    out.append(path(poly_d(r1(body)), art.tube(granite, cx - 52, 0, cx + 52, 0, user=True)))
    for i in range(40):
        a, d = i * 137.5, ((i * 37) % 100) / 100
        x, y = cx + math.cos(math.radians(a)) * 48 * d ** .5, cy - 6 + math.sin(math.radians(a)) * 22 * d ** .5
        out.append(circle(x, y, 1, '#4a4f58' if i % 2 else '#e6e8ec', .5))
    out.append(path(poly_d(r1(ellipse_pts(cx, cy - 4, 52.4, 18, 30, a0=0, a1=180) + ellipse_pts(cx, cy - 10, 52.4, 18, 30,
                                                                                               a0=180, a1=0))), '#5a5f68', .7))
    out.append(ellipse(cx, cy - 24, 52, 18, art.ball(granite, .4, .3, .85)))
    out.append(ellipse(cx, cy - 24, 32, 10, '#727882', .3))
    handle = [(46, 50), (50, 40), (62, 34), (100, 30), (106, 36), (98, 42), (68, 46), (60, 56)]
    out.append(path(sd([(x + 2, y + 4) for x, y in handle], .6), '#1a1d22', .3))
    out += solid(art, handle, RED_M, lc=(.38, .3), r=.85, hl=.45, dots=1, edge=.25, k=.6)
    out.append(ellipse(54, 52, 10, 4, art.lin([(0, '#ff6a6a'), (1, '#8a0a14')])))
    return out


DRAW = {
    '26be': baseball,
    '1f94e': softball,
    '1f3c0': basketball,
    '1f3d0': volleyball,
    '1f3c8': american_football,
    '1f3c9': rugby,
    '1f3be': tennis,
    '1f94f': flying_disc,
    '1f3b3': bowling,
    '1f3cf': cricket,
    '1f3d1': field_hockey,
    '1f3d2': ice_hockey,
    '1f94d': lacrosse,
    '1f3d3': ping_pong,
    '1f3f8': badminton,
    '1f94a': boxing_glove,
    '1f94b': martial_arts,
    '1f945': goal_net,
    '26f3': flag_in_hole,
    '26f8': ice_skate,
    '1f3a3': fishing_pole,
    '1f93f': diving_mask,
    '1f3bd': running_shirt,
    '1f3bf': skis,
    '1f6f7': sled,
    '1f94c': curling_stone,
}
