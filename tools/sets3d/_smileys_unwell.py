"""SavEmojis Color 3D — smileys: face-unwell (😷 🤒 🤕 🤢 🤮 🥵 🥶 🥴 😵 😵‍💫 🤯), face-hat (🤠 🥸) and face-glasses
(🤓 🧐). 🤧 is with the faces with hands; 🥳 and 😎 are the approved sample drawings."""

from sets3d._smileys_kit import *  # noqa: F401,F403

FABRIC = dict(hi='#ffffff', light='#ffffff', base='#f2f7fb', shade='#d5e2ee', deep='#b2c4d6', bounce='#c8d8e6')


def disc_clip(pts, r=57.6):
    return clip(pts, circle_pts(64, 64, r, 72))


def mask(art):
    """😷 face with medical mask: a white surgical mask over the nose and mouth, its pleats following the curve of
    the face, the ear loops running to the sides; worried eyes above it."""
    outline = [(13, 64), (36, 56), (64, 54), (92, 56), (115, 64), (114, 86), (106, 106), (86, 117), (64, 120),
               (42, 117), (22, 106), (14, 86)]
    pts = clip(smooth_pts(outline, 6), circle_pts(64, 64, 56.5, 72))          # the mask follows the face's curve
    out = [face(art), eyes(art, 38, 19, 8.6, 11.4, look=(0, .5)), brows(art, 22, 20, 18, 3, -1, 4.6)]
    for s in (-1, 1):
        loop = [(64 + s * 50, 66), (64 + s * 55, 56), (64 + s * 57, 46)]
        out.append(path(poly_d(disc_clip(strip_pts(smooth_pts(loop, 4, False), 4.6, 3))), art.lin([(0, '#f4f8fc'), (1, '#9aacc0')])))
    k = len(out)
    out += [path(poly_d(clip([(x + 1, y + 2.5) for x, y in pts], circle_pts(64, 64, 57.6, 72))), FACE['deep'], .35),
            path(poly_d(pts), art.ball(FABRIC, .4, .25, .85))]
    for y0, y1, op in ((74, 70, .65), (88, 85, .65), (102, 100, .55)):
        out += crease(art, [(18, y0), (64, y1), (110, y0)], 2.8, '#8aa0b8', op)
        out += crease(art, [(20, y0 - 3.4), (64, y1 - 3.4), (108, y0 - 3.4)], 1.8, '#ffffff', .85, soft=False)
    out.append(glass(art, pts, '#e8f2ff', hl=.3, dots=0, edge=.25))
    out[k:] = mark('mask', out[k:])
    return out


def thermometer(art):
    """🤒 face with thermometer: feverish: heavy sad eyes, flushed cheeks, a glass thermometer sticking out of the
    corner of the mouth, its red column risen high."""
    out = [face(art), blush(art, 76, 36, 12, 8, .55), eyes(art, 52, 19, 8.6, 10.6, look=(0, 1.5), lid=.42),
           brows(art, 36, 20, 18, 5, 1, 4.4)]
    out += ink(art, [(44, 92), (54, 88), (66, 89)], 5.6)
    p0, p1 = (62, 90), (114, 60)
    k0 = len(out)
    out += [path(capsule_d((p0[0] + 1, p0[1] + 3.5), (p1[0] + 1, p1[1] + 3.5), 7, 6), FACE['deep'], .4),
            path(capsule_d(p0, p1, 7, 6), side_gradient(art, dict(hi='#ffffff', light='#ffffff', base='#eef6fb',
                                                                 shade='#c7d9e6', deep='#9fb6c8', bounce='#c0d2e0'), p0, p1, 7)),
            path(capsule_d((66, 88), (101, 68), 3), art.lin([(0, '#ff5a5a'), (1, '#c81e2e')])),
            circle(63.5, 89.5, 7, art.ball(RED, .4, .3, .8)),
            path(capsule_d((70, 82.5), (109, 60.5), 1.1), WHITE, .85)]
    for k in (.45, .6, .75, .9):
        x, y = lerp(p0, p1, k)
        out.append(path(poly_d(strip_pts([(x - 2.2, y - 3.8), (x - 3.4, y - 5.9)], 1.1, 1.1)), '#7a8a9a', .7))
    out[k0:] = mark('thermo', out[k0:], x=p0[0], y=p0[1])
    out += ink(art, [(57, 95), (66, 94.6), (73, 92)], 5, .4, .2)
    return out


