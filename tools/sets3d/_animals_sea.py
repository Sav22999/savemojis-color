"""SavEmojis Color 3D (style B) — marine animals: whales, dolphin, orca, seal, fish, shark, octopus, shell, coral,
jellyfish, crab, lobster, shrimp, squid, oyster. Each body is one silhouette with one volume; fins and flukes flow out
of it, pale bellies and markings are soft tone areas inside it."""

import math

from sets3d._animals_k import *  # noqa: F401,F403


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
    return [path(sd(pts), art.lin([(0, '#ffffff', .95), (.45, '#a8dcff', .95), (1, '#3a9ae8', .95)], .3, 0, .7, 1))]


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
    for y in (79, 83, 87):
        out.append(soft_line(art, [(14, y - 3), (36, y + 1), (62, y + 1)], 1.6, '#4a7eae', .7))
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
    out += _water(art, [(47, 51), (42, 36), (32, 24), (20, 20), (10, 26), (14, 14), (28, 8), (42, 12), (52, 30), (55, 49)])
    out += _water(art, [(50, 50), (54, 30), (64, 14), (80, 8), (94, 14), (96, 26), (86, 20), (72, 22), (60, 36), (55, 51)])
    out += _water(art, [(49, 50), (48, 30), (51, 8), (56, 30), (54, 50)])
    for x, y, r in ((8, 40, 3.4), (100, 36, 3.4), (30, 34, 2.4)):
        out += tear3d(art, x, y, r * 1.2)
    return out


def dolphin(art):
    """A grey bottlenose dolphin leaping in an arc, the beak to the left."""
    grey = mat('#6f8ca8', hi='#c4d8ea')
    out = []
    body = [(2, 61), (10, 57.5), (17, 55), (21, 48), (30, 40), (44, 34), (57, 31), (63, 19), (72, 7), (79, 5), (76, 20),
            (78, 34),
            (92, 40), (104, 50), (112, 62), (116, 72), (118, 80), (123, 85), (127, 92), (121, 94), (115, 89), (110, 96),
            (103, 96), (106, 88), (109, 80), (107, 70), (100, 61), (88, 55), (76, 55), (68, 60), (62, 70), (56, 74), (56, 65),
            (57, 59), (44, 61), (30, 63), (18, 64), (6, 63)]
    out += solid(art, body, grey, (.38, .25), .85, '#c8e4ff', hl=.4, dots=1)
    out.append(rtone(art, body, '#f4f8fb', 1, (44, 63), 36, mid=.7, sy=.26, rot=-6))       # the pale belly
    out.append(rtone(art, body, '#3a5470', .35, (62, 68), 9))      # the flipper turns into the shade
    out += dot_eye(art, 29, 50, 2.8)
    out.append(soft_line(art, [(3, 61.5), (14, 60.5), (24, 59)], 1.5, '#2a4058', .8))
    out.append(soft_line(art, [(17, 55), (20, 51), (22, 47)], 1.4, '#3a5470', .45))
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
    out.append(path(sd([(10, 79), (24, 80), (42, 82), (58, 80), (72, 78), (86, 72), (96, 70), (90, 80), (70, 89), (44, 92),
                        (24, 88)]), art.ball(white, .4, .3, .9)))
    out.append(path(sd([(28, 64), (36, 58), (48, 57), (58, 62), (46, 66)]), art.ball(white, .4, .3, .9)))
    out.append(path(sd([(76, 53), (88, 56), (98, 60), (86, 63)]), '#b4bcc8', .75))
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
    body = [(4, 66), (14, 58), (34, 52), (52, 50), (58, 42), (64, 24), (71, 12), (75, 14), (74, 34), (78, 50), (96, 55),
            (108, 58), (114, 48), (120, 34), (126, 28), (125, 44), (121, 60), (126, 76), (121, 79), (112, 69), (102, 69),
            (88, 75), (70, 79), (62, 80), (56, 92), (48, 99), (45, 92), (47, 81), (34, 80), (18, 76), (8, 71)]
    out += solid(art, body, grey, (.38, .3), .85, '#c8dcf0', hl=.4)
    out.append(rtone(art, body, '#f4f7fa', 1, (40, 75), 34, mid=.7, sy=.22, rot=4))
    for x in (35, 40, 45):
        out.append(soft_line(art, [(x - 1, 58), (x + 1, 64), (x, 71)], 1.6, '#2e4254', .7))
    out += dot_eye(art, 20, 61, 2.3, '#000000')
    out.append(path(sd([(8, 70), (18, 72), (30, 71), (22, 78), (12, 76)]), art.lin([(0, '#6a2a34'), (1, '#2a0c12')])))
    for x, y in ((11, 70.6), (15.5, 71.5), (20, 71.8), (24.5, 71.5)):
        out.append(path(poly_d([(x - 1.8, y), (x + 1.8, y + .2), (x, y + 3.6)]), '#ffffff'))
    for x, y in ((14, 76), (18.5, 77), (23, 76.4)):
        out.append(path(poly_d([(x - 1.6, y), (x + 1.6, y), (x, y - 3)]), '#ffffff'))
    return out


