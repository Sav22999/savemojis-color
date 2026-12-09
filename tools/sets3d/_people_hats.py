"""SavEmojis Color 3D (B) — people: headwear, drawn on the bust head (head 35..93 × 22..89, the hair up to y ≈ 10).

Every hat is a real object with volume: one main shape with one gradient and the B glass, a brim or band as a tone
step with a soft cast shadow on the head, and only the details that make it recognisable at 20 px (a badge, a
tassel, a pompom)."""

import math

from sets3d_b._people_kit import *  # noqa: F401,F403
from sets3d_b._people_engine import cloth

GOLD_M = dict(hi='#fff7c2', light='#ffe25a', base='#ffc21a', shade='#f09a0c', deep='#c86e06', bounce='#f2a83a')


def shade_on_head(art, y, w=30, op=.3, cx=64):
    """The soft shadow a brim or band casts on the forehead."""
    return [ellipse(cx + 1, y, w, 5, art.fade('#7a3a08', op))]


def gold_badge(art, cx, cy, r=4.4, star=False):
    out = [circle(cx + .4, cy + .6, r + .6, '#7a5206', .35), circle(cx, cy, r, art.ball(GOLD_M, .35, .3, .8))]
    if star:
        pts = []
        for i in range(10):
            a = math.radians(-90 + i * 36)
            rr = r * (.72 if i % 2 == 0 else .3)
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        out.append(path(pd(pts), '#e08a10'))
    out.append(spec(art, cx - r * .3, cy - r * .35, r * .4, r * .3, -30, .7))
    return out


def peaked_cap(art, crown='#2f4b86', band='#1f2f52', visor='#22262f', badge=True, top_w=40, y=34, white_top=False):
    """A peaked uniform cap (police, pilot): a crown wider at the top, a dark band, a glossy black visor."""
    c = cloth(crown)
    out = shade_on_head(art, y + 9, 30, .35)
    top = [(64 - top_w, y - 8), (64 - top_w * .8, y - 19), (64, y - 23), (64 + top_w * .8, y - 19), (64 + top_w, y - 8),
           (64 + 30, y + 1), (64, y + 3), (64 - 30, y + 1)]
    out += vol(art, top, c, lighter(c['base'], .4), .38, .2, .95, edge=.35, hl=.35)
    if white_top:
        out.append(path(cd([(64 - top_w + 2, y - 9), (64 - top_w * .78, y - 18.5), (64, y - 22), (64 + top_w * .78, y - 18.5),
                            (64 + top_w - 2, y - 9), (64, y - 11.5)]), art.ball(ramp('#f4f6f9'), .4, .3, .9)))
    b = cloth(band)
    out += vol(art, [(33, y - 4), (64, y - 2.5), (95, y - 4), (95.5, y + 3), (64, y + 5), (32.5, y + 3)], b, lighter(b['base'], .3),
               .4, .3, .9, edge=.2, hl=0)
    v = cloth(visor)
    out += vol(art, [(31, y + 3), (64, y + 5), (97, y + 3), (93, y + 9), (64, y + 13.5), (35, y + 9)], v, '#6a7080', .4, .2, .9,
               edge=.3, hl=.5, dots=1)
    if badge:
        out += gold_badge(art, 64, y - 6, 7, star=True)
    return out


def hard_hat(art, color='#ffc21a', y=36):
    """A construction hard hat: a smooth dome with a centre ridge and a short brim all round."""
    c = cloth(color)
    out = shade_on_head(art, y + 7, 32, .35)
    out += vol(art, [(26, y + 4), (30, y - 1), (98, y - 1), (102, y + 4), (98, y + 8), (64, y + 10), (30, y + 8)], c,
               lighter(c['base'], .4), .4, .2, .9, edge=.3, hl=.2)
    dome = [(31, y + 1), (32, y - 14), (42, y - 26), (54, y - 31), (64, y - 32), (74, y - 31), (86, y - 26), (96, y - 14), (97, y + 1),
            (64, y + 3)]
    out += vol(art, dome, c, lighter(c['base'], .45), .36, .22, .85, edge=.35, hl=.45, dots=1)
    out.append(path(cd([(60, y - 31), (64, y - 32.5), (68, y - 31), (69, y + 1), (64, y + 2), (59, y + 1)], k=.8),
                    art.tube(c, 0, 0, 1, 0)))
    out += pcrease(art, [(36, y - 2), (64, y + 1), (92, y - 2)], 1.6, deeper(c['base'], .4), .35)
    return out


