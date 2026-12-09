"""SavEmojis Color 3D (style B) — mammals, part B: camels, llama, giraffe, elephant, mammoth, rhino, hippo, small
mammals, bat, sloth, otter, skunk, kangaroo, badger, paw prints. Full-body animals face left; the near body, legs,
neck, head and tail are ONE silhouette with one volume; the far legs are one deeper shape behind it."""

from sets3d_b._animals_k import *  # noqa: F401,F403


def far(art, pts, m, k=1.0):
    """A far limb (behind the body): one shape, two tones deeper, no glass."""
    dm = dict(m)
    for key in dm:
        dm[key] = deeper(dm[key], .22)
    return path(sd(pts, k), art.ball(dm, .4, .3, .9))


def leg(pts, ws):
    return limb(pts, ws)


# ---------------------------------------------------------------- camels and llama

def camel(art):
    """Dromedary: one tall hump, long thin legs with knobby knees, a long S neck, small head with drooping lips."""
    m = mat('#d4a35e', hi='#f6d8a0')
    out = [shadow(art, 70, 118, 46, 4)]
    out.append(far(art, leg([(58, 76), (60, 96), (60, 115)], [10, 6, 6.5]), m))
    out.append(far(art, leg([(84, 74), (86, 96), (84, 115)], [12, 6.5, 6.5]), m))
    body = [(8, 41), (10, 34), (17, 29), (25, 27), (29, 22), (32, 25), (34, 31), (37, 40), (43, 50), (51, 52), (57, 42),
            (68, 27), (82, 31), (93, 45), (103, 53), (107, 57), (110, 64), (111, 76), (108, 77), (106, 66), (102, 72), (99, 80),
            (97, 96), (96, 112), (99, 118), (89, 118), (90, 104), (90, 92), (86, 82), (70, 84), (56, 81), (50, 86),
            (48, 100), (48, 113), (50, 118), (39, 118), (40, 112), (40, 99), (38, 86), (38, 74), (33, 63), (26, 52), (20, 46),
            (13, 47), (8, 45)]
    out += solid(art, body, m, (.5, .28), .7, '#ffd890', hl=.4)
    out.append(rtone(art, body, '#7a4a18', .35, (70, 86), 26, sy=.5))           # belly shade
    for x, y in ((44, 100), (93, 98)):
        out.append(blob(art, x + 1, y, 4, 3, '#8a5a24', .22))                     # knobby knees
    out.append(blob(art, 70, 40, 12, 8, '#fff0c8', .3))
    out += dot_eye(art, 22, 33, 2.2)
    out.append(path(sd([(17, 31), (22, 29.5), (26, 31.5), (22, 30.8)]), '#7a4a18', .8))   # heavy lid
    out.append(strip(art, [(10, 36), (13, 37.5)], 1.6, .8, '#5a3410'))
    out.append(strip(art, [(9, 43), (14, 44), (18, 43)], 1.4, .6, '#6a4018', .7))
    return out


def two_hump_camel(art):
    """Bactrian camel: darker brown, two humps, shorter sturdier legs, shaggy wool on the neck, the humps and the
    upper legs."""
    m = mat('#a87240', hi='#e0b07a')
    wool = mat('#7e5028', hi='#b88458')
    out = [shadow(art, 68, 118, 46, 4)]
    out.append(far(art, leg([(56, 80), (57, 98), (57, 115)], [12, 7.5, 8]), m))
    out.append(far(art, leg([(86, 78), (88, 98), (86, 115)], [13, 7.5, 8]), m))
    body = [(8, 37), (10, 30), (17, 26), (25, 25), (28, 19), (31, 23), (33, 29), (35, 38), (39, 48), (46, 52), (50, 42),
            (56, 30), (63, 32), (68, 42), (73, 44), (78, 32), (86, 30), (93, 40), (102, 52), (108, 60), (111, 68),
            (109, 78), (106, 70), (102, 76), (99, 84), (97, 100), (96, 113), (99, 118), (88, 118), (90, 104), (89, 92),
            (85, 86), (68, 88), (54, 85), (49, 90), (47, 102), (47, 114), (49, 118), (37, 118), (39, 112), (39, 100),
            (36, 88), (37, 78), (33, 70), (32, 62), (28, 54), (24, 47), (19, 43), (12, 43), (8, 41)]
    out += solid(art, body, m, (.45, .28), .72, '#f0c088', hl=.4)
    out.append(rtone(art, body, '#4a2a10', .35, (70, 90), 26, sy=.5))
    # shaggy wool: on the humps' tops, a beard down the front of the neck, tufts on the upper front leg
    out.append(path(sd([(52, 40), (56, 30), (63, 32), (66, 40), (60, 38)]), art.ball(wool, .4, .3, .9)))
    out.append(path(sd([(76, 38), (79, 32), (86, 30), (92, 38), (85, 36)]), art.ball(wool, .4, .3, .9)))
    out.append(path(sd([(26, 49), (31, 55), (35, 64), (37, 74), (40, 84), (36, 88), (33, 80), (30, 70), (28, 60),
                        (24, 52)]), art.ball(wool, .4, .3, .9)))
    out.append(path(sd([(26, 25), (30, 21), (34, 28), (35, 36), (31, 32)]), art.ball(wool, .4, .3, .9)))
    out += dot_eye(art, 21, 30, 2.2)
    out.append(path(sd([(16, 28), (21, 26.5), (25, 28.5), (21, 27.8)]), '#4a2a10', .8))
    out.append(strip(art, [(10, 32), (13, 33.5)], 1.6, .8, '#3a2010'))
    out.append(strip(art, [(9, 39), (14, 40), (18, 39)], 1.4, .6, '#4a2a10', .7))
    return out


