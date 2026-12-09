#!/usr/bin/env python3
"""
SavEmojis Color 3D — the shared kit (see ../STYLE3D.md): a light glass,
gentle volume and few, bold details (the first, richer kit is archive/3d-a/tools/kit3d.py).

Every drawing is built with an `Art` object: it hands out gradient fills (`art.lin()`, `art.rad()` and the material
helpers `art.ball()`, `art.tube()`, ...) with ids unique to the file, and `art.done(parts)` puts the <defs> in front of
the elements. Only circle, ellipse, rect, path, polygon, g, defs, linearGradient and radialGradient are written, filled
with a hex colour or url(#id): the drawings become COLRv1 and OpenType-SVG without changes.

The light: one key light from the top left (highlights at about 35 % / 30 % of a shape), the deepest shade at the
bottom right edge with a thin warmer bounce light on the very edge, a soft contact shadow under things that stand.
"""

import math
import re

# ---------------------------------------------------------------- numbers and colours

def num(v):
    s = f'{v:.2f}'.rstrip('0').rstrip('.')
    return '0' if s == '-0' else s


def rgb(c):
    c = c.lstrip('#')
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def hexc(r, g, b):
    return '#' + ''.join(f'{max(0, min(255, round(v))):02x}' for v in (r, g, b))


def mix(a, b, t):
    """a → b by t (0..1)."""
    ra, rb = rgb(a), rgb(b)
    return hexc(*(x + (y - x) * t for x, y in zip(ra, rb)))


def lighter(c, t):
    return mix(c, '#ffffff', t)


def deeper(c, t):
    """Darker and a little more saturated (a shade, not a grey)."""
    r, g, b = rgb(c)
    m = max(r, g, b)
    sat = tuple(v - (m - v) * .25 for v in (r, g, b))      # push away from grey
    return mix(hexc(*sat), '#000000', t)


# ---------------------------------------------------------------- palette

WHITE = '#ffffff'
FACE = dict(hi='#fff4a8', light='#ffe066', base='#ffc93c', shade='#f7a224', deep='#e9861a', bounce='#f4a33a')
FACE_RIM = '#d9761a'          # the lip/eyelid edges cut into the face
INK = '#3b2210'               # brows, closed eyes
MOUTH_IN = ('#7a2414', '#3d0c06')
TONGUE = ('#ff9aa4', '#f2647a', '#c93a52')
TEETH = ('#ffffff', '#e9e2da')
IRIS = ('#8a5a33', '#5a3519', '#2e1a0b')
TEAR = ('#e8f8ff', '#8fd4ff', '#3aa3ec', '#1f78c8')
BLUSH = '#ff6d6d'
RED = dict(hi='#ff9a9a', light='#ff5a63', base='#ee2b3e', shade='#c01a30', deep='#8e0f22', bounce='#d8344a')
GOLD = dict(hi='#fff7c2', light='#ffe25a', base='#ffc21a', shade='#f09a0c', deep='#c86e06', bounce='#f2a83a')
SKIN = dict(hi='#fff3b0', light='#ffe06a', base='#ffca3e', shade='#f5a52a', deep='#e2861c', bounce='#f2a644')


def soft(m, k=.45):
    """Version B: the same material with less contrast (light and shade pulled towards the base colour)."""
    b = m['base']
    return dict(hi=mix(m['hi'], b, k), light=mix(m['light'], b, k * .8), base=b, shade=mix(m['shade'], b, k * .7),
                deep=mix(m['deep'], b, k * .6), bounce=mix(m['bounce'], b, k * .5))


def ramp(base):
    """A five-tone material ramp from one colour."""
    return dict(hi=lighter(base, .55), light=lighter(base, .25), base=base, shade=deeper(base, .18),
                deep=deeper(base, .38), bounce=deeper(base, .12))


# ---------------------------------------------------------------- the drawing object

class Art:
    def __init__(self, name):
        self.key = 'g' + name.replace('-', '_')
        self.defs = []
        self.n = 0

    def _id(self):
        self.n += 1
        return f'{self.key}_{self.n}'

    @staticmethod
    def _stops(stops):
        out = ''
        for s in stops:
            off, col = s[0], s[1]
            op = f' stop-opacity="{num(s[2])}"' if len(s) > 2 and s[2] != 1 else ''
            out += f'<stop offset="{num(off)}" stop-color="{col}"{op}/>'
        return out

    def lin(self, stops, x1=0, y1=0, x2=0, y2=1, user=False, transform=None):
        gid = self._id()
        u = ' gradientUnits="userSpaceOnUse"' if user else ''
        t = f' gradientTransform="{transform}"' if transform else ''
        self.defs.append(f'<linearGradient id="{gid}" x1="{num(x1)}" y1="{num(y1)}" x2="{num(x2)}" y2="{num(y2)}"{u}{t}>'
                         f'{self._stops(stops)}</linearGradient>')
        return f'url(#{gid})'

    def rad(self, stops, cx=.5, cy=.5, r=.5, fx=None, fy=None, user=False, transform=None):
        gid = self._id()
        u = ' gradientUnits="userSpaceOnUse"' if user else ''
        t = f' gradientTransform="{transform}"' if transform else ''
        f = ''
        if fx is not None:
            f += f' fx="{num(fx)}"'
        if fy is not None:
            f += f' fy="{num(fy)}"'
        self.defs.append(f'<radialGradient id="{gid}" cx="{num(cx)}" cy="{num(cy)}" r="{num(r)}"{f}{u}{t}>'
                         f'{self._stops(stops)}</radialGradient>')
        return f'url(#{gid})'

    # -------------------------------------------------- materials (all objectBoundingBox unless said otherwise)

    def ball(self, m, cx=.38, cy=.32, r=.72, gloss=0.0, rich=False):
        """A round body lit from the top left: highlight → base → shade → deep, a thin bounce on the far edge.
        m is a ramp() dict. Works for any blob (circle, ellipse, organic path).
        rich=True: version A's full-contrast ramp (used for the hands, see STYLE3D.md)."""
        if rich:
            stops = [(0, m['hi']), (.22, m['light']), (.5, m['base']), (.8, m['shade']), (.95, m['deep']), (1, m['bounce'])]
            return self.rad(stops, cx, cy, r)
        m = soft(m)
        stops = [(0, m['hi']), (.25, m['light']), (.55, m['base']), (.85, m['shade']), (.97, m['deep']), (1, m['bounce'])]
        return self.rad(stops, cx, cy, r)

    def tube(self, m, x1=0, y1=0, x2=1, y2=0, user=False):
        """A cylinder across the given direction (from the lit side to the dark side)."""
        m = soft(m)
        stops = [(0, m['light']), (.22, m['hi']), (.48, m['base']), (.84, m['shade']), (.96, m['deep']), (1, m['bounce'])]
        return self.lin(stops, x1, y1, x2, y2, user)

    def face_lit(self, m, angle=0, soft=False):
        """A flat face: light at the top left, a little darker at the bottom right (angle rotates the direction)."""
        a = math.radians(45 + angle)
        dx, dy = math.cos(a) * .5, math.sin(a) * .5
        if soft:
            stops = [(0, m['light']), (1, m['base'])]
        else:
            stops = [(0, m['light']), (.55, m['base']), (1, m['shade'])]
        return self.lin(stops, .5 - dx, .5 - dy, .5 + dx, .5 + dy)

    def fade(self, color, op=1.0, mid=None):
        """A radial patch of colour fading to transparent at its edge (blush, glow, occlusion, shadows)."""
        stops = [(0, color, op)]
        if mid is not None:
            stops.append((mid, color, op * .6))
        stops.append((1, color, 0))
        return self.rad(stops)

    def done(self, parts):
        flat = []

        def walk(p):
            if p is None or p == '':
                return
            if isinstance(p, (list, tuple)):
                for q in p:
                    walk(q)
            else:
                flat.append(p)
        walk(parts)
        if self.defs:
            flat.insert(0, '<defs>' + ''.join(self.defs) + '</defs>')
        return flat


