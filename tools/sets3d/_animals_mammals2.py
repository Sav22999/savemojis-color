"""SavEmojis Color 3D (style B) — mammals, part B: camels, llama, giraffe, elephant, mammoth, rhino, hippo, small
mammals, bat, sloth, otter, skunk, kangaroo, badger, paw prints. Full-body animals face left; the near body, legs,
neck, head and tail are ONE silhouette with one volume; the far legs are one deeper shape behind it."""

from sets3d._animals_k import *  # noqa: F401,F403


def far(art, pts, m, k=1.0):
    """A far limb (behind the body): one shape, two tones deeper, no glass."""
    dm = dict(m)
    for key in dm:
        dm[key] = deeper(dm[key], .22)
    return path(sd(pts, k), art.ball(dm, .4, .3, .9))


def leg(pts, ws):
    return limb(pts, ws)


def grow(pts, k):
    """The anchors scaled by k about their centre (bigger markings)."""
    cx = sum(p[0] for p in pts) / len(pts)
    cy = sum(p[1] for p in pts) / len(pts)
    return [(cx + (x - cx) * k, cy + (y - cy) * k) for x, y in pts]


def fit(out, k, cx=64, cy=118):
    """The whole drawing scaled by k about (cx, cy) (the ground point): small animals fill more of the frame."""
    return [group(out, f'translate({num(cx)} {num(cy)}) scale({num(k)}) translate({num(-cx)} {num(-cy)})')]


# ---------------------------------------------------------------- camels and llama

def camel(art):
    """Dromedary: one tall hump, long thin legs with knobby knees, a long S neck, small head with drooping lips."""
    m = mat('#d4a35e', hi='#f6d8a0')
    out = [shadow(art, 70, 118, 46, 4)]
    out.append(far(art, leg([(58, 76), (60, 96), (60, 115)], [10, 6, 6.5]), m))
    out.append(far(art, leg([(84, 74), (86, 96), (84, 115)], [12, 6.5, 6.5]), m))
    body = [(8, 41), (10, 34), (17, 29), (25, 27), (29, 22), (32, 25), (34, 31), (37, 40), (43, 50), (51, 52), (55, 38),
            (62, 23), (71, 15), (82, 18), (91, 32), (98, 46), (103, 53), (107, 57), (110, 64), (111, 76), (108, 77), (106, 66), (102, 72), (99, 80),
            (97, 96), (96, 112), (99, 118), (89, 118), (90, 104), (90, 92), (86, 82), (70, 84), (56, 81), (50, 86),
            (48, 100), (48, 113), (50, 118), (39, 118), (40, 112), (40, 99), (38, 86), (38, 74), (33, 63), (26, 52), (20, 46),
            (13, 47), (8, 45)]
    out += solid(art, body, m, (.5, .28), .7, '#ffd890', hl=.4)
    out.append(rtone(art, body, '#7a4a18', .35, (70, 86), 26, sy=.5))           # belly shade
    for x, y in ((44, 100), (93, 98)):
        out.append(blob(art, x + 1, y, 4, 3, '#8a5a24', .22))                     # knobby knees
    out.append(blob(art, 70, 30, 13, 11, '#fff2cc', .45))                     # the hump, lit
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
    body = [(8, 37), (10, 30), (17, 26), (25, 25), (28, 19), (31, 23), (33, 29), (35, 38), (39, 48), (46, 52), (50, 38),
            (55, 24), (62, 19), (68, 28), (71, 42), (74, 42), (78, 27), (85, 19), (92, 26), (97, 40), (102, 52), (108, 60), (111, 68),
            (109, 78), (106, 70), (102, 76), (99, 84), (97, 100), (96, 113), (99, 118), (88, 118), (90, 104), (89, 92),
            (85, 86), (68, 88), (54, 85), (49, 90), (47, 102), (47, 114), (49, 118), (37, 118), (39, 112), (39, 100),
            (36, 88), (37, 78), (33, 70), (32, 62), (28, 54), (24, 47), (19, 43), (12, 43), (8, 41)]
    out += solid(art, body, m, (.45, .28), .72, '#f0c088', hl=.4)
    out.append(rtone(art, body, '#4a2a10', .35, (70, 90), 26, sy=.5))
    # shaggy wool: on the humps' tops, a beard down the front of the neck, tufts on the upper front leg
    out.append(path(sd([(51, 36), (55, 24), (62, 19), (67, 27), (69, 37), (61, 31)]), art.ball(wool, .4, .3, .9)))
    out.append(path(sd([(75, 37), (78, 27), (85, 19), (92, 26), (96, 37), (86, 30)]), art.ball(wool, .4, .3, .9)))
    for x in (60, 85):
        out.append(blob(art, x, 34, 7, 6, '#ffe0b0', .3))
    out.append(rtone(art, body, '#5e3818', .95, (33, 68), 17, sx=.55, sy=1.4, rot=-18, mid=.7))   # the longer neck wool
    for pts in ([(28, 54), (32, 64), (34, 74)], [(31, 58), (35, 70), (38, 82)]):
        out.append(soft_line(art, pts, 1.8, '#4a2a10', .25))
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
    body = [(15, 31), (17, 23), (23, 17), (21, 10), (22, 4), (26, 1.5), (29, 5), (29, 13), (34, 13), (35, 5), (38, 1.5),
            (42, 2.5), (42, 9), (40, 17), (43, 26), (45, 37), (46, 48), (51, 54), (57, 51), (65, 55), (73, 51), (81, 55), (89, 51), (97, 55),
            (105, 52), (109, 49.5), (112, 46), (115, 45), (116.5, 48.5), (114.5, 54), (112, 60), (109, 66), (108, 77), (103, 86), (100, 92), (99, 104), (99, 114),
            (101, 119), (93, 119), (93, 104), (92, 93), (86, 90), (78, 92), (70, 89), (62, 92), (54, 89), (50, 92), (48, 102),
            (48, 114), (50, 119), (42, 119), (42, 112), (42, 100), (40, 89), (35, 82), (36, 74), (32, 68), (33, 60),
            (29, 52), (30, 44), (26, 39), (19, 39), (14, 36)]
    out += solid(art, body, m, (.42, .3), .78, '#fff0d0', hl=.4)
    out.append(rtone(art, body, '#6a4a28', .35, (76, 92), 26, sy=.5))
    out.append(rtone(art, body, '#6a4a28', .25, (110, 70), 14))
    out.append(rtone(art, body, '#a8703e', .7, (22, 28), 12, mid=.5))            # the light-brown face
    # the colourful blanket over the back, as on the flat llama
    bl = [(60, 52), (70, 50), (80, 49.5), (90, 50), (98, 52.5), (99, 64), (97, 76), (88, 78.5), (78, 79), (68, 78.5),
          (61, 76), (59, 64)]
    out.append(soft_line(art, [(62, 79), (72, 81.5), (84, 82), (96, 79)], 3.4, '#6a4a28', .3))   # its shadow
    out.append(path(sd(bl, .7), art.lin([(0, '#ff6fa0'), (.42, '#ff6fa0'), (.42, '#ffd23c'), (.56, '#ffd23c'),
                                          (.56, '#3fa8f0'), (.68, '#3fa8f0'), (.68, '#ff6fa0'), (1, '#ff6fa0')])))
    out.append(tone(art, bl, [(0, '#ffffff', .3), (.4, '#ffffff', 0), (.7, '#5a1a3a', 0), (1, '#5a1a3a', .35)],
                    (64, 48), (90, 82), k=.7))
    for x, y in ((63, 77), (70, 78.6), (77, 79), (84, 78.8), (91, 78), (96, 76.5)):
        out.append(strip(art, [(x, y), (x - .3, y + 4)], 1.6, 1, '#ff4f88'))       # the fringe
    # the wool: two soft creases where the neck's ruff and the body's fleece fold
    out.append(strip(art, [(40, 52), (46, 60), (50, 72)], 2.6, .6, '#8a6438', .2))
    for pts in ([(24, 14), (24, 6), (26, 2.5), (27, 8), (27, 14)], [(36, 13), (37.5, 4), (40, 1.5), (40, 9), (38.5, 14)]):
        out.append(path(sd(pts), '#6a4428', .6))
    out += dot_eye(art, 27, 25, 2.4)
    out.append(strip(art, [(15, 31), (17, 33)], 1.4, .8, '#3a2010'))
    out.append(strip(art, [(14, 36), (18, 36.5)], 1.2, .6, '#3a2010', .7))
    return out


