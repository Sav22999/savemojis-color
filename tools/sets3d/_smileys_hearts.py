"""SavEmojis Color 3D — smileys: the hearts (💌 💘 💝 💖 💗 💓 💞 💕 💟 ❣️ 💔 ❤️‍🔥 ❤️‍🩹 and the coloured hearts).

Every heart is the approved ❤️ (`heart3d` of kit3d: the puffy glossy heart with its light glass) in its own colour;
the variants add what makes them: an arrow, a ribbon, sparkles, the halves of a break, flames, a plaster..."""

import math

from sets3d._smileys_kit import *  # noqa: F401,F403
from sets3d._symbols3d import flame_pts

HRED = dict(hi='#ffb3b3', light='#ff5d68', base='#ec2340', shade='#c0122e', deep='#8a0a1f', bounce='#d6324a')
PINK = dict(hi='#ffd0e6', light='#ff9ccb', base='#ff6fae', shade='#e84a90', deep='#b82a6c', bounce='#e85a9a')


def hm(base, hi=None, deep=None):
    m = ramp(base)
    if hi:
        m['hi'] = hi
    if deep:
        m['deep'] = deep
    return m


COLOURS = {
    '1fa77': PINK,
    '1f9e1': dict(hi='#ffd9a8', light='#ffad5a', base='#ff8a1e', shade='#e8700e', deep='#b04e06', bounce='#f07a1a'),
    '1f49b': dict(hi='#fff6b8', light='#ffe25a', base='#ffc81e', shade='#f0a60e', deep='#c07a06', bounce='#f0b02a'),
    '1f49a': dict(hi='#c8f5b8', light='#6ade7a', base='#2fbf52', shade='#1e9a40', deep='#0f6e2c', bounce='#22a646'),
    '1f499': dict(hi='#bcdcff', light='#5aa2ff', base='#2a74f0', shade='#1a56cc', deep='#0e3a94', bounce='#2262d8'),
    '1fa75': dict(hi='#e2f6ff', light='#9ae0ff', base='#56c4f4', shade='#30a2dc', deep='#1a78b0', bounce='#3aaee4'),
    '1f49c': dict(hi='#e2ccff', light='#b48aff', base='#8a50e6', shade='#6c36c4', deep='#4a1e90', bounce='#7a40d0'),
    '1f90e': dict(hi='#e8c0a0', light='#b47a50', base='#8a5230', shade='#6c3c1e', deep='#46240e', bounce='#5e341a'),
    '1f5a4': dict(hi='#8a8a96', light='#4a4a54', base='#2a2a32', shade='#1a1a20', deep='#0a0a0e', bounce='#30303a'),
    '1fa76': dict(hi='#f2f4f8', light='#c8ccd4', base='#a0a6b0', shade='#80868f', deep='#5a5f68', bounce='#8a9099'),
    '1f90d': dict(hi='#ffffff', light='#fbfcfd', base='#eaedf2', shade='#c2c9d5', deep='#86909f', bounce='#a8b1bf'),
}


def heart(art, m=HRED, cx=64, cy=66, s=57, rot=0, spot=True):
    """The approved heart (❤️) in any colour, with its soft specular spot."""
    out = [heart3d(art, cx, cy, s, m, rot=rot, gloss=True)]
    if spot:
        out.append(spec(art, cx + s * .49, cy - s * .56, s * .16, s * .08, 32 + rot, .45))
    return out


def coloured(code):
    def draw(art):
        return heart(art, COLOURS[code])
    draw.__doc__ = 'A heart in its colour: the approved ❤️ shape and glass.'
    return draw


