"""SavEmojis Color 3D (style B) — objects: eyewear and clothes (👓 🕶️ 🥽 🥼 🦺 👔 👕 👖 🧣 🧤 🧥 🧦 👗 👘 🥻 🩱 🩲 🩳 👙 👚).

Each garment is ONE continuous silhouette shaded as one soft volume of fabric (no specular dot), with its folds
carved by soft shading; seams and trims are tone steps, never outlined pieces."""

from sets3d._objects_k import *  # noqa: F401,F403


def ring_d(cx, cy, ro, ri, ry_k=1.0):
    """A ring (outer clockwise, inner counter-clockwise: nonzero fill leaves the hole)."""
    ro_y, ri_y = ro * ry_k, ri * ry_k
    return (f'M{num(cx + ro)} {num(cy)}A{num(ro)} {num(ro_y)} 0 1 1 {num(cx - ro)} {num(cy)}'
            f'A{num(ro)} {num(ro_y)} 0 1 1 {num(cx + ro)} {num(cy)}Z'
            f'M{num(cx + ri)} {num(cy)}A{num(ri)} {num(ri_y)} 0 1 0 {num(cx - ri)} {num(cy)}'
            f'A{num(ri)} {num(ri_y)} 0 1 0 {num(cx + ri)} {num(cy)}Z')


def cloth(art, pts, m, k=.8, hl=.3, lc=(.4, .28), r=.85, edge=.35):
    """A garment: one silhouette, one soft fabric volume, a faint sheen and no specular dot."""
    return [path(smooth_d(pts, k=k), art.ball(m, lc[0], lc[1], r)),
            glass(art, bez_pts(pts, k), lighter(m['light'], .35), hl=hl, dots=0, edge=edge, rim=.5)]


def jacket_pts(waist=0, neck=22):
    """A long-sleeved top seen from the front: the sleeves hang apart from the body, with a clear gap under each arm
    from the armpit down to the cuff; waist > 0 narrows the body a little at the waist."""
    half = [(64, neck), (48, 12), (32, 16), (18, 26), (9, 66), (6, 106), (21, 110), (27, 64), (31, 70), (32 + waist, 92), (30, 119), (64, 121)]
    return half[:-1] + [(128 - x, y) for x, y in half[::-1][:-1]]


def edge_tone(pts, k, col, op=.55, dx=-.8, dy=-.8):
    """A thin darker edge on the lit side, so that a white or pale garment still has an outline on a white page."""
    return path(smooth_d([(x + dx, y + dy) for x, y in pts], k=k), col, op)


# ---------------------------------------------------------------- eyewear

def _spectacles(art, lens_fill, frame_m, lens_extra, cy=66, r=24, t=5.5, gap=10):
    lx, rx = 64 - gap / 2 - r, 64 + gap / 2 + r
    out = [shadow(art, 64, 104, 46, 5, .18)]
    # the hinges and the start of the temples, going back (short dark tabs at the outer ends)
    for s in (-1, 1):
        x = 64 + s * (gap / 2 + 2 * r)
        arm = [(x - s * 4, cy - 12), (x + s * 7, cy - 11), (x + s * 8, cy - 8), (x + s * 7, cy - 5.5), (x - s * 4, cy - 4)]
        out.append(path(smooth_d(arm, k=.5), lg(art, [(0, soft(frame_m)['shade']), (1, soft(frame_m)['deep'])],
                                                (x, cy - 12), (x, cy - 4))))
    for cx in (lx, rx):
        out.append(circle(cx, cy, r - t / 2, lens_fill))
        out += lens_extra(cx, cy, r - t / 2)
    # the front of the frame: two rims and the bridge as ONE piece
    d = ring_d(lx, cy, r, r - t) + ring_d(rx, cy, r, r - t)
    br = smooth_d([(lx + r - 2, cy - 7), (64, cy - 12), (rx - r + 2, cy - 7), (rx - r + 2, cy - 2), (64, cy - 7),
                   (lx + r - 2, cy - 2)], k=.7)
    sm = soft(frame_m)
    fill = lg(art, [(0, sm['hi']), (.3, sm['light']), (.6, sm['base']), (1, sm['deep'])], (40, cy - r), (88, cy + r))
    out.append(path(d + br, fill))
    # light on the top left of each rim, shade on the bottom right (the rims are round in section)
    for cx in (lx, rx):
        out.append(path(band_d(cx, cy, r - t * .45, t * .35, 190, 260), WHITE, .45))
        out.append(path(band_d(cx, cy, r - t * .5, t * .5, 20, 110), sm['deep'], .35))
    return out


def glasses(art):
    lens = art.rad([(0, '#ffffff', .6), (.6, '#cfe8ff', .75), (1, '#6aaee8', .9)], .4, .35, .7)

    def extra(cx, cy, r):
        return [path(poly_d(clip([(cx - r, cy + 2), (cx + 2, cy - r), (cx + 11, cy - r), (cx - r, cy + 13)],
                                 circle_pts(cx, cy, r, 32))), WHITE, .85)]
    return _spectacles(art, lens, M('#2a62d0'), extra, r=25, t=8, gap=6)


