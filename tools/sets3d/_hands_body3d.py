"""SavEmojis Color 3D, version B — the body parts of the set `hands` (💪 🦾 🦵 🦿 🦶 👂 🦻 👃 🧠 🫀 🫁 🦷 🦴 👀 👁️ 👅 👄 🫦).

Realistic but friendly: each part is drawn as rounded volumes (version B's soft ball gradient and glass; the skin
parts with the hands' rich ramp and glass and skin_ramp(tone)), organs appealing and clean, never gory.
Parts drawn here one by one are in OWN; the others take the shapes of the flat drawings (tools/sets/_hands_body.py)
and turn each filled piece into a volume (`flat3d`).
"""

import math
import re

from kit3d import *  # noqa: F401,F403
from sets3d._hands_pose import skin_shade
import kit as FK
from sets import _hands_body as B
from sets3d import _hands_render as HR
from sets3d._hands_new import Solid, Lean, SHADOW, poly_d1

SKIN_BASES = {v[0]: k for k, v in FK.TONES.items()}
CUR = {'art': None, 'tone': ''}


# ---------------------------------------------------------------- the flat shapes as volumes

def d_points(d):
    """Points along an SVG path made of absolute M L H V C Q Z commands (for the glass of a flat shape)."""
    toks = re.findall(r'[MLHVCQZ]|-?\d*\.?\d+(?:e-?\d+)?', d)
    pts, i, cmd, cur = [], 0, None, (0, 0)
    while i < len(toks):
        t = toks[i]
        if t.isalpha():
            cmd = t
            i += 1
            if cmd == 'Z':
                continue
        def n(k):
            return float(toks[i + k])
        if cmd in 'ML':
            cur = (n(0), n(1)); i += 2; pts.append(cur)
        elif cmd == 'H':
            cur = (n(0), cur[1]); i += 1; pts.append(cur)
        elif cmd == 'V':
            cur = (cur[0], n(0)); i += 1; pts.append(cur)
        elif cmd == 'C':
            p0, c1, c2, p3 = cur, (n(0), n(1)), (n(2), n(3)), (n(4), n(5))
            for s in (.25, .5, .75, 1):
                u = 1 - s
                pts.append((u ** 3 * p0[0] + 3 * u * u * s * c1[0] + 3 * u * s * s * c2[0] + s ** 3 * p3[0],
                            u ** 3 * p0[1] + 3 * u * u * s * c1[1] + 3 * u * s * s * c2[1] + s ** 3 * p3[1]))
            cur = p3; i += 6
        elif cmd == 'Q':
            p0, c, p2 = cur, (n(0), n(1)), (n(2), n(3))
            for s in (.33, .66, 1):
                u = 1 - s
                pts.append((u * u * p0[0] + 2 * u * s * c[0] + s * s * p2[0], u * u * p0[1] + 2 * u * s * c[1] + s * s * p2[1]))
            cur = p2; i += 4
        else:
            i += 1
    return pts


def material(colors):
    """(ramp, is skin) of a flat (base, shade) pair."""
    t = SKIN_BASES.get(colors[0])
    if t is not None:
        return skin_ramp(t), True
    return ramp(colors[0]), False


def vol_fill(art, colors):
    m, sk = material(colors)
    return art.ball(m, .36, .28, .85, rich=sk)


def vol_glass(art, pts, colors, element, shiny=True):
    m, sk = material(colors)
    if len(pts) < 3:
        return []
    if sk:
        return glass(art, pts, lighter(m['light'], .3), hl=.3, dots=.6, rim=.5, edge=.18, rich=True, element=element)
    return glass(art, pts, lighter(colors[0], .4), hl=.5, dots=1 if shiny else 0, rim=.6, edge=.4, element=element)


def _sp(d, colors, opacity=None):
    art = CUR['art']
    out = [path(d, colors[1], .3, transform='translate(1.4 1.8)'), path(d, vol_fill(art, colors), opacity)]
    out += vol_glass(art, d_points(d), colors, lambda f: path(d, f))
    return out


