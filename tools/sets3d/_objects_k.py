"""SavEmojis Color 3D (style B) — objects: shared materials and helpers (see STYLE3D.md)."""
import re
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
            s = re.sub(r' d="([^"]+)"', lambda m: ' d="' + re.sub(r'-?\d+\.\d+', lambda n: num(round(float(n.group()), 1)), m.group(1)) + '"', s)
        return s
    return ['<defs>' + ''.join(keep) + '</defs>'] + [fix(p) for p in parts[1:]]


# ---------------------------------------------------------------- materials and helpers
import math  # noqa: E402
from kit3d import *  # noqa: F401,F403,E402
from sets3d._things3d import METAL, CHROME  # noqa: E402,F401

STEEL = METAL
DARK = dict(hi='#8a909a', light='#5a606a', base='#3a3f48', shade='#262a31', deep='#14171c', bounce='#30353d')
BLACK = dict(hi='#6e737c', light='#454a53', base='#2a2e35', shade='#1a1d22', deep='#0c0d10', bounce='#24272d')
BRASS = dict(hi='#fff6c8', light='#f6d77a', base='#d9aa3e', shade='#b07e22', deep='#7a5210', bounce='#c08e30')
GOLDM = GOLD
COPPER = dict(hi='#ffd8b8', light='#f2a070', base='#d27a46', shade='#a8552a', deep='#6e3216', bounce='#b8653a')
WOOD = dict(hi='#f2cc98', light='#dca46a', base='#bb7d45', shade='#94582a', deep='#5e3416', bounce='#a2663a')
DWOOD = dict(hi='#d8a87a', light='#a86e40', base='#84502a', shade='#64381a', deep='#3c200c', bounce='#704224')
LEATHER = dict(hi='#e8a878', light='#c27444', base='#9c5228', shade='#783a1a', deep='#4a200c', bounce='#86441e')
PAPER = dict(hi='#ffffff', light='#ffffff', base='#f7f4ee', shade='#e2dccf', deep='#bdb4a2', bounce='#d4ccbc')
WHITEP = dict(hi='#ffffff', light='#ffffff', base='#eef1f5', shade='#cdd3dc', deep='#9aa3b0', bounce='#b8c0cc')
SKY = dict(hi='#e6f6ff', light='#a8dcff', base='#5ab4f0', shade='#2f8ad6', deep='#1a5ea6', bounce='#3a98e0')


def M(base, hi=None):
    m = ramp(base)
    if hi:
        m['hi'] = hi
    return m


def lg(art, stops, p0, p1):
    """A linear gradient in user space from p0 to p1 (stops: (offset, colour[, opacity]))."""
    return art.lin(stops, p0[0], p0[1], p1[0], p1[1], user=True)


def rg(art, stops, cx, cy, r):
    return art.rad(stops, cx, cy, r, user=True)


def lit(art, m, p0, p1, k=0):
    """A flat face lit from p0 (light) to p1 (shade), with a soft ramp."""
    m = soft(m)
    return lg(art, [(0, m['light']), (.55, m['base']), (1, m['shade'])], p0, p1)


def bez_pts(pts, k=1.0, per=6):
    """The very curve smooth_d(pts, k=k) draws, sampled as a polyline: a coat or rim laid over a smooth_d outline
    must follow it exactly, or it shows as a ghost edge beside it (smooth_pts ignores k)."""
    n = len(pts)
    out = []
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6 * k, p1[1] + (p2[1] - p0[1]) / 6 * k)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6 * k, p2[1] - (p3[1] - p1[1]) / 6 * k)
        for j in range(per):
            t = j / per
            u = 1 - t
            out.append(tuple(u * u * u * p1[q] + 3 * u * u * t * c1[q] + 3 * u * t * t * c2[q] + t * t * t * p2[q] for q in (0, 1)))
    return out


def solid(art, pts, m, tint=None, hl=.5, dots=0, lc=(.38, .3), r=.8, edge=.5, k=1.0, rim=.8, hl_shift=(0, 0),
          hl_size=1.0, rich=False):
    """ONE continuous outline (hand-placed anchors, Catmull-Rom) shaded as one volume with the glass coat."""
    sp = bez_pts(pts, k)
    return [path(smooth_d(pts, k=k), art.ball(m, lc[0], lc[1], r)),
            glass(art, sp, tint or lighter(m['light'], .3), hl=hl, dots=dots, edge=edge, rim=rim, hl_shift=hl_shift,
                  hl_size=hl_size)]


def poly_solid(art, pts, m, tint=None, hl=.5, dots=0, lc=(.38, .3), r=.8, edge=.5, hl_shift=(0, 0)):
    """The same for an already sampled outline."""
    return [path(poly_d(pts), art.ball(m, lc[0], lc[1], r)),
            glass(art, pts, tint or lighter(m['light'], .3), hl=hl, dots=dots, edge=edge, hl_shift=hl_shift)]


