"""SavEmojis Color 3D (style B) — the shared kit of the travel set: materials and parts reused across vehicles,
buildings, clocks and the sky (wheels, windows, ground plates, clouds, the compact() size step)."""

import math
import re

from kit3d import *  # noqa: F401,F403
from kit3d import num


def compact(parts):
    """Merge identical gradient definitions and round the coordinates of plain paths to one decimal."""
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
        if s.startswith('<path') and 'transform=' not in s:
            s = re.sub(r' d="([^"]+)"', lambda m: ' d="' + re.sub(
                r'-?\d+\.\d+', lambda n: num(round(float(n.group()), 1)), m.group(1)) + '"', s)
        return s
    return ['<defs>' + ''.join(keep) + '</defs>'] + [fix(p) for p in parts[1:]]


# ---------------------------------------------------------------- materials

METAL = dict(hi='#ffffff', light='#eef1f5', base='#c9ced6', shade='#949ca8', deep='#5e6672', bounce='#a8b0bc')
CHROME = dict(hi='#ffffff', light='#f4f6f9', base='#b8bec8', shade='#6e7684', deep='#3e4450', bounce='#9aa2ae')
DARK = dict(hi='#8a909a', light='#5a606a', base='#3a3f48', shade='#262a31', deep='#14171c', bounce='#30353d')


def m_of(base, hi=None):
    m = ramp(base)
    if hi:
        m['hi'] = hi
    return m


def dk(base, t, shade=None):
    """A shade of `base`: deeper() by default, or towards a given warm shade colour (yellows turn orange, not olive)."""
    return mix(base, shade, t * 1.6) if shade else deeper(base, t)


def paint(art, base, y0, y1, horizon=.5, light=None, shade=None):
    """Car paint seen from the side (the sample car's finish): light on top, a bright reflected horizon along the
    shoulder line at `horizon`, then the darker lower body turning under (userSpaceOnUse, vertical)."""
    m = ramp(base)
    lt = light or lighter(base, .4)
    h = horizon
    return art.lin([(0, lt), (h * .36, lighter(base, .18)), (h * .84, base), (h, lighter(base, .3)),
                    (h + .03, dk(base, .14, shade)), (min(.97, h + .3), dk(base, .3, shade)), (1, dk(base, .12, shade))],
                   0, y0, 0, y1, user=True)


def flat_paint(art, base, y0, y1, shade=None):
    """A body side without the horizon line (vans, trains): light on top, a gentle darkening down."""
    return art.lin([(0, lighter(base, .35)), (.25, lighter(base, .12)), (.6, base), (.92, dk(base, .22, shade)),
                    (1, dk(base, .1, shade))], 0, y0, 0, y1, user=True)


def sky_glass(art, y0, y1):
    """Side windows of vehicles: the sky reflected, with a horizon cut (as the sample car)."""
    return art.lin([(0, '#d8f0ff'), (.45, '#7ab8e8'), (.5, '#3a6a9a'), (1, '#24486e')], 0, y0, 0, y1, user=True)


def pane_glass(art):
    """Windows of buildings (objectBoundingBox): pale sky at the top left, deeper blue at the bottom right."""
    return art.lin([(0, '#e6f6ff'), (.5, '#8ac8f0'), (1, '#4a86c4')], 0, 0, 1, 1)


def lit_glass(art):
    """A window lit from inside (night scenes)."""
    return art.lin([(0, '#fff6c8'), (1, '#ffc84a')], 0, 0, 1, 1)


def face_fill(art, base, k=.18, dark=False):
    """A flat plane: front faces lit (light → base), side faces in shade (dark=True)."""
    if dark:
        return art.lin([(0, deeper(base, .12)), (1, deeper(base, .28))], 0, 0, 1, 1)
    return art.lin([(0, lighter(base, k + .14)), (.6, base), (1, deeper(base, .06))], 0, 0, 1, 1)


# ---------------------------------------------------------------- wheels (the sample car's wheel)

