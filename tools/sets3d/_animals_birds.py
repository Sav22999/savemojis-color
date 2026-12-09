"""SavEmojis Color 3D (style B) — the birds (🐧 is the approved sample, in _animals3d). Each bird is drawn from the
real species: body, head and tail are ONE silhouette with one volume and the glass coat; the wing is a soft tone area
flowing out of the body; beaks and legs are their own material (the visible joint of a bird's leg is the ankle, bending
backwards; three toes forward and one back, webbed feet on water birds)."""

import math

from sets3d._animals_k import *  # noqa: F401,F403

LEG = mat('#e8a24a', hi='#ffd89a')            # orange-yellow legs and feet
BEAK_Y = mat('#ffb21e', hi='#ffe49a')


def patch(art, pts, color, c, r, hold=.6, op=1.0, sx=1.0, sy=1.0, rot=0):
    """A clean colour area inside the silhouette `pts`: full colour up to `hold` of the radius, then a soft edge (a
    breast, a bib, a mask), never a muddy wash."""
    t = None
    if sx != 1 or sy != 1 or rot:
        t = (f'translate({num(c[0])} {num(c[1])}) rotate({num(rot)}) scale({num(sx)} {num(sy)}) '
             f'translate({num(-c[0])} {num(-c[1])})')
    return path(sd(pts), art.rad([(0, color, op), (hold, color, op), (1, color, 0)], c[0], c[1], r, user=True, transform=t))


def beak(art, pts, m=BEAK_Y, lc=(.4, .3)):
    """A beak: its own glossy horn material, a soft light along the top ridge."""
    return [path(sd(pts, .8), art.ball(m, lc[0], lc[1], .85))]


def leg(art, top, ankle, foot, w=3.2, m=LEG, toes=((-11, 1), (-8, 2.5)), back=(6, .5)):
    """A bird leg seen from the side: the feathered 'thigh' is in the body; from `top` the shin goes to the ankle
    (the joint that bends backwards), the bare tarsus down to the foot, three toes forward (two visible) and one back.
    toes/back are offsets from the foot point."""
    fill = art.lin([(0, m['light']), (.5, m['base']), (1, m['shade'])], 0, 0, 1, 0)
    out = [strip(art, [top, ankle, foot], w, w * .8, fill)]
    fx, fy = foot
    for dx, dy in toes:
        out.append(strip(art, [(fx + 1, fy - .5), (fx + dx * .5, fy + dy * .6), (fx + dx, fy + dy)], w * .8, w * .45, fill))
    if back:
        out.append(strip(art, [(fx, fy - .5), (fx + back[0], fy + back[1])], w * .7, w * .4, fill))
    return out


def web_foot(art, ankle, foot, w=3.6, m=LEG, size=12, dir_=-1):
    """A leg ending in a webbed foot (ducks, geese, swans, flamingos): the three toes joined by the web, seen from the
    side as a flat fan on the ground."""
    fill = art.lin([(0, m['light']), (.5, m['base']), (1, m['shade'])], 0, 0, 1, 0)
    fx, fy = foot
    out = [strip(art, [ankle, foot], w, w * .85, fill)]
    fan = [(fx + 2, fy - 2), (fx + dir_ * size * .5, fy - .5), (fx + dir_ * size, fy + 1.5), (fx + dir_ * size * .7, fy + 3.2),
           (fx + dir_ * size * .35, fy + 2.6), (fx, fy + 3.2), (fx - dir_ * 3, fy + 1.5)]
    out.append(path(sd(fan, .8), art.ball(m, .4, .3, .8)))
    return out


# ---------------------------------------------------------------- songbirds

def bird(art):
    """🐦 an eastern bluebird perched: blue upperparts, rusty orange breast, white belly; a short thin beak."""
    blue = mat('#2a74e2', hi='#9cccff')
    out = [shadow(art, 70, 118, 30, 4)]
    out += leg(art, (62, 96), (63, 104), (60, 115), 3, mat('#5a4a46', hi='#9a8a86'), back=(7, .5))
    out += leg(art, (74, 96), (76, 104), (73, 115), 3, mat('#6a5a56', hi='#a89894'), back=(7, .5))
    body = [(30, 27), (44, 21), (57, 26), (66, 38), (84, 46), (100, 56), (112, 68), (124, 82), (123, 92), (106, 89),
            (92, 92), (76, 100), (58, 100), (42, 92), (31, 79), (25, 63), (23, 51), (22, 38)]
    out += solid(art, body, blue, (.34, .26), .85, '#b8e0ff')
    # rusty breast fading into the white belly
    out.append(patch(art, body, '#ee6e22', (20, 84), 42, .6))
    out.append(patch(art, body, '#fbf6ee', (64, 102), 18, .4, sx=1.6, sy=.7))
    # the folded wing: a darker blue area flowing from the shoulder to the tail, a soft shade under its edge
    wing = [(54, 48), (70, 46), (90, 52), (106, 64), (118, 80), (104, 82), (86, 80), (68, 72), (56, 62)]
    out.append(blob(art, 86, 80, 26, 6, '#1a3a6a', .3, 18))
    out.append(path(sd(wing), art.lin([(0, '#4a98f2', .2), (.35, '#1e62d0', .95), (1, '#1444a8')], 0, 0, 1, .6)))
    out.append(path(sd([(80, 62), (100, 70), (116, 80), (98, 76)]), '#163e80', .55))
    out += beak(art, [(23, 38), (8, 44.5), (23, 49)], mat('#3a3436', hi='#8a8486'))
    out += dot_eye(art, 36, 40, 3.8)
    return out


def black_bird(art):
    """🐦‍⬛ a male common blackbird: glossy blue-black all over, the orange-yellow beak and eye-ring, a longer tail."""
    black = mat('#22242c', hi='#6c7488')
    out = [shadow(art, 66, 118, 28, 4)]
    out += leg(art, (58, 94), (59, 103), (56, 115), 3, mat('#3a3030', hi='#7a6a66'), back=(7, .5))
    out += leg(art, (70, 94), (72, 103), (69, 115), 3, mat('#4a3e3c', hi='#8a7a76'), back=(7, .5))
    body = [(28, 30), (41, 23), (54, 27), (63, 38), (80, 44), (96, 52), (108, 62), (124, 80), (125, 88), (116, 88),
            (100, 82), (86, 88), (70, 96), (54, 96), (40, 88), (30, 76), (24, 61), (22, 50), (21, 40)]
    out += solid(art, body, black, (.34, .26), .85, '#7a88b0', hl=.5)
    wing = [(52, 46), (68, 44), (86, 50), (100, 60), (112, 72), (98, 74), (82, 74), (64, 68), (54, 60)]
    out.append(blob(art, 82, 74, 24, 5, '#000000', .35, 15))
    out.append(path(sd(wing), art.lin([(0, '#3a3e4c', .1), (.4, '#2a2d38', .9), (1, '#14151c')], 0, 0, 1, .6)))
    out.append(path(sd([(78, 58), (96, 64), (110, 72), (94, 70)]), '#5a6278', .35))
    out += beak(art, [(23, 35), (4, 42.5), (23, 49)], mat('#ff9a0e', hi='#ffe07a'))
    out.append(circle(35, 38, 6, '#ffaa1a'))
    out += dot_eye(art, 35, 38, 3.6)
    return out


# ---------------------------------------------------------------- poultry

