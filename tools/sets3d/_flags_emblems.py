"""SavEmojis Color 3D (style B) — flags: emblems redrawn cleaner and closer to the real ones than in the flat set.

All in the local coordinates of the 108 x 76 field (or the 76 x 76 field of the square flags), as plain elements for
`Cloth.flag`. Simplified to what reads at 20-64 px, in the real colours.
"""

import math

from kit3d import rect, circle, ellipse, path, poly_d
from sets import _flags_kit as K


def mirror(half, cx=0.0):
    """A symmetric outline from its right half (listed top to bottom, x >= 0, relative to the axis)."""
    return [(cx + x, y) for x, y in half] + [(cx - x, y) for x, y in reversed(half) if x > 0]


def P(pts, c, dx=0.0, dy=0.0, s=1.0):
    return path(poly_d([(dx + x * s, dy + y * s) for x, y in pts]), c)


# ---------------------------------------------------------------- 🇦🇱 the double-headed eagle

EAGLE2 = [(0, -12.6), (1.8, -15), (3.6, -19.6), (5.6, -24.2), (8.4, -27), (12, -27.6), (14.6, -26.2),
          (19.4, -25.6), (15.6, -23.4), (12.6, -22.6), (10.2, -20.6), (8.8, -17), (8.6, -13.4),   # neck, head, beak
          (11.6, -16.6), (14.6, -21.4), (18, -26.4), (21.6, -30.4),                                # the wing rising
          (22.6, -24.2), (26.8, -27.6), (26.6, -20.8), (31, -22.8), (29.4, -15.6), (33.4, -16),     # bold feathers
          (30.2, -9.6), (33, -8), (28.4, -3.6), (29, -.6), (22, .6),
          (15, 1.4), (11, 2.6), (11.6, 5.6), (15.8, 7.2), (17.2, 10.8), (13.8, 10), (13, 12.6), (10.6, 9.8),  # talons
          (8.2, 10), (7.6, 12.8), (11.2, 19.8), (8, 19), (8.6, 24.2), (5, 22), (4.2, 27), (1.8, 24.2), (0, 27)]  # tail


def eagle_al(cx=54, cy=37, s=1.05, c='#1b1b1f'):
    return [P(mirror(EAGLE2), c, cx, cy, s)]


# ---------------------------------------------------------------- 🇲🇽 the eagle on the cactus, in the wreath

def mexico_arms(cx=54, cy=38):
    out = []
    oak, laurel = '#2e6e2a', '#4a9a3a'
    # the wreath: oak on the left, laurel on the right, a bottom half ring of leaves
    for side, c in ((-1, oak), (1, laurel)):
        for k in range(6):
            a = math.radians(90 + side * (20 + 26 * k))
            px, py = cx + 14 * math.cos(a), cy + 1 + 12 * math.sin(a)
            rot = math.degrees(a) + 90 * side + 25 * side
            out.append(ellipse(px, py, 3.4, 1.7, c, rot=rot))
    out.append(ellipse(cx, cy + 13, 4, 1.6, '#ce1126'))                 # the ribbon
    # the lake and the rock, the nopal cactus with its red fruits
    out.append(ellipse(cx, cy + 10.5, 6.5, 1.8, '#3a8fc4'))
    out += [ellipse(cx, cy + 7.5, 3.6, 2.8, '#3d9a46'), ellipse(cx - 3.6, cy + 4.2, 2.4, 3, '#3d9a46', rot=-25),
            ellipse(cx + 3.6, cy + 4.2, 2.4, 3, '#3d9a46', rot=25), circle(cx - 5.4, cy + 2, 1, '#d6202b'),
            circle(cx + 5.6, cy + 2.2, 1, '#d6202b')]
    brown, dark = '#8a5222', '#5e3414'
    # the eagle, side view facing left, wings raised, standing on the cactus with the snake in its beak
    wing_back = [(1, -4), (4, -11), (8, -16.5), (11.5, -18.5), (10.5, -14.5), (13, -14.8), (10.6, -10.6), (12.6, -10),
                 (8.4, -5.6), (9.6, -4.4), (5, -1)]
    wing_front = [(-1.5, -4.5), (-4.5, -11), (-6, -16), (-3.4, -13.6), (-3.2, -17.4), (-.8, -12.6), (.2, -15.4),
                  (1.4, -9), (2, -3)]
    body = [(-4.8, -8.6), (-2.6, -10), (0, -8.4), (2.6, -4.6), (4.6, -.6), (7.8, 3.6), (4.4, 2.6), (2.6, 3.4),
            (-.6, 2.2), (-3, -1.4), (-4, -5)]
    out += [P(wing_back, dark, cx, cy), P(body, brown, cx, cy), P(wing_front, brown, cx, cy),
            circle(cx - 4.4, cy - 9.4, 2.4, brown),
            P([(-6, -10.6), (-9.4, -9.2), (-6.2, -8.4)], '#f0b020', cx, cy),
            # the legs on the cactus
            rect(cx - 1.6, cy + 2, 1.2, 3, .5, '#f0b020'), rect(cx + 1, cy + 2.2, 1.2, 3, .5, '#f0b020')]
    snake = [(-9, -9), (-10.4, -6.6), (-9, -4.6), (-10.8, -2.4), (-9.4, -.6)]
    for (x0, y0), (x1, y1) in zip(snake, snake[1:]):
        out += K.seg(cx + x0, cy + y0, cx + x1, cy + y1, 1.2, '#3a8a2e', .5)
    return out


