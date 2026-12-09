"""SavEmojis Color 3D (style B) — vegetables, nuts and mushrooms. One maker per emoji, each drawn from the real thing."""

from sets3d._food_k import *  # noqa: F401,F403

LEAF_G = ramp('#5cb53a')
WOOD = ramp('#7a4a24')


def rot_pts(pts, a, c=(64, 64), s=1.0):
    ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
    return [(c[0] + ((x - c[0]) * ca - (y - c[1]) * sa) * s, c[1] + ((x - c[0]) * sa + (y - c[1]) * ca) * s) for x, y in pts]


def scale_pts(pts, k, c):
    return [(c[0] + (x - c[0]) * k, c[1] + (y - c[1]) * k) for x, y in pts]


# ---------------------------------------------------------------- 🥑 avocado

def avocado(art):
    half = rot_pts([(64, 10), (80, 15), (89, 33), (101, 58), (107, 85), (97, 111), (64, 123), (31, 111), (21, 85), (27, 58),
                    (39, 33), (48, 15)], -14, (64, 70))
    out = [shadow(art, 68, 122, 40, 4.5, .28)]
    out.append(path(sd([(x + 2, y + 4) for x, y in half]), art.lin([(0, '#3a6a1a'), (1, '#183a0a')], 0, 0, 1, 1)))
    out.append(path(sd(half), '#2e5a14'))
    flesh = scale_pts(half, .9, (64, 72))
    out.append(path(sd(flesh), art.rad([(0, '#fbf6b8'), (.45, '#e8ec8a'), (.8, '#b8d85a'), (1, '#8cc23e')],
                                       .5, .62, .6)))
    out.append(coat(art, flesh, '#f8ffc0', hl=.35, edge=.2))
    cx, cy, r = 66, 80, 21
    out.append(circle(cx + 1, cy + 2, r + 2.5, art.fade('#6a7a2a', .5)))
    out.append(circle(cx, cy, r, art.ball(dict(hi='#e0a070', light='#b8733e', base='#8e4e22', shade='#6a3414',
                                               deep='#3e1c08', bounce='#7a4420'), .36, .3, .76)))
    out.append(_g(art, circle_pts(cx, cy, r, 32), '#e8b088', lambda f: circle(cx, cy, r, f), hl=.55, dots=1))
    return out


def _g(art, pts, tint, el, hl=.45, dots=0, edge=.4):
    from kit3d import glass as g
    return g(art, pts, tint, hl=hl, rim=.2, edge=edge, dots=dots, element=el)


# ---------------------------------------------------------------- 🍆 eggplant

def eggplant(art):
    m = dict(hi='#c8a0e0', light='#8a54b0', base='#5c2a82', shade='#431a62', deep='#240a38', bounce='#52267a')
    body = [(30, 40), (44, 30), (60, 34), (78, 50), (100, 68), (113, 90), (109, 111), (91, 121), (66, 117), (48, 101),
            (35, 79), (27, 58)]
    out = [shadow(art, 74, 121, 40, 4.5, .28)]
    out += solid(art, body, m, lc=(.36, .3), r=.8, tint='#c890f0', hl=.6, dots=1, edge=.45)
    out.append(spec(art, 96, 88, 4, 10, -40, .3))
    cap = [(20, 34), (28, 22), (42, 20), (56, 25), (64, 34), (60, 42), (52, 40), (46, 50), (40, 44), (32, 52), (28, 44),
           (20, 44)]
    out.append(path(sd([(x + 1, y + 3) for x, y in cap], .7), art.fade('#1a0628', .5)))
    out += solid(art, cap, ramp('#4ea534'), lc=(.35, .3), r=.85, hl=.35, edge=.3, k=.7)
    out += stem_c(art, [(30, 30), (22, 20), (14, 12)], 7, 5, ramp('#5a9a32'))
    out.append(ellipse(14, 12, 2.8, 2, '#b8d888', rot=-40))
    return out


# ---------------------------------------------------------------- 🥔 potato

def potato(art):
    m = dict(hi='#f4dcac', light='#e2bc80', base='#c8985a', shade='#a8763e', deep='#6e4a22', bounce='#b0844c')
    body = [(18, 62), (26, 42), (48, 30), (72, 31), (96, 38), (112, 56), (114, 78), (102, 98), (80, 108), (56, 111),
            (34, 104), (18, 86)]
    out = [shadow(art, 66, 112, 50, 5, .28)]
    out.append(path(sd(body), art.ball(m, .38, .3, .8)))
    out.append(rtone(art, body, '#8a6a2a', .25, (84, 60), 26))
    for x, y, a in ((40, 52, -20), (74, 46, 10), (92, 76, 40), (54, 86, -10), (28, 76, -60)):
        out.append(ellipse(x + .5, y + 1, 4.6, 2.4, '#4a2a0e', .75, a))
        out.append(ellipse(x, y - 1, 4, 1.3, '#f8e4b8', .7, a))
    for x, y in ((60, 64), (84, 92), (36, 64), (100, 60), (70, 98)):
        out.append(circle(x, y, 1.2, '#8a5a2a', .35))
    out.append(coat(art, body, '#f0d8a8', hl=.28, edge=.35))
    return out