def seal(art):
    """A grey harbour seal lying on its belly, the head raised to the left, flippers out."""
    grey = mat('#8d98a4', hi='#d4dde6')
    out = [shadow(art, 66, 98, 54, 5, .22)]
    body = [(10, 58), (12, 48), (20, 38), (32, 34), (42, 38), (50, 48), (70, 56), (92, 64), (108, 70), (116, 66),
            (127, 58), (126, 70), (120, 78), (127, 88), (124, 95), (112, 88), (104, 86), (88, 92), (64, 94), (56, 96),
            (48, 104), (32, 106), (30, 100), (36, 92), (28, 84), (18, 74), (12, 66)]
    out += solid(art, body, grey, (.36, .26), .85, '#d4e4f4', hl=.4)
    out.append(rtone(art, body, '#eef2f5', .85, (60, 90), 34, mid=.6, sy=.25))
    for x, y, r in ((62, 64, 2.4), (78, 70, 2), (90, 74, 2.6), (70, 78, 1.8), (100, 76, 1.8)):
        out.append(blob(art, x, y, r * 1.4, r, '#56606c', .4))
    out.append(rtone(art, body, '#3a4450', .45, (42, 98), 11))
    for x in (34, 39, 44):
        out.append(blob(art, x, 103, 1.4, 1, '#2a3038', .7))
    out += dot_eye(art, 26, 46, 4.2)
    out.append(path(sd([(10, 54), (14, 52), (16, 56), (12, 57)]), '#2a2a30'))
    for x, y in ((18, 58), (21, 56), (21, 60)):
        out.append(circle(x, y, .9, '#4a525c'))
    out += whiskers(art, 16, 59, 3, 20, '#ffffff', '#2a323c', (-6, 2, 9), 2.6, 1.5)
    return out


# ---------------------------------------------------------------- fish