def _scap(x0, y0, x1, y1, w, colors, shade=True):
    art = CUR['art']
    L = math.hypot(x1 - x0, y1 - y0)
    ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
    rot = (ang, x0, y0)

    def el(f, dx=0, dy=0, op=None):
        return rect(x0 - w / 2 + dx, y0 - w / 2 + dy, L + w, w, w / 2, f, op, (ang, x0 + dx, y0 + dy))
    out = [el(colors[1], 1.4, 1.8, .3)] if shade else []
    out.append(el(vol_fill(art, colors)))
    out += vol_glass(art, capsule_pts((x0, y0), (x1, y1), w / 2), colors, lambda f: el(f))
    return out


def _sc(cx, cy, r, colors):
    art = CUR['art']
    return [circle(cx + 1.2, cy + 1.6, r, colors[1], .3), circle(cx, cy, r, vol_fill(art, colors))] + \
        vol_glass(art, circle_pts(cx, cy, r, 32), colors, lambda f: circle(cx, cy, r, f))


def _se(cx, cy, rx, ry, colors, rot=0):
    art = CUR['art']
    return [ellipse(cx + 1.2, cy + 1.6, rx, ry, colors[1], .3, rot), ellipse(cx, cy, rx, ry, vol_fill(art, colors), rot=rot)] + \
        vol_glass(art, ellipse_pts(cx, cy, rx, ry, 32, rot), colors, lambda f: ellipse(cx, cy, rx, ry, f, rot=rot))


def _gloss(cx, cy, rx, ry, rotate=-30, opacity=.5):
    return spec(CUR['art'], cx, cy, rx * 1.15, ry * 1.15, rotate, min(1, opacity * 1.3))


def flat3d(fn, tone, art):
    """A flat body-part drawing with its filled pieces turned into volumes."""
    names = {'sp': _sp, 'scap': _scap, 'sc': _sc, 'se': _se, 'gloss': _gloss}
    saved = {k: getattr(B, k) for k in names}
    CUR['art'] = art
    for k, v in names.items():
        setattr(B, k, v)
    try:
        return HR.use(lambda t: fn(t), tone, art)
    finally:
        for k, v in saved.items():
            setattr(B, k, v)


# ---------------------------------------------------------------- the parts drawn one by one

def organ(art, contour, m, light=(.36, .28), r=.85, drop=True):
    """A non-skin volume (version B): one outline, version B's soft ball gradient; returns (Solid, elements) so that
    the caller can carve it with Solid.blob / Solid.groove."""
    h = Lean(art, contour, m, 'full', light, r)
    out = []
    if drop:
        out.append(path(h.d, m['deep'], .22, transform='translate(1.4 1.8)'))
    out.append(path(h.d, art.ball(m, light[0], light[1], r)))
    return h, out


def organ_glass(h, tint, hl=.55, dots=1.0, rim=.7, edge=.45):
    return glass(h.art, h.pts, tint, hl=hl, dots=dots, rim=rim, edge=edge, element=lambda f: path(h.d, f))


def skin_solid(art, contour, tone, light=(.4, .34), r=.82, drop=False):
    m = skin_ramp(tone)
    h = Lean(art, contour, m, 'full', light, r)
    return h, h.body(drop=(1.4, 1.8, .16) if drop else None)


def soft_crease(h, pts, w, op=.5, color=None):
    """A crease carved in a volume: crease() from the kit, in the deep colour of the material."""
    return crease(h.art, pts, w, color or deeper(h.m['deep'], .15), op)


# ---- 🧠

BRAIN_M = ramp('#f6a2b6')


def worm_pts(pts, w, per=5):
    """A rounded strip along a smooth curve: both sides and round caps (a gyrus of the brain)."""
    c = smooth_pts(pts, per, closed=False)
    r = w / 2
    left, right = [], []
    for i, (x, y) in enumerate(c):
        a, b = c[max(i - 1, 0)], c[min(i + 1, len(c) - 1)]
        L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
        nx, ny = -(b[1] - a[1]) / L, (b[0] - a[0]) / L
        left.append((x + nx * r, y + ny * r))
        right.append((x - nx * r, y - ny * r))

    def cap(p, q, centre):
        a0 = math.atan2(p[1] - centre[1], p[0] - centre[0])
        out = []
        for k in range(1, 4):
            a = a0 - math.pi * k / 4
            out.append((centre[0] + r * math.cos(a), centre[1] + r * math.sin(a)))
        return out
    return left + cap(left[-1], right[-1], c[-1]) + right[::-1] + cap(right[0], left[0], c[0])