def bandage(art):
    """🤕 face with head-bandage: hurt: a white bandage wound around the top of the head, a sore, unhappy face."""
    out = [face(art), eyes(art, 62, 19, 8.6, 11, look=(0, 1), lid=.2), brows(art, 48, 20, 18, 4, 0, 4.6)]
    out += ink(art, [(46, 98), (64, 92), (82, 98)], 6.4)
    band = [(2, 46), (22, 28), (50, 14), (80, 6), (112, 6), (126, 16), (124, 44), (96, 44), (64, 48), (36, 58), (8, 76)]
    pts = disc_clip(smooth_pts(band, 6), 59)
    k0 = len(out)
    out += [path(poly_d([(x + 1, y + 3) for x, y in disc_clip(smooth_pts(band, 6), 57.6)]), FACE['deep'], .35),
            path(poly_d(pts), art.lin([(0, '#ffffff'), (.5, '#f3f7fa'), (1, '#c8d4de')], 0, 0, .3, 1))]
    for k in (.33, .66):
        line = [lerp(a, b, k) for a, b in zip([(6, 46), (26, 30), (52, 16), (82, 8), (114, 8)],
                                              [(10, 74), (36, 56), (64, 46), (96, 42), (122, 42)])]
        out += crease(art, line, 1.8, '#94a6b6', .55)
    out += [path(poly_d(disc_clip(rounded_pts([(70, 18), (94, 14), (97, 36), (73, 40)], 3), 59)),
                 art.lin([(0, '#fff6ec'), (1, '#e8d8c4')])),
            ellipse(83, 27, 6, 5, art.fade('#d84a3a', .55)),
            glass(art, pts, '#ffffff', hl=.3, dots=0, edge=.2)]
    out[k0:] = mark('bandage', out[k0:])
    return out


def nauseated(art):
    """🤢 nauseated face: queasy and green: the face gone pale green, eyes squeezed, cheeks puffed, the mouth a
    wobbly line holding it in."""
    out = [face(art, GREEN_SKIN, '#e8ffa0'), wash(art, '#ffe066', True, .4, .35),
           mark('cheek', [ellipse(32, 84, 15, 11, art.fade('#d8f878', .6))]), mark('cheek', [ellipse(96, 84, 15, 11, art.fade('#d8f878', .6))]),
           calm_pair(art, 54, 20, 11, 6.6, 8), brows(art, 36, 20, 18, 5, 0, 4.6)]
    out += mark('mouth', ink(art, [(38, 92), (46, 86), (55, 93), (64, 86), (73, 93), (82, 86), (90, 91)], 6.6, .5, 0, ('#3a4a08', '#1e2a04')))
    return out


def vomiting(art):
    """🤮 face vomiting: green, the eyes shut tight, the mouth wide open and a stream of green vomit pouring out and
    down."""
    out = [face(art, GREEN_SKIN, '#e8ffa0'), wash(art, '#ffe066', True, .4, .45),
           squint_pair(art, 44, 22, 14, 7.6), brows(art, 24, 22, 17, 3, 0, 4.4)]
    mp = ellipse_pts(64, 76, 22, 12, 36)
    out += mouth_hole(art, mp)
    stream = [(44, 74), (84, 74), (90, 92), (98, 108), (110, 116), (114, 122), (106, 125), (64, 126), (22, 125), (14, 121),
              (24, 114), (32, 100), (40, 86)]
    out += mark('stream', [path(smooth_d(stream, k=.8), art.lin([(0, '#fff27a'), (.4, '#e4e030'), (1, '#a8a810')], 0, 0, 1, 0)),
            path(smooth_d([(52, 84), (60, 82), (56, 106), (46, 124), (38, 124)], k=.8), art.lin([(0, WHITE, .55), (1, WHITE, 0)])),
            circle(84, 106, 4.4, '#8a8a10', .85), circle(40, 112, 3.4, '#c0a018', .9), circle(70, 118, 3, '#fff8b0', .85)], x=64, y=74)
    return out


