"""SavEmojis Color 3D (style B) — objects: fan, bags, shoes, hats, beads, lipstick and ring
(🪭 👛 👜 👝 🛍️ 🎒 🩴 👞 👟 🥾 🥿 👠 👡 🩰 👢 🪮 👑 👒 🎩 🎓 🧢 🪖 ⛑️ 📿 💄 💍).

Shoes are seen from the side with the toe on the left (the light from the top left falls on the toe and the
vamp); bags and hats in a gentle three-quarter view. Each piece of leather, fabric or straw is one silhouette with
one volume; soles, straps and trims are the real separate parts they are."""

from sets3d._objects_k import *  # noqa: F401,F403


def gem_dot(art, x, y, r, col):
    m = M(col)
    return [circle(x, y, r, art.ball(m, .35, .3, .8)), circle(x - r * .35, y - r * .38, r * .28, WHITE, .85)]


# ---------------------------------------------------------------- fan and bags

def folding_fan(art):
    out = [shadow(art, 64, 116, 26, 4, .2)]
    cx, cy = 64, 106
    R, r0 = 58, 15
    a0, a1 = 196, 344
    n = 14
    # the pleated paper: alternating light and shade panels between the ribs, red with a gold border
    for i in range(n):
        u0, u1 = a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n
        p = [polar(cx, cy, r0 + 10, u0), polar(cx, cy, R, u0), polar(cx, cy, R + 1.5, (u0 + u1) / 2), polar(cx, cy, R, u1),
             polar(cx, cy, r0 + 10, u1)]
        lit_ = i % 2 == 0
        c0, c1 = ('#ff6a5a', '#e8303a') if lit_ else ('#d8283a', '#a8142a')
        out.append(path(poly_d(p), lg(art, [(0, c1), (1, c0)], (cx, cy), polar(cx, cy, R, (u0 + u1) / 2))))
    band = []
    for k in range(n * 2 + 1):
        band.append(polar(cx, cy, R - 3, a0 + (a1 - a0) * k / (n * 2)))
    inner = [polar(cx, cy, R - 10, a0 + (a1 - a0) * k / (n * 2)) for k in range(n * 2, -1, -1)]
    out.append(path(poly_d(band + inner), '#ffd23a', .55))
    for i in range(3):
        a = a0 + 30 + i * 40
        x, y = polar(cx, cy, 42, a)
        for k in range(5):
            px, py = polar(x, y, 4, k * 72 - 90)
            out.append(circle(px, py, 3.4, '#fff4e8', .9))
        out.append(circle(x, y, 2.4, '#ffc21e'))
    # the wooden guard sticks and the rivet
    for a in (a0 - 2, a1 + 2):
        p1 = polar(cx, cy, R + 2, a)
        out.append(path(capsule_d((cx, cy), p1, 3.6, 2.4), side_gradient(art, DWOOD, (cx, cy), p1, 3.6)))
    for i in range(1, n):
        a = a0 + (a1 - a0) * i / n
        out.append(path(capsule_d((cx, cy), polar(cx, cy, r0 + 12, a), 2.2, 1.6), DWOOD['base']))
    out.append(circle(cx, cy, 6, art.ball(BRASS)))
    out.append(circle(cx - 1.6, cy - 1.8, 1.6, WHITE, .85))
    out.append(glass(art, ellipse_pts(cx, cy, R, R, 40, a0=a0, a1=a1) + [(cx, cy)], '#ffb0a0', hl=.3, dots=0, edge=0))
    return out


def purse(art):
    m = M('#ff7aa8', '#ffd6e6')
    out = [shadow(art, 64, 112, 44, 5, .22)]
    body = [(22, 50), (64, 46), (106, 50), (114, 80), (104, 106), (64, 110), (24, 106), (14, 80)]
    out += solid(art, body, m, hl=.4, lc=(.4, .25), r=.85, edge=.4)
    # the metal frame along the top and the kiss-lock clasp (two balls)
    # (it follows the purse's top curve, inside its outline, the two balls meeting in the middle)
    frame = smooth_pts([(24, 53), (44, 48.4), (64, 47.4), (84, 48.4), (104, 53)], 6, closed=False)
    out.append(path(poly_d(strip_pts(frame, 5.4, 5.4)), lg(art, [(0, '#fff6c0'), (.5, '#ffc21e'), (1, '#b07a10')], (0, 44), (0, 52))))
    for x in (59, 69):
        out.append(circle(x, 42, 5.4, art.ball(GOLD)))
        out.append(circle(x - 1.8, 40.2, 1.4, WHITE, .85))
    out += fold(art, [(30, 64), (40, 84), (36, 102)], 2.4, '#b03a6a', .25)
    out += fold(art, [(98, 64), (90, 84), (94, 102)], 2.4, '#b03a6a', .3)
    return out


def handbag(art):
    m = LEATHER
    out = [shadow(art, 64, 118, 48, 5, .25)]
    # the handle: one bent leather strap rising from the two sides
    hd = band_d(64, 52, 30, 7, 196, 344)
    out.append(path(hd, lg(art, [(0, '#c27444'), (1, '#5a2a10')], (34, 20), (94, 52))))
    body = [(22, 50), (64, 46), (106, 50), (114, 82), (116, 112), (64, 116), (12, 112), (14, 82)]
    out += solid(art, body, M('#c06a32', '#f2b888'), hl=.45, dots=.9, lc=(.38, .25), r=.85)
    # the flap over the front, a gold clasp, stitched edge by tone
    flap = [(20, 52), (64, 48), (108, 52), (104, 74), (64, 80), (24, 74)]
    out.append(path(smooth_d(flap, k=.5), lg(art, [(0, '#d88a50'), (1, '#9a4e22')], (20, 48), (100, 80))))
    out += fold(art, [(24, 76), (64, 82), (104, 76)], 2.4, '#4a1e08', .45)
    out.append(rect(57, 72, 14, 12, 3, art.lin([(0, '#fff6c0'), (.5, '#ffc21e'), (1, '#b07a10')], 0, 0, 1, 1)))
    out.append(rect(61, 76, 6, 4, 1.5, '#8a5a08', .6))
    out += fold(art, [(26, 90), (30, 104), (28, 112)], 2.4, '#4a1e08', .2)
    return out


def clutch(art):
    m = M('#9a6ae8', '#e2d4ff')
    out = [shadow(art, 64, 102, 52, 5, .22)]
    pts = rrect_pts(10, 38, 108, 58, 9)
    out += slab(art, pts, (2, 4), m, hl=.35, edge=.3)
    sm = soft(m)
    flap = [(11, 42), (64, 76), (117, 42), (117, 40), (11, 40)]
    out.append(path(smooth_d([(12, 40), (116, 40), (112, 46), (64, 76), (16, 46)], k=.35),
                    lg(art, [(0, sm['light']), (1, sm['shade'])], (12, 40), (116, 76))))
    out += fold(art, [(16, 47), (40, 64), (64, 77)], 2, sm['deep'], .35)
    out += fold(art, [(112, 47), (88, 64), (64, 77)], 2, sm['deep'], .45)
    out.append(circle(64, 72, 5.5, art.ball(GOLD)))
    out.append(circle(62.3, 70.2, 1.4, WHITE, .85))
    return out