def fire_helmet(art, color='#e63a2e', y=36):
    """A firefighter's helmet: a high dome with a ridge, a long brim sweeping down at the back, the gold shield
    badge on the front."""
    c = cloth(color)
    out = shade_on_head(art, y + 7, 32, .35)
    brim = [(20, y + 10), (26, y + 1), (64, y - 2), (102, y + 1), (110, y + 12), (100, y + 14), (64, y + 9), (28, y + 14)]
    out += vol(art, brim, c, lighter(c['base'], .4), .4, .2, .9, edge=.3, hl=.25)
    dome = [(30, y + 2), (31, y - 14), (41, y - 27), (53, y - 32.5), (64, y - 33.5), (75, y - 32.5), (87, y - 27), (97, y - 14),
            (98, y + 2), (64, y + 5)]
    out += vol(art, dome, c, lighter(c['base'], .45), .36, .22, .85, edge=.35, hl=.45, dots=1)
    out += pcrease(art, [(64, y - 33), (64, y - 18), (64, y - 6)], 2.4, deeper(c['base'], .35), .4)
    shield = [(64, y - 22), (72, y - 18.5), (73.5, y - 9), (70, y - 1), (64, y + 2.5), (58, y - 1), (54.5, y - 9), (56, y - 18.5)]
    out += vol(art, shield, GOLD_M, '#fff2a0', .38, .28, .85, edge=.3, hl=.4, dots=1)
    out.append(path(cd([(64, y - 17), (68, y - 14), (68, y - 7), (64, y - 3), (60, y - 7), (60, y - 14)]), '#d03424'))
    return out


def toque(art, y=34):
    """A chef's toque: a tall white puffed crown, softly pleated, on a firm band."""
    w = ramp('#f6f7fa')
    out = shade_on_head(art, y + 6, 30, .3)
    puff = [(34, y - 10), (28, y - 24), (32, y - 36), (42, y - 42), (52, y - 39), (58, y - 45), (70, y - 45), (76, y - 39), (86, y - 42),
            (96, y - 36), (100, y - 24), (94, y - 10)]
    out += vol(art, puff, w, '#ffffff', .38, .25, .85, edge=.3, hl=.35)
    for x0, x1 in ((48, 46), (64, 64), (80, 82)):
        out += pcrease(art, [(x0, y - 36), (x0 + (x1 - x0) * .5, y - 24), (x1, y - 10)], 2.2, '#b8c0cc', .4)
    out += vol(art, [(33, y - 12), (64, y - 9), (95, y - 12), (95.5, y + 4), (64, y + 6.5), (32.5, y + 4)], w, '#ffffff', .4, .2, .9,
               edge=.25, hl=.2)
    out += pcrease(art, [(34, y - 9), (64, y - 6.5), (94, y - 9)], 1.6, '#aeb6c2', .35)
    return out