RED_SKIN = mat('#f01e2c', hi='#ff9090')


def comb(art, pts):
    """A fleshy red comb or wattle: matte-soft, its own colour."""
    return solid(art, pts, RED_SKIN, (.4, .3), .85, '#ff8a8a', hl=.3)


def chicken(art):
    """🐔 a brown hen standing: plump round body, small head with a small red comb and wattle, a short upturned tail."""
    brown = mat('#bf6e30', hi='#f2b278')
    out = [shadow(art, 70, 118, 34, 4.5)]
    out += leg(art, (64, 94), (66, 104), (62, 115), 3.6, LEG, back=(7, .5))
    out += leg(art, (78, 94), (81, 104), (78, 115), 3.6, mat('#d8902e', hi='#f8d088'), back=(7, .5))
    body = [(28, 24), (39, 19), (48, 25), (52, 36), (59, 48), (76, 50), (92, 44), (98, 28), (106, 18), (114, 22), (118, 38),
            (116, 58), (108, 78), (92, 94), (70, 99), (50, 92), (38, 78), (32, 62), (29, 50), (22, 42), (22, 31)]
    out += solid(art, body, brown, (.36, .3), .85, '#ffc890')
    # golden neck hackles, the darker tail, the wing
    out.append(rtone(art, body, '#f2b04e', .7, (40, 42), 22, mid=.6, sy=1.2))
    out.append(rtone(art, body, '#5a2408', .75, (112, 26), 24, mid=.55))
    wing = [(56, 60), (72, 56), (90, 60), (104, 70), (100, 82), (84, 86), (66, 80)]
    out.append(blob(art, 84, 84, 22, 6, '#5a2408', .3, 10))
    out.append(path(sd(wing), art.lin([(0, '#d88a48', .2), (.4, '#a85a24', .9), (1, '#7a3a12')], 0, 0, 1, .7)))
    out.append(path(sd([(76, 70), (92, 72), (102, 78), (88, 78)]), '#6a2e0c', .45))
    out += comb(art, [(24, 25), (23, 15), (28, 16), (30, 8), (35, 13), (40, 7), (44, 14), (49, 13), (48, 22), (40, 23)])
    out += comb(art, [(23, 42), (31, 41), (32, 50), (28, 57), (23, 54), (22, 47)])
    out.append(blob(art, 32, 36, 6, 5, '#e8403a', .5))
    out += beak(art, [(23, 33), (13, 38), (23, 42)])
    out += dot_eye(art, 32, 33, 3.4)
    return out


def rooster(art):
    """🐓 a rooster crowing-proud: upright, a big red comb and long wattles, golden hackles over the shoulders, a deep
    red-brown body and the arching green-black sickle feathers of the tail; spurs on the legs."""
    body_m = mat('#a8341e', hi='#f08a5a')
    tail_m = mat('#1e3a34', hi='#5a8a7a')
    out = [shadow(art, 62, 120, 32, 4.5)]
    # the sickle feathers behind: long arching tapered plumes
    for pts, w in (([(82, 58), (96, 20), (116, 8), (127, 30), (125, 66)], 12), ([(86, 62), (104, 36), (119, 44), (121, 80)], 9),
                   ([(88, 66), (102, 54), (110, 66), (108, 88)], 7)):
        out.append(strip(art, pts, w, 2, art.lin([(0, '#2e6a5a'), (.5, '#1a3a34'), (1, '#0a1614')], 0, 0, 1, 1)))
    out += leg(art, (56, 96), (58, 107), (54, 117), 3.8, LEG, back=(7, .5))
    out += leg(art, (70, 96), (73, 107), (70, 117), 3.8, mat('#d8902e', hi='#f8d088'), back=(7, .5))
    out += [strip(art, [(58.5, 108), (63, 106)], 2, .8, '#c88a3a'), strip(art, [(73.5, 108), (78, 106)], 2, .8, '#b87a2a')]
    body = [(26, 20), (36, 14), (46, 18), (50, 28), (54, 44), (66, 52), (82, 52), (94, 44), (102, 34), (112, 40), (112, 56),
            (106, 76), (94, 92), (74, 100), (54, 96), (40, 84), (34, 68), (30, 52), (26, 40), (18, 34), (19, 25)]
    out += solid(art, body, body_m, (.36, .3), .85, '#ff9a70')
    # golden-orange hackles from the nape over the shoulders, a dark green-black breast
    out.append(tone(art, body, [(0, '#24302c', 0), (.42, '#24302c', 0), (.56, '#24302c', .92), (1, '#1a2420', .95)],
                    (72, 66), (40, 92)))                                    # the green-black breast
    hackle = [(40, 18), (50, 26), (56, 42), (64, 52), (70, 62), (60, 66), (52, 62), (44, 54), (38, 42)]
    out.append(path(sd(hackle), art.lin([(0, '#ffd27a'), (.6, '#f09a2a'), (1, '#c8601a', .6)], 0, 0, .3, 1)))
    wing = [(64, 62), (80, 58), (96, 62), (104, 72), (98, 84), (82, 86), (68, 78)]
    out.append(blob(art, 86, 84, 20, 5, '#3a0a04', .35, 8))
    out.append(path(sd(wing), art.lin([(0, '#c84a2a', .3), (.4, '#8e2614', .9), (1, '#5a160a')], 0, 0, 1, .7)))
    out.append(path(sd([(80, 76), (96, 78), (102, 80), (90, 82)]), '#1e3a34', .7))
    out += comb(art, [(21, 21), (16, 13), (22, 12), (22, 4), (29, 8), (34, 2), (39, 7), (45, 4), (47, 11), (53, 12), (50, 18),
                      (46, 21), (34, 19)])
    out += comb(art, [(20, 39), (29, 37), (32, 47), (30, 58), (24, 61), (20, 52)])
    out.append(blob(art, 30, 30, 7, 6, '#e8403a', .55))
    out += beak(art, [(20, 27), (9, 32), (20, 36)])
    out += dot_eye(art, 31, 28, 3.4)
    return out