def blob(art, cx, cy, rx, ry, color, op=.3, rot=0, mid=None):
    """A soft elliptic patch of shade or light fading to nothing at its edge."""
    return ellipse(cx, cy, rx, ry, art.fade(color, op, mid), rot=rot)


def fold(art, pts, w, color='#000000', op=.25):
    """A soft fold / crease along a curve (fabric, leather): tapered, soft both sides."""
    return crease(art, pts, w, color, op)


def light_line(art, pts, w, op=.5):
    return crease(art, pts, w, WHITE, op, soft=False)


def extrude_pts(pts, d):
    """The outline of a flat shape `pts` pushed back by d (its thickness seen at the bottom right): the Minkowski
    sum with the segment [0, d] (exact for convex shapes, good for gently concave ones)."""
    n = len(pts)
    if area(pts) < 0:
        pts = pts[::-1]
    out = []
    dx, dy = d

    def back(i):              # the outward normal of edge i → i+1 faces the direction d
        (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % n]
        nx, ny = (y1 - y0), -(x1 - x0)           # outward for counter-clockwise in y-down? test both below
        return nx * dx + ny * dy
    s = 1 if sum(back(i) for i in range(n)) == 0 else 1
    # orientation: area > 0 in y-down coordinates means clockwise on screen; outward normal is (dy, -dx) of the edge
    flags = [back(i) > 0 for i in range(n)]
    for i in range(n):
        prev, cur = flags[i - 1], flags[i]
        p = pts[i]
        if prev and cur:
            out.append((p[0] + dx, p[1] + dy))
        elif not prev and not cur:
            out.append(p)
        elif prev and not cur:
            out.append((p[0] + dx, p[1] + dy))
            out.append(p)
        else:
            out.append(p)
            out.append((p[0] + dx, p[1] + dy))
    return out


def slab(art, pts, d, m, face=None, side=None, coat=True, hl=.4, dots=0, edge=.35, smooth=False):
    """A flat object with thickness (card, book board, coin, phone): its side seen at the bottom right, its face lit
    from the top left. pts is a sampled outline."""
    ext = extrude_pts(pts, d)
    xs, ys = [p[0] for p in ext], [p[1] for p in ext]
    sm = soft(m)
    out = [path(poly_d(ext), side or lg(art, [(0, sm['shade']), (1, sm['deep'])], (min(xs), min(ys)), (max(xs), max(ys))))]
    fx, fy = [p[0] for p in pts], [p[1] for p in pts]
    out.append(path(poly_d(pts), face or lg(art, [(0, sm['light']), (.6, sm['base']), (1, sm['shade'])],
                                             (min(fx), min(fy)), (max(fx), max(fy)))))
    if coat:
        out.append(glass(art, pts, lighter(m['light'], .3), hl=hl, dots=dots, edge=edge))
    return out


def rrect_pts(x, y, w, h, r, per=5):
    return rounded_pts([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], r, per)


def quad_pts(a, b, c, d_, r=0, per=4):
    return rounded_pts([a, b, c, d_], r, per) if r else [a, b, c, d_]


def cylinder(art, cx, y0, y1, rx, ry, m, top=None, top_fill=None, coat=True, hl=.45, dots=0, bottom=True):
    """An upright cylinder (cans, cups, bottles' bodies): the side with a tube gradient, the top ellipse lighter."""
    side = [(cx - rx, y0)] + ellipse_pts(cx, y1, rx, ry, 24, a0=180, a1=0) + [(cx + rx, y0)]
    if not bottom:
        side = [(cx - rx, y0), (cx - rx, y1), (cx + rx, y1), (cx + rx, y0)]
    out = [path(poly_d(side), art.tube(m, cx - rx, 0, cx + rx, 0, user=True))]
    if coat:
        out.append(glass(art, side + ellipse_pts(cx, y0, rx, ry, 16, a0=360, a1=180)[1:-1], lighter(m['light'], .3),
                         hl=hl, dots=dots, edge=.3))
    if top is not False:
        sm = soft(m)
        out.append(ellipse(cx, y0, rx, ry, top_fill or lg(art, [(0, sm['hi']), (1, sm['base'])], (cx - rx, y0 - ry), (cx + rx, y0 + ry))))
    return out


def rod(art, p0, p1, w0, m, w1=None, caps=True):
    """A straight rigid rod (handle, shaft, pen body): round ends, a cylinder gradient across it."""
    w1 = w0 if w1 is None else w1
    return path(capsule_d(p0, p1, w0 / 2, w1 / 2), side_gradient(art, m, p0, p1, max(w0, w1) / 2))