# ---------------------------------------------------------------- 🥕 carrot

def carrot(art):
    m = dict(hi='#ffd0a0', light='#ffa04a', base='#f97a1a', shade='#de5c0c', deep='#a63c06', bounce='#e8681a')
    body = [(80, 30), (97, 37), (104, 52), (92, 68), (64, 90), (38, 106), (18, 117), (13, 113), (24, 101), (46, 76),
            (70, 46)]
    out = [shadow(art, 60, 118, 46, 4, .26)]
    # the leaves: three feathery fronds
    for base, tip, w, c in (((88, 36), (90, 4), 12, '#4ea534'), ((92, 38), (122, 14), 12, '#3e9a2e'),
                            ((90, 37), (112, 4), 13, '#5cb53a')):
        pts = leaf_pts(base, tip, w, bend=.06, asym=.1)
        # serrate the edges: every other side point pushed out
        ser = []
        for i, p in enumerate(pts):
            if 0 < i < len(pts) - 1 and i != len(pts) // 2:
                q = lerp(base, p, 1.25) if i % 2 else p
                ser.append(q)
            else:
                ser.append(p)
        mm = ramp(c)
        out.append(path(sd(ser, .6), art.lin([(0, mm['light']), (.6, mm['base']), (1, mm['deep'])], 0, 0, 1, 1)))
        out += line(art, [base, lerp(base, tip, .5), lerp(base, tip, .95)], 1.4, mm['hi'], .5)
    out += solid(art, body, m, lc=(.36, .3), r=.8, tint='#ffc080', hl=.42, dots=0, edge=.4)
    for t, w in ((.2, 14), (.36, 12), (.52, 10), (.68, 7), (.82, 5)):
        c = lerp((88, 44), (20, 112), t)
        a, b = (c[0] - w * .55, c[1] - w * .7), (c[0] + w * .65, c[1] + w * .5)
        out += line(art, [a, lerp(a, b, .5), b], 2, '#b84a08', .45)
        out += line(art, [(a[0] - 1, a[1] - 1.5), (b[0] - 1, b[1] - 1.5)], 1.6, '#ffd0a0', .45)
    out.append(ellipse(90, 36, 9, 4, '#e86a10', rot=-48))
    out.append(ellipse(90, 36, 6, 2.6, art.fade('#3a7a1a', .7), rot=-48))
    return out


# ---------------------------------------------------------------- 🌽 ear of corn

def corn(art):
    out = [shadow(art, 66, 120, 40, 4.5, .26)]
    parts = []
    cob = [(64, 8), (78, 14), (84, 36), (84, 70), (80, 98), (64, 108), (48, 98), (44, 70), (44, 36), (50, 14)]
    parts.append(path(sd(cob), art.lin([(0, '#ffe066'), (.5, '#f5b51e'), (1, '#c8800a')], 44, 0, 84, 0, user=True)))
    kern = art.rad([(0, '#fff6b8'), (.4, '#ffd84a'), (.85, '#f0a818'), (1, '#c87e08')], .38, .32, .7)
    for row in range(10):
        y = 17 + row * 9
        half_w = 19 if 1 < row < 9 else (13 if row in (1, 9) else 9)
        cols = 5 if half_w > 15 else (4 if half_w > 10 else 3)
        for c in range(cols):
            u = (c + .5) / cols * 2 - 1                    # -1..1 across the cob
            x = 64 + u * half_w * .9
            w = 4.6 * (1 - .45 * u * u)
            parts.append(ellipse(x, y + 1.5 * (u * u), w, 4.2, kern))
    parts.append(path(sd(cob), art.lin([(0, '#ffffff', .2), (.25, '#ffffff', 0), (.7, '#8a4a00', 0), (1, '#8a4a00', .35)],
                                       44, 0, 84, 0, user=True)))
    parts.append(coat(art, cob, '#fff0a0', hl=.38, edge=.3))
    # the husk: two green leaves wrapping the base and opening outward
    for s in (-1, 1):
        hk = [(64, 124), (64 + s * 14, 114), (64 + s * 28, 94), (64 + s * 38, 66), (64 + s * 44, 40), (64 + s * 30, 56),
              (64 + s * 20, 74), (64 + s * 8, 92), (64 - s * 2, 108)]
        mm = ramp('#5cb53a' if s < 0 else '#3e9a2e')
        parts.append(path(sd(hk, .7), art.lin([(0, mm['light']), (.6, mm['base']), (1, mm['deep'])],
                                              .5 - s * .5, 0, .5 + s * .5, 1)))
        parts += line(art, [(64 + s * 4, 116), (64 + s * 20, 88), (64 + s * 36, 52)], 1.6, mm['hi'], .45)
    front = [(66, 124), (52, 114), (48, 96), (54, 78), (66, 60), (72, 78), (78, 96), (76, 114)]
    parts += solid(art, front, ramp('#6cc040'), lc=(.35, .3), r=.85, hl=.3, edge=.3, k=.8)
    parts += line(art, [(64, 120), (63, 100), (64, 78)], 1.4, '#c8f0a0', .5)
    out.append(group(parts, 'rotate(18 64 70)'))
    return out


