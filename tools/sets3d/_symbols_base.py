"""SavEmojis Color 3D (style B) — symbols: the shared construction of the set.

* the BUTTON family, built like the approved ✅ (sample `check_button`): a rounded square key with its thickness
  under it, a vertical light → base → shade face and B's glass; `button()` (square), `disc_button()` (round) and
  `plate()` (any outline: the triangle of ⚠️, the diamond of 🚸);
* `emboss()`: a glyph on a button, a clean raised white (or coloured) shape with its soft shadow down-right, as the
  tick of ✅;
* `solid()`: a free-standing symbol (❗ ➕ ♻️ ...): an extruded block, its thickness under it, a face lit from the
  top left, a soft pillow of light along it and a light sheen;
* the PEN: every letter, digit, kana and kanji and most pictograms are drawn as strokes of one weight with round
  ends merged in one path (from the flat set's pen, tools/sets/_symbols_pen.py, same glyph geometry), never text.
* `compact()`: merges identical gradients and rounds coordinates (the idea of _smileys_kit.compact).
"""

import math
import re

from kit3d import (Art, WHITE, circle, ellipse, glass, lighter, deeper, mix, num, path, rect, rounded_pts,  # noqa: F401
                     circle_pts, poly_d, smooth_d, polar, marked)

# ---------------------------------------------------------------- the colours of the families

def pal(light, base, shade, side0, side1, ink, tint):
    return dict(light=light, base=base, shade=shade, side=(side0, side1), ink=ink, tint=tint)


PAL = {
    # the approved ✅
    'green': pal('#5fe07a', '#2cbc52', '#1a9a42', '#178a3a', '#0c5c26', '#0b5a24', '#9af07a'),
    # transport signs, information, letters
    'blue': pal('#5ea9ff', '#2f82ee', '#1e64cf', '#1a5ac0', '#0e3c8c', '#0c3780', '#9cccff'),
    # arrows and audio-video keys
    'indigo': pal('#8d86ff', '#625aee', '#4a42d0', '#4239bc', '#29218a', '#231c78', '#b8b2ff'),
    # religion
    'purple': pal('#c58cf7', '#9d58e2', '#7e3ec6', '#7135b4', '#4b2083', '#3f1a72', '#dab4ff'),
    # zodiac
    'orange': pal('#ffb85c', '#ff8d22', '#ef6f12', '#dc630e', '#9c4306', '#8a3a05', '#ffd394'),
    # prohibited, blood types, red kanji
    'red': pal('#ff6f82', '#ee324e', '#cc1f3c', '#bb1b36', '#831025', '#701020', '#ff9fae'),
    # screens, sound, signal
    'teal': pal('#52dccb', '#19b6a3', '#0f9585', '#0e8778', '#075d53', '#064e46', '#8ff0e3'),
    # warning plates
    'yellow': pal('#ffe066', '#ffc423', '#f3a312', '#dc8c0c', '#a46206', '#8a5204', '#fff0a0'),
    # keycaps
    'key': pal('#a9b8d6', '#8597bd', '#6b7ea6', '#5d6f97', '#3d4b6c', '#33405e', '#d0dcf2'),
    'slate': pal('#7d8aa8', '#56627f', '#414c68', '#3a4560', '#232b40', '#1e2538', '#b4c0dc'),
    'black': pal('#596070', '#383d4a', '#272b35', '#24272f', '#101217', '#0b0d10', '#9aa3b8'),
    'white': pal('#ffffff', '#f0f2f7', '#d3d9e4', '#b2bacb', '#7f899f', '#6d778c', '#ffffff'),
    'brown': pal('#d39360', '#b5733f', '#965a2c', '#8a5128', '#5c3414', '#4e2c10', '#f0c49a'),
    'pink': pal('#ff8cba', '#ff5c9a', '#e03d7c', '#cf346f', '#93204c', '#7c1a40', '#ffbcd6'),
}

DARK = '#2c3140'           # pictograms printed on white or yellow plates
DARK_M = dict(light='#4d5468', base='#2f3443', shade='#1f2330', side=('#1a1d27', '#0b0d12'), ink='#000000',
              tint='#8892aa')

# ---------------------------------------------------------------- the button family (the ✅ construction)

FACE = (9, 8, 110, 108, 26)          # x, y, w, h, r of the square face
SIDE = 5                              # the thickness of a key
CX, CY = 64, 62                       # the centre of the face
SAFE = 2                              # the shared safe margin round every glyph fitted on a key (each side)
LATIN = .14                           # the pen of Latin letters, digits and signs: weight / visual cap height


def pen(size, k=LATIN):
    """The weight of the pen for letters and digits of visual cap height `size`: light enough that every counter
    (A B R O 8 #) stays open, bold enough to read at 20 px."""
    return size * k


def face_fill(art, p):
    return art.lin([(0, p['light']), (.5, p['base']), (1, p['shade'])])


def side_fill(art, p):
    return art.lin([(0, p['side'][0]), (1, p['side'][1])])


@marked('button')
def button(art, key, x=9, y=8, w=110, h=108, r=26, side=SIDE, hl=.6, dots=1.0):
    """The square key of ✅ in another colour (x, y, w, h: the face; smaller keys for ◼ ◾ ▪; dots=0: no specular
    dot)."""
    p = PAL[key] if isinstance(key, str) else key
    return [rect(x, y + side, w, h + side * .4, r, side_fill(art, p)),
            rect(x, y, w, h, r, face_fill(art, p)),
            glass(art, rounded_pts([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], r), p['tint'], hl=hl, dots=dots,
                  element=lambda f: rect(x, y, w, h, r, f))]


@marked('button')
def disc_button(art, key, cx=64, cy=61, r=56, side=SIDE, hl=.6, dots=1.0):
    """A round key (Ⓜ ㊗ ⛔): the same construction on a disc."""
    p = PAL[key] if isinstance(key, str) else key
    return [ellipse(cx, cy + side * .8, r, r + side * .2, side_fill(art, p)),
            circle(cx, cy, r, face_fill(art, p)),
            glass(art, circle_pts(cx, cy, r), p['tint'], hl=hl, dots=dots, element=lambda f: circle(cx, cy, r, f))]


@marked('button')
def plate(art, key, d, pts, side=SIDE, hl=.6, dots=1.0):
    """A key of any outline: d = its path, pts = the same outline sampled (for the glass)."""
    p = PAL[key] if isinstance(key, str) else key
    return [path(d, side_fill(art, p), transform=f'translate(0 {num(side)})'),
            path(d, face_fill(art, p)),
            glass(art, pts, p['tint'], hl=hl, dots=dots, element=lambda f: path(d, f))]


def emboss(art, d, key, color=WHITE, dx=2, dy=4.5, op=.45, evenodd=False, shadow=True):
    """A raised glyph on a key: its soft shadow down-right in the key's ink, the glyph in a clean vertical gradient
    (white for white glyphs, tinted a little toward the key at the bottom)."""
    p = PAL[key] if isinstance(key, str) else key
    out = []
    if shadow:
        out.append(path(d, art.lin([(0, p['ink'], op), (1, p['ink'], op * .45)]), transform=f'translate({num(dx)} {num(dy)})',
                        evenodd=evenodd))
    if color == WHITE:
        g = art.lin([(0, WHITE), (.65, mix(WHITE, p['light'], .1)), (1, mix(WHITE, p['shade'], .22))])
    else:
        g = art.lin([(0, lighter(color, .18)), (.6, color), (1, deeper(color, .12))])
    out.append(path(d, g, evenodd=evenodd))
    return out


