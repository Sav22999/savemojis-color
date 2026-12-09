"""SavEmojis Color 3D (style B) — bugs, spiders, worms and the microbe. Real anatomy: insects have head, thorax and
abdomen, six jointed legs on the thorax, antennae; spiders and the scorpion eight legs on the cephalothorax. Each body
section is one organic volume; they meet with soft shadows. Legs are thin dark bands with angular knees."""

from sets3d._animals_k import *  # noqa: F401,F403

LEG = '#241c18'


def jleg(art, pts, w0, w1, fill=LEG, op=None, knees=True):
    """A jointed leg: a tapering band through the joints (angular at the knees), small round joints."""
    out = [path(poly_d(r1(strip_pts(pts, w0, w1))), fill, op)]
    if knees:
        n = len(pts)
        for i, p in enumerate(pts[1:-1], 1):
            w = w0 + (w1 - w0) * i / (n - 1)
            out.append(circle(p[0], p[1], w * .55, fill, op))
    return out


def banded(art, pts, p0, p1, bands, k=1.0):
    """A silhouette filled with bands across the axis p0 → p1: bands = [(t0, t1, colour), ...] covering 0..1."""
    stops = []
    for i, (t0, t1, c) in enumerate(bands):
        e = .025 if 0 < t0 else 0
        stops += [(min(1, t0 + e), c), (max(0, t1 - (.025 if t1 < 1 else 0)), c)]
    return path(sd(pts, k), art.lin(stops, p0[0], p0[1], p1[0], p1[1], user=True))


def volume(art, pts, light, dark, r=30, lop=.35, dop=.45, k=1.0):
    """Roundness over a flat-filled silhouette: a soft light at `light`, a soft shade at `dark`."""
    return [rtone(art, pts, WHITE, lop, light, r * .8, k), rtone(art, pts, '#1a0e06', dop, dark, r, k, mid=.6)]


@marked('wing')
def wing(art, pts, tint='#dff0ff', edge='#7d94ad', op=.55, veins=()):
    """A translucent insect wing: a faint darker edge, a pale glassy fill lit from the top left, a few soft veins."""
    out = [path(sd(pts), edge, op * .55),
           path(sd([(x * .96 + c * .04, y * .96 + d * .04) for (x, y), (c, d) in zip(pts, [_mid(pts)] * len(pts))]),
                art.lin([(0, WHITE, op + .2), (.5, tint, op), (1, tint, op * .7)], 0, 0, 1, 1))]
    for v in veins:
        out.append(strip(art, v, 1.1, .5, edge, .5))
    return out


def grow(pts, c, k):
    """The anchors scaled by k around c (to make a defining part bigger)."""
    return [(c[0] + (x - c[0]) * k, c[1] + (y - c[1]) * k) for x, y in pts]


def _mid(pts):
    return sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)


# ---------------------------------------------------------------- 🐞 lady beetle (seven-spot ladybird, from above)

def lady_beetle(art):
    red = mat('#ea1c26', hi='#ff8a80')
    black = mat('#26211e', hi='#6e6660')
    out = [shadow(art, 64, 117, 40, 5, .25)]
    for s in (-1, 1):
        for leg in ([(54, 46), (42, 40), (36, 28)], [(48, 62), (24, 58), (12, 67)], [(50, 80), (25, 95), (18, 111)]):
            out += jleg(art, X(leg, s), 3.6, 2.2)
        out.append(strip(art, X([(58, 23), (52, 15), (47, 12)], s), 1.8, 1.4, LEG))
        out.append(circle(64 + s * -17, 11.5, 2.3, LEG))
    head = [(64, 17), (73, 19), (77, 27), (71, 34), (57, 34), (51, 27), (55, 19)]
    out += solid(art, head, black, (.4, .3), .8, glass=False)
    pron = [(64, 29), (80, 31), (89, 39), (87, 48), (64, 51), (41, 48), (39, 39), (48, 31)]
    out += solid(art, pron, black, (.4, .3), .8, glass=False)
    for s in (-1, 1):
        out.append(path(sd(X([(46, 36), (52, 35), (54, 42), (47, 45), (42, 42)], s)), '#f4f0e8'))
    shell = [(64, 43), (84, 44), (98, 54), (106, 72), (102, 94), (88, 110), (64, 117), (40, 110), (26, 94), (22, 72),
             (30, 54), (44, 44)]
    out += solid(art, shell, red, (.38, .26), .82, glass=False)
    spot = art.rad([(0, '#3a302c'), (.7, '#1e1816'), (1, '#140e0c')], .4, .35, .7)
    out.append(path(sd([(54, 44), (74, 44), (71, 55), (64, 59), (57, 55)]), spot))
    for s in (-1, 1):
        for x, y, rx, ry in ((43, 65, 10.5, 10), (35, 90, 8.5, 8.5), (54, 102, 8.5, 8)):
            out.append(ellipse(64 + s * (x - 64), y, rx, ry, spot))
    out.append(rect(63.1, 46, 1.8, 70, .9, '#7a0e14', .85))
    out.append(coat(art, shell, '#ff9a90', hl=.55, dots=1))
    return out


# ---------------------------------------------------------------- 🐝 honeybee (side view, flying left)

