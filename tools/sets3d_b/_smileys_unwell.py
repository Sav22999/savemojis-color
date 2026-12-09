"""SavEmojis Color 3D — smileys: face-unwell (😷 🤒 🤕 🤢 🤮 🥵 🥶 🥴 😵 😵‍💫 🤯), face-hat (🤠 🥸) and face-glasses
(🤓 🧐). 🤧 is with the faces with hands; 🥳 and 😎 are the approved sample drawings."""

from sets3d_b._smileys_kit import *  # noqa: F401,F403

FABRIC = dict(hi='#ffffff', light='#ffffff', base='#f2f7fb', shade='#d5e2ee', deep='#b2c4d6', bounce='#c8d8e6')


def disc_clip(pts, r=57.6):
    return clip(pts, circle_pts(64, 64, r, 72))


def mask(art):
    """😷 face with medical mask: a white surgical mask over the nose and mouth, its pleats following the curve of
    the face, the ear loops running to the sides; worried eyes above it."""
    outline = [(18, 68), (40, 62), (64, 60), (88, 62), (110, 68), (108, 86), (102, 102), (84, 111), (64, 113),
               (44, 111), (26, 102), (20, 86)]
    pts = smooth_pts(outline, 6)
    out = [face(art), eyes(art, 44, 19, 8.6, 11.4, look=(0, .5)), brows(art, 28, 20, 18, 3, -1, 4.4)]
    for s in (-1, 1):
        loop = [(64 + s * 44, 70), (64 + s * 52, 62), (64 + s * 57, 54)]
        out.append(path(poly_d(disc_clip(strip_pts(smooth_pts(loop, 4, False), 3.2, 2.2))), art.lin([(0, '#ffffff'), (1, '#c8d6e4')])))
    out += [path(smooth_d([(x + 1, y + 2.5) for x, y in outline]), FACE['deep'], .35),
            path(smooth_d(outline), art.ball(FABRIC, .4, .25, .85))]
    for y0, y1, op in ((76, 72, .5), (88, 85, .5), (99, 97, .4)):
        out += crease(art, [(26, y0), (64, y1), (102, y0)], 2.2, '#9aaec4', op)
        out += crease(art, [(28, y0 - 3), (64, y1 - 3), (100, y0 - 3)], 1.6, '#ffffff', .8, soft=False)
    out.append(glass(art, pts, '#e8f2ff', hl=.3, dots=0, edge=.25))
    return out


def thermometer(art):
    """🤒 face with thermometer: feverish: heavy sad eyes, flushed cheeks, a glass thermometer sticking out of the
    corner of the mouth, its red column risen high."""
    out = [face(art), blush(art, 76, 36, 12, 8, .55), eyes(art, 52, 19, 8.6, 10.6, look=(0, 1.5), lid=.42),
           brows(art, 36, 20, 18, 5, 1, 4.4)]
    out += ink(art, [(44, 92), (54, 88), (66, 89)], 5.6)
    p0, p1 = (64, 89), (112, 64)
    out += [path(capsule_d((p0[0] + 1, p0[1] + 3), (p1[0] + 1, p1[1] + 3), 4.8, 4.2), FACE['deep'], .4),
            path(capsule_d(p0, p1, 4.8, 4.2), side_gradient(art, dict(hi='#ffffff', light='#ffffff', base='#eef6fb',
                                                                     shade='#c7d9e6', deep='#9fb6c8', bounce='#c0d2e0'), p0, p1, 5)),
            path(capsule_d((68, 87), (98, 71.4), 1.8), art.lin([(0, '#ff5a5a'), (1, '#c81e2e')])),
            circle(65, 88.5, 4.6, art.ball(RED, .4, .3, .8)),
            path(capsule_d((70, 84.2), (108, 64.6), .8), WHITE, .8)]
    out += ink(art, [(60, 93), (68, 92.6), (74, 90)], 4.6, .4, .2)
    return out


