"""SavEmojis Color 3D — symbols: religion (purple keys) and the zodiac (orange keys), white raised glyphs."""

import math

from sets3d_b._symbols_base import *  # noqa: F401,F403

P = PAL['purple']
O = PAL['orange']


def loop_pts(fx, n=60):
    pts = [fx(2 * math.pi * i / n) for i in range(n + 1)]
    return pts + [pts[1]]


# ---------------------------------------------------------------- religion

def worship(art):
    """🛐: a person in profile kneeling to pray on a prayer rug: sitting back on the heels, the back straight and a
    little forward, the head bowed, the joined hands raised before the face. The body is one smooth outline."""
    body = [(62, 40), (55, 47), (51, 60), (50, 74), (46, 84), (38, 90), (29, 96), (30, 101), (60, 101), (92, 101),
            (98, 96), (95, 89), (84, 87), (70, 85), (66, 74), (68, 58), (72, 47)]
    d = smooth_d(body, k=.9) + dot_d((72, 29), 11)
    d += strokes_d([('L', 66, 52, 80, 66, 89, 47)], 9)                # upper arm, forearm up to the hands
    d += rpoly_d([(85, 50), (90, 30), (95, 49)], 4)                   # the joined hands, fingertips up
    d += rrect_d(20, 104, 88, 8, 4)                                   # the prayer rug
    return on_button(art, P, d)


def atom(art):
    d = ''
    for a in (0, 60, 120):
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))

        def fx(u, ca=ca, sa=sa):
            x, y = 44 * math.cos(u), 16 * math.sin(u)
            return 64 + x * ca - y * sa, 62 + x * sa + y * ca
        d += band_d(loop_pts(fx), 3.8)
    return on_button(art, P, d + dot_d((64, 62), 9))


def om(art):
    items = [('A', 3, 4.6, 1.9, 200, 450), ('A', 3, 8.2, 1.7, 270, 530), ('C', 3, 6.5, 6.6, 5.8, 10, 7.2, 8.6, 10),
             ('A', 7.4, 1.6, 2.1, 15, 165), ('D', 7.4, .2)]
    return on_button(art, P, box_d(items, 8, 72, 62, 64))


def star_of_david(art):
    up = [polar(64, 64, 44, a) for a in (-90, 30, 150)]
    dn = [polar(64, 64, 44, a) for a in (90, 210, 330)]
    d = strokes_d([('Z', *[c for p in up for c in p]), ('Z', *[c for p in dn for c in p])], 8.5)
    return on_button(art, P, d)


def dharma(art):
    """☸️: the eight-spoked wheel of dharma, knobs on the rim."""
    d = ring_d((64, 62), 29, 4.4) + ring_d((64, 62), 8, 3.2)
    for i in range(8):
        a = i * 45 + 22.5
        d += capsule_d(polar(64, 62, 9, a), polar(64, 62, 41, a), 2.8) + dot_d(polar(64, 62, 42, a), 5.8)
    return on_button(art, P, d)


def yin_yang(art):
    """☯️: a raised white disc, the dark half with its two dots."""
    dark = 'M64 22A40 40 0 0 1 64 102A20 20 0 0 1 64 62A20 20 0 0 0 64 22Z'
    return on_button(art, P, dot_d((64, 62), 40), overlay=lambda art: [path(dark, art.lin([(0, '#5a2a96'), (1, '#3a1868')])), circle(64, 82, 6.5, art.lin([(0, '#5a2a96'), (1, '#3a1868')])),
            circle(64, 42, 6.5, WHITE)])


def latin_cross(art):
    return on_button(art, P, rrect_d(55, 16, 18, 92, 6) + rrect_d(32, 38, 64, 17, 6))


def orthodox_cross(art):
    d = rrect_d(56, 13, 16, 98, 5) + rrect_d(45, 27, 38, 11, 4.5) + rrect_d(30, 45, 68, 14, 5)
    d += rpoly_d(rot_pts([(42, 80), (86, 80), (86, 92), (42, 92)], -22, 64, 86), 4.5)
    return on_button(art, P, d)