def fish(art):
    """A plain blue fish swimming left: oval body, fan tail, dorsal and anal fins, gill arc."""
    blue = mat('#3a8ade', hi='#a8d8ff')
    out = []
    body = [(8, 64), (16, 52), (32, 44), (44, 41), (50, 36), (56, 26), (64, 19), (74, 19), (82, 27), (88, 39), (94, 45),
            (100, 50), (106, 56), (114, 44), (124, 32), (127, 48), (121, 64), (127, 80), (124, 96), (114, 84), (106, 72),
            (98, 80), (88, 87), (80, 97), (68, 98), (62, 89), (44, 88), (26, 84), (14, 76), (8, 70)]
    out += solid(art, body, blue, (.36, .28), .85, '#a8dcff', hl=.45, dots=1)
    out.append(rtone(art, body, '#d8efff', .9, (52, 80), 34, mid=.6, sy=.3))
    # the fins a little deeper at their edges, a few soft rays on the tail
    out.append(tone(art, body, [(0, '#1a4e9e', 0), (.8, '#1a4e9e', 0), (.86, '#1a4e9e', .7), (1, '#143e86', .85)],
                    (60, 60), (127, 60)))
    out.append(tone(art, body, [(0, '#1a4e9e', .8), (.3, '#1a4e9e', .45), (.48, '#1a4e9e', 0)], (70, 19), (70, 48)))
    out.append(tone(art, body, [(0, '#1a4e9e', .8), (.4, '#1a4e9e', 0)], (72, 98), (72, 84)))
    for a, b in (((110, 56), (121, 40)), ((110, 64), (117, 64)), ((110, 72), (120, 88)), ((62, 24), (64, 40)),
                 ((72, 22), (72, 40)), ((70, 95), (70, 88))):
        out.append(soft_line(art, [a, b], 1.3, '#a8d4ff', .55))
    pec = [(42, 67), (50, 64), (59, 67), (64, 74), (56, 74), (46, 72)]
    out.append(path(sd(pec), art.lin([(0, '#2a6ac0', .5), (.5, '#1a4e9e', .85), (1, '#143e86', .9)], 0, 0, 1, .4)))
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
    out.append(path(sd(body), art.rad([(0, '#ffffff', 0), (.47, '#ffffff', 0), (.48, '#ffffff', .9), (.5, '#ffffff', .9),
                                       (.505, '#1a5ae0'), (.58, '#102a90'), (.585, '#ffffff', .9), (.605, '#ffffff', .9),
                                       (.615, '#ffffff', 0), (.79, '#ffffff', 0), (.8, '#ffffff', .9), (.815, '#ffffff', .9),
                                       (.82, '#16161e'), (.9, '#16161e'), (.905, '#ffffff', .9), (.92, '#ffffff', .9),
                                       (.93, '#ffffff', 0)], 190, 60, 190, user=True)))
    # the soft dorsal and anal fins a tone deeper at their edges, the tail a little translucent
    out.append(tone(art, body, [(0, '#e88a10', .6), (.3, '#e88a10', 0)], (70, 17), (70, 46)))
    out.append(tone(art, body, [(0, '#e88a10', .6), (.3, '#e88a10', 0)], (74, 101), (74, 76)))
    out.append(tone(art, body, [(0, '#ffffff', 0), (.84, '#ffffff', 0), (.9, '#fff4c0', .55), (1, '#ffe680', .3)],
                    (60, 60), (126, 60)))
    # the eye sits in the black band: a pale ring and a golden iris make it read on the black
    out.append(circle(27, 56, 6.4, art.rad([(0, '#fff6d0'), (.7, '#ffe680'), (1, '#e0a020')], .4, .35, .7)))
    out += round_eye(art, 27, 56, 4.6, '#f0b820', '#fff0a0', .55)
    out.append(soft_line(art, [(4, 63.5), (8, 64), (11, 63.5)], 1.3, '#7a4a08', .7))
    return out