# ---------------------------------------------------------------- elements

def _a(fill, op=None, transform=None):
    out = f' fill="{fill}"'
    if op is not None and op != 1:
        out += f' fill-opacity="{num(op)}"'
    if transform:
        out += f' transform="{transform}"'
    return out


def circle(cx, cy, r, fill, op=None):
    return f'<circle cx="{num(cx)}" cy="{num(cy)}" r="{num(r)}"{_a(fill, op)}/>'


def ellipse(cx, cy, rx, ry, fill, op=None, rot=0):
    t = f'rotate({num(rot)} {num(cx)} {num(cy)})' if rot else None
    return f'<ellipse cx="{num(cx)}" cy="{num(cy)}" rx="{num(rx)}" ry="{num(ry)}"{_a(fill, op, t)}/>'


def rect(x, y, w, h, rx, fill, op=None, rot=None):
    t = f'rotate({num(rot[0])} {num(rot[1])} {num(rot[2])})' if rot else None
    r = f' rx="{num(rx)}"' if rx else ''
    return f'<rect x="{num(x)}" y="{num(y)}" width="{num(w)}" height="{num(h)}"{r}{_a(fill, op, t)}/>'


def path(d, fill, op=None, transform=None, evenodd=False):
    fr = ' fill-rule="evenodd"' if evenodd else ''
    return f'<path d="{d}"{fr}{_a(fill, op, transform)}/>'


def flatten(parts):
    out = []
    for p in parts:
        if isinstance(p, (list, tuple)):
            out += flatten(p)
        elif p:
            out.append(p)
    return out


def group(parts, transform):
    body = ''.join(flatten(parts))
    return f'<g transform="{transform}">{body}</g>'


# ---------------------------------------------------------------- animation markers (tools/animate3d.py)
#
# mark(name, parts) names a meaningful part of a drawing (eye, mouth, tear, heart, wheel, cloth, ...) for the animated
# set. With MARK off (always, for svg3d/) it returns `parts` itself, untouched: the still drawings stay byte-identical.
# With MARK on (only tools/animate3d.py sets it) every element of `parts` gets class="name" (an outer mark is put in
# front of the inner ones: class="head eye") and optional data-* values; nothing else changes, the list keeps its
# shape and length, so code that slices or post-processes the parts works the same. animate3d checks that a marked
# file without its class/data attributes is exactly the still file.

MARK = False
_MARK_N = 0
_TAG0 = re.compile(r'^(\s*<[A-Za-z]+)([^>]*?)(/?>)')
_CLS = re.compile(r' class="([^"]*)"')
_N = re.compile(r' data-n="[^"]*"')


def _mark_el(s, name, data):
    m = _TAG0.match(s) if isinstance(s, str) else None
    if not m or s.lstrip().startswith('<defs'):
        return s
    attrs = m.group(2)
    c = _CLS.search(attrs)
    if c is None:
        attrs += f' class="{name}"'
    elif name not in c.group(1).split():
        attrs = attrs[:c.start()] + f' class="{name} {c.group(1)}"' + attrs[c.end():]
    elif c.group(1).split()[-1] == name:
        # the same part marked again by an outer helper (an eye and its lid): one instance, the outer call's
        attrs = _N.sub(f' data-n="{data["n"]}"', attrs)
    for k, v in data.items():
        if f' data-{k}="' not in attrs:
            attrs += f' data-{k}="{v}"'
    return m.group(1) + attrs + m.group(3) + s[m.end():]


def _mark_all(p, name, data):
    if isinstance(p, list):
        return [_mark_all(q, name, data) for q in p]
    if isinstance(p, tuple):
        return tuple(_mark_all(q, name, data) for q in p)
    return _mark_el(p, name, data)


def mark(name, parts, **data):
    """parts unchanged (MARK off), or every element of parts marked as the part `name` (see above)."""
    if not MARK:
        return parts
    global _MARK_N
    _MARK_N += 1
    data = {k: (num(v) if isinstance(v, (int, float)) else v) for k, v in data.items()}
    data['n'] = _MARK_N                     # this one call (two eyes are two instances of "eye")
    return _mark_all(parts, name, data)


def marked(name, at=None, **data):
    """The decorator form of mark(): everything the drawing helper returns is the part `name` (at: a function of the
    helper's arguments -> more data, such as the point a leaf grows from)."""
    def wrap(fn):
        def inner(*a, **kw):
            if not MARK:
                return fn(*a, **kw)
            return mark(name, fn(*a, **kw), **data, **(at(*a, **kw) if at else {}))
        inner.__name__, inner.__doc__, inner.__wrapped__ = fn.__name__, fn.__doc__, fn
        return inner
    return wrap


# ---------------------------------------------------------------- geometry

def polar(cx, cy, r, a):
    a = math.radians(a)
    return cx + r * math.cos(a), cy + r * math.sin(a)


def poly_d(pts, closed=True):
    d = 'M' + 'L'.join(f'{num(x)} {num(y)}' for x, y in pts)
    return d + ('Z' if closed else '')


