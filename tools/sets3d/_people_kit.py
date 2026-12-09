"""SavEmojis Color 3D (B) — people: the small kit under the people engine.

- `PArt`: an `Art` whose gradients are shared inside a file (the same definition is written once, whatever draws it)
  : the 2,000 files of the set stay small.
- `compact()`: one decimal in the geometry of the finished elements.
- `pglass()`, `pcrease()`: the B glass coat and the soft crease of kit3d, written with fewer points.
- `outline()`: ONE continuous organic silhouette from a union of simple strokes (a torso polygon, tapered limbs,
  ellipses), rasterised, softly blurred so every join gets a smooth fillet, traced back to a few anchors and drawn as
  one Catmull-Rom curve. This is what keeps bodies, arms and hair "one block" instead of shapes glued together.
"""

import functools
import math
import re
import zlib

import cv2
import numpy as np

from kit3d import *  # noqa: F401,F403
from kit3d import inside as _inside  # noqa: F401


class PArt(Art):
    """Art with shared gradients: the same definition is written once per file."""

    def __init__(self, name):
        super().__init__(name)
        self._memo = {}

    @staticmethod
    def _c(c, step=6):
        """A stop colour on a grid of `step` levels per channel (gradients a shade apart are shared; invisible)."""
        if not (isinstance(c, str) and len(c) == 7 and c[0] == '#'):
            return c
        v = []
        for i in (1, 3, 5):
            x = int(c[i:i + 2], 16)
            v.append(255 if x >= 255 - step / 2 else int(round(x / step) * step))
        return '#%02x%02x%02x' % tuple(v)

    @classmethod
    def _q(cls, stops):
        """Stop opacities rounded to 0.05, colours to a fine grid (more gradients are shared, nothing visible
        changes)."""
        out = []
        stops = [(s[0], cls._c(s[1], 12 if s[0] >= .85 else 6)) + tuple(s[2:]) for s in stops]
        for s in stops:
            if len(s) > 2:
                op = round(s[2] / .1) * .1 if s[2] >= .12 else round(s[2] / .05) * .05
                if s[2] > 0:
                    op = max(.05, op)
                out.append((s[0], s[1], round(op, 2)))
            else:
                out.append(tuple(s))
        return out

    def ball(self, m, cx=.38, cy=.32, r=.72, gloss=0.0, rich=False):
        """B's ball with four stops (rich: version A's full ramp, for hands)."""
        if rich:
            return Art.ball(self, m, cx, cy, r, gloss, rich)
        m = soft(m)
        return self.rad([(0, mix(m['hi'], m['light'], .35)), (.55, m['base']), (.87, m['shade']),
                         (1, mix(m['deep'], m['bounce'], .4))], round(cx, 2), round(cy, 2), r)

    def lin(self, stops, x1=0, y1=0, x2=0, y2=1, user=False, transform=None):
        stops = self._q(stops)
        k = ('l', repr(stops), round(x1, 2), round(y1, 2), round(x2, 2), round(y2, 2), user, transform)
        if k not in self._memo:
            self._memo[k] = Art.lin(self, stops, x1, y1, x2, y2, user, transform)
        return self._memo[k]

    def rad(self, stops, cx=.5, cy=.5, r=.5, fx=None, fy=None, user=False, transform=None):
        stops = self._q(stops)
        if not user:
            # the centre and radius on a 0.05 grid: gradients that differ by less are shared
            cx, cy, r = (round(round(v / .1) * .1, 2) for v in (cx, cy, r))
        k = ('r', repr(stops), round(cx, 2), round(cy, 2), round(r, 2), fx, fy, user, transform)
        if k not in self._memo:
            self._memo[k] = Art.rad(self, stops, cx, cy, r, fx, fy, user, transform)
        return self._memo[k]


_NUM = re.compile(r'-?\d+\.\d+')


def _r1(m):
    v = round(float(m.group(0)), 1)
    s = f'{v:.1f}'.rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s


def _attr(m):
    return m.group(1) + '="' + _NUM.sub(_r1, m.group(2)) + '"'


_GEOM = re.compile(r'\b(d|cx|cy|rx|ry|r|x|y|width|height)="([^"]*)"')
_TRANSFORM = re.compile(r'\btransform="([^"]*)"')


def _r2(m):
    s = f'{round(float(m.group(0)), 2):.2f}'.rstrip('0').rstrip('.')
    s = '0' if s in ('-0', '') else s
    return s[1:] if s.startswith('0.') else ('-' + s[2:] if s.startswith('-0.') else s)


def _tattr(m):
    """Transforms keep two decimals: a figure scaled to 0.94 must not become 0.9."""
    return 'transform="' + _NUM.sub(_r2, m.group(1)) + '"'
_OP0 = re.compile(r'(fill-opacity|stop-opacity|offset)="0\.')


_LEAD0 = re.compile(r'="0\.(\d+)"')


_SCALE = re.compile(r'scale\((\d*\.?\d+)(?:[ ,](\d*\.?\d+))?\)')
_POS = re.compile(r'\b(d|cx|cy|x|y)="([^"]*)"')


