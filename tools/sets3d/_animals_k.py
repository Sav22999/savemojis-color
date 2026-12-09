"""SavEmojis Color 3D (style B) — small helpers of the animals set (animals.py): one silhouette with one volume and
the glass coat, soft tone patches kept inside a silhouette, eyes and noses. Compact output (anchors rounded to 0.1,
the glass highlight cut from a coarse outline) so the files stay small."""

import math

from kit3d import *  # noqa: F401,F403
from kit3d import glass as _glass
from sets3d._animals3d import animal_eye, nose_black  # noqa: F401


def r1(pts):
    return [(round(x, 1), round(y, 1)) for x, y in pts]


def sd(pts, k=1.0):
    """The smooth closed outline through the anchors (Catmull-Rom), compact."""
    return smooth_d(r1(pts), k=k)


def X(pts, s=-1, cx=64):
    """Mirror anchors around x = cx (s = -1) or keep them (s = 1)."""
    return [(cx + s * (x - cx), y) for x, y in pts]


# white fur and feathers: the shade must stay strong enough for the silhouette to read on a white page
WHITE_FUR = dict(hi='#ffffff', light='#ffffff', base='#f0ebe4', shade='#c6bcb0', deep='#8e8274', bounce='#bcbac8')
WHITE_COOL = dict(hi='#ffffff', light='#ffffff', base='#eef1f5', shade='#c6cdd8', deep='#8f9aab', bounce='#c0c8d8')


def mat(base, hi=None, deep=None):
    m = ramp(base)
    if hi:
        m['hi'] = hi
    if deep:
        m['deep'] = deep
    return m


def coat(art, pts, tint, d=None, hl=.45, edge=.5, dots=0, k=1.0, hl_size=1.0, hl_shift=(0, 0)):
    """The glass coat over a silhouette (B: one weak dome highlight, faint translucent edge, no rim)."""
    d = d or sd(pts, k)
    return _glass(art, smooth_pts(r1(pts), 3), tint, hl=hl, rim=.2, edge=edge, dots=dots, element=lambda f: path(d, f),
                  hl_size=hl_size, hl_shift=hl_shift)


def solid(art, pts, m, lc=(.4, .3), r=.8, tint=None, hl=.45, edge=.5, dots=0, k=1.0, glass=True, hl_size=1.0,
          hl_shift=(0, 0)):
    """ONE silhouette filled with ONE volume gradient (light at lc) and coated once with the glass."""
    d = sd(pts, k)
    out = [path(d, art.ball(m, lc[0], lc[1], r))]
    if glass:
        out.append(coat(art, pts, tint or lighter(m['light'], .3), d, hl, edge, dots, k, hl_size, hl_shift))
    return out


def flat(art, pts, fill, op=None, k=1.0):
    return path(sd(pts, k), fill, op)


def tone(art, pts, stops, p0, p1, k=1.0):
    """The same outline filled with a linear gradient in user space (p0 → p1): a marking or a shade that stays inside
    the silhouette and fades out (stops: (offset, colour, opacity))."""
    return path(sd(pts, k), art.lin(stops, p0[0], p0[1], p1[0], p1[1], user=True))


def rtone(art, pts, color, op, c, r, k=1.0, mid=.5, sx=1.0, sy=1.0, rot=0):
    """The same outline with a radial patch of colour at c (radius r) fading out: shading that never spills."""
    t = None
    if sx != 1 or sy != 1 or rot:
        t = (f'translate({num(c[0])} {num(c[1])}) rotate({num(rot)}) scale({num(sx)} {num(sy)}) '
             f'translate({num(-c[0])} {num(-c[1])})')
    return path(sd(pts, k), art.rad([(0, color, op), (mid, color, op * .55), (1, color, 0)], c[0], c[1], r, user=True,
                                    transform=t))


def blob(art, cx, cy, rx, ry, color, op=.4, rot=0, mid=.5):
    """A soft elliptic patch of shade or light fading to transparent at its edge."""
    return ellipse(cx, cy, rx, ry, art.rad([(0, color, op), (mid, color, op * .55), (1, color, 0)]), rot=rot)


def soft_line(art, pts, w, color, op=.5, closed=False):
    """A soft tapered line (fur parting, crease, mouth line) through pts."""
    return crease(art, pts, w, color, op, soft=False)


def shadow(art, cx, cy, rx, ry=4.5, op=.28):
    return contact_shadow(art, cx, cy, rx, ry, op)


