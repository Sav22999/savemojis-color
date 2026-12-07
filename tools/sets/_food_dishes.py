"""SavEmojis Color — prepared food and asian food."""

from sets._food_kit import *  # noqa: F401,F403

SESAME = '#fff4d6'
NORI = ('#2f4a3a', '#1c3026')
RICE = ('#ffffff', '#dfe4ec')
SAUCE = ('#d8452e', '#a82a1a')


def bowl(y, colors=('#f2f4f8', '#c8d0dc'), inside='#c8d0dc', food=(), deco=None):
    """A round bowl seen from the side; `food` is drawn between its inside and its front."""
    out = [ellipse(64, y, 54, 11, inside)] + list(food)
    front = f'M10 {y}A54 11 0 0 0 118 {y}C118 {y + 40} 96 {y + 60} 64 {y + 60}C32 {y + 60} 10 {y + 40} 10 {y}Z'
    out += P(front, colors, 3.5)
    out.append(rect(44, y + 56, 40, 8, 4, colors[1]))
    if deco:
        out += deco
    out.append(shine(28, y + 22, 5, 12, 30, .5))
    return out


def plate(cx=64, cy=86, rx=58, ry=22, colors=SNOW, inner='#eef1f6'):
    return E(cx, cy, rx, ry, colors, 0, 3, RIM) + [ellipse(cx, cy - 1, rx * .72, ry * .62, inner)]


# ---------------------------------------------------------------- bread & co.

def bread():
    d = 'M14 66C8 42 30 26 64 26C98 26 120 42 114 66C112 72 108 74 106 76V106C106 112 102 116 96 116H32C26 116 22 112 22 106V76C20 74 16 72 14 66Z'
    out = P(d, CRUST, 4)
    out += [path('M30 76H98V104C98 108 96 110 92 110H36C32 110 30 108 30 104Z', '#ffe2a8')]
    for x in (42, 64, 86):
        out.append(rect(x - 3, 36, 6, 22, 3, '#ffd28a', .8, rotate=(20, x, 46)))
    out.append(shine(28, 46, 6, 12, 40, .4))
    return out


def croissant():
    """🥐 a croissant lying down, seen a little from above: seven rolls of dough along a low crescent, each one puffed
    up and with its own shade, so they read as separate rolls; the middle one is the biggest and lies over the others,
    which get smaller towards the two thin horns that bend down. Golden on top, shiny."""
    import math as m
    cx, cy = 64, 98
    bounds = (0, .1, .22, .37, .63, .78, .9, 1)              # the rolls along the crescent (0 = left tip)

    def w(u):                                               # thickness profile: thick in the middle, pointed at the tips
        return m.sin(m.pi * u) ** .65

    def edge(u, k, bump=0.0):                               # k = 0 outer edge, 1 inner edge
        a = m.radians(175 + 190 * u)
        rx = 56 + bump - (30 * w(u)) * k
        ry = 58 + bump - (40 * w(u)) * k
        return cx + rx * m.cos(a), cy + ry * m.sin(a)

    def roll(u0, u1):
        lift = 1 + 10 * w((u0 + u1) / 2)                     # how much the roll puffs out at its top
        n = 14
        top = [edge(u0 + (u1 - u0) * i / n, 0, lift * m.sin(m.pi * i / n)) for i in range(n + 1)]
        side1 = [edge(u1 - .006 * m.sin(m.pi * i / 6), i / 6) for i in range(1, 6)]
        bottom = [edge(u1 - (u1 - u0) * i / n, 1, -2.5 * m.sin(m.pi * i / n)) for i in range(n + 1)]
        side0 = [edge(u0 + .006 * m.sin(m.pi * i / 6), 1 - i / 6) for i in range(1, 6)]
        pts = top + side1 + bottom + side0
        d = 'M' + 'L'.join(f'{num(x)} {num(y)}' for x, y in pts) + 'Z'
        hi = [edge(u0 + (u1 - u0) * (.15 + .7 * i / 10), .16, lift * .7 * m.sin(m.pi * (.15 + .7 * i / 10))) for i in range(11)]
        return P(d, ('#e7a03f', '#a5601a'), 3) + [path(strip_d(hi, 3 + 7 * w((u0 + u1) / 2), taper=lambda t: .3 + .7 * m.sin(m.pi * t)), '#f8c870', .95)]

    out = []
    for i in (0, 6, 1, 5, 2, 4, 3):                         # from the tips to the middle: the middle roll lies on top
        u0, u1 = bounds[i], bounds[i + 1]
        out += roll(max(0.0, u0 - .015), min(1.0, u1 + .015))
    out += [shine(54, 40, 9, 3.6, -12, .55), shine(26, 62, 4, 2, -50, .4)]
    return out


def baguette():
    """🥖 a baguette: long and slim, the ends pointed, a golden crust with the diagonal scores opening into lighter
    crumb with a raised edge, a little flour."""
    crust, shade, top = '#d98f3e', '#a8622a', '#e7a95a'
    body = smooth_d([(3, 66), (14, 56), (40, 50), (88, 50), (114, 56), (125, 64), (114, 74), (88, 79), (40, 79), (14, 74)])
    parts = [path(body, shade, transform='translate(.4 4.2)'), path(body, crust),
             path(smooth_d([(12, 60), (40, 53), (88, 53), (116, 59), (100, 64), (64, 63), (28, 65)]), top)]
    for x in (26, 45, 64, 83, 102):
        parts += [ellipse(x + 1, 63.5, 10, 3.2, '#b8702c', rotate=-22),         # the raised edge of the cut
                  ellipse(x, 62, 9, 2.6, '#f6d79a', rotate=-22)]                 # crumb opening in the cut
    for x, y in ((34, 70), (56, 72), (74, 70), (96, 69), (20, 66)):
        parts.append(circle(x, y, 1.2, WHITE, .45))
    parts.append(shine(40, 55, 14, 2.2, -4, .45))
    return [rot(parts, -40)]


def flatbread():
    """A round, puffy pita/naan seen from slightly above, with diagonal grill marks."""
    import random
    rnd = random.Random(7)
    cx, cy, rx, ry = 64, 64, 55, 42

    def outline(dx=0.0, dy=0.0, k=1.0):
        pts = []
        for i in range(36):
            t = 2 * math.pi * i / 36
            wob = 1 + .025 * math.sin(3 * t + .6) + .012 * math.sin(5 * t + 1)
            pts.append((cx + dx + rx * k * wob * math.cos(t), cy + dy + ry * k * wob * math.sin(t)))
        return pts
    out = [path(smooth_d(outline(3, 7)), '#a86a2c'),               # shade
           path(smooth_d(outline(0, 5)), '#d4924a'),               # the side of the bread
           path(smooth_d(outline()), '#ecb466'),                   # toasted rim
           path(smooth_d(outline(-2, -2, .86)), '#f6d48e'),        # soft, puffed top
           path(smooth_d(outline(-6, -6, .55)), '#fbe4b0')]
    # golden blisters
    for x, y, r in ((-30, -14, 7), (20, 18, 8), (30, -20, 5), (-14, 22, 5), (4, -26, 4)):
        out.append(ellipse(cx + x, cy + y, r * 1.3, r, '#e9a95a', .7, rnd.uniform(-20, 20)))
    out.append(shine(cx - 26, cy - 22, 13, 5, -28, .55))
    # grill marks: parallel diagonal bars, cut to fit the top
    ang = math.radians(-38)
    ux, uy = math.cos(ang), math.sin(ang)
    nx, ny = -uy, ux
    for s in (-27, -9, 9, 27):
        px, py = cx - 2 + nx * s, cy - 2 + ny * s
        a = (ux / (rx * .8)) ** 2 + (uy / (ry * .8)) ** 2
        b = 2 * ((px - cx) * ux / (rx * .8) ** 2 + (py - cy) * uy / (ry * .8) ** 2)
        c = ((px - cx) / (rx * .8)) ** 2 + ((py - cy) / (ry * .8)) ** 2 - 1
        half = (-b + math.sqrt(b * b - 4 * a * c)) / (2 * a)
        mid = -b / (2 * a)
        L = 2 * (half - mid) * .86
        mx, my = px + ux * mid, py + uy * mid
        out += [rect(mx - L / 2 + 1, my - 2.2 + 1.2, L, 4.4, 2.2, '#e3a85e', .8, (math.degrees(ang), mx + 1, my + 1.5)),
                rect(mx - L / 2, my - 2.2, L, 4.4, 2.2, '#bd7a3a', None, (math.degrees(ang), mx, my))]
    for x, y in ((-36, 6), (-22, -28), (14, -2), (38, 4), (-4, 30), (26, 30), (-44, -10), (40, -24)):
        out.append(circle(cx + x, cy + y, 1.6, '#9a5620', .8))
    return out