def star_crescent(art):
    d = crescent_d((56, 62), 38, (71, 56), 30)
    d += rpoly_d(star_pts(89, 58, 17, 7.5), 1.5)
    return on_button(art, P, d)


def peace(art):
    d = ring_d((64, 62), 37, 5.5) + strokes_d([('L', 64, 26, 64, 98), ('L', 64, 63, 39, 88), ('L', 64, 63, 89, 88)], 10)
    return on_button(art, P, d)


def menorah(art):
    """🕎: the nine-branched menorah, its flames lit."""
    items = [('L', 64, 34, 64, 92)]
    for r in (11, 21, 31, 41):
        items.append(('A', 64, 46, r, 0, 180))
        items += [('L', 64 - r, 46, 64 - r, 40), ('L', 64 + r, 46, 64 + r, 40)]
    d = strokes_d(items, 6) + rrect_d(46, 90, 36, 11, 5.5)

    def flames(art):
        flame = art.rad([(0, '#fff6b0'), (.5, '#ffd64a'), (1, '#ff9a1e')], .5, .7, .6)
        return [path(''.join(drop_flame(64 + dx, 29 if dx else 22) for dx in (-41, -31, -21, -11, 0, 11, 21, 31, 41)),
                     flame)]
    full = d + ''.join(drop_flame(64 + dx, 29 if dx else 22) for dx in (-41, 0, 41))
    return button(art, P) + fitted(emboss(art, d, P) + flames(art), full)


def drop_flame(x, y, s=4.6):
    return (f'M{f(x)} {f(y - 2.3 * s)}C{f(x + s * .5)} {f(y - 1.4 * s)} {f(x + s)} {f(y - .7 * s)} {f(x + s)} {f(y)}'
            f'A{f(s)} {f(s)} 0 0 1 {f(x - s)} {f(y)}C{f(x - s)} {f(y - .7 * s)} {f(x - s * .5)} {f(y - 1.4 * s)} {f(x)} {f(y - 2.3 * s)}Z')


def dotted_star(art):
    """🔯: a six-pointed star with a dot in its middle."""
    pts = [polar(64, 63, 47 if i % 2 == 0 else 27, -90 + i * 30) for i in range(12)]
    d = rpoly_d(pts, 3) + hole_d((64, 63), 10)
    return on_button(art, P, d, overlay=lambda art: [circle(64, 63, 6, art.lin([(0, '#ffffff'), (1, '#eadcff')]))])


def khanda(art):
    """🪯: the khanda: the double-edged sword (khanda) upright in the middle, the ring (chakkar) round it, the two
    curved swords (kirpans) crossing below. Few, thick parts; the sword is raised over the ring with its own shadow,
    so the three read apart even at 20 px."""
    ring = ring_d((64, 64), 25, 6)
    swords = strokes_d([('C', 76, 108, 30, 104, 12, 76, 24, 36), ('C', 52, 108, 98, 104, 116, 76, 104, 36)], 8)
    hilts = capsule_d((48, 104), (80, 104), 4.5)
    blade = rpoly_d([(64, 10), (73, 28), (73, 92), (55, 92), (55, 28)], 3) + rrect_d(50, 90, 28, 9, 4.5)
    back = ring + swords + hilts
    parts = emboss(art, back, P) + emboss(art, blade, P, dx=2.5, dy=4)
    return button(art, P) + fitted(parts, back + blade, 92, 88)


# ---------------------------------------------------------------- zodiac (the flat set's glyphs)

