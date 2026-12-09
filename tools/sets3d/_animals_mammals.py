"""SavEmojis Color 3D (style B) — full-body mammals (A): primates, dogs, cats, horses, deer, cattle, pigs, sheep and goat.

Every animal faces left in a natural side or three-quarter pose. The near body, near legs, neck, head and tail are ONE
silhouette with one volume gradient (`solid`); the far legs are one shape behind it, a tone deeper; shoulder, haunch,
belly and jowl are soft tones kept inside the silhouette; hooves and horns are their own material; markings are
cut exactly to the silhouette (`inmark`)."""

from sets3d._animals_k import *  # noqa: F401,F403

from kit3d import glass as _kit_glass

# ---------------------------------------------------------------- compact output (the files stay small)


def _n1(v):
    t = f'{v:.1f}'.rstrip('0').rstrip('.')
    return '0' if t in ('-0', '') else t


def _t(v):
    """A length in tenths as compact text: 12 -> 1.2, -5 -> -.5, 30 -> 3."""
    t = f'{v / 10:.1f}'.rstrip('0').rstrip('.')
    t = t.replace('0.', '.', 1) if t.startswith(('0.', '-0.')) else t
    return '0' if t in ('-0', '', '-') else t


def _join(nums):
    out = ''
    for v in nums:
        t = _t(v)
        out += t if (not out or t[0] == '-') else ' ' + t
    return out


def sd(pts, k=1.0):
    """The smooth closed outline through the anchors (Catmull-Rom), relative, every number to one decimal."""
    n = len(pts)
    cur = (round(pts[0][0] * 10), round(pts[0][1] * 10))
    d = f'M{_n1(cur[0] / 10)} {_n1(cur[1] / 10)}c'
    segs = []
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6 * k, p1[1] + (p2[1] - p0[1]) / 6 * k)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6 * k, p2[1] - (p3[1] - p1[1]) / 6 * k)
        q = [(round(x * 10), round(y * 10)) for x, y in (c1, c2, p2)]
        segs.append(_join([q[0][0] - cur[0], q[0][1] - cur[1], q[1][0] - cur[0], q[1][1] - cur[1],
                           q[2][0] - cur[0], q[2][1] - cur[1]]))
        cur = q[2]
    return d + ''.join(sg if sg[0] == '-' or j == 0 else ' ' + sg for j, sg in enumerate(segs)) + 'z'


def pd(pts):
    """A closed polygon, relative, every number to one decimal."""
    q = [(round(x * 10), round(y * 10)) for x, y in pts]
    nums = []
    for a, b in zip(q, q[1:]):
        nums += [b[0] - a[0], b[1] - a[1]]
    return f'M{_n1(q[0][0] / 10)} {_n1(q[0][1] / 10)}' + ('l' + _join(nums) if nums else '') + 'z'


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


def tone(art, pts, stops, p0, p1, k=1.0, region=None):
    """A linear tone laid on the body; with `region` (convex, where the tone is not clear) only that part is drawn."""
    d = sd(pts, k)
    if region:
        part = clip(sil(pts), region)
        if len(part) > 2 and len(pd(part)) < len(d):
            d = pd(part)
    return path(d, art.lin(stops, p0[0], p0[1], p1[0], p1[1], user=True))


def below(y): return [(-20, y), (150, y), (150, 150), (-20, 150)]
def above(y): return [(-20, -20), (150, -20), (150, y), (-20, y)]


def rtone(art, pts, color, op, c, r, k=1.0, mid=.5, sx=1.0, sy=1.0, rot=0):
    """A soft radial tone laid on the body: only the part of the body inside the tone's ellipse is drawn (the gradient
    is clear at its edge), unless the whole outline is shorter."""
    t = None
    if sx != 1 or sy != 1 or rot:
        t = (f'translate({num(c[0])} {num(c[1])}) rotate({num(rot)}) scale({num(sx)} {num(sy)}) '
             f'translate({num(-c[0])} {num(-c[1])})')
    g = art.rad([(0, color, op), (mid, color, op * .55), (1, color, 0)], c[0], c[1], r, user=True, transform=t)
    ca, sa = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    e = []
    for i in range(24):
        a = math.radians(i * 15)
        x, y = r * sx * math.cos(a), r * sy * math.sin(a)
        e.append((c[0] + x * ca - y * sa, c[1] + x * sa + y * ca))
    whole, part = sd(pts, k), clip(sil(pts), e)
    d = pd(part) if len(part) > 2 else ''
    if not d:
        return ''
    return path(d if len(d) < len(whole) else whole, g)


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


def scale_at(pts, c, k):
    """Points scaled by k round c (to give a head emoji proportions: c sits at the joint of head and neck)."""
    return [(c[0] + (x - c[0]) * k, c[1] + (y - c[1]) * k) for x, y in pts]


def at(c, k):
    """The SVG transform of scale_at (for the parts drawn inside the head)."""
    return f'translate({_n1(c[0])} {_n1(c[1])}) scale({num(k)}) translate({_n1(-c[0])} {_n1(-c[1])})'


def fit(parts, pts, x0=3, x1=125, top=3, ground=GROUND):
    """Fit a drawing into the frame: scaled round the middle of the ground line so that the anchors pts span at most
    x0..x1 and stay below top; the feet stay on the ground."""
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    k = min(1, (x1 - x0) / (max(xs) - min(xs)), (ground - top) / (ground - min(ys)))
    cx = (min(xs) + max(xs)) / 2
    return [group(parts, f'translate({_n1(64 - cx * k)} {_n1(ground * (1 - k))}) scale({num(k)})')] if (k < 1 or abs(cx - 64) > 1) \
        else parts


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

HORSE_C, HORSE_K = (31, 30), 1.2


def horse_shape(art, coat_, ground=GROUND, light='#f0b070', far_c=None, far_marks=None):
    """A horse walking, facing left: the head (emoji-sized) on a strong neck, the near foreleg stepping forward
    (forearm, knee, cannon, fetlock), the near hind leg pushing back (gaskin, hock behind); (parts, outline)."""
    head = scale_at([(31, 8), (30, 3), (27, 2), (24, 9), (19, 14), (12, 27), (7, 37), (4, 44), (6, 50), (12, 52), (20, 49),
                     (26, 46)], HORSE_C, HORSE_K)
    neck = [(31, 46), (35, 54), (37, 64), (36, 74)]
    fore = [(36, 82), (34.4, 92), (32.4, 100), (31, 107), (30, 111), (28, 113), (35.6, 113), (37, 110), (37.8, 104), (39, 99),
            (43, 90), (49, 83)]
    belly = [(58, 83), (70, 84), (82, 81)]
    hind = [(88, 79), (92, 88), (98, 96), (101, 104), (103, 109), (104, 113), (110.6, 113), (110, 108), (107.4, 100),
            (106.6, 94), (104, 86), (105, 76), (106, 66)]
    back = [(104, 52), (97, 47), (84, 50), (70, 51), (57, 45), (47, 38), (39, 28)]
    body = head + neck + fore + belly + hind + back
    fc = far_c or mix(coat_['base'], coat_['shade'], .75)
    out = [shadow(art, 70, ground, 46, 4.2)]
    for fl in ([(50, 80), (54, 92), (54.4, 100), (54, 107), (54, 113), (60.4, 113), (60.4, 107), (60.4, 100), (61, 91), (61, 82)],
               [(80, 78), (83, 88), (84, 96), (82.6, 104), (81, 109), (80, 113), (86.6, 113), (88, 108), (90, 102), (92, 95),
                (92, 86), (91, 76)]):
        out.append(far(art, fl, fc))
        if far_marks:
            out += far_marks(fl)
    out += hoof(art, 57.2, 6.6, 4.6, '#2e2420', ground) + hoof(art, 83.4, 6.6, 4.6, '#2e2420', ground)
    out += solid(art, body, coat_, (.42, .3), .78, light, hl=.4)
    dk = deeper(coat_['base'], .5)
    out += [blob(art, 48, 58, 12, 14, '#ffffff', .2), blob(art, 94, 62, 11, 12, '#ffffff', .18),
            blob(art, 68, 80, 20, 4, dk, .35), blob(art, 40, 88, 2.6, 5, dk, .3), blob(art, 95, 84, 3, 6, dk, .3, -25),
            blob(art, 38, 100, 2, 2.6, '#ffffff', .2), blob(art, 104, 96, 2, 2.6, '#ffffff', .18)]
    out += hoof(art, 32.2, 7.4, 5, '#2e2420', ground, lean=-.6) + hoof(art, 107.4, 7.4, 5, '#2e2420', ground, lean=.6)
    return out, body


def horse_hair(art, mane_m, tail=True, forelock=True):
    """A full dark mane along the crest (its locks falling over the neck) and a long flowing tail."""
    out = []
    crest = scale_at([(31, 6), (37, 16)], HORSE_C, HORSE_K) + [(44, 28), (52, 37), (60, 43), (56, 47), (50, 48), (46, 44),
                                                                (42, 44), (38, 37), (34, 32)] + \
        scale_at([(29, 22), (27, 13)], HORSE_C, HORSE_K)
    out += solid(art, crest, mane_m, (.4, .3), .9, glass=False)
    if forelock:
        out.append(group([path(sd([(28, 8), (22, 12), (17, 22), (23, 18), (29, 15)]), mane_m['base'])], at(HORSE_C, HORSE_K)))
    if tail:
        out += solid(art, [(101, 48), (109, 52), (114, 64), (116, 80), (114, 96), (110, 106), (107, 100), (107, 88), (105, 72),
                           (102, 60)], mane_m, (.35, .3), .9, glass=False)
    return out


def horse_face_marks(art, eye_c='#1a0e06', nostril='#2a140a'):
    out = dot_eye(art, 19, 25, 2.5, eye_c)
    out.append(blob(art, 18, 22, 4, 1.6, '#3a1a08', .3, -40))
    out += [blob(art, 20, 38, 7, 7, '#ffffff', .22), blob(art, 26, 40, 2.5, 7, '#5a2a0a', .3, 20)]
    out.append(path(sd([(7, 43), (10, 41), (11.5, 44), (8.5, 46.5)]), nostril, .8))
    out.append(path(sd([(8, 49.5), (13, 49.6), (17, 49), (13, 50.8)]), nostril, .45))
    return [group(out, at(HORSE_C, HORSE_K))]


def unicorn(art):
    """The head and neck of a white unicorn looking left (like 🐴): a BIG golden spiral horn, a bold pastel rainbow mane,
    the white coat shaded in cool lilac."""
    white = dict(WHITE_FUR, base='#f2eef8', shade='#ab9cd0', deep='#6e5e98', bounce='#a8b4e8')
    out = []
    head = [(64, 7), (61, 18), (52, 27), (40, 43), (29, 60), (21, 76), (14, 89), (14, 99), (22, 106), (33, 105), (44, 98),
            (56, 92), (68, 86), (76, 92), (84, 108), (88, 122), (104, 126), (122, 122), (120, 96), (110, 62), (96, 34), (84, 20),
            (80, 8), (74, 4), (72, 14), (68, 4)]
    out.append(shadow(art, 104, 125, 26, 4, .25))
    out += solid(art, head, white, (.38, .3), .85, '#f0e8ff')
    out.append(tone(art, head, [(0, '#8a7ab8', 0), (.5, '#8a7ab8', .2), (1, '#5e4e94', .6)], (30, 40), (100, 120)))
    out += [blob(art, 52, 58, 13, 15, '#ffffff', .5), blob(art, 40, 72, 8, 5, '#ff8ab0', .35)]
    # the mane: one mass of locks falling along the neck, banded pink, lilac, blue (bold pastel)
    mane = [(70, 9), (83, 14), (98, 28), (111, 46), (121, 70), (126, 96), (126, 118), (117, 108), (111, 90), (102, 72),
            (92, 54), (82, 40), (72, 30)]
    out += solid(art, mane, mat('#ff86c0', hi='#ffd0e6'), (.4, .3), .85, '#ffc8e4', hl=.3)
    for c, a_, w in (('#a47af2', (82, 12), 9), ('#58b8f6', (98, 18), 9), ('#ffd45a', (110, 26), 6)):
        out.append(inmark(art, mane, band(a_, (a_[0] + 34, a_[1] + 94), w, w + 2), c, .95))
    out.append(path(sd([(67, 11), (57, 17), (50, 30), (59, 27), (68, 22)]), '#ff86c0'))
    out.append(path(sd([(66, 14), (60, 19), (56, 27), (62, 24)]), '#a47af2'))
    # the horn: long and thick, a golden spiral cone from the forehead, pointing up and forward
    base0, base1, tip = (51, 26), (67, 15), (34, -8)
    out.append(path(sd([base0, (tip[0] - .8, tip[1] + 1), (tip[0] + .8, tip[1] - .5), base1], .3),
                    art.lin([(0, '#fff0a0'), (.45, '#f6b81c'), (1, '#b87406')], 0, 0, 1, .4)))
    for t in (.16, .34, .52, .7):
        cx_, cy_ = 59 + (tip[0] - 59) * t, 20.5 + (tip[1] - 20.5) * t
        w = 7.4 * (1 - t)
        out.append(path(poly_d(r1(strip_pts([(cx_ - w * .75, cy_ + w * .2), (cx_ + w * .7, cy_ - w * .75)], 1.7, 1))),
                        '#9a6006', .7))
    out += dot_eye(art, 48, 42, 3.4)
    out.append(blob(art, 47, 37, 6, 2.4, '#5a4a70', .3, -30))
    out.append(path(sd([(17, 89), (22, 85), (25, 89), (21, 93)]), '#6a4a7a', .9))
    out.append(path(sd([(20, 103), (27, 101), (34, 102), (27, 103)]), '#6a4a7a', .6))
    # the whole head, horn tip to the end of the neck, inside the frame
    return fit(out, head + mane + [tip], ground=126)