# ---------------------------------------------------------------- 🌶️ hot pepper

def hot_pepper(art):
    m = dict(hi='#ffa0a0', light='#ff5a50', base='#e2241e', shade='#b41414', deep='#760808', bounce='#c81c1c')
    body = [(82, 30), (97, 34), (102, 48), (92, 72), (72, 94), (46, 110), (24, 117), (12, 114), (14, 108), (30, 102),
            (52, 86), (70, 62), (78, 42)]
    out = [shadow(art, 60, 119, 44, 4, .26)]
    out += solid(art, body, m, lc=(.38, .3), r=.8, tint='#ff8a80', hl=.58, dots=1, edge=.4)
    out += line(art, [(86, 42), (82, 62), (66, 84), (40, 102)], 3, '#ffc0b0', .4)
    cap = [(76, 36), (80, 26), (92, 22), (102, 28), (104, 38), (98, 42), (90, 38), (84, 42)]
    out.append(path(sd([(x + 1, y + 3) for x, y in cap], .7), art.fade('#4a0404', .5)))
    out += solid(art, cap, ramp('#4ea534'), lc=(.35, .3), r=.85, hl=.35, edge=.3, k=.7)
    out += stem_c(art, [(92, 26), (98, 14), (108, 8)], 5.5, 4, ramp('#5a9a32'))
    out.append(ellipse(108, 8, 2.2, 1.6, '#b8d888', rot=-30))
    return out


# ---------------------------------------------------------------- 🫑 bell pepper

def bell_pepper(art):
    m = dict(hi='#c8f0a0', light='#6ccc4a', base='#2fa22e', shade='#1e8222', deep='#0c5212', bounce='#24902a')
    body = [(64, 32), (84, 25), (106, 35), (114, 58), (110, 86), (101, 107), (85, 117), (73, 111), (64, 117), (55, 111),
            (43, 117), (27, 107), (18, 86), (14, 58), (22, 35), (44, 25)]
    out = [shadow(art, 64, 120, 46, 5, .28)]
    out.append(path(sd(body), art.ball(m, .38, .3, .8)))
    for x0, x1 in ((44, 47), (84, 81)):
        out += line(art, [(x0, 30), (x0 - 6 if x0 < 64 else x0 + 6, 70), (x1, 112)], 5, '#0a4a10', .3)
    out += line(art, [(30, 44), (26, 70), (32, 96)], 4, '#d8ffb0', .35)
    out.append(coat(art, body, '#a0f080', hl=.58, dots=1, edge=.4))
    out.append(ellipse(64, 32, 16, 6, art.fade('#0a3a0a', .55)))
    out.append(ellipse(64, 30, 10, 4.5, art.lin([(0, '#7ac84a'), (1, '#2e7a24')])))
    out += stem_c(art, [(64, 30), (63, 18), (70, 9)], 8, 6, ramp('#5a9a32'))
    out.append(ellipse(70, 9, 3.2, 2.2, '#c8e898', rot=-30))
    return out


# ---------------------------------------------------------------- 🥒 cucumber