def smooth_d(pts, closed=True, k=1.0):
    """A smooth curve through the points (Catmull-Rom as cubic Béziers). k < 1 tightens it."""
    n = len(pts)
    at = (lambda i: pts[i % n]) if closed else (lambda i: pts[max(0, min(n - 1, i))])
    d = f'M{num(pts[0][0])} {num(pts[0][1])}'
    for i in range(n if closed else n - 1):
        p0, p1, p2, p3 = at(i - 1), at(i), at(i + 1), at(i + 2)
        c1 = (p1[0] + (p2[0] - p0[0]) / 6 * k, p1[1] + (p2[1] - p0[1]) / 6 * k)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6 * k, p2[1] - (p3[1] - p1[1]) / 6 * k)
        d += f'C{num(c1[0])} {num(c1[1])} {num(c2[0])} {num(c2[1])} {num(p2[0])} {num(p2[1])}'
    return d + ('Z' if closed else '')


def smooth_pts(pts, per=8, closed=True):
    """The Catmull-Rom curve through pts sampled as a polyline (for clipping)."""
    n = len(pts)
    at = (lambda i: pts[i % n]) if closed else (lambda i: pts[max(0, min(n - 1, i))])
    out = []
    for i in range(n if closed else n - 1):
        p0, p1, p2, p3 = at(i - 1), at(i), at(i + 1), at(i + 2)
        for j in range(per):
            t = j / per
            t2, t3 = t * t, t * t * t
            out.append(tuple(.5 * (2 * p1[k] + (-p0[k] + p2[k]) * t + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t2
                                   + (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * t3) for k in (0, 1)))
    if not closed:
        out.append(pts[-1])
    return out


def ellipse_pts(cx, cy, rx, ry, n=48, rot=0, a0=0, a1=360):
    out = []
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    full = (a1 - a0) % 360 == 0
    steps = n if full else n + 1
    for i in range(steps):
        a = math.radians(a0 + (a1 - a0) * i / n)
        x, y = rx * math.cos(a), ry * math.sin(a)
        out.append((cx + x * c - y * s, cy + x * s + y * c))
    return out


def area(pts):
    return sum(pts[i - 1][0] * pts[i][1] - pts[i][0] * pts[i - 1][1] for i in range(len(pts))) / 2


def clip(subject, clipper):
    """Sutherland–Hodgman: the part of polygon `subject` inside the CONVEX polygon `clipper`."""
    if area(clipper) < 0:
        clipper = clipper[::-1]
    out = list(subject)
    for i in range(len(clipper)):
        a, b = clipper[i - 1], clipper[i]
        inp, out = out, []
        if not inp:
            break

        def inside(p):
            return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]) >= 0

        def cross(p, q):
            x1, y1, x2, y2 = p[0], p[1], q[0], q[1]
            x3, y3, x4, y4 = a[0], a[1], b[0], b[1]
            den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
            t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
            return x1 + t * (x2 - x1), y1 + t * (y2 - y1)
        s = inp[-1]
        for e in inp:
            if inside(e):
                if not inside(s):
                    out.append(cross(s, e))
                out.append(e)
            elif inside(s):
                out.append(cross(s, e))
            s = e
    return out


def clip_half(subject, a, b):
    """The part of `subject` on the left of the line a→b (in SVG coordinates: y down, so 'left' = counter-clockwise)."""
    big = [a, b, (b[0] + (b[0] - a[0]) * 0 - (b[1] - a[1]) * 50, b[1] + (b[0] - a[0]) * 50),
           (a[0] - (b[1] - a[1]) * 50, a[1] + (b[0] - a[0]) * 50)]
    return clip(subject, big)


def capsule_d(p0, p1, r0, r1=None):
    """A tapered capsule from p0 (radius r0) to p1 (radius r1): round at both ends (fingers, limbs)."""
    r1 = r0 if r1 is None else r1
    (x0, y0), (x1, y1) = p0, p1
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    nx, ny = -uy, ux
    s = (r0 - r1) / L
    s = max(-.95, min(.95, s))
    c = math.sqrt(1 - s * s)
    # tangent points
    a0 = (x0 + (nx * c + ux * s) * r0, y0 + (ny * c + uy * s) * r0)
    a1 = (x1 + (nx * c + ux * s) * r1, y1 + (ny * c + uy * s) * r1)
    b1 = (x1 + (-nx * c + ux * s) * r1, y1 + (-ny * c + uy * s) * r1)
    b0 = (x0 + (-nx * c + ux * s) * r0, y0 + (-ny * c + uy * s) * r0)
    return (f'M{num(a0[0])} {num(a0[1])}L{num(a1[0])} {num(a1[1])}'
            f'A{num(r1)} {num(r1)} 0 0 0 {num(b1[0])} {num(b1[1])}'
            f'L{num(b0[0])} {num(b0[1])}A{num(r0)} {num(r0)} 0 0 0 {num(a0[0])} {num(a0[1])}Z')


def side_gradient(art, m, p0, p1, w):
    """A cylinder gradient across the axis p0→p1 of width w, lit side towards the top left (userSpaceOnUse)."""
    (x0, y0), (x1, y1) = p0, p1
    L = math.hypot(x1 - x0, y1 - y0) or 1
    nx, ny = -(y1 - y0) / L, (x1 - x0) / L
    if nx + ny > 0:            # make n point to the top left (towards the light)
        nx, ny = -nx, -ny
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    return art.tube(m, mx + nx * w, my + ny * w, mx - nx * w, my - ny * w, user=True)


def band_d(cx, cy, r, t, a0, a1):
    """A thick arc with round ends (closed eyes, smiles). Angles in degrees, 0 = right, 90 = down."""
    ro, ri, cap = r + t / 2, r - t / 2, t / 2
    large = 1 if (a1 - a0) % 360 > 180 else 0
    p0, p1 = polar(cx, cy, ro, a0), polar(cx, cy, ro, a1)
    q1, q0 = polar(cx, cy, ri, a1), polar(cx, cy, ri, a0)
    return (f'M{num(p0[0])} {num(p0[1])}A{num(ro)} {num(ro)} 0 {large} 1 {num(p1[0])} {num(p1[1])}'
            f'A{num(cap)} {num(cap)} 0 0 1 {num(q1[0])} {num(q1[1])}'
            f'A{num(ri)} {num(ri)} 0 {large} 0 {num(q0[0])} {num(q0[1])}'
            f'A{num(cap)} {num(cap)} 0 0 1 {num(p0[0])} {num(p0[1])}Z')