def wheel(art, x, y, r, rim=None, spokes=5, well=True, hub_m=None, tyre='#2a2d33'):
    """A tyre with volume and an alloy rim; well=True draws the dark arch behind it (body cut-outs)."""
    out = []
    if well:
        out.append(circle(x, y - .5, r * 1.2, art.rad([(0, '#0e0e10'), (1, '#2a2a2e')])))
    out.append(circle(x, y, r, art.rad([(0, '#5a5f68'), (.7, tyre), (.9, '#141518'), (1, '#2e3138')], .4, .35, .65)))
    rr = r * (rim or .59)
    out.append(circle(x, y, rr, art.rad([(0, '#ffffff'), (.5, '#c9ced6'), (.85, '#7a828e'), (1, '#4a525e')], .4, .35, .65)))
    if spokes:
        k0 = len(out)
        for k in range(spokes):
            a_ = k * 360 / spokes
            out.append(path(smooth_d([polar(x, y, rr * .3, a_ - 104), polar(x, y, rr * .9, a_ - 98),
                                      polar(x, y, rr * .9, a_ - 82), polar(x, y, rr * .3, a_ - 76)], k=.5), '#5a626e', .7))
        out[k0:] = mark('spokes', out[k0:], cx=x, cy=y)
    out.append(circle(x, y, rr * .28, art.ball(hub_m or CHROME)))
    out.append(glass(art, circle_pts(x, y, r, 32), '#9aa2ae', element=lambda f: circle(x, y, r, f), hl=.3, dots=.6, edge=.3))
    return mark('wheel', out, cx=x, cy=y, r=r)


def small_wheel(art, x, y, r, hub='#c9ced6'):
    """A small wheel (bikes' hubs aside): a tyre and a plain hub, for carts, skates, trolleys."""
    return mark('wheel', [circle(x, y, r, art.rad([(0, '#5a5f68'), (.7, '#2a2d33'), (1, '#141518')], .4, .35, .65)),
            circle(x, y, r * .45, art.rad([(0, '#ffffff'), (.6, hub), (1, deeper(hub, .3))], .4, .35, .65))], cx=x, cy=y, r=r)


# ---------------------------------------------------------------- lights, trims

def headlight(art, pts):
    return path(smooth_d(pts, k=.7), art.lin([(0, '#ffffff'), (.6, '#fff2b0'), (1, '#e8b03a')]))


def taillight(art, pts):
    return path(smooth_d(pts, k=.7), art.lin([(0, '#ff8a6a'), (1, '#b81a10')]))


def chrome_trim(art, pts, k=.7):
    return path(smooth_d(pts, k=k), art.lin([(0, '#f0f3f6'), (.5, '#9aa2ae'), (1, '#4a525e')]))


def seam(art, pts, w=1.2, color='#000000', op=.35):
    return crease(art, pts, w, color, op)


def shine_line(art, pts, w=2.2, op=.5):
    return crease(art, pts, w, '#ffffff', op, soft=False)


def ground(art, cx=64, cy=114, rx=60, ry=11, color='#8ad45a', edge='#5cb53a'):
    """A soft patch of ground under a scene (grass by default) fading out at its edge."""
    return ellipse(cx, cy, rx, ry, art.rad([(0, color), (.7, edge), (1, edge, 0)]))


def pavement(art, cx=64, cy=114, rx=60, ry=10):
    return ground(art, cx, cy, rx, ry, '#e2e0dc', '#c8c4be')


# ---------------------------------------------------------------- buildings: one oblique box like the sample house

D = (30, -12)       # the depth direction of the sample house: right and up


def box_pts(x0, x1, ytop, ybot, depth=1.0, d=D):
    """Front rectangle and the side face receding to the right (the house's projection)."""
    dx, dy = d[0] * depth, d[1] * depth
    front = [(x0, ytop), (x1, ytop), (x1, ybot), (x0, ybot)]
    side = [(x1, ytop), (x1 + dx, ytop + dy), (x1 + dx, ybot + dy), (x1, ybot)]
    top = [(x0, ytop), (x0 + dx, ytop + dy), (x1 + dx, ytop + dy), (x1, ytop)]
    return front, side, top


