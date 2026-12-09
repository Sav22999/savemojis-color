#!/usr/bin/env python3
"""
SavEmojis Color 2.0 — builds the fonts from the 3D drawings in svg3d/.

    python3 tools/build-font3d.py --version 2.0

Writes into fonts/ the same files as tools/build-font.py (same family, same names):

    SavEmojisColor.ttf    TrueType outlines + COLRv1 (gradients) + COLRv0 (flat fallback) + CPAL + OpenType-SVG
    SavEmojisColor.otf    CFF outlines      + the same colour tables
    SavEmojisColor.woff   the TTF compressed for the web
    SavEmojisColor.woff2  the same with brotli

The 3D drawings are filled with linear and radial gradients, so the colour formats are:
COLRv1 — every gradient as a real PaintLinearGradient / PaintRadialGradient: Chrome, Edge and every Chromium browser
         (98+), Firefox (107+), Windows 11, Android 12+, recent Linux (FreeType 2.13+ / Cairo 1.18+).
COLRv0 — a flat copy (each gradient as its average colour) for older programs, as far as its 16-bit layer count goes;
         the rest of the emojis draw a one-colour silhouette there.
OpenType-SVG — the svg3d documents themselves (gzip-compressed in TTF/OTF): Safari and the apps of macOS and iOS,
         Firefox, Adobe apps.

Every code point of the flat set (svg/) is covered: a drawing svg3d/ lacks (the 26 regional indicator letters) comes from
svg/. The SVG reader, the sequences (GSUB) and the metrics are those of tools/svgfont.py and tools/build-font.py.

Needs fontTools (pip install fonttools) and brotli for WOFF2.
"""

import argparse
import hashlib
import importlib.util
import math
import os
import re
import sys
import time
import xml.etree.ElementTree as ET

from fontTools.colorLib.builder import buildCOLR, buildCPAL, populateCOLRv0
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.fontBuilder import FontBuilder
from fontTools.misc.transform import Identity, Transform
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables.S_V_G_ import SVGDocument

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, file))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


svgfont = load('svgfont', 'svgfont.py')
flat = load('build_font', 'build-font.py')          # names, svg_document(), merge_layers(), metrics
UPM, ASCENT = svgfont.UPM, svgfont.ASCENT
FE0F = svgfont.FE0F
FAMILY, PS_NAME, FILE = flat.FAMILY, flat.PS_NAME, flat.FILE
TONES = flat.TONES
V0_BUDGET = flat.V0_BUDGET
V0_MIN_ALPHA = 0.2         # COLRv0 copy: a layer fainter than this (shine, soft shadow) is left out
NAME_RE = re.compile(r'[0-9a-f]+(-[0-9a-f]+)*\.svg')


def log(*args):
    print(*args, file=sys.stderr)


# ---------------------------------------------------------------- SVG → shapes and paints

def hex_rgb(value):
    v = value.strip().lower()
    v = svgfont.NAMED.get(v, v)
    if v is None:
        return None
    h = v[1:]
    if len(h) == 3:
        h = ''.join(c * 2 for c in h)
    if not re.fullmatch(r'[0-9a-f]{6}', h):
        raise ValueError(f'unsupported colour {value!r}')
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def number(v, default=0.0):
    if v is None:
        return default
    v = v.strip()
    return float(v[:-1]) / 100 if v.endswith('%') else float(v)


def stops_of(grad, opacity):
    """The stops as the SVG renderer sees them: offsets clamped to 0..1 and never going back, opacity applied; stops
    that change nothing (the middle one of three equal colours, exact repeats) dropped."""
    out, last = [], 0.0
    for s in grad:
        if s.tag.split('}')[-1] != 'stop':
            continue
        off = max(last, min(1.0, max(0.0, number(s.get('offset'), 0.0))))
        last = off
        rgb = hex_rgb(s.get('stop-color', '#000000')) or (0, 0, 0)
        a = max(0.0, min(1.0, number(s.get('stop-opacity'), 1.0) * opacity))
        out.append((round(off, 4), rgb, round(a, 4)))
    dedup = []
    for st in out:
        if dedup and dedup[-1] == st:
            continue
        dedup.append(st)
    keep = []
    for i, st in enumerate(dedup):
        if 0 < i < len(dedup) - 1 and dedup[i - 1][1:] == st[1:] == dedup[i + 1][1:]:
            continue
        keep.append(st)
    return tuple(keep)


