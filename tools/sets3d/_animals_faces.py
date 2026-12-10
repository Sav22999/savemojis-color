"""SavEmojis Color 3D (style B) — the animal faces: one family of 3D heads, seen from the front like the approved 🐶 🐱
🦊 (head and ears are ONE silhouette with one volume; muzzles, masks and stripes are soft tone areas inside it)."""

from sets3d._animals_k import *  # noqa: F401,F403


def S(pts, k, c):
    """Scale anchors by k around c (the defining features made bigger)."""
    return [(c[0] + (x - c[0]) * k, c[1] + (y - c[1]) * k) for x, y in pts]


def _ear_inner(art, cx, cy, rx, ry, color, rot=0):
    return [blob(art, cx, cy, rx, ry, color, .95, rot, .7)]


# ---------------------------------------------------------------- monkey

def monkey_face(art):
    fur = mat('#94592f', hi='#d9a273')
    skin = mat('#f2c596', hi='#fff1dc')
    head = [(64, 18), (86, 22), (100, 36), (105, 52), (113, 50), (122, 58), (122, 72), (114, 82), (104, 82), (98, 98),
            (84, 111), (64, 115), (44, 111), (30, 98), (24, 82), (14, 82), (6, 72), (6, 58), (15, 50), (23, 52), (28, 36),
            (42, 22)]
    out = solid(art, head, fur, (.42, .28), .8, '#e0a070')
    # the hair tuft on top and the shade where the ears turn into the head
    out.append(flat(art, [(56, 22), (60, 13), (66, 10), (70, 14), (66, 15), (68, 21)], fur['base']))
    for s in (-1, 1):
        out += _ear_inner(art, 64 + s * 50, 66, 8, 11, '#e2946a')
        out.append(blob(art, 64 + s * 41, 68, 4, 12, fur['deep'], .35))
    # the bare face: two eye discs merged with the muzzle (one heart-shaped area)
    face = [(64, 44), (72, 34), (86, 33), (95, 43), (95, 58), (90, 69), (93, 83), (86, 100), (64, 108), (42, 100), (35, 83),
            (38, 69), (33, 58), (33, 43), (42, 33), (56, 34)]
    face = S(face, 1.06, (64, 70))
    out += solid(art, face, skin, (.42, .3), .8, '#ffe2c0', hl=.3)
    out.append(blob(art, 64, 70, 16, 6, skin['deep'], .25))               # under the brow ridge
    out += animal_eye(art, 50, 56, 6.6, 8.2) + animal_eye(art, 78, 56, 6.6, 8.2)
    out += [ellipse(59.5, 79, 3, 2.2, '#5a2810'), ellipse(68.5, 79, 3, 2.2, '#5a2810')]
    out.append(blob(art, 64, 76, 9, 4, WHITE, .35))
    out.append(path(band_d(64, 81, 15, 4.4, 35, 145), art.lin([(0, '#7a3a1a'), (1, '#4a1e0a')])))
    out.append(blob(art, 64, 99, 12, 4, skin['deep'], .25))
    return out


# ---------------------------------------------------------------- wolf

def wolf_face(art):
    fur = mat('#7c879a', hi='#cfd6e2')
    white = mat('#f4f6f9', hi='#ffffff')
    out = []
    head = [(64, 34), (82, 36), (92, 26), (104, 10), (110, 12), (112, 30), (110, 50), (118, 62), (125, 72), (116, 76),
            (120, 84), (108, 86), (98, 98), (80, 110), (64, 118), (48, 110), (30, 98), (20, 86), (8, 84), (12, 76), (3, 72),
            (10, 62), (18, 50), (16, 30), (18, 12), (24, 10), (36, 26), (46, 36)]
    out += solid(art, head, fur, (.42, .3), .8, '#c8d4e6')
    for s in (-1, 1):
        inner = X([(84, 38), (94, 28), (103, 18), (106, 30), (106, 46), (96, 42)], s)
        out.append(flat(art, inner, art.lin([(0, '#3a3e48'), (.45, '#d9dee6'), (1, '#eef1f5')], .6, 0, .3, 1)))
        # the dark saddle at the back of the ear, white brow patch, white cheek ruff
        out.append(flat(art, X([(80, 50), (88, 44), (96, 48), (90, 54)], s), white['base'], .9))
        ruff = X([(116, 75), (104, 74), (90, 78), (80, 88), (72, 100), (68, 112), (78, 106), (86, 100), (96, 96), (106, 89),
                  (112, 84), (110, 79)], s)
        out.append(path(sd(ruff, .85), art.ball(white, .4 if s < 0 else .6, .3, .85)))
    out.append(flat(art, [(64, 40), (70, 46), (68, 64), (64, 70), (60, 64), (58, 46)], '#5f6878', .55))      # forehead
    muzzle = S([(64, 70), (75, 76), (80, 92), (76, 106), (64, 114), (52, 106), (48, 92), (53, 76)], 1.12, (64, 96))
    out.append(path(sd(muzzle), art.ball(white, .42, .3, .8)))
    out += round_eye(art, 46, 62, 6.2, '#d8960e', '#ffd25a', .45, 5.6)
    out += round_eye(art, 82, 62, 6.2, '#d8960e', '#ffd25a', .45, 5.6)
    out += [path(sd([(37, 56), (46, 54), (55, 58), (46, 57)]), '#2a2e38', .8),
            path(sd([(91, 56), (82, 54), (73, 58), (82, 57)]), '#2a2e38', .8)]
    out += nose_black(art, 64, 95, 10, 8.5)
    out += w_mouth(art, 64, 106, 5, 2.4)
    return out


# ---------------------------------------------------------------- raccoon