def bandage(art):
    """🤕 face with head-bandage: hurt: a white bandage wound around the top of the head, a sore, unhappy face."""
    out = [face(art), eyes(art, 56, 19, 8.6, 11, look=(0, 1), lid=.2), brows(art, 41, 20, 18, 4, 0, 4.4)]
    out += ink(art, [(48, 94), (64, 89), (80, 94)], 5.6)
    band = [(4, 50), (24, 36), (50, 24), (80, 16), (112, 14), (122, 20), (120, 36), (96, 36), (64, 42), (36, 54), (10, 70)]
    pts = disc_clip(smooth_pts(band, 6), 59)
    out += [path(poly_d([(x + 1, y + 3) for x, y in disc_clip(smooth_pts(band, 6), 57.6)]), FACE['deep'], .35),
            path(poly_d(pts), art.lin([(0, '#ffffff'), (.5, '#f3f7fa'), (1, '#c8d4de')], 0, 0, .3, 1))]
    for k in (.33, .66):
        line = [lerp(a, b, k) for a, b in zip([(6, 50), (26, 36), (52, 24), (82, 16), (114, 14)],
                                              [(10, 70), (36, 54), (64, 42), (96, 36), (120, 36)])]
        out += crease(art, disc_clip(line, 58) if False else line, 1.2, '#a8b8c6', .35)
    out += [path(poly_d(disc_clip(rounded_pts([(70, 22), (90, 18), (93, 34), (73, 38)], 3), 59)),
                 art.lin([(0, '#fff6ec'), (1, '#e8d8c4')])),
            glass(art, pts, '#ffffff', hl=.3, dots=0, edge=.2)]
    return out


def nauseated(art):
    """🤢 nauseated face: queasy and green: the face gone pale green, eyes squeezed, cheeks puffed, the mouth a
    wobbly line holding it in."""
    out = [face(art, GREEN_SKIN, '#e8ffa0'), wash(art, '#ffe066', True, .45, .5),
           ellipse(36, 82, 12, 9, art.fade('#c8f070', .5)), ellipse(92, 82, 12, 9, art.fade('#c8f070', .5)),
           calm_pair(art, 54, 20, 10, 5.4, 6), brows(art, 37, 20, 18, 4, 0, 4.4)]
    out += ink(art, [(42, 90), (50, 86), (58, 91), (66, 86), (74, 91), (82, 86), (88, 89)], 5.4, .5, 0, ('#4a5a10', '#2a3a06'))
    return out


def vomiting(art):
    """🤮 face vomiting: green, the eyes shut tight, the mouth wide open and a stream of green vomit pouring out and
    down."""
    out = [face(art, GREEN_SKIN, '#e8ffa0'), wash(art, '#ffe066', True, .4, .45),
           squint_pair(art, 50, 21, 11, 6.2), brows(art, 32, 21, 17, 3, 0, 4.2)]
    mp = ellipse_pts(64, 82, 17, 10, 36)
    out += mouth_hole(art, mp)
    stream = [(48, 80), (80, 80), (84, 96), (90, 112), (96, 124), (100, 128), (28, 128), (34, 118), (40, 104), (44, 92)]
    out += [path(smooth_d(stream, k=.8), art.lin([(0, '#c8e65a'), (.4, '#8cc43a'), (1, '#5a9a26')], 0, 0, 1, 0)),
            path(smooth_d([(54, 88), (60, 86), (58, 108), (52, 124), (46, 124)], k=.8), art.lin([(0, WHITE, .5), (1, WHITE, 0)])),
            circle(78, 108, 3.4, '#6aa82e', .8), circle(46, 112, 2.6, '#e8f080', .9), circle(70, 120, 2.2, '#e8f080', .8)]
    return out


def hot(art):
    """🥵 hot face: overheated: the face red-hot, sweat running at the temples, heavy eyes, the tongue hanging out
    panting."""
    out = [face(art, HOT_SKIN, '#ffb070'), wash(art, '#ffd04a', True, .35, .35), eyes(art, 52, 19, 8.6, 10.6, look=(0, 1.5), lid=.42),
           brows(art, 36, 20, 18, 4, 0, 4.4, )]
    pts = smile_pts(40, 88, 79, 77, 97)
    out += mouth_hole(art, pts)
    out += tongue_out(art, 66, 90, 11, 24)
    out += [tear3d(art, 14, 54, 9, 10), tear3d(art, 113, 52, 9, -10), tear3d(art, 106, 30, 6.5, -20)]
    return out