def turkey(art):
    """🦃 a wild turkey tom displaying: the fanned tail behind (bronze, a dark band and buff tips), the dark bronze body
    in profile, the bare blue-and-red head with the snood and the wattle."""
    out = [shadow(art, 62, 120, 36, 4.5)]
    # the fan: one half-disc with the feather tips as soft scallops on its rim
    fan = []
    for i in range(13):
        a = 190 + i * 160 / 12
        fan += [polar(76, 74, 50, a - 5), polar(76, 74, 53, a), polar(76, 74, 50, a + 5)]
    fan += [(122, 80), (30, 80)]
    out += solid(art, fan, mat('#8a5226', hi='#d8a068'), (.45, .4), .9, '#f0c080', hl=.3)
    out.append(rtone(art, fan, '#f2dcb0', .95, (76, 74), 53, mid=.92))      # the buff tips
    out.append(path(sd(fan), art.rad([(0, '#2a1408', 0), (.78, '#2a1408', 0), (.83, '#2a1408', .95), (.9, '#2a1408', 0),
                                      (1, '#2a1408', 0)], 76, 74, 53, user=True)))
    for i in range(12):
        a = 197 + i * 160 / 12 - 6.5
        out.append(strip(art, [polar(76, 74, 18, a), polar(76, 74, 47, a)], 1.6, .6, '#3a1c08', .35))
    out += leg(art, (58, 100), (60, 108), (56, 117), 3.8, mat('#c8908a', hi='#f0c8c0'), back=(7, .5))
    out += leg(art, (72, 100), (75, 108), (72, 117), 3.8, mat('#b07a74', hi='#e0b0a8'), back=(7, .5))
    body = [(30, 30), (38, 26), (44, 32), (46, 46), (56, 58), (74, 56), (92, 60), (104, 74), (100, 90), (86, 102), (64, 104),
            (46, 96), (36, 82), (34, 66), (32, 52), (26, 44), (25, 35)]
    out += solid(art, body, mat('#4a3020', hi='#a07a58'), (.38, .3), .85, '#c8a070')
    out.append(path(sd([(60, 68), (80, 64), (96, 72), (98, 86), (84, 92), (68, 86)]),
                    art.lin([(0, '#8a6038', .2), (.5, '#5a3a20', .8), (1, '#3a2010')], 0, 0, 1, 1)))
    # the bare head: blue face, red throat wattle, the snood over the beak
    out.append(rtone(art, body, '#7ab4e8', .95, (34, 32), 10, mid=.7))
    out += comb(art, [(29, 40), (37, 42), (40, 54), (36, 66), (29, 64), (27, 52)])
    out += beak(art, [(27, 32), (18, 36), (27, 39)], mat('#e8d0a0', hi='#fff4dc'))
    out += comb(art, [(29, 28), (24, 31), (20, 40), (19, 51), (23, 50), (27, 39)])
    out += dot_eye(art, 34, 31, 2.8)
    return out


# ---------------------------------------------------------------- chicks

CHICK = mat('#ffc61a', hi='#fff29a')
CHICK['deep'] = '#e0900a'
ORANGE = mat('#ff8a0e', hi='#ffd07a')


def baby_chick(art):
    """🐤 a chick in profile, looking left: one round fluffy mass (the head grows out of the body with only a soft
    notch at the nape), a stubby wing, a tiny tail tuft, a short orange beak and orange legs."""
    out = [shadow(art, 70, 118, 32, 4.5)]
    out += leg(art, (62, 104), (63, 110), (60, 116), 3.4, ORANGE, back=(6, .5))
    out += leg(art, (76, 104), (78, 110), (75, 116), 3.4, mat('#f08a14', hi='#ffc870'), back=(6, .5))
    body = [(28, 20), (40, 13), (54, 16), (62, 28), (63, 40), (76, 42), (94, 50), (106, 60), (116, 58), (112, 68), (110, 84),
            (100, 100), (82, 108), (62, 108), (46, 100), (37, 86), (35, 70), (32, 56), (24, 48), (20, 36)]
    out += solid(art, body, CHICK, (.36, .28), .85, '#fff2a0')
    out.append(flat(art, [(38, 14), (40, 6), (44, 10), (47, 4), (48, 13), (44, 15)], CHICK['light']))
    wing = [(66, 62), (80, 58), (96, 64), (102, 76), (94, 86), (80, 84), (70, 74)]
    out.append(blob(art, 88, 84, 16, 5, '#c87a08', .3, 12))
    out.append(path(sd(wing), art.lin([(0, '#ffe478', .3), (.5, '#ffc420', .9), (1, '#f0a812')], 0, 0, 1, .8)))
    out += beak(art, [(23, 29), (7, 36), (23, 42)], ORANGE)
    out += dot_eye(art, 34, 31, 4)
    out.append(blob(art, 38, 44, 6, 4, '#ff8a6a', .35))
    return out


def front_chick(art):
    """🐥 a chick facing us: a round head on a round body (one fluffy silhouette with a soft waist), stubby wings out to
    the sides, the small orange beak, two dark eyes, orange feet."""
    out = [shadow(art, 64, 119, 36, 4.5)]
    for s in (-1, 1):
        fx = 64 + s * 16
        out += leg(art, (fx, 108), (fx, 112), (fx, 116), 3.6, ORANGE, toes=((-6, 2), (0, 3), (6, 2)), back=None)
    half = [(64, 12), (82, 15), (93, 28), (94, 44), (89, 56), (99, 61), (107, 70), (109, 82), (104, 86), (103, 98), (90, 109),
            (64, 114)]
    body = half + X(half[1:-1])[::-1]
    out += solid(art, body, CHICK, (.4, .3), .85, '#fff2a0')
    out.append(flat(art, [(60, 13), (60, 5), (64, 9), (68, 3), (69, 12), (65, 14)], CHICK['light']))
    for s in (-1, 1):
        out.append(blob(art, 64 + s * 36, 76, 7, 9, '#d08a08', .35, s * -20))
        out.append(blob(art, 64 + s * 17, 50, 6, 4, '#ff8a6a', .35))
    out.append(blob(art, 64, 60, 18, 4, '#d8900a', .25))
    out += dot_eye(art, 53, 36, 4.2) + dot_eye(art, 75, 36, 4.2)
    out += beak(art, [(55, 44), (64, 40), (73, 44), (64, 55)], ORANGE)
    return out


def hatching_chick(art):
    """🐣 a chick breaking out of its egg: the lower half of the shell with a jagged broken rim, the chick's head and
    wings out of it, the top of the shell still on its head."""
    shell = dict(WHITE_FUR, base='#f8f0e0', shade='#dccbb0', deep='#a8946e')
    out = [shadow(art, 64, 120, 38, 4.5)]
    chick = [(64, 30), (80, 32), (90, 44), (91, 57), (98, 52), (105, 47), (106, 57), (99, 70), (94, 84), (34, 84), (29, 70),
             (22, 57), (23, 47), (30, 52), (37, 57), (38, 44), (48, 32)]
    out += solid(art, chick, CHICK, (.4, .3), .85, '#fff2a0')
    out += dot_eye(art, 54, 52, 4) + dot_eye(art, 74, 52, 4)
    out += beak(art, [(56, 59), (64, 55), (72, 59), (64, 69)], ORANGE)
    for s in (-1, 1):
        out.append(blob(art, 64 + s * 18, 65, 5, 3.5, '#ff8a6a', .35))
    # the shell cap tilted on its head
    cap = [(40, 34), (46, 22), (58, 14), (72, 15), (84, 24), (88, 34), (82, 31), (76, 36), (70, 30), (63, 36), (56, 30),
           (50, 36), (45, 31)]
    out += solid(art, cap, shell, (.4, .3), .85, '#ffffff', hl=.4, k=.7)
    # the lower shell with its broken zigzag rim
    low = [(16, 74), (22, 63), (31, 76), (40, 62), (50, 77), (58, 63), (66, 78), (75, 62), (84, 77), (93, 63), (101, 76),
           (106, 63), (112, 74), (111, 92), (101, 110), (82, 120), (64, 122), (46, 120), (27, 110), (17, 92)]
    out.append(path(sd([(x, y - 3.5) for x, y in low[:13]] + [(108, 84), (20, 84)], .55), '#b86a08', .35))
    out += solid(art, low, shell, (.4, .25), .85, '#ffffff', hl=.4, k=.55)
    return out


# ---------------------------------------------------------------- dove and eagle