def raccoon_face(art):
    fur = mat('#9ea3ad', hi='#e2e5ea')
    white = mat('#f6f6f7', hi='#ffffff')
    out = []
    head = [(64, 30), (80, 31), (88, 22), (98, 14), (106, 18), (108, 32), (106, 44), (116, 58), (124, 70), (116, 74),
            (118, 82), (104, 86), (92, 102), (76, 112), (64, 114), (52, 112), (36, 102), (24, 86), (10, 82), (12, 74),
            (4, 70), (12, 58), (22, 44), (20, 32), (22, 18), (30, 14), (40, 22), (48, 31)]
    out += solid(art, head, fur, (.42, .3), .8, '#d4dae6')
    for s in (-1, 1):
        out.append(flat(art, X([(88, 32), (96, 22), (102, 22), (103, 34), (98, 40)], s), '#3c3e46'))
        out.append(flat(art, X([(86, 32), (94, 20), (101, 17), (106, 22), (106, 32)], s), white['base'], .0))
        # white ear rim, the white brow, the black mask across the eye and the white cheek tufts
        out.append(path(sd(X([(90, 24), (98, 16), (105, 19), (106, 30), (103, 22), (97, 21)], s)), white['base']))
        out.append(path(sd(X([(70, 46), (84, 40), (96, 44), (88, 48), (76, 50)], s)), white['base']))
        out.append(path(sd(X([(67, 60), (73, 52), (88, 49), (106, 57), (116, 72), (100, 76), (86, 76), (73, 73)], s)),
                        art.lin([(0, '#33343c'), (1, '#121318')])))
        out.append(path(sd(X([(112, 74), (104, 76), (94, 80), (86, 88), (98, 88), (106, 84), (114, 80)], s)), white['base']))
    out.append(flat(art, [(64, 34), (69, 40), (68, 62), (64, 66), (60, 62), (59, 40)], '#4a4c56', .75))
    muzzle = [(64, 68), (76, 72), (84, 86), (80, 102), (64, 110), (48, 102), (44, 86), (52, 72)]
    out.append(path(sd(muzzle), art.ball(white, .42, .3, .8)))
    out += animal_eye(art, 46, 63, 5.6, 6.4) + animal_eye(art, 82, 63, 5.6, 6.4)
    out += nose_black(art, 64, 88, 9.5, 7.5)
    out += w_mouth(art, 64, 98, 4.8, 2.3)
    return out


# ---------------------------------------------------------------- lion

def lion_face(art):
    mane = mat('#a8480e', hi='#e8904a')
    inner_mane = mat('#cf7a22', hi='#ffbc66')
    fur = mat('#eeb24e', hi='#ffe3a0')
    cream = mat('#fbedd6', hi='#ffffff')
    out = []
    # the mane: one shaggy mass, irregular rounded locks (never a regular gear), darker towards its outer edge
    def lobes(cx, cy, radii, a0, notch):
        pts = []
        step = 360 / len(radii)
        for i, r in enumerate(radii):
            a = a0 + i * step
            pts += [polar(cx, cy, r - 2, a - step * .3), polar(cx, cy, r, a), polar(cx, cy, r - 2, a + step * .3),
                    polar(cx, cy, r - notch - (i % 3), a + step * .5)]
        return pts
    locks = lobes(64, 67, [61, 57, 62, 58, 60, 56, 61, 57, 60, 57, 62, 58, 59, 56], -90, 8)
    out += solid(art, locks, mane, (.42, .32), .78, '#f09a50', hl=.3, glass=False)   # (with the glass: a pale disc showed offset on the locks)
    out.append(rtone(art, locks, '#6a2a06', .45, (64, 70), 60, mid=.8))
    inner = lobes(64, 66, [47, 45, 48, 45, 47, 45, 48, 45, 47, 45], -72, 5)
    out.append(path(sd(inner), art.ball(inner_mane, .4, .3, .8)))
    for s in (-1, 1):
        ear = X([(82, 32), (88, 22), (98, 20), (104, 28), (102, 38), (92, 40)], s)
        out += solid(art, ear, fur, (.4, .3), .8, glass=False)
        out.append(blob(art, 64 + s * 31, 29.5, 5, 5, '#9a4e18', .8))
    out.append(blob(art, 66, 76, 40, 42, '#5a2404', .4, mid=.75))     # the face's soft shadow on the mane
    face = [(64, 34), (84, 36), (97, 48), (100, 66), (96, 86), (84, 102), (64, 108), (44, 102), (32, 86), (28, 66),
            (31, 48), (44, 36)]
    out += solid(art, face, fur, (.42, .3), .8, '#ffd890')
    out.append(flat(art, [(64, 46), (70, 54), (72, 72), (64, 76), (56, 72), (58, 54)], fur['light'], .55))
    for s in (-1, 1):
        out.append(path(sd(X([(64, 82), (71, 75), (84, 76), (92, 86), (87, 98), (72, 100), (64, 94)], s)),
                        art.ball(cream, .4 if s < 0 else .6, .3, .9)))
    out.append(blob(art, 64, 101, 10, 5, cream['base'], .9))
    out += round_eye(art, 47, 61, 5.8, '#c97a12', '#ffcf5a', .42, 5.2)
    out += round_eye(art, 81, 61, 5.8, '#c97a12', '#ffcf5a', .42, 5.2)
    out += [ellipse(47, 53.5, 7, 2.4, '#a8601c', .7, -8), ellipse(81, 53.5, 7, 2.4, '#a8601c', .7, 8)]
    nose = S([(55, 72), (64, 70), (73, 72), (69, 80), (64, 83), (59, 80)], 1.2, (64, 76))
    out.append(path(sd(nose), art.rad([(0, '#d08a82'), (.5, '#9a4a46'), (1, '#5a2420')], .4, .3, .8)))
    out.append(ellipse(60.5, 73.5, 2.8, 1.2, WHITE, .55))
    out.append(rect(63.2, 82, 1.6, 5, 0, '#4a2010'))
    out += [path(band_d(58.5, 87, 5.5, 2, 20, 160), '#4a2010'), path(band_d(69.5, 87, 5.5, 2, 20, 160), '#4a2010')]
    return out