def shopping_bags(art):
    out = [shadow(art, 64, 120, 54, 5, .22)]

    def bag(x0, y0, w, h, d, base, sym):
        m = M(base)
        sm = soft(m)
        front = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)]
        side = [(x0 + w, y0), (x0 + w + d, y0 - d * .45), (x0 + w + d, y0 + h - d * .45), (x0 + w, y0 + h)]
        o = []
        # rope handles (the back one first)
        o.append(path(band_d(x0 + w / 2 + d * .5, y0 - d * .2, w * .22, 2.6, 190, 350), deeper(base, .45)))
        o.append(path(poly_d(side), lg(art, [(0, sm['shade']), (1, sm['deep'])], side[0], side[2])))
        o.append(path(poly_d([(x0, y0), (x0 + d, y0 - d * .45), (x0 + w + d, y0 - d * .45), (x0 + w, y0)]), deeper(base, .5)))
        o.append(path(poly_d(front), lg(art, [(0, sm['light']), (.6, sm['base']), (1, sm['shade'])], (x0, y0), (x0 + w, y0 + h))))
        o.append(path(band_d(x0 + w / 2, y0 + 2, w * .22, 2.8, 185, 355), lg(art, [(0, '#ffffff'), (1, '#c8c0b8')], (x0, y0 - 20), (x0, y0))))
        o += fold(art, [(x0 + w + 2, y0 + 4), (x0 + w + d * .5, y0 + h * .5), (x0 + w + 2, y0 + h - 4)], 1.6, sm['deep'], .4)
        o.append(glass(art, front, lighter(base, .5), hl=.3, dots=0, edge=.25))
        o += sym
        return o
    heart = lambda x, y, s: [path(HEART_D, '#ffffff', .95, f'translate({x} {y}) scale({s})')]
    out += bag(56, 40, 46, 70, 12, '#3aa6f0', [])
    out += bag(16, 54, 50, 62, 12, '#ff7aa8', heart(41, 86, 10))
    return out


def backpack(art):
    m = M('#e8423a', '#ffb4a8')
    out = [shadow(art, 64, 120, 46, 5, .25)]
    # the shoulder straps seen at the sides, behind the body
    for s in (-1, 1):
        out.append(path(smooth_d([(64 + s * 26, 30), (64 + s * 44, 50), (64 + s * 46, 96), (64 + s * 38, 100), (64 + s * 36, 54),
                                  (64 + s * 22, 38)], k=.6), lg(art, [(0, '#8a1a1a'), (1, '#5a0c0c')], (0, 30), (0, 100))))
    out.append(path(band_d(64, 26, 10, 4.5, 190, 350), lg(art, [(0, '#a02020'), (1, '#5a0c0c')], (52, 14), (76, 26))))
    body = [(30, 30), (64, 22), (98, 30), (106, 70), (104, 112), (64, 117), (24, 112), (22, 70)]
    out += solid(art, body, m, hl=.4, lc=(.4, .25), r=.85, edge=.35)
    sm = soft(m)
    # the zipped lid seam, the front pocket (a padded volume of its own fabric) with its zip and pull
    out += fold(art, [(26, 50), (64, 44), (102, 50)], 2, sm['deep'], .45)
    pocket = [(36, 72), (64, 68), (92, 72), (94, 96), (88, 108), (64, 110), (40, 108), (34, 96)]
    out += solid(art, pocket, M('#f05a50', '#ffc0b8'), hl=.35, lc=(.4, .25), r=.85, edge=.3)
    out += fold(art, [(38, 80), (64, 76), (90, 80)], 1.8, '#7a1010', .5)
    out.append(rect(60, 78, 8, 12, 3, art.lin([(0, '#ffffff'), (1, '#8a929e')], 0, 0, 1, 0)))
    out.append(path(smooth_d([(26, 50), (34, 46)], closed=False), sm['deep']))
    return out


# ---------------------------------------------------------------- shoes

def _sole(art, pts, col='#3a2a20', top=None):
    return path(smooth_d(pts, k=.5), lg(art, [(0, top or lighter(col, .25)), (1, deeper(col, .3))], (0, min(p[1] for p in pts)),
                                        (0, max(p[1] for p in pts))))


def thong_sandal(art):
    out = [shadow(art, 70, 116, 34, 6, .22)]
    # seen from above, a little tilted: a foot-shaped rubber sole with its thickness, the Y strap from the toe post
    sole = smooth_pts(tf([(64, 10), (82, 15), (91, 32), (89, 52), (81, 72), (83, 92), (77, 112), (63, 118), (49, 112), (45, 92),
                          (46, 72), (39, 52), (37, 32), (46, 15)], rot=14), 6)
    out += slab(art, sole, (3, 6), M('#ff9a2a', '#ffe0b0'), side=lg(art, [(0, '#e0700e'), (1, '#a84a06')], (30, 10), (104, 120)),
                face=art.ball(M('#ffb43a', '#ffe8b8'), .4, .3, .8), hl=.35, edge=.3)
    out.append(ellipse(56, 30, 12, 9, '#c86a10', .18, 14))
    toe = (58, 32)
    m = M('#2a9ae8', '#bfe4ff')
    for end in ((38, 66), (88, 74)):
        out.append(path(capsule_d((end[0] + 1, end[1] + 3), (toe[0] + 1, toe[1] + 3), 4.2, 3.4), '#7a3a06', .25))
        out.append(path(capsule_d(end, toe, 4.6, 3.6), side_gradient(art, m, toe, end, 4.6)))
    out.append(circle(toe[0], toe[1], 5, art.ball(m)))
    return out


def ell_band(cx, cy, rx, ry, t, a0, a1):
    """A strap following part of an ellipse (seen at an angle), t thick."""
    return ellipse_pts(cx, cy, rx + t / 2, ry + t / 2, 14, a0=a0, a1=a1) + ellipse_pts(cx, cy, rx - t / 2, max(ry - t / 2, .5), 14, a0=a1, a1=a0)


# ---------------------------------------------------------------- shoes: one family, one camera
# Every shoe is built in its own side-profile frame (ground y = 0, toe at the left, heel at the right, up is -y)
# and turned by the same FAM transform: a few degrees counter-clockwise, so the toe points to the lower left and
# the top of the shoe (its opening) is seen a little from above. Construction, as on real shoes: a sole band of
# constant thickness on a rocker line with toe spring, its top edge a crisp line; the upper in panels (toe cap or
# vamp, quarter, heel counter) parted by slim darker seams with a faint stitch line; the opening a dark ellipse
# set back on the top with the lining and insole inside; laces crossing between round eyelets over the tongue.

FAM = 'translate(64 98) rotate(-9)'


def _poly(pts, fill, op=None):
    return path(poly_d(pts), fill, op)


def _line(pts, w, col, op=None, n=4):
    return path(poly_d(strip_pts(smooth_pts(pts, n, closed=False) if len(pts) > 2 else pts, w)), col, op)