def sunglasses(art):
    lens = art.lin([(0, '#5a6270'), (.45, '#262a32'), (1, '#0c0d10')], 0, 0, .3, 1)

    def extra(cx, cy, r):
        return [path(poly_d(clip([(cx - r, cy - 2), (cx + r, cy - 10), (cx + r, cy - 4), (cx - r, cy + 4)],
                                 circle_pts(cx, cy, r, 32))), '#9ab8d8', .35),
                ellipse(cx - r * .42, cy - r * .45, r * .26, r * .13, WHITE, .75, -35)]
    return _spectacles(art, lens, BLACK, extra, r=25, t=6.5, gap=8)


def goggles(art):
    out = [shadow(art, 64, 102, 54, 5, .18)]
    # the elastic strap behind, from side to side
    strap = [(4, 56), (20, 52), (20, 76), (4, 74)]
    out.append(path(smooth_d([(2, 58), (22, 54), (22, 74), (2, 72)], k=.4), lg(art, [(0, '#5a6270'), (1, '#262a32')], (0, 54), (0, 76))))
    out.append(path(smooth_d([(126, 58), (106, 54), (106, 74), (126, 72)], k=.4), lg(art, [(0, '#4a525e'), (1, '#1e2228')], (0, 54), (0, 76))))
    # the soft rubber frame around both lenses: one rounded mass with a nose dip
    frame = [(16, 46), (40, 38), (64, 44), (88, 38), (112, 46), (116, 66), (108, 86), (86, 90), (70, 80), (64, 76), (58, 80),
             (42, 90), (20, 86), (12, 66)]
    out += solid(art, frame, M('#3a414c'), hl=.3, lc=(.4, .25), r=.9, edge=.3)
    for s in (-1, 1):
        cx = 64 + s * 26
        lens = [(cx - 19, 50), (cx, 45), (cx + 19, 50), (cx + 21, 64), (cx + 15, 79), (cx, 83), (cx - 15, 79), (cx - 21, 64)]
        if s > 0:
            lens = [(2 * cx - x, y) for x, y in lens]
        lens = tf(lens, c=(cx, 64), s=1)
        out.append(path(smooth_d(lens), art.lin([(0, '#d8f4ff'), (.4, '#6cc6f2'), (1, '#1e78c4')], 0, 0, .5, 1)))
        out.append(path(poly_d(clip(smooth_pts(lens, 4), [(cx - 22, 64), (cx - 2, 44), (cx + 8, 44), (cx - 22, 76)])), WHITE, .45))
        out.append(ellipse(cx - 9, 54, 4, 2.2, WHITE, .8, -30))
    return out


# ---------------------------------------------------------------- tops

def _tee_pts(neck=14, sl=1.0):
    return [(64, 26), (64 - neck, 18), (40, 20), (22, 28), (6, 52 * sl), (22, 62), (31, 56), (31, 112), (64, 115), (97, 112),
            (97, 56), (106, 62), (122, 52 * sl), (106, 28), (88, 20), (64 + neck, 18)]


def tshirt(art):
    m = M('#3fa4f0')
    out = [shadow(art, 64, 118, 38, 4, .18)]
    out += cloth(art, _tee_pts(), m, k=.6)
    # the inside of the back seen through the neck, the ribbed collar
    out.append(path(smooth_d([(51, 18.5), (64, 15), (77, 18.5), (64, 26)], k=.8), lg(art, [(0, '#1f6fb8'), (1, '#2c86d0')], (64, 15), (64, 26))))
    out.append(path(band_d(64, 8, 19, 4, 48, 132), lg(art, [(0, '#8acff8'), (1, '#2a86d4')], (48, 18), (80, 30))))
    # folds: from the armpits, at the sleeve hems, a soft light on the chest
    out += fold(art, [(31, 58), (36, 72), (34, 88)], 2.4, '#0e4a8a', .22)
    out += fold(art, [(97, 58), (92, 72), (95, 90)], 2.4, '#0e4a8a', .28)
    out += fold(art, [(10, 53), (16, 56), (23, 60)], 2.2, '#0e4a8a', .3)
    out += fold(art, [(105, 61), (112, 57), (119, 53)], 2.2, '#0e4a8a', .3)
    out.append(blob(art, 54, 50, 18, 14, WHITE, .2))
    # the star print
    st = [polar(64, 66, 11 if i % 2 == 0 else 4.6, i * 36 - 90) for i in range(10)]
    out.append(path(poly_d(st), lg(art, [(0, '#fff2a0'), (1, '#ffc21e')], (54, 56), (74, 76))))
    out.append(path(poly_d([(x + .6, y + 1) for x, y in st]), '#0e4a8a', .12))
    return out