def similar(t, tol=1e-4):
    """True when the linear part of t is a uniform scale with rotation (and maybe a mirror): circles stay circles."""
    a, b, c, d = t[:4]
    n = max(abs(a), abs(b), abs(c), abs(d), 1e-9)
    return (abs(a - d) < tol * n and abs(b + c) < tol * n) or (abs(a + d) < tol * n and abs(b - c) < tol * n)


def rnd(v):
    return int(round(v))


def gradient_paint(grad, local_bbox, m, opacity):
    """A gradient element → paint tuple in font units. m: drawing user space of the shape → font units."""
    tag = grad.tag.split('}')[-1]
    stops = stops_of(grad, opacity)
    if not stops:
        return None
    if len(stops) == 1:
        return ('solid', stops[0][1], stops[0][2])
    t = m
    if grad.get('gradientUnits', 'objectBoundingBox') != 'userSpaceOnUse':
        x, y, w, h = local_bbox
        if w <= 0 or h <= 0:          # SVG does not paint a bounding-box gradient on a shape without area
            return None
        t = t.transform(Transform(w, 0, 0, h, x, y))
    t = t.transform(svgfont.parse_transform(grad.get('gradientTransform')))
    last = ('solid', stops[-1][1], stops[-1][2])
    if tag == 'linearGradient':
        unit = grad.get('gradientUnits', 'objectBoundingBox') != 'userSpaceOnUse'
        x1, y1 = number(grad.get('x1'), 0.0), number(grad.get('y1'), 0.0)
        x2, y2 = number(grad.get('x2'), 1.0 if unit else 0.0), number(grad.get('y2'), 0.0)
        if x1 == x2 and y1 == y2:
            return last
        p0, p1 = t.transformPoint((x1, y1)), t.transformPoint((x2, y2))
        # p2: the direction of the lines of equal colour (perpendicular to the vector in gradient space, then mapped)
        dx, dy = t.transformVector((-(y2 - y1), x2 - x1))
        n = math.hypot(dx, dy)
        if n == 0:
            return last
        p2 = (p0[0] + dx / n * 1024, p0[1] + dy / n * 1024)
        return ('linear', (rnd(p0[0]), rnd(p0[1]), rnd(p1[0]), rnd(p1[1]), rnd(p2[0]), rnd(p2[1])), stops)
    cx, cy = number(grad.get('cx'), 0.5), number(grad.get('cy'), 0.5)
    r = number(grad.get('r'), 0.5)
    fx, fy = number(grad.get('fx'), cx) if grad.get('fx') else cx, number(grad.get('fy'), cy) if grad.get('fy') else cy
    if r <= 0:
        return last
    det = t[0] * t[3] - t[1] * t[2]
    if det == 0:
        return last
    s = math.sqrt(abs(det))
    c1 = t.transformPoint((cx, cy))
    f = t.transformPoint((fx, fy))
    if similar(t):
        return ('radial', (rnd(f[0]), rnd(f[1]), 0, rnd(c1[0]), rnd(c1[1]), max(1, rnd(r * s))), stops, None)
    # an ellipse: a circle in a space of the same area, put in place by PaintTransform (around the centre)
    a, b, c, d = (v / s for v in t[:4])
    inv = Transform(a, b, c, d, 0, 0).inverse()
    f0 = inv.transformVector((f[0] - c1[0], f[1] - c1[1]))
    aff = (round(a, 5), round(b, 5), round(c, 5), round(d, 5),
           round(c1[0] - (a * c1[0] + c * c1[1]), 2), round(c1[1] - (b * c1[0] + d * c1[1]), 2))
    return ('radial', (rnd(c1[0] + f0[0]), rnd(c1[1] + f0[1]), 0, rnd(c1[0]), rnd(c1[1]), max(1, rnd(r * s))), stops, aff)