def _r0(m):
    v = round(float(m.group(0)))
    return '0' if v == 0 else str(v)


def _attr0(m):
    return m.group(1) + '="' + _NUM.sub(_r0, m.group(2)) + '"'


_BIGD = re.compile(r' d="([^"]{260,})"')


def _bigd(m):
    """A long outline (a body, a hair mass, a skull: big smooth B-splines) in whole units: its control points move by
    less than half a unit, the curve stays smooth."""
    return ' d="' + _NUM.sub(_r0, m.group(1)) + '"'


_TOK = re.compile(r'[MLHVCSQTAZmlhvcsqtaz]|-?(?:\d+\.?\d*|\.\d+)')
_NPAR = {'M': 2, 'L': 2, 'H': 1, 'V': 1, 'C': 6, 'S': 4, 'Q': 4, 'T': 2, 'A': 7, 'Z': 0}


def _fmt10(v):
    """A number given in tenths, written short: 5 -> .5, -5 -> -.5, 120 -> 12."""
    a = abs(v)
    s = str(a // 10) if a % 10 == 0 else (f'{a // 10}.{a % 10}' if a >= 10 else f'.{a % 10}')
    return ('-' + s) if v < 0 else s


def _join(nums):
    out = ''
    for t in nums:
        if out and not t.startswith('-') and not (t.startswith('.') and '.' in out.split(' ')[-1].lstrip('-').split('-')[-1]):
            out += ' '
        out += t
    return out


def rel_d(d):
    """A path written with relative commands (smaller numbers: about a quarter shorter), exact to the tenth."""
    toks = _TOK.findall(d)
    if not toks or any(t in 'mlhvcsqtaz' for t in toks if t.isalpha() and t not in 'aA') and 'a' not in toks:
        return d
    out = []
    cx = cy = sx = sy = 0
    i = 0
    cmd = None
    try:
        while i < len(toks):
            t = toks[i]
            if t.isalpha():
                cmd = t
                i += 1
                if cmd in 'Zz':
                    out.append('z')
                    cx, cy = sx, sy
                    continue
            n = _NPAR[cmd.upper()]
            vals = [int(round(float(x) * 10)) for x in toks[i:i + n]]
            if len(vals) < n:
                return d
            i += n
            up = cmd.upper()
            if cmd.islower():
                r = vals
                if up in ('M', 'L', 'T'):
                    nx, ny = cx + r[0], cy + r[1]
                elif up == 'H':
                    nx, ny = cx + r[0], cy
                elif up == 'V':
                    nx, ny = cx, cy + r[0]
                else:
                    nx, ny = cx + r[-2], cy + r[-1]
            else:
                if up == 'H':
                    r = [vals[0] - cx]
                    nx, ny = vals[0], cy
                elif up == 'V':
                    r = [vals[0] - cy]
                    nx, ny = cx, vals[0]
                elif up == 'A':
                    r = vals[:5] + [vals[5] - cx, vals[6] - cy]
                    nx, ny = vals[5], vals[6]
                else:
                    r = [v - (cx if k % 2 == 0 else cy) for k, v in enumerate(vals)]
                    nx, ny = vals[-2], vals[-1]
            if up == 'A':
                nums = [_fmt10(v) for v in r[:2]] + [_fmt10(r[2])] + [str(r[3] // 10), str(r[4] // 10)] + [_fmt10(v) for v in r[5:]]
            else:
                nums = [_fmt10(v) for v in r]
            lc = up.lower()
            if up == 'M' and not out:
                out.append('M' + _join([_fmt10(nx), _fmt10(ny)]))
            else:
                out.append(lc + _join(nums))
            cx, cy = nx, ny
            if up == 'M':
                sx, sy = nx, ny
                cmd = 'l' if cmd.islower() else 'L'
    except (ValueError, KeyError):
        return d
    res = ''.join(out)
    return res if len(res) < len(d) else d


_DATTR = re.compile(r' d="([^"]*)"')


_PATH_TAG = re.compile(r'<path d="([^"]*)"([^>]*?)/>')
_MARKS = re.compile(r' (class|data-[\w-]+)="[^"]*"')


def _unmarked(attrs):
    """The attributes without the animation markers (kit3d.mark): with markers on, the same paths merge as without."""
    return _MARKS.sub('', attrs) if ' class="' in attrs else attrs


def merge_flat(parts):
    """Adjacent paths with the same flat fill (no gradient) written as ONE path of several subpaths: the creases,
    grooves and small marks of one colour and opacity cost one element instead of many. Nothing visible changes
    (they do not overlap, and the subpaths keep their own winding)."""
    text = '\n  '.join(p for p in parts if p)
    out, last, i = [], None, 0
    for m in _PATH_TAG.finditer(text):
        gap = text[i:m.start()]
        d, attrs = m.group(1), m.group(2)
        flat = 'url(' not in attrs
        if last is not None and flat and _unmarked(attrs) == _unmarked(last[1]) and not gap.strip():
            last[0].append(d)
        else:
            if last is not None:
                out.append(f'<path d="{"".join(last[0])}"{last[1]}/>')
                last = None
            out.append(gap)
            if flat:
                last = ([d], attrs)
            else:
                out.append(m.group(0))
        i = m.end()
    if last is not None:
        out.append(f'<path d="{"".join(last[0])}"{last[1]}/>')
    out.append(text[i:])
    return [''.join(out)]


def compact(el):
    """One decimal in the geometry of an element (gradient stops and offsets keep two, without the leading 0).
    Inside a group drawn at 0.72 or less (the persons of a family, the head of a whole figure) the positions are
    whole numbers: at that scale the difference is under 0.4 of a unit."""
    if el.startswith('<defs'):
        return _LEAD0.sub(r'=".\1"', el).replace('<stop offset="0" ', '<stop ')
    el = _GEOM.sub(_attr, el)
    el = _TRANSFORM.sub(_tattr, el)
    el = _DATTR.sub(lambda m: ' d="' + rel_d(m.group(1)) + '"', el)
    return _OP0.sub(r'\1=".', el)


def cd(pts, closed=True, k=1.0):
    """A smooth closed curve through anchors: the compact B-spline (bd) when closed and k == 1, else Catmull-Rom."""
    if closed and k == 1.0 and len(pts) > 3:
        return bd(densify(pts))
    return smooth_d(pts, closed, k)


def densify(pts):
    """Hand-placed anchors are sparse: add the Catmull-Rom midpoint of every span, so that the B-spline follows the
    same curve as the Catmull-Rom one."""
    n = len(pts)
    out = []
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        out.append(p1)
        if math.hypot(p2[0] - p1[0], p2[1] - p1[1]) < 6:
            continue
        out.append(tuple(.5 * (2 * p1[k] + (-p0[k] + p2[k]) * .5 + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * .25
                               + (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * .125) for k in (0, 1)))
    return out


BD_INT = 12


def bd(pts, fine=False):
    """A closed smooth curve as a quadratic B-spline written with Q/T commands (two numbers per anchor: compact).
    The control points are nudged out first so that the curve passes close to the anchors. fine=True: always one
    decimal (thin shapes such as fingerprint ridges, where whole units would wobble)."""
    n = len(pts)
    if n < 3:
        return pd(pts)
    q = []
    for i in range(n):
        a, p, b = pts[i - 1], pts[i], pts[(i + 1) % n]
        c = ((a[0] + 2 * p[0] + b[0]) / 4, (a[1] + 2 * p[1] + b[1]) / 4)
        q.append((2 * p[0] - c[0], 2 * p[1] - c[1]))
    mids = [((q[i][0] + q[(i + 1) % n][0]) / 2, (q[i][1] + q[(i + 1) % n][1]) / 2) for i in range(n)]

    dec = 0 if n >= BD_INT and not fine else 1

    def R(p):
        return (round(p[0], dec), round(p[1], dec)) if dec else (int(round(p[0])), int(round(p[1])))

    def f(p):
        return f'{num(p[0])} {num(p[1])}'
    # rounding with feedback: each written point is chosen so that the control point the T command implies (the
    # mirror of the previous one) lands on the true one; the rounding errors do not pile up along the outline
    start = R(mids[-1])
    c = R(q[0])
    d = f'M{f(start)}Q{f(c)} '
    for i in range(0, n - 1):
        m = R(((c[0] + q[i + 1][0]) / 2, (c[1] + q[i + 1][1]) / 2))
        d += f(m) if i == 0 else f'T{f(m)}'
        c = (2 * m[0] - c[0], 2 * m[1] - c[1])
    d += f'T{f(start)}' if n > 1 else ''
    return d + 'Z'


def pd(pts, closed=True):
    """A polygon path with one decimal and no repeated points."""
    out, last = [], None
    for x, y in pts:
        q = (round(x, 1), round(y, 1))
        if q != last:
            out.append(q)
            last = q
    return 'M' + 'L'.join(f'{num(x)} {num(y)}' for x, y in out) + ('Z' if closed else '')


def tr(parts, dx=0, dy=0, s=1, rot=0, cx=None, cy=None, sx=None):
    """parts inside <g transform>: translate, then rotate (about cx, cy in the local frame), then scale."""
    t = []
    if dx or dy:
        t.append(f'translate({num(dx)} {num(dy)})')
    if rot:
        t.append(f'rotate({num(rot)} {num(cx or 0)} {num(cy or 0)})' if cx is not None else f'rotate({num(rot)})')
    if sx is not None:
        t.append(f'scale({num(sx)} {num(s)})')
    elif s != 1:
        t.append(f'scale({num(s)})')
    if not t:
        return parts
    return group(parts, ' '.join(t))


def fit_top(parts, top, margin=2.5, cx=64, base=128):
    """A drawing whose top (a hat, a raised hand) reaches `top`: scaled about (cx, base) so it ends `margin` below the
    tile's top edge."""
    if top >= margin:
        return parts
    k = (base - margin) / (base - top)
    k = round(k, 3)
    return group(parts, f'translate({cx * (1 - k):.2f} {base * (1 - k):.2f}) scale({k})')


def mirror_parts(parts):
    return group(parts, 'matrix(-1 0 0 1 128 0)')


# ---------------------------------------------------------------- glass and creases, light versions

def pglass(art, anchors, tint, hl=.4, edge=.4, rim=.5, dots=0.0, k=1.0, hl_size=1.0, hl_shift=(0, 0), d=None):
    """The B glass coat (kit3d.glass) on a smooth outline given by its anchors, written compactly: the translucent
    edge and the rim use the outline itself, the dome highlight is a small polygon."""
    d = d or cd(anchors, k=k)
    pts = smooth_pts(anchors, 4)
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    lx = ly = -1 / math.sqrt(2)
    out = []
    e = edge * .5
    if e:
        out.append(path(d, art.rad([(0, tint, 0), (.74, tint, 0), (.93, tint, e * .8), (1, tint, e)],
                                   .5 + lx * .12, .5 + ly * .14, .66)))
    r = rim * .18
    if r > .05:
        out.append(path(d, art.rad([(0, WHITE, 0), (.88, WHITE, 0), (.97, WHITE, r), (1, WHITE, r * .5)],
                                   .5 - lx * .1, .5 - ly * .1, .6)))
    hl = min(.38, hl * .6)
    hl = 0 if w * h < (420 if LOD[0] >= 1 else 1600) else (.12 if hl < .15 else .2 if hl < .26 else .28)   # three levels: shared gradients
    if hl > .02:
        hs = hl_size * .8
        inner = [(cx + (x - cx) * .9, cy + (y - cy) * .9) for x, y in pts]
        hx, hy = cx + lx * w * .2 + hl_shift[0], cy + ly * h * .22 + hl_shift[1]
        lens = clip(inner, ellipse_pts(hx, hy, w * .36 * hs, h * .22 * hs, 20, -45 + 90))
        if len(lens) > 2:
            a = cv2.approxPolyDP(np.array(lens, np.float32).reshape(-1, 1, 2), .6, True)[:, 0, :]
            lens = [tuple(p) for p in a] if len(a) > 2 else lens
            g = art.lin([(0, WHITE, hl), (.35, WHITE, round(hl * .4, 2)), (.7, WHITE, 0)],
                        .5 + lx * .5, .5 + ly * .5, .5 - lx * .3, .5 - ly * .3)
            out.append(path(bd(lens) if len(lens) > 4 else pd(lens), g))
    if dots:
        px, py = cx + lx * w * .33, cy + ly * h * .36
        if _inside((px, py), pts):
            out.append(circle(px, py, max(.9, min(w, h) * .03 * dots), WHITE, .9))
    return out


def vol(art, anchors, m, tint=None, cx=.38, cy=.3, r=.82, edge=.4, hl=.35, k=1.0, holes=(), hl_size=1.0,
        hl_shift=(0, 0), dots=0.0, d=None, rich=False, bs=False):
    """One organic volume in ONE path: the B ball gradient of material m with the glass's translucent edge tint folded
    into its outer stops (the same look as ball + glass edge, written once), and the small dome highlight."""
    if d is None:
        f = bd if bs else (lambda p: cd(p, k=k))
        d = f(anchors)
        for h in holes:
            d += f(h)
    s = m if rich else soft(m)
    tint = tint or lighter(m['light'], .35)
    e = edge * .5
    if rich:
        stops = [(0, s['hi']), (.22, s['light']), (.5, s['base']), (.8, s['shade']), (.95, mix(s['deep'], tint, e * .5)),
                 (1, mix(s['bounce'], tint, e))]
    else:
        # four stops (small files): the light, the colour, the shade, the deep edge with the glass tint in it
        stops = [(0, mix(s['hi'], s['light'], .35)), (.55, s['base']), (.87, mix(s['shade'], tint, e * .3)),
                 (1, mix(mix(s['deep'], s['bounce'], .4), tint, e * .85))]
    out = [path(d, art.rad(stops, cx, cy, r), evenodd=bool(holes))]
    if hl:
        out += pglass(art, anchors, tint, hl=hl, edge=0, rim=0, hl_size=hl_size, hl_shift=hl_shift, dots=dots, d=d)
    return out


def strip(curve, width, ends=.7):
    """A strip along a sampled curve, its width tapering to zero at both ends (sin^ends). A curve of a few points (a
    straight rod given by its two ends) is resampled first, or the taper would leave it with no width at all."""
    if len(curve) < 8:
        dense = []
        for (ax, ay), (bx, by) in zip(curve, curve[1:]):
            dense += [(ax + (bx - ax) * t / 8, ay + (by - ay) * t / 8) for t in range(8)]
        curve = dense + [curve[-1]]
    n = len(curve)
    left, right = [], []
    for i, (x, y) in enumerate(curve):
        u = i / (n - 1)
        hw = width * math.sin(math.pi * u) ** ends / 2
        a, b = curve[max(i - 1, 0)], curve[min(i + 1, n - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        left.append((x - dy / L * hw, y + dx / L * hw))
        right.append((x + dy / L * hw, y - dx / L * hw))
    return left + right[::-1]


def fit_cubic(pts):
    """The cubic Bézier (p0, c1, c2, p3) closest to a sampled curve (end points fixed, chord-length parameters)."""
    P = np.array(pts, float)
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    t = d / (d[-1] or 1)
    b0, b1, b2, b3 = (1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t * t, t ** 3
    R = P - np.outer(b0, P[0]) - np.outer(b3, P[-1])
    A = np.c_[b1, b2]
    sol, *_ = np.linalg.lstsq(A, R, rcond=None)
    return tuple(P[0]), tuple(sol[0]), tuple(sol[1]), tuple(P[-1])


def _f(p):
    return f'{num(round(p[0], 1))} {num(round(p[1], 1))}'


def lens_d(pts, w):
    """A tapered stroke along a curve as ONE small path: two cubic Béziers between the ends, bulging by w/2 on each
    side (pointed, soft ends)."""
    curve = smooth_pts(pts, 6, closed=False) if len(pts) > 2 else [lerp(pts[0], pts[1], i / 6) for i in range(7)]
    p0, c1, c2, p3 = fit_cubic(curve)

    def nrm(a, b):
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        return -dy / L, dx / L
    n1, n2 = nrm(p0, c2), nrm(c1, p3)
    h = w / 2 * 4 / 3
    a1 = (c1[0] + n1[0] * h, c1[1] + n1[1] * h)
    a2 = (c2[0] + n2[0] * h, c2[1] + n2[1] * h)
    b2 = (c2[0] - n2[0] * h, c2[1] - n2[1] * h)
    b1 = (c1[0] - n1[0] * h, c1[1] - n1[1] * h)
    return f'M{_f(p0)}C{_f(a1)} {_f(a2)} {_f(p3)}C{_f(b2)} {_f(b1)} {_f(p0)}Z'


LOD = [1.0]


class lod:
    """with lod(.6): the persons drawn small (a family, the head of a whole figure) skip the faint fine creases and
    halos that would not show at that size."""

    def __init__(self, v):
        self.v = v

    def __enter__(self):
        self.old = LOD[0]
        LOD[0] = min(self.old, self.v)

    def __exit__(self, *a):
        LOD[0] = self.old


def ring_d(cx, cy, r, r2=None):
    """A circle (or a ring, with the inner radius r2, for evenodd) as arcs: a few characters."""
    def c(rr):
        return (f'M{num(round(cx - rr, 1))} {num(round(cy, 1))}a{num(rr)} {num(rr)} 0 1 0 {num(round(2 * rr, 1))} 0'
                f'a{num(rr)} {num(rr)} 0 1 0 {num(round(-2 * rr, 1))} 0Z')
    return c(r) + (c(r2) if r2 else '')


def big(parts, k, cx=64, cy=64):
    """parts enlarged k times about (cx, cy): the defining prop of an emoji made more evident."""
    return tr(parts, cx * (1 - k), cy * (1 - k), k)


def pcrease(art, pts, w, color, op=.45, soft=True, per=4):
    """A soft tapered crease (kit3d.crease) as one or two small lens paths (the wide soft halo only on the bigger
    creases: on thin ones it does not show at emoji sizes)."""
    out = []
    if LOD[0] < 1:
        if w < 1.7 and op < .6:
            return out
        soft = False
    if soft and w >= 3.0:
        out.append(path(lens_d(pts, w * 2.6), color, round(op * .3, 2)))
    out.append(path(lens_d(pts, w), color, round(op, 2)))
    return out


def soft_spot(art, cx, cy, rx, ry, color, op, rot=0, mid=None):
    """A soft elliptic patch fading out (light or shade carved inside a volume)."""
    op = round(op, 2)
    return ellipse(cx, cy, rx, ry, art.fade(color, op, mid), rot=rot)


def blob_body(art, anchors, m, tint, cx=.38, cy=.3, r=.82, hl=.35, edge=.4, rim=.5, dots=0.0, k=1.0, shadow=None):
    """One organic volume: its outline with one ball gradient and the B glass coat.
    shadow = (dx, dy, colour, opacity): a soft cast copy under it."""
    d = cd(anchors, k=k)
    out = []
    if shadow:
        out.append(path(d, shadow[2], shadow[3], transform=f'translate({num(shadow[0])} {num(shadow[1])})'))
    out.append(path(d, art.ball(m, cx, cy, r)))
    out += pglass(art, anchors, tint, hl=hl, edge=edge, rim=rim, dots=dots, d=d)
    return out


# ---------------------------------------------------------------- one silhouette from many strokes (raster union)

RS = 4            # raster pixels per unit
OFF = 24          # the raster covers -24 .. 152 in both directions
SIZE = (128 + 2 * OFF) * RS


def _px(p):
    return [int(round((p[0] + OFF) * RS)), int(round((p[1] + OFF) * RS))]


def _draw(mask, shape, val=255):
    kind = shape[0]
    if kind == 'poly':
        pts = np.array([_px(p) for p in shape[1]], np.int32)
        cv2.fillPoly(mask, [pts], val, lineType=cv2.LINE_8)
    elif kind == 'spoly':                       # a smooth closed curve through anchors
        pts = np.array([_px(p) for p in smooth_pts(list(shape[1]), 8)], np.int32)
        cv2.fillPoly(mask, [pts], val, lineType=cv2.LINE_8)
    elif kind == 'cap':                         # a tapered limb: ('cap', a, b, ra, rb)
        _, a, b, ra, rb = shape
        L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1e-6
        n = max(2, int(L * RS / 3))
        for i in range(n + 1):
            t = i / n
            p = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
            r = ra + (rb - ra) * t
            cv2.circle(mask, tuple(_px(p)), int(round(r * RS)), val, -1, lineType=cv2.LINE_8)
    elif kind == 'line':                        # a limb along a polyline: ('line', pts, r0, r1)
        _, pts, r0, r1 = shape
        pts = list(pts)
        segs = len(pts) - 1
        for i in range(segs):
            _draw(mask, ('cap', pts[i], pts[i + 1], r0 + (r1 - r0) * i / segs, r0 + (r1 - r0) * (i + 1) / segs), val)
    elif kind == 'limb':                        # an organic limb: ('limb', joints, widths, bulges[, bend])
        for (x, y), r in limb_samples(*shape[1:]):
            cv2.circle(mask, tuple(_px((x, y))), int(round(r * RS)), val, -1, lineType=cv2.LINE_8)
    elif kind == 'ell':                         # ('ell', cx, cy, rx, ry, rot)
        _, cx, cy, rx, ry, rot = shape
        pts = np.array([_px(p) for p in ellipse_pts(cx, cy, rx, ry, 48, rot)], np.int32)
        cv2.fillPoly(mask, [pts], val, lineType=cv2.LINE_8)
    elif kind == 'cut':                         # remove: ('cut', shape)
        _draw(mask, shape[1], 0)
    else:
        raise ValueError(kind)


def limb_samples(joints, widths, bulges=(), bend=.4, step=.5, with_t=False):
    """The centre line of an organic limb with its radius at every sample: the joints (shoulder, elbow, wrist… or
    hip, knee, ankle) are joined by a line whose bends are rounded (a soft elbow, never a sharp corner); the radius
    goes from joint to joint with an eased taper, and each segment can swell (a biceps, a forearm, a thigh, a calf:
    bulges = [(amount, where 0..1)] per segment)."""
    pts = [tuple(p) for p in joints]
    n = len(pts)
    W = list(widths)

    def width(t):
        i = min(int(t), n - 2)
        u = t - i
        e = u * u * (3 - 2 * u)
        r = W[i] + (W[i + 1] - W[i]) * e
        if i < len(bulges) and bulges[i]:
            a, where = bulges[i] if isinstance(bulges[i], tuple) else (bulges[i], .45)
            v = u ** (math.log(.5) / math.log(where)) if 0 < u < 1 else 0
            r += a * math.sin(math.pi * v)
        return r

    def lerp2(a, b, k):
        return a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k
    out = []
    # pieces: straight runs and, at every inner joint, a quadratic curve
    for i in range(n - 1):
        a, b = pts[i], pts[i + 1]
        k0 = bend if i > 0 else 0.0
        k1 = bend if i < n - 2 else 0.0
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        m = max(1, int(L * (1 - k0 - k1) / step))
        for j in range(m + 1):
            u = k0 + (1 - k0 - k1) * j / m
            out.append((lerp2(a, b, u), width(i + u), i + u) if with_t else (lerp2(a, b, u), width(i + u)))
        if i < n - 2:
            c = pts[i + 2]
            p0, p2 = lerp2(a, b, 1 - bend), lerp2(b, c, bend)
            L2 = math.hypot(p2[0] - p0[0], p2[1] - p0[1]) + 1
            m = max(2, int(L2 / step))
            for j in range(1, m):
                t = j / m
                q = ((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * b[0] + t * t * p2[0],
                     (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * b[1] + t * t * p2[1])
                tt = i + 1 - bend + 2 * bend * t
                out.append((q, width(tt), tt) if with_t else (q, width(tt)))
    return out


def raster(shapes, blur=1.2):
    mask = np.zeros((SIZE, SIZE), np.uint8)
    for s in shapes:
        _draw(mask, s)
    if blur:
        k = int(blur * RS * 3) | 1
        f = cv2.GaussianBlur(mask.astype(np.float32), (k, k), blur * RS)
        mask = (f > 127).astype(np.uint8) * 255
    return mask


def trace(mask, eps=.3, min_area=4.0, holes=True):
    """The outlines of a mask as anchor lists (units). Returns [(outer anchors, [hole anchors...]), ...]."""
    cs, hier = cv2.findContours(mask, cv2.RETR_CCOMP if holes else cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    out = []
    if hier is None:
        return out
    hier = hier[0]
    for i, c in enumerate(cs):
        if hier[i][3] != -1:
            continue
        if cv2.contourArea(c) < min_area * RS * RS:
            continue
        outer = _anchors(c, eps)
        hs = []
        j = hier[i][2]
        while j != -1:
            if cv2.contourArea(cs[j]) >= min_area * RS * RS:
                hs.append(_anchors(cs[j], eps))
            j = hier[j][0]
        out.append((outer, hs))
    return out


def _anchors(c, eps):
    # smooth the pixel contour along its length (no stair steps), then keep the few points that carry its shape
    c = c[:, 0, :].astype(np.float32)
    n = len(c)
    if n > 12:
        k = min(n // 3 * 2 + 1, int(RS * 1.6) * 2 + 1)
        pad = np.r_[c[-k:], c, c[:k]]
        g = cv2.getGaussianKernel(k, k / 4)[:, 0]
        sm = np.c_[np.convolve(pad[:, 0], g, 'same'), np.convolve(pad[:, 1], g, 'same')][k:-k]
    else:
        sm = c
    a = cv2.approxPolyDP(np.ascontiguousarray(sm, np.float32).reshape(-1, 1, 2), eps * RS, True)[:, 0, :]
    pts = [((x / RS) - OFF, (y / RS) - OFF) for x, y in a]
    # long straight runs: add a midpoint so that the Catmull-Rom curve does not bulge
    out = []
    for i, p in enumerate(pts):
        q = pts[(i + 1) % len(pts)]
        out.append(p)
        L = math.hypot(q[0] - p[0], q[1] - p[1])
        if L > 14:
            k = int(L // 10)
            for j in range(1, k + 1):
                out.append(lerp(p, q, j / (k + 1)))
    return [(round(x, 2), round(y, 2)) for x, y in out]


@functools.lru_cache(maxsize=4096)
def outline(shapes, blur=1.2, eps=.45):
    """shapes: a tuple of shape tuples (hashable). Returns ((outer, holes), ...) of the union, softly filleted."""
    return tuple((tuple(o), tuple(tuple(h) for h in hs)) for o, hs in trace(raster(shapes, blur), eps))


@functools.lru_cache(maxsize=4096)
def outline_ops(plus, minus=(), inter=(), blur=1.2, eps=.45, blur_minus=0.0, grow=0.0):
    """(union of plus) minus (union of minus), intersected with (union of inter) if given; grow: dilate the result
    (units) so that a region drawn over the silhouette it was cut from covers its edge."""
    m = raster(plus, blur)
    if minus:
        m = cv2.bitwise_and(m, cv2.bitwise_not(raster(minus, blur_minus)))
    if inter:
        m = cv2.bitwise_and(m, raster(inter, blur))
    if grow:
        k = int(grow * RS * 2) | 1
        m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))
    return tuple((tuple(o), tuple(tuple(h) for h in hs)) for o, hs in trace(m, eps))


def region_d(region, k=1.0):
    """The path data of a traced region (outer + holes, evenodd)."""
    outer, holes = region
    d = bd(list(outer))
    for h in holes:
        d += bd(list(h))
    return d, bool(holes)


def regions_paths(regions, fill, op=None, k=1.0):
    out = []
    for r in regions:
        d, eo = region_d(r, k)
        out.append(path(d, fill, op, evenodd=eo))
    return out


def biggest(regions):
    return max(regions, key=lambda r: abs(area(list(r[0])))) if regions else None


# ---------------------------------------------------------------- the line a hat draws on the head

_EL = re.compile(r'<(/?)(g|path|circle|ellipse|rect|polygon)\b([^>]*?)(/?)>')
_AT = re.compile(r'([\w-]+)="([^"]*)"')
_TR = re.compile(r'(translate|scale|rotate|matrix)\(([^)]*)\)')
_DTOK = re.compile(r'[MLHVCSQTZmlhvcsqtz]|-?(?:\d+\.?\d*|\.\d+)(?:e-?\d+)?')


def _mat(t):
    """The matrix (a, b, c, d, e, f) of an SVG transform list."""
    M = (1, 0, 0, 1, 0, 0)

    def mul(m, n):
        a, b, c, d, e, f = m
        A, B, C, D, E, F = n
        return (a * A + c * B, b * A + d * B, a * C + c * D, b * C + d * D, a * E + c * F + e, b * E + d * F + f)
    for kind, args in _TR.findall(t or ''):
        v = [float(x) for x in re.split(r'[ ,]+', args.strip()) if x]
        if kind == 'translate':
            n = (1, 0, 0, 1, v[0], v[1] if len(v) > 1 else 0)
        elif kind == 'scale':
            n = (v[0], 0, 0, v[1] if len(v) > 1 else v[0], 0, 0)
        elif kind == 'rotate':
            a = math.radians(v[0])
            c, s = math.cos(a), math.sin(a)
            cx, cy = (v[1], v[2]) if len(v) > 2 else (0, 0)
            n = mul(mul((1, 0, 0, 1, cx, cy), (c, s, -s, c, 0, 0)), (1, 0, 0, 1, -cx, -cy))
        else:
            n = tuple(v)
        M = mul(M, n)
    return M


def _d_pts(d):
    """The points of a path (end and control points; enough for its extent)."""
    toks = _DTOK.findall(d)
    out, i, cmd, x, y, sx, sy = [], 0, 'M', 0.0, 0.0, 0.0, 0.0
    npar = {'M': 2, 'L': 2, 'H': 1, 'V': 1, 'C': 6, 'S': 4, 'Q': 4, 'T': 2, 'Z': 0}
    while i < len(toks):
        t = toks[i]
        if t.isalpha():
            cmd = t
            i += 1
            if cmd in 'Zz':
                x, y = sx, sy
                continue
        U = cmd.upper()
        n = npar[U]
        v = [float(q) for q in toks[i:i + n]]
        i += n
        if len(v) < n:
            break
        rel = cmd.islower()
        if U == 'H':
            x = v[0] + (x if rel else 0)
        elif U == 'V':
            y = v[0] + (y if rel else 0)
        else:
            for k in range(0, n, 2):
                px, py = v[k] + (x if rel else 0), v[k + 1] + (y if rel else 0)
                out.append((px, py))
            x, y = out[-1]
        if U == 'M':
            sx, sy = x, y
            cmd = 'l' if rel else 'L'
        out.append((x, y))
    return out


def hat_profile(parts, scale=2):
    """The top line of a hat (or helmet, crown…) worn on a head: f(x) = the highest y the hat reaches at x (head
    frame), from the upper convex hull of its solid parts, so the gaps between a crown's points count as covered;
    beyond the hat's sides the edge value holds. None when the parts do not cover the crown of the head (a halo, a
    flower circlet, a tiara)."""
    s = ''.join(flatten(parts))
    W = 128 * scale
    mask = np.zeros((W + 2 * 24 * scale, W), np.uint8)
    stack = [(1, 0, 0, 1, 0, 0)]

    def P(m, p):
        a, b, c, d, e, f = m
        return (int(round((a * p[0] + c * p[1] + e) * scale)), int(round((b * p[0] + d * p[1] + f + 24) * scale)))
    for close, tag, attrs, selfc in _EL.findall(s):
        if tag == 'g':
            if close:
                stack.pop()
            elif not selfc:
                stack.append(_mul_safe(stack[-1], _mat(dict(_AT.findall(attrs)).get('transform'))))
            continue
        a = dict(_AT.findall(attrs))
        op = float(a.get('fill-opacity', a.get('opacity', 1)))
        if op < .6 or a.get('fill', '') in ('none',):
            continue
        m = _mul_safe(stack[-1], _mat(a.get('transform')))
        if tag == 'path':
            pts = _d_pts(a['d'])
        elif tag in ('circle', 'ellipse'):
            cx, cy = float(a['cx']), float(a['cy'])
            rx = float(a.get('r', a.get('rx', 0)))
            ry = float(a.get('r', a.get('ry', 0)))
            pts = ellipse_pts(cx, cy, rx, ry, 24)
        elif tag == 'rect':
            x0, y0, w, h = (float(a.get(k, 0)) for k in ('x', 'y', 'width', 'height'))
            pts = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)]
        else:
            v = [float(q) for q in re.split(r'[ ,]+', a.get('points', '').strip()) if q]
            pts = list(zip(v[::2], v[1::2]))
        if len(pts) >= 3:
            cv2.fillPoly(mask, [np.array([P(m, p) for p in pts], np.int32)], 255)
    ys, xs = np.nonzero(mask)
    if len(xs) == 0:
        return None
    col = mask[:, 64 * scale]
    run = np.nonzero(col)[0]
    if len(run) == 0 or run.min() / scale - 24 > 16 or run.max() / scale - 24 < 24:
        return None
    for X in (44, 84):
        r2 = np.nonzero(mask[:, X * scale])[0]
        if len(r2) == 0 or r2.min() / scale - 24 > 22:
            return None
    hull = cv2.convexHull(np.stack([xs, ys], 1).astype(np.int32)).reshape(-1, 2)
    x0, x1 = xs.min(), xs.max()
    top = np.full(W, np.inf)
    n = len(hull)
    for i in range(n):
        (ax, ay), (bx, by) = hull[i], hull[(i + 1) % n]
        if ax == bx:
            continue
        for X in range(max(0, min(ax, bx)), min(W - 1, max(ax, bx)) + 1):
            Y = ay + (by - ay) * (X - ax) / (bx - ax)
            top[X] = min(top[X], Y)
    left = top[x0] if np.isfinite(top[x0]) else ys.min()
    right = top[x1] if np.isfinite(top[x1]) else ys.min()
    top[:x0] = left
    top[x1 + 1:] = right
    top = top / scale - 24

    def f(x):
        return float(top[int(min(W - 1, max(0, round(x * scale))))])
    return f


def _mul_safe(m, n):
    a, b, c, d, e, f = m
    A, B, C, D, E, F = n
    return (a * A + c * B, b * A + d * B, a * C + c * D, b * C + d * D, a * E + c * F + e, b * E + d * F + f)