def honeybee(art):
    yellow, black = '#ffbc12', '#22170f'
    fuzz = mat('#d99a30', hi='#ffe0a0')
    dark = mat('#33241a', hi='#7a6050')
    out = []
    # far legs (behind), near legs come after the body
    for leg in ([(36, 74), (36, 86), (30, 94)], [(48, 76), (54, 88), (50, 98)], [(60, 74), (72, 86), (72, 100)]):
        out += jleg(art, [(x + 4, y - 2) for x, y in leg], 2.8, 1.8, '#5a463a')
    abd = [(60, 58), (76, 50), (96, 53), (110, 62), (117, 73), (112, 84), (98, 90), (80, 90), (65, 82), (58, 70)]
    out.append(banded(art, abd, (62, 62), (117, 80), [(0, .18, yellow), (.18, .37, black), (.37, .51, yellow),
                                                      (.51, .69, black), (.69, .81, yellow), (.81, 1, black)]))
    out += volume(art, abd, (78, 58), (98, 94), 34, .16, .35)
    out.append(coat(art, abd, '#ffe08a', hl=.35))
    out.append(path(sd([(115, 72), (122, 75), (115, 78)], k=.4), black))
    thorax = [(42, 46), (56, 43), (68, 52), (69, 68), (60, 79), (45, 78), (36, 67), (35, 54)]
    out += solid(art, thorax, fuzz, (.4, .3), .8, '#ffd890', hl=.3)
    head = [(23, 54), (33, 49), (41, 56), (43, 68), (37, 79), (27, 81), (18, 74), (16, 63)]
    out += solid(art, head, dark, (.4, .3), .8, glass=False)
    out.append(ellipse(31, 62, 6, 9.5, art.rad([(0, '#5a4a40'), (.6, '#1e1612'), (1, '#0a0605')], .4, .3, .7), rot=8))
    out.append(ellipse(29, 57, 2.2, 3, WHITE, .7, 8))
    out.append(strip(art, [(28, 51), (28, 39), (19, 30)], 1.8, 1.4, '#4a3a30'))
    out.append(strip(art, [(24, 51), (21, 40), (11, 33)], 2, 1.5, black))
    for leg in ([(30, 78), (27, 90), (20, 98)], [(46, 79), (48, 93), (42, 103)], [(58, 78), (68, 93), (64, 108)]):
        out += jleg(art, leg, 3.2, 2, LEG)
    out.append(ellipse(67, 96, 4, 5.5, art.ball(mat('#f2a020', hi='#ffe08a'), .4, .3, .8), rot=-20))   # pollen basket
    # two wings each side, folded back over the abdomen: forewing big, hindwing small
    fw = grow([(54, 46), (66, 30), (84, 17), (100, 13), (106, 19), (98, 30), (78, 41), (60, 49)], (56, 48), 1.18)
    out += wing(art, grow([(62, 49), (78, 40), (94, 35), (102, 39), (94, 46), (72, 51)], (62, 50), 1.18),
                '#d8ecff', '#5f7c9c', .62)
    out += wing(art, fw, '#d8ecff', '#5f7c9c', .62, veins=(grow([(58, 46), (80, 28), (100, 17)], (56, 48), 1.18),))
    return out


# ---------------------------------------------------------------- 🐜 ant (side view, walking left)

def ant(art):
    body = mat('#3a2018', hi='#9a6a50')
    out = []
    far = '#6a5048'
    for leg in ([(50, 66), (44, 80), (36, 94), (33, 99)], [(60, 68), (64, 84), (60, 100)], [(68, 68), (82, 82), (88, 100)]):
        out += jleg(art, [(x + 5, y - 3) for x, y in leg], 3.2, 2, far)
    gaster = grow([(84, 58), (100, 51), (116, 56), (123, 69), (117, 82), (101, 87), (86, 81), (80, 70)], (104, 70), 1.06)
    out += solid(art, gaster, body, (.38, .3), .8, '#c08870', hl=.45, dots=1)
    node = [(73, 63), (78, 55), (82, 62), (79, 70), (74, 69)]
    out += solid(art, node, body, (.4, .3), .8, glass=False)
    thorax = [(44, 58), (56, 53), (68, 57), (75, 64), (70, 70), (56, 70), (46, 68)]
    out += solid(art, thorax, body, (.4, .3), .8, glass=False)
    out.append(strip(art, [(34, 48), (33, 30)], 2.6, 2.3, far))      # the far antenna, elbowed, behind the head
    out.append(strip(art, [(33, 30), (24, 22), (16, 20)], 2.3, 2.8, far))
    head = grow([(18, 51), (31, 46), (42, 52), (46, 62), (40, 72), (28, 74), (18, 68), (13, 59)], (32, 62), 1.1)
    out += solid(art, head, body, (.4, .3), .8, '#c08870', hl=.35)
    out.append(path(sd([(16, 66), (8, 70), (5, 76), (10, 75), (18, 71)], k=.6), '#2a160e'))
    out += dot_eye(art, 30, 56, 3.4)
    out.append(strip(art, [(27, 48), (23, 32)], 3, 2.6, LEG))
    out.append(strip(art, [(23, 32), (14, 26), (6, 25)], 2.6, 3.2, LEG))
    for leg in ([(48, 68), (40, 82), (31, 96), (27, 100)], [(58, 70), (61, 86), (55, 102)], [(68, 69), (81, 84), (86, 103)]):
        out += jleg(art, leg, 3.8, 2.3)
    return out


# ---------------------------------------------------------------- 🪲 beetle (a metallic green scarab, from above)

