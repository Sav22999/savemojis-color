"""SavEmojis Color 3D (style B) — full-body mammals (A): primates, dogs, cats, horses, deer, cattle, pigs, sheep and goat.

Every animal faces left in a natural side or three-quarter pose. The near body, near legs, neck, head and tail are ONE
silhouette with one volume gradient (`solid`); the far legs are one shape behind it, a tone deeper; shoulder, haunch,
belly and jowl are soft tones kept inside the silhouette; hooves and horns are their own material; markings are
cut exactly to the silhouette (`inmark`)."""

from sets3d_b._animals_k import *  # noqa: F401,F403

from kit3d_b import glass as _kit_glass

# ---------------------------------------------------------------- compact output (the files stay small)


def _n1(v):
    t = f'{v:.1f}'.rstrip('0').rstrip('.')
    return '0' if t in ('-0', '') else t


def sd(pts, k=1.0):
    """The smooth closed outline through the anchors (Catmull-Rom), every number to one decimal."""
    n = len(pts)
    d = f'M{_n1(pts[0][0])} {_n1(pts[0][1])}'
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6 * k, p1[1] + (p2[1] - p0[1]) / 6 * k)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6 * k, p2[1] - (p3[1] - p1[1]) / 6 * k)
        d += f'C{_n1(c1[0])} {_n1(c1[1])} {_n1(c2[0])} {_n1(c2[1])} {_n1(p2[0])} {_n1(p2[1])}'
    return d + 'Z'


def pd(pts):
    return 'M' + 'L'.join(f'{_n1(x)} {_n1(y)}' for x, y in pts) + 'Z'


def _cache(art):
    if not hasattr(art, '_mcache'):
        art._mcache = {}
    return art._mcache


def coat(art, pts, tint, d=None, hl=.45, edge=.5, dots=0, k=1.0, hl_size=1.0, hl_shift=(0, 0)):
    d = d or sd(pts, k)
    out = _kit_glass(art, smooth_pts(r1(pts), 3), tint, hl=hl, rim=.2, edge=edge, dots=dots, element=lambda f: path(d, f),
                     hl_size=hl_size, hl_shift=hl_shift)
    return [o.replace('.00', '') if False else _short(o) for o in out]


def _short(el):
    """Numbers of a polygon path to one decimal."""
    import re
    return re.sub(r'(\d+\.\d)\d+', r'\1', el) if el.startswith('<path d="M') and 'L' in el[:40] else el


def solid(art, pts, m, lc=(.4, .3), r=.8, tint=None, hl=.45, edge=.5, dots=0, k=1.0, glass=True, hl_size=1.0,
          hl_shift=(0, 0)):
    d = sd(pts, k)
    out = [path(d, art.ball(m, lc[0], lc[1], r))]
    if glass:
        out += coat(art, pts, tint or lighter(m['light'], .3), d, hl, edge, dots, k, hl_size, hl_shift)
    return out


def tone(art, pts, stops, p0, p1, k=1.0):
    return path(sd(pts, k), art.lin(stops, p0[0], p0[1], p1[0], p1[1], user=True))


def rtone(art, pts, color, op, c, r, k=1.0, mid=.5, sx=1.0, sy=1.0, rot=0):
    t = None
    if sx != 1 or sy != 1 or rot:
        t = (f'translate({num(c[0])} {num(c[1])}) rotate({num(rot)}) scale({num(sx)} {num(sy)}) '
             f'translate({num(-c[0])} {num(-c[1])})')
    return path(sd(pts, k), art.rad([(0, color, op), (mid, color, op * .55), (1, color, 0)], c[0], c[1], r, user=True,
                                    transform=t))


def flat(art, pts, fill, op=None, k=1.0):
    return path(sd(pts, k), fill, op)


def blob(art, cx, cy, rx, ry, color, op=.4, rot=0, mid=.5):
    """A soft elliptic patch fading out; patches of the same colour share one gradient."""
    key = ('blob', color, round(op, 2), mid)
    c = _cache(art)
    if key not in c:
        c[key] = art.rad([(0, color, op), (mid, color, op * .55), (1, color, 0)])
    return ellipse(cx, cy, rx, ry, c[key], rot=rot)


def strip(art, pts, w0, w1, fill, op=None):
    curve = smooth_pts(pts, 4, closed=False)
    return path(pd(strip_pts(curve, w0, w1)), fill, op)


GROUND = 116


# ---------------------------------------------------------------- helpers of this module

def sil(pts):
    """The sampled outline of a silhouette (to cut markings to it)."""
    return smooth_pts(r1(pts), 3)


def inmark(art, body, mark, fill, op=None):
    """A marking cut exactly to the silhouette: `mark` must be convex (a band, a spot, a spindle)."""
    p = clip(sil(body), mark)
    return path(pd(p), fill, op) if len(p) > 2 else ''


def dot(art, body, cx, cy, rx, ry, fill, op=None, rot=0):
    """A spot: a plain ellipse when it lies inside the silhouette, else cut to it."""
    pts = spot(cx, cy, rx, ry, rot, 12)
    sl = sil(body)
    if all(inside(p, sl) for p in pts):
        return ellipse(cx, cy, rx, ry, fill, op, rot)
    return inmark(art, body, pts, fill, op)


def band(p0, p1, w0, w1=None, bulge=0.0):
    """A convex tapered band (stripe) from p0 to p1: a spindle with widths w0 at p0, w1 at p1."""
    w1 = w0 if w1 is None else w1
    (x0, y0), (x1, y1) = p0, p1
    L = math.hypot(x1 - x0, y1 - y0) or 1
    nx, ny = -(y1 - y0) / L, (x1 - x0) / L
    m = ((x0 + x1) / 2, (y0 + y1) / 2)
    wm = (w0 + w1) / 2 * 1.15 + bulge
    pts = [(x0 + nx * w0 / 2, y0 + ny * w0 / 2), (m[0] + nx * wm / 2, m[1] + ny * wm / 2), (x1 + nx * w1 / 2, y1 + ny * w1 / 2),
           (x1 + (x1 - x0) / L * w1 * .3, y1 + (y1 - y0) / L * w1 * .3),
           (x1 - nx * w1 / 2, y1 - ny * w1 / 2), (m[0] - nx * wm / 2, m[1] - ny * wm / 2), (x0 - nx * w0 / 2, y0 - ny * w0 / 2),
           (x0 - (x1 - x0) / L * w0 * .3, y0 - (y1 - y0) / L * w0 * .3)]
    return pts


def spot(cx, cy, rx, ry, rot=0, n=10):
    return ellipse_pts(cx, cy, rx, ry, n, rot)


def leg(pts, ws):
    """A leg for a clockwise body outline: down its back side, round the foot, up its front side."""
    return limb(pts, ws)[::-1]


def hoof(art, x, w, h=6, color='#3a2a22', ground=GROUND, cloven=False, lean=0):
    """A hoof standing on the ground at x, a little wider at the bottom."""
    pts = [(x - w * .4 + lean, ground - h), (x + w * .42 + lean, ground - h), (x + w * .56, ground - .4), (x - w * .56, ground - .4)]
    c = _cache(art)
    if ('hoof', color) not in c:
        m = mat(color, hi=lighter(color, .45))
        c[('hoof', color)] = art.lin([(0, m['light']), (.5, m['base']), (1, m['shade'])], 0, 0, 1, .3)
    out = [path(sd(pts, .35), c[('hoof', color)])]
    if cloven:
        out.append(rect(x - .5 + lean * .5, ground - h * .75, 1, h * .75, 0, deeper(color, .4), .7))
    return out


def far(art, pts, color, op=1.0):
    """The far legs (or any part behind the body): one flat-ish shape a tone deeper."""
    c = _cache(art)
    if ('far', color) not in c:
        c[('far', color)] = art.lin([(0, lighter(color, .12)), (1, deeper(color, .15))], 0, 0, 0, 1)
    return path(sd(pts), c[('far', color)], op)


def horn(art, pts, m=None, k=1.0):
    m = m or mat('#e9dcc0', hi='#ffffff')
    return path(sd(pts, k), art.ball(m, .35, .3, .9))


# ---------------------------------------------------------------- horse family

def horse_shape(art, coat_, ground=GROUND, light='#f0b070', far_c=None, far_marks=None):
    """A horse standing, facing left: (parts, outline). far_marks(far leg outline) adds marks on the far legs."""
    head = [(31, 8), (30, 3), (27, 2), (24, 9), (19, 14), (12, 27), (7, 37), (4, 44), (6, 50), (12, 52), (20, 49), (26, 46),
            (31, 45), (35, 53), (37, 64), (36, 74)]
    fore = [(37, 82), (38.5, 92), (39, 101), (39.5, 108), (39, 113), (46, 113), (46.2, 108), (45.4, 101), (46.4, 92),
            (49, 83)]
    belly = [(58, 83), (70, 84), (82, 81)]
    hind = [(88, 79), (90, 88), (93.5, 96), (94, 104), (94, 109), (93.5, 113), (100.5, 113), (100.6, 108), (99.8, 101),
            (102, 95), (101.4, 88), (104, 78), (106, 66)]
    back = [(104, 52), (97, 47), (84, 50), (70, 51), (57, 45), (47, 38), (39, 27)]
    body = head + fore + belly + hind + back
    fc = far_c or coat_['shade']
    out = [shadow(art, 70, ground, 42, 4.2)]
    for fl in ([(50, 80), (54, 92), (53.5, 101), (53, 108), (53, 113), (59, 113), (59.4, 108), (59, 101), (60, 91), (60, 82)],
               [(82, 78), (85, 88), (87.5, 96), (87, 104), (86.5, 113), (93, 113), (93.5, 104), (94, 95), (93, 86), (92, 76)]):
        out.append(far(art, fl, fc))
        if far_marks:
            out += far_marks(fl)
    out += hoof(art, 56, 6.6, 4.6, '#2e2420', ground) + hoof(art, 89.8, 6.6, 4.6, '#2e2420', ground)
    out += solid(art, body, coat_, (.42, .3), .78, light, hl=.4)
    out += [blob(art, 48, 58, 12, 14, '#ffffff', .2), blob(art, 92, 62, 11, 12, '#ffffff', .18),
            blob(art, 68, 80, 20, 4, deeper(coat_['base'], .5), .35), blob(art, 20, 38, 7, 7, '#ffffff', .22),
            blob(art, 28, 41, 2.5, 7, deeper(coat_['base'], .5), .35, 20)]
    out += hoof(art, 42.6, 7.4, 5, '#2e2420', ground) + hoof(art, 97, 7.4, 5, '#2e2420', ground)
    return out, body


def horse_hair(art, mane_m, tail=True, forelock=True):
    out = []
    crest = [(31, 7), (37, 17), (44, 29), (52, 38), (59, 44), (52, 46), (44, 40), (36, 31), (30, 21), (27, 13)]
    out += solid(art, crest, mane_m, (.4, .3), .9, glass=False)
    if forelock:
        out.append(path(sd([(28, 9), (22, 13), (18, 21), (24, 18), (29, 15)]), mane_m['base']))
    if tail:
        out += solid(art, [(101, 49), (108, 53), (112, 65), (113, 81), (110, 96), (106, 101), (106, 88), (105, 72), (102, 59)],
                     mane_m, (.35, .3), .9, glass=False)
    return out


