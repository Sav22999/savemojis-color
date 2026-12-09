"""SavEmojis Color 3D (style B) — objects: fan, bags, shoes, hats, beads, lipstick and ring
(🪭 👛 👜 👝 🛍️ 🎒 🩴 👞 👟 🥾 🥿 👠 👡 🩰 👢 🪮 👑 👒 🎩 🎓 🧢 🪖 ⛑️ 📿 💄 💍).

Shoes are seen from the side with the toe on the left (the light from the top left falls on the toe and the
vamp); bags and hats in a gentle three-quarter view. Each piece of leather, fabric or straw is one silhouette with
one volume; soles, straps and trims are the real separate parts they are."""

from sets3d_b._objects_k import *  # noqa: F401,F403


def gem_dot(art, x, y, r, col):
    m = M(col)
    return [circle(x, y, r, art.ball(m, .35, .3, .8)), circle(x - r * .35, y - r * .38, r * .28, WHITE, .85)]


# ---------------------------------------------------------------- fan and bags

def folding_fan(art):
    out = [shadow(art, 64, 116, 26, 4, .2)]
    cx, cy = 64, 104
    R, r0 = 92, 22
    a0, a1 = 200, 340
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
        band.append(polar(cx, cy, R - 4, a0 + (a1 - a0) * k / (n * 2)))
    inner = [polar(cx, cy, R - 14, a0 + (a1 - a0) * k / (n * 2)) for k in range(n * 2, -1, -1)]
    out.append(path(poly_d(band + inner), '#ffd23a', .55))
    for i in range(3):
        a = a0 + 30 + i * 40
        x, y = polar(cx, cy, 62, a)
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
    frame = smooth_pts([(18, 52), (40, 44), (64, 42), (88, 44), (110, 52)], 6, closed=False)
    out.append(path(poly_d(strip_pts(frame, 6)), lg(art, [(0, '#fff6c0'), (.5, '#ffc21e'), (1, '#b07a10')], (0, 40), (0, 52))))
    for x in (58, 70):
        out.append(circle(x, 36, 6, art.ball(GOLD)))
        out.append(circle(x - 2, 34, 1.6, WHITE, .85))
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


def mans_shoe(art):
    m = M('#8a4a22', '#e8b07a')
    out = [shadow(art, 64, 104, 58, 6, .28)]
    out.append(_sole(art, [(8, 92), (20, 90), (116, 90), (120, 96), (118, 104), (90, 104), (88, 100), (20, 101), (10, 98)], '#3a2418'))
    upper = [(8, 92), (10, 82), (22, 74), (44, 66), (60, 56), (76, 52), (102, 50), (116, 54), (120, 72), (118, 94), (60, 95),
             (20, 96)]
    out += solid(art, upper, m, hl=.45, dots=1, lc=(.3, .3), r=.85)
    # the opening (the inside of the shoe), the lacing over the instep, the toe cap seam and the heel counter
    out.append(path(smooth_d([(74, 56), (90, 50), (112, 50), (114, 56), (92, 58)], k=.6), lg(art, [(0, '#2a1408'), (1, '#5a3418')], (0, 50), (0, 58))))
    out.append(path(smooth_d([(46, 68), (62, 58), (76, 56), (72, 66), (54, 74)], k=.6), lg(art, [(0, '#a8602e'), (1, '#6a3414')], (46, 56), (76, 74))))
    for i in range(4):
        x, y = 52 + i * 6, 70 - i * 3.6
        out.append(path(poly_d(strip_pts([(x - 4, y - 2), (x + 4, y + 3)], 1.8)), '#f0e0c8'))
    out += fold(art, [(30, 72), (34, 84), (30, 94)], 2, '#3a1808', .35)
    out += fold(art, [(96, 54), (98, 74), (96, 92)], 2, '#3a1808', .3)
    out.append(spec(art, 22, 80, 7, 3, -20, .6))
    return out


