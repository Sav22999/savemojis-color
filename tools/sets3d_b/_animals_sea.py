"""SavEmojis Color 3D (style B) — marine animals: whales, dolphin, orca, seal, fish, shark, octopus, shell, coral,
jellyfish, crab, lobster, shrimp, squid, oyster. Each body is one silhouette with one volume; fins and flukes flow out
of it, pale bellies and markings are soft tone areas inside it."""

import math

from sets3d_b._animals_k import *  # noqa: F401,F403


def uball(art, m, cx, cy, r):
    """One volume gradient in user space: every piece filled with it reads as one continuous body (no seams where
    they overlap)."""
    m = soft(m)
    return art.rad([(0, m['hi']), (.25, m['light']), (.55, m['base']), (.85, m['shade']), (.97, m['deep']),
                    (1, m['bounce'])], cx, cy, r, user=True)


def arm(ctrl, w0, w1, per=2):
    """The outline anchors of a tapering arm along a smooth curve through ctrl."""
    c = smooth_pts(ctrl, per, closed=False)
    n = len(c)
    return limb(c, [w0 + (w1 - w0) * i / (n - 1) for i in range(n)])


def _water(art, pts):
    """A translucent water shape (spouts, splashes)."""
    return [path(sd(pts), art.lin([(0, '#ffffff', .95), (.5, '#bfe8ff', .9), (1, '#5ab4f0', .85)], .3, 0, .7, 1))]


# ---------------------------------------------------------------- whales

def whale(art):
    """A blue whale in profile swimming left, the tail flukes rising at the right."""
    blue = mat('#3f7fc2', hi='#9cd0f4')
    out = []
    body = [(6, 74), (12, 64), (26, 57), (48, 54), (70, 55), (88, 58), (100, 58), (106, 50), (104, 42), (96, 34),
            (98, 29), (106, 32), (113, 38), (118, 31), (126, 28), (128, 34), (122, 42), (117, 52), (116, 62), (108, 72),
            (94, 80), (72, 88), (46, 91), (24, 88), (10, 82)]
    out += solid(art, body, blue, (.38, .25), .85, '#a8dcff', hl=.4)
    # the pale throat and belly with a few soft throat pleats
    out.append(tone(art, body, [(0, '#e4f2fb', 0), (.55, '#e4f2fb', 0), (.8, '#d6ebf8', .95), (1, '#c4def0')],
                    (60, 54), (56, 92)))
    for y in (82, 86):
        out.append(soft_line(art, [(18, y - 2), (40, y + 1), (64, y + 1)], 1.1, '#8ab4d4', .5))
    # the long flipper on the near side, flowing out of the body
    fl = [(46, 78), (58, 80), (66, 88), (68, 102), (62, 104), (54, 94)]
    out.append(path(sd(fl), art.lin([(0, blue['base'], .2), (.3, blue['base']), (1, deeper(blue['base'], .3))], 0, 0, .4, 1)))
    out += dot_eye(art, 30, 72, 2.4)
    out.append(soft_line(art, [(8, 76), (22, 78), (36, 77)], 1.6, '#24507e', .7))
    return out


def spouting_whale(art):
    """A round, friendly whale seen three-quarter, blowing a spout of water from its blowhole."""
    blue = mat('#3d86d6', hi='#a6d8ff')
    out = [shadow(art, 62, 112, 44, 4, .18)]
    body = [(10, 80), (14, 64), (28, 54), (48, 50), (66, 54), (82, 64), (94, 70), (102, 62), (106, 48), (114, 38), (124, 38),
            (120, 50), (126, 60), (116, 66), (106, 76), (96, 92), (76, 104), (50, 108), (28, 104), (14, 94)]
    out += solid(art, body, blue, (.36, .28), .8, '#a8dcff', hl=.45)
    out.append(tone(art, body, [(0, '#e6f4ff', 0), (.5, '#e6f4ff', 0), (.72, '#dcefff', .95), (1, '#c8e2f6')],
                    (56, 50), (50, 110)))
    out.append(soft_line(art, [(16, 88), (34, 95), (54, 97)], 1.2, '#7aaed8', .45))
    out += dot_eye(art, 34, 76, 3.4)
    out.append(path(band_d(30, 80, 9, 2.2, 40, 130), '#1e4a7a'))
    out.append(blob(art, 24, 86, 5, 3, '#ff8aa0', .3))
    # the blowhole and the spout: two curling jets of water and a few drops
    out.append(ellipse(50, 51, 3.4, 1.4, '#1e4a7a', .7))
    out += _water(art, [(48, 50), (44, 38), (36, 28), (28, 26), (22, 30), (26, 22), (36, 18), (46, 22), (52, 34), (54, 48)])
    out += _water(art, [(51, 49), (54, 34), (62, 22), (72, 18), (80, 22), (82, 30), (76, 26), (66, 28), (58, 38), (54, 50)])
    for x, y, r in ((18, 38, 3), (86, 36, 3), (50, 12, 2.6)):
        out += tear3d(art, x, y, r * 1.2)
    return out