def mortarboard(art, y=30):
    """A graduation cap: the flat square board seen from the front and a little above, on a fitted skull cap, the
    gold tassel hanging at the side."""
    blk = ramp('#2c2f3a')
    out = shade_on_head(art, y + 8, 30, .3)
    out += vol(art, [(36, y + 6), (37, y - 4), (64, y - 6), (91, y - 4), (92, y + 6), (64, y + 9)], blk, '#5a6070', .4, .2, .9,
               edge=.3, hl=.15)
    board = [(64, y - 22), (110, y - 9), (64, y + 1), (18, y - 9)]
    out.append(path(pd([(x + .8, y_ + 3) for x, y_ in board]), '#14161c', .35))
    out.append(path(pd(board), art.lin([(0, '#5a6070'), (.5, '#30343f'), (1, '#1c1f27')], 0, 0, .6, 1)))
    out.append(path(pd([(64, y - 22), (110, y - 9), (64, y + 1), (18, y - 9)]), art.lin([(0, WHITE, .2), (.4, WHITE, 0)], 0, 0, 1, 1)))
    out.append(circle(64, y - 10.5, 2.4, art.ball(GOLD_M, .35, .3, .8)))
    # the tassel: a cord to the right corner and down
    out.append(path(pd(strip([(64, y - 10.5), (88, y - 8), (104, y - 9)], 1.6, .05)), '#f0b020'))
    out.append(path(cd([(102.5, y - 9), (105.5, y - 9), (106.5, y + 10), (108, y + 22), (104, y + 24), (100, y + 22), (101.5, y + 10)], k=.8),
                    art.tube(GOLD_M, 0, 0, 1, 0)))
    return out


def straw_hat(art, y=32):
    """A farmer's straw hat: a wide soft brim, a rounded crown, a red band."""
    st = dict(hi='#fff4c8', light='#f8e2a0', base='#ecc872', shade='#d0a04c', deep='#a87a30', bounce='#d8ac58')
    out = shade_on_head(art, y + 10, 36, .4)
    brim = [(6, y + 6), (14, y - 1), (40, y - 5), (64, y - 6), (88, y - 5), (114, y - 1), (122, y + 6), (110, y + 12), (64, y + 15),
            (18, y + 12)]
    out += vol(art, brim, st, '#fff2c0', .4, .2, .9, edge=.3, hl=.25)
    crown = [(36, y + 2), (37, y - 14), (46, y - 25), (64, y - 28), (82, y - 25), (91, y - 14), (92, y + 2), (64, y + 5)]
    out += vol(art, crown, st, '#fff2c0', .36, .22, .85, edge=.3, hl=.35)
    out += vol(art, [(36.5, y - 6), (64, y - 3), (91.5, y - 6), (92, y + 1), (64, y + 4), (36, y + 1)], ramp('#e2483d'), '#ff8a80',
               .4, .3, .9, edge=.2, hl=0)
    for k in (-1, 1):
        out += pcrease(art, [(64 + k * 34, y + 6), (64 + k * 46, y + 7), (64 + k * 54, y + 5)], 1.4, '#b48a40', .35)
    return out


def fedora(art, color='#7a5636', y=32):
    """A detective's fedora: a pinched crown with a dent on top, a dark band, a brim curving down at the front."""
    c = cloth(color)
    out = shade_on_head(art, y + 9, 34, .4)
    brim = [(14, y + 6), (22, y - 1), (64, y - 3), (106, y - 1), (114, y + 6), (100, y + 10), (64, y + 13), (28, y + 10)]
    out += vol(art, brim, c, lighter(c['base'], .4), .4, .2, .9, edge=.3, hl=.25)
    crown = [(37, y + 1), (38, y - 16), (46, y - 26), (56, y - 27), (64, y - 23), (72, y - 27), (82, y - 26), (90, y - 16), (91, y + 1),
             (64, y + 3)]
    out += vol(art, crown, c, lighter(c['base'], .4), .36, .22, .85, edge=.3, hl=.35)
    out += pcrease(art, [(64, y - 22), (63, y - 14), (64, y - 6)], 2.4, deeper(c['base'], .4), .5)
    out += vol(art, [(37.5, y - 6), (64, y - 3.5), (90.5, y - 6), (91, y + 1), (64, y + 3.5), (37, y + 1)], ramp('#2e2420'), '#6a5a50',
               .4, .3, .9, edge=.2, hl=0)
    return out