def running_shoe(art):
    out = [shadow(art, 64, 106, 58, 6, .25)]
    # the thick white foam sole with its grey tread
    out.append(_sole(art, [(6, 88), (20, 84), (110, 84), (122, 88), (120, 104), (20, 104), (8, 98)], '#7a828e'))
    out.append(path(smooth_d([(6, 86), (20, 82), (110, 82), (122, 86), (121, 97), (20, 98), (8, 94)], k=.5),
                    lg(art, [(0, '#ffffff'), (.7, '#eef1f5'), (1, '#b8c0cc')], (0, 82), (0, 98))))
    upper = [(6, 86), (10, 74), (28, 66), (50, 56), (66, 42), (84, 36), (104, 36), (116, 44), (122, 64), (122, 86), (60, 86),
             (20, 87)]
    out += solid(art, upper, M('#3a8cf0', '#c4dcff'), hl=.4, lc=(.35, .3), r=.85)
    # the mesh toe, the collar opening with its padding, the laces, two side stripes
    out.append(path(smooth_d([(8, 84), (12, 74), (30, 66), (38, 76), (30, 86)], k=.6), '#ffffff', .35))
    out.append(path(smooth_d([(84, 40), (100, 34), (116, 40), (112, 46), (94, 46)], k=.6), lg(art, [(0, '#1a2a4a'), (1, '#3a4a6a')], (0, 34), (0, 46))))
    for i in range(4):
        x, y = 52 + i * 8, 56 - i * 5
        out.append(path(poly_d(strip_pts([(x - 6, y - 3), (x + 4, y + 3)], 2.4)), '#ffffff'))
    for k, col in ((0, '#ffd23a'), (1, '#ff7a3a')):
        st = smooth_pts([(32 + k * 6, 82), (60, 70), (98, 52), (110, 52), (72, 76), (44 + k * 6, 84)], 6)
        out.append(path(poly_d(tf(st, dy=k * 1, s=.95 - k * .1, c=(70, 70))), col, .95))
    out.append(path(poly_d(strip_pts([(10, 92), (120, 92)], 1.4)), '#c8ced8'))
    return out


def hiking_boot(art):
    m = M('#a8692e', '#f0c48a')
    out = [shadow(art, 64, 112, 56, 6, .28)]
    # the chunky lugged sole
    sole = [(6, 96), (20, 92), (116, 92), (122, 100), (120, 112), (20, 112), (8, 106)]
    out.append(_sole(art, sole, '#3a3530'))
    for x in range(14, 120, 12):
        out.append(path(poly_d([(x, 112), (x + 6, 112), (x + 5, 115), (x + 1, 115)]), '#2a2520'))
    upper = [(6, 96), (10, 84), (26, 76), (44, 70), (50, 40), (52, 16), (92, 14), (100, 30), (112, 60), (122, 76), (122, 96), (60, 96),
             (20, 97)]
    out += solid(art, upper, m, hl=.35, lc=(.35, .3), r=.85)
    sm = soft(m)
    # the padded collar, the rubber toe cap, the tongue, metal eyelets and red laces
    out.append(path(smooth_d([(50, 18), (72, 12), (94, 14), (96, 24), (72, 22), (50, 26)], k=.6), lg(art, [(0, '#5a3418'), (1, '#2e1808')], (0, 12), (0, 26))))
    out.append(path(smooth_d([(6, 96), (10, 84), (24, 78), (30, 88), (26, 97)], k=.6), lg(art, [(0, '#6a5a50'), (1, '#3a302a')], (6, 78), (30, 97))))
    out += fold(art, [(50, 40), (56, 60), (52, 74)], 2.2, sm['deep'], .4)
    for i in range(5):
        y = 26 + i * 10
        x = 54 + i * 2.2
        out.append(path(poly_d(strip_pts([(x - 2, y + 4), (x + 18, y)], 2.4)), '#e8343a'))
        out.append(circle(x + 18, y, 2.2, art.ball(STEEL)))
    out += fold(art, [(100, 30), (104, 60), (110, 90)], 2.2, sm['deep'], .35)
    return out


def flat_shoe(art):
    m = M('#2f4aa8', '#b8c8ff')
    sm = soft(m)
    out = [shadow(art, 66, 108, 56, 7, .25)]
    # a ballet flat in three-quarter view from above, toe to the lower left: the thin dark sole showing
    # round the edge, the rounded toe box, the wide opening with the pale insole and the shaded inside of the
    # far wall, the low heel counter at the back, a small bow at the front of the opening
    sole = [(8, 98), (12, 86), (30, 76), (56, 68), (84, 58), (106, 48), (120, 50), (124, 62), (118, 74), (96, 84), (70, 96), (44, 106), (20, 110)]
    out.append(path(smooth_d([(x + 1, y + 5) for x, y in sole], k=.5), lg(art, [(0, '#4a4a52'), (1, '#16161a')], (0, 50), (0, 114))))
    out += solid(art, sole, m, hl=.45, dots=1, lc=(.3, .35), r=.85, k=.5)
    op = ellipse_pts(0, 0, 32, 13, 28)
    op = tf(op, 88, 62, 1, -22, c=(0, 0))
    out.append(path(smooth_d(op, k=.5), lg(art, [(0, '#1e2a5a'), (.3, '#6a5a48'), (.55, '#e8d6bc'), (1, '#fff4e4')], (84, 48), (92, 76))))
    out.append(path(smooth_d(tf(ellipse_pts(0, 0, 32, 13, 28, a0=200, a1=340), 88, 62, 1, -22, c=(0, 0)) +
                             tf(ellipse_pts(0, -6, 28, 8, 20, a0=340, a1=200), 88, 62, 1, -22, c=(0, 0)), k=.5), sm['deep'], .55))
    out.append(path(poly_d(strip_pts(smooth_pts(op + op[:1], 1, closed=False), 1.6)), sm['light'], .7))
    for sx in (-1, 1):
        out.append(path(smooth_d([(54, 76), (54 + sx * 10, 70), (54 + sx * 11, 80)], k=.6), art.ball(M('#ff8aaa'))))
    out.append(circle(54, 76, 3, art.ball(M('#ff6a90'))))
    out.append(spec(art, 22, 92, 8, 2.6, -24, .55))
    return out