def strip_pts(pts, w0, w1=None):
    """The outline of a strip along a polyline with width going from w0 to w1 (round-free ends)."""
    w1 = w0 if w1 is None else w1
    left, right = [], []
    n = len(pts)
    for i, (x, y) in enumerate(pts):
        a, b = pts[max(i - 1, 0)], pts[min(i + 1, n - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        w = (w0 + (w1 - w0) * i / (n - 1)) / 2
        left.append((x - dy / L * w, y + dx / L * w))
        right.append((x + dy / L * w, y - dx / L * w))
    return left + right[::-1]


def bezier_pts(p0, p1, p2, p3=None, n=24):
    out = []
    for i in range(n + 1):
        t = i / n
        if p3 is None:
            out.append(tuple((1 - t) ** 2 * p0[k] + 2 * (1 - t) * t * p1[k] + t * t * p2[k] for k in (0, 1)))
        else:
            out.append(tuple((1 - t) ** 3 * p0[k] + 3 * (1 - t) ** 2 * t * p1[k] + 3 * (1 - t) * t * t * p2[k]
                             + t ** 3 * p3[k] for k in (0, 1)))
    return out


# ---------------------------------------------------------------- light effects

def contact_shadow(art, cx, cy, rx, ry, op=.32, color='#3a2a1a'):
    """The soft shadow under something that stands on the ground."""
    return ellipse(cx, cy, rx, ry, art.rad([(0, color, op), (.55, color, op * .55), (1, color, 0)]))


def spec(art, cx, cy, rx, ry, rot=-35, op=.85, color=WHITE, rich=False):
    """A soft specular highlight (shiny materials). rich=True: version A's strength (hands)."""
    if not rich:
        op = op * .55                   # version B: softer
    return ellipse(cx, cy, rx, ry, art.rad([(0, color, op), (.45, color, op * .55), (1, color, 0)]), rot=rot)


def glint(cx, cy, r, op=.95):
    """A sharp small catchlight."""
    return circle(cx, cy, r, WHITE, op)


def glow(art, cx, cy, r, color, op=.5):
    return circle(cx, cy, r, art.rad([(0, color, op), (.5, color, op * .45), (1, color, 0)]))


# ---------------------------------------------------------------- faces

FC, FR = (64, 64), 58          # face centre and radius


@marked('face')
def face_sphere(art, m=FACE, cx=64, cy=64, r=58):
    """The warm yellow sphere: radial light from the top left, a deeper shade and a bounce at the bottom right, a soft
    specular highlight on the forehead."""
    m = soft(m, .4)
    fill = art.rad([(0, m['hi']), (.3, m['light']), (.6, m['base']), (.86, m['shade']), (.97, m['deep']),
                    (1, m['bounce'])], cx=.42, cy=.38, r=.68)
    return [circle(cx, cy, r, fill), face_glass(art, cx, cy, r)]


def face_glass(art, cx=64, cy=64, r=58, tint='#ffe46a'):
    """The glass coat of a face: drawn after the features, so the reflection runs over them like on a glass dome."""
    return glass(art, circle_pts(cx, cy, r), tint, element=lambda f: circle(cx, cy, r, f), hl=.7, hl_size=1.0,
                 dot_at=(-.25, -.36))


def eye_socket(art, cx, cy, rx, ry):
    """A soft darker hollow around an eye (depth)."""
    return ellipse(cx + .6, cy + 1, rx * 1.55, ry * 1.4, art.fade(FACE['deep'], .22))


@marked('eye')
def eye_real(art, cx, cy, rx=8, ry=10.5, look=(0, 0), iris=IRIS, iris_r=None, lid=0.0):
    """An eye: white with a lid shadow at the top, iris with a radial gradient, pupil, catchlights.
    lid (0..1) lowers a skin-coloured upper lid."""
    ir = iris_r or rx * .86
    out = [eye_socket(art, cx, cy, rx, ry)]
    white = art.lin([(0, '#e2d9cc'), (.35, '#fdfbf8'), (.8, WHITE), (1, '#ece6de')])
    out.append(ellipse(cx, cy, rx, ry, white))
    sclera = ellipse_pts(cx, cy, rx, ry, 48)
    ix, iy = cx + look[0], cy + look[1] + ry * .08
    ifill = art.rad([(0, iris[0]), (.55, iris[1]), (.9, iris[2]), (1, '#1a0e05')], cx=.45, cy=.55, r=.55)
    iris_pts = clip(ellipse_pts(ix, iy, ir, ir * 1.05, 40), sclera)
    out.append(path(poly_d(iris_pts), ifill))
    pupil = clip(ellipse_pts(ix, iy, ir * .48, ir * .5, 32), sclera)
    out.append(path(poly_d(pupil), '#140a04'))
    # the shadow of the upper lid on the eyeball
    shadow = clip(ellipse_pts(cx, cy - ry * .55, rx * 1.1, ry * .6, 40), sclera)
    out.append(path(poly_d(shadow), art.lin([(0, '#5a3a1a', .28), (1, '#5a3a1a', 0)])))
    out.append(glint(ix - ir * .35, iy - ir * .4, ir * .3))
    out.append(glint(ix + ir * .38, iy + ir * .35, ir * .13, .8))
    if lid > 0:
        top = cy - ry
        cut = top + 2 * ry * lid
        lidp = clip(ellipse_pts(cx, cy, rx + .6, ry + .6, 48), [(cx - 40, top - 10), (cx + 40, top - 10), (cx + 40, cut), (cx - 40, cut)])
        out.append(path(poly_d(lidp), art.lin([(0, FACE['light']), (1, FACE['shade'])])))
        out.append(path(poly_d(strip_pts([(cx - rx - .5, cut), (cx + rx + .5, cut)], 1.6)), FACE_RIM))
    return out


@marked('eye')
def dark_eye(art, cx, cy, rx=7, ry=9.5):
    """A glossy dark eye (friendly), with depth and two catchlights."""
    fill = art.rad([(0, '#6b4424'), (.5, '#3b2210'), (1, '#1c0f06')], cx=.42, cy=.6, r=.6)
    return [eye_socket(art, cx, cy, rx, ry), ellipse(cx, cy, rx, ry, fill),
            glint(cx - rx * .3, cy - ry * .42, rx * .38), glint(cx + rx * .35, cy + ry * .3, rx * .16, .7)]


@marked('eyec')
def closed_eye(art, cx, cy, r=9, t=5, up=True, rot=0):
    """A closed eye as a thick soft arc: up=True is a happy '∩', False a sleepy '∪'. Shaded like a crease."""
    a0, a1 = (200, 340) if up else (20, 160)
    a0, a1 = a0 + rot, a1 + rot
    fill = art.lin([(0, '#5a3418'), (1, '#2a1608')])
    return [path(band_d(cx + .5, cy + 1, r, t + 1.2, a0, a1), art.fade(FACE['deep'], .5)),
            path(band_d(cx, cy, r, t, a0, a1), fill)]


@marked('brow')
def brow(art, x0, y0, x1, y1, t=5.5, bend=-2):
    """An eyebrow: a tapered soft shape from (x0, y0) to (x1, y1) bulging up by bend."""
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    L = math.hypot(x1 - x0, y1 - y0)
    nx, ny = (y1 - y0) / L, -(x1 - x0) / L
    pts = bezier_pts((x0, y0), (mx - nx * bend * 2, my - ny * bend * 2), (x1, y1), n=16)
    outline = []
    left, right = [], []
    for i, (x, y) in enumerate(pts):
        u = i / 16
        w = t * (.55 + .45 * math.sin(math.pi * min(1, u * 1.15))) / 2
        a, b = pts[max(i - 1, 0)], pts[min(i + 1, 16)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        l = math.hypot(dx, dy) or 1
        left.append((x - dy / l * w, y + dx / l * w))
        right.append((x + dy / l * w, y - dx / l * w))
    outline = left + right[::-1]
    return [path(smooth_d(outline[::2] + [outline[-1]]), art.lin([(0, '#6a4020'), (1, '#2e180a')]))]


@marked('mouth')
def mouth_open(art, top, bottom, half, cx=64, curve=3, teeth=True, tongue=True, lower_teeth=False, rim=True,
               tongue_w=.55, tongue_y=None, teeth_h=None, outline=None):
    """An open mouth: D shape from y=top to y=bottom, half width `half`. Lip rim, dark inner depth, upper teeth
    with a shade at their base, a round tongue."""
    l, r = cx - half, cx + half
    pts = bezier_pts((l, top), (cx, top - curve * 2), (r, top), n=24)[:-1]
    pts += bezier_pts((r, top), (r - half * .05, bottom - (bottom - top) * .25), (cx + half * .55, bottom), (cx, bottom), n=16)[:-1]
    pts += bezier_pts((cx, bottom), (cx - half * .55, bottom), (l + half * .05, bottom - (bottom - top) * .25), (l, top), n=16)[:-1]
    if outline:
        pts = outline
    out = []
    if rim:
        my = (top + bottom) / 2
        rim_pts = [(cx + (x - cx) * 1.05, my + (y - my) * 1.07 + .8) for x, y in pts]
        out.append(path(smooth_d(rim_pts[::2]), art.lin([(0, FACE['deep'], .25), (.6, FACE['deep'], .55), (1, '#c0620e', .75)])))
    inner = art.lin([(0, MOUTH_IN[0]), (.55, MOUTH_IN[1]), (1, '#5a160c')])
    out.append(path(smooth_d(pts[::2]), inner))
    h = bottom - top
    if tongue:
        ty = bottom - h * .12 if tongue_y is None else tongue_y
        t_pts = clip(ellipse_pts(cx + half * .05, ty, half * tongue_w, h * .32, 40), pts)
        if t_pts:
            out.append(path(poly_d(t_pts), art.rad([(0, TONGUE[0]), (.5, TONGUE[1]), (1, TONGUE[2])], cx=.45, cy=.3, r=.7)))
            # the groove of the tongue
            g = clip(ellipse_pts(cx + half * .05, ty + h * .05, 1.2, h * .2, 16), pts)
            if g:
                out.append(path(poly_d(g), TONGUE[2], .5))
    if teeth:
        th = teeth_h or h * .27
        band = [(x, y) for x, y in bezier_pts((l - 5, top - 1), (cx, top - curve * 2 - 1), (r + 5, top - 1), n=20)]
        lower = [(x, y + th) for x, y in bezier_pts((r + 5, top), (cx, top - curve * 2 + 2.5), (l - 5, top), n=20)]
        t_pts = clip(band + lower, pts) if False else _clip_poly(band + lower, pts)
        if t_pts:
            out.append(path(poly_d(t_pts), art.lin([(0, '#f3eee8'), (.25, TEETH[0]), (.75, TEETH[0]), (1, TEETH[1])])))
            # soft shade under the teeth row (depth)
            sh = _clip_poly([(x, y + th) for x, y in band] + [(x, y + 4) for x, y in lower], pts)
            if sh:
                out.append(path(poly_d(sh), art.lin([(0, '#2a0804', .45), (1, '#2a0804', 0)])))
    if lower_teeth:
        th = h * .16
        lo = bezier_pts((l, bottom - th * 1.6), (cx, bottom + 2), (r, bottom - th * 1.6), n=20)
        poly = lo + [(r + 5, bottom + 5), (l - 5, bottom + 5)]
        lp = _clip_poly(poly, pts)
        if lp:
            out.append(path(poly_d(lp), art.lin([(0, TEETH[1]), (.4, TEETH[0]), (1, TEETH[0])])))
    # a top inner shade under the upper lip
    return out


def _clip_poly(subject, outline):
    """Clip against an outline that is convex (mouths, eyes, faces)."""
    return clip(subject, outline)


def mouth_shape_pts(top, bottom, half, cx=64, curve=3):
    l, r = cx - half, cx + half
    pts = bezier_pts((l, top), (cx, top - curve * 2), (r, top), n=24)[:-1]
    pts += bezier_pts((r, top), (r - half * .05, bottom - (bottom - top) * .25), (cx + half * .55, bottom), (cx, bottom), n=16)[:-1]
    pts += bezier_pts((cx, bottom), (cx - half * .55, bottom), (l + half * .05, bottom - (bottom - top) * .25), (l, top), n=16)[:-1]
    return pts


@marked('mouth')
def smile_line(art, cx, cy, r, t, a0=28, a1=152):
    """A closed smile: a deep crease (a dark arc with a lighter lower lip bulge under it)."""
    return [path(band_d(cx + .4, cy + 1.6, r, t + 2.4, a0 - 2, a1 + 2), art.fade(FACE['deep'], .55)),
            path(band_d(cx, cy, r, t, a0, a1), art.lin([(0, '#6e3a16'), (1, '#3a1a08')]))]


@marked('cheek')
def cheeks(art, y=78, dx=36, rx=11, ry=7, op=.55):
    return [ellipse(64 - dx, y, rx, ry, art.fade(BLUSH, op, .4)), ellipse(64 + dx, y, rx, ry, art.fade(BLUSH, op, .4))]


# ---------------------------------------------------------------- shapes used by many drawings

HEART_D = ('M0 .95C-.16 .8-1 .26-1-.3C-1-.76-.62-.96-.33-.96C-.15-.96-.04-.86 0-.7C.04-.86 .15-.96 .33-.96'
           'C.62-.96 1-.76 1-.3C1 .26 .16 .8 0 .95Z')
DROP_D = 'M0-1C.22-.62 .7-.12 .7 .3C.7 .72 .38 1 0 1C-.38 1-.7 .72-.7 .3C-.7-.12-.22-.62 0-1Z'


@marked('heart')
def heart3d(art, cx, cy, s, m=RED, rot=0, gloss=True):
    """A puffy glossy heart of half-width s."""
    t = f'translate({num(cx)} {num(cy)}) rotate({num(rot)}) scale({num(s)})'
    m = soft(m, .35)
    fill = art.rad([(0, m['hi']), (.2, m['light']), (.5, m['base']), (.8, m['shade']), (.96, m['deep']), (1, m['bounce'])],
                   cx=.36, cy=.3, r=.8)
    out = [path(HEART_D, fill, transform=t)]
    if gloss:
        pts = heart_pts(cx, cy, s, rot)
        out.append(glass(art, pts, lighter(m['light'], .25), hl=.6, element=lambda f: path(HEART_D, f, transform=t),
                         hl_shift=(-s * .1, 0), dots=1.2))
    return out


@marked('tear')
def tear3d(art, cx, cy, s, rot=0):
    """A water drop: clear blue glass with a bright refraction at the bottom and a sharp highlight."""
    t = f'translate({num(cx)} {num(cy)}) rotate({num(rot)}) scale({num(s)})'
    fill = art.rad([(0, TEAR[0]), (.35, TEAR[1]), (.8, TEAR[2]), (1, TEAR[3])], cx=.4, cy=.62, r=.6)
    return [group([path(DROP_D, fill), ellipse(.08, .55, .35, .25, art.fade('#ffffff', .55)),
                   ellipse(-.25, .05, .12, .3, WHITE, .85, 15)], t)]


@marked('mouth')
def mouth_line(art, pts, t=5.5):
    """A closed mouth as a tapered crease through pts, with a soft shade under it."""
    curve = smooth_pts(pts, 8, closed=False)
    n = len(curve)
    left, right = [], []
    for i, (x, y) in enumerate(curve):
        u = i / (n - 1)
        w = t * (.45 + .55 * math.sin(math.pi * u)) / 2
        a, b = curve[max(i - 1, 0)], curve[min(i + 1, n - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        l = math.hypot(dx, dy) or 1
        left.append((x - dy / l * w, y + dx / l * w))
        right.append((x + dy / l * w, y - dx / l * w))
    shade = [(x + .4, y + 2) for x, y in left] + [(x + .4, y + 1) for x, y in right[::-1]]
    return [path(poly_d(shade), FACE['deep'], .35),
            path(poly_d(left + right[::-1]), art.lin([(0, '#6e3a16'), (1, '#3a1a08')]))]


def rounded_pts(pts, radius, per=6):
    """A polygon with rounded corners (quadratic curves), sampled. radius may be a list (one per corner)."""
    n = len(pts)
    out = []
    for i in range(n):
        p0, p1, p2 = pts[i - 1], pts[i], pts[(i + 1) % n]
        rr = radius[i] if isinstance(radius, (list, tuple)) else radius

        def toward(a, b, d):
            L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
            d = min(d, L / 2)
            return a[0] + (b[0] - a[0]) * d / L, a[1] + (b[1] - a[1]) * d / L
        a, b = toward(p1, p0, rr), toward(p1, p2, rr)
        for k in range(per + 1):
            t = k / per
            out.append(((1 - t) ** 2 * a[0] + 2 * (1 - t) * t * p1[0] + t * t * b[0],
                        (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * p1[1] + t * t * b[1]))
    return out


def lerp(a, b, t):
    return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t


# ---------------------------------------------------------------- the glass coat (SavComponents Glass, in 3D)

def inside(pt, pts):
    x, y = pt
    c = False
    for i in range(len(pts)):
        (x1, y1), (x2, y2) = pts[i - 1], pts[i]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            c = not c
    return c


# the small sharp white specular dot of the glass coat: removed on 2026-12-09 at the owner's request (it read as a speck)
SPECULAR_DOT = False


def glass(art, pts, tint, light=(-1, -1), hl=.6, rim=.8, edge=.55, dots=1.0, element=None, hl_size=1.0,
          hl_shift=(0, 0), dot_at=None, rich=False):
    """The glass finish on top of a shaded volume whose outline is `pts` (a sampled polygon):

    1. a lighter, more saturated translucent tint on the edge away from the light (light passing through the glass);
    2. a thin bright rim light just inside the edge facing the light;
    3. a broad glossy highlight, like a reflection on a glass dome: the shape shrunk and cut by an ellipse on the
       lit side, white fading from `hl` to 0;
    4. one or two small sharp specular dots where the light hits hardest.
    `element(fill)` can give the exact shape for 1 and 2 (a circle, an ellipse); by default the polygon is used.
    rich=True keeps version A's full glass (broad highlight, rim light, two dots): used for the hands only."""
    if rich:
        return _glass_a(art, pts, tint, light, hl, rim, edge, dots, element, hl_size, hl_shift, dot_at)
    # version B: one smaller, weaker dome highlight (peak 0.3-0.4, fading fast), a very faint rim, a subtle translucent
    # edge, at most one small specular dot and only on shiny things (dots >= 1)
    hl = min(.38, hl * .6)
    rim = rim * .18
    edge = edge * .5
    hl_size = hl_size * .8
    shiny = dots >= 1
    L = math.hypot(*light)
    lx, ly = light[0] / L, light[1] / L
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    el = element or (lambda f: path(poly_d(pts), f))
    out = []
    if edge:
        out.append(el(art.rad([(0, tint, 0), (.74, tint, 0), (.93, tint, edge * .8), (1, tint, edge)],
                              .5 + lx * .12, .5 + ly * .14, .66)))
    if rim > .05:
        out.append(el(art.rad([(0, WHITE, 0), (.88, WHITE, 0), (.97, WHITE, rim), (1, WHITE, rim * .5)],
                              .5 - lx * .1, .5 - ly * .1, .6)))
    if hl:
        k = .9
        inner = [(cx + (x - cx) * k, cy + (y - cy) * k) for x, y in pts]
        hx = cx + lx * w * .2 + hl_shift[0]
        hy = cy + ly * h * .22 + hl_shift[1]
        rot = math.degrees(math.atan2(ly, lx)) + 90
        lens = clip(inner, ellipse_pts(hx, hy, w * .36 * hl_size, h * .22 * hl_size, 40, rot))
        if len(lens) > 2:
            g = art.lin([(0, WHITE, hl), (.35, WHITE, hl * .35), (.7, WHITE, 0)], .5 + lx * .5, .5 + ly * .5, .5 - lx * .3, .5 - ly * .3)
            out.append(path(poly_d(lens), g))
    if dots and SPECULAR_DOT:
        s = min(w, h)
        if dot_at:
            px, py = cx + dot_at[0] * w, cy + dot_at[1] * h
        else:
            px, py = cx + lx * w * .33 + hl_shift[0] * .5, cy + ly * h * .36 + hl_shift[1] * .5
        qx, qy = px - ly * s * .1 + lx * s * .02, py + lx * s * .1 + ly * s * .02     # beside it, along the highlight
        for x, y, r, op in ((px, py, .03, .9),):
            if shiny and inside((x, y), pts):
                out.append(circle(x, y, max(.9, s * r * dots), WHITE, op))
    return out


def _glass_a(art, pts, tint, light, hl, rim, edge, dots, element, hl_size, hl_shift, dot_at):
    """Version A's glass coat, unchanged (see tools/kit3d.py): the hands of version B keep it."""
    L = math.hypot(*light)
    lx, ly = light[0] / L, light[1] / L
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    el = element or (lambda f: path(poly_d(pts), f))
    out = []
    if edge:
        out.append(el(art.rad([(0, tint, 0), (.74, tint, 0), (.93, tint, edge * .8), (1, tint, edge)],
                              .5 + lx * .12, .5 + ly * .14, .66)))
    if rim:
        out.append(el(art.rad([(0, WHITE, 0), (.88, WHITE, 0), (.97, WHITE, rim), (1, WHITE, rim * .5)],
                              .5 - lx * .1, .5 - ly * .1, .6)))
    if hl:
        k = .9
        inner = [(cx + (x - cx) * k, cy + (y - cy) * k) for x, y in pts]
        hx = cx + lx * w * .2 + hl_shift[0]
        hy = cy + ly * h * .22 + hl_shift[1]
        rot = math.degrees(math.atan2(ly, lx)) + 90
        lens = clip(inner, ellipse_pts(hx, hy, w * .36 * hl_size, h * .22 * hl_size, 40, rot))
        if len(lens) > 2:
            g = art.lin([(0, WHITE, hl), (.5, WHITE, hl * .4), (1, WHITE, 0)], .5 + lx * .5, .5 + ly * .5, .5 - lx * .3, .5 - ly * .3)
            out.append(path(poly_d(lens), g))
    if dots and SPECULAR_DOT:
        s = min(w, h)
        if dot_at:
            px, py = cx + dot_at[0] * w, cy + dot_at[1] * h
        else:
            px, py = cx + lx * w * .33 + hl_shift[0] * .5, cy + ly * h * .36 + hl_shift[1] * .5
        qx, qy = px - ly * s * .1 + lx * s * .02, py + lx * s * .1 + ly * s * .02     # beside it, along the highlight
        for x, y, r, op in ((px, py, .042, .95), (qx, qy, .02, .85)):
            if inside((x, y), pts):
                out.append(circle(x, y, max(.9, s * r * dots), WHITE, op))
    return out


def circle_pts(cx, cy, r, n=64):
    return ellipse_pts(cx, cy, r, r, n)


def capsule_pts(p0, p1, r0, r1=None, n=10):
    """The outline of capsule_d() as a sampled polygon."""
    r1 = r0 if r1 is None else r1
    (x0, y0), (x1, y1) = p0, p1
    a = math.degrees(math.atan2(y1 - y0, x1 - x0))
    L = math.hypot(x1 - x0, y1 - y0)
    s = max(-.95, min(.95, (r0 - r1) / L))
    t = math.degrees(math.acos(s))           # angle of the tangent point from the axis
    out = []
    for i in range(n + 1):                   # the cap at p1: from +t to -t through the tip
        ang = a + t - 2 * t * i / n
        out.append(polar(x1, y1, r1, ang))
    for i in range(n + 1):                   # the cap at p0
        ang = a - t - (360 - 2 * t) * i / n
        out.append(polar(x0, y0, r0, ang))
    return out


HEART_SEG = [((0, .95), (-.16, .8), (-1, .26), (-1, -.3)), ((-1, -.3), (-1, -.76), (-.62, -.96), (-.33, -.96)),
             ((-.33, -.96), (-.15, -.96), (-.04, -.86), (0, -.7)), ((0, -.7), (.04, -.86), (.15, -.96), (.33, -.96)),
             ((.33, -.96), (.62, -.96), (1, -.76), (1, -.3)), ((1, -.3), (1, .26), (.16, .8), (0, .95))]


def heart_pts(cx, cy, s, rot=0):
    out = []
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    for seg in HEART_SEG:
        for x, y in bezier_pts(*seg, n=10)[:-1]:
            out.append((cx + (x * c - y * sn) * s, cy + (x * sn + y * c) * s))
    return out


# ---------------------------------------------------------------- organic drawing (hands, bodies, leaves...)
#
# Organic things are never assembled from circles, capsules and rectangles. Each one is ONE continuous outline
# through hand-placed anchor points, joined by smooth cubic Béziers (Catmull-Rom), with asymmetric curves; the volume
# is one gradient over the whole shape, and the inner forms (fingers pressed together, joints, folds) are drawn with
# soft tapered crease shapes and soft highlights, not with separate solids.

def finger(base, tip, wb, wt=None, bend=0.0, knuckle=.07, skew=.18, tip_k=.82):
    """The outline points of one finger for a hand outline drawn clockwise on screen: up the side on the left of
    base→tip, round the tip, down the other side (the base point itself is left to the webs).
    wb, wt: widths at the base and near the tip; bend bulges the finger sideways (fraction of its length);
    knuckle widens the joints a little; skew moves the apex of the tip off the axis (tips are not semicircles)."""
    wt = wb * .76 if wt is None else wt
    (bx, by), (tx, ty) = base, tip
    L = math.hypot(tx - bx, ty - by)
    ux, uy = (tx - bx) / L, (ty - by) / L
    nx, ny = -uy, ux
    cx, cy = (bx + tx) / 2 + nx * bend * L, (by + ty) / 2 + ny * bend * L

    def at(t):
        return ((1 - t) ** 2 * bx + 2 * (1 - t) * t * cx + t * t * tx, (1 - t) ** 2 * by + 2 * (1 - t) * t * cy + t * t * ty)

    def normal(t):
        dx = 2 * (1 - t) * (cx - bx) + 2 * t * (tx - cx)
        dy = 2 * (1 - t) * (cy - by) + 2 * t * (ty - cy)
        l = math.hypot(dx, dy) or 1
        return -dy / l, dx / l

    def half(t):
        w = wb + (wt - wb) * t
        w += wb * knuckle * (math.exp(-((t - .4) / .08) ** 2) + .6 * math.exp(-((t - .7) / .07) ** 2))
        return w / 2

    def side(t, s, k=1.0):
        (px, py), (qx, qy) = at(t), normal(t)
        h = half(t) * k
        return px + s * qx * h, py + s * qy * h
    pts = [side(t, -1) for t in (.1, .4, .66)]
    pts += [side(.86, -1, .96), side(.95, -1, tip_k)]
    apex = (tx + nx * skew * half(1), ty + ny * skew * half(1))
    pts.append(apex)
    pts += [side(.94, 1, tip_k), side(.84, 1, .97)]
    pts += [side(t, 1) for t in (.64, .42, .12)]
    return pts


def crease(art, pts, w, color, op=.45, soft=True):
    """A soft tapered crease along a curve (between fingers, at joints, in folds)."""
    curve = smooth_pts(pts, 8, closed=False) if len(pts) > 2 else [lerp(pts[0], pts[1], i / 10) for i in range(11)]
    n = len(curve)

    def strip(width):
        left, right = [], []
        for i, (x, y) in enumerate(curve):
            u = i / (n - 1)
            h = width * math.sin(math.pi * u) ** .7 / 2
            a, b = curve[max(i - 1, 0)], curve[min(i + 1, n - 1)]
            dx, dy = b[0] - a[0], b[1] - a[1]
            l = math.hypot(dx, dy) or 1
            left.append((x - dy / l * h, y + dx / l * h))
            right.append((x + dy / l * h, y - dx / l * h))
        return left + right[::-1]
    out = []
    if soft:
        out.append(path(poly_d(strip(w * 2.6)), color, op * .3))
    out.append(path(poly_d(strip(w)), color, op))
    return out


def nail_organic(art, tip, toward, w, l, m):
    """A small nail near a fingertip (tip = apex of the finger, toward = a point down the finger): an organic
    rounded shape, a soft cuticle shade around it and a subtle shine."""
    L = math.hypot(tip[0] - toward[0], tip[1] - toward[1])
    ux, uy = (tip[0] - toward[0]) / L, (tip[1] - toward[1]) / L
    nx, ny = -uy, ux
    cx, cy = tip[0] - ux * l * .72, tip[1] - uy * l * .72

    def P(a, b):
        return cx + ux * a * l + nx * b * w, cy + uy * a * l + ny * b * w
    pts = [P(.5, .04), P(.4, .36), P(.05, .5), P(-.38, .4), P(-.5, .05), P(-.4, -.34), P(.05, -.48), P(.4, -.34)]
    edge = [P(.54, .05), P(.43, .46), P(.05, .62), P(-.46, .5), P(-.6, .05), P(-.48, -.44), P(.05, -.6), P(.43, -.44)]
    nail_c = (mix(m['hi'], '#ffffff', .55), mix(m['light'], '#ffd8c0', .35))
    return [path(smooth_d(edge), m['deep'], .28),
            path(smooth_d(pts), art.lin([(0, nail_c[0]), (1, nail_c[1])], .5 - ux * .5, .5 - uy * .5, .5 + ux * .5, .5 + uy * .5)),
            path(smooth_d([P(.3, -.22), P(.1, -.32), P(-.3, -.22), P(-.1, -.1)]), WHITE, .65)]


def organic_body(art, contour, m, tint, hl=.5, dots=.9, light_center=(.38, .3), k=1.0):
    """One continuous organic outline shaded as one volume, with the glass coat."""
    return [path(smooth_d(contour, k=k), art.ball(m, light_center[0], light_center[1], .82)),
            glass(art, smooth_pts(contour, 6), tint, hl=hl, dots=dots)]


def skin_ramp(tone=''):
    """The material ramp of a skin tone ('' = the default yellow; else the Fitzpatrick code point)."""
    bases = {'': None, '1f3fb': '#f6d8c0', '1f3fc': '#e8bf94', '1f3fd': '#c8915f', '1f3fe': '#9a623c', '1f3ff': '#5e3c28'}
    if not bases.get(tone):
        return SKIN
    return ramp(bases[tone])


def leaf_pts(base, tip, width, bend=.12, asym=.15):
    """An organic leaf outline from base to tip: asymmetric sides, the widest part a little below the middle, a
    pointed but soft tip, the whole leaf curving sideways by `bend`."""
    (bx, by), (tx, ty) = base, tip
    L = math.hypot(tx - bx, ty - by)
    ux, uy = (tx - bx) / L, (ty - by) / L
    nx, ny = -uy, ux

    def P(t, side):
        off = bend * L * 4 * t * (1 - t)                        # the midrib curves
        w = width / 2 * (math.sin(math.pi * t ** .8) ** .9) * (1 + side * asym)
        return bx + ux * t * L + nx * (off + side * w), by + uy * t * L + ny * (off + side * w)
    left = [P(t, -1) for t in (.08, .25, .45, .65, .82, .94)]
    right = [P(t, 1) for t in (.95, .84, .66, .45, .25, .08)]
    return [base] + left + [tip] + right


@marked('leaf')
def leaf(art, base, tip, width, m=None, bend=.12, asym=.15, veins=3):
    """A leaf: organic outline, a gradient across it, a soft midrib and side veins, the glass coat."""
    m = m or ramp('#4caf3a')
    pts = leaf_pts(base, tip, width, bend, asym)
    (bx, by), (tx, ty) = base, tip
    L = math.hypot(tx - bx, ty - by)
    ux, uy = (tx - bx) / L, (ty - by) / L
    nx, ny = -uy, ux
    out = [path(smooth_d(pts), art.lin([(0, m['light']), (.5, m['base']), (1, m['deep'])], 0, 0, .7, 1)),
           glass(art, smooth_pts(pts, 6), lighter(m['light'], .3), hl=.45, dots=0, edge=.4)]

    def mid(t):
        off = bend * L * 4 * t * (1 - t)
        return bx + ux * t * L + nx * off, by + uy * t * L + ny * off
    vein = [mid(t) for t in (.04, .3, .6, .9)]
    out += crease(art, vein, 1.4, lighter(m['light'], .5), .7, soft=False)
    for i in range(veins):
        t = .25 + .55 * i / max(1, veins - 1)
        p = mid(t)
        for side in (-1, 1):
            q = (p[0] + ux * L * .14 + nx * side * width * .3, p[1] + uy * L * .14 + ny * side * width * .3)
            out += crease(art, [p, q], 1, lighter(m['light'], .4), .45, soft=False)
    return out


@marked('stem')
def stem(art, pts, w0, w1, m=None):
    """A tapered, gently curving stem (organic, not a capsule)."""
    m = m or ramp('#4caf3a')
    curve = smooth_pts(pts, 8, closed=False)
    outline = strip_pts(curve, w0, w1)
    (x0, y0), (x1, y1) = pts[0], pts[-1]
    return [path(smooth_d(outline[::2] + [outline[-1]], k=.6), side_gradient(art, m, (x0, y0), (x1, y1), max(w0, w1) / 2)),
            glass(art, outline, lighter(m['light'], .3), hl=0, dots=0, edge=.3, rim=.5)]