def cucumber(art):
    m = dict(hi='#8ac860', light='#3e8a2c', base='#22661c', shade='#164e14', deep='#08300a', bounce='#1e5e1a')
    out = [shadow(art, 62, 116, 52, 4.5, .26)]
    A, K, B, W = (12, 88), (46, 40), (108, 16), 16

    def P(t, k):
        x = (1 - t) ** 2 * A[0] + 2 * t * (1 - t) * K[0] + t * t * B[0]
        y = (1 - t) ** 2 * A[1] + 2 * t * (1 - t) * K[1] + t * t * B[1]
        dx = 2 * (1 - t) * (K[0] - A[0]) + 2 * t * (B[0] - K[0])
        dy = 2 * (1 - t) * (K[1] - A[1]) + 2 * t * (B[1] - K[1])
        n = math.hypot(dx, dy)
        return x - dy / n * W * k, y + dx / n * W * k
    # a long, slightly curved cucumber with rounded ends
    prof = [(t, (1 - (2 * t - 1) ** 6) ** .5) for t in (i / 14 for i in range(1, 14))]
    body = [P(0, 0)] + [P(t, w) for t, w in prof] + [P(1, 0)] + [P(t, -w) for t, w in prof[::-1]]
    out.append(path(sd(body, .7), art.tube(m, *P(.5, -1), *P(.5, 1), user=True)))
    # the paler stripes running its length
    for k in (-.5, .02, .52):
        out += line(art, [P(t, k * (1 - (2 * t - 1) ** 6) ** .5) for t in (.08, .3, .5, .7, .92)], 3.4, '#86c45a', .5)
    # the bumpy skin: small raised warts, each with a light tip
    for t, k in ((.14, -.3), (.22, .3), (.3, -.7), (.36, .6), (.42, -.15), (.5, .35), (.56, -.6), (.62, .7), (.68, -.2),
                 (.76, .4), (.82, -.55), (.88, .1), (.26, -.05), (.46, .78), (.72, -.75), (.6, .1)):
        x, y = P(t, k)
        out.append(circle(x + .5, y + .8, 1.9, '#06280a', .45))
        out.append(circle(x, y, 1.3, '#e6f6b8', .9))
    out.append(coat(art, body, '#c8f0a0', hl=.45, dots=0, edge=.35, k=.7))
    # the dried blossom end and the stem end
    bx, by = P(0, 0)
    out.append(ellipse(bx + 2.5, by - 1.5, 3.2, 2.6, art.lin([(0, '#e0c870'), (1, '#8a7030')], 0, 0, 1, 1)))
    sx, sy = P(1, 0)
    out.append(ellipse(sx - 1.5, sy + .5, 3.6, 2.6, '#6a7a30', rot=-20))
    # a cut slice in front: the dark green rim, the pale flesh, the three-chambered seed core
    cx, cy, rx, ry = 88, 90, 25, 22
    out.append(ellipse(cx + 1.5, cy + 5, rx, ry, art.lin([(0, '#22661c'), (1, '#08300a')], 0, 0, 1, 1)))
    out.append(ellipse(cx, cy, rx, ry, '#1e5a18'))
    out.append(ellipse(cx, cy, rx - 2.6, ry - 2.4, '#a8d878'))
    out.append(ellipse(cx, cy, rx - 4.2, ry - 3.9, art.rad([(0, '#f2fbd8'), (.55, '#dcf2b0'), (1, '#b4e08a')], .5, .5, .6)))
    core = []
    for i in range(3):
        a = -90 + i * 120
        core += [polar(cx, cy, 14.5, a), polar(cx, cy, 6.5, a + 60)]
    out.append(path(sd(core, .9), art.fade('#fbfff0', 1)))
    for i in range(3):
        a = -90 + i * 120
        out += line(art, [polar(cx, cy, 1, a), polar(cx, cy, 13, a)], 1.8, '#a8cc78', .7)
        for side in (-1, 1):
            for r in (5.2, 10):
                x, y = polar(cx, cy, r, a + side * 24 * (6 / r))
                out.append(ellipse(x, y, 1.8, 3.2, '#e8dc98', rot=a + 90))
                out.append(ellipse(x - .5, y - .6, .7, 1.3, WHITE, .85, rot=a + 90))
    out.append(_g(art, ellipse_pts(cx, cy, rx, ry, 32), '#e8ffb0', lambda f: ellipse(cx, cy, rx, ry, f), hl=.4, dots=1,
                  edge=.2))
    return out


# ---------------------------------------------------------------- 🫝 pickle

def pickle(art):
    m = dict(hi='#e6eca0', light='#b6c45a', base='#8a9c32', shade='#687a22', deep='#3e4c10', bounce='#7a8c2c')
    body = rot_pts([(52, 10), (66, 12), (74, 28), (76, 46), (84, 64), (84, 88), (76, 110), (60, 118), (46, 112), (40, 94),
                    (42, 74), (38, 56), (38, 32), (42, 16)], 32, (62, 64))
    out = [shadow(art, 64, 116, 44, 4, .26)]
    out.append(path(sd(body), art.ball(m, .38, .3, .8)))
    bumps = rot_pts([(50, 26), (62, 34), (52, 48), (66, 54), (54, 66), (70, 72), (56, 84), (70, 92), (58, 102), (46, 38),
                     (74, 40), (48, 80)], 32, (62, 64))
    for x, y in bumps:
        out.append(circle(x + .6, y + 1, 3.2, '#4a5a14', .4))
        out.append(circle(x, y, 2.6, art.rad([(0, '#e0eaa0'), (1, '#8a9c32')], .4, .35, .7)))
    out.append(coat(art, body, '#e0e8a0', hl=.48, dots=1, edge=.4))
    return out


# ---------------------------------------------------------------- 🥬 leafy green

def leafy_green(art):
    out = [shadow(art, 64, 122, 30, 4, .26)]
    for a, c, sc in ((-30, '#3e9a2e', .92), (30, '#3e9a2e', .92), (-10, '#4ea534', 1), (12, '#5cb53a', 1)):
        parts = []
        stalk = [(58, 124), (56, 104), (55, 84), (58, 66), (64, 60), (70, 66), (73, 84), (72, 104), (70, 124)]
        blade = [(64, 98), (50, 90), (38, 72), (32, 50), (36, 28), (48, 12), (64, 6), (80, 12), (92, 28), (96, 50),
                 (90, 72), (78, 90)]
        # a wavy, ruffled edge: push every other anchor out a little
        wav = []
        for i, p in enumerate(smooth_pts(blade, 2)):
            q = lerp((64, 52), p, 1.05 if i % 2 else .96)
            wav.append(q)
        mm = ramp(c)
        parts.append(path(sd(wav, .9), art.ball(mm, .4, .3, .8)))
        parts += line(art, [(64, 96), (63, 60), (64, 14)], 7, '#e6f6c8', .9)
        for t, s in ((.3, -1), (.45, 1), (.6, -1), (.75, 1)):
            p = (64, 96 - t * 80)
            parts += line(art, [p, (64 + s * 22, p[1] - 14)], 2, '#c8eca0', .45)
        parts.append(path(sd(stalk), art.tube(dict(hi='#ffffff', light='#ffffff', base='#eef6dc', shade='#c8deaa',
                                                     deep='#8eb070', bounce='#b8d098'), 0, 0, 1, 0)))
        parts.append(coat(art, wav, lighter(mm['light'], .3), hl=.35, edge=.35))
        out.append(group(parts, f'rotate({a} 64 124) translate(64 124) scale({sc}) translate(-64 -124)'))
    return out