def horse_face_marks(art, eye_c='#1a0e06', nostril='#2a140a'):
    out = dot_eye(art, 19, 25, 2.4, eye_c)
    out.append(blob(art, 18, 22, 4, 1.6, '#3a1a08', .3, -40))
    out.append(path(sd([(7, 43), (10, 41), (11.5, 44), (8.5, 46.5)]), nostril, .8))
    out.append(path(sd([(8, 49.5), (13, 49.6), (17, 49), (13, 50.8)]), nostril, .45))
    return out


def unicorn(art):
    """The head and neck of a white unicorn looking left (like 🐴): a long golden spiral horn, a pastel mane."""
    white = dict(WHITE_FUR, base='#f6f3f8', shade='#cfc6dc', deep='#958aa8')
    out = []
    head = [(64, 7), (61, 18), (52, 27), (40, 43), (29, 60), (21, 76), (14, 89), (14, 99), (22, 106), (33, 105), (44, 98),
            (56, 92), (68, 86), (76, 92), (84, 108), (88, 124), (122, 124), (120, 96), (110, 62), (96, 34), (84, 20),
            (80, 8), (74, 4), (72, 14), (68, 4)]
    out.append(shadow(art, 104, 124, 22, 3, .2))
    out += solid(art, head, white, (.38, .3), .85, '#f0e8ff')
    out += [blob(art, 60, 66, 15, 15, '#ffffff', .4), blob(art, 76, 92, 12, 10, '#8a7aa0', .18),
            blob(art, 40, 72, 8, 5, '#ff9ab8', .3)]
    # mane: locks of pink, lilac and blue falling along the neck (one mass, the colours as bands of it)
    mane = [(70, 10), (82, 16), (96, 30), (108, 48), (118, 70), (124, 96), (124, 116), (116, 106), (112, 88), (104, 70),
            (94, 52), (84, 38), (74, 28)]
    out += solid(art, mane, mat('#f59ac8', hi='#ffd8ea'), (.4, .3), .85, '#ffd0ea', hl=.3)
    for c, a, b in (('#b48cf0', (80, 14), (126, 60)), ('#7ac8f5', (96, 20), (128, 80))):
        out.append(inmark(art, mane, band(a, (a[0] + 34, a[1] + 92), 7, 9), c, .9))
    out.append(path(sd([(66, 12), (58, 18), (52, 30), (60, 26), (68, 22)]), '#f59ac8'))
    # the horn: a long golden spiral cone growing from the forehead between the ears, pointing up and forward
    base0, base1, tip = (54, 24), (64, 17), (40, 0)
    out.append(path(sd([base0, (tip[0] - .6, tip[1] + .8), (tip[0] + .6, tip[1] - .4), base1], .3),
                    art.lin([(0, '#fff2b0'), (.45, '#f5c542'), (1, '#c98a14')], 0, 0, 1, .4)))
    for t in (.22, .42, .62):
        cx_, cy_ = 59 + (tip[0] - 59) * t, 20.5 + (tip[1] - 20.5) * t
        w = 5.4 * (1 - t)
        out.append(path(poly_d(r1(strip_pts([(cx_ - w * .75, cy_ + w * .2), (cx_ + w * .7, cy_ - w * .75)], 1.3, .8))),
                        '#b07a10', .65))
    out += dot_eye(art, 48, 42, 3.2)
    out.append(blob(art, 47, 37, 6, 2.4, '#5a4a70', .3, -30))
    out.append(path(sd([(17, 89), (22, 85), (25, 89), (21, 93)]), '#9a7a9a', .9))
    out.append(path(sd([(20, 103), (27, 101), (34, 102), (27, 103)]), '#9a7a9a', .6))
    return out


def zebra(art):
    """A plains zebra standing: stocky, with a long heavy head, an upright striped mane and bold stripes that follow
    the body (across the neck, down the barrel, chevrons on the haunch, rings on the legs), the dark muzzle."""
    white = dict(WHITE_FUR, base='#f4f1ec', shade='#c4bcb2', deep='#8c8276')
    black = '#1e1b1c'
    body = [(8, 47), (5, 53), (6, 59), (13, 62), (22, 58), (30, 52), (35, 55), (39, 64), (40, 76),
            (41, 84), (42, 94), (42, 104), (41.6, 110), (41, 113), (48.4, 113), (48.6, 108), (47.6, 101), (48.6, 92), (51, 85),
            (60, 87), (72, 88), (84, 85),
            (88, 83), (90, 91), (93, 98), (93.4, 106), (93, 113), (100, 113), (100.2, 107), (99.6, 100), (101.8, 94),
            (101.6, 86), (104, 76), (106, 64),
            (104, 54), (96, 50), (82, 52), (68, 52), (57, 46), (49, 37), (43, 27), (40, 17), (42, 8), (39.6, 3), (35.6, 6),
            (34, 13), (29, 16), (21, 26), (14, 37)]
    out = [shadow(art, 70, GROUND, 40, 4.2)]
    farl = [[(51, 82), (53, 94), (53.4, 104), (53, 113), (59.6, 113), (59.8, 104), (60, 94), (60.6, 84)],
            [(80, 80), (83, 91), (86, 98), (86, 106), (85.6, 113), (92, 113), (92.4, 106), (92.6, 99), (93, 90), (91, 80)]]
    for fl in farl:
        out.append(far(art, fl, '#cfc8be'))
        for y in (93, 101, 108):
            out.append(inmark(art, fl, band((44, y), (100, y - 1), 3, 3), '#2a2526'))
    out += hoof(art, 56.4, 6.6, 4.4, black) + hoof(art, 89, 6.6, 4.4, black)
    out += solid(art, body, white, (.42, .3), .8, '#ffffff', hl=.4)
    # stripes, bold and few, each following the form under it
    for a_, b_, w0, w1 in (
            ((24, 21), (32, 25), 2.8, 2.2), ((14, 40), (28, 43), 3, 2.6), ((10, 47), (22, 49), 2.6, 2.2),       # face
            ((38, 22), (31, 40), 4, 3.4), ((45, 30), (35, 54), 5, 4), ((52, 40), (40, 66), 5.4, 4.4),         # neck
            ((60, 48), (45, 80), 5.6, 4),                                                                    # shoulder
            ((68, 51), (63, 86), 5.6, 4.4), ((77, 52), (75, 87), 5.6, 4.4), ((86, 51), (86, 84), 5.2, 4),     # barrel
            ((94, 50), (106, 62), 4.6, 3.4), ((91, 60), (106, 72), 4.6, 3.6), ((90, 71), (104, 82), 4.4, 3.4),  # haunch
            ((36, 90), (52, 89), 3.2, 3.2), ((36, 98), (52, 97), 3, 3), ((36, 105), (52, 105), 2.8, 2.8),        # legs
            ((88, 92), (104, 91), 3.2, 3.2), ((88, 100), (104, 99), 3, 3), ((88, 107), (104, 107), 2.8, 2.8)):
        out.append(inmark(art, body, band(a_, b_, w0, w1), black))
    out.append(rtone(art, body, black, 1, (5, 56), 10, mid=.75))
    out += [blob(art, 50, 60, 12, 14, '#ffffff', .25), blob(art, 68, 86, 18, 3.6, '#5a524a', .35),
            blob(art, 28, 48, 8, 7, '#ffffff', .3)]
    out += hoof(art, 44.8, 7.6, 5, black) + hoof(art, 96.6, 7.6, 5, black)
    # the upright mane along the crest, striped, and the tail with its black tuft
    mane = [(36, 8), (39, 2), (45, 8), (51, 20), (58, 32), (64, 43), (59, 47), (51, 39), (44, 28), (39, 18)]
    out += solid(art, mane, mat('#2a2526', hi='#6a6262'), (.4, .3), .9, glass=False)
    for a_, b_ in (((38, 7), (45, 4)), ((42, 15), (50, 12)), ((46, 23), (54, 20)), ((51, 32), (59, 29)), ((56, 40), (63, 37))):
        out.append(inmark(art, mane, band(a_, b_, 2.4, 2.4), '#f4f1ec'))
    out += solid(art, [(103, 52), (106, 55), (107, 68), (108, 80), (105, 80), (104, 66)], mat('#e8e4de'), (.35, .3), .9,
                 glass=False)
    out.append(path(sd([(104.6, 78), (108, 80), (109.6, 90), (106, 96), (103.4, 88)]), black))
    out.append(path(sd([(33, 9), (36, 6), (38, 10), (35, 14)]), '#5a5050', .8))
    out += dot_eye(art, 25, 33, 2.6)
    out.append(blob(art, 24, 30, 5, 2, '#3a3030', .3, -30))
    out.append(path(sd([(5, 51), (8, 49.6), (9, 53), (6, 54.6)]), '#000000', .8))
    return out


def horse(art):
    coat_ = mat('#a5602a', hi='#e2a468')
    mane_m = mat('#3a2418', hi='#7a5038')
    out, body = horse_shape(art, coat_)
    out.append(inmark(art, body, spot(15.5, 30, 2.4, 13.5, 27), '#fbf2e6'))
    # dark lower legs (a bay horse), fading up into the coat
    out.append(tone(art, body, [(0, '#3a2418', 0), (1, '#3a2418', .85)], (0, 94), (0, 108)))
    out += horse_hair(art, mane_m)
    out += horse_face_marks(art)
    return out


# ---------------------------------------------------------------- deer

def antler(art, beam, tines, w=3.2, color='#e8d6b0', op=1.0):
    """An antler: the main beam (a smooth tapering band) with tines growing from points along it."""
    m = mat(color, hi='#fffaf0')
    fill = art.lin([(0, m['light']), (1, m['shade'])], 0, 0, 1, 1)
    out = [strip(art, beam, w, w * .45, fill, op)]
    for p0, p1 in tines:
        out.append(strip(art, [p0, ((p0[0] + p1[0]) / 2 - 1, (p0[1] + p1[1]) / 2), p1], w * .8, w * .35, fill, op))
    return out


