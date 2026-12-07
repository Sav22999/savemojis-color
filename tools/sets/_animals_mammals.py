"""SavEmojis Color — full-body mammals. Four-legged animals face left: the body from the side, often with the face
turned to us."""

from sets._animals_kit import *  # noqa: F401,F403
from sets._animals_faces import solid, whiskers, monkey_face


def inside_stripes(cx, cy, rx, ry, xs, color, w=3.4, depth=.6, angle=0):
    """Stripes that hang from the top of an ellipse body and stay inside it (no clipping in our SVG subset)."""
    out = []
    for x in xs:
        k = 1 - ((x - cx) / rx) ** 2
        if k <= 0:
            continue
        h = ry * math.sqrt(k) * .94
        out.append(ellipse(x, cy - h + h * depth, w, h * depth, color, rotate=angle))
    return out


# ---------------------------------------------------------------- primates

def monkey():
    B, S, skin = '#a8693a', '#82491f', '#f6cf9f'
    out = [band(98, 86, 18, 7, -200, 70, S)]
    out += solid(lambda c: [ellipse(64, 92, 26, 24, c), rect(36, 100, 18, 18, 9, c), rect(74, 100, 18, 18, 9, c),
                            seg(44, 80, 30, 104, 11, c), seg(84, 80, 98, 104, 11, c)], B, S)
    out += [ellipse(64, 96, 15, 15, skin), ellipse(45, 116, 10, 5, skin), ellipse(83, 116, 10, 5, skin)]
    out += [g(monkey_face(), 'translate(26 0) scale(.6)')]
    return out


def gorilla():
    """🦍 a gorilla knuckle-walking to the left, its face turned to us: a huge hunched body, highest at the shoulders,
    long arms ending in fists on the ground, short bent legs, the silver saddle of the back, a crested head."""
    B, S, far = '#45414d', '#2b2831', '#36323d'
    face, skin = '#5c5763', '#3a3640'
    out = [path(smooth_d(_limb_outline([(60, 54), (62, 84), (60, 110)], 17)), far), ellipse(60, 112, 9, 6, skin),   # far arm
           path(smooth_d(_limb_outline([(92, 70), (84, 92), (90, 112)], 16)), far), ellipse(87, 114, 9, 4.5, skin)]   # far leg
    body = lambda c: [path(smooth_d([(30, 54), (40, 36), (60, 28), (82, 34), (102, 48), (114, 68), (112, 88), (98, 94),
                                     (74, 90), (52, 88), (34, 76)]), c),
                      path(smooth_d(_limb_outline([(104, 72), (110, 94), (102, 112)], 18)), c),       # near leg
                      path(smooth_d(_limb_outline([(44, 50), (38, 82), (36, 108)], 20)), c)]          # near arm
    out += solid(body, B, S)
    out += [path(smooth_d([(70, 36), (88, 38), (104, 50), (110, 66), (100, 70), (86, 58), (70, 48)]), '#77737f', .9),  # silver saddle
            ellipse(98, 116, 11, 4.5, skin), ellipse(34, 112, 9, 6, skin),                                         # foot, fist
            rect(28, 110, 12, 3, 1.5, S), rect(29, 114, 11, 3, 1.5, S)]                                            # knuckles
    out += solid(lambda c: [circle(32, 42, 18, c), path('M18 34Q24 14 40 22Z', c)], B, S)                         # crested head
    out += [path('M14 40C14 30 24 28 32 31C40 28 50 30 50 40C53 52 46 64 32 64C18 64 11 52 14 40Z', face),
            path('M13 36C20 28 44 28 51 36L50 41C42 36 22 36 14 41Z', S)]                                          # face, brow
    out += eye(25, 42, 3.2, 4) + eye(39, 42, 3.2, 4)
    out += [ellipse(32, 50, 7, 4.5, '#4a4552'), ellipse(29, 50, 2.2, 1.8, INK), ellipse(35, 50, 2.2, 1.8, INK),
            band(32, 55, 6, 2.4, 40, 140, INK)]
    out += [gloss(56, 35, 10, 3.5, -20, .3), gloss(24, 27, 5, 2.5, -35, .35)]
    return out


def orangutan():
    """🦧 an orangutan hanging from a branch by one very long arm, the other arm hanging down: long shaggy orange
    hair, a bare light face with small eyes and a wide mouth, short bent legs."""
    B, S, face, skin = '#d2602a', '#a8441a', '#e8a97f', '#c9845a'
    out = [rect(-4, 8, 136, 10, 5, '#7a4a24'), rect(-4, 8, 136, 4, 2, '#a46e3e'), ellipse(30, 6, 8, 4, '#5cb85c', rotate=-20)]  # branch
    hair = lambda pts, c, a=3: path(rounded_polygon(_shaggy(pts, a), 1.2), c)

    def body(c):
        return [hair(_limb_outline([(76, 54), (88, 30), (96, 14)], 14), c),            # arm up to the branch
                hair(_limb_outline([(50, 58), (40, 82), (30, 106)], 13), c),           # arm hanging down
                hair([(64 + 24 * math.cos(2 * math.pi * i / 26), 74 + 28 * math.sin(2 * math.pi * i / 26)) for i in range(26)], c),
                hair(_limb_outline([(56, 96), (48, 110), (58, 120)], 13), c),          # legs, bent
                hair(_limb_outline([(74, 96), (84, 110), (76, 120)], 13), c),
                hair([(64 + 19 * math.cos(2 * math.pi * i / 22), 42 + 18 * math.sin(2 * math.pi * i / 22)) for i in range(22)], c, 2.5)]
    out += solid(body, B, S)
    out += [ellipse(96, 13, 7, 6, skin), rect(91, 4, 10, 6, 3, skin),                   # the hand round the branch
            ellipse(30, 110, 6, 7, skin), ellipse(60, 121, 7, 4, skin), ellipse(74, 121, 7, 4, skin)]
    out += [ellipse(64, 46, 13, 14, face), ellipse(64, 53, 10, 6, '#d99570')]
    out += eye(58, 42, 2.8, 3.6) + eye(70, 42, 2.8, 3.6)
    out += [ellipse(62, 50, 1.6, 1.3, INK), ellipse(66, 50, 1.6, 1.3, INK), band(64, 53, 6, 2.4, 30, 150, INK)]
    out += [gloss(50, 66, 8, 3.5, -30, .3), gloss(54, 30, 5, 2.5, -35, .35)]
    return out


# ---------------------------------------------------------------- dogs and cats

EAR_D = 'M40 22C52 20 56 32 54 46C52 56 44 58 42 50C40 40 38 30 40 22Z'


def dog(base='#e9ac62', shade='#c7853b', ear='#8f5428', gear=(), chest='#f6d3a0'):
    out = [g(dog_parts(shade, far=True), 'translate(0 0)')]
    out += solid(lambda c: dog_parts(c), base, shade)
    out += [ellipse(41, 66, 5, 9, chest, .6)]
    out += list(gear)
    out += [path('M38 21C48 19 53 30 51 42C50 51 43 53 41 47C39 39 36 29 38 21Z', ear)]
    out += eye(29, 30, 4, 5.4) + nose(9, 43, 5, 4)
    out += [band(17, 49, 6, 2.8, 50, 120, INK), gloss(27, 23, 5.5, 3, -30, .5), gloss(58, 53, 10, 3, -6, .4)]
    return out


def guide_dog():
    """🦮 a guide dog in its harness: a strap round the chest and one behind the front legs, and the rigid U-shaped
    handle rising from the back, where the person holds it."""
    strap = '#3d4656'
    gear = [seg(51, 52, 49, 79, 6, strap), seg(70, 50, 70, 80, 6, strap), seg(50, 54, 70, 52, 5, strap),
            seg(56, 52, 68, 20, 4.5, strap), seg(68, 20, 86, 20, 4.5, strap), seg(86, 20, 72, 51, 4.5, strap),
            rect(46, 60, 8, 8, 2, '#ffd23f')]
    return dog('#f1c674', '#d29d44', '#c9883a', gear, '#fbe2a8')


def service_dog():
    """🐕‍🦺 a service dog wearing its red vest, buckled round the chest, with a white band."""
    vest = 'M50 51C62 47 88 47 98 51L99 77C87 81 62 81 50 78Z'
    gear = [path(vest, '#b8302a', transform='translate(1.5 2)'), path(vest, '#e8463c'), rect(52, 60, 46, 7, 3.5, WHITE, .9),
            seg(50, 54, 46, 76, 5, '#b8302a')]
    return dog('#c98b55', '#a66b37', '#6e3f1e', gear, '#e2b07e')