def side_at(x1, u, y, depth=1.0, d=D):
    """A point on the side face: u from 0 (front edge) to 1 (back edge), y on the front edge."""
    return x1 + d[0] * depth * u, y + d[1] * depth * u


def side_quad(x1, u0, u1, y0, y1, depth=1.0, d=D):
    return [side_at(x1, u0, y0, depth, d), side_at(x1, u1, y0, depth, d), side_at(x1, u1, y1, depth, d),
            side_at(x1, u0, y1, depth, d)]


def block(art, x0, x1, ytop, ybot, base, depth=1.0, top=None, d=D, top_fill=None):
    """A building block: the lit front, the shaded side, the light top (when seen)."""
    f, s, t = box_pts(x0, x1, ytop, ybot, depth, d)
    out = [path(poly_d(f), face_fill(art, base)), path(poly_d(s), face_fill(art, base, dark=True))]
    if top is not False:
        out.append(path(poly_d(t), top_fill or art.lin([(0, lighter(base, .45)), (1, lighter(base, .2))], 0, 0, 1, 1)))
    return out


def window(art, x, y, w, h, frame='#ffffff', r=1.2, fill=None, sill=True, glint_=True):
    """A front window: frame, glass with the sky, a soft reflection streak."""
    out = []
    fw = max(1.2, min(w, h) * .14)
    if frame:
        out.append(rect(x - fw, y - fw, w + 2 * fw, h + 2 * fw, r + fw * .6, frame))
    out.append(rect(x, y, w, h, r, fill or pane_glass(art)))
    if glint_ and w > 3:
        out.append(path(poly_d(clip([(x, y + h * .55), (x + w * .5, y), (x + w * .72, y), (x, y + h * .85)],
                                    [(x, y), (x + w, y), (x + w, y + h), (x, y + h)])), WHITE, .35))
    return out


def side_window(art, x1, u0, u1, y0, y1, depth=1.0, d=D, frame=None, fill=None):
    q = side_quad(x1, u0, u1, y0, y1, depth, d)
    out = []
    if frame:
        g = 1.3
        qq = side_quad(x1, u0 - g / (d[0] * depth), u1 + g / (d[0] * depth), y0 - g, y1 + g, depth, d)
        out.append(path(poly_d(qq), frame))
    out.append(path(poly_d(q), fill or art.lin([(0, '#a8d4f0'), (1, '#3e72a8')], 0, 0, 1, 1)))
    return out


def soft_shade(art, pts, op=.22, color='#3a2a1a'):
    return path(poly_d(pts), color, op)


# ---------------------------------------------------------------- the cloud: ONE soft solid (not a pile of balls)

def union_pts(circles, caps=(), centre=None, n=120):
    """The outline of a union of circles (x, y, r) and capsules ((x0, y0), (x1, y1), r), sampled by rays from a centre
    (the union must be star-shaped around it): ONE closed outline."""
    if centre is None:
        centre = (sum(c[0] for c in circles) / len(circles), sum(c[1] for c in circles) / len(circles))
    cx, cy = centre

    def dist_out(ux, uy):
        best = 0
        for x, y, r in circles:
            # farthest t with |c + t u - (x, y)| <= r
            px, py = x - cx, y - cy
            b = px * ux + py * uy
            disc = b * b - (px * px + py * py - r * r)
            if disc >= 0:
                best = max(best, b + math.sqrt(disc))
        for (x0, y0), (x1, y1), r in caps:
            lo, hi = 0, 200
            for _ in range(30):
                mid = (lo + hi) / 2
                qx, qy = cx + ux * mid, cy + uy * mid
                dx, dy = x1 - x0, y1 - y0
                t = max(0, min(1, ((qx - x0) * dx + (qy - y0) * dy) / (dx * dx + dy * dy or 1)))
                if math.hypot(qx - x0 - dx * t, qy - y0 - dy * t) <= r:
                    lo = mid
                else:
                    hi = mid
            # only accept if the ray actually starts inside the capsule region along the way
            best = max(best, lo if lo < 199 else 0)
        return best
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n
        ux, uy = math.cos(a), math.sin(a)
        d = dist_out(ux, uy)
        out.append((cx + ux * d, cy + uy * d))
    return out