# ---------------------------------------------------------------- 🇻🇦 the keys and the tiara (square field 76 x 76)

def key(x0, y0, x1, y1, c, dark, bit_side):
    """A key from its bow (x0, y0) to its bit (x1, y1); the bit sticks out on bit_side (+1 / -1)."""
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    nx, ny = -uy * bit_side, ux * bit_side
    out = K.seg(x0 + ux * 4, y0 + uy * 4, x1, y1, 2.8, c)
    out += K.ring(x0, y0, 4.6, 2.3, c)
    # the bit: a block beside the end of the shaft, with a notch
    bx, by = x1 - ux * 2.2, y1 - uy * 2.2
    blk = [(bx + ux * 2.2, by + uy * 2.2), (bx + ux * 2.2 + nx * 5, by + uy * 2.2 + ny * 5),
           (bx - ux * 4.5 + nx * 5, by - uy * 4.5 + ny * 5), (bx - ux * 4.5, by - uy * 4.5)]
    out.append(path(poly_d(blk), c))
    out.append(path(poly_d([(bx - ux * 1.6 + nx * 2.4, by - uy * 1.6 + ny * 2.4), (bx - ux * 1.6 + nx * 5.2, by - uy * 1.6 + ny * 5.2),
                            (bx - ux * 2.8 + nx * 5.2, by - uy * 2.8 + ny * 5.2), (bx - ux * 2.8 + nx * 2.4, by - uy * 2.8 + ny * 2.4)]), '#ffffff'))
    return out


def vatican_arms(cx=57, cy=44):
    gold, silver = '#e9b21c', '#a8b0bc'
    out = []
    # the red cord tying the bows
    out += K.arc(cx, cy + 15, 6.5, 1.4, 20, 160, '#c8102e')
    # silver key: bow bottom right, bit top left; gold key over it: bow bottom left, bit top right
    out += key(cx + 10, cy + 15, cx - 9, cy - 6, silver, None, -1)
    out += key(cx - 10, cy + 15, cx + 9, cy - 6, gold, None, 1)
    # the tiara: three gold crowns on a white-silver beehive, a small cross on top, red lappets
    tx, ty = cx, cy - 22
    out += [rect(tx - 4.6, ty + 4, 2.2, 8, 1, '#c8102e'), rect(tx + 2.4, ty + 4, 2.2, 8, 1, '#c8102e')]
    hive = [(0, -8), (3.4, -7), (5.4, -4), (6.4, 0), (7, 4), (7.4, 7), (0, 7.6)]
    out.append(P(mirror(hive), '#cdd2da', tx, ty))
    for y, w in ((-4.6, 5.6), (-.6, 6.8), (3.6, 7.4)):
        out.append(rect(tx - w, ty + y, 2 * w, 2.2, 1, gold))
    out += [circle(tx, ty - 9.2, 1.8, gold), rect(tx - .6, ty - 14, 1.2, 4.6, .4, gold), rect(tx - 2, ty - 12.6, 4, 1.2, .4, gold)]
    return out


# ---------------------------------------------------------------- 🇬🇹 the quetzal on the scroll, rifles, swords and laurel

def guatemala_arms(cx=54, cy=38):
    out = []
    green = '#3d8c3a'
    for side in (-1, 1):
        for k in range(7):
            a = math.radians(90 + side * (24 + 22 * k))
            px, py = cx + 13 * math.cos(a), cy + 13 * math.sin(a)
            out.append(ellipse(px, py, 3, 1.4, green, rot=math.degrees(a) + 90 * side + 30 * side))
    # crossed rifles (grey) and swords (gold)
    out += K.seg(cx - 10, cy + 9, cx + 10, cy - 9, 1.6, '#8a929e') + K.seg(cx + 10, cy + 9, cx - 10, cy - 9, 1.6, '#8a929e')
    out += K.seg(cx - 8, cy + 10, cx + 7, cy - 6, 1.1, '#d9a520') + K.seg(cx + 8, cy + 10, cx - 7, cy - 6, 1.1, '#d9a520')
    # the scroll and the quetzal on it (green with a red breast, the long tail down the left)
    out += [rect(cx - 6.5, cy - 3, 13, 7.5, 1.5, '#f2e6c0'), rect(cx - 7.5, cy - 3.6, 2.4, 8.7, 1.2, '#e0cf9a'),
            rect(cx + 5.1, cy - 3.6, 2.4, 8.7, 1.2, '#e0cf9a')]
    out += [ellipse(cx + 1, cy - 6.5, 3.4, 4.6, '#2e9e4f', rot=-20), circle(cx + 2.4, cy - 11, 2.4, '#2e9e4f'),
            ellipse(cx + 2, cy - 5, 1.8, 2.6, '#d6202b', rot=-20),
            P([(cx + 4.4, cy - 11.4), (cx + 6.4, cy - 10.6), (cx + 4.4, cy - 10)], '#f0b020'),
            P([(cx - 1.6, cy - 4), (cx - 5, cy + 4), (cx - 9, cy + 11), (cx - 6, cy + 3), (cx - 3, cy - 5.6)], '#2e9e4f')]
    return out