def local_bounds(tag, a, d):
    f = lambda k: float(a.get(k, 0))
    if tag == 'circle':
        return f('cx') - f('r'), f('cy') - f('r'), 2 * f('r'), 2 * f('r')
    if tag == 'ellipse':
        return f('cx') - f('rx'), f('cy') - f('ry'), 2 * f('rx'), 2 * f('ry')
    if tag == 'rect':
        return f('x'), f('y'), f('width'), f('height')
    pen = BoundsPen(None)
    for op, args in svgfont.record(d, Identity):
        getattr(pen, op)(*args)
    if not pen.bounds:
        return 0, 0, 0, 0
    x0, y0, x1, y1 = pen.bounds
    return x0, y0, x1 - x0, y1 - y0


def shapes_of(path):
    """The filled shapes of a drawing, in painting order: [(outline in font units, paint)]."""
    root = ET.parse(path).getroot()
    tag = lambda el: el.tag.split('}')[-1]
    vb = [float(x) for x in re.split(r'[\s,]+', root.get('viewBox', '0 0 128 128').strip())]
    s = UPM / max(vb[2], vb[3])
    base = Transform(s, 0, 0, -s, -vb[0] * s, ASCENT + vb[1] * s)       # the same placement as svg_document()
    grads = {el.get('id'): el for el in root.iter() if tag(el) in ('linearGradient', 'radialGradient')}
    out, notes = [], set()

    def walk(el, transform, style):
        t = tag(el)
        if t in ('defs', 'linearGradient', 'radialGradient', 'stop', 'title', 'desc', 'metadata', 'style'):
            return
        style = dict(style)
        for k in ('fill', 'fill-rule', 'fill-opacity', 'opacity'):
            if el.get(k) is not None:
                style[k] = el.get(k) if k not in ('opacity',) else style.get('opacity', 1.0) * float(el.get(k))
        for k in ('stroke', 'clip-path', 'mask', 'filter'):
            if el.get(k) is not None and el.get(k) != 'none':
                notes.add(f'{k} ignored')
        transform = transform.transform(svgfont.parse_transform(el.get('transform')))
        if t in ('svg', 'g'):
            for child in el:
                walk(child, transform, style)
            return
        d = svgfont.shape_path(t, el.attrib)
        if not d:
            if t not in ('svg', 'g'):
                notes.add(f'<{t}> ignored')
            return
        try:
            svgfont.record(d, Identity)
        except (IndexError, ValueError):          # a path with no points (e.g. d="MZ") paints nothing
            notes.add('empty path skipped')
            return
        opacity = float(style.get('opacity', 1.0)) * float(style.get('fill-opacity', 1.0))
        fill = style.get('fill', '#000000').strip()
        m = re.fullmatch(r'url\(\s*#([^)\s]+)\s*\)', fill)
        if m:
            grad = grads.get(m.group(1))
            if grad is None:
                notes.add(f'missing gradient {m.group(1)}')
                return
            paint = gradient_paint(grad, local_bounds(t, el.attrib, d), transform, opacity)
        else:
            rgb = hex_rgb(fill)
            paint = None if rgb is None else ('solid', rgb, round(min(1.0, opacity), 4))
        if paint is None or (paint[0] == 'solid' and paint[2] <= 0) or (paint[0] != 'solid' and not any(st[2] > 0 for st in paint[2])):
            return
        value = svgfont.record(d, transform)
        if style.get('fill-rule') == 'evenodd':
            value = svgfont.even_odd_to_nonzero(value)
        out.append((value, paint))

    walk(root, base, {})
    return out, notes


def load_file(path):
    """Worker: one drawing → [(outline key, cubic outline rounded, paint)], notes."""
    shapes, notes = shapes_of(path)
    out = []
    for value, paint in shapes:
        key = svgfont.outline_key(svgfont.glyph_from(value))
        if key is None:
            continue
        h = hashlib.blake2b(repr(key).encode(), digest_size=16).digest()
        cubic = [(op, tuple((round(x, 1), round(y, 1)) for x, y in args)) for op, args in value]
        out.append((h, cubic, paint))
    return path, out, notes


# ---------------------------------------------------------------- flat copy (COLRv0)

def color_at(stops, t):
    """The colour line at t (padded): (r, g, b, a 0..1), straight colour."""
    if t <= stops[0][0]:
        return stops[0][1] + (stops[0][2],)
    for (o0, c0, a0), (o1, c1, a1) in zip(stops, stops[1:]):
        if t <= o1:
            k = (t - o0) / (o1 - o0) if o1 > o0 else 1.0
            a = a0 + (a1 - a0) * k
            if a <= 0:
                return c1 + (0.0,)
            rgb = tuple((c0[i] * a0 + (c1[i] * a1 - c0[i] * a0) * k) / a for i in range(3))
            return rgb + (a,)
    return stops[-1][1] + (stops[-1][2],)