def poodle():
    """🐩 a poodle with its show clip: the same dog skeleton with thin shaved legs ending in pompons, a fluffy chest
    and mane, a round top-knot, fluffy ears and a pompon at the tip of its short raised tail."""
    B, S = '#f4e2e9', '#d2b4c2'
    puff = lambda c: [circle(56, 104, 7, c), circle(89, 104, 7, c)]

    def body(c):
        out = [path(smooth_d([(44, 60), (54, 54), (76, 54), (96, 54), (108, 60), (108, 70), (98, 76), (76, 76), (56, 76),
                              (46, 72)]), c),
               seg(46, 72, 44, 104, 6.5, c), seg(102, 64, 96, 84, 11, c), seg(96, 84, 104, 96, 6, c), seg(104, 96, 100, 104, 6, c),
               circle(44, 106, 7.5, c), circle(100, 106, 7.5, c),                                   # ankle pompons
               circle(44, 62, 15, c), circle(56, 58, 12, c),                                         # fluffy mane
               path(smooth_d([(28, 40), (40, 36), (50, 52), (42, 62), (32, 56)]), c), circle(34, 32, 13, c),
               path(smooth_d([(16, 34), (30, 31), (38, 38), (30, 46), (14, 46), (8, 40)]), c),
               circle(36, 18, 11, c), seg(106, 60, 112, 48, 5, c), circle(114, 42, 8, c)]            # top-knot, tail pompon
        return out
    out = [g([seg(58, 74, 60, 102, 6, S), seg(90, 66, 86, 84, 10, S), seg(86, 84, 93, 96, 5.5, S), seg(93, 96, 90, 102, 5.5, S)]
             + puff(S), 'translate(0 0)')]
    out += solid(body, B, S)
    out += [circle(46, 40, 10, '#ead9e2'), ellipse(46, 46, 7, 9, '#ead9e2')]                          # fluffy ear
    out += eye(28, 30, 3.6, 4.8) + nose(9, 39, 4.3, 3.6) + [rect(36, 46, 14, 5, 2.5, '#ff6f9a')]
    out += [gloss(32, 12, 5.5, 3, -30, .5), gloss(66, 58, 9, 3, -6, .45)]
    return out


def cat(base='#f7a54a', shade='#d97e22', eye_color=None, stripes='#d9741e', nose_c='#f0697e', ear_in='#ff9aa8'):
    """🐈 a cat standing, facing left with its face turned to us: a long body with the back level, front legs straight
    to round paws, hind legs bent at the knee and at the high heel, the tail rising from the rump and curling."""
    tail = strip_d(bezier_pts((108, 64), (124, 60), (110, 38), (120, 26), 20), 7)
    out = [g(fleg(58, 74, 113, 8, shade, 'paw') + hleg(94, 70, 113, 8, shade, 'paw'), 'translate(0 0)')]
    out += solid(lambda c: [path(smooth_d([(40, 64), (52, 58), (76, 57), (98, 57), (110, 62), (111, 72), (102, 80), (80, 80),
                                           (60, 82), (44, 78)]), c),
                            *fleg(46, 72, 113, 8.5, c, 'paw'), *hleg(102, 68, 113, 8.5, c, 'paw'),
                            path(tail, c), circle(120, 26, 3.5, c), circle(34, 54, 19, c),
                            path(rounded_polygon([(16, 50), (18, 26), (34, 38)], 4), c),
                            path(rounded_polygon([(34, 38), (50, 26), (52, 50)], 4), c)], base, shade)
    out += [path(rounded_polygon([(21, 42), (22, 32), (29, 38)], 2), ear_in), path(rounded_polygon([(39, 38), (46, 32), (47, 42)], 2), ear_in)]
    if stripes:
        out += inside_stripes(80, 69, 28, 11, (68, 80, 92), stripes, 3)
    if eye_color:
        for x in (27, 42):
            out += [ellipse(x, 53, 4.2, 5.2, eye_color), ellipse(x, 53, 1.6, 4, INK), circle(x + 1.6, 51, 1.2, WHITE, .95)]
    else:
        out += eye(27, 53, 3.8, 5) + eye(42, 53, 3.8, 5)
    out += [ellipse(34.5, 61, 3, 2.2, nose_c)] + wsmile(34.5, 64, 3, 2.2, INK if not eye_color else '#9a92a8')
    out += [gloss(26, 42, 6, 3, -30, .45), gloss(72, 61, 10, 2.6, -4, .4)]
    return out


def big_cat(base, shade, marks, tail_tip=None):
    """🐅 🐆 a big cat walking to the left, the face turned to us: a long low body, heavy legs with big round paws (the
    hind ones bent at the knee and at the heel), the tail hanging from the rump and curling up at its tip."""
    tail = strip_d(bezier_pts((114, 60), (128, 68), (124, 96), (112, 100), 20), 7)
    out = [g(fleg(60, 74, 114, 11, shade, 'paw') + hleg(94, 68, 114, 11, shade, 'paw'), 'translate(0 0)')]
    out += solid(lambda c: [path(smooth_d([(38, 64), (52, 54), (78, 52), (102, 53), (116, 60), (116, 74), (104, 82), (80, 82),
                                           (58, 84), (42, 80)]), c),
                            *fleg(46, 74, 114, 11.5, c, 'paw'), *hleg(106, 68, 114, 11.5, c, 'paw'), path(tail, c),
                            circle(30, 54, 22, c), circle(16, 36, 8, c), circle(42, 34, 8, c)], base, shade)
    out += marks
    out += [circle(16, 36, 4, '#3a2a20'), circle(42, 34, 4, '#3a2a20'), ellipse(24, 66, 9, 7, '#fff4e4'), ellipse(36, 66, 9, 7, '#fff4e4')]
    out += eye(22, 52, 3.8, 5) + eye(38, 52, 3.8, 5) + nose(30, 60, 4.5, 3.5)
    if tail_tip:
        out += [circle(112, 100, 4.6, tail_tip)]
    out += [gloss(70, 57, 12, 3, -5, .4), gloss(22, 40, 5, 3, -30, .45)]
    return out


def tiger():
    K = '#2f2420'
    marks = inside_stripes(80, 68, 32, 14, (58, 70, 82, 94, 106), K, 3.6, .55)
    marks += [seg(100, 74, 104, 84, 3.2, K), seg(108, 72, 111, 81, 3, K), seg(50, 80, 55, 82, 2.8, K),
              path('M26 34H34L31 44H29Z', K)]
    return big_cat('#f68a28', '#d26812', marks, K)


def leopard():
    K = '#6e3f1c'
    marks = []
    for x, y in ((56, 60), (66, 70), (76, 58), (88, 68), (100, 58), (108, 70), (60, 78), (80, 78), (96, 78), (48, 94), (108, 94),
                 (18, 46), (40, 44)):
        marks += [circle(x, y, 3.6, K)]
    return big_cat('#f4c55a', '#d89f34', marks, K)


# ---------------------------------------------------------------- horses

def horse(base='#b8763e', shade='#935626', mane='#4e2e1a', stripes=None, legmarks=None, muzzle=None):
    """🐎 a horse standing to the left: a deep barrel with the withers and the croup, the neck rising to the head seen
    in profile (the flat forehead sloping down to the soft muzzle, the big round jaw at the back, the ear on top);
    front legs straight with the knee, hind legs with the stifle and the high hock, thin cannons and real hooves."""
    HORSE_HEAD = [(40, 14), (30, 16), (20, 24), (11, 37), (4, 48), (6, 55), (14, 57), (22, 52), (31, 46), (39, 40), (45, 30), (45, 20)]
    HORSE_NECK = 'M28 34C32 22 40 14 48 18C56 26 62 38 66 50L44 70C40 60 36 50 30 44Z'
    out = [g(fleg(60, 70, 114, 9, shade) + hleg(94, 64, 114, 9, shade), 'translate(0 0)')]
    out += hoof_at(60, 114, 9, '#2a1c14') + hoof_at(94, 114, 9, '#2a1c14', hind=True)
    out += solid(lambda c: [path(smooth_d([(42, 58), (54, 47), (72, 45), (92, 46), (108, 49), (116, 58), (112, 72), (98, 78),
                                           (76, 80), (56, 78), (44, 70)]), c),
                            path(HORSE_NECK, c), path(smooth_d(HORSE_HEAD), c),
                            *fleg(48, 70, 114, 10, c), *hleg(104, 64, 114, 10, c),
                            path(rounded_polygon([(33, 20), (37, 3), (45, 18)], 3), c)], base, shade)
    out += hoof_at(48, 114, 10, '#3a2a20') + hoof_at(104, 114, 10, '#3a2a20', hind=True)
    out += [path(rounded_polygon([(36, 17), (37.5, 8), (42, 17)], 1.5), shade)]                            # inside of the ear
    out += [path('M110 52C122 56 126 74 120 100C116 88 110 78 106 66Z', mane),
            path('M40 12C50 12 60 26 68 46L60 52C54 40 48 30 42 22Z', mane),                               # mane
            path('M38 14C32 15 27 19 25 24C31 23 35 21 40 19Z', mane)]                                     # forelock
    if muzzle:
        out += [path(smooth_d([(12, 40), (5, 48), (7, 55), (15, 57), (21, 52), (18, 44)]), muzzle)]
    else:
        out += [path(smooth_d([(22, 44), (28, 38), (34, 42), (30, 48)]), shade, .5)]                        # the round cheek
    if stripes:
        out += stripes
    out += eye(27, 28, 3.4, 4.4) + [ellipse(9, 48, 2.2, 3.2, '#2a1c14', rotate=-30), band(12, 51, 5, 1.8, 70, 140, '#2a1c14')]
    out += [gloss(72, 50, 12, 3, -4, .45), gloss(23, 23, 4.5, 2.2, -40, .45)]
    return out