# ---------------------------------------------------------------- 🥦 broccoli

def broccoli(art):
    stalk_m = dict(hi='#f0fad0', light='#cce89a', base='#a8d070', shade='#86b050', deep='#5a8030', bounce='#94bc5c')
    out = [shadow(art, 64, 121, 30, 4, .26)]
    stalk = [(52, 122), (54, 100), (46, 82), (40, 66), (52, 70), (60, 80), (64, 66), (70, 80), (78, 68), (90, 66),
             (80, 84), (74, 100), (76, 122)]
    out += solid(art, stalk, stalk_m, lc=(.35, .3), r=.85, hl=.3, edge=.3, k=.8)
    # the crown: one scalloped silhouette of florets, each floret a soft dome carved inside
    flor = [(14, 60), (20, 42), (30, 32), (40, 20), (56, 12), (72, 13), (88, 18), (100, 30), (110, 40), (116, 58),
            (108, 72), (94, 76), (80, 74), (66, 78), (50, 74), (34, 76), (20, 72)]
    m = dict(hi='#b8e890', light='#6cbc4a', base='#3a922e', shade='#287222', deep='#124a12', bounce='#2e7e26')
    scal = []
    for i in range(len(flor)):
        p, q = flor[i], flor[(i + 1) % len(flor)]
        scal.append(p)
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        scal.append(lerp((64, 52), (mx, my), .93))
    out.append(path(sd(scal, .9), art.ball(m, .38, .3, .8)))
    for x, y, r in ((36, 42, 15), (62, 32, 17), (90, 40, 15), (50, 60, 13), (80, 60, 13), (24, 60, 10), (106, 58, 10)):
        out.append(blob(art, x + r * .35, y + r * .4, r * .8, r * .7, '#0e3a0e', .35, mid=.6))
        out.append(blob(art, x - r * .3, y - r * .35, r * .55, r * .5, '#c8f0a0', .4))
    for x, y in ((30, 36), (44, 28), (58, 22), (74, 24), (86, 30), (98, 38), (40, 50), (66, 44), (92, 52), (54, 50),
                 (78, 46), (28, 54), (106, 50)):
        out.append(circle(x, y, 1.6, '#d8f8b0', .5))
    out.append(coat(art, scal, '#b0f090', hl=.35, edge=.35, k=.9))
    return out


# ---------------------------------------------------------------- 🧄 garlic

def garlic(art):
    m = dict(hi='#ffffff', light='#fffdf8', base='#f2e8da', shade='#d4c2ac', deep='#9a8068', bounce='#c8b4a0')
    out = [shadow(art, 64, 117, 50, 4.5, .28)]
    T = (55, 32)

    def clove(xc, w, y0=108):
        lb, rb = (xc - w * .5, 74), (xc + w * .5, 74)
        ls, rs = lerp(T, lb, .5), lerp(T, rb, .5)
        ls, rs = (ls[0] - w * .1 - (xc - T[0]) * .12, ls[1] - 2), (rs[0] + w * .1 - (xc - T[0]) * .12, rs[1] - 2)
        bc = lerp((xc, y0), (T[0], 108), .45)
        return [T, ls, lb, (xc - w * .38, 96), (bc[0] - w * .14, y0), (bc[0] + w * .14, y0), (xc + w * .38, 96), rb, rs]
    # the dry neck of papery skin, slightly twisted
    neck = [(49, 36), (52, 22), (53, 12), (57, 11), (59, 22), (62, 36)]
    out.append(path(sd(neck, .6), art.lin([(0, '#e8dcc8'), (.5, '#fffaf0'), (1, '#c8b494')], 0, 0, 1, 0)))
    out += line(art, [(53, 34), (55, 22), (56, 13)], 1.6, '#a08a68', .5)
    # the bulb: five cloves bulging out of one papery skin, the middle one in front
    for xc, w, y0 in ((25, 30, 104), (85, 30, 104), (38, 34, 108), (72, 34, 108), (55, 38, 110)):
        pts = clove(xc, w, y0)
        out.append(path(sd(scale_pts(pts, 1.05, (xc, 78)), .8), art.fade('#5a4030', .42)))
        out.append(path(sd(pts, .8), art.ball(m, .4, .34, .85)))
        for k in (-.22, .18):
            out += line(art, [(T[0] + k * 6, 40), (xc + k * w * .9, 70), (xc + k * w * .6, y0 - 6)], 1.8, '#b878a8', .4)
        out += line(art, [(xc - w * .3, 54), (xc - w * .34, 74), (xc - w * .26, 94)], 2.4, WHITE, .6)
    # the flat root plate and its tuft of roots
    out.append(ellipse(55, 108, 18, 3.6, art.lin([(0, '#d8c09a'), (1, '#a88a62')], 0, 0, 0, 1)))
    for a in range(-36, 37, 12):
        out += line(art, [(55 + a * .4, 109), (55 + a * .55, 116), (55 + a * .8, 122)], 2, '#a8906a', .85)
    # one loose clove beside the bulb: pointed tip, curved back, the brownish base
    cl = [(117, 80), (110, 86), (99, 96), (96, 108), (102, 117), (112, 117), (118, 108), (120, 94)]
    out.append(path(sd(cl, .8), art.ball(m, .45, .35, .85)))
    out.append(rtone(art, cl, '#c890b8', .45, (112, 106), 16))
    out += line(art, [(116, 84), (113, 98), (114, 112)], 1.6, '#b878a8', .45)
    out.append(ellipse(107, 116, 7, 2.2, '#b8986c'))
    out.append(coat(art, cl, '#ffffff', hl=.35, edge=.3, dots=0))
    return out