def _stitch(pts, col, op=.5, w=.9, n=6):
    sp = smooth_pts(pts, n, closed=False) if len(pts) > 2 else [lerp(pts[0], pts[1], k / n) for k in range(n + 1)]
    d = ''
    for i in range(0, len(sp) - 1, 2):
        d += poly_d(strip_pts([sp[i], lerp(sp[i], sp[i + 1], .6)], w))
    return path(d, col, op)


def _sole_band(art, top, bottom, c0, c1):
    """The sole: the band between its top line (toe → heel) and its bottom line (toe → heel)."""
    return path(smooth_d(top + bottom[::-1], k=.25), lg(art, [(0, c0), (1, c1)], (0, min(p[1] for p in top)), (0, 2)))


def _laces(a0, a1, b0, b1, n, lace, eyelet, w=1.7, r=1.3):
    """Laces crossing between the far edge a0→a1 and the near edge b0→b1, with n eyelet pairs."""
    out = []
    ts = [(k + .5) / n for k in range(n)]
    for i in range(n - 1):
        out.append(path(poly_d(strip_pts([lerp(a0, a1, ts[i]), lerp(b0, b1, ts[i + 1])], w)), lace))
        out.append(path(poly_d(strip_pts([lerp(b0, b1, ts[i]), lerp(a0, a1, ts[i + 1])], w)), lace))
    for t in ts:
        for e0, e1 in ((a0, a1), (b0, b1)):
            out.append(circle(*lerp(e0, e1, t), r, eyelet))
    return out


def _shoe(parts, shadow_w=58):
    return [group([contact_shadow(None, 0, 1, shadow_w, 4.5, .3)] if False else parts, FAM)]


def _ground(art, x0, x1):
    return ellipse((x0 + x1) / 2, 1, (x1 - x0) / 2 + 4, 4.5, art.rad([(0, '#3a2a1a', .32), (.6, '#3a2a1a', .16), (1, '#3a2a1a', 0)]))


def mans_shoe(art):
    # a brown oxford: low and long (about 2.8 times as long as it is high)
    g = [_ground(art, -56, 56)]
    top = [(-57, -10), (-48, -7), (-34, -6), (-10, -6), (12, -8), (30, -13), (57, -14)]
    bot = [(-58, -6), (-50, -2), (-34, 0), (-10, 0), (12, -3), (30, -7), (31, 0), (57, 0)]
    g.append(_sole_band(art, top, bot, '#4a2e1c', '#1e120a'))
    for y in (-4.6, -9.2):
        g.append(_poly([(32, y), (56, y), (56, y + .9), (32, y + .9)], '#7a5a40', .45))
    upper = [(-57, -10), (-58.5, -16), (-55, -23), (-45, -29), (-28, -36), (-14, -42.5), (2, -48), (16, -49.5), (24, -47.5), (36, -48), (50, -46), (56.5, -40),
             (58, -26), (57, -14)] + top[::-1][1:-1]
    g.append(path(smooth_d(upper, k=.3), lg(art, [(0, '#d08a4a'), (.45, '#a8602e'), (1, '#6a3414')], (0, -45), (0, -8))))
    seam, st = '#4a240c', '#e8b880'
    g.append(_line([(-35, -7), (-40, -18), (-45, -29)], 1.5, seam, .75))           # toe cap
    g.append(_stitch([(-32, -7), (-37, -18), (-42, -30)], st, .55))
    g.append(_line([(-8, -41), (-3, -24), (6, -9)], 1.5, seam, .7))               # vamp | quarter
    g.append(_stitch([(-5, -41), (0, -24), (9, -9)], st, .5))
    g.append(_line([(40, -44), (38, -28), (44, -14)], 1.5, seam, .7))             # heel counter
    g.append(_line([(-56, -10.5), (-34, -7), (-10, -7), (12, -9), (30, -14), (57, -15)], 1.6, '#e0b080', .6))   # welt
    g.append(_stitch([(-54, -8.6), (-34, -5.6), (-10, -5.6), (12, -7.6), (28, -12)], '#e8c8a0', .5))
    # the opening set back on the top: the dark lining, the insole; the throat with tongue and laces in front
    g.append(path(smooth_d([(16, -45), (24, -47.2), (36, -47.6), (50, -45.6), (53, -43), (36, -42.6), (20, -43.4)], k=.5), '#2a1408'))
    g.append(path(smooth_d([(26, -45), (38, -45.4), (49, -44), (38, -43.6)], k=.5), '#c89a6a'))
    g.append(_line([(18, -43), (36, -42.2), (53, -43)], 1.4, '#e0a060', .7))
    g.append(_poly([(-15, -41.5), (14, -48), (14, -43.5), (-15, -37)], '#7a3e18'))
    g += _laces((-14, -42.6), (13, -48.8), (-15, -37.4), (12, -43.6), 4, '#fff2dc', '#1e0e04', 2, 1.1)
    g.append(_line([(-57, -17), (-52, -24), (-42, -29)], 1.8, '#ffffff', .65))
    g.append(spec(art, -47, -20, 8, 2.6, -25, .7))
    return [group(g, FAM)]


def running_shoe(art):
    # a chunkier running shoe: thick white midsole with a wave, grey outsole, matte mesh upper
    g = [_ground(art, -56, 56)]
    mid = [(-57, -15), (-48, -12), (-30, -12), (0, -13), (30, -17), (52, -19), (58, -19)]
    out_top = [(-58, -6), (-50, -4), (-34, -3.5), (0, -3.5), (30, -3.5), (52, -4), (58, -5)]
    out_bot = [(-57, -3), (-50, -.5), (-34, 0), (0, 0), (30, 0), (52, -.5), (58, -2)]
    g.append(_sole_band(art, out_top, out_bot, '#9aa2ae', '#5a626e'))
    g.append(_sole_band(art, mid, out_top, '#ffffff', '#d8dee6'))
    g.append(_line([(-50, -8), (-30, -9), (-10, -7.5), (10, -10), (30, -9), (50, -12)], 1.2, '#b8c0cc', .8))
    upper = [(-57, -15), (-59, -22), (-55, -30), (-44, -36), (-26, -42), (-8, -48), (6, -52), (14, -60), (20, -60), (22, -53), (34, -52), (48, -55),
             (56, -52), (59, -40), (58, -19)] + mid[::-1][1:-1]
    g.append(path(smooth_d(upper, k=.3), lg(art, [(0, '#7ab4ff'), (.5, '#3a86ee'), (1, '#1e56b8')], (0, -60), (0, -12))))
    g.append(path(smooth_d([(-57, -16), (-59, -22), (-55, -30), (-44, -36), (-36, -38), (-34, -24), (-38, -14)], k=.4), '#ffffff', .1))
    g.append(_line([(-34, -38), (-30, -24), (-36, -13)], 1.4, '#1e4a9a', .6))
    stripe = [(-22, -15), (0, -24), (24, -36), (46, -46), (40, -38), (18, -26), (-6, -16)]
    g.append(path(smooth_d(stripe, k=.4), lg(art, [(0, '#ffffff'), (1, '#e2e8f0')], (-22, -46), (46, -15))))
    g.append(path(smooth_d([(48, -54), (56, -52), (59, -40), (58, -22), (52, -20), (50, -36)], k=.4), '#1e4aa8', .55))   # heel counter
    g.append(ellipse(38, -53.5, 14, 3.2, '#0e1a34'))
    g.append(ellipse(40, -53, 10, 1.6, '#c8d0dc'))
    g.append(path(smooth_d([(22, -54), (34, -57), (48, -57), (56, -53), (54, -51), (40, -51), (24, -51)], k=.4), '#1e3a7a'))   # padded collar
    g.append(path(smooth_d([(8, -50), (11, -62), (18, -63), (22, -52)], k=.5), '#1e3a7a'))          # the tongue rising above
    g.append(_poly([(-13, -46), (17, -55.5), (17, -49.5), (-13, -40)], '#1e3a7a'))
    g += _laces((-11, -46.6), (15, -55.6), (-12, -40.8), (13, -49.8), 4, '#ffffff', '#e8eef6', 2.4, 1.3)
    return [group(g, FAM)]