def ramp3(base):
    """A solid's colours from one colour."""
    return dict(light=lighter(base, .3), base=base, shade=deeper(base, .14), side=(deeper(base, .3), deeper(base, .55)),
                ink=deeper(base, .7), tint=lighter(base, .45))


PILLOW = ((.78, -.4, -.8, .13), (.52, -.8, -1.5, .14), (.28, -1.2, -2.2, .15))


def solid(art, d, m, depth=6, pillow=None, sheen=.34, evenodd=False, edge=True, mid=False, box=None):
    """A free-standing symbol: the block's thickness straight under it, the face lit from the top left, a soft pillow of
    light along it and one overlay for the sheen at the top left and the translucent edge at the bottom right.

    The pillow is built of three faint layers, each narrower and a little nearer the light, so it has no hard inner
    edge: pillow = a function k -> the path of the same symbol k times as thick (strokes), or (cx, cy, k): the shape
    itself shrunk around (cx, cy) down to k. box=(x0, y0, x1, y1): the gradients over that box instead of the
    shape's own (pieces of one object drawn separately keep one light)."""
    m = PAL[m] if isinstance(m, str) else m

    def lin(stops, x1=0, y1=0, x2=0, y2=1):
        if not box:
            return art.lin(stops, x1, y1, x2, y2)
        bx0, by0, bx1, by1 = box
        X = lambda u: bx0 + (bx1 - bx0) * u  # noqa: E731
        Y = lambda v: by0 + (by1 - by0) * v  # noqa: E731
        return art.lin(stops, X(x1), Y(y1), X(x2), Y(y2), user=True)
    out = [path(d, lin([(0, m['side'][0]), (1, m['side'][1])]), transform=f'translate(0 {num(depth)})', evenodd=evenodd)]
    if mid:
        out.append(path(d, m['side'][0], transform=f'translate(0 {num(depth / 2)})', evenodd=evenodd))
    out.append(path(d, lin([(0, m['light']), (.5, m['base']), (1, m['shade'])], 0, 0, .35, 1), evenodd=evenodd))
    if pillow:
        hi = lighter(m['light'], .35)
        for k, dx, dy, op in PILLOW:
            pf = lin([(0, hi, op), (.55, hi, op * .55), (1, hi, 0)], 0, 0, .3, 1)
            if isinstance(pillow, tuple):        # (cx, cy, k): the shape shrunk
                cx, cy, kk = pillow
                ks = 1 - (1 - kk) * (1 - k) / (1 - .52)
                t = f'matrix({num(ks)} 0 0 {num(ks)} {num(cx * (1 - ks) + dx)} {num(cy * (1 - ks) + dy)})'
                out.append(path(d, pf, transform=t, evenodd=evenodd))
            else:
                out.append(path(pillow(k), pf, transform=f'translate({num(dx)} {num(dy)})', evenodd=evenodd))
    stops = []
    if sheen:
        stops += [(0, WHITE, sheen), (.3, WHITE, sheen * .3), (.48, WHITE, 0)]
    if edge:
        stops += [(.78, m['tint'], 0), (1, m['tint'], .3)]
    if stops:
        out.append(path(d, lin(stops, 0, 0, .6, 1), evenodd=evenodd))
    return out


def solid_strokes(art, items, t, m, depth=6, ox=0, oy=0, s=1, sheen=.34, pillow=True, extra=''):
    """solid() of pen strokes, with the pillow drawn as the same strokes thinner."""
    d = strokes_d(items, t, ox, oy, s) + extra
    return solid(art, d, m, depth, (lambda k: strokes_d(items, t * k, ox, oy, s)) if pillow else None, sheen)


def ball(art, cx, cy, r, m, hl=.6, dots=1.0):
    """A glossy sphere (the coloured circles, the dot of ❗)."""
    m = PAL[m] if isinstance(m, str) else m
    fill = art.rad([(0, lighter(m['light'], .35)), (.3, m['light']), (.62, m['base']), (.88, m['shade']),
                    (1, m['side'][0])], .38, .32, .75)
    return [circle(cx, cy, r, fill),
            glass(art, circle_pts(cx, cy, r), m['tint'], hl=hl, dots=dots, element=lambda f: circle(cx, cy, r, f))]


# ---------------------------------------------------------------- size

def compact(parts):
    """Merge identical gradient definitions and round the coordinates of paths to one decimal."""
    if not parts:
        return parts
    rnd = lambda s: re.sub(r'-?\d+\.\d+', lambda n: num(round(float(n.group()), 1)), s)  # noqa: E731
    if not parts[0].startswith('<defs>'):
        return [re.sub(r' d="([^"]+)"', lambda m: ' d="' + rnd(m.group(1)) + '"', p) for p in parts]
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
        return re.sub(r' d="([^"]+)"', lambda m: ' d="' + rnd(m.group(1)) + '"', s)
    return ['<defs>' + ''.join(keep) + '</defs>'] + [fix(p) for p in parts[1:]]


# ---------------------------------------------------------------- the pen (outlines of strokes of one weight)
#
# Glyph coordinates: a box `w` wide and 10 high (y down, 0 = cap line, 10 = base line), on the centre line of the
# stroke. Primitives: ('L', x0, y0, x1, y1, ...) polyline, ('Z', ...) closed polyline, ('A', cx, cy, r, a0, a1) arc
# (degrees, 0 = right, 90 = down), ('C', x0, y0, ... x3, y3) cubic, ('O', cx, cy, r) ring, ('D', x, y[, k]) dot,
# ('P', x0, y0, ...) filled polygon. Every sub-path is clockwise, so overlaps stay filled (nonzero).

def f(v):
    s = f'{v:.1f}'
    if s.endswith('.0'):
        s = s[:-2]
    return '0' if s == '-0' else s


def pt(p):
    return f'{f(p[0])} {f(p[1])}'


def parea(poly):
    return sum(poly[i][0] * poly[(i + 1) % len(poly)][1] - poly[(i + 1) % len(poly)][0] * poly[i][1]
               for i in range(len(poly)))


def dot_d(c, r):
    return (f'M{f(c[0] - r)} {f(c[1])}A{f(r)} {f(r)} 0 1 1 {f(c[0] + r)} {f(c[1])}'
            f'A{f(r)} {f(r)} 0 1 1 {f(c[0] - r)} {f(c[1])}Z')


def hole_d(c, r):
    """A circle wound the other way (a hole in a nonzero path)."""
    return (f'M{f(c[0] - r)} {f(c[1])}A{f(r)} {f(r)} 0 1 0 {f(c[0] + r)} {f(c[1])}'
            f'A{f(r)} {f(r)} 0 1 0 {f(c[0] - r)} {f(c[1])}Z')


def ring_d(c, r, h):
    return dot_d(c, r + h) + hole_d(c, r - h)