def deer(art):
    coat_ = mat('#b9783e', hi='#ecb27a')
    cream = '#fbf3e6'
    head = [(14, 37), (12, 42), (16, 46), (24, 45), (31, 46), (37, 56), (40, 67), (42, 76)]
    fore = [(43, 84), (44, 94), (45, 102), (45, 109), (44.5, 113), (49.5, 113), (50, 109), (50, 102), (50.6, 94), (53, 84)]
    belly = [(62, 82), (74, 82), (82, 79)]
    hind = [(86, 80), (88, 90), (92, 98), (92, 106), (91.5, 113), (96.5, 113), (97, 106), (98.6, 97), (98, 88), (101, 76),
            (103, 64), (106, 57), (104, 53)]
    back = [(98, 52), (84, 54), (68, 52), (54, 47), (47, 40), (41, 30), (44, 24), (52, 16), (48, 14), (39, 20), (33, 24),
            (24, 29)]
    body = head + fore + belly + hind + back
    out = [shadow(art, 70, GROUND, 38, 4)]
    # far antler behind the head
    out += antler(art, [(38, 22), (42, 12), (48, 4), (56, 1)], [((41, 14), (36, 6)), ((45, 8), (46, 1))], 3.4, '#9a7c52')
    fc = coat_['shade']
    for fl in ([(52, 80), (55, 92), (56, 101), (56, 109), (55.5, 113), (60, 113), (60.4, 109), (60.4, 101), (60.4, 92), (61, 82)],
               [(80, 78), (83, 90), (85.5, 98), (85.5, 106), (85, 113), (89.5, 113), (90, 106), (91.4, 97), (91, 86), (90, 76)]):
        out.append(far(art, fl, fc))
    out += hoof(art, 58, 5.4, 4, '#2a201c', cloven=True) + hoof(art, 87.4, 5.4, 4, '#2a201c', cloven=True)
    out += solid(art, body, coat_, (.42, .3), .78, '#f2be8a', hl=.4)
    out += [blob(art, 50, 60, 10, 12, '#ffffff', .2), blob(art, 92, 64, 10, 11, '#ffffff', .18)]
    # the pale belly, throat patch and the white rump under the short tail, the darker back
    out.append(rtone(art, body, cream, .95, (68, 84), 22, mid=.6, sy=.32))
    out.append(inmark(art, body, spot(31, 44, 4, 3, 10), cream, .9))
    out.append(inmark(art, body, spot(103, 62, 4, 8, 15), cream))
    out += hoof(art, 47.2, 5.6, 4.2, '#2a201c', cloven=True) + hoof(art, 94.2, 5.6, 4.2, '#2a201c', cloven=True)
    # ear inside, eye, nose
    out.append(path(sd([(42, 23), (48, 16.5), (46, 16), (40, 21)]), '#e8b48a', .9))
    out += dot_eye(art, 26, 33, 2.3)
    out.append(blob(art, 25, 30, 4, 1.6, '#3a1a08', .3, -20))
    out.append(path(sd([(11.5, 39), (14.5, 37.5), (15.5, 41), (12.5, 43)]), '#2a1a12'))
    # near antler
    out += antler(art, [(34, 23), (32, 12), (36, 4), (44, 0)], [((32.5, 15), (24, 8)), ((33.5, 8), (28, 1)), ((38, 3), (40, -1))],
                  4, '#c4a674')
    return out


# ---------------------------------------------------------------- cattle

def bovine_body(hump=0, head_dy=0, belly=90, rump=0):
    """The outline of a bovine standing, facing left: big muzzle, dewlap, deep barrel, bony hips."""
    hd = head_dy
    head = [(11, 49 + hd), (8, 56 + hd), (9, 62 + hd), (13, 66 + hd), (21, 67 + hd), (29, 63 + hd), (35, 67), (38, 77),
            (40, 86)]
    fore = [(41, 92), (42, 102), (42.4, 109), (41.6, 113), (49.4, 113), (49.6, 109), (49, 101), (50.4, 92), (54, belly - 3)]
    under = [(64, belly), (78, belly), (85, belly - 4)]
    hind = [(88, 87), (89.5, 96), (91.5, 102), (91.4, 108), (90.8, 113), (98, 113), (98, 108), (98, 101), (100.6, 95),
            (100.4, 86), (103, 74), (105 + rump, 61), (104 + rump, 50)]
    back = [(96, 45), (80, 48 - hump * .2), (64, 46 - hump * .6), (52, 41 - hump), (42, 42 - hump * .6), (34, 41 + hd * .5),
            (26, 40 + hd), (17, 43 + hd)]
    return head + fore + under + hind + back


def bovine_far(art, color, belly=90):
    out = []
    for fl in ([(52, belly - 6), (55, 96), (55.5, 103), (55.5, 109), (55, 113), (61.4, 113), (61.6, 109), (61.4, 102), (62, 94),
                (62, belly - 6)],
               [(81, belly - 8), (82.5, 96), (84.4, 102), (84.4, 108), (84, 113), (90.4, 113), (90.4, 108), (90.4, 101),
                (92, 95), (92, 84)]):
        out.append(far(art, fl, color))
    return out


def tail(art, pts, w, m, tuft=None):
    out = [strip(art, pts, w, w * .6, art.lin([(0, m['light']), (1, m['shade'])], 0, 0, 1, 0))]
    if tuft:
        x, y = pts[-1]
        out.append(path(sd([(x - 2.4, y - 4), (x + 2.6, y - 4), (x + 3, y + 3), (x, y + 6), (x - 3, y + 3)]),
                        art.ball(mat(tuft), .4, .3, .8)))
    return out


def cow(art):
    white = WHITE_FUR
    black = '#26221f'
    body = bovine_body()
    out = [shadow(art, 70, GROUND, 40, 4.2)]
    out += bovine_far(art, '#bdb2a6')
    out += hoof(art, 58.2, 6.6, 4.4, '#3a302a', cloven=True) + hoof(art, 87.2, 6.6, 4.4, '#3a302a', cloven=True)
    # the udder between the legs, behind the near hind leg
    out.append(path(sd([(76, 86), (90, 86), (91, 94), (86, 98), (78, 97), (75, 92)]), art.ball(mat('#f5a8b4', hi='#ffe0e6'), .4, .3, .8)))
    out += [rect(78, 96, 2.2, 4, 1, '#e8909e'), rect(84, 96.5, 2.2, 4, 1, '#e8909e')]
    out += solid(art, body, white, (.42, .3), .78, '#eef2ff', hl=.4)
    # the black patches of a Holstein: big and irregular; the head black with a white blaze
    pf = art.ball(mat(black, hi='#5a524c'), .4, .3, .9)
    for pts in ([(48, 46), (58, 44), (66, 50), (64, 62), (66, 72), (56, 76), (48, 70), (50, 60), (45, 54)],
                [(74, 52), (86, 49), (98, 50), (100, 60), (94, 70), (84, 74), (76, 70), (78, 62)],
                [(86, 78), (94, 76), (98, 82), (92, 86), (86, 84)]):
        out.append(path(sd(pts), pf))
    out.append(inmark(art, body, [(2, 44), (28, 34), (36, 42), (34, 70), (6, 70)], black))
    out.append(inmark(art, body, [(13, 44), (24, 41), (22, 45), (14, 54), (10, 56)], WHITE))
    out += [blob(art, 48, 64, 10, 12, '#ffffff', .18), blob(art, 66, 86, 18, 4, '#7a6a5a', .3), blob(art, 94, 50, 6, 4, '#ffffff', .3)]
    # pink muzzle with nostril
    out.append(rtone(art, body, '#f2a2ae', 1, (8, 60), 8.5, mid=.8))
    out.append(path(sd([(9, 55), (12, 53.5), (13, 57), (10, 58)]), '#9a4a58'))
    out += hoof(art, 45.5, 7, 4.6, '#3a302a', cloven=True) + hoof(art, 94.4, 7, 4.6, '#3a302a', cloven=True)
    out += tail(art, [(104, 50), (107, 62), (107, 76), (106, 90)], 2.6, mat('#e8e2da'), '#26221f')
    # ear sticking out sideways, small horn, eye
    out.append(path(sd([(31, 42), (40, 38), (45, 40), (38, 46), (32, 46)]), art.ball(mat('#2a2522', hi='#6a605a'), .4, .3, .8)))
    out.append(path(sd([(33, 43), (40, 40), (42, 41), (37, 44)]), '#e88a9a', .8))
    out.append(horn(art, [(27, 40), (29, 33), (31, 30), (32, 32), (31, 38)]))
    out += dot_eye(art, 22, 50, 2.3)
    return out


def ox(art):
    """A working ox: heavy reddish-brown bull with long pale horns curving out and forward, a pale muzzle."""
    coat_ = mat('#985528', hi='#d9935a')
    body = bovine_body(hump=3, head_dy=3)
    out = [shadow(art, 70, GROUND, 40, 4.2)]
    # the far horn, behind the head
    out.append(horn(art, [(30, 43), (40, 38), (50, 30), (54, 22), (52, 30), (44, 40), (34, 47)], mat('#cdbf9e')))
    out += bovine_far(art, coat_['shade'])
    out += hoof(art, 58.2, 6.6, 4.4, '#2e2420', cloven=True) + hoof(art, 87.2, 6.6, 4.4, '#2e2420', cloven=True)
    out += solid(art, body, coat_, (.42, .3), .78, '#f0a870', hl=.4)
    out += [blob(art, 50, 58, 12, 14, '#ffffff', .2), blob(art, 94, 56, 9, 10, '#ffffff', .15),
            blob(art, 66, 86, 18, 4, '#4a1e08', .35)]
    out.append(rtone(art, body, '#e8c8a4', .95, (9, 63), 9, mid=.7))
    out.append(path(sd([(9, 58), (12, 56.5), (13, 60), (10, 61)]), '#4a2412'))
    out += hoof(art, 45.5, 7, 4.6, '#2e2420', cloven=True) + hoof(art, 94.4, 7, 4.6, '#2e2420', cloven=True)
    out += tail(art, [(104, 50), (107, 62), (107, 76), (106, 90)], 2.6, coat_, '#3a2012')
    out.append(path(sd([(30, 45), (40, 43), (44, 46), (37, 50), (31, 49)]), art.ball(coat_, .4, .3, .8)))
    # the near horn: out from the poll, curving forward and up, pale with a dark tip
    hn = [(24, 44), (16, 38), (10, 28), (11, 20), (14, 26), (20, 34), (29, 40)]
    out.append(horn(art, hn))
    out.append(tone(art, hn, [(0, '#3a2a20'), (.3, '#3a2a20', 0)], (11, 20), (20, 38)))
    out += dot_eye(art, 21, 53, 2.3)
    out.append(blob(art, 21, 50, 4, 1.6, '#3a1a08', .3))
    return out


def water_buffalo(art):
    """A water buffalo: slate-grey, sparse-haired, the big ridged horns sweeping back in a crescent over the neck."""
    coat_ = mat('#56565e', hi='#9a9aa4')
    body = bovine_body(hump=1, head_dy=7, belly=88)
    out = [shadow(art, 70, GROUND, 40, 4.2)]
    out.append(horn(art, [(28, 46), (38, 38), (52, 32), (64, 34), (70, 42), (64, 40), (52, 39), (38, 46), (32, 50)], mat('#6e6458')))
    out += bovine_far(art, coat_['shade'], 88)
    out += hoof(art, 58.2, 6.6, 4.4, '#1e1c1e', cloven=True) + hoof(art, 87.2, 6.6, 4.4, '#1e1c1e', cloven=True)
    out += solid(art, body, coat_, (.42, .3), .78, '#b8c0d8', hl=.4)
    out += [blob(art, 50, 58, 12, 14, '#ffffff', .18), blob(art, 94, 56, 9, 10, '#ffffff', .14),
            blob(art, 66, 84, 18, 4, '#1e1e24', .35)]
    out.append(rtone(art, body, '#8a8a92', .8, (9, 66), 8, mid=.6))
    out.append(path(sd([(9, 61), (12, 59.5), (13, 63), (10, 64)]), '#1e1e22'))
    out += hoof(art, 45.5, 7, 4.6, '#1e1c1e', cloven=True) + hoof(art, 94.4, 7, 4.6, '#1e1c1e', cloven=True)
    out += tail(art, [(104, 50), (107, 62), (107, 76), (106, 88)], 2.4, coat_, '#2a2a30')
    out.append(path(sd([(30, 52), (38, 52), (42, 56), (34, 57)]), art.ball(coat_, .4, .3, .8)))
    # the near horn: broad at the base on the poll, sweeping back and up in a crescent, ridged
    hn = [(22, 47), (30, 40), (44, 32), (60, 28), (74, 32), (80, 40), (74, 38), (62, 35), (48, 38), (36, 46), (28, 51)]
    out.append(horn(art, hn, mat('#8a8070', hi='#d8d0c0')))
    for x in (36, 46, 56):
        out.append(path(sd([(x, 37 - (x - 36) * .2), (x + 2, 36 - (x - 36) * .2), (x + 1, 42 - (x - 36) * .25), (x - 1, 43 - (x - 36) * .25)]),
                        '#5a5044', .5))
    out += dot_eye(art, 20, 56, 2.3)
    return out