def cold(art):
    """🥶 cold face: frozen blue, frost and icicles on the top of the head, teeth chattering, eyes wide."""
    out = [face(art, BLUE_SKIN, '#d8f4ff')]
    frost = [(6, 56), (16, 34), (34, 16), (64, 6), (94, 16), (112, 34), (122, 56), (116, 46), (110, 52), (104, 40), (96, 48),
             (90, 36), (82, 44), (74, 34), (66, 42), (58, 32), (50, 42), (42, 34), (34, 46), (26, 38), (20, 50), (12, 46)]
    fp = disc_clip(smooth_pts(frost, 5), 58.4)
    out += [path(poly_d(fp), art.lin([(0, '#ffffff'), (.6, '#eaf8ff'), (1, '#bfe6fb')]))]
    for x, y, l in ((30, 42, 12), (58, 37, 10), (88, 41, 13), (106, 47, 9)):
        out.append(path(smooth_d([(x - 3.4, y - 2), (x + 3.4, y - 2), (x + .3, y + l)], k=.4), art.lin([(0, '#ffffff'), (1, '#a8dcfa')])))
    out += [eyes(art, 60, 19, 9, 12), brows(art, 46, 20, 17, 3, -1, 4.4, )]
    pts = rounded_pts([(40, 86), (88, 86), (86, 104), (42, 104)], 8, 5)
    out += mouth_hole(art, pts)
    out += teeth_band(art, pts, 70, 94, True, (52, 64, 76), .35) + teeth_band(art, pts, 96, 112, False, (52, 64, 76), .35)
    out.append(glass(art, fp, '#ffffff', hl=.4, dots=0, edge=.2))
    return out


def woozy(art):
    """🥴 woozy face: tipsy: the head tilted, one eye wider than the other, both heavy-lidded, flushed cheeks, a
    wobbly smile."""
    feats = [blush(art, 78, 36, 12, 7.5, .6), lidded(art, 45, 52, 9, 11.4, (1, 1), .4),
             lidded(art, 84, 54, 7, 8.6, (-1, 1), .3),
             brow(art, 34, 36, 55, 37, 4.4, -2), brow(art, 75, 42, 93, 39, 4.4, -1)]
    feats += ink(art, [(42, 88), (50, 84), (58, 89), (68, 85), (76, 90), (86, 84)], 5.4)
    return [face(art), group(feats, 'rotate(12 64 64)')]


def x_eye(art, cx, cy, s=8):
    return ink(art, [(cx - s, cy - s), (cx + s, cy + s)], 6, .55) + ink(art, [(cx + s, cy - s), (cx - s, cy + s)], 6, .55)


def crossed_out(art):
    """😵 face with crossed-out eyes: knocked out: the eyes crossed out, the mouth a stunned small 'o'."""
    return [face(art), x_eye(art, 44, 52), x_eye(art, 84, 52), o_mouth(art, 64, 89, 9, 10)]


def spiral(art, cx, cy, r=11, turns=2.4, d=1):
    pts = []
    n = 40
    for i in range(n + 1):
        u = i / n
        a = d * u * turns * 360
        pts.append(polar(cx, cy, 1 + r * u, a))
    return ink(art, pts, 4.4, .5, .25, k=3)


def spiral_eyes(art):
    """😵‍💫 face with spiral eyes: dizzy: the eyes turned into spirals, the mouth wobbly and open."""
    out = [face(art), circle(44, 52, 12.5, '#fffaf0', .9), circle(84, 52, 12.5, '#fffaf0', .9),
           spiral(art, 44, 52, 11, 2.3, 1), spiral(art, 84, 52, 11, 2.3, -1)]
    pts = smooth_pts([(50, 84), (64, 82), (78, 85), (76, 96), (64, 98), (52, 95)], 6)
    out += mouth_hole(art, pts)
    return out


