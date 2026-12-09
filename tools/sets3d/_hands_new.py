"""SavEmojis Color 3D, version B — the hands redrawn from scratch (👍 🙏 and the hand of 🤔).

The rule (see STYLE3D.md, "Hands"): every hand is ONE continuous solid. Its whole silhouette (palm, back of the
hand, fingers and thumb) is a single closed outline filled with ONE volume gradient (version A's rich ramp, the one
of 👋) and coated once with version A's glass. Fingers are never separate filled shapes: they are carved INSIDE the
solid with soft overlays that fade to transparent at every edge — shadow in the grooves between fingers, light on the
knuckles and pads — clipped to the silhouette so nothing spills out. Background gaps only where fingers really part.

Builders: `Solid` (the silhouette + its overlays; `mode` 'flat' draws the silhouette in one flat colour, 'shade' only
the overlays, for the self-checks), `Solid.blob()` (a soft elliptic patch), `Solid.groove()` (a soft shadow along a
curve), `Solid.nail()`. The variants of each emoji are in VARIANTS; USED says which one goes into the set.
"""

import math
import re

from kit3d import *  # noqa: F401,F403
from kit3d import inside as _inside
from sets3d._hands3d import sleeve, sleeve_side, Thumb, THUMBS_UP

M = SKIN
SHADOW = '#a8520a'          # the soft shade of grooves (a deep warm skin shadow)
FLAT = '#f0a830'            # the silhouette check colour


LEVELS = (.04, .07, .1, .14, .18, .23, .29, .36, .44, .53, .63, .75, .9)   # the strengths of the shared fades


def poly_d1(pts):
    """A polygon path with one decimal (overlays: small files)."""
    out, last = [], None
    for x, y in pts:
        q = (round(x, 1), round(y, 1))
        if q != last:
            out.append(q)
            last = q
    return 'M' + 'L'.join(f'{num(x)} {num(y)}' for x, y in out) + 'Z'


class Solid:
    """One hand as one solid. `contour` is a list of anchor points (a closed smooth curve)."""

    STEP_MIN, STEP_K = 3.0, .8          # the spacing of the soft ellipses of a groove

    def __init__(self, art, contour, m=M, mode='full', light=(.36, .26), r=.9, k=1.0):
        self.art, self.m, self.mode = art, m, mode
        self.contour = contour
        self.d = re.sub(r'(\d+\.\d)\d', r'\1', smooth_d(contour, k=k))      # one decimal: small files
        self.pts = smooth_pts(contour, 6)
        self.light, self.r = light, r
        self.shades = []

    # -------------------------------------------------- the solid
    def body(self, drop=None):
        """The silhouette with its one gradient (drop: a soft offset shadow of the whole hand, (dx, dy, opacity))."""
        if self.mode == 'flat':
            return [path(self.d, FLAT)]
        if self.mode == 'shade':
            return [path(self.d, '#ffffff')]
        out = []
        if drop:
            out.append(path(self.d, SHADOW, drop[2], transform=f'translate({num(drop[0])} {num(drop[1])})'))
        out.append(path(self.d, self.art.ball(self.m, self.light[0], self.light[1], self.r, rich=True)))
        return out

    def glass(self, hl=.45, dots=.8, rim=.7, edge=.45, hl_size=1.0, hl_shift=(0, 0), dot_at=None, light=(-1, -1)):
        if self.mode != 'full':
            return []
        return glass(self.art, self.pts, lighter(self.m['light'], .3), light=light, hl=hl, dots=dots, rim=rim, edge=edge,
                     hl_size=hl_size, hl_shift=hl_shift, dot_at=dot_at, rich=True,
                     element=lambda f: path(self.d, f))

    # -------------------------------------------------- carving (soft overlays clipped to the silhouette)
    def _shared(self, color, op, mid):
        """A bounding-box radial fade shared by every plain ellipse of the same colour and strength in the file
        (the opacity is rounded to 0.02 so that the files stay small)."""
        op = min(LEVELS, key=lambda v: abs(v - op))
        cache = getattr(self.art, '_fade_cache', None)
        if cache is None:
            cache = self.art._fade_cache = {}
        key = (color, round(op, 2), mid)
        if key not in cache:
            cache[key] = self.art.rad([(0, color, op), (mid, color, op * .55), (1, color, 0)])
        return cache[key]

    def blob(self, cx, cy, rx, ry, rot=0, color=None, op=.35, mid=.5, clip_to=None):
        """A soft elliptic patch fading to transparent at its edge, clipped to the hand."""
        if self.mode == 'flat':
            return []
        color = color or SHADOW
        el = ellipse_pts(cx, cy, rx, ry, 20, rot)
        region = clip_to or self.pts
        if all(_inside(p, region) for p in el):          # wholly inside the hand: a plain ellipse is enough
            f = self._shared(color, op, mid)
            r = round(rot) % 180
            t = f' transform="rotate({r} {cx:.1f} {cy:.1f})"' if r else ''
            return [f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{f}"{t}/>']
        poly = clip(region, el)
        if len(poly) < 3:
            return []
        if rx * ry < 64:                                  # a small patch cut by the edge: the shared fade is enough
            return [path(poly_d1(poly), self._shared(color, op, mid))]
        t = f'translate({num(cx)} {num(cy)}) rotate({num(rot)}) scale({num(rx)} {num(ry)})'
        fill = self.art.rad([(0, color, op), (mid, color, op * .55), (1, color, 0)], 0, 0, 1, user=True, transform=t)
        return [path(poly_d1(poly), fill)]

    def light_(self, cx, cy, rx, ry, rot=0, op=.4):
        return self.blob(cx, cy, rx, ry, rot, WHITE, op, .45)

    def groove(self, pts, w, op=.35, color=None, step=None, taper=(.25, .25)):
        """A soft shadow along a curve: a chain of overlapping soft ellipses, thinning out at both ends."""
        if self.mode == 'flat':
            return []
        curve = smooth_pts(pts, 12, closed=False) if len(pts) > 2 else [lerp(pts[0], pts[1], i / 12) for i in range(13)]
        # arc length
        acc = [0]
        for i in range(1, len(curve)):
            acc.append(acc[-1] + math.hypot(curve[i][0] - curve[i - 1][0], curve[i][1] - curve[i - 1][1]))
        L = acc[-1]
        step = step or max(self.STEP_MIN, w * self.STEP_K)
        n = max(2, int(L / step))
        out = []

        def at(s):
            for i in range(1, len(acc)):
                if acc[i] >= s:
                    u = (s - acc[i - 1]) / ((acc[i] - acc[i - 1]) or 1)
                    a, b = curve[i - 1], curve[i]
                    return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u), math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
            a, b = curve[-2], curve[-1]
            return b, math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
        for j in range(n + 1):
            u = j / n
            s = u * L
            p, ang = at(s)
            k = 1.0
            if u < taper[0]:
                k = (u / taper[0]) ** .7 if taper[0] else 1
            elif u > 1 - taper[1]:
                k = ((1 - u) / taper[1]) ** .7 if taper[1] else 1
            k = max(k, .15)
            out += self.blob(p[0], p[1], step * 1.1, w / 2 * (.5 + .5 * k), ang, color, op * (.35 + .65 * k) / 1.8, .45)
        return out

    def nail(self, cx, cy, rx, ry, rot=0, op=.9, rim=.5):
        """A small nail: a pale plate fading into the skin at the cuticle, a soft darker rim, a small shine."""
        if self.mode == 'flat':
            return []
        m = self.m
        a = self.art
        out = self.blob(cx + .4, cy + .6, rx * 1.4, ry * 1.3, rot, m['deep'], rim, .62)
        t = f'translate({num(cx)} {num(cy)}) rotate({num(rot)}) scale({num(rx)} {num(ry)})'
        c0, c1 = mix(m['hi'], '#ffffff', .6), mix(m['light'], '#ffd0b8', .4)
        fill = a.rad([(0, c0, op), (.7, c1, op), (.9, c1, op * .6), (1, c1, 0)], -.25, -.3, 1.25, user=True, transform=t)
        out.append(ellipse(cx, cy, rx * 1.02, ry * 1.02, fill, rot=rot))
        sx, sy = cx - rx * .3 * math.cos(math.radians(rot)) + ry * .3 * math.sin(math.radians(rot)), \
            cy - rx * .3 * math.sin(math.radians(rot)) - ry * .3 * math.cos(math.radians(rot))
        out.append(ellipse(sx, sy, rx * .32, ry * .5, a.rad([(0, WHITE, .85), (1, WHITE, 0)]), rot=rot))
        return out