def llama(art):
    """Llama: a warm cream woolly coat (strong warm shade so it reads on white), the long upright woolly neck, the
    banana-shaped ears curving towards each other, a light-brown face, the body edge in soft wool lobes, slim legs."""
    m = mat('#e6cc9a', hi='#fff8e8')
    m['shade'], m['deep'], m['bounce'] = '#b88c54', '#7a5630', '#b0905e'
    out = [shadow(art, 72, 119, 40, 4)]
    out.append(far(art, leg([(56, 84), (57, 100), (56, 116)], [9, 5.5, 6]), m))
    out.append(far(art, leg([(91, 84), (93, 100), (91, 116)], [10, 5.5, 6]), m))
    body = [(15, 31), (17, 23), (24, 17), (24, 9), (27, 2), (31, 6), (30, 14), (35, 13), (37, 5), (41, 1), (43, 7),
            (40, 17), (43, 26), (45, 37), (46, 48), (51, 54), (57, 51), (65, 55), (73, 51), (81, 55), (89, 51), (97, 55),
            (105, 52), (111, 50), (116, 55), (113, 63), (109, 66), (108, 77), (103, 86), (100, 92), (99, 104), (99, 114),
            (101, 119), (93, 119), (93, 104), (92, 93), (86, 90), (78, 92), (70, 89), (62, 92), (54, 89), (50, 92), (48, 102),
            (48, 114), (50, 119), (42, 119), (42, 112), (42, 100), (40, 89), (35, 82), (36, 74), (32, 68), (33, 60),
            (29, 52), (30, 44), (26, 39), (19, 39), (14, 36)]
    out += solid(art, body, m, (.42, .3), .78, '#fff0d0', hl=.4)
    out.append(rtone(art, body, '#6a4a28', .35, (76, 92), 26, sy=.5))
    out.append(rtone(art, body, '#6a4a28', .25, (110, 70), 14))
    out.append(rtone(art, body, '#a8703e', .7, (22, 28), 12, mid=.5))            # the light-brown face
    # the wool: two soft creases where the neck's ruff and the body's fleece fold
    out.append(strip(art, [(40, 52), (46, 60), (50, 72)], 2.6, .6, '#8a6438', .2))
    for pts in ([(26.5, 13), (27.5, 6), (29.5, 7)], [(36.5, 13), (39, 5), (40.5, 8)]):
        out.append(path(sd(pts + [(pts[0][0] + 1.5, pts[0][1] + 1)]), '#6a4428', .55))
    out += dot_eye(art, 27, 25, 2.4)
    out.append(strip(art, [(15, 31), (17, 33)], 1.4, .8, '#3a2010'))
    out.append(strip(art, [(14, 36), (18, 36.5)], 1.2, .6, '#3a2010', .7))
    return out


# ---------------------------------------------------------------- giraffe

def giraffe(art):
    """Giraffe: very long neck rising to the left, two ossicones with dark tufts, a short mane, long legs, the
    reticulated pattern of rounded brown patches on cream."""
    m = mat('#f0c46a', hi='#fff0c4')
    patch = art.lin([(0, '#c4702a'), (1, '#9a4c16')])
    out = [shadow(art, 76, 120, 34, 3.5)]
    out.append(far(art, leg([(62, 84), (63, 102), (63, 117)], [8, 5, 5.5]), m))
    out.append(far(art, leg([(86, 84), (88, 102), (87, 117)], [9, 5, 5.5]), m))
    out.append(strip(art, [(102, 72), (106, 84), (108, 96)], 2.2, 1.2, '#c48a40'))
    out.append(path(sd([(106, 94), (110, 95), (111, 103), (107, 104)]), '#4a2a14'))
    for x in (22, 28):
        out += solid(art, [(x - 1.6, 13), (x - 1, 5), (x + 1.6, 3), (x + 2, 6), (x + 1.4, 13)], m, glass=False)
        out.append(circle(x + .4, 4.2, 2.4, art.ball(mat('#4a2c18'), .4, .3, .8)))
    body = [(8, 27), (9, 21), (15, 16), (22, 13), (28, 13), (33, 11), (40, 10), (36, 16), (32, 20), (38, 31), (48, 43),
            (58, 54), (70, 59), (86, 63), (99, 67), (104, 72), (102, 82), (98, 88), (97, 104), (96, 116), (99, 120), (89, 120),
            (90, 106), (90, 92), (86, 88), (70, 88), (58, 88), (54, 92), (53, 106), (53, 116), (55, 120), (45, 120),
            (46, 112), (46, 98), (44, 86), (42, 74), (35, 59), (27, 45), (21, 36), (15, 32), (9, 31)]
    out += solid(art, body, m, (.42, .3), .78, '#ffe090', hl=.4)
    # the mane along the back of the neck
    out.append(path(sd([(32, 20), (38, 29), (48, 41), (58, 52), (56, 55), (46, 45), (36, 33), (30, 23)]), '#a0582a', .9))
    # patches: rounded polygons, all inside the silhouette
    for pts in ([(36, 36), (41, 38), (40, 44), (35, 43)], [(30, 26), (34, 27), (34, 32), (30, 31)],
                [(42, 47), (48, 49), (48, 55), (42, 54)], [(41, 58), (46, 57), (49, 63), (44, 65)],
                [(50, 60), (56, 59), (58, 66), (52, 68)], [(46, 70), (52, 71), (51, 79), (46, 78)],
                [(60, 62), (68, 63), (68, 70), (61, 71)], [(72, 66), (80, 66), (80, 73), (72, 74)],
                [(84, 67), (92, 68), (93, 75), (84, 76)], [(56, 74), (64, 74), (65, 82), (56, 82)],
                [(68, 77), (77, 77), (77, 85), (68, 85)], [(81, 79), (90, 79), (92, 86), (81, 86)],
                [(95, 71), (100, 72), (99, 80), (95, 79)]):
        out.append(path(sd(pts, .8), patch))
    out.append(rtone(art, body, '#7a4a10', .3, (76, 90), 22, sy=.5))
    out.append(blob(art, 32, 15, 2, 3.5, '#a0582a', .6, 30))
    out += dot_eye(art, 22, 20, 2.3)
    out.append(strip(art, [(10, 23), (12, 24.5)], 1.4, .8, '#5a3418'))
    out.append(strip(art, [(9, 29), (14, 29.5)], 1.2, .6, '#5a3418', .7))
    return out


# ---------------------------------------------------------------- elephant and mammoth