# ---------------------------------------------------------------- 🧅 onion

def onion(art):
    m = dict(hi='#ffe0a8', light='#f0b060', base='#d88a34', shade='#b0661e', deep='#723e0c', bounce='#c07428')
    body = [(64, 8), (69, 22), (84, 38), (106, 60), (108, 88), (90, 109), (64, 115), (38, 109), (20, 88), (22, 60),
            (44, 38), (59, 22)]
    out = [shadow(art, 64, 117, 42, 4.5, .28)]
    out.append(path(sd(body), art.ball(m, .38, .38, .82)))
    out.append(rtone(art, body, '#9a3a5a', .3, (90, 96), 26))
    for x1 in (30, 46, 64, 82, 98):
        out += line(art, [(64, 20), ((64 + x1) / 2 + (x1 - 64) * .55, 64), (64 + (x1 - 64) * .6, 110)], 2.4, '#7a3a0a', .6)
    out.append(coat(art, body, '#ffd090', hl=.5, dots=1, edge=.4))
    out.append(path(sd([(60, 22), (61, 10), (64, 2), (67, 10), (68, 22)], .8), art.lin([(0, '#c8a070'), (1, '#8a6038')],
                                                                                       0, 0, 1, 0)))
    for a in range(-36, 37, 12):
        out += line(art, [(64 + a * .3, 112), (64 + a * .5, 121)], 1.8, '#c8b088', .8)
    return out


# ---------------------------------------------------------------- 🥜 peanuts

def _peanut(cx, cy, L, W, a):
    pts = []
    for i in range(24):
        t = i / 24 * 2 * math.pi
        x = math.cos(t) * L / 2
        u = abs(math.cos(t))
        w = W / 2 * (.78 + .22 * math.cos(2 * math.pi * (x / L * 2)) ** 1) * (1 - .06 * (x > 0))
        w = W / 2 * (1 - .34 * math.exp(-((x / (L * .11)) ** 2))) * (1 + .05 * (x < 0))
        y = math.sin(t) * w
        pts.append((x, y))
    return rot_pts([(cx + x, cy + y) for x, y in pts], a, (cx, cy))


def peanuts(art):
    m = dict(hi='#fff0cc', light='#f0d29a', base='#d8b070', shade='#b88c4c', deep='#7a5428', bounce='#c49a5a')
    out = [shadow(art, 64, 116, 50, 5, .26)]
    for cx, cy, a, mm in ((50, 50, -40, m), (76, 84, 18, m)):
        body = _peanut(cx, cy, 82, 36, a)
        out.append(path(sd([(x + 2, y + 4) for x, y in body]), art.fade('#3a2008', .55)))
        out.append(path(sd(body), art.ball(mm, .38, .3, .8)))
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        for i in range(-3, 4):
            for j in (-1, 0, 1):
                u, v = i * 11, j * 9 * (1 - .3 * math.exp(-(i / 1.2) ** 2))
                if abs(i) == 3 and j:
                    continue
                x, y = cx + u * ca - v * sa, cy + u * sa + v * ca
                out.append(ellipse(x, y, 3.6, 2.6, '#b48a50', .35, a))
        wx, wy = cx, cy
        out += line(art, [(wx - 13 * sa * -1 - 0, wy - 13 * ca), (wx, wy), (wx + 13 * sa, wy + 13 * ca)], 2.4, '#8a6030', .35)
        out.append(coat(art, body, '#fff0c8', hl=.3, edge=.3))
    return out


# ---------------------------------------------------------------- 🫘 beans

def beans(art):
    m = dict(hi='#f0a090', light='#c8564a', base='#a2302a', shade='#80201e', deep='#4e0e0c', bounce='#8e2824')
    out = [shadow(art, 64, 112, 52, 5, .26)]
    kidney = [(-31, 1), (-28, -10), (-16, -17), (0, -18.5), (16, -17), (28, -10), (31, 1), (25, 12), (13, 16), (0, 11),
              (-13, 16), (-25, 12)]
    for cx, cy, a, s in ((42, 50, -28, .95), (88, 54, 30, .92), (62, 88, -6, 1.05)):
        body = rot_pts([(cx + x * s, cy + y * s) for x, y in kidney], a, (cx, cy))
        out.append(path(sd([(x + 1, y + 2.5) for x, y in body]), art.fade('#2a0606', .45)))
        out.append(path(sd(body), art.ball(m, .38, .3, .78)))
        out.append(coat(art, body, '#ff9a8a', hl=.55, dots=1, edge=.4))
        h = rot_pts([(cx, cy + 10.5 * s)], a, (cx, cy))[0]
        out.append(ellipse(h[0], h[1], 4.5 * s, 1.8 * s, '#f6eee0', rot=a))
        out.append(ellipse(h[0], h[1] + .3, 2.6 * s, .7 * s, '#c8a890', rot=a))
    return out