def dolphin(art):
    """A grey bottlenose dolphin leaping in an arc, the beak to the left."""
    grey = mat('#6f8ca8', hi='#c4d8ea')
    out = []
    body = [(7, 61), (15, 55), (24, 47), (33, 40), (46, 34), (58, 32), (64, 22), (72, 13), (78, 12), (76, 22), (78, 34),
            (92, 40), (104, 50), (112, 62), (116, 72), (118, 80), (123, 85), (127, 92), (121, 94), (115, 89), (110, 96),
            (103, 96), (106, 88), (109, 80), (107, 70), (100, 61), (88, 55), (76, 55), (68, 60), (62, 70), (56, 74), (56, 65),
            (57, 59), (44, 61), (30, 63), (18, 65), (11, 64)]
    out += solid(art, body, grey, (.38, .25), .85, '#c8e4ff', hl=.4, dots=1)
    out.append(rtone(art, body, '#f4f8fb', 1, (44, 63), 36, mid=.7, sy=.26, rot=-6))       # the pale belly
    out.append(rtone(art, body, '#3a5470', .35, (62, 68), 9))      # the flipper turns into the shade
    out += dot_eye(art, 29, 50, 2.6)
    out.append(soft_line(art, [(9, 62), (19, 59.5), (28, 59)], 1.4, '#3a5470', .7))
    return out


def orca(art):
    """An orca swimming left: black with the white eye patch, white chin and belly, grey saddle, tall dorsal fin."""
    black = mat('#24262e', hi='#6a7080')
    white = mat('#f6f8fa', hi='#ffffff')
    out = []
    body = [(8, 76), (14, 64), (26, 56), (42, 52), (56, 50), (60, 34), (64, 14), (70, 8), (72, 22), (74, 40), (78, 52),
            (96, 58), (108, 62), (114, 54), (120, 46), (126, 46), (122, 58), (126, 70), (118, 70), (108, 74), (92, 82),
            (70, 90), (44, 92), (24, 88), (12, 84)]
    out += solid(art, body, black, (.38, .28), .85, '#8a9ab8', hl=.4, dots=1)
    # white chin and belly, the eye patch, the grey saddle behind the fin
    out.append(path(sd([(12, 80), (24, 82), (42, 84), (58, 82), (74, 84), (66, 90), (44, 92), (24, 88)]),
                    art.ball(white, .4, .3, .9)))
    out.append(path(sd([(30, 64), (38, 60), (48, 60), (54, 64), (44, 66)]), art.ball(white, .4, .3, .9)))
    out.append(path(sd([(76, 54), (88, 56), (96, 60), (86, 62)]), '#9aa2ae', .55))
    fl = [(40, 84), (50, 86), (54, 96), (50, 104), (44, 98)]
    out.append(path(sd(fl), art.lin([(0, black['base'], .3), (.4, black['base']), (1, '#0e0f14')], 0, 0, .3, 1)))
    out += dot_eye(art, 27, 67, 2.4, '#000000')
    out.append(soft_line(art, [(10, 77), (20, 78), (30, 76)], 1.4, '#000000', .6))
    return out


# ---------------------------------------------------------------- shark, seal

def shark(art):
    """A grey shark swimming left: pointed snout, tall dorsal fin, crescent tail with the longer upper lobe."""
    grey = mat('#6d8396', hi='#c2d2e0')
    out = []
    body = [(4, 66), (14, 58), (34, 52), (52, 50), (58, 44), (64, 30), (70, 22), (74, 24), (74, 38), (78, 50), (96, 55),
            (108, 58), (114, 48), (120, 34), (126, 28), (125, 44), (121, 60), (126, 76), (121, 79), (112, 69), (102, 69),
            (88, 75), (70, 79), (62, 80), (56, 92), (48, 99), (45, 92), (47, 81), (34, 80), (18, 76), (8, 71)]
    out += solid(art, body, grey, (.38, .3), .85, '#c8dcf0', hl=.4)
    out.append(rtone(art, body, '#f4f7fa', 1, (40, 75), 34, mid=.7, sy=.22, rot=4))
    for x in (34, 39, 44):
        out.append(soft_line(art, [(x - 1, 59), (x + 1, 64), (x, 70)], 1.3, '#3a4e60', .55))
    out += dot_eye(art, 20, 61, 2.3, '#000000')
    out.append(path(sd([(9, 71), (18, 73), (28, 72), (20, 75)]), '#3a2a2e'))
    for x in (13, 17, 21, 25):
        out.append(path(poly_d([(x - 1.3, 72.3), (x + 1.3, 72.6), (x, 74.8)]), '#ffffff'))
    return out