def elephant(art):
    """African elephant: grey, wrinkled matte skin, big ear flap, long trunk curling forward at the tip, short tusk,
    pillar legs with pale toenails."""
    m = mat('#9aa2ae', hi='#dfe4ea')
    out = [shadow(art, 66, 118, 48, 4)]
    out.append(far(art, leg([(70, 88), (71, 104), (71, 116)], [15, 13, 14]), m))
    out.append(far(art, leg([(88, 88), (86, 104), (86, 116)], [15, 13, 14]), m))
    body = [(30, 25), (44, 21), (60, 25), (76, 27), (94, 33), (106, 45), (110, 61), (110, 77), (106, 90), (104, 104),
            (104, 113), (106, 118), (90, 118), (90, 104), (88, 94), (76, 95), (62, 95), (58, 104), (58, 113), (60, 118),
            (44, 118), (44, 106), (42, 92), (36, 80), (29, 74), (25, 84), (22, 96), (18, 104), (12, 105), (9, 99),
            (13, 95), (15, 86), (15, 72), (17, 56), (20, 40), (24, 30)]
    out += solid(art, body, m, (.42, .28), .78, '#e0e8f4', hl=.38)
    out.append(rtone(art, body, '#4a5262', .35, (76, 96), 26, sy=.5))
    # trunk wrinkles: a few soft creases, not many
    for y in (82, 89, 96):
        out.append(strip(art, [(16, y), (20, y + 1), (24, y - 1)], 1.3, .5, '#6a7282', .5))
    # the big ear flap over the side of the head, its soft shadow on the neck
    ear = [(38, 30), (52, 26), (64, 32), (68, 46), (66, 62), (58, 74), (50, 78), (46, 70), (42, 58), (38, 44)]
    out.append(path(sd([(x + 3, y + 3) for x, y in ear]), '#3a4252', .25))
    out += solid(art, ear, mat('#a6aebb', hi='#e6eaf0'), (.4, .3), .8, glass=False)
    out.append(rtone(art, ear, '#6a7282', .3, (40, 50), 16))
    out += dot_eye(art, 30, 46, 2.4)
    out.append(blob(art, 30, 42, 5, 2, '#5a6272', .4, -10))
    tusk = mat('#f6eedb', hi='#ffffff')
    out.append(strip(art, [(30, 72), (24, 80), (17, 82)], 5.5, 2, art.lin([(0, '#fffaf0'), (1, '#d8ccb0')])))
    for x in (46, 51, 92, 97):
        out.append(ellipse(x, 116, 2.4, 1.6, '#e8e2d6'))
    return out


def mammoth(art):
    """Woolly mammoth: shaggy reddish-brown hair hanging in a fringe under the belly, a high domed head, a back sloping
    down to the rump, small ears, long tusks curving down, forward and up."""
    m = mat('#8a5530', hi='#c8905e')
    out = [shadow(art, 66, 118, 46, 4)]
    out.append(far(art, leg([(72, 92), (73, 106), (73, 116)], [15, 13, 14]), m))
    out.append(far(art, leg([(88, 92), (87, 106), (87, 116)], [15, 13, 14]), m))
    body = [(22, 30), (28, 17), (38, 10), (50, 13), (63, 19), (80, 27), (96, 35), (106, 46), (110, 60), (110, 76),
            (106, 88), (106, 104), (104, 113), (106, 118), (90, 118), (91, 106), (88, 98), (82, 102), (76, 96), (70, 102),
            (64, 96), (60, 104), (60, 113), (62, 118), (46, 118), (46, 106), (42, 98), (36, 90), (31, 82), (28, 92),
            (26, 103), (22, 110), (16, 109), (15, 102), (20, 95), (20, 82), (18, 64), (18, 46)]
    out += solid(art, body, m, (.4, .28), .78, '#e8a878', hl=.32)
    out.append(rtone(art, body, '#3a1a08', .4, (72, 100), 28, sy=.5))
    # long hair: a few soft flowing locks on the flank and the shoulder
    # the long hair: a lighter shaggy cape over the shoulders, its lower edge in locks
    cape = [(30, 18), (40, 11), (52, 14), (64, 20), (76, 26), (80, 40), (78, 56), (74, 66), (70, 60), (66, 70), (62, 62),
            (57, 72), (53, 62), (48, 70), (45, 58), (40, 52), (34, 40)]
    out.append(path(sd(cape), art.lin([(0, '#c48a58', .55), (.7, '#a06a3e', .35), (1, '#a06a3e', 0)], 0, 0, .3, 1)))
    out.append(blob(art, 44, 42, 4, 6, '#4a2410', .35, 10))
    out += dot_eye(art, 30, 44, 2.3)
    tusk = art.lin([(0, '#fffaf0'), (.6, '#f0e6d0'), (1, '#c8b890')], 0, 0, 1, 1)
    out.append(strip(art, [(31, 72), (24, 88), (12, 92), (5, 82), (8, 66)], 6.5, 2, tusk))
    return out


# ---------------------------------------------------------------- rhinoceros and hippopotamus

def rhinoceros(art):
    """Rhino: heavy grey body, head carried low, a big front horn and a smaller second one on the snout, tubular ears,
    thick skin folds at the shoulder and the hip, short pillar legs."""
    m = mat('#8f8a86', hi='#d4d0cc')
    horn = mat('#b8ab98', hi='#efe6d8')
    out = [shadow(art, 62, 117, 48, 4)]
    out.append(far(art, leg([(68, 92), (69, 104), (69, 114)], [14, 12, 13]), m))
    out.append(far(art, leg([(90, 92), (88, 104), (88, 114)], [14, 12, 13]), m))
    body = [(9, 72), (12, 65), (20, 59), (30, 52), (36, 44), (39, 36), (41, 29), (45, 29), (46, 37), (54, 34), (68, 30),
            (85, 32), (99, 38), (108, 50), (110, 66), (108, 80), (104, 90), (104, 106), (106, 115), (92, 115), (92, 104),
            (88, 97), (70, 99), (58, 97), (56, 106), (56, 112), (58, 115), (44, 115), (44, 104), (42, 94), (34, 90),
            (26, 88), (17, 85), (11, 80)]
    out += solid(art, body, m, (.42, .28), .78, '#e4e6ec', hl=.38)
    out.append(rtone(art, body, '#3e3a36', .35, (74, 98), 26, sy=.5))
    # the skin folds: soft shade on one side, light on the other
    for pts in ([(56, 36), (52, 58), (54, 86)], [(90, 38), (94, 62), (92, 88)]):
        out.append(strip(art, pts, 3.2, .8, '#4e4a46', .35))
        out.append(strip(art, [(x - 3, y) for x, y in pts], 2.2, .5, '#ffffff', .2))
    out.append(strip(art, [(38, 60), (34, 74), (30, 86)], 2.4, .6, '#4e4a46', .3))
    out += solid(art, [(12, 66), (10, 54), (9, 44), (11, 38), (15, 46), (20, 56), (24, 61)], horn, (.35, .3), .9,
                 glass=False)
    out += solid(art, [(26, 57), (28, 49), (31, 45), (33, 50), (34, 55)], horn, (.35, .3), .9, glass=False)
    out.append(blob(art, 43, 32, 1.6, 2.6, '#4e4a46', .6))
    out += dot_eye(art, 33, 62, 2)
    out.append(strip(art, [(12, 74), (14, 76)], 1.4, .8, '#3a3632'))
    out.append(strip(art, [(14, 82), (22, 83), (28, 81)], 1.4, .5, '#4e4a46', .6))
    return out