# ---------------------------------------------------------------- giraffe

def giraffe(art):
    """Giraffe: very long neck rising to the left, two ossicones with dark tufts, a short mane, long legs, the
    reticulated pattern of rounded brown patches on cream."""
    m = mat('#f4d080', hi='#fff6d8')
    patch = art.lin([(0, '#a8541a'), (1, '#7a3408')])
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
    out.append(path(sd([(32, 19), (39, 28), (49, 40), (59, 51), (56, 55), (46, 45), (36, 33), (29, 23)]), '#7a3a12', .9))
    # patches: rounded polygons, all inside the silhouette
    for pts in ([(29, 25), (34, 24), (36, 29), (33, 33), (29, 31)], [(34, 35), (40, 34), (43, 39), (40, 45), (35, 43)],
                [(27, 38), (31, 37), (32, 44), (28, 46), (26, 42)], [(41, 47), (47, 46), (50, 52), (46, 57), (41, 54)],
                [(33, 49), (38, 48), (39, 56), (35, 59), (32, 54)], [(43, 59), (49, 59), (51, 65), (46, 69), (41, 65)],
                [(53, 58), (58, 59), (59, 66), (53, 68)], [(46, 71), (52, 71), (54, 78), (49, 82), (45, 77)],
                [(57, 62), (64, 63), (67, 69), (62, 73), (56, 70)], [(57, 75), (65, 75), (67, 82), (61, 86), (56, 82)],
                [(70, 64), (79, 66), (80, 72), (74, 76), (69, 71)], [(70, 79), (78, 78), (80, 85), (72, 86)],
                [(83, 67), (92, 69), (93, 76), (86, 78), (82, 73)], [(83, 80), (91, 80), (93, 86), (84, 86)],
                [(96, 71), (101, 73), (100, 80), (95, 79)]):
        out.append(path(sd(grow(pts, 1.1), .8), patch))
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
    out.append(strip(art, [(107, 58), (112, 70), (114, 84)], 2.6, 1.4, '#7a8290'))     # the thin tail...
    out.append(path(sd([(112.8, 82), (115.2, 82), (116, 87), (114.6, 91.5), (113.6, 88), (112.4, 90), (112.2, 86)], .6), '#4a5262'))   # ...and its tuft
    out.append(far(art, leg([(70, 88), (71, 104), (71, 116)], [15, 13, 14]), m))
    out.append(far(art, leg([(88, 88), (86, 104), (86, 116)], [15, 13, 14]), m))
    body = [(30, 25), (44, 21), (60, 25), (76, 27), (94, 33), (106, 45), (110, 61), (110, 77), (106, 90), (104, 104),
            (104, 113), (106, 118), (90, 118), (90, 104), (88, 94), (76, 95), (62, 95), (58, 104), (58, 113), (60, 118),
            (44, 118), (44, 106), (42, 92), (37, 80), (32, 76), (29, 88), (26, 100), (21, 110), (13, 113), (6, 108),
            (6, 101), (10, 99), (13, 103), (15, 96), (12, 86), (11, 72), (14, 56), (19, 40), (24, 30)]
    out += solid(art, body, m, (.42, .28), .78, '#e0e8f4', hl=.38)
    out.append(rtone(art, body, '#4a5262', .35, (76, 96), 26, sy=.5))
    out.append(soft_line(art, [(31, 78), (37, 82), (42, 90), (44, 100)], 3.2, '#3a4252', .4))   # the leg off the chin
    out.append(rtone(art, body, '#3a4252', .3, (36, 84), 8))
    # trunk wrinkles: a few soft creases, not many
    for y in (84, 92, 100):
        out.append(strip(art, [(14, y), (20, y + 1.5), (26, y - 1)], 1.5, .5, '#5a6272', .5))
    # the big ear flap over the side of the head, its soft shadow on the neck
    ear = [(37, 27), (54, 20), (70, 26), (76, 42), (74, 62), (66, 78), (55, 86), (49, 76), (43, 62), (38, 46)]
    out.append(path(sd([(x + 3, y + 3) for x, y in ear]), '#3a4252', .25))
    out += solid(art, ear, mat('#a6aebb', hi='#e6eaf0'), (.4, .3), .8, glass=False)
    out.append(rtone(art, ear, '#5a6272', .4, (40, 52), 18))
    out += dot_eye(art, 28, 48, 2.4)
    out.append(blob(art, 28, 44, 5, 2, '#5a6272', .4, -10))
    tusk = mat('#f6eedb', hi='#ffffff')
    out.append(strip(art, [(32, 72), (26, 82), (17, 86)], 7, 2.4, art.lin([(0, '#fffaf0'), (1, '#d8ccb0')])))
    for x in (46, 51, 92, 97):
        out.append(ellipse(x, 116, 2.4, 1.6, '#e8e2d6'))
    return out


