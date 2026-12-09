"""SavEmojis Color 3D (style B) — objects: household, part 1 (🚪 🛗 🪞 🪟 🛏️ 🛋️ 🪑 🚽 🪠 🚿 🛁 🪤 🪒)."""

from sets3d._objects_k import *  # noqa: F401,F403
from sets3d._objects_office import tube_x
from sets3d._objects_tools import STEELB
from sets3d._objects_tech import GREY_PL

PORCELAIN = dict(hi='#ffffff', light='#ffffff', base='#f2f4f7', shade='#d0d6de', deep='#9aa3b0', bounce='#c0c8d2')


def door(art):
    out = [shadow(art, 64, 120, 46, 4, .25)]
    out.append(path(poly_d(rrect_pts(18, 6, 92, 116, 4)), lg(art, [(0, '#f2e6d6'), (1, '#b8a48a')], (18, 6), (110, 122))))
    leaf = rrect_pts(26, 14, 76, 108, 3)
    out += slab(art, leaf, (0, 0), WOOD, face=lg(art, [(0, '#dca46a'), (.6, '#b87a40'), (1, '#8a5428')], (26, 14), (102, 122)), hl=.35, dots=0)
    # four raised panels: lit top-left edges, shaded bottom-right edges
    for x, y, w, h in ((34, 22, 26, 40), (68, 22, 26, 40), (34, 72, 26, 42), (68, 72, 26, 42)):
        out.append(rect(x, y, w, h, 2, '#6a3a16', .4))
        out.append(rect(x + 1.4, y + 1.4, w - 2.8, h - 2.8, 1.5, lg(art, [(0, '#e8b47a'), (1, '#a86a34')], (x, y), (x + w, y + h))))
    out.append(circle(92, 68, 5, '#5a3410', .35))
    out.append(circle(91, 67, 4.6, art.ball(GOLD)))
    out.append(rect(14, 118, 100, 4, 2, '#8a7a6a'))
    return out


def elevator(art):
    out = [shadow(art, 64, 120, 54, 4, .25)]
    out.append(path(poly_d(rrect_pts(8, 6, 112, 116, 6)), lg(art, [(0, '#b8bec8'), (1, '#5e6672')], (8, 6), (120, 122))))
    for x0 in (16, 52):
        out.append(rect(x0, 18, 34, 100, 1, lg(art, [(0, '#ffffff'), (.3, '#d8dde4'), (.7, '#aab2be'), (1, '#8a929e')], (x0, 0), (x0 + 34, 0))))
        out.append(path(poly_d([(x0, 70), (x0 + 22, 18), (x0 + 30, 18), (x0, 88)]), WHITE, .2))
    out.append(rect(49.4, 18, 3.2, 100, 0, '#3e4450'))
    out.append(rect(16, 10, 70, 6, 2, '#2a2e35'))
    out.append(rect(40, 11, 22, 4, 1, '#ff8a3a'))
    out.append(rect(94, 46, 18, 36, 4, lg(art, [(0, '#e2e6ec'), (1, '#8a929e')], (94, 46), (112, 82))))
    for y, up in ((56, True), (72, False)):
        out.append(circle(103, y, 6, art.ball(M('#3a3f48'))))
        tri = [(103, y - 3), (106.5, y + 2), (99.5, y + 2)] if up else [(103, y + 3), (106.5, y - 2), (99.5, y - 2)]
        out.append(path(poly_d(tri), '#ffd23a' if up else '#ffffff'))
    return out


def mirror(art):
    out = [shadow(art, 64, 120, 34, 4, .25)]
    # a standing oval mirror: the gold frame, the glass reflecting a pale sky, its little stand
    out.append(path(poly_d([(56, 100), (72, 100), (78, 116), (50, 116)]), lg(art, [(0, '#fff2b0'), (.5, '#e8b030'), (1, '#9a6a10')], (50, 0), (78, 0))))
    out.append(ellipse(64, 117, 22, 4, art.ball(GOLD)))
    out.append(ellipse(64, 54, 40, 50, lg(art, [(0, '#fff6c0'), (.3, '#ffd23a'), (.7, '#e09a0a'), (1, '#8a5206')], (24, 4), (104, 104))))
    out.append(ellipse(64, 54, 32, 42, lg(art, [(0, '#8a5206'), (1, '#ffe27a')], (32, 12), (96, 96))))
    out.append(ellipse(64, 54, 30, 40, lg(art, [(0, '#f2fbff'), (.5, '#bfe4fa'), (1, '#7ab8e8')], (34, 14), (94, 94))))
    m = ellipse_pts(64, 54, 30, 40, 40)
    out.append(path(poly_d(clip([(30, 56), (66, 12), (80, 14), (30, 76)], m)), WHITE, .6))
    out.append(path(poly_d(clip([(48, 96), (96, 40), (98, 48), (56, 98)], m)), WHITE, .35))
    out.append(glass(art, ellipse_pts(64, 54, 40, 50, 40), '#fff2a0', hl=.35, dots=1, edge=0))
    return out