def zebra(art):
    """A plains zebra walking (the horse's build): a distinct head with two big upright rounded ears (white, black
    tips), the black muzzle, the jaw and the throat; a short upright striped brush mane; bold black stripes that follow
    the body (across the face and the neck, down the barrel, chevrons on the haunch, rings on the legs); a thin tail
    with a black tuft."""
    white = dict(WHITE_FUR, base='#fbfaf8', shade='#c8c2ba', deep='#8c8276')
    black = '#1e1b1c'
    K, C = HORSE_K, HORSE_C

    def legs(fl):
        return [inmark(art, fl, band((40, y), (100, y - 1), 3.6, 3.6), black) for y in (90, 98, 106)]
    # the far ear, behind the head
    fear = scale_at([(31, 9), (33, 0), (36, -6.4), (39.4, -5.6), (38.6, 2), (35, 11)], C, K)
    out = [path(sd(fear), '#c4bcb2'), inmark(art, fear, scale_at(spot(37.6, -5.6, 3.6, 2.6), C, K), black)]
    shp, body = horse_shape(art, white, light='#ffffff', far_c='#d2ccc2', far_marks=legs)
    out += shp
    # stripes, bold and few, each following the form under it
    for a_, b_, w0, w1 in (
            ((44, 31), (29, 44), 4.4, 3.6), ((50, 38), (31, 54), 5.2, 4.2), ((56, 44), (33, 64), 5.6, 4.6),   # neck
            ((63, 48), (37, 76), 6, 4.6),                                                                  # shoulder
            ((71, 50), (65, 85), 6.4, 5), ((80, 50), (77, 85), 6.4, 5), ((89, 49), (88, 82), 6, 4.6),          # barrel
            ((97, 47), (108, 58), 5.2, 4), ((95, 58), (109, 69), 5.4, 4.2), ((94, 69), (108, 80), 5, 4),      # haunch
            ((26, 92), (50, 92), 3.8, 3.8), ((24, 100), (48, 100), 3.6, 3.6), ((22, 107), (46, 107), 3.2, 3.2),
            ((92, 92), (114, 89), 3.8, 3.8), ((94, 100), (116, 98), 3.6, 3.6), ((96, 107), (116, 106), 3.2, 3.2)):
        out.append(inmark(art, body, band(a_, b_, w0, w1), black))
    for a_, b_, w in (((13, 22), (29, 24), 3.4), ((10, 30), (28, 33), 3.4), ((26, 38), (31, 44), 3),
                      ((22, 14), (30, 15), 2.6)):
        out.append(inmark(art, body, scale_at(band(a_, b_, w, w * .8), C, K), black))
    out.append(inmark(art, body, scale_at(spot(6, 46, 8, 6.4, -35, 14), C, K), '#2a2526'))       # the black muzzle
    out.append(rtone(art, body, black, .8, scale_at([(9, 44)], C, K)[0], 11, mid=.6))
    out.append(rtone(art, body, '#5a524a', .45, scale_at([(22, 46)], C, K)[0], 8, sx=1.2, sy=.5, rot=-30))   # the jaw
    # the short upright brush mane along the crest, banded black and white
    crest = [(30, 4), (33.6, 16), (37.6, 28), (45.6, 38.4), (56, 45.4)]
    mane = [(28.6, 2), (33, -1)] + [(x + 6.4, y - 2.8) for x, y in crest[1:]] + [(61, 44)] + crest[::-1]
    out += solid(art, mane, mat('#2a2526', hi='#6a6262'), (.4, .3), .9, glass=False)
    for i in range(1, 5):
        p, q = crest[i - 1], crest[i]
        for t in (.3, .8):
            x, y = p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t
            out.append(inmark(art, mane, band((x - 1, y + .6), (x + 7, y - 3), 2.2, 2), '#f4f1ec'))
    # the near ear: big, upright, rounded, white with a black tip
    ear = scale_at([(27, 8), (26, 0), (28, -7), (31.6, -7.6), (33, -1), (31, 8)], C, K)
    out.append(path(sd(ear), art.ball(mat('#f4f1ec', hi='#ffffff'), .4, .3, .9)))
    out.append(inmark(art, ear, scale_at(spot(29.8, -7, 4.2, 3), C, K), black))
    out.append(rtone(art, ear, '#5a524a', .7, scale_at([(29.6, 0)], C, K)[0], 4.4, sx=.55, sy=1.5))
    out.append(rtone(art, body, '#5a524a', .45, scale_at([(29, 8)], C, K)[0], 5, sx=1.2, sy=.6))
    # the thin tail with its black tuft
    out.append(strip(art, [(103, 50), (108, 56), (110, 68), (110.6, 80)], 3.2, 2.4, '#e8e4de'))
    out.append(path(sd([(108, 78), (112.6, 79), (114, 90), (111, 98), (107.4, 90)]), black))
    # the eye and the nostril
    hd = dot_eye(art, 19, 25, 2.6) + [blob(art, 18, 22, 4, 1.6, '#3a3030', .3, -40),
                                      path(sd([(7, 43), (10, 41), (11.5, 44), (8.5, 46.5)]), '#7a7070', .9)]
    out.append(group(hd, at(C, K)))
    return fit(out, body + mane + ear + [(115, 80)])


def horse(art):
    """A bay horse walking: red-brown coat, the black mane, tail and lower legs, a white blaze."""
    coat_ = mat('#a5602a', hi='#e2a468')
    mane_m = mat('#2e1c12', hi='#6a4430')
    out, body = horse_shape(art, coat_)
    out.append(inmark(art, body, scale_at(spot(15.5, 30, 2.4, 13.5, 27), HORSE_C, HORSE_K), '#fbf2e6'))
    out.append(tone(art, body, [(0, '#2e1c12', 0), (1, '#2e1c12', .85)], (0, 94), (0, 106), region=below(94)))
    out += horse_hair(art, mane_m)
    out += horse_face_marks(art)
    return fit(out, body + [(116, 80)])


# ---------------------------------------------------------------- deer

def antler(art, beam, tines, w=3.2, color='#e8d6b0', op=1.0):
    """An antler: the main beam (a smooth tapering band) with tines growing from points along it."""
    m = mat(color, hi='#fffaf0')
    fill = art.lin([(0, m['light']), (1, m['shade'])], 0, 0, 1, 1)
    out = [strip(art, beam, w, w * .45, fill, op)]
    for p0, p1 in tines:
        out.append(strip(art, [p0, ((p0[0] + p1[0]) / 2 - 1, (p0[1] + p1[1]) / 2), p1], w * .8, w * .35, fill, op))
    return out


DEER_C, DEER_K = (35, 34), 1.25


def deer(art):
    """A red deer stag walking: slender legs, the head held high with big branching antlers, a pale belly and throat,
    the white rump under the short tail."""
    coat_ = mat('#b9783e', hi='#ecb27a')
    cream = '#fbf3e6'
    C, K = DEER_C, DEER_K
    head = scale_at([(14, 37), (12, 42), (16, 46), (24, 45)], C, K) + [(31, 47), (37, 56), (40, 67), (42, 76)]
    fore = [(42, 84), (40, 94), (38, 102), (37, 108), (36, 111), (34.6, 113), (39.6, 113), (41, 110), (42, 104), (43, 99),
            (46, 92), (53, 84)]
    belly = [(62, 82), (74, 82), (82, 79)]
    hind = [(86, 80), (90, 90), (96, 97), (99, 105), (100.4, 110), (101, 113), (106, 113), (105.6, 108), (103, 100), (103, 93),
            (101, 86), (101.4, 76), (103, 64), (106, 57), (104, 53)]
    back = [(98, 52), (84, 54), (68, 52), (54, 47), (46, 40)] + scale_at([(41, 30), (44, 24), (52, 16), (48, 14), (39, 20),
                                                                          (33, 24), (24, 29)], C, K)
    body = head + fore + belly + hind + back
    out = [shadow(art, 70, GROUND, 40, 4)]
    # the far antler behind the head
    out.append(group(antler(art, [(38, 22), (43, 12), (50, 4), (60, 0)], [((42, 14), (36, 5)), ((46, 8), (47, -1)),
                                                                          ((53, 3), (57, -4))], 3.8, '#8e7048'), at(C, K)))
    fc = mix(coat_['base'], coat_['shade'], .75)
    for fl in ([(52, 80), (56, 92), (57, 101), (57, 109), (56.5, 113), (61, 113), (61.4, 109), (61.4, 101), (61.4, 92), (62, 82)],
               [(80, 78), (82, 90), (82.4, 98), (81, 106), (80, 113), (84.6, 113), (86, 106), (88, 98), (90, 88), (90, 76)]):
        out.append(far(art, fl, fc))
    out += hoof(art, 58.8, 5.4, 4, '#2a201c', cloven=True) + hoof(art, 82.4, 5.4, 4, '#2a201c', cloven=True)
    out += solid(art, body, coat_, (.42, .3), .78, '#f2be8a', hl=.4)
    out += [blob(art, 50, 60, 10, 12, '#ffffff', .2), blob(art, 94, 64, 10, 11, '#ffffff', .18)]
    out.append(rtone(art, body, cream, .95, (68, 84), 22, mid=.6, sy=.32))
    out.append(inmark(art, body, spot(103, 62, 4, 8, 15), cream))
    out += hoof(art, 37.2, 5.6, 4.2, '#2a201c', cloven=True, lean=-.5) + hoof(art, 103.4, 5.6, 4.2, '#2a201c', cloven=True,
                                                                             lean=.5)
    head_ = [path(sd([(42, 23), (48, 16.5), (46, 16), (40, 21)]), '#e8b48a', .9), blob(art, 31, 44, 4, 3, cream, .9)]
    head_ += dot_eye(art, 26, 33, 2.4)
    head_.append(blob(art, 25, 30, 4, 1.6, '#3a1a08', .3, -20))
    head_.append(path(sd([(11.5, 39), (14.5, 37.5), (15.5, 41), (12.5, 43)]), '#2a1a12'))
    # the near antler: a heavy beam sweeping up and back, with brow, bez and crown tines
    head_ += antler(art, [(34, 23), (31, 12), (35, 3), (44, -3), (50, -6)],
                    [((32, 17), (22, 11)), ((32, 10), (25, 2)), ((37, 2), (37, -7)), ((44, -3), (47, -11))], 4.8, '#c8a874')
    out.append(group(head_, at(C, K)))
    return fit(out, body + scale_at([(50, -11), (22, 11)], C, K))


# ---------------------------------------------------------------- cattle

def bovine_body(hump=0, head_dy=0, belly=90, rump=0):
    """The outline of a bovine standing, facing left: big muzzle, dewlap, deep barrel, bony hips."""
    hd = head_dy
    head = [(11, 49 + hd), (8, 56 + hd), (9, 62 + hd), (13, 66 + hd), (21, 67 + hd), (29, 63 + hd), (35, 67), (38, 77),
            (40, 86)]
    fore = [(40, 92), (38, 102), (36.4, 109), (35, 113), (43, 113), (44, 109), (45.4, 101), (48.4, 92), (54, belly - 3)]
    under = [(64, belly), (78, belly), (85, belly - 4)]
    hind = [(88, 87), (92, 96), (96, 102), (98, 108), (99, 113), (106, 113), (105.6, 108), (103.6, 101), (103.6, 95),
            (102, 86), (104, 74), (105 + rump, 61), (104 + rump, 50)]
    back = [(96, 45), (80, 48 - hump * .2), (64, 46 - hump * .6), (52, 41 - hump), (42, 42 - hump * .6), (34, 41 + hd * .5),
            (26, 40 + hd), (17, 43 + hd)]
    return head + fore + under + hind + back


def bovine_far(art, color, belly=90):
    out = []
    for fl in ([(52, belly - 6), (55, 96), (55.5, 103), (55.5, 109), (55, 113), (61.4, 113), (61.6, 109), (61.4, 102), (62, 94),
                (62, belly - 6)],
               [(81, belly - 8), (82, 96), (82.4, 102), (81, 108), (80, 113), (86.4, 113), (87.6, 108), (89, 101),
                (92, 95), (92, 84)]):
        out.append(far(art, fl, color))
    return out


