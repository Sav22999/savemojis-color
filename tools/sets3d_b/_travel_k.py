"""SavEmojis Color 3D (style B) — the shared kit of the travel set: materials and parts reused across vehicles,
buildings, clocks and the sky (wheels, windows, ground plates, clouds, the compact() size step)."""

import math
import re

from kit3d_b import *  # noqa: F401,F403
from kit3d_b import num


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
        for k in range(spokes):
            a_ = k * 360 / spokes
            out.append(path(smooth_d([polar(x, y, rr * .3, a_ - 104), polar(x, y, rr * .9, a_ - 98),
                                      polar(x, y, rr * .9, a_ - 82), polar(x, y, rr * .3, a_ - 76)], k=.5), '#5a626e', .7))
    out.append(circle(x, y, rr * .28, art.ball(hub_m or CHROME)))
    out.append(glass(art, circle_pts(x, y, r, 32), '#9aa2ae', element=lambda f: circle(x, y, r, f), hl=.3, dots=.6, edge=.3))
    return out


def small_wheel(art, x, y, r, hub='#c9ced6'):
    """A small wheel (bikes' hubs aside): a tyre and a plain hub, for carts, skates, trolleys."""
    return [circle(x, y, r, art.rad([(0, '#5a5f68'), (.7, '#2a2d33'), (1, '#141518')], .4, .35, .65)),
            circle(x, y, r * .45, art.rad([(0, '#ffffff'), (.6, hub), (1, deeper(hub, .3))], .4, .35, .65))]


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


def cloud(art, pts, tint='#c4d2e6', base='#f7fafd', dark=False, puffs=()):
    """A cloud as ONE soft solid lit from the top left: a cool shade towards its base, each puff carved inside it with a
    soft light on its upper left and a soft shade in the valley between two puffs (no outlines), the glass coat."""
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    y0, y1 = min(ys), max(ys)
    if dark:
        fill = art.lin([(0, '#d2d8e2'), (.45, '#a4aec0'), (1, '#6a768c')], 0, y0, 0, y1, user=True)
        tint, lightc, valley = '#7a879c', '#eef2f8', '#4a566c'
    else:
        fill = art.lin([(0, '#ffffff'), (.4, base), (.78, mix(base, tint, .6)), (1, tint)], 0, y0, 0, y1, user=True)
        lightc, valley = '#ffffff', deeper(tint, .1)
    out = [path(poly_d(pts), fill)]
    for i, (x, y, r) in enumerate(puffs):
        out.append(circle(x - r * .25, y - r * .28, r * .7, art.fade(lightc, .75 if not dark else .45)))
    srt = sorted(puffs, key=lambda c: c[0])
    for (xa, ya, ra), (xb, yb, rb) in zip(srt, srt[1:]):
        # the valley where two puffs meet: a soft shade just below the notch
        d = math.hypot(xb - xa, yb - ya) or 1
        t = (d * d + ra * ra - rb * rb) / (2 * d * d)
        mx, my = xa + (xb - xa) * t, ya + (yb - ya) * t
        hgt = math.sqrt(max(0, ra * ra - (t * d) ** 2))
        nx, ny = (yb - ya) / d, -(xb - xa) / d          # pointing up
        if ny > 0:
            nx, ny = -nx, -ny
        vx, vy = mx + nx * hgt, my + ny * hgt
        out.append(ellipse(vx + 1, vy + min(ra, rb) * .32, min(ra, rb) * .32, min(ra, rb) * .5,
                           art.fade(valley, .3 if not dark else .35), rot=(xb - xa) and math.degrees(math.atan2(yb - ya, xb - xa))))
    out.append(glass(art, pts, '#ffffff', hl=.3, edge=.25 if not dark else .15, dots=0, rim=.4))
    return out


