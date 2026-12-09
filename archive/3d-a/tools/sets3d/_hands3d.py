"""SavEmojis Color 3D — hands and people of the sample.

Hands are drawn organically: each hand is ONE continuous outline (palm, fingers and thumb flowing into each other, with
concave webs between the fingers), written with `finger()` and hand-placed anchors and joined by cubic Béziers. It is
shaded as one volume (one gradient + the glass coat); fingers pressed together, joints and palm lines are soft tapered
creases, knuckles get soft low-opacity highlights, nails are small organic shapes with a subtle shine.
`hand()` is the shared builder: every hand emoji (and skin tone, through `m = skin_ramp(tone)`) is made with it.
"""

import math

from kit3d import *  # noqa: F401,F403

M = SKIN


def hand(art, contour, m=M, creases=(), knuckles=(), nails=(), pads=(), hl=.45, light=(.38, .3), dots=.8):
    """A hand from its outline and its inner details.
    creases: [(points, width, opacity)]; knuckles / pads: [(x, y, rx, ry, rot)] soft highlights;
    nails: [(tip, toward, w, l)]."""
    out = [path(smooth_d(contour), art.ball(m, light[0], light[1], .85))]
    out.append(glass(art, smooth_pts(contour, 6), lighter(m['light'], .3), hl=hl, dots=dots, rim=.7, edge=.45))
    shade = deeper(m['deep'], .12)
    for c in creases:
        pts, w, op = c
        out += crease(art, pts, w, shade, op)
    for x, y, rx, ry, rot in knuckles:
        out.append(spec(art, x, y, rx, ry, rot, .4))
    for x, y, rx, ry, rot in pads:
        out.append(spec(art, x, y, rx, ry, rot, .3))
    for tip, toward, w, l in nails:
        out += nail_organic(art, tip, toward, w, l, m)
    return out


def sleeve(art, x0, y0, x1, y1, color='#4f86e8', tilt=0.0):
    """A shirt cuff: a soft fabric band (gently curved edges, not a rectangle), matte with a gentle glass coat and a
    fold crease. (x0, y0)–(x1, y1) is its box; tilt lifts its right end."""
    c = ramp(color)
    w = x1 - x0
    pts = [(x0 + 1.5, y0 + 2 + tilt * .5), (x0 + w * .35, y0 - 1.2 + tilt * .2), (x0 + w * .7, y0 - .6 - tilt * .2),
           (x1 - 1.5, y0 + 2 - tilt * .5), (x1 + 1, (y0 + y1) / 2), (x1, y1), (x0, y1), (x0 - 1, (y0 + y1) / 2)]
    out = [path(smooth_d(pts, k=.8), art.ball(c, .35, .2, .9)),
           glass(art, smooth_pts(pts, 6), lighter(color, .4), hl=.3, dots=0, edge=.35)]
    out += crease(art, [(x0 + 3, y0 + 8), (x0 + w * .5, y0 + 6.5), (x1 - 3, y0 + 8 - tilt * .3)], 1.6, deeper(color, .4), .35)
    return out


# ---------------------------------------------------------------- 👍

def thumbs_up(art, m=M):
    out = [contact_shadow(art, 70, 123, 42, 4.5, .22)]
    contour = ([(36, 132), (31, 108), (29, 88), (32, 70)]
               + finger((46, 62), (55, 19), 26, 17, bend=-.03, knuckle=.04, skew=.12, tip_k=.74)
               + [(70, 47), (83, 44), (97, 46), (105, 54), (106.5, 62), (101, 67.5),
                  (107, 74), (106, 83), (100, 87.5), (105, 94), (102.5, 103), (96, 106.5),
                  (99, 112), (94, 120), (80, 124), (64, 126), (52, 132)])
    creases = [([(101, 67.5), (90, 69), (76, 67)], 2.2, .5),
               ([(100, 87.5), (89, 88.5), (76, 87)], 2.2, .5),
               ([(96, 106.5), (86, 107.5), (74, 106)], 2, .45),
               ([(70, 47), (66, 58), (62, 72), (63, 86)], 2.4, .45),         # the thumb in front of the index
               ([(84, 52), (88, 58), (86, 62)], 1.3, .25),                   # joint of the curled index
               ([(47.5, 38), (54.5, 39), (61.5, 37)], 1.3, .25)]                   # joint of the thumb
    knuckles = [(100, 56, 5, 3, -20), (102, 77, 4.5, 2.6, -10), (99, 97, 4, 2.4, -10)]
    pads = [(42, 84, 8, 14, 10)]
    out += hand(art, contour, m, creases, knuckles, [((57.5, 21), (54.5, 40), 9.5, 11.5)], pads, hl=.5)
    out += sleeve(art, 18, 106, 58, 130)
    return out


