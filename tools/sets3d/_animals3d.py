"""SavEmojis Color 3D — animals and plants of the sample. Fur and petals are matte (soft light, no gloss); noses,
eyes and beaks are glossy."""

import math

from kit3d import *  # noqa: F401,F403


def animal_eye(art, cx, cy, rx, ry, iris='#3b2210', slit=False, iris_light=None):
    """A glossy animal eye: dark (or coloured iris with a slit pupil), deep catchlights."""
    out = [ellipse(cx + .5, cy + 1, rx * 1.25, ry * 1.2, art.fade('#3a1a05', .35))]
    if slit:
        il = iris_light or lighter(iris, .45)
        out.append(ellipse(cx, cy, rx, ry, art.rad([(0, il), (.6, iris), (1, deeper(iris, .45))], .45, .62, .6)))
        out.append(ellipse(cx, cy, rx * .28, ry * .88, '#120a04'))
    else:
        out.append(ellipse(cx, cy, rx, ry, art.rad([(0, '#7a5232'), (.45, iris), (1, '#120a04')], .45, .62, .6)))
    out += [glint(cx - rx * .3, cy - ry * .38, min(rx, ry) * .38), glint(cx + rx * .32, cy + ry * .3, min(rx, ry) * .15, .7)]
    return out


def nose_black(art, cx, cy, w, h):
    pts = [(cx - w, cy - h * .45), (cx, cy - h * .6), (cx + w, cy - h * .45), (cx + w * .5, cy + h * .4), (cx, cy + h * .55),
           (cx - w * .5, cy + h * .4)]
    return [path(smooth_d(pts), art.rad([(0, '#6a5a52'), (.35, '#2c221e'), (1, '#0c0806')], .4, .3, .75)),
            ellipse(cx - w * .35, cy - h * .2, w * .3, h * .16, WHITE, .55, -10)]


def dog(art):
    fur = dict(hi='#f6d2a0', light='#eab47a', base='#d99350', shade='#b9702e', deep='#8a4c1a', bounce='#c4793a')
    ear = dict(hi='#a8714a', light='#8a5530', base='#6d3e1e', shade='#522c12', deep='#341a08', bounce='#5a3218')
    cream = dict(hi='#ffffff', light='#fff8ec', base='#f6e6cf', shade='#e2c7a2', deep='#c9a77d', bounce='#dcbf98')
    out = []
    # floppy ears behind, hanging down
    for s in (-1, 1):
        e = smooth_pts([(64 + s * 28, 25), (64 + s * 47, 27), (64 + s * 58, 46), (64 + s * 61, 68), (64 + s * 57, 86),
                        (64 + s * 50, 94), (64 + s * 45, 89), (64 + s * 42, 80), (64 + s * 36, 64), (64 + s * 30, 46)], 6)
        out.append(path(poly_d(e), art.ball(ear, .3 if s < 0 else .5, .25, .85)))
        out.append(glass(art, e, '#c08a60', hl=.3, dots=0, edge=.35, rim=.5))
        out += crease(art, [(64 + s * 40, 36), (64 + s * 48, 56), (64 + s * 50, 80)], 1.8, ear['deep'], .4)
        out += crease(art, [(64 + s * 47, 34), (64 + s * 54, 52), (64 + s * 56, 72)], 1.5, ear['deep'], .3)
    head = smooth_pts([(64, 18), (88, 22), (100, 42), (102, 70), (94, 96), (78, 110), (64, 113), (50, 110), (34, 96),
                       (26, 70), (28, 42), (40, 22)], 6)
    out.append(path(poly_d(head), art.ball(fur, .4, .3, .78)))
    out.append(glass(art, head, '#ffd59a', hl=.45, dots=0))
    # blaze and muzzle in cream
    blaze = smooth_pts([(64, 30), (70, 40), (72, 62), (64, 66), (56, 62), (58, 40)], 6)
    out.append(path(poly_d(blaze), art.lin([(0, cream['light'], .0), (.4, cream['base'], .9), (1, cream['base'])])))
    muzzle = smooth_pts([(64, 64), (84, 70), (90, 88), (80, 104), (64, 108), (48, 104), (38, 88), (44, 70)], 6)
    out.append(path(poly_d(muzzle), art.ball(cream, .4, .25, .8)))
    # eyes with soft brows
    out += animal_eye(art, 46, 58, 6.5, 7.5) + animal_eye(art, 82, 58, 6.5, 7.5)
    out += [ellipse(45, 46, 6, 3, art.fade('#8a4c1a', .45), rot=-10), ellipse(83, 46, 6, 3, art.fade('#8a4c1a', .45), rot=10)]
    # mouth and the tongue out
    tongue = smooth_pts([(57, 94), (71, 94), (72, 106), (64, 112), (56, 106)], 6)
    out.append(path(poly_d(tongue), art.rad([(0, TONGUE[0]), (.5, TONGUE[1]), (1, TONGUE[2])], .4, .3, .8)))
    out.append(ellipse(64, 101, 1, 6, TONGUE[2], .5))
    out.append(path(band_d(56, 88, 8, 3, 20, 150), art.lin([(0, '#5a3010'), (1, '#2a1406')])))
    out.append(path(band_d(72, 88, 8, 3, 30, 160), art.lin([(0, '#5a3010'), (1, '#2a1406')])))
    out.append(path(poly_d([(63, 82), (65, 82), (65, 90), (63, 90)]), '#3a1e0a'))
    out += nose_black(art, 64, 78, 9, 9)
    return out