def hiking_boot(art):
    # an ankle-high boot: chunky lugged sole, rubber toe bumper, matte suede, laces up to speed hooks, padded collar
    g = [_ground(art, -56, 54)]
    top = [(-56, -13), (-46, -11), (-30, -11), (10, -12), (34, -15), (55, -16)]
    bot = [(-57, -5), (-48, -1.5), (-30, -.5), (10, -.5), (34, -.5), (55, -1.5)]
    g.append(_sole_band(art, top, bot, '#4a4540', '#1a1714'))
    for x in range(-48, 54, 9):
        g.append(_poly([(x, -1), (x + 5, -1), (x + 4.5, 1.6), (x + .5, 1.6)], '#141210'))
    g.append(_line([(-55, -9), (-30, -7.5), (10, -8.5), (34, -10.5), (55, -11.5)], 1, '#6a645e', .7))
    upper = [(-56, -13), (-58.5, -20), (-54, -28), (-42, -34), (-26, -40), (-12, -48), (-6, -64), (-2, -82), (6, -88), (24, -88), (42, -86),
             (52, -80), (54, -56), (56, -32), (55, -16)] + top[::-1][1:-1]
    g.append(path(smooth_d(upper, k=.3), lg(art, [(0, '#d09a5a'), (.5, '#a8692e'), (1, '#6a3e16')], (0, -88), (0, -12))))
    g.append(path(smooth_d([(-56, -13), (-58.5, -20), (-54, -28), (-44, -32), (-38, -26), (-38, -12)], k=.4),
                  lg(art, [(0, '#6a5e54'), (1, '#2e2722')], (-58, -32), (-38, -12))))                            # toe bumper
    g.append(_line([(-36, -12), (-34, -24), (-30, -36)], 1.4, '#4a2a10', .6))
    g.append(_line([(20, -14), (24, -40), (30, -60)], 1.4, '#5a3414', .5))
    g.append(_stitch([(23, -14), (27, -40), (33, -60)], '#f0d0a0', .45))
    for y in (-50, -58):
        g.append(_line([(12, y + 2), (30, y), (52, y + 1)], 1.6, '#6a3e16', .35))
    g.append(path(smooth_d([(-2, -82), (8, -90), (28, -91), (46, -88), (54, -82), (48, -80), (28, -84), (6, -83)], k=.4), '#4a2a10'))   # collar
    g.append(ellipse(26, -87, 18, 3.4, '#1e0e04'))
    g.append(path(smooth_d([(-22, -38), (-8, -48), (-2, -66), (0, -86), (6, -93), (12, -88), (8, -66), (-2, -42), (-14, -34)], k=.4), '#c08448'))   # tongue
    g += _laces((-10, -40), (9, -80), (-18, -38), (2, -78), 7, '#e8343a', '#c9ced6', 1.9, 1.3)
    for x, y in ((4, -85), (11, -86)):
        g.append(path(band_d(x, y, 2.2, 1.2, 180, 360), '#9aa2ae'))
    return [group(g, FAM)]


def flat_shoe(art):
    # a ballet flat: a low slipper with a thin sole, a rounded toe, the wide opening and a small bow at the throat
    g = [_ground(art, -52, 52)]
    top = [(-52, -6), (-44, -4), (-30, -3.5), (10, -3.5), (40, -4.5), (53, -6)]
    bot = [(-53, -2.5), (-44, -.8), (-30, 0), (10, 0), (40, 0), (53, -1)]
    g.append(_sole_band(art, top, bot, '#3a3a44', '#16161c'))
    upper = [(-52, -6), (-55, -9), (-56, -14), (-54, -19), (-49, -24), (-41, -27.5), (-26, -31), (-12, -33), (4, -29), (26, -28), (44, -30), (53.5, -27), (54.5, -8)] + top[::-1][1:-1]
    g.append(path(smooth_d(upper, k=.35), lg(art, [(0, '#7a94ea'), (.5, '#2f4aa8'), (1, '#1a2a70')], (0, -33), (0, -4))))
    g.append(path(smooth_d([(-12, -32.5), (8, -33.5), (30, -34), (47, -32.5), (51, -28.5), (32, -27.5), (8, -27)], k=.5), '#14183a'))
    g.append(path(smooth_d([(-2, -30), (20, -31.6), (43, -31), (45, -29), (22, -28.4), (0, -28)], k=.5), '#e8d6bc'))
    g.append(_line([(-12, -27.4), (8, -27), (30, -27.5), (51, -28.5)], 1.6, '#8aa0f0', .7))
    g.append(_line([(-36, -5), (-40, -16), (-44, -25)], 1.3, '#141a50', .45))
    g.append(_stitch([(-46, -7.4), (-20, -5.4), (20, -5.4), (48, -7)], '#8aa0f0', .5))
    for sx in (-1, 1):
        g.append(path(smooth_d([(-14, -32), (-14 + sx * 8, -37), (-14 + sx * 9, -28)], k=.6), art.ball(M('#ff8aaa'))))
    g.append(circle(-14, -32, 2.6, art.ball(M('#ff6a90'))))
    g.append(_line([(-54, -14), (-50, -21), (-40, -26)], 1.8, '#ffffff', .55))
    return [group(g, 'translate(64 96) rotate(-9) scale(1.04)')]