def bison(art):
    """An American bison: the huge shaggy hump and head carried low, a beard, short black horns, the paler hindquarters."""
    dark = mat('#55341f', hi='#8a6044')
    coat_ = mat('#7a4e2c', hi='#b88a5e')
    body = [(10, 76), (8, 84), (11, 90), (16, 94), (20, 102), (24, 98), (28, 102), (32, 96), (36, 100),
            # fore leg, shaggy at the top
            (39, 104), (40, 109), (39.6, 113), (47, 113), (47.4, 108), (48, 100), (54, 94),
            (68, 92), (80, 88),
            (86, 88), (88, 96), (90.4, 102), (90.4, 108), (89.8, 113), (97, 113), (97, 108), (97, 101), (99.6, 95), (99, 86),
            (102, 74), (104, 62), (102, 54),
            (92, 52), (76, 48), (62, 38), (50, 26), (38, 22), (28, 26), (20, 36), (16, 50), (12, 62)]
    out = [shadow(art, 66, GROUND, 42, 4.2)]
    for fl in ([(52, 90), (54, 98), (54.5, 104), (54.5, 109), (54, 113), (61, 113), (61, 109), (61, 102), (62, 94), (62, 88)],
               [(80, 84), (82, 96), (84, 102), (84, 108), (83.6, 113), (90, 113), (90, 108), (90, 101), (92, 95), (92, 84)]):
        out.append(far(art, fl, coat_['shade']))
    out += hoof(art, 57.6, 6.6, 4.4, '#1e1612', cloven=True) + hoof(art, 86.8, 6.6, 4.4, '#1e1612', cloven=True)
    out += solid(art, body, coat_, (.45, .3), .8, '#d8a878', hl=.35)
    # the shaggy cape: hump, head, beard and forelegs a deep brown, fading into the short coat at mid-body
    out.append(tone(art, body, [(0, dark['base']), (.55, dark['base'], .95), (1, dark['base'], 0)], (20, 60), (74, 60)))
    out += [blob(art, 46, 38, 14, 10, '#ffffff', .15), blob(art, 92, 66, 9, 10, '#ffffff', .15),
            blob(art, 64, 88, 14, 4, '#2a160a', .35)]
    out.append(rtone(art, body, '#1e120a', .7, (9, 84), 6))
    out.append(path(sd([(8.5, 80), (11, 78.5), (12, 82), (9.5, 83)]), '#140c08'))
    out += hoof(art, 43.4, 7, 4.6, '#1e1612', cloven=True) + hoof(art, 93.4, 7, 4.6, '#1e1612', cloven=True)
    out += tail(art, [(102, 54), (106, 62), (107, 74)], 2.2, coat_, '#2a1a10')
    # the short horn hooking up, the eye in the fur
    out.append(horn(art, [(21, 60), (16, 52), (16, 44), (19, 38), (21, 44), (22, 50), (26, 57)], mat('#4a4240', hi='#b0a49a')))
    out.append(blob(art, 14, 80, 7, 6, '#9a7050', .45))
    out.append(circle(19.5, 67, 3.2, '#2a160a', .6))
    out += dot_eye(art, 19.5, 67, 2.3)
    return out


# ---------------------------------------------------------------- pigs

def pig(art):
    """A domestic pig: pink round barrel on short legs, the flat snout disc, ears flopping forward, a curly tail."""
    pink = mat('#f5a2b2', hi='#ffe0e6')
    body = [(9, 62), (8, 68), (10, 73), (16, 76), (24, 80), (32, 84), (36, 90),
            (38, 98), (38.6, 106), (38.4, 113), (45.4, 113), (45.6, 106), (46.4, 98), (51, 92),
            (64, 95), (77, 94),
            (84, 92), (86, 99), (87.2, 106), (86.8, 113), (93.6, 113), (93.8, 106), (95.4, 98), (100, 90),
            (106, 80), (108, 66), (104, 54),
            (92, 46), (74, 43), (54, 45), (40, 47), (30, 49), (21, 53), (14, 58)]
    out = [shadow(art, 66, GROUND, 42, 4.4)]
    for fl in ([(50, 90), (52, 98), (52.4, 106), (52, 113), (58.6, 113), (59, 106), (60, 97), (60, 90)],
               [(78, 90), (80, 99), (81, 106), (80.6, 113), (87, 113), (87.4, 106), (88.6, 98), (88, 88)]):
        out.append(far(art, fl, pink['shade']))
    out += hoof(art, 55.4, 6.2, 3.6, '#c27a84', cloven=True) + hoof(art, 83.8, 6.2, 3.6, '#c27a84', cloven=True)
    out += solid(art, body, pink, (.42, .3), .78, '#ffd0dc', hl=.42)
    out += [blob(art, 60, 66, 22, 16, '#ffffff', .22), blob(art, 66, 92, 20, 4, '#b84a62', .3),
            blob(art, 24, 72, 8, 6, '#ff8a9a', .3)]
    # the snout disc seen from the side, with its nostril
    out.append(ellipse(9, 67.5, 3.4, 6.6, art.lin([(0, '#f590a4'), (1, '#d8708a')], 0, 0, 1, 1)))
    out.append(ellipse(8.6, 66, 1.2, 2.2, '#a04460'))
    out.append(path(band_d(17, 70, 5, 1.6, 40, 120), '#c05a72', .8))
    out += hoof(art, 42, 6.6, 3.8, '#c27a84', cloven=True) + hoof(art, 90.4, 6.6, 3.8, '#c27a84', cloven=True)
    # the ear: up from the head, its tip folding forward over the eye
    ear = [(30, 50), (34, 40), (30, 34), (22, 38), (17, 47), (24, 46)]
    out.append(path(sd(ear), art.ball(mat('#f290a6', hi='#ffd0dc'), .5, .3, .9)))
    out.append(path(sd([(29, 46), (31, 40), (27, 37), (22, 41), (21, 46)]), '#e07890', .5))
    out += dot_eye(art, 23, 55, 2.2)
    # curly tail
    out.append(strip(art, [(105, 58), (111, 54), (113, 48), (109, 46), (107, 50), (111, 52)], 2.6, 1.4, pink['shade']))
    return out


def boar(art):
    """A wild boar: dark bristly coat, a crest of bristles along the back, long wedge head, upcurved tusks."""
    coat_ = mat('#5e4430', hi='#a08060')
    body = [(6, 70), (6, 76), (12, 79), (22, 82), (30, 86), (36, 92),
            (38, 99), (38.6, 106), (38.4, 113), (45, 113), (45.4, 106), (46.4, 98), (51, 92),
            (64, 94), (77, 93),
            (84, 91), (86, 98), (87.4, 104), (87, 113), (93.4, 113), (93.6, 106), (95.4, 98), (100, 88),
            (104, 78), (105, 66), (102, 56),
            (90, 52), (74, 46), (58, 42), (46, 44), (36, 50), (26, 56), (16, 62)]
    out = [shadow(art, 64, GROUND, 42, 4.4)]
    for fl in ([(50, 90), (52, 98), (52.4, 106), (52, 113), (58.4, 113), (58.8, 106), (60, 97), (60, 90)],
               [(78, 88), (80, 98), (81.2, 106), (80.8, 113), (87, 113), (87.4, 106), (88.6, 98), (88, 86)]):
        out.append(far(art, fl, coat_['shade']))
    out += hoof(art, 55.4, 6, 3.8, '#2a201a', cloven=True) + hoof(art, 84, 6, 3.8, '#2a201a', cloven=True)
    # the crest of bristles along the spine (behind the body, peeking above its back line)
    crest = [(30, 54), (34, 44), (38, 46), (42, 38), (46, 42), (52, 34), (56, 39), (62, 33), (66, 39), (72, 36), (76, 42),
             (84, 42), (90, 50), (60, 46)]
    out.append(path(sd(crest, .7), art.lin([(0, '#3a2a1e'), (1, '#2a1e16')])))
    out += solid(art, body, coat_, (.42, .3), .78, '#c8a888', hl=.35)
    out += [blob(art, 56, 62, 18, 14, '#ffffff', .15), blob(art, 66, 90, 20, 4, '#1e140c', .35)]
    out.append(tone(art, body, [(0, '#2a1e16', .55), (1, '#2a1e16', 0)], (0, 46), (0, 64)))
    out.append(tone(art, body, [(0, '#2a1e16', 0), (1, '#2a1e16', .7)], (0, 98), (0, 112)))
    out.append(ellipse(6.6, 73, 2.6, 4.6, art.lin([(0, '#6a5a50'), (1, '#3a2e28')], 0, 0, 1, 1)))
    out.append(ellipse(6.2, 72, 1, 1.8, '#1e1612'))
    out += hoof(art, 42, 6.4, 4, '#2a201a', cloven=True) + hoof(art, 90.4, 6.4, 4, '#2a201a', cloven=True)
    # the tusk curving up out of the lower jaw
    out.append(horn(art, [(16, 79), (13, 74), (12, 69), (14, 70), (16, 75), (19, 79)], mat('#f2ead8', hi='#ffffff')))
    # small upright ear, eye, thin tail with a tuft
    out.append(path(sd([(34, 52), (38, 42), (41, 41), (42, 50), (39, 55)]), art.ball(mat('#4a3426', hi='#8a6a54'), .4, .3, .8)))
    out += dot_eye(art, 26, 63, 2)
    out += tail(art, [(103, 60), (107, 66), (108, 76)], 1.8, coat_, '#2a1e16')
    return out


# ---------------------------------------------------------------- sheep and goat

def fleece(cx, cy, rx, ry, n=13, depth=3.2, a0=-80):
    """A woolly outline: rounded locks along an ellipse (each lock a soft round bump, sizes varying a little)."""
    pts = []
    step = 360 / n
    for i in range(n):
        k = 1 + (.035 if i % 3 == 0 else -.02 if i % 3 == 1 else .01)
        for f, kk in ((-.28, .985), (0, 1.0), (.28, .985)):
            a = math.radians(a0 + (i + f) * step)
            pts.append((cx + math.cos(a) * rx * k * kk, cy + math.sin(a) * ry * k * kk))
        a2 = math.radians(a0 + (i + .5) * step)
        pts.append((cx + math.cos(a2) * (rx - depth), cy + math.sin(a2) * (ry - depth)))
    return pts