def pretzel():
    c = '#b8642a'
    sh = '#86421a'
    out = []
    for col, dx in ((sh, 3), (c, 0)):
        out += [band(42 + dx, 54 + dx, 25, 15, 0, 359.5, col), band(86 + dx, 54 + dx, 25, 15, 0, 359.5, col),
                curve((22 + dx, 66 + dx), (106 + dx, 66 + dx), -40, 15, col)]
    for x, y in ((30, 40), (52, 32), (78, 34), (98, 40), (36, 92), (64, 102), (92, 92), (22, 74), (104, 72)):
        out.append(rect(x, y, 4, 4, 1, SESAME, rotate=(30, x + 2, y + 2)))
    out.append(shine(30, 38, 5, 3, -30, .5))
    return out


def bagel():
    out = [ellipse(67, 77, 54, 40, '#a8622a'), ellipse(64, 72, 54, 40, '#d8954a'), ellipse(64, 64, 50, 32, '#e8ae62')]
    out += [ellipse(64, 66, 16, 10, '#a8622a'), ellipse(64, 68, 14, 7, '#fff8ec', 1)]
    out[-1] = ellipse(64, 68, 13, 6.5, '#7a4420')
    for x, y, a in ((34, 56, 30), (48, 44, -20), (80, 44, 20), (96, 58, -30), (92, 80, 10), (36, 80, -10), (64, 88, 0), (62, 46, 80)):
        out.append(ellipse(x, y, 3, 1.6, SESAME, rotate=a))
    out.append(shine(36, 52, 10, 5, -25, .45))
    return out


def pancakes():
    out = plate(64, 104, 58, 16)
    for i, y in enumerate((92, 78, 64, 50)):
        out += [ellipse(66, y + 6, 46, 13, '#b8742e'), ellipse(64, y + 2, 46, 13, '#e8a552'), ellipse(64, y - 1, 44, 11, '#f6c674')]
    out += [path('M28 46C40 36 88 36 100 46C100 54 96 58 94 66C92 70 88 70 88 64C86 56 70 58 60 58C50 58 40 58 36 66C34 70 30 70 30 64C30 56 28 52 28 46Z',
                 '#c8601a', .9)]
    out += R(54, 34, 22, 12, 3, ('#ffe27a', '#e8b83a'), 2) + [shine(36, 46, 8, 3, -10, .5)]
    return out


def waffle():
    parts = R(16, 16, 96, 96, 20, CRUST, 4)
    parts.append(rect(22, 22, 84, 84, 16, '#f2bd68'))
    for i in range(4):
        for j in range(4):
            parts.append(rect(27 + i * 19.5, 27 + j * 19.5, 14, 14, 3.5, '#c97e30'))
    parts.append(shine(30, 30, 9, 4, -35, .5))
    return [rot(parts, -12)]


def cheese():
    out = P('M12 64L92 24L116 60V102C116 108 112 112 106 112H22C16 112 12 108 12 102Z', ('#ffcf3a', '#e0a01a'), 4)
    out += [path('M12 64L92 24L116 60Z', '#ffe07a')]
    for x, y, r in ((36, 84, 8), (70, 92, 6), (96, 80, 7), (54, 74, 4), (86, 100, 4), (66, 50, 5), (82, 38, 3)):
        out += [circle(x, y, r, '#e0a01a'), circle(x + r * .25, y + r * .25, r * .7, '#c8860e')]
    out.append(shine(40, 56, 10, 3, -26, .55))
    return out


def meat_on_bone():
    """🍖 a roast on the bone: a big rounded joint with a browned crust; at its narrow end the cut shows the pink meat
    with its ring of fat, and the bone comes out of it, ending in a double knob."""
    meat = smooth_d([(38, 46), (54, 38), (80, 40), (104, 52), (116, 76), (110, 100), (90, 114), (64, 112), (48, 98), (38, 74), (34, 56)])
    bone = ('#f6f2e8', '#d3cabb')
    out = [path(meat, '#7e3317', transform='translate(3.5 3.5)'), path(meat, '#b5532a'),
           path(smooth_d([(48, 46), (66, 42), (90, 48), (108, 64), (96, 62), (74, 54), (56, 54)]), '#cf7038'),
           curve((70, 96), (104, 70), 8, 3.5, '#93401f', .6), curve((60, 80), (90, 60), 6, 3, '#93401f', .5)]
    out += [ellipse(41, 50, 15, 9, '#f3d9b5', rotate=-45), ellipse(41.5, 50.5, 11, 6, '#e0756a', rotate=-45),
            ellipse(39, 49, 5, 2.4, '#ef9a8c', rotate=-45)]
    out += [line(38, 47, 18, 27, 11, bone[1]), line(36, 45, 16, 25, 11, bone[0])]
    out += C(10, 26, 8, bone, 2.5) + C(20, 14, 8, bone, 2.5) + [circle(17, 22, 6.5, bone[0])]
    out += [shine(64, 48, 9, 3.5, -20, .45), shine(8, 22, 2.5, 1.5, -30, .6)]
    return out


def poultry_leg():
    """🍗 a roast drumstick: the round, crispy meat at the top right, tapering to the bone at the bottom left, which ends
    in two white knobs; a light band of cartilage where the bone comes out."""
    meat = smooth_d([(44, 72), (46, 46), (62, 24), (88, 14), (112, 24), (120, 48), (110, 72), (86, 86), (62, 90), (50, 86)])
    out = [line(52, 80, 26, 106, 13, '#d7dce6'), line(50, 78, 24, 104, 11, '#f7f8fb')]
    out += C(16, 101, 9, ('#f7f8fb', '#d7dce6'), 2.5) + C(27, 113, 9, ('#f7f8fb', '#d7dce6'), 2.5)
    out += [ellipse(14, 98, 3, 2, WHITE, .9, -40)]
    out += P(meat, ('#d9822b', '#9e4f15'), 4)
    # crispy skin: darker roasted patches and a golden top
    for x, y, rx, ry, a in ((96, 30, 9, 5, 20), (72, 60, 10, 6, -30), (104, 60, 7, 4, -50), (60, 36, 6, 4, -40), (84, 76, 8, 4, -20)):
        out.append(ellipse(x, y, rx, ry, '#ab5a17', .55, a))
    out += [path(smooth_d([(58, 40), (70, 26), (90, 20), (106, 26), (92, 26), (74, 32)]), '#f2ae54', .9),
            ellipse(50, 80, 7, 5, '#f3e3c8', 1, -45), shine(78, 24, 9, 4, -25, .45)]
    return out


