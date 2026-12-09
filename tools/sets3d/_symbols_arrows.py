"""SavEmojis Color 3D — symbols: arrows and audio-video keys (indigo keys with white raised glyphs, as the keys
of a remote control), and the teal keys of phones, light and signal."""

import math

from sets3d._symbols_base import *  # noqa: F401,F403

I = PAL['indigo']
T = PAL['teal']


def densify(pts, step=5):
    out = [pts[0]]
    for a, b in zip(pts, pts[1:]):
        n = max(1, int(math.hypot(b[0] - a[0], b[1] - a[1]) / step))
        out += [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(1, n + 1)]
    return out


def mirror(pts):
    return [(128 - x, y) for x, y in pts]


def flip(pts):
    return [(x, 124 - y) for x, y in pts]


# ---------------------------------------------------------------- arrows

def straight(angle, both=False):
    def draw(art):
        if angle % 90:
            p0, p1 = rot_pts([(64, 100), (64, 24)], angle)
        else:
            p0, p1 = rot_pts([(64, 98), (64, 26)], angle)
        return on_button(art, I, arrow_d(p0, p1, 17, 26, 28, both=both))
    return draw


def uturn(mirror_=False):
    """↩️ / ↪️: an arrow going right along the bottom, turning up and back, ending pointing left (or the mirror)."""
    def draw(art):
        pts = densify([(42, 92), (80, 92)]) + arc_pts(80, 69, 23, 90, -90, 10)[1:] + densify([(80, 46), (46, 46), (24, 46)])[1:]
        if mirror_:
            pts = mirror(pts)
        return on_button(art, I, curve_arrow_d(pts, 14, 21, 23))
    return draw


def curving(up=True):
    """⤴️ / ⤵️: an arrow going right that bends up (or down)."""
    def draw(art):
        pts = densify([(22, 90), (58, 90)]) + arc_pts(58, 60, 30, 90, 0, 10)[1:] + densify([(88, 60), (88, 24)])[1:]
        if not up:
            pts = flip(pts)
        return on_button(art, I, curve_arrow_d(pts, 14, 21, 23))
    return draw


def circular(cw=True):
    def draw(art):
        if cw:      # 🔃 clockwise vertical arrows: down on the right, up on the left
            arcs = [arc_pts(64, 62, 31, -60, 62, 5), arc_pts(64, 62, 31, 120, 242, 5)]
        else:       # 🔄 counterclockwise arrows: left along the top, right along the bottom
            arcs = [arc_pts(64, 62, 31, 330, 208, 5), arc_pts(64, 62, 31, 150, 28, 5)]
        return on_button(art, I, ''.join(curve_arrow_d(a, 12, 18, 20) for a in arcs))
    return draw


def word_arrow(word, kind):
    """🔙 🔚 🔛 🔜 🔝: the word over its arrow (TOP: the arrow up over the word)."""
    def draw(art):
        if kind == 'top':
            d = arrow_d((64, 58), (64, 18), 10, 17, 18) + text_d(word, 64, 84, 28, pen(28), 86)
            return on_button(art, I, d, fit=(86, 80))
        else:
            a = {'left': ((98, 84), (28, 84)), 'right': ((30, 84), (100, 84)), 'both': ((26, 84), (102, 84))}[kind]
            d = text_d(word, 64, 44, 30, pen(30), 90) + arrow_d(*a, 10, 17, 18, both=kind == 'both')
        return on_button(art, I, d, fit=(86, 80))
    return draw


# ---------------------------------------------------------------- audio-video

def tri(pts, rr=6):
    return rpoly_d(pts, rr)


def bar(x, y0, y1, w=14):
    return rrect_d(x - w / 2, y0, w, y1 - y0, min(5, w / 2.5))


def right_tri(x0, x1, cy, h):
    return [(x0, cy - h / 2), (x1, cy), (x0, cy + h / 2)]