def sheep_shape(art, wool, face_m, leg_c, ram=False):
    out = [shadow(art, 68, GROUND, 38, 4.2)]
    legs_ = [[(48, 84), (48.6, 98), (48.4, 106), (48, 113), (53.4, 113), (53.6, 106), (53.6, 98), (54, 84)],
             [(84, 84), (85, 96), (86.4, 102), (86, 113), (91.4, 113), (91.8, 106), (92.4, 98), (91, 84)]]
    far_ = [[(58, 84), (59, 98), (59.4, 106), (59, 113), (64, 113), (64.4, 106), (64.6, 98), (65, 84)],
            [(76, 84), (77, 96), (78, 102), (77.6, 113), (82.6, 113), (83, 106), (83.6, 98), (82, 84)]]
    for fl in far_:
        out.append(far(art, fl, deeper(leg_c, .25)))
    out += hoof(art, 61.6, 5, 3.4, '#1e1816') + hoof(art, 80.2, 5, 3.4, '#1e1816')
    lm = mat(leg_c, hi=lighter(leg_c, .4))
    for fl in legs_:
        out.append(path(sd(fl), art.lin([(0, lm['light']), (.6, lm['base']), (1, lm['shade'])], 0, 0, 1, 0)))
    out += hoof(art, 50.8, 5.4, 3.6, '#1e1816') + hoof(art, 88.8, 5.4, 3.6, '#1e1816')
    body = fleece(70, 66, 40, 27, 10, 3.8)
    out += solid(art, body, wool, (.4, .28), .82, '#f4f8ff', hl=.4)
    out.append(blob(art, 72, 84, 34, 9, wool['deep'], .35))
    # a few big soft locks inside the fleece (tone, not strands)
    for x, y, r in ((58, 58, 8), (78, 54, 8), (94, 66, 7), (68, 74, 8)):
        out.append(blob(art, x + 2, y + 3, r, r * .75, wool['deep'], .2))
        out.append(blob(art, x - 1, y - 1.5, r * .8, r * .6, '#ffffff', .45))
    return out


def ewe(art):
    """A ewe: a thick cream fleece, the bare face and legs dark (like a Suffolk), ears out to the side, no horns."""
    wool = dict(WHITE_FUR, base='#f3eee2', shade='#cdc2ae', deep='#9a8d76')
    face_m = mat('#3a302c', hi='#7a6a62')
    out = sheep_shape(art, wool, face_m, '#3a302c')
    head = [(38, 48), (30, 50), (20, 58), (14, 68), (14, 74), (20, 77), (28, 74), (36, 66), (42, 60)]
    out.append(blob(art, 40, 62, 10, 10, '#5a4a3a', .35))
    out += solid(art, head, face_m, (.4, .3), .85, '#a89a92', hl=.3)
    out.append(path(sd(fleece(40, 50, 9, 7, 7, 2)), art.ball(wool, .4, .3, .85)))          # the woolly top-knot
    out.append(path(sd([(34, 56), (44, 52), (50, 55), (42, 60)]), art.ball(face_m, .4, .3, .85)))
    out += dot_eye(art, 25, 61, 2, '#0e0a08')
    out.append(glint(24.6, 60.4, .9))
    out.append(path(sd([(14.5, 70), (16.5, 69), (17, 71.5), (15, 72)]), '#140e0c'))
    return out


def ram(art):
    """A ram: the fleece and a pale face, with heavy ridged horns curling round in a spiral beside the head."""
    wool = dict(WHITE_FUR, base='#f1ebdc', shade='#ccbfa6', deep='#988a70')
    face_m = mat('#e8dccb', hi='#ffffff')
    out = sheep_shape(art, wool, face_m, '#d8cab4', ram=True)
    head = [(38, 46), (28, 50), (18, 58), (12, 68), (13, 75), (20, 78), (28, 74), (36, 66), (42, 58)]
    out.append(blob(art, 40, 62, 10, 10, '#8a7a5a', .3))
    out += solid(art, head, face_m, (.4, .3), .85, '#ffffff', hl=.3)
    out.append(path(sd(fleece(40, 48, 9, 7, 7, 2)), art.ball(wool, .4, .3, .85)))
    out += dot_eye(art, 23, 61, 2)
    out.append(path(sd([(13, 70), (15, 69), (15.5, 71.5), (13.5, 72)]), '#6a5a4a'))
    # the horn: a thick band from the top of the head curling back, down and forward round the ear
    hm = mat('#c8a874', hi='#fff0d0')
    spiral = []
    for i in range(15):
        t = i / 14
        a = math.radians(-150 + t * 330)
        r = 15 - t * 7
        spiral.append((40 + math.cos(a) * r, 56 + math.sin(a) * r))
    outline = strip_pts(spiral, 9, 3.5)
    out.append(path(sd(r1(outline[::2])), art.ball(hm, .35, .3, .8)))
    for i in range(3, 13, 3):
        x, y = spiral[i]
        out.append(circle(x, y, 1.6, '#8a6a3a', .35))
    return out


def goat(art):
    """A goat standing: a lean brown-and-white body with a slightly arched back and round belly, the straight-nosed
    head held up with white face stripes, ears out sideways, a beard, horns curving back, a short upturned tail."""
    coat_ = mat('#b0773f', hi='#eebc86')
    cream = '#f7efe2'
    body = [(10, 47), (7.6, 52), (9, 57), (14, 59.6), (22, 58.4), (30, 61), (34, 69), (38, 79),
            (40, 86), (41, 95), (42.2, 101), (41.4, 108), (41, 113), (46.6, 113), (47, 108), (47.6, 101), (47, 94), (50, 87),
            (60, 89), (74, 89), (84, 85),
            (88, 83), (89, 92), (92, 99), (92.4, 106), (92, 113), (97.8, 113), (98, 106), (98.6, 99), (99.4, 90), (101.4, 80),
            (104, 68),
            (105, 61), (109, 55), (111, 50), (108, 50), (103.6, 54),
            (98, 52), (84, 53), (70, 55), (58, 51), (49, 42), (42, 32), (36, 27), (30, 29), (21, 36)]
    out = [shadow(art, 68, GROUND, 38, 4.2)]
    # the far horn
    out.append(horn(art, [(34, 30), (38, 18), (46, 10), (54, 10), (47, 14), (40, 24), (38, 31)], mat('#8a7a64')))
    farc = mix(coat_['base'], coat_['shade'], .7)
    for fl in ([(52, 84), (54, 95), (55, 101), (54.6, 108), (54.2, 113), (59.6, 113), (60, 108), (60.6, 101), (60, 94), (61, 84)],
               [(80, 82), (82, 92), (85, 99), (85.4, 106), (85, 113), (90.6, 113), (90.8, 106), (91.4, 99), (92, 90), (91, 80)]):
        out.append(far(art, fl, farc))
        out.append(inmark(art, fl, [(40, 100), (100, 100), (100, 114), (40, 114)], '#d8cdbd'))
    out += hoof(art, 57, 5.2, 3.6, '#3a302a', cloven=True) + hoof(art, 87.8, 5.2, 3.6, '#3a302a', cloven=True)
    out += solid(art, body, coat_, (.42, .3), .8, '#ffd09a', hl=.4)
    # white socks fading up, the pale belly, the white face stripes and muzzle
    out.append(inmark(art, body, [(30, 100), (110, 100), (110, 114), (30, 114)], cream))
    out.append(inmark(art, body, band((32, 30), (12, 46), 2.6, 3.4), cream))
    out.append(rtone(art, body, cream, .95, (9, 54), 7, mid=.7))
    out.append(inmark(art, body, [(26, 58), (32, 58), (38, 76), (36, 82), (30, 66)], cream, .8))
    out += [blob(art, 48, 64, 10, 12, '#ffffff', .22), blob(art, 66, 86, 18, 4, '#5a3410', .35),
            blob(art, 92, 62, 9, 10, '#ffffff', .16)]
    out += hoof(art, 43.8, 5.6, 3.8, '#3a302a', cloven=True) + hoof(art, 94.9, 5.6, 3.8, '#3a302a', cloven=True)
    # the beard, the ear held out sideways, the near horn, eye and nostril
    out.append(path(sd([(14, 58), (20.6, 59), (20.4, 66), (17, 72), (14.6, 65)]), art.ball(mat('#5a3e28', hi='#9a7a5a'), .4, .3, .9)))
    out.append(path(sd([(36, 34), (46, 34), (51, 37), (44, 39.4), (37, 38.6)]), art.ball(coat_, .4, .3, .85)))
    out.append(path(sd([(39, 35.6), (46, 36), (44, 37.6), (39, 37.4)]), '#e8b0a0', .8))
    out.append(horn(art, [(29, 30), (32, 18), (40, 8), (49, 6), (42, 11), (35, 22), (34, 31)], mat('#b8a888', hi='#fff4e0')))
    for t in (.3, .5, .7):
        x, y = 31 + (44 - 31) * t, 26 - (26 - 8) * t
        out.append(path(pd(strip_pts([(x - 2, y + 1), (x + 2, y - .5)], 1, .8)), '#7a6a50', .5))
    out += dot_eye(art, 25, 38, 2.2, '#2a1a08')
    out.append(blob(art, 24, 35, 4, 1.5, '#4a2a10', .3))
    out.append(path(sd([(8.6, 49), (10.6, 48), (11, 50.6), (9, 51.2)]), '#3a2a24'))
    return out


# ---------------------------------------------------------------- big cats

def big_cat_body(k=1.0):
    """A big cat walking, facing left: a big round head with a muzzle and rounded ears, the near foreleg reaching
    forward, the near hind leg pushing back (hock behind), the long tail curving down and up at the tip.
    k < 1 makes it leaner (belly higher, legs and tail thinner)."""
    b = 88 - (1 - k) * 18          # belly line
    lean = (1 - k) * 2
    return [(7, 58), (6.6, 63), (10, 68), (17, 71), (24, 72), (30, 70), (34, 74), (37, 82),
            (35 + lean, 94), (33 + lean, 103), (31 + lean, 109), (27, 112.6), (26.4, 116), (38, 116), (39, 112),
            (38 - lean, 105), (40 - lean, 97), (44, 90), (48, b - 2),
            (60, b), (74, b - 1),
            (84, b - 2), (88 - lean, 98), (95, 103), (97 - lean, 110), (95.6, 114), (96, 116), (106.4, 116), (105.6, 111),
            (103.4 + lean, 104), (104.4 + lean, 96), (102.4, 86), (103.4, 76),
            (106, 69), (111, 74 + lean), (114.4, 84), (116.4, 94), (120, 100), (124.4, 97), (121.6, 87), (117.6, 73),
            (111.6, 62), (104, 56),
            (92, 52 + lean), (76, 54 + lean), (60, 51 + lean), (46, 46), (36, 44), (30, 40), (28, 35), (23.5, 33.6), (20, 37.6),
            (17, 42), (12.6, 47), (9, 52.6)]


def big_cat_far(art, color, k=1.0):
    b = 88 - (1 - k) * 18
    return [far(art, [(48, b - 6), (51, 96), (52, 104), (52.6, 110), (51, 114), (52, 116), (61, 116), (61.6, 112), (60.4, 104),
                      (60, 96), (60, b - 4)], color),
            far(art, [(76, b - 6), (77, 96), (77.4, 104), (77, 110), (75.4, 114), (76, 116), (85, 116), (85.6, 112), (85, 104),
                      (86, 96), (85, b - 6)], color)]


def cat_face_side(art, body, eye_c, eye_l, nose_c, ruff='#fbf4ea'):
    """Muzzle, cheek ruff, ear, eye and nose of a big cat's head in profile (looking left)."""
    out = [inmark(art, body, [(5, 62), (14, 62), (26, 64), (34, 74), (24, 73), (10, 70)], ruff)]
    out.append(blob(art, 13, 60, 6, 4, ruff, .7))
    out.append(path(sd([(22, 37), (24, 35.4), (27, 37), (25.6, 41)]), '#2a1a12', .75))
    out += round_eye(art, 16, 50, 2.6, eye_c, eye_l, .45)
    out.append(path(sd([(5.6, 57), (9.6, 55.6), (9.8, 60), (6.4, 60.6)]), nose_c))
    out.append(path(sd([(8, 65), (13, 66), (18, 65), (13, 67)]), '#3a2016', .6))
    return out