# ---------------------------------------------------------------- tiger

def tiger_face(art):
    fur = mat('#f2862a', hi='#ffc68a')
    white = mat('#fbf6ef', hi='#ffffff')
    ink = art.lin([(0, '#2a1d18'), (1, '#140c08')])
    out = []
    head = [(64, 30), (84, 32), (94, 24), (104, 22), (110, 30), (108, 42), (116, 56), (124, 70), (116, 74), (120, 84),
            (106, 88), (94, 104), (78, 114), (64, 116), (50, 114), (34, 104), (22, 88), (8, 84), (12, 74), (4, 70), (12, 56),
            (20, 42), (18, 30), (24, 22), (34, 24), (44, 32)]
    out += solid(art, head, fur, (.42, .3), .8, '#ffb070')
    for s in (-1, 1):
        # the ear seen from the front: a dark rim, the fluffy cream inside
        out.append(tone(art, X([(90, 31), (95, 23), (104, 21), (110, 29), (108, 42), (98, 40)], s),
                        [(0, '#2a1d18'), (.3, '#2a1d18', .9), (.55, '#2a1d18', 0)], X([(106, 20)], s)[0], X([(96, 38)], s)[0]))
        out.append(path(sd(X([(93, 33), (97, 27), (103, 26), (105, 33), (102, 39), (96, 38)], s)),
                        art.rad([(0, '#ffffff'), (.6, '#fbefe0'), (1, '#f2c8a0')], .45, .55, .6)))
        # white cheek ruffs and brow patches
        out.append(path(sd(X([(116, 74), (102, 72), (88, 78), (78, 90), (70, 104), (68, 114), (80, 108), (92, 100),
                               (104, 90), (114, 84)], s), .85), art.ball(white, .4 if s < 0 else .6, .3, .9)))
        out.append(flat(art, X([(70, 50), (80, 46), (90, 48), (84, 53), (74, 54)], s), white['base']))
        # cheek stripes and side-of-head stripes
        out.append(strip(art, X([(116, 73), (106, 76), (96, 79)], s), 5.4, .8, ink))
        out.append(strip(art, X([(113, 83), (106, 85), (98, 90)], s), 5, .8, ink))
        out.append(strip(art, X([(110, 51), (103, 53), (94, 57)], s), 5, .8, ink))
        out.append(strip(art, X([(104, 40), (96, 44), (88, 47)], s), 4.6, .8, ink))
        out.append(strip(art, X([(76, 33), (74, 40), (69, 45)], s), 4.6, .8, ink))
    # forehead stripes
    out.append(strip(art, [(64, 31), (64, 41)], 5, 1.4, ink))
    for y in (37, 44):
        out.append(path(sd([(54, y), (64, y - 3.5), (74, y), (64, y + 2.2)]), ink))
    muzzle = S([(64, 70), (76, 74), (84, 88), (80, 102), (64, 110), (48, 102), (44, 88), (52, 74)], 1.08, (64, 92))
    out.append(path(sd(muzzle), art.ball(white, .42, .3, .8)))
    out += round_eye(art, 47, 63, 5.8, '#d9a01a', '#ffe070', .42, 5.2)
    out += round_eye(art, 81, 63, 5.8, '#d9a01a', '#ffe070', .42, 5.2)
    out += pink_nose(art, 64, 82, 9, 8, ('#f8b4b0', '#d87a7a', '#a04a4a'))
    out += w_mouth(art, 64, 93, 5, 2.2, ('#4a2a20', '#2a1810'))
    return out


# ---------------------------------------------------------------- bears

def _bear(art, fur, inner, muzzle, glass_tint, hl=.45):
    out = []
    head = [(64, 28), (82, 29), (90, 22), (98, 14), (110, 14), (118, 24), (118, 36), (112, 45), (117, 60), (116, 80),
            (106, 102), (86, 114), (64, 117), (42, 114), (22, 102), (12, 80), (11, 60), (16, 45), (10, 36), (10, 24),
            (18, 14), (30, 14), (38, 22), (46, 29)]
    out += solid(art, head, fur, (.42, .3), .8, glass_tint, hl=hl)
    for s in (-1, 1):
        out.append(blob(art, 64 + s * 40, 26, 10, 10, inner, 1, mid=.7))
        out.append(blob(art, 64 + s * 36, 41, 10, 3, fur['deep'], .3, s * -30))
    mz = S([(64, 74), (80, 76), (90, 88), (86, 102), (64, 109), (42, 102), (38, 88), (48, 76)], 1.12, (64, 92))
    out += solid(art, mz, muzzle, (.42, .28), .8, glass=False)
    return out


def bear_face(art):
    fur = mat('#a0623a', hi='#d9a676')
    out = _bear(art, fur, '#e8b07a', mat('#e4b98a', hi='#fbe6cc'), '#c89068', hl=.2)   # matte fur: a faint dome only
    out += animal_eye(art, 45, 62, 5.6, 6.4) + animal_eye(art, 83, 62, 5.6, 6.4)
    out += nose_black(art, 64, 84, 11.5, 9.5)
    out += w_mouth(art, 64, 97, 6, 2.6, ('#5a2e14', '#2a1406'))
    return out