class Lean(Solid):
    """A Solid with sparser grooves (the drawings of the whole set: smaller files, the same softness)."""
    STEP_MIN, STEP_K = 4.2, 1.15


def keep(mode, parts):
    """Things that are not the hand (cuffs, marks): drawn in 'full' and 'flat', not in the shading-only check."""
    return [] if mode == 'shade' else parts


# ===================================================================================================== 👍

def thumbs_a(art, m=M, mode='full'):
    """Side view, cuff on the left: the back of the hand one mass toward the wrist, the thick thumb growing out of
    its top, the four curled fingers stepping down on the right (index biggest and highest, little smallest)."""
    contour = [
        # wrist (left), up the back of the hand into the back of the thumb
        (31, 120), (30.5, 100), (31.5, 80), (32.4, 66), (32.4, 54), (32.2, 42), (32.6, 33), (32.8, 24),
        # the thumb's rounded end, then down its front with a soft dent at the joint
        (35, 14.6), (41.6, 8.4), (50, 8.2), (55, 12.5), (57, 20), (57.2, 28), (57.6, 35), (59.5, 43),
        # the web with the index, the index (big), the middle, the ring, the little finger (small, tucked in)
        (63.5, 49.5), (74, 47.6), (88, 48.6), (98, 52), (103.6, 59), (103.6, 67), (100, 72.6), (95.6, 75.2),
        (101.6, 78.6), (104.2, 85.6), (101.4, 91.8), (96.2, 94.6),
        (100.6, 98), (101.4, 104.4), (98, 109.4), (93, 111.4),
        (96, 114.6), (95, 119.6), (89, 123.4), (76, 125.2), (60, 125.4), (46, 124.4), (36, 122.6)]
    h = Solid(art, contour, m, mode, light=(.46, .42), r=.8)
    out = keep(mode, [contact_shadow(art, 64, 125.5, 44, 2.8, .2)])
    out += h.body()
    # carving: the grooves between the curled fingers (deepest at the front, fading back into the palm)
    for pts, w in (([(96.5, 75), (88, 74.6), (76, 73.4), (63, 71)], 5.6),
                   ([(97, 94.4), (88, 93.8), (76, 92.2), (64, 89.4)], 5.2),
                   ([(94, 111.2), (86, 110.8), (75, 109.2), (65, 106.6)], 4.6)):
        out += h.groove(pts, w, .8, taper=(0, .6))
    # the underside of each finger turning away from the light, just above the next groove
    for x, y, rx, ry in ((92, 70.5, 11, 3.4), (93, 90.4, 9.5, 3), (91, 107.4, 8, 2.6), (86, 120.6, 9, 2.6)):
        out += h.blob(x, y, rx, ry, 4, SHADOW, .26)
    # the heel of the palm: a broad soft shade where the curled fingers meet the back of the hand
    out += h.blob(55, 98, 9, 26, 0, SHADOW, .14)
    # under the thumb: the index wraps under its base (a soft shadow in the web)
    out += h.groove([(40, 55.5), (50, 54.6), (60, 52.4), (66, 50.6)], 4.4, .5, taper=(.55, .3))
    # the thumb: a shade along its front, a soft light along its back, the joint crease
    out += h.groove([(55.6, 14), (56.2, 26), (57, 38), (59, 48)], 6.5, .45, taper=(.3, .3))
    out += h.light_(41, 32, 3.6, 13, -4, .32)
    out += h.groove([(52.5, 33.6), (57, 34.4)], 2.2, .6, taper=(.5, .1))
    # light on the top of each finger (its roundness) and on the front knuckles
    for x, y, rx, ry in ((84, 55.4, 14, 4.2), (88, 81.4, 12, 3.4), (87, 99.6, 10, 3), (85, 115.6, 7, 2.4)):
        out += h.light_(x, y, rx, ry, -2, .45)
    for x, y in ((99.5, 58.5), (101, 82), (98, 100)):
        out += h.light_(x, y, 3, 2.3, 35, .55)
    # the nail on the top-back of the thumb
    out += h.nail(39.6, 17, 3.8, 6.4, 12)
    out += h.glass(hl=.2, dots=.7, rim=.45, edge=.25, hl_size=.7, hl_shift=(-4, -8))
    out += keep(mode, sleeve_side(art, 11, 58, 33, 126))
    return out


# the thumb of the previous 👍 (preview/hands-before/v2), which the owner liked: bent back at the top joint, leaning
# to the left, thick lower segment widening into the hand (the geometry of `Thumb`, variant 'a', in _hands3d)
V2_THUMB = Thumb(back=-1, dent=.9, **THUMBS_UP['a'])