def high_heel(art):
    # a red patent pump; the heel as tall as the shoe is long / 2.5, the stiletto growing out of the back of the sole
    g = [_ground(art, -56, -14), ellipse(50, 1, 6, 2.4, art.rad([(0, '#3a2a1a', .4), (1, '#3a2a1a', 0)]))]
    far = [(-18, -26), (0, -34), (20, -47), (40, -59), (54, -66)]
    near = [(-16, -22), (2, -30), (22, -43), (42, -55), (56, -61)]
    body = [(-58, -5), (-57.5, -11), (-51, -17), (-38, -21.5), (-20, -26)] + far[1:] + [(58, -64), (58.5, -52), (56.5, -36), (54.5, -16), (53.5, 0), (47.5, 0),
            (46.5, -12), (44, -30), (40, -43), (30, -37), (12, -21), (-6, -5), (-22, 0), (-40, 0), (-54, -1.5)]
    g.append(path(smooth_d(body, k=.3), lg(art, [(0, '#ff7a86'), (.35, '#e8203a'), (1, '#8a0a1a')], (0, -66), (0, -2))))
    g.append(_line([(-57, -3), (-54, -1), (-40, 0), (-22, 0), (-6, -5), (12, -21), (30, -37), (40, -43)], 2.6, '#5a0812', .8))
    g.append(rect(47.3, -3.4, 6.4, 3.6, 1.2, '#1a1214'))
    g.append(path(smooth_d(far + near[::-1], k=.4), lg(art, [(0, '#5a0812'), (1, '#b81a2c')], (0, -66), (0, -22))))
    g.append(path(smooth_d([(-12, -23.5), (4, -31), (24, -44), (44, -56), (55, -62), (42, -53), (22, -40), (2, -27)], k=.4), '#f2dccc'))
    g.append(_line(near, 1.4, '#ff9aa6', .7))
    g.append(_line([(-57, -12), (-50, -18), (-36, -22)], 2, '#ffffff', .75))
    g.append(spec(art, -44, -15, 10, 2.8, -12, .8))
    g.append(_line([(48, -20), (50, -4)], 1.2, '#ffffff', .35))
    return [group(g, FAM)]


def womans_sandal(art):
    # a heeled sandal: the footbed seen clearly from a little above, one toe band, a slim heel, an ankle strap
    # with a buckle (its far half behind the ankle, its near half in front)
    g = [_ground(art, -56, -14), ellipse(50, 1, 6, 2.4, art.rad([(0, '#3a2a1a', .4), (1, '#3a2a1a', 0)]))]
    gold = lg(art, [(0, '#fff2b0'), (.5, '#e8b030'), (1, '#9a6a10')], (0, -80), (0, 0))
    edge = '#8a5a0a'
    g.append(path(poly_d(ell_band(42, -62, 13, 4.5, 5.4, 180, 360)), edge))
    far = [(-58, -16), (-40, -17), (-22, -17), (-6, -21), (10, -30), (26, -41), (42, -48), (57, -50)]
    near = [(-57, -7), (-40, -6.5), (-22, -6.5), (-8, -11), (8, -21), (24, -32), (40, -40), (57, -42)]
    under = [(-56, -.5), (-40, 0), (-22, 0), (-8, -4), (8, -13.5), (24, -25), (40, -32)]
    heel = [(57, -42), (56.5, -34), (55, -20), (54, -6), (54, 0), (47.5, 0), (46.5, -8), (44.5, -22), (40, -32)]
    g.append(path(smooth_d([far[0]] + near + heel[1:] + under[::-1], k=.25), lg(art, [(0, '#c08040'), (1, '#6a4018')], (0, -60), (0, 2))))
    g.append(path(smooth_d(far + near[::-1], k=.3), lg(art, [(0, '#fff6e4'), (1, '#e8c898')], (0, -62), (0, -4))))
    g.append(rect(47.5, -3.4, 6.5, 3.6, 1.2, '#3a2a1a'))
    band = [(-53, -7), (-55, -16), (-50, -26), (-38, -30), (-25, -28), (-19, -20), (-19, -11), (-22, -6)]
    g.append(path(smooth_d([(x + .8, y + 1.6) for x, y in band], k=.4), edge))
    g.append(path(smooth_d(band, k=.4), gold))
    g.append(path(smooth_d([(-48, -8), (-47, -17), (-38, -22), (-28, -20), (-26, -8)], k=.4), '#7a4a06', .3))
    g.append(_line([(-51, -19), (-42, -27), (-30, -26)], 2.4, '#ffffff', .6))
    g.append(_line([(56, -43), (57, -54), (53, -62)], 6.4, edge))
    g.append(_line([(55, -43), (56, -54), (52, -62)], 5.4, gold))
    g.append(path(poly_d(ell_band(42, -62, 13, 4.5, 6, 0, 180)), gold))
    g.append(rect(25, -65, 9, 10, 2, art.ball(STEEL)))
    g.append(rect(27.8, -62.6, 3.4, 5.2, .9, '#6a4a10'))
    return [group(g, FAM)]


def womans_boot(art):
    # a knee-high boot: a slight block heel, the shaft narrow at the ankle and fuller at the calf, a side zip
    m = M('#9a5a2a', '#e8b07a')
    g = [_ground(art, -54, 50)]
    bot = [(-55, -3), (-46, -.5), (-30, 0), (-8, 0), (10, -3), (30, -9), (34, 0), (50, 0)]
    top = [(-55, -7), (-46, -4.5), (-30, -4), (-8, -4), (10, -7), (30, -13), (50, -13)]
    g.append(_sole_band(art, top, bot, '#3a2010', '#140a04'))
    g.append(_line([(36, -6.5), (50, -6.5)], .9, '#6a4a30', .5))
    upper = [(-55, -7), (-56.5, -13), (-52, -20), (-40, -25), (-22, -30), (-8, -36), (4, -48), (9, -62), (6, -80), (1, -100), (2, -114), (8, -119), (30, -121),
             (52, -119), (57, -112), (60, -92), (55, -70), (47, -52), (48, -32), (50, -13)] + top[::-1][1:-1]
    g.append(path(smooth_d(upper, k=.3), lg(art, [(0, '#c88048'), (.5, '#9a5a2a'), (1, '#5a2e12')], (2, 0), (58, 0))))
    g.append(path(smooth_d(upper, k=.3), lg(art, [(0, '#ffffff', .18), (.4, '#ffffff', 0), (1, '#000000', .18)], (0, -120), (0, -4))))
    g.append(ellipse(30, -117, 24, 3.4, '#2a1408'))
    g.append(path(poly_d(strip_pts(smooth_pts([(6, -116), (30, -113.6), (54, -116)], 4, closed=False), 1.4)), '#e8b07a', .6))
    g.append(_line([(36, -14), (38, -50), (40, -80), (40, -112)], 2, '#e8c050'))
    g.append(_line([(37.6, -14), (39.6, -50), (41.6, -80), (41.6, -112)], .8, '#8a6a10'))
    for y, k in ((-50, 1), (-57, .8)):
        g.append(_line([(8, y), (24, y + 3), (46, y + 1)], 2 * k, '#4a240c', .35))
    g.append(_line([(-36, -6), (-40, -16), (-44, -24)], 1.4, '#4a240c', .6))
    g.append(_line([(-55, -13), (-50, -19), (-40, -24)], 1.8, '#ffffff', .55))
    g.append(_line([(10, -110), (12, -80), (10, -60)], 2.4, '#ffffff', .18))
    return [group(g, 'translate(64 108) rotate(-9) scale(.82)')]