def capsule_d(p0, p1, h):
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    ln = math.hypot(dx, dy)
    if ln < 1e-6:
        return dot_d(p0, h)
    nx, ny = -dy / ln * h, dx / ln * h
    a, b = (p0[0] + nx, p0[1] + ny), (p1[0] + nx, p1[1] + ny)
    c, d = (p1[0] - nx, p1[1] - ny), (p0[0] - nx, p0[1] - ny)
    if parea([a, b, c, d]) < 0:
        a, b, c, d = d, c, b, a
    return f'M{pt(a)}L{pt(b)}A{f(h)} {f(h)} 0 0 1 {pt(c)}L{pt(d)}A{f(h)} {f(h)} 0 0 1 {pt(a)}Z'


def band_d(pts, h, caps=True):
    """A smooth band along a sampled curve, round ends (caps=False: flat ends)."""
    if len(pts) == 2 and caps:
        return capsule_d(pts[0], pts[1], h)
    n = len(pts)
    left, right = [], []

    def unit(a, b):
        dx, dy = b[0] - a[0], b[1] - a[1]
        ln = math.hypot(dx, dy) or 1
        return dx / ln, dy / ln
    for i, p in enumerate(pts):
        if i == 0:
            d = unit(pts[0], pts[1]); m = 1
        elif i == n - 1:
            d = unit(pts[-2], pts[-1]); m = 1
        else:
            u, v = unit(pts[i - 1], p), unit(p, pts[i + 1])
            d = (u[0] + v[0], u[1] + v[1])
            ln = math.hypot(*d) or 1
            d = (d[0] / ln, d[1] / ln)
            m = 1 / max(.5, d[0] * u[0] + d[1] * u[1])
        nx, ny = -d[1] * h * m, d[0] * h * m
        left.append((p[0] + nx, p[1] + ny))
        right.append((p[0] - nx, p[1] - ny))
    if parea(left + right[::-1]) < 0:
        left, right = right, left
    s = f'M{pt(left[0])}' + ''.join(f'L{pt(q)}' for q in left[1:])
    s += (f'A{f(h)} {f(h)} 0 0 1 {pt(right[-1])}' if caps else f'L{pt(right[-1])}') + ''.join(f'L{pt(q)}' for q in right[-2::-1])
    s += (f'A{f(h)} {f(h)} 0 0 1 {pt(left[0])}Z' if caps else 'Z')
    return s


def arc_pts(cx, cy, r, a0, a1, step=9):
    n = max(3, int(abs(a1 - a0) / step) + 1)
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)))
            for i in range(n + 1)]


def cubic_pts(p0, p1, p2, p3, n=14):
    out = []
    for i in range(n + 1):
        t = i / n
        a, b, c, d = (1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t * t, t ** 3
        out.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))
    return out


def poly_cw(ps):
    if parea(ps) < 0:
        ps = ps[::-1]
    return f'M{pt(ps[0])}' + ''.join(f'L{pt(q)}' for q in ps[1:]) + 'Z'


def strokes_d(items, t, ox=0, oy=0, s=1, dot=1.3):
    """Outline of a list of primitives (see above), scaled by s and moved to (ox, oy); weight t."""
    h = t / 2
    X = lambda x, y: (ox + x * s, oy + y * s)  # noqa: E731
    out = ''
    for it in items:
        k, v = it[0], it[1:]
        if k in ('L', 'Z'):
            ps = [X(v[i], v[i + 1]) for i in range(0, len(v), 2)]
            if k == 'Z':
                ps.append(ps[0])
            for a, b in zip(ps, ps[1:]):
                out += capsule_d(a, b, h)
        elif k == 'A':
            cx, cy, r, a0, a1 = v
            out += band_d([X(x, y) for x, y in arc_pts(cx, cy, r, a0, a1)], h)
        elif k == 'C':
            out += band_d([X(x, y) for x, y in cubic_pts(*(v[i:i + 2] for i in range(0, 8, 2)))], h)
        elif k == 'O':
            out += ring_d(X(v[0], v[1]), v[2] * s, h)
        elif k == 'D':
            out += dot_d(X(v[0], v[1]), h * (v[2] if len(v) > 2 else dot))
        elif k == 'P':
            out += poly_cw([X(v[i], v[i + 1]) for i in range(0, len(v), 2)])
    return out


def rrect_d(x, y, w, h, r):
    """A rounded rectangle, clockwise."""
    r = min(r, w / 2, h / 2)
    return (f'M{f(x + r)} {f(y)}H{f(x + w - r)}A{f(r)} {f(r)} 0 0 1 {f(x + w)} {f(y + r)}V{f(y + h - r)}'
            f'A{f(r)} {f(r)} 0 0 1 {f(x + w - r)} {f(y + h)}H{f(x + r)}A{f(r)} {f(r)} 0 0 1 {f(x)} {f(y + h - r)}'
            f'V{f(y + r)}A{f(r)} {f(r)} 0 0 1 {f(x + r)} {f(y)}Z')


def rrect_hole_d(x, y, w, h, r):
    """A rounded rectangle wound counter-clockwise (a hole)."""
    r = min(r, w / 2, h / 2)
    return (f'M{f(x + r)} {f(y)}A{f(r)} {f(r)} 0 0 0 {f(x)} {f(y + r)}V{f(y + h - r)}A{f(r)} {f(r)} 0 0 0 {f(x + r)} {f(y + h)}'
            f'H{f(x + w - r)}A{f(r)} {f(r)} 0 0 0 {f(x + w)} {f(y + h - r)}V{f(y + r)}A{f(r)} {f(r)} 0 0 0 {f(x + w - r)} {f(y)}Z')


def rpoly_d(pts, radius, hole=False):
    """A polygon with rounded corners (quadratic curves), clockwise (hole=True: counter-clockwise)."""
    if (parea(pts) < 0) != hole:
        pts = pts[::-1]
    n = len(pts)
    d = ''
    for i in range(n):
        p0, p1, p2 = pts[i - 1], pts[i], pts[(i + 1) % n]
        rr = radius[i] if isinstance(radius, (list, tuple)) else radius

        def toward(a, b, dist):
            length = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
            k = min(dist, length / 2) / length
            return a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k
        a, b = toward(p1, p0, rr), toward(p1, p2, rr)
        d += ('M' if i == 0 else 'L') + f'{pt(a)}Q{pt(p1)} {pt(b)}'
    return d + 'Z'


def rpoly_pts(pts, radius):
    return rounded_pts(pts if parea(pts) > 0 else pts[::-1], radius)


# ---------------------------------------------------------------- the alphabet (the flat set's geometry)

def _stadium(x0=0, w=6, top=0, bottom=10):
    r = w / 2
    return [('A', x0 + r, top + r, r, 180, 360), ('L', x0 + w, top + r, x0 + w, bottom - r),
            ('A', x0 + r, bottom - r, r, 0, 180), ('L', x0, bottom - r, x0, top + r)]


def _box(x0, y0, x1, y1):
    return ('Z', x0, y0, x1, y0, x1, y1, x0, y1)