# ---------------------------------------------------------------- 👋

def open_hand_contour():
    """An open right hand, palm to the viewer, fingers apart, wrist down (local coordinates, wrist at y ≈ 64)."""
    return ([(-17, 66), (-21, 48), (-26, 34)]
            + finger((-24, 22), (-46, -2), 18, 13, bend=.06, knuckle=.03, skew=-.25)
            + [(-20, 3)]
            + finger((-15, -8), (-25, -52), 13.5, 10.5, bend=.02)
            + [(-9.5, -7)]
            + finger((-3, -11), (-5, -60), 14, 11, bend=.01, skew=.1)
            + [(3.5, -8.5)]
            + finger((9.5, -9), (15, -53), 13, 10, bend=-.02)
            + [(15, -3.5)]
            + finger((19.5, 1), (32, -34), 11, 8.5, bend=-.04)
            + [(25.5, 12), (27, 28), (23, 46), (17, 66)])


def waving(art, m=M):
    pads = [(-25, -44, 4, 3, -15), (-5, -52, 4, 3, 0), (14, -45, 3.6, 2.8, 10), (29, -28, 3, 2.4, 20), (-38, 2, 5, 4, -40)]
    creases = [([(24, 8), (10, 6), (-2, 2), (-10, -2)], 2, .4),                   # heart line
               ([(-21, 12), (-6, 14), (10, 20)], 1.8, .35),                       # head line
               ([(-13, 4), (-17, 22), (-14, 40), (-8, 52)], 1.8, .35),           # life line round the thenar
               ([(-27, -26), (-21, -27)], 1.2, .3), ([(-8, -32), (-2, -32)], 1.2, .3), ([(10, -29), (16, -27)], 1.2, .3),
               ([(23, -16), (28, -14)], 1.1, .3),
               ([(-25, -13), (-19, -14)], 1.2, .25), ([(-7, -16), (-1, -17)], 1.2, .25), ([(8, -15), (14, -15)], 1.2, .25)]
    parts = hand(art, open_hand_contour(), m, creases, [], [], pads, hl=.4)
    out = [group(parts, 'translate(68 64) rotate(-14) scale(.98)')]
    blue = art.lin([(0, '#a8e2ff'), (1, '#3aa3ec')])
    for pts, w in (([(8, 44), (11, 30), (20, 19)], 4.5), ([(15, 50), (17, 38), (25, 29)], 4),
                   ([(100, 112), (110, 104), (115, 92)], 4.5), ([(98, 103), (106, 97), (110, 87)], 4)):
        out += crease(art, pts, w, '#3aa3ec', 1, soft=False)
    return out


# ---------------------------------------------------------------- 🙏