def average(paint, box=None):
    """A paint as one colour (r, g, b, a 0..1) for the flat copy, or None when it is better left out there.
    Solid: itself. A gradient that fades out (a glow, a soft shadow, a shine) is left out: flat, it would be a hard blob.
    Linear: the colour where the middle of the shape falls on the gradient. Radial: the mean over the disc (rings
    weighted by their area)."""
    if paint[0] == 'solid':
        (r, g, b), a = paint[1], paint[2]
        return r, g, b, a
    stops = paint[2]
    alphas = [st[2] for st in stops]
    if min(alphas) < 0.05 and max(alphas) - min(alphas) > 0.3:
        return None
    if paint[0] == 'linear':
        if box is None:
            t = 0.5
        else:
            x0, y0, x1, y1, x2, y2 = paint[1]
            cx, cy = (box[0] + box[2]) / 2 - x0, (box[1] + box[3]) / 2 - y0
            dx, dy, qx, qy = x1 - x0, y1 - y0, x2 - x0, y2 - y0
            det = dx * qy - dy * qx                      # centre = p0 + t·(p1 - p0) + s·(p2 - p0)
            t = (cx * qy - cy * qx) / det if det else 0.5
        r, g, b, a = color_at(stops, t)
        return int(round(r)), int(round(g)), int(round(b)), a
    acc, wsum, n = [0.0, 0.0, 0.0, 0.0], 0.0, 32
    for i in range(n):
        t = (i + 0.5) / n
        r, g, b, a = color_at(stops, t)
        w = t
        acc[0] += w * r * a
        acc[1] += w * g * a
        acc[2] += w * b * a
        acc[3] += w * a
        wsum += w
    a = acc[3] / wsum
    if a <= 0:
        return None
    return tuple(int(round(acc[k] / acc[3])) for k in range(3)) + (a,)


# ---------------------------------------------------------------- the model