def brain(art, tone=''):
    """🧠 a friendly brain seen from the left side: the rounded cerebrum covered by soft raised folds (rounded strips
    lit from the top left with a narrow shade between them), the small striped cerebellum at the back under it, the
    short brain stem."""
    m = BRAIN_M
    contour = [(18, 64), (20, 46), (30, 31), (45, 21.5), (62, 17.5), (79, 18.5), (94, 24), (105, 34), (112, 48),
               (113, 62), (110, 74), (106, 81), (111, 89), (107, 99), (96, 103.5), (84, 102), (78, 98), (76, 106),
               (74, 116), (67, 118), (64.5, 108), (63, 97), (52, 95.5), (38, 93), (27, 87), (20, 77)]
    dm = dict(m, base=m['shade'], light=m['base'], hi=m['light'])          # the body: the deeper valleys
    h, out = organ(art, contour, dm)
    deep = deeper(m['deep'], .12)
    out += h.blob(90, 86, 20, 6, -14, deep, .3)
    out += soft_crease(h, [(78, 96), (88, 86), (100, 81), (108, 82)], 2.6, .6)
    for k in range(3):
        out += soft_crease(h, [(84 + k * 2, 100 - k * 4), (95, 96 - k * 4.4), (106, 92 - k * 4)], 1.5, .35)
    out += h.blob(70, 100, 7, 6, 0, deep, .35)
    # the raised folds share one gradient over the whole brain (one light)
    lit = art.rad([(0, m['hi']), (.3, m['light']), (.62, m['base']), (1, m['shade'])], 46, 36, 80, user=True)
    gyri = [
        ([(26, 62), (28, 46), (38, 34), (52, 27)], 10),
        ([(38, 60), (40, 49), (50, 41), (62, 38)], 9),
        ([(60, 26), (76, 24), (93, 30)], 10),
        ([(70, 37), (84, 39), (96, 47), (104, 60)], 9.5),
        ([(64, 50), (77, 51), (86, 60), (92, 71)], 9),
        ([(28, 75), (42, 69), (54, 67), (64, 62)], 9.5),
        ([(36, 86), (52, 81), (68, 79), (84, 74), (98, 73)], 9.5),
        ([(100, 37), (107, 49), (108, 63)], 8),
        ([(49, 56), (59, 55), (68, 59)], 8),
    ]
    for pts, w in gyri:
        w += 1.2
        wp = worm_pts(pts, w)
        d = poly_d1(wp)
        out.append(path(d, deep, .3, transform='translate(.9 1.3)'))
        out.append(path(d, lit))
        out += crease(art, [(x - w * .18, y - w * .2) for x, y in pts] if len(pts) > 2 else
                      [(pts[0][0] - 1.5, pts[0][1] - 1.8), lerp(pts[0], pts[1], .5), (pts[1][0] - 1.5, pts[1][1] - 1.8)],
                      w * .22, WHITE, .4, soft=False)
    out += organ_glass(h, lighter(m['base'], .45), hl=.5, dots=.6)
    return out


# ---- 🫀

HEART_M = ramp('#e3485c')
VEIN_M = ramp('#5b8fe6')


def tube(art, pts, w, m, end=True, w1=None):
    """A soft tube along a curve: a strip with a rounded volume, a light line along its top, a darker open end."""
    curve = smooth_pts(pts, 5, closed=False) if len(pts) > 2 else [lerp(pts[0], pts[1], i / 4) for i in range(5)]
    s = poly_d1(strip_pts(curve, w, w1 or w))
    out = [path(s, m['deep'], .25, transform='translate(1.2 1.6)'), path(s, art.ball(m, .35, .3, .9))]
    hl = [(x - w * .2, y - w * .2) for x, y in pts]
    out += crease(art, hl if len(hl) > 2 else [hl[0], lerp(hl[0], hl[1], .5), hl[1]], w * .2, WHITE, .3)
    if end:
        (x0, y0), (x1, y1) = curve[-2], curve[-1]
        ang = math.degrees(math.atan2(y1 - y0, x1 - x0)) + 90
        ww = (w1 or w) / 2
        out += [ellipse(x1, y1, ww, ww * .42, m['shade'], rot=ang), ellipse(x1, y1, ww * .7, ww * .26, m['deep'], .8, ang)]
    return out