def hippopotamus(art):
    """Hippo: a barrel body on short legs, the huge broad muzzle, eyes, ears and nostrils high on the head, grey-purple
    skin turning pink at the mouth and underneath."""
    m = mat('#8c7f8e', hi='#d6ccd8')
    out = [shadow(art, 60, 116, 50, 4)]
    out.append(far(art, leg([(68, 94), (69, 104), (69, 113)], [15, 13, 14]), m))
    out.append(far(art, leg([(90, 94), (88, 104), (88, 113)], [15, 13, 14]), m))
    body = [(7, 66), (9, 56), (16, 50), (26, 47), (31, 40), (34, 35), (39, 35), (41, 41), (45, 37), (49, 34), (52, 38),
            (68, 34), (88, 36), (104, 44), (112, 58), (112, 74), (107, 86), (104, 104), (106, 113), (92, 113), (92, 104),
            (88, 98), (70, 100), (58, 98), (56, 106), (56, 110), (58, 113), (44, 113), (44, 104), (40, 96), (32, 94), (22, 92),
            (12, 88), (7, 80)]
    out += solid(art, body, m, (.42, .28), .78, '#ead8f0', hl=.4)
    out.append(rtone(art, body, '#f2a0a8', .7, (20, 84), 20, sy=.6))           # the pink of the mouth
    out.append(rtone(art, body, '#e89aa4', .45, (76, 98), 30, sy=.35))         # the pink belly
    out.append(rtone(art, body, '#3a2e3e', .3, (60, 104), 30, sy=.4))
    out.append(strip(art, [(32, 50), (34, 64), (32, 78)], 2.6, .6, '#4e4252', .3))       # the cheek's edge
    out.append(blob(art, 50, 37, 1.8, 2.2, '#c47a88', .8))
    out += dot_eye(art, 36, 42, 2.2)
    out.append(strip(art, [(11, 54), (14, 53)], 1.8, .9, '#3a2e3e'))
    out.append(path(sd([(9, 78), (18, 81), (30, 80), (36, 77), (30, 82), (18, 83)]), '#6a3a48', .85))
    return out


# ---------------------------------------------------------------- mouse and rat

def mouse(art):
    """House mouse: small, grey-brown, a big round thin ear, a pointed pink nose, a beady eye, a long thin pink tail."""
    m = mat('#a59a92', hi='#e2dad4')
    out = [shadow(art, 54, 109, 38, 3.5)]
    out.append(strip(art, [(86, 100), (102, 106), (116, 96), (120, 80), (114, 68)], 4, 1.4,
                     art.lin([(0, '#e8a8a8'), (1, '#c87a80')])))
    body = [(9, 85), (13, 79), (21, 73), (29, 67), (35, 61), (34, 51), (39, 43), (48, 42), (54, 49), (53, 57), (62, 55),
            (75, 57), (86, 65), (92, 79), (90, 93), (85, 101), (87, 106), (79, 108), (70, 106), (52, 106), (44, 104),
            (43, 108), (35, 108), (35, 104), (27, 99), (17, 94), (11, 90)]
    out += solid(art, body, m, (.45, .32), .78, '#ece6f0', hl=.4)
    out.append(rtone(art, body, '#f6f0ea', .65, (40, 98), 18, sy=.6))           # pale belly
    out.append(path(sd([(38, 54), (39, 46), (46, 45), (50, 50), (49, 56), (43, 58)]),
                    art.rad([(0, '#ffc8cc'), (.6, '#f2a2ac'), (1, '#d88894')], .45, .55, .6)))
    out.append(blob(art, 50, 60, 4, 6, '#5a4e46', .3))
    out.append(strip(art, [(70, 104), (70, 90), (78, 80), (88, 80)], 2.6, .6, '#5a4e46', .25))
    out += dot_eye(art, 26, 74, 2.6)
    out.append(ellipse(10, 85, 2.6, 2.2, art.ball(mat('#f08a9a'), .4, .3, .8)))
    out += [strip(art, [(16, 84), (6, 80)], 1, .4, '#6a5e56', .6), strip(art, [(16, 86), (5, 88)], 1, .4, '#6a5e56', .6)]
    for x in (38, 80):
        out.append(ellipse(x, 107.5, 3.6, 1.6, '#e8a0a8'))
    return out


def rat(art):
    """Brown rat: bigger and coarser than the mouse, a longer blunter snout, smaller ears for its size, darker brown-grey
    fur, a THICK scaly tail with a few rings."""
    m = mat('#7a6a5e', hi='#b8a698')
    out = [shadow(art, 56, 112, 46, 4)]
    tail = [(86, 98), (100, 106), (114, 104), (122, 92), (123, 78)]
    out.append(strip(art, tail, 8, 2, art.lin([(0, '#c8a0a0'), (1, '#9a7272')])))
    for p in ((98, 105), (108, 106), (116, 101), (121, 93)):
        out.append(blob(art, p[0], p[1], 1.2, 3, '#6a4a4a', .4))
    body = [(5, 78), (9, 72), (17, 66), (27, 59), (34, 54), (35, 46), (40, 40), (48, 41), (50, 50), (60, 48), (76, 50),
            (88, 58), (95, 72), (94, 88), (88, 99), (90, 106), (80, 110), (70, 108), (50, 108), (42, 106), (41, 110),
            (32, 110), (32, 105), (24, 98), (14, 90), (7, 84)]
    out += solid(art, body, m, (.45, .32), .78, '#d8ccc4', hl=.38)
    out.append(rtone(art, body, '#c8b8aa', .5, (40, 100), 20, sy=.5))
    out.append(rtone(art, body, '#3a2a20', .35, (70, 108), 26, sy=.4))
    out.append(path(sd([(38, 50), (40, 44), (46, 43), (47, 50), (42, 53)]),
                    art.rad([(0, '#e8b0b0'), (.6, '#c88a8e'), (1, '#a06a70')], .45, .55, .6)))
    out.append(strip(art, [(70, 106), (70, 90), (80, 76), (92, 76)], 2.8, .6, '#3a2a20', .25))
    out += dot_eye(art, 24, 66, 2.6)
    out.append(ellipse(5.5, 78.5, 2.8, 2.4, art.ball(mat('#d07a8a'), .4, .3, .8)))
    out += [strip(art, [(13, 78), (2, 73)], 1, .4, '#3a2e26', .6), strip(art, [(13, 80), (1, 82)], 1, .4, '#3a2e26', .6)]
    for x in (35, 82):
        out.append(ellipse(x, 109.5, 4, 1.8, '#d09898'))
    return out