def lab_coat(art):
    m = dict(WHITEP, shade='#b8c4d4', deep='#7a889c')
    out = [shadow(art, 64, 120, 42, 4, .18)]
    body = jacket_pts()
    out.append(edge_tone(body, .55, '#7a8aa0', .6))
    out.append(path(smooth_d([(x + 1.2, y + 1.8) for x, y in body], k=.55), '#4a5a70', .45))
    out += cloth(art, body, m, k=.55, lc=(.4, .3))
    # the shirt and tie seen at the neck, the lapels folded over (a cool grey-blue shade parts them from the coat)
    out.append(path(poly_d([(54, 14), (74, 14), (64, 52)]), lg(art, [(0, '#bfe6ff'), (1, '#6cb8ec')], (54, 14), (74, 40))))
    out.append(path(poly_d([(62, 22), (66, 22), (68, 46), (64, 52), (60, 46)]), lg(art, [(0, '#5a9af0'), (1, '#1e5ab8')], (60, 22), (68, 52))))
    for s in (-1, 1):
        lap = [(64 + s * 12, 12), (64 + s * 2, 56), (64 + s * 9, 52), (64 + s * 7, 36), (64 + s * 18, 30), (64 + s * 15, 14)]
        out.append(path(poly_d(lap), lg(art, [(0, '#f4f7fb'), (1, '#c8d2e0' if s < 0 else '#aebbd0')], (64, 12), (64 + s * 18, 50))))
        out += fold(art, [(64 + s * 2, 56), (64 + s * 9, 52), (64 + s * 18, 30)], 1.6, '#5a6a84', .45)
    # the front edge (overlap), pockets, buttons, the sleeve seams
    out += fold(art, [(64, 56), (65, 90), (64, 119)], 1.8, '#5a6a80', .45)
    for y in (68, 84, 100):
        out.append(circle(70, y, 2.2, art.ball(M('#9aa6b8'))))
    out.append(path(poly_d(rrect_pts(38, 82, 18, 3, 1.5)), '#7a889c', .5))
    out.append(path(poly_d(rrect_pts(76, 50, 16, 2.6, 1.3)), '#7a889c', .5))
    out.append(rect(82, 41, 2, 10, 1, lg(art, [(0, '#5ab0ff'), (1, '#1e6ac8')], (84, 0), (86, 0))))
    out += fold(art, [(30, 20), (24, 40), (23, 62)], 1.8, '#5a6a84', .35)
    out += fold(art, [(98, 20), (104, 40), (105, 62)], 1.8, '#5a6a84', .4)
    out += fold(art, [(28, 66), (31, 92), (30, 118)], 2, '#5a6a80', .35)
    out += fold(art, [(100, 66), (97, 92), (98, 118)], 2.2, '#5a6a80', .4)
    return out


def safety_vest(art):
    m = M('#ff8a1a', '#ffd8a0')
    out = [shadow(art, 64, 120, 40, 4, .2)]
    # the shoulders are straps: deep armholes curve down from each strap to the side seam
    vest = [(42, 10), (54, 10), (64, 50), (74, 10), (86, 10), (88, 28), (94, 44), (102, 52), (110, 56), (110, 112), (64, 117), (18, 112),
            (18, 56), (26, 52), (34, 44), (40, 28)]
    out += cloth(art, vest, m, k=.55)
    # the dark inside of the back seen through the front opening and through the armholes
    out.append(path(smooth_d([(56, 14), (64, 46), (72, 14), (64, 10)], k=.6), lg(art, [(0, '#b84a08'), (1, '#e06a12')], (64, 10), (64, 46))))
    # the reflective silver bands: two across, two up over the shoulder straps
    ref = lg(art, [(0, '#ffffff'), (.5, '#e2e6ea'), (1, '#a8b0ba')], (20, 70), (110, 96))
    for y in (74, 92):
        out.append(path(poly_d([(19, y), (61, y + 1), (61, y + 8), (19.2, y + 7)]), ref))
        out.append(path(poly_d([(67, y + 1), (109, y), (109.2, y + 7), (67, y + 8)]), ref))
    for s in (-1, 1):
        out.append(path(poly_d([(64 + s * 20, 11), (64 + s * 14, 11), (64 + s * 15, 74), (64 + s * 21, 74)]), ref))
    out += fold(art, [(64, 52), (64, 116)], 2, '#8a3a00', .4)
    out += fold(art, [(20, 50), (24, 76), (20, 104)], 2.4, '#8a3a00', .2)
    out += fold(art, [(108, 50), (104, 76), (108, 104)], 2.6, '#8a3a00', .3)
    return out