def mammoth(art):
    """Woolly mammoth: a high domed head and a shoulder hump, the back sloping down to a low rump, long shaggy darker
    hair hanging in locks under the belly and over the legs, a small rounded ear, the trunk hanging between the long
    tusks that curve down, forward and up."""
    m = mat('#9a5e32', hi='#d29a66')
    m['deep'] = '#4a240e'
    dark = '#3a1a08'
    out = [shadow(art, 66, 118, 46, 4)]
    tusk = art.lin([(0, '#fffaf0'), (.6, '#f0e4c8'), (1, '#c4b08a')], 0, 0, 1, 1)
    # the far tusk, behind the trunk: only its tip shows in front of it
    out.append(strip(art, [(34, 68), (30, 84), (20, 94), (10, 90), (7, 80)], 6.5, 2, art.lin([(0, '#e6d8b8'), (1, '#a8946c')])))
    out.append(far(art, leg([(68, 84), (70, 102), (70, 116)], [16, 13, 14]), m))
    out.append(far(art, leg([(96, 84), (96, 102), (95, 116)], [15, 13, 14]), m))
    body = [(40, 7), (52, 9), (62, 15), (74, 24), (88, 31), (100, 39), (108, 47), (112, 58), (113, 70), (110, 81),
            (109, 92), (110, 101), (106, 104), (106, 112), (108, 117), (104, 118.5), (92, 118.5), (89, 117), (90, 109),
            (87, 104), (85, 111), (82, 100), (78, 110), (74, 99), (70, 109), (66, 99), (62, 109), (58, 101), (57, 110),
            (59, 117), (55, 118.5), (43, 118.5), (40, 117), (41, 108), (37, 104), (39, 96), (36, 88), (35, 78), (31, 68),
            (27, 76), (25, 88), (24, 100), (22, 108), (18, 113), (12, 113), (9, 108), (13, 106), (15, 96), (14, 80),
            (15, 66), (17, 53), (18, 42), (21, 29), (28, 15)]
    out += solid(art, body, m, (.38, .26), .8, '#e8b080', hl=.28)
    # the long hair darker toward the bottom, hanging over the belly and the legs
    out.append(tone(art, body, [(0, dark, 0), (.45, dark, 0), (.8, dark, .42), (1, dark, .55)], (64, 30), (64, 112)))
    out.append(rtone(art, body, '#ffd8a8', .35, (44, 20), 22))                 # the lit dome of the head
    out.append(rtone(art, body, '#ffd8a8', .25, (70, 24), 18, sx=1.4))          # the lit hump
    for pts in ([(58, 74), (59, 86), (57, 99)], [(70, 72), (72, 86), (70, 101)], [(82, 74), (84, 88), (82, 102)],
                [(97, 76), (99, 88), (102, 99)], [(46, 76), (46, 88), (42, 100)]):
        out.append(soft_line(art, pts, 2.2, dark, .25))                      # a few long locks low on the coat
    # the trunk: a soft shade along its back edge sets it off the cheek and the chest
    out.append(soft_line(art, [(28, 52), (27, 66), (25, 82), (23, 98), (20, 108)], 3.2, dark, .4))
    for y in (92, 100):
        out.append(strip(art, [(15, y), (19, y + 1), (23, y - .5)], 1.2, .4, dark, .35))
    # the small rounded ear behind the eye
    ear = [(44, 30), (51, 27), (55, 33), (54, 42), (48, 46), (44, 40)]
    out.append(path(sd([(x + 1.5, y + 2) for x, y in ear]), dark, .22))
    out.append(path(sd(ear), art.rad([(0, '#a86c3e', .9), (.7, '#7a4422', .85), (1, '#5a2e14', .8)], .35, .3, .8)))
    out += dot_eye(art, 30, 38, 2.4)
    out.append(blob(art, 30, 35, 4.5, 1.8, dark, .4, -10))
    # the near tusk in front of the trunk: down, forward and up
    out.append(strip(art, [(31, 62), (26, 78), (16, 88), (7, 84), (4, 72), (7, 60)], 8.5, 2.2, tusk))
    out.append(strip(art, [(28, 70), (22, 80), (14, 84)], 1.6, .6, '#ffffff', .6))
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
    out += solid(art, [(11, 67), (8, 52), (8, 38), (11, 26), (14, 22), (16, 34), (20, 50), (26, 61)], horn, (.35, .3), .9,
                 glass=False)
    out += solid(art, [(27, 58), (28, 47), (31, 39), (34, 46), (36, 56)], horn, (.35, .3), .9, glass=False)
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
    body = [(4, 64), (6, 50), (13, 43), (23, 41), (30, 35), (33, 29), (39, 29), (42, 35), (47, 32), (51, 29), (55, 34),
            (68, 32), (88, 34), (104, 42), (112, 56), (112, 74), (107, 86), (104, 104), (106, 113), (92, 113), (92, 104),
            (88, 98), (70, 100), (58, 98), (56, 106), (56, 110), (58, 113), (44, 113), (44, 104), (40, 99), (30, 99), (18, 98),
            (8, 94), (3, 84), (3, 72)]
    out += solid(art, body, m, (.42, .28), .78, '#ead8f0', hl=.4)
    out.append(rtone(art, body, '#f2a0a8', .8, (18, 88), 22, sy=.55))          # the pink of the mouth
    out.append(rtone(art, body, '#e89aa4', .45, (76, 98), 30, sy=.35))         # the pink belly
    out.append(rtone(art, body, '#3a2e3e', .3, (60, 104), 30, sy=.4))
    out.append(strip(art, [(40, 48), (43, 64), (42, 82)], 3, .6, '#4e4252', .3))       # the cheek's edge
    out.append(blob(art, 52, 32, 2, 2.4, '#c47a88', .85))
    out += dot_eye(art, 36, 37, 2.4)
    out.append(blob(art, 36, 33, 4, 1.8, '#4e4252', .4))
    out += [strip(art, [(8, 47), (12, 46)], 2, 1, '#3a2e3e'), strip(art, [(16, 45), (19, 44.5)], 1.8, .9, '#3a2e3e')]
    out.append(path(sd([(4, 79), (14, 84), (28, 84), (40, 80), (42, 76), (40, 83), (28, 87), (14, 87)]), '#6a3a48', .9))
    return out