def window(art):
    out = [shadow(art, 64, 120, 54, 4, .2)]
    out += slab(art, rrect_pts(8, 8, 112, 104, 5), (0, 0), WHITEP, hl=0, coat=False)
    sky = lg(art, [(0, '#bfe8ff'), (.7, '#6ab8f0'), (1, '#4a98e0')], (0, 16), (0, 104))
    for x, y in ((16, 16), (68, 16), (16, 62), (68, 62)):
        out.append(rect(x, y, 44, 40, 2, sky))
    out.append(path(poly_d([(16, 104), (16, 92), (40, 84), (64, 90), (90, 80), (112, 88), (112, 104)]), lg(art, [(0, '#8ad45a'), (1, '#4a9a2e')], (0, 80), (0, 104))))
    for x0, y0 in ((20, 20), (72, 20), (20, 66), (72, 66)):
        out.append(path(poly_d(clip([(x0 - 4, y0 + 22), (x0 + 18, y0 - 4), (x0 + 28, y0 - 4), (x0 - 4, y0 + 34)], [(x0 - 4, y0 - 4), (x0 + 40, y0 - 4), (x0 + 40, y0 + 36), (x0 - 4, y0 + 36)])), WHITE, .3))
    out.append(circle(98, 32, 7, '#fff6c8'))
    out.append(path(smooth_d([(28, 40), (32, 32), (40, 30), (46, 34), (52, 34), (54, 40)], k=.7), '#ffffff', .9))
    out.append(rect(60, 16, 8, 88, 1, lg(art, [(0, '#ffffff'), (1, '#c8d0dc')], (60, 0), (68, 0))))
    out.append(rect(16, 56, 96, 6, 1, lg(art, [(0, '#ffffff'), (1, '#c8d0dc')], (0, 56), (0, 62))))
    out.append(rect(2, 110, 124, 10, 3, lg(art, [(0, '#ffffff'), (1, '#b8c0cc')], (0, 110), (0, 120))))
    return out


def bed(art):
    out = [shadow(art, 66, 116, 58, 6, .28)]
    # seen from the side and a little above: headboard on the left, mattress and blanket, pillow, footboard
    out.append(path(poly_d(rrect_pts(8, 34, 18, 82, 5)), art.tube(WOOD, 8, 0, 26, 0, user=True)))
    out.append(path(poly_d(rrect_pts(108, 66, 14, 50, 4)), art.tube(WOOD, 108, 0, 122, 0, user=True)))
    out.append(path(poly_d([(22, 78), (112, 78), (112, 100), (22, 100)]), lg(art, [(0, '#ffffff'), (1, '#c8d0dc')], (0, 78), (0, 100))))
    out.append(path(poly_d([(30, 60), (116, 60), (110, 72), (22, 72)]), '#e8ecf2'))
    blanket = [(50, 62), (116, 62), (118, 70), (114, 98), (50, 98), (46, 80)]
    out += solid(art, blanket, M('#3a8af0', '#c0dcff'), hl=.35, lc=(.4, .3), r=.85, k=.4, edge=.3)
    out += fold(art, [(54, 66), (80, 70), (112, 68)], 2.4, '#0e3a8a', .25)
    pillow = [(26, 60), (36, 50), (54, 52), (56, 70), (44, 76), (28, 74)]
    out += solid(art, pillow, WHITEP, hl=.35, k=.7, edge=.2)
    for x in (24, 112):
        out.append(rect(x - 3, 112, 8, 8, 2, '#5a3418'))
    return out