def thumb_soft(h, th, nail=4.2):
    """The details of a `Thumb` as soft overlays inside the hand's one outline: a shade along its front side, a soft
    light along its back, a short soft crease across the joint (front), a soft light on the knuckle, and the nail seen
    from the side: a pale curved band along the back edge of the tip, its inner edge softened by a faint shade."""
    m = h.m
    out = []
    w = th.wj
    out += h.groove(th.line(.12, .97, -th.back, w * .2, 10), w * .42, .5, taper=(.3, .25))      # shade side
    out += h.groove(th.line(.18, .9, th.back, w * .3, 10), w * .26, .5, color=WHITE, taper=(.35, .35))  # light side
    f = -th.back
    out += h.groove([th.point(.5, f, .4), th.point(.5, f, w * .28), th.point(.52, f, w * .46)], 2.4, .75,
                    taper=(.15, .6))                                                               # joint crease
    kx, ky = th.point(.5, th.back, 2.6)
    out += h.light_(kx, ky, 3.4, 2, math.degrees(math.atan2(*th.tangent(.5)[::-1])), .4)            # knuckle
    if h.mode == 'flat' or not nail:
        return out
    # the side nail (as in thumb_details() of _hands3d): the back edge of the distal segment, rounded over the cap,
    # each point moved inwards by the thickness of the nail
    (px, py), (nx, ny), (ux, uy) = th.at(1), th.normal(1), th.tangent(1)
    hb = th.half(1, th.back)
    outer, inward = [], []
    for t in (.62, .68, .74, .8, .86, .92, .97):
        x, y = th.point(t, th.back, .7)
        ax, ay = th.at(t)
        L = math.hypot(ax - x, ay - y) or 1
        outer.append((x, y))
        inward.append(((ax - x) / L, (ay - y) / L))
    for a in (15, 32, 48):
        r = math.radians(a)
        k = th.back * (hb - .7) * math.cos(r)
        x, y = px + nx * k + ux * (hb - .7) * th.capk * math.sin(r), py + ny * k + uy * (hb - .7) * th.capk * math.sin(r)
        L = math.hypot(px - x, py - y) or 1
        outer.append((x, y))
        inward.append(((px - x) / L, (py - y) / L))
    n = len(outer)
    inner = []
    for i, ((x, y), (dx, dy)) in enumerate(zip(outer, inward)):
        u = i / (n - 1)
        k = nail * min(1, (u + .04) / .16) ** .5 * (1 - .55 * u)
        inner.append((x + dx * k, y + dy * k))
    if h.mode == 'full':
        band = outer + inner[::-1]
        c0, c1 = mix(m['hi'], '#ffffff', .65), mix(m['light'], '#ffc8b0', .45)
        out.append(path(smooth_d(band, k=.8), h.art.lin([(0, c0, .95), (1, c1, .9)])))
    out += h.groove(inner[:-1], 2.6, .9, color=m['deep'], taper=(.15, .25))                       # its inner edge
    out += h.groove(outer[2:6], 1.4, .8, color=WHITE, taper=(.3, .3))                             # its shine
    return out


def thumbs_a2(art, m=M, mode='full', down=False):
    """Variant a with the thumb of the previous version (the owner's choice): the same single-solid fist, curled
    fingers and cuff on the left; the thumb's outline (bent back at the top joint, leaning left, thick lower segment
    widening into the hand) is part of the hand's one outline, its details are soft overlays.
    down=True: 👎, the same right hand turned upside down (not mirrored): the solid is drawn turned by 180 degrees
    with its light and glass placed so that they still come from the top left of the page, the lights of the
    curled fingers on their (now upper) other side, the cuff on the right."""
    th = V2_THUMB
    contour = ([(31, 120), (30.5, 100), (31.2, 80), (31, 66)] + th.edge_back(.06) + th.cap() + th.edge_front(.22)
               + [(68, 48.4), (76, 47.6), (88, 48.6), (98, 52), (103.6, 59), (103.6, 67), (100, 72.6), (95.6, 75.2),
                  (101.6, 78.6), (104.2, 85.6), (101.4, 91.8), (96.2, 94.6),
                  (100.6, 98), (101.4, 104.4), (98, 109.4), (93, 111.4),
                  (96, 114.6), (95, 119.6), (89, 123.4), (76, 125.2), (60, 125.4), (46, 124.4), (36, 122.6)])
    h = Solid(art, contour, m, mode, light=(.54, .5) if down else (.46, .44), r=.8)
    out = [] if down else keep(mode, [contact_shadow(art, 64, 125.5, 44, 2.8, .2)])
    out += h.body()
    for pts, w in (([(96.5, 75), (88, 74.6), (76, 73.4), (63, 71)], 5.6),
                   ([(97, 94.4), (88, 93.8), (76, 92.2), (64, 89.4)], 5.2),
                   ([(94, 111.2), (86, 110.8), (75, 109.2), (65, 106.6)], 4.6)):
        out += h.groove(pts, w, .8, taper=(0, .6))
    if down:     # the underside of each finger is now its upper side: lit; the shade goes on the other side
        for x, y, rx, ry in ((92, 70.5, 11, 3.4), (93, 90.4, 9.5, 3), (91, 107.4, 8, 2.6), (86, 120.6, 9, 2.6)):
            out += h.light_(x, y, rx, ry, 4, .4)
        for x, y, rx, ry in ((84, 81.4, 12, 3.4), (85, 99.6, 10, 3), (83, 115.6, 7, 2.4)):
            out += h.blob(x, y, rx, ry, -2, SHADOW, .18)
        out += h.blob(55, 98, 9, 26, 0, SHADOW, .1)
    else:
        for x, y, rx, ry in ((92, 70.5, 11, 3.4), (93, 90.4, 9.5, 3), (91, 107.4, 8, 2.6), (86, 120.6, 9, 2.6)):
            out += h.blob(x, y, rx, ry, 4, SHADOW, .26)
        out += h.blob(55, 98, 9, 26, 0, SHADOW, .14)
    # the crease at the base of the thumb, where the index wraps under it
    out += h.groove([(38, 57), (48, 56.4), (58, 54), (67, 50.6)], 4.4, .55, taper=(.5, .3))
    out += thumb_soft(h, th)
    if not down:
        for x, y, rx, ry in ((84, 55.4, 14, 4.2), (88, 81.4, 12, 3.4), (87, 99.6, 10, 3), (85, 115.6, 7, 2.4)):
            out += h.light_(x, y, rx, ry, -2, .45)
        for x, y in ((99.5, 58.5), (101, 82), (98, 100)):
            out += h.light_(x, y, 3, 2.3, 35, .55)
    else:
        for x, y in ((100, 69), (101, 88), (98.5, 105.5)):
            out += h.light_(x, y, 3, 2.3, -35, .5)
    from sets3d._hands_pose import cuff             # the shared matte cuff (imported here: _hands_pose imports us)
    if down:
        out += h.glass(hl=.12, dots=0, rim=.45, edge=.25, hl_size=.7, hl_shift=(4, 8), light=(1, 1))
        return [group(out, 'rotate(180 64 64)'), keep(mode, cuff(art, 95.4, 35, 1, 0, 27, 32.6))]
    out += h.glass(hl=.12, dots=.7, rim=.45, edge=.25, hl_size=.7, hl_shift=(-4, -8))
    out += keep(mode, cuff(art, 32.6, 93, -1, 0, 27, 32.6))
    return out