def cloud_shape(cx, cy, w, h, bumps=None, per=6):
    """A cumulus: round puffs (x, y, r relative to the width, centred on cx, cy) over a rounded base, as ONE outline."""
    if bumps is None:
        bumps = [(-.3, .1, .2), (-.1, -.12, .26), (.17, -.16, .26), (.36, .08, .18)]
    circles = [(cx + bx * w, cy + by * h, br * w) for bx, by, br in bumps]
    rb = h * .3
    x0 = min(c[0] - c[2] for c in circles) + rb
    x1 = max(c[0] + c[2] for c in circles) - rb
    yb = cy + h * .5 - rb
    return union_pts(circles, [((x0, yb), (x1, yb), rb)], centre=(cx, cy + h * .15))


def cloud_puffs(cx, cy, w, h, bumps=None):
    if bumps is None:
        bumps = [(-.3, .1, .2), (-.1, -.12, .26), (.17, -.16, .26), (.36, .08, .18)]
    return [(cx + bx * w, cy + by * h, br * w) for bx, by, br in bumps]


def offset_pts(pts, e):
    """A closed outline pushed outward by e (inward for e < 0), each point along its averaged normal."""
    n = len(pts)
    sgn = 1 if area(pts) > 0 else -1
    out = []
    for k in range(n):
        ax, ay = pts[k - 1]
        bx, by = pts[(k + 1) % n]
        dx, dy = bx - ax, by - ay
        L = math.hypot(dx, dy) or 1
        nx, ny = dy / L * sgn, -dx / L * sgn
        out.append((pts[k][0] + nx * e, pts[k][1] + ny * e))
    return out


@marked('cloud')
def cloud(art, pts, tint='#c4d2e6', base='#f7fafd', dark=False, puffs=()):
    """A cloud as ONE soft solid lit from the top left: a crisp cool rim round its silhouette so it reads on white, a
    cool blue-grey underside, a soft light on the upper left of each puff (no smudges at the joins), the glass coat."""
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    y0, y1 = min(ys), max(ys)
    if dark:
        fill = art.lin([(0, '#d2d8e2'), (.45, '#a4aec0'), (1, '#6a768c')], 0, y0, 0, y1, user=True)
        lightc, rim = '#eef2f8', '#56627a'
    else:
        fill = art.lin([(0, '#ffffff'), (.38, base), (.7, mix(base, tint, .45)), (1, deeper(tint, .06))], 0, y0, 0, y1, user=True)
        lightc, rim = '#ffffff', deeper(tint, .12)
    out = [path(poly_d([(x + .6, y + 1.6) for x, y in offset_pts(pts, 1.1)]), rim, .3 if not dark else .35),
           path(poly_d(offset_pts(pts, 1.0)), art.lin([(0, mix(rim, '#ffffff', .35)), (1, rim)], 0, y0, 0, y1, user=True)),
           path(poly_d(pts), fill)]
    for i, (x, y, r) in enumerate(puffs):
        out.append(circle(x - r * .25, y - r * .28, r * .62, art.fade(lightc, .7 if not dark else .4)))
    out.append(glass(art, pts, '#ffffff', hl=.3, edge=.2 if not dark else .15, dots=0, rim=.3))
    return out


