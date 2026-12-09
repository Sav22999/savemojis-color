"""SavEmojis Color 3D (style B) — flags: the ONE waving-cloth engine, built from the approved 🇮🇹 of the sample.

A flag design is drawn flat, in local coordinates (the flat set's 108 x 76 field, or any w x h), as plain SVG
elements. `Cloth` turns those elements into polygons (paths, arcs, curves, rects, circles, ellipses, <g> transforms:
everything the flat set writes), subdivides every edge that runs across the cloth, and maps each point onto the
waving cloth of 🇮🇹: the top edge follows the wave, the hoist stays straight, the fly is a little shorter
(perspective). The design itself stays exact; only its edges bend with the cloth.

Over the design comes the same shading as 🇮🇹: soft light and dark bands following the folds (one gradient across the
cloth, light where the cloth faces the top left, shade where it turns away), a soft light from the top fading to a
faint shade at the bottom, and the very weak glass of cloth (no bubble, no specular dot).
"""

import math
import re

from kit3d import WHITE, glass, path, mark

# ---------------------------------------------------------------- numbers


def f1(v):
    s = f'{v:.1f}'
    if s.endswith('.0'):
        s = s[:-2]
    return '0' if s == '-0' else s


def _n(v):
    """A number in tenths written as short as possible ("-.5", "3", "12.4")."""
    s = f1(v / 10)
    if s.startswith('0.'):
        s = s[1:]
    elif s.startswith('-0.'):
        s = '-' + s[2:]
    return s


def _join(vals):
    """Numbers of one command, separated only where needed ("3-.5.4" style)."""
    out = ''
    for v in vals:
        s = _n(v)
        if out and not s.startswith('-') and not (s.startswith('.') and '.' in out.split(' ')[-1].split('-')[-1]):
            out += ' '
        out += s
    return out


def d_of(rings):
    """Path data of one or more closed rings: one decimal, relative moves, repeated points dropped."""
    out = ''
    for pts in rings:
        clean = []
        for x, y in pts:
            q = (round(x * 10), round(y * 10))
            if not clean or clean[-1] != q:
                clean.append(q)
        while len(clean) > 1 and clean[0] == clean[-1]:
            clean.pop()
        if len(clean) < 3:
            continue
        s = 'M' + _join(clean[0])
        px, py = clean[0]
        for x, y in clean[1:]:
            dx, dy = x - px, y - py
            if dy == 0:
                s += 'h' + _join([dx])
            elif dx == 0:
                s += 'v' + _join([dy])
            else:
                s += 'l' + _join([dx, dy])
            px, py = x, y
        out += s + 'Z'
    return out


# ---------------------------------------------------------------- affine transforms

def mat_mul(a, b):
    """a * b for (a, b, c, d, e, f) matrices (SVG order)."""
    a0, b0, c0, d0, e0, f0 = a
    a1, b1, c1, d1, e1, f1_ = b
    return (a0 * a1 + c0 * b1, b0 * a1 + d0 * b1, a0 * c1 + c0 * d1, b0 * c1 + d0 * d1,
            a0 * e1 + c0 * f1_ + e0, b0 * e1 + d0 * f1_ + f0)


ID = (1, 0, 0, 1, 0, 0)


def parse_transform(t):
    m = ID
    for name, args in re.findall(r'(\w+)\s*\(([^)]*)\)', t or ''):
        v = [float(x) for x in re.findall(r'-?(?:\d+\.?\d*|\.\d+)(?:e-?\d+)?', args)]
        if name == 'translate':
            k = (1, 0, 0, 1, v[0], v[1] if len(v) > 1 else 0)
        elif name == 'scale':
            k = (v[0], 0, 0, v[1] if len(v) > 1 else v[0], 0, 0)
        elif name == 'rotate':
            a = math.radians(v[0])
            c, s = math.cos(a), math.sin(a)
            k = (c, s, -s, c, 0, 0)
            if len(v) == 3:
                k = mat_mul(mat_mul((1, 0, 0, 1, v[1], v[2]), k), (1, 0, 0, 1, -v[1], -v[2]))
        elif name == 'matrix':
            k = tuple(v)
        else:
            raise ValueError(f'transform {name}')
        m = mat_mul(m, k)
    return m


def apply(m, p):
    return m[0] * p[0] + m[2] * p[1] + m[4], m[1] * p[0] + m[3] * p[1] + m[5]