def cat(art):
    fur = dict(hi='#ffd9a0', light='#ffb96a', base='#f59a3e', shade='#d97a24', deep='#a65412', bounce='#e08a34')
    cream = dict(hi='#ffffff', light='#fffaf0', base='#fbefdc', shade='#ead5b4', deep='#d2b48a', bounce='#e3ca9e')
    out = []
    for s in (-1, 1):
        def X(pts):
            return [(64 + s * (x - 64), y) for x, y in pts]
        ear = X([(78, 38), (88, 22), (104, 9), (111, 7), (114, 18), (117, 38), (116, 56), (100, 44)])
        out.append(path(smooth_d(ear), art.ball(fur, .4 if s < 0 else .6, .3, .8)))
        inner = X([(86, 36), (96, 23), (107, 15), (110, 26), (111, 44), (100, 40)])
        out.append(path(smooth_d(inner), art.lin([(0, '#ffc6cc'), (.6, '#f39aa8'), (1, '#d9707f')])))
        for a, b, c in (((96, 42), (99, 32), (104, 26)), ((101, 43), (104, 34), (108, 27)), ((106, 45), (108, 37), (110, 31))):
            out += crease(art, X([a, b, c]), 1.8, '#fffaf2', .9, soft=False)
    head = smooth_pts([(64, 26), (90, 30), (108, 50), (114, 76), (104, 98), (84, 110), (64, 112), (44, 110), (24, 98),
                       (14, 76), (20, 50), (38, 30)], 6)
    out.append(path(poly_d(head), art.ball(fur, .4, .3, .78)))
    out.append(glass(art, head, '#ffd08a', hl=.45, dots=0))
    # tabby stripes on the forehead and cheeks
    stripe = art.lin([(0, '#c4651a', .9), (1, '#c4651a', .4)])
    for x, w, l in ((64, 3.4, 16), (54, 2.8, 12), (74, 2.8, 12)):
        out.append(path(poly_d(strip_pts([(x, 30), (x, 30 + l)], w, .5)), stripe))
    for s in (-1, 1):
        for dy in (0, 7):
            out.append(path(poly_d(strip_pts([(64 + s * 50, 70 + dy), (64 + s * 38, 72 + dy)], 3, .5)), stripe))
    muzzle = smooth_pts([(64, 70), (82, 74), (88, 90), (76, 102), (64, 104), (52, 102), (40, 90), (46, 74)], 6)
    out.append(path(poly_d(muzzle), art.ball(cream, .4, .25, .8)))
    out += animal_eye(art, 44, 62, 8.5, 9, '#6aa82a', slit=True, iris_light='#d4f07a')
    out += animal_eye(art, 84, 62, 8.5, 9, '#6aa82a', slit=True, iris_light='#d4f07a')
    # nose and mouth
    out.append(path(smooth_d([(58, 78), (70, 78), (64, 85)], k=.5), art.lin([(0, '#ffa0b0'), (1, '#d9607a')])))
    out.append(ellipse(62, 79.5, 2.2, 1, WHITE, .6))
    ink = art.lin([(0, '#6a3412'), (1, '#3a1a08')])
    out += [path(band_d(58.5, 87, 5.5, 2.4, 10, 170), ink), path(band_d(69.5, 87, 5.5, 2.4, 10, 170), ink),
            path(poly_d([(63.2, 84), (64.8, 84), (64.8, 88), (63.2, 88)]), '#4a2410')]
    # whiskers: thin tapered light strands
    for s in (-1, 1):
        for a, dy in ((-7, -3), (0, 2), (7, 7)):
            p0 = (64 + s * 26, 88 + dy)
            p1 = (64 + s * 58, 86 + dy + a)
            out.append(path(poly_d(strip_pts([(p0[0], p0[1] + 1.2), (p1[0], p1[1] + 1.2)], 1.6, .4)), '#8a4a14', .45))
            out.append(path(poly_d(strip_pts([p0, p1], 1.7, .5)), '#fffaf2'))
    return out