def sun_disc(art, cx, cy, r, rays=True, glow_=True, ray_len=1.6, n=12):
    """The sample sun (☀️) at any size and place."""
    out = []
    if glow_:
        out.append(glow(art, cx, cy, r * 1.75, '#ffb020', .35))
    if rays:
        for i in range(n):
            a = i * 360 / n - 90
            long = r * (ray_len if i % 2 == 0 else ray_len * .88)
            r0 = r * .94
            p0, p1, p2 = polar(cx, cy, r0, a - 9 * 12 / n), polar(cx, cy, long, a), polar(cx, cy, r0, a + 9 * 12 / n)
            out.append(path(smooth_d([p0, p1, p2], k=.25), art.lin([(0, '#ff9a1a'), (1, '#ffd23a')],
                                                                    *polar(cx, cy, r0, a), *p1, user=True)))
    m = dict(hi='#fffbe0', light='#ffe866', base='#ffc928', shade='#ff9f1a', deep='#f07a12', bounce='#ffa630')
    out += [circle(cx, cy, r, art.ball(m, .4, .35, .72)),
            glass(art, circle_pts(cx, cy, r), '#fff07a', element=lambda f: circle(cx, cy, r, f))]
    return out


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
STONE_GROUND = dict(top=('#f6f4ef', '#e2ded6', '#c9c3b8'), side=('#a8a196', '#7a7468'), shade='#3a3020')
DRY = dict(top=('#d4cc84', '#aea85a', '#8a8640'), side=('#7a6440', '#4e3c20'), shade='#2a2a10', tuft='#5a5a20')


def slab(art, x0, x1, yb, depth=1.0, kind=GRASS, m=(6, 4, .3, .14), t=4.0, r=5.0, walk=None, shadow=True, d=D, more=()):
    """The ground the building stands ON, in the building's own oblique projection: the top face follows the
    footprint (x0..x1 along the front wall at height yb, `depth` along D) and runs a little beyond it on all sides
    (m = left, right, front, back margins; front/back in units of D), with rounded corners; the top is grass (or
    paving) lit from the top left; under the front and right edges its thickness shows as a darker band; a soft
    shadow of the building falls on it away from the light. walk = (xa, xb): a path from the door to the front edge."""
    ml, mr, mf, mb = m
    dx, dy = d

    def P(u, v):                       # u along the front wall, v along the depth (0 = front wall, 1 = back wall)
        return u + dx * v, yb + dy * v
    corners = [P(x0 - ml, -mf), P(x1 + mr, -mf), P(x1 + mr, depth + mb), P(x0 - ml, depth + mb)]
    top = rounded_pts(corners, r, 4)
    c0, c1, c2 = kind['top']
    out = [path(poly_d([(x, y + t) for x, y in top]), art.lin([(0, kind['side'][0]), (1, kind['side'][1])], 0, yb - 10, 0, yb + 14, user=True))]
    xs, ys = [p[0] for p in top], [p[1] for p in top]
    out.append(path(poly_d(top), art.lin([(0, c0), (.55, c1), (1, c2)], min(xs), min(ys), max(xs), max(ys), user=True)))
    if kind.get('tuft'):               # a slightly darker tone along the front edge and a few tufts: texture
        tc = kind['tuft']
        a, b = P(x0 - ml + 3, -mf + .03), P(x1 + mr - 3, -mf + .03)
        c, e = P(x1 + mr - 3, -mf + .32), P(x0 - ml + 3, -mf + .32)
        out.append(path(poly_d([a, b, c, e]), art.lin([(0, tc, 0), (1, tc, .28)], 0, e[1], 0, a[1], user=True)))
        span_u = x1 + mr - (x0 - ml)
        for i, (fu, fv) in enumerate(((.08, .3), (.27, .55), (.5, .22), (.66, .62), (.86, .35), (.38, .8), (.95, .7))):
            if walk and walk[0] - 4 <= x0 - ml + fu * span_u <= walk[1] + 4:
                continue
            tx, ty = P(x0 - ml + fu * span_u, -mf * fv + .06)
            out.append(path(poly_d([(tx - 2.4, ty), (tx - 1.6, ty - 3.2), (tx - .6, ty - .8), (tx, ty - 4.2), (tx + .7, ty - .8),
                                    (tx + 1.8, ty - 3), (tx + 2.4, ty)]), tc, .45))
    if walk:
        xa, xb = walk
        w = [P(xa, .02), P(xb, .02), P(xb + 1.5, -mf + .05), P(xa - 1.5, -mf + .05)]
        out.append(path(poly_d([(x + .8, y + .8) for x, y in w]), '#6a5a3a', .25))
        out.append(path(poly_d(w), art.lin([(0, '#fffaf0'), (1, '#eadcc0')], 0, yb, 0, yb - dy * mf, user=True)))
    if shadow:
        sc = kind['shade']
        for a0, a1, ay, adep in ([(x0, x1, yb, depth)] if shadow is True else []) + list(more):
            cx, cy = (a0 + a1) / 2 + dx * adep * .5, ay + dy * adep * .5
            out.append(ellipse(cx + 9, cy + 3, (a1 - a0) / 2 + dx * adep * .45 + 6, 7 + 6 * adep,
                               art.rad([(0, sc, .32), (.6, sc, .18), (1, sc, 0)]), rot=math.degrees(math.atan2(dy, dx))))
            out.append(path(poly_d(strip_pts([(a0, ay), (a1, ay), (a1 + dx * adep, ay + dy * adep)], 2.6)), sc, .22))
    rec = getattr(art, '_slabs', None)
    if rec is not None:
        rec.append(dict(x0=x0, x1=x1, yb=yb, depth=depth, kind=kind, m=m, t=t, r=r, walk=walk, shadow=shadow, d=d,
                        more=tuple(more), n=len(out)))
    return out