def high_heel(art):
    m = M('#e8203a', '#ffa8b0')
    out = [shadow(art, 64, 108, 52, 5, .25)]
    # the stiletto heel, the arched sole and the pointed vamp, as one red patent shoe
    heel = [(98, 72), (112, 72), (108, 106), (104, 106)]
    out.append(path(smooth_d(heel, k=.4), lg(art, [(0, '#c01428'), (1, '#6a0812')], (98, 0), (112, 0))))
    out.append(rect(102.5, 104, 7, 3, 1, '#2a1a1a'))
    out.append(_sole(art, [(6, 96), (30, 94), (60, 86), (84, 66), (102, 56), (118, 54), (118, 60), (104, 64), (86, 76), (62, 96),
                           (30, 100), (8, 99)], '#3a1418'))
    shoe = [(6, 96), (16, 88), (36, 82), (54, 76), (66, 74), (84, 60), (100, 46), (114, 40), (122, 46), (118, 56), (102, 58),
            (86, 68), (62, 92), (30, 97)]
    out += solid(art, shoe, m, hl=.5, dots=1, lc=(.3, .3), r=.85)
    out.append(path(smooth_d([(66, 74), (84, 62), (102, 50), (116, 44), (114, 52), (100, 56), (82, 68), (68, 78)], k=.6),
                    lg(art, [(0, '#3a0a10'), (1, '#8a1a24')], (66, 44), (114, 78))))
    out.append(spec(art, 26, 86, 9, 2.6, -14, .7))
    return out


def ell_band(cx, cy, rx, ry, t, a0, a1):
    """A strap following part of an ellipse (seen at an angle), t thick."""
    return ellipse_pts(cx, cy, rx + t / 2, ry + t / 2, 14, a0=a0, a1=a1) + ellipse_pts(cx, cy, rx - t / 2, max(ry - t / 2, .5), 14, a0=a1, a1=a0)


def womans_sandal(art):
    out = [shadow(art, 64, 110, 54, 5, .25)]
    tan = M('#e8b878', '#fff0d0')
    gold = lg(art, [(0, '#fff2b0'), (.5, '#e8b030'), (1, '#9a6a10')], (0, 34), (0, 100))
    # side view, toe on the left: the heel, the arched sole; the wide strap over the toes; the heel counter
    # rising from the back of the sole to the ankle strap, which wraps round the ankle (its far half behind,
    # its near half in front) and fastens with a buckle; a slim strap joins it to the sole at the instep
    heel = [(98, 72), (112, 70), (110, 106), (102, 106)]
    out.append(path(smooth_d(heel, k=.4), lg(art, [(0, '#c8904a'), (1, '#7a5020')], (98, 0), (112, 0))))
    out.append(rect(101.5, 104, 9, 3, 1, '#3a2a1a'))
    out.append(path(poly_d(ell_band(98, 44, 15, 5, 3.6, 180, 360)), '#9a6a10'))
    sole = [(6, 96), (30, 94), (60, 88), (84, 68), (102, 58), (120, 56), (120, 64), (104, 68), (86, 78), (62, 98), (30, 101), (8, 100)]
    out += solid(art, sole, tan, hl=.3, lc=(.35, .3), r=.9, edge=.3)
    out.append(path(smooth_d([(102, 60), (120, 56), (115, 44), (108, 41), (105, 48)], k=.5), gold))
    out.append(path(smooth_d([(66, 88), (74, 70), (80, 50), (86, 49), (82, 70), (72, 90)], k=.5), gold))
    out.append(path(smooth_d([(8, 96), (14, 80), (30, 72), (46, 76), (48, 92), (30, 95)], k=.6), gold))
    out.append(path(poly_d(ell_band(98, 44, 15, 5, 4.4, 0, 180)), gold))
    out.append(rect(80, 43, 8, 9, 2, art.ball(STEEL)))
    out.append(rect(82.4, 45.4, 3.2, 4.2, 1, '#9a6a10'))
    out.append(spec(art, 22, 82, 7, 2.2, -20, .55))
    return out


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


