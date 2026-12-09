"""SavEmojis Color 3D (style B) — objects: locks and keys (🔒 🔓 🔏 🔐 🔑 🗝️) and the net with handle (🪍).

The padlock is a thick brass body with a polished steel shackle; 🔐 adds a key, 🔏 a fountain pen."""

from sets3d._objects_k import *  # noqa: F401,F403
from sets3d._objects_office import fountain_pen

LOCK_GOLD = dict(hi='#fff8d0', light='#ffe27a', base='#f6b928', shade='#d8900e', deep='#a06206', bounce='#e0a030')


def padlock(art, open_=False, x=64, y=0, s=1.0):
    out = []
    # the shackle: a steel U (when open it is lifted and turned out on the right)
    if open_:
        sh = [(x - 22 * s, y + 66 * s), (x - 22 * s, y + 24 * s), (x - 17 * s, y + 6 * s), (x + 1 * s, y - 2 * s), (x + 19 * s, y + 6 * s),
              (x + 24 * s, y + 22 * s), (x + 24 * s, y + 32 * s)]
    else:
        sh = [(x - 22 * s, y + 66 * s), (x - 22 * s, y + 40 * s), (x - 18 * s, y + 24 * s), (x, y + 16 * s), (x + 18 * s, y + 24 * s),
              (x + 22 * s, y + 40 * s), (x + 22 * s, y + 66 * s)]
    out += pipe(art, sh, 13 * s, CHROME, hi=.6, lo=.45)
    body = rrect_pts(x - 38 * s, y + 52 * s, 76 * s, 62 * s, 12 * s)
    out += slab(art, body, (2 * s, 5 * s), LOCK_GOLD, face=lg(art, [(0, '#ffe27a'), (.5, '#f6b928'), (1, '#d8900e')], (x - 38 * s, y + 52 * s), (x + 38 * s, y + 114 * s)),
                hl=.45, dots=1)
    out.append(rect(x - 36 * s, y + 55 * s, 72 * s, 3 * s, 1.5 * s, WHITE, .4))
    # the keyhole: a round top and a slot, sunk into the brass
    kh = [(x - 5 * s, y + 78 * s), (x + 5 * s, y + 78 * s), (x + 4 * s, y + 98 * s), (x - 4 * s, y + 98 * s)]
    out.append(circle(x, y + 76 * s, 8 * s, '#7a4a06', .45))
    out.append(circle(x, y + 75 * s, 7 * s, '#3a2204'))
    out.append(path(poly_d(kh), '#3a2204'))
    return out


def locked(art):
    return [shadow(art, 66, 116, 42, 5, .25)] + padlock(art, False, 64, 2)


def unlocked(art):
    return [shadow(art, 66, 116, 42, 5, .25)] + padlock(art, True, 64, 10, .92)


def key_parts(art, m=None):
    """A modern key, standing (bow at the top, blade down), around x=0."""
    m = m or LOCK_GOLD
    sm = soft(m)
    g = []
    blade = [(-6, -18), (6, -18), (6, 58), (0, 66), (-6, 60), (-6, 57), (-18, 53), (-18, 45), (-6, 41), (-6, 36), (-18, 31), (-18, 22), (-6, 18),
             (-6, 12)]
    g.append(path(poly_d([(px + 1.5, py + 1.5) for px, py in blade]), sm['deep'], .5))
    g.append(path(poly_d(blade), lg(art, [(0, sm['light']), (.5, sm['base']), (1, sm['shade'])], (-18, 0), (6, 0))))
    g.append(rect(-1.4, -14, 2.8, 66, 1.4, sm['deep'], .45))
    g.append(path(ring_d(0, -34, 22, 8), lg(art, [(0, sm['hi']), (.4, sm['light']), (1, sm['deep'])], (-22, -56), (22, -12))))
    g.append(path(band_d(0, -34, 18, 3, 190, 260), WHITE, .5))
    g.append(rect(-9, -16, 18, 6, 2, lg(art, [(0, sm['light']), (1, sm['shade'])], (0, -16), (0, -10))))
    return g


