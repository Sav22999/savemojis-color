"""SavEmojis Color 3D — smileys: face-costume (💩 🤡 👹 👺 👻 👽 👾 🤖)."""

from sets3d._smileys_kit import *  # noqa: F401,F403

POO = dict(hi='#d9a878', light='#b07a48', base='#8a5530', shade='#6c3e1e', deep='#4a2810', bounce='#5e3618')
POO_PTS = [(64, 118), (30, 118), (12, 114), (6, 104), (11, 94), (22, 89), (17, 80), (21, 70), (33, 64), (30, 56),
           (36, 47), (48, 42), (54, 34), (60, 24), (62, 14), (66, 7), (73, 8), (76, 18), (72, 30), (80, 38), (92, 44),
           (98, 54), (96, 63), (107, 69), (111, 80), (106, 89), (117, 94), (122, 104), (116, 114), (98, 118)]


def poo(art):
    """💩 pile of poo: a glossy brown swirl of three coils ending in a curled tip, with a cheerful face."""
    pts = smooth_pts(POO_PTS, 6)
    out = [contact_shadow(art, 64, 119, 54, 4, .25),
           path(smooth_d(POO_PTS), art.ball(POO, .42, .3, .8))]
    for y, x0, x1, bend in ((89, 22, 106, 5), (64, 33, 96, 4), (42, 48, 80, 3)):
        out += crease(art, [(x0, y), ((x0 + x1) / 2, y + bend), (x1, y)], 5, POO['deep'], .7)
        out += crease(art, [(x0 + 6, y - 6), ((x0 + x1) / 2, y - 6 + bend * .6), (x1 - 6, y - 6)], 4, POO['hi'], .35, soft=False)
    out.append(glass(art, pts, '#e0a070', hl=.55, dots=1))
    out += [eye_real(art, 46, 74, 10, 12, look=(.5, 0)), eye_real(art, 82, 74, 10, 12, look=(-.5, 0))]
    mp = smile_pts(40, 88, 90, 91, 110)
    out += mouth_hole(art, mp, rim=False) + teeth_band(art, mp, 84, 96) + tongue_in(art, mp, 65, 110, 13, 6)
    return out


def clown(art):
    """🤡 clown face: white face paint, a shiny red ball nose, a big red painted smile, blue diamonds over the eyes,
    tufts of bright orange hair on both sides."""
    paint = dict(hi='#ffffff', light='#ffffff', base='#f7f4f0', shade='#e2dcd4', deep='#c9c0b4', bounce='#d8d0c4')
    hair = dict(hi='#ffc28a', light='#ff9a4a', base='#f2702a', shade='#d2521a', deep='#a03810', bounce='#c84a18')
    out = []
    for d in (-1, 1):   # (the first hair: puff(..., gloss=False), one softly shaded shape, read flat)
        out += mark('puff', clown_hair(art, 64 + d * 43, 50, 16, 29, 6, .2, .4 if d < 0 else 1.2, hair))
    out += face(art, paint, '#ffffff', r=54)
    for x in (44, 84):
        out.append(path(poly_d([(x, 28), (x + 11, 50), (x, 72), (x - 11, 50)]), art.lin([(0, '#7ab8ff'), (1, '#1a5ad0')])))
    out += [eye_real(art, 44, 50, 7.4, 9.6), eye_real(art, 84, 50, 7.4, 9.6),
            brow(art, 35, 34, 53, 30, 4, -3), brow(art, 75, 30, 93, 34, 4, -3)]
    lips = smile_pts(32, 96, 78, 84, 108)
    out += [path(poly_d([(64 + (x - 64) * 1.12, 93 + (y - 93) * 1.25) for x, y in lips]), art.lin([(0, '#ff5a5a'), (1, '#c81e2e')]))]
    mp = smile_pts(38, 90, 82, 86, 102)
    out += mouth_hole(art, mp, rim=False) + teeth_band(art, mp, 80, 89) + tongue_in(art, mp, 64, 102, 10, 5)
    out += mark('nose', [circle(66, 76, 16.5, '#8a1020', .3), circle(64, 72, 16, art.ball(RED, .38, .3, .75)),
                         glass(art, circle_pts(64, 72, 16), '#ff9a9a', element=lambda f: circle(64, 72, 16, f), hl=.6)])
    return out