# ---------------------------------------------------------------- mouse and rat

def mouse(art):
    """House mouse: small, grey-brown, a big round thin ear, a pointed pink nose, a beady eye, a long thin pink tail."""
    m = mat('#a59a92', hi='#e2dad4')
    out = [shadow(art, 54, 109, 38, 3.5)]
    out.append(strip(art, [(86, 100), (104, 108), (119, 98), (123, 78), (115, 62)], 5.4, 1.6,
                     art.lin([(0, '#e8a8a8'), (1, '#c87a80')])))
    body = [(9, 85), (13, 79), (21, 73), (29, 67), (34, 61), (32, 50), (35, 39), (44, 32), (54, 34), (58, 44), (55, 56), (62, 55),
            (75, 57), (86, 65), (92, 79), (90, 93), (85, 101), (87, 106), (79, 108), (70, 106), (52, 106), (44, 104),
            (43, 108), (35, 108), (35, 104), (27, 99), (17, 94), (11, 90)]
    out += solid(art, body, m, (.45, .32), .78, '#ece6f0', hl=.4)
    out.append(rtone(art, body, '#f6f0ea', .65, (40, 98), 18, sy=.6))           # pale belly
    out.append(path(sd([(37, 53), (37, 42), (44, 36.5), (52, 38), (54, 46), (50, 55), (43, 58)]),
                    art.rad([(0, '#ffc8cc'), (.6, '#f2a2ac'), (1, '#d88894')], .45, .55, .6)))
    out.append(blob(art, 52, 60, 5, 5, '#5a4e46', .3))
    out.append(strip(art, [(70, 104), (70, 90), (78, 80), (88, 80)], 2.6, .6, '#5a4e46', .25))
    out += dot_eye(art, 26, 74, 2.6)
    out.append(ellipse(10, 85, 2.6, 2.2, art.ball(mat('#f08a9a'), .4, .3, .8)))
    out += [strip(art, [(16, 84), (6, 80)], 1, .4, '#6a5e56', .6), strip(art, [(16, 86), (5, 88)], 1, .4, '#6a5e56', .6)]
    for x in (38, 80):
        out.append(ellipse(x, 107.5, 3.6, 1.6, '#e8a0a8'))
    return out


