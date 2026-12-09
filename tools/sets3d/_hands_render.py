"""SavEmojis Color 3D, version B — the 3D rendering of the hand gestures of the set `hands`.

The gestures (their silhouettes, the lines where fingers touch or fold, the thumbs lying over a fist, the nails, the
props) are the owner's own hand drawings of the flat set (tools/sets/_hands_*.py, a `Hand` per gesture, placed by a
matrix). They are read, not copied: `render3d()` turns one placed `Hand` into the B hand style of _hands_new.py:

- the whole silhouette (the union of its contours, with its holes) is ONE solid filled with ONE volume gradient
  (version A's rich ramp, the colours of 👋 for the default yellow, `skin_ramp(tone)` for the tones);
- a part lying over the hand (a thumb across a fist) is filled again with the very same gradient (user space, the
  same id), so it has no seam; its edge and the lines where fingers touch become soft tone steps: a faint wide halo
  and a narrow core in the shade colour of the skin, tapering at both ends;
- nails are small pale plates with a shine; version A's glass on the whole hand; props get a rounded gradient and a
  light glass coat.

`use(fn, tone)` calls a flat gesture function with the flat renderer swapped for render3d (no flat file is changed).
"""

import math

from kit3d import *  # noqa: F401,F403
from sets3d._hands_pose import skin_shade
from sets3d._hands_new import SHADOW
import kit as FK
from sets import _hands_engine as E
from sets import _hands_open as O
from sets import _hands_closed as C
from sets import _hands_two as W
from sets import _hands_body as B
from sets import hands as FH

TONE_OF = {v[0]: k for k, v in FK.TONES.items()}     # flat base colour -> tone code
CUR = {'art': None}


def tone_ramp(colors):
    """The B skin ramp of a flat skin() tuple."""
    return skin_ramp(TONE_OF.get(colors[0], ''))


def shade_of(m):
    """The colour of soft grooves and lines on a skin ramp (a deep warm shadow of that skin)."""
    return skin_shade(m)