# ---------------------------------------------------------------- rabbit, chipmunk, beaver, hedgehog

def rabbit(art):
    """Wild rabbit crouching: agouti brown with a pale belly, long ears laid up and back, a big eye, the strong hind leg
    with its long foot, the white cotton tail."""
    m = mat('#a8845e', hi='#e2c49c')
    out = [shadow(art, 60, 111, 44, 4)]
    out.append(far(art, [(40, 50), (43, 28), (51, 13), (57, 12), (58, 22), (53, 40), (49, 52)], m))
    body = [(13, 77), (17, 69), (25, 61), (32, 55), (34, 44), (37, 28), (42, 15), (48, 11), (52, 16), (49, 33), (46, 48),
            (54, 50), (68, 48), (84, 52), (97, 62), (104, 76), (104, 91), (99, 101), (96, 107), (80, 110), (64, 110),
            (54, 108), (48, 108), (46, 110), (37, 110), (37, 105), (33, 98), (25, 93), (18, 88), (13, 83)]
    out += solid(art, body, m, (.45, .3), .8, '#f4d8b0', hl=.42)
    out.append(rtone(art, body, '#f4ead8', .6, (38, 98), 16, sy=.7))
    out.append(path(sd([(39, 32), (43, 19), (47, 15), (48, 22), (45, 36), (42, 44)]),
                    art.lin([(0, '#f2c0b8'), (1, '#d89a8e')]), .85))
    out.append(strip(art, [(76, 106), (72, 92), (80, 78), (94, 74)], 3, .6, '#5a3a1e', .28))
    out.append(blob(art, 76, 78, 10, 7, '#ffffff', .2))
    out.append(circle(105, 86, 7.5, art.ball(dict(WHITE_FUR), .4, .3, .8)))
    out += dot_eye(art, 31, 66, 3.4)
    out.append(circle(31, 66, 4.4, art.rad([(0, '#ffffff', 0), (.75, '#ffffff', 0), (1, '#f4e6d0', .8)])))
    out.append(ellipse(14, 77.5, 2.4, 2, art.ball(mat('#d88a8a'), .4, .3, .8)))
    out += [strip(art, [(18, 80), (8, 76)], .9, .4, '#5a4a3a', .5), strip(art, [(18, 82), (7, 84)], .9, .4, '#5a4a3a', .5)]
    return out


def chipmunk(art):
    """Eastern chipmunk sitting up: reddish-brown, the dark and white stripes along the back and through the eye, the
    paws at the mouth, a bushy tail raised behind (one silhouette with the body)."""
    m = mat('#c47a3c', hi='#f2b882')
    out = [shadow(art, 66, 113, 32, 3.5)]
    body = [(16, 50), (20, 41), (28, 33), (34, 27), (38, 22), (43, 25), (44, 32), (50, 36), (58, 48), (66, 60), (73, 68),
            (82, 58), (88, 44), (90, 32), (97, 24), (107, 25), (114, 36), (116, 54), (112, 74), (102, 90), (92, 101),
            (88, 106), (86, 112), (64, 112), (54, 110), (48, 101), (44, 90), (40, 80), (34, 72), (30, 67), (31, 62),
            (25, 58), (19, 56)]
    out += solid(art, body, m, (.42, .3), .8, '#ffc890', hl=.4)
    # the tail a tone deeper with a pale fringe, the cream belly
    tailz = [(73, 68), (82, 58), (88, 44), (90, 32), (97, 24), (107, 25), (114, 36), (116, 54), (112, 74), (102, 90),
             (92, 100), (86, 92), (80, 80)]
    out.append(path(sd(tailz), art.rad([(0, '#7a4420', .6), (.75, '#8a5028', .45), (1, '#f2d8b0', .7)], .55, .5, .55)))
    out.append(rtone(art, body, '#f8e8cc', .8, (44, 92), 14, sy=1.4))
    # stripes along the back: dark, light, dark
    for pts, w, col in (([(46, 34), (56, 46), (64, 60), (70, 76), (74, 92)], 3.6, '#3e2210'),
                        ([(42, 37), (52, 50), (59, 64), (64, 80), (67, 94)], 3, '#fbeedc'),
                        ([(39, 41), (48, 54), (54, 68), (58, 84), (60, 98)], 3, '#4a2814')):
        out.append(strip(art, pts, w, w * .5, col, .9))
    # face: a dark stripe through the eye, white above and below
    out.append(strip(art, [(22, 44), (30, 40), (40, 34)], 3.2, 1.6, '#fbeedc', .95))
    out.append(strip(art, [(22, 50), (31, 49), (41, 44)], 3, 1.4, '#fbeedc', .95))
    out.append(strip(art, [(20, 47), (30, 44.5), (42, 39)], 2.4, 1.2, '#4a2814', .9))
    out.append(blob(art, 40, 26, 2, 2.6, '#7a4420', .6))
    out += dot_eye(art, 30, 44.5, 2.6)
    out.append(ellipse(17, 51, 2, 1.8, '#4a2814'))
    # the front paws held at the mouth
    out += solid(art, [(28, 60), (34, 58), (40, 62), (38, 67), (32, 68), (28, 65)], mat('#d8955a'), glass=False)
    out.append(strip(art, [(72, 110), (70, 98), (76, 88)], 2.6, .6, '#6a3a18', .3))
    return out


def beaver(art):
    """Beaver on all fours: heavy dark-brown body, small ears, orange incisors, webbed hind foot, the flat scaly paddle
    tail lying on the ground behind it."""
    m = mat('#7a4e2c', hi='#b88a60')
    out = [shadow(art, 64, 112, 54, 4)]
    tail = [(88, 98), (104, 92), (118, 92), (125, 98), (122, 106), (110, 110), (94, 108)]
    out += solid(art, tail, mat('#6a564c', hi='#b0a096'), (.45, .25), .8, '#c8b8b0', hl=.35)
    for a, b in (((100, 94), (106, 108)), ((110, 93), (114, 109)), ((119, 94), (121, 106)), ((94, 102), (124, 101))):
        out.append(strip(art, [a, b], 1, .7, '#3a2a24', .3))
    body = [(9, 80), (11, 72), (19, 64), (29, 58), (35, 54), (37, 49), (42, 48), (44, 52), (56, 49), (74, 51), (90, 59),
            (99, 72), (100, 86), (96, 97), (92, 104), (95, 110), (78, 111), (74, 104), (58, 106), (48, 104), (47, 110),
            (36, 110), (36, 104), (28, 98), (18, 92), (11, 86)]
    out += solid(art, body, m, (.42, .3), .8, '#d8a878', hl=.4)
    out.append(rtone(art, body, '#2a160a', .35, (64, 106), 28, sy=.4))
    out.append(rtone(art, body, '#a87a54', .5, (18, 80), 12))                 # the lighter muzzle
    out.append(strip(art, [(80, 108), (78, 94), (86, 80)], 3, .6, '#3a2010', .3))
    out += solid(art, [(12, 85), (17, 85), (17, 92), (12, 92)], mat('#f08a24', hi='#ffd08a'), glass=False)
    out.append(rect(14.3, 85, .7, 7, 0, '#9a4a0a', .6))
    out += dot_eye(art, 28, 66, 2.4)
    out.append(ellipse(10, 79, 2.8, 2.3, art.ball(mat('#2a1a12'), .4, .3, .8)))
    out += [strip(art, [(16, 81), (5, 77)], .9, .4, '#e8d8c8', .7), strip(art, [(16, 83), (4, 85)], .9, .4, '#e8d8c8', .7)]
    return out