def seal(art):
    """A grey harbour seal lying on its belly, the head raised to the left, flippers out."""
    grey = mat('#8d98a4', hi='#d4dde6')
    out = [shadow(art, 66, 98, 54, 5, .22)]
    body = [(10, 58), (12, 48), (20, 38), (32, 34), (42, 38), (50, 48), (70, 56), (92, 64), (108, 70), (116, 66),
            (126, 62), (126, 72), (120, 78), (126, 86), (124, 92), (114, 88), (104, 86), (88, 92), (64, 94), (54, 94),
            (44, 100), (34, 100), (36, 92), (28, 84), (18, 74), (12, 66)]
    out += solid(art, body, grey, (.36, .26), .85, '#d4e4f4', hl=.4)
    out.append(rtone(art, body, '#eef2f5', .85, (60, 90), 34, mid=.6, sy=.25))
    for x, y, r in ((62, 64, 2.4), (78, 70, 2), (90, 74, 2.6), (70, 78, 1.8), (100, 76, 1.8)):
        out.append(blob(art, x, y, r * 1.4, r, '#56606c', .4))
    out.append(rtone(art, body, '#4a5460', .35, (40, 94), 10))
    out += dot_eye(art, 26, 46, 4.2)
    out.append(path(sd([(10, 54), (14, 52), (16, 56), (12, 57)]), '#2a2a30'))
    for x, y in ((18, 58), (21, 56), (21, 60)):
        out.append(circle(x, y, .9, '#4a525c'))
    out += whiskers(art, 16, 59, 4, 14, '#f4f6f8', '#3a424c', (-3, 4), 3, 1.1)
    return out


# ---------------------------------------------------------------- fish

def fish(art):
    """A plain blue fish swimming left: oval body, fan tail, dorsal and anal fins, gill arc."""
    blue = mat('#3a8ade', hi='#a8d8ff')
    out = []
    body = [(8, 64), (16, 52), (32, 44), (46, 41), (52, 37), (57, 27), (64, 20), (72, 20), (79, 28), (85, 39), (92, 44),
            (98, 48), (104, 56), (112, 48),
            (122, 38), (125, 50), (120, 64), (125, 78), (122, 90), (112, 80), (104, 72), (96, 80), (84, 86), (76, 95),
            (66, 95), (62, 88), (44, 88), (26, 84), (14, 76), (8, 70)]
    out += solid(art, body, blue, (.36, .28), .85, '#a8dcff', hl=.45, dots=1)
    out.append(rtone(art, body, '#d8efff', .9, (52, 80), 34, mid=.6, sy=.3))
    # the fins a little deeper at their edges, a few soft rays on the tail
    out.append(tone(art, body, [(0, '#1e5aa8', 0), (.82, '#1e5aa8', 0), (1, '#1e5aa8', .55)], (60, 60), (124, 60)))
    out.append(tone(art, body, [(0, '#1e5aa8', .5), (.2, '#1e5aa8', 0)], (70, 25), (70, 50)))
    for a, b in (((108, 56), (120, 44)), ((110, 64), (121, 64)), ((108, 72), (120, 84))):
        out.append(soft_line(art, [a, b], 1.2, '#1e5aa8', .35))
    out.append(soft_line(art, [(36, 46), (41, 60), (36, 76)], 1.8, '#1e5aa8', .45))
    out += round_eye(art, 24, 58, 5.5, '#f0c43a', '#fff0a0', .55)
    out.append(soft_line(art, [(8, 66), (14, 67), (18, 66)], 1.5, '#143c6e', .7))
    return out


def tropical_fish(art):
    """A yellow reef butterflyfish: tall flat body, a pointed snout, a black band through the eye, a blue-black band on
    the soft rear fins, a fan tail."""
    yel = mat('#ffc61a', hi='#fff2a0')
    out = []
    body = [(4, 62), (12, 57), (22, 50), (30, 41), (35, 34), (39, 23), (44, 31), (49, 20), (54, 28), (60, 17), (65, 26),
            (78, 22), (92, 26), (102, 34), (108, 44), (110, 54), (117, 47), (126, 44), (123, 62), (126, 80), (117, 77),
            (110, 70), (106, 82), (96, 94), (80, 101), (64, 100), (50, 94), (38, 84), (26, 74), (14, 67), (4, 65)]
    out += solid(art, body, yel, (.36, .28), .85, '#fff0a0', hl=.45, dots=1)
    # the bands follow the body's curve (a radial gradient centred far to the right)
    out.append(path(sd(body), art.rad([(0, '#ffffff', 0), (.5, '#ffffff', 0), (.52, '#ffffff', .6), (.535, '#2a4ab0'),
                                       (.59, '#16246a'), (.605, '#ffffff', .6), (.625, '#ffffff', 0), (.8, '#ffffff', 0),
                                       (.82, '#ffffff', .6), (.835, '#1c1c28'), (.89, '#1c1c28'), (.905, '#ffffff', .6),
                                       (.925, '#ffffff', 0)], 190, 60, 190, user=True)))
    # the soft dorsal and anal fins a tone deeper at their edges, the tail a little translucent
    out.append(tone(art, body, [(0, '#e88a10', .6), (.3, '#e88a10', 0)], (70, 17), (70, 46)))
    out.append(tone(art, body, [(0, '#e88a10', .6), (.3, '#e88a10', 0)], (74, 101), (74, 76)))
    out.append(tone(art, body, [(0, '#ffffff', 0), (.84, '#ffffff', 0), (.9, '#fff4c0', .55), (1, '#ffe680', .3)],
                    (60, 60), (126, 60)))
    out += round_eye(art, 27, 56, 4.2, '#1c1c28', '#5a5a6a', .6)
    out.append(soft_line(art, [(4, 63.5), (8, 64), (11, 63.5)], 1.3, '#7a4a08', .7))
    return out