def polar_bear(art):
    fur = dict(WHITE_FUR, base='#efe9da', shade='#cbc2ae', deep='#9a8f78')
    out = [shadow(art, 64, 120, 40, 5, .2)]
    out += _bear(art, fur, '#9a8e76', dict(WHITE_FUR, base='#fcfbf7', shade='#e2dccf', deep='#bdb3a0'), '#e8f2ff')
    out.append(blob(art, 64, 108, 22, 4, '#8a7f68', .35))
    out.append(blob(art, 64, 74, 22, 4, '#8a7f68', .2))
    out += animal_eye(art, 45, 62, 5.2, 6) + animal_eye(art, 83, 62, 5.2, 6)
    out += nose_black(art, 64, 84, 11.5, 9.5)
    out += w_mouth(art, 64, 97, 6, 2.6, ('#3a3a3a', '#1a1a1a'))
    return out


def koala(art):
    fur = mat('#9ba1aa', hi='#dde1e7')
    out = []
    # big fluffy ears: rounded with a tufted rim, one silhouette with the head
    head = [(64, 34), (78, 34), (84, 26), (88, 14), (98, 6), (110, 6), (120, 14), (124, 26), (122, 40), (114, 50),
            (110, 54), (112, 70), (106, 92), (88, 108), (64, 113), (40, 108), (22, 92), (16, 70), (18, 54), (14, 50), (6, 40),
            (4, 26), (8, 14), (18, 6), (30, 6), (40, 14), (44, 26), (50, 34)]
    out += solid(art, head, fur, (.42, .3), .8, '#d4dcea')
    for s in (-1, 1):
        tuft = X([(90, 32), (91, 18), (100, 9), (113, 10), (121, 20), (122, 33), (116, 44), (106, 48), (96, 44)], s)
        out.append(path(sd(tuft), art.rad([(0, '#ffffff'), (.6, '#f2f2f4'), (1, '#d8dbe0', 0)], .5, .45, .6)))
        out.append(blob(art, 64 + s * 40, 30, 7, 9, '#6e747e', .35))
    out.append(blob(art, 64, 100, 24, 9, '#eef0f3', .9))           # pale chin
    out += animal_eye(art, 44, 64, 4.8, 5.6) + animal_eye(art, 84, 64, 4.8, 5.6)
    nose = S([(64, 58), (72, 60), (76, 72), (75, 86), (64, 93), (53, 86), (52, 72), (56, 60)], 1.1, (64, 76))
    out.append(path(sd(nose), art.rad([(0, '#6a6a72'), (.4, '#2c2c32'), (1, '#0e0e12')], .4, .3, .75)))
    out.append(ellipse(60, 66, 3.2, 6, WHITE, .4, 8))
    out.append(path(band_d(64, 92, 6, 2.2, 30, 150), '#3a3a40'))
    return out


def panda(art):
    white = WHITE_FUR
    black = mat('#2a2b30', hi='#6a6e7a')
    out = []
    for s in (-1, 1):
        ear = S(X([(84, 30), (90, 18), (102, 12), (114, 16), (118, 28), (114, 40), (104, 44)], s), 1.12, X([(100, 30)], s)[0])
        out += solid(art, ear, black, (.4, .3), .8, glass=False)
    head = [(64, 26), (90, 30), (108, 46), (116, 68), (110, 92), (90, 110), (64, 116), (38, 110), (18, 92), (12, 68),
            (20, 46), (38, 30)]
    out += solid(art, head, white, (.42, .3), .8, '#e8f0ff')
    for s in (-1, 1):
        patch = S(X([(70, 60), (78, 50), (90, 48), (98, 56), (96, 70), (86, 80), (74, 80), (69, 72)], s), 1.15, X([(82, 64)], s)[0])
        out.append(path(sd(patch), art.ball(black, .4 if s < 0 else .6, .35, .8)))
    out += animal_eye(art, 48, 63, 4.6, 5.2) + animal_eye(art, 80, 63, 4.6, 5.2)
    out.append(blob(art, 64, 92, 20, 12, white['shade'], .3))
    out += nose_black(art, 64, 87, 9.5, 7.5)
    out += w_mouth(art, 64, 97, 5, 2.4, ('#3a3a3a', '#1a1a1a'))
    return out


# ---------------------------------------------------------------- rodents and rabbit

def mouse_face(art):
    fur = mat('#b4b0b6', hi='#eceaee')
    out = []
    head = [(64, 44), (76, 42), (80, 30), (88, 16), (104, 8), (118, 12), (124, 26), (120, 42), (108, 50), (98, 50),
            (104, 64), (100, 82), (88, 98), (64, 112), (40, 98), (28, 82), (24, 64), (30, 50), (20, 50), (8, 42), (4, 26),
            (10, 12), (24, 8), (40, 16), (48, 30), (52, 42)]
    out += solid(art, head, fur, (.42, .32), .8, '#e0dcef')
    for s in (-1, 1):
        inner = X([(86, 36), (90, 22), (102, 15), (114, 18), (117, 28), (113, 38), (102, 43), (92, 44)], s)
        out.append(path(sd(inner), art.rad([(0, '#ffb6c2'), (.6, '#f58ca0'), (1, '#e06e86')], .45, .55, .6)))
        out.append(blob(art, 64 + s * 30, 48, 10, 4, fur['deep'], .35, s * -25))
    out.append(path(sd([(64, 70), (78, 76), (84, 90), (76, 104), (64, 110), (52, 104), (44, 90), (50, 76)]),
                    art.ball(mat('#f4f2f4', hi='#ffffff'), .42, .3, .8)))
    out += animal_eye(art, 48, 70, 5.4, 6.6) + animal_eye(art, 80, 70, 5.4, 6.6)
    out += pink_nose(art, 64, 90, 7.5, 6.5)
    out += whiskers(art, 64, 92, 20, 50, '#ffffff', '#6a6070', (-5, 4), 6, 1.4)
    out.append(rect(63.3, 94, 1.4, 4, 0, '#7a4a5a'))
    out += [path(band_d(60, 97, 4, 1.8, 20, 160), '#7a4a5a'), path(band_d(68, 97, 4, 1.8, 20, 160), '#7a4a5a')]
    return out