def _spikes(cx, cy, rx, ry, a0, a1, n, depth):
    pts = []
    for i in range(n + 1):
        a = a0 + (a1 - a0) * i / n
        pts.append(ellipse_pts(cx, cy, rx, ry, 1, 0, a, a)[0])
        if i < n:
            a2 = a + (a1 - a0) / n / 2
            q = ellipse_pts(cx, cy, rx - depth, ry - depth, 1, 0, a2, a2)[0]
            pts.append(q)
    return pts


def hedgehog(art):
    """Hedgehog: a dome of brown spines with pale tips (a spiky outline with soft tone, not single strands), a pale
    pointed face with a black nose, small dark eye, little feet."""
    spine = mat('#7a5232', hi='#c8a07a')
    face = mat('#e8cca4', hi='#fff2dc')
    out = [shadow(art, 66, 110, 46, 4)]
    for x in (52, 92):
        out.append(far(art, [(x - 5, 100), (x + 5, 100), (x + 6, 109), (x - 6, 109)], face))
    # the face and belly: one pale shape under the spines, the snout to the left
    f = [(8, 90), (12, 84), (22, 76), (34, 68), (48, 66), (60, 78), (64, 96), (58, 106), (40, 108), (26, 104), (16, 98),
         (9, 95)]
    out += solid(art, f, face, (.4, .3), .8, '#fff0d8', hl=.35)
    sp = _spikes(72, 96, 50, 54, 192, 360, 15, 8) + [(110, 104), (60, 106), (44, 92), (36, 80)]
    d = sd(sp, .35)
    out.append(path(d, art.ball(spine, .42, .3, .8)))
    out.append(path(d, art.rad([(0, '#f2dcb8', 0), (.82, '#f2dcb8', 0), (.97, '#f2dcb8', .7), (1, '#f2dcb8', .4)],
                               .55, .7, .58)))
    for a in (205, 225, 245, 265, 285, 305, 325):
        p0, p1 = polar(72, 96, 20, a), polar(72, 96, 40, a)
        out.append(strip(art, [p0, p1], 2.2, .6, '#4a2c16', .35))
    out.append(coat(art, sp, '#e8c8a0', d, .35, .3, 0, .35))
    out += dot_eye(art, 26, 84, 2.4)
    out.append(ellipse(9, 92, 3, 2.6, art.ball(mat('#2a1a12'), .4, .3, .8)))
    return out


# ---------------------------------------------------------------- bat, sloth, otter

def bat(art):
    """Bat seen from the front, wings spread: a furry body with pointed ears, the membrane stretched between long finger
    bones (lighter lines) and the scalloped trailing edge, a claw at each wrist. Body and wings one silhouette."""
    mem = mat('#4e4050', hi='#8a7a8c')
    fur = mat('#6a5040', hi='#a8866a')
    right = [(64, 41), (69, 37), (73, 25), (78, 37), (83, 46), (98, 36), (110, 34), (121, 42), (125, 54), (113, 61),
             (114, 75), (100, 70), (98, 85), (86, 77), (76, 92), (70, 96)]
    sil = right + [(128 - x, y) for x, y in right[::-1][:-1]][:-0 or None]
    sil = right + [(128 - x, y) for x, y in reversed(right[1:-1])] + [(58, 96)]
    sil = right[:-1] + [(70, 96), (64, 93), (58, 96)] + [(128 - x, y) for x, y in reversed(right[1:-1])]
    out = [shadow(art, 64, 118, 30, 3, .15)]
    out += solid(art, sil, mem, (.5, .35), .75, '#b8a0c0', hl=.3)
    for s in (-1, 1):
        wrist = X([(100, 36)], s)[0]
        for tip in X([(124, 52), (113, 72), (97, 83)], s):
            out.append(strip(art, [wrist, tip], 2, .8, '#9a8a9c', .55))
        out.append(strip(art, [X([(82, 48)], s)[0], wrist], 2.4, 1.6, '#9a8a9c', .45))
        out.append(path(sd(X([(99, 35), (102, 29), (104, 34)], s), .5), '#d8ccc0'))
    body = [(64, 42), (72, 46), (76, 58), (75, 76), (70, 90), (64, 94), (58, 90), (53, 76), (52, 58), (56, 46)]
    out += solid(art, body, fur, (.42, .3), .8, glass=False)
    out.append(path(sd([(56, 47), (54, 36), (56, 26), (61, 37), (67, 37), (72, 26), (74, 36), (72, 47), (64, 52)]),
                    art.ball(fur, .42, .3, .8)))
    for s in (-1, 1):
        out.append(path(sd(X([(68, 39), (71, 31), (72, 39)], s)), '#c89a8e', .8))
        out += dot_eye(art, 64 + s * 4.2, 42, 1.9)
    out.append(ellipse(64, 46.5, 1.8, 1.2, '#2a1a14'))
    out.append(path(sd([(61, 49), (62, 52), (63, 49)], .5), '#ffffff'))
    out.append(path(sd([(65, 49), (66, 52), (67, 49)], .5), '#ffffff'))
    return out