def sleeve_side_r(art, x0, y0, x1, y1, color='#4f86e8'):
    """The cuff of sleeve_side() on the right of a hand (👎): the same fabric, its crease on the hand's side."""
    c = ramp(color)
    h = y1 - y0
    pts = [(x1 - 1, y0 + 1), (x1 + 1, y0 + h * .5), (x1 - 1, y1 - 1), (x0 + 1.5, y1 - 1), (x0 - .6, y0 + h * .7),
           (x0 - 1.2, y0 + h * .35), (x0 + 1.5, y0 + 1.2), (x1 - 6, y0 - .8)]
    out = [path(smooth_d(pts, k=.8), art.ball(c, .3, .25, .95, rich=True)),
           glass(art, smooth_pts(pts, 6), lighter(color, .4), hl=.35, dots=0, edge=.35, rich=True)]
    out += crease(art, [(x0 + 6, y0 + 6), (x0 + 4.5, y0 + h * .5), (x0 + 6, y1 - 6)], 1.6, deeper(color, .4), .35)
    return out


def thumbs_b(art, m=M, mode='full'):
    """Three-quarter view, the arm coming from below (cuff at the bottom): a compact fist, the curled fingers seen
    more from the front (shorter rows), the thumb leaning a little back; the whole hand tilted."""
    contour = [
        (46, 128), (40, 112), (33, 100), (28.6, 86), (27.6, 72), (28.4, 60), (28.6, 48), (28.6, 37), (28.6, 27),
        (30.4, 17), (36.6, 9.6), (45.6, 9), (51.4, 13.4), (53.6, 22), (53.4, 30), (54.2, 37.4), (56.8, 44.6),
        (61.6, 49), (72, 46.4), (85, 46.6), (95.4, 49.6), (101.8, 56), (102, 63.4), (98.4, 68.8), (93.6, 71),
        (99.6, 74.6), (101.8, 81), (98.8, 86.8), (93.2, 89),
        (97.2, 92.6), (97.2, 98.4), (93.2, 102.6), (88, 104),
        (90.4, 107.4), (88.8, 112), (82, 115), (76, 117), (74, 128)]
    h = Solid(art, contour, m, mode, light=(.46, .42), r=.8)
    out = h.body()
    for pts, w in (([(93, 71), (86, 70.8), (78, 69.6), (70, 67)], 5.4),
                   ([(92.6, 89), (85, 88.6), (77, 87), (70, 84.4)], 5),
                   ([(87.6, 104), (81, 103.6), (74, 102), (68, 99.4)], 4.4)):
        out += h.groove(pts, w, .8, taper=(0, .6))
    for x, y, rx, ry in ((88, 66.4, 10, 3.4), (89, 85, 8.6, 3), (86, 100.2, 7.4, 2.6), (80, 112.6, 8, 2.6)):
        out += h.blob(x, y, rx, ry, 4, SHADOW, .26)
    # the side of the palm under the fingers, turning away from the light
    out += h.blob(60, 100, 10, 20, 10, SHADOW, .16)
    out += h.groove([(36, 54.6), (46, 53.4), (56, 51.4), (63, 49.4)], 4.4, .5, taper=(.55, .3))
    out += h.groove([(52, 14.6), (52.8, 26), (54, 38), (57, 46)], 6.4, .45, taper=(.3, .3))
    out += h.light_(37, 33, 3.4, 13, -2, .32)
    out += h.groove([(49, 34), (53.6, 34.8)], 2.2, .6, taper=(.5, .1))
    for x, y, rx, ry in ((82, 53.6, 12, 4), (86, 77, 10, 3.2), (84, 95, 8.4, 2.8), (80, 109, 6, 2.2)):
        out += h.light_(x, y, rx, ry, -2, .45)
    for x, y in ((97.6, 56.6), (98, 78), (94, 95)):
        out += h.light_(x, y, 3, 2.3, 35, .55)
    out += h.nail(36.6, 17.4, 3.8, 6.4, 8)
    out += h.glass(hl=.2, dots=.7, rim=.45, edge=.25, hl_size=.7, hl_shift=(-4, -8))
    out += keep(mode, sleeve(art, 34, 108, 82, 132, tilt=-2))
    return [group(out, 'rotate(-8 64 70) translate(4 -2)')]


def thumbs_c(art, m=M, mode='full'):
    """The back of the hand toward the viewer, tilted with energy, no cuff (a short rounded wrist): the four big
    knuckles of the back of the hand catch the light in a row, the curled fingers step down on the right, the chunky
    thumb bends back at the joint and shows its nail."""
    contour = [
        # the wrist (a soft rounded end at the bottom left)
        (19, 131), (22.4, 112), (27, 96), (29.4, 82), (31.4, 70),
        # up the back into the thumb, which bends back at the joint
        (33, 58), (33.4, 48), (31.6, 38), (29.4, 28), (29.6, 18), (34, 10.4), (42, 7.6), (49.6, 10.4),
        (53, 17.6), (54, 26), (56.4, 34), (60, 42),
        # the web, then the fingers stepping down
        (65, 48.4), (76, 47), (89, 48.8), (98.6, 53.6), (103.4, 61), (102.6, 68.4), (98, 73), (93.8, 74.4),
        (99.4, 78.4), (101.6, 85.4), (98.6, 91.6), (93.4, 93.4),
        (97, 97), (97, 103.2), (93, 107.6), (87.6, 108.8),
        (89.6, 112.2), (87.4, 117.2), (79, 120), (64, 120.6), (52, 123), (46, 131)]
    h = Solid(art, contour, m, mode, light=(.48, .42), r=.8)
    out = h.body()
    for pts, w in (([(93.4, 74.4), (85, 74), (75, 72.4), (66, 69)], 5.4),
                   ([(93, 93.4), (85, 93), (75, 91), (66, 87.6)], 5),
                   ([(87.4, 108.8), (80, 108.4), (71, 106.4), (63, 103)], 4.4)):
        out += h.groove(pts, w, .8, taper=(0, .6))
    for x, y, rx, ry in ((90, 70, 10, 3.4), (90, 89.4, 9, 3), (85, 105, 7.4, 2.6), (78, 116.4, 9, 2.6)):
        out += h.blob(x, y, rx, ry, 4, SHADOW, .26)
    # the back of the hand: the row of big knuckles (MCP) catching the light, a soft valley behind them
    for x, y in ((66, 57), (64.6, 77), (62.6, 94), (60, 108)):
        out += h.light_(x, y, 4.6, 6, 8, .42)
    out += h.groove([(56, 56), (54, 78), (51, 100), (48, 116)], 9, .22, taper=(.3, .3))
    # the web under the thumb and the thumb's own volume
    out += h.groove([(38, 55), (50, 54), (60, 51.4), (67, 49)], 4.4, .5, taper=(.55, .3))
    out += h.groove([(52.4, 18), (54.4, 30), (58, 42)], 6.4, .45, taper=(.3, .3))
    out += h.light_(37, 34, 3.4, 12, -14, .32)
    out += h.groove([(50.6, 30.6), (55, 31.6)], 2.2, .6, taper=(.5, .1))     # the joint crease
    for x, y, rx, ry in ((84, 56, 13, 4), (87, 81.6, 10.6, 3.2), (85, 99.4, 8.6, 2.8), (80, 113, 6.4, 2.2)):
        out += h.light_(x, y, rx, ry, -2, .45)
    # the nail, seen nearly from the front on the end of the thumb
    out += h.nail(40.4, 15.6, 5.4, 6.4, -14)
    out += h.glass(hl=.2, dots=.7, rim=.45, edge=.25, hl_size=.7, hl_shift=(-4, -8))
    return [group(out, 'rotate(8 64 70) translate(2 0)')]