@marked('sun')
def sun_disc(art, cx, cy, r, rays=True, glow_=True, ray_len=1.6, n=12):
    """The sample sun (☀️) at any size and place."""
    out = []
    if glow_:
        out.append(glow(art, cx, cy, r * 1.75, '#ffb020', .35))
    if rays:
        k0 = len(out)
        for i in range(n):
            a = i * 360 / n - 90
            long = r * (ray_len if i % 2 == 0 else ray_len * .88)
            r0 = r * .94
            p0, p1, p2 = polar(cx, cy, r0, a - 9 * 12 / n), polar(cx, cy, long, a), polar(cx, cy, r0, a + 9 * 12 / n)
            out.append(path(smooth_d([p0, p1, p2], k=.25), art.lin([(0, '#ff9a1a'), (1, '#ffd23a')],
                                                                    *polar(cx, cy, r0, a), *p1, user=True)))
        out[k0:] = mark('rays', out[k0:], cx=cx, cy=cy)
    m = dict(hi='#fffbe0', light='#ffe866', base='#ffc928', shade='#ff9f1a', deep='#f07a12', bounce='#ffa630')
    out += [circle(cx, cy, r, art.ball(m, .4, .35, .72)),
            glass(art, circle_pts(cx, cy, r), '#fff07a', element=lambda f: circle(cx, cy, r, f))]
    return out


@marked('drop')
def drop(art, cx, cy, s, m=None, rot=0):
    """A rain drop / water drop: round at the bottom, pointed at the top, glassy blue."""
    pts = [(0, -1.25), (.45, -.35), (.62, .2), (.5, .62), (0, .86), (-.5, .62), (-.62, .2), (-.45, -.35)]
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    P = [(cx + (x * c - y * sn) * s, cy + (x * sn + y * c) * s) for x, y in pts]
    sp = smooth_pts(P, 6)
    sp = [sp[0]] + sp[1:]
    m = m or dict(hi='#f0fbff', light='#9fe0ff', base='#4ab4f0', shade='#1f86d8', deep='#1660b0', bounce='#3a9ae6')
    out = [path(smooth_d(P, k=.95), art.ball(m, .38, .55, .7))]
    out.append(glass(art, sp, '#bfeaff', hl=.6, edge=.4, dots=1.2, hl_shift=(0, s * .3)))
    return out


def stars_bg(cx_list, op=.95):
    return [path(poly_d([polar(x, y, s if i % 2 == 0 else s * .3, i * 45 - 90) for i in range(8)]), '#fff6c8', op)
            for x, y, s in cx_list]


@marked('sparkle')
def sparkle(x, y, s, op=.95, color=WHITE):
    return path(poly_d([polar(x, y, s if i % 2 == 0 else s * .22, i * 45 - 90) for i in range(8)]), color, op)


def tile(art, top, bottom, r=22, x0=4, x1=124, y0=4, y1=124):
    """A rounded square scene tile (cityscapes, sunsets...): a vertical sky gradient and a soft glass coat."""
    stops = [(i / (len(top) - 1), c) for i, c in enumerate(top)] if isinstance(top, (list, tuple)) else [(0, top), (1, bottom)]
    pts = rounded_pts([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], r)
    return pts, path(poly_d(pts), art.lin(stops, 0, y0, 0, y1, user=True))


def tile_coat(art, pts):
    return glass(art, pts, '#ffffff', hl=.35, edge=.15, dots=0, rim=.5)


# ---------------------------------------------------------------- vehicle bodies (side views face right)

def arch_outline(top, yb, wheels, ar, per=10):
    """A vehicle side: `top` runs from the rear bottom over the roof to the front bottom; the bottom edge goes back
    with a round arch over every wheel x (radius ar, centred on the bottom line + a little)."""
    out = list(top)
    for wx in sorted(wheels, reverse=True):
        out.append((wx + ar, yb))
        for k in range(1, per):
            a = -180 * k / per
            out.append((wx + ar * math.cos(math.radians(a)), yb + 2 + (ar + 2) * math.sin(math.radians(a))))
        out.append((wx - ar, yb))
    return out


def body(art, outline, fill, tint, hl=.45, hl_shift=(0, -6), dots=1):
    return [path(poly_d(outline), fill), glass(art, outline, tint, hl=hl, dots=dots, hl_shift=hl_shift)]


def win_band(art, pts, y0, y1, k=.5):
    """A side window (any outline) with the sky reflected, plus the faint streak of light across it."""
    out = [path(poly_d(pts), sky_glass(art, y0, y1))]
    xs = [p[0] for p in pts]
    xa, xb = min(xs), max(xs)
    w = xb - xa
    streak = clip([(xa + w * .25, y0 - 2), (xa + w * .25 + 8, y0 - 2), (xa + w * .25 - 6 + 8, y1 + 2), (xa + w * .25 - 14 + 8, y1 + 2)],
                  pts) if is_convex(pts) else []
    if len(streak) > 2:
        out.append(path(poly_d(streak), WHITE, .28))
    return out