def dove(art):
    """🕊️ a white dove flying left (the dove of peace) with the olive sprig in its beak: both wings raised in a V, the
    near wing large in front, the far wing behind it a tone deeper, the primaries as a few soft feather tips, a fanned
    tail, a small round head with a dark eye and a small pinkish-grey beak; cool grey-blue shading (the underside, the
    far wing, the feather tips) so it reads on a white page."""
    white = dict(WHITE_COOL, base='#eef2f8', light='#f8fafd', shade='#94a4be', deep='#56688a', bounce='#a4b2cc')
    out = []
    far = [(44, 62), (40, 48), (33, 30), (26, 13), (30, 6), (36, 9), (37, 17), (43, 13), (45, 23), (51, 21), (51, 33),
           (58, 37), (58, 56)]
    out += solid(art, far, dict(white, base='#b6c2d6', light='#cdd6e4', hi='#e2e8f1', shade='#8494b0'), (.4, .3), .85,
                 glass=False)
    out.append(rtone(art, far, '#5a6a88', .5, (32, 10), 15))
    body = [(17, 59), (23, 51), (32, 49), (41, 54), (50, 58), (53, 46), (61, 29), (75, 13), (91, 4), (97, 7), (92, 14),
            (103, 15), (96, 22), (107, 27), (96, 31), (102, 38), (88, 41), (80, 53), (82, 62), (92, 66), (106, 63), (120, 59),
            (125, 69), (123, 80), (110, 84), (96, 80), (80, 84), (60, 84), (42, 80), (30, 73), (23, 67), (17, 65)]
    out += solid(art, body, white, (.36, .3), .85, '#e8f0ff', hl=.3)
    out.append(rtone(art, body, '#5a6a88', .55, (99, 17), 17))            # the primaries a tone cooler
    out.append(rtone(art, body, '#5a6a88', .45, (122, 72), 13))           # the tail feathers
    out.append(rtone(art, body, '#5a6a88', .45, (66, 88), 30, sx=1.5, sy=.4))     # the cool underside
    out.append(blob(art, 70, 71, 21, 5, '#46587a', .45, 5))               # the wing's shadow on the body
    # the olive sprig held in the beak: a thin twig hanging down-left, narrow grey-green leaves, two olives
    olive = mat('#5c8a2e', hi='#b8d878')
    out.append(strip(art, [(14, 61), (12, 70), (15, 80), (21, 89)], 1.8, 1.1, '#7a5a2a'))
    for base, tip in (((13, 66), (4, 70)), ((12, 72), (20, 75)), ((13, 78), (5, 85)), ((16, 83), (25, 86)),
                      ((19, 87), (17, 97))):
        out.append(path(sd(leaf_pts(base, tip, 4.8, .08)), art.lin([(0, olive['light']), (.5, olive['base']),
                                                                    (1, olive['deep'])], 0, 0, .7, 1)))
    for x, y in ((9, 77.5), (22, 80.5)):
        out += [circle(x, y, 2.4, art.rad([(0, '#6a8a3a'), (.6, '#3e5a1c'), (1, '#24360e')], .4, .35, .7)),
                circle(x - .8, y - .8, .7, WHITE, .6)]
    out += beak(art, [(18, 56), (10, 59.5), (18, 63)], mat('#c09aa0', hi='#f2dfe2'))
    out += dot_eye(art, 27, 56, 2.8)
    return out


def eagle(art):
    """🦅 a bald eagle perched on a branch, in profile looking left: the white head with the big yellow hooked beak and
    a fierce brow, the dark brown body and folded wings, the white tail hanging below, yellow feet with black talons."""
    brown = mat('#5a3a22', hi='#a07a58')
    out = []
    out.append(path(sd([(6, 100), (60, 96), (124, 99), (124, 108), (60, 106), (4, 108)]),
                    art.lin([(0, '#a07040'), (.5, '#7a4e28'), (1, '#4e2e14')], 0, 0, 0, 1)))
    body = [(25, 26), (34, 16), (46, 13), (57, 18), (64, 28), (74, 38), (86, 46), (96, 60), (104, 80), (110, 102), (116, 122),
            (100, 124), (97, 108), (86, 100), (72, 102), (58, 94), (48, 80), (43, 62), (40, 47), (33, 41), (27, 38), (24, 32)]
    out += solid(art, body, brown, (.4, .3), .85, '#c8a080', hl=.25)
    out.append(tone(art, body, [(0, '#fbfaf6'), (.55, '#fbfaf6'), (1, '#fbfaf6', 0)], (50, 40), (57, 53)))   # white head
    out.append(tone(art, body, [(0, '#fbfaf6', 0), (1, '#fbfaf6')], (100, 104), (102, 112)))               # white tail
    out.append(rtone(art, body, '#8a8478', .35, (112, 120), 8))
    wing = [(66, 46), (82, 48), (94, 62), (102, 82), (108, 104), (98, 100), (86, 86), (72, 72), (64, 58)]
    out.append(blob(art, 92, 94, 10, 14, '#1e1008', .35, -20))
    out.append(path(sd(wing), art.lin([(0, '#7a5638', .3), (.4, '#4a2e18', .95), (1, '#2e1a0c')], 0, 0, .6, 1)))
    out.append(strip(art, [(70, 52), (86, 56), (96, 68)], 3, 1, '#8a6a4a', .5))
    for x in (64, 78):
        out += leg(art, (x, 92), (x - 1, 96), (x - 2, 99), 4.6, BEAK_Y, toes=((-6, 1), (-3, 3)), back=(5, 1))
        for dx in (-7, -4, 4):
            out.append(strip(art, [(x - 2 + dx, 100), (x - 2 + dx * 1.15, 104)], 2, .6, '#1a1410'))
    out += beak(art, [(31, 21), (20, 22), (10, 28), (7, 38), (12, 45), (15, 38), (21, 36), (32, 39)], mat('#ffb008', hi='#ffe27a'))
    out += round_eye(art, 37, 25, 3, '#e8c020', '#fff08a', .5)
    out.append(path(sd([(31, 21), (39, 19.5), (45, 23), (38, 22.5)]), '#cfc8bc'))
    return out


# ---------------------------------------------------------------- water birds

def water(art, cx, cy, rx, ry=5):
    """The water a bird floats on: a soft blue pool with a lighter ripple, fading out at its edge."""
    return [ellipse(cx, cy, rx, ry, art.rad([(0, '#4aa8e8', .55), (.6, '#7ac4f0', .35), (1, '#9ad4f8', 0)])),
            ellipse(cx - rx * .25, cy - ry * .1, rx * .45, ry * .25, WHITE, .35)]