# ---------------------------------------------------------------- SVG elements -> polygons

def _ellipse(cx, cy, rx, ry, n=None):
    n = n or max(16, min(72, int(max(rx, ry) * 3)))
    return [(cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n)) for i in range(n)]


def _rrect(x, y, w, h, rx, ry=None):
    ry = rx if ry is None else ry
    rx, ry = min(rx, w / 2), min(ry, h / 2)
    if rx <= .05 or ry <= .05:
        return [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    n = max(3, min(10, int(max(rx, ry) * 1.2)))
    out = []
    for cx, cy, a0 in ((x + w - rx, y + ry, -90), (x + w - rx, y + h - ry, 0), (x + rx, y + h - ry, 90), (x + rx, y + ry, 180)):
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            out.append((cx + rx * math.cos(a), cy + ry * math.sin(a)))
    return out


def _arc(p0, rx, ry, phi, large, sweep, p1):
    """Points of an SVG elliptical arc (endpoint parameterisation), without p0."""
    if rx == 0 or ry == 0:
        return [p1]
    rx, ry = abs(rx), abs(ry)
    c, s = math.cos(math.radians(phi)), math.sin(math.radians(phi))
    dx, dy = (p0[0] - p1[0]) / 2, (p0[1] - p1[1]) / 2
    x1, y1 = c * dx + s * dy, -s * dx + c * dy
    lam = x1 * x1 / (rx * rx) + y1 * y1 / (ry * ry)
    if lam > 1:
        rx, ry = rx * math.sqrt(lam), ry * math.sqrt(lam)
    num = rx * rx * ry * ry - rx * rx * y1 * y1 - ry * ry * x1 * x1
    den = rx * rx * y1 * y1 + ry * ry * x1 * x1
    k = math.sqrt(max(0, num / den)) if den else 0
    if large == sweep:
        k = -k
    cxp, cyp = k * rx * y1 / ry, -k * ry * x1 / rx
    cx = c * cxp - s * cyp + (p0[0] + p1[0]) / 2
    cy = s * cxp + c * cyp + (p0[1] + p1[1]) / 2

    def ang(ux, uy, vx, vy):
        a = math.atan2(ux * vy - uy * vx, ux * vx + uy * vy)
        return a
    t1 = ang(1, 0, (x1 - cxp) / rx, (y1 - cyp) / ry)
    dt = ang((x1 - cxp) / rx, (y1 - cyp) / ry, (-x1 - cxp) / rx, (-y1 - cyp) / ry)
    if not sweep and dt > 0:
        dt -= 2 * math.pi
    elif sweep and dt < 0:
        dt += 2 * math.pi
    n = max(4, int(abs(dt) / (2 * math.pi) * max(16, min(72, max(rx, ry) * 3))))
    out = []
    for i in range(1, n + 1):
        t = t1 + dt * i / n
        ex, ey = rx * math.cos(t), ry * math.sin(t)
        out.append((cx + c * ex - s * ey, cy + s * ex + c * ey))
    out[-1] = p1
    return out


def _cubic(p0, c1, c2, p1):
    L = math.dist(p0, c1) + math.dist(c1, c2) + math.dist(c2, p1)
    n = max(3, min(24, int(L / 1.5)))
    out = []
    for i in range(1, n + 1):
        t = i / n
        u = 1 - t
        out.append((u ** 3 * p0[0] + 3 * u * u * t * c1[0] + 3 * u * t * t * c2[0] + t ** 3 * p1[0],
                    u ** 3 * p0[1] + 3 * u * u * t * c1[1] + 3 * u * t * t * c2[1] + t ** 3 * p1[1]))
    return out


TOK = re.compile(r'[MmLlHhVvCcSsQqTtAaZz]|-?(?:\d+\.?\d*|\.\d+)(?:e-?\d+)?')


def parse_d(d):
    """Rings (lists of points) of a path's data."""
    toks = TOK.findall(d)
    rings, cur = [], []
    i, cmd = 0, None
    pos = start = (0.0, 0.0)
    last_c = None

    def nums(k):
        nonlocal i
        v = [float(t) for t in toks[i:i + k]]
        i += k
        return v
    while i < len(toks):
        t = toks[i]
        if t.isalpha():
            cmd = t
            i += 1
            if cmd in 'Zz':
                if cur:
                    rings.append(cur)
                cur = []
                pos = start
                continue
        rel = cmd.islower()
        C = cmd.upper()
        ox, oy = (pos if rel else (0, 0))
        if C == 'M':
            x, y = nums(2)
            if cur:
                rings.append(cur)
            pos = start = (ox + x, oy + y)
            cur = [pos]
            cmd = 'l' if rel else 'L'
        elif C == 'L':
            x, y = nums(2)
            pos = (ox + x, oy + y)
            cur.append(pos)
        elif C == 'H':
            (x,) = nums(1)
            pos = ((pos[0] if rel else 0) + x, pos[1])
            cur.append(pos)
        elif C == 'V':
            (y,) = nums(1)
            pos = (pos[0], (pos[1] if rel else 0) + y)
            cur.append(pos)
        elif C == 'C':
            v = nums(6)
            c1, c2, p1 = (ox + v[0], oy + v[1]), (ox + v[2], oy + v[3]), (ox + v[4], oy + v[5])
            cur += _cubic(pos, c1, c2, p1)
            last_c, pos = c2, p1
        elif C == 'S':
            v = nums(4)
            c1 = (2 * pos[0] - last_c[0], 2 * pos[1] - last_c[1]) if last_c else pos
            c2, p1 = (ox + v[0], oy + v[1]), (ox + v[2], oy + v[3])
            cur += _cubic(pos, c1, c2, p1)
            last_c, pos = c2, p1
        elif C == 'Q':
            v = nums(4)
            q, p1 = (ox + v[0], oy + v[1]), (ox + v[2], oy + v[3])
            c1 = (pos[0] + 2 / 3 * (q[0] - pos[0]), pos[1] + 2 / 3 * (q[1] - pos[1]))
            c2 = (p1[0] + 2 / 3 * (q[0] - p1[0]), p1[1] + 2 / 3 * (q[1] - p1[1]))
            cur += _cubic(pos, c1, c2, p1)
            pos = p1
        elif C == 'A':
            v = nums(7)
            p1 = (ox + v[5], oy + v[6])
            cur += _arc(pos, v[0], v[1], v[2], int(v[3]), int(v[4]), p1)
            pos = p1
        else:
            raise ValueError(f'path command {cmd}')
        if C != 'C' and C != 'S':
            last_c = None
    if cur:
        rings.append(cur)
    return [r for r in rings if len(r) > 2]


ATTR = re.compile(r'([\w-]+)="([^"]*)"')


def shapes(elements, m=ID, op=1.0):
    """[(rings, fill, opacity, evenodd)] of a list of SVG element strings (nested <g> allowed)."""
    out = []
    src = ''.join(elements) if isinstance(elements, (list, tuple)) else elements
    pos = 0
    stack = [(m, op)]
    for tag in re.finditer(r'<(/?)(\w+)([^>]*?)(/?)>', src):
        close, name, body, selfclose = tag.groups()
        if close:
            if name == 'g':
                stack.pop()
            continue
        a = dict(ATTR.findall(body))
        mm, oo = stack[-1]
        if 'transform' in a:
            mm = mat_mul(mm, parse_transform(a['transform']))
        oo = oo * float(a.get('fill-opacity', a.get('opacity', 1)))
        if name == 'g':
            if not selfclose:
                stack.append((mm, oo))
            continue
        g = lambda k, dflt=0.0: float(a.get(k, dflt))  # noqa: E731
        if name == 'rect':
            rx = a.get('rx', a.get('ry', '0'))
            rings = [_rrect(g('x'), g('y'), g('width'), g('height'), float(rx), float(a.get('ry', rx)))]
        elif name == 'circle':
            rings = [_ellipse(g('cx'), g('cy'), g('r'), g('r'))]
        elif name == 'ellipse':
            rings = [_ellipse(g('cx'), g('cy'), g('rx'), g('ry'))]
        elif name == 'path':
            rings = parse_d(a['d'])
        elif name == 'polygon':
            v = [float(x) for x in re.findall(r'-?(?:\d+\.?\d*|\.\d+)', a['points'])]
            rings = [list(zip(v[::2], v[1::2]))]
        elif name in ('defs', 'stop', 'linearGradient', 'radialGradient'):
            continue
        else:
            raise ValueError(f'element {name}')
        rings = [[apply(mm, p) for p in r] for r in rings]
        fill = a.get('fill', '#000000')
        out.append((rings, fill, oo, a.get('fill-rule') == 'evenodd'))
    return out


# ---------------------------------------------------------------- polygon clipping (Sutherland-Hodgman, convex clipper)

def clip_convex(subject, clipper):
    s = sum(clipper[i - 1][0] * clipper[i][1] - clipper[i][0] * clipper[i - 1][1] for i in range(len(clipper)))
    sign = 1 if s > 0 else -1
    out = list(subject)
    for i in range(len(clipper)):
        a, b = clipper[i - 1], clipper[i]
        if not out:
            break
        inp, out = out, []

        def ins(p):
            return sign * ((b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])) >= -1e-9

        def cut(p, q):
            dx, dy = q[0] - p[0], q[1] - p[1]
            ex, ey = b[0] - a[0], b[1] - a[1]
            den = dx * ey - dy * ex
            if abs(den) < 1e-12:
                return q
            t = ((a[0] - p[0]) * ey - (a[1] - p[1]) * ex) / den
            return p[0] + dx * t, p[1] + dy * t
        for j in range(len(inp)):
            p, q = inp[j - 1], inp[j]
            if ins(q):
                if not ins(p):
                    out.append(cut(p, q))
                out.append(q)
            elif ins(p):
                out.append(cut(p, q))
    return out


