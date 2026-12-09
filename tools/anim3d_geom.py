"""SavEmojis Color Animated 2.0 — geometry for tools/animate3d.py: the bounding boxes of the elements of an SVG file
(paths with every command, absolute or relative, arcs included; circles, ellipses, rects, polygons; nested transforms)
and 2 × 3 affine matrices, also for the CSS transforms of the animations (to check that nothing leaves the tile)."""

import math
import re

# ---------------------------------------------------------------- matrices: (a, b, c, d, e, f) as in SVG

ID = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)


def mul(m, n):
    """m · n (n is applied first)."""
    a, b, c, d, e, f = m
    A, B, C, D, E, F = n
    return (a * A + c * B, b * A + d * B, a * C + c * D, b * C + d * D, a * E + c * F + e, b * E + d * F + f)


def apply(m, p):
    a, b, c, d, e, f = m
    return a * p[0] + c * p[1] + e, b * p[0] + d * p[1] + f


def translate(x, y=0.0):
    return (1.0, 0.0, 0.0, 1.0, x, y)


def scale(x, y=None):
    return (x, 0.0, 0.0, x if y is None else y, 0.0, 0.0)


def rotate(deg, cx=0.0, cy=0.0):
    a = math.radians(deg)
    r = (math.cos(a), math.sin(a), -math.sin(a), math.cos(a), 0.0, 0.0)
    if cx or cy:
        return mul(translate(cx, cy), mul(r, translate(-cx, -cy)))
    return r


def skew_x(deg):
    return (1.0, 0.0, math.tan(math.radians(deg)), 1.0, 0.0, 0.0)


def skew_y(deg):
    return (1.0, math.tan(math.radians(deg)), 0.0, 1.0, 0.0, 0.0)


NUM = r'[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?'
_FN = re.compile(r'([A-Za-z]+)\s*\(([^)]*)\)')


def _vals(s):
    return [float(v) for v in re.findall(NUM, s)]


def svg_transform(t):
    """The matrix of an SVG transform attribute."""
    m = ID
    for name, args in _FN.findall(t or ''):
        v = _vals(args)
        if name == 'matrix':
            n = tuple(v[:6])
        elif name == 'translate':
            n = translate(v[0], v[1] if len(v) > 1 else 0.0)
        elif name == 'scale':
            n = scale(v[0], v[1] if len(v) > 1 else None)
        elif name == 'rotate':
            n = rotate(v[0], *(v[1:3] if len(v) >= 3 else ()))
        elif name == 'skewX':
            n = skew_x(v[0])
        elif name == 'skewY':
            n = skew_y(v[0])
        else:
            continue
        m = mul(m, n)
    return m


def _len(v, unit):
    """A CSS length or angle in user units / degrees."""
    if unit in ('rad',):
        return math.degrees(v)
    if unit == 'turn':
        return v * 360
    return v


_CSSARG = re.compile(r'(' + NUM + r')\s*(px|deg|rad|turn|%)?')


def css_parse(t):
    """A CSS transform list -> [(function, [numbers])] (angles in degrees, lengths in px = user units)."""
    out = []
    if not t or t.strip() == 'none':
        return out
    for name, args in _FN.findall(t):
        out.append((name, [_len(float(v), u) for v, u in _CSSARG.findall(args)]))
    return out


def css_matrix(fns):
    m = ID
    for name, v in fns:
        if name == 'translate':
            n = translate(v[0], v[1] if len(v) > 1 else 0.0)
        elif name == 'translateX':
            n = translate(v[0], 0.0)
        elif name == 'translateY':
            n = translate(0.0, v[0])
        elif name == 'scale':
            n = scale(v[0], v[1] if len(v) > 1 else None)
        elif name == 'scaleX':
            n = scale(v[0], 1.0)
        elif name == 'scaleY':
            n = scale(1.0, v[0])
        elif name == 'rotate':
            n = rotate(v[0])
        elif name == 'skewX':
            n = skew_x(v[0])
        elif name == 'skewY':
            n = skew_y(v[0])
        elif name == 'skew':
            n = mul(skew_x(v[0]), skew_y(v[1] if len(v) > 1 else 0.0))
        elif name == 'matrix':
            n = tuple(v[:6])
        else:
            continue
        m = mul(m, n)
    return m


def css_lerp(fa, fb, t):
    """Interpolate two CSS transform lists the way the browser does when their functions match (else matrices)."""
    if [n for n, _ in fa] == [n for n, _ in fb] and all(len(a) == len(b) for (_, a), (_, b) in zip(fa, fb)):
        return css_matrix([(n, [x + (y - x) * t for x, y in zip(a, b)]) for (n, a), (_, b) in zip(fa, fb)])
    ma, mb = css_matrix(fa), css_matrix(fb)
    return tuple(x + (y - x) * t for x, y in zip(ma, mb))


# ---------------------------------------------------------------- path points