def duck(art):
    """🦆 a mallard drake floating: the glossy green head, a yellow bill, the thin white collar, the chestnut breast, a
    grey body, the black tail with its curl, the blue speculum on the wing."""
    grey = mat('#d2cdc4', hi='#ffffff')
    out = water(art, 66, 96, 54, 7)
    body = [(30, 22), (42, 19), (50, 27), (51, 40), (53, 52), (66, 58), (86, 58), (104, 58), (114, 52), (121, 54), (118, 63),
            (113, 73), (100, 86), (76, 93), (52, 91), (36, 83), (30, 70), (32, 58), (28, 50), (22, 44), (22, 32)]
    out += solid(art, body, grey, (.4, .3), .85, '#f0f4ff')
    out.append(patch(art, body, '#0e8a46', (37, 34), 20, .72))
    out.append(rtone(art, body, '#5ef0a0', .55, (34, 28), 9))
    out.append(strip(art, [(27, 51), (40, 56), (53, 53)], 5, 3.4, '#ffffff'))
    out.append(patch(art, body, '#7a3a20', (30, 72), 22, .62, sx=.95, sy=1.05))      # the chestnut breast
    out.append(patch(art, body, '#1e1e24', (116, 62), 9, .5))
    out.append(strip(art, [(110, 56), (112, 48), (106, 46)], 2.6, 1, '#2a2a30'))
    wing = [(58, 64), (76, 62), (96, 64), (110, 70), (100, 80), (80, 82), (64, 76)]
    out.append(blob(art, 86, 82, 22, 5, '#4a4438', .3, 5))
    out.append(path(sd(wing), art.lin([(0, '#c8beb0', .3), (.5, '#9a8e7e', .9), (1, '#7a6e60')], 0, 0, 1, 1)))
    out.append(strip(art, [(76, 75), (90, 77), (102, 74)], 4, 2.4, '#3a4ab8'))
    out += beak(art, [(24, 35), (14, 39), (8, 43), (10, 47), (17, 46), (24, 45)], mat('#f2c62a', hi='#fff2a0'))
    out.append(ellipse(10, 44, 2, 1.5, '#3a3020'))
    out += dot_eye(art, 34, 31, 3)
    return out


def swan(art):
    """🦢 a mute swan floating: white, the neck in a gentle S, the orange bill with the black knob at its base, the
    folded wings raised a little at the back."""
    white = dict(WHITE_COOL, shade='#aab6c8', deep='#76849c')
    out = water(art, 74, 100, 52, 7)
    # the S of the neck: a centreline from the head down to the breast, the neck thin (7-8) and widening only where it
    # joins the breast
    c = [(37, 19), (43, 26), (45, 35), (41, 46), (35, 56), (37, 66), (47, 74)]
    ws = [7, 7, 7.5, 7.5, 8, 10, 14]

    def side(k):
        pts = []
        for i, (x, y) in enumerate(c):
            a_, b_ = c[max(i - 1, 0)], c[min(i + 1, len(c) - 1)]
            L = math.hypot(b_[0] - a_[0], b_[1] - a_[1]) or 1
            nx, ny = -(b_[1] - a_[1]) / L, (b_[0] - a_[0]) / L
            pts.append((x + k * nx * ws[i] / 2, y + k * ny * ws[i] / 2))
        return pts
    back, front = side(-1), side(1)
    body = ([(22, 14), (26, 8), (33, 5.5), (40, 8), (42, 15)] + back[1:] +
            [(62, 66), (82, 62), (99, 54), (111, 43), (123, 35), (122, 52), (118, 70), (108, 85), (84, 93), (58, 93), (42, 87),
             (36, 80)] + front[::-1][1:] + [(29, 22), (23, 20)])
    out += solid(art, body, white, (.38, .3), .85, '#e8f0ff', hl=.4)
    wing = [(56, 72), (74, 66), (93, 60), (107, 50), (121, 37), (118, 60), (108, 79), (90, 87), (70, 85)]
    out.append(blob(art, 84, 87, 28, 6, '#5a6a80', .3, -5))
    out.append(path(sd(wing), art.lin([(0, '#ffffff', .9), (.6, '#e8edf4', .8), (1, '#c4ccda', .6)], 0, 0, 1, 1)))
    out += [strip(art, [(78, 75), (96, 67), (114, 52)], 2, .6, '#8a96aa', .35), strip(art, [(82, 81), (100, 75), (116, 62)], 2, .6,
                                                                                       '#8a96aa', .3)]
    out.append(rtone(art, body, '#6a7a90', .42, (46, 58), 9, sx=.7, sy=1.5))      # the neck turning away from the light
    out.append(rtone(art, body, '#6a7a90', .4, (82, 96), 30, sx=1.4, sy=.35))     # the underside on the water
    out += beak(art, [(24, 12), (15, 15), (6, 23), (8, 28), (17, 25), (25, 22)], mat('#ff7a12', hi='#ffc87a'))
    out.append(path(sd([(20, 13), (22.5, 10.5), (25, 13), (24.5, 19), (21.5, 18)]), '#1e1a1a'))
    out.append(path(sd([(24, 13), (27, 12), (26, 19), (24, 19)]), '#2a2626', .6))
    out += dot_eye(art, 31, 12, 2.3)
    return out


def goose(art):
    """🪿 a Canada goose walking left: brown-grey body and pale breast, the black neck and head with the white chin
    strap, a black bill, the black tail over white, black legs and webbed feet."""
    body_m = mat('#9c8a74', hi='#e0d2c0')
    black = mat('#26241f', hi='#6a665e')
    out = [shadow(art, 68, 119, 32, 4)]
    out += web_foot(art, (62, 96), (58, 115), 3.6, black, 12)
    out += web_foot(art, (76, 96), (78, 116), 3.6, mat('#3a3630', hi='#7a766e'), 12)
    body = [(24, 18), (34, 13), (42, 19), (44, 32), (46, 46), (54, 57), (76, 56), (96, 58), (112, 62), (123, 70), (118, 79),
            (104, 87), (84, 96), (62, 97), (46, 89), (39, 76), (36, 61), (34, 45), (32, 33), (26, 30), (18, 28)]
    out += solid(art, body, body_m, (.4, .3), .85, '#f0e0c8')
    out.append(patch(art, body, '#24221e', (37, 30), 30, .62, sx=.55, sy=1.05))
    out.append(patch(art, body, '#ece4d6', (50, 82), 16, .5))
    out.append(patch(art, body, '#24221e', (121, 72), 7, .4))
    out.append(path(sd([(27, 22), (37, 20), (42, 28), (38, 36), (30, 33)]), '#ffffff'))
    wing = [(58, 64), (78, 60), (98, 62), (114, 70), (104, 80), (82, 84), (64, 78)]
    out.append(blob(art, 88, 84, 22, 5, '#3a3020', .3, 5))
    out.append(path(sd(wing), art.lin([(0, '#b8a690', .3), (.5, '#7a6852', .9), (1, '#5a4a38')], 0, 0, 1, 1)))
    for a, b in (((70, 70), (100, 70)), ((74, 76), (104, 76))):
        out.append(strip(art, [a, b], 1.8, .6, '#e8dccb', .35))
    out += beak(art, [(19, 21), (8, 24), (6, 27), (19, 28)], black)
    out += dot_eye(art, 28, 19, 2.6)
    return out


# ---------------------------------------------------------------- owl, dodo, flamingo