def fox(art):
    fur = dict(hi='#ffc58a', light='#ff9a4a', base='#ee7424', shade='#cc5a14', deep='#8e3608', bounce='#d8621c')
    white = dict(hi='#ffffff', light='#ffffff', base='#f7f2ea', shade='#e2d8c8', deep='#c8b9a2', bounce='#dcd0bc')
    out = []
    for s in (-1, 1):
        def X(pts):
            return [(64 + s * (x - 64), y) for x, y in pts]
        ear = X([(76, 40), (86, 22), (102, 7), (108, 5), (112, 16), (118, 38), (118, 58), (100, 46)])
        out.append(path(smooth_d(ear), art.ball(fur, .4 if s < 0 else .6, .3, .8)))
        # the black of the tip fading into the orange (a gradient along the ear, not a cut)
        tip, base = X([(109, 6)])[0], X([(98, 44)])[0]
        out.append(path(smooth_d(ear), art.lin([(0, '#1e120a'), (.25, '#3a1e0e', .95), (.48, '#6a2e0e', 0)], *tip, *base, user=True)))
        inner = X([(84, 38), (94, 26), (104, 16), (108, 26), (110, 44), (100, 40)])
        out.append(path(smooth_d(inner), art.lin([(0, '#3a2418', .0), (.35, '#fff2e2'), (1, '#e9c7a4')], *tip, *base, user=True)))
        for a_, b_, c_ in (((94, 42), (98, 33), (103, 26)), ((100, 43), (103, 34), (107, 28)), ((105, 45), (107, 37), (109, 31))):
            out += crease(art, X([a_, b_, c_]), 1.8, '#fffaf2', .9, soft=False)
    # the head with soft fur ruffs on the cheeks (jagged tufts)
    head = [(64, 30), (90, 34), (106, 48), (114, 62), (122, 72), (114, 75), (119, 82), (108, 83), (110, 90), (98, 92),
            (82, 104), (64, 118), (46, 104), (30, 92), (18, 90), (20, 83), (9, 82), (14, 75), (6, 72), (14, 62), (22, 48), (38, 34)]
    out.append(path(smooth_d(head, k=.85), art.ball(fur, .4, .28, .8)))
    out.append(glass(art, smooth_pts(head, 6), '#ffb070', hl=.45, dots=0))
    # white cheeks and muzzle, their outer edge in tufts too
    for s in (-1, 1):
        def X(pts):
            return [(64 + s * (x - 64), y) for x, y in pts]
        ch = X([(115, 75), (104, 74), (92, 76), (82, 82), (72, 92), (67, 104), (65, 114), (70, 109), (78, 104), (84, 98),
                (92, 96), (96, 91), (104, 90), (106, 85), (113, 83), (110, 79)])
        out.append(path(smooth_d(ch, k=.85), art.ball(white, .4 if s < 0 else .6, .3, .85)))
        out += crease(art, X([(100, 80), (92, 84), (86, 90)]), 1.4, white['deep'], .35)
    out += animal_eye(art, 44, 62, 6.5, 7, '#b8640e', slit=True, iris_light='#ffc04a')
    out += animal_eye(art, 84, 62, 6.5, 7, '#b8640e', slit=True, iris_light='#ffc04a')
    out += nose_black(art, 64, 111, 7.5, 7)
    return out