def rat(art):
    """Brown rat, told from the mouse at a glance: a longer, lower and bigger body, a long pointed snout, small ears set
    back on the head, darker brown-grey fur, a very long naked scaly tail trailing on the ground."""
    m = mat('#7a6a5e', hi='#b8a698')
    out = [shadow(art, 56, 112, 48, 4)]
    tail = [(94, 100), (106, 108), (117, 110), (123.5, 104), (124, 93), (119, 84)]
    out.append(strip(art, tail, 6.5, 1.3, art.lin([(0, '#d8acaa'), (1, '#a87c7c')])))
    for p, a in (((104, 107), 25), ((113, 109.5), 0), ((121, 106), -60), ((123.5, 97), -85)):
        out.append(blob(art, p[0], p[1], .8, 2.6, '#6a4444', .45, a))
    body = [(3.5, 84), (8, 79.5), (16, 74.5), (26, 68), (34, 61), (44, 55), (56, 51), (72, 50), (87, 54), (97, 64),
            (101, 78), (99, 92), (94, 100), (97, 105), (93, 109.5), (76, 109.5), (73, 106), (56, 107), (47, 106),
            (46.5, 109.5), (36, 109.5), (35, 105), (28, 101), (18, 95), (10, 90), (5.5, 87)]
    out += solid(art, body, m, (.45, .32), .78, '#d8ccc4', hl=.36)
    out.append(rtone(art, body, '#c8b8aa', .5, (34, 100), 18, sy=.5))         # the paler underside
    out.append(rtone(art, body, '#3a2a20', .35, (72, 108), 28, sy=.4))
    ear = [(37, 59), (39, 51.5), (44.5, 49), (48, 53), (47, 59), (42, 61.5)]
    out.append(path(sd(ear), art.rad([(0, '#e8b0b0'), (.6, '#c88a8e'), (1, '#8a6a64')], .45, .55, .6)))
    out.append(strip(art, [(76, 106), (76, 92), (84, 78), (94, 76)], 2.8, .6, '#3a2a20', .25))   # the haunch
    out += dot_eye(art, 25, 71, 2.4)
    out.append(ellipse(4.5, 84, 2.4, 2.1, art.ball(mat('#d07a8a'), .4, .3, .8)))
    out += [strip(art, [(12, 83), (3, 78)], .9, .4, '#3a2e26', .6), strip(art, [(12, 85), (2.5, 87)], .9, .4, '#3a2e26', .6)]
    for x in (40, 85):
        out.append(ellipse(x, 109.5, 4.2, 1.7, '#d09898'))
    return out


# ---------------------------------------------------------------- rabbit, chipmunk, beaver, hedgehog

def rabbit(art):
    """Wild rabbit crouching: agouti brown with a pale belly, long ears laid up and back, a big eye, the strong hind leg
    with its long foot, the white cotton tail."""
    m = mat('#a8845e', hi='#e2c49c')
    out = [shadow(art, 60, 111, 44, 4)]
    out.append(far(art, [(40, 50), (44, 26), (53, 8), (59, 7), (60, 18), (54, 38), (49, 52)], m))
    body = [(13, 77), (17, 69), (25, 61), (32, 55), (34, 44), (36, 26), (40, 10), (46, 3), (52, 7), (50, 26), (46, 48),
            (54, 50), (68, 48), (84, 52), (97, 62), (104, 76), (104, 91), (99, 101), (96, 107), (80, 110), (64, 110),
            (54, 108), (48, 108), (46, 110), (37, 110), (37, 105), (33, 98), (25, 93), (18, 88), (13, 83)]
    out += solid(art, body, m, (.45, .3), .8, '#f4d8b0', hl=.42)
    out.append(rtone(art, body, '#f4ead8', .6, (38, 98), 16, sy=.7))
    out.append(path(sd([(38, 34), (41, 17), (46, 8.5), (49, 12), (46, 30), (42, 44)]),
                    art.lin([(0, '#f2c0b8'), (1, '#d89a8e')]), .85))
    out.append(strip(art, [(76, 106), (72, 92), (80, 78), (94, 74)], 3, .6, '#5a3a1e', .28))
    out.append(blob(art, 76, 78, 10, 7, '#ffffff', .2))
    out.append(circle(106, 85, 10.5, art.ball(dict(WHITE_FUR), .4, .3, .8)))
    out += dot_eye(art, 31, 66, 3.4)
    out.append(circle(31, 66, 4.4, art.rad([(0, '#ffffff', 0), (.75, '#ffffff', 0), (1, '#f4e6d0', .8)])))
    out.append(ellipse(14, 77.5, 2.4, 2, art.ball(mat('#d88a8a'), .4, .3, .8)))
    out += [strip(art, [(18, 80), (8, 76)], .9, .4, '#5a4a3a', .5), strip(art, [(18, 82), (7, 84)], .9, .4, '#5a4a3a', .5)]
    return out