def cut_of_meat():
    """🥩 a thick T-bone steak lying flat: the red meat marbled with fat, the white fat rim, the T of the bone, and the
    cut side of the slab showing its thickness at the bottom."""
    outer = smooth_d([(14, 56), (24, 34), (50, 22), (82, 24), (106, 38), (114, 62), (104, 86), (78, 100), (48, 100), (24, 86)])
    inner = smooth_d([(24, 58), (32, 38), (54, 30), (80, 32), (98, 44), (104, 62), (96, 82), (76, 92), (50, 92), (30, 82)])
    out = [path(outer, '#7e1f26', transform=tr(3, 11)), path(outer, '#b8363e', transform=tr(0, 8)), path(outer, '#e9c9a4', transform=tr(0, 3)),
           path(outer, '#fbe8d0'), path(inner, '#d83c48')]
    for p0, p1, b, t in (((34, 52), (54, 40), 4, 2.2), ((70, 46), (96, 56), -4, 2.4), ((40, 74), (60, 86), 3, 2),
                         ((74, 74), (92, 70), 3, 1.8), ((30, 64), (44, 66), -2, 1.6), ((82, 84), (94, 78), 2, 1.6)):
        out.append(curve(p0, p1, b, t, '#f6b8bc', .75))
    bone = '#f4ead8'
    out += [line(64, 36, 58, 90, 7, '#d6c6ac'), line(62, 34, 56, 88, 7, bone),
            curve((42, 40), (84, 36), 4, 6.5, '#d6c6ac'), curve((40, 38), (82, 34), 4, 6.5, bone)]
    out += [shine(36, 44, 9, 3.5, -30, .5), shine(90, 30, 6, 2, 20, .55)]
    return out


def strip(y, amp, t, colors, x0=6, x1=122, n=3):
    """A wavy strip from x0 to x1 (bacon, ribbons, lettuce)."""
    w = (x1 - x0) / n
    top = f'M{x0} {y}' + ''.join(f'Q{num(x0 + w * (i + .5))} {num(y + (amp if i % 2 else -amp))} {num(x0 + w * (i + 1))} {y}' for i in range(n))
    bot = ''.join(f'Q{num(x1 - w * (i + .5))} {num(y + t + (amp if (n - 1 - i) % 2 else -amp))} {num(x1 - w * (i + 1))} {y + t}' for i in range(n))
    return P(top + f'L{x1} {y + t}' + bot + 'Z', colors, 3)


def bacon():
    """🥓 two rashers of bacon, wavy from the frying: red meat with long stripes of fat, the edges darker and crisp."""
    out = []
    for y0, sh in ((56, False), (100, True)):
        pts = [(10 + 108 * t, y0 - 32 * t + 6 * math.sin(2 * math.pi * 2 * t)) for t in [i / 40 for i in range(41)]]
        out += [path(strip_d(pts, 24), '#7e2618', transform=tr(2.5, 3)), path(strip_d(pts, 24), '#a8361f'),
                path(strip_d(pts, 20), '#c94a31'),
                path(strip_d(_offset(pts, 5), 5), '#f7d7b6'), path(strip_d(_offset(pts, -4), 3.2), '#f2c39c'),
                path(strip_d(_offset(pts, -8.5), 2), '#e08a6a', .8)]
        if not sh:
            out.append(shine(28, 50, 9, 2.2, -16, .45))
    return out


def hamburger():
    out = P('M12 96H116C116 108 108 116 98 116H30C20 116 12 108 12 96Z', BREAD, 3)
    out += P('M10 76H118C122 76 122 92 116 92H12C6 92 6 76 10 76Z', ('#7a3a1c', '#55240e'), 3)
    out += [path('M18 74L110 74L112 82L94 96L86 80L74 80Z', '#ffcf3a')]
    out += strip(66, 4, 10, ('#5cc24a', '#3a9430'), 10, 118, 6)
    out += P('M12 64C12 30 36 14 64 14C92 14 116 30 116 64C116 70 112 72 106 72H22C16 72 12 70 12 64Z', BREAD, 3.5)
    for x, y, a in ((40, 36, -30), (58, 28, 10), (78, 32, -10), (94, 44, 30), (66, 46, 0), (48, 52, 20), (84, 56, -20)):
        out.append(ellipse(x, y, 3.5, 2, SESAME, rotate=a))
    out.append(shine(32, 36, 10, 5, -35, .45))
    return out


def fries():
    """🍟 french fries in their red box: golden sticks of different heights, leaning a little, lighter on the lit
    side and browned at the tips; the box scooped lower in the middle of its front."""
    out = [path('M22 50C40 42 88 42 106 50L104 60H24Z', '#9e1c22')]                      # the inside back of the box
    for x, a, top in ((34, -16, 20), (46, -9, 12), (58, -3, 18), (70, 3, 8), (82, 9, 16), (94, 15, 22),
                      (40, -12, 30), (64, 0, 28), (88, 12, 32), (52, -6, 34), (76, 6, 30)):
        rr = (a, x, 96)
        out += [rect(x - 4.5 + 1.5, top + 1.5, 9, 86 - top, 2.5, '#d9961c', rotate=rr), rect(x - 4.5, top, 9, 86 - top, 2.5, '#ffcf3f', rotate=rr),
                rect(x - 4.5, top, 3.2, 86 - top, 1.6, '#ffe48a', rotate=rr), rect(x - 4.5, top, 9, 3.4, 1.7, '#e8a42a', rotate=rr)]
    box = 'M18 52C34 60 50 64 64 64C78 64 94 60 110 52L98 116C97 120 94 122 90 122H38C34 122 31 120 30 116Z'
    out += P(box, ('#e8403c', '#b8232b'), 3.5)
    out += [path('M18 52C34 60 50 64 64 64C78 64 94 60 110 52L109 58C94 66 78 70 64 70C50 70 34 66 19 58Z', '#ff7262'),
            path('M26 90H102L100 98H28Z', '#ffd24d'), path('M27 102H101L100 106H28Z', '#ffd24d'),
            shine(30, 76, 3.5, 12, 12, .45)]
    return out


def hot_dog():
    """🌭 a hot dog: the sausage lying in the split bun, the back half of the bun behind it and the front half in
    front, a zigzag of mustard on top, the ends of the sausage sticking out."""
    D = tr(1.24, 4.06)
    bun_b = 'M14 62C14 46 34 40 64 40C94 40 114 46 114 62Z'
    sausage = 'M14 56H114A10 10 0 0 1 114 76H14A10 10 0 0 1 14 56Z'
    bun_f = 'M10 66C10 92 34 96 64 96C94 96 118 92 118 66C100 74 84 76 64 76C44 76 28 74 10 66Z'
    zig = [(20 + 6 * i, 60 + (3 if i % 2 else -2)) for i in range(16)]
    parts = [path(bun_b, '#c98a34', transform=D), path(bun_b, '#f0b45a'), path('M22 52C40 46 88 46 106 52C88 50 40 50 22 52Z', '#ffd28a'),
             path(sausage, '#8e2e1e', transform=D), path(sausage, '#c8503a'), rect(14, 58, 100, 4, 2, '#e07a5a'),
             path(strip_d(zig, 3.4), '#ffd21f'),
             path(bun_f, '#c98a34', transform=D), path(bun_f, '#f6c36a'), path('M10 66C28 74 44 76 64 76C84 76 100 74 118 66L117 70C100 78 84 80 64 80C44 80 28 78 11 70Z', '#ffe3a8'),
             shine(30, 84, 10, 2.4, 8, .45), shine(30, 47, 8, 2, -6, .45)]
    return [rot(parts, -28)]