def anatomical_heart(art, tone=''):
    """🫀 an appealing anatomical heart: the rounded muscle tilted to the left, the red aorta arching over the top
    with its three small branches, the blue vein behind on the left and the blue artery in front; two soft vessels
    on the surface, no gore."""
    out = []
    out += tube(art, [(36, 64), (35, 38), (33, 14)], 14, VEIN_M)                                   # vein behind
    for (x0, y0), (x1, y1) in (((64, 26), (63, 8)), ((77, 22), (79, 6)), ((89, 25), (95, 9))):
        out += tube(art, [(x0, y0), ((x0 + x1) / 2, (y0 + y1) / 2), (x1, y1)], 8, HEART_M)
    out += tube(art, [(60, 58), (59, 36), (68, 21), (84, 17), (98, 24), (104, 42)], 18, HEART_M, end=False)  # aorta
    contour = [(42, 47), (30, 56), (24, 72), (28, 90), (40, 106), (56, 118), (70, 124), (82, 116), (98, 102),
               (109, 84), (112, 64), (106, 48), (92, 41), (78, 41), (66, 46), (54, 43)]
    h, body = organ(art, contour, HEART_M, light=(.34, .3))
    out += body
    out += h.blob(86, 98, 22, 20, 0, HEART_M['deep'], .22)
    # the soft groove between the ventricles and a small vessel, as gentle tone steps
    out += h.groove([(98, 50), (90, 66), (84, 84), (78, 104), (73, 118)], 6, .45, color=HEART_M['deep'], taper=(.3, .4))
    out += h.groove([(97, 52), (89, 68), (83, 86), (77, 104)], 2.6, .5, color=WHITE, taper=(.3, .4))
    out += h.groove([(52, 54), (46, 64), (38, 71), (31, 75)], 3.6, .35, color=HEART_M['deep'], taper=(.3, .5))
    out += tube(art, [(78, 62), (66, 47), (53, 38), (40, 33)], 16, VEIN_M)                       # artery in front
    out += organ_glass(h, lighter(HEART_M['base'], .45), hl=.5, dots=1)
    return out


# ---- skin parts: one solid each, the hands' ramp and glass, skin_ramp(tone)

def ear(art, tone='', aid=False):
    """👂 the ear seen from the side: the rolled outer rim (helix) on the right and top, the soft lobe at the bottom,
    the bowl (concha) inside in a soft shade, deepest at the opening, the inner ridge (antihelix) catching light."""
    contour = [(58, 10), (80, 11), (96, 22), (104, 40), (103, 60), (95, 76), (86, 90), (79, 106), (68, 117), (54, 120),
               (40, 117), (33, 106), (35, 95), (41, 87), (39, 77), (33, 66), (31, 50), (36, 30), (45, 17)]
    h, out = skin_solid(art, contour, tone)
    m = h.m
    sh = skin_shade(m)
    # the groove inside the rim, all along it
    out += h.groove([(46, 26), (60, 20), (78, 22), (90, 34), (93, 50), (88, 68), (80, 82)], 6, .5, color=sh, taper=(.3, .35))
    out += h.groove([(40, 30), (56, 15), (80, 16), (96, 30), (99, 50)], 3.2, .55, color=WHITE, taper=(.3, .4))
    # the bowl: one soft shape, deepest at the opening of the canal
    inner = [(58, 30), (74, 31), (85, 44), (85, 58), (78, 70), (70, 82), (63, 93), (55, 94), (61, 85), (62, 76),
             (54, 68), (50, 56), (52, 42)]
    bowl = smooth_d(inner)
    # the bowl's shade is a deeper tone of the skin itself (warm, never grey or olive)
    dk = mix(m['deep'], sh, .35)
    out.append(path(bowl, art.rad([(0, dk, .62), (.5, m['shade'], .5), (1, m['shade'], .1)], 52, 66, 30, user=True)))
    out += h.blob(54, 70, 6.4, 8.4, 0, skin_shade(m, 1.25), .4)
    out += h.groove([(64, 34), (72, 40), (74, 52), (68, 66)], 3.4, .3, color=sh, taper=(.3, .3))  # under the ridge
    # the inner ridge and the little flap in front of the opening catch the light
    out += h.groove([(70, 36), (78, 46), (77, 58), (70, 70)], 3.2, .5, color=WHITE, taper=(.3, .3))
    out += h.light_(44, 80, 3.6, 6, -10, .45)
    out += h.light_(51, 109, 9, 6, -20, .4)
    out += h.glass(hl=.3, dots=.6, rim=.5, edge=0)
    if aid:
        out += hearing_aid(art)
    return out


