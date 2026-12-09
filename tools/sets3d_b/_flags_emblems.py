"""SavEmojis Color 3D (style B) — flags: emblems redrawn cleaner and closer to the real ones than in the flat set.

All in the local coordinates of the 108 x 76 field (or the 76 x 76 field of the square flags), as plain elements for
`Cloth.flag`. Simplified to what reads at 20-64 px, in the real colours.
"""

import math

from kit3d_b import rect, circle, ellipse, path, poly_d
from sets import _flags_kit as K


def mirror(half, cx=0.0):
    """A symmetric outline from its right half (listed top to bottom, x >= 0, relative to the axis)."""
    return [(cx + x, y) for x, y in half] + [(cx - x, y) for x, y in reversed(half) if x > 0]


def P(pts, c, dx=0.0, dy=0.0, s=1.0):
    return path(poly_d([(dx + x * s, dy + y * s) for x, y in pts]), c)


# ---------------------------------------------------------------- 🇦🇱 the double-headed eagle

EAGLE2 = [(0, -13), (2, -17), (3, -22), (5.5, -25), (8.5, -25.2), (11, -23.8), (14.8, -23.2), (12, -21.2),
          (9.6, -20.6), (8.2, -18), (7.6, -14), (9, -12),
          (12, -16), (15, -21), (18, -25), (21, -28.5), (21.6, -23.4), (24.4, -26.4), (24.4, -20.4), (27.6, -22.2),
          (26.8, -16.2), (30, -17), (28.4, -11.2), (30.6, -10), (27.4, -5.2), (28.6, -3), (23.4, -.2),
          (20, 1), (14, 1.2), (10.4, 3), (11.2, 6), (14.2, 8), (15.8, 11.4), (13.2, 10.6), (12.8, 12.8), (10.8, 10.2),
          (8.4, 9.4), (8.2, 12.4), (10.4, 19.6), (7.2, 18.6), (6.4, 23.4), (3.2, 21.2), (0, 24.6)]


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