def sandwich():
    """🥪 a sandwich seen from the front and a little from above and the right, a thick square block: the top slice of
    bread (soft crumb on top, golden crust round its domed edge), then the filling sticking out on the front and on
    the side (frilly lettuce, slices of tomato, cheese with a corner hanging down, ham), and the bottom slice."""
    out = [path('M10 56L34 36H118V72L96 92H10Z', '#b98450', transform=tr(3, 3.5))]
    # bottom slice
    out += [rect(10, 80, 86, 12, 2, '#e8b468'), path('M96 80L118 60V72L96 92Z', '#c98a34')]
    # ham, cheese, tomato, lettuce
    out += [rect(8, 74, 90, 6, 3, '#f29aa6'), path('M96 74L118 54V60L96 80Z', '#e07f8e'),
            rect(8, 70, 90, 5, 2, '#ffd24d'), path('M96 70L118 50V55L96 75Z', '#f0b82a'),
            path('M9 70L3 84L17 74Z', '#ffd24d'), path('M118 50L125 60L118 56Z', '#ffd24d')]
    for x in (24, 50, 76):
        out += [ellipse(x, 68, 10, 4.5, '#e8403c'), ellipse(x - 3, 67, 1.6, 1, '#ff9a8a'), ellipse(x + 3, 68, 1.6, 1, '#ff9a8a')]
    out += [path('M106 61L118 50V54L108 64Z', '#e8403c')]
    lettuce = [(6, 66)] + [(10 + 7 * i, 69 if i % 2 else 61) for i in range(14)] + [(102, 64), (98, 68), (6, 69)]
    out += [path(smooth_d(lettuce), '#6cc24a'),
            path(smooth_d([(96, 62), (101, 55), (106, 54), (110, 49), (114, 48), (120, 42), (120, 48), (110, 57), (98, 66)]), '#5aae3c')]
    # top slice
    out += [rect(10, 56, 86, 8, 2, '#e8b468'), path('M96 56L118 36V44L96 64Z', '#c98a34'),
            path('M10 56L34 36C36 26 46 20 56 22C64 14 84 14 92 22C104 20 114 26 118 36L96 56Z', '#e3aa5c'),
            path('M17 53L37 38C39 30 48 25 57 27C65 20 83 20 90 27C101 25 110 30 113 38L94 53Z', '#fbecc8'),
            shine(42, 42, 9, 3, -30, .55)]
    return out


def taco():
    """🌮 a taco seen from the side: the folded hard shell (the back half rising behind), full of minced meat,
    shredded lettuce, diced tomato and grated cheese poking out of the top."""
    shell = 'M8 70A56 56 0 0 0 120 70Z'
    out = [path(shell, '#d9a040', transform=tr(6, -6)), path(shell, '#c48a30', transform=tr(9, -3))]
    for x in range(18, 112, 12):                                                    # minced meat
        out.append(circle(x, 64 - (x % 3) * 2, 7, '#8a4a24'))
    for i, x in enumerate(range(12, 118, 8)):                                       # lettuce frills
        out.append(circle(x, 58 + (4 if i % 2 else 0), 6, '#6cc24a' if i % 3 else '#8fd65a'))
    for x, y in ((26, 54), (48, 50), (70, 54), (92, 50), (38, 58), (82, 58)):         # tomato
        out.append(rect(x - 4, y - 4, 8, 8, 2, '#e8403c'))
    for x, y, a in ((32, 52, 30), (58, 48, -20), (76, 50, 40), (100, 56, -30), (18, 60, 20)):   # cheese
        out.append(rect(x - 5, y - 1.5, 10, 3, 1.5, '#ffd24d', rotate=(a, x, y)))
    out += P(shell, ('#f2bd55', '#c98a34'), 3)
    for x, y in ((32, 90), (52, 104), (76, 98), (96, 86), (64, 114), (44, 80), (86, 110)):
        out.append(circle(x, y, 2, '#d9963c'))
    out += [path('M10 70H118L117 75H11Z', '#ffd98a'), shine(30, 86, 4, 10, 40, .45)]
    return out


def burrito():
    """🌯 a burrito half wrapped in foil: the rolled tortilla with its folds; at the open end the filling of rice,
    beans, meat, lettuce and tomato; the crinkled foil round the other half."""
    D = tr(-.18, 4.24)
    parts = [path('M10 64A24 24 0 0 1 34 40H104A24 24 0 0 1 104 88H34A24 24 0 0 1 10 64Z', '#cfae6a', transform=D),
             path('M10 64A24 24 0 0 1 34 40H104A24 24 0 0 1 104 88H34A24 24 0 0 1 10 64Z', '#f3d9a0'),
             curve((66, 41), (80, 87), 8, 2.4, '#dcbf80'), curve((88, 41), (96, 87), 6, 2.4, '#dcbf80'),
             rect(56, 46, 46, 5, 2.5, '#fbe9c2'),
             ellipse(106, 64, 14, 24, '#e8c98a'), ellipse(107, 64, 10.5, 19.5, '#f6f0e2')]
    for x, y, c, r in ((104, 54, '#8a4a24', 3.4), (110, 60, '#5a2e1e', 2.2), (103, 66, '#6cc24a', 3), (109, 72, '#e8403c', 2.6),
                       (105, 76, '#8a4a24', 3), (110, 50, '#6cc24a', 2.2), (101, 60, '#5a2e1e', 2), (108, 66, '#ffd24d', 2)):
        parts.append(circle(x, y, r, c))
    foil = 'M6 64A26 26 0 0 1 32 37H56L60 44L55 52L61 60L55 68L61 76L55 84L58 91H32A26 26 0 0 1 6 64Z'
    parts += [path(foil, '#97a3b3', transform=D), path(foil, '#cdd5df'), path('M14 50L24 46L20 56L32 52L26 64Z', '#e8edf3'),
              path('M18 74L30 70L26 82L38 78Z', '#b4bfcc'), path('M38 44L48 42L44 52Z', '#b4bfcc'),
              shine(24, 47, 6, 2.2, -30, .6), shine(70, 46, 12, 2.4, -2, .45)]
    return [rot(parts, -35)]


