"""SavEmojis Color 3D, version B — a pose builder for the hands of the set `hands` (second pass, emoji by emoji).

Every hand is still ONE solid (STYLE3D.md, "Hands"; `Solid` / `Lean` of _hands_new.py): one closed outline, one
gradient, one glass coat, the fingers carved inside with soft overlays. This module only helps to place the
outline's anchors anatomically, so that the open and partly open hands share one consistent anatomy:

- `Place(x, y, s, rot, flip)`: where a hand drawn in local coordinates goes on the page. Everything is transformed
  BEFORE the solid is built (so the light and the glass stay at the top left of the page whatever the pose).
- Local coordinates: a hand standing up, the wrist at the bottom (y ≈ 64), the knuckle line at y ≈ -6, the fingers up
  (tips at y ≈ -40 … -58), the THUMB ON THE LEFT (x < 0). The palm is about 50 units wide.
- `digit()`: one finger as its two sides and its rounded end (knuckle bulges, a slightly off-centre tip).
- `HandShape`: the outline of a palm-or-back view from a finger spec ('up' with an angle, 'curl' = folded into the
  palm, showing only its bent middle knuckle on the silhouette) and a thumb (a `Thumb` of _hands3d whose outline joins
  the hand's one outline, or a thumb lying inside the silhouette, carved).
  Adjacent fingers that touch are joined at the point where their sides part (a small notch near the tips); fingers
  that are spread get a rounded web between them low down.
- `PH`: a `Lean` solid built from a HandShape + a Place, with the carving methods in LOCAL coordinates
  (`b` blob, `l` light, `g` groove, `n` nail).
"""

import math
import re

from kit3d import *  # noqa: F401,F403
from sets3d._hands_new import Lean, Solid, SHADOW, poly_d1
from kit3d import inside as _inside
from sets3d._hands3d import Thumb, tone


def skin_shade(m, k=1.0):
    """The colour of the soft shades on a skin ramp, taken from the ramp itself: the hue of the skin (pulled a little
    toward warm orange, never toward olive or grey), more saturated and darker. k > 1 deeper, k < 1 lighter.
    The default yellow keeps SHADOW."""
    import colorsys
    if m is SKIN and k == 1.0:
        return SHADOW
    r, g, b = rgb(m['base'])
    h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
    if not (4 / 360 <= h <= 52 / 360):         # not a skin (lips, steel, a lung): the deep tone of its own ramp
        return deeper(m['deep'], .3 * k)
    h = h * .45 + (25 / 360) * .55
    s = min(.92, max(.62, s * 1.5))
    v = max(.08, min(1, v * .6 / k))
    return hexc(*(round(c * 255) for c in colorsys.hsv_to_rgb(h, s, v)))


def deeper_skin(m, k=.22):
    """A skin ramp a step deeper and warm (the hand behind another): built from the skin's base pulled toward its
    own warm shade, so light tones never turn grey or muddy."""
    return ramp(mix(m['base'], skin_shade(m), k))


def shade_col(m):
    """The colour of the soft grooves on a skin ramp (a deep warm shadow of that skin, see skin_shade)."""
    return skin_shade(m)


class Place:
    """local -> page: rotate by `rot` degrees, scale by `s`, mirror (x -> -x) first if `flip`, then move to (x, y)."""

    def __init__(self, x=64, y=64, s=1.0, rot=0.0, flip=False, sy=1.0, sx=1.0):
        self.x, self.y, self.s, self.rot, self.flip, self.sy, self.sx = x, y, s, rot, flip, sy, sx
        a = math.radians(rot)
        self.c, self.sn = math.cos(a), math.sin(a)
        self.k = s * (sx * sy) ** .5

    def p(self, x, y):
        x = -x if self.flip else x
        x, y = x * self.s * self.sx, y * self.s * self.sy
        return (self.x + x * self.c - y * self.sn, self.y + x * self.sn + y * self.c)

    def ps(self, pts):
        return [self.p(x, y) for x, y in pts]

    def a(self, rot):
        return self.rot + (-rot if self.flip else rot)

    def thumb(self, base, joint, tip, wb, wj, wt, back=-1, **kw):
        """A Thumb (of _hands3d) placed on the page: its control points transformed, its widths scaled, its back side
        mirrored with the hand."""
        k = self.s * (self.sx * self.sy) ** .5
        return Thumb(self.p(*base), self.p(*joint), self.p(*tip), wb * k, wj * k, wt * k,
                     back=-back if self.flip else back, **kw)