def blowfish(art):
    """A puffed-up blowfish: a ball covered in short spines, big eyes, a small round mouth, little fins."""
    import math as _m
    sand = mat('#e6c35a', hi='#fff2b0')
    cx, cy, r = 62, 62, 42
    pts = []
    n = 22
    for i in range(n):
        a = 180 + i * 360 / n
        if -25 < ((a + 180) % 360) - 180 < 25:              # the tail fin replaces the spines at the back
            continue
        pts += [polar(cx, cy, r, a - 5.5), polar(cx, cy, r + 8, a), polar(cx, cy, r, a + 5.5)]
    tail_i = next(i for i, p in enumerate(pts) if p[1] > cy and p[0] > cx)
    tail = [(cx + r - 3, cy + 10), (114, 80), (122, 84), (127, 74), (126, 62), (127, 50), (122, 40), (114, 44),
            (cx + r - 3, cy - 10)]
    pts = pts[:tail_i] + tail + pts[tail_i:]
    out = [shadow(art, 62, 118, 36, 4, .18)]
    out += solid(art, pts, sand, (.36, .28), .8, '#fff0b0', hl=.45, k=.6)
    out.append(rtone(art, pts, '#fbf4dc', .95, (58, 92), 34, mid=.6, sy=.45))
    for x, y, rr in ((60, 30, 3), (76, 36, 2.6), (88, 50, 3), (48, 40, 2.4), (72, 52, 2.2), (92, 66, 2.4), (40, 30, 2)):
        out.append(blob(art, x, y, rr * 1.3, rr * 1.2, '#8a5a1a', .55))
    out.append(tone(art, pts, [(0, '#c89020', 0), (.6, '#c89020', 0), (1, '#c89020', .5)], (100, 62), (127, 62)))
    out.append(path(sd([(70, 72), (80, 66), (88, 70), (86, 78), (78, 80)]),
                    art.lin([(0, '#f2c040', .4), (.5, '#e0a020', .85), (1, '#c8801a', .9)], 0, 0, 1, 0)))
    out += round_eye(art, 34, 54, 8, '#2a1a10', '#6a4a30', .7)
    out += round_eye(art, 52, 52, 6.5, '#2a1a10', '#6a4a30', .7)
    out.append(ellipse(22, 72, 6, 5.5, art.rad([(0, '#ffb0a0'), (.6, '#e07a6a'), (1, '#b04a40')], .4, .35, .7)))
    out.append(ellipse(22, 72.5, 2.6, 2.4, '#5a1a14'))
    return out


# ---------------------------------------------------------------- octopus, squid, jellyfish

def octopus(art):
    """An orange-red octopus: the round mantle on top, big eyes at its base, eight arms curling out with a few suckers."""
    m = mat('#ec6446', hi='#ffc2a4')
    fill = uball(art, m, 50, 34, 92)
    arms = [
        [(44, 74), (30, 84), (16, 88), (8, 80), (14, 74)],
        [(50, 78), (38, 96), (24, 108), (14, 104), (18, 98)],
        [(58, 80), (52, 100), (46, 116), (36, 120), (34, 112)],
        [(66, 80), (70, 100), (78, 114), (88, 116), (88, 108)],
        [(74, 78), (88, 94), (102, 104), (112, 98), (106, 92)],
        [(82, 74), (98, 82), (112, 84), (120, 76), (112, 72)],
    ]
    out = [shadow(art, 64, 120, 46, 4, .16)]
    back = [(52, 76), (60, 96), (64, 108), (70, 96), (76, 76)]
    out.append(path(sd(arm(back, 14, 6)), deeper(m['base'], .25)))
    for a in arms:
        out.append(path(sd(arm(a, 15, 4)), fill))
    mantle = [(64, 6), (88, 10), (100, 28), (100, 50), (94, 66), (84, 78), (64, 84), (44, 78), (34, 66), (28, 50), (28, 28),
              (40, 10)]
    out.append(path(sd(mantle), fill))
    out.append(coat(art, mantle, '#ffc0a0', hl=.45))
    # suckers on the curled tips (pale, a few only)
    for x, y, r in ((12, 82, 1.8), (17, 86, 1.6), (17, 100, 1.8), (24, 104, 1.5), (37, 115, 1.8), (43, 112, 1.5),
                    (86, 111, 1.8), (80, 110, 1.5), (108, 96, 1.8), (102, 99, 1.5), (115, 76, 1.8), (110, 80, 1.5)):
        out.append(circle(x, y, r, '#ffd8c4'))
    out.append(blob(art, 64, 80, 22, 5, '#8a2a14', .3))
    out += animal_eye(art, 50, 62, 6, 7) + animal_eye(art, 78, 62, 6, 7)
    out.append(path(band_d(64, 68, 6, 2.2, 40, 140), '#7a2210'))
    return out