def chipmunk(art):
    """Eastern chipmunk sitting up on its haunches: reddish-brown, the dark and white stripes along the side and through
    the eye, the small front paws held up to the mouth, the long hind foot flat on the ground, a slim furry tail raised
    behind (all ONE silhouette with the body)."""
    m = mat('#c47a3c', hi='#f2b882')
    out = [shadow(art, 66, 114, 32, 3.5)]
    body = [(13, 47), (16, 37), (24, 28), (33, 23), (37, 17), (42, 18), (44, 25), (49, 31), (57, 40), (66, 52),
            (74, 66), (80, 79), (84, 66), (87, 50), (92, 34), (99, 21), (107, 13), (114, 12), (118, 18), (116, 30),
            (110, 46), (104, 64), (98, 82), (96, 96), (93, 105), (88, 111), (82, 114), (62, 114.5), (44, 114.5),
            (37, 113), (36, 109.5), (41, 107.5), (52, 106), (50, 99), (46, 90), (42, 82), (37, 76), (30, 71), (22, 67),
            (15, 64), (11.5, 61.5), (12, 58.5), (11, 56), (13, 53.5), (19, 53), (16, 49.5)]
    out += solid(art, body, m, (.42, .3), .8, '#ffc890', hl=.35)
    # the tail a tone deeper, with a paler fringe along its back edge
    tail = [(80, 79), (84, 66), (87, 50), (92, 34), (99, 21), (107, 13), (114, 12), (118, 18), (116, 30), (110, 46),
            (104, 64), (98, 82), (94, 94), (86, 90)]
    out.append(tone(art, tail, [(0, '#5a3010', .55), (.75, '#7a4420', .35), (1, '#f2d8b0', .6)], (88, 60), (110, 66)))
    out.append(rtone(art, body, '#f8e8cc', .85, (42, 90), 14, sy=1.5))         # the cream belly
    out.append(rtone(art, body, '#5a2c10', .35, (82, 104), 18, sy=.6))         # the haunch, shaded below
    out.append(soft_line(art, [(56, 107), (66, 102), (76, 96), (84, 86)], 3, '#5a2c10', .3))   # thigh over the foot
    # stripes along the side: dark, light, dark
    for pts, w, col in (([(50, 33), (60, 45), (68, 59), (73, 74), (75, 88)], 4.6, '#2a1408'),
                        ([(46, 37), (55, 50), (62, 64), (66, 79), (67, 92)], 4, '#fffaf0'),
                        ([(42, 41), (50, 55), (56, 69), (59, 84), (59, 96)], 4, '#2e1608')):
        out.append(strip(art, pts, w, w * .5, col, .9))
    # the face: a dark stripe through the eye, white above and below
    out.append(strip(art, [(20, 41), (28, 37), (38, 31)], 3, 1.5, '#fbeedc', .95))
    out.append(strip(art, [(19, 48), (28, 47), (38, 41)], 2.8, 1.3, '#fbeedc', .95))
    out.append(strip(art, [(17, 44.5), (27, 42), (39, 36)], 2.8, 1.3, '#2e1608', .95))
    out.append(blob(art, 40, 22, 2, 2.6, '#7a4420', .6))
    out += dot_eye(art, 27, 42, 2.6)
    out.append(ellipse(14, 47.5, 1.9, 1.7, '#4a2814'))
    # the forearm and the little fingers at the mouth: carved, not stuck on
    paw = [(19, 53), (26, 56), (34, 62), (40, 70), (37, 76), (30, 71), (22, 67), (15, 64), (11.5, 61.5), (12, 58.5),
           (11, 56), (13, 53.5)]
    out.append(rtone(art, paw, '#ffe0b8', .5, (22, 58), 14))                  # the forearm, lit, in front of the chest
    out.append(soft_line(art, [(20, 53.5), (28, 57), (36, 63), (41, 71)], 2.6, '#5a2c10', .4))   # under the chin
    out.append(soft_line(art, [(16, 64.5), (24, 68), (32, 72.5), (38, 77)], 2.2, '#5a2c10', .3))  # under the arm
    for p0, p1 in (((11.5, 58.5), (16, 58.5)), ((11.5, 56), (16, 56.2))):
        out.append(strip(art, [p0, p1], 1, .4, '#5a2c10', .55))              # the little fingers
    # the toes of the hind foot
    for x in (40, 44):
        out.append(strip(art, [(x, 108.5), (x + 1, 113.5)], .9, .4, '#5a2c10', .45))
    return out