# ---------------------------------------------------------------- 🌰 chestnut

def chestnut(art):
    m = dict(hi='#e8a070', light='#b0582e', base='#8a3a1a', shade='#6a2810', deep='#3e1406', bounce='#7a3216')
    body = [(64, 16), (78, 28), (102, 50), (110, 78), (99, 102), (64, 113), (29, 102), (18, 78), (26, 50), (50, 28)]
    out = [shadow(art, 64, 115, 44, 5, .28)]
    out.append(path(sd(body), art.ball(m, .38, .3, .8)))
    base = clip(smooth_pts(r1(body), 5), [(0, 88), (128, 82), (128, 128), (0, 128)])
    base_pts = [(x, y) for x, y in base]
    out.append(path(poly_d(r1(base_pts)), art.lin([(0, '#e8d0a8'), (1, '#b89870')], 0, 0, 0, 1)))
    out.append(path(poly_d(r1([(20, 86), (60, 82), (108, 80), (108, 84), (60, 87), (20, 90)])), '#5a2a10', .3))
    for x, y in ((40, 96), (54, 100), (70, 99), (86, 95), (62, 92)):
        out.append(circle(x, y, 1.1, '#9a7a50', .5))
    out += line(art, [(40, 40), (34, 60), (36, 76)], 3, '#d88a5a', .4)
    out.append(coat(art, body, '#e89a70', hl=.5, dots=1, edge=.35))
    out.append(path(sd([(60, 20), (62, 8), (64, 4), (67, 9), (68, 20)], .8), '#d8c098'))
    return out


# ---------------------------------------------------------------- 🫚 ginger root

def ginger(art):
    m = dict(hi='#fff0c8', light='#f0d29a', base='#d8b070', shade='#b88c4c', deep='#7a5428', bounce='#c49a5a')
    body = [(14, 84), (18, 70), (30, 64), (36, 46), (44, 34), (54, 36), (56, 52), (64, 60), (70, 40), (78, 24), (90, 22),
            (94, 34), (88, 54), (98, 58), (110, 52), (118, 60), (114, 74), (100, 84), (88, 96), (70, 102), (54, 98),
            (40, 104), (26, 102), (16, 94)]
    out = [shadow(art, 66, 108, 52, 5, .26)]
    out.append(path(sd(body), art.ball(m, .4, .3, .85)))
    out.append(rtone(art, body, '#8a5a24', .35, (70, 96), 34, sx=1.4))
    for pts in (([40, 50], [50, 52]), ([76, 36], [88, 40]), ([30, 74], [34, 92]), ([62, 74], [64, 94]),
                ([86, 66], [90, 86]), ([104, 62], [106, 76]), ([48, 70], [50, 96])):
        a, b = pts
        out += line(art, [tuple(a), tuple(b)], 2, '#9a6a34', .45)
    # the cut ends of two fingers show the juicy yellow flesh
    for cx, cy, rx, ry, rot in ((84, 23.5, 6.5, 3.4, -10), (113, 56, 5.6, 3.2, 40)):
        out.append(ellipse(cx, cy, rx, ry, art.rad([(0, '#fff6b0'), (.7, '#f0d060'), (1, '#c8a040')]), rot=rot))
    out.append(coat(art, body, '#fff0c8', hl=.3, edge=.3))
    return out


# ---------------------------------------------------------------- 🫛 pea pod

def pea_pod(art):
    pod_m = dict(hi='#d8f8a8', light='#9ad85a', base='#62b236', shade='#44922a', deep='#1e5a14', bounce='#52a02e')
    out = [shadow(art, 64, 116, 52, 4.5, .26)]
    back = [(10, 96), (22, 84), (46, 66), (74, 46), (100, 28), (116, 18), (114, 30), (100, 50), (74, 76), (46, 96),
            (24, 106)]
    out.append(path(sd(back), art.lin([(0, pod_m['shade']), (1, pod_m['deep'])], 0, 0, 1, 1)))
    inner = [(16, 96), (30, 86), (54, 70), (80, 52), (108, 28), (106, 38), (88, 62), (62, 82), (38, 96), (22, 102)]
    out.append(path(sd(inner), art.lin([(0, '#d8f4a8'), (1, '#9ad06a')], 0, 0, 1, 1)))
    for i, (x, y) in enumerate([(30, 88), (46, 77), (62, 66), (78, 54), (94, 42)]):
        r = 9.5 - abs(i - 2) * .6
        out.append(circle(x + 1.5, y + 2.5, r, art.fade('#1e5a14', .45)))
        out += sphere(art, x, y, r, dict(hi='#e8ffc0', light='#a8e060', base='#6cbc3a', shade='#4a9a2a', deep='#22601a',
                                         bounce='#5aa832'), hl=.5, dots=1, edge=.3)
    front = [(10, 98), (26, 98), (50, 88), (78, 68), (104, 44), (117, 20), (118, 32), (106, 56), (80, 82), (50, 100),
             (24, 108)]
    out += solid(art, front, pod_m, lc=(.35, .3), r=.85, hl=.4, edge=.35)
    out += line(art, [(20, 104), (50, 96), (80, 78), (110, 44)], 2, '#d8f8a8', .55)
    out += stem_c(art, [(117, 20), (120, 12), (116, 6)], 4, 3, ramp('#5a9a32'))
    return out