def squid(art):
    """A squid head down: the long mantle with its two side fins at the top, big eyes, eight arms and two longer
    tentacles with club ends."""
    m = mat('#f08c78', hi='#ffd6c8')
    fill = uball(art, m, 54, 30, 96)
    out = []
    arms = [[(56, 82), (48, 98), (40, 110), (36, 120)], [(60, 84), (58, 102), (56, 118)], [(68, 84), (70, 102), (72, 118)],
            [(72, 82), (80, 98), (88, 110), (92, 120)], [(52, 80), (40, 92), (30, 100)], [(76, 80), (88, 92), (98, 100)]]
    tent = [[(58, 84), (44, 104), (24, 114), (12, 112)], [(70, 84), (84, 104), (104, 114), (116, 112)]]
    for t in tent:
        out.append(path(sd(arm(t, 5, 3)), deeper(m['base'], .15)))
    for x, y in ((12, 112), (116, 112)):
        out.append(ellipse(x, y, 6, 4, art.ball(m, .4, .3, .8)))
    for a in arms:
        out.append(path(sd(arm(a, 9, 2.5)), fill))
    mantle = [(64, 3), (78, 12), (96, 26), (100, 32), (82, 34), (80, 50), (80, 66), (77, 80), (64, 86), (51, 80), (48, 66),
              (48, 50), (46, 34), (28, 32), (32, 26), (50, 12)]
    out.append(path(sd(mantle), fill))
    out.append(coat(art, mantle, '#ffd0c0', hl=.45))
    out.append(rtone(art, mantle, '#b04a3a', .35, (64, 36), 30, sy=.12))      # where the fins meet the mantle
    for x, y, r in ((60, 44, 1.6), (68, 50, 1.4), (62, 56, 1.8), (70, 40, 1.4), (58, 30, 1.4)):
        out.append(circle(x, y, r, '#c0503e', .55))
    out += animal_eye(art, 54, 70, 5, 6) + animal_eye(art, 74, 70, 5, 6)
    return out


def jellyfish(art):
    """A translucent jellyfish: the glowing bell with a scalloped rim, frilly oral arms and thin trailing tentacles."""
    out = []
    # thin tentacles behind
    for x0, x1 in ((34, 26), (46, 44), (82, 86), (94, 104)):
        out.append(strip(art, [(x0, 62), (x0 - 4, 82), (x1 + 4, 100), (x1, 122)], 2.2, .8, '#c69af2', .7))
    # frilly oral arms
    for c, w in (([(54, 64), (48, 82), (56, 98), (50, 116)], 9), ([(74, 64), (80, 82), (72, 98), (78, 114)], 9),
                 ([(64, 66), (64, 86), (62, 104)], 7)):
        out.append(path(sd(arm(c, w, 3)), art.lin([(0, '#e8b4ff', .95), (1, '#a678e8', .8)])))
    bell = [(64, 10), (88, 14), (106, 30), (112, 50), (108, 62), (100, 60), (92, 66), (84, 62), (76, 67), (64, 63), (52, 67),
            (44, 62), (36, 66), (28, 60), (20, 62), (16, 50), (22, 30), (40, 14)]
    out.append(path(sd(bell), art.rad([(0, '#f8eaff', .95), (.4, '#dcb8ff', .9), (.8, '#b48cf0', .9), (1, '#9a6ee0', .95)],
                                      .42, .3, .8)))
    out.append(coat(art, bell, '#f0d8ff', hl=.5))
    # the four soft rings of the moon jelly seen through the bell
    for x, y in ((50, 42), (64, 38), (78, 42)):
        out.append(blob(art, x, y, 7, 5, '#f6a8e0', .55))
    out.append(blob(art, 64, 58, 34, 4, '#7a4ac8', .3))
    return out


# ---------------------------------------------------------------- crustaceans