AID_M = ramp('#a9b6cb')


def hearing_aid(art):
    """🦻 the hearing aid: a curved grey-blue case behind the top of the ear, a clear thin tube into the opening."""
    case = [(92, 16), (106, 22), (115, 38), (116, 56), (111, 72), (104, 74), (106, 58), (105, 42), (99, 28), (90, 23)]
    h, out = organ(art, case, AID_M, light=(.3, .25))
    out += [ellipse(110, 64, 2.4, 2.4, deeper(AID_M['deep'], .3), .7)]
    tube_ = strip_pts(smooth_pts([(104, 72), (90, 78), (72, 80), (60, 74)], 5, closed=False), 2.6)
    out += [path(poly_d1(tube_), '#dfe8f2', .9), path(poly_d1(tube_), WHITE, .35, transform='translate(-.5 -.6)')]
    out += [circle(58, 72, 4.6, art.ball(ramp('#6d7d98'), .35, .3, .9)), circle(56.6, 70.6, 1.4, WHITE, .7)]
    out += organ_glass(h, lighter(AID_M['base'], .5), hl=.5, dots=1)
    return out


def nose(art, tone=''):
    """👃 the nose from the front: the narrow bridge widening into the round tip, the two wings with a soft groove
    around each, the nostrils as soft dark ovals underneath."""
    contour = [(64, 7), (71, 11), (74, 30), (79, 50), (88, 66), (100, 75), (105, 90), (98, 104), (86, 111), (74, 112),
               (64, 109), (54, 112), (42, 111), (30, 104), (23, 90), (28, 75), (40, 66), (49, 50), (54, 30), (57, 11)]
    h, out = skin_solid(art, contour, tone, light=(.42, .4))
    m = h.m
    sh = skin_shade(m)
    out += h.blob(76, 50, 6, 24, -6, sh, .22)                                  # the bridge's side away from the light
    out += h.groove([(30, 80), (36, 88), (40, 100), (46, 106)], 4.4, .5, color=sh, taper=(.2, .4))     # the wings
    out += h.groove([(98, 80), (92, 88), (88, 100), (82, 106)], 4.4, .55, color=sh, taper=(.2, .4))
    for cx, rot in ((51, -12), (77, 12)):                                      # nostrils
        out += h.blob(cx, 101, 9, 6, rot, sh, .35)
        out.append(ellipse(cx, 101.5, 6.4, 3.8, art.rad([(0, deeper(sh, .45), .95), (.7, deeper(sh, .3), .85), (1, sh, .2)]), rot=rot))
    out += h.light_(61, 36, 3, 18, 4, .45)                                     # bridge
    out += h.light_(60, 84, 10, 8, -20, .5)                                    # tip
    out += h.light_(35, 88, 4, 6, 20, .35)
    out += h.glass(hl=.3, dots=.6, rim=.5, edge=0)
    return out


TOES = ((41, 24, 10.8), (62, 15.5, 8.2), (77.5, 18.5, 7), (90.5, 26, 6.1), (100.5, 37, 5.3))