def owl(art):
    """🦉 an eagle-owl facing us on a short branch: ear tufts, the round pale facial disc with a darker rim, the big
    orange eyes, a small hooked beak, the folded wings at the sides, a lighter barred belly, talons on the branch."""
    brown = mat('#8c5c34', hi='#d4a476')
    out = []
    out.append(path(sd([(6, 112), (40, 108), (90, 108), (124, 112), (122, 120), (90, 118), (40, 118), (8, 120)]),
                    art.lin([(0, '#a07040'), (.5, '#7a4e28'), (1, '#4e2e14')], 0, 0, 0, 1)))
    body = [(64, 26), (78, 23), (90, 11), (97, 9), (99, 22), (105, 36), (109, 56), (107, 80), (99, 100), (84, 111), (64, 114),
            (44, 111), (29, 100), (21, 80), (19, 56), (23, 36), (29, 22), (31, 9), (38, 11), (50, 23)]
    out += solid(art, body, brown, (.42, .3), .82, '#f0c08a')
    out.append(patch(art, body, '#e8c8a0', (64, 92), 26, .45, sx=.8))
    for x, y in ((56, 86), (72, 86), (64, 96), (52, 100), (76, 100)):
        out.append(path(sd([(x - 4, y - 1), (x, y + 2), (x + 4, y - 1), (x, y + .5)]), '#6a4020', .55))
    for s in (-1, 1):
        wing = X([(96, 60), (106, 66), (108, 82), (100, 100), (88, 108), (92, 90), (94, 74)], s)
        out.append(path(sd(wing), art.lin([(0, '#6a4222'), (1, '#4a2a12')], 0, 0, 0, 1)))
    disc = [(64, 42), (72, 31), (88, 30), (99, 41), (99, 58), (89, 70), (74, 72), (64, 79), (54, 72), (39, 70), (29, 58),
            (29, 41), (40, 30), (56, 31)]
    out.append(path(sd([(64 + (x - 64) * 1.1, 54 + (y - 54) * 1.1) for x, y in disc]), '#4a280e'))
    out.append(path(sd(disc), art.ball(mat('#ecd0a8', hi='#fff6e6'), .42, .3, .85)))
    for s in (-1, 1):
        out += round_eye(art, 64 + s * 16.5, 50, 12.5, '#ff8a0a', '#ffd84a', .48)
    out += beak(art, [(60, 62), (68, 62), (66, 71), (64, 75), (62, 71)], mat('#4a4038', hi='#a89a90'))
    for s in (-1, 1):
        for dx in (-4, 0, 4):
            x = 64 + s * 14 + dx
            out.append(strip(art, [(x, 104), (x + dx * .3, 110), (x + dx * .4 - .5, 113)], 2.6, 1, '#2a2420'))
    return out


def dodo(art):
    """🦤 a dodo in profile: the bulky grey body, tiny wings, a curly pale tuft for a tail, the big head with the long
    hooked beak (grey-green with a yellow hook), stout yellow legs."""
    grey = mat('#8f8780', hi='#d6cfc8')
    out = [shadow(art, 72, 119, 34, 4.5)]
    out += leg(art, (64, 100), (66, 108), (62, 116), 6, BEAK_Y, toes=((-11, 1), (-8, 2.5)), back=(7, .5))
    out += leg(art, (80, 100), (83, 108), (80, 116), 6, mat('#e8a018', hi='#ffd880'), toes=((-11, 1), (-8, 2.5)), back=(7, .5))
    body = [(22, 28), (32, 19), (44, 20), (51, 29), (55, 44), (72, 50), (94, 52), (106, 54), (112, 46), (121, 45), (118, 55),
            (124, 62), (115, 66), (117, 78), (108, 93), (88, 104), (66, 106), (48, 98), (40, 84), (38, 68), (36, 56), (30, 47),
            (22, 44)]
    out += solid(art, body, grey, (.4, .3), .85, '#e8e0f0')
    out.append(patch(art, body, '#f4ecdc', (116, 56), 11, .45))
    out.append(rtone(art, body, '#e6ded2', .45, (54, 86), 18))
    wing = [(74, 64), (88, 60), (100, 66), (104, 76), (98, 84), (88, 80), (80, 74)]
    out.append(blob(art, 94, 84, 12, 4, '#3a3430', .3))
    out.append(path(sd(wing), art.lin([(0, '#cfc8be', .2), (.5, '#c4bcb0', .9), (1, '#a8a096')], 0, 0, 1, 1)))
    out.append(rtone(art, body, '#c8b8a0', .5, (34, 34), 12))                  # the bare face
    out += beak(art, [(27, 23), (14, 25), (5, 29), (0, 37), (1, 47), (6, 50), (9, 44), (10, 39), (17, 41), (28, 45)],
                mat('#b4bc8c', hi='#eef0d8'))
    out.append(path(sd([(8, 28), (2, 33), (0, 40), (1, 47), (6, 50), (9, 44), (10, 37)]), art.ball(mat('#ffa808', hi='#ffe07a'), .4, .3, .85)))
    out += dot_eye(art, 33, 30, 3)
    return out


def flamingo(art):
    """🦩 a pink flamingo resting on one leg: the long neck in an S, the thick bent bill (pale with a black tip), the
    other leg folded up under the body (its ankle bending backwards)."""
    pink = mat('#ff6e98', hi='#ffd0de')
    legm = mat('#f0587e', hi='#ffa8be')
    out = [shadow(art, 80, 120, 18, 3.5)]
    fill = art.lin([(0, legm['light']), (1, legm['shade'])], 0, 0, 1, 0)
    out.append(strip(art, [(81, 76), (83, 98), (80, 116)], 4.6, 3.4, fill))
    out.append(circle(83, 98, 3, legm['base']))
    out.append(path(sd([(82, 115), (74, 116), (68, 118), (74, 119.5), (84, 119), (86, 117)], .8), fill))
    out.append(strip(art, [(97, 80), (104, 96), (88, 90)], 3.2, 2.2, art.lin([(0, legm['shade']), (1, legm['deep'])], 0, 0, 1, 0)))
    out.append(circle(104, 96, 2.2, legm['shade']))
    body = [(36, 12), (44, 11), (49, 17), (51, 27), (46, 40), (45, 50), (52, 57), (62, 49), (82, 44), (100, 46), (114, 55),
            (121, 64), (110, 72), (102, 76), (100.5, 83), (95, 83), (90, 79.5), (72, 80), (58, 74), (46, 68), (37, 56), (35, 42), (38, 30), (32, 24), (30, 17)]
    out += solid(art, body, pink, (.4, .3), .85, '#ffd0dc')
    wing = [(66, 56), (84, 50), (102, 52), (116, 60), (108, 70), (88, 74), (72, 70)]
    out.append(blob(art, 92, 74, 22, 4, '#a03050', .3))
    out.append(path(sd(wing), art.lin([(0, '#ff9ab4', .4), (.6, '#f25082', .9), (1, '#d0305e')], 0, 0, 1, 1)))
    out.append(path(sd([(100, 60), (114, 62), (120, 66), (108, 68)]), '#2a1a1e', .8))
    out.append(rtone(art, body, '#a03050', .4, (97, 77), 6, sy=.6))          # the short thigh of the folded leg
    out += beak(art, [(33, 14), (25, 15), (19, 19), (16, 27), (18, 34), (21, 31), (23, 25), (31, 24)], mat('#f6e2d4', hi='#ffffff'))
    out.append(path(sd([(19, 21), (16, 27), (18, 34), (21, 31), (22, 25)]), '#1e1416'))
    out += round_eye(art, 39, 17, 2.2, '#f2c020', '#fff08a', .5)
    return out


# ---------------------------------------------------------------- peacock and parrot