def key(art):
    return [shadow(art, 64, 116, 36, 4, .2), group(key_parts(art), 'translate(66 62) rotate(-45) scale(1.15)')]


def locked_with_key(art):
    out = [shadow(art, 60, 116, 42, 5, .25)] + padlock(art, False, 54, 8, .9)
    out.append(group(key_parts(art, M('#c9ced6', '#ffffff')), 'translate(98 74) rotate(-35) scale(.72)'))
    return out


def locked_with_pen(art):
    out = [shadow(art, 60, 116, 42, 5, .25)] + padlock(art, False, 54, 8, .9)
    pen_ = fountain_pen(art)[1:]
    out.append(group(pen_, 'translate(62 54) scale(.62)'))
    return out


def old_key(art):
    bronze = M('#b8803a', '#f6d8a0')
    sm = soft(bronze)
    g = []
    # the trefoil bow, the long round shank, the bit with its wards
    for a in (-90, 30, 150):
        cx, cy = polar(0, -40, 12, a)
        g.append(path(ring_d(cx, cy, 11, 5), lg(art, [(0, sm['hi']), (.4, sm['light']), (1, sm['deep'])], (cx - 11, cy - 11), (cx + 11, cy + 11))))
    g.append(circle(0, -40, 7, art.ball(bronze)))
    g.append(path(capsule_d((0, -28), (0, 58), 5), lg(art, [(0, sm['light']), (.3, sm['hi']), (.6, sm['base']), (1, sm['deep'])], (-5, 0), (5, 0))))
    g.append(rect(-7, -26, 14, 6, 3, lg(art, [(0, sm['light']), (1, sm['shade'])], (-7, 0), (7, 0))))
    bit = [(4, 38), (22, 38), (22, 44), (16, 44), (16, 50), (22, 50), (22, 58), (4, 58)]
    g.append(path(poly_d(bit), lg(art, [(0, sm['light']), (1, sm['shade'])], (4, 38), (22, 58))))
    return [shadow(art, 64, 116, 36, 4, .2), group(g, 'translate(64 62) rotate(-45) scale(1.1)')]


def net(art):
    out = [shadow(art, 60, 116, 44, 4, .2)]
    # a fishing net: the wooden handle, the steel hoop and the mesh bag hanging in it
    out.append(path(capsule_d((70, 70), (114, 116), 5, 6), side_gradient(art, WOOD, (70, 70), (114, 116), 6)))
    c, rx, ry = (44, 42), 32, 30
    bag = [(14, 44), (24, 66), (44, 80), (64, 72), (74, 46)]
    out.append(path(smooth_d([(13, 42), (20, 70), (40, 88), (60, 84), (76, 46), (60, 70), (40, 74), (24, 62)], k=.7), '#ffffff', .25))
    for k in range(-3, 4):
        x0 = c[0] + k * 8
        out.append(path(poly_d(strip_pts(smooth_pts([(x0, c[1] - 26 + abs(k) * 3), (x0 + k * 1.2, c[1] + 10), (x0 * .8 + 44 * .2, 82 - abs(k) * 2)], 4, closed=False), 1.4)), '#f0e6d6', .9))
    for k in range(-3, 4):
        y0 = c[1] + k * 8
        half = math.sqrt(max(0, 1 - (k * 8 / ry) ** 2)) * rx
        out.append(path(poly_d(strip_pts([(c[0] - half, y0), (c[0], y0 + 3), (c[0] + half, y0)], 1.4)), '#f0e6d6', .9))
    out += ring_pipe(art, c[0], c[1], rx, ry, 5, M('#ff8a2a'))
    out.append(path(capsule_d((66, 64), (76, 74), 5.5), side_gradient(art, CHROME, (66, 64), (76, 74), 5.5)))
    return out


DRAW = {
    '1f512': locked, '1f513': unlocked, '1f50f': fitted(locked_with_pen, 'translate(64 64) scale(.95) translate(-70 -64)'), '1f510': locked_with_key, '1f511': key,
    '1f5dd': old_key, '1fa8d': net,
}