def beetle(art):
    green = mat('#16855a', hi='#b4ffd8', deep='#06301f')
    out = [shadow(art, 66, 117, 38, 5, .22)]
    g = []
    for s in (-1, 1):
        for leg in ([(54, 40), (40, 30), (34, 16), (30, 12)], [(50, 60), (30, 58), (16, 68), (12, 70)],
                    [(52, 78), (32, 92), (24, 110), (22, 114)]):
            g += jleg(art, X(leg, s), 3.8, 2.2)
        g.append(strip(art, X([(59, 18), (54, 10), (52, 7)], s), 1.8, 1.4, LEG))
        g.append(ellipse(64 + s * -12.5, 6, 2.6, 3.4, LEG, rot=s * 20))
    head = [(64, 12), (72, 14), (75, 22), (70, 28), (58, 28), (53, 22), (56, 14)]
    g += solid(art, head, green, (.4, .3), .8, glass=False)
    pron = [(64, 24), (80, 26), (90, 34), (92, 46), (84, 52), (64, 54), (44, 52), (36, 46), (38, 34), (48, 26)]
    g += solid(art, pron, green, (.38, .28), .8, '#9ab8ff', hl=.5, dots=1)
    shell = [(64, 50), (84, 51), (94, 62), (96, 82), (90, 102), (78, 114), (64, 118), (50, 114), (38, 102), (32, 82),
             (34, 62), (44, 51)]
    g += solid(art, shell, green, (.36, .26), .82, glass=False)
    for s in (-1, 1):
        g.append(strip(art, X([(54, 60), (49, 80), (52, 100)], s), 1.4, .6, '#0c4a30', .22))
    g.append(rect(63.1, 52, 1.8, 65, .9, '#063020', .85))
    g.append(coat(art, shell, '#8ab0ff', hl=.55, dots=1))
    # the metallic shine of the elytra: a bright streak on each wing case
    g.append(spec(art, 50, 76, 4.5, 19, 6, 1))
    g.append(strip(art, [(47, 66), (45, 80), (49, 96)], 3.4, 1, WHITE, .45))
    g.append(spec(art, 78, 72, 3.4, 14, 6, .7))
    g.append(spec(art, 54, 34, 7, 3, -20, .9))
    out.append(group(g, 'rotate(-16 64 66)'))
    return out


# ---------------------------------------------------------------- 🪳 cockroach (from above, long antennae)

def cockroach(art):
    brown = mat('#8c4218', hi='#e0a06a', deep='#341404')
    out = [shadow(art, 64, 116, 34, 5, .22)]
    g = []
    for s in (-1, 1):
        for leg in ([(56, 40), (42, 34), (34, 22)], [(52, 58), (32, 60), (18, 72), (12, 74)],
                    [(54, 76), (36, 94), (28, 114), (26, 120)]):
            g += jleg(art, X(leg, s), 3.4, 1.8, '#4a2410')
        g.append(strip(art, X([(60, 22), (48, 10), (28, 4), (10, 10), (3, 26)], s), 2.8, 1.4, '#3e1c0a'))
        g.append(strip(art, X([(60, 112), (56, 120), (54, 124)], s), 2.4, 1, '#4a2410'))
    g.append(solid(art, [(64, 18), (71, 20), (73, 27), (64, 31), (55, 27), (57, 20)], mat('#3a2010'), glass=False))
    pron = [(64, 23), (80, 25), (88, 34), (86, 44), (64, 48), (42, 44), (40, 34), (48, 25)]
    g.append(path(sd(pron), art.rad([(0, '#3a1e0e'), (.55, '#5a2e14'), (.85, '#c88a4a'), (1, '#a86a30')], .5, .55, .55)))
    wings = [(64, 44), (80, 44), (88, 58), (88, 84), (82, 104), (70, 116), (64, 118), (58, 116), (46, 104), (40, 84),
             (40, 58), (48, 44)]
    g += solid(art, wings, brown, (.38, .28), .82, glass=False)
    # the two forewings overlap a little along a slanting line
    g.append(path(sd([(64, 46), (68, 70), (70, 100), (67, 116), (64, 117)], k=.6), '#4a2008', .35))
    g.append(coat(art, wings, '#ffb070', hl=.5, dots=1))
    g.append(coat(art, pron, '#ffb070', hl=.4, dots=0))
    out.append(group(g, 'rotate(14 64 70)'))
    return out


# ---------------------------------------------------------------- 🦗 cricket (side view, looking left)