def foot(art, tone=''):
    """🦶 a bare foot seen from above: the sole from the narrow heel up to the broad ball, the five toes from the big
    one to the little one, each a rounded tip parted from the next by a small gap, with a small nail and a soft
    crease where it joins the foot."""
    pts = [(36, 62), (32, 44), (30.5, 30)]
    for i, (x, y, r) in enumerate(TOES):
        a0, a1 = (170 if i else 180), (385 if i < len(TOES) - 1 else 360)
        for k in range(6):
            a = math.radians(a0 + (a1 - a0) * k / 5)
            pts.append((x + r * math.cos(a), y + r * 1.15 * math.sin(a)))
        if i < len(TOES) - 1:
            nx, ny, nr = TOES[i + 1]
            pts.append(((x + r + nx - nr) / 2, max(y + r * .75, ny + nr * .8)))
    pts += [(105.5, 44), (100, 58), (96, 72), (90, 88), (84, 104), (77, 117), (63, 123), (50, 119), (44, 106), (42, 90),
            (39, 76)]
    h, out = skin_solid(art, pts, tone, light=(.4, .4))
    m = h.m
    sh = skin_shade(m)
    for i, (x, y, r) in enumerate(TOES):
        out += h.groove([(x - r * .8, y + r * 1.0), (x, y + r * 1.25), (x + r * .8, y + r * 1.0)], r * .45, .4,
                        color=sh, taper=(.35, .35))
        out += h.light_(x - r * .25, y - r * .1, r * .55, r * .6, 0, .3)
        out += h.nail(x - r * .05, y - r * .3, r * .5, r * .42, 0, .9, .4)
    out += h.blob(88, 82, 8, 28, 12, sh, .18)                                   # the outer side of the foot
    out += h.blob(50, 46, 12, 7, -10, sh, .12)                                  # under the ball
    out += h.light_(55, 74, 8, 22, 8, .35)
    out += h.light_(60, 110, 9, 7, 0, .3)
    out += h.glass(hl=.16, dots=0, rim=.4, edge=0)
    return out


def leg(art, tone=''):
    """🦵 a bent leg from the side: the thigh coming in from the top left, the round knee forward on the right, the
    shin going down to the slim ankle, the calf behind it, the heel and the foot pointing right with its big toe."""
    contour = [(18, 8), (56, 4), (72, 18), (86, 33), (95, 47), (97, 59), (92, 70), (84, 82), (77, 94), (73, 102),
               (82, 105), (96, 108), (109, 111), (117, 115), (117, 121), (108, 124), (80, 124), (56, 124), (48, 122),
               (45, 114), (48, 104), (47, 94), (43, 82), (46, 70), (57, 61), (44, 47), (29, 33), (16, 20)]
    h, out = skin_solid(art, contour, tone, light=(.42, .32))
    m = h.m
    sh = skin_shade(m)
    out += h.light_(88, 52, 7, 10, 20, .45)                                    # knee
    out += h.blob(56, 58, 7, 9, 30, sh, .22)                                   # the back of the knee
    out += h.blob(52, 84, 6, 14, 0, sh, .18)                                   # calf
    out += h.light_(78, 80, 3, 12, 30, .35)                                    # shin
    out += h.groove([(50, 108), (54, 105), (58, 108)], 3, .4, color=sh)        # ankle bone
    out += h.light_(54, 110, 3, 2.4, 0, .4)
    out += h.groove([(100, 110), (103, 116), (101, 122)], 3, .4, color=sh)     # toes
    out += h.nail(113, 116.5, 3, 2.4, -10, .9, .4)
    out += h.light_(88, 112, 9, 2.6, -5, .35)
    out += h.light_(40, 22, 6, 13, -40, .35)
    out += h.glass(hl=.16, dots=0, rim=.4, edge=0)
    return out


METAL_M = ramp('#b7c3d4')