def _center(c):
    """The spine and widths of a flat line() contour (anchors: e0, left..., e1, right reversed...)."""
    start, segs = c
    A = [start] + [s[2] for s in segs]
    if len(A) > 1 and A[-1] == A[0]:
        A = A[:-1]
    n2 = len(A) - 2
    if n2 < 4 or n2 % 2:
        return None
    n = n2 // 2
    left = A[1:1 + n]
    right = A[2 + n:][::-1]
    if len(right) != n:
        return None
    mid = [((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) for a, b in zip(left, right)]
    w = max(math.hypot(a[0] - b[0], a[1] - b[1]) for a, b in zip(left, right))
    return [A[0]] + mid + [A[1 + n]], w


def _d(cs, holes=()):
    return E.d_of(cs, holes)


def coarse_d(cs, holes=(), n=2):
    """A soft shade's outline: the contours as polygons with whole numbers (it is blurred by its low opacity)."""
    out = ''
    for c in cs:
        pts, last = [], None
        for x, y in E.sample(c, n):
            q = (round(x), round(y))
            if q != last:
                pts.append(q)
                last = q
        out += 'M' + 'L'.join(f'{x} {y}' for x, y in pts) + 'Z'
    return out


def _tc(c, M):
    return E.transform_contour(c, M)


def body_gradient(art, m, body, light=(.38, .3), r=.85):
    """Version A's rich ball gradient over the bounding box of the silhouette, in user space (so that parts drawn
    again over the hand reuse it without a seam)."""
    x0, y0, x1, y1 = E.bbox(body)
    stops = [(0, m['hi']), (.22, m['light']), (.5, m['base']), (.8, m['shade']), (.95, m['deep']), (1, m['bounce'])]
    return art.rad(stops, light[0], light[1], r, user=True,
                   transform=f'translate({num(x0)} {num(y0)}) scale({num(x1 - x0)} {num(y1 - y0)})')


def soft_line(art, c, M, col, op=.3, halo=0, cache=None):
    """A line where fingers touch or fold, as a soft tone step: a faint wide halo and the narrow core."""
    out = []
    sp = _center(c)
    if sp and halo:
        pts, w = sp
        try:
            wide = E.line(pts, w * halo, ends=(.3, .3))
            out.append(path(_d([_tc(wide, M)]), col, op * .4))
        except Exception:     # noqa: BLE001  (a degenerate line: the core alone)
            pass
    out.append(path(_d([_tc(c, M)]), col, op))
    return out


def nail_el(art, m, c, paint=None):
    pts = E.sample(c, 4)
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    x0, y0, x1, y1 = min(xs), min(ys), max(xs), max(ys)
    if paint:
        pm = ramp(paint)
        fill = art.lin([(0, pm['light']), (1, pm['shade'])], 0, 0, .6, 1)
    else:
        fill = art.lin([(0, mix(m['hi'], WHITE, .6)), (1, mix(m['light'], '#ffd0b8', .4))], 0, 0, .6, 1)
    d = _d([c])
    w, h = x1 - x0, y1 - y0
    return [path(d, deeper(m['deep'], .1), .3, transform='translate(.5 .7)'), path(d, fill),
            ellipse(x0 + w * .36, y0 + h * .32, max(.6, w * .16), max(.5, h * .12), WHITE, .7, -30)]


def prop_3d(art, cs, colors, M, shine_k=None):
    cs = [_tc(c, M) for c in cs]
    base = colors[0]
    out = [path(_d(cs), art.ball(ramp(base), .35, .25, .9, rich=True))]
    pts = E.sample(cs[0], 5)
    if len(pts) > 3:
        out.append(glass(art, pts, lighter(base, .4), hl=.3 if shine_k else .18, dots=0, rim=.4, edge=.3, rich=True,
                         element=lambda f: path(_d(cs), f)))
    return out


def render3d(h, M, colors, shade=True, rim=None):
    """The 3D-B elements of a flat Hand placed by M (see the module doc)."""
    art = CUR['art']
    m = tone_ramp(colors)
    col = shade_of(m)
    out = []
    for cs, cols, sk in h.under:
        out += prop_3d(art, cs, cols, M, sk)
    body = [_tc(c, M) for c in h.body]
    if not body:                 # parts only (drawn over another hand): they share one gradient over their extent
        parts = [_tc(c, M) for k, c in h.layers if k in ('fill', 'front')]
        fill = body_gradient(art, m, parts) if parts else None
        for kind, c in h.layers:
            if kind == 'line':
                out += soft_line(art, c, M, col)
            elif kind in ('fill', 'front'):
                out.append(path(_d([_tc(c, M)]), fill))
            elif kind == 'nail':
                out += nail_el(art, m, _tc(c, M), h.paint)
        return out
    d = _d(body, h.holes)
    fill = body_gradient(art, m, body)
    if rim:          # a hand drawn over another one: a soft shade where they meet
        out.append(path(_d([_tc(c, E.T(-1.4, -1.4)) for c in body], h.holes), col, .3))
    if shade:        # a soft contact shade down right
        out.append(path(coarse_d([_tc(c, E.T(1.6, 2)) for c in body]), col, .14, evenodd=bool(h.holes)))
    out.append(path(d, fill))
    prev = None
    for kind, c in h.layers:
        if kind == 'line' and prev == 'fill':
            prev = kind              # the edge line of a part over the hand: its soft shade below does the job
            continue
        prev = kind
        if kind == 'line':
            out += soft_line(art, c, M, col)
        elif kind == 'fill':     # a part over the hand (a thumb across the fingers): a soft shade under it, then
            pc = _tc(c, M)       # the part in the very same gradient, a faint light along its upper edge
            pd = _d([pc])
            cd = coarse_d([pc], n=3)
            out.append(path(cd, col, .16, transform='translate(1.8 2.4)'))
            out.append(path(cd, col, .22, transform='translate(.8 1.1)'))
            out.append(path(pd, fill))
        elif kind == 'front':
            pc = _tc(c, M)
            for k, op in ((2.6, .12), (1.3, .16)):
                out.append(path(_d([_tc(pc, E.T(k, k * 1.2))]), col, op))
            out.append(path(_d([pc]), fill))
        elif kind == 'deep':
            out.append(path(_d([_tc(c, M)]), col, .45))
        elif kind == 'nail':
            out += nail_el(art, m, _tc(c, M), h.paint)
    out += finger_lights(art, h, M)
    main = max(body, key=lambda c: abs(E.signed_area(c)))
    pts = E.sample(main, 5)
    out.append(glass(art, pts, lighter(m['light'], .3), hl=.3, dots=.7, rim=.55, edge=0, rich=True,
                     element=lambda f: path(d, f)))
    for cs, cols, sk in h.over:
        out += prop_3d(art, cs, cols, M, sk)
    return out


def _fade(art, color, op):
    cache = getattr(art, '_fade_cache', None)
    if cache is None:
        cache = art._fade_cache = {}
    key = (color, op, .45)
    if key not in cache:
        cache[key] = art.rad([(0, color, op), (.45, color, op * .55), (1, color, 0)])
    return cache[key]


def finger_lights(art, h, M):
    """Raised fingers read as rounded: a soft light along the middle of each one, near its tip."""
    out = []
    k = E.mscale(M)
    for tip, ang in getattr(h, 'tips', {}).values():
        a = math.radians(ang)
        ux, uy = math.sin(a), -math.cos(a)            # the finger's direction (hand units)
        cx, cy = tip[0] - ux * 14, tip[1] - uy * 14
        px, py = E.apply(M, cx, cy)
        qx, qy = E.apply(M, cx + ux, cy + uy)
        rot = math.degrees(math.atan2(qy - py, qx - px)) + 90
        px -= 1.0 * k
        out.append(f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{2.2 * k:.1f}" ry="{9 * k:.1f}" fill="{_fade(art, WHITE, .3)}"'
                   f' transform="rotate({round(rot) % 180} {px:.1f} {py:.1f})"/>')
    return out


def _palm_hand_soft(orig):
    """palm_hand() without the line of the palm at the base of the thumb (no palm lines in 3D: the gradient and
    the thumb's own outline are enough)."""
    def fn(up='imrl', a=None, k=None, bend=None, thumb='out', view='palm', fold=None, across=None, nails=None):
        h = orig(up, a, k, bend, thumb, view, fold, across, nails)
        if view != 'back' and thumb in O.THUMBS:
            for i in range(len(h.layers) - 1, -1, -1):
                if h.layers[i][0] == 'line':
                    del h.layers[i]
                    break
        return h
    return fn


MODULES = (E, O, C, W, B, FH)


def use(fn, tone, art):
    """Call a flat gesture function (tone -> elements) with render3d in place of the flat renderer."""
    saved = [(mod, 'render', mod.render) for mod in MODULES if hasattr(mod, 'render')]
    saved += [(mod, 'palm_hand', mod.palm_hand) for mod in MODULES if hasattr(mod, 'palm_hand')]
    CUR['art'] = art
    soft = _palm_hand_soft(O.palm_hand)
    for mod, attr, _ in saved:
        setattr(mod, attr, render3d if attr == 'render' else soft)
    try:
        return fn(tone)
    finally:
        for mod, attr, v in saved:
            setattr(mod, attr, v)