def zebra():
    K = '#2c2b33'
    st = inside_stripes(80, 62, 30, 15, (58, 68, 78, 88, 98, 108), K, 3, .6)
    st += [seg(46, 84, 55, 84.6, 3, K), seg(44.5, 95, 53.5, 95, 3, K), seg(98.5, 87, 107.5, 89, 3, K), seg(105.5, 103, 111, 103, 2.6, K)]
    st += [seg(37, 31, 46, 25, 3.4, K), seg(40, 41, 51, 34, 3.4, K), seg(44, 52, 57, 44, 3.4, K), seg(49, 62, 60, 55, 3.2, K),
           seg(13, 40, 19, 44, 2.2, K), seg(18, 34, 23, 38, 2.2, K), seg(33, 36, 38, 41, 2.2, K)]
    return horse('#fafafc', '#d4d4dc', K, st, muzzle=K)


def unicorn():
    W, WS = '#fbf7fb', '#ddd0e6'
    head = ('M114 124C114 96 106 70 92 50C82 36 70 28 58 28C46 28 38 34 32 44L14 70C10 80 14 90 24 90C32 90 38 86 44 82'
            'C52 78 58 80 62 88C68 100 70 112 70 124Z')
    mane = ['#ff6a9e', '#ffa53a', '#ffd84a', '#5ccf96', '#4aa8f0', '#9670ee']

    def lock(p0, p1, bend, w, c):
        mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]
        L = math.hypot(dx, dy) or 1
        c1 = (p0[0] + dx * .3 - dy / L * bend, p0[1] + dy * .3 + dx / L * bend)
        c2 = (p0[0] + dx * .7 + dy / L * bend, p0[1] + dy * .7 - dx / L * bend)
        d = strip_d(bezier_pts(p0, c1, c2, p1, 24), w, taper=lambda u: 1.0 - .75 * u ** 1.5)
        return [path(d, WS, transform='translate(2 2.5)'), path(d, c)]
    out = [path(rounded_polygon([(62, 34), (72, 8), (82, 38)], 4), WS)]
    # the mane: locks down the back of the neck, from the top, each one a colour of the rainbow
    starts = [(70, 30), (82, 38), (92, 50), (100, 64), (106, 80), (110, 96)]
    out += sp(head, W, WS)
    for (x, y), c in reversed(list(zip(starts, mane))):
        out += lock((x - 8, y + 2), (min(x + 16, 120), y + 24), 7, 17, c)
    out += [path(rounded_polygon([(66, 32), (72, 16), (77, 36)], 2), '#f6b6cf')]
    # horn with its spiral
    out += sp('M50 32L34 2L60 28Z', '#f6c04f', '#d9962a')
    out += [rect(40, 12, 12, 3, 1.5, '#d9962a', rotate=(25, 46, 13)), rect(45, 21, 12, 3, 1.5, '#d9962a', rotate=(25, 51, 22)),
            gloss(42, 12, 2, 5, -30, .6)]
    # forelock over the brow
    out += lock((60, 30), (48, 42), -5, 12, mane[0]) + lock((66, 30), (58, 46), -4, 10, mane[1])
    out += eye(50, 52, 4.4, 5.8) + [rect(42, 44, 5, 2, 1, INK, rotate=(-30, 44, 45)), rect(43, 48, 5, 2, 1, INK, rotate=(-60, 45, 49))]
    out += [ellipse(20, 78, 3, 2.2, '#9a7f9a'), band(28, 82, 7, 2.6, 60, 130, '#9a7f9a')]
    out += [path('M44 82C52 78 58 80 62 88C56 84 50 84 44 86Z', WS)]
    out += [gloss(46, 38, 8, 4, -25, .55), ellipse(40, 68, 7, 4.5, '#ff9ab8', .45)]
    return out


# ---------------------------------------------------------------- deer, cattle

def deer():
    """🦌 a deer to the left: a slender body, the neck up, the head in profile with its pointed muzzle, the antlers;
    thin legs with the knee, the stifle and the hock, small cloven hooves; the white tail."""
    B, S, A = '#c98a4e', '#a56a34', '#7a4b26'
    out = [g(fleg(62, 70, 114, 7, S) + hleg(94, 64, 114, 7, S), 'translate(0 0)')]
    out += hoof_at(62, 114, 7, '#3a2a20', True) + hoof_at(94, 114, 7, '#3a2a20', True, hind=True)
    out += solid(lambda c: [path(smooth_d([(44, 62), (56, 52), (76, 50), (96, 51), (108, 56), (110, 68), (98, 76), (76, 78),
                                           (58, 76), (46, 72)]), c),
                            path('M30 44C32 34 40 28 46 32C50 40 54 48 60 56L46 70C42 60 36 52 32 50Z', c),
                            path(smooth_d([(40, 28), (30, 28), (20, 34), (12, 42), (9, 48), (15, 51), (26, 49), (36, 45), (43, 37)]), c),
                            *fleg(50, 70, 114, 7.5, c), *hleg(104, 64, 114, 7.5, c), ellipse(45, 28, 8, 4, c, rotate=-25)], B, S)
    out += hoof_at(50, 114, 7.5, '#4a3428', True) + hoof_at(104, 114, 7.5, '#4a3428', True, hind=True)
    out += [ellipse(45, 28, 5, 2, '#e8b893', rotate=-25), ellipse(108, 58, 5, 4, WHITE), ellipse(78, 73, 20, 4, '#f2dcc0'),
            path(smooth_d([(14, 47), (22, 50), (30, 47), (22, 52)]), '#f2dcc0')]
    for x, y in ((66, 57), (78, 55), (90, 57), (100, 60), (72, 64), (86, 63)):
        out.append(circle(x, y, 2.6, '#fff4e4'))
    for p in ((34, 28, 30, 6), (31, 16, 21, 10), (31, 16, 38, 6), (38, 27, 46, 8), (43, 16, 50, 12)):
        out.append(seg(*p, 4.5, A))
    out += eye(28, 35, 3.2, 4.2) + nose(11, 45, 3.5, 3)
    out += [gloss(70, 54, 10, 2.6, -4, .45), gloss(24, 32, 4, 2, -30, .45)]
    return out


def bison():
    """🦬 a bison to the left: the huge shaggy hump and head low, the body sloping down to the rump, short strong legs
    with knees and hocks, cloven hooves."""
    B, S, F, H = '#7d5234', '#5e3b22', '#4a2d1a', '#e8dcc4'
    out = [g(fleg(58, 82, 113, 10, S) + hleg(98, 74, 113, 10, S), 'translate(0 0)')]
    out += hoof_at(58, 113, 10, '#1f140c', True) + hoof_at(98, 113, 10, '#1f140c', True, hind=True)
    out += solid(lambda c: [ellipse(82, 70, 32, 18, c), *fleg(46, 84, 114, 12, c), *hleg(106, 74, 114, 11, c),
                            seg(112, 64, 118, 92, 3.5, c)], B, S)
    out += hoof_at(106, 114, 11, '#2a1c12', True, hind=True)
    out += solid(lambda c: [circle(50, 58, 30, c), ellipse(24, 76, 18, 20, c), ellipse(30, 96, 10, 10, c),
                            *fleg(46, 84, 114, 12, c)], F, '#33200f')
    out += hoof_at(46, 114, 12, '#2a1c12', True)
    for x, y in ((30, 40), (42, 30), (56, 28), (70, 34)):
        out.append(circle(x, y, 9, F))
    out += [path('M10 66C4 60 6 50 12 48C12 54 14 58 18 60Z', H), path('M34 64C40 58 40 50 36 46C34 52 32 56 28 58Z', H)]
    out += eye(18, 72, 3.5, 4.5) + eye(32, 72, 3.5, 4.5) + [ellipse(20, 88, 2.2, 1.8, '#1f140c'), ellipse(28, 88, 2.2, 1.8, '#1f140c')]
    out += [ellipse(118, 94, 4, 6, F), gloss(40, 40, 10, 5, -30, .3), gloss(86, 57, 10, 2.6, -6, .35)]
    return out