def digit(base, ang, L, wb, wt=None, bend=0.0, knuckle=.05, skew=.15, cap=1.0, n=2):
    """One finger standing on `base`, leaning `ang` degrees (0 = up, < 0 to the left), `L` long.
    Returns (left side base->tip, rounded end left->right, right side tip->base) for a clockwise outline."""
    wt = wb * .78 if wt is None else wt
    a = math.radians(ang)
    ux, uy = math.sin(a), -math.cos(a)                    # along the finger
    nx, ny = -uy, ux                                      # to its right
    bx, by = base
    cx, cy = bx + ux * L / 2 + nx * bend * L, by + uy * L / 2 + ny * bend * L
    tx, ty = bx + ux * L, by + uy * L

    def at(t):
        return ((1 - t) ** 2 * bx + 2 * (1 - t) * t * cx + t * t * tx, (1 - t) ** 2 * by + 2 * (1 - t) * t * cy + t * t * ty)

    def nrm(t):
        dx = 2 * (1 - t) * (cx - bx) + 2 * t * (tx - cx)
        dy = 2 * (1 - t) * (cy - by) + 2 * t * (ty - cy)
        q = math.hypot(dx, dy) or 1
        return -dy / q, dx / q, dx / q, dy / q

    def half(t):
        w = wb + (wt - wb) * t
        w += wb * knuckle * (math.exp(-((t - .42) / .08) ** 2) + .6 * math.exp(-((t - .7) / .07) ** 2))
        return w / 2

    te = 1 - (wt / 2 * cap) / L                           # where the rounded end starts
    ts = [te * i / n for i in range(n + 1)]
    left, right = [], []
    for t in ts:
        (px, py), (qx, qy, _, _) = at(t), nrm(t)
        h = half(t)
        left.append((px - qx * h, py - qy * h))
        right.append((px + qx * h, py + qy * h))
    (px, py), (qx, qy, vx, vy) = at(te), nrm(te)
    h = half(te)
    end = []
    for k in range(1, 5):
        th = math.pi * k / 5
        c, s_ = -math.cos(th), math.sin(th)
        sk = 1 + skew * (1 - abs(c)) * (1 if c > 0 else .4)
        end.append((px + qx * h * c + vx * h * cap * s_ * sk, py + qy * h * c + vy * h * cap * s_ * sk))
    return left, end, right[::-1]


def _seg_x(p1, p2, p3, p4):
    """The intersection of segments p1p2 and p3p4 (or None)."""
    d = (p2[0] - p1[0]) * (p4[1] - p3[1]) - (p2[1] - p1[1]) * (p4[0] - p3[0])
    if abs(d) < 1e-9:
        return None
    t = ((p3[0] - p1[0]) * (p4[1] - p3[1]) - (p3[1] - p1[1]) * (p4[0] - p3[0])) / d
    u = ((p3[0] - p1[0]) * (p2[1] - p1[1]) - (p3[1] - p1[1]) * (p2[0] - p1[0])) / d
    if 0 <= t <= 1 and 0 <= u <= 1:
        return (p1[0] + (p2[0] - p1[0]) * t, p1[1] + (p2[1] - p1[1]) * t)
    return None


def join(a_right, b_left):
    """Join the right side of a finger (tip->base) to the left side of the next one (base->tip): where they cross
    nearest the tips, both are cut and the crossing is the notch. Returns (a_right cut, notch or None, b_left cut)."""
    bl = b_left
    for i in range(len(a_right) - 1):
        for j in range(len(bl) - 1, 0, -1):
            x = _seg_x(a_right[i], a_right[i + 1], bl[j - 1], bl[j])
            if x:
                return a_right[:i + 1], x, bl[j:]
    return a_right, None, b_left


# The four fingers of a right hand standing up, thumb on the left (local coordinates): base (MCP), length, width at
# the base, width near the tip.
FING = {
    'i': ((-15.5, -4), 45, 15, 11.8),
    'm': ((-3, -7.5), 51, 15.6, 12.3),
    'r': ((9.5, -5.5), 46.5, 14.8, 11.6),
    'l': ((20.5, 2.5), 37, 13, 10.2),
}
ORDER = 'imrl'