def biceps(art, tone='', metal=False):
    """💪 the flexed arm: the upper arm along the bottom with the biceps bulging up, the elbow at the bottom right,
    the forearm going up, the fist at the top curled towards the shoulder (the four curled fingers facing left, the
    thumb across them). One solid from the sleeve to the knuckles. metal=True: 🦾, the same arm as a robot arm in
    brushed metal with a round elbow joint, panel seams and bolts."""
    contour = [(8, 125), (8, 96), (14, 86), (26, 76), (38, 66.5), (52, 61.5), (66, 63), (76, 69.5), (81, 73),
               (79.6, 63), (76.6, 56.4),                                                   # the forearm, the wrist
               (72.4, 53.6), (69, 49.4), (69.4, 45), (72, 42.6),                           # the little finger
               (67.6, 40), (65.4, 35), (66.4, 30.4), (69.6, 28.4),                         # the ring finger
               (65.6, 25.4), (63.8, 20), (65.4, 15), (69.4, 13),                           # the middle finger
               (67.4, 9.6), (70.4, 5.4), (78, 3.6), (90, 3.8), (101, 7.6), (108.4, 15.6), (110.6, 27), (108.6, 39),
               (105, 49),                                                                  # the index; the back
               (104.5, 54), (108.5, 66), (112, 84), (114, 100), (112, 114), (104, 122), (92, 125), (60, 125.5),
               (30, 125.5)]
    from sets3d._hands_pose import PH, Place
    if metal:
        h = PH(art, contour, Place(0, 0, 1), METAL_M, 'full', light=(.4, .3), r=.9)
        mf = art.ball(METAL_M, .4, .3, .9)
        out = [path(h.d, mf)]
        h.user_fill = lambda: mf
        sh = deeper(METAL_M['deep'], .25)
        seam = deeper(METAL_M['deep'], .35)
    else:
        h = PH(art, contour, Place(0, 0, 1), skin_ramp(tone), 'full', light=(.42, .36), r=.85)
        out = h.body()
        sh = skin_shade(h.m)
    # the fist, the curled fingers facing left: a soft groove between each, a light on each middle knuckle
    for y0 in (43.6, 29.6, 14.4):
        out += h.groove([(70, y0), (77, y0 + .6), (85, y0 + 1.2)], 4, .75, color=sh, taper=(.05, .6))
    for y in (49.6, 36, 21.4, 9):
        out += h.light_(70.4, y, 3.6, 3, 0, .48)
    out += h.light_(92, 14, 10, 5, -10, .35)                     # the back of the hand, lit on top
    # the thumb folded across the fingers, from its base on the right to its tip on the left: its shadow, the
    # thumb painted again in the arm's own gradient, its light, its nail
    from sets3d._hands_pose import across
    out += across(h, [(103, 44), (95, 37.6), (86, 33.6), (77.6, 32)], 11.6, nail=not metal, w0=14)
    # wrist, biceps, elbow, forearm
    out += h.groove([(80, 56), (92, 57.4), (104, 56)], 4, .36, color=sh, taper=(.3, .3))
    out += h.light_(46, 72, 16, 7, -14, .5)
    out += h.blob(46, 104, 34, 12, -4, sh, .2)                     # the underside of the upper arm
    out += h.groove([(80, 74), (84, 84), (88, 94)], 5, .45, color=sh, taper=(.2, .5))    # the crook of the elbow
    out += h.light_(88, 76, 3.4, 18, -6, .4)                       # forearm
    out += h.blob(108, 82, 4, 22, -6, sh, .18)
    if metal:
        out += soft_crease(h, [(30, 88), (46, 76), (64, 74), (74, 80)], 2.2, .55, seam)        # panel seams
        out += soft_crease(h, [(83, 58), (95, 59), (106, 58)], 2, .55, seam)
        out += soft_crease(h, [(87, 92), (86, 76), (88, 64)], 1.8, .4, seam)
        out += [circle(98, 108, 11, art.ball(ramp('#7d8aa0'), .35, .3, .9)), circle(98, 108, 5.4, art.ball(METAL_M, .35, .3, .9)),
                circle(96.4, 106.2, 1.6, WHITE, .7)]
        for x, y in ((24, 112), (56, 114), (100, 70), (78, 12)):
            out += [circle(x, y, 2.6, seam, .8), circle(x - .6, y - .7, 1, WHITE, .6)]
        out += organ_glass(h, lighter(METAL_M['base'], .5), hl=.45, dots=1, edge=0)
    else:
        out += h.glass(hl=.18, dots=0, rim=.45, edge=0)
    from sets3d._hands_pose import cuff, cuff_shadow
    out += cuff_shadow(h, 15, 105.6, -1, 0, 20.4)
    out += cuff(art, 15, 105.6, -1, 0, 20.4, 14.4)                 # the matte sleeve, to the tile's edge
    return out


BONE_M = ramp('#f3e8d2')