GLYPHS = {
    'A': (7, [('L', 0, 10, 3.5, 0, 7, 10), ('L', 1.4, 6.6, 5.6, 6.6)]),
    'B': (6, [('L', 0, 0, 0, 10), ('L', 0, 0, 3, 0), ('A', 3, 2.5, 2.5, -90, 90), ('L', 3, 5, 0, 5),
              ('L', 0, 5, 3.3, 5), ('A', 3.3, 7.5, 2.5, -90, 90), ('L', 3.3, 10, 0, 10)]),
    'C': (6, [('A', 3, 3, 3, 180, 330), ('L', 0, 3, 0, 7), ('A', 3, 7, 3, 30, 180)]),
    'D': (6, [('L', 3, 0, 0, 0, 0, 10, 3, 10), ('A', 3, 3, 3, -90, 0), ('L', 6, 3, 6, 7), ('A', 3, 7, 3, 0, 90)]),
    'E': (5.5, [('L', 5.5, 0, 0, 0, 0, 10, 5.5, 10), ('L', 0, 5, 4.6, 5)]),
    'F': (5.5, [('L', 5.5, 0, 0, 0, 0, 10), ('L', 0, 5, 4.6, 5)]),
    'G': (6, [('A', 3, 3, 3, 180, 330), ('L', 0, 3, 0, 7), ('A', 3, 7, 3, 0, 180), ('L', 6, 7, 6, 5.4, 3.4, 5.4)]),
    'H': (6, [('L', 0, 0, 0, 10), ('L', 6, 0, 6, 10), ('L', 0, 5, 6, 5)]),
    'I': (0, [('L', 0, 0, 0, 10)]),
    'K': (6, [('L', 0, 0, 0, 10), ('L', 5.8, 0, 0, 6.4), ('L', 2.3, 4, 6, 10)]),
    'L': (5, [('L', 0, 0, 0, 10, 5, 10)]),
    'M': (8, [('L', 0, 10, 0, 0, 4, 6.4, 8, 0, 8, 10)]),
    'N': (6, [('L', 0, 10, 0, 0, 6, 10, 6, 0)]),
    'O': (7, _stadium(w=7)),
    'P': (6, [('L', 0, 10, 0, 0, 3, 0), ('A', 3, 3, 3, -90, 90), ('L', 3, 6, 0, 6)]),
    'R': (6, [('L', 0, 10, 0, 0, 3, 0), ('A', 3, 3, 3, -90, 90), ('L', 3, 6, 0, 6), ('L', 2.8, 6, 6, 10)]),
    'S': (6, [('A', 3, 2.5, 2.5, 330, 90), ('A', 3, 7.5, 2.5, 270, 510)]),
    'T': (6, [('L', 0, 0, 6, 0), ('L', 3, 0, 3, 10)]),
    'U': (6, [('L', 0, 0, 0, 7), ('A', 3, 7, 3, 180, 0), ('L', 6, 7, 6, 0)]),
    'V': (7, [('L', 0, 0, 3.5, 10, 7, 0)]),
    'W': (9, [('L', 0, 0, 2.2, 10, 4.5, 2.4, 6.8, 10, 9, 0)]),
    'X': (6, [('L', 0, 0, 6, 10), ('L', 6, 0, 0, 10)]),
    'Y': (6, [('L', 0, 0, 3, 5, 6, 0), ('L', 3, 5, 3, 10)]),
    '0': (6, _stadium()),
    '1': (3.4, [('L', 0, 2.2, 3, 0, 3, 10)]),
    '2': (6, [('A', 3, 3, 3, 195, 380), ('L', 5.64, 4.03, 0, 10, 6, 10)]),
    '3': (6, [('A', 3, 2.5, 2.5, 200, 450), ('A', 3, 7.5, 2.5, 270, 520)]),
    '4': (6, [('L', 4.6, 10, 4.6, 0, 0, 7, 6, 7)]),
    '5': (6, [('L', 5.6, 0, 0.8, 0, 0.6, 4.6), ('A', 2.9, 6.9, 3.1, 228, 495)]),
    '6': (6, [('O', 3, 7, 3), ('C', 0, 7, 0, 3.4, 1.8, 0.4, 4.8, 0.1)]),
    '7': (6, [('L', 0, 0, 6, 0, 2, 10)]),
    '8': (6, [('O', 3, 2.45, 2.45), ('O', 3, 7.3, 2.7)]),
    '9': (6, [('O', 3, 3, 3), ('C', 6, 3, 6, 6.6, 4.2, 9.6, 1.2, 9.9)]),
    '!': (0, [('L', 0, 0, 0, 6.2), ('D', 0, 9.5)]),
    '?': (6, [('A', 3, 2.9, 2.9, 195, 450), ('L', 3, 5.8, 3, 6.6), ('D', 3, 9.5)]),
    '#': (6.4, [('L', 2.4, 0.6, 1.6, 9.4), ('L', 5.2, 0.6, 4.4, 9.4), ('L', 0.2, 3.4, 6.4, 3.4), ('L', 0, 6.6, 6.2, 6.6)]),
    '*': (7, [('L', 3.5, 1.2, 3.5, 8.8), ('L', .2, 3.1, 6.8, 6.9), ('L', .2, 6.9, 6.8, 3.1)]),
    '%': (7, [('O', 1.6, 1.8, 1.6), ('O', 5.4, 8.2, 1.6), ('L', 6.4, 0.2, 0.6, 9.8)]),
    '&': (7, [('C', 7, 10, 3.4, 6.4, .6, 3.6, 2.4, .8), ('C', 2.4, .8, 3.6, -.8, 6.4, 1.2, 3.8, 3.8),
              ('C', 3.8, 3.8, .4, 6, -.4, 9, 2.6, 9.9), ('C', 2.6, 9.9, 4.6, 10.4, 6.2, 8.4, 6.8, 6.4)]),
    '♪': (6, [('L', 4.6, 8.2, 4.6, 0), ('C', 4.6, 0, 5.2, 2.4, 8.2, 2.6, 7.4, 5.8), ('D', 2.4, 8.4, 2.3)]),
    'a': (6, [('O', 3, 7, 3), ('L', 6, 4, 6, 10)]),
    'b': (6, [('L', 0, 0, 0, 10), ('O', 3, 7, 3)]),
    'c': (5.6, [('A', 3, 7, 3, 320, 40)]),
    'd': (6, [('O', 3, 7, 3), ('L', 6, 0, 6, 10)]),
    'i': (0, [('D', 0, 0.6), ('L', 0, 3.6, 0, 10)]),
    # kana and kanji (box 10 x 10)
    'ココ': (10, [('L', 0, 2, 3.8, 2, 3.8, 8.4, 0, 8.4), ('L', 6.2, 2, 10, 2, 10, 8.4, 6.2, 8.4)]),
    'サ': (10, [('L', 0, 3.4, 10, 3.4), ('L', 2.8, .4, 2.8, 6.6), ('L', 7.2, .4, 7.2, 5.4),
                ('C', 7.2, 5.4, 7.2, 8.2, 5.8, 9.6, 3.2, 10)]),
    '月': (8, [('C', 1, .4, 1, 6, .8, 8.4, -.6, 10), ('L', 1, .4, 7.4, .4, 7.4, 10, 6, 9.4), ('L', 1, 3.6, 7.4, 3.6),
              ('L', 1, 6.6, 7.4, 6.6)]),
    '有': (10, [('L', 0, 2.4, 10, 2.4), ('C', 5, 0, 4.4, 3.6, 2.6, 7, .2, 9.4), ('L', 3.6, 4.8, 3.6, 10),
               ('L', 3.6, 4.8, 8.8, 4.8, 8.8, 10, 7.6, 9.4), ('L', 3.6, 6.5, 8.8, 6.5), ('L', 3.6, 8.2, 8.8, 8.2)]),
    '指': (10, [('L', 0, 3, 3.8, 3), ('L', 2, 0, 2, 9.8, 0.8, 9), ('L', 0, 7.4, 3.8, 5.6),
               ('L', 9, .4, 5.4, 2), ('L', 5.4, 0, 5.4, 3.6, 9.8, 3.6),
               _box(5.4, 5.4, 9.6, 10), ('L', 5.4, 7.7, 9.6, 7.7)]),
    '得': (10, [('L', 2.6, 0, .2, 2.4), ('L', 2.8, 2.8, .2, 5.4), ('L', 1.8, 4.4, 1.8, 10),
               _box(4.6, .2, 9.2, 3.8), ('L', 4.6, 2, 9.2, 2), ('L', 3.8, 5.3, 10, 5.3), ('L', 3.8, 7.1, 10, 7.1),
               ('L', 8.4, 5.4, 8.4, 10, 7.2, 9.4), ('D', 5.6, 8.6, 1.1)]),
    '割': (10, [('L', 3, 0, 3, 1.4), ('L', .4, 2.8, .4, 1.4, 5.6, 1.4, 5.6, 2.8), ('L', 1, 3.4, 5, 3.4),
               ('L', 1.4, 4.8, 4.6, 4.8), ('L', .2, 6.2, 5.8, 6.2), ('L', 3, 2.2, 3, 6.2), _box(1.2, 7.6, 4.8, 10),
               ('L', 7.3, 1.6, 7.3, 7.6), ('L', 9.6, 0, 9.6, 10, 8.4, 9.4)]),
    '無': (10, [('L', 2.4, 0, .8, 2.4), ('L', 1.6, 1.5, 9, 1.5), ('L', .3, 4, 9.7, 4), ('L', .8, 6.4, 9.2, 6.4),
               ('L', 3.2, 1.5, 3.2, 6.4), ('L', 5, 1.5, 5, 6.4), ('L', 6.8, 1.5, 6.8, 6.4),
               ('L', 1, 8.3, .3, 9.8), ('L', 3.4, 8.3, 3.8, 9.8), ('L', 6.2, 8.3, 6.6, 9.8), ('L', 8.6, 8.3, 9.6, 9.8)]),
    '禁': (10, [('L', .2, 1.8, 4.4, 1.8), ('L', 2.3, 0, 2.3, 5), ('L', 2.3, 2.2, .3, 4.4), ('L', 2.5, 2.6, 4, 3.8),
               ('L', 5.6, 1.8, 9.8, 1.8), ('L', 7.7, 0, 7.7, 5), ('L', 7.6, 2.2, 5.6, 4.6), ('L', 7.8, 2.2, 9.8, 4.4),
               ('L', 2.4, 6, 7.6, 6), ('L', .6, 7.6, 9.4, 7.6), ('L', 5, 7.6, 5, 10, 4, 9.4),
               ('L', 2.8, 8.6, 1.2, 9.9), ('L', 7.2, 8.6, 8.8, 9.9)]),
    '可': (10, [('L', 0, 1, 10, 1), _box(1.4, 3.4, 5.4, 7.2), ('L', 7.9, 1, 7.9, 10, 6.4, 9.2)]),
    '申': (10, [_box(1.2, 2, 8.8, 7.8), ('L', 1.2, 4.9, 8.8, 4.9), ('L', 5, 0, 5, 10)]),
    '合': (10, [('L', 5, 0, .2, 4.4), ('L', 5, 0, 9.8, 4.4), ('L', 2.8, 4.9, 7.2, 4.9), _box(2, 6.8, 8, 10)]),
    '空': (10, [('L', 5, 0, 5, 1.4), ('L', .6, 3, .6, 1.6, 9.4, 1.6, 9.4, 3), ('L', 3.8, 3.2, 1.6, 5.2),
               ('L', 6.2, 3.2, 8.6, 5.2), ('L', 2, 6.6, 8, 6.6), ('L', 5, 6.6, 5, 9.8), ('L', .6, 9.8, 9.4, 9.8)]),
    '祝': (10, [('L', 1.6, 0, 2.2, 1), ('L', .3, 2.4, 3.6, 2.4, .3, 6.2), ('L', 2.2, 4.4, 2.2, 10), ('L', 2.8, 5.4, 3.8, 6.6),
               _box(5.2, .6, 9.4, 4.6), ('C', 6.4, 4.8, 6.4, 7.6, 5.8, 9, 4.4, 9.8), ('L', 8.2, 4.8, 8.2, 9.4, 10, 9.4, 10, 8.2)]),
    '秘': (10, [('L', 3.6, 0, .6, 1), ('L', .2, 3, 4.2, 3), ('L', 2.2, .6, 2.2, 10), ('L', 2.2, 3.6, .2, 7.4),
               ('L', 2.5, 4.4, 4, 6.2), ('L', 6, .4, 6.8, 1.6), ('L', 6.6, 3.2, 6.6, 8.8, 9.6, 8.8, 9.6, 7.4),
               ('L', 9.6, 1.6, 5, 9.6), ('L', 4.8, 4.8, 5.1, 6.6), ('L', 9.6, 4.4, 10, 6)]),
    '営': (10, [('L', 2, 0, 2.8, 1.3), ('L', 5, 0, 5, 1.3), ('L', 8, 0, 7.2, 1.3), ('L', .6, 3.6, .6, 2.2, 9.4, 2.2, 9.4, 3.6),
               _box(3, 3.8, 7, 6), _box(2.2, 7.4, 7.8, 10)]),
    '満': (10, [('L', .4, .6, 1.6, 1.6), ('L', .2, 3.8, 1.4, 4.8), ('L', .4, 9.8, 1.8, 6.8), ('L', 3, 1.4, 10, 1.4),
               ('L', 5, 0, 5, 2.6), ('L', 8, 0, 8, 2.6), ('L', 3.2, 3.7, 9.8, 3.7), ('L', 6.5, 3.7, 6.5, 5.4),
               ('L', 3.6, 10, 3.6, 5.6, 9.4, 5.6, 9.4, 10), ('L', 5.4, 7, 5.4, 9.2, 7.6, 9.2, 7.6, 7)]),
}