def necktie(art):
    out = [shadow(art, 64, 122, 16, 3, .2)]
    m = M('#e23a4a')
    # the shirt collar round the neck, its two points coming down beside the knot (one white piece)
    col = [(36, 12), (52, 6), (64, 9), (76, 6), (92, 12), (90, 22), (82, 38), (70, 26), (64, 28), (58, 26), (46, 38), (38, 22)]
    out += solid(art, col, WHITEP, hl=.3, lc=(.35, .3), r=.9, edge=.3, k=.55)
    out += fold(art, [(46, 37), (54, 26), (60, 22)], 1.6, '#7a8698', .3)
    out += fold(art, [(82, 37), (74, 26), (68, 22)], 1.6, '#7a8698', .35)
    # one tie: the knot, the blade widening to its point
    tie = [(55, 13), (73, 13), (71, 28), (67, 31), (83, 96), (64, 122), (45, 96), (61, 31), (57, 28)]
    out.append(path(smooth_d(tie, k=.35), art.tube(m, 44, 0, 84, 0, user=True)))
    out.append(path(smooth_d([(57, 14), (71, 14), (69.5, 27), (64, 31), (58.5, 27)], k=.5), art.ball(m, .35, .3, .9)))
    out += fold(art, [(60, 31), (64, 34), (68, 31)], 2.4, '#6a0a14', .5)
    # diagonal stripes (woven, so a tone step only)
    blade = smooth_pts(tie, 4)
    for y in (46, 64, 82, 100):
        st = clip([(36, y + 10), (92, y - 8), (92, y - 2), (36, y + 16)], [(64, 30), (83, 96), (64, 122), (45, 96)])
        if st:
            out.append(path(poly_d(st), '#ffd23a', .85))
    out.append(glass(art, blade, '#ff8a90', hl=.35, dots=0, edge=.3))
    return out


def jeans(art):
    m = M('#3a6fc8', '#b8d0f4')
    out = [shadow(art, 64, 121, 40, 4, .2)]
    # long trousers (about twice as tall as one leg is wide), tapering legs, a real gap from the crotch down
    legs = [(32, 8), (96, 8), (101, 40), (105, 119), (78, 120), (66, 54), (62, 54), (50, 120), (23, 119), (27, 40)]
    out += cloth(art, legs, m, k=.35, lc=(.4, .25))
    out.append(path(poly_d([(32, 8), (96, 8), (96.6, 16), (31.4, 16)]), lg(art, [(0, '#5a8ae0'), (1, '#2a58a8')], (32, 8), (32, 16))))
    out.append(circle(64, 12, 2.4, art.ball(BRASS)))
    out += fold(art, [(64, 16), (66, 30), (64, 48)], 1.6, '#12306a', .45)
    out += fold(art, [(33, 18), (42, 28), (50, 18)], 1.4, '#12306a', .35)
    out += fold(art, [(78, 18), (86, 28), (95, 18)], 1.4, '#12306a', .4)
    out += fold(art, [(32, 78), (40, 76), (50, 79)], 2.2, '#12306a', .3)
    out += fold(art, [(78, 79), (88, 76), (98, 78)], 2.2, '#12306a', .35)
    out += fold(art, [(37, 116), (42, 70), (40, 30)], 1.4, '#12306a', .2)
    out += fold(art, [(91, 116), (86, 70), (88, 30)], 1.4, '#12306a', .25)
    out.append(blob(art, 42, 54, 9, 34, WHITE, .16))
    out.append(blob(art, 86, 56, 7, 30, WHITE, .1))
    return out


def scarf(art):
    m = M('#e8343e', '#ffb0a8')
    out = [shadow(art, 64, 120, 40, 4, .18)]
    # the loop round the neck (back half darker), the two hanging ends with fringes
    loop = [(26, 30), (44, 14), (64, 10), (86, 14), (104, 30), (96, 42), (64, 34), (34, 44)]
    out.append(path(smooth_d(loop), lg(art, [(0, '#c01e2c'), (1, '#8a0e1a')], (64, 10), (64, 44))))
    out.append(path(smooth_d([(40, 32), (64, 26), (88, 32), (64, 34)]), '#5a0810', .5))
    end1 = [(30, 36), (52, 48), (60, 60), (54, 112), (34, 108), (38, 62)]
    end2 = [(98, 36), (82, 46), (60, 56), (66, 106), (86, 110), (90, 60)]
    out += cloth(art, end2, m, k=.6, lc=(.5, .2))
    out += cloth(art, end1, m, k=.6, lc=(.35, .2))
    # the front of the loop over the ends (one wrap of the same fabric)
    wrap = [(26, 30), (46, 40), (64, 44), (90, 36), (104, 30), (100, 46), (70, 58), (44, 56), (24, 44)]
    out += cloth(art, wrap, m, k=.7, lc=(.4, .1))
    # the knitted stripes on the ends (tone steps) and the fringe
    for (a, b, c, d_) in (((37, 84), (57, 86), (57, 92), (36.5, 90)), ((36, 96), (56, 98), (55.5, 104), (35, 102)),
                          ((65, 82), (88, 80), (88, 86), (65.5, 88)), ((66, 94), (88, 92), (87.5, 98), (66, 100))):
        out.append(path(poly_d([a, b, c, d_]), '#ffd23a', .9))
    for x0, y0, x1 in ((35, 108, 54), (66, 106, 86)):
        for i in range(5):
            x = x0 + 2 + (x1 - x0 - 4) * i / 4
            out.append(path(capsule_d((x, y0 + 1), (x + .5, y0 + 10), 1.6), '#c01e2c'))
    out += fold(art, [(46, 46), (64, 50), (84, 44)], 2.4, '#6a0812', .3)
    out += fold(art, [(52, 62), (48, 84), (50, 106)], 2, '#6a0812', .25)
    return out