def clown_hair(art, cx, cy, rx, ry, bumps, depth, phase, m):
    """A tuft of a clown's curly hair as ONE solid (the puff outline) with volume: lit from the upper left and dark
    away from it, each curl rounded by a soft highlight on top and a soft shade under it, and a glossy finish."""
    pts = smooth_pts(puff_pts(cx, cy, rx, ry, bumps, depth, phase, n=6), 3)
    out = [path(poly_d(pts), art.rad([(0, m['hi']), (.3, m['light']), (.62, m['base']), (.86, m['shade']), (1, m['deep'])],
                                     .34, .26, .82))]
    for k in range(bumps):
        t = (math.pi / 2 + k * math.pi - phase) * 2 / bumps            # the middle of a curl
        c, s = math.cos(t), math.sin(t)
        # each curl: a soft shade under it (where it turns away) and a soft highlight on its top-left
        out.append(ellipse(cx + rx * .74 * c + .8, cy + ry * .8 * s + 1.4, rx * .3, ry * .15, art.fade(m['deep'], .3)))
        out.append(ellipse(cx + rx * .8 * c - 1.2, cy + ry * .82 * s - 1.6, rx * .24, ry * .12, art.fade('#ffe2c4', .6)))
    out.append(glass(art, pts, '#ffd0a0', hl=.4, dots=0, edge=.35))
    return out


def ogre(art):
    """👹 ogre: a red oni demon mask: two cream horns, thick dark brows in a scowl, fierce yellow eyes, a wide mouth
    with tusks pointing up."""
    bone = dict(hi='#fff4d6', light='#efd8a0', base='#d6b878', shade='#ae8c52', deep='#74542a', bounce='#9a7a48')
    out = []
    for d in (-1, 1):                     # big ivory horns, darker than paper-white so they read on white
        pts = [(64 + d * 14, 30), (64 + d * 24, 14), (64 + d * 36, 4), (64 + d * 44, 4.6), (64 + d * 47, 18), (64 + d * 42, 34)]
        out += [path(smooth_d(pts), art.ball(bone, .35, .25, .9)),
                path(smooth_d([(64 + d * 30, 12), (64 + d * 37, 6), (64 + d * 42, 8), (64 + d * 38, 14)]), art.fade(WHITE, .5))]
    out += face(art, RED_SKIN, '#ff9a70', cy=68, r=56)
    for x in (44, 84):
        out += [ellipse(x, 56, 10, 9, '#3a0a04', .4), ellipse(x, 55, 9, 8, art.rad([(0, '#fff6a0'), (.6, '#ffd23a'), (1, '#e09a10')])),
                circle(x, 55.5, 4.2, '#1a0a04'), glint(x - 3, 52, 1.8)]
    out += [brow(art, 26, 38, 56, 50, 7.4, 1), brow(art, 72, 50, 102, 38, 7.4, 1)]
    out += nose_bump(art, 64, 72, 8, .5)
    mp = smooth_pts([(30, 86), (64, 82), (98, 86), (94, 104), (64, 110), (34, 104)], 6)
    out += mouth_hole(art, mp)
    out += teeth_band(art, mp, 78, 90, True, (46, 56, 64, 72, 82), .3)
    for x, s in ((40, 1), (88, -1)):
        out.append(path(smooth_d([(x - 7.5, 110), (x + 7.5, 110), (x + 3 * s, 80), (x - 1.5 * s, 79)], k=.5), art.lin([(0, '#fffaf0'), (1, '#d8c8a8')])))
    return out