def _area(pts):
    return sum(pts[i - 1][0] * pts[i][1] - pts[i][0] * pts[i - 1][1] for i in range(len(pts))) / 2


def merged(items):
    """Paths of [(fill, opacity, evenodd, rings)]: consecutive one-ring shapes of the same colour become one path
    (their rings turned the same way, so where they overlap they still fill)."""
    groups = []         # [key, rings, mergeable]
    for fill, op, eo, rings in items:
        k = (fill, round(op, 3), eo)
        if len(rings) == 1 and not eo:
            r = rings[0] if _area(rings[0]) >= 0 else rings[0][::-1]
            if groups and groups[-1][0] == k and groups[-1][2]:
                groups[-1][1].append(r)
            else:
                groups.append([k, [r], True])
        else:
            groups.append([k, list(rings), False])
    out = []
    for (fill, op, eo), rings, _ in groups:
        d = d_of(rings)
        if d:
            out.append(path(d, fill, op if op < .999 else None, evenodd=eo))
    return out


# ---------------------------------------------------------------- the cloth

class Cloth:
    """The waving cloth of 🇮🇹. Local design coordinates (0..w, 0..h) map onto the grid at (x0, y0), size W x H.

    amp: the height of the folds (7 for the 108-wide flag of 🇮🇹, scaled with the width); waves: how many half folds;
    taper: how much shorter the fly is than the hoist (perspective), in grid units per unit of width."""

    def __init__(self, x0=10, y0=None, W=108, H=72, w=108, h=76, amp=None, waves=3, phase=.3, rise=3, taper=.04):
        self.x0, self.W, self.H, self.w, self.h = x0, W, H, w, h
        self.amp = 7 * abs(W) / 108 if amp is None else amp
        self.waves, self.phase, self.rise, self.taper = waves, phase, rise * abs(W) / 108, taper
        if y0 is None:      # centre the whole waving cloth vertically on the grid
            top = [self.wave(x0 + W * i / 40) for i in range(41)]
            bot = [self.wave(x0 + W * i / 40) + H - self.taper * abs(W) * i / 40 for i in range(41)]
            y0 = 64 - (min(top) + max(bot)) / 2
        self.y0 = y0

    def wave(self, X):
        u = max(0.0, (X - self.x0) / self.W)
        return self.amp * u ** .7 * math.sin(u * math.pi * self.waves + self.phase) + self.rise * u

    def slope(self, X):
        return self.wave(X + .5) - self.wave(X - .5)

    def map(self, x, y):
        X = self.x0 + x * self.W / self.w
        hh = self.H - abs(X - self.x0) * self.taper
        return X, self.y0 + self.wave(X) + y / self.h * hh

    def ring(self, pts, step=3.2):
        """Warp one ring, subdividing the edges that run across the cloth."""
        out = []
        n = len(pts)
        sx = abs(self.W) / self.w
        for i in range(n):
            (xa, ya), (xb, yb) = pts[i], pts[(i + 1) % n]
            k = max(1, int(math.ceil(abs(xb - xa) * sx / step)))
            for j in range(k):
                t = j / k
                out.append(self.map(xa + (xb - xa) * t, ya + (yb - ya) * t))
        return out

    def outline(self, pts=None):
        """The cloth's silhouette on the grid (the whole field by default)."""
        return self.ring(pts or [(0, 0), (self.w, 0), (self.w, self.h), (0, self.h)])

    def rigid(self, c):
        """The local affine map of the cloth at local point c: (map(c), Jacobian)."""
        e = .5
        cx, cy = self.map(*c)
        ax, ay = self.map(c[0] + e, c[1])
        bx, by = self.map(c[0], c[1] + e)
        return (cx, cy), ((ax - cx) / e, (ay - cy) / e, (bx - cx) / e, (by - cy) / e)

    def design(self, elements, clip=None, rigid=True, rigid_size=64, one_emblem=False, emblem_scale=1.0,
               emblem_region=None):
        """The flat design mapped onto the cloth (each element clipped to the field, or to `clip`, a convex ring).

        What touches the edge of the field (stripes, crosses, triangles, cantons) bends with the cloth point by
        point. An emblem floating on the field (a disc, a star, a crest: overlapping floating shapes are one
        emblem) moves and tilts with the cloth around its centre but keeps its shape, so a disc stays round; big
        emblems (wider than about half the field) bend with the cloth like the stripes."""
        field = clip or [(0, 0), (self.w, 0), (self.w, self.h), (0, self.h)]
        els = []
        for rings, fill, op, eo in shapes(elements):
            rr = []
            for r in rings:
                xs = [p[0] for p in r]
                ys = [p[1] for p in r]
                if clip or min(xs) < -.01 or max(xs) > self.w + .01 or min(ys) < -.01 or max(ys) > self.h + .01:
                    r = clip_convex(r, field)
                if len(r) > 2:
                    rr.append(r)
            if not rr:
                continue
            xs = [p[0] for r in rr for p in r]
            ys = [p[1] for r in rr for p in r]
            box = (min(xs), min(ys), max(xs), max(ys))
            edge = box[0] < .6 or box[1] < .6 or box[2] > self.w - .6 or box[3] > self.h - .6
            els.append([fill, op, eo, rr, box, edge and not clip])
        # floating emblems: union of overlapping boxes
        parent = list(range(len(els)))

        def root(i):
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i
        fl = [i for i, e in enumerate(els) if not e[5]] if rigid else []
        for ii, i in enumerate(fl):
            for j in fl[ii + 1:]:
                a, b = els[i][4], els[j][4]
                if one_emblem or (a[0] - .8 < b[2] and b[0] - .8 < a[2] and a[1] - .8 < b[3] and b[1] - .8 < a[3]):
                    parent[root(j)] = root(i)
        boxes = {}
        for i in fl:
            k = root(i)
            b = els[i][4]
            o = boxes.get(k, b)
            boxes[k] = (min(o[0], b[0]), min(o[1], b[1]), max(o[2], b[2]), max(o[3], b[3]))
        if emblem_scale != 1:
            # the emblem made more evident: each floating emblem grows about its own centre
            def grows(b):
                cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
                r = emblem_region
                return r is None or (r[0] <= cx <= r[2] and r[1] <= cy <= r[3])
            for i in fl:
                b = boxes[root(i)]
                if not grows(b):
                    continue
                cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
                els[i][3] = [[(cx + (x - cx) * emblem_scale, cy + (y - cy) * emblem_scale) for x, y in r] for r in els[i][3]]
            for k, b in list(boxes.items()):
                if not grows(b):
                    continue
                cx, cy, hw, hh = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2, (b[2] - b[0]) / 2, (b[3] - b[1]) / 2
                boxes[k] = (cx - hw * emblem_scale, cy - hh * emblem_scale, cx + hw * emblem_scale, cy + hh * emblem_scale)
        maps = {}
        for k, b in boxes.items():
            size = max(b[2] - b[0], (b[3] - b[1]) * self.w / self.h * .7)
            wgt = max(0.0, min(1.0, (rigid_size - size) / 24))
            maps[k] = (self.rigid(((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)), ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2), wgt)
        items = []
        for i, (fill, op, eo, rr, box, edge) in enumerate(els):
            if not rigid or edge or maps[root(i)][2] == 0:
                warped = [self.ring(r) for r in rr]
            else:
                ((mx, my), (j0, j1, j2, j3)), (cx, cy), wgt = maps[root(i)]

                def m(p):
                    dx, dy = p[0] - cx, p[1] - cy
                    rx, ry = mx + j0 * dx + j2 * dy, my + j1 * dx + j3 * dy
                    if wgt >= 1:
                        return rx, ry
                    wx, wy = self.map(*p)
                    return wx + (rx - wx) * wgt, wy + (ry - wy) * wgt
                warped = []
                for r in rr:
                    pts = []
                    n = len(r)
                    for q in range(n):
                        (xa, ya), (xb, yb) = r[q], r[(q + 1) % n]
                        kk = 1 if wgt >= 1 else max(1, int(math.ceil(abs(xb - xa) / 3.2)))
                        for t in range(kk):
                            pts.append(m((xa + (xb - xa) * t / kk, ya + (yb - ya) * t / kk)))
                    warped.append(pts)
            items.append((fill, op, eo, warped))
        return merged(items)

    # -------------------------------------------------- shading (the same on every flag)

    def shading(self, art, outline=None, strength=1.0, top=1.0):
        """The folds of 🇮🇹 (light where the cloth faces the top left, shade where it turns away), the soft light
        from the top deepening toward the bottom (in 🇮🇹 each stripe darkens downwards: here one overlay does it for
        every colour) and the weak glass of cloth. strength scales the folds (a little less on busy designs)."""
        shape = outline or self.outline()
        d = d_of([shape])
        stops = []
        n = 14
        prev = None
        for k in range(n + 1):
            X = self.x0 + self.W * k / n
            s = self.slope(X)
            v = -s * .9 if s < 0 else s * .7
            col, op = (WHITE, min(.6, v) * strength) if s < 0 else ('#000000', min(.45, v) * strength)
            if prev is not None and prev != col:
                # the sign changes between two samples: meet at zero opacity at the crossing
                s0 = self.slope(self.x0 + self.W * (k - 1) / n)
                t = (k - 1 + s0 / (s0 - s)) / n if s0 != s else k / n
                stops.append((t, prev, 0))
                stops.append((t, col, 0))
            stops.append((k / n, col, op))
            prev = col
        ys = [p[1] for p in shape]
        y0, y1 = min(ys), max(ys)
        out = [path(d, art.lin(stops, self.x0, 0, self.x0 + self.W, 0, user=True)),
               path(d, art.lin([(0, WHITE, .25 * top), (.4, WHITE, 0), (.45, '#000000', 0), (1, '#000000', .24 * top)], 0, y0, 0, y1, user=True))]
        out.append(glass(art, shape, '#ffffff', hl=.12, rim=0, edge=0, dots=0))
        return out

    def flag(self, art, elements, strength=1.0, outline_local=None, rigid_size=64, one_emblem=False, emblem_scale=1.0,
             back=None, emblem_region=None, soft_edge=False):
        """The finished cloth: the design, then the shading. outline_local: a non-rectangular field (Nepal).
        soft_edge: a mostly white cloth gets a soft grey hem fading inward all round, so that it still shows on a
        white page at 20 px (a vignette inside the outline, never a line)."""
        out = self.design(elements, rigid_size=rigid_size, one_emblem=one_emblem, emblem_scale=emblem_scale,
                          emblem_region=emblem_region)
        shape = self.ring(outline_local) if outline_local else None
        if back:
            # a light cloth on a light page: the edge of the cloth seen from behind, a soft grey rim (offset copy)
            col, op, (dx, dy) = back
            out.insert(0, path(d_of([[(x + dx, y + dy) for x, y in (shape or self.outline())]]), col, op))
        out += self.shading(art, shape, strength)
        if soft_edge:
            d = d_of([shape or self.outline()])
            out.append(path(d, art.rad([(0, '#5d6573', 0), (.8, '#5d6573', 0), (.93, '#5d6573', .16),
                                        (1, '#5d6573', .3)], .5, .5, .54)))
        return mark('cloth', out, x0=self.x0, W=self.W, amp=self.amp, waves=self.waves, phase=self.phase)


FLAG = Cloth()          # the cloth of every country flag (that of 🇮🇹)