def sloth(art):
    """Three-toed sloth hanging from a branch by its long arms, the long hooked claws over the wood, shaggy grey-brown
    fur, the pale face with the dark eye stripes and its smile."""
    fur = mat('#9a8468', hi='#d4c0a0')
    wood = mat('#8a5a34', hi='#c49064')
    out = []
    out += solid(art, [(2, 18), (40, 16), (90, 17), (126, 19), (126, 28), (90, 27), (40, 26), (2, 28)], wood, (.4, .2), .8,
                 glass=False)
    out.append(strip(art, [(70, 18), (78, 10), (84, 6)], 3.5, 1.5, wood['base']))
    body = [(33, 25), (31, 40), (33, 56), (34, 72), (38, 92), (48, 107), (64, 113), (80, 107), (90, 92), (94, 72), (95, 56),
            (97, 40), (95, 25), (87, 26), (85, 42), (78, 50), (64, 46), (50, 50), (43, 42), (41, 26)]
    out += solid(art, body, fur, (.42, .35), .8, '#e0d0b8', hl=.38)
    # shaggy fur: a few soft lighter locks on the belly, the arms a tone deeper on their inner side
    for pts in ([(52, 80), (54, 94), (58, 104)], [(64, 82), (64, 98), (64, 108)], [(76, 80), (74, 94), (70, 104)]):
        out.append(strip(art, pts, 2.6, .6, '#6a5640', .3))
    out.append(rtone(art, body, '#5a4630', .3, (64, 60), 20))
    face = [(64, 50), (78, 54), (84, 66), (78, 78), (64, 82), (50, 78), (44, 66), (50, 54)]
    out += solid(art, face, mat('#f2e2c4', hi='#fffaf0'), (.42, .3), .8, glass=False)
    for s in (-1, 1):
        out.append(path(sd(X([(66, 62), (72, 58), (80, 60), (82, 66), (76, 70), (69, 68)], s)),
                        art.lin([(0, '#5a3e28'), (1, '#3a2614')])))
        out += dot_eye(art, 64 + s * 9, 63.5, 2.4)
    out.append(ellipse(64, 70, 3.2, 2.4, art.ball(mat('#3a2614'), .4, .3, .8)))
    out.append(path(band_d(64, 70, 6, 1.6, 40, 140), '#5a3e28'))
    # hooked claws over the branch
    for x in (33, 37, 41, 87, 91, 95):
        out.append(path(sd([(x - 1.2, 26), (x - 2, 18), (x + 1, 13), (x + 3.5, 14), (x + 1, 17), (x + 1.2, 26)], .7),
                        art.lin([(0, '#f0e6d4'), (1, '#a89a84')])))
    return out


def otter(art):
    """Sea otter floating on its back: the round head raised with the pale face and whiskers, the paws held on the
    chest, the webbed hind feet and the tail up out of the water, the rippled water round its lower body."""
    m = mat('#7a5236', hi='#b88a64')
    out = []
    # the water behind: a soft pool round the otter
    out.append(ellipse(64, 84, 62, 16, art.rad([(0, '#5ab8ea', .8), (.7, '#7ccaf0', .55), (1, '#a8dcf6', 0)])))
    body = [(8, 54), (10, 44), (17, 36), (27, 33), (35, 36), (40, 44), (44, 52), (58, 54), (74, 56), (88, 56), (95, 50),
            (97, 42), (104, 41), (105, 50), (103, 56), (110, 60), (120, 58), (125, 64), (118, 72), (104, 76), (86, 82),
            (64, 86), (42, 84), (26, 78), (14, 68), (9, 61)]
    out += solid(art, body, m, (.42, .3), .8, '#e0b890', hl=.4)
    out.append(rtone(art, body, '#ead2ae', .9, (24, 50), 15, sx=1.15))           # the pale face and throat
    out.append(rtone(art, body, '#3a2010', .35, (70, 86), 30, sy=.35))
    out.append(path(sd([(97, 43), (100, 38), (103, 42), (105, 39), (106, 46), (102, 50)]), '#5e3c26', .7))   # webbed foot
    out += dot_eye(art, 21, 44, 2.6)
    out.append(blob(art, 30, 35, 2.4, 2.2, '#4a2c18', .6))
    out.append(ellipse(9.5, 51, 2.8, 2.3, art.ball(mat('#2a1a12'), .4, .3, .8)))
    out.append(path(band_d(14, 55, 3.5, 1.4, 20, 150), '#5a3a24'))
    out += [strip(art, [(14, 54), (3, 52)], .9, .4, '#ffffff', .85), strip(art, [(14, 56), (3, 59)], .9, .4, '#ffffff', .85)]
    out += solid(art, [(44, 54), (50, 49), (59, 49), (63, 54), (57, 58), (48, 58)], mat('#5e3c26', hi='#9a7050'),
                 glass=False)
    # the water in front: translucent over the lower body, a light rippled edge
    front = [(4, 78), (20, 74), (36, 78), (52, 75), (68, 79), (84, 76), (100, 79), (116, 75), (124, 80), (110, 92),
             (64, 100), (18, 92)]
    out.append(path(sd(front, .7), art.lin([(0, '#8fd8f6', .8), (.35, '#4fb0e4', .65), (1, '#2a86c8', .1)])))
    out.append(strip(art, [(14, 75.5), (28, 77), (44, 76), (60, 78.5), (76, 77), (92, 78.5), (108, 76.5)], 1.6, .8,
                     '#ffffff', .75))
    return out


# ---------------------------------------------------------------- skunk, kangaroo, badger

def skunk(art):
    """Striped skunk walking: black, the white blaze on the forehead and the broad white band from the crown along the
    back into the big bushy raised tail."""
    m = mat('#2c2c34', hi='#6e6e7c')
    out = [shadow(art, 58, 111, 44, 4)]
    out.append(far(art, [(48, 100), (58, 100), (58, 110), (48, 110)], m))
    out.append(far(art, [(84, 98), (94, 98), (94, 110), (84, 110)], m))
    body = [(8, 86), (12, 80), (20, 74), (28, 70), (30, 64), (34, 62), (37, 66), (48, 64), (64, 62), (80, 66), (90, 72),
            (95, 62), (91, 46), (90, 30), (98, 16), (112, 12), (122, 22), (124, 38), (118, 56), (108, 72), (104, 86),
            (100, 96), (98, 104), (100, 110), (89, 110), (88, 104), (72, 104), (56, 104), (52, 110), (42, 110), (42, 104),
            (32, 98), (20, 94), (12, 92)]
    out += solid(art, body, m, (.42, .3), .8, '#a8a8c0', hl=.38)
    white = art.lin([(0, '#ffffff'), (1, '#dcdce4')], 0, 0, 1, 1)
    out.append(strip(art, [(30, 68), (46, 63), (64, 61), (80, 64), (92, 68), (100, 54), (100, 36), (106, 22), (114, 17)],
                     8, 4, white))
    out.append(strip(art, [(13, 82), (20, 76), (29, 70)], 1.4, 2.6, white))
    out.append(path(sd([(98, 20), (112, 13), (121, 22), (114, 20), (104, 24)]), '#ffffff', .6))
    out += dot_eye(art, 22, 79, 2.2)
    out.append(ellipse(8.5, 87, 2.6, 2.2, art.ball(mat('#1a1a1e'), .4, .3, .8)))
    return out