def cricket(art):
    green = mat('#6aa83a', hi='#d0f09a', deep='#2a5a14')
    far = '#4a7a2a'
    out = [shadow(art, 66, 110, 46, 4, .2)]
    # far legs and the far hind leg, darker, behind the body
    for leg in ([(36, 80), (34, 94), (28, 102)], [(48, 82), (52, 96), (48, 104)]):
        out += jleg(art, [(x + 4, y - 2) for x, y in leg], 2.6, 1.6, far)
    out.append(path(sd(limb([(70, 74), (86, 56), (103, 40)], [14, 11, 6])), far))
    out += jleg(art, [(105, 40), (104, 76), (112, 104), (118, 106)], 3.4, 2.4, far)
    for a in ([(22, 54), (40, 26), (76, 10), (120, 8)], [(24, 55), (48, 30), (90, 18), (124, 20)]):
        out.append(strip(art, a, 2.6, 1.2, '#2e4e14'))
    body = [(14, 66), (20, 54), (32, 49), (46, 50), (62, 52), (82, 56), (100, 62), (114, 69), (119, 76), (111, 82), (90, 84),
            (66, 84), (48, 84), (34, 82), (22, 78)]
    out += solid(art, body, green, (.36, .3), .82, '#d8ffa0', hl=.4)
    # the saddle of the pronotum, the folded forewings with a vein or two
    out.append(path(sd([(34, 50), (48, 50), (56, 54), (54, 68), (40, 70), (32, 64)]), green['light'], .35))
    out.append(path(sd([(54, 54), (80, 56), (102, 62), (118, 72), (100, 72), (76, 68), (56, 64)]),
                    art.lin([(0, '#4a8a26'), (1, '#3a6e1c')])))
    out.append(strip(art, [(58, 60), (84, 63), (112, 71)], 1.2, .6, '#c8ec90', .7))
    out += dot_eye(art, 25, 60, 4.2)
    out.append(path(sd([(14, 66), (18, 74), (14, 78), (11, 72)]), '#4a7a2a'))
    # near legs; the big jumping hind leg: thick femur up to the knee, thin tibia down
    for leg in ([(32, 80), (28, 94), (20, 103)], [(44, 83), (46, 97), (40, 106)]):
        out += jleg(art, leg, 3, 2, '#3e6a20')
    fem = limb([(60, 80), (80, 60), (100, 42)], [18, 14, 7])
    out += solid(art, fem, green, (.4, .3), .85, '#d8ffa0', hl=.35)
    out.append(strip(art, [(68, 76), (84, 60), (98, 46)], 2.6, .8, '#3e6a20', .5))
    out += jleg(art, [(101, 41), (98, 78), (106, 104), (115, 106)], 3.8, 2.6, '#3e6a20')
    return out


# ---------------------------------------------------------------- 🕷️ spider (from above, eight legs on the cephalothorax)

def spider(art):
    body = mat('#2f2723', hi='#857468')
    out = [shadow(art, 64, 116, 30, 4, .2)]
    for s in (-1, 1):
        for leg in ([(58, 44), (38, 26), (30, 14), (26, 6)], [(56, 49), (30, 36), (14, 38), (6, 42)],
                    [(56, 55), (30, 60), (16, 74), (10, 82)], [(58, 59), (40, 78), (32, 100), (30, 110)]):
            out += jleg(art, X(leg, s), 6, 2.8, '#262220')
        out.append(path(sd(X([(60, 34), (55, 26), (52, 22), (57, 24), (62, 32)], s)), '#2a221e'))
    ceph = [(64, 30), (73, 33), (77, 44), (74, 57), (64, 62), (54, 57), (51, 44), (55, 33)]
    out += solid(art, ceph, body, (.4, .3), .8, '#a89080', hl=.35)
    for s in (-1, 1):
        out += [glint(64 + s * 3.5, 35, 1.6, .85), glint(64 + s * 7, 38, 1.2, .7)]
    abd = [(64, 58), (80, 62), (88, 76), (86, 94), (76, 108), (64, 112), (52, 108), (42, 94), (40, 76), (48, 62)]
    out += solid(art, abd, body, (.4, .3), .8, glass=False)
    # a pale folium on the back (as on a garden spider), soft
    out.append(path(sd([(64, 66), (72, 72), (70, 84), (76, 92), (64, 106), (52, 92), (58, 84), (56, 72)]),
                    art.lin([(0, '#c8a88a', .55), (1, '#c8a88a', .15)])))
    out.append(coat(art, abd, '#a89080', hl=.45, dots=1))
    return out


# ---------------------------------------------------------------- 🕸️ spider web

def spider_web(art):
    import math as m
    cx, cy = 62, 60
    thread = art.lin([(0, '#8e9cb2'), (1, '#5a6880')])
    out = []
    spokes = [(-90, 62), (-45, 76), (0, 62), (45, 76), (90, 66), (135, 78), (180, 60), (-135, 78)]
    ends = []
    for a, r in spokes:
        e = polar(cx, cy, r, a)
        e = (max(2, min(126, e[0])), max(2, min(126, e[1])))
        ends.append(e)
        out.append(path(poly_d(r1(strip_pts([(cx, cy), e], 3.6, 2.6))), thread))
    # the spiral: rings sagging between the spokes, each one thin band (evenodd: outer and inner curve)
    for r in (11, 21, 31, 41, 51):
        def ring(rr):
            pts = []
            for i in range(len(spokes)):
                a0 = spokes[i][0]
                a1 = a0 + (spokes[(i + 1) % len(spokes)][0] - a0) % 360
                p0, p1 = polar(cx, cy, rr, a0), polar(cx, cy, rr, a1)
                c = polar(cx, cy, rr * .86, (a0 + a1) / 2)
                pts += bezier_pts(p0, c, p1, n=5)[:-1]
            return r1(pts)
        d = poly_d(ring(r + 1.5)) + poly_d(ring(r - 1.5))
        out.append(path(d, thread, evenodd=True))
    out.append(circle(cx, cy, 2.6, '#8a96aa'))
    for x, y, rr in ((cx + 31, cy - 20, 2.6), (cx - 26, cy + 36, 2.2)):
        out.append(circle(x, y, rr, art.rad([(0, '#ffffff'), (.6, '#cfe6ff'), (1, '#8ab0d8')], .4, .35, .7)))
        out.append(glint(x - rr * .3, y - rr * .35, rr * .35))
    return out