class HandShape:
    """The outline of one hand (palm or back view) from its pose, in local coordinates.

    fingers: {name: ('up', angle, length factor, bend) | ('curl', lift)}; missing fingers are 'curl'.
    thumb: None (inside / hidden: only the thenar mound on the left edge) or a dict of Thumb arguments (local) whose
    outline joins the hand's outline between the wrist and the index finger (`front_t`: where its front edge meets
    the side of the index)."""

    def __init__(self, fingers, thumb=None, front_t=.3, wrist=(-18, 18), wrist_y=62, mound=1.0, little_side=1.0,
                 curl_h=9.0):
        self.f = {}
        for k in ORDER:
            spec = fingers.get(k, ('curl', 0))
            self.f[k] = spec
        self.thumb_args = thumb
        self.front_t = front_t
        self.wrist, self.wrist_y = wrist, wrist_y
        self.mound, self.little_side, self.curl_h = mound, little_side, curl_h
        self.parts = {}

    def finger_geo(self, k):
        (bx, by), L, wb, wt = FING[k]
        spec = self.f[k]
        if spec[0] == 'up':
            ang, lk = spec[1], spec[2] if len(spec) > 2 else 1.0
            bend = spec[3] if len(spec) > 3 else 0.0
            wk = spec[4] if len(spec) > 4 else 1.0
            return digit((bx, by), ang, L * lk, wb * wk, wt * wk, bend=bend), ('up', (bx, by), ang, L * lk, wb * wk)
        # curled into the palm: only the bent middle knuckle rises over the knuckle line, a short wide rounded end
        lift = spec[1] if len(spec) > 1 else 0.0
        ang = spec[2] if len(spec) > 2 else {'i': -3, 'm': 0, 'r': 3, 'l': 8}[k]
        h = self.curl_h + lift
        return digit((bx, by + 4), ang, h + 4, wb * 1.02, wb * .98, knuckle=0, skew=0, cap=.9, n=3), \
            ('curl', (bx, by), ang, h, wb)

    def outline(self, thumb_obj=None):
        """The anchors (local), clockwise from the wrist on the thumb side."""
        wl, wr = self.wrist
        y = self.wrist_y
        pts = [(wl - 1, y)]
        th = thumb_obj
        if th is not None:
            pts += [(wl - 4.5 * self.mound, y - 13), (wl - 8.5 * self.mound, y - 24)]
            pts += th.edge_back(0, 5) + th.cap(4) + th.edge_front(self.front_t, 5)
        else:
            # the thenar mound (the thumb folded or hidden): a soft bulge low on the left side
            pts += [(wl - 5 * self.mound, y - 12), (wl - 7.5 * self.mound, y - 24), (wl - 7 * self.mound, y - 36),
                    (wl - 4.5, y - 48), (wl - 2, y - 58)]
        geos = [self.finger_geo(k) for k in ORDER]
        for k, g in zip(ORDER, geos):
            self.parts[k] = g[1]
        sides = [list(g[0]) for g in geos]            # [left, end, right]
        prev_right = None
        for i, (left, end, right) in enumerate(sides):
            if prev_right is None:
                # the index: from the thumb's web / the mound straight onto its left side
                if th is None:
                    left = [p for p in left if p[1] < y - 58]
                pts += left
            else:
                a, notch, b = join(prev_right, left)
                if notch:
                    pts += a + [notch] + b
                else:
                    # spread apart: a rounded web low between the two bases
                    (ax, ay), (bx, by) = prev_right[-1], left[0]
                    web = ((ax + bx) / 2, max(ay, by) + 1.5)
                    pts += a + [web] + b
            pts += end
            prev_right = right
        pts += prev_right
        ls = self.little_side
        pts += [(wr + 9.5 * ls, 16), (wr + 9 * ls, 32), (wr + 5 * ls, 48), (wr + .5, y - 2), (wr - 3, y + 1.6),
                (0, y + 2.6), (wl + 3, y + 1.6)]
        return pts


def el1(cx, cy, rx, ry, fill, rot=0):
    """An ellipse with one decimal."""
    f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
    r = round(rot) % 180
    t = f' transform="rotate({r} {f(cx)} {f(cy)})"' if r else ''
    return f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"{t}/>'


LEVELS = (.06, .13, .22, .34, .5, .72)


