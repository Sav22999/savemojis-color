"""SavEmojis Color 3D (style B) — the helpers of the food set (food.py): one silhouette with one volume gradient and the
glass coat, soft tone patches kept inside a silhouette, lathe outlines for round vessels (cups, glasses, bottles,
bowls, pots), boxes, and the compact step (identical gradients merged, coordinates rounded) for the size budget."""

import math
import re

from kit3d import *  # noqa: F401,F403
from kit3d import glass as _glass


# ---------------------------------------------------------------- size

def r1(pts):
    return [(round(x, 1), round(y, 1)) for x, y in pts]


def compact(parts):
    """Merge identical gradient definitions and round the coordinates of paths to one decimal."""
    if not parts or not parts[0].startswith('<defs>'):
        return parts
    defs = parts[0][6:-7]
    grads = re.findall(r'(<(linear|radial)Gradient id="([^"]+)"(.*?)</\2Gradient>)', defs)
    seen, alias, keep = {}, {}, []
    for whole, kind, gid, body in grads:
        k = kind + body
        if k in seen:
            alias[gid] = seen[k]
        else:
            seen[k] = gid
            keep.append(whole)

    def fix(s):
        if alias:
            s = re.sub(r'url\(#([\w-]+)\)', lambda m: f'url(#{alias.get(m.group(1), m.group(1))})', s)
        if s.startswith('<path') or s.startswith('<g'):
            s = re.sub(r' d="([^"]+)"', lambda m: ' d="' + re.sub(
                r'-?\d+\.\d+', lambda n: num(round(float(n.group()), 1)), m.group(1)) + '"', s)
        return s
    return ['<defs>' + ''.join(keep) + '</defs>'] + [fix(p) for p in parts[1:]]


# ---------------------------------------------------------------- outlines

def sd(pts, k=1.0):
    """The smooth closed outline through the anchors (Catmull-Rom), compact."""
    return smooth_d(r1(pts), k=k)


def X(pts, cx=64):
    """Mirror anchors around x = cx."""
    return [(2 * cx - x, y) for x, y in pts]


def sym(half, cx=64):
    """A symmetric outline from its left half (top to bottom, anchors on the left of cx): the left side then the
    mirrored right side back up."""
    return half + [(2 * cx - x, y) for x, y in half[::-1]]


def mat(base, hi=None, deep=None, light=None):
    m = ramp(base)
    if hi:
        m['hi'] = hi
    if deep:
        m['deep'] = deep
    if light:
        m['light'] = light
    return m


# ---------------------------------------------------------------- volume and glass

def coat(art, pts, tint, d=None, hl=.45, edge=.5, dots=0, k=1.0, hl_size=1.0, hl_shift=(0, 0), poly=False):
    """The glass coat over a silhouette (B: one weak dome highlight, faint translucent edge, no rim)."""
    if poly:
        d = d or poly_d(r1(pts))
        sp = pts
    else:
        d = d or sd(pts, k)
        sp = smooth_pts(r1(pts), 3)
    return _glass(art, sp, tint, hl=hl, rim=.2, edge=edge, dots=dots, element=lambda f: path(d, f),
                  hl_size=hl_size, hl_shift=hl_shift)


def solid(art, pts, m, lc=(.4, .3), r=.8, tint=None, hl=.45, edge=.5, dots=0, k=1.0, glass=True, hl_size=1.0,
          hl_shift=(0, 0), poly=False):
    """ONE silhouette filled with ONE volume gradient (light at lc) and coated once with the glass."""
    d = poly_d(r1(pts)) if poly else sd(pts, k)
    out = [path(d, art.ball(m, lc[0], lc[1], r))]
    if glass:
        out.append(coat(art, pts, tint or lighter(m['light'], .3), d, hl, edge, dots, k, hl_size, hl_shift, poly))
    return out


def tone(art, pts, stops, p0, p1, k=1.0, poly=False):
    """The same outline filled with a linear gradient in user space (p0 → p1): a shade that stays inside the
    silhouette (stops: (offset, colour, opacity))."""
    d = poly_d(r1(pts)) if poly else sd(pts, k)
    return path(d, art.lin(stops, p0[0], p0[1], p1[0], p1[1], user=True))


