"""SavEmojis Color 3D (style B) — award medals and the trophy: polished metal on woven ribbons."""

from sets3d._food_k import *  # noqa: F401,F403
from sets3d._food_veg import rot_pts, scale_pts
from sets3d._food_events import GOLD_M

SILVER_M = dict(hi='#ffffff', light='#f2f5f8', base='#c8d0da', shade='#8e9aaa', deep='#566274', bounce='#a8b2c0')
BRONZE_M = dict(hi='#ffd8b0', light='#f0a46a', base='#c8743a', shade='#9a5224', deep='#5e2c0e', bounce='#b0602a')


def digit(n, cx, cy, h, fill, thick=.2):
    """A bold numeral 1, 2 or 3 drawn with bands (no text), centred at (cx, cy), height h."""
    t = h * thick
    top, bot = cy - h / 2, cy + h / 2
    if n == 1:
        return [path(poly_d(r1([(cx - t * .1, top), (cx + t * .9, top), (cx + t * .9, bot), (cx - t * .1, bot)])), fill),
                path(poly_d(r1([(cx - t * .1, top), (cx + t * .2, top + t * 1.1), (cx - t * 1.6, top + t * 2),
                                (cx - t * 1.9, top + t * 1)])), fill),
                path(poly_d(r1([(cx - t * 1.4, bot - t * .9), (cx + t * 2.2, bot - t * .9), (cx + t * 2.2, bot),
                                (cx - t * 1.4, bot)])), fill)]
    if n == 2:
        r = h * .26
        return [path(band_d(cx, top + r + t / 2, r, t, 175, 395), fill),
                path(poly_d(r1(strip_pts([polar(cx, top + r + t / 2, r, 35), (cx - r - t * .1, bot - t / 2)], t, t))), fill),
                path(poly_d(r1([(cx - r - t * .55, bot - t), (cx + r + t * .55, bot - t), (cx + r + t * .55, bot),
                                (cx - r - t * .55, bot)])), fill)]
    if n == 3:
        r1_, r2 = h * .22, h * .26
        return [path(band_d(cx, top + r1_ + t / 2, r1_, t, 190, 450), fill),
                path(band_d(cx, bot - r2 - t / 2, r2, t, 270, 520), fill)]
    return []


def ribbon_v(art, colors, stripe=None):
    """The V of a medal ribbon: two woven bands from the top meeting behind the medal."""
    out = []
    for (x0, x1, x2, x3), c, dk in (((26, 52, 76, 50), colors[0], .3), ((102, 76, 52, 78), colors[1], .45)):
        band_ = [(x0, 2), (x1, 2), (x2, 64), (x3, 64)]
        m = ramp(c)
        out.append(path(poly_d(r1(band_)), art.lin([(0, m['light']), (.5, m['base']), (1, m['shade'])], 0, 0, 1, 0)))
        if stripe:
            mid = [lerp(band_[0], band_[1], .38), lerp(band_[0], band_[1], .62), lerp(band_[3], band_[2], .62),
                   lerp(band_[3], band_[2], .38)]
            out.append(path(poly_d(r1(mid)), stripe, .9))
        out.append(path(poly_d(r1(band_)), art.lin([(0, '#000000', 0), (.7, '#000000', 0), (1, '#000000', dk)], 0, 0, 0, 1)))
    return out


def medal_disc(art, cx, cy, R, m, inner=None):
    out = [circle(cx + 1.5, cy + 3, R, art.fade('#2a1a0a', .35))]
    out += sphere(art, cx, cy, R, m, hl=.5, dots=1, edge=.3)
    out.append(circle(cx, cy, R * .78, art.lin([(0, m['deep']), (1, m['hi'])], 0, 0, 1, 1)))
    out.append(circle(cx, cy, R * .72, art.ball(m, .42, .36, .8)))
    return out


def _numbered(art, n, colors, m):
    out = ribbon_v(art, colors)
    out.append(path(poly_d(r1(rounded_pts([(54, 40), (74, 40), (74, 52), (54, 52)], 3))), art.tube(m, 54, 0, 74, 0, user=True)))
    out += medal_disc(art, 64, 84, 40, m)
    # the numeral struck deep into the face: dark enough to read at a glance, a bright lower edge for the relief
    th = .19 if n == 3 else .24
    out += [path(d.split('"')[1], '#ffffff', .85, transform='translate(.8 1.4)') for d in digit(n, 64, 84, 42, '#000', th)]
    out += digit(n, 64, 84, 42, m['deep'], th)
    return out


def first(art):
    return _numbered(art, 1, ('#e8303a', '#b81c28'), GOLD_M)


def second(art):
    return _numbered(art, 2, ('#3a6ae8', '#2448b0'), SILVER_M)


def third(art):
    return _numbered(art, 3, ('#2ea84a', '#1e7a34'), BRONZE_M)