def womans_boot(art):
    m = M('#9a5a2a', '#e8b07a')
    out = [shadow(art, 64, 114, 52, 5, .28)]
    out.append(path(smooth_d([(94, 96), (110, 96), (108, 114), (96, 114)], k=.4), lg(art, [(0, '#5a3418'), (1, '#2a1408')], (94, 0), (110, 0))))
    out.append(_sole(art, [(10, 104), (30, 100), (100, 98), (110, 100), (110, 104), (40, 108), (12, 110)], '#3a2418'))
    boot = [(10, 104), (16, 94), (34, 88), (58, 80), (66, 60), (64, 12), (108, 10), (110, 50), (112, 100), (60, 102), (30, 106)]
    out += solid(art, boot, m, hl=.45, dots=1, lc=(.4, .3), r=.85)
    sm = soft(m)
    # the top cuff (the opening seen a little from above), a side zip, the ankle crease
    out.append(path(smooth_d([(64, 12), (86, 8), (108, 10), (106, 16), (86, 16)], k=.6), lg(art, [(0, '#2a1408'), (1, '#6a3a1a')], (0, 8), (0, 16))))
    out.append(path(poly_d(strip_pts([(100, 18), (102, 84)], 2.2)), lg(art, [(0, '#fff0b0'), (1, '#b88a20')], (100, 0), (103, 0))))
    out += fold(art, [(64, 70), (80, 72), (100, 70)], 2.4, sm['deep'], .35)
    out += fold(art, [(68, 30), (70, 50), (68, 66)], 2.4, WHITE, .14)
    out.append(spec(art, 24, 94, 7, 2.6, -15, .5))
    return out


def hair_pick(art):
    out = [shadow(art, 64, 120, 30, 4, .2)]
    g = []
    # an afro pick, slightly turned: seven long, thick black tines with rounded tips and clear gaps (the part
    # that makes it a pick), a black bar joining them, and a short red grip with an oval hole
    for i in range(7):
        x = -30 + i * 10
        top = -58 + abs(i - 3) * 2
        g.append(path(capsule_d((x, 0), (x * 1.06, top), 3.6, 2.6), side_gradient(art, BLACK, (x, 0), (x * 1.06, top), 3.6)))
        g.append(rect(x - 2, top + 4, 1.6, -top - 8, .8, '#8a929e', .6))
    g += solid(art, [(-38, -8), (0, -11), (38, -8), (39, 4), (0, 6), (-39, 4)], BLACK, hl=.35, k=.5, edge=.2)
    grip = [(-22, 2), (22, 2), (26, 26), (16, 50), (0, 54), (-16, 50), (-26, 26)]
    hole = tf(ellipse_pts(0, 26, 10, 13, 16), 0, 0)[::-1]
    g.append(path(smooth_d([(x + 1.5, y + 2.5) for x, y in grip], k=.6) + smooth_d(hole, k=.6), '#5a0810', .3))
    g.append(path(smooth_d(grip, k=.6) + smooth_d(hole, k=.6), art.ball(M('#e8303a', '#ffb0a8'), .38, .25, .85)))
    g.append(spec(art, -16, 18, 4, 9, 8, .6))
    g.append(path(smooth_d(ellipse_pts(0, 26, 10, 13, 16, a0=200, a1=340) + ellipse_pts(0, 30, 9, 10, 10, a0=340, a1=200), k=.5), '#5a0810', .45))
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
    out.append(path(smooth_d([(8, 92), (14, 98), (64, 106), (114, 98), (120, 92), (114, 102), (64, 110), (14, 102)], k=.6), '#0c0d10', .6))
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
    out.append(path(smooth_d([(x + 1, y + 4) for x, y in bill], k=.6), '#173a8a'))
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
    out.append(path(smooth_d([(30, 84), (64, 92), (118, 84), (118, 88), (64, 96), (30, 88)], k=.6), sm['deep'], .5))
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
    out += solid(art, dome, WHITEP, hl=.5, dots=1, lc=(.38, .25), r=.85)
    out += fold(art, [(64, 26), (64, 54), (64, 86)], 3, '#9aa3b0', .25)
    # the red cross, slightly curved to the dome
    cr = [(56, 44), (72, 44), (72, 56), (84, 56), (84, 70), (72, 70), (72, 84), (56, 84), (56, 70), (44, 70), (44, 56), (56, 56)]
    out.append(path(poly_d(cr), lg(art, [(0, '#ff5a5a'), (1, '#c81a2a')], (44, 44), (84, 84))))
    out.append(path(smooth_d([(10, 90), (30, 88), (64, 90), (98, 88), (118, 90), (100, 97), (64, 99), (28, 97)], k=.6),
                    lg(art, [(0, '#ffffff'), (1, '#9aa3b0')], (0, 86), (0, 99))))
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
    # the guru bead and the tassel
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