# ---------------------------------------------------------------- 🦂 scorpion (from above, tail arched over)

def scorpion(art):
    amber = mat('#c4802c', hi='#ffd890', deep='#6a3a0a')
    leg = '#8a5418'
    out = [shadow(art, 62, 118, 40, 4, .2)]
    for s in (-1, 1):
        for lg in ([(58, 44), (40, 40), (30, 50), (26, 56)], [(58, 52), (38, 54), (28, 66), (24, 72)],
                   [(58, 60), (40, 68), (32, 82), (30, 88)], [(58, 68), (44, 82), (40, 98), (38, 104)]):
            out += jleg(art, X(lg, s), 3.6, 2, leg)
        # the pedipalps: arm, then the big claw
        arm = limb(X([(58, 34), (44, 30), (34, 22)], s), [6, 6, 7])
        out += solid(art, arm, amber, (.4, .3), .85, glass=False)
        claw = X([(36, 30), (26, 29), (19, 21), (16, 11), (18, 3), (22, 8), (25, 15), (27, 8), (31, 2), (36, 7), (39, 16), (40, 25)], s)
        out += solid(art, claw, amber, (.4, .3), .85, '#ffe0a0', hl=.35)
    body = [(64, 26), (72, 30), (76, 44), (76, 62), (72, 76), (64, 82), (56, 76), (52, 62), (52, 44), (56, 30)]
    out += solid(art, body, amber, (.4, .3), .82, glass=False)
    for y in (40, 50, 59, 67, 74):
        out.append(path(sd([(55, y), (64, y + 2.4), (73, y), (64, y + 3.6)], k=.6), amber['deep'], .35))
    out.append(coat(art, body, '#ffe0a0', hl=.45, dots=1))
    out += [glint(61, 32, 1.4), glint(67, 32, 1.4)]
    # the tail: five segments in one arching band, then the bulb and the curved sting
    tail_c = [(64, 80), (72, 96), (90, 102), (107, 91), (112, 72), (104, 56)]   # the bulb clear of the claw
    out.append(blob(art, 80, 96, 26, 8, '#3a1e08', .25))
    tail = limb(tail_c, [13, 12.5, 12, 11.5, 11, 10])
    out += solid(art, tail, amber, (.4, .3), .85, glass=False)
    for i in range(1, 5):
        a, b = tail_c[i], tail_c[i + 1]
        p = lerp(a, b, .05)
        out.append(blob(art, p[0], p[1], 5, 2.2, amber['deep'], .5,
                        math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) + 90))
    out.append(coat(art, tail, '#ffe0a0', hl=.35))
    bulb = [(x + 1, y + 9) for x, y in [(104, 50), (96, 50), (89, 44), (89, 35), (96, 30), (104, 33), (107, 42)]]
    out += solid(art, bulb, amber, (.4, .3), .85, '#ffe0a0', hl=.4)
    out.append(path(sd([(x + 1, y + 9) for x, y in [(91, 37), (84, 36), (77, 41), (75, 48), (79, 44), (85, 42), (92, 43)]], k=.7),
                    art.lin([(0, '#5a3010'), (1, '#1e0e04')])))
    return out


# ---------------------------------------------------------------- 🦟 mosquito (side view, the hind legs raised)

def mosquito(art):
    body = mat('#3e3632', hi='#9a8a80')
    far = '#7a706a'
    out = [shadow(art, 60, 114, 40, 3.5, .18)]
    for lg in ([(40, 60), (28, 80), (16, 108)], [(46, 62), (52, 86), (48, 112)], [(52, 60), (80, 48), (114, 30)]):
        out += jleg(art, [(x + 4, y - 2) for x, y in lg], 1.8, 1, far)
    out += wing(art, [(50, 46), (70, 38), (96, 34), (116, 38), (104, 44), (76, 48)], '#e6eef8', '#8a96a8', .5)
    abd_c = [(56, 56), (72, 66), (88, 76), (104, 86)]
    abd = limb(abd_c, [8, 7.5, 6, 3.5])
    out.append(banded(art, abd, (56, 56), (106, 87), [(0, .16, '#3e3632'), (.16, .22, '#e8e2dc'), (.22, .38, '#3e3632'),
                                                     (.38, .44, '#e8e2dc'), (.44, .6, '#3e3632'), (.6, .66, '#e8e2dc'),
                                                     (.66, 1, '#3e3632')]))
    out += volume(art, abd, (70, 60), (92, 88), 22, .3, .4)
    thorax = [(36, 46), (48, 40), (58, 45), (61, 55), (53, 62), (41, 61), (34, 54)]
    out += solid(art, thorax, body, (.4, .3), .8, '#c8b8b0', hl=.35)
    out.append(path(sd([(44, 44), (50, 46), (48, 56), (42, 52)]), '#e8e2dc', .7))
    head = [(28, 48), (34, 46), (38, 52), (35, 58), (28, 59), (24, 54)]
    out += solid(art, head, body, (.4, .3), .8, glass=False)
    out += dot_eye(art, 30, 52, 3.4)
    out.append(strip(art, [(26, 57), (15, 68), (3, 82)], 3, 1.4, '#1e1814'))
    for a in ([(27, 49), (20, 42), (14, 40)], [(28, 48), (24, 38), (22, 32)]):
        out.append(strip(art, a, 2.2, 1, '#4a403a'))
    for lg in ([(40, 60), (26, 82), (12, 114)], [(46, 62), (53, 88), (48, 118)], [(52, 60), (82, 46), (118, 24)]):
        out += jleg(art, lg, 3, 1.5, '#2a2420')
        for t in (.45, .8):
            p = lerp(lg[1], lg[2], t)
            out.append(circle(p[0], p[1], 1.3, '#ece6e0'))
    return out