def blowfish(art):
    """A puffed-up blowfish: a ball covered in short spines, big eyes, a small round mouth, little fins."""
    sand = mat('#e6c35a', hi='#fff2b0')
    cx, cy, r = 61, 63, 41
    pts = []
    n = 19
    for i in range(n):
        a = 180 + i * 360 / n
        if -25 < ((a + 180) % 360) - 180 < 25:              # the tail fin replaces the spines at the back
            continue
        pts += [polar(cx, cy, r, a - 6), polar(cx, cy, r + 12, a), polar(cx, cy, r, a + 6)]
    tail_i = next(i for i, p in enumerate(pts) if p[1] > cy and p[0] > cx)
    tail = [(cx + r - 3, cy + 10), (114, 80), (122, 84), (127, 74), (126, 62), (127, 50), (122, 40), (114, 44),
            (cx + r - 3, cy - 10)]
    spiny = pts[:tail_i] + [tail[0], tail[-1]] + pts[tail_i:]          # the outline without the tail fin
    pts = pts[:tail_i] + tail + pts[tail_i:]
    out = [shadow(art, 62, 118, 36, 4, .18)]
    out += solid(art, pts, sand, (.36, .28), .8, '#fff0b0', hl=.45, k=.6)
    out.append(rtone(art, pts, '#fbf4dc', .95, (58, 92), 34, mid=.6, sy=.45))
    for x, y, rr in ((60, 30, 3.2), (78, 38, 2.8), (90, 54, 3), (70, 52, 2.4), (44, 34, 2.4)):
        out.append(blob(art, x, y, rr * 1.3, rr * 1.2, '#8a5a1a', .55))
    out.append(tone(art, pts, [(0, '#c89020', 0), (.6, '#c89020', 0), (1, '#c89020', .5)], (100, 62), (127, 62)))
    # the spines darken toward their tips
    out.append(path(sd(spiny, .6), art.rad([(0, '#7a4a10', 0), (.8, '#7a4a10', 0), (.9, '#8a5a18', .55),
                                          (1, '#5a3008', .9)], cx, cy, r + 12, user=True)))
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
        [(44, 72), (28, 82), (12, 86), (4, 76), (10, 68), (17, 72)],
        [(50, 78), (36, 96), (20, 110), (8, 106), (10, 96), (17, 98)],
        [(58, 80), (52, 102), (44, 118), (32, 122), (28, 112), (35, 110)],
        [(68, 80), (72, 102), (82, 116), (94, 118), (96, 108), (89, 107)],
        [(76, 78), (92, 94), (108, 104), (119, 98), (117, 88), (110, 90)],
        [(84, 72), (100, 80), (116, 82), (124, 72), (118, 64), (112, 68)],
    ]
    out = [shadow(art, 64, 120, 46, 4, .16)]
    back = [(52, 76), (60, 96), (64, 108), (70, 96), (76, 76)]
    out.append(path(sd(arm(back, 14, 6)), deeper(m['base'], .25)))
    for a in arms:
        out.append(path(sd(arm(a, 18, 5)), fill))
    mantle = [(64, 6), (88, 10), (100, 28), (100, 50), (94, 66), (84, 78), (64, 84), (44, 78), (34, 66), (28, 50), (28, 28),
              (40, 10)]
    out.append(path(sd(mantle), fill))
    out.append(coat(art, mantle, '#ffc0a0', hl=.45))
    # suckers on the curled tips (pale, a few only)
    for x, y, r in ((7, 79, 2.6), (13, 84, 2.3), (20, 86, 2), (11, 101, 2.6), (17, 106, 2.3), (25, 105, 2),
                    (31, 116, 2.6), (38, 119, 2.3), (44, 114, 2), (92, 113, 2.6), (86, 115, 2.3), (80, 111, 2),
                    (117, 94, 2.6), (112, 100, 2.3), (104, 101, 2), (121, 69, 2.6), (122, 76, 2.3), (116, 80, 2)):
        out.append(circle(x, y, r, '#b8442a', .55))
        out.append(circle(x - .3, y - .3, r * .72, '#ffe0d0'))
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
    tent = [[(58, 84), (40, 104), (20, 112), (10, 108)], [(70, 84), (88, 104), (108, 112), (118, 108)]]
    for t in tent:
        out.append(path(sd(arm(t, 7, 4.5)), deeper(m['base'], .12)))
    for x, y, r in ((9, 108, -20), (119, 108, 20)):
        out.append(ellipse(x, y, 8.5, 5.5, art.ball(m, .4, .3, .8), rot=r))
        for k in (-1, 0, 1):
            out.append(circle(x + k * 3.4 * (1 if r < 0 else 1), y + 1.5 - k * 1.2 * (1 if r < 0 else -1), 1.2, '#ffe0d6'))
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
    for x0, x1 in ((24, 14), (34, 28), (46, 42), (82, 86), (94, 100), (104, 114)):
        out.append(strip(art, [(x0, 60), (x0 - 5, 82), (x1 + 5, 102), (x1, 124)], 3, 1.2, '#b47ef0', .85))
    # frilly oral arms
    for c, w in (([(54, 64), (48, 82), (56, 98), (50, 116)], 9), ([(74, 64), (80, 82), (72, 98), (78, 114)], 9),
                 ([(64, 66), (64, 86), (62, 104)], 7)):
        out.append(path(sd(arm(c, w * 1.25, 3.5)), art.lin([(0, '#eab0ff', .95), (1, '#9a62e6', .9)])))
    bell = [(64, 6), (90, 10), (110, 28), (118, 50), (114, 64), (104, 61), (94, 67), (84, 62), (74, 68), (64, 63), (54, 68),
            (44, 62), (34, 67), (24, 61), (14, 64), (10, 50), (18, 28), (38, 10)]
    out.append(path(sd(bell), art.rad([(0, '#f6e4ff', .97), (.35, '#d6a8ff', .95), (.75, '#a674ee', .95),
                                       (1, '#8050d8', .97)], .42, .3, .8)))
    out.append(coat(art, bell, '#f0d8ff', hl=.5))
    # the four soft rings of the moon jelly seen through the bell
    for x, y in ((48, 40), (64, 35), (80, 40)):
        out.append(blob(art, x, y, 8, 6, '#ff9ad8', .65))
    out.append(blob(art, 64, 58, 40, 5, '#6a3ab8', .35))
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
        claw = X([(30, 52), (14, 49), (5, 37), (5, 22), (11, 9), (18, 1), (23, 7), (22, 20), (28, 23), (31, 11), (37, 3),
                  (42, 9), (42, 26), (38, 42)], s)
        out.append(path(sd(claw), fill))
        out.append(coat(art, claw, '#ffc0a0', hl=.4, dots=1))
        out.append(soft_line(art, X([(23, 9), (24, 18), (28, 22)], s), 1.6, '#7a1e08', .55))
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
        out.append(strip(art, X([(60, 30), (56, 16), (60, 4)], s), 1.8, .8, m['deep']))
        for i, y in enumerate((50, 56, 62, 68)):
            out.append(strip(art, X([(72, y), (82, y + 3 + i), (86, y + 10 + i * 2)], s), 3, 1.6, m['shade']))
        out.append(path(sd(X([(72, 40), (84, 36), (94, 30), (96, 36), (86, 44), (74, 48)], s)), fill))       # the arm
        claw = X([(90, 36), (100, 44), (113, 42), (122, 30), (127, 14), (125, 2), (117, 2), (116, 16), (111, 23), (108, 12),
                  (103, 2), (95, 5), (92, 20), (88, 28)], s)
        out.append(path(sd(claw), fill))
        out.append(coat(art, claw, '#ffb090', hl=.4, dots=1))
        out.append(soft_line(art, X([(116, 5), (113, 16), (110, 22)], s), 1.6, '#6a1006', .55))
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
    """A cooked shrimp curled on its side, head to the left: the carapace with its serrated rostrum pointing forward
    above the stalked black eye, the flat antennal scale, two long antennae sweeping back, five thin walking legs
    under the head, swimmerets under the curled abdomen, pale bands on the segments, the tail fan."""
    m = mat('#f4865a', hi='#ffd2b4')
    ctrl = [(30, 52), (46, 42), (64, 36), (86, 44), (100, 62), (97, 84), (83, 98), (65, 102)]
    ws = (32, 13)
    c = smooth_pts(ctrl, 8, closed=False)
    fill = uball(art, m, 54, 40, 82)
    legc = m['shade']
    out = []
    # swimmerets on the inner side of the curl
    for t in (.32, .44, .56, .68):
        i = int(t * (len(c) - 1))
        (x0, y0), (x1, y1) = c[i - 1], c[i + 1]
        L = math.hypot(x1 - x0, y1 - y0)
        nx, ny = -(y1 - y0) / L, (x1 - x0) / L
        h = (ws[0] + (ws[1] - ws[0]) * t) / 2
        x, y = c[i]
        out.append(strip(art, [(x + nx * (h - 3), y + ny * (h - 3)), (x + nx * (h + 7) - 2, y + ny * (h + 7))], 2.6, 1.4,
                         legc))
    # walking legs under the head, jointed, reaching down and forward
    for x in (20, 26, 32, 38, 44):
        out.append(strip(art, [(x, 60), (x - 3, 70), (x - 8, 76)], 1.8, 1, legc))
    # the antennae: two long whips from the front of the head sweeping back over the body
    out.append(strip(art, [(8, 52), (4, 34), (20, 12), (62, 4), (112, 10)], 2.6, 1, '#c8402a'))
    out.append(strip(art, [(9, 54), (8, 38), (26, 22), (68, 15), (106, 24)], 2.2, .9, '#c8402a'))
    fan = [(70, 96), (54, 90), (42, 86), (36, 92), (42, 100), (36, 108), (42, 116), (56, 112), (70, 106)]
    out.append(path(sd(fan), fill))
    out.append(tone(art, fan, [(0, '#c04a24', .45), (.5, '#c04a24', 0)], (36, 102), (62, 102)))
    body = arm(ctrl, ws[0], ws[1], 3)
    out.append(path(sd(body), fill))
    # the carapace over the head and thorax, its back edge a soft groove
    cara = [(10, 50), (16, 42), (28, 37), (42, 36), (50, 40), (52, 50), (48, 60), (36, 64), (22, 63), (12, 58)]
    out.append(path(sd(cara), fill))
    out.append(coat(art, body, '#ffd0b0', hl=.4))
    out.append(coat(art, cara, '#ffd0b0', hl=.4))
    out.append(soft_line(art, [(50, 38), (54, 50), (50, 62)], 2.2, '#b8441e', .5))
    out += _bands(art, ctrl, ws, (.36, .48, .6, .72, .84, .95), '#fff2e8', .75, 2.8)
    # the serrated rostrum running forward from the top of the carapace, above the eye
    ros = [(30, 38), (22, 36), (20, 33), (17, 35), (14, 31), (11, 33), (8, 29), (4, 29), (0, 30), (7, 34), (14, 39),
           (22, 41)]
    out.append(path(sd(ros, .6), art.lin([(0, m['shade']), (1, m['base'])], 0, 0, 1, 1)))
    # the flat antennal scale below the eye
    out.append(path(sd([(14, 50), (6, 47), (1, 49), (5, 53), (13, 54)]), art.lin([(0, '#ffc8a8'), (1, '#e87850')])))
    # the stalked black eye
    out.append(strip(art, [(20, 46), (14, 43)], 3.2, 2.6, m['deep']))
    out += dot_eye(art, 12, 42.5, 3.4)
    return out