def tamale():
    """🫔 a tamale in its corn husk: the husk opened like a boat, tied at one end, the log of yellow masa lying in it
    and, at its cut end, the red filling."""
    husk, hs, fib = '#e3cf8a', '#ab934e', '#c9b06a'
    back = smooth_d([(2, 64), (16, 54), (46, 44), (92, 42), (118, 48), (126, 60), (118, 72), (92, 84), (46, 86), (16, 76)])
    parts = [path(back, hs, transform='translate(1.5 4)'), path(back, husk)]
    for y0, y1 in ((52, 50), (60, 58)):
        parts.append(curve((22, y0 + 6), (116, y1), 3, 1.4, fib, .7))
    masa = 'M36 52H98A14 14 0 0 1 98 80H36A14 14 0 0 1 36 52Z'
    parts += [path(masa, '#e2ac40', transform='translate(1.5 4)'), path(masa, '#ffd36a'),
              ellipse(101, 66, 10, 14, '#f3bf50'), ellipse(102, 67, 5.5, 8.5, '#c4452c'),
              circle(100, 64, 1.4, '#7a2416'), circle(104, 70, 1.4, '#7a2416'), circle(101, 71, 1.1, '#e8743c')]
    front = smooth_d([(14, 72), (40, 74), (70, 76), (98, 74), (118, 72), (106, 84), (70, 92), (36, 90), (14, 80)])
    parts += [path(front, hs, transform='translate(1.5 4)'), path(front, '#ead79a')]
    for y in (80, 85):
        parts.append(curve((24, y), (104, y - 3), 2, 1.4, fib, .75))
    parts += [rect(14, 55, 7, 26, 3.5, '#b89a52', rotate=(-8, 17, 68)), rect(15, 55, 3, 26, 1.5, '#d9c27c', rotate=(-8, 17, 68)),
              shine(54, 57, 14, 2.6, -2, .5)]
    return [rot(parts, -25)]


def stuffed_flatbread():
    out = []
    for x, y, c in ((34, 44, '#5cc24a'), (56, 34, '#e8403c'), (78, 34, '#5cc24a'), (98, 44, '#b85a2a'), (46, 36, '#b85a2a'), (88, 38, '#ffcf3a')):
        out.append(circle(x, y, 13, c))
    out += P('M12 52C30 62 98 62 116 52C118 94 96 120 64 120C32 120 10 94 12 52Z', ('#f4d698', '#cfa860'), 4)
    out += [path('M12 52C30 62 98 62 116 52C110 66 18 66 12 52Z', '#e6be72')]
    for x, y in ((34, 84), (56, 100), (82, 94), (98, 76), (64, 78)):
        out.append(ellipse(x, y, 4, 3, '#c08840', .7))
    out.append(shine(28, 76, 4, 12, 20, .45))
    return out


def falafel():
    """🧆 falafel on a plate: craggy deep-fried balls, golden brown with darker crunchy bits and sesame seeds; one cut
    in half shows the green inside of chickpeas and herbs."""
    out = plate(64, 100, 58, 18)
    for x, y, r in ((38, 68, 19), (78, 64, 19), (56, 88, 20)):
        d = _bumpy(x, y, r)
        out += [path(d, '#6e3a16', transform='translate(3 3)'), path(d, '#a8622a'),
                ellipse(x - 4, y - 5, r * .62, r * .5, '#c47a36', .8, -30)]
        for dx, dy in ((-7, 5), (6, 7), (8, -4), (-2, 11), (2, -1)):
            out.append(circle(x + dx, y + dy, 1.6, '#7a3f17', .8))
        for dx, dy, a in ((-5, -9, 30), (5, -11, -20), (10, 2, 60)):
            out.append(ellipse(x + dx, y + dy, 1.8, 1, '#fff1d0', rotate=a))
        out.append(shine(x - 7, y - 9, 4.5, 2.4, -35, .4))
    # the half, its cut face towards us
    out += [path(_bumpy(94, 90, 18), '#6e3a16', transform='translate(3 3)'), path(_bumpy(94, 90, 18), '#8a4c1e'),
            circle(94, 90, 14.5, '#93c45a'), circle(92, 88, 10, '#a6d26c', .8)]
    for dx, dy, c in ((-6, -4, '#5f8f33'), (5, 6, '#5f8f33'), (-2, 8, '#5f8f33'), (7, -6, '#5f8f33'), (0, 0, '#e3eeb0'),
                      (-8, 5, '#e3eeb0'), (6, -1, '#e3eeb0'), (2, -9, '#e3eeb0')):
        out.append(circle(94 + dx, 90 + dy, 1.5, c, .9))
    out += leaf(14, 98, 18, 9, -150) + leaf(16, 96, 16, 8, -110)
    return out


def egg():
    d = 'M64 8C88 8 108 46 108 76C108 104 88 122 64 122C40 122 20 104 20 76C20 46 40 8 64 8Z'
    return P(d, ('#fbf2e2', '#dccbb0'), 4, '#e6dccb') + [shine(44, 42, 9, 18, 25, .6), circle(36, 70, 3.5, WHITE, .5)]


def fried_egg(cx, cy, s=1):
    d = 'M-30 -8C-34 -26 -14 -34 0 -28C14 -36 34 -26 32 -8C40 4 30 26 10 26C-6 34 -30 26 -30 10C-40 4 -36 -4 -30 -8Z'
    parts = [path(d, WHITE), circle(2, 0, 13, '#ffb21a'), circle(0, -2, 12, '#ffc83a'), ellipse(-5, -7, 4, 2.5, WHITE, .6, -35)]
    return g(parts, f'translate({cx} {cy}) scale({s})')


def cooking():
    out = [line(86, 86, 122, 118, 13, '#3a3f4b')]
    out += C(54, 60, 48, ('#4a505e', '#2a2e38'), 4) + [circle(54, 60, 40, '#353a46')]
    out.append(fried_egg(54, 60, 1.1))
    out.append(shine(30, 32, 10, 4, -40, .3))
    return out


def shallow_pan():
    out = [line(6, 64, 22, 64, 12, '#3a3f4b'), line(106, 64, 122, 64, 12, '#3a3f4b')]
    out += E(64, 68, 50, 34, ('#4a505e', '#2a2e38'), 0, 4) + [ellipse(64, 66, 44, 28, '#f2b42a')]
    for x, y in ((40, 58), (58, 50), (80, 54), (86, 74), (48, 78), (66, 70)):
        out.append(circle(x, y, 3.5, '#5cc24a'))
    for x, y, a in ((50, 62, 30), (76, 64, -20), (62, 82, 10)):
        out.append(band(x, y, 7, 5, 200, 470, '#ff7a4a'))
    out += [path(rounded_polygon([(84, 44), (100, 56), (88, 60)], 3), '#ffe04a'), shine(34, 52, 8, 4, -30, .35)]
    return out


def pot_of_food():
    out = steam((48, 64, 80), 4, 26)
    out += [line(4, 54, 20, 54, 10, '#4a505e'), line(108, 54, 124, 54, 10, '#4a505e')]
    out += [ellipse(64, 46, 52, 13, '#3a3f4b'), ellipse(64, 48, 48, 10, '#e8803a')]
    for x, y, c in ((40, 46, '#ffcf3a'), (58, 50, '#5cc24a'), (76, 45, '#e8403c'), (90, 50, '#ffe0a0'), (50, 44, '#b85a2a')):
        out.append(ellipse(x, y, 6, 3.5, c))
    out += P('M12 46A52 13 0 0 0 116 46V96C116 112 100 120 82 120H46C28 120 12 112 12 96Z', ('#5a6070', '#3a3f4b'), 3.5)
    out.append(shine(24, 70, 4, 16, 10, .35))
    return out


def fondue():
    out = [line(70, 70, 112, 8, 4, '#a3aebd'), rect(104, 6, 12, 8, 3, '#7a4524', rotate=(-56, 110, 10))]
    out += [ellipse(64, 52, 46, 12, '#e8b02a'), ellipse(64, 54, 40, 8, '#ffd24d')]
    out += C(70, 58, 9, BREAD, 2)
    out += P('M18 52A46 12 0 0 0 110 52C110 82 92 98 64 98C36 98 18 82 18 52Z', ('#d8452e', '#a82a1a'), 3.5)
    out += [rect(34, 98, 6, 18, 3, '#4a505e'), rect(88, 98, 6, 18, 3, '#4a505e'), rect(24, 112, 80, 8, 4, '#4a505e'),
            path('M52 116C52 108 58 102 64 100C70 102 76 108 76 116Z', '#ff9a2e'), shine(30, 66, 4, 10, 20, .45)]
    return out