def rtone(art, pts, color, op, c, r, k=1.0, mid=.5, sx=1.0, sy=1.0, rot=0, poly=False):
    """The same outline with a radial patch of colour at c (radius r) fading out: shading that never spills."""
    t = None
    if sx != 1 or sy != 1 or rot:
        t = (f'translate({num(c[0])} {num(c[1])}) rotate({num(rot)}) scale({num(sx)} {num(sy)}) '
             f'translate({num(-c[0])} {num(-c[1])})')
    d = poly_d(r1(pts)) if poly else sd(pts, k)
    return path(d, art.rad([(0, color, op), (mid, color, op * .55), (1, color, 0)], c[0], c[1], r, user=True,
                           transform=t))


def blob(art, cx, cy, rx, ry, color, op=.4, rot=0, mid=.5):
    """A soft elliptic patch of shade or light fading to transparent at its edge."""
    return ellipse(cx, cy, rx, ry, art.rad([(0, color, op), (mid, color, op * .55), (1, color, 0)]), rot=rot)


def shadow(art, cx, cy, rx, ry=4.5, op=.28):
    return contact_shadow(art, cx, cy, rx, ry, op)


def strip(pts, w0, w1=None, per=5):
    """The outline (polygon points) of a tapered band along a smooth curve."""
    curve = smooth_pts(pts, per, closed=False) if len(pts) > 2 else [lerp(pts[0], pts[1], i / 8) for i in range(9)]
    return r1(strip_pts(curve, w0, w0 if w1 is None else w1))


def band(art, pts, w0, w1, fill, op=None):
    return path(poly_d(strip(pts, w0, w1)), fill, op)