def _arc_points(p0, rx, ry, phi, large, sweep, p1, n=12):
    if rx == 0 or ry == 0 or p0 == p1:
        return [p1]
    rx, ry = abs(rx), abs(ry)
    ph = math.radians(phi)
    cp, sp = math.cos(ph), math.sin(ph)
    dx, dy = (p0[0] - p1[0]) / 2, (p0[1] - p1[1]) / 2
    x1, y1 = cp * dx + sp * dy, -sp * dx + cp * dy
    lam = x1 * x1 / (rx * rx) + y1 * y1 / (ry * ry)
    if lam > 1:
        k = math.sqrt(lam)
        rx, ry = rx * k, ry * k
    num_ = rx * rx * ry * ry - rx * rx * y1 * y1 - ry * ry * x1 * x1
    den = rx * rx * y1 * y1 + ry * ry * x1 * x1
    co = math.sqrt(max(0.0, num_ / den)) if den else 0.0
    if large == sweep:
        co = -co
    cx1, cy1 = co * rx * y1 / ry, -co * ry * x1 / rx
    cx = cp * cx1 - sp * cy1 + (p0[0] + p1[0]) / 2
    cy = sp * cx1 + cp * cy1 + (p0[1] + p1[1]) / 2

    def ang(ux, uy, vx, vy):
        a = math.atan2(ux * vy - uy * vx, ux * vx + uy * vy)
        return a

    t1 = ang(1, 0, (x1 - cx1) / rx, (y1 - cy1) / ry)
    dt = ang((x1 - cx1) / rx, (y1 - cy1) / ry, (-x1 - cx1) / rx, (-y1 - cy1) / ry)
    if not sweep and dt > 0:
        dt -= 2 * math.pi
    elif sweep and dt < 0:
        dt += 2 * math.pi
    out = []
    for i in range(1, n + 1):
        a = t1 + dt * i / n
        x, y = rx * math.cos(a), ry * math.sin(a)
        out.append((cp * x - sp * y + cx, sp * x + cp * y + cy))
    return out


_PARAMS = {'M': 2, 'L': 2, 'H': 1, 'V': 1, 'C': 6, 'S': 4, 'Q': 4, 'T': 2, 'A': 7, 'Z': 0}
_NUMRE = re.compile(NUM)


def path_points(d):
    """Every on-curve and control point of a path (arcs sampled): their box contains the path."""
    pts = []
    i, n = 0, len(d)
    cmd = None
    cur = start = (0.0, 0.0)

    def skip():
        nonlocal i
        while i < n and d[i] in ' ,\t\n\r':
            i += 1

    def number():
        nonlocal i
        skip()
        m = _NUMRE.match(d, i)
        if not m:
            raise ValueError(d[i:i + 10])
        i = m.end()
        return float(m.group())

    def flag():
        nonlocal i
        skip()
        c = d[i]
        i += 1
        return c == '1'

    while True:
        skip()
        if i >= n:
            break
        if d[i].isalpha():
            cmd = d[i]
            i += 1
            if cmd in 'Zz':
                cur = start
                continue
        elif cmd is None:
            break
        up = cmd.upper()
        rel = cmd.islower()
        ox, oy = cur if rel else (0.0, 0.0)
        if up == 'A':
            rx, ry, phi = number(), number(), number()
            la, sw = flag(), flag()
            x, y = number() + ox, number() + oy
            pts += _arc_points(cur, rx, ry, phi, la, sw, (x, y))
            cur = (x, y)
            continue
        if up == 'H':
            x = number() + (cur[0] if rel else 0)
            cur = (x, cur[1])
            pts.append(cur)
            continue
        if up == 'V':
            y = number() + (cur[1] if rel else 0)
            cur = (cur[0], y)
            pts.append(cur)
            continue
        k = _PARAMS.get(up)
        if k is None:
            break
        try:
            v = [number() for _ in range(k)]
        except ValueError:        # a command short of numbers (browsers draw up to it): skip to the next letter
            while i < n and not d[i].isalpha():
                i += 1
            continue
        ps = [(v[j] + ox, v[j + 1] + oy) for j in range(0, k, 2)]
        pts += ps
        cur = ps[-1]
        if up == 'M':
            start = cur
            cmd = 'l' if rel else 'L'
    return pts


def element_points(tag, a):
    """Points whose box contains the element (in its own coordinates, before its transform attribute)."""
    f = lambda k, dflt=0.0: float(a.get(k, dflt))  # noqa: E731
    if tag == 'circle':
        cx, cy, r = f('cx'), f('cy'), f('r')
        return [(cx + r * math.cos(t * math.pi / 8), cy + r * math.sin(t * math.pi / 8)) for t in range(16)]
    if tag == 'ellipse':
        cx, cy, rx, ry = f('cx'), f('cy'), f('rx'), f('ry')
        # enough points on the outline that a rotation keeps the box tight
        return [(cx + rx * math.cos(t * math.pi / 8), cy + ry * math.sin(t * math.pi / 8)) for t in range(16)]
    if tag == 'rect':
        x, y, w, h = f('x'), f('y'), f('width'), f('height')
        return [(x, y), (x + w, y), (x, y + h), (x + w, y + h)]
    if tag == 'polygon':
        v = _vals(a.get('points', ''))
        return list(zip(v[0::2], v[1::2]))
    if tag == 'path':
        return path_points(a.get('d', ''))
    return []


def box_of(points):
    if not points:
        return None
    xs, ys = [p[0] for p in points], [p[1] for p in points]
    return min(xs), min(ys), max(xs), max(ys)


def union(boxes):
    boxes = [b for b in boxes if b]
    if not boxes:
        return None
    return min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes)


def corners(b):
    return [(b[0], b[1]), (b[2], b[1]), (b[0], b[3]), (b[2], b[3])]