def kangaroo(art):
    """Red kangaroo standing upright: a small head with tall ears, short forearms held in front of a deep chest, the
    MASSIVE thigh, the long hind foot flat on the ground, and the thick muscular tail reaching the ground behind as the
    third leg of the tripod. One silhouette; the thigh's volume is soft tone inside it."""
    m = mat('#c27a40', hi='#f2b47c')
    out = [shadow(art, 72, 119, 50, 4)]
    out.append(far(art, [(40, 114), (60, 111), (70, 113), (68, 118.5), (38, 119)], m))          # far foot
    out.append(far(art, [(38, 54), (32, 60), (27, 64), (30, 67), (36, 64), (42, 60)], m))          # far forearm
    body = [(15, 31), (18, 25), (25, 19), (28, 12), (30, 3), (34, 10), (36, 13), (39, 4), (43, 13), (44, 21), (47, 29),
            (53, 39), (63, 52), (75, 63), (87, 74), (95, 85), (104, 98), (114, 110), (124, 117), (126, 120), (116, 121),
            (102, 117), (90, 112), (82, 115), (62, 119), (32, 120), (27, 118), (31, 115), (46, 113), (62, 110), (60, 106),
            (51, 101), (50, 92), (49, 82), (46, 74), (43, 68), (37, 67), (30, 67), (26, 65), (28, 61), (35, 58), (38, 52),
            (38, 44), (35, 39), (29, 36), (21, 35), (15, 34)]
    out += solid(art, body, m, (.42, .32), .8, '#ffc890', hl=.4)
    out.append(rtone(art, body, '#f6e0c4', .8, (42, 66), 13, sy=1.7))             # the pale chest and belly
    # the thigh: a big lit oval with a soft shade round its lower front edge
    out.append(rtone(art, body, '#ffe2b8', .45, (72, 86), 18, sx=1.1))
    out.append(strip(art, [(88, 108), (72, 107), (58, 100), (55, 86), (62, 74)], 3.6, .8, '#6a3816', .32))
    out.append(strip(art, [(92, 104), (100, 112), (110, 117)], 2.4, .6, '#6a3816', .25))          # tail meets ground
    for x in (31.5, 40.5):
        out.append(blob(art, x, 10, 1.4, 4.2, '#7a4420', .6))
    out += dot_eye(art, 27, 26, 2.3)
    out.append(ellipse(16, 31.5, 2, 1.7, '#3a2010'))
    return out


def badger(art):
    """European badger: a low wide grey body, black legs and belly, the white head with a black stripe from the nose
    through the eye to the small white-edged ear, a short tail."""
    m = mat('#8e8a88', hi='#d2cecc')
    out = [shadow(art, 58, 112, 50, 4)]
    out.append(far(art, leg([(66, 96), (67, 104), (64, 109)], [10, 8, 9]), mat('#3a3636')))
    out.append(far(art, leg([(86, 96), (87, 104), (85, 109)], [10, 8, 9]), mat('#3a3636')))
    body = [(8, 84), (10, 78), (18, 72), (28, 66), (31, 61), (36, 61), (37, 66), (52, 58), (72, 56), (90, 60), (102, 70),
            (108, 74), (110, 80), (104, 82), (102, 92), (98, 100), (98, 108), (100, 112), (88, 112), (88, 102), (76, 100),
            (60, 100), (54, 104), (54, 110), (56, 112), (42, 112), (42, 104), (34, 98), (22, 94), (12, 90)]
    out += solid(art, body, m, (.42, .3), .8, '#e0e0ea', hl=.38)
    out.append(tone(art, body, [(0, '#1e1c1c', 0), (.45, '#1e1c1c', .85), (1, '#1e1c1c', .95)], (64, 88), (64, 104)))
    out.append(rtone(art, body, '#ffffff', .95, (22, 78), 16, sx=1.3))            # the white head
    out.append(strip(art, [(11, 82), (20, 76), (30, 69), (35, 64)], 2.5, 5.5, art.lin([(0, '#2a2828'), (1, '#121010')])))
    out.append(blob(art, 33.5, 61.5, 2, 1.6, '#ffffff', .9))
    out += dot_eye(art, 24, 73, 2)
    out.append(ellipse(8.5, 85, 2.6, 2.2, art.ball(mat('#1a1a1e'), .4, .3, .8)))
    return out


# ---------------------------------------------------------------- paw prints

def _paw(art, cx, cy, s, rot):
    m = mat('#6e4a3a', hi='#b08470')
    t = f'translate({num(cx)} {num(cy)}) rotate({num(rot)}) scale({num(s)})'
    pad = [(0, -7), (6, -6), (10.5, -1), (12, 5), (9, 9.5), (4, 9), (0, 8), (-4, 9), (-9, 9.5), (-12, 5), (-10.5, -1),
           (-6, -6)]
    parts = [path(sd(pad), art.ball(m, .4, .3, .8))]
    for x, y, rx, ry, r in ((-11, -14, 4.2, 5.2, -20), (-4, -20, 4.4, 5.6, -6), (4, -20, 4.4, 5.6, 6), (11, -14, 4.2, 5.2, 20)):
        parts.append(ellipse(x, y, rx, ry, art.ball(m, .4, .3, .8), rot=r))
    parts.append(ellipse(-3, -1, 4, 2, WHITE, .2, -10))
    return [group(parts, t)]


def paw_prints(art):
    """Paw prints: two prints of a dog-like paw walking up to the right, each a big pad and four toe beans."""
    return _paw(art, 40, 86, 1.55, -25) + _paw(art, 88, 42, 1.55, -25)


DRAW = {
    '1f42a': camel,
    '1f42b': two_hump_camel,
    '1f999': llama,
    '1f992': giraffe,
    '1f418': elephant,
    '1f9a3': mammoth,
    '1f98f': rhinoceros,
    '1f99b': hippopotamus,
    '1f401': mouse,
    '1f400': rat,
    '1f407': rabbit,
    '1f43f': chipmunk,
    '1f9ab': beaver,
    '1f994': hedgehog,
    '1f987': bat,
    '1f9a5': sloth,
    '1f9a6': otter,
    '1f9a8': skunk,
    '1f998': kangaroo,
    '1f9a1': badger,
    '1f43e': paw_prints,
}