def goblin(art):
    """👺 goblin: a red tengu mask: a very long red nose jutting out, bushy white brows in a fierce frown, golden
    eyes, a black moustache."""
    out = [face(art, RED_SKIN, '#ff9a70')]
    for x in (42, 86):
        out += [ellipse(x, 54, 10, 8, '#3a0a04', .4), ellipse(x, 53, 9, 7, art.rad([(0, '#fff6a0'), (.6, '#ffc83a'), (1, '#d08a10')])),
                circle(x + (2 if x < 64 else -2), 53.5, 3.8, '#1a0a04'), glint(x - 2, 51, 1.6)]
    for d in (-1, 1):
        b = [(64 - d * 6, 46), (64 - d * 22, 32), (64 - d * 40, 30), (64 - d * 50, 36), (64 - d * 36, 38), (64 - d * 20, 44)]
        out.append(path(smooth_d(b), art.lin([(0, '#ffffff'), (1, '#d8d8d8')])))
    st = [(64, 86), (76, 82), (92, 86), (100, 96), (88, 92), (74, 92), (64, 94), (54, 92), (40, 92), (28, 96), (36, 86), (52, 82)]
    out.append(path(smooth_d(st), art.lin([(0, '#3a3a3a'), (1, '#101010')])))
    # the long nose grows out of the face between the eyes: its root is the face's own red (a soft blend, a shade
    # where it leaves the face), turning lighter and glossier toward the tip; a soft cast shadow on the cheek
    nose = [(54, 54), (64, 50), (76, 56), (96, 68), (113, 80), (120, 88), (116, 95), (104, 92), (84, 84), (64, 78),
            (52, 70), (50, 61)]
    m = soft(RED_SKIN, .25)
    out += [ellipse(90, 92, 20, 6, art.fade('#7a1206', .5), rot=28), ellipse(70, 84, 16, 6, art.fade('#7a1206', .35), rot=20)]
    out += mark('nose', [
            path(smooth_d(nose), art.lin([(0, m['light']), (.5, m['base']), (1, m['deep'])], 0, 0, .35, 1)),
            path(smooth_d(nose), art.lin([(0, RED_SKIN['base'], .95), (.22, RED_SKIN['base'], 0)], 50, 60, 120, 92, user=True)),
            ellipse(57, 64, 7, 10, art.fade('#9a1a0a', .35)),
            ellipse(113, 85, 4.4, 2.6, art.fade(WHITE, .7), rot=34), ellipse(88, 70, 15, 2.4, art.fade(WHITE, .5), rot=30)], x=56, y=60)
    return out


GHOST = [(64, 8), (88, 12), (104, 30), (108, 56), (110, 78), (116, 92), (122, 104), (112, 108), (104, 116), (94, 110),
         (84, 120), (74, 112), (62, 122), (52, 112), (40, 120), (32, 108), (22, 110), (22, 96), (20, 80), (14, 70), (4, 62),
         (6, 54), (18, 54), (22, 34), (38, 14)]


def ghost(art):
    """👻 ghost: a playful white sheet ghost floating, one arm raised, its hem in soft ripples, a mischievous face
    with the tongue out."""
    m = dict(hi='#ffffff', light='#ffffff', base='#f2f5fb', shade='#d0d9ea', deep='#a8b4cc', bounce='#c4cee2')
    pts = smooth_pts(GHOST, 6)
    out = [path(smooth_d(GHOST), art.ball(m, .4, .28, .82)),
           ellipse(56, 104, 30, 10, art.fade('#9aa8c4', .25)),
           glass(art, pts, '#ffffff', hl=.5, dots=0, edge=.3)]
    for x, y, r in ((46, 48, 9.6), (79, 46, 10.6)):
        out += mark('eye', [ellipse(x, y, r, r * 1.3, art.rad([(0, '#3a3a4a'), (1, '#0e0e16')], .45, .6, .6)),
                            glint(x - r * .3, y - r * .5, r * .32)], cx=x, cy=y)
    mp = ellipse_pts(63, 78, 13, 11, 32)
    out += mouth_hole(art, mp, rim=False)
    out += tongue_out(art, 65, 83, 10, 19, 10)
    return out


def alien(art):
    """👽 alien: the classic grey visitor: a big smooth domed head tapering to a small chin, huge black slanted
    eyes, a tiny mouth."""
    m = dict(hi='#eaf6e0', light='#c4e2b4', base='#9ccb8c', shade='#78ac6a', deep='#527e48', bounce='#6c9a60')
    head = [(64, 6), (92, 10), (112, 30), (116, 54), (108, 78), (92, 100), (76, 118), (64, 122), (52, 118), (36, 100),
            (20, 78), (12, 54), (16, 30), (36, 10)]
    pts = smooth_pts(head, 6)
    out = [path(smooth_d(head), art.ball(m, .42, .3, .8)), glass(art, pts, '#e8ffd8', hl=.6, dots=1)]
    for d in (-1, 1):
        e = [(64 + d * 6, 68), (64 + d * 12, 53), (64 + d * 28, 40), (64 + d * 44, 42), (64 + d * 45, 55), (64 + d * 32, 71),
             (64 + d * 15, 78)]
        out += mark('eye', [path(smooth_d([(x + .5, y + 2) for x, y in e]), m['deep'], .5),
                            path(smooth_d(e), art.rad([(0, '#3a4a4a'), (.6, '#141c1e'), (1, '#050808')], .45, .4, .7)),
                            ellipse(64 + d * 30, 52, 5, 2.6, WHITE, .75, d * -25), circle(64 + d * 22, 64, 1.6, WHITE, .5)])
    out += mark('mouth', ink(art, [(58, 100), (64, 101), (70, 100)], 3.6, .5, .25))
    return out