def penguin(art):
    black = dict(hi='#6a7590', light='#3c4560', base='#232a3c', shade='#141826', deep='#090b12', bounce='#2a3348')
    belly = dict(hi='#ffffff', light='#ffffff', base='#f4f6fa', shade='#d8deea', deep='#b8c2d4', bounce='#cfd6e4')
    orange = dict(hi='#ffe1a0', light='#ffb24a', base='#ff8f1e', shade='#e06c0e', deep='#a84a06', bounce='#e8771a')
    out = [contact_shadow(art, 64, 122, 40, 5, .3)]
    # feet
    for s in (-1, 1):
        foot = [(64 + s * x, y) for x, y in ((6, 114), (12, 111), (22, 112), (29, 116), (27, 119.5), (22, 118.5), (19, 121.5),
                                                (14, 119.5), (10, 122), (6, 119.5))]
        out.append(path(smooth_d(foot), art.ball(orange, .4, .3, .8)))
        out.append(glass(art, smooth_pts(foot, 6), '#ffd08a', hl=.4, dots=0, edge=.3))
    # flippers
    for s in (-1, 1):
        fl = smooth_pts([(64 + s * x, y) for x, y in ((30, 48), (38, 54), (45, 66), (50, 82), (53, 97), (50, 99), (43, 90),
                                                         (35, 78), (30, 66))], 6)
        out.append(path(poly_d(fl), art.ball(black, .3, .2, .9)))
        out.append(glass(art, fl, '#7a90c0', hl=.3, dots=0, edge=.4))
    body = smooth_pts([(64, 8), (88, 16), (98, 44), (100, 80), (92, 108), (64, 118), (36, 108), (28, 80), (30, 44), (40, 16)], 6)
    out.append(path(poly_d(body), art.ball(black, .36, .22, .82)))
    out.append(glass(art, body, '#7a90c0', hl=.5, dots=1))
    face = smooth_pts([(64, 34), (78, 28), (88, 40), (86, 60), (90, 84), (80, 106), (64, 112), (48, 106), (38, 84), (42, 60),
                       (40, 40), (50, 28)], 6)
    out.append(path(poly_d(face), art.ball(belly, .4, .25, .85)))
    out.append(glass(art, face, '#e8f0ff', hl=0, rim=0, edge=.5, dots=0))
    out.append(spec(art, 48, 22, 10, 5, -30, .45))
    out += [circle(52, 44, 6.5, WHITE), circle(76, 44, 6.5, WHITE)]
    out += animal_eye(art, 53, 45, 4, 4.6) + animal_eye(art, 75, 45, 4, 4.6)
    beak = smooth_pts([(54, 54), (74, 54), (64, 68)], 6)
    out.append(path(smooth_d([(54, 54), (64, 51), (74, 54), (64, 68)], k=.6), art.ball(orange, .4, .3, .8)))
    out.append(ellipse(60, 55, 4, 1.6, WHITE, .5))
    out += [ellipse(48, 62, 6, 3.5, art.fade('#ff8aa0', .4)), ellipse(80, 62, 6, 3.5, art.fade('#ff8aa0', .4))]
    return out