# ---------------------------------------------------------------- 🪰 fly (a housefly from above)

def fly(art):
    grey = mat('#5c5c62', hi='#b8b8c0')
    out = [shadow(art, 64, 114, 32, 4, .2)]
    g = []
    for s in (-1, 1):
        for lg in ([(56, 42), (40, 34), (32, 20), (30, 16)], [(54, 52), (34, 56), (22, 68), (19, 72)],
                   [(56, 60), (40, 78), (34, 98), (33, 102)]):
            g += jleg(art, X(lg, s), 3, 1.6, '#2a2a2e')
    abd = [(64, 60), (77, 64), (82, 80), (76, 96), (64, 103), (52, 96), (46, 80), (51, 64)]
    g += solid(art, abd, mat('#7a6a50', hi='#d8c8a0'), (.4, .3), .82, glass=False)
    g.append(path(sd([(64, 66), (70, 72), (70, 92), (64, 98), (58, 92), (58, 72)]), '#2e2a26', .55))
    g.append(coat(art, abd, '#e8d8b0', hl=.4, dots=1))
    thorax = [(64, 33), (78, 37), (83, 50), (78, 62), (64, 66), (50, 62), (45, 50), (50, 37)]
    g += solid(art, thorax, grey, (.4, .3), .82, glass=False)
    for x in (56.5, 61.5, 66.5, 71.5):
        g.append(strip(art, [(x, 38), (x + (x - 64) * .1, 62)], 2.6, 1.6, '#26262a', .7))
    g.append(coat(art, thorax, '#c8c8d8', hl=.4))
    for s in (-1, 1):
        g += wing(art, X([(60, 46), (50, 58), (38, 78), (32, 96), (38, 104), (48, 96), (58, 72), (62, 56)], s),
                  '#e0eaf6', '#5e6c80', .66, veins=(X([(58, 52), (46, 76), (38, 98)], s),))
    head = [(64, 18), (76, 20), (82, 28), (78, 36), (64, 38), (50, 36), (46, 28), (52, 20)]
    g += solid(art, head, grey, (.4, .3), .8, glass=False)
    for s in (-1, 1):
        g.append(path(sd(grow(X([(56, 18), (62, 22), (62, 32), (56, 37), (48, 33), (47, 24)], s), X([(56, 27)], s)[0], 1.3)),
                      art.rad([(0, '#ff7a5a'), (.5, '#cc2a18'), (1, '#5e0c04')], .4, .3, .75)))
        g.append(ellipse(64 + s * -11, 22, 3, 2, WHITE, .65, -20))
    out.append(group(g, 'rotate(-14 64 64)'))
    return out


# ---------------------------------------------------------------- 🪱 worm (an earthworm)

def worm(art):
    pink = mat('#f07e90', hi='#ffd2d4', deep='#a03a50')
    c = [(10, 92), (26, 78), (46, 76), (64, 90), (84, 96), (104, 84), (114, 66), (116, 52)]
    ws = [6, 10, 12, 13, 13, 13, 12.5, 12]
    pts = limb(smooth_pts(c, 3, closed=False)[::2] + [c[-1]], None) if False else None
    curve = smooth_pts(c, 3, closed=False)
    n = len(curve)
    outl = limb(curve, [(7 + 9 * min(1, i / (n * .35))) * (1 - .4 * max(0, (i - n + 5) / 5)) for i in range(n)])
    out = [shadow(art, 66, 104, 50, 5, .2)]
    out += solid(art, outl, pink, (.4, .3), .85, glass=False)
    # segment rings: soft creases across the body
    for i in range(4, n - 3, 2):
        a, b = curve[i - 1], curve[i + 1]
        ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) + 90
        p = curve[i]
        out.append(ellipse(p[0], p[1], 7, 1.2, pink['deep'], .4, ang))
    # the clitellum: a smooth, paler, slightly thicker band towards the head
    band = curve[n - 12:n - 6]
    b0, b1 = curve[n - 11], curve[n - 7]
    out.append(tone(art, outl, [(0, '#e0606a', 0), (.3, '#e0606a', .75), (.7, '#e0606a', .75), (1, '#e0606a', 0)],
                    b0, b1))
    out.append(coat(art, outl, '#ffd0d0', hl=.5, dots=1))
    return out


# ---------------------------------------------------------------- 🐌 snail (side view, crawling left)