def bowl_with_spoon():
    food = [ellipse(64, 50, 48, 8, '#fff8ec')] + [circle(x, 48 + (i % 2) * 2, 4.5, '#e8a552') for i, x in enumerate(range(30, 100, 10))]
    out = [line(70, 50, 108, 6, 7, '#a3aebd'), ellipse(110, 8, 9, 6, '#c8d0dc', rotate=-50)]
    return out + bowl(50, ('#4fb3f0', '#2c8fd6'), '#2c8fd6', food)


def green_salad():
    food = []
    for x, y, a in ((30, 40, -40), (50, 30, -10), (78, 30, 10), (98, 40, 40), (64, 34, 0)):
        food += leaf(x, y + 14, 26, 11, a - 90, ('#6cc24a', '#469a2e'), False)
    food += [circle(44, 44, 8, '#e8403c'), circle(84, 42, 7, '#e8403c'), circle(64, 46, 6, '#ffcf3a'),
             ellipse(100, 48, 7, 4, '#c8e8a0')]
    return bowl(52, ('#f6c050', '#d48e22'), '#d48e22', food)


def popcorn():
    """🍿 a striped paper box, wider at the top, heaped with popcorn: each piece a puffy cluster of white blobs with a
    yellow, buttery hollow; some pieces sit in front of the rim."""
    def piece(x, y, s=1.0):
        blobs = ((0, 0, 8.5), (-7, 3, 6.5), (7, 3, 6.5), (-3, -6, 6), (5, -5, 5.5))
        out = [circle(x + dx * s + 1.6, y + dy * s + 2, r * s, '#e3c48a') for dx, dy, r in blobs]
        out += [circle(x + dx * s, y + dy * s, r * s, '#fffaf0') for dx, dy, r in blobs]
        return out + [circle(x + 1.5 * s, y + 2.5 * s, 3.2 * s, '#ffd45e', .9), circle(x - 3 * s, y - 5 * s, 2 * s, WHITE)]
    out = []
    for x, y in ((30, 44), (50, 32), (72, 28), (94, 36), (108, 50), (40, 20), (62, 14), (84, 18), (20, 54)):
        out += piece(x, y)
    out += P('M16 54H112L101 118C100.4 121.5 98 124 94 124H34C30 124 27.6 121.5 27 118Z', ('#ffffff', '#cfd6e0'), 3.5, RIM)
    for x0, x1 in ((24, 34), (47, 56), (72, 81), (95, 104)):
        out.append(path(f'M{x0} 54H{x1}L{num(x1 - 4 + (x1 - 64) * .06)} 124H{num(x0 - 2 + (x0 - 64) * .1)}Z', '#e8403c'))
    out += [path('M16 54H112L111 62H17Z', '#b8232b', .25)]
    for x, y, s in ((36, 54, .9), (64, 50, 1), (92, 54, .9)):
        out += piece(x, y, s)
    out.append(shine(26, 86, 3.5, 14, 6, .4))
    return out


def butter():
    out = E(64, 92, 58, 22, ('#4fb3f0', '#2c8fd6'), 0, 3) + [ellipse(64, 90, 46, 15, '#a8dcfa')]
    out += P('M24 80L50 96L104 78L80 64Z', ('#ffd24d', '#e8a81c'), 0)[1:]
    out += [path('M24 80V60L80 44V64Z', '#ffe27a'), path('M80 44L104 58V78L80 64Z', '#f2c23a'),
            path('M24 60L50 76L104 58L80 44Z', '#fff0a0'), path('M50 76V96L24 80V60Z', '#ffe27a'),
            path('M50 76L104 58V78L50 96Z', '#e8b42a'), shine(48, 58, 10, 3, -18, .5)]
    return out


def salt():
    out = R(36, 44, 56, 76, 16, ('#f2f4f8', '#c8d0dc'), 4)
    out += P('M36 50C36 26 46 12 64 12C82 12 92 26 92 50Z', SILVER, 3)
    for x, y in ((54, 26), (64, 22), (74, 26), (58, 36), (70, 36)):
        out.append(circle(x, y, 2.4, '#5a6070'))
    out += [rect(36, 64, 56, 28, 0, '#4fb3f0'), rect(46, 72, 36, 12, 6, WHITE, .7), shine(46, 30, 5, 9, 30, .5),
            shine(44, 100, 3, 8, 0, .5)]
    return out


def canned_food():
    out = R(22, 20, 84, 96, 10, SILVER, 4)
    out += [ellipse(64, 22, 42, 10, '#e6ebf1'), ellipse(64, 22, 34, 6, '#c8d0dc'),
            rect(22, 40, 84, 56, 0, '#e8403c'), rect(22, 40, 84, 6, 0, '#ffcf3a'), rect(22, 90, 84, 6, 0, '#ffcf3a')]
    out += C(64, 68, 14, ('#ff8a3a', '#d8601a'), 1.5) + leaf(64, 56, 14, 5, -60, LEAF, False)
    out += [shine(32, 64, 3.5, 18, 0, .45)]
    return out


# ---------------------------------------------------------------- asian food

def bento():
    out = R(10, 26, 108, 84, 12, ('#c8402e', '#8a2418'), 4)
    out += [rect(16, 32, 96, 72, 8, '#3a1a12')]
    out += [rect(20, 36, 44, 64, 6, WHITE), circle(42, 68, 7, '#e8403c')]
    out += [rect(68, 36, 40, 30, 6, '#ffd24d'), rect(68, 36, 40, 8, 4, '#ffe88a'), rect(68, 70, 40, 30, 6, '#5cc24a')]
    out += [circle(80, 84, 8, '#ff8a3a'), circle(96, 82, 7, '#ff6a8a'), circle(88, 92, 6, '#ffe8c0')]
    out.append(shine(24, 32, 10, 3, -10, .35))
    return out


def rice_cracker():
    out = E(64, 64, 52, 50, ('#c8803a', '#94541c'), 0, 4) + [ellipse(64, 63, 44, 42, '#dc9a4a')]
    out += [rect(10, 74, 108, 30, 4, NORI[0]), path('M14 74H114L116 80H12Z', '#3e6050')]
    for x, y in ((40, 42), (64, 34), (86, 46), (52, 58), (78, 60)):
        out.append(circle(x, y, 2, '#a8682a'))
    out.append(shine(40, 36, 10, 5, -35, .45))
    return out


def rice_ball():
    out = RP([(64, 12), (118, 108), (10, 108)], 22, RICE, 4, RIM)
    out += [rect(42, 76, 44, 36, 6, NORI[0]), rect(46, 76, 36, 4, 2, '#3e6050')]
    out += [circle(54, 48, 1.6, '#c8d0dc'), circle(72, 58, 1.6, '#c8d0dc'), circle(46, 66, 1.6, '#c8d0dc')]
    out.append(shine(48, 46, 5, 12, 30, .6))
    return out


def cooked_rice():
    food = P('M16 52C16 20 40 8 64 8C88 8 112 20 112 52Z', RICE, 2, RIM)
    food += [ellipse(48, 28, 4, 2, '#dfe4ec', rotate=20), ellipse(70, 22, 4, 2, '#dfe4ec', rotate=-20), ellipse(84, 36, 4, 2, '#dfe4ec', rotate=30),
             ellipse(58, 40, 4, 2, '#dfe4ec', rotate=-10), shine(40, 26, 8, 4, -30, .7)]
    return bowl(52, ('#e8403c', '#b8232b'), '#b8232b', food)