# ===================================================================================================== 🙏
#
# Pressed palms are ONE thin slab: the palms flat together, all five fingers of each hand on the matching fingers of
# the other (index on index...), the thumbs on the side nearest the body, the wrists together. The previous attempts
# (two mirrored tapered palms side by side, wrists apart) are in preview/hands-before/v3.

from sets3d._hands3d import tone  # noqa: E402  (a colour helper: the skin ramp a tone lighter or deeper)


def _rot(pts, ang, c=(64, 70)):
    a = math.radians(ang)
    ca, sa = math.cos(a), math.sin(a)
    return [(c[0] + (x - c[0]) * ca - (y - c[1]) * sa, c[1] + (x - c[0]) * sa + (y - c[1]) * ca) for x, y in pts]


# The near hand seen from the side (upright, local coordinates): the back of the hand to the viewer, the thumb along
# the front (left) edge pointing up with its fleshy base at the wrist, the four fingers side by side (index at the
# front, then middle, ring, little), slightly apart at the tips, the knuckle of the little finger on the back edge.
SIDE_HAND = [
    (51, 132), (47.6, 118), (44.2, 106), (42.6, 94), (42.4, 82), (43.4, 71), (45, 62.6),      # thenar, thumb (front)
    (47.4, 57), (50.6, 55), (52.6, 55.4),                                                     # the thumb's end
    (52, 47), (52.2, 36), (53.2, 26.6), (55.2, 21), (57.8, 19.4), (59.4, 19.8),               # index finger
    (60.2, 14), (62.2, 8.6), (65.4, 6.6), (68.6, 8), (70.2, 11.6),                            # middle finger
    (72.2, 12.6), (74.6, 15.6), (75.8, 20.6),                                                 # ring finger
    (77.6, 23.4), (79.8, 28.4), (80.8, 35), (81.4, 47), (82.6, 58), (84.4, 66),               # little finger
    (84.2, 78), (82.4, 92), (80, 104), (78.6, 118), (78.4, 132)]                              # back edge, wrist
SIDE_GROOVES = [[(59.4, 20.4), (59, 33), (58.8, 46), (58.8, 54)], [(70.2, 12.4), (68, 26), (67.4, 40), (67.2, 54)],
                [(76, 21.6), (75.2, 34), (75, 46), (75, 56)]]
SIDE_THUMB = [(52.8, 55.4), (53.4, 64), (53.2, 76), (52, 88), (49.4, 100), (47, 110)]


def _praying_side(art, m, mode, ang=10, far_shift=(-3.6, -2.6), far_tone=.55, squeeze=1.0, show_far_thumb=False,
                  marks=True):
    """Side view (like Dürer's "Praying Hands"): the near hand whole, the far hand only as a darker thin edge
    (its fingertips and thumb peek past the near outline at the top and the front); the slab tilted by `ang`, the
    wrists going down and back into one sleeve cut diagonally. squeeze < 1 turns it towards three-quarter."""
    def L(pts, dx=0.0, dy=0.0):
        pts = [(64 + (x - 64) * squeeze + dx, y + dy) for x, y in pts]
        return _rot(pts, ang)

    def p(x, y, dx=0.0, dy=0.0):
        return L([(x, y)], dx, dy)[0]
    out = []
    # the far hand: the same hand a hair up and toward the front, a tone deeper (only its edge shows)
    fx, fy = far_shift
    far = Solid(art, L(SIDE_HAND, fx, fy), tone(m, far_tone), mode, light=(.4, .3), r=.85)
    out += far.body()
    if show_far_thumb:
        out += far.groove(L([(52.8, 56), (53.4, 66), (53, 80)], fx, fy), 4, .5, taper=(.2, .5))
    # the shadow of the near hand on the far one, along the near outline
    near_pts = L(SIDE_HAND)
    ring = smooth_pts(near_pts, 3)
    out += far.groove([(x - .6, y - .4) for x, y in ring] + ring[:1], 3.6, .7, taper=(0, 0), step=3)
    out += far.glass(hl=0, dots=0, rim=.3, edge=.2)
    # the near hand
    h = Solid(art, near_pts, m, mode, light=(.44, .36), r=.85)
    out += h.body()
    for g in SIDE_GROOVES:                                       # between the fingers, fading at the knuckles
        out += h.groove(L(g), 3.6, .6, taper=(.1, .55))
    out += h.groove(L(SIDE_THUMB), 5.4, .7, taper=(.1, .45))     # the thumb lying along the front edge
    out += h.light_(*p(47.6, 82), 3.4, 18, ang, .36)             # light along the thumb
    out += h.nail(*p(48.4, 60.6), 2.2, 3.6, ang + 10)            # its nail, seen from the side
    for x, y in ((55.6, 60), (63, 59), (70.6, 60), (78, 64)):    # the knuckles of the back of the hand
        out += h.light_(*p(x, y), 4.4, 3.4, ang, .26)
    for x, y, ry in ((55.8, 36, 9), (63.6, 30, 11), (71.6, 34, 9), (78.6, 42, 8)):   # light along each finger
        out += h.light_(*p(x, y), 1.8, ry, ang, .3)
    out += h.blob(*p(70, 96), 10, 18, ang, SHADOW, .14)          # the back of the hand turning away from the light
    out += h.glass(hl=.2, dots=.6, rim=.45, edge=.25, hl_size=.7)
    # one sleeve over both wrists, cut diagonally with the forearms
    out += keep(mode, [group(sleeve(art, 40, 112, 88, 136, tilt=0), f'rotate({num(ang)} 64 70)')])
    if marks:
        for a in (-150, -126, -40, -16):
            p0, p1 = polar(66, 60, 50, a), polar(66, 60, 58, a)
            out += keep(mode, crease(art, [p0, p1], 4.2, '#ffb52e', 1, soft=False))
    return out


def praying_a(art, m=M, mode='full'):
    """Side profile, like Dürer's "Praying Hands": one tall slightly tilted blade with the thumb bump at the front."""
    return _praying_side(art, m, mode, far_shift=(-4.4, -3.4), show_far_thumb=True)