def build(svg3d, svg_flat, emoji_test):
    names3d = {f[:-4] for f in os.listdir(svg3d) if NAME_RE.fullmatch(f)}
    names_flat = {f[:-4] for f in os.listdir(svg_flat) if NAME_RE.fullmatch(f)} if svg_flat else set()
    from_flat = sorted(names_flat - names3d)
    files = sorted(names3d | names_flat)
    src = {n: os.path.join(svg3d if n in names3d else svg_flat, n + '.svg') for n in files}
    log(f'{FAMILY}: {len(names3d)} 3D drawings + {len(from_flat)} from svg/ ({", ".join(from_flat[:3])}{"…" if len(from_flat) > 3 else ""})')

    # one process: a drawing takes about 10 ms, the whole set well under a minute (a process pool gained little and
    # could hang silently when its workers did not start)
    loaded = {}
    for k, name in enumerate(files):
        path, shapes, notes = load_file(src[name])
        loaded[path] = shapes
        if notes:
            log(f'  {os.path.basename(path)}: {", ".join(sorted(notes))}')
        if (k + 1) % 500 == 0:
            log(f'  read {k + 1}/{len(files)}')

    order = ['.notdef']
    outlines = {'.notdef': []}
    glyph_of = {}                      # outline key → layer glyph name
    model_layers, cps_of, emoji_glyph, svg_source = {}, {}, {}, {}
    for n, name in enumerate(files):
        base = f'e{n}'
        order.append(base)
        outlines[base] = []
        layers = []
        for h, cubic, paint in loaded[src[name]]:
            if h not in glyph_of:
                g = f'l{len(glyph_of)}'
                glyph_of[h] = g
                order.append(g)
                outlines[g] = cubic
            layers.append((glyph_of[h], paint))
        model_layers[base] = layers
        cps = tuple(int(x, 16) for x in name.split('-'))
        cps_of[base] = cps
        emoji_glyph[cps] = base
        svg_source[base] = src[name]
    total = sum(len(v) for v in model_layers.values())
    log(f'  shapes: {total}, distinct outlines: {len(glyph_of)}')

    # palette: opaque colours for COLRv1 (the alpha goes in the paint), colours with alpha for COLRv0
    palette, pindex = [], {}

    def pal(rgba):
        if rgba not in pindex:
            pindex[rgba] = len(palette)
            palette.append(rgba)
        return pindex[rgba]

    def colorline(stops):
        return {'Extend': 'pad', 'ColorStop': [{'StopOffset': o, 'PaletteIndex': pal(rgb + (255,)), 'Alpha': a}
                                              for o, rgb, a in stops]}

    def v1_paint(p):
        if p[0] == 'solid':
            return {'Format': 2, 'PaletteIndex': pal(p[1] + (255,)), 'Alpha': p[2]}
        if p[0] == 'linear':
            x0, y0, x1, y1, x2, y2 = p[1]
            return {'Format': 4, 'ColorLine': colorline(p[2]), 'x0': x0, 'y0': y0, 'x1': x1, 'y1': y1, 'x2': x2, 'y2': y2}
        x0, y0, r0, x1, y1, r1 = p[1]
        grad = {'Format': 6, 'ColorLine': colorline(p[2]), 'x0': x0, 'y0': y0, 'r0': r0, 'x1': x1, 'y1': y1, 'r1': r1}
        if p[3] is None:
            return grad
        xx, yx, xy, yy, dx, dy = p[3]
        return {'Format': 12, 'Paint': grad, 'Transform': {'xx': xx, 'yx': yx, 'xy': xy, 'yy': yy, 'dx': dx, 'dy': dy}}

    paint_cache = {}
    colr1 = {}
    for base, layers in model_layers.items():
        items = []
        for g, p in layers:
            if p not in paint_cache:
                paint_cache[p] = v1_paint(p)
            items.append({'Format': 10, 'Glyph': g, 'Paint': paint_cache[p]})
        if items:
            colr1[base] = {'Format': 1, 'Layers': items}

    # COLRv0: flat layers (gradient → average colour, the faint ones left out), the emojis without skin tone first
    flat_layers = {}
    for base, layers in model_layers.items():
        fl = []
        for g, p in layers:
            c = average(p, flat.bounds(outlines[g]))
            if c is None or c[3] < V0_MIN_ALPHA:
                continue
            r, gg, b, a = c
            fl.append((g, (r, gg, b, max(0, min(255, int(round(a * 255)))))))
        # neighbours of the same colour and the same glyph twice in a row cost one layer
        dedup = []
        for item in fl:
            if dedup and dedup[-1] == item:
                continue
            dedup.append(item)
        flat_layers[base] = dedup
    bases = sorted(colr1, key=lambda g: (any(c in TONES for c in cps_of[g]), int(g[1:])))
    used, colr0, silhouette = 0, {}, {}
    for g in bases:
        fl = flat_layers[g]
        if fl and used + len(fl) <= V0_BUDGET:
            used += len(fl)
            colr0[g] = [(lg, pal(c)) for lg, c in fl]
        else:
            # programs without COLRv1 draw at least a silhouette: the biggest opaque shape
            best, best_area = None, -1
            for lg, p in model_layers[g]:
                c = average(p)
                if c is None or c[3] < 0.9:
                    continue
                bb = flat.bounds(outlines[lg])
                ar = (bb[2] - bb[0]) * (bb[3] - bb[1]) if bb else 0
                if ar > best_area:
                    best, best_area = lg, ar
            if best is None and model_layers[g]:
                best = model_layers[g][0][0]
            if best:
                silhouette[g] = best
                outlines[g] = outlines[best]
    log(f'  COLRv1: {len(colr1)} emojis, COLRv0: {len(colr0)} emojis ({used} layers), silhouette only in COLRv0: {len(silhouette)}')

    clip = {}
    for base, layers in model_layers.items():
        bb = None
        for g, _ in layers:
            b = flat.bounds(outlines[g])
            if b:
                bb = b if bb is None else (min(bb[0], b[0]), min(bb[1], b[1]), max(bb[2], b[2]), max(bb[3], b[3]))
        if bb:
            clip[base] = tuple(int(math.floor(v)) if i < 2 else int(math.ceil(v)) for i, v in enumerate(bb))

    # cmap and sequences: as tools/build-font.py
    cmap, widths = {}, {g: UPM for g in order}
    for cp, wide in svgfont.SUPPORT.items():
        if (cp,) in emoji_glyph:
            continue
        g = f'u{cp:04X}'
        order.append(g)
        outlines[g] = []
        widths[g] = UPM if wide else 0
        cmap[cp] = g
    for cps, g in emoji_glyph.items():
        if len(cps) == 1:
            cmap[cps[0]] = g
    for cps in emoji_glyph:
        for cp in cps:
            if cp not in cmap:
                g = f'u{cp:04X}'
                order.append(g)
                outlines[g] = []
                widths[g] = UPM
                cmap[cp] = g
    ligatures = {}
    by_plain = {tuple(c for c in cps if c != FE0F): g for cps, g in emoji_glyph.items()}

    def add(seq, g):
        if len(seq) > 1 and all(c in cmap for c in seq):
            ligatures.setdefault(seq, g)

    for cps, g in emoji_glyph.items():
        plain = tuple(c for c in cps if c != FE0F)
        add(cps, g)
        add(plain, g)
        if len(plain) > 1:
            add((plain[0], FE0F) + plain[1:], g)
    if emoji_test:
        for seq in svgfont.sequences_from_test(emoji_test):
            g = by_plain.get(tuple(c for c in seq if c != FE0F))
            if g:
                add(seq, g)
    fea = ''
    if ligatures:
        rules = '\n'.join('    sub ' + ' '.join(cmap[c] for c in seq) + f' by {g};'
                          for seq, g in sorted(ligatures.items(), key=lambda kv: (-len(kv[0]), kv[0])))
        fea = ('languagesystem DFLT dflt;\nlanguagesystem latn dflt;\n\nlookup emoji_sequences useExtension {\n' + rules +
               '\n} emoji_sequences;\n\nfeature ccmp {\n    lookup emoji_sequences;\n} ccmp;\n')
    log(f'  glyphs: {len(order)} ({len(glyph_of)} layers), colours: {len(palette)}, sequences: {len(ligatures)}')
    if len(order) > 65535:
        raise SystemExit(f'too many glyphs: {len(order)}')
    if len(palette) > 65535:
        raise SystemExit(f'too many colours: {len(palette)}')
    return dict(order=order, outlines=outlines, widths=widths, cmap=cmap, colr1=colr1, colr0=colr0, silhouette=silhouette,
                palette=palette, fea=fea, svg_source=svg_source, clip=clip, count=len(files),
                emojis=len(emoji_glyph), sequences=len(ligatures))