def folded(art):
    out = [contact_shadow(art, 64, 124, 36, 3.5, .2)]
    for s in (1, -1):                      # the right hand (in shade) first
        m = M if s == -1 else dict(M, hi=M['light'], light=M['base'], base=mix(M['base'], M['shade'], .4),
                                   shade=M['deep'], deep=deeper(M['deep'], .15))
        def X(pts):
            return [(64 + s * (64 - x), y) for x, y in pts]
        contour = X([(36, 130), (30, 108), (30, 90), (32, 74), (34, 62), (36.5, 54), (40.5, 51.5), (41.5, 46), (44, 38),
                     (48, 34.5), (49, 28), (52.5, 20), (56.5, 17), (58, 13), (61, 10.6), (64.4, 11.6), (65, 16), (64.6, 40),
                     (64.6, 80), (64.6, 112), (63, 130)])
        creases = [(X([(40.5, 51.5), (43, 62), (44.5, 72)]), 1.6, .3), (X([(48, 34.5), (50, 50), (51, 66)]), 1.6, .3),
                   (X([(56.5, 17), (57.5, 36), (58.5, 58)]), 1.6, .3),
                   (X([(34, 74), (39, 74)]), 1.2, .25), (X([(42, 60), (46, 61)]), 1.1, .25), (X([(50, 46), (54, 47)]), 1.1, .25)]
        knuckles = [(64 + s * (64 - x), y, 3.5, 2, 0) for x, y in ((40, 74), (47, 72))] if s == -1 else []
        out += hand(art, contour, m, creases, knuckles, [], [], hl=.45 if s == -1 else .25, dots=.8 if s == -1 else 0,
                    light=(.45, .3) if s == -1 else (.2, .3))
        # the thumb lying in front, along the middle, growing out of the fleshy pad of the palm
        thumb = X([(50, 120), (44.5, 106), (46, 92), (51, 79), (56.5, 68), (60.5, 61), (63.4, 65), (63.4, 84), (63.2, 104), (61, 120)])
        out += crease(art, X([(47, 104), (48, 90), (53, 76), (58, 66)]), 3, deeper(m['deep'], .2), .35)
        out.append(path(smooth_d(thumb), art.ball(m, .5 if s == -1 else .2, .3, .85)))
        out.append(glass(art, smooth_pts(thumb, 6), lighter(m['light'], .3), hl=.35 if s == -1 else 0, dots=0, rim=.6, edge=.4))
        out += crease(art, X([(52, 84), (56, 82)]), 1.1, deeper(m['deep'], .1), .3)
        out += nail_organic(art, (64 + s * (64 - 60.8), 62), (64 + s * (64 - 58), 80), 6.5, 9, m)
        out += sleeve(art, 26, 110, 62, 130) if s == -1 else sleeve(art, 66, 110, 102, 130, color='#3f74d4')
    out += crease(art, [(64, 10), (64, 60), (64, 110)], 1.4, '#9a5008', .5, soft=False)
    ray = art.lin([(0, '#ffd23a'), (1, '#ff9a1a')])
    for a in (-152, -128, -52, -28):
        p0, p1 = polar(64, 62, 48, a), polar(64, 62, 58, a)
        out += crease(art, [p0, p1], 4.5, '#ffb52e', 1, soft=False)
    return out


# ---------------------------------------------------------------- 🤔 (used by the thinking face)

def thinking_hand(art, m=M):
    """A relaxed right hand under the chin: the index finger up along the chin, the thumb under it, the other fingers
    loosely curled (back of the hand to the viewer)."""
    contour = ([(10, 134), (9, 118), (12, 104), (17, 96), (24, 92), (31, 91)]
               + finger((40, 95), (58, 76), 13, 10, bend=-.05, knuckle=.06, skew=.15)
               + [(53, 99)]
               + finger((52, 104), (86, 106), 15, 11, bend=.06, knuckle=.04, skew=-.2)
               + [(62, 117), (52, 124), (44, 134)])
    creases = [([(17, 102), (26, 104), (36, 103)], 2, .45), ([(16, 112), (26, 115), (38, 114)], 2, .45),
               ([(18, 122), (28, 125), (40, 124)], 2, .4),                     # the curled fingers
               ([(53, 99), (48, 104), (46, 112)], 2.2, .4),                    # web of the thumb
               ([(46, 88), (50, 90)], 1.2, .3), ([(51, 83), (54, 85)], 1.1, .3), # index joints
               ([(66, 103), (66, 109)], 1.2, .3)]                              # thumb joint
    knuckles = [(22, 95, 4, 2.4, -20), (32, 93, 4, 2.4, -10), (43, 92, 4.5, 2.6, -40)]
    nails = [((57.5, 76.5), (51, 83), 7, 9.5), ((85.5, 105), (72, 105), 7.5, 10)]
    occl = [ellipse(56, 104, 30, 16, art.fade('#9a4c08', .45)),
            path(smooth_d([(x + 3, y + 4) for x, y in contour]), '#c8680c', .25)]
    return occl + hand(art, contour, m, creases, knuckles, nails, [], hl=.45)


# ---------------------------------------------------------------- people

HAIR = dict(hi='#c08a58', light='#94603a', base='#6e4022', shade='#4c2a14', deep='#2e1708', bounce='#5e3618')