@marked('tail', at=lambda art, pts, *r, **k: dict(x=pts[0][0], y=pts[0][1]))
def tail(art, pts, w, m, tuft=None):
    out = [strip(art, pts, w, w * .6, art.lin([(0, m['light']), (1, m['shade'])], 0, 0, 1, 0))]
    if tuft:
        x, y = pts[-1]
        out.append(path(sd([(x - 2.4, y - 4), (x + 2.6, y - 4), (x + 3, y + 3), (x, y + 6), (x - 3, y + 3)]),
                        art.ball(mat(tuft), .4, .3, .8)))
    return out


def cow(art):
    """A Holstein cow standing, the big head turned three-quarter towards us: black with a white blaze, eyes ringed with
    white, the broad pink muzzle with both nostrils, ears out to the sides, short horns; black patches, a pink udder."""
    white = WHITE_FUR
    black = '#26221f'
    base = bovine_body()
    head = [(5, 60), (6, 71), (12, 79), (23, 81), (32, 77), (35, 74), (38, 80), (40, 86)]
    body = head + base[9:-3] + [(38, 41), (32, 34), (20, 32), (10, 37), (5, 47)]
    out = [shadow(art, 70, GROUND, 42, 4.2)]
    out += bovine_far(art, '#bdb2a6')
    out += hoof(art, 58.4, 6.6, 4.4, '#3a302a', cloven=True) + hoof(art, 83.2, 6.6, 4.4, '#3a302a', cloven=True)
    out.append(path(sd([(76, 86), (90, 86), (91, 94), (86, 98), (78, 97), (75, 92)]), art.ball(mat('#f5a8b4', hi='#ffe0e6'), .4, .3, .8)))
    out += [rect(78, 96, 2.2, 4, 1, '#e8909e'), rect(84, 96.5, 2.2, 4, 1, '#e8909e')]
    out += solid(art, body, white, (.42, .3), .78, '#eef2ff', hl=.4)
    pf = art.ball(mat(black, hi='#5a524c'), .4, .3, .9)
    for pts in ([(50, 46), (60, 44), (66, 50), (64, 62), (66, 72), (56, 76), (50, 70), (52, 60), (47, 54)],
                [(74, 52), (86, 49), (98, 50), (100, 60), (94, 70), (84, 74), (76, 70), (78, 62)],
                [(86, 78), (94, 76), (98, 82), (92, 86), (86, 84)]):
        out.append(path(sd(pts), pf))
    # the head: black, with a white blaze down the middle of the face
    out.append(inmark(art, body, [(0, 30), (36, 30), (41, 46), (39, 62), (34, 80), (0, 80)], black))
    out.append(inmark(art, body, [(18, 33), (24, 33), (25, 50), (23, 62), (19, 62), (17, 50)], white['base']))
    out += [blob(art, 48, 64, 10, 12, '#ffffff', .18), blob(art, 66, 86, 18, 4, '#7a6a5a', .3),
            blob(art, 94, 50, 6, 4, '#ffffff', .3), blob(art, 37, 62, 3, 9, '#000000', .3)]
    # the broad pink muzzle with both nostrils
    out.append(inmark(art, body, [(4, 62), (12, 59), (28, 59), (35, 64), (34, 78), (24, 82), (10, 80), (4, 72)],
                      art.ball(mat('#f4a4b0', hi='#ffe2e8'), .4, .3, .8)))
    out += [path(sd([(9, 67), (13, 65.4), (14.4, 69), (10.6, 70.6)]), '#a8505e'),
            path(sd([(23, 67), (27, 65.4), (28.4, 69), (24.6, 70.6)]), '#a8505e')]
    out.append(path(sd([(12, 76), (19, 77.4), (27, 76), (19, 78.4)]), '#b0606c', .7))
    out += hoof(art, 39, 7, 4.6, '#3a302a', cloven=True, lean=-.5) + hoof(art, 102.6, 7, 4.6, '#3a302a', cloven=True, lean=.5)
    out += tail(art, [(104, 50), (107, 62), (107, 76), (106, 90)], 2.6, mat('#e8e2da'), '#26221f')
    # ears out to the sides (pink inside), short horns
    em = art.ball(mat('#2a2522', hi='#6a605a'), .4, .3, .8)
    out.append(path(sd([(7, 42), (1.6, 40), (1, 46), (6, 48)]), em))
    out.append(path(sd([(36, 42), (44, 39), (46, 44), (38, 47)]), em))
    out.append(path(sd([(5, 42.4), (2.4, 42), (2.4, 45), (5, 46)]), '#e88a9a', .8))
    out.append(path(sd([(38, 43), (43, 41), (44, 43.4), (39, 45)]), '#e88a9a', .8))
    out.append(horn(art, [(10, 36), (6, 30), (5, 25), (8, 27), (13, 34)]))
    out.append(horn(art, [(31, 34), (34, 28), (37, 24), (37, 29), (35, 36)]))
    # eyes ringed with white so they read in the black head
    for x in (11, 30):
        out.append(circle(x, 48, 3.8, '#f4f0ea'))
        out += dot_eye(art, x + .3, 48.4, 2.6)
    return out


OX_C, OX_K = (31, 52), 1.24


def ox(art):
    """A working ox walking: heavy reddish-brown bull with long pale horns sweeping out and forward, a pale muzzle."""
    coat_ = mat('#985528', hi='#d9935a')
    body = bovine_body(hump=3, head_dy=3)
    body = scale_at(body[:6], OX_C, OX_K) + body[6:-3] + scale_at(body[-3:], OX_C, OX_K)
    out = [shadow(art, 70, GROUND, 42, 4.2)]
    out.append(group([horn(art, [(30, 43), (40, 37), (50, 28), (56, 16), (58, 8), (56, 20), (50, 34), (42, 42), (34, 47)],
                           mat('#c8b896'))], at(OX_C, OX_K)))
    out += bovine_far(art, mix(coat_['base'], coat_['shade'], .75))
    out += hoof(art, 58.4, 6.6, 4.4, '#2e2420', cloven=True) + hoof(art, 83.2, 6.6, 4.4, '#2e2420', cloven=True)
    out += solid(art, body, coat_, (.42, .3), .78, '#f0a870', hl=.4)
    out += [blob(art, 50, 58, 12, 14, '#ffffff', .2), blob(art, 94, 56, 9, 10, '#ffffff', .15),
            blob(art, 66, 86, 18, 4, '#4a1e08', .35)]
    out.append(rtone(art, body, '#ecd0ae', .95, scale_at([(9, 63)], OX_C, OX_K)[0], 11, mid=.7))
    out += hoof(art, 39, 7, 4.6, '#2e2420', cloven=True, lean=-.5) + hoof(art, 102.6, 7, 4.6, '#2e2420', cloven=True, lean=.5)
    out += tail(art, [(104, 50), (107, 62), (107, 76), (106, 90)], 2.6, coat_, '#3a2012')
    # ear, the near horn (long, pale, curving out, forward and up, a dark tip), eye, nostril
    hn = [(24, 44), (14, 39), (6, 30), (3, 18), (7, 8), (8, 18), (12, 28), (20, 35), (30, 40)]
    head = [path(sd([(30, 45), (40, 43), (44, 46), (37, 50), (31, 49)]), art.ball(coat_, .4, .3, .8)),
            horn(art, hn, mat('#efe2c4', hi='#ffffff')),
            tone(art, hn, [(0, '#3a2a20'), (.28, '#3a2a20', 0)], (6, 8), (14, 34)),
            path(sd([(9, 58), (12, 56.5), (13, 60), (10, 61)]), '#4a2412')]
    head += dot_eye(art, 21, 53, 2.4)
    head.append(blob(art, 21, 50, 4, 1.6, '#3a1a08', .3))
    out.append(group(head, at(OX_C, OX_K)))
    return fit(out, body + scale_at([(3, 8), (58, 8)], OX_C, OX_K))


BUF_C, BUF_K = (24, 60), 1.16


def water_buffalo(art):
    """A water buffalo walking: slate-grey and sparse-haired, the head turned three-quarter towards us so that the WIDE
    crescent of its ridged horns reads, both horns sweeping out sideways from the top of the head and curling up."""
    coat_ = mat('#56565e', hi='#9a9aa4')
    C, K = BUF_C, BUF_K
    base = bovine_body(hump=1, head_dy=7, belly=88)
    body = scale_at([(9, 58), (10, 67), (15, 73), (24, 75), (31, 71), (35, 73)], C, K) + [(38, 79), (40, 86)] + base[9:-3] + \
        scale_at([(36, 44), (30, 42), (20, 42), (12, 48)], C, K)
    hm = mat('#948a7a', hi='#e8e0d0')
    fill_n = art.lin([(0, hm['light']), (.6, hm['base']), (1, hm['shade'])], 0, 0, 0, 1)
    fill_f = art.lin([(0, '#a49a8a'), (1, '#5e564c')], 0, 0, 0, 1)
    out = [shadow(art, 70, GROUND, 44, 4.2)]
    # the far horn, out to the right and curling up and in, a tone deeper
    far_c = [(28, 44), (40, 41), (51, 35), (57, 26), (56, 17), (51, 11)]
    out.append(group([strip(art, far_c, 7.4, 1.6, fill_f)] +
                     [path(pd(strip_pts([(x - 2, y - 2.6), (x + 2, y + 2.6)], 1.1, .8)), '#3a342c', .55)
                      for x, y in ((40, 41), (48, 37), (54, 30))], at(C, K)))
    out += bovine_far(art, mix(coat_['base'], coat_['shade'], .75), 88)
    out += hoof(art, 58.4, 6.6, 4.4, '#1e1c1e', cloven=True) + hoof(art, 83.2, 6.6, 4.4, '#1e1c1e', cloven=True)
    out += solid(art, body, coat_, (.42, .3), .78, '#b8c0d8', hl=.4)
    out += [blob(art, 50, 58, 12, 14, '#ffffff', .18), blob(art, 94, 56, 9, 10, '#ffffff', .14),
            blob(art, 66, 84, 18, 4, '#1e1e24', .35), blob(art, 39, 64, 4, 10, '#1e1e24', .3)]
    out += hoof(art, 39, 7, 4.6, '#1e1c1e', cloven=True, lean=-.5) + hoof(art, 102.6, 7, 4.6, '#1e1c1e', cloven=True, lean=.5)
    out += tail(art, [(104, 50), (107, 62), (107, 76), (106, 88)], 2.4, coat_, '#2a2a30')
    head = [blob(art, 18, 68, 10, 6.4, '#a4a4ac', .8),
            path(sd([(12, 66), (15, 64.6), (16.6, 67.4), (13.4, 69)]), '#1e1e22'),
            path(sd([(21, 66), (24, 64.6), (25.6, 67.4), (22.4, 69)]), '#1e1e22'),
            path(sd([(10, 51), (2, 53), (1, 57), (9, 57)]), art.ball(coat_, .4, .3, .8)),
            path(sd([(32, 51), (40, 51), (42, 55), (34, 57)]), art.ball(coat_, .5, .3, .8))]
    # the near horn: thick at the poll, out to the left, curling up and in: one half of the crescent
    near_c = [(25, 45), (14, 44), (5, 40), (0, 32), (1, 23), (6, 16)]
    head.append(strip(art, near_c, 8.4, 1.8, fill_n))
    head += [path(pd(strip_pts([(x - 2.4, y - 2), (x + 2.4, y + 2)], 1.2, .9)), '#4a4238', .55)
             for x, y in ((17, 44), (9, 42), (3, 36))]
    head += dot_eye(art, 14, 53, 2.4) + dot_eye(art, 29, 53, 2.2)
    out.append(group(head, at(C, K)))
    return fit(out, body + scale_at([(-4, 16), (60, 11)], C, K))


BISON_C, BISON_K = (30, 74), 1.18