class PH(Lean):
    """A hand solid placed on the page, carved in local coordinates (the shared soft fades use fewer strengths than
    Solid's and the grooves fewer ellipses, so that the files stay small)."""
    STEP_MIN, STEP_K = 6.0, 1.75

    def _shared(self, color, op, mid):
        op = min(LEVELS, key=lambda v: abs(v - op))
        cache = getattr(self.art, '_fade_cache2', None)
        if cache is None:
            cache = self.art._fade_cache2 = {}
        key = (color, op, mid)
        if key not in cache:
            cache[key] = self.art.rad([(0, color, op), (mid, color, op * .55), (1, color, 0)])
        return cache[key]

    def __init__(self, art, local, place, m, mode='full', light=(.42, .36), r=.85, hole=None):
        self.P = place
        super().__init__(art, place.ps(local), m, mode, light=light, r=r)
        self.sh = shade_col(m)
        self.hole = hole
        if hole:         # a hole through the hand (👌): a second subpath turning the other way (nonzero rule)
            hp = hole if area(hole) * area(self.pts) < 0 else hole[::-1]
            self.d += re.sub(r'(\d+\.\d)\d', r'\1', smooth_d(hp))

    def blob(self, cx, cy, rx, ry, rot=0, color=None, op=.35, mid=.5, clip_to=None):
        """Solid.blob, but a patch that pokes out of the hand is first shrunk a little (a plain ellipse with a shared
        fade is far smaller than a clipped polygon with its own gradient); only if it still pokes out is it clipped."""
        if self.mode == 'flat':
            return []
        region = clip_to or self.pts
        hole = getattr(self, 'hole', None)
        for _ in range(10):
            el = ellipse_pts(cx, cy, rx, ry, 16, rot)
            if all(_inside(p, region) for p in el) and not (hole and any(_inside(p, hole) for p in el)):
                break
            rx, ry = rx * .9, ry * .9
        else:
            return []           # it would only show as a cut patch: leave it out
        if rx < .6 or ry < .4:
            return []
        return [el1(cx, cy, rx, ry, self._shared(color or SHADOW, op, mid), rot)]

    def user_fill(self):
        """The hand's one gradient (A's rich ball) in user space over the hand's box: the very same fill can paint a
        part lying in front (a folded thumb) with no seam where it grows out of the hand."""
        if getattr(self, '_ufill', None) is None:
            xs, ys = [p[0] for p in self.pts], [p[1] for p in self.pts]
            x0, y0, x1, y1 = min(xs), min(ys), max(xs), max(ys)
            m = self.m
            # the highlight colour pulled toward the light tone: thin parts near the light centre (an extended
            # finger, a fingertip, the ring of 👌) keep the colour of the skin instead of fading to white
            stops = [(0, mix(m['hi'], m['light'], .45)), (.22, m['light']), (.5, m['base']), (.8, m['shade']),
                     (.95, m['deep']), (1, m['bounce'])]
            self._ufill = self.art.rad(stops, self.light[0], self.light[1], self.r, user=True,
                                       transform=f'translate({num(x0)} {num(y0)}) scale({num(x1 - x0)} {num(y1 - y0)})')
        return self._ufill

    def body(self, drop=None):
        if self.mode != 'full':
            return super().body(drop)
        out = []
        if drop:
            out.append(path(self.d, SHADOW, drop[2], transform=f'translate({num(drop[0])} {num(drop[1])})'))
        out.append(path(self.d, self.user_fill()))
        return out

    def front(self, pts):
        """A part of the hand lying in front of it (local outline), painted with the hand's own gradient: it shows
        only where the soft shadow drawn under it (or the carving behind it) differs."""
        d = smooth_d(self.P.ps(pts), k=.9)
        d = re.sub(r'(\d+\.\d)\d', r'\1', d)
        if self.mode == 'flat':
            return []
        if self.mode == 'shade':
            return [path(d, '#ffffff')]
        return [path(d, self.user_fill())]

    def b(self, x, y, rx, ry, rot=0, op=.3, color=None):
        P = self.P
        return self.blob(*P.p(x, y), rx * P.k, ry * P.k, P.a(rot), color or self.sh, op)

    def l(self, x, y, rx, ry, rot=0, op=.4):
        P = self.P
        return self.light_(*P.p(x, y), rx * P.k, ry * P.k, P.a(rot), op)

    def g(self, pts, w, op=.5, color=None, taper=(.25, .25), step=None):
        P = self.P
        return self.groove(P.ps(pts), w * P.k, op, color or self.sh, step=step * P.k if step else None, taper=taper)

    def gl(self, pts, w, op=.4, taper=(.3, .3)):
        return self.g(pts, w, op, WHITE, taper)

    def n(self, x, y, rx, ry, rot=0, op=.9, rim=.45):
        P = self.P
        return self.nail2(*P.p(x, y), rx * P.k, ry * P.k, P.a(rot), op, rim)

    def nail2(self, cx, cy, rx, ry, rot=0, op=.9, rim=.45):
        """A small nail (page coordinates) with gradients shared by every nail of the file: a soft darker rim, a pale
        plate fading into the skin at the cuticle, a small shine."""
        if self.mode == 'flat':
            return []
        m, a = self.m, self.art
        out = self.blob(cx + .3, cy + .5, rx * 1.4, ry * 1.3, rot, m['deep'], rim, .62) if rim else []
        cache = getattr(a, '_nail_cache', None)
        if cache is None:
            c0, c1 = mix(m['hi'], '#ffffff', .6), mix(m['light'], '#ffd0b8', .4)
            cache = a._nail_cache = (a.rad([(0, c0, op), (.7, c1, op), (.9, c1, op * .6), (1, c1, 0)], .38, .3, .62),
                                     a.rad([(0, WHITE, .85), (1, WHITE, 0)]))
        r = math.radians(rot)
        sx = cx - rx * .3 * math.cos(r) + ry * .3 * math.sin(r)
        sy = cy - rx * .3 * math.sin(r) - ry * .3 * math.cos(r)
        out += [el1(cx, cy, rx * 1.02, ry * 1.02, cache[0], rot), el1(sx, sy, rx * .32, ry * .5, cache[1], rot)]
        return out


def fpt(part, t, side=0.0):
    """A point along a finger's axis (t 0 base … 1 tip), `side` units to its right."""
    kind, (bx, by), ang, L, w = part
    a = math.radians(ang)
    ux, uy = math.sin(a), -math.cos(a)
    return bx + ux * L * t - uy * side, by + uy * L * t + ux * side