def praying_a2(art, m=M, mode='full', ang=10):
    """Variant a (the owner's pick: the side profile) with real volume and more of the far hand showing.
    The same pose and angle. The near hand is shaded as a rounded mass (the back of the hand lit from the top left,
    turning into shade toward the palm side and the bottom right), each finger a rounded cylinder seen from the side
    (a light band on its lit edge, a darker edge where it turns away, grooves deepening toward the knuckles), soft
    knuckle bumps, the thumb a rounded volume in front with a contact shadow on the palm, the wrist a cylinder into a
    sleeve with fabric volume. The far hand is two tones deeper and peeks further past the near outline at the top
    and the front edge, with a soft occlusion shadow where the hands meet, so it reads as two hands even at 20 px."""
    def L(pts, dx=0.0, dy=0.0):
        return _rot([(x + dx, y + dy) for x, y in pts], ang)

    def p(x, y, dx=0.0, dy=0.0):
        return L([(x, y)], dx, dy)[0]
    hand = [(x, min(y, 121)) for x, y in SIDE_HAND]                # the wrists end inside the sleeve
    out = keep(mode, [contact_shadow(art, 66, 126.2, 30, 2.6, .24)])
    # ---- the far hand: up and toward the front, two tones deeper; only its fingertips, front edge and thumb show
    fx, fy = -7.4, -6.2
    mf = tone(tone(m, 1), .35)
    far = Solid(art, L(hand, fx, fy), mf, mode, light=(.36, .26), r=.8)
    out += far.body()
    out += far.groove(L([(52.8, 56), (53.4, 66), (53.2, 82), (51.4, 96)], fx, fy), 5, .6, taper=(.15, .5))  # its thumb
    out += far.light_(*p(46.6, 80, fx, fy), 2.6, 16, ang, .3)
    near_pts = L(hand)
    ring = smooth_pts(near_pts, 3)
    far_pts = L(hand, fx, fy)
    run = []
    for x, y in ring + ring[:1]:                                   # occlusion, only where the far hand shows
        if _inside((x - 3, y - 3), far_pts) and not _inside((x - 3, y - 3), near_pts):
            run.append((x - 1, y - .8))
        elif run:
            if len(run) > 2:
                out += far.groove(run, 6, .9, taper=(0, 0), step=6)
            run = []
    if len(run) > 2:
        out += far.groove(run, 6, .9, taper=(0, 0), step=6)
    out += far.glass(hl=0, dots=0, rim=.35, edge=0)
    # ---- the near hand: one outline, one gradient with more contrast (a rounded mass)
    h = Solid(art, near_pts, m, mode, light=(.38, .3), r=.78)
    out += h.body()
    # the back of the hand turns away toward the little-finger side and the bottom right
    out += h.groove(L([(83.4, 30), (84.6, 50), (85.6, 66), (85, 84), (82.6, 100), (80, 116)]), 9, .5, taper=(.25, .1),
                    step=10)
    out += h.blob(*p(74, 100), 12, 22, ang, SHADOW, .2)
    # the fingers as cylinders: a light band along each lit (front) edge, a shade on the edge that turns away; the
    # grooves between them deepen toward the knuckles
    for g in SIDE_GROOVES:
        out += h.groove(L(g), 4.2, .75, taper=(.45, .15), step=4.6)
    for (x0, y0), (x1, y1) in (((53.6, 30), (53.8, 52)), ((61.4, 18), (60.6, 50)), ((69.8, 22), (68.8, 50)),
                               ((77.2, 30), (76.8, 52))):
        a = math.degrees(math.atan2(y1 - y0, x1 - x0)) - 90 + ang
        out += h.light_(*p((x0 + x1) / 2, (y0 + y1) / 2), 1.5, math.hypot(x1 - x0, y1 - y0) / 2, a, .5)
    # the knuckles: soft bumps (a light on top, a soft shade below each)
    for x, y in ((56, 59.6), (63.4, 58.6), (71, 59.6), (78.4, 63.4)):
        out += h.light_(*p(x, y), 4, 3, ang - 20, .34)
        out += h.blob(*p(x + .8, y + 5.4), 4, 2.4, ang, SHADOW, .16)
    # the thumb: a rounded volume in front (light along it, its own shade on the inner side) and its contact shadow
    # on the palm it rests on
    out += h.groove(L(SIDE_THUMB), 7, .85, taper=(.08, .4))
    out += h.groove(L([(51.4, 64), (51.2, 78), (49.8, 92), (47.4, 104)]), 3.6, .35, taper=(.2, .4))
    out += h.light_(*p(47, 80), 3.4, 17, ang, .5)
    out += h.light_(*p(48.2, 58.2), 2.6, 2, ang, .45)                                   # its rounded end
    out += h.nail(*p(48.4, 60.6), 2.2, 3.6, ang + 10)
    # the wrist: a cylinder going into the sleeve
    out += h.groove(L([(49, 104), (63, 108), (78, 106)]), 7, .3, taper=(.3, .3))
    out += h.light_(*p(55, 96), 5, 12, ang, .25)
    out += h.glass(hl=.24, dots=.7, rim=.5, edge=.25, hl_size=.7)
    # ---- one sleeve over both wrists, with fabric volume, and the soft shadow of the wrist on it
    sl = sleeve(art, 39, 108, 89, 124, tilt=0)
    if mode == 'full':
        sl.append(ellipse(65, 110.6, 20, 3.6, art.fade('#16306e', .42)))
    out += keep(mode, [group(sl, f'rotate({num(ang)} 64 70)')])
    for a in (-150, -126, -40, -16):
        p0, p1 = polar(66, 60, 50, a), polar(66, 60, 58, a)
        out += mark('rays', keep(mode, crease(art, [p0, p1], 4.2, '#ffb52e', 1, soft=False)))
    return out


def praying_c(art, m=M, mode='full'):
    """Three-quarter, between the side and the front: the near hand narrower (turned), the far hand showing more of
    its fingertips and its thumb beside the near one, at the front."""
    return _praying_side(art, m, mode, ang=6, far_shift=(-8.6, -3.4), far_tone=.45, squeeze=.86, show_far_thumb=True)


# The first-person view (as the praying person sees them): the left hand, from the shared tip down the join (x 64)
FRONT_HAND = [
    (64.8, 131), (52.6, 130), (45.4, 124), (39.6, 112), (38.2, 99),                           # wrist, thenar mound
    (40.4, 85), (43.6, 71), (46.6, 57), (49, 45.4),                                           # the index, outer side
    (50.8, 38.4), (52.4, 34.8), (54.6, 33.2), (56, 33.4),                                     # index fingertip
    (56.4, 28.4), (57.6, 24.2), (59.6, 22.2), (60.6, 22.4),                                   # middle finger
    (61, 18.8), (62.4, 16.2), (64, 15.4), (65.4, 16), (65.8, 18.4),                           # ring finger (the tip)
    (64.8, 24), (64.8, 40), (64.8, 90)]                                                                   # the join (overlaps)