def hot(art):
    """🥵 hot face: overheated: the face red-hot, sweat running at the temples, heavy eyes, the tongue hanging out
    panting."""
    out = [face(art, RED_SKIN, '#ff9a60'), wash(art, '#ffb03a', True, .3, .3), eyes(art, 50, 19, 9, 10.8, look=(0, 1.5), lid=.45),
           brows(art, 33, 20, 18, 4, 0, 4.6, )]
    pts = smile_pts(36, 92, 76, 74, 96)
    out += mouth_hole(art, pts)
    out += tongue_out(art, 66, 87, 15, 34)
    out += [tear3d(art, 13, 56, 14, 10), tear3d(art, 115, 54, 14, -10), tear3d(art, 104, 24, 10, -20), tear3d(art, 24, 26, 8, 20)]
    return out


def cold(art):
    """🥶 cold face: frozen blue, frost and icicles on the top of the head, teeth chattering, eyes wide."""
    out = [face(art, dict(hi='#d6f0ff', light='#86c8f8', base='#4aa0ec', shade='#2a7ed6', deep='#1a56b0', bounce='#3a8ae0'), '#c8ecff')]
    frost = [(6, 56), (16, 34), (34, 16), (64, 6), (94, 16), (112, 34), (122, 56), (116, 48), (110, 54), (104, 42), (96, 50),
             (90, 38), (82, 46), (74, 36), (66, 44), (58, 34), (50, 44), (42, 36), (34, 48), (26, 40), (20, 52), (12, 48)]
    fp = disc_clip(smooth_pts(frost, 5), 58.4)
    # the frost and its icicles are part of the head's surface (marked 'face'): an animation keeps them on the head,
    # never sliding as loose features
    ice = [path(poly_d(fp), art.lin([(0, '#ffffff'), (.6, '#eaf8ff'), (1, '#bfe6fb')]))]
    for x, y, l in ((26, 44, 15), (46, 40, 11), (66, 40, 17), (88, 42, 13), (106, 49, 12)):
        ice.append(path(smooth_d([(x - 4.4, y - 2), (x + 4.4, y - 2), (x + .3, y + l)], k=.4), art.lin([(0, '#ffffff'), (1, '#9ad6fa')])))
    out += mark('face', ice)
    out += [eyes(art, 66, 19, 9.4, 12.4), brows(art, 52, 20, 17, 3, -1, 4.6, )]
    pts = rounded_pts([(34, 88), (94, 88), (92, 110), (36, 110)], 9, 5)
    out += mouth_hole(art, pts)
    out += teeth_band(art, pts, 70, 98.6, True, (49, 64, 79), .4) + teeth_band(art, pts, 100.6, 118, False, (49, 64, 79), .4)
    out += mark('face', [glass(art, fp, '#ffffff', hl=.4, dots=0, edge=.2)])
    return out


def woozy(art):
    """🥴 woozy face: tipsy: the head tilted, one eye wider than the other, both heavy-lidded, flushed cheeks, a
    wobbly smile."""
    feats = [blush(art, 78, 36, 13, 8.5, .8), lidded(art, 45, 52, 10, 12.6, (1, 1), .42),
             lidded(art, 85, 55, 7, 8.6, (-1, 1), .3),
             brow(art, 33, 35, 56, 36, 4.6, -2), brow(art, 76, 43, 94, 40, 4.6, -1)]
    feats += ink(art, [(38, 88), (47, 82), (57, 90), (68, 83), (78, 91), (90, 82)], 6.6)
    return [face(art), group(feats, 'rotate(14 64 64)')]


def x_eye(art, cx, cy, s=11):
    return ink(art, [(cx - s, cy - s), (cx + s, cy + s)], 8, .6) + ink(art, [(cx + s, cy - s), (cx - s, cy + s)], 8, .6)


def crossed_out(art):
    """😵 face with crossed-out eyes: knocked out: the eyes crossed out, the mouth a stunned small 'o'."""
    return [face(art), mark('eye', x_eye(art, 42, 50), cx=42, cy=50), mark('eye', x_eye(art, 86, 50), cx=86, cy=50),
            o_mouth(art, 64, 90, 11, 12)]