def finger_carving(h, shape, view='palm', lights=.38, nails=None, touch_op=.62, hide=(), skip=(), nail_rim=0, nail_k=1.0):
    """The shared carving of the fingers of a HandShape:
    - 'up' fingers: a soft light along each (its roundness) and a soft shade along its right (shade) side; on the
      back view the nail near the tip and a soft light on the middle knuckle;
    - where two neighbours touch, a soft groove from the notch down to the knuckle line, fading out;
    - 'curl' fingers on the palm view: the bent finger seen folded into the palm (a rounded lobe from the knuckle down to
      its nail); on the back view: a soft knuckle light.
    """
    out = []
    parts = shape.parts
    nails = (view == 'back') if nails is None else nails
    names = list(ORDER)
    for i, k in enumerate(names):
        if k in skip:
            continue
        part = parts[k]
        kind, base, ang, L, w = part
        if kind == 'up':
            out += h.l(*fpt(part, .55, -w * .12), w * .17, L * .3, ang, lights)
            out += h.b(*fpt(part, .5, w * .24), w * .17, L * .36, ang, .3)
            if nails:
                nx, ny = fpt(part, .9 - 3.2 * nail_k / L, -w * .04)
                out += h.n(nx, ny, w * .27 * nail_k, w * .36 * nail_k, ang, .9, nail_rim)
            else:
                out += h.l(*fpt(part, .9, -w * .1), w * .22, w * .2, ang, .3)          # the pad of the tip
        else:
            if view == 'palm':
                # the curled finger seen in the palm: the back of its middle segment going down from the bent knuckle
                # (on the silhouette) to the nail of its tip pressed into the palm
                top = fpt(part, .5, -w * .08)
                out += h.l(top[0], top[1] + 3, w * .26, 6, ang, .42)
                out += h.b(*fpt(part, -.6, w * .3), w * .14, 8, ang, .22)
                if k not in hide:
                    bot = fpt(part, -1.25)
                    out += h.b(bot[0], bot[1] + 3.4, w * .36, 2.6, ang, .3)            # the fingertip's shadow
                    out += h.n(bot[0], bot[1], w * .3, w * .24, ang, .85, 0)
            else:
                kx, ky = fpt(part, .6, -w * .05)
                out += h.l(kx, ky, w * .32, w * .26, ang, .45)
    # the joins between touching neighbours
    for a, b in zip(names, names[1:]):
        if a in skip or b in skip:
            continue
        pa, pb = parts[a], parts[b]
        if pa[0] == 'up' and pb[0] == 'up' and abs(pa[2] - pb[2]) > 9:
            continue                                           # spread: the background shows between them
        low = ((pa[1][0] + pb[1][0]) / 2, (pa[1][1] + pb[1][1]) / 2 + (13 if pa[0] == pb[0] == 'curl' and view == 'palm' else 2))
        if pa[0] == 'up' and pb[0] == 'up':
            top = ((fpt(pa, .72, pa[4] * .5)[0] + fpt(pb, .72, -pb[4] * .5)[0]) / 2,
                   (fpt(pa, .72, pa[4] * .5)[1] + fpt(pb, .72, -pb[4] * .5)[1]) / 2)
        else:
            top = ((pa[1][0] + pb[1][0]) / 2, (pa[1][1] + pb[1][1]) / 2 - 3)
        mid = ((top[0] + low[0]) / 2, (top[1] + low[1]) / 2)
        out += h.g([top, mid, low], 3.2, touch_op, taper=(.15, .5))
    return out


def palm_carving(h, shape, view='palm', thumb=None, valley=True):
    """The volume of the palm or the back of the hand: palm view: the hollow of the palm (a soft shade in the middle),
    the thenar mound lit, the heel of the little-finger side turning away; back view: a soft valley behind the knuckles,
    the little-finger side in shade."""
    out = []
    if view == 'palm':
        out += h.b(4, 22, 19, 17, 0, .14)
        out += h.l(-12, 42, 9, 15, 20, .38)
        out += h.b(25, 38, 7, 22, -6, .18)
    else:
        out += h.l(-2, 22, 16, 18, 0, .2)
        out += h.b(24, 34, 7, 22, -6, .24)
        if valley:
            out += h.g([(-15, 1), (-3, -2), (9.5, 0), (20, 6)], 6, .16, taper=(.2, .2))
    return out