def couch_and_lamp(art):
    out = [shadow(art, 58, 116, 54, 5, .28)]
    # the floor lamp behind on the right: base, pole, shade with its glow
    out.append(circle(104, 34, 26, art.fade('#ffe27a', .45)))
    out.append(ellipse(108, 116, 12, 3, '#3a3f48'))
    out.append(rect(106, 30, 4, 86, 2, tube_x(art, DARK, 2)))
    out.append(path(smooth_d([(94, 16), (118, 16), (124, 40), (88, 40)], k=.3), lg(art, [(0, '#fff6c0'), (.5, '#ffd23a'), (1, '#e8a81a')], (88, 0), (124, 0))))
    out.append(ellipse(106, 40, 18, 3, '#fff6d8'))
    sofa = M('#ff8a2a', '#ffd8a8')
    # the back cushion, the seat, the two arms: one upholstered sofa
    out += solid(art, [(18, 46), (86, 46), (90, 74), (14, 74)], sofa, hl=.35, k=.5, edge=.25)
    out += fold(art, [(52, 50), (52, 62), (52, 72)], 2.4, '#8a3a06', .35)
    out += solid(art, [(16, 70), (88, 70), (90, 96), (14, 96)], M('#ffa04a', '#ffe0b8'), hl=.35, k=.5, edge=.25)
    out += fold(art, [(52, 74), (52, 84), (52, 94)], 2, '#8a3a06', .35)
    for x in (4, 84):
        out += solid(art, [(x, 60), (x + 18, 58), (x + 20, 66), (x + 20, 104), (x, 104)], sofa, hl=.35, k=.5, edge=.25)
    for x in (10, 92):
        out.append(rect(x, 104, 6, 10, 2, '#5a3418'))
    return out


def chair(art):
    out = [shadow(art, 64, 120, 42, 5, .25)]
    wood = WOOD
    # a wooden chair in three-quarter view: back posts and slats, the seat, four legs
    for a, b, w in (((36, 76), (34, 118), 5), ((92, 74), (94, 116), 5), ((48, 82), (48, 112), 4), ((80, 80), (80, 110), 4)):
        out.append(path(poly_d(strip_pts([a, b], w)), side_gradient(art, wood, a, b, w / 2)))
    for x in (40, 84):
        out.append(path(poly_d(strip_pts([(x, 70), (x - 2, 10)], 6)), side_gradient(art, wood, (x, 70), (x - 2, 10), 3)))
    for y in (14, 28, 42):
        out.append(path(poly_d([(36, y), (88, y - 2), (88, y + 7), (36, y + 9)]), lg(art, [(0, '#f2cc98'), (1, '#a86e3a')], (0, y), (0, y + 9))))
    seat = [(26, 70), (98, 66), (104, 78), (32, 84)]
    out.append(path(poly_d([(32, 84), (104, 78), (104, 84), (32, 90)]), lg(art, [(0, '#8a5428'), (1, '#5a3418')], (0, 78), (0, 90))))
    out.append(path(poly_d(seat), lg(art, [(0, '#f2cc98'), (.6, '#d8a060'), (1, '#b07a40')], (26, 66), (104, 84))))
    out.append(glass(art, seat, '#ffe0b8', hl=.3, dots=0, edge=0))
    return out