def bovine(base, shade, horns, head=None, muzzle='#e8c49a', patches=(), udder=None, tail='#4a3a30'):
    """🐂 🐃 🐄 cattle to the left with the head turned to us: a long deep body, the back straight, legs with the
    knee and the hock, cloven hooves; the tail hanging from the hip bones."""
    head = head or (base, shade)
    out = [g(fleg(60, 78, 113, 10.5, shade) + hleg(96, 72, 113, 10.5, shade), 'translate(0 0)')]
    out += hoof_at(60, 113, 10.5, '#2a1c14', True) + hoof_at(96, 113, 10.5, '#2a1c14', True, hind=True)
    out += solid(lambda c: [path(smooth_d([(36, 54), (48, 45), (80, 44), (104, 45), (116, 53), (116, 72), (108, 82), (86, 85),
                                           (60, 85), (42, 80)]), c),
                            *fleg(46, 78, 114, 11.5, c), *hleg(106, 70, 114, 11.5, c), seg(114, 56, 118, 90, 3.5, c)], base, shade)
    out += list(patches)
    if udder:
        out += [ellipse(84, 87, 9, 6, udder), rect(78, 88, 3, 7, 1.5, udder), rect(87, 88, 3, 7, 1.5, udder)]
    out += hoof_at(46, 114, 11.5, '#3a2a20', True) + hoof_at(106, 114, 11.5, '#3a2a20', True, hind=True)
    out += [ellipse(118, 92, 4, 6, tail)]
    out += list(horns)
    out += [ellipse(14, 48, 10, 5, head[1], rotate=20), ellipse(52, 48, 10, 5, head[1], rotate=-20)]
    out += solid(lambda c: [rect(14, 34, 38, 50, 18, c)], *head)
    out += [rect(14, 66, 38, 22, 11, muzzle), ellipse(25, 77, 3.5, 4, '#5a3a2a'), ellipse(41, 77, 3.5, 4, '#5a3a2a')]
    out += eye(24, 52, 3.8, 5) + eye(42, 52, 3.8, 5)
    out += [gloss(24, 40, 6, 3, -30, .45), gloss(78, 50, 12, 2.8, -3, .4)]
    return out


def ox():
    H = ('#f3dfb4', '#cdb27c')
    horns = sp('M22 40C12 38 4 28 4 14C10 22 16 28 26 30Z', *H) + sp('M44 40C54 38 62 28 62 14C56 22 50 28 40 30Z', *H)
    return bovine('#a86a3a', '#84492a', horns, muzzle='#d8a57a')


def water_buffalo():
    H = ('#c9c1b6', '#9e958a')
    horns = sp('M30 42C12 46 0 34 6 18C10 26 16 30 31 32Z', *H) + sp('M36 42C54 46 66 34 60 18C56 26 50 30 35 32Z', *H)
    return bovine('#5f5a66', '#45414b', horns, muzzle='#8a8492', tail='#2e2b33')


def cow():
    K = '#3a3236'
    patches = [ellipse(66, 58, 11, 8, K), ellipse(100, 64, 9, 11, K), ellipse(86, 51, 7, 4.5, K)]
    horns = sp('M22 38C16 34 14 28 16 22C20 26 22 30 26 32Z', '#f3dfb4', '#cdb27c') + sp('M44 38C50 34 52 28 50 22C46 26 44 30 40 32Z', '#f3dfb4', '#cdb27c')
    out = bovine('#fbf8f4', '#d8cfc6', horns, muzzle='#f6a8b4', patches=patches, udder='#f6a8b4', tail=K)
    out += [ellipse(40, 42, 8, 6, K)]
    return out


# ---------------------------------------------------------------- pigs, sheep, goats

def pig(base='#f9aebd', shade='#e2829a', snout='#f28aa1', dark='#b8506a', boar=False):
    """🐖 🐗 a pig to the left: a round barrel on short legs, each bent at the knee or the hock and standing on a
    small cloven trotter; the curly tail (the boar: a bristly crest, tusks, a straight tail)."""
    hc = '#3a2a20' if boar else '#c25f78'
    out = [g(fleg(56, 86, 111, 10, shade) + hleg(98, 84, 111, 10, shade), 'translate(0 0)')]
    out += hoof_at(56, 111, 10, _mix(hc, '#000000', .2), True, 5) + hoof_at(98, 111, 10, _mix(hc, '#000000', .2), True, 5, hind=True)
    if not boar:
        out += [band(116, 58, 7, 4, -200, 60, shade)]
    out += solid(lambda c: [ellipse(70, 68, 44, 28, c), *fleg(44, 86, 112, 11, c), *hleg(104, 84, 112, 11, c)], base, shade)
    out += hoof_at(44, 112, 11, hc, True, 5) + hoof_at(104, 112, 11, hc, True, 5, hind=True)
    if boar:
        for i in range(6):
            x = 50 + i * 10
            out.append(path(f'M{x - 7} 46L{x} 30L{x + 7} 46Z', '#4e3322'))
        out += [seg(112, 62, 120, 74, 3.5, base), ellipse(121, 76, 3, 5, '#4e3322')]
    out += se(24, 68, 9, 13, snout, dark) + [ellipse(22, 64, 2.2, 3.2, dark), ellipse(22, 73, 2.2, 3.2, dark)]
    if boar:
        out += [path('M30 78C26 86 22 90 16 90C20 84 24 80 26 76Z', '#fbf6ea')]
    out += [path(rounded_polygon([(42, 44), (48, 28), (58, 46)], 4), dark if boar else snout)]
    out += eye(38, 58, 4, 5.5)
    if not boar:
        out += [band(116, 58, 7, 4, -200, 60, base), ellipse(42, 74, 6, 4, '#ff6f8f', .4)]
    out += [gloss(60, 50, 14, 5, -15, .45)]
    return out


def wool(cx, cy, base, shade):
    pts = [(cx - 30, cy - 4), (cx - 18, cy - 14), (cx, cy - 18), (cx + 18, cy - 14), (cx + 30, cy - 4), (cx + 28, cy + 12),
           (cx + 12, cy + 18), (cx - 8, cy + 18), (cx - 24, cy + 12)]
    return solid(lambda c: [ellipse(cx, cy, 34, 20, c)] + [circle(x, y, 12, c) for x, y in pts], base, shade)


def sheep(ram):
    """🐑 🐏 a sheep to the left: the woolly body, the dark face, thin dark legs with knees and hocks and small
    cloven hooves (the ram: curled horns)."""
    W, WS, F, L = '#f6efe1', '#d8cbb2', '#5c4a40', '#3e312a'
    out = fleg(62, 84, 113, 7, L) + hleg(96, 82, 113, 7, L)
    out += hoof_at(62, 113, 7, '#1e1712', True) + hoof_at(96, 113, 7, '#1e1712', True, hind=True)
    out += fleg(50, 84, 114, 7.5, F) + hleg(104, 82, 114, 7.5, F)
    out += hoof_at(50, 114, 7.5, '#2a201a', True) + hoof_at(104, 114, 7.5, '#2a201a', True, hind=True)
    out += wool(76, 62, W, WS)
    out += [ellipse(18, 52, 10, 5, F, rotate=-25)] if not ram else []
    out += solid(lambda c: [ellipse(30, 58, 15, 20, c, rotate=25)], F, L)
    out += [circle(36, 40, 9, W), circle(44, 44, 7, W)]
    if ram:
        out += [band(44, 56, 11, 7, -230, 100, '#caa36a'), circle(44, 56, 5, '#a8834a'), circle(42.5, 54.5, 1.6, WHITE, .5)]
    else:
        out += [ellipse(46, 52, 10, 5, F, rotate=25), ellipse(46, 52, 6, 2.5, '#e8a2a2', rotate=25)]
    out += eye(28, 54, 3.5, 4.5) + [ellipse(20, 72, 2.2, 1.6, '#2a1f19')]
    out += [gloss(62, 50, 10, 4, -15, .5)]
    return out


def goat():
    """🐐 a goat to the left: the head in profile with its straight nose and the beard under the chin, the horns swept
    back, the ears out to the side, the short tail up; slender legs with knees and hocks, cloven hooves."""
    B, S, H = '#efe9e2', '#cdc3b8', '#8f7f6a'
    out = [g(fleg(60, 70, 113, 8, S) + hleg(94, 64, 113, 8, S), 'translate(0 0)')]
    out += hoof_at(60, 113, 8, '#3a2f27', True) + hoof_at(94, 113, 8, '#3a2f27', True, hind=True)
    out += [path(strip_d(bezier_pts((38, 32), (40, 16), (52, 12), (60, 22), 16), 5.5, taper=lambda u: 1 - .6 * u), H)]   # horn
    out += solid(lambda c: [path(smooth_d([(44, 60), (56, 50), (76, 47), (96, 48), (108, 54), (108, 66), (98, 74), (76, 77),
                                           (58, 75), (46, 70)]), c),
                            path('M30 46C32 38 38 32 44 34C48 42 52 48 58 54L46 68C42 60 38 54 32 52Z', c),
                            path(smooth_d([(40, 32), (30, 32), (20, 39), (11, 47), (10, 53), (16, 56), (27, 52), (36, 46), (43, 39)]), c),
                            *fleg(50, 70, 114, 8.5, c), *hleg(102, 62, 114, 8.5, c), seg(106, 54, 112, 44, 6, c)], B, S)
    out += [path('M16 54C15 62 17 70 21 74C25 68 25 60 24 53Z', '#cfc4b6'), ellipse(46, 38, 9, 4, S, rotate=15)]
    out += hoof_at(50, 114, 8.5, '#4a3d33', True) + hoof_at(102, 114, 8.5, '#4a3d33', True, hind=True)
    out += eye(29, 39, 3.2, 4.2) + [ellipse(12, 49, 2, 1.6, '#4a3d33'), band(15, 52, 4, 1.6, 70, 140, '#4a3d33')]
    out += [gloss(70, 52, 10, 2.6, -4, .45), gloss(25, 36, 4, 2, -30, .45)]
    return out