def tiger(art):
    """A Bengal tiger walking: heavy, deep orange with black stripes, white chin, cheeks and belly, ringed tail."""
    coat_ = mat('#ee7f26', hi='#ffbe7a')
    body = big_cat_body()
    ink = '#1e1612'
    out = [shadow(art, 66, GROUND, 44, 4.2)]
    out += big_cat_far(art, mix(coat_['base'], coat_['shade'], .6))
    out += solid(art, body, coat_, (.42, .3), .78, '#ffc080', hl=.4)
    # stripes: tapering from the spine down the flanks, slightly bent, some paired; on the haunch, legs and tail
    for x, l, w in ((44, 14, 3.6), (52, 20, 3.8), (57, 14, 3), (64, 22, 3.8), (70, 15, 3), (77, 22, 3.8), (84, 18, 3.6),
                    (92, 16, 3.4)):
        y0 = 52 if x > 50 else 46
        out.append(inmark(art, body, band((x, y0 - 2), (x - 4, y0 + l), w, .6), ink))
    for a_, b_, w in (((98, 60), (103, 70), 2.8), ((90, 78), (101, 82), 2.6), ((92, 88), (102, 90), 2.4),
                      ((32, 94), (40, 93), 2.4), ((30, 102), (38, 102), 2.2), ((96, 100), (104, 98), 2.2),
                      ((109, 70), (114, 65), 2.8), ((113, 80), (119, 76), 2.8), ((115, 90), (121, 88), 2.8),
                      ((27, 44), (24, 50), 2), ((31, 47), (29, 55), 2.2), ((19, 42), (18, 45), 1.6)):
        out.append(inmark(art, body, band(a_, b_, w, w * .4), ink))
    out.append(inmark(art, body, spot(122, 97, 4, 4), ink))
    out += [blob(art, 50, 60, 12, 12, '#ffffff', .18), blob(art, 94, 66, 10, 10, '#ffffff', .15)]
    out += cat_face_side(art, body, '#e0a020', '#ffe070', '#c46a6a')
    return out


def leopard(art):
    """A leopard walking: lean and long, golden with black rosettes, a pale belly, the long spotted tail."""
    coat_ = mat('#e8b450', hi='#ffe6a0')
    body = big_cat_body(.8)
    ink = '#2a1a10'
    out = [shadow(art, 66, GROUND, 42, 4)]
    out += big_cat_far(art, mix(coat_['base'], coat_['shade'], .6), .8)
    out += solid(art, body, coat_, (.42, .3), .78, '#ffe0a0', hl=.4)
    # rosettes on the body: three dark crescents round a deeper golden centre; plain spots on head, legs and tail
    for cx, cy in ((48, 56), (62, 58), (76, 58), (90, 60), (56, 70), (70, 71), (84, 70)):
        out.append(dot(art, body, cx, cy, 3.2, 2.8, '#b8701e', .55))
        for a in (20, 140, 260):
            x, y = polar(cx, cy, 4.3, a + cx * 3)
            out.append(dot(art, body, x, y, 2.2, 1.4, ink, rot=a + cx * 3 + 90))
    for x, y in ((34, 94), (36, 104), (92, 100), (100, 108), (90, 84), (113, 80), (117, 90), (110, 68), (26, 46), (30, 54),
                 (20, 44), (40, 60)):
        out.append(dot(art, body, x, y, 1.7, 1.5, ink))
    out.append(inmark(art, body, spot(122, 97, 3.6, 3.6), ink))
    out += [blob(art, 50, 56, 12, 10, '#ffffff', .18), blob(art, 94, 62, 10, 10, '#ffffff', .15)]
    out += cat_face_side(art, body, '#c8a020', '#f0e070', '#a0645a', '#fbf2e0')
    return out

# ---------------------------------------------------------------- house cats

CAT_BODY = [
    # nose, forehead, the two pointed ears, nape, back, the tail held up in a question mark
    (9.4, 53), (10.4, 49), (13.4, 44), (15.4, 40.6), (17.4, 30), (23.4, 37.6), (29.4, 31), (32.4, 42), (37, 49), (46, 57),
    (60, 60), (76, 60), (88, 56), (93, 51), (96, 42), (96.4, 32), (93.6, 24), (95.6, 18), (101.4, 18), (106, 26), (108, 38),
    (106.4, 52), (102, 63),
    # hind leg pushing back: thigh, hock behind, paw
    (104, 73), (104.4, 84), (104.6, 94), (103, 104), (102, 112), (103, 116), (93.6, 116), (93.4, 112), (95.4, 103),
    (95, 95), (91, 88), (86, 85),
    (74, 87), (60, 87),
    # foreleg reaching forward
    (50, 85), (47, 94), (44, 102), (42, 109), (41, 113), (41.6, 116), (31, 116), (31.4, 112.6), (34.6, 107.6), (37.4, 99),
    (39, 90), (37, 80),
    # chest, throat, chin, mouth
    (32, 71), (27, 67), (20, 67), (14, 64), (10.4, 58.6)]

CAT_FAR = [[(52, 82), (54, 96), (54.6, 106), (54.4, 112), (53.4, 116), (61.4, 116), (61, 112), (61, 104), (61, 94), (61.4, 82)],
           [(80, 82), (82, 94), (84, 102), (84, 110), (83, 116), (91, 116), (91, 110), (90.6, 100), (89.6, 90), (88, 82)]]


def _house_cat(art, coat_, tint, far_c, eye_c, eye_l, nose_c, ear_in):
    body = CAT_BODY
    out = [shadow(art, 66, GROUND, 40, 4)]
    for fl in CAT_FAR:
        out.append(far(art, fl, far_c))
    out += solid(art, body, coat_, (.42, .3), .78, tint, hl=.42)
    out += [blob(art, 52, 62, 10, 10, '#ffffff', .18), blob(art, 94, 68, 9, 10, '#ffffff', .14)]
    out.append(path(sd([(17.8, 34), (21.6, 38), (19, 41.4), (16.8, 39.4)]), ear_in, .9))
    out += round_eye(art, 19, 50.6, 3.1, eye_c, eye_l, .32, 3.3)
    out.append(path(sd([(8.6, 52.4), (11.6, 51.6), (11.4, 54.8), (9, 55.2)]), nose_c))
    return out, body


def cat(art):
    """An orange tabby walking, tail up: pointed ears, slim legs, soft tabby stripes, a cream chin and chest."""
    coat_ = mat('#f0963c', hi='#ffd09a')
    out, body = _house_cat(art, coat_, '#ffc890', mix(coat_['base'], coat_['shade'], .6), '#78b02a', '#d4f07a', '#e87a8a',
                           '#f7a8a8')
    out.append(inmark(art, body, [(9, 58), (20, 58), (32, 66), (38, 82), (30, 74), (12, 66)], '#fcefdc'))
    stripe = '#c4621a'
    for x, l in ((50, 12), (60, 14), (70, 14), (80, 13), (89, 11)):
        y0 = 59 if x < 85 else 56
        out.append(inmark(art, body, band((x, y0 - 2), (x - 3, y0 + l), 3, .6), stripe, .85))
    for a_, b_ in (((95, 30), (106, 30)), ((96, 42), (108, 42)), ((96, 78), (104, 80)), ((36, 96), (45, 97)),
                   ((26, 42), (24, 47)), ((31, 45), (29, 50)), ((96, 20), (104, 20))):
        out.append(inmark(art, body, band(a_, b_, 2.4, 1.2), stripe, .85))
    out.append(path(sd([(11, 60), (15, 61), (19, 60.4), (15, 62)]), '#8a4a20', .55))
    out += whiskers_side(art)
    return out


def whiskers_side(art, color='#fffaf2', under='#6a4a2a'):
    out = []
    for a in (-4, 3):
        p0, p1 = (13, 58), (1, 58 + a)
        out.append(path(poly_d(r1(strip_pts([(p0[0], p0[1] + .8), (p1[0], p1[1] + .8)], 1.1, .3))), under, .35))
        out.append(path(poly_d(r1(strip_pts([p0, p1], 1.1, .3))), color))
    return out


def black_cat(art):
    """A black cat walking, tail up: glossy black coat with a cool sheen, bright yellow-green eyes."""
    coat_ = dict(hi='#6a6e80', light='#3e4152', base='#24252e', shade='#15161c', deep='#0a0a0e', bounce='#2a2c3a')
    out, body = _house_cat(art, coat_, '#7a86b0', '#121218', '#c8c020', '#fff27a', '#4a3a40', '#5a4048')
    out.append(blob(art, 66, 64, 18, 4, '#8a94c0', .25))           # the sheen along the back
    out += whiskers_side(art, '#c8ccd8', '#000000')
    return out


# ---------------------------------------------------------------- dogs

def dog_body(tail='up', muzzle=0):
    """A dog standing, facing left: head with a stop and a muzzle, deep chest, tucked belly, hock behind."""
    m = muzzle
    head = [(8 - m, 50), (8 - m, 55), (12 - m, 58), (17, 60), (24, 60), (30, 62), (34, 70), (38, 78)]
    fore = [(39, 86), (40, 96), (40.2, 105), (39.4, 111), (36.6, 113.4), (37, 116), (46.4, 116), (46.8, 112), (45.8, 104),
            (46.4, 95), (48.4, 86)]
    belly = [(58, 86), (70, 83), (81, 80)]
    hind = [(86, 82), (88, 93), (91.4, 101), (91.2, 109), (89.6, 113.4), (90, 116), (99.4, 116), (99.6, 112), (98.8, 104),
            (100.8, 97), (100.6, 88), (102.4, 76), (104, 64)]
    if tail == 'up':
        tl = [(106, 60), (112, 52), (116, 42), (117, 34), (114, 35), (109, 45), (102, 53)]
    elif tail == 'otter':
        tl = [(105, 62), (111, 70), (115, 82), (116, 90), (112, 90), (108, 78), (102, 66), (101, 58)]
    else:                                  # 'level': carried out behind (shepherd)
        tl = [(105, 64), (113, 74), (118, 86), (122, 94), (117, 95), (110, 84), (103, 70), (101, 60)]
    back = [(92, 52), (76, 54), (60, 52), (48, 48), (41, 40), (35, 33), (27, 30), (19, 33), (15, 40), (11, 45)]
    return head + fore + belly + hind + tl + back


DOG_FAR = [[(50, 82), (52, 96), (52.6, 105), (52, 111), (49.6, 113.4), (50, 116), (59, 116), (59.4, 112), (58.6, 104), (59, 94),
            (60, 82)],
           [(78, 78), (80, 92), (82.4, 100), (82.4, 108), (80.8, 113.4), (81.2, 116), (90, 116), (90.2, 112), (89.6, 104),
            (91.4, 97), (90, 80)]]