def toilet(art):
    """A toilet seen from the front and a little above, in real proportions (taller than wide, about 0.7): the
    cistern with its lid and flush button, the lid raised against it (a slim oval panel, the tank still showing
    above it), the seat ring with its thickness and the water, the bowl narrowing into the pedestal and its foot.
    ONE porcelain outline, cool blue-grey shading and a darker edge so it reads on a white page."""
    out = [contact_shadow(art, 64, 117, 34, 4.5, .3)]
    edge, deep = '#5e6e86', '#8796ac'
    body = [(30, 9), (98, 9), (101, 12), (100, 19), (98, 21), (98, 60), (102, 68), (100, 78), (90, 90), (81, 98), (78, 107), (86, 113),
            (87, 117), (41, 117), (42, 113), (50, 107), (47, 98), (38, 90), (28, 78), (26, 68), (30, 60), (30, 21), (28, 19), (27, 12)]
    out.append(path(smooth_d([(x + 1.2, y + 1.6) for x, y in body], k=.35), edge, .85))
    out.append(path(smooth_d([(x - .8, y - .8) for x, y in body], k=.35), '#7a8aa2', .6))
    out.append(path(smooth_d(body, k=.35), lg(art, [(0, '#ffffff'), (.5, '#e6ebf2'), (1, deep)], (30, 10), (98, 117))))
    # the cistern's front, its lid (top face seen from a little above, front edge) and the flush button
    out.append(path(poly_d([(31, 20), (97, 20), (97, 58), (31, 58)]), lg(art, [(0, '#f2f5f9'), (.55, '#d6dde7'), (1, '#9aa8bc')], (31, 20), (97, 58))))
    out.append(path(smooth_d([(28, 12.5), (34, 8.6), (94, 8.6), (100, 12.5), (94, 14.4), (34, 14.4)], k=.4), lg(art, [(0, '#ffffff'), (1, '#dfe5ee')], (28, 8), (100, 15))))
    out.append(path(poly_d([(28.4, 13.4), (99.6, 13.4), (99, 20), (29, 20)]), lg(art, [(0, '#dfe6ee'), (1, '#97a5ba')], (0, 13), (0, 20))))
    out.append(ellipse(64, 11.6, 6, 2, '#6e7e96'))
    out.append(ellipse(64, 11, 5, 1.6, art.ball(CHROME)))
    out += fold(art, [(34, 22), (34, 40), (35, 56)], 1.6, '#ffffff', .6)
    out += fold(art, [(94, 22), (94, 40), (93, 56)], 1.8, deep, .5)
    # the lid raised against the cistern: a slim oval panel, its thickness at the bottom right
    out.append(ellipse(64.6, 47.6, 31, 16.4, '#8a98ae'))
    out.append(ellipse(65, 48.6, 30, 15.6, edge))
    out.append(ellipse(64, 47, 30, 15.4, lg(art, [(0, '#ffffff'), (.6, '#e4eaf1'), (1, '#a4b2c6')], (34, 32), (94, 62))))
    out.append(ellipse(52, 41, 10, 3, '#ffffff', .6, -12))
    # the seat ring with its thickness, the opening and the clear light blue water
    out.append(ellipse(64, 71.6, 38, 12, edge))
    out.append(ellipse(64, 68.6, 38, 12, lg(art, [(0, '#ffffff'), (.6, '#edf1f6'), (1, '#b0bccd')], (26, 57), (102, 81))))
    out.append(ellipse(64, 69.4, 25, 7, '#6e7e96'))
    out.append(ellipse(64, 70.4, 23.6, 6, lg(art, [(0, '#5aaaf0'), (1, '#c8e8ff')], (40, 64), (88, 76))))
    out.append(ellipse(56, 69, 8, 1.4, '#ffffff', .7))
    out.append(spec(art, 38, 63, 7, 2, -10, .8))
    # the bowl under the seat in shade, the pedestal tapering in and flaring into its foot
    out.append(path(smooth_d([(29, 78), (64, 86), (99, 78), (90, 90), (64, 95), (38, 90)], k=.5), deep, .5))
    out += fold(art, [(52, 96), (51, 104), (54, 110)], 2.2, '#ffffff', .6)
    out += fold(art, [(77, 96), (77, 104), (80, 110)], 2.6, deep, .55)
    out.append(path(smooth_d([(41, 117), (42, 113.4), (86, 113.4), (87, 117)], k=.4), lg(art, [(0, deep), (1, edge)], (0, 113), (0, 117))))
    return out


def plunger(art):
    out = [shadow(art, 64, 118, 40, 5, .25)]
    out.append(rect(59, 8, 10, 76, 4, tube_x(art, WOOD, 5)))
    out.append(ellipse(64, 9, 5, 2.4, '#e8c890'))
    cup = [(36, 84), (46, 70), (60, 66), (68, 66), (82, 70), (92, 84), (100, 108), (64, 116), (28, 108)]
    out += solid(art, cup, M('#e8303a', '#ffb0b0'), hl=.5, dots=1, lc=(.36, .3), r=.85)
    out.append(ellipse(64, 108, 36, 8, lg(art, [(0, '#c81a2a'), (1, '#5a0810')], (28, 100), (100, 116))))
    return out


def shower(art):
    out = []
    # the pipe from the wall, the chrome shower head angled down, the falling drops
    out += pipe(art, [(122, 30), (102, 30), (80, 22), (66, 26)], 7, CHROME)
    head = [(30, 36), (48, 18), (70, 20), (82, 34), (76, 44), (44, 50)]
    out += solid(art, head, CHROME, hl=.5, dots=1, k=.6)
    out.append(path(smooth_d([(32, 44), (78, 38), (74, 48), (44, 54)], k=.6), lg(art, [(0, '#8a929e'), (1, '#3e4450')], (0, 38), (0, 54))))
    for k, (x, y) in enumerate(((36, 64), (50, 70), (64, 66), (78, 62), (42, 84), (58, 92), (72, 86), (86, 80), (48, 106), (66, 112), (82, 102))):
        s = 6.6
        d = [(x, y - s * 1.3), (x + s * .6, y), (x, y + s * .8), (x - s * .6, y)]
        out.append(path(smooth_d(d, k=.9), lg(art, [(0, '#d8f2ff'), (1, '#2f9af0')], (x - 3, y - 6), (x + 3, y + 4))))
        out.append(circle(x - 1.2, y - 1.4, 1.2, WHITE, .8))
    return out