def text_d(text, cx, cy, size, t, max_w=None, gap=None, glyphs=None, weight=None):
    """A word centred on (cx, cy): `size` = visual cap height (stroke included), weight t, shrunk to max_w if needed.
    weight: draw the same layout (letters at the same places) with another pen (the pillow of a solid word)."""
    g = glyphs or GLYPHS
    chars = text if isinstance(text, (list, tuple)) else list(text)
    gap = t * .8 if gap is None else gap
    n = len(chars)
    ws = [g[c][0] for c in chars]
    s = (size - t) / 10
    total = sum(ws) * s + n * t + gap * (n - 1)
    if max_w and total > max_w and sum(ws):
        s = (max_w - n * t - gap * (n - 1)) / sum(ws)
        total = max_w
    x = cx - total / 2
    oy = cy - 5 * s
    out = ''
    for c, w in zip(chars, ws):
        out += strokes_d(g[c][1], t if weight is None else weight, x + t / 2, oy, s)
        x += w * s + t + gap
    return out


def text_solid(art, text, cx, cy, size, t, m, depth=6, max_w=None, glyphs=None, sheen=.34):
    """A free-standing word or sign (™ $ €): solid() of the pen strokes, its pillow the SAME letters drawn with a
    thinner pen (never shifted copies, which read as a ghost layer)."""
    d = text_d(text, cx, cy, size, t, max_w, glyphs=glyphs)
    return solid(art, d, m, depth, lambda k: text_d(text, cx, cy, size, t, max_w, glyphs=glyphs, weight=t * k), sheen)