def hamster(art):
    fur = mat('#e9a152', hi='#ffd9a0')
    white = mat('#fbf4ea', hi='#ffffff')
    out = []
    head = [(64, 28), (80, 29), (87, 20), (99, 17), (106, 27), (105, 37), (116, 52), (123, 74), (117, 96), (96, 111),
            (64, 117), (32, 111), (11, 96), (5, 74), (12, 52), (23, 37), (22, 27), (29, 17), (41, 20), (48, 29)]
    out += solid(art, head, fur, (.42, .3), .8, '#ffc890')
    for s in (-1, 1):
        out.append(blob(art, 64 + s * 34, 26, 6, 6, '#ee8c98', 1, mid=.7))
    # the white lower face with the chubby cheek pouches (one soft area)
    low = [(64, 66), (78, 60), (98, 64), (117, 76), (117, 96), (96, 111), (64, 116), (32, 111), (11, 96), (11, 76), (30, 64),
           (50, 60)]
    out.append(path(sd(low), art.ball(white, .42, .2, .85)))
    out.append(flat(art, [(64, 34), (68, 40), (67, 58), (64, 62), (61, 58), (60, 40)], '#fff2dc', .6))
    out += animal_eye(art, 44, 58, 5.6, 6.4) + animal_eye(art, 84, 58, 5.6, 6.4)
    for s in (-1, 1):
        out.append(blob(art, 64 + s * 34, 82, 11, 6, '#ff8a8a', .45))
    out += pink_nose(art, 64, 76, 6, 5)
    out.append(rect(63.3, 79, 1.4, 4, 0, '#8a4a3a'))
    out += [path(band_d(60.5, 82, 3.5, 1.8, 20, 160), '#8a4a3a'), path(band_d(67.5, 82, 3.5, 1.8, 20, 160), '#8a4a3a')]
    return out


def rabbit_face(art):
    fur = WHITE_FUR
    out = []
    head = [(64, 48), (74, 47), (78, 34), (82, 16), (90, 4), (98, 4), (102, 14), (100, 32), (92, 50), (104, 62), (108, 80),
            (100, 98), (84, 110), (64, 114), (44, 110), (28, 98), (20, 80), (24, 62), (36, 50), (28, 32), (26, 14), (30, 4),
            (38, 4), (46, 16), (50, 34), (54, 47)]
    out += solid(art, head, fur, (.42, .38), .8, '#eef0ff')
    for s in (-1, 1):
        inner = X([(81, 45), (83, 28), (87, 12), (93, 8), (97, 15), (96, 32), (90, 47)], s)
        out.append(path(sd(inner), art.lin([(0, '#ffc2cc'), (.5, '#f590a4'), (1, '#e0788e')], .5, 0, .5, 1)))
        out.append(blob(art, 64 + s * 22, 52, 9, 4, fur['deep'], .3, s * -30))
    out.append(blob(art, 64, 92, 22, 14, fur['shade'], .25))
    out += animal_eye(art, 46, 74, 5.4, 6.6) + animal_eye(art, 82, 74, 5.4, 6.6)
    for s in (-1, 1):
        out.append(blob(art, 64 + s * 28, 90, 8, 5, '#ff9aaa', .35))
    out += pink_nose(art, 64, 88, 7, 5.6)
    out.append(rect(63.3, 91, 1.4, 4, 0, '#8a5a60'))
    out += [path(band_d(60, 94, 4, 1.8, 20, 160), '#8a5a60'), path(band_d(68, 94, 4, 1.8, 20, 160), '#8a5a60')]
    out += whiskers(art, 64, 89, 18, 46, '#c8beb6', '#ffffff', (-4, 4), 6, 1.3)
    return out


# ---------------------------------------------------------------- horse, donkey, moose

def horse_face(art):
    """The head and neck in three-quarter profile, looking left: long face, big round jowl, mane along the neck."""
    coat_ = mat('#a8652e', hi='#e2a468')
    mane = mat('#3e2618', hi='#7a5038')
    out = []
    head = [(64, 7), (61, 18), (52, 27), (40, 43), (29, 60), (21, 76), (14, 89), (14, 99), (22, 106), (33, 105), (44, 98),
            (56, 92), (68, 86), (76, 92), (84, 108), (88, 124), (122, 124), (120, 96), (110, 62), (96, 34), (84, 20),
            (80, 8), (74, 4), (72, 14), (68, 4)]
    out.append(shadow(art, 104, 124, 22, 3, .2))
    out += solid(art, head, coat_, (.38, .3), .85, '#f0b070')
    # the jowl as a soft round volume, the shade under it, the far ear deeper
    out.append(rtone(art, head, '#ffd6a0', .35, (60, 66), 16))
    out.append(rtone(art, head, '#5a2a0a', .4, (74, 90), 20))
    out.append(flat(art, [(66, 8), (64, 18), (70, 18), (69, 9)], coat_['deep'], .5))
    # white blaze from the forehead to the nose
    blaze = [(55, 29), (61, 32), (48, 52), (32, 78), (23, 93), (17, 92), (23, 77), (39, 51)]
    out.append(path(sd(blaze), art.lin([(0, '#fff8ee'), (1, '#f0e2d0')])))
    # mane: forelock and the mane along the crest, falling to the right
    out += solid(art, [(71, 11), (58, 18), (49, 31), (60, 27), (67, 25), (75, 18)], mane, (.4, .3), .9, glass=False)
    crest = [(74, 10), (88, 19), (102, 33), (113, 52), (121, 72), (126, 96), (126, 116), (116, 106), (111, 88), (104, 68),
             (95, 49), (86, 35), (78, 26)]
    out += solid(art, crest, mane, (.4, .3), .9, '#8a6a58', hl=.3)
    out += animal_eye(art, 48, 42, 4.6, 5)
    out.append(blob(art, 47, 37, 6, 2.5, '#5a2a0a', .4, -30))
    out.append(path(sd([(17, 89), (22, 85), (25, 89), (21, 93)]), '#2a140a'))
    out.append(path(sd([(20, 103), (27, 101), (34, 102), (27, 103)]), '#4a2410', .7))
    return out