def bison(art):
    """An American bison walking: the huge shaggy hump and the big head carried low, a beard, curved black horns, the
    dark woolly cape over the forequarters, paler short-haired hindquarters."""
    dark = mat('#3e2414', hi='#7a5038')
    coat_ = mat('#94643a', hi='#cfa074')
    C, K = BISON_C, BISON_K
    body = scale_at([(10, 76), (8, 84), (11, 90), (16, 94), (20, 102), (24, 98), (28, 102)], C, K) + [(32, 96), (36, 100),
            (37, 104), (35, 109), (33.6, 113), (41, 113), (42.4, 108), (45, 100), (54, 94),
            (68, 92), (80, 88),
            (86, 88), (90, 96), (94, 102), (96, 108), (97, 113), (104, 113), (103.4, 108), (101.4, 101), (101.6, 95), (100, 86),
            (102, 74), (104, 62), (102, 54),
            (92, 52), (76, 48), (62, 37), (50, 24), (38, 20), (28, 25), (20, 36)] + scale_at([(16, 50), (12, 62)], C, K)
    out = [shadow(art, 66, GROUND, 44, 4.2)]
    fc = mix(coat_['base'], coat_['shade'], .75)
    for fl in ([(52, 90), (54, 98), (54.5, 104), (54.5, 109), (54, 113), (61, 113), (61, 109), (61, 102), (62, 94), (62, 88)],
               [(80, 84), (81, 96), (81.4, 102), (80, 108), (79, 113), (85.4, 113), (86.6, 108), (88, 101), (92, 95), (92, 84)]):
        out.append(far(art, fl, fc))
    out += hoof(art, 57.6, 6.6, 4.4, '#1e1612', cloven=True) + hoof(art, 82.2, 6.6, 4.4, '#1e1612', cloven=True)
    out += solid(art, body, coat_, (.45, .3), .8, '#d8a878', hl=.35)
    out.append(tone(art, body, [(0, dark['base']), (.55, dark['base'], .95), (1, dark['base'], 0)], (20, 60), (76, 60), region=[(-20, -20), (76, -20), (76, 150), (-20, 150)]))
    out += [blob(art, 46, 36, 14, 10, '#ffffff', .12), blob(art, 92, 66, 9, 10, '#ffffff', .15),
            blob(art, 64, 88, 14, 4, '#2a160a', .35)]
    for a_, b_ in (((40, 30), (44, 42)), ((52, 34), (55, 48)), ((30, 44), (33, 56)), ((44, 56), (46, 70)),
                   ((60, 46), (61, 60)), ((36, 74), (37, 86))):              # a few shaggy locks on the cape
        out.append(soft_line(art, [a_, ((a_[0] + b_[0]) / 2 + 1.4, (a_[1] + b_[1]) / 2), b_], 1.6, '#1e100a', .4))
    out += hoof(art, 37.4, 7, 4.6, '#1e1612', cloven=True, lean=-.5) + hoof(art, 100.6, 7, 4.6, '#1e1612', cloven=True, lean=.5)
    out += tail(art, [(102, 54), (106, 62), (107, 74)], 2.2, coat_, '#2a1a10')
    # the head: a lighter muzzle, the horn hooking up out of the wool, the eye
    head = [blob(art, 14, 80, 7, 6, '#a07858', .5), blob(art, 10, 84, 4, 4, '#1e120a', .6),
            path(sd([(8.5, 80), (11, 78.5), (12, 82), (9.5, 83)]), '#140c08'),
            horn(art, [(21, 61), (16.4, 57), (14.6, 51), (16, 45.4), (18.6, 44.6), (18.4, 50), (21.4, 55), (26.6, 57.4)],
                 mat('#3e3634', hi='#b8aca2')),
            circle(19.5, 67, 3.4, '#2a160a', .6)]
    head += dot_eye(art, 19.5, 67, 2.4)
    out.append(group(head, at(C, K)))
    return fit(out, body)


# ---------------------------------------------------------------- pigs

PIG_C, PIG_K = (20, 64), 1.24


def pig(art):
    """A domestic pig trotting: pink round barrel on short legs, a big head with the flat snout disc (two nostrils), an
    ear flopping forward and the tight curly tail."""
    pink = mat('#f5a2b2', hi='#ffe0e6')
    C, K = PIG_C, PIG_K
    body = scale_at([(9, 62), (8, 68), (10, 73), (16, 76), (24, 80)], C, K) + [(32, 85), (36, 90),
            (36, 98), (34, 106), (32.6, 113), (40, 113), (41.6, 106), (44, 98), (51, 92),
            (64, 95), (77, 94),
            (84, 92), (88, 99), (92, 106), (94, 113), (101, 113), (100.4, 106), (99.4, 98), (101, 90),
            (106, 80), (108, 66), (104, 54),
            (92, 46), (74, 43), (54, 45), (40, 47)] + scale_at([(30, 49), (21, 53), (14, 58)], C, K)
    out = [shadow(art, 66, GROUND, 44, 4.4)]
    fc = mix(pink['base'], pink['shade'], .7)
    for fl in ([(50, 90), (52, 98), (52.4, 106), (52, 113), (58.6, 113), (59, 106), (60, 97), (60, 90)],
               [(78, 90), (80, 99), (79, 106), (77.4, 113), (84, 113), (85.4, 106), (88, 98), (88, 88)]):
        out.append(far(art, fl, fc))
    out += hoof(art, 55.4, 6.2, 3.6, '#c27a84', cloven=True) + hoof(art, 80.8, 6.2, 3.6, '#c27a84', cloven=True)
    out += solid(art, body, pink, (.42, .3), .78, '#ffd0dc', hl=.42)
    out += [blob(art, 60, 66, 22, 16, '#ffffff', .22), blob(art, 66, 92, 20, 4, '#b84a62', .3),
            blob(art, 42, 98, 2.4, 5, '#b84a62', .25), blob(art, 96, 98, 2.4, 5, '#b84a62', .25, -20)]
    out += hoof(art, 36.4, 6.8, 3.8, '#c27a84', cloven=True, lean=-.4) + \
        hoof(art, 97.6, 6.8, 3.8, '#c27a84', cloven=True, lean=.4)
    # the curly tail: a full tight loop, a deeper pink so it reads
    out.append(strip(art, [(105, 58), (112, 54), (116, 47), (112, 41), (106, 44), (108, 50), (114, 50)], 3.4, 1.8,
                     art.lin([(0, '#f08aa0'), (1, '#c85a76')], 0, 0, 1, 1)))
    # the head: snout disc with two nostrils, cheek, mouth, the ear folding forward, the eye
    hd = [blob(art, 24, 72, 8, 6, '#ff8a9a', .3),
          ellipse(9, 67.5, 4.4, 7.6, art.lin([(0, '#fa9cb0'), (1, '#d8708a')], 0, 0, 1, 1)),
          ellipse(8.4, 64.4, 1.3, 2.2, '#9a3c58'), ellipse(9.4, 70.8, 1.3, 2.2, '#9a3c58'),
          path(band_d(18, 71, 5, 1.6, 40, 120), '#c05a72', .8),
          path(sd([(30, 50), (34, 40), (30, 34), (22, 38), (17, 47), (24, 46)]),
               art.ball(mat('#f290a6', hi='#ffd0dc'), .5, .3, .9)),
          path(sd([(29, 46), (31, 40), (27, 37), (22, 41), (21, 46)]), '#e07890', .5)]
    hd += dot_eye(art, 23, 55, 2.3)
    out.append(group(hd, at(C, K)))
    return fit(out, body + [(118, 41)])


BOAR_C, BOAR_K = (20, 68), 1.16


def boar(art):
    """A wild boar trotting: dark bristly coat, a tall ragged mane of bristles along the neck and back, a long wedge
    head with two big white tusks curving up."""
    coat_ = mat('#5e4430', hi='#a08060')
    C, K = BOAR_C, BOAR_K
    body = scale_at([(6, 70), (6, 76), (12, 79), (22, 82), (30, 86)], C, K) + [(36, 92),
            (36, 99), (34, 106), (32.6, 113), (39.6, 113), (41, 106), (44, 98), (51, 92),
            (64, 94), (77, 93),
            (84, 91), (88, 98), (92, 105), (94, 113), (100.6, 113), (100, 106), (99.4, 98), (101, 88),
            (104, 78), (105, 66), (102, 56),
            (90, 52), (74, 46), (58, 42), (46, 44), (36, 50)] + scale_at([(26, 56), (16, 62)], C, K)
    out = [shadow(art, 64, GROUND, 44, 4.4)]
    fc = mix(coat_['base'], coat_['shade'], .7)
    for fl in ([(50, 90), (52, 98), (52.4, 106), (52, 113), (58.4, 113), (58.8, 106), (60, 97), (60, 90)],
               [(78, 88), (80, 98), (79, 106), (77.4, 113), (84, 113), (85.4, 106), (88, 98), (88, 86)]):
        out.append(far(art, fl, fc))
    out += hoof(art, 55.4, 6, 3.8, '#2a201a', cloven=True) + hoof(art, 80.8, 6, 3.8, '#2a201a', cloven=True)
    # the mane: tall ragged bristles from the nape along the spine, peeking above the back line
    crest = [(26, 56), (28, 42), (33, 47), (36, 33), (41, 41), (46, 28), (50, 37), (56, 27), (60, 36), (66, 29), (69, 38),
             (76, 34), (79, 42), (87, 40), (90, 50), (60, 48)]
    out.append(path(sd(crest, .6), art.lin([(0, '#5a4636'), (.5, '#2e2018'), (1, '#1e140e')], 0, 0, 0, 1)))
    out += solid(art, body, coat_, (.42, .3), .78, '#c8a888', hl=.35)
    out += [blob(art, 56, 62, 18, 14, '#ffffff', .15), blob(art, 66, 90, 20, 4, '#1e140c', .35)]
    out.append(tone(art, body, [(0, '#2a1e16', .6), (1, '#2a1e16', 0)], (0, 46), (0, 66), region=above(66)))
    out.append(tone(art, body, [(0, '#2a1e16', 0), (1, '#2a1e16', .7)], (0, 98), (0, 112), region=below(98)))
    # bristle strokes along the neck
    for x, y in ((34, 52), (42, 48), (50, 46), (58, 45)):
        out.append(path(pd(strip_pts([(x, y + 7), (x + 3, y)], 1.3, .4)), '#1a120c', .7))
    out += hoof(art, 36.2, 6.4, 4, '#2a201a', cloven=True, lean=-.4) + hoof(art, 97.4, 6.4, 4, '#2a201a', cloven=True, lean=.4)
    out += tail(art, [(103, 60), (107, 66), (108, 76)], 1.8, coat_, '#2a1e16')
    tusk = mat('#fbf6ea', hi='#ffffff')
    hd = [horn(art, [(20, 79), (16, 76), (14, 70), (16, 64), (17, 70), (19, 74), (23, 78)], mat('#d8d0c0')),
          ellipse(6.6, 73, 2.8, 4.8, art.lin([(0, '#6a5a50'), (1, '#3a2e28')], 0, 0, 1, 1)),
          ellipse(6.2, 72, 1, 1.8, '#1e1612'),
          horn(art, [(16, 80), (11, 76), (8, 69), (9, 62), (11, 68), (14, 73), (20, 78)], tusk),
          path(sd([(34, 52), (37, 41), (41, 39), (42, 50), (39, 55)]), art.ball(mat('#4a3426', hi='#8a6a54'), .4, .3, .8)),
          circle(26, 63, 3, '#1e140e', .5)]
    hd += dot_eye(art, 26, 63, 2.2)
    out.append(group(hd, at(C, K)))
    return fit(out, body + [(46, 27)])


# ---------------------------------------------------------------- sheep and goat

SHEEP_C, SHEEP_K = (30, 62), 1.16


def wool(cx, cy, rx, ry, n=11, amp=.12, a0=-90):
    """A scalloped fleece outline: n round curls along an ellipse, each one a full arch with a crease between."""
    pts = []
    m = n * 4
    for j in range(m):
        t = j / m
        a = math.radians(a0 + t * 360)
        k = 1 - amp + amp * abs(math.sin(math.pi * n * t)) ** .55
        pts.append((cx + math.cos(a) * rx * k, cy + math.sin(a) * ry * k))
    return pts


def sheep_shape(art, wool_m, leg_c):
    """The walking legs (near fore stepping forward, near hind pushing back) under a big, deeply lobed fleece."""
    out = [shadow(art, 68, GROUND, 42, 4.2)]
    legs_ = [[(46, 84), (45, 96), (43, 104), (41.6, 113), (47, 113), (48.4, 106), (50.6, 98), (53, 84)],
             [(84, 84), (87, 94), (91, 102), (93, 113), (98.4, 113), (97.6, 104), (96, 96), (92, 84)]]
    far_ = [[(58, 84), (59, 98), (59.4, 106), (59, 113), (64, 113), (64.4, 106), (64.6, 98), (65, 84)],
            [(76, 84), (76, 96), (74.6, 104), (73.6, 113), (78.6, 113), (80, 104), (82, 96), (83, 84)]]
    for fl in far_:
        out.append(far(art, fl, deeper(leg_c, .25)))
    out += hoof(art, 61.6, 5, 3.4, '#1e1816') + hoof(art, 76.1, 5, 3.4, '#1e1816')
    lm = mat(leg_c, hi=lighter(leg_c, .4))
    fill = art.lin([(0, lm['light']), (.6, lm['base']), (1, lm['shade'])], 0, 0, 1, 0)
    for fl in legs_:
        out.append(path(sd(fl), fill))
    out += hoof(art, 44.3, 5.4, 3.6, '#1e1816', lean=-.4) + hoof(art, 95.7, 5.4, 3.6, '#1e1816', lean=.4)
    body = wool(71, 63, 45, 30, 12, .13)
    out += solid(art, body, wool_m, (.4, .28), .82, '#f4f8ff', hl=.4)
    out.append(blob(art, 72, 86, 36, 8, wool_m['deep'], .4))
    # the curls of the fleece: soft C-shaped creases, deeper low on the body
    for x, y, a0, op in ((52, 50, 10, .35), (67, 45, 20, .35), (83, 46, 0, .35), (97, 53, 30, .35), (46, 64, 10, .45),
                         (61, 60, 20, .4), (76, 58, 0, .4), (91, 64, 20, .4), (56, 76, 10, .5), (72, 74, 20, .5),
                         (88, 77, 0, .5)):
        out.append(path(band_d(x, y, 5, 2, a0, a0 + 140), wool_m['shade'], op))
    return out