# ---------------------------------------------------------------- 🇦🇴 half a cog wheel, the machete and the star

def angola_arms(cx=54, cy=38, c='#ffcb00'):
    out = K.arc(cx, cy, 12, 4.6, -70, 160, c)
    for k in range(7):
        a = math.radians(-60 + 34 * k)
        px, py = cx + 15.2 * math.cos(a), cy + 15.2 * math.sin(a)
        out.append(rect(px - 2, py - 2, 4, 4, .6, c, rot=(math.degrees(a), px, py)))
    # the machete: handle at the bottom left, the broad blade up to the right, its tip curving back
    out.append(rect(cx - 17, cy + 10.5, 9, 3.6, 1.6, c, rot=(-38, cx - 12.5, cy + 12.3)))
    blade = [(-8.4, 8.6), (6, -3.6), (13, -10.6), (16.6, -15.4), (16.4, -11), (12.6, -5.4), (-5.4, 11.6)]
    out.append(P(blade, c, cx, cy))
    out += K.star(cx - 4.5, cy - 7, 5, c)
    return out


# ---------------------------------------------------------------- 🇪🇸 the coat of arms between the pillars

def spain_arms(cx=36, cy=39):
    gold, red, silver = '#e8b81e', '#c8102e', '#d4d8de'
    out = []
    # the pillars of Hercules with their crowns and the red ribbon
    for side in (-1, 1):
        x = cx + side * 12.5
        out += [rect(x - 1.7, cy - 7, 3.4, 18, .6, silver), rect(x - 2.4, cy + 10, 4.8, 2, .6, gold),
                rect(x - 2.4, cy - 8.6, 4.8, 2, .6, gold), rect(x - 2.2, cy - 11.4, 4.4, 2.4, .8, gold),
                rect(x - 3.2, cy + 1, 6.4, 2.6, 1, red, rot=(side * -18, x, cy + 2.3))]
    w, h, sy = 14, 18, cy + 1.5
    t = sy - h / 2
    out += K.shield(cx, sy, w + 2, h + 2, '#b8860b')
    out += K.inshield(cx, sy, w, h, [
        (K.rect_pts(cx - w / 2 - 1, t - 1, w / 2 + 1, h / 2 + 1), red),            # Castile
        (K.rect_pts(cx, t - 1, w / 2 + 1, h / 2 + 1), '#f4f2ee'),                  # León
        (K.rect_pts(cx - w / 2 - 1, t + h / 2, w / 2 + 1, h), gold),               # Aragon
        (K.rect_pts(cx, t + h / 2, w / 2 + 1, h), red)]                            # Navarre
        + [(K.rect_pts(cx - w / 2 + .9 + 1.8 * k, t + h / 2, .9, h), red) for k in range(4)])
    out += [rect(cx - 5.2, t + 3, 3.6, 3.6, .3, gold), rect(cx - 5.6, t + 2, 1, 1.4, 0, gold), rect(cx - 3.9, t + 2, 1, 1.4, 0, gold),
            rect(cx - 2.2, t + 2, 1, 1.4, 0, gold),
            ellipse(cx + 3.6, t + 4.6, 1.8, 2.4, '#8e2a77'),
            circle(cx + 3.6, t + 12.4, 1.8, gold), circle(cx + 3.6, t + 12.4, .9, red),
            ellipse(cx, t + 9, 2.2, 2.6, '#1f3a93'), circle(cx, t + 9, .9, gold)]
    # the royal crown
    crown = [(-7.4, 0), (-8, -3.6), (-5, -2.4), (-3.4, -5.6), (0, -6.6), (3.4, -5.6), (5, -2.4), (8, -3.6), (7.4, 0)]
    out += [P(crown, '#b8860b', cx, t - 1), P([(x * .8, y * .8) for x, y in crown], red, cx, t - 1.6),
            rect(cx - 7.6, t - 2.6, 15.2, 2.4, .8, '#b8860b'), circle(cx, t - 8.2, 1.4, '#b8860b')]
    return out


# ---------------------------------------------------------------- 🇧🇹 the white thunder dragon along the diagonal