def neck_and_shirt(art, color, m=M):
    """Neck, shoulders and arms as continuous curves: the neck grows out under the jaw and flows into the trapezius
    and the round shoulders; the shirt follows them with a soft crew neckline."""
    c = ramp(color)
    neck = [(54, 70), (55, 84), (51, 92), (64, 96), (77, 92), (73, 84), (74, 70)]
    out = [path(smooth_d(neck), art.lin([(0, m['deep']), (.35, m['shade']), (1, m['base'])]))]
    shirt = [(50, 88), (38, 92), (25, 98), (16, 108), (12, 120), (11, 134), (117, 134), (116, 120), (112, 108),
             (103, 98), (90, 92), (78, 88), (71, 94), (64, 96.5), (57, 94)]
    out.append(path(smooth_d(shirt), art.ball(c, .36, .15, .95)))
    out.append(glass(art, smooth_pts(shirt, 6), lighter(color, .4), hl=.3, dots=0, edge=.35))
    out += crease(art, [(48, 90), (57, 96), (64, 98.5), (71, 96), (80, 90)], 2.4, deeper(color, .35), .45)  # neckline
    out += crease(art, [(30, 104), (34, 116), (33, 128)], 2, deeper(color, .3), .3)                          # fabric folds
    out += crease(art, [(98, 104), (95, 116), (96, 128)], 2, deeper(color, .3), .3)
    return out


def face_person(art, m=M):
    """A natural head: wider cranium, soft cheeks, a narrower jaw; organic ears; small features."""
    out = []
    for s in (-1, 1):
        ear = [(64 + s * 28, 52), (64 + s * 34, 49), (64 + s * 37, 56), (64 + s * 35, 66), (64 + s * 30, 71), (64 + s * 27, 66)]
        out.append(path(smooth_d(ear), art.ball(m, .4 if s < 0 else .2, .3, .85)))
        out += crease(art, [(64 + s * 33, 54), (64 + s * 34.5, 60), (64 + s * 32, 66)], 1.6, m['deep'], .45)
    head = [(64, 22), (82, 26), (92, 40), (93, 56), (89, 70), (81, 81), (72, 87.5), (64, 89), (56, 87.5), (47, 81), (39, 70),
            (35, 56), (36, 40), (46, 26)]
    out.append(path(smooth_d(head), art.ball(m, .42, .32, .78)))
    out.append(glass(art, smooth_pts(head, 6), lighter(m['light'], .3), hl=.4, dots=0, rim=.6, edge=.45))
    # features
    for x in (52.5, 75.5):
        out.append(ellipse(x + .4, 60, 5, 5.6, art.fade(m['deep'], .3)))
        out.append(ellipse(x, 59, 3.6, 4.6, art.rad([(0, '#6b4424'), (.55, '#3b2210'), (1, '#140a04')], .42, .6, .6)))
        out += [glint(x - 1.1, 57.2, 1.4), glint(x + 1.2, 60.6, .6, .7)]
    out += crease(art, [(47, 50), (52, 48), (58, 49.5)], 2.4, '#5a3418', .8, soft=False)
    out += crease(art, [(70, 49.5), (76, 48), (81, 50)], 2.4, '#5a3418', .8, soft=False)
    out += crease(art, [(61, 69), (64, 70.5), (67, 69)], 1.6, m['deep'], .5)                # under the nose
    out.append(spec(art, 63, 66, 2.4, 1.6, 0, .45))                                          # tip of the nose
    out += [ellipse(46, 71, 6, 3.6, art.fade(BLUSH, .4)), ellipse(82, 71, 6, 3.6, art.fade(BLUSH, .4))]
    out += crease(art, [(56, 75.5), (64, 79.5), (72, 75.5)], 2.6, '#6e3a16', .9, soft=False)  # smile
    out.append(spec(art, 64, 82.5, 4, 1.4, 0, .35))                                          # light on the lower lip
    return out


def hair_locks(art, flows, lights):
    out = []
    for pts, w in flows:
        out += crease(art, pts, w, HAIR['deep'], .5)
    for pts, w in lights:
        out += crease(art, pts, w, '#e8b888', .35, soft=False)
    return out