# ---------------------------------------------------------------- the files

def finish(fb, model, version):
    names = {
        'copyright': 'Copyright 2026 Saverio Morelli and the SavEmojis contributors',
        'familyName': FAMILY,
        'styleName': 'Regular',
        'uniqueFontIdentifier': f'{PS_NAME} {version}',
        'fullName': FAMILY,
        'version': f'Version {version}',
        'psName': PS_NAME,
        'manufacturer': 'Saverio Morelli',
        'designer': 'Saverio Morelli',
        'description': 'Open-source colour emoji font: soft 3D style, made for the Emoji add-on and emojiaddon.com.',
        'vendorURL': 'https://www.emojiaddon.com',
        'licenseDescription': 'This Font Software is licensed under the SIL Open Font License, Version 1.1.',
        'licenseInfoURL': 'https://openfontlicense.org',
    }
    fb.setupNameTable(names)
    fb.setupOS2(version=4, sTypoAscender=ASCENT, sTypoDescender=svgfont.DESCENT, sTypoLineGap=svgfont.LINE_GAP,
                usWinAscent=svgfont.LINE_ASCENT, usWinDescent=-svgfont.LINE_DESCENT, fsType=0, achVendID='SAVM',
                fsSelection=0x40 | 0x80, usWeightClass=400, ulCodePageRange1=1)
    fb.setupHorizontalHeader(ascent=svgfont.LINE_ASCENT, descent=svgfont.LINE_DESCENT, lineGap=svgfont.LINE_GAP)
    font = fb.font
    font['CPAL'] = buildCPAL([[(r / 255, g / 255, b / 255, a / 255) for r, g, b, a in model['palette']]])
    glyph_map = font.getReverseGlyphMap()
    colr = buildCOLR(model['colr1'], version=1, glyphMap=glyph_map, clipBoxes=model['clip'])
    populateCOLRv0(colr.table, model['colr0'], glyph_map)          # the same table also carries the flat copy
    font['COLR'] = colr
    gids = {g: i for i, g in enumerate(model['order'])}
    docs = [SVGDocument(flat.svg_document(src, gids[g]), gids[g], gids[g], compressed=True)
            for g, src in sorted(model['svg_source'].items(), key=lambda kv: gids[kv[0]])]
    svg = newTable('SVG ')
    svg.docList = docs
    font['SVG '] = svg
    if model['fea']:
        addOpenTypeFeaturesFromString(font, model['fea'])