def spiral(art, cx, cy, r=11, turns=2.4, d=1):
    pts = []
    n = 40
    for i in range(n + 1):
        u = i / n
        a = d * u * turns * 360
        pts.append(polar(cx, cy, 1 + r * u, a))
    return ink(art, pts, 5.4, .5, .25, k=3)


def spiral_eyes(art):
    """😵‍💫 face with spiral eyes: dizzy: the eyes turned into spirals, the mouth wobbly and open."""
    out = [face(art), circle(42, 50, 17, '#fffaf0', .95), circle(86, 50, 17, '#fffaf0', .95),
           mark('spiral', [spiral(art, 42, 50, 15, 2.4, 1)], cx=42, cy=50), mark('spiral', [spiral(art, 86, 50, 15, 2.4, -1)], cx=86, cy=50)]
    pts = smooth_pts([(48, 84), (64, 81), (80, 85), (78, 99), (64, 101), (50, 97)], 6)
    out += mouth_hole(art, pts)
    return out


def exploding(art):
    """🤯 exploding head: mind blown: the top of the head bursting into a fiery explosion with a cloud of smoke,
    the face below wide-eyed, mouth open in shock."""
    out = [face(art), eyes(art, 68, 19, 9.4, 12.4), brows(art, 54, 20, 17, 3, -1, 4.6, ), o_mouth(art, 64, 100, 11, 12)]
    # the broken rim of the skull
    burst = []
    for i in range(15):
        a = 180 + i * 180 / 14
        r = 63 if i % 2 == 1 else 40
        x, y = polar(64, 50, r, a)
        burst.append((x, 50 + (y - 50) * .76))
    burst += [(120, 50), (8, 50)]
    inner = [(x, 50 + (y - 50) * .76) for x, y in (polar(64, 50, 40 if i % 2 == 1 else 24, 180 + i * 180 / 14) for i in range(15))] + [(100, 50), (28, 50)]
    out += [path(poly_d(burst), art.rad([(0, '#ffb02a'), (.45, '#ff7a1a'), (1, '#d8281a')], .5, .95, .95)),
            path(poly_d(inner), art.rad([(0, '#fffbe0'), (.5, '#ffe45a'), (1, '#ffa81e')], .5, .95, .9))]
    rim2 = [(8, 51), (20, 47), (30, 53), (42, 46), (52, 53), (64, 46), (76, 53), (88, 46), (98, 53), (108, 47), (120, 51)]
    out.append(path(poly_d(disc_clip(strip_pts(rim2, 3.4), 57.6)), '#9a3a0a', .75))
    out += puff(art, 64, 18, 24, 10, 5, .22, .4, m=dict(hi='#ffffff', light='#f4f0ec', base='#d8d2cc', shade='#b0a8a0',
                                                        deep='#8a827a', bounce='#a09890'))
    return out


# ---------------------------------------------------------------- face-hat, face-glasses

HAT = [(2, 27), (14, 34), (30, 38), (31, 24), (37, 12), (48, 5), (57, 7), (64, 10), (71, 7), (80, 5), (91, 12),
       (97, 24), (98, 38), (114, 34), (126, 27), (124, 37), (112, 47), (90, 53), (64, 55), (38, 53), (16, 47), (4, 37)]