def person(art):
    back = [(34, 60), (31, 42), (38, 26), (52, 16), (68, 14), (84, 18), (95, 31), (97, 47), (94, 62), (88, 46), (64, 38), (40, 46)]
    out = [path(smooth_d(back), art.ball(HAIR, .4, .25, .85))]
    out += neck_and_shirt(art, '#2fb59a') + face_person(art)
    front = [(35, 63), (33, 47), (36, 32), (44, 22), (55, 15.5), (69, 13), (84, 17), (94, 28), (97, 44), (94.5, 60), (92, 65),
             (89.5, 53), (87, 43), (80, 40), (73, 44.5), (67, 37.5), (59, 39), (52.5, 45), (50, 35), (45.5, 38.5), (41, 47),
             (38.5, 56)]
    out.append(path(smooth_d(front), art.ball(HAIR, .4, .22, .85)))
    out.append(glass(art, smooth_pts(front, 6), '#d8a070', hl=.4, dots=.7, edge=.4))
    out += crease(art, [(55, 16), (53.5, 24), (52, 32)], 2.6, HAIR['deep'], .7)                # the parting
    out += hair_locks(art, [([(57, 19), (70, 21), (84, 28), (90, 38)], 1.8), ([(55, 27), (66, 30), (76, 35)], 1.6),
                            ([(51, 22), (44, 27), (39, 36)], 1.6)],
                      [([(60, 17), (72, 18), (84, 23)], 2), ([(46, 22), (41, 28)], 1.6)])
    return out


def woman_technologist(art):
    back = [(30, 52), (30, 32), (42, 17), (64, 11), (86, 17), (98, 32), (98, 52), (100, 74), (104, 94), (98, 104), (90, 98),
            (78, 104), (50, 104), (38, 98), (30, 104), (24, 94), (28, 74)]
    out = [path(smooth_d(back), art.ball(HAIR, .35, .2, .9))]
    out.append(glass(art, smooth_pts(back, 6), '#d8a070', hl=0, dots=0, edge=.35, rim=.5))
    out += neck_and_shirt(art, '#e8577a') + face_person(art)
    front = [(37, 102), (31, 84), (30, 62), (32, 40), (42, 22), (64, 13), (86, 22), (96, 40), (98, 62), (97, 84), (91, 102),
             (88.5, 86), (87.5, 68), (86, 52), (82, 38), (74, 29), (64.5, 24), (64, 19), (63, 24), (54, 30), (46, 40), (42, 54),
             (41, 70), (40.5, 88)]
    out.append(path(smooth_d(front), art.ball(HAIR, .4, .22, .85)))
    out.append(glass(art, smooth_pts(front, 6), '#d8a070', hl=.4, dots=.7, edge=.4))
    out += hair_locks(art, [([(62, 16), (50, 22), (40, 36), (36, 60), (36, 86)], 1.8), ([(66, 16), (80, 22), (90, 38), (93, 64), (93, 90)], 1.8),
                            ([(58, 22), (47, 34), (44, 52)], 1.4), ([(70, 22), (82, 34), (86, 54)], 1.4)],
                      [([(52, 18), (42, 28), (36, 44)], 2), ([(76, 18), (86, 26)], 1.6)])
    # the laptop seen from behind: an aluminium lid
    lid = rounded_pts([(18, 84), (110, 84), (110, 126), (18, 126)], 6)
    out.append(path(poly_d([(14, 128), (114, 128), (110, 124), (18, 124)]), '#8b929c'))
    out.append(path(poly_d(lid), art.lin([(0, '#f2f4f7'), (.45, '#d3d8df'), (1, '#9ea6b1')])))
    out.append(path(poly_d(lid), art.lin([(0, WHITE, .5), (.25, WHITE, 0), (.75, '#000000', 0), (1, '#000000', .12)], 0, 0, 1, 0)))
    out.append(path(poly_d([(24, 86), (40, 86), (26, 122), (20, 122)]), WHITE, .3))
    out.append(path(smooth_d(heart_pts(64, 105, 6)), art.ball(ramp('#e8577a'), .4, .3, .8)))
    out.append(glass(art, lid, '#ffffff', hl=0, edge=.3, dots=.8))
    return out


DRAW = {
    '1f44d': thumbs_up,
    '1f44b': waving,
    '1f64f': folded,
    '1f9d1': person,
    '1f469-200d-1f4bb': woman_technologist,
}