def snail(art):
    skin = mat('#c9b296', hi='#f6e8d4', deep='#7a6248')
    shellm = mat('#cc7430', hi='#ffd09a', deep='#5a2808')
    out = [shadow(art, 66, 114, 54, 4, .22)]
    # the far eye stalk (behind), then the body: ONE soft foot rising into the head
    out.append(strip(art, [(36, 68), (38, 54), (42, 40)], 4, 3, skin['shade']))
    out.append(circle(42.5, 39, 3.6, art.ball(mat('#5a4a3e'), .4, .3, .8)))
    body = [(10, 104), (13, 90), (19, 76), (27, 66), (36, 65), (42, 76), (48, 90), (70, 97), (100, 99), (117, 104),
            (124, 111), (104, 113), (60, 113), (24, 113), (12, 110)]
    out += solid(art, body, skin, (.35, .3), .85, '#fff0dc', hl=.4, dots=1)
    out.append(rtone(art, body, skin['deep'], .35, (70, 114), 40, sy=.3))
    out.append(strip(art, [(16, 84), (10, 86), (6, 90)], 3.6, 2.6, skin['base']))
    out.append(strip(art, [(28, 68), (24, 52), (20, 38)], 4.4, 3.2, skin['base']))
    out.append(circle(19.6, 36.5, 4.2, art.ball(mat('#4a3a30', hi='#9a8a80'), .4, .3, .8)))
    out.append(glint(18.4, 35, 1.4))
    # the shell: a spiral, the groove winding into the centre, a paler lip at the opening
    shell = grow([(80, 30), (98, 34), (110, 48), (113, 66), (106, 84), (90, 96), (70, 98), (54, 90), (48, 74), (52, 56),
                  (62, 40)], (82, 96), 1.12)
    out += solid(art, shell, shellm, (.4, .3), .82, glass=False)
    spiral = []
    for i in range(30):
        t = i / 29
        a = 200 + t * 600
        r = 30 * (1 - t) ** 1.1 + 3
        spiral.append(polar(82, 60, r * 1.12, a))
    out.append(strip(art, spiral, 7, 2.2, shellm['deep'], .8))
    out.append(strip(art, [(p[0] - 2.2, p[1] - 2.2) for p in spiral], 2.8, .8, shellm['hi'], .6))
    out.append(path(sd([(52, 86), (54, 72), (62, 92), (74, 99), (60, 97)]), '#f4dcc0', .8))
    out.append(coat(art, shell, '#ffc890', hl=.45, dots=1))
    return out


# ---------------------------------------------------------------- 🐛 bug (a green caterpillar)