def cowboy(art):
    """🤠 cowboy hat face: a happy grin under a brown leather cowboy hat, the whole hat one solid: the tall crown
    pinched at the front, the band, the wide brim curling up at the sides, its shadow on the forehead."""
    leather = dict(hi='#eab680', light='#c8874a', base='#a8632c', shade='#874a1e', deep='#5e3112', bounce='#7a4420')
    out = [face(art, cy=70, r=55), eyes(art, 67, 18, 8.2, 11), brows(art, 53, 19, 17, 0, -2, 4.2),
           mouth_open(art, 83, 109, 24, curve=2.4)]
    out += [ellipse(64, 59, 46, 9, art.fade('#a8520a', .55))]                                  # the brim's shadow
    hat = [path(smooth_d(HAT), art.ball(leather, .4, .3, .85))]
    # the brim: shade where the crown meets it, the underside of the near edge darker
    hat += [path(smooth_d([(14, 35), (30, 39), (64, 43), (98, 39), (114, 35), (98, 44), (64, 48), (30, 44)]), leather['deep'], .35),
            path(smooth_d([(8, 39), (30, 47), (64, 51), (98, 47), (120, 39), (112, 47), (90, 53), (64, 55), (38, 53), (16, 47)]),
                 art.lin([(0, leather['deep'], 0), (1, leather['deep'], .55)]))]
    # the crown: the front pinch, the dent on top, a soft light on its lit side, the band
    hat += [path(smooth_d([(58, 9), (64, 14), (70, 9), (67, 30), (61, 30)], k=.6), leather['deep'], .4),
            ellipse(64, 9, 10, 2.5, art.fade(leather['deep'], .5)),
            ellipse(46, 19, 6, 12, art.fade(WHITE, .25), rot=8)]
    hat.append(path(poly_d(strip_pts(bezier_pts((31, 31), (64, 38), (97, 31), n=12), 6.6)), art.lin([(0, '#5a3214'), (1, '#341a08')])))
    hat.append(glass(art, smooth_pts(HAT, 5), '#ffd8a8', hl=.3, dots=0, edge=0))
    # the hat a little smaller than the tile (5 %), its drop shadow only where it falls on the face
    T = lambda x, y: (64 + (x - 64) * .94, 30 + (y - 30) * .94)
    shadow = clip(smooth_pts([T(x + 1, y + 3) for x, y in HAT], 4), circle_pts(64, 70, 54.6, 72))
    if len(shadow) > 2:
        out.append(path(poly_d(shadow), '#5a2a0a', .3))
    out += mark('hat', [group(hat, 'translate(64 30) scale(.94) translate(-64 -30)')], x=64, y=46)
    return out


def disguised(art):
    """🥸 disguised face: a cheap disguise: thick black glasses with a big pink plastic nose, bushy brows and a
    bushy moustache."""
    out = [face(art), smile_line(art, 64, 80, 18, 5.4, 40, 140)]
    out += [eye_real(art, 42, 52, 7.6, 9.8), eye_real(art, 86, 52, 7.6, 9.8)]
    k0 = len(out)
    frame = art.lin([(0, '#3a3a40'), (1, '#121216')])
    for x in (42, 86):
        out.append(path(poly_d(ellipse_pts(x, 52, 18, 16, 40)) + poly_d(ellipse_pts(x, 52, 12.6, 11, 40)[::-1]), frame))
    out.append(path(poly_d(strip_pts(bezier_pts((58, 50), (64, 46), (70, 50), n=8), 5)), frame))
    for x0, x1 in ((22, 60), (68, 106)):
        out.append(path(smooth_d([(x0, 36), (x0 + 6, 25), ((x0 + x1) / 2, 22), (x1 - 3, 27), (x1, 34), ((x0 + x1) / 2, 31)], k=.8),
                        art.lin([(0, '#4a3020'), (1, '#1e120a')])))
    out += [path(smooth_d([(64, 48), (75, 60), (80, 74), (72, 82), (56, 82), (48, 74), (53, 60)]), art.ball(ramp('#f7a0a0'), .4, .3, .8)),
            ellipse(59, 62, 3.6, 6, WHITE, .55, 15)]
    out[k0:] = mark('disguise', out[k0:], x=64, y=52)
    k1 = len(out)
    stache = [(64, 84), (76, 79), (92, 81), (108, 90), (96, 98), (82, 95), (70, 93), (64, 91), (58, 93), (46, 95), (32, 98),
              (20, 90), (36, 81), (52, 79)]
    out += [path(smooth_d([(x + .8, y + 2) for x, y in stache]), FACE['deep'], .4),
            path(smooth_d(stache), art.lin([(0, '#5a3a24'), (1, '#24140a')]))]
    for x in (42, 53, 75, 86):
        out += crease(art, [(x, 84), (x + (x - 64) * .2, 92)], 1.4, '#8a6040', .5, soft=False)
    out[k1:] = mark('stache', out[k1:], x=64, y=84)
    return out