def is_convex(pts):
    s = 0
    n = len(pts)
    for i in range(n):
        a, b, c = pts[i - 1], pts[i], pts[(i + 1) % n]
        z = (b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0])
        if abs(z) < 1e-9:
            continue
        if s == 0:
            s = 1 if z > 0 else -1
        elif (z > 0) != (s > 0):
            return False
    return True


def rrect_pts(x, y, w, h, r, per=4):
    return rounded_pts([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], r, per)


def mist(art, ex, ey, rx, ry, color, op, clip_pts=None, mid=.55):
    """A soft puff of mist: an ellipse of colour that thins out to nothing at its edge (no hard outline anywhere).
    With clip_pts (a convex outline, e.g. the scene tile) the ellipse is cut to it and the fade stays in place."""
    fill = art.rad([(0, color, op), (mid, color, op * .75), (1, color, 0)], 0, 0, 1, user=True,
                   transform=f'translate({num(ex)} {num(ey)}) scale({num(rx)} {num(ry)})')
    pts = ellipse_pts(ex, ey, rx, ry, 28)
    if clip_pts:
        pts = clip(pts, clip_pts)
        if len(pts) < 3:
            return ''
    return path(poly_d(pts), fill)


def solid_d(*polys):
    """Several outlines joined into ONE path that fills as one solid (nonzero rule): every outline is turned to run
    the same way round, so where they overlap they add up instead of cancelling into holes."""
    d = ''
    for pts in polys:
        pts = list(pts)
        if area(pts) < 0:
            pts = pts[::-1]
        d += poly_d(pts)
    return d


GRASS = dict(top=('#a8e46e', '#74c64a', '#4ea838'), side=('#7a5a34', '#4e3418'), shade='#1e3a10', tuft='#2e7a22')
STONE_GROUND = dict(top=('#ebe8e2', '#d4d0c8', '#b8b2a6'), side=('#a8a196', '#7a7468'), shade='#3a3020')
DRY = dict(top=('#d4cc84', '#aea85a', '#8a8640'), side=('#7a6440', '#4e3c20'), shade='#2a2a10', tuft='#5a5a20')


def _oblique_ellipse(cx, cy, a, b, d=D):
    """The ellipse with half-axes a (along the front wall) and b (along D, in units of D), as seen in the oblique
    view: returns (rx, ry, rotation in degrees) of the same ellipse drawn rotated."""
    dx, dy = d
    # A = [[a, dx*b], [0, dy*b]]; the ellipse is A applied to the unit circle: its axes come from A A^T
    p, q, r_ = a * a + (dx * b) ** 2, dx * b * dy * b, (dy * b) ** 2
    tr, det = p + r_, p * r_ - q * q
    l1 = tr / 2 + math.sqrt(max(0, tr * tr / 4 - det))
    l2 = tr / 2 - math.sqrt(max(0, tr * tr / 4 - det))
    ang = math.degrees(.5 * math.atan2(2 * q, p - r_))
    return math.sqrt(l1), math.sqrt(max(l2, 0)), ang