@marked('eye')
def round_eye(art, cx, cy, r, iris='#c8861e', iris_light=None, pupil=.5, ry=None):
    """A glossy eye with a coloured iris and a round pupil (wolves, birds, owls, reptiles with round pupils)."""
    ry = ry or r
    il = iris_light or lighter(iris, .5)
    return [ellipse(cx + .4, cy + .8, r * 1.22, ry * 1.18, art.fade('#2a1405', .35)),
            ellipse(cx, cy, r, ry, art.rad([(0, il), (.6, iris), (1, deeper(iris, .5))], .45, .62, .6)),
            ellipse(cx + r * .04, cy + ry * .04, r * pupil, ry * pupil, '#120a04'),
            glint(cx - r * .3, cy - ry * .36, min(r, ry) * .32), glint(cx + r * .3, cy + ry * .3, min(r, ry) * .13, .7)]


@marked('eye')
def dot_eye(art, cx, cy, r, color='#1a0e06'):
    """A small glossy black eye seen from the side (full-body animals)."""
    return [ellipse(cx, cy, r, r * 1.05, art.rad([(0, '#5a3a24'), (.5, color), (1, '#000000')], .4, .65, .6)),
            glint(cx - r * .32, cy - r * .36, r * .36)]


def pink_nose(art, cx, cy, w, h, c=('#ffb3c0', '#e8768c', '#b84a62')):
    pts = [(cx - w, cy - h * .5), (cx, cy - h * .62), (cx + w, cy - h * .5), (cx + w * .35, cy + h * .45), (cx, cy + h * .55),
           (cx - w * .35, cy + h * .45)]
    return [path(sd(pts), art.rad([(0, c[0]), (.55, c[1]), (1, c[2])], .4, .3, .8)),
            ellipse(cx - w * .3, cy - h * .2, w * .3, h * .16, WHITE, .55, -10)]


def w_mouth(art, cx, cy, r=5.5, t=2.4, color=('#6a3412', '#3a1a08'), stem=4):
    ink = art.lin([(0, color[0]), (1, color[1])])
    return [path(band_d(cx - r, cy, r, t, 10, 170), ink), path(band_d(cx + r, cy, r, t, 10, 170), ink),
            rect(cx - t * .35, cy - stem, t * .7, stem, 0, color[1])]


@marked('whisker')
def whiskers(art, cx, cy, dx0=24, dx1=54, color='#fffaf2', under='#6a4a2a', spread=(-5, 5), gap=7, w=1.6):
    out = []
    for s in (-1, 1):
        for i, a in enumerate(spread):
            p0 = (cx + s * dx0, cy + i * gap)
            p1 = (cx + s * dx1, cy + i * gap + a)
            out.append(path(poly_d(r1(strip_pts([(p0[0], p0[1] + 1.1), (p1[0], p1[1] + 1.1)], w, .4))), under, .4))
            out.append(path(poly_d(r1(strip_pts([p0, p1], w, .5))), color))
    return out


def strip(art, pts, w0, w1, fill, op=None):
    """A tapered band along a smooth curve (stripes, antennae, legs of insects)."""
    curve = smooth_pts(pts, 5, closed=False)
    return path(poly_d(r1(strip_pts(curve, w0, w1))), fill, op)


def limb(pts, ws, per=4):
    """The outline of a tapering limb through pts with widths ws (lists of the same length), as anchors: down one side,
    round the end, back up the other (so it can be merged into a body outline or drawn alone)."""
    left, right = [], []
    n = len(pts)
    for i, (x, y) in enumerate(pts):
        a, b = pts[max(i - 1, 0)], pts[min(i + 1, n - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        w = ws[i] / 2
        left.append((x - dy / L * w, y + dx / L * w))
        right.append((x + dy / L * w, y - dx / L * w))
    (x0, y0), (x1, y1) = pts[-2], pts[-1]
    L = math.hypot(x1 - x0, y1 - y0) or 1
    tip = (x1 + (x1 - x0) / L * ws[-1] * .45, y1 + (y1 - y0) / L * ws[-1] * .45)
    return left + [tip] + right[::-1]


def legs6(art, joints, w=2.6, fill='#1e1a18'):
    """Jointed insect legs: each leg a list of 3–4 points (body, knee, foot...), a tapering band with a soft knee."""
    out = []
    for leg in joints:
        out.append(strip(art, leg, w, w * .5, fill))
        for p in leg[1:-1]:
            out.append(circle(p[0], p[1], w * .55, fill))
    return out