def gloves(art):
    out = [shadow(art, 64, 120, 40, 4, .2)]
    # two knitted gloves, the back one darker and offset: each one solid with fingers carved by soft grooves
    def glove(dx, dy, m, rot, back=False):
        pts = [(40, 112), (38, 86), (26, 72), (20, 60), (24, 54), (32, 58), (40, 66), (40, 40), (42, 20), (48, 18), (51, 22),
               (52, 38), (54, 16), (60, 13), (64, 17), (64, 38), (67, 18), (73, 17), (76, 22), (74, 42), (79, 28), (85, 28),
               (87, 34), (82, 66), (78, 86), (76, 112)]
        pts = tf(pts, dx, dy, 1, rot, (58, 70))
        o = cloth(art, pts, m, k=.75, lc=(.4, .3), r=.9)
        for a, b in (((52, 44), (52, 30)), ((64, 44), (64.5, 28)), ((74.5, 46), (77, 34))):
            o += fold(art, tf([a, lerp(a, b, .5), b], dx, dy, 1, rot, (58, 70)), 2, deeper(m['base'], .5), .4)
        cuff = tf([(38, 96), (78, 96), (77, 113), (40, 113)], dx, dy, 1, rot, (58, 70))
        o.append(path(poly_d(cuff), lg(art, [(0, lighter(m['base'], .25)), (1, deeper(m['base'], .25))], cuff[0], cuff[2])))
        for i in range(1, 5):
            x = 38 + i * 8
            o.append(path(poly_d(strip_pts(tf([(x, 99), (x, 111)], dx, dy, 1, rot, (58, 70)), 1.3)), deeper(m['base'], .4), .35))
        return o
    out += glove(14, -4, M('#2e8a3a'), 10)
    out += glove(-6, 4, M('#4cb848', '#c8f0b0'), -6)
    return out


def coat(art):
    m = M('#a8693a', '#f0c89a')
    out = [shadow(art, 64, 121, 44, 4, .2)]
    body = [(64, 24), (48, 12), (32, 16), (18, 26), (8, 66), (6, 110), (20, 112), (26, 74), (26, 120), (64, 122), (102, 120),
            (102, 74), (108, 112), (122, 110), (120, 66), (110, 26), (96, 16), (80, 12)]
    out += cloth(art, body, m, k=.55)
    sm0 = soft(m)
    out.append(path(smooth_d([(44, 15), (54, 8), (74, 8), (84, 15), (76, 17), (64, 13), (52, 17)], k=.6), lg(art, [(0, sm0['base']), (1, sm0['deep'])], (0, 8), (0, 17))))
    out.append(path(poly_d([(50, 15), (78, 15), (64, 44)]), '#5a1e14'))
    # a red scarf at the neck, wide lapels, the overlap with two rows of buttons, belt, pockets
    out.append(path(poly_d([(52, 12), (76, 12), (64, 40)]), lg(art, [(0, '#ff6a6a'), (1, '#b81a2a')], (52, 12), (76, 40))))
    sm = soft(m)
    for s in (-1, 1):
        lap = [(64 + s * 13, 12), (64 + s * 1, 50), (64 + s * 12, 46), (64 + s * 10, 34), (64 + s * 22, 30), (64 + s * 17, 13)]
        out.append(path(poly_d(lap), lg(art, [(0, sm['light']), (1, sm['shade'] if s > 0 else sm['base'])], (64, 12), (64 + s * 20, 48))))
        out += fold(art, [(64 + s * 2, 50), (64 + s * 11, 46), (64 + s * 20, 31)], 1.6, sm['deep'], .3)
    out += fold(art, [(66, 50), (67, 90), (66, 121)], 2, sm['deep'], .45)
    for y in (62, 80, 98):
        for x in (56, 74):
            out.append(circle(x, y, 2.6, art.ball(DWOOD)))
    out.append(path(poly_d([(26, 88), (102, 88), (102, 95), (26, 95)]), lg(art, [(0, sm['base']), (1, sm['deep'])], (0, 88), (0, 95))))
    out += fold(art, [(26, 76), (28, 94), (26, 112)], 2.4, sm['deep'], .3)
    out += fold(art, [(102, 76), (100, 94), (102, 112)], 2.4, sm['deep'], .4)
    return out