ZODIAC = {
    '2648': [('A', 2.7, 3.4, 2.3, 0, -180), ('A', 7.3, 3.4, 2.3, 180, 360), ('L', 5, 3.4, 5, 10)],
    '2649': [('O', 5, 6.6, 3.2), ('A', 5, -.9, 4.3, 150, 30)],
    '264a': [('L', 3.3, 1.6, 3.3, 8.4), ('L', 6.7, 1.6, 6.7, 8.4), ('C', .6, .4, 3.5, 2, 6.5, 2, 9.4, .4),
             ('C', .6, 9.6, 3.5, 8, 6.5, 8, 9.4, 9.6)],
    '264b': [('O', 2.6, 3.6, 1.8), ('C', 2.6, 1.8, 5, .5, 8, .7, 9.8, 3), ('O', 7.4, 6.4, 1.8),
             ('C', 7.4, 8.2, 5, 9.5, 2, 9.3, .2, 7)],
    '264c': [('O', 2.4, 6.8, 2), ('C', 4.2, 6, 2.6, .6, 6.2, .5, 7.4, .5), ('C', 7.4, .5, 10.4, .6, 9, 4.4, 7.4, 6.6),
             ('C', 7.4, 6.6, 6, 8.8, 7.6, 10.4, 9.8, 9.2)],
    '264d': [('L', .6, 1.6, .6, 9.4), ('A', 2.2, 3.2, 1.6, 180, 360), ('L', 3.8, 3.2, 3.8, 9.4), ('A', 5.4, 3.2, 1.6, 180, 360),
             ('L', 7, 3.2, 7, 7.2), ('C', 7, 7.2, 7, 10.2, 10.2, 9.6, 9.8, 7), ('C', 9.8, 7, 9.4, 5, 7.2, 6.4, 5.6, 10)],
    '264e': [('L', .4, 9.2, 9.6, 9.2), ('L', .4, 6.8, 3, 6.8), ('A', 5, 5, 2.6, 138, 402), ('L', 7, 6.8, 9.6, 6.8)],
    '264f': [('L', .4, 1.6, .4, 8.4), ('A', 2, 3.2, 1.6, 180, 360), ('L', 3.6, 3.2, 3.6, 8.4), ('A', 5.2, 3.2, 1.6, 180, 360),
             ('L', 6.8, 3.2, 6.8, 8), ('A', 8, 8, 1.2, 180, 90), ('L', 8, 9.2, 9.8, 9.2), ('L', 8.6, 8, 9.9, 9.2, 8.6, 10.4)],
    '2650': [('L', .8, 9.2, 9.2, .8), ('L', 4.4, .8, 9.2, .8, 9.2, 5.6), ('L', 2.2, 4.6, 5.4, 7.8)],
    '2651': [('L', .2, 1.4, 1.6, 1.6, 3, 8.6, 5, 1.6), ('C', 5, 1.6, 5.4, 0, 6.4, 3, 6.4, 7), ('O', 7.9, 7.4, 1.6),
             ('C', 7.9, 9, 7, 10.2, 5.4, 10, 4.6, 9.2)],
    '2652': [('L', .3, 4, 2.7, 2.2, 5, 4, 7.3, 2.2, 9.7, 4), ('L', .3, 7.8, 2.7, 6, 5, 7.8, 7.3, 6, 9.7, 7.8)],
    '2653': [('A', -3.4, 5, 5.6, -50, 50), ('A', 13.4, 5, 5.6, 230, 130), ('L', 2.2, 5, 7.8, 5)],
    '26ce': [('A', 5, 4.2, 3.4, 180, 360), ('L', 1.6, 4.2, 1.6, 6.6), ('L', 8.4, 4.2, 8.4, 6.6),
             ('C', .2, 9.4, 3.2, 6.6, 6.8, 10.8, 9.8, 8.2)],
}


def zodiac(items):
    return lambda art: on_button(art, O, box_d(items, 9, 66, 64, 62))


DRAW = {
    '1f6d0': worship,
    '269b': atom,
    '1f549': om,
    '2721': star_of_david,
    '2638': dharma,
    '262f': yin_yang,
    '271d': latin_cross,
    '2626': orthodox_cross,
    '262a': star_crescent,
    '262e': peace,
    '1f54e': menorah,
    '1f52f': dotted_star,
    '1faaf': khanda,
}
DRAW.update({k: zodiac(v) for k, v in ZODIAC.items()})