def caterpillar(art):
    green = mat('#7cc03a', hi='#dcf8a0', deep='#3a6a14')
    axis = smooth_pts([(118, 98), (100, 94), (82, 92), (64, 88), (48, 78), (38, 66)], 4, closed=False)
    n = len(axis)
    top, bot = [], []
    for i, (x, y) in enumerate(axis):
        a, b = axis[max(i - 1, 0)], axis[min(i + 1, n - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = dy / L, -dx / L                 # points up (to the left of the direction of travel, which is leftwards)
        w = 11.5 * min(1, .55 + i / 6)
        bump = 4 if i % 2 == 0 else -1
        top.append((x + nx * (w + bump), y + ny * (w + bump)))
        bot.append((x - nx * w, y - ny * w))
    outline = top + bot[::-1]
    out = [shadow(art, 76, 108, 48, 4, .2)]
    # true legs (near the head) and the stubby prolegs
    for x, y in ((50, 90), (58, 96), (90, 104), (102, 105), (114, 106)):
        out.append(ellipse(x, y, 4.4, 6, art.ball(mat('#5e9e2a', hi='#c0e880'), .4, .3, .8)))
    for x, y in ((36, 76), (43, 82)):
        out += jleg(art, [(x, y), (x - 3, y + 7), (x - 7, y + 8)], 3.2, 2, '#3a2a18')
    out += solid(art, outline, green, (.4, .3), .85, glass=False)
    for i in range(2, n - 1, 2):
        p = axis[i]
        out.append(circle(p[0] + 1, p[1] + 1, 2.8, '#ffe23a'))
    for i in range(2, n - 2, 3):              # the segment grooves: soft bands across the body, kept inside it
        a, b = axis[i - 1], axis[i + 1]
        L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
        ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
        p = axis[i]
        out.append(tone(art, outline, [(0, green['deep'], 0), (.5, green['deep'], .5), (1, green['deep'], 0)],
                        (p[0] - ux * 2.6, p[1] - uy * 2.6), (p[0] + ux * 2.6, p[1] + uy * 2.6)))
    out.append(coat(art, outline, '#e0ffa0', hl=.45, dots=1))
    head = [(30, 52), (40, 50), (47, 58), (46, 70), (38, 76), (28, 74), (22, 64), (24, 56)]
    out += solid(art, head, mat('#9ad04a', hi='#ecffc0'), (.4, .3), .85, '#e0ffa0', hl=.4)
    out += dot_eye(art, 31, 60, 3.2)
    out.append(path(band_d(31, 66, 5, 1.6, 40, 140), '#3a5a14'))
    for a in ([(32, 52), (28, 44), (22, 40)], [(38, 52), (40, 44), (44, 40)]):
        out.append(strip(art, a, 1.8, 1.2, '#3a5a14'))
    return out


# ---------------------------------------------------------------- 🦠 microbe

def microbe(art):
    """An irregular, slightly elongated cell: bulges of different sizes, short soft cilia of varying length, the
    nucleus and three vacuoles seen through translucent green jelly."""
    green = mat('#5ec04a', hi='#d6f8a8', deep='#1e6a20')
    body = grow([(40, 31), (57, 23), (73, 27), (89, 23), (103, 33), (108, 49), (103, 61), (110, 76), (106, 94), (92, 106),
                 (75, 107), (61, 103), (45, 109), (28, 101), (20, 85), (25, 69), (17, 55), (24, 40)], (64, 66), .98)
    out = [shadow(art, 64, 120, 38, 4, .18)]
    # cilia: soft short hairs standing out of the membrane, uneven in length and spacing
    ring_ = smooth_pts(body, 4)
    cx_, cy_ = 64, 66
    lens = [7, 9, 6, 10, 8, 5.5, 8.5, 10, 6.5, 8, 11, 7, 9, 6, 9.5, 7.5]
    for i, k in enumerate(range(1, len(ring_), 4)):
        x, y = ring_[k]
        a_, b_ = ring_[k - 1], ring_[(k + 1) % len(ring_)]
        dx, dy = b_[0] - a_[0], b_[1] - a_[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = dy / L, -dx / L
        if nx * (x - cx_) + ny * (y - cy_) < 0:
            nx, ny = -nx, -ny
        ln = lens[i % len(lens)]
        bend = 2 if i % 2 else -2
        out.append(strip(art, [(x - nx * 2, y - ny * 2), (x + nx * ln * .5 - ny * bend * .5, y + ny * ln * .5 + nx * bend * .5),
                               (x + nx * ln - ny * bend, y + ny * ln + nx * bend)], 4.6, 2.4, '#4aaa38'))
        out.append(circle(x + nx * ln - ny * bend, y + ny * ln + nx * bend, 1.3, '#4aaa38'))
    out += solid(art, body, green, (.38, .3), .85, glass=False)
    out.append(rtone(art, body, '#f0ffd8', .35, (60, 62), 34, sx=1.1))
    out.append(rtone(art, body, '#1e6a20', .3, (92, 100), 30))
    nucleus = [(56, 50), (70, 46), (82, 53), (81, 67), (70, 75), (57, 71), (51, 60)]
    out.append(path(sd(nucleus), art.rad([(0, '#4aa838'), (.65, '#2e8426'), (1, '#2e8426', .25)], .45, .45, .62)))
    out.append(path(sd([(64, 56), (70, 55), (72, 61), (66, 64), (62, 61)]), '#1e5a18', .5))
    for v, op in (([(32, 76), (40, 72), (46, 78), (42, 86), (34, 86)], .85), ([(84, 80), (92, 79), (95, 87), (88, 91)], .8),
                  ([(84, 36), (90, 35), (92, 41), (86, 43)], .75)):
        out.append(path(sd(v), art.rad([(0, '#f2ffe0', op), (.7, '#c0ec98', op * .7), (1, '#8ad060', op * .3)], .4, .35, .7)))
    out.append(coat(art, body, '#c8ffa0', hl=.5, dots=1))
    return out


# ---------------------------------------------------------------- 🫌 monarch butterfly (from above)

def monarch(art):
    black = '#1e1612'
    out = []
    for s in (-1, 1):
        def W(pts):
            return X(pts, s)
        fore = W([(60, 56), (56, 34), (44, 16), (26, 8), (8, 8), (4, 18), (12, 40), (26, 56), (44, 62)])
        hind = W([(60, 62), (44, 62), (26, 70), (18, 88), (26, 106), (44, 112), (56, 100), (61, 80)])
        for wing_, root, fill in ((hind, (60, 66), ('#ffa830', '#f56e08', '#c84004')),
                                  (fore, (60, 54), ('#ffb43a', '#f87a0a', '#d04a04'))):
            out.append(path(sd(wing_), black))
            xs = [p[0] for p in wing_]
            cx_ = sum(xs) / len(xs) + s * 2
            cy_ = sum(p[1] for p in wing_) / len(wing_)
            inner = [(cx_ + (x - cx_) * .78, cy_ + (y - cy_) * .78) for x, y in wing_]
            out.append(path(sd(inner), art.rad([(0, fill[0]), (.6, fill[1]), (1, fill[2])], .5 - s * .4, .5, .8)))
            ends = wing_[2:-1:2] if wing_ is fore else wing_[2:-1:2]
            for e in ends:
                out.append(strip(art, [lerp(root, e, .12), lerp(root, e, .55), lerp(root, e, .95)], 2.8, 1.6, black))
            out.append(coat(art, wing_, '#ffd090', hl=.35, edge=.2))
            # white dots in the black margin
            o, i_ = smooth_pts(wing_, 2), smooth_pts(inner, 2)
            for k in range(0, len(o), 2):
                if math.hypot(o[k][0] - root[0], o[k][1] - root[1]) > 34:
                    p = lerp(o[k], i_[k], .45)
                    out.append(circle(p[0], p[1], 1.7, WHITE))
    body = mat('#2a2220', hi='#7a6a64')
    out.append(path(capsule_d((64, 46), (64, 96), 4.2, 2.6), art.tube(body)))
    out.append(circle(64, 41, 5.4, art.ball(body)))
    for y in (52, 60, 68):
        out.append(circle(62.4, y, 1, WHITE, .8))
    for s in (-1, 1):
        out.append(strip(art, [(64 + s * 2, 37), (64 + s * 6, 22), (64 + s * 14, 10)], 2, 1.2, '#2a2220'))
        out.append(circle(64 + s * 14, 10, 2.4, '#2a2220'))
    return out


DRAW = {
    '1f41e': lady_beetle,
    '1f41d': honeybee,
    '1f41c': ant,
    '1fab2': beetle,
    '1fab3': cockroach,
    '1f997': cricket,
    '1f577': spider,
    '1f578': spider_web,
    '1f982': scorpion,
    '1f99f': mosquito,
    '1fab0': fly,
    '1fab1': worm,
    '1f40c': snail,
    '1f41b': caterpillar,
    '1f9a0': microbe,
    '1facc': monarch,
}