def socks(art):
    out = [shadow(art, 64, 120, 42, 4, .2)]

    def sock(dx, dy, m, stripe):
        pts = [(40, 12), (68, 12), (68, 70), (86, 88), (92, 102), (84, 114), (70, 114), (42, 90), (38, 70)]
        pts = [(x + dx, y + dy) for x, y in pts]
        o = cloth(art, pts, m, k=.6, lc=(.38, .25), r=.9)
        sm = soft(m)
        # the ribbed cuff, the stripes, a heel and toe in a deeper tone
        o.append(path(poly_d([(40 + dx, 12 + dy), (68 + dx, 12 + dy), (68 + dx, 26 + dy), (39.6 + dx, 26 + dy)]),
                      lg(art, [(0, sm['light']), (1, sm['shade'])], (40 + dx, 0), (68 + dx, 0))))
        for y in (32, 42):
            o.append(path(poly_d([(39.4 + dx, y + dy), (68 + dx, y + dy), (68 + dx, y + 5 + dy), (39.2 + dx, y + 5 + dy)]), stripe))
        o.append(path(smooth_d([(39 + dx, 76 + dy), (52 + dx, 82 + dy), (54 + dx, 96 + dy), (42 + dx, 90 + dy)], k=.6), sm['deep'], .25))
        o += fold(art, [(56 + dx, 72 + dy), (66 + dx, 78 + dy), (74 + dx, 86 + dy)], 2, sm['deep'], .3)
        return o
    out += sock(20, -2, M('#c8243a'), '#ffd23a')
    out += sock(-6, 6, M('#ee3e52', '#ffb4b8'), '#ffd23a')
    return out


# ---------------------------------------------------------------- dresses

def dress(art):
    m = M('#22b8a6', '#b8f4e8')
    out = [shadow(art, 64, 120, 46, 5, .2)]
    pts = [(52, 10), (56, 22), (64, 26), (72, 22), (76, 10), (82, 12), (86, 30), (84, 48), (82, 58), (106, 104), (110, 114),
           (90, 118), (64, 120), (38, 118), (18, 114), (22, 104), (46, 58), (44, 48), (42, 30), (46, 12)]
    out += cloth(art, pts, m, k=.6)
    sm = soft(m)
    # the bodice seam with a belt, the skirt's soft pleats falling from the waist
    out.append(path(smooth_d([(45, 52), (64, 55), (83, 52), (84, 60), (64, 63), (44, 60)], k=.5),
                    lg(art, [(0, '#fff2a0'), (1, '#e8a81a')], (44, 52), (44, 63))))
    for x0, x1, op in ((54, 44, .3), (64, 64, .25), (74, 86, .35)):
        out += fold(art, [(x0, 64), ((x0 + x1) / 2, 88), (x1, 116)], 3, sm['deep'], op)
    for x0, x1 in ((48, 32), (60, 56), (70, 76)):
        out.append(path(poly_d(strip_pts([(x0, 66), (x1, 114)], 4, 9)), WHITE, .14))
    out.append(path(smooth_d([(56, 22), (64, 26), (72, 22), (64, 29)], k=.6), sm['deep'], .4))
    return out


def kimono(art):
    m = M('#e84a86', '#ffc0d8')
    out = [shadow(art, 64, 121, 48, 5, .2)]
    # ONE T-shaped garment: the body falls straight to the hem at full width, the long sleeves hang from the
    # shoulders with their free lower edge, the obi wraps the whole waist, the collar runs down to the hem
    pts = [(64, 30), (48, 10), (31, 12), (8, 22), (6, 78), (12, 84), (28, 82), (31, 66), (31, 119), (64, 121), (97, 119), (97, 66),
           (100, 82), (116, 84), (122, 78), (120, 22), (97, 12), (80, 10)]
    out += cloth(art, pts, m, k=.5)
    sm = soft(m)
    out += fold(art, [(31, 14), (30, 40), (31, 64)], 2.2, sm['deep'], .35)
    out += fold(art, [(97, 14), (98, 40), (97, 64)], 2.2, sm['deep'], .4)
    # the white collar crossing left over right; below the obi the front edge (okumi) runs on to the hem
    for band in ([(76, 10), (84, 10), (64, 58), (57, 58)], [(44, 10), (52, 10), (74, 64), (66, 64)]):
        out.append(path(poly_d(band), lg(art, [(0, '#ffffff'), (1, '#e2dcd8')], (40, 10), (80, 62))))
    out += fold(art, [(53, 12), (64, 38), (75, 64)], 1.6, sm['deep'], .45)
    out.append(path(poly_d([(73, 76), (77, 76), (80, 120), (76, 120.4)]), '#fff2f6', .9))
    out += fold(art, [(72, 76), (74, 100), (75, 120)], 1.8, sm['deep'], .45)
    # the obi, a wide band wrapping round the waist: its ends turn away at the sides, a cord across it
    obi = [(29, 60), (64, 62), (99, 60), (100, 70), (99, 80), (64, 82), (29, 80), (28, 70)]
    out.append(path(smooth_d(obi, k=.4), lg(art, [(0, '#5a3ab8'), (.18, '#9a80f0'), (.5, '#7a5ae0'), (.85, '#5a3ab8'), (1, '#3a1e88')], (28, 0), (100, 0))))
    out.append(path(smooth_d(obi, k=.4), lg(art, [(0, '#ffffff', .25), (.4, '#ffffff', 0), (1, '#000000', .2)], (0, 60), (0, 82))))
    out.append(path(poly_d(strip_pts(smooth_pts([(29, 70), (64, 72.5), (99, 70)], 6, closed=False), 3)), lg(art, [(0, '#fff2a0'), (1, '#e8a81a')], (0, 68), (0, 74))))
    for x, y, r in ((46, 98, 5), (88, 104, 4.5), (18, 46, 4), (110, 48, 4), (56, 114, 3.6)):
        for k in range(5):
            px, py = polar(x, y, r * .55, k * 72 - 90)
            out.append(circle(px, py, r * .5, '#ffffff', .9))
        out.append(circle(x, y, r * .3, '#ffc21e'))
    out += fold(art, [(32, 84), (34, 100), (32, 118)], 2.4, sm['deep'], .3)
    out += fold(art, [(96, 84), (94, 100), (96, 118)], 2.4, sm['deep'], .4)
    return out