def praying_b(art, m=M, mode='full'):
    """First-person front view: the two thumbs side by side in front, parallel and touching, their nails near the top;
    behind and above them the index fingers rise touching, the middle fingers peek above them, narrower, up to the
    shared tip; the outer edges are the index fingers' sides curving out to the thenar mounds; the wrists together."""
    out = []
    for side in (1, -1):                       # the right hand first (a tone deeper, turned from the light)
        left = side == -1
        X = (lambda pts: pts) if left else (lambda pts: [(128 - x, y) for x, y in pts])
        contour = X(FRONT_HAND)
        if not left:
            contour = contour[::-1]
        h = Solid(art, contour, m if left else tone(m, .35), mode, light=(.56, .34) if left else (.3, .34), r=.85)
        out += h.body()
        # the index fingertip in front of the middle finger: a soft shadow just above it
        for (x, y), (x2, y2) in (((56, 34), (59, 52)), ((60.6, 23), (62, 40))):
            out += h.groove(X([(x, y), ((x + x2) / 2, (y + y2) / 2), (x2, y2)]), 2.8, .45, taper=(.05, .6))
        # the thumb in front: its rounded end under the index, a soft shade along its outer side down to the mound
        out += h.groove(X([(64, 58.6), (59.4, 59.2), (55, 63.6), (53.4, 74), (52.4, 88), (49.4, 102), (45, 114)]),
                        6, .8, taper=(.06, .45))
        out += h.light_(*X([(58.8, 84)])[0], 4.6, 22, 4 if left else -4, .42 if left else .28)
        out += h.nail(*X([(59.4, 64.4)])[0], 2.2, 3.4, 0, op=.6, rim=.2)
        out += h.light_(*X([(48, 60)])[0], 2.4, 14, 15 if left else -15, .3)               # along the index
        out += h.glass(hl=.2 if left else .08, dots=.6 if left else 0, rim=.45 if left else .25, edge=.25, hl_size=.7)
    # the join: a soft shadow line from the tip to the wrists
    j = Solid(art, [(min(x, 64), y) for x, y in FRONT_HAND] + [(max(128 - x, 64), y) for x, y in FRONT_HAND[::-1]],
              m, mode)
    out += j.groove([(64, 13), (64, 40), (64, 60)], 3, .6, taper=(.1, .1))
    out += j.groove([(64, 70), (64, 100), (64, 128)], 2.6, .5, taper=(.1, .2))
    out += keep(mode, sleeve(art, 42, 114, 86, 136))
    for a in (-154, -128, -52, -26):
        p0, p1 = polar(64, 62, 50, a), polar(64, 62, 58, a)
        out += keep(mode, crease(art, [p0, p1], 4.2, '#ffb52e', 1, soft=False))
    return out


# ===================================================================================================== 🤔

FACE_PTS = circle_pts(64, 64, 58, 96)


def _think_face(art):
    """B's thinking face without its hand (unchanged, from _faces3d)."""
    from sets3d._faces3d import thinking_face
    return thinking_face(art)


def _face_groove(h, pts, w, op, taper=(.2, .2), step=None):
    save = h.pts
    h.pts = FACE_PTS
    out = h.groove(pts, w, op, color='#b5600a', taper=taper, step=step)
    h.pts = save
    return out


def _face_blob(h, cx, cy, rx, ry, rot, op):
    return h.blob(cx, cy, rx, ry, rot, '#b5600a', op, .5, clip_to=FACE_PTS)


def _think(art, m, mode, contour, face_shadow, body):
    """The thinking face with one hand: the face, the soft shadow of the hand on it, the hand as one solid, its
    carving (`body(h)` returns the overlays)."""
    h = Solid(art, contour, tone(m, .4), mode, light=(.46, .4), r=.72)
    out = keep(mode, _think_face(art)) if mode != 'flat' else [circle(64, 64, 58, '#ffd54a')]
    if mode == 'full':
        # the soft shadow of the whole hand on the face (down right, away from the light) and a fainter contact
        # shade all round it, both clipped to the face: the hand reads as a separate solid in front of it
        ring = smooth_pts(contour, 4)
        ring = ring + ring[:2]
        out += _face_groove(h, [(x + 2.6, y + 3.4) for x, y in ring], 7, .8, taper=(0, 0), step=7)
        out += _face_groove(h, [(x + .3, y + .5) for x, y in ring], 3.6, .75, taper=(0, 0), step=4.4)
        for kind, *a in face_shadow:
            out += _face_groove(h, *a) if kind == 'g' else _face_blob(h, *a)
    out += h.body()
    out += body(h)
    out += h.glass(hl=.18, dots=0, rim=.2, edge=.2, hl_size=.6, hl_shift=(10, 16))
    return out


def _think_side(art, m, mode, flip=False, dx=0.0, dy=0.0):
    """The hand of variants a (bottom left) and b (the same hand mirrored to the bottom right, under the smirk):
    a loose fist under the chin that leaves the round face (which makes the silhouette), the index finger extended
    up along the cheek, a short thumb under the chin, the curled fingers stepping down toward the chin.
    flip mirrors the geometry, not the light (which stays at the top left)."""
    def P(pts):
        return [((128 - x if flip else x) + dx, y + dy) for x, y in pts]

    def p(x, y):
        return P([(x, y)])[0]
    contour = P([
        (33.4, 62.6), (29, 65.6), (27.2, 72), (28, 82), (30.2, 92),                 # the index, its back edge
        (27, 101), (25.6, 112), (29.4, 121), (38, 126), (51, 126.4), (61, 123.4),   # the back of the fist
        (65.4, 119.6), (63.6, 116.2),                                               # the little finger
        (67.6, 113), (68.4, 107.6), (65.4, 104.4),                                  # the ring finger
        (69.6, 101.2), (71, 96.4), (72.4, 93.6),                                    # the middle finger
        (76.4, 91), (78.6, 87.4), (77.6, 83.6), (73.6, 82.2), (67, 83.4),           # the short thumb under the chin
        (59, 85.6), (52, 87.6), (46, 86.6),                                         # the web up to the index
        (42.6, 80), (40.4, 71), (37.8, 64.6)])
    if flip:
        contour = contour[::-1]
        face = [('g', P([(26, 64), (24, 76), (21, 86)]), 7, .55), ('g', P([(60, 90), (72, 91), (81, 87.6)]), 7, .7),
                ('b', *p(68, 108), 14, 14, 0, .5)]
    else:
        face = [('g', [(40, 64), (44.6, 76), (48, 86)], 8, .7), ('g', [(60, 90), (72, 91), (81, 87.6)], 7, .7),
                ('b', 68, 108, 14, 14, 0, .5)]

    def body(h):
        out = []
        # the curled fingers: soft grooves from the notches back into the fist
        for pts, w in (([(65.4, 104.4), (57, 104.6), (47, 103.6), (38, 101.4)], 4.6),
                       ([(63.6, 116.2), (56, 116.4), (47, 115.4)], 4)):
            out += h.groove(P(pts), w, .75, taper=(0, .6))
        for x, y, rx, ry in ((60, 101.2, 9, 2.8), (59, 113, 8, 2.6), (55, 123, 9, 2.4)):
            out += h.blob(*p(x, y), rx, ry, 0, SHADOW, .24)
        # the thumb lies over the middle finger: its soft shadow; the shade side of the index
        out += h.groove(P([(76, 90.4), (70, 92.6), (61, 92.8), (51, 91.6)]), 4.6, .6, taper=(.2, .5))
        if flip:
            out += h.groove(P([(29.6, 68), (29, 78), (31, 88)]), 5.6, .45, taper=(.3, .3))
        else:
            out += h.groove([(40, 66), (42.4, 76), (45, 86)], 5.6, .5, taper=(.3, .3))
        for x, y, rx, ry in ((54, 97.4, 10, 2.8), (55, 108.4, 9, 2.6), (52, 119, 7, 2.2), (68, 86.4, 6, 2)):
            out += h.light_(*p(x, y), rx, ry, 0, .42)
        for x, y in ((66, 97), (64, 108)):
            out += h.light_(*p(x, y), 2.6, 2, -35 if flip else 35, .5)
        out += h.groove(P([(30.6, 95), (36, 96), (42, 94.4)]), 3, .3, taper=(.4, .4))  # the knuckle crease of the index
        out += h.nail(*p(33.6, 67.6), 3.4, 4.6, 12 if flip else -12)
        out += h.nail(*p(75.2, 85.4), 2.6, 2.2, 8 if flip else -8)
        return out
    return _think(art, m, mode, contour, face, body)