def capsule_side(axis, w, w0=None, tip_k=1.0):
    """The outline of a finger-like part along `axis` (local): its left side, its rounded end, its right side; the
    base end open (it grows out of the hand)."""
    c = smooth_pts(axis, 3, closed=False)
    w0 = w if w0 is None else w0
    n = len(c)
    left, right = [], []
    for i, (x, y) in enumerate(c):
        a, b = c[max(i - 1, 0)], c[min(i + 1, n - 1)]
        L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
        nx, ny = -(b[1] - a[1]) / L, (b[0] - a[0]) / L
        hw = (w0 + (w - w0) * i / (n - 1)) / 2
        left.append((x - nx * hw, y - ny * hw))
        right.append((x + nx * hw, y + ny * hw))
    (x, y), (px, py) = c[-1], c[-2]
    L = math.hypot(x - px, y - py) or 1
    ux, uy = (x - px) / L, (y - py) / L
    nx, ny = -uy, ux
    hw = w / 2
    end = []
    for k in range(1, 6):
        a = math.pi * k / 6
        end.append((x - nx * hw * math.cos(a) + ux * hw * tip_k * math.sin(a),
                    y - ny * hw * math.cos(a) + uy * hw * tip_k * math.sin(a)))
    return left + end + right[::-1]


def _off(pts, k):
    out = []
    for i, (x, y) in enumerate(pts):
        a, b = pts[max(i - 1, 0)], pts[min(i + 1, len(pts) - 1)]
        L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
        nx, ny = -(b[1] - a[1]) / L, (b[0] - a[0]) / L        # to the right of the direction of travel
        out.append((x + nx * k, y + ny * k))
    return out


def _cut_to(pts, region, step=1.0, inset_by=1.2):
    """The polygon `pts` kept inside `region` (any simple polygon): the outline is walked in small steps, and every
    point outside is moved onto the nearest point of the region's edge (good for a part that only runs a little way
    out of one side)."""
    dense = []
    for i in range(len(pts)):
        (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % len(pts)]
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) / step))
        dense += [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n) for k in range(n)]
    edges = [(region[i], region[(i + 1) % len(region)]) for i in range(len(region))]

    def near(p):
        best, bd = p, 1e9
        for (ax, ay), (bx, by) in edges:
            dx, dy = bx - ax, by - ay
            t = max(0, min(1, ((p[0] - ax) * dx + (p[1] - ay) * dy) / ((dx * dx + dy * dy) or 1)))
            q = (ax + dx * t, ay + dy * t)
            d = (q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2
            if d < bd:
                best, bd = q, d
        return best
    # points near or past the edge go onto it and then a little way in, so the part never adds a bump to the
    # outline (it is painted in the hand's own fill: only the silhouette would show it)
    cx = sum(p[0] for p in dense) / len(dense)
    cy = sum(p[1] for p in dense) / len(dense)

    def inset(q, d=inset_by):
        vx, vy = cx - q[0], cy - q[1]
        L = math.hypot(vx, vy) or 1
        return (q[0] + vx / L * d, q[1] + vy / L * d)
    out = []
    for p in dense:
        q = near(p)
        if not _inside(p, region) or (q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2 < inset_by ** 2:
            out.append(inset(q))
        else:
            out.append(p)
    return out if len(out) > 2 else []


def across(h, axis, w, nail=True, op=.55, shadow_side=1, w0=None, nail_t=.26, mound=False):
    """A thumb folded ACROSS the palm or a fist: `axis` its centre line from the mound to the tip (local), `w` its
    width (`w0` at the base). Soft shadows are carved where it lies on the hand (a contact shade just above it, the
    cast shadow below it and round its end), then the thumb is painted with the hand's own gradient (no outline, no
    seam at the mound: it shows only against those shadows), then its roundness (a light along it, a soft shade on
    its lower side) and the nail near the end (a folded thumb turns its nail to the viewer)."""
    c = smooth_pts(axis, 4, closed=False)
    tx, ty = c[-1]
    ux, uy = tx - c[-3][0], ty - c[-3][1]
    L = math.hypot(ux, uy) or 1
    ux, uy = ux / L, uy / L
    ang = math.degrees(math.atan2(uy, ux))
    s = shadow_side
    out = h.g(_off(axis[1:], -s * w * .55), w * .32, op * 1.1, taper=(.4, .05))         # contact shade above
    out += h.g(_off(axis[1:], s * w * .5), w * .58, op * 1.5, taper=(.45, .02))         # its shadow below
    out += h.b(tx + ux * w * .45 + 1, ty + uy * w * .45 + 1.4, w * .3, w * .55, ang, op * 1.2)   # round its end
    if mound:
        # the base runs on out of the hand's side (the thumb grows from the mound at the heel of the palm): the
        # shadows fade out before it, and the part painted in front is cut to the hand's outline, so no end shows
        out = h.g(_off(axis[2:], -s * w * .55), w * .32, op * 1.1, taper=(.5, .05))
        out += h.g(_off(axis[2:], s * w * .5), w * .58, op * 1.5, taper=(.6, .02))
        out += h.b(tx + ux * w * .45 + 1, ty + uy * w * .45 + 1.4, w * .3, w * .55, ang, op * 1.2)
        poly = _cut_to(h.P.ps(capsule_side(axis, w, w0 or w * 1.15)), h.pts)
        if poly and h.mode == 'full':
            out += [path(re.sub(r'(\d+\.\d)\d', r'\1', smooth_d(poly, k=.9)), h.user_fill())]
        elif poly and h.mode == 'shade':
            out += [path(smooth_d(poly, k=.9), '#ffffff')]
    else:
        out += h.front(capsule_side(axis, w, w0 or w * 1.15))
    out += h.gl(_off(axis[2 if mound else 1:-1], -s * w * .16), w * .34, .5)
    out += h.g(_off(axis[1:], s * w * .3), w * .26, op * .6, taper=(.3, .1))          # its own shade side
    if nail:
        nx, ny = tx - ux * w * nail_t, ty - uy * w * nail_t
        out += h.n(nx, ny, w * .34, w * .29, ang + 90, .95, .3)
    return out


# ----------------------------------------------------------------------------------------------- outline union

def _orient(pts):
    """The polygon clockwise on screen (positive shoelace area with y down)."""
    a = sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts)))
    return pts if a > 0 else pts[::-1]