# ---------------------------------------------------------------- shell, coral, oyster

def spiral_shell(art):
    """A sea snail's spiral shell (a whelk) lying tilted, the apex up to the right: the whorls of the spire step up
    and taper, each one a bulge with a winding suture under it; the big body whorl ends in a flared lip that makes the
    left edge of the silhouette, the pink aperture opening inside it, the siphonal canal at the bottom."""
    m = mat('#f3d9b4', hi='#fff8ec', deep='#a8794a')
    # drawn upright in a local frame (apex at the top, axis x = 0), then turned and fitted into the tile
    # a right-handed (dextral) shell: seen with the aperture in front, it opens on the right of the axis
    ang = math.radians(-16)
    ca, sa = math.cos(ang), math.sin(ang)

    def T(pts):
        return [(62 + (-x * ca - y * sa), 63 + (-x * sa + y * ca)) for x, y in pts]

    right = [(0, -61), (5, -56), (7.5, -51), (7.6, -48), (13, -45), (16.5, -40), (16.6, -35.5), (24, -30), (28.5, -23),
             (28.6, -18), (38, -12), (44, -2), (46, 12), (43, 26), (35, 39), (22, 49), (9, 56), (4, 62)]
    left = [(-1, 60), (-12, 56), (-28, 50), (-41, 38), (-48, 22), (-49, 6), (-44, -7), (-34, -13), (-28.6, -18),
            (-28.5, -23), (-24, -30), (-16.6, -35.5), (-16.5, -40), (-13, -45), (-7.6, -48), (-7.5, -51), (-5, -56)]
    shell = T(right + left)
    out = [shadow(art, 60, 118, 40, 4, .2)]
    out += solid(art, shell, m, (.42, .3), .85, glass=False)
    # whorls: each one shaded just under its suture (the groove) and lit on its bulge
    sutures = [(-48, 7.6, 2.5), (-35.5, 16.6, 4), (-18, 28.6, 6)]
    for y, hw, sag in sutures[:3]:
        groove = [(-hw * .97, y), (-hw * .5, y + sag * .8), (0, y + sag + 1), (hw * .5, y + sag * .9), (hw * .97, y + 1.5)]
        out.append(soft_line(art, T(groove), 2.4, '#7a4a20', .7))
        out.append(rtone(art, shell, '#8a5a2a', .38, T([(0, y + sag + 4)])[0], hw * .9, sx=1, sy=.35, rot=-16 - 6))
        out.append(rtone(art, shell, WHITE, .45, T([(-hw * .25, y - 5)])[0], hw * .7, sx=1, sy=.3, rot=-16 - 6))
    # brown spiral bands winding round the body whorl (they run under the lip)
    for y, sag, w in ((-6, 5, 5), (12, 6, 6), (30, 5, 5.5)):
        band = T([(-46, y - 3), (-10, y + sag), (20, y + sag + 1), (44, y + 1)])
        out.append(path(poly_d(r1(clip(strip_pts(smooth_pts(band, 5, closed=False), w, w * .8),
                                       T(ellipse_pts(0, 15, 43, 42, 40))))), '#b0662a', .55))
    out.append(rtone(art, shell, '#6a3e1a', .4, T([(-30, 34)])[0], 40, mid=.6))
    out.append(coat(art, shell, '#fff4e0', hl=.38))
    # the flared outer lip: a pale rim along the left edge of the body whorl, rolling into the aperture
    lip = T([(-49, 4), (-44, -8), (-30, -12), (-14, -6), (-6, 8), (-4, 28), (-8, 46), (-14, 56), (-30, 50),
             (-43, 38), (-49, 22)])
    out.append(path(sd(lip), art.rad([(0, '#ffffff'), (.6, '#fbe8d4'), (1, '#e8c8a4')], .35, .3, .8)))
    hole = T([(-40, 4), (-32, -4), (-20, -2), (-12, 10), (-10, 28), (-13, 44), (-18, 50), (-28, 44), (-37, 32),
              (-41, 18)])
    out.append(path(sd(hole), art.rad([(0, '#9a3048'), (.4, '#d4627e'), (.8, '#f4a8b8'), (1, '#ffd6de')], .62, .55, .7)))
    out.append(rtone(art, hole, '#5a1424', .35, T([(-14, 20)])[0], 16, sx=.5, rot=-16))
    return out