def av(shapes, flip_x=False, flip_y=False, key=I, fit=(76, 72)):
    """shapes(): list of ('t', points) triangles and ('b', x, y0, y1, w) bars; mirrored with the shadow kept
    down-right."""
    def draw(art):
        d = ''
        for s in shapes():
            if s[0] == 't':
                pts = s[1]
                if flip_x:
                    pts = mirror(pts)
                if flip_y:
                    pts = flip(pts)
                d += tri(pts, s[2] if len(s) > 2 else 6)
            elif s[0] == 'b':
                _, x, y0, y1, w = s
                if flip_x:
                    x = 128 - x
                d += bar(x, y0, y1, w)
            else:
                d += s[1]
        return on_button(art, key, d, fit=fit)
    return draw


PLAY = lambda: [('t', right_tri(44, 94, 62, 58))]                                           # noqa: E731
FAST = lambda: [('t', right_tri(24, 64, 62, 48)), ('t', right_tri(60, 100, 62, 48))]          # noqa: E731
NEXT = lambda: [('t', right_tri(22, 54, 62, 42)), ('t', right_tri(51, 83, 62, 42)), ('b', 93, 41, 83, 11)]  # noqa: E731
PLAYPAUSE = lambda: [('t', right_tri(22, 60, 62, 48)), ('b', 76, 39, 85, 11), ('b', 95, 39, 85, 11)]       # noqa: E731
SMALL_UP = lambda: [('t', [(64, 40), (90, 82), (38, 82)], 5)]                               # noqa: E731
FAST_UP = lambda: [('t', [(64, 20), (95, 58), (33, 58)]), ('t', [(64, 58), (95, 96), (33, 96)])]  # noqa: E731
PAUSE = lambda: [('b', 49, 34, 90, 18), ('b', 79, 34, 90, 18)]                               # noqa: E731
STOP = lambda: [('d', rrect_d(36, 34, 56, 56, 9))]                                           # noqa: E731
RECORD = lambda: [('d', dot_d((64, 62), 29))]                                                # noqa: E731
EJECT = lambda: [('t', [(64, 24), (96, 64), (32, 64)]), ('d', rrect_d(34, 74, 60, 13, 6))]   # noqa: E731


def shuffle(art):
    a = cubic_pts((22, 40), (54, 40), (64, 84), (100, 84), 16)
    b = cubic_pts((22, 84), (54, 84), (64, 40), (100, 40), 16)
    return on_button(art, I, curve_arrow_d(a, 11, 16, 18) + curve_arrow_d(b, 11, 16, 18))


def repeat(single=False):
    def draw(art):
        top = densify([(30, 72), (30, 56)]) + arc_pts(45, 56, 15, 180, 270, 10)[1:] + densify([(45, 41), (98, 41)])[1:]
        bot = densify([(98, 52), (98, 68)]) + arc_pts(83, 68, 15, 0, 90, 10)[1:] + densify([(83, 83), (30, 83)])[1:]
        d = curve_arrow_d(top, 11, 16, 18) + curve_arrow_d(bot, 11, 16, 18)
        if single:
            d += text_d('1', 64, 62, 28, pen(28, .2))
        return on_button(art, I, d)
    return draw


# ---------------------------------------------------------------- phones, light, signal (teal keys)

def cinema(art):
    """🎦: a film camera: two reels on top, the body, the lens hood in front."""
    d = dot_d((42, 40), 13) + dot_d((70, 36), 16) + rrect_d(24, 54, 58, 38, 8)
    d += rpoly_d([(78, 73), (104, 56), (104, 90)], 5)
    d += hole_d((42, 40), 4.5) + hole_d((70, 36), 5.5)
    return on_button(art, T, d)


def sun_d(r0, r1, core, t):
    d = dot_d((64, 62), core)
    for i in range(8):
        a = i * 45
        d += capsule_d(polar(64, 62, r0, a), polar(64, 62, r1, a), t / 2)
    return d