def curry_rice():
    out = plate(64, 80, 60, 30, ('#7cc4f2', '#4a98d0'), '#c4e6fb')
    out += P('M20 76C20 56 40 46 62 50C66 66 62 92 52 104C32 100 20 90 20 76Z', RICE, 2)
    out += [path('M60 50C84 46 108 56 108 78C108 94 86 106 52 104C64 90 68 66 60 50Z', '#c8781a'),
            circle(80, 72, 7, '#ff9a2e'), circle(94, 86, 6, '#ffd24d'), rect(70, 88, 10, 10, 3, '#e6c070'), circle(86, 62, 5, '#a85a1a'),
            shine(32, 66, 7, 4, -30, .6)]
    return out


def steaming_bowl():
    food = [ellipse(64, 50, 48, 8, '#e8a552')]
    for x in range(26, 104, 8):
        food.append(curve((x, 52), (x + 6, 40), 3, 3.5, '#ffe08a'))
    food += [circle(84, 46, 8, WHITE), circle(84, 46, 4, '#ffc83a'), ellipse(42, 46, 10, 4, '#ff8aa6')]
    out = steam((44, 64, 84), 2, 24)
    out += [line(64, 50, 110, 8, 6, '#c98a4b'), line(76, 52, 120, 16, 6, '#b5743a')]
    return out + bowl(50, ('#f2f4f8', '#c8d0dc'), '#c8d0dc', food, [rect(14, 70, 100, 5, 2.5, '#e8403c')])


def spaghetti():
    """🍝 spaghetti on a plate: a nest of long strands, tomato sauce on top with meatballs and a basil leaf, grated
    cheese, and the fork stuck in, a few strands wound round it."""
    out = plate(64, 92, 60, 24)
    out += [ellipse(66, 82, 42, 16, '#e0b040'), ellipse(64, 80, 40, 15, '#f2c450')]
    for x, y, r, a0, a1 in ((40, 80, 12, 200, 340), (58, 74, 14, 190, 350), (80, 78, 13, 200, 330), (50, 88, 11, 20, 160),
                            (74, 90, 12, 10, 170), (92, 84, 9, 200, 340), (34, 86, 8, 30, 150), (64, 84, 16, 200, 330),
                            (88, 72, 10, 190, 320), (46, 72, 9, 180, 330)):
        out.append(band(x, y, r, 2.4, a0, a1, '#ffe08a'))
    out += [line(84, 68, 110, 14, 5, '#7f8a9a'), line(82, 66, 108, 12, 5, '#c3ccd8')]
    for y in (64, 70, 76):
        out.append(ellipse(84, y, 9, 3, '#ffe08a'))
    out += [path('M38 70C40 58 56 56 64 60C74 54 90 58 90 68C86 76 76 74 70 76C60 80 48 78 40 76Z', '#d8452e'),
            path('M50 76C50 82 54 84 54 78Z', '#d8452e')]
    out += C(52, 66, 7.5, ('#8e3a22', '#5e2412'), 1.5) + C(74, 64, 7.5, ('#8e3a22', '#5e2412'), 1.5)
    out += [circle(50, 63, 2.2, WHITE, .3), circle(72, 61, 2.2, WHITE, .3)]
    out += leaf(62, 58, 13, 6, -60, ('#4f9e3a', '#2f7a24'), False)
    for x, y in ((44, 70), (60, 72), (82, 70), (66, 66)):
        out.append(rect(x, y, 3, 2, .6, '#fffaf0'))
    out.append(shine(26, 84, 6, 3, -20, .5))
    return out


def sweet_potato():
    """🍠 a roasted sweet potato: a long tuber tapering at both ends, its purple-red skin with dark roasted spots,
    split open along the top on the soft golden flesh, steaming."""
    skin = smooth_d([(6, 92), (24, 74), (52, 62), (84, 58), (110, 62), (124, 72), (112, 88), (84, 98), (50, 102), (22, 100)])
    out = P(skin, ('#9a3a68', '#6a2248'), 3.5)
    out += [path(smooth_d([(26, 82), (52, 68), (86, 64), (108, 70), (90, 82), (56, 88)]), '#6a2248'),
            path(smooth_d([(28, 80), (54, 70), (86, 66), (104, 70), (88, 78), (56, 84)]), '#ffb43a'),
            path(smooth_d([(44, 77), (62, 71), (86, 70), (76, 76), (58, 79)]), '#ffd86a')]
    for x, y, r in ((20, 94, 2.4), (40, 96, 2), (70, 94, 2.6), (98, 88, 2), (114, 76, 1.6)):
        out.append(circle(x, y, r, '#4a1630', .7))
    out += [shine(30, 76, 6, 2, -24, .4)] + steam((64, 52), 2, 22)
    return out


def oden():
    parts = [line(64, 4, 64, 124, 5, '#c98a4b')]
    parts += RP([(64, 10), (90, 44), (38, 44)], 6, ('#e6c070', '#bf9440'), 3)
    parts += C(64, 64, 15, ('#f2f4f8', '#c8d0dc'), 3) + [circle(64, 64, 6, '#ffcf3a')]
    parts += R(48, 84, 32, 28, 6, ('#a8603a', '#7a4022'), 3)
    return [rot(parts, 30)]


def sushi():
    out = P('M22 70C22 58 34 54 64 54C94 54 106 58 106 70V96C106 104 98 108 90 108H38C30 108 22 104 22 96Z', RICE, 4)
    out += P('M14 60C14 40 40 30 64 30C88 30 116 36 116 56C116 66 108 70 96 68C80 66 48 66 32 70C20 72 14 68 14 60Z',
             ('#ff8a4a', '#e0602a'), 3)
    for x in (40, 58, 76, 94):
        out.append(curve((x, 36), (x - 10, 64), -6, 4, '#ffd0b0', .8))
    out += [rect(54, 54, 20, 56, 4, NORI[0]), shine(30, 44, 9, 4, -20, .5)]
    return out


def fried_shrimp():
    """🍤 a fried shrimp (tempura): the body curved a little and coated in crunchy golden batter, its bumpy edge and
    crumbs, the red tail fan sticking out of the batter at the top."""
    tail = [path('M40 36L20 8L36 12L42 6L48 30Z', '#b8232b', transform=tr(2, 2)), path('M40 36L20 8L36 12L42 6L48 30Z', '#f04a3a'),
            path('M38 30L26 12L36 15Z', '#ff8a6a'), path('M44 28L42 12L46 10Z', '#ff8a6a')]
    pts = [(38 + 66 * t + 12 * math.sin(math.pi * t), 30 + 84 * t - 8 * math.sin(math.pi * t)) for t in [i / 14 for i in range(15)]]
    w = lambda i: 17 - 3 * (1 - i / 14)
    left = [(x, y) for (x, y), i in zip(_offset(pts, 1), range(15))]
    L = [_offset(pts, w(i))[i] for i in range(15)]
    R = [_offset(pts, -w(i))[i] for i in range(15)]
    end = (pts[-1][0] + 8, pts[-1][1] + 8)
    outline = _rough(L + [end] + R[::-1], 1.6)
    d = smooth_d(outline)
    inner = smooth_d(_rough([_offset(pts, 6)[i] for i in range(2, 13)] + [_offset(pts, -6)[i] for i in range(12, 1, -1)], 1.2, 2))
    out = tail + [path(d, '#b8701c', transform=tr(3, 3.5)), path(d, '#efa23a'), path(inner, '#ffc95a')]
    for i in range(1, 14, 2):
        x, y = pts[i]
        out += [circle(x + (5 if i % 4 == 1 else -6), y, 2.2, '#ffe08a'), circle(x + (-3 if i % 4 == 1 else 4), y + 5, 1.6, '#d9862a')]
    out.append(shine(46, 46, 7, 2.6, 50, .5))
    return out


