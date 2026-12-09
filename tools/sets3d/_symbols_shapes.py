"""SavEmojis Color 3D — symbols: geometric shapes (coloured balls and tiles, the black and white squares in four
sizes, diamonds, triangles, the radio button and the square buttons)."""

from sets3d._symbols_base import *  # noqa: F401,F403

# exact, clearly distinct colours of the balls and tiles (light, base, shade, side, side deep, ink, glass tint)
COL = {
    'red': PAL['red'],
    'orange': pal('#ffb24d', '#ff8616', '#ec680a', '#d65d08', '#963f04', '#7c3404', '#ffd08a'),
    'yellow': pal('#ffea70', '#ffcf1f', '#f5ad0c', '#e09a0a', '#a86d04', '#8a5804', '#fff3a8'),
    'green': PAL['green'],
    'blue': PAL['blue'],
    'purple': PAL['purple'],
    'brown': PAL['brown'],
    'black': PAL['black'],
    'white': PAL['white'],
}


def colour_ball(key):
    def draw(art):
        m = COL[key]
        out = ball(art, 64, 63, 56, m, hl=.65 if key != 'white' else .3)
        if key == 'white':
            # a white ball needs its shade to read on white
            out.insert(1, circle(64, 63, 56, art.rad([(0, '#ffffff', 0), (.7, '#ffffff', 0), (.92, '#aab3c6', .35),
                                                      (1, '#8a94aa', .55)], .42, .38, .62)))
        return out
    return draw


def tile(key, size=110):
    def draw(art):
        x = 64 - size / 2
        y = 62 - size * 108 / 110 / 2
        r = max(7, size * .236)
        side = 5 * max(.8, size / 110)
        m = COL[key]
        if key == 'white' and size < 70:     # the small white keys: a cooler grey so they read on white
            m = pal('#fbfcfe', '#dfe4ec', '#b3bccc', '#8a95ac', '#58637d', '#4f5a72', '#ffffff')
        out = button(art, m, x, y, size, size * 108 / 110, r, side)
        if key == 'white':      # a white key needs its shade and a soft grey rim to read on white
            e = 1.2
            out.insert(1, rect(x - e, y - e, size + 2 * e, size * 108 / 110 + 2 * e, r + e, '#aab3c5'))
            out.insert(2, rect(x, y, size, size * 108 / 110, r, art.rad([(0, '#ffffff', 0), (.6, '#ffffff', 0),
                                                                           (1, '#6e7891', .58)], .42, .38, .72)))
        return out
    return draw


def diamond_pts(k=1.0, cx=64, cy=61):
    return [(cx, cy - 58 * k), (cx + 58 * k, cy), (cx, cy + 58 * k), (cx - 58 * k, cy)]


def diamond(key, k=1.0):
    def draw(art):
        pts = diamond_pts(k)
        rr = 14 * k
        return plate(art, COL[key], rpoly_d(pts, rr), rpoly_pts(pts, rr), side=5 * max(.6, k))
    return draw


def triangle(up=True):
    def draw(art):
        pts = [(64, 10), (121, 110), (7, 110)] if up else [(7, 14), (121, 14), (64, 114)]
        return plate(art, COL['red'], rpoly_d(pts, 13), rpoly_pts(pts, 13), side=5)
    return draw


def diamond_dot(art):
    """💠: a blue diamond with a four-petalled flower and a round bead in the middle."""
    pts = diamond_pts(1)
    out = plate(art, COL['blue'], rpoly_d(pts, 14), rpoly_pts(pts, 14))
    petal = 'M64 22Q70 55 103 61Q70 67 64 100Q58 67 25 61Q58 55 64 22Z'
    out += emboss(art, petal, COL['blue'], color='#b5dcff', dx=1.5, dy=3, op=.4)
    out += ball(art, 64, 61, 10, pal('#ffffff', '#eef6ff', '#bcd6f2', '#9dbbe0', '#7090c0', '#000000', '#ffffff'), hl=.4)
    return out


def radio(art):
    """🔘: a round white key with a sunken ring and a dark glossy bead in the middle (a selected radio button)."""
    out = disc_button(art, 'white', hl=.4, dots=0)
    out.insert(1, circle(64, 61, 56, art.rad([(0, '#ffffff', 0), (.75, '#ffffff', 0), (.94, '#9aa4ba', .3), (1, '#7f8aa2', .5)],
                                              .42, .38, .62)))
    out += [path(ring_d((64, 61), 31, 6.5), art.lin([(0, '#3d465c'), (1, '#5d6782')]))]
    out += ball(art, 64, 61, 17, 'slate', hl=.6)
    return out


def square_button(white=True):
    def draw(art):
        key = 'white' if white else 'black'
        out = button(art, key, hl=.4 if white else .6)
        if white:
            out.insert(2, rect(9, 8, 110, 108, 26, art.rad([(0, '#ffffff', 0), (.78, '#ffffff', 0), (1, '#8f99b0', .35)],
                                                         .45, .4, .7)))
        frame = rrect_d(32, 30, 64, 64, 9) + rrect_hole_d(42, 40, 44, 44, 3)
        if white:
            out += emboss(art, frame, key, color='#3a4050', dx=1.5, dy=3, op=.35)
        else:
            out += emboss(art, frame, key)
        return out
    return draw


DRAW = {
    '1f534': colour_ball('red'),
    '1f7e0': colour_ball('orange'),
    '1f7e1': colour_ball('yellow'),
    '1f7e2': colour_ball('green'),
    '1f535': colour_ball('blue'),
    '1f7e3': colour_ball('purple'),
    '1f7e4': colour_ball('brown'),
    '26ab': colour_ball('black'),
    '26aa': colour_ball('white'),
    '1f7e5': tile('red'),
    '1f7e7': tile('orange'),
    '1f7e8': tile('yellow'),
    '1f7e9': tile('green'),
    '1f7e6': tile('blue'),
    '1f7ea': tile('purple'),
    '1f7eb': tile('brown'),
    '2b1b': tile('black'),
    '2b1c': tile('white'),
    '25fc': tile('black', 86),
    '25fb': tile('white', 86),
    '25fe': tile('black', 62),
    '25fd': tile('white', 62),
    '25aa': tile('black', 40),
    '25ab': tile('white', 40),
    '1f536': diamond('orange'),
    '1f537': diamond('blue'),
    '1f538': diamond('orange', .6),
    '1f539': diamond('blue', .6),
    '1f53a': triangle(True),
    '1f53b': triangle(False),
    '1f4a0': diamond_dot,
    '1f518': radio,
    '1f533': square_button(True),
    '1f532': square_button(False),
}