# ---------------------------------------------------------------- 🍄‍🟫 brown mushroom

def brown_mushroom(art):
    cap_m = dict(hi='#e8c8a0', light='#c08a5a', base='#9a6234', shade='#7a4622', deep='#4a2810', bounce='#8a5630')
    stem_m = dict(hi='#ffffff', light='#fffaf0', base='#f0e4d0', shade='#d4c0a4', deep='#a08a6a', bounce='#c8b498')
    out = [shadow(art, 64, 120, 34, 4.5, .3)]
    st = [(48, 70), (80, 70), (82, 92), (88, 112), (78, 120), (50, 120), (40, 112), (46, 92)]
    out.append(path(sd(st, .8), art.tube(stem_m, 40, 0, 88, 0, user=True)))
    out.append(path(sd(st, .8), art.lin([(0, '#6a4a2a', .45), (.3, '#6a4a2a', 0)], 0, 70, 0, 100, user=True)))
    # the gills under the cap, seen from a little below the rim
    out.append(ellipse(64, 72, 50, 9, art.lin([(0, '#8a6a4a'), (1, '#e8d8c0')])))
    for i in range(-6, 7):
        x = 64 + i * 7.4
        out += line(art, [(64 + i * 2.5, 68), (x, 78)], 1.2, '#6a4a2a', .45)
    cap = [(10, 72), (14, 50), (32, 28), (64, 18), (96, 28), (114, 50), (118, 72), (108, 76), (64, 72), (20, 76)]
    out.append(path(sd(cap, .9), art.ball(cap_m, .38, .26, .85)))
    for x, y in ((44, 40), (76, 34), (92, 52), (58, 54), (32, 58), (100, 64)):
        out.append(ellipse(x, y, 3, 1.8, '#d8b890', .45, -15))
    out.append(path(sd(cap, .9), art.lin([(0, '#3a1e08', 0), (.8, '#3a1e08', 0), (1, '#3a1e08', .35)], 0, 18, 0, 76,
                                         user=True)))
    out.append(coat(art, cap, '#e8c098', hl=.38, edge=.35, k=.9))
    return out


# ---------------------------------------------------------------- 🫜 root vegetable

def root_vegetable(art):
    m = dict(hi='#f0a0c8', light='#c8487e', base='#9a1e52', shade='#76123e', deep='#440622', bounce='#8a1a4a')
    out = [shadow(art, 64, 120, 34, 4, .26)]
    for base, tip, w, c in (((60, 52), (30, 10), 18, '#3e9a2e'), ((68, 52), (100, 8), 18, '#3e9a2e'),
                            ((64, 50), (66, 4), 20, '#5cb53a')):
        out += stem_c(art, [base, lerp(base, tip, .3)], 4, 3, ramp('#c8285a'))
        lp = leaf_pts(lerp(base, tip, .25), tip, w, bend=.06, asym=.12)
        mm = ramp(c)
        out.append(path(sd(lp, .9), art.lin([(0, mm['light']), (.6, mm['base']), (1, mm['deep'])], 0, 0, 1, 1)))
        out += line(art, [lerp(base, tip, .25), lerp(base, tip, .6), lerp(base, tip, .95)], 2.2, '#d84a7a', .8)
    body = [(64, 50), (84, 52), (102, 66), (106, 86), (96, 104), (78, 114), (68, 118), (65, 126), (62, 118), (50, 114),
            (32, 104), (22, 86), (26, 66), (44, 52)]
    out.append(path(sd(body), art.ball(m, .38, .3, .8)))
    for y, w in ((80, 30), (96, 24)):
        out += line(art, [(64 - w, y - 4), (64, y + 2), (64 + w, y - 4)], 1.6, '#5a0a2a', .3)
    out.append(coat(art, body, '#f080b0', hl=.5, dots=1, edge=.4))
    out.append(ellipse(64, 53, 9, 3.4, art.fade('#3a0418', .5)))
    return out


DRAW = {
    '1f951': avocado,
    '1f346': eggplant,
    '1f954': potato,
    '1f955': carrot,
    '1f33d': corn,
    '1f336': hot_pepper,
    '1fad1': bell_pepper,
    '1f952': cucumber,
    '1fadd': pickle,
    '1f96c': leafy_green,
    '1f966': broccoli,
    '1f9c4': garlic,
    '1f9c5': onion,
    '1f95c': peanuts,
    '1fad8': beans,
    '1f330': chestnut,
    '1fada': ginger,
    '1fadb': pea_pod,
    '1f344-200d-1f7eb': brown_mushroom,
    '1fadc': root_vegetable,
}