def ballet_shoes(art):
    out = []
    pink = M('#ffb4cc', '#fff0f5')
    # two satin pointe shoes hanging by their ribbons from one knot
    out.append(path(poly_d(strip_pts(smooth_pts([(64, 8), (50, 20), (38, 38)], 6, closed=False), 4)), '#ff8ab0'))
    out.append(path(poly_d(strip_pts(smooth_pts([(64, 8), (80, 22), (90, 40)], 6, closed=False), 4)), '#ff8ab0'))
    for cx, rot, dark in ((44, 12, False), (86, -10, True)):
        shoe = tf([(28, 40), (44, 34), (58, 40), (58, 84), (52, 110), (44, 116), (36, 110), (30, 84)], cx - 43, 0, 1, rot, (43, 70))
        m = M('#ff9ab8', '#ffe8f0') if not dark else M('#f58aaa', '#ffd8e4')
        out += solid(art, shoe, m, hl=.45, lc=(.35, .25), r=.85, edge=.35)
        inside = tf([(32, 42), (44, 37), (55, 42), (52, 64), (44, 70), (36, 64)], cx - 43, 0, 1, rot, (43, 70))
        out.append(path(smooth_d(inside, k=.7), lg(art, [(0, '#c8607a'), (1, '#ffd0de')], inside[0], inside[4])))
        out += fold(art, tf([(38, 86), (44, 100), (44, 112)], cx - 43, 0, 1, rot, (43, 70)), 1.6, '#c0507a', .35)
    out.append(path(poly_d(strip_pts(smooth_pts([(64, 8), (60, 22), (54, 34)], 6, closed=False), 3.4, 2)), '#ff7aa4'))
    out.append(path(poly_d(strip_pts(smooth_pts([(64, 8), (70, 22), (76, 30)], 6, closed=False), 3.4, 2)), '#ff7aa4'))
    out.append(ellipse(64, 9, 5, 4, art.ball(M('#ff8ab0'))))
    return out


def hair_pick(art):
    out = [shadow(art, 64, 120, 30, 4, .2)]
    g = []
    # an afro pick, slightly turned: seven long, thick black tines with rounded tips and clear gaps (the part
    # that makes it a pick) set into ONE red piece: the bar and the grip below it, with a centred oval hole
    for i in range(7):
        x = -30 + i * 10
        top = -58 + abs(i - 3) * 2
        g.append(path(capsule_d((x, 0), (x * 1.06, top), 3.6, 2.6), side_gradient(art, BLACK, (x, 0), (x * 1.06, top), 3.6)))
        g.append(rect(x - 2, top + 4, 1.6, -top - 8, .8, '#8a929e', .6))
    rm = M('#e8303a', '#ffb0a8')
    body = [(-38, -9), (0, -12), (38, -9), (39, 3), (24, 7), (25, 28), (16, 50), (0, 55), (-16, 50), (-25, 28), (-24, 7), (-39, 3)]
    hole = ellipse_pts(0, 29, 9, 12, 16)[::-1]
    g.append(path(smooth_d(body, k=.5) + smooth_d(hole, k=.6), art.ball(rm, .38, .25, .85)))
    g.append(path(smooth_d([(-36, -7.5), (0, -10.5), (36, -7.5), (35, -5), (0, -8), (-35, -5)], k=.5), WHITE, .45))
    g.append(spec(art, -16, 22, 3.6, 9, 8, .55))
    g.append(path(smooth_d(ellipse_pts(0, 29, 9, 12, 16, a0=190, a1=350) + ellipse_pts(0, 31.5, 8.6, 10, 10, a0=350, a1=190), k=.5), '#9a1222'))
    out.append(group(g, 'translate(64 66) rotate(-14) scale(1.02)'))
    return out


def crown(art):
    out = [shadow(art, 64, 112, 50, 6, .25)]
    gold = GOLD
    # one gold crown: a curved band and five points rising from it, seen a little from above
    pts = [(14, 98), (12, 40), (36, 66), (50, 30), (64, 60), (78, 30), (92, 66), (116, 40), (114, 98), (64, 108)]
    body = [(14, 98), (13, 72), (12, 42), (24, 54), (36, 64), (44, 46), (50, 32), (57, 46), (64, 58), (71, 46), (78, 32), (85, 46),
            (92, 64), (104, 54), (116, 42), (115, 72), (114, 98), (90, 104), (64, 106), (38, 104)]
    out.append(path(smooth_d(body, k=.35), art.ball(gold, .38, .3, .85)))
    out.append(glass(art, smooth_pts(body, 5), '#fff2a0', hl=.45, dots=1, edge=.3))
    # the band across the bottom (a rounded rim), its jewels, and balls on the points
    band = smooth_pts([(13, 82), (64, 90), (115, 82)], 6, closed=False) + smooth_pts([(114, 98), (64, 107), (14, 98)], 6, closed=False)
    out.append(path(poly_d(band), lg(art, [(0, '#fff6c0'), (.4, '#ffd23a'), (1, '#c87a06')], (0, 80), (0, 107))))
    for x, y, c in ((34, 94, '#2f7ae8'), (64, 98.5, '#e8203a'), (94, 94, '#2fbf5a')):
        out.append(circle(x + 1, y + 1.5, 7.6, '#8a5206', .4))
        out += gem_dot(art, x, y, 7, c)
    for x, y in ((12, 38), (50, 28), (78, 28), (116, 38)):
        out.append(circle(x, y, 6, art.ball(gold)))
        out.append(circle(x - 1.8, y - 2, 1.6, WHITE, .9))
    out.append(circle(65, 72, 9, '#8a5206', .4))
    out += gem_dot(art, 64, 70, 8.5, '#e8203a')
    return out


def womans_hat(art):
    straw = M('#f2c86a', '#fff4c8')
    out = [shadow(art, 64, 104, 56, 6, .22)]
    # the wide brim (an ellipse seen from slightly above), the crown dome, a pink ribbon with a bow and a flower
    out.append(ellipse(64, 84, 60, 20, art.ball(straw, .4, .25, .75)))
    out.append(ellipse(64, 81, 38, 11, deeper(straw['base'], .25), .35))
    crown_ = [(30, 82), (32, 56), (46, 40), (64, 36), (82, 40), (96, 56), (98, 82), (64, 90)]
    out += solid(art, crown_, straw, hl=.35, lc=(.38, .25), r=.85, edge=.3)
    rib = smooth_pts([(30, 68), (64, 74), (98, 68)], 6, closed=False) + smooth_pts([(98, 80), (64, 88), (30, 80)], 6, closed=False)
    out.append(path(poly_d(rib), lg(art, [(0, '#ff9ab8'), (1, '#e0507a')], (0, 66), (0, 88))))
    for k in range(5):
        x, y = polar(84, 78, 5, k * 72 - 90)
        out.append(circle(x, y, 4.6, art.ball(M('#ffffff'))))
    out.append(circle(84, 78, 3, art.ball(M('#ffc21e'))))
    out.append(glass(art, ellipse_pts(64, 84, 60, 20), '#fff4c8', element=lambda f: ellipse(64, 84, 60, 20, f), hl=0, edge=.3, dots=0))
    return out