def metrics_of(model):
    out = {}
    for g in model['order']:
        b = flat.bounds(model['outlines'][g]) if model['outlines'][g] else None
        out[g] = (model['widths'][g], int(b[0]) if b else 0)
    return out


def write_ttf(model, version, path):
    fb = FontBuilder(UPM, isTTF=True)
    fb.setupGlyphOrder(model['order'])
    fb.setupCharacterMap(model['cmap'])
    glyphs, names = {}, set(model['order'])
    for g in model['order']:
        if g in model['silhouette']:          # a reference to the layer, not a copy
            pen = TTGlyphPen(names)
            pen.addComponent(model['silhouette'][g], (1, 0, 0, 1, 0, 0))
            glyphs[g] = pen.glyph()
        elif model['outlines'][g]:
            glyphs[g] = svgfont.glyph_from(model['outlines'][g])
        else:
            glyphs[g] = TTGlyphPen(None).glyph()
    fb.setupGlyf(glyphs)
    fb.setupHorizontalMetrics(metrics_of(model))
    fb.setupPost(keepGlyphNames=False)
    finish(fb, model, version)
    fb.save(path)


def write_otf(model, version, path):
    fb = FontBuilder(UPM, isTTF=False)
    fb.setupGlyphOrder(model['order'])
    fb.setupCharacterMap(model['cmap'])
    charstrings = {}
    for g in model['order']:
        pen = T2CharStringPen(model['widths'][g], None)
        for op, args in model['outlines'][g]:
            getattr(pen, op)(*args)
        charstrings[g] = pen.getCharString()
    fb.setupCFF(PS_NAME, {'FullName': FAMILY, 'FamilyName': FAMILY, 'Weight': 'Regular',
                          'Copyright': 'Copyright 2026 Saverio Morelli. SIL Open Font License 1.1'}, charstrings, {})
    fb.setupHorizontalMetrics(metrics_of(model))
    fb.setupPost()
    finish(fb, model, version)
    fb.save(path)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--svg3d', default=os.path.join(ROOT, 'svg3d'))
    ap.add_argument('--svg', default=os.path.join(ROOT, 'svg'), help='flat drawings: used for what svg3d/ lacks')
    ap.add_argument('--emoji-test', default=os.path.join(ROOT, 'data', 'emoji-test.txt'))
    ap.add_argument('--out', default=os.path.join(ROOT, 'fonts'))
    ap.add_argument('--version', default='2.0')
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    model = build(args.svg3d, args.svg if os.path.isdir(args.svg) else None,
                  args.emoji_test if os.path.isfile(args.emoji_test) else None)
    ttf = os.path.join(args.out, f'{FILE}.ttf')
    otf = os.path.join(args.out, f'{FILE}.otf')
    t0 = time.time()
    write_ttf(model, args.version, ttf)
    log(f'  TTF written ({time.time() - t0:.0f} s)')
    write_otf(model, args.version, otf)
    log('  OTF written')
    for flavor in ('woff', 'woff2'):
        try:
            f = TTFont(ttf)
            # the web formats compress the whole file: plain SVG documents compress better than gzipped ones
            svg = f['SVG ']
            svg.docList = [SVGDocument(d.data, d.startGlyphID, d.endGlyphID, False) for d in svg.docList]
            f.flavor = flavor
            f.save(os.path.join(args.out, f'{FILE}.{flavor}'))
        except ImportError:
            log(f'  {flavor}: skipped (pip install brotli)')
    for name in sorted(os.listdir(args.out)):
        log(f'  {name}: {os.path.getsize(os.path.join(args.out, name)) / 1e6:.1f} MB')


if __name__ == '__main__':
    main()