def _dog(art, coat_, tint, tail='up', far_c=None, muzzle=0):
    body = dog_body(tail, muzzle)
    out = [shadow(art, 68, GROUND, 40, 4)]
    for fl in DOG_FAR:
        out.append(far(art, fl, far_c or mix(coat_['base'], coat_['shade'], .65)))
    out += solid(art, body, coat_, (.42, .3), .78, tint, hl=.42)
    out += [blob(art, 50, 60, 11, 11, '#ffffff', .18), blob(art, 94, 64, 9, 10, '#ffffff', .14),
            blob(art, 68, 83, 14, 3.4, deeper(coat_['base'], .5), .3)]
    return out, body


def dog_nose_eye(art, m=0, eye=(21, 41)):
    out = dot_eye(art, eye[0], eye[1], 2.4)
    out.append(blob(art, eye[0], eye[1] - 3, 4, 1.6, '#3a1a08', .3))
    out.append(path(sd([(6.4 - m, 47.6), (10 - m, 46.6), (11 - m, 50.4), (7 - m, 51.6)]),
                    art.rad([(0, '#6a5a52'), (.4, '#2c221e'), (1, '#0c0806')], .4, .3, .8)))
    out.append(ellipse(8 - m, 48, 1.4, .8, WHITE, .5))
    out.append(path(sd([(9 - m, 55.6), (14, 56.6), (19, 56), (14, 57.6)]), '#3a1e10', .55))
    return out


def dog(art):
    """A friendly dog standing: tan coat, brown floppy ears, a cream muzzle, chest and tail tip (like 🐶)."""
    coat_ = dict(hi='#f6d2a0', light='#eab47a', base='#d99350', shade='#b9702e', deep='#8a4c1a', bounce='#c4793a')
    cream = '#f8ead6'
    out, body = _dog(art, coat_, '#ffd59a')
    out.append(inmark(art, body, [(6, 46), (14, 42), (22, 50), (28, 62), (14, 60), (6, 56)], cream))
    out.append(inmark(art, body, [(30, 62), (36, 66), (42, 80), (40, 92), (34, 80)], cream))
    out.append(inmark(art, body, [(110, 40), (116, 30), (120, 36), (114, 44)], cream))
    out.append(tone(art, body, [(0, cream, 0), (1, cream, .95)], (0, 108), (0, 114)))
    # the floppy ear hanging from the top of the head
    ear = [(26, 31), (33, 31), (36, 40), (35, 51), (31, 55), (28, 50), (27, 40)]
    out.append(blob(art, 33, 46, 5, 9, '#5a3010', .3))
    out.append(path(sd(ear), art.ball(dict(hi='#a8714a', light='#8a5530', base='#6d3e1e', shade='#522c12', deep='#341a08',
                                         bounce='#5a3218'), .35, .25, .9)))
    out += dog_nose_eye(art)
    return out


def guide_dog(art):
    """A guide dog: a yellow Labrador walking in its harness, the rigid handle rising up and back for the hand."""
    coat_ = mat('#e9bf74', hi='#fff0cc')
    out, body = _dog(art, coat_, '#fff0c0', 'otter')
    out.append(blob(art, 14, 50, 6, 4, '#fff4dc', .7))
    ear = [(26, 32), (32, 32), (35, 40), (33, 48), (29, 49), (27, 40)]
    out.append(path(sd(ear), art.ball(mat('#c8944a', hi='#f0c888'), .35, .25, .9)))
    out += dog_nose_eye(art)
    # the harness: a strap round the chest and one round the girth behind the forelegs, joined on the back
    strap = mat('#2c2c34', hi='#6a6a7a')
    out.append(inmark(art, body, band((44, 46), (36, 74), 4.6, 4.6), art.lin([(0, strap['light']), (1, strap['shade'])])))
    out.append(inmark(art, body, band((60, 50), (56, 88), 5, 5), art.lin([(0, strap['light']), (1, strap['shade'])])))
    out.append(inmark(art, body, band((40, 52), (60, 56), 3.6, 3.6), strap['base']))
    out.append(inmark(art, body, band((58, 66), (59, 72), 4.8, 4.8), '#f2f2f2'))
    # the handle: a stiff U rising from the girth strap, going up and back
    hfill = art.lin([(0, '#8a8a96'), (1, '#3a3a44')], 0, 0, 1, 0)
    out.append(strip(art, [(56, 52), (62, 38), (70, 24), (74, 21)], 3.2, 3, hfill))
    out.append(strip(art, [(62, 53), (68, 40), (76, 27), (79, 24)], 3.2, 3, hfill))
    out.append(strip(art, [(72, 20), (78, 22), (81, 25)], 4.4, 4.4, art.lin([(0, '#5a5a66'), (1, '#1e1e26')])))
    return out


def service_dog(art):
    """A service dog: a German shepherd standing with upright ears, black saddle, in a red working vest."""
    coat_ = mat('#c98a48', hi='#f2c890')
    out, body = _dog(art, coat_, '#ffd090', 'level', muzzle=1)
    # the black saddle and the dark muzzle
    out.append(rtone(art, body, '#2a1e18', .95, (72, 50), 34, mid=.75, sy=.6))
    out.append(rtone(art, body, '#2a1e18', .9, (8, 52), 10, mid=.6))
    out.append(blob(art, 25, 33, 6, 3, '#2a1e18', .6))
    # upright pointed ears
    ear = [(27, 33), (29, 20), (32, 18), (36, 30), (34, 36)]
    out.append(path(sd(ear), art.ball(mat('#3a2a20', hi='#7a6050'), .4, .3, .85)))
    out.append(path(sd([(29.6, 31), (31, 22), (33.4, 30)]), '#c98a7a', .7))
    out += dog_nose_eye(art, 1)
    # the vest: a red jacket over the back and the chest strap, a white band on its side
    vest = [(46, 50), (60, 53), (78, 54), (84, 56), (84, 74), (78, 80), (60, 82), (48, 80), (44, 66)]
    vm = mat('#e8343c', hi='#ff8a8a')
    out.append(path(sd(vest), art.ball(vm, .4, .3, .85)))
    out.append(path(sd([(52, 62), (78, 62), (78, 70), (52, 70)], .3), '#ffffff'))
    out.append(path(sd([(62, 63), (68, 63), (68, 69), (62, 69)], .3), '#e8343c'))
    out.append(inmark(art, body, band((44, 50), (36, 76), 4, 4), vm['shade']))
    out.append(blob(art, 64, 79, 18, 2.6, '#5a0a10', .35))
    return out


def poodle(art):
    """An apricot standard poodle in continental clip, standing: ONE silhouette whose outline carries the lobed
    pompons (topknot, ear feathering, the mane over chest and shoulders, hip rosette, leg bracelets, tail pom) and the
    slim shaved parts (muzzle, loin, legs with their joints); the fluff and the shaved coat are told by tone."""
    coat_ = dict(hi='#fff2e2', light='#f8d4ac', base='#eab27c', shade='#c98450', deep='#9a5a2c', bounce='#d08c58')
    body = [(7, 45), (8, 49), (14, 51), (20, 52),
            # the mane over the chest
            (25, 56), (23, 62), (26, 68), (25, 74), (30, 80),
            # foreleg: shaved, a bracelet at the pastern
            (36.6, 84), (37.4, 93), (37.4, 99), (34.4, 101), (33.4, 106), (35.4, 110), (36, 113), (35.4, 116), (44.4, 116),
            (44.8, 112), (47, 109.6), (47.6, 104), (45.6, 99.4), (45, 93), (45.6, 86),
            # the lower edge of the mane, the shaved belly
            (50, 85), (56, 84), (61, 79), (70, 75), (80, 74),
            # hind leg: shaved thigh and hock, a bracelet
            (84, 78), (85.4, 88), (88.6, 96), (89, 99.6), (86, 101), (85.2, 106), (87.4, 110), (88, 113), (87.4, 116),
            (96.4, 116), (96.8, 112), (99.2, 109.6), (100, 104), (97.6, 99.6), (98.6, 94), (98.4, 87),
            # the hip rosette, the tail with its pom
            (103, 81), (105.4, 73), (103.6, 65), (102, 59), (106, 51), (108.6, 43), (112.4, 39), (113, 32.6), (109, 28.4),
            (103.6, 29), (100.6, 33.4), (102, 38.6), (104.6, 41.4), (102.6, 49), (98.6, 56),
            # the shaved loin, the top of the mane, the neck, the topknot, the long shaved muzzle
            (88, 57), (74, 55), (66, 52), (61, 46.4), (55, 43.4), (49, 40.4), (43.4, 40), (40.4, 35.6), (39, 30),
            (37.6, 24.6), (33, 19.6), (26.4, 18.6), (20.4, 22.4), (16.6, 28.6), (15, 35), (11, 40)]
    out = [shadow(art, 66, GROUND, 40, 4)]
    farc = mix(coat_['base'], coat_['shade'], .7)
    # far legs (shaved, with bracelets) behind
    for x in (54, 80):
        out.append(far(art, [(x - 3.4, 82), (x + 3.4, 82), (x + 2.6, 99), (x + 5, 101), (x + 5.4, 108), (x + 3.4, 113),
                             (x + 3.6, 116), (x - 4.2, 116), (x - 3.8, 113), (x - 5.6, 108), (x - 5, 101), (x - 2.4, 99)], farc))
    out += solid(art, body, coat_, (.4, .3), .8, '#fff0dc', hl=.38)
    # the shaved parts a tone smoother and deeper: loin, legs, muzzle
    sh = coat_['shade']
    out.append(rtone(art, body, sh, .6, (86, 66), 22, mid=.7, sx=1.1))
    for leg_ in ([(34, 83), (48, 83), (47, 99), (35, 99)], [(83, 80), (100, 82), (99, 99), (87, 99)]):
        out.append(inmark(art, body, leg_, sh, .4))
    out.append(inmark(art, body, [(4, 40), (14, 36), (20, 42), (20, 53), (6, 52)], sh, .35))
    # the pompons as soft volumes of the coat: a light on top, a soft shadow under each
    for cx, cy, rx, ry in ((27, 25, 8, 5), (36, 54, 10, 12), (49, 50, 8, 6), (103, 73, 3.6, 6), (107, 34, 4, 3),
                           (40, 104, 4.4, 3), (92, 104, 4.4, 3)):
        out.append(blob(art, cx - 1, cy - ry * .4, rx, ry, '#ffffff', .4))
    for cx, cy, rx, ry, rot in ((44, 80, 14, 3.4, -8), (100, 82, 4, 2.4, 0), (40, 111, 5, 1.8, 0), (92, 111, 5, 1.8, 0),
                                (28, 34, 9, 2.6, 0), (38, 78, 10, 3, 10)):
        out.append(blob(art, cx, cy, rx, ry, coat_['deep'], .4, rot))
    # the ear: long feathering hanging over the neck, a deeper edge all round it
    ear = [(27, 36), (33, 34), (37, 40), (38, 50), (36, 58), (31, 62), (27, 58), (26, 50), (25, 42)]
    out.append(path(sd(ear), coat_['deep'], .3))
    out.append(path(sd([(x - .6, y - 1) for x, y in ear]), art.ball(coat_, .4, .3, .9)))
    out.append(blob(art, 30, 44, 4, 6, '#ffffff', .35))
    out += dot_eye(art, 19, 37, 2.2)
    out.append(blob(art, 19, 34, 4, 1.5, coat_['deep'], .35))
    out.append(path(sd([(5.6, 43.6), (9, 42.6), (9.6, 46.4), (6, 47.4)]), '#2c1e18'))
    out.append(path(sd([(9, 49.4), (13, 50.2), (17, 50), (13, 51)]), '#6a3a1e', .5))
    return out