def exploding(art):
    """🤯 exploding head: mind blown: the top of the head bursting into a fiery explosion with a cloud of smoke,
    the face below wide-eyed, mouth open in shock."""
    out = [face(art), eyes(art, 66, 19, 9, 11.6), brows(art, 52, 20, 17, 3, -1, 4.4, ), o_mouth(art, 64, 98, 10, 11)]
    # the broken rim of the skull
    rim = [(10, 44), (22, 40), (30, 46), (42, 38), (52, 45), (64, 37), (76, 45), (88, 38), (98, 46), (108, 39), (118, 45)]
    out.append(path(poly_d(strip_pts(rim, 3)), '#b5600a', .5))
    burst = []
    for i in range(22):
        a = 180 + i * 180 / 21
        r = 52 if i % 2 == 0 else 38
        burst.append(polar(64, 44, r, a))
    burst += [(118, 46), (10, 46)]
    out += [path(smooth_d(burst, k=.55), art.rad([(0, '#fff6b0'), (.35, '#ffd23a'), (.7, '#ff8a1e'), (1, '#e8461a')], .5, .9, .9))]
    out += puff(art, 64, 18, 34, 15, 6, .2, .4, m=dict(hi='#ffffff', light='#f4f0ec', base='#d8d2cc', shade='#b0a8a0',
                                                       deep='#8a827a', bounce='#a09890'))
    out.append(ellipse(64, 40, 26, 6, art.fade('#fff8d0', .8)))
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
    out += [path(smooth_d([(x + 1, y + 3) for x, y in HAT]), '#5a2a0a', .3),
            path(smooth_d(HAT), art.ball(leather, .4, .3, .85))]
    # the brim: shade where the crown meets it, the underside of the near edge darker
    out += [path(smooth_d([(14, 35), (30, 39), (64, 43), (98, 39), (114, 35), (98, 44), (64, 48), (30, 44)]), leather['deep'], .35),
            path(smooth_d([(8, 39), (30, 47), (64, 51), (98, 47), (120, 39), (112, 47), (90, 53), (64, 55), (38, 53), (16, 47)]),
                 art.lin([(0, leather['deep'], 0), (1, leather['deep'], .55)]))]
    # the crown: the front pinch, the dent on top, a soft light on its lit side, the band
    out += [path(smooth_d([(58, 9), (64, 14), (70, 9), (67, 30), (61, 30)], k=.6), leather['deep'], .4),
            ellipse(64, 9, 10, 2.5, art.fade(leather['deep'], .5)),
            ellipse(46, 19, 6, 12, art.fade(WHITE, .25), rot=8)]
    out.append(path(poly_d(strip_pts(bezier_pts((31, 31), (64, 38), (97, 31), n=12), 6.6)), art.lin([(0, '#5a3214'), (1, '#341a08')])))
    out.append(glass(art, smooth_pts(HAT, 5), '#ffd8a8', hl=.3, dots=0, edge=0))
    return out


def disguised(art):
    """🥸 disguised face: a cheap disguise: thick black glasses with a big pink plastic nose, bushy brows and a
    bushy moustache."""
    out = [face(art), smile_line(art, 64, 78, 18, 5, 40, 140)]
    out += [eye_real(art, 44, 54, 7.2, 9.4), eye_real(art, 84, 54, 7.2, 9.4)]
    frame = art.lin([(0, '#3a3a40'), (1, '#121216')])
    for x in (44, 84):
        out.append(path(poly_d(ellipse_pts(x, 54, 15, 13.5, 40)) + poly_d(ellipse_pts(x, 54, 11.4, 10, 40)[::-1]), frame))
    out.append(path(poly_d(strip_pts(bezier_pts((57, 52), (64, 48), (71, 52), n=8), 4)), frame))
    for x0, x1 in ((28, 58), (70, 100)):
        out.append(path(smooth_d([(x0, 40), (x0 + 6, 31), ((x0 + x1) / 2, 29), (x1 - 3, 33), (x1, 39), ((x0 + x1) / 2, 36)], k=.8),
                        art.lin([(0, '#4a3020'), (1, '#1e120a')])))
    out += [path(smooth_d([(64, 52), (72, 62), (76, 72), (70, 78), (58, 78), (52, 72), (56, 62)]), art.ball(ramp('#f7a0a0'), .4, .3, .8)),
            ellipse(60, 63, 3, 5, WHITE, .5, 15)]
    stache = [(64, 80), (74, 76), (88, 78), (100, 86), (92, 92), (80, 90), (70, 88), (64, 86), (58, 88), (48, 90), (36, 92),
              (28, 86), (40, 78), (54, 76)]
    out += [path(smooth_d([(x + .8, y + 2) for x, y in stache]), FACE['deep'], .4),
            path(smooth_d(stache), art.lin([(0, '#5a3a24'), (1, '#24140a')]))]
    for x in (44, 54, 74, 84):
        out += crease(art, [(x, 80), (x + (x - 64) * .2, 88)], 1.2, '#8a6040', .5, soft=False)
    return out