def roomy(art, out, scale=.85, side=10, front=1.0, back=.3, bottom=125.5, width=126.0, lo=.72):
    """More lawn: the drawing `out` begins with a slab() (recorded on art). The building (everything after the
    slab) is scaled down around the footprint's centre on its base line, the slab is drawn again round the smaller
    footprint with wide margins (side units left and right, front/back along D), and the whole is moved so the plate
    is centred in the tile and its thickness band ends at `bottom`. If the plate would be wider than `width` the
    building is scaled down a little more (never below lo)."""
    rec = art._slabs[0]
    rest = out[rec['n']:]
    x0, x1, yb, dep, (dx, dy) = rec['x0'], rec['x1'], rec['yb'], rec['depth'], rec['d']
    ax = (x0 + x1) / 2 + dx * dep * .5
    span = lambda k: (x1 - x0) * k + 2 * side + dx * (dep * k + front + back)
    s = scale
    if span(s) > width:
        s = max(lo, (width - 2 * side - dx * (front + back)) / (x1 - x0 + dx * dep))
    while span(s) > width and side > 6:
        side -= .5
    while span(s) > width and front > .6:
        front -= .05
    X = lambda u: ax + (u - ax) * s
    nx0, nx1, ndep = X(x0), X(x1), dep * s
    left = nx0 - side - dx * front
    right = nx1 + side + dx * (ndep + back)
    tx = 64 - (left + right) / 2
    ty = bottom - (yb - dy * front + rec['t'])
    walk = rec['walk'] and (X(rec['walk'][0]) + tx, X(rec['walk'][1]) + tx)
    more = [(X(a0) + tx, X(a1) + tx, yb + ty + (ay - yb) * s, ad * s) for a0, a1, ay, ad in rec['more']]
    art._slabs = None
    plate = slab(art, nx0 + tx, nx1 + tx, yb + ty, ndep, rec['kind'], (side, side, front, back), rec['t'], rec['r'],
                 walk, rec['shadow'], rec['d'], more)
    k = lambda v: round(v, 2)
    return plate + [group(rest, f'translate({k(ax * (1 - s) + tx)} {k(yb * (1 - s) + ty)}) scale({k(s)})')]