def box_d(items, t, size=64, cx=CX, cy=CY):
    """Strokes of a 10 x 10 glyph scaled to `size` and centred on (cx, cy)."""
    return strokes_d(items, t, cx - size / 2, cy - size / 2, size / 10)


# ---------------------------------------------------------------- arrows

def head_pts(tip, ux, uy, hw, hl):
    bx, by = tip[0] - ux * hl, tip[1] - uy * hl
    return [tip, (bx - uy * hw, by + ux * hw), (bx + uy * hw, by - ux * hw)]


def arrow_d(p0, p1, t=14, hw=None, hl=None, rr=4, both=False):
    """A straight arrow from p0 to the tip p1 (both=True: a head at each end)."""
    hw = hw or t * 1.6
    hl = hl or t * 1.9
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    ln = math.hypot(dx, dy)
    ux, uy = dx / ln, dy / ln
    a = (p0[0] + ux * hl * .6, p0[1] + uy * hl * .6) if both else p0
    b = (p1[0] - ux * hl * .6, p1[1] - uy * hl * .6)
    out = capsule_d(a, b, t / 2) + rpoly_d(head_pts(p1, ux, uy, hw, hl), rr)
    if both:
        out += rpoly_d(head_pts(p0, -ux, -uy, hw, hl), rr)
    return out


def along_back(pts, dist):
    """The point at arc length `dist` back from the end of a sampled curve, and the index of the sample before it."""
    acc = 0
    for i in range(len(pts) - 1, 0, -1):
        seg = math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1])
        if acc + seg >= dist:
            u = (dist - acc) / (seg or 1)
            return (pts[i][0] + (pts[i - 1][0] - pts[i][0]) * u, pts[i][1] + (pts[i - 1][1] - pts[i][1]) * u), i - 1
        acc += seg
    return pts[0], 0


def curve_arrow_d(pts, t=12, hw=None, hl=None, rr=4):
    """An arrow along a sampled curve; the head at the end: a symmetric head whose base is centred ON the curve (its
    axis the chord from there to the tip), the body running into the middle of the base, so the head never looks
    skewed or notched on a bend."""
    hw = hw or t * 1.6
    hl = hl or t * 1.9
    tip = pts[-1]
    base, _ = along_back(pts, hl)
    dx, dy = tip[0] - base[0], tip[1] - base[1]
    ln = math.hypot(dx, dy) or 1
    end, j = along_back(pts, hl * .75)
    body = pts[:j + 1] + [end]
    out = band_d(body, t / 2) if len(body) > 1 else ''
    return out + rpoly_d(head_pts(tip, dx / ln, dy / ln, hw, ln), rr)


def star_pts(cx, cy, ro, ri, n=5, start=-90):
    return [polar(cx, cy, ro if i % 2 == 0 else ri, start + i * 180 / n) for i in range(n * 2)]


def crescent_d(c1, r1, c2, r2):
    """The part of circle 1 outside circle 2 (the two circles must cross)."""
    dx, dy = c2[0] - c1[0], c2[1] - c1[1]
    d = math.hypot(dx, dy)
    a = (r1 * r1 - r2 * r2 + d * d) / (2 * d)
    hh = math.sqrt(max(0, r1 * r1 - a * a))
    mx, my = c1[0] + dx * a / d, c1[1] + dy * a / d
    p = (mx + dy * hh / d, my - dx * hh / d)
    q = (mx - dy * hh / d, my + dx * hh / d)
    return f'M{pt(p)}A{f(r1)} {f(r1)} 0 1 0 {pt(q)}A{f(r2)} {f(r2)} 0 0 1 {pt(p)}Z'


def rot_pts(points, angle, cx=CX, cy=CY):
    a = math.radians(angle)
    c, s = math.cos(a), math.sin(a)
    return [(cx + (x - cx) * c - (y - cy) * s, cy + (x - cx) * s + (y - cy) * c) for x, y in points]


# ---------------------------------------------------------------- bold glyphs: fit a glyph to its key

def _arc_pts(x0, y0, rx, ry, phi, large, sweep, x1, y1, n=12):
    """Points along an SVG elliptical arc (endpoint parametrisation → centre)."""
    if rx == 0 or ry == 0 or (x0, y0) == (x1, y1):
        return [(x1, y1)]
    c, s_ = math.cos(math.radians(phi)), math.sin(math.radians(phi))
    dx, dy = (x0 - x1) / 2, (y0 - y1) / 2
    x1p, y1p = c * dx + s_ * dy, -s_ * dx + c * dy
    rx, ry = abs(rx), abs(ry)
    lam = x1p ** 2 / rx ** 2 + y1p ** 2 / ry ** 2
    if lam > 1:
        rx, ry = rx * math.sqrt(lam), ry * math.sqrt(lam)
    num_ = rx * rx * ry * ry - rx * rx * y1p * y1p - ry * ry * x1p * x1p
    den = rx * rx * y1p * y1p + ry * ry * x1p * x1p
    co = math.sqrt(max(0, num_ / den)) * (-1 if large == sweep else 1)
    cxp, cyp = co * rx * y1p / ry, -co * ry * x1p / rx
    cx, cy = c * cxp - s_ * cyp + (x0 + x1) / 2, s_ * cxp + c * cyp + (y0 + y1) / 2
    ang = lambda ux, uy, vx, vy: math.atan2(ux * vy - uy * vx, ux * vx + uy * vy)  # noqa: E731
    t1 = ang(1, 0, (x1p - cxp) / rx, (y1p - cyp) / ry)
    dt = ang((x1p - cxp) / rx, (y1p - cyp) / ry, (-x1p - cxp) / rx, (-y1p - cyp) / ry)
    if not sweep and dt > 0:
        dt -= 2 * math.pi
    elif sweep and dt < 0:
        dt += 2 * math.pi
    out = []
    for i in range(1, n + 1):
        t = t1 + dt * i / n
        out.append((cx + rx * math.cos(t) * c - ry * math.sin(t) * s_, cy + rx * math.cos(t) * s_ + ry * math.sin(t) * c))
    return out