def union2(A, B):
    """The outline of the union of two simple polygons that overlap (both as dense point lists): walk along one,
    switch to the other at every crossing. Returns a clockwise point list (sharp at the crossings)."""
    A, B = _orient(list(A)), _orient(list(B))
    start = next((i for i, p in enumerate(A) if not _inside(p, B)), None)
    if start is None:
        return B
    polys = (A, B)
    cur, i = 0, start
    p = A[start]
    out = [p]
    for _ in range(4 * (len(A) + len(B))):
        P = polys[cur]
        Q = polys[1 - cur]
        q = P[(i + 1) % len(P)]
        best, bj, bd = None, None, 1e9
        for j in range(len(Q)):
            x = _seg_x(p, q, Q[j], Q[(j + 1) % len(Q)])
            if x:
                d = math.hypot(x[0] - p[0], x[1] - p[1])
                if 1e-6 < d < bd:
                    best, bj, bd = x, j, d
        if best is not None:
            out.append(best)
            p = best
            cur, i = 1 - cur, bj
            continue
        i = (i + 1) % len(P)
        p = q
        if cur == 0 and i == start:
            break
        out.append(q)
    return out


def union(*polys):
    out = polys[0]
    for p in polys[1:]:
        out = union2(out, p)
    return out


def thin(pts, eps=.35):
    """Douglas-Peucker on a closed outline (fewer anchors for the smooth curve)."""
    def rdp(ps):
        if len(ps) < 3:
            return ps
        (x0, y0), (x1, y1) = ps[0], ps[-1]
        dx, dy = x1 - x0, y1 - y0
        L = math.hypot(dx, dy) or 1e-9
        i, dm = 0, -1
        for k in range(1, len(ps) - 1):
            d = abs((ps[k][0] - x0) * dy - (ps[k][1] - y0) * dx) / L
            if d > dm:
                i, dm = k, d
        if dm <= eps:
            return [ps[0], ps[-1]]
        return rdp(ps[:i + 1])[:-1] + rdp(ps[i:])
    far = max(range(len(pts)), key=lambda k: (pts[k][0] - pts[0][0]) ** 2 + (pts[k][1] - pts[0][1]) ** 2)
    return rdp(pts[:far + 1])[:-1] + rdp(pts[far:] + [pts[0]])[:-1]


def finger_poly(base, ang, L, wb, wt=None, bend=0.0, n=4):
    """A finger as a closed polygon (for union()): digit() with its base closed straight."""
    left, end, right = digit(base, ang, L, wb, wt, bend=bend, n=n)
    return left + end + right


@marked('cuff')
def cuff(art, cx, cy, ax, ay, hw, length, color='#4f86e8', bulge=.2):
    """The shared MATTE sleeve cuff: a fabric band that wraps the wrist, the hand coming out of its opening.
    (cx, cy) is the middle of the opening, (ax, ay) the direction from the hand into the sleeve (it runs on out of
    the drawing), hw the half width across the arm, `length` how far it runs. The opening is a gently convex rim
    (the end of a cylinder seen a little from the side) with a narrow turned-back hem; the cloth is a soft linear
    ramp across the arm, lit on the side facing the top left; no gloss, no white streak."""
    L = math.hypot(ax, ay) or 1
    ax, ay = ax / L, ay / L
    px, py = -ay, ax                                     # across the arm
    if px * -1 + py * -1 < 0:                            # v < 0 is the lit side (toward the top left)
        px, py = -px, -py
    P = lambda u, v: (cx + ax * u + px * v, cy + ay * u + py * v)
    b = hw * bulge
    rim = lambda off, n=6: [P(off - b * math.sqrt(max(0, 1 - (v / hw) ** 2)), v)
                            for v in (hw * (-1 + 2 * i / n) for i in range(n + 1))]
    r = min(3.0, hw * .2)
    pts = rim(0)[::-1][1:-1] + [P(.6, -hw), P(length - r, -hw), P(length, -hw + r), P(length, hw - r),
                                P(length - r, hw), P(.6, hw)]
    pts = pts[::-1]
    c = ramp(color)
    x0, y0 = P(0, -hw)
    x1, y1 = P(0, hw)
    fill = art.lin([(0, mix(c['light'], c['base'], .35)), (.4, c['base']), (.8, mix(c['base'], c['shade'], .7)),
                    (1, mix(c['shade'], c['deep'], .5))], x0, y0, x1, y1, user=True)
    out = [path(smooth_d(pts, k=.5), fill)]
    # the turned-back hem along the opening: a slightly lighter band, then the soft fold line behind it
    hem = rim(.4, 4)[1:-1] + rim(3.6, 4)[1:-1][::-1]
    out.append(path(smooth_d(hem, k=.5), '#ffffff', .16))
    fold = rim(4.4, 4)[1:-1] + rim(5.8, 4)[1:-1][::-1]
    out.append(path(smooth_d(fold, k=.5), c['deep'], .3))
    return out