def thinking_a(art, m=M, mode='full'):
    """The hand at the bottom left: the index finger up along the left cheek, the thumb under the chin."""
    return _think_side(art, m, mode)


def thinking_b(art, m=M, mode='full'):
    """The same pose on the other side: the hand at the bottom right under the smirk, the index finger up along the
    right cheek, the thumb under the chin pointing to its middle."""
    return _think_side(art, m, mode, flip=True, dx=2, dy=4)


def thinking_c(art, m=M, mode='full'):
    """The back of the hand to the viewer, like a "number one" under the chin: the index finger straight up along
    the cheek, the knuckles of the other three fingers in a row on top of the fist, the curled fingers showing as
    rounded ends along its bottom edge; the thumb is hidden behind."""
    contour = [
        (34.6, 67.4), (38.6, 64.4), (42.8, 66.4), (45, 74), (47, 86), (49, 95),        # the index (tip, right edge)
        (52.6, 94.4), (57, 93.4), (61.6, 94.6), (65, 95.2), (69.6, 94.8), (73.6, 96.2),  # knuckles: middle, ring
        (77, 97.4), (81.4, 98.6), (84.6, 102.6), (85.4, 109.6), (84, 116.4),           # little knuckle, right side
        (81.6, 121.6), (77.6, 121.8),                                                  # little finger end
        (74.6, 125), (69.6, 126.4), (66, 125.4),                                       # ring finger end
        (62.4, 127.4), (56.6, 128.2), (52.6, 126.6),                                   # middle finger end
        (46, 127), (38.6, 124.8), (33.6, 117.4), (32.6, 106), (32.8, 96), (32.4, 84), (32.8, 74)]

    def body(h):
        out = []
        for pts, w in (([(77.6, 122), (76.4, 112), (75, 103)], 4.2), ([(66, 125.6), (65.6, 114), (65.4, 103)], 4.4),
                       ([(52.6, 126.8), (52.8, 115), (52, 104)], 4.4)):
            out += h.groove(pts, w, .7, taper=(0, .6))
        out += h.groove([(33.6, 102), (40, 104), (49, 101)], 4, .35, taper=(.3, .3))     # the base of the index
        out += h.groove([(44, 74), (46, 86), (48.6, 96)], 5, .5, taper=(.3, .3))          # along the index
        for x, y, rx, ry in ((57.4, 98, 4, 3), (68, 99, 3.6, 2.8), (78.4, 101.6, 3.2, 2.6), (40.6, 100, 3.6, 2.6)):
            out += h.light_(x, y, rx, ry, 0, .5)                                           # the knuckles
        for x, y, rx, ry in ((59, 116, 3.4, 8), (70.6, 114.6, 3, 7), (80.4, 112, 2.4, 6)):
            out += h.light_(x, y, rx, ry, 0, .32)                                          # the curled fingers
        out += h.light_(37, 82, 2.6, 10, 0, .3)
        out += h.nail(38.8, 69.4, 3.4, 4.4, 0)
        return out
    face = [('g', [(47, 68), (49.4, 80), (52, 92)], 8, .7), ('g', [(54, 93.6), (70, 93), (84, 96.6)], 6, .55),
            ('b', 88, 108, 6, 12, 0, .4)]
    return _think(art, m, mode, contour, face, body)


# ===================================================================================================== variants

VARIANTS = {
    '1f44d': {'a': thumbs_a, 'a2': thumbs_a2, 'b': thumbs_b, 'c': thumbs_c},
    '1f64f': {'a': praying_a, 'a2': praying_a2, 'b': praying_b, 'c': praying_c},
    '1f914': {'a': thinking_a, 'b': thinking_b, 'c': thinking_c},
}
NOTES = {
    '1f44d': {'a': 'side view, cuff on the left', 'a2': "a with the previous version's thumb",
              'b': 'three-quarter, arm from below, tilted', 'c': 'back of the hand, tilted, no cuff'},
    '1f64f': {'a': 'side profile (Dürer)', 'a2': 'a with more of the far hand showing', 'b': 'first-person front: thumbs in front',
              'c': 'three-quarter, between side and front'},
    '1f914': {'a': 'hand bottom left, index up the left cheek', 'b': 'the same pose bottom right',
              'c': '"number one" seen from the back'},
}
# earlier attempts shown before the variants on preview/hands-new.png
BEFORE = {
    '1f44d': [('v2', 'hands-before/v2/1f44d.svg')],
    '1f64f': [('v2', 'hands-before/v2/1f64f.svg'), ('v3 a', 'hands-before/v3/1f64f-a.svg'),
              ('v3 b', 'hands-before/v3/1f64f-b.svg'), ('v3 c', 'hands-before/v3/1f64f-c.svg')],
    '1f914': [('v2', 'hands-before/v2/1f914.svg')],
}
USED = {'1f44d': 'a2', '1f64f': 'a2', '1f914': 'a'}

DRAW = {code: VARIANTS[code][v] for code, v in USED.items()}