def beaver(art):
    """Beaver on all fours: heavy dark-brown body, small ears, orange incisors, webbed hind foot, the flat scaly paddle
    tail lying on the ground behind it."""
    m = mat('#7a4e2c', hi='#b88a60')
    out = [shadow(art, 64, 112, 54, 4)]
    tail = [(86, 97), (100, 89), (114, 88), (121, 95), (119.5, 106), (107, 112), (91, 110)]
    out += solid(art, tail, mat('#5e4c44', hi='#a8968c'), (.45, .25), .8, '#c8b8b0', hl=.35)
    for a, b in (((96, 92), (106, 112)), ((104, 89.5), (115, 111)), ((111, 89), (119.5, 103)), ((95, 108), (104, 89.5)),
                 ((102, 112), (113, 89)), ((110, 112), (119.5, 94))):
        out.append(strip(art, [a, b], 1.1, .9, '#2a1e1a', .4))
    body = [(9, 80), (11, 72), (19, 64), (29, 58), (35, 54), (37, 49), (42, 48), (44, 52), (56, 49), (74, 51), (90, 59),
            (99, 72), (100, 86), (96, 97), (92, 104), (95, 110), (78, 111), (74, 104), (58, 106), (48, 104), (47, 110),
            (36, 110), (36, 104), (28, 99), (19, 96), (13, 94), (9.5, 90.5), (8.5, 85)]
    out += solid(art, body, m, (.42, .3), .8, '#d8a878', hl=.4)
    out.append(rtone(art, body, '#2a160a', .35, (64, 106), 28, sy=.4))
    out.append(rtone(art, body, '#a87a54', .5, (18, 80), 12))                 # the lighter muzzle
    out.append(strip(art, [(80, 108), (78, 94), (86, 80)], 3, .6, '#3a2010', .3))
    teeth = art.lin([(0, '#ffb04a'), (.5, '#f27a12'), (1, '#c25a06')], 0, 0, 1, 0)
    out.append(ellipse(15, 88.5, 6, 4, art.fade('#2a1408', .55)))                # the mouth behind the teeth
    out += [rect(10.6, 82, 3.6, 8, 1.2, teeth), rect(14.6, 82, 3.6, 8, 1.2, teeth)]
    out.append(ellipse(14, 82.5, 6.5, 2.2, art.fade('#9a6a44', 1)))                # the upper lip over their roots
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
    spine = mat('#5e3a20', hi='#a87a52')
    face = mat('#e8cca4', hi='#fff2dc')
    out = [shadow(art, 66, 110, 46, 4)]
    for x in (52, 92):
        out.append(far(art, [(x - 5, 100), (x + 5, 100), (x + 6, 109), (x - 6, 109)], face))
    # the face and belly: one pale shape under the spines, the snout to the left
    f = [(8, 90), (12, 84), (22, 76), (34, 68), (48, 66), (60, 78), (64, 96), (58, 106), (40, 108), (26, 104), (16, 98),
         (9, 95)]
    out += solid(art, f, face, (.4, .3), .8, '#fff0d8', hl=.35)
    sp = _spikes(72, 96, 52, 58, 192, 360, 13, 13) + [(112, 104), (60, 106), (44, 92), (36, 80)]
    d = sd(sp, .35)
    out.append(path(d, art.ball(spine, .42, .3, .8)))
    out.append(path(d, art.rad([(0, '#f6e2c0', 0), (.74, '#f6e2c0', 0), (.92, '#f6e2c0', .85), (1, '#f6e2c0', .6)],
                               .55, .7, .58)))
    for a in (210, 232, 254, 276, 298, 320, 342):
        p0, p1 = polar(72, 96, 18, a), polar(72, 96, 44, a)
        out.append(strip(art, [p0, p1], 3, .6, '#2e1a0c', .45))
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
    right = [(64, 41), (69, 37), (73, 25), (78, 37), (83, 44), (98, 32), (110, 30), (121, 38), (126, 54), (111, 61),
             (114, 79), (99, 70), (97, 90), (85, 78), (76, 94), (70, 98)]
    sil = right + [(128 - x, y) for x, y in right[::-1][:-1]][:-0 or None]
    sil = right + [(128 - x, y) for x, y in reversed(right[1:-1])] + [(58, 96)]
    sil = right[:-1] + [(70, 96), (64, 93), (58, 96)] + [(128 - x, y) for x, y in reversed(right[1:-1])]
    out = [shadow(art, 64, 118, 30, 3, .15)]
    out += solid(art, sil, mem, (.5, .35), .75, '#b8a0c0', hl=.3)
    for s in (-1, 1):
        wrist = X([(100, 33)], s)[0]
        for tip in X([(125, 53), (113, 77), (97, 88)], s):
            out.append(strip(art, [wrist, tip], 2.8, 1, '#b4a2b6', .75))
        out.append(strip(art, [X([(80, 47)], s)[0], wrist], 3.2, 2.2, '#b4a2b6', .65))
        out.append(path(sd(X([(98, 32), (101, 25), (104, 31)], s), .5), '#e8dccc'))
    body = [(64, 42), (72, 46), (76, 58), (75, 76), (70, 90), (64, 94), (58, 90), (53, 76), (52, 58), (56, 46)]
    out += solid(art, body, fur, (.42, .3), .8, glass=False)
    out.append(path(sd([(56, 47), (54, 36), (56, 26), (61, 37), (67, 37), (72, 26), (74, 36), (72, 47), (64, 52)]),
                    art.ball(fur, .42, .3, .8)))
    for s in (-1, 1):
        out.append(path(sd(X([(68, 39), (71, 31), (72, 39)], s)), '#c89a8e', .8))
        out += dot_eye(art, 64 + s * 4.2, 42, 1.9)
    out.append(ellipse(64, 46.5, 1.8, 1.2, '#2a1a14'))
    out.append(path(sd([(60.8, 49), (62, 52.5), (63.2, 49)], .5), '#ffffff'))
    out.append(path(sd([(64.8, 49), (66, 52.5), (67.2, 49)], .5), '#ffffff'))
    out = out[:1] + fit(out[1:], 1.0)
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
    face = [(64, 47), (80, 51), (88, 64), (82, 79), (64, 85), (46, 79), (40, 64), (48, 51)]
    out += solid(art, face, mat('#f4e6cc', hi='#fffcf4'), (.42, .3), .8, glass=False)
    for s in (-1, 1):
        out.append(path(sd(X([(66, 61), (73, 56), (83, 58), (88, 65), (80, 71), (70, 69)], s)),
                        art.lin([(0, '#4a3020'), (1, '#24160a')])))
        out += dot_eye(art, 64 + s * 10, 62.5, 2.8)
    out.append(ellipse(64, 70, 3.6, 2.6, art.ball(mat('#3a2614'), .4, .3, .8)))
    out.append(path(band_d(64, 70.5, 7, 1.8, 40, 140), '#4a3020'))
    # hooked claws over the branch
    for x in (32, 37, 42, 86, 91, 96):
        out.append(path(sd([(x - 1.8, 28), (x - 2.6, 18), (x + .5, 10.5), (x + 4.5, 11), (x + 1.2, 16), (x + 1.8, 28)], .7),
                        art.lin([(0, '#fbf4e8'), (1, '#8a7c66')])))
    return out