def bhutan_dragon(c='#f7f6f2', jewel='#e8572a'):
    def spine(t):
        return 12 + 72 * t, 63 - 46 * t + 4.5 * math.sin(t * math.pi * 3)

    def width(t):
        return 3 + 10.5 * math.sin(min(1, t * 1.25) * math.pi * .5) - 3 * max(0, t - .8) / .2

    left, right = [], []
    n = 30
    for i in range(n + 1):
        t = i / n
        (x, y), (x2, y2) = spine(t), spine(min(1, t + .01) if t < 1 else t)
        if t >= 1:
            x0, y0 = spine(.99)
            dx, dy = x - x0, y - y0
        else:
            dx, dy = x2 - x, y2 - y
        L = math.hypot(dx, dy) or 1
        w = width(t) / 2
        left.append((x - dy / L * w, y + dx / L * w))
        right.append((x + dy / L * w, y - dx / L * w))
    out = [path(poly_d(left + right[::-1]), c)]
    # four legs reaching forward, each holding a jewel
    for t, lx, ly in ((.22, -2, 9), (.42, 5, 8), (.6, 6, 7.5), (.8, 7, 6)):
        x, y = spine(t)
        out += K.seg(x, y, x + lx, y + ly, 3.6, c, 1)
        out += [circle(x + lx * 1.15, y + ly * 1.15, 2.6, c), circle(x + lx * 1.15, y + ly * 1.15, 1.2, jewel)]
    # the spines along the back (small flames on the upper side)
    for t in (.3, .45, .6, .72):
        x, y = spine(t)
        out.append(P([(x - 3.4, y - 4), (x - 1, y - 10.5), (x + 2.4, y - 4.6)], c))
    # the head looking right, jaws open, the mane flowing back
    hx, hy = spine(1)
    head = [(-4, -5), (0, -7.4), (5, -7), (11, -6.4), (8.6, -3.6), (12.4, -2), (8, -.4), (11.6, 2.4), (5, 2.6),
            (0, 4.2), (-4, 3)]
    mane = [(-3, -5.6), (-7.6, -9.6), (-6.4, -5), (-11, -6.2), (-6.2, -1.4), (-3, -1)]
    out += [P(head, c, hx, hy, 1.2), P(mane, c, hx, hy, 1.2), circle(hx + 4.8, hy - 4.8, 1.2, jewel)]
    return out


# ---------------------------------------------------------------- 🇸🇦 the shahada (stylised script) and the sword

def _stroke(x0, y0, x1, y1, w0, w1, c):
    """A tapered pen stroke from (x0, y0) (width w0) to (x1, y1) (width w1), rounded ends."""
    L = math.hypot(x1 - x0, y1 - y0) or 1
    nx, ny = -(y1 - y0) / L, (x1 - x0) / L
    pts = [(x0 + nx * w0 / 2, y0 + ny * w0 / 2), (x1 + nx * w1 / 2, y1 + ny * w1 / 2),
           (x1 - nx * w1 / 2, y1 - ny * w1 / 2), (x0 - nx * w0 / 2, y0 - ny * w0 / 2)]
    return [path(poly_d(pts), c), circle(x0, y0, w0 / 2, c), circle(x1, y1, w1 / 2, c)]