def nerd(art):
    """🤓 nerd face: thick round dark glasses magnifying the eyes, a goofy grin with two buck teeth."""
    out = [face(art)]
    frame = art.lin([(0, '#4a3a30'), (1, '#1a120c')])
    for x in (42, 86):
        out += [circle(x, 52, 18, art.fade('#9ad0ff', .2)), eye_real(art, x, 52, 11.5, 14.5)]
        out.append(path(poly_d(circle_pts(x, 52, 23, 48)) + poly_d(circle_pts(x, 52, 17, 48)[::-1]), frame))
        out.append(path(poly_d(strip_pts(ellipse_pts(x, 52, 14, 14, 12, a0=200, a1=250), 3, 1)), WHITE, .7))
    out += [path(poly_d(strip_pts(bezier_pts((59, 50), (64, 46), (69, 50), n=8), 5.4)), frame),
            path(poly_d(strip_pts([(20, 48), (6, 44)], 5.4, 4)), frame), path(poly_d(strip_pts([(108, 48), (122, 44)], 5.4, 4)), frame)]
    out[1:] = mark('glasses', out[1:])
    k = len(out)
    out += ink(art, [(38, 86), (52, 92), (64, 93.5), (76, 92), (90, 86)], 6.6)
    out += [rect(54, 91, 9.6, 14, 3, art.lin([(0, WHITE), (1, '#e6ddd2')])), rect(64.4, 91, 9.6, 14, 3, art.lin([(0, WHITE), (1, '#e6ddd2')])),
            rect(63.2, 91.5, 1.6, 13, .6, '#9a8a7a', .7)]
    out[k:] = mark('mouth', out[k:])
    return out


def monocle(art):
    """🧐 face with monocle: inspecting closely: one brow raised high, the other eye magnified behind a gold monocle
    on a chain, the mouth pursed in a flat line."""
    gold = dict(hi='#fff3b0', light='#ffd75a', base='#e6aa22', shade='#b87a10', deep='#7a4e06', bounce='#c48a1a')
    out = [face(art), lidded(art, 42, 56, 8, 9.4, (1, 0), .35), brow(art, 31, 44, 52, 44, 4.8, 0)]
    out += [circle(83, 52, 20, art.fade('#bfe4ff', .4)), eye_real(art, 83, 52, 13, 16, look=(-1, 0)),
            brow(art, 66, 24, 98, 21, 5.6, -5)]
    ring_ = poly_d(circle_pts(83, 52, 24, 48)) + poly_d(circle_pts(83, 52, 19, 48)[::-1])
    k0 = len(out)
    out += [path(poly_d(circle_pts(84, 54.5, 24, 32)) + poly_d(circle_pts(84, 54.5, 19, 32)[::-1]), FACE['deep'], .4, evenodd=True),
            path(ring_, art.lin([(0, gold['hi']), (.4, gold['base']), (1, gold['deep'])], 0, 0, 1, 1), evenodd=True),
            path(poly_d(strip_pts(ellipse_pts(83, 52, 15, 15, 10, a0=200, a1=250), 3, 1)), WHITE, .75)]
    chain = [(100, 68), (106, 81), (108, 94), (104, 106), (97, 114)]
    for i, (x, y) in enumerate(smooth_pts(chain, 3, False)):
        out.append(ellipse(x, y, 2.4, 1.9, art.lin([(0, gold['light']), (1, gold['shade'])])))
    out[k0:] = mark('monocle', out[k0:], x=83, y=52)
    out += mark('mouth', ink(art, [(46, 92), (60, 91), (74, 90)], 6.4))
    return out


DRAW = {
    '1f637': mask, '1f912': thermometer, '1f915': bandage, '1f922': nauseated, '1f92e': vomiting, '1f975': hot,
    '1f976': cold, '1f974': woozy, '1f635': crossed_out, '1f635-200d-1f4ab': spiral_eyes, '1f92f': exploding,
    '1f920': cowboy, '1f978': disguised, '1f913': nerd, '1f9d0': monocle,
}