def bar(art, p0, p1, w, m, w1=None):
    """A straight rod with flat (square) ends."""
    w1 = w if w1 is None else w1
    pts = strip_pts([p0, p1], w, w1)
    return path(poly_d(pts), side_gradient(art, m, p0, p1, max(w, w1) / 2))


def shadow(art, cx, cy, rx, ry, op=.25, color='#3a2a1a'):
    return contact_shadow(art, cx, cy, rx, ry, op, color)


def tf(pts, dx=0, dy=0, s=1.0, rot=0, c=(64, 64)):
    """Move / scale / turn a list of points about c."""
    a = math.radians(rot)
    co, si = math.cos(a), math.sin(a)
    out = []
    for x, y in pts:
        x, y = (x - c[0]) * s, (y - c[1]) * s
        out.append((c[0] + x * co - y * si + dx, c[1] + x * si + y * co + dy))
    return out


@marked('sparkle')
def sparkle(x, y, s, op=.95, color=WHITE):
    return path(poly_d([polar(x, y, s if i % 2 == 0 else s * .22, i * 45 - 90) for i in range(8)]), color, op)


def fitted(fn, transform):
    """The drawing of fn, moved/scaled as a whole by transform so it stays inside the tile."""
    def draw(art):
        return [group(fn(art), transform)]
    draw.__name__ = fn.__name__
    return draw


def slash(art, op=1.0):
    """The red 'no' bar of 🔇 🔕 (a diagonal from the top left to the bottom right, a soft shadow under it)."""
    p0, p1 = (18, 18), (110, 110)
    return [path(capsule_d((p0[0] + 2, p0[1] + 4), (p1[0] + 2, p1[1] + 4), 9), '#3a0a0a', .25),
            path(capsule_d(p0, p1, 11.5), '#ffffff', .9),
            path(capsule_d(p0, p1, 9), side_gradient(art, ramp('#e8303a'), p0, p1, 9))]


def _offset(curve, d):
    """The curve moved sideways by d towards the light (top left) at each point (negative d: away from it).
    The shift follows how much each side faces the light, so where the tube turns through the diagonal the line
    glides smoothly across it instead of jumping from one edge to the other (which showed as a kink)."""
    out = []
    n = len(curve)
    for i, (x, y) in enumerate(curve):
        a, b = curve[max(i - 1, 0)], curve[min(i + 1, n - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        k = -(nx + ny) / math.sqrt(2)           # 1 where this side faces the light, -1 where it faces away
        k = max(-1.0, min(1.0, k * 1.6))
        out.append((x + nx * d * k, y + ny * d * k))
    return out


def pipe(art, pts, w, m, w1=None, smooth=True, hi=.5, lo=.4, per=6):
    """A bent tube of any shape (brass tubing, cables, rims, handles): ONE strip in the base tone, a soft light
    along its lit side and a shade along the other, so it reads round wherever it turns."""
    w1 = w if w1 is None else w1
    curve = smooth_pts(pts, per, closed=False) if smooth and len(pts) > 2 else pts
    sm = soft(m)
    xs, ys = [p[0] for p in curve], [p[1] for p in curve]
    out = [path(poly_d(strip_pts(curve, w, w1)), lg(art, [(0, sm['light']), (1, sm['shade'])], (min(xs), min(ys)), (max(xs), max(ys))))]
    if lo:
        out.append(path(poly_d(strip_pts(_offset(curve, -w * .28), w * .38, w1 * .38)), sm['deep'], lo))
    if hi:
        out.append(path(poly_d(strip_pts(_offset(curve, w * .2), w * .26, w1 * .26)), WHITE, hi))
    return out


def ring_pipe(art, cx, cy, rx, ry, w, m, a0=0, a1=360, n=40, hi=.5, lo=.4):
    """A pipe bent round an ellipse (rims, coils, hoops)."""
    pts = ellipse_pts(cx, cy, rx, ry, n, a0=a0, a1=a1)
    if (a1 - a0) % 360 == 0:
        pts = pts + [pts[0], pts[1]]
    return pipe(art, pts, w, m, smooth=False, hi=hi, lo=lo)


def ring_d(cx, cy, ro, ri, ry_k=1.0):
    """A ring (outer clockwise, inner counter-clockwise: the nonzero fill leaves the hole)."""
    ro_y, ri_y = ro * ry_k, ri * ry_k
    return (f'M{num(cx + ro)} {num(cy)}A{num(ro)} {num(ro_y)} 0 1 1 {num(cx - ro)} {num(cy)}'
            f'A{num(ro)} {num(ro_y)} 0 1 1 {num(cx + ro)} {num(cy)}Z'
            f'M{num(cx + ri)} {num(cy)}A{num(ri)} {num(ri_y)} 0 1 0 {num(cx - ri)} {num(cy)}'
            f'A{num(ri)} {num(ri_y)} 0 1 0 {num(cx + ri)} {num(cy)}Z')