def top_hat(art):
    out = [shadow(art, 64, 108, 56, 7, .25)]
    blk = BLACK
    # the curled brim, the tall slightly flaring crown, a red band
    out.append(ellipse(64, 92, 56, 15, lg(art, [(0, '#5a606a'), (.5, '#2a2e35'), (1, '#0c0d10')], (8, 77), (120, 107))))
    out.insert(1, ellipse(64, 95, 56, 15, '#0c0d10'))
    body = [(30, 18)] + [(34, 90)] + ellipse_pts(64, 90, 30, 9, 20, a0=180, a1=0)[1:-1][::-1] + [(94, 90), (98, 18)]
    body = [(30, 20), (34, 90)] + ellipse_pts(64, 90, 30, 9, 20, a0=180, a1=0)[1:-1] + [(94, 90), (98, 20)]
    out.append(path(poly_d(body), art.tube(blk, 30, 0, 98, 0, user=True)))
    out.append(ellipse(64, 20, 34, 9, lg(art, [(0, '#6e737c'), (1, '#2a2e35')], (30, 11), (98, 29))))
    band = [(33, 72), (95, 72)] + ellipse_pts(64, 86, 30.6, 9, 20, a0=0, a1=180)[1:-1] + [(33.4, 86)]
    band = [(32.6, 74)] + ellipse_pts(64, 74, 31.4, 9, 20, a0=0, a1=180)[::-1][1:-1] + [(95.4, 74), (95, 86)] + \
        ellipse_pts(64, 86, 30.8, 9, 20, a0=0, a1=180)[1:-1] + [(33.2, 86)]
    out.append(path(poly_d(band), art.tube(M('#e8303a'), 32, 0, 96, 0, user=True)))
    out.append(glass(art, body, '#8a929e', hl=.35, dots=1, edge=.2))
    return out


def graduation_cap(art):
    out = [shadow(art, 64, 112, 40, 6, .25)]
    # the skull cap below, the square board seen in three-quarter view, the gold tassel hanging on the right
    cap = [(34, 56), (34, 92)] + ellipse_pts(64, 92, 30, 12, 20, a0=180, a1=0)[1:-1] + [(94, 92), (94, 56)]
    out.append(path(poly_d(cap), art.tube(BLACK, 34, 0, 94, 0, user=True)))
    board = [(64, 26), (122, 46), (64, 70), (6, 46)]
    out.append(path(poly_d([(x, y + 5) for x, y in board]), '#0c0d10'))
    out.append(path(poly_d([(6, 46), (64, 70), (122, 46), (122, 51), (64, 75), (6, 51)]), lg(art, [(0, '#3a3f48'), (1, '#14171c')], (6, 0), (122, 0))))
    out.append(path(poly_d(board), lg(art, [(0, '#5a606a'), (.5, '#2a2e35'), (1, '#1a1d22')], (20, 30), (110, 64))))
    out.append(glass(art, board, '#8a929e', hl=.3, dots=0, edge=.2))
    out.append(circle(64, 47, 3.4, art.ball(GOLD)))
    out.append(path(poly_d(strip_pts(smooth_pts([(64, 47), (96, 52), (108, 58), (110, 66)], 6, closed=False), 2.4)), '#e8b020'))
    tas = [(106, 64), (114, 64), (116, 92), (104, 92)]
    out.append(path(smooth_d(tas, k=.3), lg(art, [(0, '#fff2a0'), (1, '#c88a10')], (104, 0), (116, 0))))
    for x in (107, 110, 113):
        out.append(path(poly_d(strip_pts([(x, 72), (x, 90)], 1)), '#a87010', .6))
    out.append(circle(110, 64, 4, art.ball(GOLD)))
    return out


def billed_cap(art):
    m = M('#2f6fe0', '#bcd4ff')
    out = [shadow(art, 64, 108, 54, 6, .22)]
    # the bill, pointing to the front left (we see its top and its thick edge)
    bill = [(8, 86), (20, 74), (52, 70), (62, 82), (48, 94), (20, 96)]
    out.append(path(''.join(smooth_d([(x + .6 * t, y + t) for x, y in bill], k=.6) for t in (1, 2, 3, 4)), '#173a8a'))
    out += solid(art, bill, M('#2a62d0'), hl=.35, lc=(.3, .3), r=.85, edge=.3, k=.6)
    # the crown of six panels: one dome, the seams carved by soft creases, the button on top, the eyelets
    dome = [(30, 84), (32, 56), (48, 36), (74, 28), (100, 36), (116, 58), (118, 84), (96, 92), (64, 92), (40, 90)]
    out += solid(art, dome, m, hl=.45, lc=(.35, .25), r=.85)
    sm = soft(m)
    out += fold(art, [(74, 30), (64, 56), (50, 88)], 2, sm['deep'], .35)
    out += fold(art, [(74, 30), (90, 58), (96, 90)], 2, sm['deep'], .35)
    out.append(ellipse(74, 29, 6, 3.4, art.ball(m)))
    out.append(circle(56, 52, 1.8, sm['deep'], .7))
    out.append(circle(98, 54, 1.8, sm['deep'], .7))
    out += fold(art, [(32, 84), (64, 90), (116, 84)], 2.4, sm['deep'], .4)
    return out


def military_helmet(art):
    m = M('#6a8a3a', '#d0e0a0')
    out = [shadow(art, 64, 104, 56, 6, .25)]
    # the chin strap behind, the dome with its flared rim, a few camouflage patches carved in by tone
    out.append(path(smooth_d([(26, 84), (40, 110), (88, 110), (102, 84), (96, 86), (84, 104), (44, 104), (32, 86)], k=.6), '#4a3a20'))
    dome = [(8, 88), (14, 80), (22, 50), (40, 28), (64, 22), (88, 28), (106, 50), (114, 80), (120, 88), (100, 94), (64, 96), (28, 94)]
    out += solid(art, dome, m, hl=.4, lc=(.38, .25), r=.85)
    sm = soft(m)
    for x, y, rx, ry, a in ((44, 46, 10, 6, -20), (78, 40, 12, 6, 10), (62, 66, 11, 7, 0), (94, 70, 9, 6, 30), (32, 72, 8, 5, 10)):
        out.append(ellipse(x, y, rx, ry, '#4a5e26', .55, a))
    out.append(path(smooth_d([(8, 88), (28, 86), (64, 88), (100, 86), (120, 88), (100, 95), (64, 97), (28, 95)], k=.6),
                    lg(art, [(0, sm['light']), (1, sm['deep'])], (0, 84), (0, 97))))
    return out


def rescue_helmet(art):
    out = [shadow(art, 64, 106, 56, 6, .22)]
    dome = [(10, 90), (16, 82), (22, 52), (40, 30), (64, 24), (88, 30), (106, 52), (112, 82), (118, 90), (100, 96), (64, 98), (28, 96)]
    out.append(path(smooth_d([(x - .8, y - .8) for x, y in dome]), '#8a96a8', .6))
    out += solid(art, dome, dict(WHITEP, shade='#b4c0d0', deep='#7a8aa0'), hl=.5, dots=1, lc=(.38, .25), r=.85)
    out += fold(art, [(64, 26), (64, 54), (64, 86)], 3, '#9aa3b0', .25)
    # the red cross, slightly curved to the dome
    cr = [(56, 44), (72, 44), (72, 56), (84, 56), (84, 70), (72, 70), (72, 84), (56, 84), (56, 70), (44, 70), (44, 56), (56, 56)]
    out.append(path(poly_d(cr), lg(art, [(0, '#ff5a5a'), (1, '#c81a2a')], (44, 44), (84, 84))))
    out.append(path(smooth_d([(10, 90), (30, 88), (64, 90), (98, 88), (118, 90), (100, 97), (64, 99), (28, 97)], k=.6),
                    lg(art, [(0, '#e8eef6'), (1, '#7a8aa0')], (0, 86), (0, 99))))
    return out