def coral(art):
    """A branching coral (staghorn-like): one coral-pink mass forking upward into rounded tips, a few polyp dots."""
    m = mat('#ff6a48', hi='#ffc4a8')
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
        out.append(path(sd(arm(c, w0 * 1.25, w1 * 1.3)), fill))
    for c, w0, w1 in branches[1:]:
        tip = c[-1]
        out.append(blob(art, tip[0] - 1, tip[1] - 1, 3.2, 3.2, '#fff0e8', .8))
    for x, y in ((48, 76), (40, 64), (60, 60), (84, 60), (96, 86), (62, 40), (88, 44), (30, 52), (70, 100)):
        out.append(circle(x, y, 1.6, '#c8442e', .55))
    out.append(blob(art, 64, 110, 10, 12, '#8a2a14', .3))
    return out


def oyster(art):
    """An opened oyster: the upper shell raised behind, rough and layered outside, nacre inside; the lower cup with its
    layered lip; the pearly flesh in it and on it a big lustrous pearl with a soft pink sheen."""
    rough = mat('#8d8276', hi='#d4cabe')
    nacre = art.rad([(0, '#ffffff'), (.35, '#f0f0fa'), (.6, '#dcd8f2'), (.8, '#d2e4ee'), (.92, '#e8d8ea'), (1, '#a8b0c8')],
                    .45, .45, .7)
    out = [shadow(art, 64, 118, 50, 5, .22)]
    top = [(14, 74), (12, 54), (20, 34), (34, 18), (50, 10), (64, 8), (78, 10), (94, 18), (108, 34), (116, 54), (114, 74)]
    out += solid(art, top, rough, (.4, .3), .85, '#e0d8cc', hl=.25)
    # the layers of the upper shell's edge: wavy bands following its outline
    for k, col, op in ((.9, '#6a5e54', .5), (.8, '#b0a698', .5)):
        band = [(64 + (x - 64) * k, 74 + (y - 74) * k) for x, y in top]
        out.append(path(sd(band), col, op))
    inner = [(24, 72), (24, 54), (32, 38), (46, 26), (64, 21), (82, 26), (96, 38), (104, 54), (104, 72)]
    out.append(path(sd(inner), nacre))
    cup = [(8, 76), (16, 71), (24, 75), (34, 71), (44, 75), (54, 71), (64, 74), (74, 71), (84, 75), (94, 71), (104, 75),
           (112, 71), (120, 77), (114, 95), (98, 109), (76, 117), (52, 117), (30, 109), (14, 95)]
    out += solid(art, cup, rough, (.4, .2), .9, '#e0d8cc', hl=.2)
    for a, op in (([(16, 86), (64, 98), (112, 86)], .45), ([(30, 104), (64, 114), (98, 104)], .4)):
        out.append(soft_line(art, a, 1.8, '#5a5048', op))
    out.append(strip(art, [(18, 92), (64, 104), (110, 92)], 3, 2, '#c4baae', .5))
    bowl = [(16, 78), (40, 74), (64, 74), (88, 74), (112, 78), (102, 92), (82, 100), (64, 101), (46, 100), (26, 92)]
    out.append(path(sd(bowl), art.rad([(0, '#ffffff'), (.5, '#ececf6'), (.85, '#d4d6ec'), (1, '#b4bad2')], .5, .3, .7)))
    # the pearly flesh: a soft ruffled grey-cream body in the cup
    flesh = [(30, 84), (38, 78), (50, 80), (60, 77), (72, 80), (84, 77), (96, 82), (94, 90), (82, 96), (64, 97), (46, 96),
             (34, 91)]
    out.append(path(sd(flesh), art.rad([(0, '#f6efe6'), (.6, '#e2d8d2'), (1, '#bcb0b4')], .45, .35, .7)))
    out.append(soft_line(art, [(36, 88), (64, 93), (92, 87)], 1.4, '#a8989c', .45))
    # the pearl: white with a pink sheen, a soft contact shadow, one bright reflection
    out.append(ellipse(66, 93, 21, 5, art.fade('#4a3a48', .45)))
    out.append(circle(64, 75, 19, art.rad([(0, '#ffffff'), (.3, '#fdf8f6'), (.65, '#f6dfe4'), (.88, '#d8bcc8'),
                                           (1, '#b89cac')], .38, .32, .78)))
    out.append(circle(64, 75, 19, art.rad([(0, '#ffc0d4', 0), (.68, '#ffc0d4', 0), (.9, '#ffaac4', .45),
                                           (1, '#e890b0', .3)], .5, .5, .5)))
    out.append(ellipse(57, 67.5, 6, 3.8, WHITE, .95, -30))
    out.append(circle(72, 83, 2.6, '#ffe8f0', .75))
    return out


# drawings that touched the tile edge: scaled and moved to sit about 2 units inside it (animals.py merges this)
FIT = {
    '1f40b': (1, -3, 0),
    '1f9ad': (.94, 5.8, 4.2),
    '1f419': (.947, 3.4, 4.6),
    '1f99e': (.976, 1.5, 2.5),
}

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