def sari(art):
    out = [shadow(art, 64, 121, 40, 5, .2)]
    skirt = M('#2fa36a', '#bff0d4')
    drape = M('#ff8a2a', '#ffd8a8')
    dm = soft(drape)
    # the end of the pallu falling down the back behind the left shoulder (the far side, deeper in tone)
    out.append(path(smooth_d([(36, 22), (50, 18), (46, 50), (40, 94), (28, 102), (30, 60)], k=.6), lg(art, [(0, dm['base']), (1, dm['deep'])], (30, 20), (40, 100))))
    # the skirt falling in front pleats from the waist
    body = [(44, 52), (84, 52), (90, 80), (98, 118), (64, 121), (30, 118), (38, 80)]
    out += cloth(art, body, skirt, k=.6)
    sm = soft(skirt)
    for x0, x1, op in ((60, 54, .35), (64, 64, .35), (68, 74, .35), (72, 84, .3)):
        out += fold(art, [(x0, 56), ((x0 + x1) / 2, 88), (x1, 119)], 2.4, sm['deep'], op)
    out.append(path(poly_d(strip_pts([(29, 117), (64, 120), (99, 117)], 4)), '#ffd23a', .9))
    # the blouse: shoulders and short sleeves, ending at the midriff
    out += cloth(art, [(44, 22), (56, 17), (72, 17), (84, 22), (93, 34), (88, 42), (84, 38), (84, 52), (46, 52), (44, 38), (40, 42), (35, 34)],
                 M('#d8365e'), k=.6)
    # the pallu: from the right hip it wraps up across the chest and over the left shoulder; a golden border
    sash = smooth_pts([(86, 70), (76, 58), (62, 42), (46, 22)], 6, closed=False)
    out.append(path(poly_d(strip_pts(sash, 18, 16)), lg(art, [(0, '#fff2a0'), (1, '#d8901a')], (40, 20), (92, 72))))
    out.append(path(poly_d(strip_pts([(x + 1.6, y - 1.6) for x, y in sash], 15, 11)), art.ball(drape, .4, .25, .9)))
    out += fold(art, [(84, 60), (66, 46), (52, 28)], 2.2, dm['deep'], .35)
    out.append(path(poly_d(strip_pts([(x + 3.4, y - 3.6) for x, y in sash], 2.4, 1.6)), '#ffffff', .4))
    return out


def swimsuit(art):
    m = M('#2f6fe0', '#b8d4ff')
    out = [shadow(art, 64, 120, 30, 4, .18)]
    # straps, a scooped neckline, a narrow waist and high-cut leg openings curving up to the hips
    pts = [(42, 10), (48, 10), (56, 40), (64, 44), (72, 40), (80, 10), (86, 10), (88, 40), (84, 62), (89, 82), (82, 92), (73, 104),
           (70, 116), (58, 116), (55, 104), (46, 92), (39, 82), (44, 62), (40, 40)]
    out += cloth(art, pts, m, k=.55, hl=.4)
    sm = soft(m)
    out.append(path(smooth_d([(44, 62), (64, 66), (84, 62), (84.6, 69), (64, 73), (43.4, 69)], k=.5),
                    lg(art, [(0, '#fff2a0'), (1, '#e8a81a')], (0, 62), (0, 73))))
    out += fold(art, [(52, 40), (56, 50), (64, 54)], 2, sm['deep'], .35)
    out += fold(art, [(86, 84), (76, 96), (70, 114)], 2, sm['deep'], .35)
    out += fold(art, [(42, 84), (52, 96), (58, 114)], 1.6, sm['deep'], .2)
    return out


def briefs(art):
    m = M('#3a7ae8', '#bcd6ff')
    out = [shadow(art, 64, 102, 44, 5, .18)]
    pts = [(10, 34), (64, 40), (118, 34), (116, 50), (90, 66), (74, 92), (54, 92), (38, 66), (12, 50)]
    out += cloth(art, pts, m, k=.6, hl=.35)
    sm = soft(m)
    out.append(path(smooth_d([(10, 34), (64, 40), (118, 34), (117.6, 41), (64, 47), (10.4, 41)], k=.5),
                    lg(art, [(0, '#e8f0ff'), (1, '#8ab0f0')], (0, 34), (0, 47))))
    out += fold(art, [(40, 64), (54, 70), (64, 88)], 2.4, sm['deep'], .3)
    out += fold(art, [(88, 64), (76, 72), (68, 88)], 2.4, sm['deep'], .35)
    return out