def peacock(art):
    """🦚 a peacock displaying: the train fanned behind as one green-bronze fan with a few bold eye-spots, the royal
    blue neck and breast in front, the small crest, buff wings, grey legs."""
    out = [shadow(art, 64, 120, 26, 3.5)]
    fan = []
    for i in range(15):
        a = 180 + i * 180 / 14
        fan += [polar(64, 92, 58, a - 4), polar(64, 92, 61, a), polar(64, 92, 58, a + 4)]
    fan += [(112, 98), (88, 106), (64, 108), (40, 106), (16, 98)]
    out += solid(art, fan, mat('#2f8a5a', hi='#9ad8a0'), (.5, .4), .85, '#a8f0c0', hl=.3)
    out.append(rtone(art, fan, '#c8b03a', .5, (64, 92), 62, mid=.85))
    for i in range(7):
        a = 192 + i * 156 / 6
        out.append(strip(art, [polar(64, 92, 14, a), polar(64, 92, 56, a)], 1.3, .5, '#0e4a30', .3))
    spots = [(58, 186 + i * 168 / 6) for i in range(7)] + [(38, 207 + i * 42) for i in range(4)]
    for r, a in spots:
        x, y = polar(64, 92, r - 9, a)
        out += [ellipse(x, y, 8.4, 9.4, '#e8d23a'), ellipse(x, y + .6, 6.4, 7.4, '#0ea8a0'), ellipse(x, y + 1.2, 4, 4.8, '#0e1e66'),
                circle(x - 1.5, y - .6, 1.3, WHITE, .7)]
    for s in (-1, 1):
        out += leg(art, (64 + s * 5, 106), (64 + s * 6, 112), (64 + s * 6, 117), 2.8, mat('#8a8078', hi='#c8c0b8'),
                   toes=((-5, 2), (0, 3), (5, 2)), back=None)
    body = [(53, 34), (59, 29), (66, 33), (67, 45), (69, 58), (77, 72), (79, 90), (74, 104), (64, 109), (54, 104), (49, 90),
            (51, 72), (56, 58), (56, 46), (51, 42)]
    out += solid(art, body, mat('#1e5ad8', hi='#8ac0ff'), (.4, .3), .85, '#9ad0ff', hl=.4)
    out.append(rtone(art, body, '#26b0c8', .45, (60, 60), 12))
    out.append(rtone(art, body, '#0e2a7a', .45, (70, 100), 12, sx=.8))         # the lower body turning away
    out.append(path(sd([(57, 36), (63, 34), (66, 38), (61, 38)]), '#ffffff', .9))
    for dx, h in ((-3, 12), (0, 14), (3, 12)):
        x0 = 60 + dx * .3
        out.append(strip(art, [(x0, 30), (x0 + dx, 30 - h + 4)], 1, .6, '#1e3a8a'))
        out.append(circle(x0 + dx, 30 - h + 3, 1.8, '#2a6ae0'))
    out += beak(art, [(52, 36), (45, 39), (52, 42)], mat('#9a9088', hi='#e0d8d0'))
    out += dot_eye(art, 56, 36, 1.8)
    return out


def parrot(art):
    """🦜 a scarlet macaw perched on a branch: red body, the wing red at the shoulder, then a yellow band and blue
    flight feathers, a long red tail with blue tips, the white bare face, the big hooked beak (pale upper, black
    lower), two toes forward and two back round the branch."""
    red = mat('#e8141e', hi='#ff8a7a')
    out = []
    out.append(path(sd([(8, 88), (60, 84), (124, 86), (124, 95), (60, 94), (6, 96)]),
                    art.lin([(0, '#a07040'), (.5, '#7a4e28'), (1, '#4e2e14')], 0, 0, 0, 1)))
    body = [(34, 16), (48, 11), (59, 17), (64, 30), (73, 47), (83, 65), (94, 84), (106, 104), (116, 122), (106, 124),
            (94, 106), (80, 92), (66, 88), (54, 80), (46, 66), (42, 52), (36, 44), (30, 34), (30, 22)]
    out += solid(art, body, red, (.38, .28), .85, '#ff9a8a')
    out.append(tone(art, body, [(0, '#1e64e0', 0), (.4, '#1e64e0', .95), (1, '#1238a8')], (94, 96), (112, 120)))
    wing = [(56, 38), (68, 42), (79, 57), (89, 74), (98, 92), (90, 94), (76, 84), (63, 70), (55, 54)]
    out.append(blob(art, 86, 90, 10, 6, '#5a0a0a', .3, 40))
    out.append(path(sd(wing), art.lin([(0, '#f0201e'), (.3, '#f0201e'), (.33, '#ffcc10'), (.5, '#ffd420'), (.53, '#1e64e0'),
                                       (1, '#1238a8')], 60, 42, 94, 92, user=True)))
    out.append(path(sd([(34, 22), (44, 20), (48, 28), (44, 36), (36, 34)]), '#fbf6ee'))
    for y in (27, 31):
        out.append(strip(art, [(38, y), (44, y - .5)], 1, .5, '#d8a8a0', .6))
    out += beak(art, [(33, 19), (25, 20), (19, 27), (18, 38), (22, 46), (25, 40), (27, 34), (33, 34)], mat('#f0e8d8', hi='#ffffff'))
    out += beak(art, [(31, 35), (26, 38), (27, 45), (34, 44)], mat('#2a2622', hi='#6a645e'))
    out.append(round_eye(art, 41, 26, 2.6, '#f2d23a', '#fff6a0', .5))
    for x, d in ((58, -1), (64, -1), (70, 1), (76, 1)):
        out.append(strip(art, [(x, 84), (x + d * 3, 88), (x + d * 4, 93)], 3, 1.6, '#4a4440'))
    return out


# ---------------------------------------------------------------- feather, wing, phoenix

def _bez(p0, p1, p2, p3, t):
    return tuple((1 - t) ** 3 * p0[k] + 3 * (1 - t) ** 2 * t * p1[k] + 3 * (1 - t) * t * t * p2[k] + t ** 3 * p3[k] for k in (0, 1))


def feather(art):
    """🪶 a feather lying diagonally: the bare quill at the bottom, the shaft curving to the tip, the two vanes (the
    leading one narrower) with their barbs slanting to the tip, two splits where the barbs have parted."""
    B = ((16, 120), (42, 94), (80, 58), (110, 8))
    m = mat('#1e8cf0', hi='#a8dcff')

    def at(t, side, wk=1.0):
        x, y = _bez(*B, t)
        x2, y2 = _bez(*B, min(1, t + .01))
        x1, y1 = _bez(*B, max(0, t - .01))
        L = math.hypot(x2 - x1, y2 - y1) or 1
        tx, ty = (x2 - x1) / L, (y2 - y1) / L
        nx, ny = ty, -tx                                   # side +1: up-left of the shaft
        v = (t - .2) / .8
        W = 24 if side > 0 else 17
        w = W * math.sin(math.pi * min(1, max(0, v)) ** 1.1) ** .6 * wk
        return x + nx * side * w + tx * w * .4, y + ny * side * w + ty * w * .4
    up = [at(.27, 1), at(.38, 1), at(.46, 1, .78), at(.55, 1), at(.68, 1), at(.8, 1, .8), at(.89, 1), at(.96, 1)]
    dn = [at(.96, -1), at(.86, -1), at(.74, -1), at(.66, -1, .72), at(.57, -1), at(.43, -1), at(.31, -1), at(.24, -1)]
    outline = [_bez(*B, .2)] + up + [_bez(*B, 1)] + dn
    out = [shadow(art, 60, 112, 40, 4, .14)]
    out += solid(art, outline, m, (.4, .3), .85, '#c8ecff', hl=.4, k=.85)
    for t in (.36, .56, .74):
        out.append(strip(art, [_bez(*B, t), at(t + .05, 1, .9)], 2, .5, '#ffffff', .4))
        out.append(strip(art, [_bez(*B, t + .02), at(t + .06, -1, .9)], 2, .5, '#0e4a98', .35))
    shaft = [_bez(*B, t) for t in (0, .2, .45, .7, .97)]
    out.append(strip(art, shaft, 4.6, 1, art.lin([(0, '#ffffff'), (1, '#c8e4f8')], 0, 0, 1, 1)))
    return out