def ewe(art):
    """A ewe: a thick, deeply lobed cream fleece, the bare face and legs dark (like a Suffolk), ears out to the side."""
    wm = dict(WHITE_FUR, base='#f1ebdd', shade='#bcad92', deep='#867760')
    face_m = mat('#3a302c', hi='#7a6a62')
    out = sheep_shape(art, wm, '#3a302c')
    head = [(38, 48), (30, 50), (20, 58), (14, 68), (14, 74), (20, 77), (28, 74), (36, 66), (42, 60)]
    hd = [blob(art, 40, 62, 10, 10, '#5a4a3a', .35)]
    hd += solid(art, head, face_m, (.4, .3), .85, '#a89a92', hl=.3)
    hd.append(path(pd(wool(40, 49, 10, 7.6, 6, .16)), art.ball(wm, .4, .3, .85)))          # the woolly top-knot
    hd.append(path(sd([(34, 56), (44, 52), (50, 55), (42, 60)]), art.ball(face_m, .4, .3, .85)))
    hd += dot_eye(art, 25, 61, 2.2, '#0e0a08')
    hd.append(glint(24.6, 60.4, 1))
    hd.append(path(sd([(14.5, 70), (16.5, 69), (17, 71.5), (15, 72)]), '#140e0c'))
    out.append(group(hd, at(SHEEP_C, SHEEP_K)))
    return out


def ram(art):
    """A ram: the fleece and a pale face, with HEAVY ridged golden horns curling round in a spiral beside the head."""
    wm = dict(WHITE_FUR, base='#f1ebdc', shade='#bcad92', deep='#867760')
    face_m = mat('#e8dccb', hi='#ffffff')
    out = sheep_shape(art, wm, '#d8cab4')
    head = [(38, 46), (28, 50), (18, 58), (12, 68), (13, 75), (20, 78), (28, 74), (36, 66), (42, 58)]
    hd = [blob(art, 40, 62, 10, 10, '#8a7a5a', .3)]
    hd += solid(art, head, face_m, (.4, .3), .85, '#ffffff', hl=.3)
    hd.append(path(pd(wool(40, 47, 9, 7, 6, .16)), art.ball(wm, .4, .3, .85)))
    hd += dot_eye(art, 23, 61, 2.2)
    hd.append(path(sd([(13, 70), (15, 69), (15.5, 71.5), (13.5, 72)]), '#6a5a4a'))
    # the horn: a thick band from the top of the head curling back, down and forward round the ear
    hm = mat('#c0985a', hi='#fff0d0')
    spiral = []
    for i in range(15):
        t = i / 14
        a = math.radians(-150 + t * 330)
        r = 17 - t * 8
        spiral.append((41 + math.cos(a) * r, 57 + math.sin(a) * r))
    outline = strip_pts(spiral, 11.6, 4.4)
    hd.append(path(sd(r1(outline[::2])), art.ball(hm, .35, .3, .8)))
    for i in range(2, 14, 2):
        x, y = spiral[i]
        hd.append(path(pd(strip_pts([polar(x, y, 4.4 - i * .15, -150 + i / 14 * 330),
                                      polar(x, y, -4.4 + i * .15, -150 + i / 14 * 330)], 1.2, 1)), '#7a5a2a', .55))
    out.append(group(hd, at(SHEEP_C, SHEEP_K)))
    return out


GOAT_C, GOAT_K = (24, 42), 1.2


def goat(art):
    """A goat walking: a lean brown-and-white body with a round belly, a big straight-nosed head held up with a white
    face stripe, ears out sideways, a beard, long ridged horns sweeping back, a short upturned tail."""
    coat_ = mat('#b0773f', hi='#eebc86')
    cream = '#f7efe2'
    C, K = GOAT_C, GOAT_K
    body = scale_at([(10, 47), (7.6, 52), (9, 57), (14, 59.6), (22, 58.4), (30, 61)], C, K) + [(34, 69), (38, 79),
            (40, 86), (39, 95), (37, 101), (35.6, 108), (34.6, 113), (40.2, 113), (41.4, 108), (43, 101), (45, 94), (50, 87),
            (60, 89), (74, 89), (84, 85),
            (88, 83), (91, 92), (96, 99), (98, 106), (99, 113), (104.8, 113), (104.2, 106), (102.6, 99), (101.6, 90),
            (101.4, 80), (104, 68),
            (105, 61), (109, 55), (111, 50), (108, 50), (103.6, 54),
            (98, 52), (84, 53), (70, 55), (58, 51), (49, 42)] + scale_at([(42, 32), (36, 27), (30, 29), (21, 36)], C, K)
    out = [shadow(art, 68, GROUND, 40, 4.2)]
    out.append(group([horn(art, [(34, 30), (38, 16), (47, 6), (58, 4), (49, 10), (41, 22), (38, 31)], mat('#7e6e58'))],
                     at(C, K)))
    farc = mix(coat_['base'], coat_['shade'], .7)
    for fl in ([(52, 84), (54, 95), (55, 101), (54.6, 108), (54.2, 113), (59.6, 113), (60, 108), (60.6, 101), (60, 94), (61, 84)],
               [(80, 82), (81, 92), (80.6, 99), (79.4, 106), (78.4, 113), (84, 113), (85.4, 106), (87, 99), (91, 90), (91, 80)]):
        out.append(far(art, fl, farc))
        out.append(inmark(art, fl, [(40, 104), (100, 104), (100, 114), (40, 114)], '#d8cdbd'))
    out += hoof(art, 57, 5.2, 3.6, '#3a302a', cloven=True) + hoof(art, 81.2, 5.2, 3.6, '#3a302a', cloven=True)
    out += solid(art, body, coat_, (.42, .3), .8, '#ffd09a', hl=.4)
    # white socks, the white face stripe and muzzle, the pale throat
    out.append(inmark(art, body, [(28, 104), (110, 104), (110, 114), (28, 114)], cream))
    out.append(inmark(art, body, scale_at(band((32, 30), (12, 46), 2.8, 3.6), C, K), cream))
    out.append(rtone(art, body, cream, .95, scale_at([(9, 54)], C, K)[0], 8, mid=.7))
    out += [blob(art, 48, 64, 10, 12, '#ffffff', .22), blob(art, 66, 86, 18, 4, '#5a3410', .35),
            blob(art, 92, 62, 9, 10, '#ffffff', .16), blob(art, 44, 92, 2.4, 5, '#5a3410', .25),
            blob(art, 97, 92, 2.4, 6, '#5a3410', .25, -25)]
    out += hoof(art, 37.4, 5.6, 3.8, '#3a302a', cloven=True, lean=-.4) + \
        hoof(art, 101.9, 5.6, 3.8, '#3a302a', cloven=True, lean=.4)
    # the beard, the ear held out sideways, the near horn (long, ridged, sweeping back), eye and nostril
    hd = [path(sd([(14, 58), (20.6, 59), (20.4, 66), (17, 73), (14.6, 65)]), art.ball(mat('#5a3e28', hi='#9a7a5a'), .4, .3, .9)),
          path(sd([(36, 34), (46, 34), (51, 37), (44, 39.4), (37, 38.6)]), art.ball(coat_, .4, .3, .85)),
          path(sd([(39, 35.6), (46, 36), (44, 37.6), (39, 37.4)]), '#e8b0a0', .8),
          horn(art, [(28, 31), (30, 16), (38, 4), (50, -1), (57, 1), (46, 4), (37, 14), (35, 31)], mat('#c8bca2', hi='#fffaec'))]
    for x, y in ((31, 22), (33, 15), (37, 9), (42, 5), (47, 2)):
        hd.append(path(pd(strip_pts([(x - 2.6, y - 1.6), (x + 2.6, y + 1.6)], 1.1, .8)), '#6a5a40', .6))
    hd += dot_eye(art, 25, 38, 2.4, '#2a1a08')
    hd.append(blob(art, 24, 35, 4, 1.5, '#4a2a10', .3))
    hd.append(path(sd([(8.6, 49), (10.6, 48), (11, 50.6), (9, 51.2)]), '#3a2a24'))
    out.append(group(hd, at(C, K)))
    return fit(out, body + scale_at([(57, -1)], C, K))


# ---------------------------------------------------------------- big cats

BIG_C, BIG_K = (22, 54), 1.26


def big_cat_body(k=1.0):
    """A big cat walking, facing left: a big round head (emoji-sized) with a muzzle and rounded ears, a heavy shoulder,
    the near foreleg reaching forward, the near hind leg pushing back (hock behind), the long tail curving up at the tip.
    k < 1 makes it leaner (belly higher, legs and tail thinner)."""
    b = 88 - (1 - k) * 18          # belly line
    lean = (1 - k) * 2
    head = scale_at([(5.6, 57.4), (5.4, 62), (8.6, 67), (15, 71), (23, 73), (30, 71)], BIG_C, BIG_K)
    top = scale_at([(36, 44), (31, 39.6), (30, 34), (27, 30.4), (22.6, 30.6), (20, 35), (16.4, 41), (12.4, 46.4),
                    (8.6, 52)], BIG_C, BIG_K)
    return head + [(36, 76), (38, 84),
            (35 + lean, 94), (32 + lean, 103), (30 + lean, 109), (26, 112.4), (25, 116), (38, 116), (39, 112),
            (38.4 - lean, 105), (41 - lean, 97), (46, 90), (50, b - 2),
            (60, b), (74, b - 1),
            (84, b - 2), (89 - lean, 97), (95, 102), (97.6 - lean, 109), (96, 113.6), (96, 116), (107, 116), (106, 111),
            (104 + lean, 104), (105 + lean, 96), (103, 86), (103.4, 76),
            (106, 69), (111, 74 + lean), (114.4, 84), (116.4, 94), (120, 100), (124.4, 97), (121.6, 87), (117.6, 73),
            (111.6, 62), (104, 56),
            (92, 52 + lean), (76, 54 + lean), (60, 51 + lean), (48, 47)] + top


def big_cat_far(art, color, k=1.0):
    b = 88 - (1 - k) * 18
    return [far(art, [(50, b - 6), (53, 96), (54, 104), (54.6, 110), (53, 114), (54, 116), (63, 116), (63.6, 112), (62.4, 104),
                      (62, 96), (62, b - 4)], color),
            far(art, [(76, b - 6), (76, 96), (75, 104), (73, 110), (71, 114), (71.4, 116), (80.6, 116), (81.6, 112), (83, 104),
                      (86, 96), (86, b - 6)], color)]


def big_cat_paws(art, dk):
    """Toe creases on the near paws, the shoulder and thigh masses."""
    out = [blob(art, 46, 70, 11, 15, '#ffffff', .16), blob(art, 94, 70, 10, 13, '#ffffff', .14),
           blob(art, 42, 90, 3, 7, dk, .25, 15), blob(art, 96, 92, 3, 8, dk, .25, -25)]
    for x0 in (28.6, 32.4, 99.4, 103.2):
        out.append(path(pd(strip_pts([(x0, 116), (x0 + .3, 113)], .9, .5)), dk, .45))
    return out


def cat_face_side(art, body, eye_c, eye_l, nose_c, ruff='#fbf4ea'):
    """Muzzle, cheek ruff, ear, eye and nose of a big cat's head in profile (looking left)."""
    out = [inmark(art, body, scale_at([(5, 62), (14, 62), (26, 64), (34, 74), (24, 73), (10, 70)], BIG_C, BIG_K), ruff)]
    hd = [blob(art, 13, 60, 6, 4, ruff, .7), path(sd([(21.6, 36.6), (23.4, 32.6), (26.6, 32.4), (28, 36), (25.4, 40)]),
                                                   '#2a1a12', .8),
          path(sd([(23.4, 36.4), (24.6, 34.4), (26.4, 34.6), (26, 37.6)]), ruff, .85)]
    hd += round_eye(art, 16, 50, 2.8, eye_c, eye_l, .45)
    hd.append(path(sd([(5.6, 57), (9.6, 55.6), (9.8, 60), (6.4, 60.6)]), nose_c))
    hd.append(path(sd([(8, 65), (13, 66), (18, 65), (13, 67)]), '#3a2016', .6))
    return out + [group(hd, at(BIG_C, BIG_K))]