# ---------------------------------------------------------------- primates

def ufill(art, m, cx, cy, r):
    """ONE volume gradient in user space: every part filled with it merges seamlessly into one block."""
    m = soft(m)
    return art.rad([(0, m['hi']), (.25, m['light']), (.55, m['base']), (.85, m['shade']), (.97, m['deep']), (1, m['bounce'])],
                   cx, cy, r, user=True)


def monkey(art):
    """A monkey sitting, three-quarter view: brown fur, the peach face of 🐵, arms on its knees, the long tail curling."""
    fur = mat('#94592f', hi='#d9a273')
    skin = mat('#f2c596', hi='#fff1dc')
    f = ufill(art, fur, 50, 40, 86)
    out = [shadow(art, 66, 116, 36, 4)]
    out.append(strip(art, [(84, 110), (100, 112), (112, 104), (117, 90), (114, 78), (106, 76), (104, 84), (108, 88)], 6, 3.4,
                     art.lin([(0, fur['light']), (1, fur['shade'])], 0, 0, 1, 1)))
    body = [(58, 14), (73, 17), (80, 27), (84, 33), (92, 32), (96, 40), (92, 48), (82, 49), (78, 56), (86, 64), (92, 76),
            (94, 90), (93, 102), (95, 108), (88, 113), (78, 116), (64, 116), (50, 116), (40, 114), (33, 110), (30, 103), (30, 90),
            (32, 76), (38, 64), (36, 56), (32, 49), (23, 47), (20, 39), (25, 32), (33, 33), (38, 23), (45, 16)]
    out.append(path(sd(body), f))
    out.append(coat(art, body, '#e0a070', hl=.35))
    out.append(blob(art, 28, 40, 4.5, 6, skin['shade'], .9))
    out.append(blob(art, 88, 40, 4.5, 6, skin['shade'], .9))
    # the arms and knees: soft grooves and lights carved in the block
    for s_ in (-1, 1):
        x = 62 + s_ * 20
        out.append(blob(art, x - s_ * 4, 88, 3, 18, fur['deep'], .35))
        out.append(blob(art, x + s_ * 2, 84, 4, 14, '#ffffff', .12))
    out.append(path(sd([(62, 70), (72, 76), (74, 94), (62, 102), (50, 94), (52, 76)]), art.ball(skin, .42, .3, .8)))
    for x in (46, 78):
        out.append(blob(art, x, 102, 9, 6, '#ffffff', .14))
    for x in (40, 84):
        out.append(path(sd([(x - 6, 109), (x + 6, 109), (x + 7, 115), (x - 7, 115)]), art.ball(skin, .4, .3, .9)))
    # the face of 🐵, smaller
    face = [(58, 34), (64, 28), (74, 28), (80, 36), (80, 46), (76, 54), (77, 62), (70, 70), (58, 72), (46, 70), (40, 62),
            (41, 54), (36, 46), (36, 36), (42, 28), (52, 28)]
    out += solid(art, face, skin, (.42, .3), .8, '#ffe2c0', hl=.25)
    out += animal_eye(art, 48, 42, 4.4, 5.4) + animal_eye(art, 68, 42, 4.4, 5.4)
    out += [ellipse(55, 56, 1.8, 1.4, '#6a3418'), ellipse(61, 56, 1.8, 1.4, '#6a3418')]
    out.append(path(band_d(58, 56, 10, 2.6, 35, 145), art.lin([(0, '#7a3a1a'), (1, '#4a1e0a')])))
    out.append(path(sd([(54, 17), (57, 9), (63, 7), (66, 11), (62, 12), (63, 17)]), fur['base']))
    return out


def gorilla(art):
    """A silverback gorilla knuckle-walking in three-quarter view: the domed head with its crest held low in front,
    the face of dark grey skin (brow ridge, broad nose), massive shoulders and long arms on the knuckles, short legs,
    black fur with the silver saddle on the back."""
    fur = mat('#34343c', hi='#7a7c88')
    out = [shadow(art, 66, GROUND, 44, 4.4)]
    # far arm and far leg behind
    out.append(far(art, [(58, 50), (66, 52), (70, 72), (70, 96), (70, 108), (72, 116), (58, 116), (59, 108), (59, 94), (58, 72)],
                   '#1e1e24'))
    out.append(far(art, [(80, 80), (88, 82), (90, 96), (92, 110), (94, 116), (80, 116), (80, 108), (80, 94)], '#1e1e24'))
    body = [(24, 21), (31, 22), (36, 28), (40, 30), (46, 23), (58, 20), (74, 28), (90, 40), (102, 55), (106, 68),
            (104, 82), (102, 94), (102.6, 106), (105, 111), (104.6, 116), (86, 116), (86, 112), (89, 106), (87, 96), (84, 88),
            (76, 85), (64, 87),
            (56, 85), (52, 96), (50, 105), (52, 111), (51, 116), (31, 116), (29.4, 111), (32, 105), (33.4, 92), (35, 79),
            (36, 70), (31, 66), (22, 65), (15, 61), (11.6, 53), (12.4, 44), (14.6, 34), (18.6, 26)]
    out += solid(art, body, fur, (.42, .28), .8, '#9aa0b8', hl=.38)
    # the head as its own rounded volume: a soft shadow where it meets the shoulders and the chest
    out += [blob(art, 38, 44, 6, 14, '#000000', .45, -15), blob(art, 32, 66, 10, 4, '#000000', .4)]
    # the silver saddle along the back and the rump
    out.append(rtone(art, body, '#c4c8d0', .95, (84, 50), 24, mid=.5, sx=1.25, sy=.62, rot=30))
    # the arm in front of the chest: a soft shade along its back edge, light on the shoulder and the crest
    out += [blob(art, 55, 94, 4, 16, '#000000', .5), blob(art, 50, 40, 12, 12, '#ffffff', .16),
            blob(art, 26, 28, 7, 4, '#ffffff', .25), blob(art, 40, 84, 4, 18, '#ffffff', .14),
            blob(art, 92, 98, 3.4, 9, '#000000', .3)]
    # the face: grey skin a tone lighter than the fur, a heavy brow ridge, small deep eyes, a broad nose
    face = [(15, 39), (24, 38), (31, 42), (31.4, 52), (28, 61.6), (20, 64), (13.6, 60), (12, 50), (12.6, 43)]
    out.append(path(sd(face), art.ball(mat('#5e5e6a', hi='#a4a4b2'), .4, .3, .85)))
    out.append(path(sd([(12.6, 41.6), (21, 37.6), (31, 40.6), (26, 44), (20, 43), (14, 45)]), '#26262c'))
    out += dot_eye(art, 17.6, 46.6, 1.7, '#2a1406') + dot_eye(art, 25.4, 46.6, 1.7, '#2a1406')
    nose = [(18, 49.6), (22.6, 49.6), (25, 54), (21, 56), (16, 54.6)]
    out.append(path(sd(nose), '#46464f'))
    out += [ellipse(18.6, 53.8, 1.7, 1.1, '#141418'), ellipse(22.8, 53.8, 1.7, 1.1, '#141418')]
    out.append(path(sd([(16, 59), (21, 59.8), (26, 58.6), (21, 60.8)]), '#141418', .7))
    return out


def orangutan(art):
    """An orangutan hanging from a branch by one very long arm, the other arm reaching down, legs drawn up: shaggy
    orange-red hair, a dark grey-brown face."""
    fur = mat('#c8561c', hi='#f2a060')
    f = ufill(art, fur, 46, 46, 80)
    out = []
    # the branch
    out.append(path(sd([(2, 12), (60, 9), (126, 13), (126, 21), (64, 18), (2, 21)], .5),
                    art.lin([(0, '#a07448'), (.5, '#7a5230'), (1, '#4e321c')])))
    # the hanging arm: from the hand round the branch down to the shoulder
    arm = [(53, 10), (62, 9), (64, 18), (66, 30), (70, 46), (60, 50), (56, 32), (52, 18)]
    out.append(path(sd(arm), f))
    # the body with the head, the legs drawn up and the other arm reaching down (one block)
    body = [(46, 38), (56, 40), (68, 46), (80, 56), (85, 68), (86, 80), (94, 84), (101, 92), (98, 100), (90, 104), (84, 100),
            (90, 96), (84, 90), (76, 92), (68, 98), (66, 106), (58, 108), (56, 100), (60, 92), (52, 88), (44, 84), (40, 94),
            (36, 106), (37, 114), (30, 118), (24, 114), (24, 104), (27, 90), (29, 76), (31, 64), (32, 54), (36, 44)]
    out.append(path(sd(body), f))
    out.append(coat(art, body, '#ffb070', hl=.3))
    # shaggy hair hanging from the arms and the flanks: a few long soft locks of deeper tone
    for pts in ([(28, 82), (30, 96), (33, 92)], [(62, 28), (64, 42), (66, 36)], [(80, 64), (84, 78), (85, 70)]):
        out.append(path(sd(pts), fur['deep'], .35))
    out += [blob(art, 40, 70, 8, 14, '#ffffff', .12), blob(art, 66, 74, 10, 14, '#ffffff', .1),
            blob(art, 56, 90, 10, 5, fur['deep'], .35), blob(art, 36, 64, 4, 10, fur['deep'], .3)]
    out.append(path(sd([(84, 98), (90, 100), (96, 99), (92, 105), (86, 104)]), '#5a3a2a'))
    out.append(path(sd([(57, 102), (63, 104), (67, 102), (66, 108), (58, 109)]), '#5a3a2a'))
    out.append(blob(art, 80, 92, 8, 3, fur['deep'], .4, -20))
    out.append(path(sd([(26, 112), (32, 114), (34, 118), (28, 120)]), '#5a3a2a'))
    # the face: dark skin, small close eyes, the broad muzzle, framed by the orange hair
    face = [(46, 46), (54, 46), (58, 52), (58, 62), (54, 70), (46, 72), (39, 68), (37, 60), (39, 51)]
    out.append(path(sd(face), art.ball(mat('#5a4038', hi='#9a7a6a'), .4, .3, .85)))
    out.append(path(sd([(41, 70), (47, 72), (54, 70), (56, 64), (48, 66), (40, 64)]), '#7a5a4a', .8))
    out += dot_eye(art, 44.6, 54.6, 1.8) + dot_eye(art, 51.4, 54.6, 1.8)
    out += [ellipse(46.6, 61, 1, .8, '#1e120c'), ellipse(49.4, 61, 1, .8, '#1e120c')]
    out.append(path(sd([(44, 66), (48, 67), (52, 66), (48, 68)]), '#2a1810', .7))
    return out


DRAW = {
    '1f40e': horse,
    '1f984': unicorn,
    '1f993': zebra,
    '1f98c': deer,
    '1f404': cow,
    '1f402': ox,
    '1f403': water_buffalo,
    '1f9ac': bison,
    '1f416': pig,
    '1f417': boar,
    '1f411': ewe,
    '1f40f': ram,
    '1f410': goat,
    '1f405': tiger,
    '1f406': leopard,
    '1f408': cat,
    '1f408-200d-2b1b': black_cat,
    '1f415': dog,
    '1f9ae': guide_dog,
    '1f415-200d-1f9ba': service_dog,
    '1f429': poodle,
    '1f412': monkey,
    '1f98d': gorilla,
    '1f9a7': orangutan,
}