def shorts(art):
    m = M('#ff9a2a', '#ffdcaa')
    out = [shadow(art, 64, 114, 46, 5, .2)]
    pts = [(24, 22), (104, 22), (108, 50), (116, 100), (76, 104), (66, 60), (62, 60), (52, 104), (12, 100), (20, 50)]
    out += cloth(art, pts, m, k=.35)
    sm = soft(m)
    out.append(path(poly_d([(24, 22), (104, 22), (104.5, 32), (23.5, 32)]), lg(art, [(0, sm['light']), (1, sm['shade'])], (0, 22), (0, 32))))
    for s in (-1, 1):
        out.append(path(capsule_d((64 + s * 4, 32), (64 + s * 7, 46), 1.4), '#ffffff', .9))
    out += fold(art, [(64, 32), (64, 46), (64, 60)], 1.6, sm['deep'], .45)
    out += fold(art, [(58, 62), (56, 82), (54, 102)], 2.2, sm['deep'], .4)
    out.append(path(poly_d([(13, 92), (54, 96), (52, 104), (12, 100)]), '#ffffff', .85))
    out.append(path(poly_d([(74, 96), (115, 92), (116, 100), (76, 104)]), '#ffffff', .75))
    return out


def bikini(art):
    m = M('#ffcc1a', '#fff4b0')
    out = [shadow(art, 64, 118, 34, 4, .16)]
    # top: two triangles with ties; bottom: one piece with side ties; red polka dots
    for s in (-1, 1):
        tri = [(64 + s * 4, 46), (64 + s * 18, 18), (64 + s * 34, 46)]
        out += cloth(art, rounded_pts(tri, 5)[::1] and [(64 + s * 4, 46), (64 + s * 12, 30), (64 + s * 18, 18),
                                                         (64 + s * 26, 30), (64 + s * 34, 46), (64 + s * 18, 50)], m, k=.5, hl=.35)
        out.append(path(poly_d(strip_pts([(64 + s * 18, 18), (64 + s * 22, 8)], 1.8)), '#e8a81a'))
        out.append(path(poly_d(strip_pts([(64 + s * 33, 44), (64 + s * 46, 38)], 1.8)), '#e8a81a'))
    out.append(path(poly_d(strip_pts([(60, 46), (68, 46)], 2)), '#e8a81a'))
    bottom = [(26, 70), (64, 76), (102, 70), (98, 82), (74, 108), (54, 108), (30, 82)]
    out += cloth(art, bottom, m, k=.6, hl=.35)
    for s in (-1, 1):
        out.append(path(smooth_d([(64 + s * 37, 72), (64 + s * 46, 70), (64 + s * 48, 80), (64 + s * 40, 78)], k=.6), '#e8a81a'))
    for x, y in ((48, 34), (54, 42), (80, 34), (74, 42), (46, 82), (64, 90), (82, 82), (64, 102)):
        out.append(circle(x, y, 2.6, '#ef3a3a', .9))
    out += fold(art, [(46, 84), (58, 92), (62, 106)], 2, '#a86a00', .3)
    return out


def womans_clothes(art):
    m = M('#ff8ab4', '#ffd8e6')
    out = [shadow(art, 64, 121, 44, 4, .2)]
    # a blouse with long sleeves hanging apart from the body, a slightly narrower waist, a round collar and buttons
    pts = jacket_pts(waist=3)
    out += cloth(art, pts, m, k=.55)
    sm = soft(m)
    for s in (-1, 1):
        col = [(64, 22), (64 + s * 16, 12), (64 + s * 26, 18), (64 + s * 22, 30), (64 + s * 8, 32)]
        out.append(path(smooth_d(col, k=.7), lg(art, [(0, '#ffffff'), (1, '#f0d6e0' if s > 0 else '#fbeef3')], (64, 12), (64 + s * 22, 32))))
    out += fold(art, [(64, 30), (65, 80), (64, 120)], 1.6, sm['deep'], .4)
    for y in (44, 62, 80, 98):
        out.append(circle(69, y, 2.4, art.ball(WHITEP)))
    out.append(path(poly_d([(7, 100), (21.4, 103), (21, 110), (6, 106)]), '#ffffff', .85))
    out.append(path(poly_d([(121, 100), (106.6, 103), (107, 110), (122, 106)]), '#ffffff', .75))
    out += fold(art, [(30, 20), (24, 40), (23, 62)], 1.8, sm['deep'], .3)
    out += fold(art, [(98, 20), (104, 40), (105, 62)], 1.8, sm['deep'], .38)
    out.append(blob(art, 46, 50, 14, 18, WHITE, .18))
    return out


DRAW = {
    '1f453': glasses, '1f576': sunglasses, '1f97d': goggles, '1f97c': lab_coat, '1f9ba': safety_vest, '1f454': necktie,
    '1f455': tshirt, '1f456': jeans, '1f9e3': scarf, '1f9e4': gloves, '1f9e5': coat, '1f9e6': socks, '1f457': dress,
    '1f458': kimono, '1f97b': sari, '1fa71': swimsuit, '1fa72': briefs, '1fa73': shorts, '1f459': bikini,
    '1f45a': womans_clothes,
}