# ---------------------------------------------------------------- camels, llama, giraffe

def camel(humps):
    """🐪 🐫 a camel to the left: one or two humps, the long neck curving down and up again to the head in profile
    (the long muzzle with its split lip, the small ears), long legs with knobbly knees and hocks, padded two-toed feet."""
    B, S = ('#d9a95f', '#b5843e') if humps == 1 else ('#c48d4f', '#9f6c33')
    if humps == 1:
        back = 'M44 70C44 40 60 24 78 26C96 28 108 46 110 70C110 82 100 86 78 86C56 86 44 82 44 70Z'
    else:
        back = 'M44 70C44 50 50 32 62 32C70 32 72 44 78 44C84 44 86 30 96 30C106 30 110 50 110 70C110 82 100 86 78 86C56 86 44 82 44 70Z'
    foot = _mix(S, '#000000', .3)
    out = [g(fleg(62, 80, 113, 8, S, fh=4) + hleg(96, 78, 113, 8, S, fh=4), 'translate(0 0)')]
    out += hoof_at(62, 113, 8, foot, True, 4) + hoof_at(96, 113, 8, foot, True, 4, hind=True)
    out += solid(lambda c: [path(back, c), path('M50 72C40 68 34 58 32 46C30 38 38 32 44 38C46 48 52 56 60 60Z', c),
                            path(smooth_d([(38, 30), (28, 30), (18, 33), (9, 38), (7, 44), (13, 47), (24, 46), (34, 44), (41, 38)]), c),
                            ellipse(36, 28, 3.5, 5, c, rotate=-20),
                            *fleg(52, 80, 114, 8.5, c, fh=4), *hleg(104, 78, 114, 8.5, c, fh=4),
                            seg(110, 64, 116, 82, 3.5, c)], B, S)
    out += hoof_at(52, 114, 8.5, foot, True, 4) + hoof_at(104, 114, 8.5, foot, True, 4, hind=True)
    out += [ellipse(116, 84, 3, 5, '#7a5530')]
    out += eye(27, 35, 3.2, 4.2) + [ellipse(10, 40, 2, 1.5, '#5a3a20'), band(13, 44, 4, 1.6, 60, 130, '#5a3a20')]
    out += [gloss(72, 40 if humps == 1 else 42, 9, 4, -25, .45), gloss(22, 33, 4, 1.8, -20, .45)]
    return out


def llama():
    """🦙 a llama to the left, with its blanket: the long upright neck, the banana ears, slim legs with knees and
    hocks, two-toed feet."""
    B, S = '#f1e2c4', '#d3bd93'
    foot = '#6a5236'
    out = [g(fleg(60, 82, 113, 8.5, S, fh=4) + hleg(96, 80, 113, 8.5, S, fh=4), 'translate(0 0)')]
    out += hoof_at(60, 113, 8.5, foot, True, 4) + hoof_at(96, 113, 8.5, foot, True, 4, hind=True)
    out += solid(lambda c: [ellipse(78, 72, 32, 18, c), rect(30, 26, 22, 56, 11, c), ellipse(30, 30, 18, 12, c),
                            *fleg(48, 82, 114, 9, c, fh=4), *hleg(104, 80, 114, 9, c, fh=4), circle(110, 64, 8, c),
                            ellipse(34, 10, 4.5, 10, c, rotate=-10), ellipse(46, 10, 4.5, 10, c, rotate=10)], B, S)
    out += hoof_at(48, 114, 9, foot, True, 4) + hoof_at(104, 114, 9, foot, True, 4, hind=True)
    out += [path('M52 56C66 50 88 50 98 58L96 80C84 84 64 84 54 80Z', '#ff7aa8'), rect(54, 62, 42, 5, 2.5, '#ffd23f'),
            rect(54, 72, 42, 5, 2.5, '#59b8f0')]
    out += [ellipse(34, 12, 2, 6, '#e8a2a2', rotate=-10), ellipse(46, 12, 2, 6, '#e8a2a2', rotate=10)]
    out += eye(32, 28, 3.5, 4.5) + [ellipse(16, 34, 2.2, 1.6, '#6a5236'), band(20, 36, 4, 2.2, 50, 120, '#6a5236')]
    out += [gloss(36, 20, 5, 3, -30, .5)]
    return out


def giraffe():
    """🦒 a giraffe to the left: the very long neck with its short mane, the head in profile (long, narrowing to the
    muzzle) with the ossicones and the ears; the short sloping body, long thin legs with knees and hocks."""
    B, S, K = '#f5c048', '#d99a26', '#b8642a'
    out = [g(fleg(70, 80, 113, 7, S) + hleg(98, 76, 113, 7, S), 'translate(0 0)')]
    out += hoof_at(70, 113, 7, '#5a2c10', True) + hoof_at(98, 113, 7, '#5a2c10', True, hind=True)
    for x in (34, 40):
        out += [rect(x - 2, 6, 4, 12, 2, '#a85a24'), circle(x, 6, 3.5, '#7a3e18')]
    out += solid(lambda c: [ellipse(86, 72, 26, 15, c), path('M30 30L44 16L82 62L64 74Z', c),
                            path(smooth_d([(42, 14), (32, 14), (20, 18), (10, 24), (6, 30), (10, 35), (21, 36), (33, 33), (42, 26)]), c),
                            ellipse(47, 17, 7, 3, c, rotate=-25),
                            *fleg(60, 80, 114, 7.5, c), *hleg(106, 76, 114, 7.5, c), seg(110, 66, 116, 84, 3, c)], B, S)
    out += hoof_at(60, 114, 7.5, '#7a3e18', True) + hoof_at(106, 114, 7.5, '#7a3e18', True, hind=True)
    out += [path('M44 14C54 22 68 40 82 58L78 62C66 46 54 30 42 20Z', '#c97c2e')]
    for x, y, r in ((76, 66, 5), (90, 64, 5), (102, 70, 4.5), (84, 76, 4.5), (70, 76, 3.5), (48, 36, 3.5), (56, 46, 4), (65, 57, 4), (40, 28, 2.6)):
        out.append(path(rounded_polygon([(x - r, y - r * .6), (x, y - r), (x + r, y - r * .4), (x + r * .7, y + r), (x - r * .8, y + r * .8)], 1.5), K))
    out += [path(smooth_d([(14, 26), (8, 30), (11, 35), (18, 35)]), '#e3a640')]
    out += eye(28, 22, 3, 4) + [ellipse(10, 28, 1.8, 1.4, '#7a4a20')]
    out += [ellipse(116, 86, 2.5, 4.5, '#7a3e18'), gloss(80, 62, 8, 3, -10, .45), gloss(24, 19, 4, 1.8, -15, .45)]
    return out


# ---------------------------------------------------------------- big grey ones

def elephant(B='#a3acbe', S='#7f899d', ear='#8e97ab', tusk=None, hair=False):
    """🐘 🦣 an elephant to the left: the big round body, the head with its fan ear and the trunk hanging down; thick
    column legs, the hind ones with the knee low, round feet with toenails."""
    out = [g(fleg(66, 84, 113, 15, S, 'pad') + hleg(98, 82, 113, 15, S, 'pad'), 'translate(0 0)')]
    out += solid(lambda c: [ellipse(80, 66, 38, 26, c), *fleg(52, 84, 114, 16, c, 'pad'), *hleg(104, 82, 114, 16, c, 'pad'),
                            circle(36, 50, 24, c), path('M20 52C8 64 10 86 18 98C22 104 30 102 28 96C22 86 22 72 30 62Z', c),
                            seg(116, 58, 120, 80, 3.5, c)], B, S)
    nails = '#e6e1d6' if not hair else '#d8b48a'
    out += toenails(52, 114, 16, nails) + toenails(104, 114, 16, nails)
    if hair:
        for x in range(50, 116, 10):
            out.append(path(f'M{x - 6} 84Q{x} 100 {x + 6} 84Z', B))
        for x, y in ((28, 28), (40, 24), (52, 30)):
            out.append(circle(x, y, 7, B))
    out += [path('M44 36C66 30 72 54 66 70C62 78 50 78 46 70C42 62 44 50 44 36Z', ear)]
    if tusk:
        out += [path(tusk, '#fbf3e0')]
    out += eye(30, 46, 3.8, 5) + [ellipse(122, 82, 3, 5, '#5c6578')]
    out += [gloss(26, 36, 7, 4, -30, .45), gloss(84, 50, 12, 4, -10, .4)]
    return out