def nerd(art):
    """🤓 nerd face: thick round dark glasses magnifying the eyes, a goofy grin with two buck teeth."""
    out = [face(art)]
    frame = art.lin([(0, '#4a3a30'), (1, '#1a120c')])
    for x in (43, 85):
        out += [circle(x, 54, 17, art.fade('#9ad0ff', .15)), eye_real(art, x, 54, 10.5, 13.5)]
        out.append(path(poly_d(circle_pts(x, 54, 20.5, 48)) + poly_d(circle_pts(x, 54, 16, 48)[::-1]), frame))
        out.append(path(poly_d(strip_pts(ellipse_pts(x, 54, 13, 13, 12, a0=200, a1=250), 2.6, 1)), WHITE, .6))
    out += [path(poly_d(strip_pts(bezier_pts((59, 52), (64, 48), (69, 52), n=8), 4.5)), frame),
            path(poly_d(strip_pts([(23, 50), (8, 46)], 4.5, 3.5)), frame), path(poly_d(strip_pts([(105, 50), (120, 46)], 4.5, 3.5)), frame)]
    out += ink(art, [(40, 84), (52, 90), (64, 91.5), (76, 90), (88, 84)], 6)
    out += [rect(56, 89, 7.4, 10, 2.4, art.lin([(0, WHITE), (1, '#e6ddd2')])), rect(64.6, 89, 7.4, 10, 2.4, art.lin([(0, WHITE), (1, '#e6ddd2')])),
            rect(63, 89.5, 1.6, 9, .6, '#b8a898', .6)]
    return out


def monocle(art):
    """🧐 face with monocle: inspecting closely: one brow raised high, the other eye magnified behind a gold monocle
    on a chain, the mouth pursed in a flat line."""
    gold = dict(hi='#fff3b0', light='#ffd75a', base='#e6aa22', shade='#b87a10', deep='#7a4e06', bounce='#c48a1a')
    out = [face(art), lidded(art, 45, 54, 8, 9.4, (1, 0), .35), brow(art, 34, 42, 55, 42, 4.6, 0)]
    out += [circle(83, 52, 16, art.fade('#bfe4ff', .35)), eye_real(art, 83, 52, 11, 13.6, look=(-1, 0)),
            brow(art, 70, 27, 96, 25, 5, -5)]
    ring_ = poly_d(circle_pts(83, 52, 19, 48)) + poly_d(circle_pts(83, 52, 15.6, 48)[::-1])
    out += [path(ring_, art.lin([(0, gold['hi']), (.4, gold['base']), (1, gold['deep'])], 0, 0, 1, 1), evenodd=True),
            path(poly_d(strip_pts(ellipse_pts(83, 52, 12, 12, 10, a0=200, a1=250), 2.6, 1)), WHITE, .7)]
    chain = [(98, 62), (104, 76), (106, 92), (102, 110), (96, 124)]
    for i, (x, y) in enumerate(smooth_pts(chain, 3, False)):
        if i % 1 == 0:
            out.append(ellipse(x, y, 1.9, 1.5, art.lin([(0, gold['light']), (1, gold['shade'])])))
    out += ink(art, [(48, 89), (62, 88), (76, 87)], 5.6)
    return out


DRAW = {
    '1f637': mask, '1f912': thermometer, '1f915': bandage, '1f922': nauseated, '1f92e': vomiting, '1f975': hot,
    '1f976': cold, '1f974': woozy, '1f635': crossed_out, '1f635-200d-1f4ab': spiral_eyes, '1f92f': exploding,
    '1f920': cowboy, '1f978': disguised, '1f913': nerd, '1f9d0': monocle,
}