def sports_medal(art):
    out = ribbon_v(art, ('#3a6ae8', '#2448b0'), stripe='#ffffff')
    out.append(path(poly_d(r1(rounded_pts([(54, 54), (74, 54), (74, 66), (54, 66)], 3))), art.tube(GOLD_M, 54, 0, 74, 0,
                                                                                          user=True)))
    out += medal_disc(art, 64, 88, 34, GOLD_M)
    # a laurel wreath and a star struck in relief
    for s in (-1, 1):
        for k in range(5):
            a = 120 + k * 22 if s < 0 else 60 - k * 22
            p = polar(64, 90, 18, a)
            out.append(ellipse(p[0] + .6, p[1] + .8, 3.6, 1.8, '#b86a06', .6, a + 90 + s * 30))
            out.append(ellipse(p[0], p[1], 3.4, 1.6, '#fff2a0', .9, a + 90 + s * 30))
    star = star_pts(64, 86, 11, 4.6)
    out.append(path(poly_d(r1([(x + .8, y + 1.2) for x, y in star])), '#b86a06', .6))
    out.append(path(poly_d(r1(star)), art.lin([(0, '#fffbe0'), (1, '#ffc21a')], 0, 0, 1, 1)))
    return out


def military_medal(art):
    out = []
    # a short pleated ribbon bar with stripes, a gold ring, a five-pointed star with a round centre
    rib = [(32, 4), (96, 4), (96, 46), (32, 46)]
    out.append(path(poly_d(r1(rib)), art.lin([(0, '#5a8af0'), (1, '#2448b0')], 0, 0, 1, 1)))
    for x0, w, c in ((46, 8, '#ffffff'), (74, 8, '#ffffff'), (58, 12, '#e8303a')):
        out.append(path(poly_d(r1([(x0, 4), (x0 + w, 4), (x0 + w, 46), (x0, 46)])), c))
    out.append(path(poly_d(r1(rib)), art.lin([(0, '#ffffff', .25), (.4, '#ffffff', 0), (1, '#000000', .3)], 0, 0, 0, 1)))
    out.append(path(poly_d(r1([(32, 44), (96, 44), (96, 50), (32, 50)])), art.tube(GOLD_M, 32, 0, 96, 0, user=True)))
    out.append(path(poly_d(r1(rounded_pts([(59, 48), (69, 48), (69, 62), (59, 62)], 3))), art.tube(GOLD_M, 59, 0, 69, 0,
                                                                                          user=True)))
    star = star_pts(64, 90, 34, 15)
    out.append(path(poly_d(r1([(x + 2, y + 3) for x, y in rounded_pts(star, 2, 2)])), '#2a1a0a', .3))
    out += solid(art, rounded_pts(star, 2, 2), GOLD_M, lc=(.4, .35), r=.75, hl=.5, dots=1, edge=.3, poly=True)
    for i in range(5):
        a = -90 + i * 72
        out += line(art, [(64, 90), polar(64, 90, 30, a)], 2.4, '#fff8c0', .55)
    out += sphere(art, 64, 90, 11, dict(GOLD_M, base='#f0a80e'), hl=.5, dots=1, edge=.3)
    out.append(circle(64, 90, 7, art.ball(dict(hi='#ffa0a0', light='#ff5a5a', base='#e8202e', shade='#b81222', deep='#760814',
                                               bounce='#c81c2a'), .4, .35, .8)))
    return out


def trophy(art):
    out = [shadow(art, 64, 122, 36, 5, .3)]
    # the cup is the thing: a big deep bowl of polished gold with two ear handles, on a short stem and a small plinth
    for s_ in (-1, 1):
        out.append(path(band_d(64 + s_ * 46, 34, 14, 8, 90 if s_ < 0 else -90, 270 if s_ < 0 else 90),
                        art.lin([(0, '#fff2a0'), (.5, '#ffc21a'), (1, '#b86a06')], 0, 0, 1, 1)))
    prof = [(10, 50), (40, 46), (62, 32), (76, 14), (82, 7)]
    out += vbody(art, 64, prof, GOLD_M, e=.2, hl=.55, dots=1)
    out.append(ellipse(64, 10, 50, 10, art.lin([(0, '#fff8c0'), (1, '#c87a06')])))
    out.append(ellipse(64, 11, 44, 8, art.lin([(0, '#a85a04'), (1, '#ffd84a')])))
    out.append(path(poly_d(lathe(64, [(80, 6), (92, 5), (98, 10), (104, 16)], .25, smooth=False)),
                    art.tube(GOLD_M, 48, 0, 80, 0, user=True)))
    out.append(ellipse(64, 90, 10, 3, art.lin([(0, '#fff2a0'), (1, '#c87a06')])))
    out.append(path(poly_d(r1(rounded_pts([(40, 104), (88, 104), (92, 122), (36, 122)], 3))),
                    art.lin([(0, '#6a4a3a'), (.3, '#3a2418'), (1, '#1a0e08')], 36, 0, 92, 0, user=True)))
    out.append(ellipse(64, 104, 24, 4, art.lin([(0, '#8a6a5a'), (1, '#3a2418')])))
    out.append(path(poly_d(r1(rounded_pts([(50, 109), (78, 109), (78, 117), (50, 117)], 2))), art.lin([(0, '#fff2a0'),
                                                                                              (1, '#c87a06')], 0, 0, 1, 1)))
    star = star_pts(64, 42, 14, 6)
    out += mark('star', [path(poly_d(r1([(x + 1, y + 1.4) for x, y in star])), '#b86a06', .5),
                         path(poly_d(r1(star)), art.lin([(0, '#fffbe0'), (1, '#ffd23a')], 0, 0, 1, 1))], x=64, y=42)
    return out


DRAW = {
    '1f396': military_medal,
    '1f3c6': trophy,
    '1f3c5': sports_medal,
    '1f947': first,
    '1f948': second,
    '1f949': third,
}