def fish_cake():
    pts = []
    for i in range(16):
        r = 56 if i % 2 == 0 else 50
        pts.append(polar(64, 64, r, i * 22.5))
    out = RP(pts, 6, ('#fbf6ee', '#d8ccb8'), 4, '#e6dccb')
    for r, a0, a1 in ((32, 0, 300), (22, 120, 400), (12, 240, 480)):
        out.append(band(64, 64, r, 7, a0, a1, '#ff6a9a'))
    out.append(shine(38, 36, 10, 5, -35, .5))
    return out


def moon_cake():
    pts = [polar(64, 66, 56 if i % 2 == 0 else 50, i * 30) for i in range(12)]
    out = RP(pts, 9, ('#d88a3a', '#a85a1a'), 4) + [circle(64, 66, 38, '#e8a552')]
    out += [band(64, 66, 30, 4, 0, 359, '#c8762a'), circle(64, 66, 12, '#c8762a')]
    for i in range(4):
        x, y = polar(64, 66, 20, i * 90 + 45)
        out.append(circle(x, y, 4, '#c8762a'))
    out.append(shine(42, 40, 10, 5, -35, .45))
    return out


def dango():
    parts = [line(64, 4, 64, 124, 5, '#c98a4b')]
    for y, c in ((26, ('#ff8ab0', '#e0608a')), (60, ('#fbf4e6', '#d8ccb8')), (94, ('#8ad050', '#5aa32a'))):
        parts += C(64, y, 19, c, 3) + [ellipse(56, y - 8, 6, 4, WHITE, .55, -35)]
    return [rot(parts, 30)]


def dumpling():
    out = P('M10 84C10 50 36 30 64 30C92 30 118 50 118 84C118 98 100 104 64 104C28 104 10 98 10 84Z', ('#fbf2de', '#d8c4a0'), 4)
    for x in (34, 50, 64, 78, 94):
        out.append(curve((x, 36 + abs(x - 64) * .3), (x + (x - 64) * .2, 56 + abs(x - 64) * .2), 3, 3.5, '#e0cca6'))
    out += [path('M10 84C10 98 28 104 64 104C100 104 118 98 118 84C112 92 94 96 64 96C34 96 16 92 10 84Z', '#e6b06a'),
            shine(28, 66, 5, 12, 30, .55)]
    return out


def fortune_cookie():
    """🥠 a fortune cookie: a thin round wafer folded in half and then bent in the middle, so it stands as an arch with
    two pointed corners at the bottom and the crease rising between them; the slip of paper with the fortune comes out
    of the fold at the bottom."""
    body = smooth_d([(10, 88), (16, 54), (40, 30), (64, 24), (88, 30), (112, 54), (118, 88), (110, 100), (88, 90), (64, 74),
                     (40, 90), (18, 100)])
    out = P(body, ('#efb455', '#c4842e'), 3.5)
    out += [path(smooth_d([(22, 80), (30, 52), (50, 36), (64, 34), (58, 48), (48, 70), (34, 88)]), '#f8cd7c'),
            path(smooth_d([(106, 80), (98, 52), (78, 36), (64, 34), (70, 48), (80, 70), (94, 88)]), '#f4c46e'),
            path('M62 40C60 52 60 64 64 76C68 64 68 52 66 40Z', '#c4842e'),
            path(smooth_d([(40, 90), (64, 76), (88, 90), (64, 84)]), '#a86c22')]
    out += [rect(60, 78, 12, 26, 2, '#d8dee8', rotate=(18, 66, 80)), rect(58, 76, 12, 26, 2, WHITE, rotate=(18, 64, 78)),
            rect(61, 86, 6, 2, 1, '#e8403c', rotate=(18, 64, 87)), rect(59, 92, 7, 2, 1, '#e8403c', rotate=(18, 62, 93))]
    out += [shine(34, 50, 8, 3, -45, .5)]
    return out


def takeout_box():
    out = [curve((34, 40), (94, 40), 30, 4, '#8792a2')]
    out += P('M22 42H106L96 120H32Z', ('#f6f8fb', '#c8d0dc'), 4, RIM)
    out += [path('M22 42L40 28H88L106 42Z', '#e6ebf1'), path('M40 28L64 42L88 28Z', '#d4dbe5'),
            path(rounded_polygon(star_points(64, 80, 16, 7), 2), '#e8403c'), shine(34, 66, 3.5, 14, 8, .5)]
    return out


def _bumpy(cx, cy, r, n=22, a=.9):
    """The craggy outline of a fried ball."""
    return smooth_d([(cx + (r + (a if i % 2 else -a * .4)) * math.cos(2 * math.pi * i / n),
                      cy + (r + (a if i % 2 else -a * .4)) * math.sin(2 * math.pi * i / n)) for i in range(n)])


def _rough(pts, a=1.2, seed=0):
    """A polygon with every point nudged in and out a little (crunchy, rough or bitten edges)."""
    out = []
    for i, (x, y) in enumerate(pts):
        k = (((i * 7 + seed) % 5) - 2) / 2
        out.append((x + k * a, y - k * a * .6))
    return out


def _offset(pts, d):
    """The polyline moved sideways by d (to the left of its direction)."""
    out = []
    for i, (x, y) in enumerate(pts):
        a, b = pts[max(i - 1, 0)], pts[min(i + 1, len(pts) - 1)]
        L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
        out.append((x + (b[1] - a[1]) / L * d, y - (b[0] - a[0]) / L * d))
    return out


def drawings():
    return {
        '1f35e': bread(), '1f950': croissant(), '1f956': baguette(), '1fad3': flatbread(), '1f968': pretzel(), '1f96f': bagel(),
        '1f95e': pancakes(), '1f9c7': waffle(), '1f9c0': cheese(), '1f356': meat_on_bone(), '1f357': poultry_leg(),
        '1f969': cut_of_meat(), '1f953': bacon(), '1f354': hamburger(), '1f35f': fries(), '1f32d': hot_dog(), '1f96a': sandwich(),
        '1f32e': taco(), '1f32f': burrito(), '1fad4': tamale(), '1f959': stuffed_flatbread(), '1f9c6': falafel(), '1f95a': egg(),
        '1f373': cooking(), '1f958': shallow_pan(), '1f372': pot_of_food(), '1fad5': fondue(), '1f963': bowl_with_spoon(),
        '1f957': green_salad(), '1f37f': popcorn(), '1f9c8': butter(), '1f9c2': salt(), '1f96b': canned_food(),
        '1f371': bento(), '1f358': rice_cracker(), '1f359': rice_ball(), '1f35a': cooked_rice(), '1f35b': curry_rice(),
        '1f35c': steaming_bowl(), '1f35d': spaghetti(), '1f360': sweet_potato(), '1f362': oden(), '1f363': sushi(),
        '1f364': fried_shrimp(), '1f365': fish_cake(), '1f96e': moon_cake(), '1f361': dango(), '1f95f': dumpling(),
        '1f960': fortune_cookie(), '1f961': takeout_box(),
    }