def bone(art, tone=''):
    """🦴 a cartoon bone lying diagonally: a smooth shaft between two rounded double knobs, ivory with a soft sheen."""
    a = math.radians(-40)
    ca, sa = math.cos(a), math.sin(a)
    P = lambda x, y: (64 + x * ca - y * sa, 64 + x * sa + y * ca)
    loc = [(-30, -7.5), (0, -6.2), (30, -7.5), (33, -16), (40, -25), (51, -25.5), (56.5, -17), (54, -7), (48, 0),
           (54, 7), (56.5, 17), (51, 25.5), (40, 25), (33, 16), (30, 7.5), (0, 6.2), (-30, 7.5), (-33, 16), (-40, 25),
           (-51, 25.5), (-56.5, 17), (-54, 7), (-48, 0), (-54, -7), (-56.5, -17), (-51, -25.5), (-40, -25), (-33, -16)]
    h, out = organ(art, [P(x, y) for x, y in loc], BONE_M, light=(.34, .3), drop=False)
    # a soft rim a little deeper than the ivory all round: the bone stands out on white at 20 px
    out.insert(0, path(h.d, '#b8a684', .55, transform='translate(64 64) scale(1.03) translate(-64 -64)'))
    sh = deeper(BONE_M['deep'], .1)
    for sx in (-1, 1):
        out += h.blob(*P(sx * 42, 0), 5, 4, -40, sh, .2)
        out += h.light_(*P(sx * 46, -15), 5, 3.4, -40, .5)
        out += h.light_(*P(sx * 46, 13), 4, 3, -40, .3)
    out += h.groove([P(-26, 4.5), P(0, 3.4), P(26, 4.5)], 3, .35, color=sh)
    out += h.groove([P(-24, -3.6), P(0, -2.8), P(24, -3.6)], 2.6, .55, color=WHITE)
    out += organ_glass(h, lighter(BONE_M['base'], .5), hl=.45, dots=1, edge=.3)
    return out


def eyes(art, tone=''):
    """👀 two eyeballs side by side glancing to the right: glossy whites, a brown iris with depth, catchlights."""
    out = []
    for cx in (40, 88):
        out += [ellipse(cx + 1.4, 66, 22, 29, '#8a8f9c', .25)]
        e = eye_real(art, cx, 64, 21, 28, look=(7, 1), iris_r=12.5)
        out += e[1:]                      # no socket: free eyeballs
        out += glass(art, ellipse_pts(cx, 64, 21, 28, 32), '#dfe7f5', hl=.5, dots=0, rim=.6, edge=.35,
                     element=lambda f, cx=cx: ellipse(cx, 64, 21, 28, f))
    return out


def eye(art, tone=''):
    """👁️ one eye from the front: the almond of the eye white, a blue iris with depth and a big catchlight, the dark
    brow of the upper lid line above."""
    lid = [(8, 64), (26, 40), (46, 28), (64, 25), (82, 28), (102, 40), (120, 64), (102, 88), (82, 100), (64, 103),
           (46, 100), (26, 88)]
    h, out = organ(art, lid, ramp('#f6f4ef'), light=(.4, .3))
    sclera = h.pts
    blue = ('#7fb6f0', '#3d7fd0', '#24508e')
    ifill = art.rad([(0, blue[0]), (.55, blue[1]), (.9, blue[2]), (1, '#14284a')], .45, .55, .55)
    out.append(path(poly_d(clip(ellipse_pts(64, 64, 26, 26, 40), sclera)), ifill))
    out.append(circle(64, 64, 12, '#121a26'))
    out += h.blob(64, 40, 44, 14, 0, '#5a6a8a', .25)          # the lid's shadow on the eyeball
    out += [circle(72, 54, 6, WHITE, .95), circle(55, 74, 2.6, WHITE, .7)]
    out += organ_glass(h, '#e6eef8', hl=.4, dots=0, rim=.6, edge=.35)
    out += crease(art, [(14, 56), (34, 36), (64, 26), (94, 36), (114, 56)], 4.6, '#3b2414', .9, soft=False)
    return out


OWN = {'1f440': eyes, '1f441': eye, '1f9b4': bone, '1f4aa': biceps, '1f9be': lambda art, t: biceps(art, '', True), '1f9e0': brain, '1fac0': anatomical_heart, '1f442': ear, '1f9bb': lambda art, t: ear(art, t, True),
       '1f443': nose, '1f9b6': foot, '1f9b5': leg}


DRAW = {}
for _code, _fn in B.TONED.items():
    DRAW[_code] = OWN.get(_code) or (lambda art, tone, _f=_fn: flat3d(_f, tone, art))
for _code, _fn in B.PLAIN.items():
    DRAW[_code] = OWN.get(_code) or (lambda art, tone, _f=_fn: flat3d(lambda t: _f(), '', art))