def antenna(art):
    d = ''.join(rrect_d(x, 94 - h, 14, h, 4.5) for x, h in ((24, 20), (44, 36), (64, 52), (84, 70)))
    return on_button(art, T, d)


def wireless(art):
    d = strokes_d([('A', 64, 90, 20, 228, 312), ('A', 64, 90, 39, 230, 310), ('A', 64, 90, 58, 232, 308)], 11)
    return on_button(art, T, d + dot_d((64, 90), 8.5))


def phone_body(cx, cy, w, h, screen=True):
    d = rrect_d(cx - w / 2, cy - h / 2, w, h, 9)
    if screen:
        d += rrect_hole_d(cx - w / 2 + 5, cy - h / 2 + 9, w - 10, h - 22, 3) + hole_d((cx, cy + h / 2 - 6.5), 3)
    return d


def vibration(art):
    """📳: a phone buzzing, zigzags at its sides."""
    d = phone_body(64, 62, 38, 72)
    d += strokes_d([('L', 32, 38, 25, 47, 32, 56, 25, 65, 32, 74, 25, 83),
                    ('L', 96, 38, 103, 47, 96, 56, 103, 65, 96, 74, 103, 83)], 5.5)
    return on_button(art, T, d)


def phone_off(art):
    """📴: a phone, the power symbol on its dark screen."""
    d = phone_body(64, 62, 42, 78)

    def screen(art):
        power = strokes_d([('A', 64, 60, 11, 300, 600), ('L', 64, 45, 64, 58)], 4.6)
        return [rect(48, 32, 32, 52, 3, art.lin([(0, '#16584f'), (1, '#0e3f39')])),
                path(power, art.lin([(0, '#ffffff'), (1, '#c9f3ec')]))]
    return on_button(art, T, d, overlay=screen)


DRAW = {
    '2b06': straight(0),
    '2197': straight(45),
    '27a1': straight(90),
    '2198': straight(135),
    '2b07': straight(180),
    '2199': straight(225),
    '2b05': straight(270),
    '2196': straight(315),
    '2195': straight(0, True),
    '2194': straight(90, True),
    '21a9': uturn(),
    '21aa': uturn(True),
    '2934': curving(True),
    '2935': curving(False),
    '1f503': circular(True),
    '1f504': circular(False),
    '1f519': word_arrow('BACK', 'left'),
    '1f51a': word_arrow('END', 'left'),
    '1f51b': word_arrow('ON!', 'both'),
    '1f51c': word_arrow('SOON', 'right'),
    '1f51d': word_arrow('TOP', 'top'),
    '1f500': shuffle,
    '1f501': repeat(),
    '1f502': repeat(True),
    '25b6': av(PLAY, fit=(70, 72)),
    '23e9': av(FAST, fit=(90, 66)),
    '23ed': av(NEXT, fit=(90, 64)),
    '23ef': av(PLAYPAUSE, fit=(88, 68)),
    '25c0': av(PLAY, flip_x=True, fit=(70, 72)),
    '23ea': av(FAST, flip_x=True, fit=(90, 66)),
    '23ee': av(NEXT, flip_x=True, fit=(90, 64)),
    '1f53c': av(SMALL_UP, fit=(74, 60)),
    '23eb': av(FAST_UP, fit=(78, 88)),
    '1f53d': av(SMALL_UP, flip_y=True, fit=(74, 60)),
    '23ec': av(FAST_UP, flip_y=True, fit=(78, 88)),
    '23f8': av(PAUSE, fit=(68, 70)),
    '23f9': av(STOP, fit=(64, 64)),
    '23fa': av(RECORD, fit=(68, 68)),
    '23cf': av(EJECT, fit=(72, 72)),
    '1f3a6': cinema,
    '1f505': lambda art: on_button(art, T, sun_d(27, 32, 14, 7.5)),
    '1f506': lambda art: on_button(art, T, sun_d(27, 45, 17, 10)),
    '1f4f6': antenna,
    '1f6dc': wireless,
    '1f4f3': vibration,
    '1f4f4': phone_off,
}