def bearskin(art, y=36):
    """A guard's bearskin: a tall black fur hat, its soft fuzzy edge, a chin strap."""
    fur = dict(hi='#6a6670', light='#45424b', base='#2a282e', shade='#1a181d', deep='#0c0b0e', bounce='#25232a')
    pts = [(31, y + 6), (28, y - 14), (30, y - 36), (36, y - 52), (48, y - 60), (64, y - 62), (80, y - 60), (92, y - 52), (98, y - 36),
           (100, y - 14), (97, y + 6), (64, y + 10)]
    shapes = (('spoly', tuple(pts)),) + tuple(('ell', x, y_, 3.2, 3.2, 0) for x, y_ in
                                               [(30, y - 20), (31, y - 40), (40, y - 55), (54, y - 62), (70, y - 62), (86, y - 56),
                                                (96, y - 42), (99, y - 22), (98, y)])
    reg = biggest(outline(shapes, 1.0, .5))
    out = shade_on_head(art, y + 10, 32, .4)
    out += vol(art, list(reg[0]), fur, '#7a7680', .38, .22, .85, edge=.3, hl=.3, bs=True)
    for x in (46, 60, 76, 88):
        out += pcrease(art, [(x, y - 52), (x - 2, y - 30), (x, y - 6)], 1.6, '#000000', .3)
    out += pcrease(art, [(40, y - 48), (37, y - 28)], 1.8, '#8a8690', .3, soft=False)
    return out


def chin_strap(art, y0=44):
    return [path(pd(strip([(36, y0), (38, 70), (48, 84), (64, 89), (80, 84), (90, 70), (92, y0)], 2.4, .05)), '#e8b020')]


def crown(art, y=26, w=26, h=18, gems=True, color=None):
    """A gold crown: a band with five points topped by small balls, gems on the band."""
    g = color or GOLD_M
    pts = [(64 - w, y + 8), (64 - w - 2, y - h + 4), (64 - w * .55, y - 2), (64 - w * .3, y - h), (64, y - 4), (64 + w * .3, y - h),
           (64 + w * .55, y - 2), (64 + w + 2, y - h + 4), (64 + w, y + 8), (64, y + 10)]
    out = [ellipse(65, y + 9, w, 4, art.fade('#7a3a08', .35))]
    out += vol(art, pts, g, '#fff2a0', .38, .25, .85, edge=.3, hl=.45, dots=1, k=.6)
    for x, yy in ((64 - w - 2, y - h + 3), (64 - w * .3, y - h - 1), (64 + w * .3, y - h - 1), (64 + w + 2, y - h + 3)):
        out.append(circle(x, yy, 2.6, art.ball(g, .35, .3, .8)))
    if gems:
        for x, col in ((64 - w * .55, '#3a7ae0'), (64, '#e8344a'), (64 + w * .55, '#2fb57a')):
            out.append(ellipse(x, y + 3.5, 3, 3.4, art.ball(ramp(col), .35, .3, .8)))
            out.append(circle(x - 1, y + 2.4, .9, WHITE, .8))
    return out


def tiara(art, y=27):
    """A tiara: a fine gold arc with a taller centre point and three gems."""
    out = [path(pd(strip([(38, y + 8), (50, y + 2), (64, y), (78, y + 2), (90, y + 8)], 3.2, .2)), art.lin([(0, '#ffe25a'), (1, '#e0960c')]))]
    pts = [(56, y + 1.5), (60, y - 7), (64, y - 12), (68, y - 7), (72, y + 1.5), (64, y + 2)]
    out += vol(art, pts, GOLD_M, '#fff2a0', .38, .25, .85, edge=.3, hl=.4, k=.7)
    for x, yy, r, col in ((64, y - 4, 2.6, '#ff5e8e'), (50, y + 3, 1.8, '#7ac8ff'), (78, y + 3, 1.8, '#7ac8ff')):
        out.append(circle(x, yy, r, art.ball(ramp(col), .35, .3, .8)))
        out.append(circle(x - r * .35, yy - r * .35, r * .3, WHITE, .85))
    return out