def mammoth():
    tusk = 'M36 64C28 80 26 98 38 108C48 114 58 110 62 102C52 104 42 102 38 92C34 84 36 74 42 66Z'
    return elephant('#8e5c36', '#6c4224', '#7a4a28', tusk, True)


def rhino():
    """🦏 a rhino to the left: the heavy body, the big head low with its two horns, thick legs on three-toed feet."""
    B, S = '#a7a3ad', '#85808c'
    out = [g(fleg(64, 84, 113, 14, S, 'pad') + hleg(98, 80, 113, 14, S, 'pad'), 'translate(0 0)')]
    out += solid(lambda c: [ellipse(78, 66, 38, 24, c), *fleg(52, 84, 114, 15, c, 'pad'), *hleg(106, 80, 114, 15, c, 'pad'),
                            path('M48 50C34 48 20 56 12 70C8 78 12 86 22 86C36 86 48 82 56 76Z', c),
                            seg(114, 58, 120, 78, 3.5, c), ellipse(46, 46, 5, 8, c, rotate=-20)], B, S)
    out += toenails(52, 114, 15, '#d9d3dc') + toenails(106, 114, 15, '#d9d3dc')
    out += [path('M16 70C10 60 8 48 10 34C16 46 22 56 26 66Z', '#ede6d8'), path('M30 60C28 54 28 48 30 42C34 48 36 54 36 58Z', '#ede6d8')]
    out += eye(36, 64, 3.5, 4.5) + [ellipse(14, 78, 2.2, 1.6, '#4a4650')]
    out += [ellipse(120, 80, 2.5, 4.5, '#5d5964'), gloss(80, 50, 12, 4, -10, .45)]
    return out


def hippo():
    """🦛 a hippo to the left: the barrel body, the huge muzzle, short thick legs on four-toed feet."""
    B, S, P = '#a495b6', '#7f6f94', '#e8a9b8'
    out = [g(fleg(66, 88, 111, 14, S, 'pad') + hleg(100, 86, 111, 14, S, 'pad'), 'translate(0 0)')]
    out += solid(lambda c: [ellipse(80, 70, 38, 26, c), *fleg(54, 88, 112, 15, c, 'pad'), *hleg(106, 86, 112, 15, c, 'pad'),
                            ellipse(40, 54, 24, 18, c), rect(6, 54, 40, 34, 16, c), circle(36, 36, 6, c), circle(52, 38, 6, c)], B, S)
    out += toenails(54, 112, 15, '#d8cfe2') + toenails(106, 112, 15, '#d8cfe2')
    out += [circle(36, 36, 3, P), circle(52, 38, 3, P), ellipse(16, 58, 3, 2, '#5a4a6e'), ellipse(28, 58, 3, 2, '#5a4a6e')]
    out += [band(26, 66, 16, 3.6, 40, 140, '#5a4a6e'), ellipse(14, 72, 7, 4, '#ff8fa8', .45)]
    out += eye(40, 46, 3.8, 5)
    out += [gloss(32, 42, 7, 3.5, -30, .45), gloss(82, 54, 12, 4, -10, .4)]
    return out


# ---------------------------------------------------------------- small mammals

def mouse(rat=False):
    B, S = ('#b5b8c3', '#8f93a0') if not rat else ('#8f8378', '#6d6258')
    P = '#f7a9b6'
    tail = 'M100 84C112 90 122 82 120 70C118 62 110 62 112 70C114 76 108 80 100 76Z' if not rat else \
        'M100 84C116 94 126 80 122 64C120 56 112 58 114 66C118 78 110 86 100 76Z'
    out = [path(tail, P)]
    if rat:
        body = 'M10 70C14 56 30 46 52 46C82 46 106 58 106 76C106 86 96 90 80 90H30C18 90 10 82 10 70Z'
    else:
        body = 'M14 72C18 54 36 40 60 40C86 40 104 56 104 76C104 86 96 92 80 92H34C22 92 14 84 14 72Z'
    out += sp(body, B, S)
    ear = (44, 40, 14) if not rat else (42, 46, 9)
    out += sc(*ear, B, S) + [circle(ear[0], ear[1] + 1, ear[2] * .6, P)]
    out += [ellipse(40, 94, 8, 4, P), ellipse(78, 94, 8, 4, P)]
    out += eye(30 if not rat else 26, 62, 3.8, 5) + [circle(14 if not rat else 10, 70, 4, '#f0697e')]
    out += [seg(22, 74, 6, 72, 1.8, '#5a5e6c', .7), seg(22, 77, 8, 82, 1.8, '#5a5e6c', .7)]
    out += [gloss(56, 52, 12, 5, -15, .5)]
    return out


def rabbit():
    B, S, P = '#d6b08a', '#b38a62', '#f7a9b6'
    out = [ellipse(78, 46, 7, 22, S, rotate=40)]
    out += solid(lambda c: [ellipse(76, 80, 32, 26, c), circle(42, 60, 20, c), ellipse(72, 38, 8, 26, c, rotate=50),
                            ellipse(88, 104, 18, 8, c), ellipse(50, 106, 8, 6, c)], B, S)
    out += [ellipse(72, 38, 4, 18, P, rotate=50), circle(108, 74, 9, WHITE), ellipse(70, 92, 14, 12, '#f1dcc4')]
    out += eye(36, 56, 4, 5.5) + [ellipse(23, 64, 3, 2.4, '#f0697e')]
    out += [gloss(66, 66, 10, 5, -20, .45)]
    return out


def chipmunk():
    B, S, W, K = '#c97f40', '#a35f28', '#fbe9d2', '#4a2e1a'
    tail = 'M80 108C104 108 120 90 118 64C116 40 98 28 86 36C96 44 102 58 96 72C90 86 80 92 74 96Z'
    out = sp(tail, '#b06c32', '#8a4e20')
    out += solid(lambda c: [ellipse(64, 84, 22, 28, c), circle(56, 46, 20, c), circle(48, 28, 6, c), circle(66, 28, 6, c),
                            ellipse(56, 112, 14, 5, c)], B, S)
    out += [ellipse(58, 88, 12, 18, W), ellipse(44, 54, 10, 8, W)]
    out += [rect(68, 64, 4, 34, 2, K, rotate=(-10, 70, 81)), rect(76, 66, 3, 28, 1.5, W, rotate=(-10, 77, 80))]
    out += [ellipse(50, 66, 8, 6, '#a35f28'), rect(42, 70, 16, 5, 2.5, B)]
    out += [ellipse(48, 74, 7, 8, '#8a5a30'), path('M41 72C42 64 54 64 55 72Z', '#5a3a1e')]
    out += eye(52, 44, 4, 5.5) + [rect(40, 38, 22, 3.5, 1.75, K, rotate=(-10, 51, 40))] + [circle(38, 52, 3, INK)]
    out += [gloss(48, 34, 6, 3.5, -30, .5)]
    return out


def beaver():
    B, S, T = '#8a5832', '#6a3e1e', ('#4a3a3a', '#2f2424')
    out = solid(lambda c: [ellipse(96, 100, 22, 11, c, rotate=-20)], *T)
    for x in (88, 98, 108):
        out.append(rect(x - 1, 92, 2, 16, 1, '#6a5656', rotate=(-20, x, 100)))
    out += solid(lambda c: [ellipse(62, 82, 28, 32, c), circle(54, 40, 22, c), circle(38, 24, 6, c), circle(68, 22, 6, c),
                            ellipse(50, 114, 12, 5, c), ellipse(78, 114, 12, 5, c)], B, S)
    out += [ellipse(58, 86, 16, 22, '#b07a4c'), ellipse(50, 52, 13, 9, '#c89a6c')]
    out += [rect(44, 56, 5, 8, 1.5, '#ffb547'), rect(50, 56, 5, 8, 1.5, '#ffb547')]
    out += eye(44, 38, 3.8, 5) + eye(62, 38, 3.8, 5) + nose(49, 48, 4.5, 3.4)
    out += [ellipse(42, 74, 7, 5, '#6a3e1e'), ellipse(70, 74, 7, 5, '#6a3e1e')]
    out += [gloss(42, 28, 6, 3.5, -30, .45)]
    return out


def hedgehog():
    B, S, F = '#7a5a3e', '#5a3e26', '#f0d6b0'
    spikes = []
    for i in range(11):
        a = -170 + i * 16
        spikes += [polar(70, 74, 46, a), polar(70, 74, 34, a + 8)]
    d = 'M' + 'L'.join(f'{num(x)} {num(y)}' for x, y in spikes) + 'L116 92L40 92Z'
    out = sp(d, B, S)
    out += [path('M34 60C50 56 58 70 56 86C54 96 40 98 26 96C14 94 6 88 8 82C10 72 20 62 34 60Z', F)]
    out += [ellipse(40, 98, 7, 4, '#d8b88e'), ellipse(80, 96, 7, 4, '#5a3e26')]
    out += eye(30, 74, 3.8, 5) + nose(9, 82, 4, 3.4)
    out += [ellipse(38, 84, 5, 3.4, BLUSH, .4), gloss(52, 46, 10, 4, -30, .3)]
    return out