# ---------------------------------------------------------------- beads, lipstick, ring

def prayer_beads(art):
    out = [shadow(art, 64, 118, 30, 4, .18)]
    wood = M('#b8743a', '#f0c890')
    n = 22
    for i in range(n):
        a = 120 + i * 300 / (n - 1)
        x, y = 64 + 38 * math.cos(math.radians(a)), 50 + 38 * math.sin(math.radians(a))
        out.append(circle(x + .8, y + 1.4, 6.2, '#3a1a08', .2))
        out.append(circle(x, y, 6.2, art.ball(wood, .35, .3, .8)))
    # the two ends of the strand come down together into the guru bead, the tassel hangs from it
    for a in (120, 60):
        x0, y0 = 64 + 38 * math.cos(math.radians(a)), 50 + 38 * math.sin(math.radians(a))
        x, y = lerp((x0, y0), (64, 96), .48)
        out.append(circle(x + .8, y + 1.4, 6.2, '#3a1a08', .2))
        out.append(circle(x, y, 6.2, art.ball(wood, .35, .3, .8)))
    out.append(circle(64, 96, 7.5, art.ball(M('#8a4a22'), .35, .3, .8)))
    tas = [(58, 102), (70, 102), (76, 122), (52, 122)]
    out.append(path(smooth_d(tas, k=.3), lg(art, [(0, '#ff6a5a'), (1, '#b81a2a')], (52, 0), (76, 0))))
    for x in (58, 64, 70):
        out.append(path(poly_d(strip_pts([(x, 108), (x + (x - 64) * .3, 121)], 1)), '#8a0a18', .5))
    out.append(rect(57, 100, 14, 5, 2, art.ball(GOLD)))
    return out


def lipstick(art):
    out = [shadow(art, 64, 120, 22, 4, .25)]
    # the case (black lacquer base, gold sleeve), the red bullet cut at a slant
    out += cylinder(art, 64, 70, 116, 20, 6, BLACK, hl=.4, dots=1)
    out += cylinder(art, 64, 54, 72, 17, 5, GOLD, hl=.4, dots=1)
    bullet = [(50, 56), (50, 30), (60, 16), (76, 26), (78, 30), (78, 56)]
    out.append(path(poly_d([(50, 56), (50, 32)] + bezier_pts((50, 32), (52, 18), (66, 14), (78, 24), 10)[1:] + [(78, 56)]),
                    art.tube(M('#e8203a'), 50, 0, 78, 0, user=True)))
    out.append(path(poly_d(bezier_pts((50, 32), (52, 18), (66, 14), (78, 24), 10) + [(78, 30), (64, 36)]),
                    lg(art, [(0, '#ff8a90'), (1, '#c01428')], (50, 14), (78, 36))))
    out.append(ellipse(64, 56, 14, 4, '#7a0812', .3))
    return out


def ring(art):
    out = [shadow(art, 64, 116, 40, 5, .22)]
    # the gold band seen in perspective (its far side thinner, inside darker), the claw setting and the diamond
    out.append(ellipse(64, 82, 44, 30, lg(art, [(0, '#fff6c0'), (.3, '#ffd23a'), (.7, '#e09a0a'), (1, '#8a5206')], (20, 52), (108, 112))))
    out.append(ellipse(64, 80, 34, 22, lg(art, [(0, '#8a5206'), (.5, '#c87a06'), (1, '#ffe27a')], (30, 58), (98, 102))))
    out.append(ellipse(64, 83.5, 33, 21, '#00000000' if False else WHITE, 0))
    inner = ellipse_pts(64, 84, 32, 20, 40)
    out.append(path(poly_d(inner), '#f3efe6', 0))
    out.append(ellipse(64, 84, 32, 20, art.rad([(0, '#ffffff', 0), (1, '#ffffff', 0)])))
    # cut the inside: draw it again as the ring with a hole (nonzero: outer clockwise, inner counter-clockwise)
    out = [shadow(art, 64, 116, 40, 5, .22)]
    d = (f'M108 82A44 30 0 1 1 20 82A44 30 0 1 1 108 82Z'
         f'M97 85A33 21 0 1 0 31 85A33 21 0 1 0 97 85Z')
    out.append(path(d, lg(art, [(0, '#fff6c0'), (.3, '#ffd23a'), (.7, '#e09a0a'), (1, '#8a5206')], (20, 52), (108, 112))))
    # the inner wall of the far side (in shade) and a bright rim along the near edge
    out.append(path(smooth_d([(31, 84), (40, 68), (64, 62), (88, 68), (97, 84), (88, 72), (64, 66), (40, 72)], k=.7), '#a86a06', .55))
    out.append(path(band_d(64, 82, 41, 2.4, 150, 220), WHITE, .55))
    out.append(spec(art, 34, 98, 8, 3, 35, .6))
    # setting
    out.append(path(poly_d([(54, 58), (74, 58), (70, 66), (58, 66)]), lg(art, [(0, '#fff2b0'), (1, '#b07a10')], (54, 0), (74, 0))))
    T, G, culet = (52, 76), (40, 88), (64, 62)
    dia = [(50, 24), (78, 24), (90, 38), (64, 62), (38, 38)]
    out.append(path(poly_d(dia), lg(art, [(0, '#e8fbff'), (.5, '#8fdcff'), (1, '#1f7fcc')], (38, 24), (90, 62))))
    out.append(path(poly_d([(50, 24), (78, 24), (90, 38), (38, 38)]), lg(art, [(0, '#ffffff'), (1, '#9adfff')], (38, 24), (90, 38))))
    for a, b in (((50, 24), (54, 38)), ((64, 24), (64, 38)), ((78, 24), (74, 38))):
        out.append(path(poly_d([a, b, (64, 62)]), '#3aa2e6', .25))
    out.append(path(poly_d([(38, 38), (54, 38), (64, 62)]), WHITE, .35))
    out.append(path(poly_d([(74, 38), (90, 38), (64, 62)]), '#15609e', .35))
    out.append(sparkle(46, 30, 7))
    return out


DRAW = {
    '1faad': folding_fan, '1f45b': purse, '1f45c': handbag, '1f45d': clutch, '1f6cd': shopping_bags, '1f392': backpack,
    '1fa74': thong_sandal, '1f45e': mans_shoe, '1f45f': running_shoe, '1f97e': hiking_boot, '1f97f': flat_shoe,
    '1f460': high_heel, '1f461': womans_sandal, '1fa70': ballet_shoes, '1f462': womans_boot, '1faae': hair_pick,
    '1f451': crown, '1f452': womans_hat, '1f3a9': top_hat, '1f393': graduation_cap, '1f9e2': billed_cap,
    '1fa96': military_helmet, '26d1': rescue_helmet, '1f4ff': prayer_beads, '1f484': lipstick, '1f48d': ring,
}