def turban(art, color='#f08a24', y=36):
    """A wrapped turban: a full rounded volume over the head, the cloth wound in overlapping diagonal folds that meet
    at a point above the forehead."""
    c = cloth(color)
    out = shade_on_head(art, y + 6, 31, .3)
    pts = [(31, y + 4), (28, y - 10), (32, y - 24), (42, y - 34), (54, y - 39), (64, y - 40), (74, y - 39), (86, y - 34), (96, y - 24),
           (100, y - 10), (97, y + 4), (80, y + 3), (64, y + 6), (48, y + 3)]
    out += vol(art, pts, c, lighter(c['base'], .45), .38, .25, .85, edge=.35, hl=.35)
    sh = deeper(c['base'], .35)
    for a in ((34, y - 2, 60, y - 30, 88, y - 34), (36, y + 2, 64, y - 14, 96, y - 22), (52, y + 4, 76, y - 4, 98, y - 6)):
        out += pcrease(art, [(a[0], a[1]), (a[2], a[3]), (a[4], a[5])], 2.4, sh, .38)
    for a in ((94, y, 66, y - 24, 40, y - 32), (92, y + 3, 64, y - 6, 32, y - 12)):
        out += pcrease(art, [(a[0], a[1]), (a[2], a[3]), (a[4], a[5])], 2.0, sh, .3)
    out += pcrease(art, [(42, y - 26), (60, y - 34), (80, y - 32)], 2.2, lighter(c['base'], .45), .4, soft=False)
    return out


def skullcap(art, y=34):
    """👲 a gua pi mao: a round silk cap of six panels, a narrow band, a knot on top."""
    c = ramp('#d8343c')
    out = shade_on_head(art, y + 5, 30, .3)
    pts = [(32, y + 3), (33, y - 12), (42, y - 22), (54, y - 26.5), (64, y - 27.5), (74, y - 26.5), (86, y - 22), (95, y - 12), (96, y + 3),
           (64, y + 5)]
    out += vol(art, pts, c, '#ff8a8a', .38, .25, .85, edge=.35, hl=.4, dots=1)
    for x in (47, 64, 81):
        out += pcrease(art, [(64 + (x - 64) * .3, y - 27), (x, y - 12), (x + (x - 64) * .15, y + 3)], 1.4, '#8e1a22', .4)
    out += vol(art, [(32.5, y - 2), (64, y), (95.5, y - 2), (96, y + 4), (64, y + 6), (32, y + 4)], ramp('#2a2228'), '#6a5a60', .4, .3, .9,
               edge=.2, hl=0)
    out.append(circle(64, y - 29.5, 4, art.ball(ramp('#e8344a'), .35, .3, .8)))
    out.append(circle(62.6, y - 31, 1.2, WHITE, .7))
    return out


def beret(art, color='#e2383a', y=30):
    """An artist's beret: a soft flat disc tilted to one side, a little stalk on top."""
    c = cloth(color)
    out = shade_on_head(art, y + 6, 30, .35)
    pts = [(28, y + 4), (26, y - 6), (36, y - 16), (54, y - 21), (74, y - 21), (94, y - 15), (104, y - 4), (100, y + 4), (84, y + 4),
           (64, y + 6), (44, y + 5)]
    out += vol(art, pts, c, lighter(c['base'], .45), .38, .25, .85, edge=.35, hl=.35)
    out += pcrease(art, [(32, y + 2), (64, y + 3.5), (98, y + 1)], 2, deeper(c['base'], .4), .35)
    out.append(path(cd([(62, y - 20), (63, y - 25), (66, y - 25.5), (67, y - 20)], k=.8), deeper(c['base'], .2)))
    return out