def bat():
    B, S, W = '#4a3c5e', '#2f2540', ('#6a55a0', '#4a3a7a')
    wing = 'M56 50C40 34 18 30 4 40C10 46 12 54 10 62C18 58 24 62 26 70C32 64 40 66 44 74C48 66 54 66 58 70Z'
    out = sp(wing, *W) + [g(sp(wing, *W), 'matrix(-1 0 0 1 128 0)')]
    out += [rect(20, 44, 3, 22, 1.5, '#3a2c5e', rotate=(30, 21, 55)), rect(36, 44, 3, 26, 1.5, '#3a2c5e', rotate=(10, 37, 57))]
    out += [g([rect(20, 44, 3, 22, 1.5, '#3a2c5e', rotate=(30, 21, 55)), rect(36, 44, 3, 26, 1.5, '#3a2c5e', rotate=(10, 37, 57))], 'matrix(-1 0 0 1 128 0)')]
    out += solid(lambda c: [ellipse(64, 70, 15, 22, c), circle(64, 46, 16, c),
                            path(rounded_polygon([(50, 44), (48, 22), (60, 34)], 3), c),
                            path(rounded_polygon([(78, 44), (80, 22), (68, 34)], 3), c)], B, S)
    out += eye(57, 46, 3.5, 4.5) + eye(71, 46, 3.5, 4.5)
    out += [path('M58 54L60 60L62 54Z', WHITE), path('M66 54L68 60L70 54Z', WHITE), ellipse(64, 74, 8, 12, '#5f4f78')]
    out += [gloss(56, 38, 5, 3, -30, .4), gloss(22, 40, 8, 3, -20, .3)]
    return out


def sloth():
    B, S, F, D = '#b39a7c', '#8f7558', '#efe0c8', '#5a4636'
    out = sr(2, 14, 124, 12, 6, '#8a5a32', '#6a4020') + [ellipse(24, 14, 10, 6, '#6cc04a'), ellipse(108, 12, 9, 5, '#6cc04a')]
    out += solid(lambda c: [seg(46, 70, 36, 22, 13, c), seg(82, 70, 92, 22, 13, c), ellipse(64, 84, 28, 26, c),
                            circle(64, 64, 22, c), seg(52, 100, 46, 114, 11, c), seg(76, 100, 82, 114, 11, c)], B, S)
    out += [ellipse(36, 22, 9, 6, '#d8c4a4'), ellipse(92, 22, 9, 6, '#d8c4a4')]
    out += [ellipse(64, 66, 18, 15, F), ellipse(55, 64, 7, 5, D, rotate=-20), ellipse(73, 64, 7, 5, D, rotate=20)]
    out += [circle(56, 64, 2.8, INK), circle(57, 63, 1, WHITE), circle(72, 64, 2.8, INK), circle(73, 63, 1, WHITE)]
    out += [ellipse(64, 71, 3.5, 2.6, INK), band(64, 72, 6, 2.4, 40, 140, INK)]
    out += [gloss(52, 52, 6, 3, -30, .45)]
    return out


def otter():
    B, S, F = '#8b5a34', '#6b4022', '#ecd2ae'
    out = [band(98, 104, 18, 8, -90, 80, S)]
    out += solid(lambda c: [ellipse(64, 80, 26, 34, c), circle(64, 40, 22, c), circle(46, 24, 6, c), circle(82, 24, 6, c),
                            ellipse(52, 114, 12, 5, c), ellipse(76, 114, 12, 5, c)], B, S)
    out += [ellipse(64, 86, 17, 24, '#b07a4c'), ellipse(64, 50, 15, 11, F)]
    out += eye(56, 38, 3.8, 5) + eye(72, 38, 3.8, 5) + nose(64, 46, 4.5, 3.2) + wsmile(64, 50, 3.5, 2.4)
    out += whiskers(50, '#5a3e26', 48, 30)
    out += [ellipse(56, 72, 7, 5, S), ellipse(72, 72, 7, 5, S), ellipse(64, 70, 7, 6, '#c9a46a')]
    out += [gloss(52, 28, 6, 3.5, -30, .45)]
    return out


def skunk():
    """🦨 a skunk to the left, the big striped tail up: short legs bent at the elbow and the heel, on paws."""
    B, S, W = '#2f2d38', '#1c1b22', '#f6f6f8'
    tail = 'M90 84C112 82 124 62 120 40C116 18 96 10 82 18C96 22 104 34 100 48C96 60 86 66 78 72Z'
    out = sp(tail, B, S) + [path('M86 22C98 26 106 38 104 52C102 62 94 70 86 74C92 64 96 56 94 46C92 36 86 28 80 24Z', W)]
    out += [g(fleg(54, 86, 110, 9, S, 'paw') + hleg(80, 84, 110, 9, S, 'paw'), 'translate(0 0)')]
    out += solid(lambda c: [ellipse(66, 76, 34, 20, c), circle(30, 72, 18, c), ellipse(14, 80, 10, 7, c),
                            *fleg(42, 88, 111, 10, c, 'paw'), *hleg(88, 86, 111, 10, c, 'paw'), circle(34, 56, 6, c)], B, S)
    out += [path('M26 58C36 52 70 52 94 62C70 60 40 62 30 66Z', W), rect(24, 56, 6, 16, 3, W, rotate=(-20, 27, 64))]
    out += eye(24, 70, 3.6, 4.8) + [circle(6, 80, 3.5, '#f0697e')]
    out += [gloss(60, 64, 10, 3.5, -10, .3)]
    return out


def kangaroo():
    B, S, L = '#c98a50', '#a76a34', '#f0cfa4'
    out = [path('M70 96C88 100 108 106 124 116L120 120C100 116 84 112 68 108Z', S)]
    out += solid(lambda c: [path('M50 40C64 40 80 58 82 82C84 100 76 112 62 112C48 112 42 98 42 80C42 62 40 44 50 40Z', c),
                            circle(46, 30, 15, c), ellipse(26, 36, 12, 8, c), ellipse(52, 10, 5, 12, c, rotate=20),
                            path('M70 96C88 100 108 106 124 116L120 120C100 116 84 112 68 108Z', c),
                            ellipse(46, 116, 18, 5, c), seg(52, 60, 38, 70, 6, c), seg(40, 70, 34, 76, 5, c)], B, S)
    out += [ellipse(56, 84, 12, 18, L), band(56, 84, 10, 3, 20, 160, '#b8783e')]
    out += [ellipse(52, 12, 2.4, 7, '#e8a2a2', rotate=20)]
    out += eye(42, 28, 3.6, 4.8) + [ellipse(16, 36, 3, 2.4, INK)]
    out += [gloss(40, 20, 5, 3, -30, .45), gloss(56, 52, 6, 4, -20, .35)]
    return out


def badger():
    """🦡 a badger to the left: low and wide, the striped head held low, short black legs bent at the elbow and the
    heel, on broad digging paws."""
    B, S, K, W = '#8e8f99', '#6c6d78', '#2e2d35', '#f8f8fa'
    out = [g(fleg(62, 82, 108, 11, '#1c1b21', 'paw') + hleg(98, 80, 108, 11, '#1c1b21', 'paw'), 'translate(0 0)')]
    out += solid(lambda c: [ellipse(76, 72, 40, 22, c), seg(112, 70, 122, 76, 7, c)], B, S)
    out += solid(lambda c: fleg(48, 82, 109, 12, c, 'paw') + hleg(106, 80, 109, 12, c, 'paw'), K, '#18171d')
    out += [ellipse(76, 88, 30, 6, K, .35)]
    out += [ellipse(48 - 4.2 + dx, 109 - 2.6, 1.3, 1.1, '#d8d4c8') for dx in (-4, -1, 2)]
    out += solid(lambda c: [path('M48 52C34 50 16 60 8 74C6 80 12 84 20 84C34 84 46 80 54 74Z', c), circle(44, 52, 8, c)], W, '#c9cad2')
    out += [path('M48 54C36 54 24 62 16 72C24 68 36 64 50 64Z', K), circle(44, 52, 4, K)]
    out += eye(30, 66, 3.4, 4.4) + nose(10, 78, 4, 3.2)
    out += [gloss(76, 58, 12, 4, -10, .4)]
    return out


def paw_prints():
    P, PS = '#8a5530', '#6a3d1e'
    out = []
    for cx, cy, s in ((40, 84, .85), (88, 42, .85)):
        parts = lambda c: [ellipse(0, 10, 16, 13, c)] + [ellipse(x, y, 6.5, 8.5, c, rotate=r) for x, y, r in
                                                         ((-18, -8, -25), (-7, -18, -8), (7, -18, 8), (18, -8, 25))]
        out += [g(solid(parts, P, PS, 2, 2.5), f'translate({cx} {cy}) rotate(20) scale({s})')]
    out += [gloss(34, 84, 5, 3, -30, .4), gloss(82, 42, 5, 3, -30, .4)]
    return out