def line(art, pts, w, color, op=.5, per=3, taper=.7):
    """A tapered line (crease, seam, groove) through pts, compact: pointed at both ends."""
    curve = smooth_pts(pts, per, closed=False) if len(pts) > 2 else [lerp(pts[0], pts[1], i / 4) for i in range(5)]
    n = len(curve)
    left, right = [], []
    for i, (x, y) in enumerate(curve):
        u = i / (n - 1)
        h = w * max(.05, math.sin(math.pi * u)) ** taper / 2
        a, b = curve[max(i - 1, 0)], curve[min(i + 1, n - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        left.append((x - dy / L * h, y + dx / L * h))
        right.append((x + dy / L * h, y - dx / L * h))
    return [path(poly_d(r1(left + right[::-1])), color, op)]


@marked('sparkle')
def sparkle(x, y, s, op=.95, fill=WHITE):
    pts = []
    for i in range(8):
        r = s if i % 2 == 0 else s * .22
        pts.append(polar(x, y, r, i * 45 - 90))
    return path(poly_d(r1(pts)), fill, op)


def star_pts(cx, cy, ro, ri, n=5, a0=-90):
    return [polar(cx, cy, ro if i % 2 == 0 else ri, a0 + i * 180 / n) for i in range(2 * n)]


# ---------------------------------------------------------------- round vessels

def lathe(cx, prof, e=.2, per=4, n=14, smooth=True):
    """The outline of a body of revolution seen from a little above. prof: [(y, r), ...] from the top (the rim) to
    the bottom; e: the squash of the rim and base ellipses. The top edge is the back half of the rim ellipse, the
    bottom edge the front half of the base ellipse."""
    if smooth and len(prof) > 2:
        side = smooth_pts([(r, y) for y, r in prof], per, closed=False)
    else:
        side = [(r, y) for y, r in prof]
    (ty, tr), (by, br) = prof[0], prof[-1]
    right = [(cx + r, y) for r, y in side]
    bottom = ellipse_pts(cx, by, br, br * e, n, a0=0, a1=180)[1:-1] if br > .5 else []
    left = [(cx - r, y) for r, y in side[::-1]]
    top = ellipse_pts(cx, ty, tr, tr * e, n, a0=180, a1=360)[1:-1] if tr > .5 else []
    return r1(right + bottom + left + top)


def lathe_fill(art, cx, rmax, m, y0=0, y1=128, soft_=False):
    """A cylinder gradient across a round body (lit on the left)."""
    return art.tube(m, cx - rmax, y0, cx + rmax, y0, user=True)


def vbody(art, cx, prof, m, e=.2, tint=None, hl=.45, edge=.45, dots=0, glass=True, per=4, hl_shift=(0, 0),
          smooth=True, top_shade=0.0):
    """A round vessel: the lathe outline with a cylinder gradient, a soft shade at the bottom, the glass coat."""
    pts = lathe(cx, prof, e, per, smooth=smooth)
    rmax = max(r for _, r in prof)
    d = poly_d(pts)
    out = [path(d, lathe_fill(art, cx, rmax, m))]
    ys = [y for _, y in pts]
    out.append(path(d, art.lin([(0, m['deep'], top_shade), (.55, m['deep'], 0), (1, m['deep'], .28)],
                               0, min(ys), 0, max(ys), user=True)))
    if glass:
        out.append(_glass(art, pts, tint or lighter(m['light'], .3), hl=hl, rim=.2, edge=edge, dots=dots,
                          element=lambda f: path(d, f), hl_shift=hl_shift))
    return out


def rim(art, cx, y, rx, ry, outer, inner, t=2.5, inner_fill=None):
    """The lip of an open vessel: the rim ellipse (lit at the back) and the dark inside."""
    return [ellipse(cx, y, rx, ry, art.lin([(0, outer[0]), (1, outer[1])])),
            ellipse(cx, y + t * .25, rx - t, max(.5, ry - t * .6),
                    inner_fill or art.lin([(0, inner[0]), (1, inner[1])]))]


def glass_vessel(art, cx, prof, e=.2, tint='#d8ecf8', op=.35, per=4, smooth=True):
    """Clear glass: a very light translucent body with darker edges (the thickness seen edge-on) and one streak."""
    pts = lathe(cx, prof, e, per, smooth=smooth)
    rmax = max(r for _, r in prof)
    d = poly_d(pts)
    ys = [y for _, y in pts]
    return [path(d, art.lin([(0, '#9fb8cc', op + .25), (.12, tint, op * .5), (.5, '#ffffff', op * .25),
                             (.85, tint, op * .6), (1, '#7f9cb4', op + .3)], cx - rmax, 0, cx + rmax, 0, user=True))], pts


def streak(art, x, y0, y1, w, op=.55):
    """A vertical reflection streak on glass or glaze."""
    return path(poly_d(r1([(x - w / 2, y0), (x + w / 2, y0 - w * .3), (x + w / 2, y1), (x - w / 2, y1 + w * .3)])),
                art.lin([(0, WHITE, 0), (.2, WHITE, op), (.8, WHITE, op), (1, WHITE, 0)], 0, 0, 0, 1))


def plate(art, cx, cy, rx, ry, color='#ffffff', deep='#aab4c2', well=.72):
    """A white ceramic plate seen from above at an angle: the rim, the well, a soft shade."""
    return [ellipse(cx, cy + ry * .12, rx, ry, art.lin([(0, deep), (1, mix(deep, '#5a6472', .3))])),
            ellipse(cx, cy, rx, ry, art.lin([(0, color), (.55, mix(color, '#e6eaf0', .6)), (1, mix(color, deep, .5))])),
            ellipse(cx + rx * .02, cy + ry * .04, rx * well, ry * well,
                    art.lin([(0, mix(color, deep, .45)), (.35, mix(color, '#eef1f5', .5)), (1, color)]))]


# ---------------------------------------------------------------- boxes

def box(art, top, h, colors, op=None):
    """A box seen from the top front: top = four corners [back-left, back-right, front-right, front-left] of the top
    face, h = height. colors = (top, left/front face, right face) fills. Returns the three faces."""
    bl, br, fr, fl = top
    left = [fl, fr, (fr[0], fr[1] + h), (fl[0], fl[1] + h)]
    right = [fr, br, (br[0], br[1] + h), (fr[0], fr[1] + h)]
    return [path(poly_d(r1(left)), colors[1]), path(poly_d(r1(right)), colors[2]), path(poly_d(r1(top)), colors[0])]


def quad_at(face, u, v):
    """A point of a quadrilateral face [a, b, c, d] (a→b the top edge, d→c the bottom edge) at (u, v) in 0..1."""
    a, b, c, d = face
    t = lerp(a, b, u)
    s = lerp(d, c, u)
    return lerp(t, s, v)


def sub_quad(face, u0, u1, v0=0, v1=1):
    return [quad_at(face, u0, v0), quad_at(face, u1, v0), quad_at(face, u1, v1), quad_at(face, u0, v1)]


# ---------------------------------------------------------------- spheres

def sphere(art, cx, cy, r, m, tint=None, hl=.5, dots=1, edge=.45, lc=(.38, .32), rr=.72):
    """A ball: one radial volume and the glass coat (exact circle)."""
    return [circle(cx, cy, r, art.ball(m, lc[0], lc[1], rr)),
            _glass(art, circle_pts(cx, cy, r, 40), tint or lighter(m['light'], .3), hl=hl, rim=.2, edge=edge, dots=dots,
                   element=lambda f: circle(cx, cy, r, f))]


def ball_shade(art, cx, cy, r, op=.35, color='#1a2030'):
    """The terminator of a ball drawn over its markings: a soft shade at the bottom right, light at the top left."""
    return circle(cx, cy, r, art.rad([(0, WHITE, .18), (.45, WHITE, 0), (.7, color, 0), (1, color, op)],
                                     .36, .3, .78))


def sphere_proj(cx, cy, R, rot):
    """A function mapping a point of the unit sphere (x, y, z) after rotation rot = (ax, ay, az) to the screen, with
    its depth z (z > 0 faces the viewer)."""
    ax, ay, az = rot

    def P(v):
        x, y, z = v
        c, s = math.cos(ax), math.sin(ax)
        y, z = y * c - z * s, y * s + z * c
        c, s = math.cos(ay), math.sin(ay)
        x, z = x * c + z * s, -x * s + z * c
        c, s = math.cos(az), math.sin(az)
        x, y = x * c - y * s, x * s + y * c
        return (cx + x * R, cy - y * R), z
    return P


def curve_on_ball(P, pts3, w, fill, front_only=True):
    """A band along a 3D curve on a ball (seams, lines): the visible runs as tapered bands."""
    runs, cur = [], []
    for v in pts3:
        s, z = P(v)
        if z > 0.02 or not front_only:
            cur.append((s, z))
        elif cur:
            runs.append(cur)
            cur = []
    if cur:
        runs.append(cur)
    out = []
    for run in runs:
        if len(run) < 2:
            continue
        pts = [s for s, _ in run]
        # thinner towards the limb (foreshortening)
        n = len(pts)
        left, right = [], []
        for i, (x, y) in enumerate(pts):
            a, b = pts[max(i - 1, 0)], pts[min(i + 1, n - 1)]
            dx, dy = b[0] - a[0], b[1] - a[1]
            L = math.hypot(dx, dy) or 1
            ww = w * (.35 + .65 * min(1, run[i][1] * 1.6)) / 2
            left.append((x - dy / L * ww, y + dx / L * ww))
            right.append((x + dy / L * ww, y - dx / L * ww))
        out.append(path(poly_d(r1(left + right[::-1])), fill))
    return out


def ring3(n, f):
    """n points of a closed 3D curve f(t), t in 0..1."""
    return [f(i / n) for i in range(n + 1)]


# ---------------------------------------------------------------- compact leaves and stems

@marked('leaf', at=lambda art, base, *r, **k: dict(x=base[0], y=base[1]))
def leaf_c(art, base, tip, width, m=None, bend=.12, asym=.15, veins=2, hl=.4):
    """A leaf (as kit3d.leaf: organic outline, gradient across, midrib and side veins, the glass), compact."""
    m = m or ramp('#4caf3a')
    pts = leaf_pts(base, tip, width, bend, asym)
    (bx, by), (tx, ty) = base, tip
    L = math.hypot(tx - bx, ty - by)
    ux, uy = (tx - bx) / L, (ty - by) / L
    nx, ny = -uy, ux
    d = sd(pts)
    out = [path(d, art.lin([(0, m['light']), (.5, m['base']), (1, m['deep'])], 0, 0, .7, 1)),
           _glass(art, smooth_pts(r1(pts), 2), lighter(m['light'], .3), hl=hl, rim=0, edge=.4, dots=0,
                  element=lambda f: path(d, f))]

    def mid(t):
        off = bend * L * 4 * t * (1 - t)
        return bx + ux * t * L + nx * off, by + uy * t * L + ny * off
    out += line(art, [mid(t) for t in (.04, .35, .65, .92)], max(1.2, width * .07), lighter(m['light'], .5), .7)
    for i in range(veins):
        t = .3 + .45 * i / max(1, veins - 1)
        p = mid(t)
        for s in (-1, 1):
            q = (p[0] + ux * L * .15 + nx * s * width * .3, p[1] + uy * L * .15 + ny * s * width * .3)
            out += line(art, [p, q], max(.9, width * .05), lighter(m['light'], .4), .45)
    return out


def stem_c(art, pts, w0, w1, m=None):
    """A tapered, gently curving stem with a cylinder gradient, compact."""
    m = m or ramp('#4caf3a')
    outline = strip(pts, w0, w1, per=3)
    (x0, y0), (x1, y1) = pts[0], pts[-1]
    return [path(poly_d(outline), side_gradient(art, m, (x0, y0), (x1, y1), max(w0, w1) / 2))]
