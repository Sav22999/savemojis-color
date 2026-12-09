"""SavEmojis Color 3D (style B) — 🍕 and 🍔: the approved sample drawings of _things3d (same look and composition),
with their essential elements made bolder (bigger redder pepperoni and a clearer crust; thicker, higher-contrast burger
layers with visible sesame seeds)."""

import math

from kit3d import *  # noqa: F401,F403


def pizza(art):
    tip = (66, 122)
    left, right = (12, 30), (118, 30)
    slice_pts = rounded_pts([left, right, tip], [6, 6, 5])
    out = [contact_shadow(art, 64, 122, 30, 4, .2)]
    out.append(path(poly_d([(x + 2, y + 4) for x, y in slice_pts]), art.lin([(0, '#d08a3a'), (1, '#94561e')])))
    cheese = art.rad([(0, '#fff0a0'), (.4, '#ffd23a'), (.85, '#f6a820'), (1, '#e0860e')], .45, .3, .8)
    out.append(path(poly_d(slice_pts), cheese))
    out.append(glass(art, slice_pts, '#fff0a0', hl=.45, dots=0, edge=.35))
    out.append(ellipse(52, 66, 12, 6, art.fade('#fff6c0', .6), rot=-20))
    out.append(ellipse(80, 86, 8, 4, art.fade('#e0861a', .5), rot=60))
    drip = smooth_pts([(60, 108), (70, 108), (70, 124), (66, 128), (62, 124)], 6)
    out.append(path(poly_d(drip), art.lin([(0, '#ffd23a'), (1, '#f09a1a')])))
    out.append(ellipse(64.5, 121, 1.4, 3, WHITE, .5))
    # pepperoni: big, red, cupped slices with a greasy shine
    for x, y, r in ((45, 53, 12.5), (83, 52, 12.5), (63, 80, 11.5), (66, 100, 6.5), (83, 72, 6.5)):
        k0 = len(out)
        out.append(circle(x + 1.2, y + 2, r, '#7a1a08', .4))
        out.append(circle(x, y, r, art.rad([(0, '#ff5a40'), (.55, '#e02a1e'), (.85, '#a01410'), (1, '#c82a1a')], .45, .4, .6)))
        for dx, dy in ((-.3, -.2), (.25, .1), (-.05, .35)):
            out.append(circle(x + dx * r, y + dy * r, r * .12, '#8a1008', .55))
        out.append(glass(art, circle_pts(x, y, r, 24), '#ff8a6a', element=lambda f, x=x, y=y, r=r: circle(x, y, r, f), hl=.5,
                         edge=.4))
        out[k0:] = mark('pepperoni', out[k0:])
    leaf = smooth_pts([(70, 60), (78, 56), (86, 60), (78, 66)], 6)
    out.append(path(poly_d(leaf), art.lin([(0, '#7ac24a'), (1, '#2e7a24')])))
    # the crust: a bold baked rim, its shadow falling on the cheese
    crust = smooth_pts([(8, 30), (12, 18), (40, 12), (64, 10), (88, 12), (116, 18), (122, 30), (116, 38), (88, 34),
                        (64, 33), (40, 34), (14, 38)], 6)
    out.append(path(poly_d([(x, y + 3.5) for x, y in crust]), '#9a5010', .4))
    out.append(path(poly_d(crust), art.lin([(0, '#ffd68a'), (.35, '#e4964a'), (.75, '#b0601e'), (1, '#74380a')])))
    out.append(path(poly_d(crust), art.lin([(0, WHITE, .15), (.5, WHITE, 0), (1, '#000000', .1)], 0, 0, 1, 0)))
    for x, y in ((34, 22), (60, 19), (86, 21), (106, 26)):
        out.append(ellipse(x, y, 5, 1.8, '#7a3a0a', .35, rot=4))
    out.append(glass(art, crust, '#ffd08a', hl=.5, edge=.3, dots=.8))
    return out


def burger(art):
    bun = dict(hi='#ffe0a8', light='#f6b866', base='#e08a38', shade='#b4621e', deep='#7a3a0e', bounce='#c27a34')
    out = [contact_shadow(art, 64, 121, 50, 5, .3)]
    # bottom bun
    out.append(path(poly_d(rounded_pts([(14, 98), (114, 98), (108, 120), (20, 120)], [8, 8, 10, 10])),
                    art.lin([(0, bun['light']), (.4, bun['base']), (1, bun['deep'])])))
    out.append(path(poly_d([(16, 98), (112, 98), (111, 102), (17, 102)]), '#fff0d0', .55))
    # patty: thick, dark, with a seared texture
    out.append(path(poly_d(rounded_pts([(9, 79), (119, 79), (117, 102), (11, 102)], 10)),
                    art.lin([(0, '#8a4424'), (.3, '#5e2a12'), (1, '#1e0a04')])))
    for x, y in ((24, 92), (42, 96), (60, 90), (78, 95), (96, 91), (110, 96), (34, 86), (88, 86)):
        out.append(ellipse(x, y, 3, 1.4, '#140602', .5))
        out.append(ellipse(x - 1, y - 1.6, 2.4, 1, '#b0603a', .5))
    # cheese with long drips
    ch = [(10, 74), (118, 74), (118, 80), (106, 80), (99, 96), (92, 80), (62, 80), (53, 100), (44, 80), (26, 80), (20, 92),
          (12, 80)]
    out.append(path(smooth_d(ch, k=.4), art.lin([(0, '#ffe04a'), (.6, '#ffb810'), (1, '#e08a06')])))
    # tomato
    out.append(path(poly_d(rounded_pts([(13, 62), (115, 62), (113, 78), (15, 78)], 7)),
                    art.lin([(0, '#ff5a4a'), (.5, '#e8202e'), (1, '#960a16')])))
    # lettuce: a thick wavy frilled leaf
    top = [(8 + i * 4.67, 58 + 2 * math.sin(i * 1.3)) for i in range(25)]
    bot = [(8 + i * 4.67, 69 + 3.6 * math.sin(i * 1.7 + .5)) for i in range(25)][::-1]
    out.append(path(smooth_d(top + bot, k=.8), art.lin([(0, '#c4f070'), (.5, '#5ac232'), (1, '#1e7a1e')])))
    # top bun: a dome with big sesame seeds
    dome = smooth_pts([(10, 62), (14, 40), (34, 20), (64, 13), (94, 20), (114, 40), (118, 62), (64, 68)], 8)
    out.append(path(poly_d(dome), art.rad([(0, bun['hi']), (.25, bun['light']), (.55, bun['base']), (.85, bun['shade']),
                                           (1, bun['deep'])], .4, .3, .8)))
    for x, y, a in ((42, 30, -30), (64, 24, 5), (86, 30, 30), (52, 44, -10), (76, 44, 20), (32, 48, -40), (96, 48, 40),
                    (64, 56, 0)):
        out.append(ellipse(x + 1, y + 1.6, 5.4, 3, '#6a3008', .45, a))
        out.append(ellipse(x, y, 5.2, 2.9, art.lin([(0, '#ffffff'), (1, '#ecdcb4')]), rot=a))
    out.append(glass(art, dome, '#ffc880', hl=.55, edge=.4, dots=1, hl_shift=(0, -4)))
    return out


DRAW = {
    '1f355': pizza,
    '1f354': burger,
}