def santa_hat(art, y=34, trim='#f6f7fa', color='#e2343a'):
    """A Santa hat: a red velvet cone flopping over to the side, a thick white fur trim, a white pompom."""
    c = cloth(color)
    out = shade_on_head(art, y + 7, 32, .35)
    cone = [(32, y), (36, y - 18), (48, y - 32), (64, y - 38), (80, y - 36), (96, y - 26), (106, y - 12), (110, y + 4), (104, y + 2),
            (96, y - 10), (94, y), (64, y + 2)]
    out += vol(art, cone, c, lighter(c['base'], .4), .38, .25, .85, edge=.35, hl=.35)
    out += pcrease(art, [(80, y - 30), (92, y - 18), (100, y - 4)], 2, deeper(c['base'], .4), .35)
    w = ramp(trim)
    fur = (('spoly', ((28, y + 2), (64, y - 3), (100, y + 2), (101, y + 11), (64, y + 13), (27, y + 11))),) + tuple(
        ('ell', x, y + 4 + (3 if i % 2 else 0), 5.2, 5, 0) for i, x in enumerate(range(28, 104, 8)))
    reg = biggest(outline(fur, 1.0, .45))
    out += vol(art, list(reg[0]), w, '#ffffff', .4, .25, .85, edge=.25, hl=.3, bs=True)
    pom = (('ell', 108, y + 8, 7.5, 7.5, 0),) + tuple(('ell', 108 + 6.4 * math.cos(a), y + 8 + 6.4 * math.sin(a), 2.6, 2.6, 0)
                                                    for a in [i * math.pi / 4 for i in range(8)])
    reg = biggest(outline(pom, .8, .45))
    out += vol(art, list(reg[0]), w, '#ffffff', .38, .3, .85, edge=.25, hl=.35, bs=True)
    return out


def wizard_hat(art, color='#6a4ad0', y=34, stars=True):
    """A mage's hat: a tall cone bending back at the tip, a wide brim, small gold stars."""
    c = cloth(color)
    out = shade_on_head(art, y + 8, 34, .4)
    brim = [(10, y + 6), (20, y - 1), (64, y - 4), (108, y - 1), (118, y + 6), (104, y + 11), (64, y + 13), (24, y + 11)]
    out += vol(art, brim, c, lighter(c['base'], .4), .4, .2, .9, edge=.3, hl=.25)
    cone = [(36, y + 1), (44, y - 22), (54, y - 44), (64, y - 60), (76, y - 70), (88, y - 72), (82, y - 64), (76, y - 48), (84, y - 22),
            (92, y + 1), (64, y + 3)]
    out += vol(art, cone, c, lighter(c['base'], .45), .36, .22, .85, edge=.35, hl=.35)
    out += pcrease(art, [(64, y - 54), (70, y - 30), (76, y - 2)], 2, deeper(c['base'], .4), .3)
    if stars:
        for x, yy, r in ((54, y - 18, 4.4), (72, y - 36, 3.4), (76, y - 10, 3)):
            pts = []
            for i in range(10):
                a = math.radians(-90 + i * 36)
                rr = r * (1 if i % 2 == 0 else .45)
                pts.append((x + rr * math.cos(a), yy + rr * math.sin(a)))
            out.append(path(pd(pts), art.ball(GOLD_M, .35, .3, .8)))
    return out


def beanie(art, color='#e2483d', y=36):
    c = cloth(color)
    out = shade_on_head(art, y + 6, 30, .3)
    dome = [(32, y), (33, y - 16), (44, y - 28), (64, y - 32), (84, y - 28), (95, y - 16), (96, y), (64, y + 2)]
    out += vol(art, dome, c, lighter(c['base'], .45), .38, .22, .85, edge=.35, hl=.3)
    for x in range(40, 92, 8):
        out += pcrease(art, [(x, y - 4), (x + (x - 64) * .1, y - 16), (64 + (x - 64) * .55, y - 27)], 1.2, deeper(c['base'], .35), .3, soft=False)
    out += vol(art, [(30, y - 4), (64, y - 2), (98, y - 4), (98.5, y + 7), (64, y + 9), (29.5, y + 7)], c, lighter(c['base'], .4), .4, .3, .9,
               edge=.25, hl=.15)
    return out


def headphones(art, color='#3a3f4c'):
    return []