def _bands(art, ctrl, ws, ts, color, op=.5, w=1.6):
    """Soft lines across a curved body (segments) at the parameters ts of the centreline."""
    c = smooth_pts(ctrl, 8, closed=False)
    out = []
    for t in ts:
        i = int(t * (len(c) - 1))
        (x0, y0), (x1, y1) = c[max(i - 1, 0)], c[min(i + 1, len(c) - 1)]
        L = math.hypot(x1 - x0, y1 - y0) or 1
        nx, ny = -(y1 - y0) / L, (x1 - x0) / L
        h = (ws[0] + (ws[1] - ws[0]) * t) * .5
        x, y = c[i]
        out.append(soft_line(art, [(x - nx * h, y - ny * h), (x + nx * h * .1, y + ny * h * .1 + 1), (x + nx * h, y + ny * h)],
                             w, color, op))
    return out


def crab(art):
    """A red crab seen from the front: wide carapace, two big raised claws, eyes on stalks, four legs on each side."""
    m = mat('#e4512c', hi='#ffb48c')
    fill = uball(art, m, 52, 52, 74)
    legc = deeper(m['base'], .2)
    out = [shadow(art, 64, 112, 50, 5, .2)]
    for s in (-1, 1):
        for i, (a, b, c) in enumerate((((38, 72), (18, 70), (8, 84)), ((40, 78), (20, 82), (12, 98)),
                                      ((44, 84), (28, 92), (22, 108)), ((50, 88), (38, 100), (34, 114)))):
            out.append(strip(art, X([a, b, c], s), 6.5, 2.4, legc))
            out.append(circle(*X([b], s)[0], 3.2, legc))
        out.append(path(sd(X([(40, 64), (30, 56), (24, 48), (28, 44), (36, 50), (46, 58)], s)), fill))     # the arm
        claw = X([(28, 50), (16, 46), (10, 36), (11, 24), (16, 13), (21, 6), (24, 12), (24, 22), (28, 24), (30, 15), (34, 9),
                  (37, 14), (37, 26), (34, 40)], s)
        out.append(path(sd(claw), fill))
        out.append(coat(art, claw, '#ffc0a0', hl=.4, dots=1))
        out.append(strip(art, X([(54, 52), (52, 42), (50, 36)], s), 3, 2.4, m['shade']))      # the eye stalks
        out += dot_eye(art, *X([(50, 34)], s)[0], 4.2)
    shell = [(64, 46), (84, 46), (100, 54), (106, 66), (100, 80), (84, 90), (64, 93), (44, 90), (28, 80), (22, 66), (28, 54),
             (44, 46)]
    out.append(path(sd(shell), fill))
    out.append(coat(art, shell, '#ffc0a0', hl=.45, dots=1))
    out.append(blob(art, 64, 88, 30, 4, '#8a2410', .3))
    out.append(path(band_d(64, 70, 8, 2.2, 40, 140), '#7a1e08'))
    return out


def lobster(art):
    """A red lobster seen from above, head up: the two big claws forward, long antennae, a segmented tail and fan."""
    m = mat('#d23c26', hi='#ff9a7a')
    fill = uball(art, m, 54, 50, 80)
    out = []
    for s in (-1, 1):
        out.append(strip(art, X([(60, 34), (52, 18), (40, 8), (26, 6)], s), 2, .8, m['deep']))
        out.append(strip(art, X([(62, 34), (60, 22), (52, 12)], s), 1.6, .7, m['deep']))
        for i, y in enumerate((50, 56, 62, 68)):
            out.append(strip(art, X([(72, y), (82, y + 3 + i), (86, y + 10 + i * 2)], s), 3, 1.6, m['shade']))
        out.append(path(sd(X([(72, 40), (84, 36), (94, 30), (96, 36), (86, 44), (74, 48)], s)), fill))       # the arm
        claw = X([(92, 34), (100, 40), (110, 38), (118, 28), (122, 16), (120, 6), (114, 6), (114, 16), (110, 22), (108, 14),
                  (104, 6), (98, 8), (96, 20), (92, 28)], s)
        out.append(path(sd(claw), fill))
        out.append(coat(art, claw, '#ffb090', hl=.4, dots=1))
    body = [(64, 22), (72, 28), (76, 40), (77, 56), (74, 64), (75, 72), (72, 80), (72, 88), (70, 96), (68, 102), (78, 108),
            (82, 116), (74, 122), (64, 124), (54, 122), (46, 116), (50, 108), (60, 102), (58, 96), (56, 88), (56, 80), (53, 72),
            (54, 64), (51, 56), (52, 40), (56, 28)]
    out.append(path(sd(body), fill))
    out.append(coat(art, body, '#ffb090', hl=.45, dots=1))
    for y in (64, 72, 80, 88, 96):
        out.append(soft_line(art, [(56, y), (64, y + 2), (72, y)], 1.4, '#7a1408', .5))
    out.append(soft_line(art, [(64, 103), (64, 120)], 1.2, '#7a1408', .4))
    out += dot_eye(art, 59, 30, 2.4) + dot_eye(art, 69, 30, 2.4)
    return out