def mammals():
    return {
        '1f412': monkey(), '1f98d': gorilla(), '1f9a7': orangutan(), '1f415': dog(), '1f9ae': guide_dog(),
        '1f415-200d-1f9ba': service_dog(), '1f429': poodle(), '1f408': cat(),
        '1f408-200d-2b1b': cat('#36333e', '#1f1d24', '#ffd23f', None, '#9a92a8', '#6a6478'),
        '1f405': tiger(), '1f406': leopard(), '1f40e': horse(), '1f984': unicorn(), '1f993': zebra(), '1f98c': deer(),
        '1f9ac': bison(), '1f402': ox(), '1f403': water_buffalo(), '1f404': cow(), '1f416': pig(),
        '1f417': pig('#8a5c3c', '#6a4228', '#a87454', '#4e3322', True), '1f40f': sheep(True), '1f411': sheep(False),
        '1f410': goat(), '1f42a': camel(1), '1f42b': camel(2), '1f999': llama(), '1f992': giraffe(), '1f418': elephant(),
        '1f9a3': mammoth(), '1f98f': rhino(), '1f99b': hippo(), '1f401': mouse(), '1f400': mouse(True), '1f407': rabbit(),
        '1f43f': chipmunk(), '1f9ab': beaver(), '1f994': hedgehog(), '1f987': bat(), '1f9a5': sloth(), '1f9a6': otter(),
        '1f9a8': skunk(), '1f998': kangaroo(), '1f9a1': badger(), '1f43e': paw_prints(),
    }
def dog_parts(c, far=False, k=1.0, fluffy=False):
    """A dog from the side, facing left: chest, back and rump, neck and head with its muzzle; legs with real joints
    (front legs straight down to the paws, hind legs bent at the stifle forwards and at the hock backwards); a tail
    rising from the rump. far: only the two legs on the far side (drawn first, in the shade colour)."""
    lt = 11 * k
    if far:
        return [seg(58, 74, 60, 106, lt * .9, c), ellipse(56, 110, 7.5, 4.2, c),
                seg(92, 66, 86, 86, lt * 1.3, c), seg(86, 86, 95, 98, lt * .85, c), seg(95, 98, 91, 108, lt * .8, c),
                ellipse(88, 110, 7.5, 4.2, c)]
    out = [path(smooth_d([(36, 64), (44, 52), (68, 49), (96, 49), (112, 55), (114, 68), (104, 78), (84, 80), (62, 80),
                          (46, 80), (37, 74)]), c),
           path(smooth_d([(26, 38), (44, 32), (56, 54), (46, 70), (32, 62)]), c),                   # neck
           circle(34, 34, 15, c),
           path(smooth_d([(16, 37), (30, 33), (40, 42), (32, 52), (14, 52), (7, 45)]), c),           # muzzle
           seg(46, 72, 44, 106, lt, c), ellipse(40, 110, 8, 4.5, c),                                # near front leg
           seg(102, 64, 95, 84, lt * 1.45, c), seg(95, 84, 105, 97, lt * .9, c), seg(105, 97, 101, 108, lt * .85, c),
           ellipse(97, 110, 8, 4.5, c)]                                                             # near hind leg
    if not fluffy:
        out += [seg(111, 58, 119, 42, 7, c), seg(119, 42, 117, 30, 6, c)]                           # tail
    return out


def _shaggy(pts, amp, every=2):
    """A shaggy outline: every other point of a closed polygon pushed outwards by amp (tufts of hair)."""
    n = len(pts)
    area = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))
    s = 1 if area > 0 else -1
    out = []
    for i, (x, y) in enumerate(pts):
        if i % every:
            out.append((x, y))
            continue
        (ax, ay), (bx, by) = pts[i - 1], pts[(i + 1) % n]
        L = math.hypot(bx - ax, by - ay) or 1
        out.append((x + s * (by - ay) / L * amp, y - s * (bx - ax) / L * amp))
    return out


def _limb_outline(pts, w, n=6):
    """The outline of a thick limb through pts, with round ends."""
    left, right = [], []
    for i, (x, y) in enumerate(pts):
        a, b = pts[max(i - 1, 0)], pts[min(i + 1, len(pts) - 1)]
        L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
        nx, ny = -(b[1] - a[1]) / L * w / 2, (b[0] - a[0]) / L * w / 2
        left.append((x + nx, y + ny))
        right.append((x - nx, y - ny))

    def cap(p, q):
        a = math.atan2(p[1] - q[1], p[0] - q[0])
        return [(p[0] + w / 2 * math.cos(a + math.pi / 2 - math.pi * k / n), p[1] + w / 2 * math.sin(a + math.pi / 2 - math.pi * k / n))
                for k in range(1, n)]
    return left + cap(pts[-1], pts[-2]) + right[::-1] + cap(pts[0], pts[1])


def _mix(c1, c2, k):
    p = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    q = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f'{round(a + (b - a) * k):02x}' for a, b in zip(p, q))


def _chain(pts, ws, c):
    """A limb as thick round-ended segments through its joints (the round ends make the joints)."""
    return [seg(a[0], a[1], b[0], b[1], w, c) for (a, b), w in zip(zip(pts, pts[1:]), ws)]


def fleg(x, top, ground, w, c, foot='hoof', fh=None):
    """A front leg of an animal facing left, from the shoulder (x, top) to the ground: the elbow a little back, the
    knee (wrist) straight under the shoulder, a thinner cannon down to the fetlock. Feet: hoof / cloven (drawn
    apart, see hoof()), paw (a rounded paw pointing forwards), pad (an elephant's column foot)."""
    H = ground - top
    fh = fh or max(4.5, w * .55)
    if foot in ('paw',):
        P = [(x, top), (x + .3 * w, top + .38 * H), (x, top + .8 * H), (x - .1 * w, ground - w * .3)]
        return _chain(P, (w * 1.15, w, w * .9), c) + [ellipse(x - .35 * w, ground - w * .3, w * .72, w * .34, c)]
    if foot == 'pad':
        P = [(x, top), (x + .15 * w, top + .45 * H), (x, ground - w * .35)]
        return _chain(P, (w * 1.1, w), c) + [ellipse(x - .05 * w, ground - w * .3, w * .62, w * .3, c)]
    P = [(x, top), (x + .3 * w, top + .36 * H), (x, top + .64 * H), (x + .05 * w, ground - fh - 1)]
    return _chain(P, (w * 1.15, w, w * .64), c)


def hleg(x, top, ground, w, c, foot='hoof', fh=None):
    """A hind leg from the hip (x, top): the thigh down and forwards to the stifle, the gaskin down and backwards to
    the hock (the heel, high up), then the cannon straight down to the fetlock."""
    H = ground - top
    fh = fh or max(4.5, w * .55)
    if foot == 'paw':
        P = [(x, top), (x - .5 * w, top + .36 * H), (x + .7 * w, top + .7 * H), (x + .1 * w, ground - w * .3)]
        return (_chain(P, (w * 1.6, w * 1.05, w * .85), c) + [ellipse(x - .35 * w, ground - w * .3, w * .72, w * .34, c)])
    if foot == 'pad':
        P = [(x, top), (x - .1 * w, top + .45 * H), (x + .1 * w, ground - w * .35)]
        return _chain(P, (w * 1.3, w), c) + [ellipse(x - .05 * w, ground - w * .3, w * .62, w * .3, c)]
    P = [(x, top), (x - .55 * w, top + .36 * H), (x + .6 * w, top + .66 * H), (x + .2 * w, ground - fh - 1)]
    return _chain(P, (w * 1.6, w * .95, w * .64), c)


def hoof_at(x, ground, w, color, cloven=False, fh=None, hind=False):
    """The hoof under a leg made by fleg/hleg(x, ..., w): wider at the ground, its front (left) sloping; a cloven hoof
    has the split at the front. Its shade copy goes down/right like everything else."""
    fh = fh or max(4.5, w * .55)
    cx = x + (.2 * w if hind else .05 * w) - .2 * w
    tw, bw = w * .64, w * .95
    pts = [(cx - bw / 2 - 1.5, ground), (cx + bw / 2, ground), (cx + tw / 2, ground - fh), (cx - tw / 2, ground - fh)]
    d = rounded_polygon(pts, 1.4)
    out = [path(d, _mix(color, '#000000', .35), transform='translate(1.5 1.5)'), path(d, color)]
    if cloven:
        out.append(rect(cx - bw * .18, ground - fh * .75, 1.4, fh * .75, .7, _mix(color, '#ffffff', .3)))
    return out


def toenails(x, ground, w, color='#f1ead9'):
    return [ellipse(x - .05 * w + dx * w, ground - w * .22, w * .12, w * .1, color) for dx in (-.5, -.22, .06)]