def donkey_face(art):
    coat_ = mat('#8f8a86', hi='#d0ccc8')
    pale = mat('#ece8e2', hi='#ffffff')
    out = []
    head = [(64, 32), (76, 32), (84, 24), (94, 10), (106, 2), (112, 5), (108, 20), (98, 38), (95, 56), (92, 72), (88, 88),
            (90, 102), (84, 116), (64, 123), (44, 116), (38, 102), (40, 88), (36, 72), (33, 56), (30, 38), (20, 20), (16, 5),
            (22, 2), (34, 10), (44, 24), (52, 32)]
    out += solid(art, head, coat_, (.42, .3), .8, '#d8d4e0')
    for s in (-1, 1):
        inner = X([(84, 30), (92, 18), (103, 8), (106, 10), (102, 22), (94, 34)], s)
        out.append(tone(art, inner, [(0, '#1e1814'), (.34, '#2e2622'), (.5, '#f2ece6'), (1, '#e2d6ca')],
                        X([(106, 4)], s)[0], X([(88, 32)], s)[0]))
        out.append(blob(art, 64 + s * 21, 60, 7, 7, pale['base'], .85, mid=.6))
    out += solid(art, [(64, 24), (70, 28), (74, 36), (70, 44), (66, 40), (62, 46), (58, 40), (54, 44), (55, 34), (58, 28)],
                 mat('#4a3e36', hi='#8a7a70'), glass=False)
    muzzle = [(64, 82), (82, 84), (93, 98), (88, 115), (64, 123), (40, 115), (35, 98), (46, 84)]
    out.append(path(sd(muzzle), art.ball(pale, .42, .3, .8)))
    out += animal_eye(art, 43, 60, 4.6, 5.4) + animal_eye(art, 85, 60, 4.6, 5.4)
    for s in (-1, 1):
        out.append(path(sd(X([(70, 98), (76, 96), (78, 102), (73, 104)], s)), '#3a302a'))
    out.append(path(band_d(64, 104, 9, 2.2, 40, 140), '#5a4a42'))
    return out


def moose(art):
    coat_ = mat('#5e3820', hi='#a07050')
    antler = mat('#e2c896', hi='#fff4dc')
    out = []
    for s in (-1, 1):
        a = X([(70, 34), (82, 28), (93, 28), (99, 16), (104, 22), (108, 8), (113, 16), (118, 5), (122, 14), (126, 26),
               (126, 44), (118, 55), (104, 57), (90, 50), (78, 42)], s)
        out += solid(art, a, antler, (.4 if s < 0 else .6, .3), .85, '#fff0d0', hl=.35)
        out.append(blob(art, 64 + s * 46, 44, 12, 5, '#8a6a40', .35, s * -12))
    head = [(64, 30), (78, 32), (86, 44), (98, 46), (108, 52), (100, 58), (88, 58), (86, 72), (90, 88), (92, 104),
            (84, 116), (70, 118), (68, 124), (60, 124), (58, 118), (44, 116), (36, 104), (38, 88), (42, 72), (40, 58), (28, 58),
            (20, 52), (30, 46), (42, 44), (50, 32)]
    out += solid(art, head, coat_, (.42, .3), .8, '#c89a78')
    for s in (-1, 1):
        out.append(blob(art, 64 + s * 32, 52, 7, 3, '#e0b090', .5, s * 10))
    # the big overhanging nose, a little lighter, with its nostrils
    out.append(rtone(art, head, '#c89470', .5, (64, 100), 22, sy=.8))
    out += animal_eye(art, 49, 64, 5, 5.6) + animal_eye(art, 79, 64, 5, 5.6)
    for s in (-1, 1):
        out.append(path(sd(X([(67, 101), (76, 97), (81, 104), (73, 109)], s)), '#1e0e04'))
    out.append(path(band_d(64, 108, 9, 2, 40, 140), '#3a200e'))
    return out


# ---------------------------------------------------------------- cow and pig