def _curve(pts, w0, w1, c, n=16):
    """A pen stroke along a smooth curve (quadratic Béziers through the points), width w0 -> w1."""
    from kit3d import smooth_pts
    line = smooth_pts(pts, per=max(2, n // max(1, len(pts) - 1)), closed=False)
    left, right = [], []
    m = len(line)
    for i, (x, y) in enumerate(line):
        a, b = line[max(i - 1, 0)], line[min(i + 1, m - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        w = (w0 + (w1 - w0) * i / (m - 1)) / 2
        left.append((x - dy / L * w, y + dx / L * w))
        right.append((x + dy / L * w, y - dx / L * w))
    return [path(poly_d(left + right[::-1]), c), circle(*line[0], w0 / 2, c), circle(*line[-1], max(.3, w1 / 2), c)]


def saudi_arms(c='#ffffff'):
    """Not real lettering: a Thuluth-like line (tall leaning alifs and lams on a flowing baseline, loops, a long
    sweeping tail, a few diamond dots) 24/48 of the width long, over the curved sword pointing left (hilt right)."""
    out = []
    # the baseline, flowing right to left with small dips
    out += _curve([(80.5, 33), (74, 32.2), (68, 33.6), (62, 32), (56, 33.4), (49, 31.8), (42, 33.2), (35, 32.4), (28.5, 33)],
                  2.6, 1.8, c)
    # tall letters (alif, lam), leaning slightly, of different heights
    for x, top in ((79.5, 17.5), (76, 19.5), (71.6, 17), (67.8, 21), (59.6, 17.5), (56.6, 19), (47.4, 18), (44, 21.5),
                   (37.6, 18.5), (33.2, 20)):
        out += _stroke(x, 32.6, x - 1.6, top, 2.5, 1.2, c)
    # lam hooks and short teeth
    out += _curve([(71.6, 32.6), (73.6, 35.2), (76.4, 34.6)], 1.8, 1, c)
    for x in (63.6, 52.4, 40.6):
        out += _stroke(x, 32.6, x - .6, 27.6, 2.2, 1.6, c)
    # loops (ha, mim)
    out += [ellipse(64, 28.4, 2.6, 2.2, c), ellipse(64, 28.4, 1.1, .9, '#006c35'),
            ellipse(30.8, 34.8, 2.4, 2, c), ellipse(30.8, 34.8, 1, .8, '#006c35')]
    # the long sweeping tail under the line
    out += _curve([(55, 33), (52, 37.4), (45, 39), (37, 38.4), (30.5, 36.8)], 2.4, .8, c)
    # diamond dots
    for x, y in ((62, 23.5), (51, 24), (41.5, 25.5), (30, 26.5)):
        out.append(path(poly_d([(x, y - 1.3), (x + 1.1, y), (x, y + 1.3), (x - 1.1, y)]), c))
    # the sword: blade curving up at the tip on the left, the guard, the grip, the pommel, the dot by the handle
    blade = [(32.6, 46.4), (36.4, 49.2), (42, 50.4), (68.6, 50.2), (68.6, 53.6), (42, 53.6), (35.8, 52.6), (32.2, 49.6)]
    out += [path(poly_d(blade), c), rect(68.4, 47.4, 2.4, 9, 1.2, c), rect(70.4, 50.7, 6.4, 2.4, 1, c),
            circle(77.4, 51.9, 1.7, c), circle(81, 51.9, 1, c)]
    return out


# ---------------------------------------------------------------- bolder emblems (review round: readable at 20 px)

def _wreath(cx, cy, r, t, c_left, c_right, a0=22, a1=158, leaves=5, leaf=(3.6, 1.9)):
    """A thick U-shaped wreath round the bottom: two bands (left, right) with leaf bumps on the outside."""
    out = K.arc(cx, cy, r, t, 90, 90 + (a1 - 90), c_left) + K.arc(cx, cy, r, t, a0, 90, c_right)
    for side, c in ((1, c_left), (-1, c_right)):
        for k in range(leaves):
            a = 90 + side * (14 + (a1 - 90 - 14) * k / (leaves - 1))
            px, py = cx + (r + t * .55) * math.cos(math.radians(a)), cy + (r + t * .55) * math.sin(math.radians(a))
            out.append(ellipse(px, py, leaf[0], leaf[1], c, rot=a + 90 + side * 35))
    return out


def mexico_bold(cx=54, cy=38):
    """The eagle on the nopal in the wreath, bigger and with fewer, bolder parts."""
    out = _wreath(cx, cy + 1, 14.5, 3.4, '#2f6f2b', '#4a9a3a', a0=-8, a1=188, leaves=5)
    out.append(ellipse(cx, cy + 15.6, 4.6, 2, '#ce1126'))
    out += [ellipse(cx, cy + 11.6, 8, 2.2, '#3a8fc4'),
            ellipse(cx, cy + 8.4, 4.8, 3.6, '#3d9a46'), ellipse(cx - 4.8, cy + 4.4, 3.2, 4, '#3d9a46', rot=-25),
            ellipse(cx + 4.8, cy + 4.4, 3.2, 4, '#3d9a46', rot=25), circle(cx - 7, cy + 1.6, 1.3, '#d6202b'),
            circle(cx + 7.2, cy + 1.8, 1.3, '#d6202b')]
    brown, dark = '#86501f', '#55300f'
    s, ox, oy = 1.42, cx, cy + 1.5
    wing_back = [(1, -4), (4, -11), (8, -16.5), (11.5, -18.5), (10.5, -14.5), (13, -14.8), (10.6, -10.6), (12.6, -10),
                 (8.4, -5.6), (9.6, -4.4), (5, -1)]
    wing_front = [(-1.5, -4.5), (-4.5, -11), (-6, -16), (-3.4, -13.6), (-3.2, -17.4), (-.8, -12.6), (.2, -15.4),
                  (1.4, -9), (2, -3)]
    body = [(-4.8, -8.6), (-2.6, -10), (0, -8.4), (2.6, -4.6), (4.6, -.6), (7.8, 3.6), (4.4, 2.6), (2.6, 3.4),
            (-.6, 2.2), (-3, -1.4), (-4, -5)]
    out += [P(wing_back, dark, ox, oy, s), P(body, brown, ox, oy, s), P(wing_front, brown, ox, oy, s),
            circle(ox - 4.4 * s, oy - 9.4 * s, 2.5 * s, brown),
            P([(-6, -10.8), (-9.6, -9.2), (-6.2, -8.2)], '#f0b020', ox, oy, s)]
    snake = [(-9, -9), (-10.4, -6.6), (-9, -4.6), (-10.8, -2.4), (-9.4, -.4)]
    out += _curve([(ox + x * s, oy + y * s) for x, y in snake], 1.9, 1.2, '#3a8a2e')
    return out


def guatemala_bold(cx=54, cy=38):
    """The quetzal on the scroll over crossed rifles and swords, in the laurel: bigger, fewer parts."""
    out = _wreath(cx, cy, 14.5, 3, '#3d8c3a', '#3d8c3a', a0=-35, a1=215, leaves=6, leaf=(3.4, 1.7))
    out += K.seg(cx - 12, cy + 11, cx + 12, cy - 11, 2.6, '#7d8693') + K.seg(cx + 12, cy + 11, cx - 12, cy - 11, 2.6, '#7d8693')
    out += K.seg(cx - 10, cy + 12, cx + 9, cy - 7, 1.6, '#d9a520') + K.seg(cx + 10, cy + 12, cx - 9, cy - 7, 1.6, '#d9a520')
    out += [rect(cx - 8, cy - 2.6, 16, 9, 1.8, '#f2e6c0'), rect(cx - 9.4, cy - 3.4, 3, 10.6, 1.5, '#dccb94'),
            rect(cx + 6.4, cy - 3.4, 3, 10.6, 1.5, '#dccb94')]
    out += [P([(cx - 1.4, cy - 4), (cx - 6, cy + 5), (cx - 10.6, cy + 13), (cx - 6.6, cy + 4.6), (cx - 3.4, cy - 6)], '#1f8a43'),
            ellipse(cx + 1.4, cy - 7.4, 4.4, 5.6, '#2e9e4f', rot=-20), circle(cx + 3.2, cy - 13, 3, '#2e9e4f'),
            ellipse(cx + 2.6, cy - 5.6, 2.4, 3.4, '#d6202b', rot=-20),
            P([(cx + 5.8, cy - 13.8), (cx + 8.4, cy - 12.6), (cx + 5.8, cy - 11.8)], '#f0b020'),
            circle(cx + 3.6, cy - 13.6, .8, '#1b1b1f')]
    return out


# ---------------------------------------------------------------- 🇧🇹 the Druk, second version (review round)

def bhutan_druk(c='#f7f6f2', shade='#d8d3c8', jewel='#e8572a'):
    """A thick S-shaped body along the diagonal, the belly a tone darker, four bent legs with three claws each holding
    a jewel, flame-like crests along the back, a flame tuft at the tail, the head at the top right with open jaws,
    horns, a whisker and the mane."""
    def spine(t):
        return 13 + 70 * t, 62 - 44 * t + 5 * math.sin(t * math.pi * 2)

    def width(t):
        return 3.5 + 11 * math.sin(min(1, t * 1.6) * math.pi * .5) - 3.5 * max(0, t - .82) / .18

    def frame(t):
        (x, y) = spine(t)
        a, b = spine(max(0, t - .01)), spine(min(1, t + .01))
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        return x, y, dx / L, dy / L                     # point and unit tangent (normal = (dy, -dx) points up)

    n = 32
    up, down = [], []
    for i in range(n + 1):
        x, y, tx, ty = frame(i / n)
        w = width(i / n) / 2
        up.append((x + ty * w, y - tx * w))
        down.append((x - ty * w, y + tx * w))
    out = []
    # crests along the back, behind the body
    for t in (.2, .32, .44, .56, .68, .78):
        x, y, tx, ty = frame(t)
        w = width(t) / 2
        bx, by = x + ty * w * .8, y - tx * w * .8
        out.append(P([(bx + tx * 3, by + ty * 3), (bx + ty * 6.5 - tx * 4, by - tx * 6.5 - ty * 4), (bx - tx * 3.4, by - ty * 3.4)], c))
    # legs: upper leg down, forearm forward, three claws round a jewel
    for t, (ax, ay), (fx, fy) in ((.24, (-1, 7), (5, 2)), (.4, (1, 7.5), (5, 1)), (.6, (2, 7), (5, 0)), (.76, (3, 6.5), (5, -1))):
        x, y, tx, ty = frame(t)
        ex, ey = x + ax, y + ay
        hx, hy = ex + fx, ey + fy
        out += _stroke(x, y, ex, ey, 4, 3.2, c) + _stroke(ex, ey, hx, hy, 3.2, 2.4, c)
        out += [circle(hx + 1.8, hy + .4, 2.4, jewel), circle(hx + 1.4, hy - .2, .8, '#ffffff', .8)]
        for k in (-1, 0, 1):
            out += _stroke(hx, hy, hx + 2.6, hy + k * 1.9, 1.3, .5, c)
    out.append(path(poly_d(up + down[::-1]), c))
    # the belly, a tone darker, along the lower edge
    belly = [((x0 * .55 + x1 * .45), (y0 * .55 + y1 * .45)) for (x0, y0), (x1, y1) in zip(up, down)]
    out.append(path(poly_d(belly[3:-4] + down[3:-4][::-1]), shade))
    # the tail tuft
    tx0, ty0 = spine(0)
    out.append(P([(tx0 + 1, ty0 - 1), (tx0 - 6, ty0 - 4), (tx0 - 3, ty0 + .5), (tx0 - 7, ty0 + 3.5), (tx0 + 1, ty0 + 2)], c))
    # the head
    hx, hy = spine(1)
    s = 1.3
    head = [(-4, -4.6), (0, -6.6), (4.6, -6.4), (10.4, -6.2), (8.4, -3.8), (11.6, -2.6), (11.6, -1.2), (7, -.6),
            (11, 1.6), (10, 3), (5, 2.6), (0, 4), (-4, 3)]
    mane = [(-2.6, -5.4), (-8, -10), (-6.4, -5.2), (-12, -6.4), (-6.6, -1.4), (-11, 1.6), (-5, 1.2), (-3, -1)]
    horn = [(1, -6), (-1.4, -11.6), (3.4, -6.6)]
    out += [P(mane, c, hx, hy, s), P(horn, c, hx, hy, s), P(head, c, hx, hy, s),
            circle(hx + 4.8 * s, hy - 4 * s, 1.1, jewel),
            P([(7.4, -.8), (11, -2.2), (7, -1.8)], jewel, hx, hy, s)]
    out += _curve([(hx + 9 * s, hy - 5.4 * s), (hx + 12 * s, hy - 8 * s), (hx + 15 * s, hy - 7 * s)], 1.1, .4, c)
    return out


# ---------------------------------------------------------------- 🇧🇳 the national emblem, in red

def brunei_arms(cx=54, cy=38, c='#cf1126'):
    out = []
    # the hands raised on both sides
    for side in (-1, 1):
        x = cx + side * 15
        out += [ellipse(x, cy + 3, 3, 5.6, c, rot=side * 12),
                rect(x - 2.6 + side * .6, cy - 5, 1.6, 6, .8, c), rect(x - .8 + side * .6, cy - 6.4, 1.6, 7, .8, c),
                rect(x + 1 + side * .6, cy - 5.4, 1.6, 6, .8, c), ellipse(x - side * 3.2, cy + 1, 1.2, 2.6, c, rot=-side * 40)]
    # the crescent, horns up, with the motto ribbon under it
    out += K.crescent(cx, cy + 6, 12, c, .36, .8, -90)
    out += K.arc(cx, cy + 4, 16, 2.4, 50, 130, c)
    # the mast, the wings (four feathers each side), the parasol and the flag
    out.append(rect(cx - 1.3, cy - 17, 2.6, 24, 1, c))
    for side in (-1, 1):
        for k in range(4):
            a = math.radians(-90 + side * (35 + 16 * k))
            ex, ey = cx + 11 * math.cos(a), cy - 4 + 9 * math.sin(a)
            out += _stroke(cx + side * 1.5, cy - 2 + k * .6, ex, ey, 2.6, 1.6, c)
    out += [P([(-7, -12), (-5.6, -15.4), (0, -17.4), (5.6, -15.4), (7, -12)], c, cx, cy),
            rect(cx - 7.4, cy - 12.6, 14.8, 1.8, .8, c),
            P([(1.3, -21), (8, -20.4), (5.6, -19), (8, -17.6), (1.3, -17.6)], c, cx, cy)]
    return out


# ---------------------------------------------------------------- 🇺🇳 the world map in the olive branches

def un_arms(cx=54, cy=36, c='#ffffff'):
    out = K.ring(cx, cy, 12.4, 10.6, c) + K.ring(cx, cy, 7.6, 6.8, c) + K.ring(cx, cy, 3.6, 2.9, c)
    for a in (0, 45, 90, 135):
        x0, y0 = K.polar(cx, cy, 11, a)
        x1, y1 = K.polar(cx, cy, 11, a + 180)
        out += K.seg(x0, y0, x1, y1, .8, c)
    # the continents round the pole (North America left, Europe and Africa below, Asia right, Australia, S. America)
    for x, y, rx, ry, r in ((-5.6, -2.4, 3.6, 2.6, -30), (-6.2, 5.6, 1.8, 3, 30), (1.4, 6, 2.6, 3.8, 0),
                            (5.6, -1, 4, 3, 20), (2, -5.6, 3, 1.8, 0), (8.4, -6.4, 1.8, 1.3, 0)):
        out.append(ellipse(cx + x, cy + y, rx, ry, c, rot=r))
    # the olive branches
    for side in (-1, 1):
        out += _curve([(cx + side * 3, cy + 17.4), (cx + side * 12.6, cy + 12), (cx + side * 16.6, cy + 1), (cx + side * 14.6, cy - 10)],
                      1.3, .8, c)
        for k in range(6):
            a = math.radians(90 + side * (28 + 26 * k))
            px, py = cx + 16.2 * math.cos(a), cy + 1 + 15.6 * math.sin(a)
            out.append(ellipse(px, py, 3, 1.4, c, rot=math.degrees(a) + side * 50))
    return out


# ---------------------------------------------------------------- 🇵🇲 the ship on the sea, the three hoist panels

def _lion(x, y, c):
    """A tiny gold lion passant facing the hoist (Normandy), simplified to body, head, mane, legs and tail."""
    return [rect(x - 6, y - 2.2, 12, 4.4, 2.2, c), circle(x - 6.4, y - 2.4, 2.8, c),
            rect(x - 5.4, y, 1.8, 4.6, .8, c), rect(x + 3.6, y, 1.8, 4.6, .8, c)] + _curve([(x + 5.6, y - 1), (x + 8.4, y - 3.4), (x + 7.6, y - 6.4)], 1.3, .8, c)


def saint_pierre():
    gold, mast = '#f7c62f', '#b8820f'
    out = [rect(0, 0, 108, 76, 0, '#3d86d9')]
    out += K.wave_band(-2, 110, 62, 1.8, 5, '#ffffff', 3) + K.wave_band(-2, 110, 71.5, 1.8, 4.6, '#ffffff', 3)
    # the ship (La Grande Hermine): two masts, big sails, the hull, a red pennant
    out += [rect(64.6, 9, 2.2, 42, 1, mast), rect(56.6, 15, 2, 36, 1, mast),
            P([(67.6, 11), (67.6, 47), (92, 47)], gold), P([(55.6, 16), (55.6, 47), (38, 47)], gold),
            P([(59.6, 18), (59.6, 47), (64, 47), (64, 22)], '#ffe27a'),
            P([(36, 49), (98, 49), (90, 58.6), (44, 58.6)], gold), rect(40, 52.4, 54, 1.6, .8, mast),
            P([(66.8, 8), (74, 9.6), (66.8, 11.2)], '#d52b1e')]
    # the hoist: Basque (red, green saltire, white cross), Breton (ermine), Norman (two gold lions)
    hb = K.rect_pts(0, 0, 27, 25.4)
    out += K.box(0, 0, 27, 25.4, '#d52b1e') + K.bar(0, 0, 27, 25.4, 4.4, '#009b48', hb, 4) \
        + K.bar(27, 0, 0, 25.4, 4.4, '#009b48', hb, 4) + K.box(11.7, 0, 3.6, 25.4, '#ffffff') + K.box(0, 10.9, 27, 3.6, '#ffffff')
    out += K.box(0, 25.4, 27, 25.4, '#ffffff')
    for x, y in ((7, 30.6), (20, 30.6), (13.5, 38), (7, 45.4), (20, 45.4)):
        out += [circle(x, y, 1.5, '#111111'), P([(x - 1.9, y + .6), (x + 1.9, y + .6), (x, y + 4.6)], '#111111')]
    out += K.box(0, 50.8, 27, 25.2, '#d52b1e') + _lion(13.5, 57.4, gold) + _lion(13.5, 68.4, gold)
    return out


# ---------------------------------------------------------------- 🇦🇮 the three dolphins on the white shield

def anguilla_badge(cx=81, cy=38):
    w, h = 24, 29
    out = K.shield(cx, cy, w + 3, h + 3, '#ffffff')
    out += K.inshield(cx, cy, w, h, [(K.rect_pts(cx - w / 2 - 1, cy - h / 2 - 1, w + 2, h + 2), '#ffffff'),
                                     (K.rect_pts(cx - w / 2 - 1, cy + 5, w + 2, 12), '#16a0d6')])
    out += K.wave_band(cx - 11, cx + 11, cy + 8.6, .8, 1.4, '#ffffff', 2, 16, [K.shield_pts(cx, cy, w, h)])
    # three orange dolphins leaping in a ring, each a curved body with a forked tail
    for k in range(3):
        a0 = -150 + 120 * k
        pts = [K.polar(cx, cy - 3.5, 6.4, a0 + d) for d in (0, 30, 60, 85)]
        out += _curve(pts, 1.2, 3.4, '#f28c1c')
        hx, hy = K.polar(cx, cy - 3.5, 6.4, a0)
        tx, ty = K.polar(cx, cy - 3.5, 6.4, a0 - 8)
        out.append(P([(hx, hy), (tx + (tx - hx) * 1.4 + (hy - ty) * 1.6, ty + (ty - hy) * 1.4 - (hx - tx) * 1.6),
                      (tx + (tx - hx) * 1.4 - (hy - ty) * 1.6, ty + (ty - hy) * 1.4 + (hx - tx) * 1.6)], '#f28c1c'))
    return out


# ---------------------------------------------------------------- 🇱🇰 the lion with the sword

def lion_lk(c='#ffbe29', field='#8d153a'):
    """The gold lion passant of Sri Lanka facing the hoist, a heavy body on four paws, a big curly MANE round the
    head, the tail raised in curls, and the kastane SWORD held upright in the raised right forepaw; the eye, the
    mane's edge and the joints in the maroon of the field. Fills most of the maroon panel (x 31-103)."""
    from kit3d import smooth_d
    body = [(39.6, 33.6), (40.6, 30), (43.6, 27.6), (50, 25), (58, 26), (64, 29.4), (72, 30), (80, 29.4), (87, 30.4),
            (91.4, 33.4), (92.8, 38.4), (91.6, 43.4), (93, 50), (94, 57.6), (96.4, 61.4), (88.6, 61.8), (87.6, 56),
            (86.4, 49.4), (84.6, 48.4), (83.6, 55), (84.6, 61.8), (77.4, 61.8), (76.6, 55), (75.6, 48), (66, 47.4),
            (59.4, 48), (59.6, 56), (60.6, 61.8), (52.8, 61.8), (52, 56), (50.6, 48.6), (47.4, 45), (45.4, 40.6),
            (42.4, 37.6)]
    out = [path(smooth_d(body, k=.8), c)]
    # the mane: a ring of round curls round the head and down the neck
    for a in range(-150, 100, 25):
        x, y = K.polar(52, 32, 11.6, a)
        out.append(circle(x, y, 4.2, c))
    out.append(circle(52, 33, 11, c))
    out.append(ellipse(42.4, 34, 6.4, 5, c, rot=-10))                                  # the muzzle
    out += _curve([(62, 24), (64.6, 32), (62.4, 41), (57, 46)], 1.3, .8, field)       # the mane's edge
    out += [circle(45.8, 30.4, 1.4, field)]                                           # the eye
    out += _curve([(38.6, 36.4), (42, 37.6), (45, 37)], 1, .6, field)                 # the mouth
    for x, y in ((56, 52), (81, 52), (89.4, 49)):
        out += _curve([(x - 2, y), (x, y + 1.4), (x + 2, y)], .9, .6, field)          # the joints
    # the tail raised over the back in curls, with its tuft
    out += _curve([(90.4, 34), (95, 27), (95.4, 19), (91.6, 14.6)], 3, 2.2, c)
    out += [circle(92.4, 13.2, 3.4, c), circle(96, 15, 2.4, c)]
    # the sword, upright in the raised right forepaw: the foreleg, the paw, the crossguard, the blade
    out += _curve([(50, 41), (44.6, 42.4), (38.4, 41)], 5.4, 4.8, c)
    out += [circle(37.6, 40.4, 3.6, c)]
    out += _curve([(33.4, 37.6), (41.8, 37.6)], 2.4, 2.4, c)
    out.append(path(poly_d([(36.4, 37), (38.8, 37), (38.4, 13), (37.6, 9.6), (36.8, 13)]), c))
    return out