def shrimp(art):
    """A cooked shrimp curled on its side, head to the left: pink-orange segments with paler bands, a tail fan, long
    antennae and small legs on the inner side of the curl."""
    m = mat('#f4865a', hi='#ffd2b4')
    ctrl = [(14, 52), (34, 40), (60, 34), (84, 42), (98, 60), (96, 82), (82, 96), (64, 100)]
    ws = (30, 12)
    c = smooth_pts(ctrl, 8, closed=False)
    out = []
    # small legs on the inner (concave) side
    for t in (.2, .3, .4, .5, .58, .66):
        i = int(t * (len(c) - 1))
        (x0, y0), (x1, y1) = c[i - 1], c[i + 1]
        L = math.hypot(x1 - x0, y1 - y0)
        nx, ny = (y1 - y0) / L, -(x1 - x0) / L          # pointing into the curl
        nx, ny = -nx, -ny
        h = (ws[0] + (ws[1] - ws[0]) * t) / 2
        x, y = c[i]
        out.append(strip(art, [(x + nx * (h - 3), y + ny * (h - 3)), (x + nx * (h + 9) - 2, y + ny * (h + 9))], 2.6, 1.2,
                         m['shade']))
    out.append(strip(art, [(16, 46), (40, 20), (78, 12), (112, 20)], 1.8, .7, '#d8603a'))
    out.append(strip(art, [(14, 50), (30, 32), (60, 22), (98, 32)], 1.4, .6, '#d8603a'))
    fill = uball(art, m, 50, 38, 80)
    fan = [(68, 94), (52, 88), (40, 84), (34, 90), (40, 98), (34, 106), (40, 114), (54, 110), (68, 104)]
    out.append(path(sd(fan), fill))
    out.append(tone(art, fan, [(0, '#c04a24', .45), (.5, '#c04a24', 0)], (34, 100), (60, 100)))
    body = arm(ctrl, ws[0], ws[1], 3)
    out.append(path(sd(body), fill))
    out.append(coat(art, body, '#ffd0b0', hl=.45))
    out += _bands(art, ctrl, ws, (.32, .44, .56, .68, .8, .92), '#fff2e8', .75, 2.8)
    out += _bands(art, ctrl, ws, (.22,), '#b8441e', .45, 1.8)            # the back edge of the head shell
    out.append(path(sd([(14, 44), (6, 38), (2, 36), (8, 42), (12, 48)]), m['shade']))    # the rostrum
    out.append(strip(art, [(24, 46), (20, 42)], 2.6, 2.2, m['deep']))
    out += dot_eye(art, 19, 41, 3.2)
    return out


# ---------------------------------------------------------------- shell, coral, oyster

def spiral_shell(art):
    """A sea snail's spiral shell standing on its base: the spire stepping up to the top right, the big body whorl, a
    long pink aperture with a flared lip on the front, brown spiral bands following the whorls."""
    m = mat('#f3d9b4', hi='#fff8ec')
    out = [shadow(art, 66, 120, 42, 4, .2)]
    shell = [(90, 6), (95, 16), (99, 21), (103, 31), (107, 36), (111, 50), (114, 60), (115, 76), (109, 96), (96, 110),
             (84, 120), (75, 125), (72, 117), (52, 115), (32, 105), (18, 87), (16, 67), (24, 51), (38, 43), (50, 37), (57, 30),
             (64, 26), (71, 19), (79, 15), (85, 9)]
    out += solid(art, shell, m, (.42, .3), .85, '#fff4e0', hl=.4, dots=1)
    for a in ([(85, 12), (90, 16), (95, 17)], [(71, 21), (88, 28), (102, 30)], [(54, 33), (82, 44), (109, 46)]):
        out.append(soft_line(art, a, 1.8, '#9a6a3a', .6))
    for a, w in (([(77, 18), (92, 22), (99, 24)], 2.4), ([(60, 30), (84, 36), (105, 38)], 3.4),
                 ([(32, 52), (70, 60), (112, 62)], 4.5), ([(20, 76), (66, 82), (113, 80)], 5), ([(30, 98), (70, 102), (104, 98)], 4)):
        out.append(strip(art, a, w, w * .7, '#c47e3e', .55))
    lip = [(44, 48), (56, 56), (62, 74), (62, 96), (58, 110), (46, 116), (32, 110), (24, 94), (24, 74), (32, 56)]
    lip = [(x + 6, y) for x, y in lip]
    out.append(path(sd(lip), art.ball(mat('#fbe6d0', hi='#ffffff'), .4, .3, .85)))
    hole = [(43, 56), (52, 64), (55, 80), (54, 96), (49, 108), (40, 108), (33, 96), (31, 78), (35, 64)]
    hole = [(x + 6, y) for x, y in hole]
    out.append(path(sd(hole), art.rad([(0, '#a83a50'), (.45, '#de6e88'), (.8, '#f6aebe'), (1, '#ffd6de')], .62, .5, .65)))
    return out