def otter(art):
    """Sea otter floating on its back: the round head raised with the pale face and whiskers, two small paws on the
    chest holding a shell, the webbed hind foot and the tail up out of the water, the water a wide flat surface with
    ripples spreading round it."""
    m = mat('#7a5236', hi='#b88a64')
    out = []
    # the water behind: a wide flat surface, fading at both ends and at the bottom
    back = [(3, 76), (20, 73), (40, 75), (64, 72), (88, 75), (108, 73), (125, 76), (125, 98), (3, 98)]
    out.append(path(sd(back, .5), art.rad([(0, '#5ab8ea', .75), (.7, '#7ccaf0', .5), (1, '#a8dcf6', 0)], 64, 84, 64,
                                          user=True, transform='translate(64 84) scale(1 .32) translate(-64 -84)')))
    body = [(8, 54), (10, 44), (17, 36), (27, 33), (35, 36), (40, 44), (44, 51), (45.5, 45.5), (49.5, 43), (53.5, 45.5),
            (54.5, 51), (57, 51), (57.5, 45.5), (61.5, 43), (65.5, 45.5), (66.5, 52), (74, 55.5), (88, 56), (95, 50),
            (97, 42), (104, 41), (105, 50), (103, 56), (110, 60), (120, 58), (124, 64), (118, 72), (104, 76), (86, 82),
            (64, 86), (42, 84), (26, 78), (14, 68), (9, 61)]
    out += solid(art, body, m, (.42, .3), .8, '#e0b890', hl=.35)
    out.append(rtone(art, body, '#f2e0c0', .95, (24, 50), 17, sx=1.15, mid=.7))  # the pale face and throat
    out.append(rtone(art, body, '#3a2010', .35, (70, 86), 30, sy=.35))
    # the two small paws, darker, carved off the chest by a soft shade
    for x in (49.5, 61.5):
        out.append(rtone(art, body, '#2a1408', .6, (x, 46), 6))
        out.append(soft_line(art, [(x - 4, 51.5), (x, 50), (x + 4, 51.5)], 1.8, '#2a160a', .4))
    # the shell held between them: a little pale fan with ribs
    shell = [(55.5, 51), (51.5, 46), (52.5, 42.5), (55.5, 41.5), (58.5, 42.5), (59.5, 46)]
    out.append(path(sd(shell, .8), art.rad([(0, '#fff4ec'), (.6, '#f6cdbd'), (1, '#d89a8a')], .45, .3, .8)))
    for x in (53.5, 55.5, 57.5):
        out.append(strip(art, [(55.5, 50), (x, 43)], .8, .5, '#c07a6a', .5))
    out.append(path(sd([(97, 43), (100, 38), (103, 42), (105, 39), (106, 46), (102, 50)]), '#5e3c26', .7))   # webbed foot
    out += dot_eye(art, 21, 44, 3.1)
    out.append(blob(art, 30, 35, 2.6, 2.4, '#4a2c18', .7))
    out.append(ellipse(9.5, 51, 3.4, 2.7, art.ball(mat('#2a1a12'), .4, .3, .8)))
    out.append(path(band_d(14, 55, 3.5, 1.4, 20, 150), '#5a3a24'))
    out += [strip(art, [(14, 54), (4, 52)], .9, .4, '#ffffff', .85), strip(art, [(14, 56), (4, 59)], .9, .4, '#ffffff', .85)]
    # the water in front: translucent over the lower body, a light rippled edge
    front = [(4, 79), (20, 75), (36, 78), (52, 75), (68, 79), (84, 76), (100, 79), (116, 75), (124, 80), (120, 90),
             (64, 96), (8, 90)]
    out.append(path(sd(front, .7), art.rad([(0, '#4fb0e4', .7), (.6, '#6cc4ee', .6), (1, '#8fd8f6', 0)], 64, 80, 64,
                                           user=True, transform='translate(64 80) scale(1 .3) translate(-64 -80)')))
    out.append(strip(art, [(18, 76), (28, 77), (44, 76), (60, 78.5), (76, 77), (92, 78.5), (106, 76.8)], 1.6, .6,
                     '#ffffff', .75))
    # ripples spreading from the floating body
    for pts in ([(10, 86), (28, 89), (48, 90)], [(80, 90), (100, 89), (118, 85)], [(30, 94), (64, 96.5), (98, 94)]):
        out.append(strip(art, pts, 1.3, .5, '#ffffff', .6))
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
    out.append(strip(art, [(30, 67), (46, 64), (64, 63), (80, 66), (93, 66), (101, 52), (101, 34), (107, 22), (115, 18)],
                     12, 7, white))
    out.append(strip(art, [(13, 82), (20, 76), (29, 70)], 1.8, 3.4, white))
    out.append(path(sd([(96, 22), (104, 15), (113, 13), (121, 21), (123, 34), (117, 30), (110, 22), (101, 26)]), '#ffffff', .8))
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
            (53, 39), (63, 52), (75, 62), (88, 71), (99, 82), (109, 96), (118, 108), (126, 116), (126, 120), (116, 121),
            (102, 117), (90, 112), (82, 115), (62, 119), (32, 120), (27, 118), (31, 115), (46, 113), (62, 110), (60, 106),
            (51, 101), (50, 92), (49, 82), (46, 74), (43, 68), (37, 67), (30, 67), (26, 65), (28, 61), (35, 58), (38, 52),
            (38, 44), (35, 39), (29, 36), (21, 35), (15, 34)]
    out += solid(art, body, m, (.42, .32), .8, '#ffc890', hl=.4)
    out.append(rtone(art, body, '#f6e0c4', .8, (42, 66), 13, sy=1.7))             # the pale chest and belly
    # the thigh: a big lit oval with a soft shade round its lower front edge
    out.append(rtone(art, body, '#ffe6c0', .6, (72, 86), 19, sx=1.1))
    out.append(strip(art, [(88, 108), (72, 107), (58, 100), (55, 86), (62, 74)], 4.2, .8, '#5a2c0e', .4))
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
    out.append(rtone(art, body, '#ffffff', 1, (22, 78), 18, sx=1.3, mid=.75))     # the white head
    # the white crown stripe from the nose over the head, fading into the grey back
    out.append(path(sd(body), art.rad([(0, '#ffffff', 1), (.65, '#ffffff', .95), (1, '#ffffff', 0)], 27, 70.5, 24,
                                      user=True, transform='translate(27 70.5) rotate(-28) scale(1 .2) translate(-27 -70.5)')))
    # the black stripe from the nose through the eye to the ear
    out.append(strip(art, [(11, 84.5), (20, 79), (28, 73.5), (35, 66)], 3.4, 6.5, art.lin([(0, '#2a2828'), (1, '#0e0c0c')])))
    out.append(blob(art, 33.5, 61.5, 2, 1.6, '#ffffff', .9))
    out.append(circle(24, 73, 2.6, '#3a3434'))
    out += dot_eye(art, 24, 73, 2)
    out.append(ellipse(8.5, 85, 2.6, 2.2, art.ball(mat('#1a1a1e'), .4, .3, .8)))
    return fit(out, 1.06, 60, 112)


# ---------------------------------------------------------------- paw prints

def _paw(art, cx, cy, s, rot):
    m = mat('#5a3828', hi='#a87a64')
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
    return _paw(art, 40, 92, 1.75, -25) + _paw(art, 87, 47, 1.75, -25)


# drawings moved to keep about 2 units of margin (merged into animals.FIT)
FIT = {'1f999': (1, 0, 1.5)}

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