def wing(art):
    """🪽 a single feathered wing: the rounded shoulder at the top right, the leading edge arching to the wing tip, the
    long flight feathers fanning out with rounded tips apart (each inner feather lying over the next outer one, with a
    soft shade where it overlaps), two scalloped rows of coverts over their bases; white with a cool grey-blue shade
    so it reads on a white page."""
    white = dict(WHITE_COOL, base='#d6deea', light='#eaeff6', shade='#8898b4', deep='#52627e', bounce='#a0aec6')
    sx, sy = 114, 28
    angles = [192, 178, 164, 150, 136, 122, 108, 96]
    radii = [98, 102, 100, 95, 88, 80, 72, 66]
    out = [shadow(art, 70, 120, 40, 4, .14)]
    top = [(118, 14), (100, 8), (72, 6), (46, 8), (26, 26), (16, 44), (40, 60), (90, 70), (112, 92), (122, 66), (124, 40)]
    out.append(path(sd(top), art.ball(white, .45, .3, .85)))
    feathers = []
    for a, r in zip(angles, radii):
        b_, t_ = polar(sx, sy, 38, a), polar(sx, sy, r - 7, a)
        m_ = polar(sx, sy, (38 + r) / 2, a)
        feathers.append((a, r, limb([b_, m_, t_], [11, .21 * r, .19 * r])))
    for i, (a, r, f) in enumerate(feathers):
        k = i / (len(feathers) - 1)
        out.append(path(sd(f), art.lin([(0, '#f4f7fb'), (.55, mix('#dfe6f0', '#c9d3e2', k)), (1, mix('#9aa8c0', '#7f8eaa', k))],
                                       .2, 0, .8, 1)))
        if i + 1 < len(feathers):                       # the shade of the next (inner) feather lying over this one
            a2, r2, _ = feathers[i + 1]
            u = math.radians(a2)
            nx, ny = -math.sin(u), math.cos(u)          # toward this (outer) feather
            mx, my = polar(sx, sy, (38 + r2) / 2 + 6, a2)
            e = .105 * r2
            out.append(path(sd(f), art.lin([(0, '#2e3c58', .5), (1, '#2e3c58', 0)], mx + nx * (e - 1), my + ny * (e - 1),
                                           mx + nx * (e + 6), my + ny * (e + 6), user=True)))
        out += crease(art, [polar(sx, sy, 56, a + 1.5), polar(sx, sy, r - 10, a + 1)], 1.8, '#ffffff', .45, soft=False)
    # the coverts: two scalloped rows of short rounded feathers over the bases of the flight feathers, the upper row
    # lighter, a soft shadow along each scalloped edge
    for rr, angs, tone_ in ((56, [190, 175, 160, 145, 130, 115, 100], '#e4eaf2'), (38, [172, 150, 128, 106], '#f6f8fc')):
        row = ([(124, 40), (122, 24), (116, 15), (100, 9), (72, 7.5), (46, 9.5), (28, 24), (24, 36)] if rr > 50 else
               [(122, 34), (120, 20), (110, 13), (92, 11), (74, 12.5), (60, 18)])
        step = (angs[0] - angs[1]) / 2
        for a in angs:
            row += [polar(sx, sy, rr - 3, a + step), polar(sx, sy, rr + 2, a + step * .55), polar(sx, sy, rr + 4, a),
                    polar(sx, sy, rr + 2, a - step * .55)]
        row += [polar(sx, sy, rr - 3, angs[-1] - step), (118, 28 + rr * .7)]
        out.append(path(sd([(x - .5, y + 2.4) for x, y in row]), '#33425e', .2))
        out.append(path(sd(row), art.rad([(0, '#ffffff'), (.55, tone_), (1, '#bcc8da')], .62, .28, .85)))
    out.append(rtone(art, top, '#ffffff', .5, (96, 16), 22, sy=.5))
    return out


def phoenix(art):
    """🐦‍🔥 a phoenix: a bird made of fire flying left, the wings raised, every feather a tongue of flame, a long
    flaming tail; white-gold at the heart, orange, red at the tips."""
    out = []
    far = [(44, 50), (38, 32), (33, 16), (38, 5), (44, 15), (50, 6), (53, 20), (60, 28), (60, 46)]
    out.append(path(sd(far), art.lin([(0, '#ff5a1e'), (1, '#c81e14')], 0, 1, 0, 0)))
    body = [(19, 45), (25, 37), (27, 25), (32, 33), (36, 22), (39, 35), (44, 42), (51, 48), (53, 36), (57, 22), (65, 10),
            (75, 2), (79, 12), (87, 5), (89, 16), (99, 11), (97, 24), (109, 21), (101, 34), (112, 36), (97, 46), (92, 56),
            (101, 65), (114, 68), (125, 62), (121, 77), (127, 89), (115, 88), (122, 104), (108, 98), (112, 117), (96, 101),
            (87, 89), (75, 85), (59, 82), (44, 76), (33, 64), (27, 56), (20, 52)]
    fire = art.rad([(0, '#ffffe8'), (.2, '#ffe44a'), (.46, '#ff9a0a'), (.74, '#f23a0e'), (1, '#b80c0a')], 52, 60, 72, user=True)
    d = sd(body, .85)
    out.append(path(d, fire))
    out.append(coat(art, body, '#ffd070', d, .35, .4, k=.85))
    for f in ([(60, 50), (66, 30), (76, 16), (74, 32), (84, 26), (78, 42), (70, 52)],
              [(70, 72), (90, 74), (106, 80), (96, 84), (108, 94), (90, 88), (76, 80)],
              [(84, 84), (100, 92), (106, 106), (96, 98), (90, 90)], [(30, 40), (31, 29), (35, 36), (37, 27), (39, 40)]):
        out.append(path(sd(f, .8), art.lin([(0, '#fff6c0', .9), (1, '#ffd23a', .2)], 0, 1, 1, 0)))
    out += beak(art, [(21, 45), (11, 48.5), (21, 52)], mat('#ffc21a', hi='#fff2a0'))
    out += round_eye(art, 28, 45, 2.6, '#c81e14', '#ff8a4a', .5)
    return out


# drawings moved or scaled to sit inside the tile (merged by animals.py)
FIT = {
    '1f54a': (1, 0, 10),
    '1fabd': (1, 0, 1),
    '1f983': (.92, 6, 8),
    '1f9a4': (.93, 3, 6),
}

DRAW = {
    '1f426': bird,
    '1f426-200d-2b1b': black_bird,
    '1f414': chicken,
    '1f413': rooster,
    '1f983': turkey,
    '1f424': baby_chick,
    '1f425': front_chick,
    '1f423': hatching_chick,
    '1f54a': dove,
    '1f985': eagle,
    '1f986': duck,
    '1f9a2': swan,
    '1fabf': goose,
    '1f989': owl,
    '1f9a4': dodo,
    '1f9a9': flamingo,
    '1f99a': peacock,
    '1f99c': parrot,
    '1fab6': feather,
    '1fabd': wing,
    '1f426-200d-1f525': phoenix,
}