def cow_face(art):
    white = WHITE_FUR
    black = mat('#2e2a2a', hi='#6a6262')
    pinkm = mat('#f59aa8', hi='#ffdce2')
    horn = mat('#efe2c4', hi='#ffffff')
    out = []
    for s in (-1, 1):
        out += solid(art, X([(78, 31), (87, 20), (94, 9), (99, 4), (102, 11), (98, 26), (89, 37)], s), horn, (.4, .3), .85,
                     glass=False)
    # the ears: two black solids of their own behind the head (the first: the ears were part of the white head, under
    # black patches - when the head turned the patches slid and a white-grey ear showed beside them, rejected 2026-12-10)
    for s in (-1, 1):
        out += solid(art, X([(90, 38), (104, 36), (120, 40), (122, 50), (110, 56), (94, 58)], s), black, (.4, .3), .85, hl=.3)
    head = [(64, 26), (82, 28), (92, 36), (97, 46), (96, 58), (94, 72), (100, 88), (98, 106), (84, 116), (64, 119),
            (44, 116), (30, 106), (28, 88), (34, 72), (32, 58), (31, 46), (36, 36), (46, 28)]
    out += solid(art, head, white, (.42, .3), .8, '#eef2ff')
    # the black patches: one over an eye, one on the other side of the forehead
    out.append(path(sd([(80, 30), (91, 35), (96, 46), (95, 57), (93, 70), (82, 72), (74, 62), (74, 46)]),
                    art.ball(black, .4, .3, .85)))
    out.append(path(sd([(44, 28), (54, 28), (56, 38), (48, 46), (38, 42), (36, 34)]), art.ball(black, .4, .3, .85)))
    muzzle = [(64, 76), (90, 78), (103, 92), (99, 109), (82, 118), (64, 119), (46, 118), (29, 109), (25, 92), (38, 78)]
    out += solid(art, muzzle, pinkm, (.42, .25), .85, '#ffd8e0', hl=.35)
    for s in (-1, 1):
        out.append(path(sd(X([(73, 92), (83, 88), (89, 97), (80, 102)], s)), '#8a3446'))
    out += animal_eye(art, 46, 60, 5.8, 6.6) + animal_eye(art, 82, 60, 5.8, 6.6)
    return out


def _snout(art, cx, cy, rx, ry, m):
    out = [blob(art, cx + 2, cy + 4, rx * 1.15, ry * 1.25, m['deep'], .45)]
    out.append(ellipse(cx, cy, rx, ry, art.ball(m, .42, .3, .8)))
    out.append(ellipse(cx, cy - ry * .15, rx * .78, ry * .62, art.rad([(0, lighter(m['light'], .3), .7), (1, m['base'], 0)])))
    for s in (-1, 1):
        nx = cx + s * rx * .36
        out.append(ellipse(nx, cy + ry * .05, rx * .15, ry * .3, art.rad([(0, '#5a1428'), (.7, '#8a2a40'), (1, m['shade'])],
                                                                          .5, .4, .6), rot=s * -12))
    return out


def pig_face(art):
    pink = mat('#f7a8b8', hi='#ffe2e8')
    out = []
    head = [(64, 26), (80, 27), (90, 16), (104, 8), (110, 14), (110, 30), (106, 42), (114, 62), (112, 86), (98, 104),
            (64, 114), (30, 104), (16, 86), (14, 62), (22, 42), (18, 30), (18, 14), (24, 8), (38, 16), (48, 27)]
    out += solid(art, head, pink, (.42, .3), .8, '#ffd0dc')
    for s in (-1, 1):
        # the ears fold forward: their tips a tone deeper, a soft shadow under the fold
        out.append(tone(art, X([(86, 28), (94, 18), (104, 12), (108, 18), (106, 32), (98, 40)], s),
                        [(0, pink['shade'], .9), (1, pink['shade'], 0)], X([(106, 12)], s)[0], X([(94, 36)], s)[0]))
        out.append(blob(art, 64 + s * 34, 42, 10, 3, pink['deep'], .35, s * -25))
        out.append(blob(art, 64 + s * 34, 84, 9, 5, '#ff7a8a', .3))
    out += animal_eye(art, 44, 58, 4.8, 5.6) + animal_eye(art, 84, 58, 4.8, 5.6)
    out += _snout(art, 64, 80, 25, 18, mat('#f27c98', hi='#ffd2dc'))
    out.append(path(band_d(64, 99, 8, 2.2, 40, 140), '#a0405a'))
    return out


def pig_nose(art):
    m = mat('#f58aa2', hi='#ffd6e0')
    out = [shadow(art, 64, 108, 42, 6, .2)]
    # the snout seen from the front: a thick disc, its rim showing below
    out.append(ellipse(64, 70, 50, 38, art.ball(dict(m, base='#dc6884', shade='#b8486a'), .42, .25, .8)))
    out.append(ellipse(64, 63, 47, 33, art.ball(m, .42, .3, .8)))
    out.append(ellipse(56, 52, 30, 14, art.fade('#ffffff', .4)))
    for s in (-1, 1):
        nx = 64 + s * 17
        out.append(ellipse(nx + 1, 66, 9.5, 15, art.fade('#ffffff', .35), rot=s * -10))
        out.append(ellipse(nx, 64, 9, 15, art.rad([(0, '#360614'), (.6, '#6a1a30'), (1, '#b84868')], .5, .35, .6),
                           rot=s * -10))
    return out


# ---------------------------------------------------------------- frog and dragon

def frog_face(art):
    green = mat('#5cb83a', hi='#c4ec8a')
    out = []
    head = [(64, 40), (78, 38), (84, 22), (96, 14), (110, 18), (116, 32), (114, 44), (122, 62), (118, 86), (100, 104),
            (64, 112), (28, 104), (10, 86), (6, 62), (14, 44), (12, 32), (18, 18), (32, 14), (44, 22), (50, 38)]
    out += solid(art, head, green, (.42, .3), .82, '#c8f09a', hl=.45, dots=1)
    out.append(path(sd([(64, 84), (96, 80), (112, 88), (100, 104), (64, 112), (28, 104), (16, 88), (32, 80)]),
                    art.lin([(0, '#e6f5b8', 0), (.4, '#e6f5b8', .9), (1, '#cfe598')])))
    for s in (-1, 1):
        cx = 64 + s * 33
        # the eye bulges out of the green dome: a golden iris with a wide horizontal pupil, the lid crease above
        out.append(circle(cx, 32, 12.5, art.fade('#1e4a10', .45)))
        out.append(circle(cx, 31.5, 10.8, art.rad([(0, '#ffe27a'), (.6, '#d4a020'), (1, '#6a4a08')], .45, .6, .6)))
        out.append(ellipse(cx, 32, 8, 4.8, '#140c04'))
        out.append(path(band_d(cx, 33, 11.8, 2.4, 205, 335), '#3a8a22', .9))
        out += [glint(cx - 4, 27.5, 3), glint(cx + 4, 35.5, 1.2, .7)]
        out.append(blob(art, 64 + s * 9, 64, 2.2, 1.6, '#2a5a14', .8))
        out.append(blob(art, 64 + s * 30, 74, 9, 5, '#ff8a8a', .3))
    out.append(path(sd([(20, 70), (42, 82), (64, 85), (86, 82), (108, 70), (86, 88), (64, 91), (42, 88)], k=.8),
                    '#25580f'))
    return out