def love_letter(art):
    """💌 love letter: a cream envelope seen from the front, its flap closed with a red heart seal."""
    paper = dict(hi='#fffaf6', light='#fdeee6', base='#f8ddd2', shade='#e8bfb0', deep='#c0907e', bounce='#d8aa9a')
    x0, y0, x1, y1 = 8, 30, 120, 104
    out = [contact_shadow(art, 64, 108, 54, 4, .25), rect(x0 - 1.2, y0 - .4, x1 - x0 + 2.4, y1 - y0 + 2, 8, '#9a6050', .4),
           rect(x0, y0, x1 - x0, y1 - y0, 7, art.ball(paper, .35, .25, .9))]
    out += [path(poly_d([(x0 + 2, y1 - 2), (64, 70), (x1 - 2, y1 - 2)]), art.lin([(0, paper['shade'], .0), (1, paper['shade'], .9)], 0, 0, 0, 1)),
            path(poly_d([(x0 + 2, y0 + 2), (64, 76), (x1 - 2, y0 + 2)]), paper['deep'], .55)]
    flap = [(x0 + 1, y0 + 1), (x1 - 1, y0 + 1), (64, 72)]
    out += [path(poly_d(flap), art.lin([(0, '#fffaf6'), (1, paper['shade'])])),
            glass(art, rounded_pts([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 7), '#ffffff', hl=.35, dots=0, edge=.2)]
    out += heart(art, HRED, 64, 72, 21, spot=False)
    return out


def arrow_heart(art):
    """💘 heart with arrow: Cupid's arrow through a red heart: the feathered end out at the lower left, the golden
    head out at the upper right."""
    gold = dict(hi='#fff7c2', light='#ffe25a', base='#ffc21a', shade='#f09a0c', deep='#c86e06', bounce='#f2a83a')
    p0, p1 = (14, 114), (110, 20)
    L = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
    ux, uy = (p1[0] - p0[0]) / L, (p1[1] - p0[1]) / L
    nx, ny = -uy, ux
    out = [path(capsule_d(p0, p1, 3), side_gradient(art, gold, p0, p1, 3))]
    # the fletching: two feathers on EACH side of the shaft, swept back toward the tail
    for k in (0, 1):
        a, b = lerp(p0, p1, .05 + k * .1), lerp(p0, p1, .15 + k * .1)
        for s in (-1, 1):
            vane = [a, b, (b[0] + s * nx * 8 - ux * 6, b[1] + s * ny * 8 - uy * 6), (a[0] + s * nx * 8 - ux * 4, a[1] + s * ny * 8 - uy * 4)]
            out.append(path(smooth_d(vane, k=.3), art.lin([(0, '#ff9aa8'), (1, '#c8243e')], 0, 0, 1, 1)))
            out += crease(art, [lerp(a, b, .5), (lerp(a, b, .5)[0] + s * nx * 6 - ux * 4, lerp(a, b, .5)[1] + s * ny * 6 - uy * 4)],
                          1, '#8a1022', .5, soft=False)
    # the nock: the notched end of the shaft
    out += [path(poly_d([(p0[0] - ux * 2 + nx * 4, p0[1] - uy * 2 + ny * 4), (p0[0] + ux * 4, p0[1] + uy * 4),
                         (p0[0] - ux * 2 - nx * 4, p0[1] - uy * 2 - ny * 4), (p0[0] + ux * 1, p0[1] + uy * 1)]), '#a8640a')]
    out += heart(art, HRED, 60, 70, 46, -12)
    tip = [(102, 20), (118, 10), (110, 28)]
    out += [path(smooth_d([(98, 18), (120, 8), (110, 30)], k=.3), art.lin([(0, gold['light']), (.5, gold['base']), (1, gold['deep'])])),
            path(poly_d([(103, 19), (117, 10.5), (106, 22)]), WHITE, .4)]
    return out


def ribbon_heart(art):
    """💝 heart with ribbon: a heart wrapped as a gift: a golden ribbon across it and a bow on top."""
    gold = dict(hi='#fff7c2', light='#ffe25a', base='#ffc21a', shade='#f09a0c', deep='#c86e06', bounce='#f2a83a')
    out = heart(art, PINK, 64, 70, 54)
    hp = heart_pts(64, 70, 54)
    vband, hband = clip(hp, [(57, 0), (71, 0), (71, 128), (57, 128)]), clip(hp, [(0, 58), (128, 58), (128, 72), (0, 72)])
    out += [path(poly_d(clip(hp, [(0, 59.5), (128, 59.5), (128, 74), (0, 74)])), '#8a2a5a', .3),
            path(poly_d(clip(hp, [(58.5, 0), (72.6, 0), (72.6, 128), (58.5, 128)])), '#8a2a5a', .3),
            path(poly_d(hband), art.lin([(0, gold['light']), (.5, gold['base']), (1, gold['shade'])])),
            path(poly_d(vband), art.lin([(0, gold['light']), (.5, gold['base']), (1, gold['shade'])], 0, 0, 1, 0))]
    k0 = len(out)
    for d in (-1, 1):
        loop = [(64, 26), (64 + d * 12, 12), (64 + d * 26, 10), (64 + d * 28, 22), (64 + d * 14, 28)]
        out.append(path(smooth_d(loop), art.ball(gold, .35, .3, .85)))
        out.append(path(smooth_d([(64 + d * 2, 30), (64 + d * 10, 42), (64 + d * 18, 50), (64 + d * 14, 52), (64 + d * 4, 38)]), art.lin([(0, gold['base']), (1, gold['deep'])])))
    out.append(ellipse(64, 26, 6.5, 6, art.ball(gold, .35, .3, .8)))
    out[k0:] = mark('bow', out[k0:], x=64, y=26)
    return out


def sparkling(art):
    """💖 sparkling heart: a shining pink heart surrounded by twinkling sparkles."""
    out = heart(art, PINK, 62, 70, 48)
    for x, y, s in ((108, 20, 14), (17, 24, 11), (108, 102, 12), (104, 56, 7)):
        out += sparkle4(art, x + .8, y + 1.2, s * 1.12, '#c87800', .55) + sparkle4(art, x, y, s, '#ffb400')
    return out


def growing(art):
    """💗 growing heart: a heart swelling with feeling: rings of heart within heart, pale outside, deep in the middle."""
    out = heart(art, dict(hi='#ffe6f0', light='#ffc2dc', base='#ff9cc6', shade='#f07aae', deep='#c8508a', bounce='#ec7ab0'), 64, 68, 58)
    out += mark('inner', [heart3d(art, 64, 70, 41, PINK, gloss=False), heart3d(art, 64, 72, 25, HRED, gloss=False),
                          glass(art, heart_pts(64, 72, 25), '#ff8a9a', hl=.5, dots=1)], x=64, y=72)
    return out


def beating(art):
    """💓 beating heart: a heart in mid-beat, with motion lines on both sides."""
    out = heart(art, PINK, 64, 66, 46)
    for d in (-1, 1):
        for k, r in enumerate((54, 60)):
            pts = [polar(64, 64, r, (180 if d < 0 else 0) + a) for a in range(-24, 25, 6)]
            out += mark('lines', ink(art, pts, 4.6 - k * 1.2, .3, 0, ('#ff8ab8', '#e04a8a')), side=d)
    return out


def revolving(art):
    """💞 revolving hearts: two hearts chasing each other round in a circle."""
    out = mark('orbit', [path(poly_d(strip_pts(ellipse_pts(64, 64, 46, 46, 30, a0=-40, a1=110), 6, 1)), '#ec5c9c', .9),
                         path(poly_d(strip_pts(ellipse_pts(64, 64, 46, 46, 30, a0=140, a1=290), 6, 1)), '#ec5c9c', .9)])
    out += heart(art, PINK, 86, 40, 26, 18) + heart(art, PINK, 40, 90, 20, -16)
    return out


def two_hearts(art):
    """💕 two hearts: a big pink heart and a smaller one beside it, floating together."""
    return heart(art, PINK, 50, 54, 40, -14) + heart(art, PINK, 96, 96, 25, 14)


def decoration(art):
    """💟 heart decoration: a white heart on a purple rounded tile."""
    v = dict(hi='#e2ccff', light='#b48aff', base='#8a50e6', shade='#6c36c4', deep='#4a1e90', bounce='#7a40d0')
    out = [rect(10, 14, 108, 108, 24, '#3a1478', .5), rect(10, 10, 108, 108, 24, art.ball(v, .35, .25, .9)),
           glass(art, rounded_pts([(10, 10), (118, 10), (118, 118), (10, 118)], 24), '#d8c0ff', element=lambda f: rect(10, 10, 108, 108, 24, f), hl=.5)]
    out += heart(art, COLOURS['1f90d'], 64, 66, 36, spot=False)
    return out


def exclamation(art):
    """❣️ heart exclamation: a red heart as the stroke of an exclamation mark, its point toward the round dot below."""
    return heart(art, HRED, 64, 48, 46) + mark('dot', [circle(64, 113, 11, art.ball(HRED, .38, .3, .75)),
                                                       glass(art, circle_pts(64, 113, 11), '#ff8a9a', element=lambda f: circle(64, 113, 11, f), hl=.6)])


CRACK = [(64, 31), (57, 46), (69, 58), (55, 74), (67, 88), (59, 102), (64, 119)]


def broken(art):
    """💔 broken heart: a red heart snapped in two along a jagged crack, the halves pulled a little apart and tipped
    away from each other."""
    hp = heart_pts(64, 68, 54)
    n = len(hp) // 2                          # heart_pts runs from the bottom tip up the left side to the notch, then down
    m = soft(HRED, .35)
    out = []
    for d in (-1, 1):
        side = hp[:n + 1] if d < 0 else hp[n:] + [hp[0]]
        crack = CRACK[1:-1] if d < 0 else CRACK[::-1][1:-1]
        poly = side + crack
        fill = art.rad([(0, m['hi']), (.2, m['light']), (.5, m['base']), (.8, m['shade']), (.96, m['deep']), (1, m['bounce'])],
                       34, 34, 100, user=True)
        parts = [path(poly_d(poly), fill),
                 path(poly_d(strip_pts([(x + d * 1.6, y) for x, y in CRACK], 2.6)), "#7a0818", .4),
                 glass(art, poly, '#ff8a9a', hl=.5, dots=0, edge=.3)]
        parts.append(spec(art, 40, 38, 12, 6, -35, .55) if d < 0 else spec(art, 94, 36, 8, 4, 32, .45))
        out += mark('half', [group(parts, f'rotate({7 * d} 64 112) translate({3 * d} 0)')], side=d)
    return [group(out, 'translate(64 70) scale(.9) translate(-64 -70)')]           # a 2-unit margin all round


def heart_fire(art):
    """❤️‍🔥 heart on fire: a red heart with flames leaping up from behind it."""
    outer = art.rad([(0, '#ffd23a'), (.5, '#ff8a1e'), (.85, '#ff4a1a'), (1, '#d8281a')], cx=.5, cy=.85, r=.85)
    inner = art.lin([(0, '#ffc23a'), (1, '#fff2a0')], 0, 1, 0, 0)
    out = [mark('flame', [path(smooth_d(flame_pts(1.0, 64, 122), k=.9), outer)], x=64, y=110),
           mark('flame', [path(smooth_d(flame_pts(.62, 64, 106), k=.9), inner)], x=64, y=100)]
    out += heart(art, HRED, 64, 86, 38)
    return out


def mending(art):
    """❤️‍🩹 mending heart: a red heart patched up with a crossed pair of beige adhesive plasters."""
    out = heart(art, HRED)
    for rot in (-35, 35):
        t = f'rotate({rot} 64 62)'
        parts = [rect(22, 53, 84, 18, 8, '#7a1a1a', .25), rect(22, 51, 84, 18, 8, art.lin([(0, '#fbe6cc'), (1, '#e2bf96')])),
                 rect(52, 53, 24, 14, 3, art.lin([(0, '#fff8ee'), (1, '#efd8bc')]))]
        for x in (30, 36, 88, 94):
            for y in (56, 63):
                parts.append(circle(x, y, .9, '#c8a07a'))
        out += mark('plaster', [group(parts, t)])
    return out


DRAW = {code: coloured(code) for code in COLOURS}
DRAW.update({
    '1f48c': love_letter, '1f498': arrow_heart, '1f49d': ribbon_heart, '1f496': sparkling, '1f497': growing,
    '1f493': beating, '1f49e': revolving, '1f495': two_hearts, '1f49f': decoration, '2763': exclamation,
    '1f494': broken, '2764-200d-1f525': heart_fire, '2764-200d-1fa79': mending,
})