def d_polys(d):
    """The sub-paths of a path (absolute M L H V C Q A Z, as this module writes them) as closed polylines."""
    toks = re.findall(r'[MLHVCQAZ]|-?\d*\.?\d+(?:e-?\d+)?', d)
    polys, cur_poly, i, cmd, cur = [], [], 0, None, (0, 0)
    while i < len(toks):
        t = toks[i]
        if t.isalpha():
            cmd = t
            i += 1
            if cmd == 'Z' and cur_poly:
                polys.append(cur_poly)
                cur = cur_poly[0]
                cur_poly = []
            continue
        v = lambda k: float(toks[i + k])  # noqa: E731
        if cmd == 'M':
            if cur_poly:
                polys.append(cur_poly)
            cur = (v(0), v(1)); cur_poly = [cur]; i += 2
            cmd = 'L'
        elif cmd == 'L':
            cur = (v(0), v(1)); cur_poly.append(cur); i += 2
        elif cmd == 'H':
            cur = (v(0), cur[1]); cur_poly.append(cur); i += 1
        elif cmd == 'V':
            cur = (cur[0], v(0)); cur_poly.append(cur); i += 1
        elif cmd == 'C':
            cur_poly += cubic_pts(cur, (v(0), v(1)), (v(2), v(3)), (v(4), v(5)), 8)[1:]
            cur = (v(4), v(5)); i += 6
        elif cmd == 'Q':
            p0, p1, p2 = cur, (v(0), v(1)), (v(2), v(3))
            cur_poly += [((1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * p1[0] + u * u * p2[0],
                          (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * p1[1] + u * u * p2[1]) for u in (k / 8 for k in range(1, 9))]
            cur = p2; i += 4
        elif cmd == 'A':
            cur_poly += _arc_pts(cur[0], cur[1], v(0), v(1), v(2), int(v(3)), int(v(4)), v(5), v(6))
            cur = (v(5), v(6)); i += 7
        else:
            i += 1
    if cur_poly:
        polys.append(cur_poly)
    return [q for q in polys if len(q) > 2]


def glyph_gap(polys, p, evenodd=False):
    """How far the point p is from the filled region of the polylines: the distance to the nearest edge, negative
    when p lies inside the fill (nonzero winding, or even-odd)."""
    best, wind = 1e9, 0
    for q in polys:
        n = len(q)
        for j in range(n):
            (ax, ay), (bx, by) = q[j], q[(j + 1) % n]
            dx, dy = bx - ax, by - ay
            ll = dx * dx + dy * dy
            u = 0 if ll == 0 else max(0, min(1, ((p[0] - ax) * dx + (p[1] - ay) * dy) / ll))
            best = min(best, math.hypot(ax + u * dx - p[0], ay + u * dy - p[1]))
            if ay <= p[1] < by and (bx - ax) * (p[1] - ay) - (p[0] - ax) * (by - ay) > 0:
                wind += 1
            elif by <= p[1] < ay and (bx - ax) * (p[1] - ay) - (p[0] - ax) * (by - ay) < 0:
                wind -= 1
    inside = (wind % 2) if evenodd else wind != 0
    return -best if inside else best


DOT = re.compile(r'<circle cx="([\d.]+)" cy="([\d.]+)" r="([\d.]+)" fill="#ffffff" fill-opacity="0.9"'
                 r'((?: (?:class|data-[\w-]+)="[^"]*")*)/>')        # (+ the animation markers of kit3d.mark, if on)


def dot_clear(parts, d, matrix=None, gap=7, face=(9, 8, 110, 108, 26), evenodd=False):
    """The specular dot of a key kept off its glyph: when the glyph d (drawn with the transform `matrix`, a
    'matrix(k 0 0 k x y)' string) comes within `gap` of the dot, the dot moves to the nearest clear spot near the top
    left of the face, on the highlight and above the glyph's top; when there is none it is left out. A dot next to
    a letter reads as part of it (an Ü, a stud on a cross, a bump on a B, a full stop before a word)."""
    flat = _flat(parts)
    hit = [(i, m) for i, p in enumerate(flat) for m in [DOT.fullmatch(p)] if m]
    if not hit:
        return flat
    i, m = hit[0]
    x, y, r = float(m.group(1)), float(m.group(2)), float(m.group(3))
    k, ox, oy = 1, 0, 0
    if matrix:
        a = [float(v) for v in re.findall(r'-?[\d.]+', matrix)]
        k, ox, oy = a[0], a[4], a[5]
    polys = [[(ox + px * k, oy + py * k) for px, py in q] for q in d_polys(d)]
    need = gap + r
    if glyph_gap(polys, (x, y), evenodd) >= need:
        return flat
    fx, fy, fw, fh, fr = face
    by0 = min(py for q in polys for _, py in q)
    best = None
    for dist in range(2, 26, 2):
        for ang in range(0, 360, 15):
            q = (x + dist * math.cos(math.radians(ang)), y + dist * math.sin(math.radians(ang)))
            # on the lit top-left part of the face, well inside its rounded outline
            if q[0] - fx < r + 7 or q[1] - fy < r + 7 or q[0] > fx + fw * .55 or q[1] > fy + fh * .5:
                continue
            cx_, cy_ = min(max(q[0], fx + fr), fx + fw - fr), min(max(q[1], fy + fr), fy + fh - fr)
            if math.hypot(q[0] - cx_, q[1] - cy_) > fr - r - 6:
                continue
            # above the glyph's top: in a counter, between strokes or beside a word it reads as one more mark
            if q[1] > by0 - r - 3:
                continue
            if glyph_gap(polys, q, evenodd) >= need:
                best = q
                break
        if best:
            break
    if best:
        flat[i] = circle(best[0], best[1], r, WHITE, .9)
        if m.group(4):
            flat[i] = flat[i][:-2] + m.group(4) + '/>'
    else:
        flat.pop(i)
    return flat


def d_bbox(d):
    """The bounding box of a path made of absolute M L H V C Q A Z commands (as this module writes them)."""
    toks = re.findall(r'[MLHVCQAZ]|-?\d*\.?\d+(?:e-?\d+)?', d)
    pts, i, cmd, cur = [], 0, None, (0, 0)
    while i < len(toks):
        t = toks[i]
        if t.isalpha():
            cmd = t
            i += 1
            if cmd == 'Z':
                continue
            continue
        v = lambda k: float(toks[i + k])  # noqa: E731
        if cmd in 'ML':
            cur = (v(0), v(1)); pts.append(cur); i += 2
        elif cmd == 'H':
            cur = (v(0), cur[1]); pts.append(cur); i += 1
        elif cmd == 'V':
            cur = (cur[0], v(0)); pts.append(cur); i += 1
        elif cmd == 'C':
            p0, p1, p2, p3 = cur, (v(0), v(1)), (v(2), v(3)), (v(4), v(5))
            pts += cubic_pts(p0, p1, p2, p3, 8)
            cur = p3; i += 6
        elif cmd == 'Q':
            p0, p1, p2 = cur, (v(0), v(1)), (v(2), v(3))
            pts += [((1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * p1[0] + u * u * p2[0],
                     (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * p1[1] + u * u * p2[1]) for u in (k / 8 for k in range(9))]
            cur = p2; i += 4
        elif cmd == 'A':
            pts += _arc_pts(cur[0], cur[1], v(0), v(1), v(2), int(v(3)), int(v(4)), v(5), v(6))
            cur = (v(5), v(6)); i += 7
        else:
            i += 1
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return min(xs), min(ys), max(xs), max(ys)


def fit_matrix(d, w=90, h=86, cx=CX, cy=CY, kmax=1.7, kmin=.5, extra=0):
    """The transform that scales the glyph d (its box grown by `extra` at the bottom, for a solid's thickness) to fill
    a w x h box centred on (cx, cy)."""
    x0, y0, x1, y1 = d_bbox(d)
    y1 += extra
    k = max(kmin, min(kmax, w / max(1, x1 - x0), h / max(1, y1 - y0)))
    gx, gy = (x0 + x1) / 2, (y0 + y1) / 2
    return f'matrix({num(k)} 0 0 {num(k)} {num(cx - gx * k)} {num(cy - gy * k)})', k


def fitted(parts, d, w=90, h=86, cx=CX, cy=CY, kmax=1.7, extra=0, safe=SAFE):
    """parts (drawn around the glyph d) scaled and centred so the glyph fills its key boldly; `safe`: the shared
    margin kept inside the box on every side (0 for the free-standing solids, which fill the square)."""
    t, k = fit_matrix(d, w - 2 * safe, h - 2 * safe, cx, cy, kmax, extra=extra)
    if abs(k - 1) < .01 and 'matrix(1 0 0 1 0 0)' == t:
        return parts
    body = ''.join(p for p in _flat(parts) if p)
    return [f'<g transform="{t}">{body}</g>']


def _flat(parts):
    out = []
    for p in parts:
        if isinstance(p, (list, tuple)):
            out += _flat(p)
        elif p:
            out.append(p)
    return out


def on_button(art, key, d, color=WHITE, evenodd=False, fit=(90, 86), overlay=None, **kw):
    """The most common emoji of the set: a glyph raised on a key, filling it boldly (fit=(w, h): the box the glyph
    is scaled into; None keeps it as drawn). overlay(art): details drawn over the glyph, scaled with it."""
    parts = emboss(art, d, key, color, evenodd=evenodd, **kw)
    if overlay:
        parts += overlay(art)
    t = None
    if fit:
        t, _ = fit_matrix(d, fit[0] - 2 * SAFE, fit[1] - 2 * SAFE, CX, CY, 1.7)
        parts = fitted(parts, d, *fit)
    return dot_clear(button(art, key), d, t, evenodd=evenodd) + parts


def keyed(art, key, parts, d, w=90, h=86, cx=CX, cy=CY, kmax=1.7, evenodd=False, **kw):
    """A key (button()) with the parts drawn round the glyph d fitted on it, its specular dot kept off the glyph."""
    t, _ = fit_matrix(d, w - 2 * SAFE, h - 2 * SAFE, cx, cy, kmax)
    return dot_clear(button(art, key, **kw), d, t, evenodd=evenodd) + fitted(parts, d, w, h, cx, cy, kmax)


def auto_fit(parts, w=116, h=114, cy=62, kmax=1.5):
    """A free-standing symbol (one or more solids) scaled up and centred to fill the emoji square: its box is found from
    its untransformed paths, its thickness from the translate of its sides."""
    flat = _flat(parts)
    ds = [m.group(1) for p in flat if p.startswith('<path') and 'transform=' not in p
          for m in [re.search(r' d="([^"]+)"', p)] if m]
    depth = max([float(m.group(1)) for p in flat for m in [re.search(r'translate\(0 ([\d.]+)\)', p)] if m] or [0])
    return fitted(flat, ''.join(ds), w, h, 64, cy, kmax, extra=depth, safe=0)


def solid_fit(parts, d, depth=6, w=116, h=114, cy=62):
    """A free-standing solid scaled up to fill the emoji square (its thickness counted)."""
    return fitted(parts, d, w, h, 64, cy, 1.5, extra=depth, safe=0)


# ---------------------------------------------------------------- shapes from a distance field (real holes)

def trace_d(sdf, x0, y0, x1, y1, step=.25, tol=.12):
    """The outline of the region sdf(X, Y) < 0 (numpy arrays in, numpy array out) by marching squares, as a path for
    fill-rule evenodd: every hole is a real hole."""
    import numpy as np
    xs = np.arange(x0, x1 + step, step)
    ys = np.arange(y0, y1 + step, step)
    X, Y = np.meshgrid(xs, ys)
    V = sdf(X, Y)
    V = np.pad(V, 1, constant_values=1.0)
    xs = np.concatenate([[xs[0] - step], xs, [xs[-1] + step]])
    ys = np.concatenate([[ys[0] - step], ys, [ys[-1] + step]])
    ny, nx = V.shape

    def ep(e):
        """The crossing point on a grid edge ('h', i, j): (i, j)-(i, j+1); ('v', i, j): (i, j)-(i+1, j)."""
        k, i, j = e
        if k == 'h':
            a, b = V[i, j], V[i, j + 1]
            t = a / (a - b)
            return xs[j] + t * step, ys[i]
        a, b = V[i, j], V[i + 1, j]
        t = a / (a - b)
        return xs[j], ys[i] + t * step
    nbr = {}

    def link(a, b):
        nbr.setdefault(a, []).append(b)
        nbr.setdefault(b, []).append(a)
    ins = V < 0
    for i in range(ny - 1):
        for j in range(nx - 1):
            c = (ins[i, j] << 3) | (ins[i, j + 1] << 2) | (ins[i + 1, j + 1] << 1) | ins[i + 1, j]
            if c in (0, 15):
                continue
            T, R, B, L = ('h', i, j), ('v', i, j + 1), ('h', i + 1, j), ('v', i, j)
            segs = {1: [(L, B)], 2: [(B, R)], 3: [(L, R)], 4: [(T, R)], 6: [(T, B)], 7: [(L, T)], 8: [(L, T)],
                    9: [(T, B)], 11: [(T, R)], 12: [(L, R)], 13: [(B, R)], 14: [(L, B)]}
            if c in (5, 10):
                centre = (V[i, j] + V[i, j + 1] + V[i + 1, j] + V[i + 1, j + 1]) / 4 < 0
                if c == 5:
                    segs[5] = [(L, T), (B, R)] if centre else [(T, R), (L, B)]
                else:
                    segs[10] = [(T, R), (L, B)] if centre else [(L, T), (B, R)]
            for a, b in segs[c]:
                link(a, b)
    seen, d = set(), ''
    for start in list(nbr):
        if start in seen:
            continue
        loop, prev, cur = [start], None, start
        seen.add(start)
        while True:
            nxt = [n for n in nbr[cur] if n != prev and (n not in seen or (n == start and len(loop) > 2))]
            if not nxt:
                break
            prev, cur = cur, nxt[0]
            if cur == start:
                break
            seen.add(cur)
            loop.append(cur)
        pts = _rdp([ep(e) for e in loop] + [ep(loop[0])], tol)[:-1]
        if len(pts) > 2:
            d += 'M' + 'L'.join(pt(p) for p in pts) + 'Z'
    return d


def _rdp(pts, tol):
    if len(pts) < 3:
        return pts
    (ax, ay), (bx, by) = pts[0], pts[-1]
    L = math.hypot(bx - ax, by - ay)
    best, idx = -1, 0
    for i, (x, y) in enumerate(pts[1:-1], 1):
        dd = abs((bx - ax) * (ay - y) - (ax - x) * (by - ay)) / L if L else math.hypot(x - ax, y - ay)
        if dd > best:
            best, idx = dd, i
    if best <= tol:
        return [pts[0], pts[-1]]
    return _rdp(pts[:idx + 1], tol)[:-1] + _rdp(pts[idx:], tol)