def dragon_face(art):
    """Chinese dragon head from the front: a red-orange spiky mane round it, swept-back golden horns, green spiky
    cheek frills, a long green snout with flared nostrils on top, two white fangs from the upper lip, golden slit
    eyes under heavy brows, long golden whiskers."""
    scale = mat('#3cae4a', hi='#b8ec8a')
    horn = mat('#f2d58a', hi='#fff6d8')
    out = []
    # the mane: a ring of flame-like spikes behind the head, red at the root, orange-yellow at the tips
    pts = []
    n = 13
    for i in range(2 * n + 1):
        t = i / (2 * n)
        a = 155 + 230 * t
        r = (58 if i % 2 == 0 else 42) if 0 < i < 2 * n else 34
        pts.append(polar(64, 64, r, a))
    pts = [(x, max(y, 6)) for x, y in pts]
    pts += [(96, 96), (64, 100), (32, 96)]
    out.append(path(poly_d(r1(rounded_pts(pts, 2.5))), art.rad([(0, '#a8141e'), (.55, '#d8301e'), (.8, '#f2621e'),
                                                                 (1, '#ffb42a')], 64, 64, 60, user=True)))
    # the horns, swept back and up, tips inside the tile
    for s in (-1, 1):
        out += solid(art, X([(74, 30), (82, 18), (90, 9), (99, 4), (97, 12), (91, 22), (86, 34)], s), horn, (.4, .3),
                     .85, glass=False)
    # the green spiky cheek frills
    for s in (-1, 1):
        fr = X([(98, 48), (118, 42), (110, 54), (122, 60), (110, 66), (118, 78), (100, 76)], s)
        out.append(path(sd(fr, .6), art.lin([(0, '#1e7a34'), (1, '#4cbc54')], X([(120, 60)], s)[0][0], 60,
                                            X([(100, 60)], s)[0][0], 60, user=True)))
    head = [(64, 24), (84, 26), (100, 36), (106, 52), (103, 68), (94, 80), (91, 94), (88, 108), (80, 117), (64, 121),
            (48, 117), (40, 108), (37, 94), (34, 80), (25, 68), (22, 52), (28, 36), (44, 26)]
    out += solid(art, head, scale, (.42, .3), .8, '#b8f09a', hl=.4)
    # the long snout: a paler front plate, a bridge running up between the eyes
    snout = [(64, 62), (74, 66), (84, 76), (87, 92), (84, 108), (76, 116), (64, 118), (52, 116), (44, 108), (41, 92),
             (44, 76), (54, 66)]
    out.append(path(sd(snout), art.rad([(0, '#d8f4a0'), (.6, '#a6dc6c'), (1, '#6cbc4a', .9)], .45, .35, .7)))
    out.append(rtone(art, snout, '#1e6a2a', .3, (64, 112), 18, sy=.5))
    for s in (-1, 1):
        out.append(path(sd(X([(67, 50), (80, 43), (96, 45), (101, 52), (88, 51), (73, 56)], s)), '#1e7a30'))   # brows
        out.append(path(sd(X([(66, 82), (73, 76), (79, 80), (76, 86), (70, 86)], s)), '#2e7a26', .5))  # nostril mound
        out.append(path(sd(X([(68, 82.5), (73, 79), (76, 82), (72, 84.5)], s)), '#1a2c08'))          # flared nostril
    out += animal_eye(art, 45, 60, 6.5, 7, '#e8a010', slit=True, iris_light='#ffe85a')
    out += animal_eye(art, 83, 60, 6.5, 7, '#e8a010', slit=True, iris_light='#ffe85a')
    # the mouth line across the snout and two white fangs hanging from the upper lip
    out.append(path(sd([(44, 98), (54, 102), (64, 103), (74, 102), (84, 98), (74, 104.5), (64, 105.5), (54, 104.5)],
                       .8), '#1a3a10'))
    for s in (-1, 1):
        out.append(path(sd(X([(70, 102.5), (77, 101), (74.5, 112)], s), .5), art.lin([(0, '#ffffff'), (1, '#d8d2c4')])))
    for s in (-1, 1):
        out.append(strip(art, X([(86, 94), (100, 98), (112, 108), (116, 120)], s), 3.2, 1.2, '#f2c030'))
    return out


DRAW = {
    '1f435': monkey_face,
    '1f43a': wolf_face,
    '1f99d': raccoon_face,
    '1f981': lion_face,
    '1f42f': tiger_face,
    '1f43b': bear_face,
    '1f43b-200d-2744': polar_bear,
    '1f428': koala,
    '1f43c': panda,
    '1f42d': mouse_face,
    '1f439': hamster,
    '1f430': rabbit_face,
    '1f434': horse_face,
    '1facf': donkey_face,
    '1face': moose,
    '1f42e': cow_face,
    '1f437': pig_face,
    '1f43d': pig_nose,
    '1f438': frog_face,
    '1f432': dragon_face,
}