@marked('cuff')
def cuff_shadow(h, cx, cy, ax, ay, hw, op=.42):
    """The soft shadow of the cuff on the wrist, just out of its opening (h: the hand solid, page coordinates)."""
    L = math.hypot(ax, ay) or 1
    ax, ay = ax / L, ay / L
    b = hw * .2
    ang = math.degrees(math.atan2(ay, ax))
    return h.blob(cx - ax * (b + 1.5), cy - ay * (b + 1.5), 5, hw * .85, ang, h.sh, op)


def cuff_lite(art, x0, y0, x1, y1, color='#4f86e8', side='left'):
    """A matte cuff in a box (the older call): side 'left' / 'right' (the hand on the other side of the cuff) or
    'top' (the hand hangs down out of it). The box's outer edge is where the sleeve runs on to."""
    w, h = x1 - x0, y1 - y0
    if side == 'top':
        return cuff(art, (x0 + x1) / 2, y1, 0, -1, w / 2, y1 if y0 < 6 else h, color)
    if side == 'right':
        return cuff(art, x0, (y0 + y1) / 2, 1, 0, h / 2, 128 - x0 if x1 > 122 else w, color)
    return cuff(art, x1, (y0 + y1) / 2, -1, 0, h / 2, x1 if x0 < 6 else w, color)


def _cuff_lite_old(art, x0, y0, x1, y1, color='#4f86e8', side='left'):
    """A light shirt cuff for the hands that come in from a side or from the top (cheaper than sleeve_side: one
    rich ball gradient, a flat soft highlight band and the fold crease, no glass coat). side: 'left' / 'right' (the
    hand's side of the cuff is the other one) or 'top' (an upright cuff at the top of a hand pointing down)."""
    c = ramp(color)
    w, h = x1 - x0, y1 - y0
    if side == 'top':
        pts = [(x0 + 1.5, y0 + 1), (x0 + w * .5, y0 - .8), (x1 - 1.5, y0 + 1), (x1 + 1, y0 + h * .5), (x1 - 1, y1 - 1),
               (x0 + w * .5, y1 + 1.2), (x0 + 1, y1 - 1), (x0 - 1, y0 + h * .5)]
        hl = [(x0 + 4, y0 + 3), (x0 + w * .5, y0 + 2), (x1 - 6, y0 + 3), (x1 - 6, y0 + 5), (x0 + w * .5, y0 + 4.6),
              (x0 + 4, y0 + 5.4)]
        cr = [(x0 + 3, y1 - 5), (x0 + w * .5, y1 - 4), (x1 - 3, y1 - 5)]
    else:
        pts = [(x0 + 1, y0 + 1), (x0 + w * .5, y0 - .8), (x1 - 1, y0 + 1), (x1 + 1, y0 + h * .35), (x1 + .6, y0 + h * .7),
               (x1 - 1, y1 - 1), (x0 + w * .5, y1 + .8), (x0 + 1, y1 - 1), (x0 - 1, y0 + h * .5)]
        hx = x0 + w * .3
        hl = [(hx, y0 + 4), (hx + 3, y0 + 4), (hx + 3.4, y0 + h * .55), (hx, y0 + h * .6)]
        cx = x1 - 4.5 if side == 'left' else x0 + 4.5
        cr = [(cx - (1.5 if side == 'left' else -1.5), y0 + 6), (cx, y0 + h * .5),
              (cx - (1.5 if side == 'left' else -1.5), y1 - 6)]
    out = [path(smooth_d(pts, k=.8), art.ball(c, .3, .25, .95, rich=True)),
           path(smooth_d(hl, k=.8), '#ffffff', .3)]
    out += crease(art, cr, 1.6, deeper(color, .4), .35)
    return out