def tiger(art):
    """A Bengal tiger walking: heavy, deep orange with BOLD black stripes, white chin, cheeks and belly, ringed tail."""
    coat_ = mat('#f07a1a', hi='#ffbe7a')
    body = big_cat_body()
    ink = '#140e0c'
    out = [shadow(art, 66, GROUND, 46, 4.2)]
    out += big_cat_far(art, mix(coat_['base'], coat_['shade'], .6))
    out += solid(art, body, coat_, (.42, .3), .78, '#ffc080', hl=.4)
    out.append(rtone(art, body, '#fff6ea', .95, (66, 86), 20, mid=.55, sy=.28))
    # stripes: tapering from the spine down the flanks, slightly bent; on the haunch, legs and tail
    for x, l, w in ((50, 16, 5), (58, 22, 5.2), (66, 18, 4.4), (73, 23, 5.2), (81, 20, 5), (90, 18, 4.8)):
        out.append(inmark(art, body, band((x, 49), (x - 5, 51 + l), w, .8), ink))
    for a_, b_, w in (((98, 60), (104, 72), 4.2), ((92, 78), (104, 82), 3.8), ((93, 89), (105, 90), 3.4),
                      ((28, 94), (42, 93), 3.4), ((27, 103), (40, 103), 3.2), ((95, 101), (108, 99), 3.2),
                      ((109, 70), (115, 64), 4), ((113, 81), (120, 76), 4), ((115, 91), (122, 88), 4)):
        out.append(inmark(art, body, band(a_, b_, w, w * .4), ink))
    for a_, b_, w in (((27, 43), (24, 50), 2.6), ((31, 46), (29, 55), 2.8), ((19, 41), (18, 45.6), 2)):
        out.append(inmark(art, body, scale_at(band(a_, b_, w, w * .4), BIG_C, BIG_K), ink))
    out.append(inmark(art, body, spot(122, 97, 4, 4), ink))
    out += big_cat_paws(art, '#7a3408')
    out += cat_face_side(art, body, '#e0a020', '#ffe070', '#c46a6a')
    return fit(out, body)


def leopard(art):
    """A leopard walking: lean and long, golden with BOLD black rosettes, a pale belly, the long spotted tail."""
    coat_ = mat('#eab44a', hi='#ffe6a0')
    body = big_cat_body(.8)
    ink = '#1a100a'
    out = [shadow(art, 66, GROUND, 44, 4)]
    out += big_cat_far(art, mix(coat_['base'], coat_['shade'], .6), .8)
    out += solid(art, body, coat_, (.42, .3), .78, '#ffe0a0', hl=.4)
    out.append(rtone(art, body, '#fff4dc', .9, (66, 80), 18, mid=.5, sy=.3))
    # rosettes: big broken black rings round a deeper tan centre, few and bold; solid spots on head, legs and tail
    rs = ((51, 60, 4.6, 10), (64, 58, 4.2, 70), (77, 59, 4.6, 30), (90, 62, 4.2, 100), (101, 68, 3.8, 50),
          (57, 71.6, 4.2, 140), (71, 71, 4.4, 0), (85, 73, 4, 80), (46, 72, 3.4, 20))
    for i, (cx, cy, r, a0) in enumerate(rs):
        ros = [ellipse(0, 0, r * .8, r * .7, '#b86e1e', .8)]
        a = a0
        for j, (l, t) in enumerate(((78, 2.5), (54, 2), (66, 2.4), (48, 1.9))):
            ros.append(path(band_d(0, 0, r, t, a, a + l), ink))
            a += l + 26 + (i * 7 + j * 11) % 14
        out.append(group(ros, f'translate({_n1(cx)} {_n1(cy)}) rotate({(i * 37) % 90 - 45}) scale(1.18 .9)'))
    for x, y in ((32, 94), (35, 104), (92, 100), (101, 108), (113, 80), (117, 90), (110, 68), (41, 62), (42, 74)):
        out.append(dot(art, body, x, y, 2.2, 1.9, ink))
    for x, y in ((26, 46), (30, 54), (20, 44)):
        x, y = scale_at([(x, y)], BIG_C, BIG_K)[0]
        out.append(dot(art, body, x, y, 2, 1.8, ink))
    out.append(inmark(art, body, spot(122, 97, 3.6, 3.6), ink))
    out += big_cat_paws(art, '#8a5414')
    out += cat_face_side(art, body, '#c8a020', '#f0e070', '#a0645a', '#fbf2e0')
    return fit(out, body)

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

CAT_C, CAT_K = (31, 53), 1.24
CAT_BODY = scale_at(CAT_BODY[:8], CAT_C, CAT_K) + CAT_BODY[8:-4] + scale_at(CAT_BODY[-4:], CAT_C, CAT_K)

CAT_FAR = [[(52, 82), (54, 96), (54.6, 106), (54.4, 112), (53.4, 116), (61.4, 116), (61, 112), (61, 104), (61, 94), (61.4, 82)],
           [(80, 82), (82, 94), (84, 102), (84, 110), (83, 116), (91, 116), (91, 110), (90.6, 100), (89.6, 90), (88, 82)]]


def _house_cat(art, coat_, tint, far_c, eye_c, eye_l, nose_c, ear_in):
    body = CAT_BODY
    out = [shadow(art, 66, GROUND, 40, 4)]
    for fl in CAT_FAR:
        out.append(far(art, fl, far_c))
    out += solid(art, body, coat_, (.42, .3), .78, tint, hl=.42)
    dk = deeper(coat_['base'], .5)
    out += [blob(art, 52, 64, 10, 10, '#ffffff', .18), blob(art, 96, 70, 9, 10, '#ffffff', .14),
            blob(art, 46, 92, 2.4, 6, dk, .3), blob(art, 36, 115, 4, 1.2, dk, .35), blob(art, 98, 115, 4, 1.2, dk, .35)]
    for x in (33, 36.4, 96, 99.4):
        out.append(path(pd(strip_pts([(x, 113.6), (x + .3, 116)], .8, .4)), dk, .45))
    return out, body


def _cat_head(art, ear_in, eye_c, eye_l, nose_c, r=3.1, glow=None):
    """The parts drawn inside a house cat's head (in the head's own coordinates, scaled with it)."""
    g = [blob(art, 19, 50.6, r * 2, r * 2, glow, .45)] if glow else []
    return [path(sd([(17.8, 34), (21.6, 38), (19, 41.4), (16.8, 39.4)]), ear_in, .9)] + g + \
        round_eye(art, 19, 50.6, r, eye_c, eye_l, .3, r * 1.06) + \
        [path(sd([(8.6, 52.4), (11.6, 51.6), (11.4, 54.8), (9, 55.2)]), nose_c)]


def cat(art):
    """An orange tabby walking, tail up: pointed ears, slim legs, soft tabby stripes, a cream chin and chest."""
    coat_ = mat('#f0963c', hi='#ffd09a')
    out, body = _house_cat(art, coat_, '#ffc890', mix(coat_['base'], coat_['shade'], .6), '#78b02a', '#d4f07a', '#e87a8a',
                           '#f7a8a8')
    out.append(inmark(art, body, scale_at([(9, 58), (20, 58), (32, 66), (38, 82), (30, 74), (12, 66)], CAT_C, CAT_K), '#fcefdc'))
    stripe = '#c4621a'
    for x, l in ((50, 12), (60, 14), (70, 14), (80, 13), (89, 11)):
        y0 = 59 if x < 85 else 56
        out.append(inmark(art, body, band((x, y0 - 2), (x - 3, y0 + l), 3.8, .8), stripe))
    for a_, b_ in (((95, 30), (106, 30)), ((96, 42), (108, 42)), ((96, 78), (104, 80)), ((36, 96), (45, 97)),
                   ((96, 20), (104, 20))):
        out.append(inmark(art, body, band(a_, b_, 2.4, 1.2), stripe, .85))
    for a_, b_ in (((26, 42), (24, 47)), ((31, 45), (29, 50))):
        out.append(inmark(art, body, scale_at(band(a_, b_, 2.4, 1.2), CAT_C, CAT_K), stripe, .85))
    head = _cat_head(art, '#f7a8a8', '#78b02a', '#d4f07a', '#e87a8a')
    head.append(path(sd([(11, 60), (15, 61), (19, 60.4), (15, 62)]), '#8a4a20', .55))
    head += whiskers_side(art)
    out.append(group(head, at(CAT_C, CAT_K)))
    return fit(out, body)


def whiskers_side(art, color='#fffaf2', under='#6a4a2a'):
    out = []
    for a in (-4, 3):
        p0, p1 = (13, 58), (1, 58 + a)
        out.append(path(poly_d(r1(strip_pts([(p0[0], p0[1] + .8), (p1[0], p1[1] + .8)], 1.1, .3))), under, .35))
        out.append(path(poly_d(r1(strip_pts([p0, p1], 1.1, .3))), color))
    return out


def black_cat(art):
    """A black cat walking, tail up: a deep glossy black coat with a cool sheen, BIG bright yellow eyes that glow."""
    coat_ = dict(hi='#5e6274', light='#34364a', base='#1c1d25', shade='#111217', deep='#08080b', bounce='#262838')
    out, body = _house_cat(art, coat_, '#6a76a0', '#0e0e14', '#e8d81a', '#ffffa0', '#4a3a40', '#5a4048')
    out.append(blob(art, 66, 64, 18, 4, '#8a94c0', .25))           # the sheen along the back
    head = _cat_head(art, '#5a4048', '#e8d81a', '#ffffa0', '#4a3a40', 4, '#fff27a') + whiskers_side(art, '#c8ccd8',
                                                                                                    '#000000')
    out.append(group(head, at(CAT_C, CAT_K)))
    return fit(out, body)


# ---------------------------------------------------------------- dogs

DOG_C, DOG_K = (31, 49), 1.28           # the head grows round the joint of head and neck


def dog_body(tail='up', muzzle=0):
    """A dog walking, facing left: the head (emoji-sized) with a stop and a muzzle, deep chest, tucked belly; the near
    foreleg reaching forward (elbow, forearm, wrist, paw), the near hind leg pushing back (thigh, hock behind)."""
    m = muzzle
    head = scale_at([(8 - m, 50), (8 - m, 55), (12 - m, 58), (17, 60), (24, 60)], DOG_C, DOG_K)
    neck = [(30, 63), (34, 70), (38, 78)]
    fore = [(37, 86), (35, 96), (33, 104), (31, 109), (27, 112.6), (27, 116), (38.4, 116), (39.4, 112), (39.4, 107),
            (41.4, 103), (44.4, 94), (49, 86)]
    belly = [(58, 86), (70, 83), (81, 80)]
    hind = [(86, 82), (89, 92), (95, 100.6), (99, 108), (99.4, 112.6), (99.4, 116), (109.4, 116), (110, 112), (107.4, 105),
            (106.4, 97), (104.4, 88), (104.4, 76), (104, 64)]
    if tail == 'up':
        tl = [(106, 60), (112, 52), (116, 42), (117, 34), (114, 35), (109, 45), (102, 53)]
    elif tail == 'otter':
        tl = [(105, 62), (111, 70), (115, 82), (116, 90), (112, 90), (108, 78), (102, 66), (101, 58)]
    else:                                  # 'level': carried out behind (shepherd)
        tl = [(105, 64), (113, 74), (118, 86), (122, 94), (117, 95), (110, 84), (103, 70), (101, 60)]
    back = [(92, 52), (76, 54), (60, 52), (48, 48), (41, 41)]
    top = scale_at([(35, 33), (27, 30), (19, 33), (15, 40), (11 - m * .5, 45)], DOG_C, DOG_K)
    return head + neck + fore + belly + hind + tl + back + top


DOG_FAR = [[(50, 82), (54, 96), (55.4, 104), (56, 110), (55, 113), (55.4, 116), (64.4, 116), (64.4, 112), (62.6, 104),
            (61.4, 94), (60, 82)],
           [(78, 78), (80, 92), (82, 100), (81, 108), (78, 112.6), (78, 116), (87.4, 116), (88, 112), (89.4, 106), (91.4, 98),
            (91, 80)]]


def _dog(art, coat_, tint, tail='up', far_c=None, muzzle=0):
    body = dog_body(tail, muzzle)
    out = [shadow(art, 68, GROUND, 44, 4)]
    for fl in DOG_FAR:
        out.append(far(art, fl, far_c or mix(coat_['base'], coat_['shade'], .65)))
    out += solid(art, body, coat_, (.42, .3), .78, tint, hl=.42)
    dk = deeper(coat_['base'], .5)
    out += [blob(art, 50, 62, 12, 12, '#ffffff', .2), blob(art, 94, 66, 10, 11, '#ffffff', .16),
            blob(art, 68, 83, 14, 3.4, dk, .3),
            blob(art, 47, 90, 2.6, 6, dk, .35), blob(art, 88, 86, 3, 7, dk, .3, -20),        # elbow, stifle
            blob(art, 33, 115, 4, 1.2, dk, .35), blob(art, 104, 115, 4, 1.2, dk, .35)]       # under the paws
    for x in (30, 33.6, 102, 105.6):                                                        # toes
        out.append(path(pd(strip_pts([(x, 113.4), (x + .4, 116)], .9, .5)), dk, .45))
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
    """A friendly dog walking: tan coat, brown floppy ears, a cream muzzle, chest, paws and tail tip (like 🐶)."""
    coat_ = dict(hi='#f6d2a0', light='#eab47a', base='#d99350', shade='#b9702e', deep='#8a4c1a', bounce='#c4793a')
    cream = '#f8ead6'
    out, body = _dog(art, coat_, '#ffd59a')
    out.append(inmark(art, body, scale_at([(4, 46), (14, 42), (22, 50), (28, 62), (14, 60), (4, 56)], DOG_C, DOG_K), cream))
    out.append(inmark(art, body, [(30, 62), (36, 66), (42, 80), (40, 92), (34, 80)], cream))
    out.append(inmark(art, body, [(110, 40), (116, 30), (120, 36), (114, 44)], cream))
    out.append(inmark(art, body, [(20, 106), (120, 106), (120, 116), (20, 116)], cream, .9))
    ear = [(26, 31), (33, 31), (36, 40), (35, 51), (31, 55), (28, 50), (27, 40)]
    head = [blob(art, 33, 46, 5, 9, '#5a3010', .3),
            path(sd(ear), art.ball(dict(hi='#a8714a', light='#8a5530', base='#6d3e1e', shade='#522c12', deep='#341a08',
                                        bounce='#5a3218'), .35, .25, .9))]
    head += dog_nose_eye(art)
    out.append(group(head, at(DOG_C, DOG_K)))
    return fit(out, body)