def coral(art):
    """A branching coral (staghorn-like): one coral-pink mass forking upward into rounded tips, a few polyp dots."""
    m = mat('#ff7656', hi='#ffc8b0')
    fill = uball(art, m, 50, 40, 96)
    branches = [
        ([(64, 124), (62, 98), (64, 76)], 18, 13),
        ([(63, 98), (44, 82), (30, 62), (24, 40)], 12, 8),
        ([(33, 67), (18, 58), (12, 44)], 8, 7),
        ([(27, 50), (34, 30)], 7.5, 7),
        ([(64, 78), (57, 54), (55, 24)], 12, 8),
        ([(57, 52), (44, 40), (40, 22)], 8, 7),
        ([(64, 78), (80, 60), (90, 38), (92, 16)], 12, 8),
        ([(84, 52), (102, 46), (112, 30)], 8, 7),
        ([(63, 102), (86, 94), (104, 80), (114, 62)], 12, 8),
    ]
    out = [shadow(art, 64, 122, 30, 4, .22)]
    for c, w0, w1 in branches:
        out.append(path(sd(arm(c, w0, w1)), fill))
    for c, w0, w1 in branches[1:]:
        tip = c[-1]
        out.append(blob(art, tip[0] - 1, tip[1] - 1, 3.2, 3.2, '#fff0e8', .8))
    for x, y in ((48, 76), (40, 64), (60, 60), (84, 60), (96, 86), (62, 40), (88, 44), (30, 52), (70, 100)):
        out.append(circle(x, y, 1.6, '#c8442e', .55))
    out.append(blob(art, 64, 110, 10, 12, '#8a2a14', .3))
    return out


def oyster(art):
    """An opened oyster: the rough upper shell raised behind, the pearly inside of the lower cup, a white pearl."""
    rough = mat('#8f8478', hi='#d6ccc0')
    pearly = art.rad([(0, '#ffffff'), (.4, '#eef0fa'), (.7, '#dcd6f0'), (.9, '#c8d8ec'), (1, '#a8b4c8')], .45, .4, .7)
    out = [shadow(art, 64, 116, 48, 5, .22)]
    top = [(16, 72), (14, 54), (22, 34), (36, 20), (52, 12), (64, 10), (78, 12), (94, 20), (106, 34), (114, 54), (112, 72)]
    out += solid(art, top, rough, (.4, .3), .85, '#e0d8cc', hl=.3)
    inner = [(24, 70), (24, 54), (32, 38), (46, 26), (64, 21), (82, 26), (96, 38), (104, 54), (104, 70)]
    out.append(path(sd(inner), pearly))
    cup = [(10, 74), (16, 70), (24, 74), (34, 70), (44, 74), (54, 70), (64, 73), (74, 70), (84, 74), (94, 70), (104, 74),
           (112, 70), (118, 76), (112, 94), (96, 108), (76, 116), (52, 116), (32, 108), (16, 94)]
    out += solid(art, cup, rough, (.4, .2), .9, '#e0d8cc', hl=.25)
    for a in ([(22, 92), (64, 104), (106, 92)], [(34, 104), (64, 112), (94, 104)]):
        out.append(soft_line(art, a, 1.6, '#5a5048', .4))
    bowl = [(18, 76), (40, 72), (64, 72), (88, 72), (110, 76), (100, 90), (80, 98), (64, 99), (48, 98), (28, 90)]
    out.append(path(sd(bowl), art.rad([(0, '#ffffff'), (.5, '#e8e8f6'), (.85, '#cfd2ea'), (1, '#b0b8d0')], .5, .3, .7)))
    out.append(blob(art, 66, 90, 14, 4, '#6a6880', .35))
    out.append(circle(64, 82, 11, art.rad([(0, '#ffffff'), (.5, '#f6f2ee'), (.85, '#ddd6d4'), (1, '#c4bcc0')], .38, .32, .75)))
    out.append(ellipse(60, 77.5, 3.6, 2.4, WHITE, .9, -30))
    out.append(circle(69, 87, 2, '#f0e0f0', .6))
    return out


DRAW = {
    '1f40b': whale,
    '1f433': spouting_whale,
    '1f42c': dolphin,
    '1facd': orca,
    '1f988': shark,
    '1f9ad': seal,
    '1f41f': fish,
    '1f420': tropical_fish,
    '1f421': blowfish,
    '1f419': octopus,
    '1f991': squid,
    '1fabc': jellyfish,
    '1f980': crab,
    '1f99e': lobster,
    '1f990': shrimp,
    '1f41a': spiral_shell,
    '1fab8': coral,
    '1f9aa': oyster,
}