INVADER = ['..X.....X..', '...X...X...', '..XXXXXXX..', '.XX.XXX.XX.', 'XXXXXXXXXXX', 'X.XXXXXXX.X', 'X.X.....X.X',
           '...XX.XX...']


def invader(art):
    """👾 alien monster: the pixel space monster from old arcade games, built as a chunky purple block of glossy
    cubes (each row one piece), with a darker depth beneath."""
    cell, x0, y0 = 10.4, 64 - 5.5 * 10.4, 22
    grad = art.lin([(0, '#d8b0ff'), (.4, '#a46af0'), (1, '#6a32c8')], 0, y0, 0, y0 + 8 * cell, user=True)
    side = '#3e1a8a'
    runs = []
    for r, row in enumerate(INVADER):
        c = 0
        while c < len(row):
            if row[c] == 'X':
                c1 = c
                while c1 < len(row) and row[c1] == 'X':
                    c1 += 1
                runs.append((r, c, c1))
                c = c1
            else:
                c += 1
    out = [contact_shadow(art, 64, 116, 50, 4, .2)]
    for r, c0, c1 in runs:
        out.append(rect(x0 + c0 * cell + 2.4, y0 + r * cell + 3.6, (c1 - c0) * cell, cell, 2.2, side))
    for r, c0, c1 in runs:
        out.append(rect(x0 + c0 * cell, y0 + r * cell, (c1 - c0) * cell, cell + .4, 2.2, grad))
    for r, c0, c1 in runs:
        out.append(rect(x0 + c0 * cell + 1.6, y0 + r * cell + 1.2, (c1 - c0) * cell - 3.2, 2.2, 1.1, WHITE, .35))
    out.append(spec(art, x0 + 3 * cell, y0 + 2.5 * cell, 12, 4, -10, .5))
    return out


def robot(art):
    """🤖 robot: a friendly robot head in brushed silver: rounded box head, a dark glass visor with glowing cyan eyes
    and smile, ear bolts, an antenna with a red light."""
    metal = dict(hi='#ffffff', light='#eef1f5', base='#cfd5dd', shade='#a9b2bd', deep='#7c8693', bounce='#98a2ae')
    out = mark('antenna', [path(capsule_d((64, 10), (64, 24), 2.6), side_gradient(art, metal, (64, 10), (64, 24), 3)),
                           mark('light', [circle(64, 9, 6, art.ball(RED, .38, .3, .75)), glint(62, 7, 1.6)])], x=64, y=24)
    for d in (-1, 1):
        out.append(rect(64 + d * 56 - 6, 54, 12, 26, 5, art.lin([(0, metal['light']), (1, metal['deep'])], 0, 0, 1, 1)))
    out += [rect(12, 24, 104, 94, 30, metal['deep'], .4), rect(12, 20, 104, 94, 30, art.ball(metal, .4, .25, .9))]
    out.append(glass(art, rounded_pts([(12, 20), (116, 20), (116, 114), (12, 114)], 30), '#ffffff',
                     element=lambda f: rect(12, 20, 104, 94, 30, f), hl=.55, dots=1))
    out += [rect(22, 40, 84, 58, 20, '#5a6470', .5), rect(22, 38, 84, 58, 20, art.lin([(0, '#3a4656'), (.5, '#1a222c'), (1, '#0c1016')]))]
    cyan = art.lin([(0, '#c8fbff'), (1, '#38d8f0')])
    for x in (45, 83):
        out += mark('eye', [ellipse(x, 59, 14, 14, art.fade('#38e0ff', .45)), ellipse(x, 59, 8, 10, cyan)], cx=x, cy=59)
    out += [mark('mouth', [path(band_d(64, 70, 17, 5.6, 30, 150), cyan)])[0], ellipse(64, 86, 22, 7, art.fade('#38e0ff', .3))]
    out.append(path(poly_d(clip([(24, 38), (60, 38), (40, 96), (24, 96)], rounded_pts([(22, 38), (106, 38), (106, 96), (22, 96)], 20))), WHITE, .08))
    return out


DRAW = {
    '1f4a9': poo, '1f921': clown, '1f479': ogre, '1f47a': goblin, '1f47b': ghost, '1f47d': alien, '1f47e': invader,
    '1f916': robot,
}