def slab(art, x0, x1, yb, depth=1.0, kind=GRASS, m=None, t=None, r=None, walk=None, shadow=True, d=D, more=(),
         side=14.0, ends=.9):
    """The soft ground halo the building stands on: a flat ellipse of grass (or paving) centred on the building's
    whole footprint (x0..x1 along the front wall at height yb, `depth` along D) and seen in the same oblique view, a
    little wider than the footprint (side units at the ends of the front wall, `ends` D in front and behind), so it
    peeks out on every side; its gradient fades softly at the edge. Over it a soft contact shadow of the building
    toward the back right. (m, t, r, walk are left from the earlier slab and ignored.)"""
    dx, dy = d
    cx, cy = (x0 + x1) / 2 + dx * depth / 2, yb + dy * depth / 2
    a, b = (x1 - x0) / 2 + side, depth / 2 + ends
    b = min(b, (126.5 - cy) / abs(dy))
    while True:                                   # keep it inside the tile
        rx, ry, ang = _oblique_ellipse(cx, cy, a, b, d)
        xext = math.sqrt(a * a + (dx * b) ** 2)
        if (cx - xext >= 1.5 and cx + xext <= 126.5) or a < 10:
            break
        a -= 1
        b = max(depth / 2, b - .02)
    c0, c1, c2 = kind['top']
    out = [ellipse(cx, cy, rx, ry, art.rad([(0, c0), (.68, c1), (.86, c2, .8), (1, c2, 0)]), rot=ang)]
    if shadow:
        sc = kind['shade']
        for a0, a1, ay, adep in ([(x0, x1, yb, depth)] if shadow is True else []) + list(more):
            scx, scy = (a0 + a1) / 2 + dx * adep * .5, ay + dy * adep * .5
            srx, sry, sang = _oblique_ellipse(scx, scy, (a1 - a0) / 2 + 2, adep / 2 + .08, d)
            srx = min(srx, 126 - (scx + 7), scx + 7 - 2)
            out.append(ellipse(scx + 7, scy + 1.5, srx, sry, art.rad([(0, sc, .3), (.65, sc, .16), (1, sc, 0)]), rot=sang))
    return out


def fit_x(parts, x0, x1, base, lo=2.0, hi=126.0):
    """A long subject drawn from x0 to x1 scaled down evenly to run from lo to hi, its base line (wheels on the rail,
    the waterline) kept at `base`: so the whole of it sits inside the tile."""
    s = (hi - lo) / (x1 - x0)
    k = lambda v: round(v, 2)
    return [group(parts, f'translate({k(lo - s * x0)} {k(base * (1 - s))}) scale({k(s)})')]


def scale_about(parts, s, cx, cy):
    """Parts scaled by s around (cx, cy), as one group."""
    k = lambda v: round(v, 2)
    return [group(parts, f'translate({k(cx * (1 - s))} {k(cy * (1 - s))}) scale({k(s)})')]


def facet_stone(art, cx, cy, r, seed=0, m=None, n=7, squash=.82, shadow=True):
    """An angular stone: an irregular polygon cut into flat facets fanned from a point near its lit top left, each
    facet shaded by which way it faces (light from the top left), with a soft contact shadow."""
    m = m or dict(hi='#e2ddd2', light='#bab2a4', base='#948a7a', shade='#6e665a', deep='#4a443a')
    rnd = [((seed * 37 + k * 53) % 17) / 17 for k in range(2 * n)]
    pts = []
    for k in range(n):
        a = math.radians(360 * k / n + rnd[k] * 30 + seed * 11)
        rr = r * (.82 + .3 * rnd[n + k])
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a) * squash))
    c = (cx - r * .22, cy - r * .2 * squash)
    out = []
    if shadow:
        out.append(ellipse(cx + r * .15, cy + r * squash * .95, r * 1.05, r * .26, art.fade('#2a1e10', .3)))
    out.append(path(poly_d(pts), m['deep']))
    tones = [m['hi'], m['light'], m['base'], m['shade'], m['deep']]
    for k in range(n):
        a, b = pts[k], pts[(k + 1) % n]
        mx, my = (a[0] + b[0]) / 2 - c[0], (a[1] + b[1]) / 2 - c[1]
        L = math.hypot(mx, my) or 1
        lit = (-mx * .6 - my * .8) / L            # facing the light (top left) -> 1
        t = (1 - lit) / 2                          # 0 lit .. 1 dark
        col = mix(tones[min(3, int(t * 4))], tones[min(4, int(t * 4) + 1)], t * 4 % 1)
        out.append(path(poly_d([c, a, b]), col))
    out.append(path(poly_d([c, pts[n - 2], pts[n - 1], pts[0]]), WHITE, .0))
    return out