def butterfly(art):
    """A blue morpho: iridescent blue wings with dark borders and white spots."""
    out = []
    for s in (-1, 1):
        def X(x):
            return 64 + s * x
        # hind wing
        hind = smooth_pts([(X(4), 66), (X(30), 64), (X(46), 78), (X(44), 100), (X(28), 114), (X(10), 104), (X(4), 86)], 6)
        fore = smooth_pts([(X(4), 60), (X(10), 34), (X(30), 14), (X(54), 10), (X(62), 22), (X(56), 50), (X(36), 66), (X(6), 70)], 6)
        for wing, cy in ((hind, 88), (fore, 40)):
            out.append(path(poly_d(wing), art.rad([(0, '#121a2c'), (1, '#05070c')])))
            inner = [(64 + (x - 64) * .82 + s * -1, cy + (y - cy) * .82) for x, y in wing]
            out.append(path(poly_d(inner), art.rad([(0, '#c8f4ff'), (.25, '#4fd0ff'), (.6, '#1e86e8'), (1, '#173ea8')],
                                                   .5 - s * .35, .45, .75)))
            # iridescent sheen
            out.append(path(poly_d(inner), art.lin([(0, WHITE, .35), (.4, WHITE, 0), (.7, '#7a4ee0', 0), (1, '#7a4ee0', .3)])))
            out.append(glass(art, inner, '#a8f0ff', hl=.4, dots=0, edge=.3))
        for x, y, r in ((52, 18, 2.6), (58, 28, 2), (40, 106, 2), (30, 112, 1.6)):
            out.append(circle(X(x), y, r, WHITE, .9))
    # body and antennae
    out.append(path(capsule_d((64, 44), (64, 100), 4.2, 2.8), art.tube(dict(hi='#8a8f9a', light='#4a4f5a', base='#262a32',
                                                                            shade='#14161c', deep='#08090c', bounce='#202228'))))
    out.append(circle(64, 40, 5.5, art.ball(dict(hi='#8a8f9a', light='#4a4f5a', base='#262a32', shade='#14161c',
                                                 deep='#08090c', bounce='#202228'))))
    for s in (-1, 1):
        pts = bezier_pts((64 + s * 2, 36), (64 + s * 6, 20), (64 + s * 16, 10), n=12)
        out.append(path(poly_d(strip_pts(pts, 2, 1.2)), '#20232a'))
        out.append(circle(64 + s * 16, 10, 2.4, '#20232a'))
    return out


def sunflower(art):
    out = []
    # stem and a leaf
    out += stem(art, [(64, 76), (63, 96), (66, 112), (65, 130)], 7, 9)
    out += leaf(art, (66, 116), (108, 101), 22, bend=-.12, asym=.2)
    out += leaf(art, (64, 108), (28, 101), 17, bend=.14, asym=-.15, veins=2)
    # petals: two rings, the back ring darker
    cx, cy = 64, 52
    for ring, (r, n, off, dark) in enumerate(((44, 16, 11.25, True), (40, 16, 0, False))):
        for i in range(n):
            a = off + i * 360 / n
            tip = polar(cx, cy, r + 2, a)
            b0, b1 = polar(cx, cy, 18, a - 12), polar(cx, cy, 18, a + 12)
            mid0, mid1 = polar(cx, cy, r * .7, a - 9), polar(cx, cy, r * .7, a + 9)
            pts = [b0, mid0, tip, mid1, b1]
            col = ('#f6a20c', '#d97a06') if dark else ('#ffd84a', '#f5a312')
            out.append(path(smooth_d(pts, k=.7), art.lin([(0, col[1]), (.5, col[0]), (1, lighter(col[0], .2))],
                                                          *polar(cx, cy, 18, a), *tip, user=True)))
    # the seed disc: dark, with a spiral of seeds lit from the top left
    out.append(circle(cx, cy, 22, art.rad([(0, '#8a5226'), (.55, '#5a3216'), (.9, '#3a1e0a'), (1, '#2a1406')], .42, .38, .65)))
    golden = math.radians(137.5)
    for k in range(1, 70):
        rr = 2.45 * math.sqrt(k)
        if rr > 20:
            break
        x, y = cx + rr * math.cos(k * golden), cy + rr * math.sin(k * golden)
        lit = max(0, 1 - math.hypot(x - (cx - 8), y - (cy - 8)) / 30)
        out.append(circle(x, y, 1.15, mix('#2a1406', '#c98a4a', lit * .8), .9))
    out.append(glass(art, circle_pts(cx, cy, 22), '#c88a4a', element=lambda f: circle(cx, cy, 22, f), hl=.4, edge=.3))
    return out


DRAW = {
    '1f436': dog,
    '1f431': cat,
    '1f98a': fox,
    '1f427': penguin,
    '1f98b': butterfly,
    '1f33b': sunflower,
}