def guide_dog(art):
    """A guide dog: a yellow Labrador walking in its harness, the rigid handle rising up and back for the hand."""
    coat_ = mat('#e9bf74', hi='#fff0cc')
    out, body = _dog(art, coat_, '#fff0c0', 'otter')
    ear = [(26, 32), (32, 32), (35, 40), (33, 48), (29, 49), (27, 40)]
    head = [blob(art, 14, 50, 6, 4, '#fff4dc', .7), path(sd(ear), art.ball(mat('#c8944a', hi='#f0c888'), .35, .25, .9))]
    head += dog_nose_eye(art)
    out.append(group(head, at(DOG_C, DOG_K)))
    strap = mat('#2c2c34', hi='#6a6a7a')
    sf = art.lin([(0, strap['light']), (1, strap['shade'])])
    out.append(inmark(art, body, band((46, 46), (36, 76), 5.8, 5.8), sf))
    out.append(inmark(art, body, band((60, 50), (56, 88), 6.2, 6.2), sf))
    out.append(inmark(art, body, band((42, 52), (60, 56), 4.4, 4.4), strap['base']))
    out.append(inmark(art, body, band((58, 65), (59, 73), 5.6, 5.6), '#f6f6f6'))
    # the rigid handle: two bold bars rising up and back to the grip, dark with a bright edge
    hfill = art.lin([(0, '#9a9aa8'), (.4, '#4a4a56'), (1, '#1e1e26')], 0, 0, 1, 0)
    out.append(strip(art, [(55, 52), (61, 37), (69, 22), (73, 17)], 4.6, 4.2, hfill))
    out.append(strip(art, [(62, 53), (68, 39), (76, 25), (80, 20)], 4.6, 4.2, hfill))
    out.append(strip(art, [(70, 15), (77, 17), (82, 21)], 6.4, 6.4, art.lin([(0, '#6a6a78'), (1, '#16161c')])))
    out.append(strip(art, [(71, 13.6), (77, 15.4), (81, 18.6)], 1.4, 1, '#c8c8d4'))
    return fit(out, body + [(70, 11)])


def service_dog(art):
    """A service dog: a German shepherd walking with upright ears, black saddle, in a red working vest."""
    coat_ = mat('#c98a48', hi='#f2c890')
    out, body = _dog(art, coat_, '#ffd090', 'level', muzzle=1)
    out.append(rtone(art, body, '#2a1e18', .95, (72, 50), 34, mid=.75, sy=.6))
    mz = scale_at([(7, 52)], DOG_C, DOG_K)[0]
    out.append(rtone(art, body, '#2a1e18', .9, mz, 12, mid=.6))
    ear = [(27, 33), (29, 20), (32, 18), (36, 30), (34, 36)]
    head = [blob(art, 25, 33, 6, 3, '#2a1e18', .6),
            path(sd(ear), art.ball(mat('#3a2a20', hi='#7a6050'), .4, .3, .85)),
            path(sd([(29.6, 31), (31, 22), (33.4, 30)]), '#c98a7a', .7)]
    head += dog_nose_eye(art, 1)
    out.append(group(head, at(DOG_C, DOG_K)))
    vest = [(44, 48), (60, 50), (78, 51), (88, 54), (89, 76), (80, 82), (60, 84), (46, 82), (41, 66)]
    vm = mat('#ec2a34', hi='#ff8a8a')
    out.append(inmark(art, body, band((44, 50), (36, 78), 5.4, 5.4), vm['shade']))
    out.append(path(sd(vest), art.ball(vm, .4, .3, .85)))
    out.append(path(sd([(50, 60), (82, 60), (82, 72), (50, 72)], .3), '#ffffff'))
    out.append(path(sd([(63, 61.6), (69, 61.6), (69, 70.4), (63, 70.4)], .3), '#ec2a34'))
    out.append(path(sd([(61, 63.6), (71, 63.6), (71, 68.4), (61, 68.4)], .3), '#ec2a34'))
    out.append(blob(art, 64, 81, 20, 2.6, '#5a0a10', .4))
    return fit(out, body + scale_at([(32, 17)], DOG_C, DOG_K))


def poodle(art):
    """An apricot standard poodle in continental clip, standing: ONE silhouette whose outline carries the lobed
    pompons (topknot, ear feathering, the mane over chest and shoulders, hip rosette, leg bracelets, tail pom) and the
    slim shaved parts (muzzle, loin, legs with their joints); the fluff and the shaved coat are told by tone."""
    coat_ = dict(hi='#fff0dc', light='#f6c890', base='#e4a062', shade='#bc743c', deep='#8a4c20', bounce='#c8844a')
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
    poms = art.ball(dict(coat_, base='#eeb27a'), .4, .3, .9)
    for x in (54, 80):
        out.append(path(pd(wool(x, 105.6, 6.6, 5.4, 7, .16)), poms, .85))
    out += solid(art, body, coat_, (.4, .3), .8, '#fff0dc', hl=.38)
    # the shaved parts a tone smoother and deeper: loin, legs, muzzle
    sh = coat_['shade']
    out.append(tone(art, body, [(0, sh, 0), (1, sh, .55)], (54, 0), (69, 0),
                    region=[(50, 44), (99, 48), (101, 64), (98, 80), (50, 82)]))       # fading in: no seam at the mane
    for leg_ in ([(34, 83), (48, 83), (47, 99), (35, 99)], [(83, 80), (100, 82), (99, 99), (87, 99)]):
        out.append(inmark(art, body, leg_, sh, .7))
    out.append(inmark(art, body, [(4, 40), (14, 36), (20, 42), (20, 53), (6, 52)], sh, .45))
    # the pompons as soft volumes of the coat: a light on top, a soft shadow under each
    for cx, cy, rx, ry in ((27, 25, 8, 5), (36, 54, 10, 12), (49, 50, 8, 6), (103, 73, 3.6, 6), (107, 34, 4, 3),
                           (40, 104, 4.4, 3), (92, 104, 4.4, 3)):
        out.append(blob(art, cx - 1, cy - ry * .4, rx, ry, '#ffffff', .6))
    for cx, cy, rx, ry, rot in ((44, 80, 14, 3.4, -8), (100, 82, 4, 2.4, 0), (28, 34, 9, 2.6, 0), (38, 78, 10, 3, 10)):
        out.append(blob(art, cx, cy, rx, ry, coat_['deep'], .4, rot))
    # the pompons: round fluffy balls of the coat (bracelets, hip rosette, tail pom, topknot)
    for cx, cy, rx, ry in ((40.6, 105.6, 7.6, 6.2), (92.8, 105.6, 7.6, 6.2), (103.6, 71, 5.6, 8.4), (107.2, 34, 6.6, 6.4),
                           (27, 24, 10.6, 7.4)):
        out.append(path(pd(wool(cx, cy, rx, ry, 7, .14)), poms))
        out.append(blob(art, cx - rx * .2, cy - ry * .3, rx * .6, ry * .5, '#ffffff', .45))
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
    """A monkey sitting, front view: brown fur, the peach face of 🐵, the arms hanging down at its sides with the hands
    flat on the ground, the legs folded with the knees up and the bare feet in front (toes), the LONG tail curling up
    beside it. Head, arms, legs and body are ONE fur silhouette; hands, feet and face are bare peach skin growing out
    of it (soft fur shadow at the wrists and ankles)."""
    fur = mat('#94592f', hi='#d9a273')
    skin = mat('#f2c596', hi='#fff1dc')
    c = 56
    f = ufill(art, fur, 46, 40, 88)
    out = [shadow(art, 58, 116, 48, 4)]
    # the long tail: from behind the right hip out along the ground, then up in a big curl ending in a spiral
    out.append(strip(art, [(84, 108), (104, 112), (117, 104), (123, 88), (122, 70), (115, 60), (106, 62), (105, 71),
                           (111, 74), (114, 68)], 7.4, 3.6, art.lin([(0, fur['light']), (.5, fur['base']), (1, fur['deep'])],
                                                                    0, 0, 1, 1)))
    half = [(0, 13), (13, 16), (21, 23), (24, 30), (28, 32), (36, 33), (39, 41), (35, 49), (26, 50), (23, 57), (20, 64),
            (28, 67), (34, 73), (39, 84), (43, 95), (45, 104), (37, 106), (33, 98), (29, 90), (25.6, 86.6),
            (25, 92), (27, 100), (26, 108), (22, 113), (10, 114), (0, 113)]
    body = [(c + x, y) for x, y in half] + [(c - x, y) for x, y in half[::-1]][1:-1]
    out.append(path(sd(body), f))
    out.append(coat(art, body, '#e0a070', hl=.3, edge=.4))
    # the inner ears
    out += [blob(art, c - 33, 41, 4.4, 5.6, skin['shade'], .9), blob(art, c + 33, 41, 4.4, 5.6, skin['shade'], .9)]
    # carving: the arm separated from the folded leg by a soft groove, the knees lit, shade under them, a paler belly
    for s_ in (-1, 1):
        out.append(rtone(art, body, '#3a1606', .55, (c + s_ * 28, 93), 7, sx=.5, sy=1.7, rot=-s_ * 14))   # arm | knee
        out.append(rtone(art, body, '#3a1606', .35, (c + s_ * 22, 76), 6, sx=.7, sy=1.4, rot=s_ * 25))    # armpit
        out.append(rtone(art, body, '#ffe2bc', .4, (c + s_ * 18, 88), 8, sx=1.1, sy=.75))               # the knee
        out.append(rtone(art, body, '#3a1606', .45, (c + s_ * 9, 96), 6, sx=.5, sy=1.6, rot=s_ * 10))    # thigh | belly
        out.append(rtone(art, body, '#3a1606', .4, (c + s_ * 18, 104), 9, sx=1.1, sy=.45))               # under the knee
    out.append(rtone(art, body, skin['light'], .95, (c, 94), 11, mid=.8, sx=.75, sy=1.1))
    # the hands, flat on the ground beside the feet (fingers pointing forward, short grooves between them)
    for s_ in (-1, 1):
        hand = X([(36, 102), (45.6, 101), (50, 106), (50.4, 112), (48, 116), (37, 116), (33.4, 112), (33.6, 106)], s_, 0)
        hand = [(c + x, y) for x, y in hand]
        out.append(path(sd(hand), art.ball(skin, .4, .3, .9)))
        out.append(rtone(art, hand, '#5a2a0e', .5, (c + s_ * 42, 100), 7, sx=1.4, sy=.6))
        for x in (38.6, 42, 45.4):
            out.append(rtone(art, hand, '#a0603a', .55, (c + s_ * x, 115), 1.6, sx=.5, sy=2.2))
    # the bare feet in front, toes pointing in and forward
    for s_ in (-1, 1):
        foot = X([(27, 108), (23, 105), (15, 106.4), (9, 107.4), (6, 109.4), (5.4, 112.4), (7, 115.6), (15, 116.2),
                  (24, 116), (28, 113)], s_, 0)
        foot = [(c + x, y) for x, y in foot]
        out.append(path(sd(foot), art.ball(skin, .45, .3, .9)))
        out.append(rtone(art, foot, '#5a2a0e', .5, (c + s_ * 22, 104), 7, sx=1.3, sy=.6))
        for y in (109.6, 112.6):
            out.append(rtone(art, foot, '#a0603a', .55, (c + s_ * 9, y), 1.5, sx=2.4, sy=.5))
    # the face of 🐵
    face = [(58, 34), (64, 28), (74, 28), (80, 36), (80, 46), (76, 54), (77, 62), (70, 70), (58, 72), (46, 70), (40, 62),
            (41, 54), (36, 46), (36, 36), (42, 28), (52, 28)]
    face = [(x - 2, y) for x, y in face]
    out += solid(art, face, skin, (.42, .3), .8, '#ffe2c0', hl=.25)
    out.append(rtone(art, face, '#7a3a14', .35, (c, 76), 12, sx=1.4, sy=.7))
    out += animal_eye(art, 46, 42, 4.4, 5.4) + animal_eye(art, 66, 42, 4.4, 5.4)
    out += [ellipse(53, 56, 1.8, 1.4, '#6a3418'), ellipse(59, 56, 1.8, 1.4, '#6a3418')]
    out.append(path(band_d(56, 56, 10, 2.6, 35, 145), art.lin([(0, '#7a3a1a'), (1, '#4a1e0a')])))
    out.append(path(sd([(52, 17), (55, 9), (61, 7), (64, 11), (60, 12), (61, 17)]), fur['base']))
    return out