def bathtub(art):
    out = [shadow(art, 64, 116, 56, 5, .25)]
    # the claw feet, the white tub with a rolled rim, foam bubbles over the top, the chrome faucet
    for x in (26, 102):
        out.append(path(smooth_d([(x - 6, 96), (x + 6, 96), (x + 8, 114), (x - 8, 114)], k=.5), art.ball(GOLD)))
    out += pipe(art, [(108, 56), (108, 34), (96, 30), (90, 36)], 5, CHROME)
    for x, y, r in ((24, 52, 12), (40, 46, 14), (58, 50, 12), (76, 44, 14), (92, 50, 11), (34, 58, 9), (66, 56, 9)):
        out.append(circle(x, y, r, art.ball(M('#e8f6ff', '#ffffff'), .38, .3, .85)))
        out.append(circle(x - r * .35, y - r * .4, r * .2, WHITE, .9))
    tub = [(6, 58), (122, 58), (116, 90), (100, 102), (28, 102), (12, 90)]
    out += solid(art, tub, PORCELAIN, hl=.4, dots=1, k=.6, lc=(.38, .25), r=.85)
    out.append(path(smooth_d([(4, 56), (124, 56), (124, 64), (4, 64)], k=.4), lg(art, [(0, '#ffffff'), (1, '#c8d0dc')], (0, 56), (0, 64))))
    return out


def mouse_trap(art):
    out = [shadow(art, 64, 108, 58, 6, .25)]
    T, L, R, B = (44, 50), (8, 76), (112, 46), (76, 76)
    h = 10
    out.append(path(poly_d([L, B, (B[0], B[1] + h), (L[0], L[1] + h)]), lg(art, [(0, '#c8884a'), (1, '#8a5428')], L, (B[0], B[1] + h))))
    out.append(path(poly_d([B, R, (R[0], R[1] + h), (B[0], B[1] + h)]), lg(art, [(0, '#8a5428'), (1, '#5a3418')], B, (R[0], R[1] + h))))
    top = [L, T, R, B]
    out.append(path(poly_d(top), lg(art, [(0, '#f2cc98'), (1, '#c8904a')], L, R)))
    for k in range(3):
        a, b = lerp(L, T, .2 + k * .3), lerp(B, R, .2 + k * .3)
        out.append(path(poly_d(strip_pts([a, b], 1)), '#a86e3a', .35))
    # the spring bar and the cheese bait
    out += pipe(art, [lerp(L, T, .25), lerp(B, R, .25)], 3, STEELB, smooth=False)
    out += pipe(art, [lerp(L, T, .25), (30, 40), (66, 24), lerp(lerp(B, R, .25), (66, 24), .5)], 3, STEELB)
    out.append(circle(*lerp(lerp(L, T, .25), lerp(B, R, .25), .2), 5, art.ball(STEELB)))
    ch = [(70, 54), (94, 46), (96, 58), (74, 66)]
    out.append(path(poly_d(ch), lg(art, [(0, '#fff2a0'), (1, '#f0b020')], (70, 46), (96, 66))))
    out.append(path(poly_d([(70, 54), (94, 46), (90, 42), (72, 48)]), '#fff6c0'))
    for x, y in ((80, 56), (88, 54)):
        out.append(circle(x, y, 1.8, '#d8901a'))
    return out


def razor(art):
    g = []
    # a safety razor: the knurled chrome handle, the head with the blade's two edges
    g.append(rect(-6, -10, 12, 72, 5, tube_x(art, CHROME, 6)))
    for y in range(4, 54, 5):
        g.append(rect(-6, y, 12, 1.4, 0, '#4a5260', .35))
    g.append(ellipse(0, 62, 7, 3, art.ball(CHROME)))
    head = [(-34, -26), (34, -26), (36, -18), (34, -10), (-34, -10), (-36, -18)]
    g.append(path(poly_d(rrect_pts(-38, -24, 76, 8, 2)), lg(art, [(0, '#ffffff'), (1, '#6e7684')], (0, -24), (0, -16))))
    g += solid(art, head, CHROME, hl=.45, dots=1, k=.4, edge=.2)
    g.append(rect(-8, -12, 16, 6, 2, tube_x(art, CHROME, 8)))
    return [shadow(art, 64, 116, 36, 4, .2), group(g, 'translate(64 58) rotate(30) scale(1.15)')]


DRAW = {
    '1f6aa': door, '1f6d7': elevator, '1fa9e': mirror, '1fa9f': window, '1f6cf': bed, '1f6cb': couch_and_lamp,
    '1fa91': chair, '1f6bd': toilet, '1faa0': plunger, '1f6bf': shower, '1f6c1': fitted(bathtub, 'translate(64 64) scale(0.92) translate(-64 -64)'), '1faa4': mouse_trap,
    '1fa92': razor,
}