def gorilla(art):
    """A silverback gorilla knuckle-walking in three-quarter view: a BIG head held forward with its domed crest and the
    gorilla face (black leathery skin, a heavy brow ridge over deep-set eyes, a broad flat nose with big flared nostrils,
    a wide mouth), massive shoulders, long arms on the curled knuckles, short bent legs, the back sloping down to the
    rump with its silver saddle. The fur is matte (no shine)."""
    fur = dict(hi='#4c4c56', light='#38383f', base='#2b2b31', shade='#202025', deep='#151518', bounce='#24242a')
    out = [shadow(art, 66, GROUND, 48, 4.4)]
    # far arm (a step back) and far leg (a step forward), behind
    out.append(far(art, [(62, 50), (72, 54), (73, 72), (71, 88), (69, 100), (71, 108), (73, 116), (57, 116), (58, 108), (59, 98),
                         (59, 84), (59, 68)], '#1a1a1e'))
    out.append(far(art, [(80, 80), (90, 82), (90, 94), (86, 104), (88, 116), (72, 116), (74, 110), (76, 102), (78, 92)],
                   '#1a1a1e'))
    body = [(20, 11), (30, 13), (38, 20), (46, 21), (58, 19), (74, 27), (90, 39), (101, 53), (106, 67),
            # hind leg: thigh, knee forward, shin back to the heel, the foot flat
            (104, 80), (100, 92), (99, 101), (102, 108), (103, 116), (80, 116), (80.6, 111), (84, 105), (81, 97), (78, 89),
            (72, 86), (62, 87),
            # the near arm: armpit, upper arm, the elbow behind, forearm tapering, the curled knuckles
            (55, 82), (52, 76), (49, 86), (45.6, 95), (43, 103), (46, 109), (45, 116), (27, 116), (26.4, 110), (31, 103),
            (33, 92), (35, 80), (38, 72),
            # under the jaw, the chin, the face side, the crest
            (34, 68), (24, 70.6), (14, 68), (7.4, 61), (5.6, 50), (7, 38), (11, 25)]
    out += solid(art, body, fur, (.42, .28), .8, '#40404a', hl=.08, edge=.2)
    out.append(rtone(art, body, '#9a9ea8', .85, (90, 44), 34, mid=.62, sx=1.0, sy=.62, rot=40))   # the silver saddle,
    out.append(rtone(art, body, '#2b2b31', .5, (78, 62), 12, sx=1.4, sy=.8, rot=40))               # up to the back edge
    out += [rtone(art, body, '#101014', .5, (40, 46), 14, sx=.5, sy=1.1, rot=-15),                  # neck | shoulder
            rtone(art, body, '#101014', .45, (50, 84), 6, sx=.7, sy=1.2),                          # behind the elbow
            rtone(art, body, '#8a8c98', .2, (54, 52), 13),                                       # the shoulder mass
            rtone(art, body, '#8a8c98', .18, (37, 94), 4, sx=.8, sy=2.4),                           # down the forearm
            rtone(art, body, '#101014', .35, (36, 113), 9, sx=1, sy=.4),                            # under the knuckles
            rtone(art, body, '#101014', .35, (88, 96), 6, sx=.8, sy=1.2),
            rtone(art, body, '#8a8c98', .25, (24, 18), 8, sx=1.2, sy=.6)]                          # the crest
    for x in (30, 35, 40):                                        # the knuckles
        out.append(blob(art, x, 110, 2.4, 1.6, '#9a9aa6', .5))
    # the face: black leathery skin from the brow to the chin, framed by fur at the crown and the cheek
    face = [(10, 35), (19, 31), (28, 32), (36, 30), (41, 35), (41.4, 46), (39, 57), (33, 65), (23, 67.6), (14, 65),
            (9, 57), (8, 46)]
    out.append(path(sd(scale_at(face, (24.6, 49), 1.045)), '#4a4a54'))                              # a paler fur rim
    out.append(path(sd(face), art.ball(dict(hi='#7a7a86', light='#4a4a54', base='#202024', shade='#141416', deep='#0a0a0c',
                                            bounce='#26262c'), .42, .3, .8)))
    brow = [(8.6, 37), (18, 32.4), (27, 34), (36, 31.6), (41.4, 36), (38, 41), (30, 39.6), (24, 41), (17, 39.6), (10.4, 42)]
    out.append(path(sd(brow), art.lin([(0, '#8a8a96'), (.5, '#45454e'), (1, '#18181c')], 0, 0, 0, 1)))
    out.append(rtone(art, face, '#000000', .55, (24, 45), 13, sx=1.3, sy=.35))                  # deep-set eyes
    out += dot_eye(art, 17.4, 45, 2.1, '#3a1a08') + dot_eye(art, 31, 45, 2.1, '#3a1a08')
    nose = [(19, 46), (29, 46), (34, 53), (32.4, 57.6), (24, 58.6), (15.6, 57.6), (14, 53)]
    out.append(path(sd(nose), art.ball(mat('#3e3e48', hi='#80808e'), .4, .25, .8)))
    out += [ellipse(19.4, 55, 3.2, 2.2, '#0a0a0c', rot=-15), ellipse(28.6, 55, 3.2, 2.2, '#0a0a0c', rot=15)]
    out.append(path(sd([(13, 61.6), (24, 62.6), (35, 61), (24, 64)]), '#0a0a0c', .85))
    return out


def lock(p0, p1, w):
    """A long lock of hair: a tapered spindle from its root p0 to its tip p1 (anchors)."""
    (x0, y0), (x1, y1) = p0, p1
    L = math.hypot(x1 - x0, y1 - y0) or 1
    nx, ny = -(y1 - y0) / L * w / 2, (x1 - x0) / L * w / 2
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    return [(x0 + nx, y0 + ny), (x0 + (x1 - x0) * .5 + nx * .85, y0 + (y1 - y0) * .5 + ny * .85),
            (x1 + nx * .4 - ux * w * .3, y1 + ny * .4 - uy * w * .3), (x1 + ux * w * .12, y1 + uy * w * .12),
            (x1 - nx * .4 - ux * w * .3, y1 - ny * .4 - uy * w * .3),
            (x0 + (x1 - x0) * .5 - nx * .85, y0 + (y1 - y0) * .5 - ny * .85), (x0 - nx, y0 - ny)]


def orangutan(art):
    """An orangutan hanging from a branch by one very long arm, the other arm reaching down, the legs bent with the
    hand-like feet gripping: shaggy reddish-orange hair hanging in long locks, a dark grey-brown face. Every part is
    filled with the same volume gradient, so the parts merge into one block; soft shadows give the overlaps."""
    fur = mat('#dc5c12', hi='#ffb468')
    f = ufill(art, fur, 46, 46, 84)
    skin = art.ball(mat('#5a3a2c', hi='#9a7462'), .4, .3, .9)
    out = [path(sd([(8, 12.6), (60, 9), (120, 13), (120, 21), (64, 18), (8, 21)], .5),
                art.lin([(0, '#a07448'), (.5, '#7a5230'), (1, '#4e321c')]))]
    # the raised arm, hair hanging from it
    out.append(path(sd(limb([(58, 22), (60, 30), (63, 40), (67, 50)], [9.6, 8.6, 9, 12])), f))
    out.append(path(sd(lock((65, 34), (73, 52), 6)), f))
    out.append(path(sd(lock((61, 26), (66, 40), 4.6)), f))
    # the body: a pear from the shoulders to the hips, long locks hanging from the flanks and the belly
    body = [(44, 40), (60, 42), (72, 46), (80, 56), (84, 68), (88, 78), (90, 86), (84, 84), (82, 92), (76, 98), (72, 104),
            (68, 96), (62, 98), (56, 104), (54, 94), (46, 90), (40, 80), (36, 66), (36, 52)]
    out.append(path(sd(body), f))
    out.append(coat(art, body, '#ffb070', hl=.3))
    out += [blob(art, 48, 66, 8, 12, '#ffffff', .14), blob(art, 70, 64, 9, 13, '#ffffff', .12)]
    # long shaggy locks hanging from the flanks
    for a_, b_, w in (((84, 66), (94, 88), 7), ((78, 74), (82, 94), 6), ((66, 92), (66, 106), 5.4)):
        out.append(path(sd(lock(a_, b_, w)), f))
    for x, y in ((72, 56), (80, 70), (52, 80), (44, 60)):
        out.append(path(pd(strip_pts([(x, y), (x + 2.4, y + 10)], 1.4, .4)), fur['deep'], .35))
    # legs: thighs out to the knees, the shins folding back, the feet gripping (a soft shadow on the body first)
    out.append(blob(art, 82, 92, 9, 5, '#5a1a04', .4, 20))
    out.append(path(sd(limb([(76, 86), (90, 88), (100, 92)], [13, 11, 10]) + []), f))
    out.append(path(sd(limb([(101, 92), (98, 101), (91, 106)], [10, 8, 7])), f))
    out.append(path(sd(lock((96, 98), (102, 112), 5)), f))
    out.append(blob(art, 56, 100, 8, 5, '#5a1a04', .4))
    out.append(path(sd(limb([(62, 90), (54, 98), (48, 104)], [13, 11, 10])), f))
    out.append(path(sd(limb([(47, 104), (54, 110), (62, 111)], [10, 8, 7])), f))
    out.append(path(sd(lock((50, 104), (44, 116), 5)), f))
    for pts in ([(86, 103), (92, 101), (94, 106), (92, 111), (88, 112), (85, 108)],
                [(60, 107), (66, 106), (69, 110), (67, 115), (62, 115), (59, 112)]):
        out.append(path(sd(pts), skin))
    for x, y in ((88, 109), (91, 108), (62, 112), (65, 112)):
        out.append(blob(art, x, y, 1.4, 2.4, '#2a160c', .5))          # the curled toes
    # the hanging arm with its long hair, and the hand
    out.append(blob(art, 40, 76, 5, 14, '#5a1a04', .35))
    out.append(path(sd(limb([(40, 54), (34, 72), (31, 90), (29, 106)], [13, 10, 8, 7])), f))
    for a_, b_, w in (((34, 62), (22, 82), 7), ((31, 76), (20, 98), 7), ((30, 90), (23, 108), 5.6), ((38, 68), (43, 88), 6)):
        out.append(path(sd(lock(a_, b_, w)), f))
    out.append(path(sd([(25, 104), (32, 104), (34, 110), (32, 116), (27, 117), (24, 112)]), skin))
    out.append(blob(art, 28, 86, 3, 10, '#5a1a04', .3))
    # the head: hair round a dark face with small close eyes and a broad muzzle
    out.append(path(sd([(36, 44), (46, 38), (58, 40), (62, 50), (62, 64), (56, 74), (46, 76), (36, 70), (33, 58)]), f))
    face = [(46, 46), (54, 46), (58, 52), (58, 62), (54, 70), (46, 72), (39, 68), (37, 60), (39, 51)]
    out.append(path(sd(face), art.ball(mat('#5a4038', hi='#9a7a6a'), .4, .3, .85)))
    muzzle = [(41, 59), (47, 57.4), (55, 59), (57, 64), (54, 70), (47, 72), (40, 69), (38.6, 64)]
    out.append(path(sd(muzzle), art.ball(mat('#a6826c', hi='#d6b8a2'), .45, .25, .85)))
    out.append(rtone(art, face, '#2a1810', .5, (48, 52), 8, sx=1.2, sy=.5))                     # under the brow
    out += dot_eye(art, 44.6, 54.4, 1.9) + dot_eye(art, 51.4, 54.4, 1.9)
    out += [ellipse(46.4, 61.6, 1.2, .9, '#2a1810'), ellipse(49.6, 61.6, 1.2, .9, '#2a1810')]
    out.append(path(sd([(43, 66.4), (48, 67.6), (53, 66.4), (48, 68.6)]), '#3a2014', .8))
    # the hand curled over the branch: the fingers hook over the top and come down the front, the wrist below
    hand = [(51.4, 22), (50.6, 15), (51.6, 10), (54.6, 7.4), (58.4, 7), (62, 7.6), (64.6, 10), (65, 15), (63.6, 22)]
    out.append(path(sd(hand), skin))
    for x in (55, 58.4, 61.8):
        out.append(rtone(art, hand, '#140a06', .6, (x, 14), 1.5, sx=.5, sy=4.4))
    out.append(rtone(art, hand, '#c8a490', .5, (57, 9.6), 6, sx=1.3, sy=.4))                      # knuckles lit
    out.append(rtone(art, hand, '#140a06', .55, (58, 19.6), 6, sx=1.4, sy=.4))                     # the branch's front
    out.append(path(sd(limb([(58, 26), (58, 21)], [10.4, 9])), f))                              # the hairy wrist
    return out

# drawings that ran past the tile or touched it (animals.py applies these)
FIT = {
    '1f404': (1, 2, 0),
    '1f412': (.97, 1.4, 3.4),
}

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
