#!/usr/bin/env python3
"""
SavEmojis Color Animated 2.0 — every 3D emoji of svg3d/ with a short loop (tools/animate.py is the 1.x set, on svg/).

    python3 tools/animate3d.py --mark                    # animated/marked/: the 3D drawings with their parts named
    python3 tools/animate3d.py --sample --export         # the review sample -> animated/svg|webp|gif
    python3 tools/animate3d.py --only 1f602 2764 --export
    python3 tools/animate3d.py                           # every emoji (needs --mark first)
    python3 tools/animate3d.py --sample --sheet DIR      # + contact sheets of the sample (animated WebP and PNG frames)

How it works :

1. The parts. The drawings are code: the shared helpers of the kits that draw an eye, a closed eye, a brow, a mouth,
   a tongue, a tear, a heart, a cheek, a wheel and its spokes, a cloud, a rain drop, a sun's rays, a wisp of steam, a
   sparkle, a flag's cloth, a person's head... name what they draw with kit3d.mark() (some drawings also name their
   own key parts the same way). With markers off (svg3d/, the fonts) nothing changes, byte for byte. `--mark` runs the
   sets with markers on and writes animated/marked/<file>.svg: the same drawing, each element with class="<part>"
   (and data-n, the instance: the left and the right eye). It checks that every marked file without its markers is
   exactly the file of svg3d/.

2. The motion. A Scene is a marked file split into its elements (each with its parts, its box and its transforms).
   An animation defines groups (Scene.group / Scene.each): a selector of elements (by part, by instance, by place),
   a parent group, an origin (a point of the group's box, computed: never hand-written coordinates) and a CSS
   animation; the elements keep their paint order (a group is written once per run of consecutive elements).
   Who gets what:
     - RICH: the part-level choreographies, one function per emoji (the 264 emojis of the 1.x set, with the same
       intent, and more);
     - otherwise the category motion of the emoji's subgroup (MOTIONS, refined by keywords of its name, KEYWORDS):
       every emoji gets one, using its named parts when it has them (eyes blink, wheels turn, steam rises, the cloth
       waves...) and moving the whole drawing only when it has none.
   Skin-tone variants use their base emoji's animation (the parts and boxes are their own).

3. The rules. Every animation of an emoji repeats a whole number of times in its loop, and every loop divides 4.8 s
   (so any mix of them loops together). Nothing may leave the 128 tile: the motion of every element is simulated
   (CSS transforms, origins, nesting) and a category motion is made gentler until it fits. With "reduce motion" the
   emoji stays still (and still looks exactly like the svg3d drawing). The keyframes a file uses are written once in
   it.

--export needs Google Chrome (frames), img2webp (libwebp) and ffmpeg: animated/webp/ and animated/gif/ (128 px, 15 fps);
--jobs N runs N exports in parallel (a hung chunk stops everything with an error).
"""

import argparse
import importlib
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
sys.path.insert(0, HERE)
from draw import SETS, CHROME, unicode_list, owner  # noqa: E402
import anim3d_geom as geo  # noqa: E402

SVG3D = os.path.join(ROOT, 'svg3d')
OUT = os.path.join(ROOT, 'animated')
MARKED = os.path.join(OUT, 'marked')
NS = 'http://www.w3.org/2000/svg'
ET.register_namespace('', NS)
FPS = 15                     # the exported WebP and GIF (every loop of the 4.8 s family is a whole number of frames)
SIZE = 128                   # their size in px (frames drawn at 256 and scaled down)
CYCLE = 4.8                  # every loop divides it
TONES = ('1f3fb', '1f3fc', '1f3fd', '1f3fe', '1f3ff')
_MARKS = re.compile(r' (?:class|data-[\w-]+)="[^"]*"')


def num(v):
    s = f'{v:.2f}'.rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s


def base_of(name):
    """The emoji without its skin tones (the variants use its animation)."""
    return '-'.join(p for p in name.split('-') if p not in TONES)


def info():
    """{file name: (emoji, name, group, subgroup, set)}"""
    return {f: (e, n, g, s, owner(g, s)) for f, e, n, g, s in unicode_list()}


# ====================================================================== 1. the marked drawings

def svg_doc(parts):
    body = '\n  '.join(p for p in parts if p)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128">\n  {body}\n</svg>\n'


def unmark(text):
    return _MARKS.sub('', text)


def build_marked(sets=None, only=None):
    """Run the sets with markers on; write animated/marked/; check marked - markers == svg3d."""
    import kit3d
    kit3d.MARK = True
    os.makedirs(MARKED, exist_ok=True)
    meta = info()
    want = set(only) if only else None
    if sets is None:
        sets = sorted({meta[f][4] for f in want}) if want else list(SETS)
    bad, n, parts_seen = [], 0, {}
    for s in sets:
        result = importlib.import_module(f'sets3d.{s}').drawings()
        for f, parts in result.items():
            if want and f not in want:
                continue
            data = parts if isinstance(parts, str) else svg_doc(parts)
            n += 1
            still = os.path.join(SVG3D, f'{f}.svg')
            if os.path.isfile(still) and unmark(data) != open(still, encoding='utf-8').read():
                bad.append(f)
            for c in set(re.findall(r' class="([^"]*)"', data)):
                for k in c.split():
                    parts_seen[k] = parts_seen.get(k, 0) + 1
            path = os.path.join(MARKED, f'{f}.svg')
            if not os.path.isfile(path) or open(path, encoding='utf-8').read() != data:
                open(path, 'w', encoding='utf-8').write(data)
    print(f'marked: {n} files -> animated/marked/; markers removed == svg3d: {n - len(bad)} of {n}')
    if bad:
        print('  different (the drawing code changed since svg3d was written, or a marker changed it): '
              + ', '.join(bad[:30]))
    print('  parts: ' + ', '.join(f'{k} {v}' for k, v in sorted(parts_seen.items(), key=lambda kv: -kv[1])))
    return bad


# ====================================================================== 2. scenes

class Leaf:
    __slots__ = ('i', 'xml', 'chain', 'classes', 'data', 'box', 'hull', 'soft')


def _hull(points):
    """Convex hull (monotone chain): the few points that bound an element under any transform."""
    pts = sorted(set((round(x, 2), round(y, 2)) for x, y in points))
    if len(pts) <= 3:
        return pts

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lower, upper = [], []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


ALL = lambda leaf: True  # noqa: E731


def C(*names):
    """Elements of any of these parts."""
    s = set(names)
    return lambda leaf: bool(s & set(leaf.classes))


def NOT(sel):
    return lambda leaf: not sel(leaf)


def AND(*sels):
    return lambda leaf: all(s(leaf) for s in sels)


def OR(*sels):
    return lambda leaf: any(s(leaf) for s in sels)


def IDX(a, b=None):
    """Elements by their place in the drawing (a fallback: prefer parts)."""
    b = a + 1 if b is None else b
    return lambda leaf: a <= leaf.i < (b if b >= 0 else 10 ** 6 + b)


def INBOX(x0, y0, x1, y1):
    """Elements whose box centre lies in the region."""
    return lambda leaf: leaf.box and x0 <= (leaf.box[0] + leaf.box[2]) / 2 <= x1 and y0 <= (leaf.box[1] + leaf.box[3]) / 2 <= y1


class Group:
    def __init__(self, name, sel, parent, origin, anim, css):
        self.name, self.sel, self.parent, self.origin, self.anim, self.css = name, sel, parent, origin, anim, css
        self.render = None


class Scene:
    """A marked drawing, split into elements, and the animation groups defined on it."""

    def __init__(self, name):
        self.name = name
        text = open(os.path.join(MARKED, f'{name}.svg'), encoding='utf-8').read()
        root = ET.fromstring(text)
        self.defs = ''
        self.leaves = []
        self.grads = {}
        for el in root.iter():
            tag = el.tag.split('}')[-1]
            if tag in ('linearGradient', 'radialGradient'):
                stops = [st for st in el if st.tag.endswith('stop')]
                last = stops[-1].get('stop-opacity', '1') if stops else '1'
                self.grads[el.get('id')] = float(last) == 0
        self._walk(root, [], (), {}, geo.ID)
        self.groups = []
        self.keyframes = {}
        self.loop = 2.4
        self.extra_defs = ''
        self.extra_css = ''
        self.amp = 1.0            # the amplitude of every movement (made smaller when something leaves the tile)
        self.after = ''           # elements drawn over everything (glows, gleams)
        self.before = ''          # elements drawn under everything

    def _walk(self, el, chain, classes, data, m):
        for ch in el:
            tag = ch.tag.split('}')[-1]
            if tag == 'defs':
                self.defs += _xml(ch)
                continue
            a = dict(ch.attrib)
            cls = tuple(a.pop('class', '').split()) if 'class' in a else ()
            dat = dict(data)
            for k in [k for k in a if k.startswith('data-')]:
                dat[k[5:]] = a.pop(k)
            mm = geo.mul(m, geo.svg_transform(a.get('transform'))) if a.get('transform') else m
            if tag == 'g' and set(a) <= {'transform'}:
                self._walk(ch, chain + ([a['transform']] if a.get('transform') else []), classes + cls, dat, mm)
                continue
            leaf = Leaf()
            leaf.i = len(self.leaves)
            for k in list(ch.attrib):
                if k == 'class' or k.startswith('data-'):
                    del ch.attrib[k]
            leaf.xml = _xml(ch)
            leaf.chain = tuple(chain)
            leaf.classes = classes + cls
            leaf.data = dat
            pts = [geo.apply(mm, p) for p in geo.element_points(tag, ch.attrib)]
            leaf.hull = _hull(pts)
            leaf.box = geo.box_of(leaf.hull)
            fill = ch.get('fill', '')
            gm = re.match(r'url\(#([\w-]+)\)', fill)
            leaf.soft = bool(gm and self.grads.get(gm.group(1)))
            self.leaves.append(leaf)

    # ------------------------------------------------ queries

    def has(self, *names):
        return any(C(*names)(lf) for lf in self.leaves)

    def sel(self, sel):
        return [lf for lf in self.leaves if sel(lf)]

    def box(self, sel=ALL):
        return geo.union([lf.box for lf in self.leaves if sel(lf)])

    def instances(self, sel):
        """The distinct instances (data-n) among the selected elements, in paint order."""
        out = []
        for lf in self.leaves:
            if sel(lf):
                k = lf.data.get('n', '?')
                if k not in out:
                    out.append(k)
        return out

    # ------------------------------------------------ building

    def kf(self, name, body):
        self.keyframes[name] = body
        return name

    def group(self, name, sel, anim=None, origin='c', parent=None, css=''):
        """A group of the selected elements (among those of the parent group): moved by `anim` (a CSS animation)
        around `origin` ('c' centre of its box, 'b' bottom centre, 't', 'l', 'r', 'tl', 'bl'..., (x, y), or a
        function box -> (x, y))."""
        g = Group(name, sel, parent, origin, anim, css)
        self.groups.append(g)
        return g

    def each(self, prefix, sel, anim, origin='c', parent=None, stagger=0.0, css=''):
        """One group per instance of the selected part (each eye blinks around its own centre); stagger: the delay
        between one instance and the next (seconds, a fraction of the animation's duration)."""
        out = []
        for k, inst in enumerate(self.instances(sel)):
            a = anim
            if stagger and anim:
                a = _delay(anim, -k * stagger)
            out.append(self.group(f'{prefix}{k}', AND(sel, lambda lf, inst=inst: lf.data.get('n', '?') == inst), a,
                                  origin, parent, css))
        return out

    # ------------------------------------------------ writing

    def assign(self):
        """The group path of every element: at each level the first group whose selector takes it."""
        paths = []
        kids = {}
        for g in self.groups:
            kids.setdefault(g.parent, []).append(g)
        for lf in self.leaves:
            path, parent = [], None
            while True:
                hit = next((g for g in kids.get(parent, []) if g.sel(lf)), None)
                if hit is None:
                    break
                path.append(hit)
                parent = hit.name
            paths.append(path)
        return paths

    def origin_of(self, g, members):
        b = geo.union([lf.box for lf in members]) or (0, 0, 128, 128)
        o = g.origin
        if callable(o):
            return o(b)
        if isinstance(o, tuple):
            return o
        x0, y0, x1, y1 = b
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        return {'c': (cx, cy), 'b': (cx, y1), 't': (cx, y0), 'l': (x0, cy), 'r': (x1, cy), 'tl': (x0, y0),
                'tr': (x1, y0), 'bl': (x0, y1), 'br': (x1, y1)}[o]

    def write(self):
        paths = self.assign()
        members = {}
        for lf, p in zip(self.leaves, paths):
            for g in p:
                members.setdefault(g.name, []).append(lf)
        css = 'g{transform-box:view-box}'
        origins = {}
        for g in self.groups:
            if g.name not in members:
                continue
            ox, oy = self.origin_of(g, members[g.name])
            origins[g.name] = (ox, oy)
            rule = ''
            if g.anim:
                rule += f'transform-origin:{num(ox)}px {num(oy)}px;animation:{g.anim};'
            rule += g.css
            if rule:
                css += f'.{g.name}{{{rule.rstrip(";")}}}'
        self.origins = origins
        body = _emit(list(zip(self.leaves, paths)), 0, {g.name: g for g in self.groups}, members)
        css += self.extra_css
        used = set(re.findall(r'animation:\s*([\w-]+)', css))
        for k in sorted(used):
            kb = self.keyframes.get(k, KF.get(k))
            if kb is not None:
                css += f'@keyframes {k}{{{scale_kf(kb, self.amp)}}}'
        css += '@media (prefers-reduced-motion:reduce){*{animation:none!important}}'
        check_loop(self.name, self.loop, css)
        defs = self.defs
        if self.extra_defs:
            defs = defs.replace('</defs>', self.extra_defs + '</defs>') if defs else f'<defs>{self.extra_defs}</defs>'
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128">\n<style>{css}</style>\n'
                + defs + '\n' + self.before + body + self.after + '\n</svg>\n')


def _xml(el):
    s = ET.tostring(el, encoding='unicode', short_empty_elements=True)
    s = s.replace(f' xmlns="{NS}"', '').replace(' />', '/>')
    return s


def _emit(items, depth, groups, members):
    """Consecutive elements with the same group at this depth go in one <g class>; inside, recursively."""
    out = []
    i = 0
    while i < len(items):
        g = items[i][1][depth] if len(items[i][1]) > depth else None
        j = i
        while j < len(items) and (items[j][1][depth] if len(items[j][1]) > depth else None) is g:
            j += 1
        run = items[i:j]
        if g is None:
            out.append(_plain([lf for lf, _ in run]))
        else:
            inner = _emit(run, depth + 1, groups, members)
            if g.render:
                out.append(g.render(inner))
            else:
                out.append(f'<g class="{g.name}">{inner}</g>')
        i = j
    return ''.join(out)


def _plain(leaves):
    """Elements written in order, consecutive ones with the same transforms inside one set of <g transform>."""
    out = []
    i = 0
    while i < len(leaves):
        j = i
        while j < len(leaves) and leaves[j].chain == leaves[i].chain:
            j += 1
        s = ''.join(lf.xml for lf in leaves[i:j])
        for t in reversed(leaves[i].chain):
            s = f'<g transform="{t}">{s}</g>'
        out.append(s)
        i = j
    return ''.join(out)


def _delay(anim, d):
    """The animation shorthand with an extra delay (negative: started earlier)."""
    secs = re.findall(r'(-?[\d.]+)s\b', anim)
    if len(secs) >= 2:
        old = float(secs[1])
        return anim.replace(f'{secs[1]}s', f'{num(old + d)}s', 1)
    dur = secs[0]
    return anim.replace(f'{dur}s', f'{dur}s {num(d)}s', 1)


def check_loop(name, loop, css):
    if abs(CYCLE / loop - round(CYCLE / loop)) > 1e-6:
        sys.exit(f'{name}: the loop {loop}s does not divide {CYCLE}s')
    if abs(loop * FPS - round(loop * FPS)) > 1e-6:
        sys.exit(f'{name}: the loop {loop}s is not a whole number of frames at {FPS} fps')
    for decl in re.findall(r'animation:([^;}]+)', css):
        if decl.strip() == 'none!important':
            continue
        secs = re.findall(r'(-?[\d.]+)s\b', decl)
        dur = float(secs[0]) * (2 if 'alternate' in decl else 1)
        if abs(loop / dur - round(loop / dur)) > 1e-6:
            sys.exit(f'{name}: "{decl}" does not loop in {loop}s')


# ====================================================================== 3. staying inside the tile

def _kf_stops(body):
    """'0%,100%{transform:...}50%{...}' -> sorted [(t, css transform list)] (only the stops that set a transform)."""
    stops = []
    for sel, decl in re.findall(r'([^{}]+)\{([^{}]*)\}', body):
        m = re.search(r'transform:([^;]+)', decl)
        if not m:
            continue
        for p in sel.split(','):
            p = p.strip()
            t = 0.0 if p == 'from' else 1.0 if p == 'to' else float(p.rstrip('%')) / 100
            stops.append((t, geo.css_parse(m.group(1))))
    stops.sort(key=lambda s: s[0])
    if stops and stops[0][0] > 0:
        stops.insert(0, (0.0, []))
    if stops and stops[-1][0] < 1:
        stops.append((1.0, []))
    return stops


def _neutral(fns):
    """The CSS transform list that does nothing, with the same functions (to interpolate from 'none')."""
    return [(n, [1.0] * len(v) if n.startswith('scale') else [0.0] * len(v)) for n, v in fns]


def _at(stops, p):
    if not stops:
        return geo.ID
    for (t0, f0), (t1, f1) in zip(stops, stops[1:]):
        if t0 <= p <= t1:
            u = 0 if t1 == t0 else (p - t0) / (t1 - t0)
            return geo.css_lerp(f0 or _neutral(f1), f1 or _neutral(f0), u)
    return geo.css_matrix(stops[-1][1])


def envelope(scene, samples=96):
    """How far any element goes past the tile (or past where the still drawing already reaches) during the loop.
    Soft elements (glows and shadows that fade out) may go 3 units further."""
    paths = scene.assign()
    kfs = dict(KF)
    kfs.update(scene.keyframes)
    members = {}
    for lf, p in zip(scene.leaves, paths):
        for g in p:
            members.setdefault(g.name, []).append(lf)
    anim = {}
    for g in scene.groups:
        if not g.anim or g.name not in members:
            continue
        name = re.match(r'\s*([\w-]+)', g.anim).group(1)
        secs = [float(v) for v in re.findall(r'(-?[\d.]+)s\b', g.anim)]
        o = scene.origin_of(g, members[g.name])
        anim[g.name] = (_kf_stops(scale_kf(kfs.get(name, ''), scene.amp)), secs[0], secs[1] if len(secs) > 1 else 0,
                        'alternate' in g.anim, o)
    worst, who = 0.0, None
    for k in range(samples):
        t = scene.loop * k / samples
        mats = {}
        for gname, (stops, dur, delay, alt, o) in anim.items():
            q = (t - delay) / dur
            p = q - math.floor(q)
            if alt and int(math.floor(q)) % 2:
                p = 1 - p
            m = _at(stops, p)
            mats[gname] = geo.mul(geo.translate(*o), geo.mul(m, geo.translate(-o[0], -o[1])))
        for lf, p in zip(scene.leaves, paths):
            if not lf.box:
                continue
            m = geo.ID
            for g in p:
                if g.name in mats:
                    m = geo.mul(m, mats[g.name])
            if m == geo.ID:
                continue
            pts = [geo.apply(m, q) for q in lf.hull]
            b = geo.box_of(pts)
            lim = (min(0, lf.box[0]), min(0, lf.box[1]), max(128, lf.box[2]), max(128, lf.box[3]))
            over = max(lim[0] - b[0], lim[1] - b[1], b[2] - lim[2], b[3] - lim[3]) - (3 if lf.soft else 0)
            if over > worst:
                worst, who = over, lf.i
    return worst, who


def _op_stops(body):
    """'0%{opacity:0}50%{opacity:1}' -> sorted [(t, opacity)], with 1 at the ends a keyframe leaves out."""
    stops = []
    for sel, decl in re.findall(r'([^{}]+)\{([^{}]*)\}', body):
        m = re.search(r'opacity:([\d.]+)', decl)
        if not m:
            continue
        for p in sel.split(','):
            p = p.strip()
            t = 0.0 if p == 'from' else 1.0 if p == 'to' else float(p.rstrip('%')) / 100
            stops.append((t, float(m.group(1))))
    stops.sort()
    if stops and stops[0][0] > 0:
        stops.insert(0, (0.0, 1.0))
    if stops and stops[-1][0] < 1:
        stops.append((1.0, 1.0))
    return stops


def _op_at(stops, p):
    for (t0, a), (t1, b) in zip(stops, stops[1:]):
        if t0 <= p <= t1:
            return a if t1 == t0 else a + (b - a) * (p - t0) / (t1 - t0)
    return 1.0


def _timeline(scene):
    """What is needed to work out the state of every element at any time: the elements' group paths and, for each
    animated group, its transform stops, opacity stops, duration, delay, alternate and origin."""
    paths = scene.assign()
    kfs = dict(KF)
    kfs.update(scene.keyframes)
    members = {}
    for lf, p in zip(scene.leaves, paths):
        for g in p:
            members.setdefault(g.name, []).append(lf)
    anim = {}
    for g in scene.groups:
        if not g.anim or g.name not in members:
            continue
        name = re.match(r'\s*([\w-]+)', g.anim).group(1)
        secs = [float(v) for v in re.findall(r'(-?[\d.]+)s\b', g.anim)]
        body = scale_kf(kfs.get(name, ''), scene.amp)
        anim[g.name] = (_kf_stops(body), _op_stops(body), secs[0], secs[1] if len(secs) > 1 else 0,
                        'alternate' in g.anim, scene.origin_of(g, members[g.name]))
    return paths, anim


def _state(scene, tl, t):
    """[(leaf, matrix, opacity, group names)] of the elements that some animation changes at time t."""
    paths, anim = tl
    mats, ops = {}, {}
    for gname, (stops, opst, dur, delay, alt, o) in anim.items():
        q = (t - delay) / dur
        p = q - math.floor(q)
        if alt and int(math.floor(q)) % 2:
            p = 1 - p
        mats[gname] = geo.mul(geo.translate(*o), geo.mul(_at(stops, p), geo.translate(-o[0], -o[1])))
        ops[gname] = _op_at(opst, p)
    out = []
    for lf, p in zip(scene.leaves, paths):
        if not lf.box:
            continue
        m, op = geo.ID, 1.0
        for g in p:
            if g.name in mats:
                m = geo.mul(m, mats[g.name])
                op *= ops[g.name]
        if m != geo.ID or op < 1:
            out.append((lf, m, op, [g.name for g in p if g.name in mats]))
    return out


def _off(lf, m, op):
    """How far an element is from the still: (how much it is faded, how much it is shrunk, how far it moved)."""
    area = abs(m[0] * m[3] - m[1] * m[2])
    cx, cy = (lf.box[0] + lf.box[2]) / 2, (lf.box[1] + lf.box[3]) / 2
    x, y = geo.apply(m, (cx, cy))
    return 1 - op, max(0.0, 1 - area), math.hypot(x - cx, y - cy)


def first_frame(scene, t=0.0, tl=None):
    """The parts that the first frame (the one thumbnails and paused players show) does not draw as the still does:
    faded (under 60 %), shrunk (under 85 % of their area) or moved more than 4 units. Returns [(leaf, why)]."""
    bad = []
    for lf, m, op, gs in _state(scene, tl or _timeline(scene), t):
        fade, shrink, moved = _off(lf, m, op)
        who = '/'.join(gs)
        if fade > .4:
            bad.append((lf.i, f'opacity {op:.2f} {who}'))
        elif shrink > .15:
            bad.append((lf.i, f'area {1 - shrink:.2f} {who}'))
        elif moved > 4:
            bad.append((lf.i, f'moved {moved:.1f} {who}'))
    return bad


def start_like_still(scene):
    """Start the loop where the drawing is closest to the still: every animation is moved by the same time (the
    choreography stays in step), to the frame where the fewest parts are faded, shrunk or moved."""
    tl = _timeline(scene)
    if not tl[1]:
        return 0.0
    n = int(round(scene.loop * FPS))
    best = None
    for k in range(n):
        t = scene.loop * k / n
        cost = 0.0
        for lf, m, op, gs in _state(scene, tl, t):
            fade, shrink, moved = _off(lf, m, op)
            w = (lf.box[2] - lf.box[0]) * (lf.box[3] - lf.box[1])
            w = math.sqrt(max(w, 1.0))
            cost += w * (4 * fade + 3 * shrink + .25 * max(0.0, moved - 1.5))
        if best is None or cost < best[0] - 1e-6:
            best = (cost, t)
    t = best[1]
    if t > 0:
        for g in scene.groups:
            if g.anim:
                g.anim = _delay(g.anim, -t)
    return t


# ====================================================================== 4. the motion vocabulary

KF = {
    # the approved movements of the 1.x set (tools/animate.py), unchanged
    'laughshake': '0%,100%{transform:rotate(0)}12%{transform:rotate(-4deg) translateY(-2px)}25%{transform:rotate(0) translateY(1px)}'
                  '37%{transform:rotate(4deg) translateY(-2px)}50%{transform:rotate(0)}62%{transform:rotate(-3deg) translateY(-1px)}'
                  '75%{transform:rotate(0)}87%{transform:rotate(3deg) translateY(-1px)}',
    'laugh': '0%,100%{transform:scale(1,1)}50%{transform:scale(1.04,.86)}',
    'squint': '0%,100%{transform:translateY(0)}50%{transform:translateY(1.5px)}',
    'beat': '0%,40%,100%{transform:scale(1)}10%{transform:scale(1.08)}20%{transform:scale(.98)}30%{transform:scale(1.05)}',
    'blink': '0%,44%,52%,100%{transform:scale(1,1)}48%{transform:scale(1,.1)}',
    'tilt': '0%,100%{transform:rotate(0)}25%{transform:rotate(-4deg)}75%{transform:rotate(4deg)}',
    'bob': '0%,100%{transform:translateY(0)}50%{transform:translateY(-1.5px)}',
    'tremble': '0%,100%{transform:translateX(-1px)}50%{transform:translateX(1px)}',
    'pop': '0%,100%{transform:scale(1)}50%{transform:scale(1.1)}',
    'glow': '0%,100%{opacity:.7}50%{opacity:1}',
    'lift': '0%,100%{transform:translateY(0)}50%{transform:translateY(-2.5px)}',
    'jitter': '0%,100%{transform:translateX(-.6px)}50%{transform:translateX(.6px)}',
    'flickA': '0%,100%{transform:scale(1,1) skewX(0)}50%{transform:scale(.97,1.03) skewX(-2deg)}',
    'flickB': '0%,100%{transform:scale(1,1) skewX(0)}50%{transform:scale(1.04,.95) skewX(3deg)}',
    'flickC': '0%,100%{transform:scale(1,1) skewX(0)}50%{transform:scale(.92,1.08) skewX(-4deg)}',
    'sob': '0%,100%{transform:scale(1,1)}50%{transform:scale(1.05,1.12)}',
    'stream': '0%,100%{transform:scale(1,1)}50%{transform:scale(1.07,1.03)}',
    'smile': '0%,100%{transform:scale(1,1)}50%{transform:scale(1.04,1.06)}',
    'rays': '0%,100%{transform:scale(.8);opacity:.45}50%{transform:scale(1.15);opacity:1}',
    'press': '0%,100%{transform:scale(1,1) translateY(0)}50%{transform:scale(.97,1.01) translateY(-1.5px)}',
    'twinkle': '0%,80%,100%{transform:scale(1);opacity:1}90%{transform:scale(.4);opacity:.4}',
    'sparkle': '0%,100%{transform:scale(1) rotate(0)}50%{transform:scale(.72) rotate(20deg)}',
    # new for 2.0
    'breathe': '0%,100%{transform:scale(1,1)}50%{transform:scale(1.015,1.03)}',
    'sway': '0%,100%{transform:rotate(-2.5deg)}50%{transform:rotate(2.5deg)}',
    'wobble': '0%,100%{transform:rotate(0)}25%{transform:rotate(-3deg)}75%{transform:rotate(3deg)}',
    'jelly': '0%,100%{transform:scale(1,1)}25%{transform:scale(1.04,.96)}50%{transform:scale(.98,1.02)}75%{transform:scale(1.01,.99)}',
    'hop': '0%,60%,100%{transform:translateY(0) scale(1,1)}10%{transform:translateY(0) scale(1.03,.96)}'
           '30%{transform:translateY(-4px) scale(.99,1.02)}50%{transform:translateY(0) scale(1.02,.98)}',
    'float': '0%,100%{transform:translateY(1px)}50%{transform:translateY(-2px)}',
    'drift': '0%,100%{transform:translateX(-1.5px)}50%{transform:translateX(1.5px)}',
    'nod': '0%,100%{transform:rotate(0)}30%{transform:rotate(3deg) translateY(.5px)}60%{transform:rotate(-1deg)}',
    'shake': '0%,100%{transform:rotate(0)}20%{transform:rotate(-4deg)}40%{transform:rotate(4deg)}60%{transform:rotate(-3deg)}80%{transform:rotate(2deg)}',
    'headshake': '0%,100%{transform:translateX(0) rotate(0)}20%{transform:translateX(-1.5px) rotate(-3deg)}'
                 '40%{transform:translateX(1.5px) rotate(3deg)}60%{transform:translateX(-1px) rotate(-2deg)}80%{transform:translateX(1px) rotate(2deg)}',
    'glance': '0%,20%,90%,100%{transform:translateX(0)}30%,50%{transform:translateX(-1.8px)}60%,80%{transform:translateX(1.8px)}',
    'browlift': '0%,40%,100%{transform:translateY(0)}55%,80%{transform:translateY(-2px)}',
    'browdown': '0%,100%{transform:translateY(0)}50%{transform:translateY(1.2px)}',
    'wave': '0%{transform:rotate(-6deg)}100%{transform:rotate(10deg)}',
    'pump': '0%,70%,100%{transform:translateY(0) rotate(0)}35%{transform:translateY(-5px) rotate(-5deg)}',
    'hope': '0%,100%{transform:rotate(-4deg)}50%{transform:rotate(4deg)}',
    'spin': 'from{transform:rotate(0)}to{transform:rotate(360deg)}',
    'pulse': '0%,100%{transform:scale(1)}50%{transform:scale(1.05)}',
    'stamp': '0%,30%,100%{transform:scale(1) rotate(0)}10%{transform:scale(.88) rotate(-4deg)}20%{transform:scale(1) rotate(1deg)}',
    'ring': '0%,60%,100%{transform:rotate(0)}10%{transform:rotate(5deg)}20%{transform:rotate(-5deg)}'
            '30%{transform:rotate(4deg)}40%{transform:rotate(-3deg)}50%{transform:rotate(1deg)}',
    'clap': '0%,60%,100%{transform:rotate(0)}10%{transform:rotate(-12deg)}20%{transform:rotate(12deg)}'
            '30%{transform:rotate(-8deg)}40%{transform:rotate(5deg)}50%{transform:rotate(-2deg)}',
    'alarm': '0%,45%,100%{transform:rotate(0)}5%,15%,25%,35%{transform:rotate(-4deg)}10%,20%,30%,40%{transform:rotate(4deg)}',
    'drive': '0%,100%{transform:translateY(0)}25%{transform:translateY(-1px)}50%{transform:translateY(0)}75%{transform:translateY(-.6px)}',
    'steam': '0%{transform:translateY(4px) scale(.94,.9);opacity:0}15%{opacity:1}85%{opacity:1}100%{transform:translateY(-2px) scale(1,1.04);opacity:0}',
    'rain': '0%{transform:translateY(-3px);opacity:0}10%{opacity:1}90%{opacity:1}100%{transform:translateY(4px);opacity:0}',
    'tick': '0%,45%,50%,95%,100%{transform:rotate(0)}47%{transform:rotate(1.5deg)}97%{transform:rotate(-1.5deg)}',
    'swing': '0%,100%{transform:rotate(-5deg)}50%{transform:rotate(5deg)}',
    'flutter': '0%,100%{transform:scale(1,1)}50%{transform:scale(1,.82)}',
    'flap': '0%{transform:scaleX(1)}100%{transform:scaleX(.35)}',
    'gleam': '0%,55%{transform:translateX(0)}100%{transform:translateX(250px)}',
    'wag': '0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}',
    'leaf': '0%,100%{transform:rotate(0)}30%{transform:rotate(-5deg)}65%{transform:rotate(3deg)}',
    'bloom': '0%,100%{transform:scale(1) rotate(0)}50%{transform:scale(1.04) rotate(3deg)}',
    'buzz': '0%,100%{transform:scale(1,1)}50%{transform:scale(.8,.9)}',
    'glowp': '0%,100%{transform:scale(.94);opacity:.7}50%{transform:scale(1.06);opacity:1}',
    'zfloat': '0%,100%{transform:translate(0,0) scale(1);opacity:1}50%{transform:translate(1.5px,-3px) scale(1.1);opacity:.75}',
}


def scale_kf(body, k):
    """A movement with its amplitude scaled by k: translations, angles under 90° (whole turns stay whole) and the
    distance of scales from 1; opacities and timings unchanged."""
    if k == 1:
        return body

    def f(m):
        fn, args = m.group(1), m.group(2)

        def g(v):
            x, u = float(v.group(1)), v.group(2) or ''
            if fn.startswith('scale'):
                return num(1 + (x - 1) * k) + u
            if fn.startswith('rotate') and abs(x) >= 90:
                return v.group(0)
            return num(x * k) + u
        return fn + '(' + re.sub(r'(-?[\d.]+)(px|deg)?', g, args) + ')'
    return re.sub(r'(translate[XY]?|rotate|scale[XY]?|skew[XY]?)\(([^)]*)\)', f, body)


# ====================================================================== 5. motions

def A(kf, dur, timing='ease-in-out', delay=0.0, alt=False):
    return f'{kf} {num(dur)}s {timing}' + (f' {num(delay)}s' if delay else '') + ' infinite' + (' alternate' if alt else '')


FACE_FLY = ('tear', 'sweat', 'sparkle', 'zzz', 'lines', 'puff')          # things that fly off a face: not moved with it


def face(scene, head, mouth=None, brows=None, eyes='blink', loop=2.4, amp=1.0):
    """A face: the head moves (head: a CSS animation), the eyes blink (open eyes, each around its centre), the mouth
    and the brows do the mood's movement; what flies off the face (tears, sweat, sparkles...) is left out of the head.
    """
    scene.loop = loop
    if head:
        scene.group('head', NOT(C(*FACE_FLY)), head, origin='b')
    par = 'head' if head else None
    if eyes == 'blink':
        scene.each('e', C('eye'), A('blink', loop, 'linear'), 'c', par)
    elif eyes:
        scene.group('eyes', C('eye', 'eyec'), eyes, 'c', par)
    if mouth:
        scene.group('mouth', C('mouth', 'teeth', 'tongue'), mouth, 'c', par)
    if brows:
        scene.group('brows', C('brow'), brows, 'c', par)


def twinkles(scene, part='sparkle', loop=None, parent=None):
    scene.each('s', C(part), A('twinkle', 1.2), 'c', parent, stagger=.4)


def whole(scene, kf, dur, origin='b', timing='ease-in-out', alt=False, name='all', sel=ALL, parent=None):
    scene.group(name, sel, A(kf, dur, timing, alt=alt), origin, parent)


def eyes_blink(scene, parent, loop):
    if scene.has('eye'):
        scene.each('e', C('eye'), A('blink', loop, 'linear'), 'c', parent)


# ---------------------------------------------------------------- the waving cloth

def cloth_wave(scene, loop=2.4, amp=2.2, strips=8.0):
    """The cloth of a flag waves: a ripple runs along it from the hoist to the fly. The cloth is cut in vertical strips
    `strips` units wide (aligned on the 128 grid, so at 128, 160 and 256 px their edges fall on whole pixels); each
    strip is moved up and down and sheared so that its two edges follow the ripple: the strips stay joined (a
    piecewise-linear wave), and the ripple grows from nothing at the hoist (the pole holds it)."""
    cl = scene.sel(C('cloth'))
    if not cl:
        return False
    scene.loop = loop
    d = cl[0].data
    x0, W = float(d.get('x0', 10)), float(d.get('W', 108))
    lam = abs(W) / 1.25                                  # the ripple's wavelength
    b = scene.box(C('cloth'))
    xa = math.floor(b[0] / strips) * strips
    xb = math.ceil(b[2] / strips) * strips
    edges = [xa + strips * i for i in range(int(round((xb - xa) / strips)) + 1)]
    steps = 8

    def disp(x, ph):
        u = max(0.0, min(1.0, (x - x0) / W)) if W > 0 else max(0.0, min(1.0, (x0 - x) / -W))
        return amp * u ** .8 * math.sin(2 * math.pi * ((x - x0) / lam * (1 if W > 0 else -1) - ph))

    g = scene.group('cloth', C('cloth'))
    cid = f'cl_{scene.name.replace("-", "_")}'
    clips, uses, css = '', '', ''
    for k, (ea, eb) in enumerate(zip(edges, edges[1:])):
        frames = []
        for s in range(steps + 1):
            ph = s / steps
            ya, yb = disp(ea, ph), disp(eb, ph)
            ang = math.degrees(math.atan2(yb - ya, eb - ea))
            frames.append(f'{num(100 * s / steps)}%{{transform:translateY({num(ya)}px) skewY({num(ang)}deg)}}')
        scene.kf(f'w{k}', ''.join(frames))
        clips += (f'<clipPath id="{cid}{k}"><rect x="{num(ea)}" y="-40" width="{num(eb - ea)}" height="208" '
                  f'shape-rendering="crispEdges"/></clipPath>')
        uses += f'<g class="w{k}"><g clip-path="url(#{cid}{k})"><use href="#{cid}"/></g></g>'
        css += f'.w{k}{{transform-origin:{num(ea)}px 64px;animation:w{k} {num(loop)}s linear infinite}}'
    scene.extra_defs += clips
    scene.extra_css += css

    def render(inner):
        return f'<defs><g id="{cid}">{inner}</g></defs>{uses}'
    g.render = render
    return True


# ---------------------------------------------------------------- a gleam across a still thing

def gleam(scene, loop=2.4, op=.35, sel=ALL, name='all', parent=None):
    """A soft band of light sweeps across the drawing, or across the part `sel` (clipped to its silhouette): for
    things that do not move, glasses, glass."""
    gid = f'gl_{scene.name.replace("-", "_")}_{name}'
    g = scene.group(name, sel, parent=parent)
    scene.extra_defs += (f'<linearGradient id="{gid}b" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
                         f'<stop offset=".5" stop-color="#fff" stop-opacity="{num(op)}"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>'
                         f'</linearGradient><filter id="{gid}f"><feColorMatrix values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 1 0"/></filter>')
    if '.gleam{' not in scene.extra_css:
        scene.extra_css += f'.gleam{{animation:gleam {num(loop)}s ease-in-out infinite}}'

    def render(inner):
        return (f'<g id="{gid}">{inner}</g><mask id="{gid}m"><use href="#{gid}" filter="url(#{gid}f)"/></mask>'
                f'<g mask="url(#{gid}m)"><rect class="gleam" x="-90" y="-30" width="34" height="190" fill="url(#{gid}b)" '
                f'transform="rotate(20 -73 64)"/></g>')
    g.render = render


# ====================================================================== 6. category motions

def _dir(name):
    n = ' ' + name.lower() + ' '
    for word, v in ((' up-right', (1, -1)), (' up-left', (-1, -1)), (' down-right', (1, 1)), (' down-left', (-1, 1)),
                    (' right ', (1, 0)), (' left ', (-1, 0)), (' up ', (0, -1)), (' down ', (0, 1)),
                    ('rightwards', (1, 0)), ('leftwards', (-1, 0)), ('upwards', (0, -1)), ('downwards', (0, 1)),
                    ('backhand index pointing right', (1, 0)), ('pointing up', (0, -1))):
        if word in n:
            return v
    return None


def jab(scene, v, dist=3.0, dur=1.2, name='all', sel=ALL):
    jx, jy = v[0] * dist, v[1] * dist
    scene.group(name, sel, A('jab', dur), 'c')
    scene.keyframes['jab'] = f'0%,60%,100%{{transform:translate(0,0)}}25%{{transform:translate({num(jx)}px,{num(jy)}px)}}'


FACE_MOODS = {
    # subgroup: (head, mouth, brows, loop)
    'face-smiling': (A('bob', .6), A('smile', 1.2), None, 2.4),
    'face-affection': (A('tilt', 2.4), A('smile', 1.2), None, 2.4),
    'face-tongue': (A('tilt', 2.4), A('smile', .6), None, 2.4),
    'face-hand': (A('wobble', 1.2), None, None, 2.4),
    'face-neutral-skeptical': (A('sway', 4.8), None, None, 4.8),
    'face-sleepy': (A('breathe', 2.4), None, None, 4.8),
    'face-unwell': (A('wobble', 2.4), None, None, 2.4),
    'face-hat': (A('nod', 1.2), A('smile', 1.2), None, 2.4),
    'face-glasses': (A('nod', 1.2), A('smile', 1.2), None, 2.4),
    'face-concerned': (A('jitter', .4), None, A('browlift', 2.4), 2.4),
    'face-negative': (A('tremble', .2), None, A('browdown', .4), 2.4),
    'face-costume': (A('float', 2.4), None, None, 2.4),
    'cat-face': (A('bob', .6), A('smile', 1.2), None, 2.4),
    'monkey-face': (A('bob', .6), None, None, 2.4),
}

HAND_PIVOT = {      # where the wrist is, for the hands that do not come up from the bottom
    '1f449': 'l', '1f448': 'r', '1faf1': 'l', '1faf2': 'r', '1f447': 't', '1faf3': 't', '1f91c': 'l', '1f91b': 'r',
}


def at_of(scene, sel, default='c'):
    """The point a part grows from, when its helper wrote it (data-x, data-y), else `default`."""
    lf = next((lf for lf in scene.leaves if sel(lf) and 'x' in lf.data), None)
    if lf:
        return float(lf.data['x']), float(lf.data['y'])
    lf = next((lf for lf in scene.leaves if sel(lf) and 'cx' in lf.data), None)
    return (float(lf.data['cx']), float(lf.data['cy'])) if lf else default


def each_at(scene, prefix, part, anim, parent=None, stagger=0.0, default='c'):
    """One group per instance of a part, each moving around its own growing point (a leaf from its base)."""
    for k, inst in enumerate(scene.instances(C(part))):
        sel = AND(C(part), lambda lf, inst=inst: lf.data.get('n', '?') == inst)
        a = _delay(anim, -k * stagger) if stagger else anim
        scene.group(f'{prefix}{k}', sel, a, at_of(scene, sel, default), parent)


def root_of(scene):
    """An origin function: the point of a group's box nearest the middle of the whole drawing (where a wing joins)."""
    bx = scene.box() or (0, 0, 128, 128)
    cx, cy = (bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2
    return lambda b: (min(max(cx, b[0]), b[2]), min(max(cy, b[1]), b[3]))


def living_parts(scene, parent):
    """The parts of plants and animals that move on their own: tails wag, insect wings buzz, leaves flutter, petals
    breathe."""
    if scene.has('tail'):
        each_at(scene, 'tl', 'tail', A('wag', .6), parent)
    if scene.has('wing'):
        for k, inst in enumerate(scene.instances(C('wing'))):
            scene.group(f'wg{k}', AND(C('wing'), lambda lf, inst=inst: lf.data.get('n') == inst), A('buzz', .4), root_of(scene),
                        parent)
    if scene.has('leaf'):
        each_at(scene, 'lf', 'leaf', A('leaf', 2.4), parent, stagger=.6)
    if scene.has('petals'):
        each_at(scene, 'pt', 'petals', A('bloom', 2.4), parent, stagger=.4)


def hand_move(scene, kf, dur, piv='b', alt=False, timing='ease-in-out'):
    """A hand's movement. A hand that comes out of a sleeve cuff cut by the tile's edge turns around the cuff's opening
    and the cuff stays (moving it would pull it off the edge); the others move whole around their wrist (piv)."""
    if not scene.has('cuff'):
        return whole(scene, kf, dur, piv, timing, alt)
    cb, hb = scene.box(C('cuff')), scene.box(NOT(C('cuff')))
    ccx, ccy = (cb[0] + cb[2]) / 2, (cb[1] + cb[3]) / 2
    hcx, hcy = (hb[0] + hb[2]) / 2, (hb[1] + hb[3]) / 2
    dx, dy = hcx - ccx, hcy - ccy
    if abs(dy) >= abs(dx):
        o = (ccx, cb[1]) if dy < 0 else (ccx, cb[3])
    else:
        o = (cb[2], ccy) if dx > 0 else (cb[0], ccy)
    body = scene.keyframes.get(kf, KF.get(kf, ''))
    rot = re.sub(r'translate[XY]?\([^)]*\)\s*', '', body)          # a turn only: the wrist stays in the cuff
    scene.keyframes[kf + 'r'] = rot
    scene.group('hand', NOT(C('cuff')), A(kf + 'r', dur, timing, alt=alt), o)


def category(scene, meta):
    """The motion of an emoji without its own choreography: by its subgroup, refined by its name."""
    emoji, name, group_, sub, set_ = meta
    lname = name.lower()
    base = base_of(scene.name)
    k = 1.0

    def W(kf, dur, origin='b', alt=False, timing='ease-in-out'):
        whole(scene, kf, dur, origin, timing, alt)

    if set_ == 'flags':
        if cloth_wave(scene, amp=2.2):
            return
        return gleam(scene)
    if sub in FACE_MOODS:
        head, mouth, brows, loop = FACE_MOODS[sub]
        face(scene, head, mouth, brows, loop=loop)
        if scene.has('sparkle', 'heart'):
            scene.each('s', AND(C('sparkle', 'heart'), NOT(C('eye'))), A('beat', 1.2), 'c', None if not head else None)
        if scene.has('tear', 'sweat'):
            scene.each('t', C('tear', 'sweat'), A('rain', 1.2, 'ease-in'), 'c', stagger=.3)
        if scene.has('zzz'):
            scene.each('z', C('zzz'), A('zfloat', 2.4), 'c', stagger=.8)
        return
    if sub == 'heart' or 'heart' in lname:
        scene.loop = 1.2
        W('beat', 1.2, 'c', timing='ease-out')
        return
    if sub == 'emotion':
        scene.loop = 1.2
        if scene.has('sparkle'):
            return twinkles(scene)
        return W('pulse', 1.2, 'c')
    if set_ == 'hands':
        piv = HAND_PIVOT.get(base, 'b')
        scene.loop = 1.2
        if sub == 'hand-single-finger' and _dir(name):
            # out of its cuff (the cuff, cut by the tile's edge, stays)
            return jab(scene, _dir(name), 2.5, sel=NOT(C('cuff')) if scene.has('cuff') else ALL)
        if sub == 'hand-fingers-open':
            return hand_move(scene, 'wave', .6, piv, alt=True)
        if sub == 'hand-fingers-closed':
            return hand_move(scene, 'pump', .6, piv)
        if sub == 'hands':
            return W('press', 1.2, 'b')
        if sub == 'body-parts':
            eyes_blink(scene, None, 2.4)
            scene.loop = 2.4
            return W('breathe', 2.4, 'b')
        return hand_move(scene, 'hope', .6, piv)
    if set_ == 'people':
        return people(scene, meta)
    if group_ == 'Animals & Nature':
        scene.loop = 2.4
        living_parts(scene, 'all')
        if sub.startswith('plant'):
            return W('sway', 2.4, 'b')
        if sub == 'animal-bug':
            if 'butterfly' in lname or 'bee' in lname or 'fly' in lname or scene.has('wing'):
                return W('float', 1.2, 'c')
            return W('jitter', .4, 'b')
        if sub == 'animal-marine':
            return W('drift', 2.4, 'c')
        if sub == 'animal-bird':
            eyes_blink(scene, 'all', 2.4)
            return W('hop', 1.2, 'b')
        eyes_blink(scene, 'all', 2.4)
        return W('breathe', 1.2, 'b')
    if set_ == 'food':
        scene.loop = 2.4
        if scene.has('steam'):
            scene.each('st', C('steam'), A('steam', 1.2, 'ease-out'), 'b', stagger=.4)
            return
        if scene.has('sparkle'):
            twinkles(scene)
        living_parts(scene, 'all')
        if sub in ('food-sweet',):
            return W('jelly', 1.2, 'b')
        if sub == 'sport' and 'ball' in lname:
            return W('hop', 1.2, 'b')
        if sub == 'award-medal' and 'medal' in lname:
            return W('swing', 2.4, 't')
        if sub == 'event':
            return W('pulse', 1.2, 'c')
        return W('wobble', 2.4, 'b')
    if set_ == 'travel':
        scene.loop = 2.4
        if scene.has('spokes') or (sub == 'transport-ground' and scene.has('wheel')):
            for i, inst in enumerate(scene.instances(C('spokes'))):
                pass
            scene.group('body', NOT(C('wheel')), A('drive', .6), 'b')
            scene.each('sp', C('spokes'), A('spin', 1.2, 'linear'), 'c', 'body' if False else None)
            return
        if scene.has('drop') and 'cloud' in lname:
            scene.group('cloud', C('cloud'), A('bob', 1.2), 'c')
            scene.each('r', C('drop'), A('rain', .6, 'ease-in'), 'c', stagger=.15)
            return
        if scene.has('rays'):
            scene.group('rays', C('rays'), A('pulse', 2.4), 'c')
            if scene.has('cloud'):
                scene.group('cloud', C('cloud'), A('drift', 2.4), 'c')
            return
        if scene.has('cloud'):
            return scene.group('cloud', C('cloud'), A('drift', 2.4), 'c')
        if scene.has('beam'):
            # a rotating light: the beams sweep in turn, the glow pulses
            scene.group('gl', C('glow'), A('glowp', .6), 'c')
            for k, (sel, _) in enumerate(lr(scene, 'beam')):
                scene.group(f'bm{k}', sel, A('beamsweep', 1.2, 'ease-in-out', -.6 * k), at_of(scene, sel))
            scene.kf('beamsweep', '0%,100%{transform:scale(1,1);opacity:1}50%{transform:scale(.94,.84);opacity:.55}')
            return
        if scene.has('minhand'):
            # the minute hand goes once round the dial in the loop (the hour hand stays: a 30° step would jump back)
            scene.loop = 4.8
            return scene.group('min', C('minhand'), A('spin', 4.8, 'linear'), at_of(scene, C('minhand')))
        if scene.has('steam'):
            scene.each('st', C('steam'), A('steam', 1.2, 'ease-out'), 'b', stagger=.4)
            if sub == 'transport-ground':
                scene.group('body', NOT(C('steam')), A('drive', .6), 'b')
            return
        if sub == 'transport-ground':
            return W('drive', .6, 'b')
        if sub == 'transport-water':
            return W('sway', 2.4, 'b')
        if sub == 'transport-air':
            return W('float', 2.4, 'c')
        if sub == 'time':
            return W('tick', 2.4, 'c')
        if sub == 'sky & weather':
            if 'star' in lname:
                return W('pulse', 1.2, 'c')
            return W('drift', 2.4, 'c')
        return gleam(scene)
    if set_ == 'objects':
        scene.loop = 2.4
        if 'bell' in lname:
            return W('ring', 1.2, 't')
        if 'clock' in lname or 'watch' in lname or 'timer' in lname:
            return W('tick', 2.4, 'c')
        if sub in ('music', 'musical-instrument'):
            return W('wobble', 1.2, 'b')
        if sub == 'phone':
            return W('jitter', .4, 'c')
        if scene.has('flame'):
            if scene.has('glow'):
                scene.each('gl', C('glow'), A('glowp', 1.2), 'c')          # first: a glow is also part of its flame
            each_at(scene, 'fl', 'flame', A('flickA', .6), None, stagger=.2, default='b')
            return
        if scene.has('glow'):
            scene.group('gl', C('glow'), A('glowp', 1.2), 'c')
            return scene.group('body', NOT(C('glow')), A('swing', 2.4), 't') if 'lantern' in lname else None
        if sub == 'light & video' and any(w in lname for w in ('bulb', 'candle', 'lamp', 'flashlight', 'lantern')):
            return W('pulse', 1.2, 'c')
        if sub == 'clothing':
            return W('swing', 2.4, 't')
        if sub == 'tool':
            return W('wobble', 1.2, 'b')
        return gleam(scene)
    if set_ == 'symbols':
        scene.loop = 2.4
        glyph = NOT(C('button')) if scene.has('button') else ALL
        if sub == 'arrow' and _dir(name):
            return jab(scene, _dir(name), 3, 1.2, sel=glyph)
        if 'arrows' in lname and ('clockwise' in lname or 'anticlockwise' in lname or 'counterclockwise' in lname):
            return whole(scene, 'wobble', 1.2, 'c', sel=glyph)
        if sub in ('keycap', 'alphanum'):
            return W('press', 1.2, 'b')
        if sub in ('warning', 'transport-sign', 'geometric', 'av-symbol', 'math', 'punctuation', 'gender'):
            return whole(scene, 'pulse', 1.2, 'c', sel=glyph)
        return gleam(scene)
    return W('pulse', 1.2, 'c')


PEOPLE_MOVE = {
    # subgroup: (whole figure, head)
    'person': (None, A('tilt', 2.4)),
    'person-gesture': (None, A('nod', 1.2)),
    'person-role': (None, A('nod', 2.4)),
    'person-fantasy': (A('float', 2.4), None),
    'person-activity': (A('hop', 1.2), None),
    'person-sport': (A('hop', 1.2), None),
    'person-resting': (A('breathe', 2.4), None),
    'family': (None, A('nod', 1.2)),
    'person-symbol': (A('breathe', 2.4), None),
}


def people(scene, meta):
    emoji, name, group_, sub, set_ = meta
    lname = name.lower()
    scene.loop = 2.4
    fig, head = PEOPLE_MOVE.get(sub, (A('breathe', 2.4), None))
    if 'shaking head' in lname or 'gesturing no' in lname:
        head = A('headshake', 1.2)
    if 'dancing' in lname or 'dancer' in lname:
        fig, head = A('sway', 1.2), None
    if 'walking' in lname or 'running' in lname or 'kneeling' in lname:
        fig = A('hop', .6) if 'running' in lname else A('bob', .6)
    if fig:
        scene.group('fig', ALL, fig, 'b')
    if scene.has('wheel', 'spokes'):
        scene.each('sp', C('spokes'), A('spin', 1.2, 'linear'), 'c', 'fig' if fig else None)
    if head and scene.has('head'):
        if sub == 'family':
            scene.each('h', C('head'), head, 'b', 'fig' if fig else None, stagger=.3)
        else:
            scene.group('head', C('head'), head, 'b', 'fig' if fig else None)
    hp = 'head' if head and scene.has('head') and sub != 'family' else ('fig' if fig else None)
    if scene.has('eye'):
        scene.each('e', C('eye'), A('blink', 2.4, 'linear'), 'c', hp)
    if scene.has('front') and not fig:
        scene.group('front', C('front'), A('bob', 1.2), 'c')


# ====================================================================== 7. the choreographies (RICH)

RICH = {}


def rich(*names):
    def reg(fn):
        for n in names:
            if n in RICH:
                sys.exit(f'{n} has two choreographies: {RICH[n].__name__} and {fn.__name__}')
            RICH[n] = fn
        return fn
    return reg


@rich('1f602')
def joy(s):  # 😂 the head shakes with the laugh, the mouth opens and closes, the tears keep flying out of the eyes
    s.loop = 1.2
    s.group('head', NOT(C('tear')), A('laughshake', 1.2), 'b')
    s.group('eyes', C('eyec'), A('squint', .6), 'c', 'head')
    s.group('mouth', C('mouth'), A('laugh', .6), 'c', 'head')
    for k, (inst, side) in enumerate(zip(s.instances(C('tear')), (1, -1))):
        # started at 55 %: the first frame (a thumbnail, a paused GIF) shows the tears where they are drawn
        s.group(f't{k}', AND(C('tear'), lambda lf, i=inst: lf.data.get('n') == i), A(f'tf{k}', 1.2, 'ease-out', -.66), 'c')
        s.kf(f'tf{k}', tear_kf(22 * side, -12, 0))


def tear_kf(dx, dy, on=.4):
    """A tear coming out of the eye: from (dx, dy) away, small, out to where it is drawn, then on and away, falling."""
    return (f'0%{{transform:translate({num(dx)}px,{num(dy)}px) scale(.3);opacity:0}}15%{{opacity:1}}'
            f'55%{{transform:translate(0,0) scale(1);opacity:1}}'
            f'80%,100%{{transform:translate({num(-dx * on)}px,{num(-dy * on + 4)}px) scale(.85);opacity:0}}')


@rich('1f60d')
def heart_eyes(s):  # 😍 the heart eyes beat, the head bobs, the grin breathes
    s.loop = 1.2
    s.group('head', ALL, A('bob', .6), 'b')
    s.each('h', C('heart'), A('beat', 1.2, 'ease-out'), 'c', 'head')
    s.group('mouth', C('mouth'), A('smile', .6), 'c', 'head')


@rich('1f62d')
def sobbing(s):  # 😭 the streams of tears flow (they swell and shimmer), the mouth wails, the head sobs
    s.loop = 1.2
    s.group('head', ALL, A('sobbing', .6), 'c')
    s.kf('sobbing', '0%,100%{transform:translateY(0)}50%{transform:translateY(1.5px)}')
    s.each('st', C('stream'), A('stream', .6), 't', 'head', stagger=.3)
    s.group('mouth', C('mouth'), A('sob', .6), 't', 'head')
    s.group('eyes', C('eyec'), A('squint', .6), 'c', 'head')


@rich('1f929')
def star_struck(s):  # 🤩 the star eyes turn and pulse, the head bobs
    s.loop = 1.2
    s.group('head', ALL, A('bob', .6), 'b')
    s.each('st', C('stareye'), A('starspin', 1.2, 'linear'), 'c', 'head')
    s.kf('starspin', '0%{transform:rotate(0) scale(1)}50%{transform:rotate(36deg) scale(1.12)}100%{transform:rotate(72deg) scale(1)}')
    s.group('mouth', C('mouth'), A('smile', .6), 'c', 'head')


@rich('1f607')
def halo(s):  # 😇 the halo floats and glows, the head sways gently
    s.loop = 2.4
    s.group('halo', C('halo'), A('halo', 2.4), 't')
    s.kf('halo', '0%,100%{transform:translateY(0);opacity:1}50%{transform:translateY(2.5px);opacity:.8}')
    s.group('head', ALL, A('tilt', 2.4), 'b')
    s.group('cheeks', C('cheek'), 'glow 1.2s ease-in-out infinite', 'c', 'head')


@rich('2764')
def red_heart(s):  # ❤️ a heartbeat: two beats and a rest, the light flashing on the beat
    s.loop = 1.2
    s.group('beat', ALL, A('beat', 1.2, 'ease-out'), (64, 70))


@rich('1f525')
def fire(s):  # 🔥 the three flames flicker, each at its own pace
    s.loop = 1.2
    s.group('fa', C('flame1'), A('flickA', .6), 'b')
    s.group('fb', C('flame2'), A('flickB', .4), 'b')
    s.group('fc', C('flame3'), A('flickC', .3), 'b')


@rich('1f44b')
def waving(s):  # 👋 the hand waves from the wrist, the motion lines blink
    s.loop = 1.2
    # around the wrist, well inside the palm's bottom; a slight shrink as it turns keeps the fingertips in the tile
    s.group('hand', NOT(C('lines')), A('wavein', .6, alt=True), lambda b: ((b[0] + b[2]) / 2, b[3] - 40))
    s.kf('wavein', '0%{transform:rotate(-6deg) scale(.96)}100%{transform:rotate(8deg) scale(.96)}')
    s.group('la', AND(C('lines'), lambda lf: lf.data.get('side') == '0'), A('lines', .6, alt=True), 'c')
    s.group('lb', AND(C('lines'), lambda lf: lf.data.get('side') == '1'), A('lines', .6, 'ease-in-out', -.6, alt=True), 'c')
    s.kf('lines', '0%{opacity:1}100%{opacity:.4}')


@rich('1f44d')
def thumbs_up(s):  # 👍 pumped up, twice (around the wrist in the cuff, on the left)
    s.loop = 1.6
    # the arm (and the cuff, along the tile's edge) goes up, the hand turns back around the cuff's opening
    s.group('arm', ALL, A('pumpup', .8), 'c')
    s.kf('pumpup', '0%,70%,100%{transform:translateY(0)}35%{transform:translateY(-3px)}')
    cb = s.box(C('cuff')) if s.has('cuff') else None
    s.group('hand', NOT(C('cuff')), A('pumpturn', .8), (cb[2], (cb[1] + cb[3]) / 2) if cb else 'bl', 'arm')
    s.kf('pumpturn', '0%,70%,100%{transform:rotate(0)}35%{transform:rotate(-5deg)}')


@rich('1f64f')
def folded_hands(s):  # 🙏 the hands press together, the rays glow
    s.loop = 2.4
    s.group('hands', NOT(C('rays')), A('press', 2.4), 'b')
    s.each('r', C('rays'), A('raysB', 1.2), 'c', stagger=.6)
    s.kf('raysB', '0%,100%{transform:scale(1);opacity:1}50%{transform:scale(.93);opacity:.6}')


@rich('1f91e')
def crossed_fingers(s):  # 🤞 fingers crossed: the hand shakes hopefully
    s.loop = 1.2
    s.group('hand', ALL, A('hope', .6), 'b')


@rich('1f436')
def dog_face(s):  # 🐶 a happy dog: the head tilts, the floppy ears swing, a blink, panting
    s.loop = 2.4
    s.group('dog', ALL, A('tilt', 2.4), 'b')
    s.group('el', C('earl'), A('flopl', .6), 't', 'dog')
    s.group('er', C('earr'), A('flopr', .6), 't', 'dog')
    s.each('e', C('eye'), A('blink', 2.4, 'linear'), 'c', 'dog')
    s.group('tongue', C('tongue'), A('pant', .3), 't', 'dog')
    s.kf('flopl', '0%,100%{transform:rotate(0)}50%{transform:rotate(-8deg)}')
    s.kf('flopr', '0%,100%{transform:rotate(0)}50%{transform:rotate(8deg)}')
    s.kf('pant', '0%,100%{transform:scale(1,1)}50%{transform:scale(1.05,1.18)}')


@rich('1f98b')
def butterfly(s):  # 🦋 the wings flap, the butterfly floats
    s.loop = 1.6
    s.group('fly', ALL, A('floaty', 1.6), (64, 64))
    s.kf('floaty', '0%,100%{transform:translateY(2px)}50%{transform:translateY(-2px)}')
    body = s.box(C('body')) or (60, 0, 68, 128)
    axis = (body[0] + body[2]) / 2
    s.group('wl', C('wingl'), A('flap', .4, alt=True), (axis, 64), 'fly')
    s.group('wr', C('wingr'), A('flap', .4, alt=True), (axis, 64), 'fly')


@rich('1f33b')
def sunflower(s):  # 🌻 the head nods on its stem in the breeze, the leaves flutter, the petals breathe
    s.loop = 2.4
    s.group('head', C('flowerhead'), A('nodf', 2.4), lambda b: ((b[0] + b[2]) / 2, b[3] + 6))
    s.kf('nodf', '0%,100%{transform:rotate(-4deg)}50%{transform:rotate(4deg)}')
    s.group('petals', C('petals'), A('breathe2', 1.2), 'c', 'head')
    s.kf('breathe2', '0%,100%{transform:scale(1)}50%{transform:scale(1.035)}')
    leaves = s.instances(C('leaf'))
    for k, inst in enumerate(leaves):
        sel = AND(C('leaf'), lambda lf, i=inst: lf.data.get('n') == i)
        b = s.box(sel)
        right = (b[0] + b[2]) / 2 > 64
        s.group(f'lf{k}', sel, A('leafr' if right else 'leafl', 1.2, delay=-.3 * k), 'l' if right else 'r')
    s.kf('leafr', '0%,100%{transform:rotate(0)}50%{transform:rotate(7deg)}')
    s.kf('leafl', '0%,100%{transform:rotate(0)}50%{transform:rotate(-7deg)}')


@rich('1f355')
def pizza(s):  # 🍕 the slice wiggles, the pepperoni pop one after the other
    s.loop = 1.6
    s.group('slice', ALL, A('tilt', 1.6), 'b')
    s.each('p', C('pepperoni'), A('pepp', 1.6), 'c', 'slice', stagger=.4)
    s.kf('pepp', '0%,40%,100%{transform:scale(1)}20%{transform:scale(1.18)}')


@rich('2615')
def hot_coffee(s):  # ☕ the steam rises in wisps
    s.loop = 1.6
    s.each('st', C('steam'), A('steam', 1.6, 'ease-out'), 'b', stagger=.53)


@rich('1f37e')
def champagne(s):  # 🍾 pop! the bottle shakes, the cork flies off, the foam bursts out
    s.loop = 1.6
    d = '-1.2s'
    s.group('bottle', NOT(C('sparkle')), f'shakebottle 1.6s ease-in-out {d} infinite', 'bl')
    cork = s.box(C('cork'))
    foam = s.box(C('foam'))
    s.group('cork', C('cork'), f'cork 1.6s ease-out {d} infinite', 'c', 'bottle')
    # the cork starts in the mouth of the bottle (where the foam starts)
    dx, dy = foam[0] + 4 - (cork[0] + cork[2]) / 2, foam[3] - 4 - (cork[1] + cork[3]) / 2
    s.group('foam', C('foam'), f'foam 1.6s ease-out {d} infinite', 'bl', 'bottle')
    s.each('tw', C('sparkle'), f'twinkle 1.6s ease-in-out {d} infinite', 'c', stagger=.8)
    s.kf('shakebottle', '0%,30%,100%{transform:rotate(0)}5%,15%,25%{transform:rotate(-2deg)}10%,20%{transform:rotate(2deg)}')
    s.kf('cork', f'0%,30%{{transform:translate({num(dx * .9)}px,{num(dy * .9)}px)}}48%{{transform:translate(1px,-1px)}}60%,100%{{transform:translate(0,0)}}')
    s.kf('foam', '0%,30%{transform:scale(.2);opacity:0}45%{transform:scale(1.05);opacity:1}85%{transform:scale(1);opacity:1}100%{transform:scale(1);opacity:0}')


@rich('1f680')
def rocket(s):  # 🚀 flying: the rocket shakes, the flame flickers
    s.loop = .8
    s.group('rocket', ALL, A('zoom', .4), 'c')
    s.group('flame', C('flame'), A('flame', .2), 'tr', 'rocket')
    s.kf('zoom', '0%,100%{transform:translate(0,0)}50%{transform:translate(1.5px,-1.5px)}')
    s.kf('flame', '0%,100%{transform:scale(1)}50%{transform:scale(.75)}')


@rich('1f327')
def rain_cloud(s):  # 🌧️ the rain falls drop by drop, the cloud bobs
    s.loop = 1.2
    s.group('cloud', C('cloud'), A('bob', 1.2), 'c')
    s.each('r', C('drop'), A('rain', .6, 'linear'), 'c', stagger=.15)


@rich('23f0')
def alarm_clock(s):  # ⏰ brrring: the clock shakes, then rests; the hammer drums on the bells
    s.loop = 1.6
    s.group('clock', ALL, A('alarm', 1.6, 'linear'), 'b')
    s.group('hammer', C('hammer'), A('drum', .1, 'linear', alt=True), 'b', 'clock')
    s.kf('drum', '0%{transform:rotate(-10deg)}100%{transform:rotate(10deg)}')


@rich('1f514')
def bell(s):  # 🔔 ding-dong: the bell rings, the clapper swings
    s.loop = 1.2
    s.group('bell', ALL, A('ring', 1.2), lambda b: ((b[0] + b[2]) / 2, b[1] + 6))
    s.group('clapper', C('clapper'), A('clap', 1.2), 't', 'bell')


@rich('1f4a1')
def light_bulb(s):  # 💡 an idea! the bulb switches on: the glow swells, rays of light, the glass shines brighter
    s.loop = 1.6
    glass = s.box(C('bulbglass')) or (34, 10, 94, 80)
    cx, cy, r = (glass[0] + glass[2]) / 2, (glass[1] + glass[3]) / 2, (glass[2] - glass[0]) / 2
    s.group('halo', C('glow'), A('halo', 1.6), 'c')
    s.group('bulb', NOT(C('glow')), A('idea', 1.6), 'c')
    s.kf('halo', '0%,100%{transform:scale(.9);opacity:.4}45%,70%{transform:scale(1.1);opacity:1}')
    s.kf('idea', '0%,100%{transform:scale(1)}50%{transform:scale(1.03)}')
    s.extra_defs += ('<radialGradient id="bglow"><stop offset="0" stop-color="#fff3a8" stop-opacity=".9"/>'
                     '<stop offset=".45" stop-color="#ffd84d" stop-opacity=".5"/><stop offset="1" stop-color="#ffd84d" stop-opacity="0"/>'
                     '</radialGradient>')
    rays = ''.join(f'<rect x="-2.2" y="{num(-r * 1.3)}" width="4.4" height="9" rx="2.2" fill="#ffc21a" '
                   f'transform="translate({num(cx)} {num(cy)}) rotate({a})"/>' for a in (-80, -40, 0, 40, 80))
    s.before = f'<circle class="bg" cx="{num(cx)}" cy="{num(cy)}" r="{num(min(62, r * 2))}" fill="url(#bglow)"/>'
    s.after = (f'<g class="rays">{rays}</g><circle class="lit" cx="{num(cx)}" cy="{num(cy - r * .1)}" r="{num(r * .8)}" '
               f'fill="#fffbe0"/>')
    s.extra_css += (f'.bg{{transform-origin:{num(cx)}px {num(cy)}px;animation:bglow 1.6s ease-in-out infinite}}'
                    f'.rays{{transform-origin:{num(cx)}px {num(cy)}px;animation:raysb 1.6s ease-out infinite}}'
                    '.lit{animation:lit 1.6s ease-in-out infinite;opacity:0}')
    s.kf('bglow', '0%,100%{transform:scale(.55);opacity:0}45%,70%{transform:scale(1);opacity:1}')
    s.kf('raysb', '0%,30%{transform:scale(.75);opacity:0}50%{transform:scale(1.04);opacity:1}75%{transform:scale(1);opacity:1}95%,100%{transform:scale(1.08);opacity:0}')
    s.kf('lit', '0%,100%{opacity:0}45%,70%{opacity:.4}')
    s.extra_css += '.bg,.rays{opacity:0}'


@rich('1f389')
def popper(s):  # 🎉 the popper kicks back and shoots the confetti out, the streamers unroll
    s.loop = 1.6
    cone = s.box(C('cone')) or (10, 50, 80, 120)
    mouth = (cone[2] - 12, cone[1] + 12)
    d = -.72              # the first frame shows everything out of the popper, as drawn
    s.group('cone', C('cone'), A('recoil', 1.6, 'ease-out', d), 'bl')
    s.kf('recoil', '0%,100%{transform:rotate(0)}6%{transform:rotate(-7deg) translate(-2px,2px)}25%{transform:rotate(0)}')
    s.each('sm', C('streamer'), A('unroll', 1.6, 'ease-out', d), mouth)
    s.kf('unroll', '0%,4%{transform:scale(.1);opacity:0}10%{opacity:1}35%{transform:scale(1.04)}45%,88%{transform:scale(1);opacity:1}100%{transform:scale(1);opacity:0}')
    for k, lf in enumerate(s.sel(C('confetti'))):
        x, y = (lf.box[0] + lf.box[2]) / 2, (lf.box[1] + lf.box[3]) / 2
        s.group(f'b{k}', lambda l, i=lf.i: l.i == i, A(f'b{k}', 1.6, 'ease-out', d), 'c')
        s.kf(f'b{k}', burst_kf((mouth[0] - x) * .9, (mouth[1] - y) * .9))


def burst_kf(dx, dy):
    return (f'0%,4%{{transform:translate({num(dx)}px,{num(dy)}px) scale(.2) rotate(-90deg);opacity:0}}'
            f'10%{{opacity:1}}40%{{transform:translate(0,0) scale(1) rotate(0);opacity:1}}'
            f'88%{{transform:translate(0,6px) scale(1) rotate(25deg);opacity:1}}100%{{transform:translate(0,8px) scale(1) rotate(30deg);opacity:0}}')


@rich('2728')
def sparkles(s):  # ✨ the three stars twinkle one after the other
    s.loop = 1.2
    s.each('s', C('sparkle'), A('sparkleB', 1.2), 'c', stagger=.4)
    s.kf('sparkleB', '0%,75%,100%{transform:scale(1) rotate(0)}87.5%{transform:scale(.72) rotate(20deg)}')


@rich('1f4af')
def hundred(s):  # 💯 stamped: it presses down and springs back, the lines underneath draw again
    s.loop = 1.6
    s.group('stamp', ALL, A('stamp', 1.6, 'ease-out'), 'c')
    s.group('ul', C('underline'), A('underline', 1.6), 'l', 'stamp')
    s.kf('underline', '0%,35%{transform:scale(1,1)}45%{transform:scale(0,1)}65%,100%{transform:scale(1,1)}')


@rich('267b')
def recycle(s):  # ♻️ the arrows push round: a quick nudge of a turn and back, a pulse (a whole turn would turn the
    # extruded sides and the light with it)
    s.loop = 2.4
    s.group('arrows', ALL, A('nudgeturn', 1.2), 'c')
    s.kf('nudgeturn', '0%,100%{transform:rotate(0) scale(1)}30%{transform:rotate(14deg) scale(1.04)}60%{transform:rotate(-2deg) scale(1)}')


@rich('1f697')
def car(s):  # 🚗 driving: the body bounces on its springs, the wheels turn
    s.loop = 1.2
    s.group('body', NOT(C('wheel', 'shadow')), A('drive', .6), 'b')
    s.each('w', C('wheelspin'), A('spin', .6, 'linear'), 'c')


@rich('1f483')
def dancer(s):  # 💃 dancing: the body sways from the feet, the dress swirls, the head turns with it
    s.loop = 1.2
    s.group('fig', NOT(C('shadow')), A('dance', 1.2), 'b')
    s.kf('dance', '0%,100%{transform:rotate(-3deg) translateY(0)}25%{transform:rotate(0) translateY(-1.5px)}'
                  '50%{transform:rotate(3deg) translateY(0)}75%{transform:rotate(0) translateY(-1.5px)}')
    s.group('head', C('head'), A('tilt', 1.2), 'b', 'fig')
    s.each('e', C('eye'), A('blink', 1.2, 'linear'), 'c', 'head')


@rich('1f6b4')
def cyclist(s):  # 🚴 cycling: the wheels turn, the rider bobs with the pedalling
    s.loop = 1.2
    s.group('rider', NOT(C('wheel', 'bike', 'shadow')), A('pedal', .6), 'b')
    s.kf('pedal', '0%,100%{transform:translateY(0) rotate(0)}50%{transform:translateY(-1px) rotate(-1deg)}')
    s.each('w', C('spokes'), A('spin', .6, 'linear'), 'c')


# ====================================================================== writing

# ---------------------------------------------------------------- helpers of the choreographies

def inst(part, n):
    """The elements of one instance of a part."""
    return AND(C(part), lambda lf: lf.data.get('n', '?') == n)


def lr(s, part):
    """The instances of a part from left to right: [(selector, box)]."""
    out = []
    for n in s.instances(C(part)):
        sel = inst(part, n)
        out.append((sel, s.box(sel)))
    return sorted(out, key=lambda sb: sb[1][0] + sb[1][2])


def head(s, anim, origin='b', loop=2.4, keep=FACE_FLY):
    """The face moves (all but what flies off it); returns the parent name for its features."""
    s.loop = loop
    if anim:
        s.group('head', NOT(C(*keep)), anim, origin)
        return 'head'
    return None


def blink(s, par, dur=2.4, part='eye', delay=0.0):
    for k, (sel, _) in enumerate(lr(s, part)):
        s.group(f'bl{k}', sel, A('blink', dur, 'linear', delay), 'c', par)


def feature(s, name, part, anim, origin='c', par='head'):
    if s.has(part) if isinstance(part, str) else s.sel(part):
        s.group(name, C(part) if isinstance(part, str) else part, anim, origin, par)


KF.update({
    'rofl': '0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}',
    'heartfloat': '0%,100%{transform:translate(0,0) scale(1)}50%{transform:translate(0,-3px) scale(1.12)}',
    'cheekglow': '0%,100%{opacity:.65}50%{opacity:1}',
    'pucker': '0%,100%{transform:scale(1,1)}50%{transform:scale(.88,1.08)}',
    'squeeze': '0%,100%{transform:scale(1,1)}50%{transform:scale(1.1,.7)}',
    'widen': '0%,100%{transform:scale(1,1)}50%{transform:scale(1.07,1.05)}',
    'wag': '0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}',
    'wagfast': '0%,100%{transform:rotate(-12deg)}50%{transform:rotate(12deg)}',
    'shimmer': '0%,100%{transform:scale(1)}25%{transform:scale(1.04) translate(.4px,0)}75%{transform:scale(1.03) translate(-.4px,0)}',
    'mtremble': '0%,100%{transform:translateX(-.5px)}50%{transform:translateX(.5px)}',
    'pop': '0%,100%{transform:scale(1)}50%{transform:scale(1.14)}',
    'gasp': '0%,100%{transform:scale(1,1)}50%{transform:scale(1.08,1.18)}',
    'puffout': '0%,25%,100%{transform:scale(1);opacity:1}55%{transform:scale(1.18);opacity:0}56%{transform:scale(.5);opacity:0}',
    'snore': '0%,100%{transform:scale(1)}50%{transform:scale(1.15)}',
    'slow': '0%,100%{transform:scale(1,1) translateY(0)}50%{transform:scale(1.02,1.03) translateY(-.6px)}',
    'lick': '0%,100%{transform:translateX(0) rotate(0)}30%{transform:translateX(3px) rotate(-14deg)}60%{transform:translateX(-1px) rotate(4deg)}',
    'glanceup': '0%,20%,90%,100%{transform:translate(0,0)}35%,75%{transform:translate(-1.2px,-1.6px)}',
    'roll': '0%,100%{transform:translate(0,0)}20%{transform:translate(-2px,-1px)}40%{transform:translate(-1px,-2.4px)}'
            '60%{transform:translate(1px,-2.4px)}80%{transform:translate(2px,-1px)}',
    'tap': '0%,40%,100%{transform:translateY(0)}20%{transform:translateY(-2px)}',
    'stroke': '0%,100%{transform:translate(0,0) rotate(0)}50%{transform:translate(.8px,1.2px) rotate(-3deg)}',
    'browup': '0%,40%,100%{transform:translateY(0)}55%,85%{transform:translateY(-2.4px)}',
    'waggle': '0%,100%{transform:translateY(0)}25%{transform:translateY(-1.8px)}50%{transform:translateY(0)}75%{transform:translateY(-1.8px)}',
    'chatter': '0%,100%{transform:translateY(0)}50%{transform:translateY(1.2px)}',
    'jump': '0%,30%,60%,100%{transform:translateY(0) scale(1)}15%{transform:translateY(-3px) scale(1.1)}',
    'drip': '0%{transform:translateY(-4px) scale(.4);opacity:0}25%{transform:translateY(0) scale(1);opacity:1}'
            '75%{transform:translateY(5px) scale(1);opacity:1}100%{transform:translateY(9px) scale(.9);opacity:0}',
    'slide': '0%,100%{transform:translateY(0)}50%{transform:translateY(4px)}',
    'boo': '0%,60%,100%{transform:scale(1)}75%{transform:scale(1.25,1.3)}',
    'shuffle': '0%,100%{transform:translateY(0) rotate(0)}50%{transform:translateY(-1.6px) rotate(-3deg)}',
    'pant': '0%,100%{transform:scale(1,1)}50%{transform:scale(1,1.15)}',
})


# ---------------------------------------------------------------- batch 1: the faces of the first rounds

@rich('1f923')
def rofl(s):  # 🤣 rolling on the floor: the head rocks, laughing, the tears fly
    par = head(s, A('rofl', 1.2), 'c', 1.2, keep=('tear',))
    feature(s, 'eyes', 'eyec', A('squint', .6), 'c', par)
    feature(s, 'mouth', 'mouth', A('laugh', .6), 'c', par)
    for k, (sel, b) in enumerate(lr(s, 'tear')):
        side = -1 if k == 0 else 1
        s.group(f't{k}', sel, A(f'tf{k}', 1.2, 'ease-out', -.36), 'c')
        s.kf(f'tf{k}', tear_kf(-18 * side, -10, 0))


@rich('1f970')
def hearts_around(s):  # 🥰 the little hearts float around the face, the cheeks glow
    par = head(s, A('tilt', 2.4), 'b', 2.4, keep=('heart',))
    s.each('h', C('heart'), A('heartfloat', 1.2), 'c', stagger=.3)
    feature(s, 'cheeks', 'cheek', A('cheekglow', 1.2), 'c', par)
    feature(s, 'mouth', 'mouth', A('smile', 1.2), 'c', par)


@rich('1f618')
def kiss(s):  # 😘 the lips pucker and the heart flies off
    par = head(s, A('tilt', 2.4), 'b', 2.4, keep=('heart',))
    feature(s, 'mouth', 'mouth', A('pucker', 1.2), 'c', par)
    blink(s, par, 2.4)
    s.each('h', C('heart'), A('kissfly', 2.4, 'ease-out', -1.2), 'c')
    s.kf('kissfly', '0%{transform:translate(-8px,6px) scale(.3);opacity:0}20%{opacity:1}'
                    '50%{transform:translate(0,0) scale(1);opacity:1}85%,100%{transform:translate(6px,-6px) scale(1.1);opacity:0}')


@rich('1f609')
def wink(s):  # 😉 a nod with the wink, the closed eye squeezes, the smile widens
    par = head(s, A('nod', 1.2), 'b', 1.2)
    feature(s, 'wink', 'eyec', A('squeeze', 1.2), 'c', par)
    feature(s, 'mouth', 'mouth', A('widen', 1.2), 'c', par)


@rich('1f61b')
def tongue_out(s):  # 😛 the tongue wags from side to side and stretches, the head tilts, a blink
    par = head(s, A('tilt', 2.4), 'b', 2.4)
    feature(s, 'tongue', 'tongue', A('wag', .6), 't', par)
    blink(s, par, 2.4)


@rich('1f92a')
def zany(s):  # 🤪 the head wobbles, the big and the small eye swap sizes, the tongue wags fast
    par = head(s, A('wobble', 1.2), 'b', 1.2)
    eyes = lr(s, 'eye')
    for k, (sel, _) in enumerate(eyes):
        s.group(f'z{k}', sel, A('zswap', 1.2, 'ease-in-out', -.3 - .6 * k), 'c', par)
    s.kf('zswap', '0%,100%{transform:scale(1)}50%{transform:scale(.88)}')
    feature(s, 'tongue', 'tongue', A('wagfast', .4), 't', par)


@rich('1f979')
def holding_tears(s):  # 🥹 the eyes shimmer, the tears well up, the brows lift, the mouth trembles
    par = head(s, A('breathe', 2.4), 'b', 2.4)
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('shimmer', 1.2), 'c', par)
    feature(s, 'brows', 'brow', A('browup', 2.4), 'c', par)
    feature(s, 'mouth', 'mouth', A('mtremble', .4), 'c', par)


@rich('1f621', '1f620')
def angry(s):  # 😡 the face trembles and flushes, the brows press down
    par = head(s, A('tremble', .2), 'c', 1.2)
    feature(s, 'brows', 'brow', A('browdown', .6), 'c', par)
    feature(s, 'mouth', 'mouth', A('mtremble', .4), 'c', par)


@rich('1f92f')
def mind_blown(s):  # 🤯 the blast flashes, the smoke puffs, the eyes pop, the mouth gasps
    par = head(s, A('jitter', .4), 'b', 1.2, keep=('puff',))
    s.each('pf', C('puff'), A('puffout', 1.2, 'ease-out'), 'b', stagger=.3)
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('pop', 1.2), 'c', par)
    feature(s, 'mouth', 'mouth', A('gasp', 1.2), 'c', par)


@rich('1f973')
def party(s):  # 🥳 the blower unrolls, the hat bobs, the confetti twinkles
    par = head(s, A('bob', 1.2), 'b', 2.4, keep=('confetti',))
    s.group('hat', C('hat'), A('hatbob', 1.2), at_of(s, C('hat')), par)
    s.kf('hatbob', '0%,100%{transform:rotate(0)}50%{transform:rotate(-6deg)}')
    s.group('horn', C('horn', 'curl'), A('blow', 1.2), at_of(s, C('horn')), par)
    s.kf('blow', '0%,100%{transform:rotate(0)}50%{transform:rotate(-5deg)}')
    s.group('curl', C('curl'), A('unroll', 1.2), at_of(s, C('curl')), 'horn')
    s.kf('unroll', '0%,100%{transform:scale(.75) rotate(-20deg)}50%{transform:scale(1.08) rotate(6deg)}')
    s.each('cf', C('confetti'), A('twinkle', 1.2), 'c', stagger=.2)
    blink(s, par, 2.4, 'eyec')


@rich('1f60e')
def cool(s):  # 😎 a cool nod, a glint slides across the glasses
    par = head(s, A('nod', 1.2), 'b', 2.4)
    gleam(s, 2.4, .55, sel=C('glasses'), name='glasses', parent=par)
    feature(s, 'mouth', 'mouth', A('smile', 1.2), 'c', par)


@rich('1f631')
def scream(s):  # 😱 the face shivers, the hands shake, the eyes pop, the mouth stretches
    par = head(s, A('jitter', .4), 'b', 1.2, keep=('hand',))
    for k, (sel, b) in enumerate(lr(s, 'hand')):
        s.group(f'hd{k}', sel, A('tremble', .2, 'ease-in-out', -.1 * k), 'c')
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('pop', 1.2), 'c', par)
    feature(s, 'mouth', 'mouth', A('gasp', .6), 't', par)


@rich('1f914')
def thinking(s):  # 🤔 the hand strokes the chin, the brow lifts, the eyes look up
    par = head(s, A('tilt', 2.4), 'b', 2.4, keep=())
    feature(s, 'hand', 'hand', A('stroke', 1.2), lambda b: (b[0] + (b[2] - b[0]) * .3, b[1] + 6), par)
    brows = lr(s, 'brow')
    if brows:
        s.group('brow', brows[-1][0], A('browup', 2.4), 'c', par)
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('glanceup', 2.4), 'c', par)


@rich('1f634')
def sleeping(s):  # 😴 slow breathing, a snore, the Zs float up
    par = head(s, A('slow', 4.8), 'b', 4.8, keep=('zzz',))
    feature(s, 'mouth', 'mouth', A('snore', 2.4), 'c', par)
    s.each('z', C('zzz'), A('zfloat', 2.4), 'c', stagger=.8)


@rich('1f600', '1f603')
def grinning(s):  # 😀 bouncing with a big grin, a blink
    par = head(s, A('bob', .6), 'b', 2.4)
    feature(s, 'mouth', 'mouth', A('smile', 1.2), 'c', par)
    blink(s, par, 2.4)


@rich('1f601')
def beaming(s):  # 😁 the teeth grin wider and wider, the eyes squint
    par = head(s, A('bob', 1.2), 'b', 1.2)
    feature(s, 'mouth', 'mouth', A('widen', 1.2), 'c', par)
    feature(s, 'eyes', 'eyec', A('squint', 1.2), 'c', par)
    feature(s, 'cheeks', 'cheek', A('cheekglow', 1.2), 'c', par)


@rich('1f605')
def sweat_smile(s):  # 😅 a nervous laugh, the drop of sweat runs down and comes back
    par = head(s, A('laughshake', 1.2), 'b', 2.4, keep=('tear', 'sweat'))
    feature(s, 'mouth', 'mouth', A('laugh', .6), 'c', par)
    feature(s, 'eyes', 'eyec', A('squint', .6), 'c', par)
    s.each('sw', C('tear', 'sweat'), A('slide', 2.4), 'c')


@rich('1f60b')
def yum(s):  # 😋 the tongue licks the corner of the smile, the cheeks glow
    par = head(s, A('bob', 1.2), 'b', 1.2)
    feature(s, 'tongue', 'tongue', A('lick', 1.2), 't', par)
    feature(s, 'cheeks', 'cheek', A('cheekglow', 1.2), 'c', par)


@rich('1f917')
def hugging(s):  # 🤗 the hands squeeze in for a hug
    par = head(s, A('bob', 1.2), 'b', 1.2, keep=('hand',))
    for k, (sel, b) in enumerate(lr(s, 'hand')):
        d = 1 if k == 0 else -1
        s.group(f'hd{k}', sel, A(f'hug{k}', 1.2), 'b')
        s.kf(f'hug{k}', f'0%,100%{{transform:translateX(0) rotate(0)}}50%{{transform:translateX({2.5 * d}px) rotate({6 * d}deg)}}')
    feature(s, 'mouth', 'mouth', A('smile', 1.2), 'c', par)


@rich('1f92b')
def shushing(s):  # 🤫 the finger taps the lips, the eyes glance to the sides
    par = head(s, None, 'b', 1.2)
    feature(s, 'hand', 'hand', A('tap', .6), 'c', None)
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('glance', 2.4), 'c')
    s.loop = 2.4


@rich('1f644')
def eye_roll(s):  # 🙄 the eyes roll from side to side across the top, the mouth flattens
    par = head(s, A('tilt', 2.4), 'b', 2.4)
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('roll', 2.4), 'c', par)


@rich('1f97a')
def pleading(s):  # 🥺 the big eyes shimmer and grow, the brows lift, the mouth trembles
    par = head(s, A('breathe', 2.4), 'b', 2.4)
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('grow', 2.4), 'c', par)
    s.kf('grow', '0%,100%{transform:scale(1)}50%{transform:scale(1.08)}')
    feature(s, 'brows', 'brow', A('browup', 2.4), 'c', par)
    feature(s, 'mouth', 'mouth', A('mtremble', .4), 'c', par)


@rich('1f622')
def crying(s):  # 😢 a tear wells up under the eye and rolls down the cheek, the mouth trembles
    par = head(s, A('breathe', 2.4), 'b', 2.4, keep=('tear',))
    s.each('t', C('tear'), A('drip', 2.4, 'ease-in', -.6), 't', stagger=1.2)          # frame 0: the tear as drawn
    feature(s, 'mouth', 'mouth', A('mtremble', .4), 'c', par)
    blink(s, par, 2.4)


@rich('1f92c')
def cursing(s):  # 🤬 the face trembles and flushes, the symbols over the mouth jump one after the other
    par = head(s, A('tremble', .2), 'c', 1.2)
    s.each('sy', C('symbol'), A('jump', 1.2), 'c', par, stagger=.3)
    feature(s, 'brows', 'brow', A('browdown', .6), 'c', par)


@rich('1f975')
def hot(s):  # 🥵 panting with the tongue out, the face flushes, the drops of sweat run down
    par = head(s, A('bob', .6), 'b', 1.2, keep=('tear', 'sweat'))
    feature(s, 'tongue', 'tongue', A('pant', .6), 't', par)
    s.each('sw', C('tear', 'sweat'), A('rain', 1.2, 'linear'), 'c', stagger=.3)


@rich('1f976')
def cold(s):  # 🥶 shivering, the teeth chatter
    par = head(s, A('tremble', .2), 'c', 1.2)
    feature(s, 'teeth', 'teeth', A('chatter', .2), 'c', par)
    blink(s, par, 1.2)


@rich('1f608')
def devil(s):  # 😈 a sly sway, the brows waggle, the grin widens
    par = head(s, A('sway', 2.4), 'b', 2.4)
    feature(s, 'brows', 'brow', A('waggle', 1.2), 'c', par)
    feature(s, 'mouth', 'mouth', A('widen', 1.2), 'c', par)


@rich('1f480', '2620')
def skull(s):  # 💀 the jaw chatters, the skull bobs
    par = head(s, A('bob', .6), 'b', 1.2)
    feature(s, 'teeth', 'teeth', A('chatter', .3), 't', par)
    s.loop = 1.2


@rich('1f47b')
def ghost(s):  # 👻 floating up and down, waving, the eyes blink, the mouth goes "boo"
    par = head(s, A('ghostfloat', 2.4), 'c', 2.4, keep=())
    s.kf('ghostfloat', '0%,100%{transform:translateY(1.5px) rotate(-3deg)}50%{transform:translateY(-2px) rotate(3deg)}')
    blink(s, par, 2.4)
    feature(s, 'mouth', 'mouth', A('boo', 2.4), 'c', par)
    feature(s, 'tongue', 'tongue', A('wag', .6), 't', par)


@rich('1f4a9')
def poo(s):  # 💩 a jelly wobble, a blink
    par = head(s, A('jelly', 1.2), 'b', 2.4, keep=())
    blink(s, par, 2.4)
    feature(s, 'mouth', 'mouth', A('smile', 1.2), 'c', par)


@rich('1f648')
def see_no_evil(s):  # 🙈 the hands shuffle shyly over the eyes, the head bobs
    par = head(s, A('bob', 1.2), 'b', 1.2, keep=())
    for k, (sel, _) in enumerate(lr(s, 'hand')):
        s.group(f'hd{k}', sel, A('shuffle', .6, 'ease-in-out', -.3 * k), 'b', par)
    feature(s, 'mouth', 'mouth', A('smile', 1.2), 'c', par)


@rich('1f494')
def broken_heart(s):  # 💔 the two halves crack apart and come back together
    s.loop = 2.4
    for k, (sel, b) in enumerate(lr(s, 'half')):
        d = -1 if k == 0 else 1
        s.group(f'hf{k}', sel, A(f'crack{k}', 2.4), (64, 112))
        s.kf(f'crack{k}', f'0%,30%,100%{{transform:rotate(0) translateX(0)}}55%,75%{{transform:rotate({4 * d}deg) translateX({1.5 * d}px)}}')


@rich('1f44f')
def clapping(s):  # 👏 the hands clap, the lines flash at each clap
    s.loop = 1.2
    hb = s.box(C('hand'))
    s.group('near', C('hand'), A('clap2', .6), (hb[2], hb[3]) if hb else 'br')
    s.kf('clap2', '0%,100%{transform:rotate(0) translateX(0)}50%{transform:rotate(9deg) translateX(3px)}')
    s.group('lines', C('lines'), A('flash', .6), 'c')
    s.kf('flash', '0%,30%,100%{opacity:1}55%,80%{opacity:0}')


@rich('1f4aa')
def flexed(s):  # 💪 the arm flexes, the biceps bulges
    s.loop = 1.2
    s.group('arm', ALL, A('flex', 1.2), lambda b: (b[0] + 10, b[3]))
    s.kf('flex', '0%,100%{transform:rotate(0) scale(1)}50%{transform:rotate(-3deg) scale(1.03)}')


@rich('1f382')
def cake(s):  # 🎂 the three candle flames flicker
    s.loop = 1.2
    s.each('gl', C('glow'), A('glowp', 1.2), 'c', stagger=.4)
    for k, n in enumerate(s.instances(AND(C('flame'), NOT(C('glow'))))):
        sel = inst('flame', n)
        s.group(f'fl{k}', sel, A(('flickA', 'flickB', 'flickC')[k % 3], .6), at_of(s, sel, 'b'))


KF.update({
    'sigh': '0%,100%{transform:translateY(0) rotate(0)}20%{transform:translateY(-.8px) rotate(0)}60%{transform:translateY(1.8px) rotate(2deg)}',
    'melt': '0%,100%{transform:scale(1,1)}50%{transform:scale(1.05,.93)}',
    'woozy': '0%,100%{transform:rotate(-4deg) translateX(-1px)}25%{transform:rotate(0) translateY(-1px)}'
             '50%{transform:rotate(4deg) translateX(1px)}75%{transform:rotate(0) translateY(1px)}',
    'gulp': '0%,40%,100%{transform:scale(1)}60%,75%{transform:scale(1.18)}',
    'heave': '0%,40%,100%{transform:translateY(0) scale(1)}55%,75%{transform:translateY(1.5px) scale(1.02,.98)}',
    'gush': '0%,100%{transform:scale(1,1)}50%{transform:scale(1.05,1.1)}',
    'achoo': '0%,100%{transform:rotate(0) translateY(0)}45%{transform:rotate(-4deg) translateY(-1.5px)}'
             '55%{transform:rotate(5deg) translateY(1.5px)}70%{transform:rotate(0) translateY(0)}',
    'spray': '0%,40%,100%{transform:scale(1) translateY(0);opacity:1}55%{transform:scale(1.15) translateY(2px);opacity:.9}'
             '75%{transform:scale(1.3) translateY(4px);opacity:0}76%{transform:scale(.5) translateY(0);opacity:0}',
    'honk': '0%,50%,70%,100%{transform:scale(1)}60%{transform:scale(1.22)}',
    'boing': '0%,100%{transform:rotate(0)}15%{transform:rotate(-12deg)}35%{transform:rotate(9deg)}55%{transform:rotate(-5deg)}75%{transform:rotate(2deg)}',
    'lightblink': '0%,45%,100%{opacity:1}50%,95%{opacity:.35}',
    'stiff': '0%,100%{transform:rotate(-2deg)}50%{transform:rotate(2deg)}',
    'lookaround': '0%,10%,90%,100%{transform:translate(0,0)}20%,35%{transform:translate(-2.6px,0)}45%,60%{transform:translate(0,-2px)}'
                  '70%,80%{transform:translate(2.6px,0)}',
    'hooray': '0%,100%{transform:translateY(0)}50%{transform:translateY(-3px)}',
    'balloonfloat': '0%,100%{transform:translateY(1.5px) rotate(-3deg)}50%{transform:translateY(-1.5px) rotate(3deg)}',
    'nosegrow': '0%,20%,100%{transform:scale(1,1)}60%,80%{transform:scale(1.1,1)}',
    'droop': '0%,10%,100%{transform:scale(1,1)}70%{transform:scale(1,1.3)}85%{transform:scale(1,.7)}',
    'maskbreath': '0%,100%{transform:scale(1,1)}50%{transform:scale(1.02,1.03)}',
    'blink2': '0%,30%,36%,42%,48%,100%{transform:scale(1,1)}33%,45%{transform:scale(1,.1)}',
    'yawn': '0%,15%,100%{transform:scale(1,1)}45%,65%{transform:scale(1.1,1.35)}',
    'pat': '0%,100%{transform:translateY(0)}50%{transform:translateY(-1.5px)}',
    'pushup': '0%,60%,100%{transform:translateY(0)}70%{transform:translateY(-2.2px)}85%{transform:translateY(-.4px)}',
    'smirk': '0%,100%{transform:scale(1,1)}50%{transform:scale(1.06,1.03) translateX(1px)}',
    'eyeside': '0%,20%,100%{transform:translateX(0)}40%,80%{transform:translateX(2.2px)}',
    'leanback': '0%,100%{transform:rotate(0) translateY(0)}50%{transform:rotate(-3deg) translateY(-.6px)}',
})


# ---------------------------------------------------------------- batch 2

@rich('1f606')
def laughing(s):  # 😆 laughing so hard the eyes squeeze shut, the head shakes
    par = head(s, A('laughshake', 1.2), 'b', 1.2)
    feature(s, 'eyes', 'eyec', A('squeeze', .6), 'c', par)
    feature(s, 'mouth', 'mouth', A('laugh', .6), 'c', par)


@rich('1f643')
def upside_down(s):  # 🙃 the upside-down face rocks from side to side, a blink, the smile grows
    par = head(s, A('sway', 2.4), 'c', 2.4)
    blink(s, par, 2.4)
    feature(s, 'mouth', 'mouth', A('smile', 1.2), 'c', par)


@rich('1f60a', '263a')
def blushing(s):  # 😊 a happy sway, the cheeks glow, the smile grows
    par = head(s, A('sway', 2.4), 'b', 2.4)
    feature(s, 'cheeks', 'cheek', A('cheekglow', 1.2), 'c', par)
    feature(s, 'mouth', 'mouth', A('smile', 1.2), 'c', par)


@rich('1f60f')
def smirk(s):  # 😏 a sly glance to the side, the smirk grows
    par = head(s, A('tilt', 2.4), 'b', 2.4)
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('eyeside', 2.4), 'c', par)
    feature(s, 'mouth', 'mouth', A('smirk', 2.4), 'c', par)


@rich('1f612')
def unamused(s):  # 😒 the eyes slide to the side, the head drops a little
    par = head(s, A('sigh', 2.4), 'b', 2.4)
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('eyeside', 2.4), 'c', par)


@rich('1f614')
def pensive(s):  # 😔 a deep breath in, then a sigh: the head drops, the brows lift
    par = head(s, A('sigh', 2.4), 'b', 2.4)
    feature(s, 'brows', 'brow', A('browup', 2.4), 'c', par)


@rich('1f633')
def flushed(s):  # 😳 the eyes widen, the cheeks burn, a little tremble
    par = head(s, A('jitter', .4), 'b', 1.2)
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('pop', 1.2), 'c', par)
    feature(s, 'cheeks', 'cheek', A('cheekglow', .6), 'c', par)


@rich('1f92d')
def giggle(s):  # 🤭 giggling behind the hand: the head shakes, the hand pats the mouth
    par = head(s, A('laughshake', 1.2), 'b', 1.2, keep=())
    feature(s, 'hand', 'hand', A('pat', .6), 'c', par)
    feature(s, 'eyes', 'eyec', A('squint', .6), 'c', par)


@rich('1fae0')
def melting(s):  # 🫠 melting: the face sinks and spreads, then pulls itself up again
    par = head(s, A('melt', 2.4), 'b', 2.4, keep=())
    blink(s, par, 2.4)


@rich('1f913')
def nerd(s):  # 🤓 pushing the glasses back up, a blink, a toothy smile
    par = head(s, A('bob', 1.2), 'b', 2.4)
    feature(s, 'glasses', 'glasses', A('pushup', 2.4), 'c', par)
    blink(s, 'glasses', 2.4)
    feature(s, 'mouth', 'mouth', A('smile', 1.2), 'c', par)


@rich('1f974')
def woozy(s):  # 🥴 the head wobbles round and round, the eyes drift apart
    par = head(s, A('woozy', 2.4), 'c', 2.4)
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        d = -1 if k == 0 else 1
        s.group(f'e{k}', sel, A(f'drift{k}', 2.4), 'c', par)
        s.kf(f'drift{k}', f'0%,100%{{transform:translate(0,0)}}50%{{transform:translate({1.4 * d}px,{-.8 * d}px)}}')


@rich('1f922')
def nauseated(s):  # 🤢 queasy: the head sways, the cheeks puff up, a gulp
    par = head(s, A('sway', 2.4), 'b', 2.4)
    s.each('ch', C('cheek'), A('gulp', 2.4), 'c', par)
    feature(s, 'mouth', 'mouth', A('mtremble', .4), 'c', par)


@rich('1f92e')
def vomiting(s):  # 🤮 retching: the head heaves, the stream gushes
    par = head(s, A('heave', 1.2), 'b', 1.2, keep=('stream',))
    s.group('stream', C('stream'), A('gush', .6), at_of(s, C('stream'), 't'))


@rich('1f927')
def sneezing(s):  # 🤧 a breath in, a-a-a… choo! the drops fly out
    par = head(s, A('achoo', 2.4), 'b', 2.4, keep=('tear', 'sweat'))
    s.each('dr', C('tear', 'sweat'), A('spray', 2.4, 'ease-out'), 'c', stagger=.1)


@rich('1f911')
def money(s):  # 🤑 cha-ching: the dollar eyes pop, the dollar tongue wags
    par = head(s, A('bob', .6), 'b', 1.2)
    s.each('e', C('eye'), A('pop', .6), 'c', par)
    feature(s, 'tongue', 'tongue', A('wag', .6), 't', par)


@rich('1f624')
def huffing(s):  # 😤 snorting: two puffs of steam out of the nose, the brows tremble
    par = head(s, A('tremble', .4), 'c', 1.2, keep=('puff',))
    s.each('pf', C('puff'), A('puffout', 1.2, 'ease-out', -.4), 'c')
    feature(s, 'brows', 'brow', A('browdown', .6), 'c', par)


@rich('1f971')
def yawning(s):  # 🥱 a big slow yawn behind the hand, the brows lift
    par = head(s, A('leanback', 2.4), 'b', 2.4, keep=())
    feature(s, 'mouth', 'mouth', A('yawn', 2.4), 'c', par)
    feature(s, 'brows', 'brow', A('browup', 2.4), 'c', par)


@rich('1f921')
def clown(s):  # 🤡 bouncing, the red nose honks, a blink, a laugh
    par = head(s, A('bob', .6), 'b', 1.2, keep=())
    feature(s, 'nose', 'nose', A('honk', 1.2), 'c', par)
    blink(s, par, 1.2)
    feature(s, 'mouth', 'mouth', A('laugh', .6), 'c', par)


@rich('1f47d')
def alien(s):  # 👽 hovering, a slow blink of the big eyes, an "o"
    par = head(s, A('float', 2.4), 'c', 2.4, keep=())
    blink(s, par, 2.4)
    feature(s, 'mouth', 'mouth', A('gasp', 2.4), 'c', par)


@rich('1f916')
def robot(s):  # 🤖 a stiff sway, the antenna boings, its light blinks, the eyes blink
    par = head(s, A('stiff', 2.4, 'steps(4)'), 'b', 2.4, keep=())
    feature(s, 'antenna', 'antenna', A('boing', 1.2), at_of(s, C('antenna'), 'b'), par)
    feature(s, 'light', 'light', A('lightblink', 1.2), 'c', 'antenna')
    blink(s, par, 2.4)


@rich('1f440')
def eyes_look(s):  # 👀 looking around: to the side, then up, then back; a blink
    s.loop = 2.4
    s.group('look', C('eye'), A('lookaround', 2.4), 'c')
    blink(s, 'look', 2.4)


@rich('1f64c')
def raising_hands(s):  # 🙌 hooray: the hands go up and down, the lines flash
    s.loop = 1.2
    for k, (sel, _) in enumerate(lr(s, 'hand')):
        s.group(f'hd{k}', sel, A('hooray', .6, 'ease-in-out', -.3 * k), 'b')
    feature(s, 'lines', 'lines', A('flash', .6), 'c', None)
    s.kf('flash', '0%,30%,100%{opacity:1}55%,80%{opacity:0}')


@rich('1f496')
def sparkling_heart(s):  # 💖 the heart beats, the sparkles twinkle one after the other
    s.loop = 1.2
    s.group('heart', C('heart'), A('beat', 1.2, 'ease-out'), 'c')
    s.each('sp', C('sparkle'), A('twinkle', 1.2), 'c', stagger=.3)


@rich('1f388')
def balloon(s):  # 🎈 floating up and down, swaying on its string
    s.loop = 2.4
    s.group('b', ALL, A('balloonfloat', 2.4), at_of(s, C('balloon'), 'b'))
    feature(s, 'string', 'string', A('wag', 1.2), 't', 'b')


@rich('1f604')
def smiley(s):  # 😄 a happy sway, laughing with the eyes closed
    par = head(s, A('sway', 1.2), 'b', 1.2)
    feature(s, 'eyes', 'eyec', A('squint', .6), 'c', par)
    feature(s, 'mouth', 'mouth', A('laugh', .6), 'c', par)


@rich('1f642')
def slight_smile(s):  # 🙂 calm: a gentle nod, the smile grows, a blink
    par = head(s, A('nod', 2.4), 'b', 2.4)
    feature(s, 'mouth', 'mouth', A('smile', 2.4), 'c', par)
    blink(s, par, 2.4)


@rich('1f60c')
def relieved(s):  # 😌 phew: a long breath out, the head sinks, the cheeks glow
    par = head(s, A('sigh', 2.4), 'b', 2.4)
    feature(s, 'mouth', 'mouth', A('smile', 2.4), 'c', par)


@rich('1f61c')
def winking_tongue(s):  # 😜 a wink, the tongue wags, the head tilts
    par = head(s, A('tilt', 1.2), 'b', 1.2)
    feature(s, 'wink', 'eyec', A('squeeze', 1.2), 'c', par)
    feature(s, 'tongue', 'tongue', A('wag', .6), 't', par)


@rich('1f61d')
def squinting_tongue(s):  # 😝 laughing with the tongue out: the head shakes, the tongue wags
    par = head(s, A('laughshake', 1.2), 'b', 1.2)
    feature(s, 'tongue', 'tongue', A('wagfast', .4), 't', par)
    feature(s, 'eyes', 'eyec', A('squeeze', .6), 'c', par)


@rich('1f928')
def raised_eyebrow(s):  # 🤨 the eyebrow goes up, the eyes look sideways, the head leans back
    par = head(s, A('leanback', 2.4), 'b', 2.4)
    brows = lr(s, 'brow')
    if brows:
        s.group('brow', brows[-1][0], A('browup', 2.4), 'c', par)
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('eyeside', 2.4), 'c', par)


@rich('1f610')
def neutral(s):  # 😐 a blank stare: a double blink
    par = head(s, None, 'b', 2.4)
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('blink2', 2.4, 'linear'), 'c')


@rich('1f62c')
def grimacing(s):  # 😬 an awkward grimace: the teeth stretch wide, the eyes widen, a tremble
    par = head(s, A('jitter', .4), 'b', 1.2)
    feature(s, 'mouth', C('mouth', 'teeth'), A('widen', 1.2), 'c', par)
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('pop', 1.2), 'c', par)


@rich('1f925')
def lying(s):  # 🤥 the nose grows with the lie, the eyes look away
    par = head(s, None, 'b', 2.4)
    s.group('nose', C('nose'), A('nosegrow', 2.4), at_of(s, C('nose'), 'l'))
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('glance', 2.4), 'c')


@rich('1f924')
def drooling(s):  # 🤤 dreaming of food: the drool drips longer and longer, then a slurp
    par = head(s, A('sway', 2.4), 'b', 2.4)
    s.group('drool', C('drool'), A('droop', 2.4), at_of(s, C('drool'), 't'), par)
    blink(s, par, 2.4)


@rich('1f637')
def mask(s):  # 😷 breathing through the mask, a worried blink
    par = head(s, A('breathe', 2.4), 'b', 2.4)
    feature(s, 'mask', 'mask', A('maskbreath', 1.2), 'c', par)
    blink(s, par, 2.4)


KF.update({
    'wobblet': '0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}',
    'hattip': '0%,50%,100%{transform:rotate(0) translateY(0)}65%,80%{transform:rotate(-10deg) translateY(-2.5px)}',
    'ohjump': '0%,30%,100%{transform:translateY(0)}12%{transform:translateY(-2.5px)}',
    'mouthopen': '0%,100%{transform:scale(1,1)}20%,60%{transform:scale(1.12,1.25)}',
    'peek': '0%,30%,100%{transform:translate(0,0) rotate(0)}45%,80%{transform:translate(5px,4px) rotate(8deg)}',
    'salute': '0%,100%{transform:rotate(0)}10%{transform:rotate(-8deg)}20%,85%{transform:rotate(0)}',
    'twitch': '0%,100%{transform:rotate(0)}10%{transform:rotate(-6deg)}20%{transform:rotate(0)}',
    'beatA': '0%,40%,100%{transform:scale(1)}10%{transform:scale(1.12)}20%{transform:scale(.98)}30%{transform:scale(1.06)}',
    'bang': '0%,40%,100%{transform:scale(1);opacity:1}55%{transform:scale(.78);opacity:.75}70%{transform:scale(1.08);opacity:1}85%{transform:scale(1)}',
    'flashpop': '0%,55%,100%{transform:scale(1)}70%{transform:scale(1.3)}88%{transform:scale(.95)}',
    'starturn': '0%,100%{transform:rotate(-6deg) scale(1)}50%{transform:rotate(6deg) scale(1.05)}',
    'jolt': '0%,40%,100%{transform:translate(0,0)}5%{transform:translate(-2px,1px)}10%{transform:translate(2px,-1px)}'
            '15%{transform:translate(-1px,0)}20%{transform:translate(0,0)}',
    'flicker': '0%,40%,100%{opacity:1}6%,14%{opacity:.45}10%,18%{opacity:1}',
    'gifthop': '0%,50%,100%{transform:translateY(0) scale(1,1)}10%{transform:translateY(0) scale(1.04,.95)}'
               '25%{transform:translateY(-4px) scale(.98,1.03)}40%{transform:translateY(0) scale(1.03,.97)}',
    'bowwiggle': '0%,100%{transform:rotate(0) scale(1)}25%{transform:rotate(-7deg) scale(1.05)}75%{transform:rotate(7deg) scale(1.05)}',
    'peace': '0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}',
    'heartbeat': '0%,40%,100%{transform:scale(1)}12%{transform:scale(1.06)}24%{transform:scale(.99)}34%{transform:scale(1.04)}',
    'look2': '0%,10%,50%,60%,100%{transform:translateX(0)}20%,40%{transform:translateX(-2.4px)}70%,90%{transform:translateX(2.4px)}',
    'xspin': 'from{transform:rotate(0)}to{transform:rotate(360deg)}',
    'puzzled': '0%,100%{transform:rotate(0)}40%,70%{transform:rotate(-6deg)}',
    'twist': '0%,100%{transform:scale(1,1) rotate(0)}50%{transform:scale(.92,1.05) rotate(-6deg)}',
    'wow': '0%,40%,100%{transform:translateY(0) scale(1)}15%{transform:translateY(-3px) scale(1.02)}',
    'browfly': '0%,40%,100%{transform:translateY(0)}15%,30%{transform:translateY(-3px)}',
    'rollhead': '0%,100%{transform:rotate(-5deg)}50%{transform:rotate(5deg)}',
    'wail': '0%,100%{transform:scale(1,1)}50%{transform:scale(1.06,1.14)}',
    'tearroll': '0%{transform:translateY(-3px) scale(.5);opacity:0}20%{transform:translateY(0) scale(1);opacity:1}'
                '80%{transform:translateY(6px) scale(1);opacity:1}100%{transform:translateY(9px);opacity:0}',
    'zip': '0%,10%,100%{transform:translateX(0)}45%,60%{transform:translateX(-56px)}',
    'zipeyes': '0%,10%,100%{transform:translateX(0)}45%,60%{transform:translateX(-2.2px)}',
    'stomp': '0%,50%,100%{transform:translateY(0) rotate(0)}12%{transform:translateY(-2px) rotate(-3deg)}'
             '25%{transform:translateY(0) rotate(0)}37%{transform:translateY(-2px) rotate(3deg)}',
    'march': '0%,100%{transform:translateX(-3px)}25%{transform:translateX(-1px)}50%{transform:translateX(3px)}75%{transform:translateX(1px)}',
    'catbob': '0%,100%{transform:translateY(0) rotate(0)}25%{transform:translateY(-1.5px) rotate(-3deg)}75%{transform:translateY(-1.5px) rotate(3deg)}',
    'quiver': '0%,100%{transform:rotate(0)}25%{transform:rotate(1.5deg)}75%{transform:rotate(-1.5deg)}',
    'twirl': '0%{transform:rotate(0) scale(1)}50%{transform:rotate(180deg) scale(.9)}100%{transform:rotate(360deg) scale(1)}',
    'trailflick': '0%,100%{opacity:1}50%{opacity:.55}',
    'shimmerband': '0%,100%{transform:scale(1);opacity:1}50%{transform:scale(1.02);opacity:.75}',
    'raysturn': 'from{transform:rotate(0)}to{transform:rotate(60deg)}',     # the rays alternate long and short: 60° is a whole period
    'lifted': '0%,100%{transform:translateY(0) rotate(0)}40%,60%{transform:translateY(-3.5px) rotate(-3deg)}',
    'okrock': '0%,100%{transform:rotate(-4deg)}25%{transform:rotate(0) translateY(1px)}50%{transform:rotate(4deg)}75%{transform:rotate(0) translateY(1px)}',
    'jabdown': '0%,50%,100%{transform:translateY(0)}15%{transform:translateY(3px)}30%{transform:translateY(0)}40%{transform:translateY(3px)}',
    'kissmark': '0%,60%,100%{transform:scale(1,1)}20%{transform:scale(.9,1.08)}40%{transform:scale(1.04,.97)}',
})


# ---------------------------------------------------------------- batch 3

@rich('1f912')
def fever(s):  # 🤒 feverish: the thermometer wobbles and glows, the cheeks burn
    par = head(s, A('sway', 2.4), 'b', 2.4)
    feature(s, 'thermo', 'thermo', A('wobblet', 1.2), at_of(s, C('thermo')), par)
    feature(s, 'cheeks', 'cheek', A('cheekglow', 1.2), 'c', par)
    blink(s, par, 2.4)


@rich('1f920')
def cowboy(s):  # 🤠 howdy: the hat tips, a smile, a blink
    par = head(s, A('nod', 2.4), 'b', 2.4)
    feature(s, 'hat', 'hat', A('hattip', 2.4), lambda b: (b[2] - 12, b[3] - 6), par)
    feature(s, 'mouth', 'mouth', A('smile', 1.2), 'c', par)
    blink(s, par, 2.4)


@rich('1f62e', '1f62f')
def open_mouth(s):  # 😮 oh! the mouth opens wide, the eyes widen, the head jumps
    par = head(s, A('ohjump', 2.4), 'b', 2.4)
    feature(s, 'mouth', C('mouth', 'tongue'), A('mouthopen', 2.4), 'c', par)
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('pop', 2.4), 'c', par)


@rich('1fae3')
def peeking(s):  # 🫣 peeking: the hand slides away from the eye, then hides it again
    par = head(s, A('breathe', 2.4), 'b', 2.4, keep=('hand',))
    hands = lr(s, 'hand')
    if hands:
        s.group('peek', hands[-1][0], A('peek', 2.4), lambda b: ((b[0] + b[2]) / 2, b[3]))
    blink(s, par, 2.4)


@rich('1fae1')
def salute(s):  # 🫡 the hand snaps up to the forehead, the head stands straight
    par = head(s, A('nod', 2.4), 'b', 2.4, keep=())
    feature(s, 'hand', 'hand', A('salute', 2.4), lambda b: (b[0] + 6, b[3]), par)
    blink(s, par, 2.4)


@rich('1f63b')
def heart_eyes_cat(s):  # 😻 the heart eyes beat, the cat bobs
    s.loop = 1.2
    s.group('head', ALL, A('catbob', 1.2), 'b')
    s.each('h', C('heart'), A('beat', 1.2, 'ease-out'), 'c', 'head')
    feature(s, 'mouth', 'mouth', A('smile', .6), 'c', 'head')


@rich('1f495')
def two_hearts(s):  # 💕 the two hearts beat one after the other
    s.loop = 1.2
    s.each('h', C('heart'), A('beatA', 1.2, 'ease-out'), 'c', stagger=.3)


@rich('1f4a5')
def collision(s):  # 💥 boom! the blast bursts out, the flash in the middle pops
    s.loop = 1.2
    bursts = s.instances(C('burst'))
    for k, n in enumerate(bursts):
        last = k == len(bursts) - 1
        s.group(f'b{k}', inst('burst', n), A('flashpop' if last else 'bang', 1.2, 'ease-out', -.05 * k), (64, 63))
    s.group('gl', NOT(C('burst')), A('bang', 1.2, 'ease-out'), (64, 63))


@rich('2b50')
def star(s):  # ⭐ the star turns a little and twinkles, the shine glows
    s.loop = 2.4
    feature(s, 'glow', 'glow', A('glowp', 1.2), 'c', None)
    s.group('star', NOT(C('glow')), A('starturn', 2.4), at_of(s, C('star')))


@rich('26a1')
def zap(s):  # ⚡ the bolt strikes: a jolt and a flicker
    s.loop = 1.2
    s.group('bolt', ALL, A('jolt', 1.2, 'linear'), 'c')
    s.group('fl', ALL, A('flicker', 1.2, 'linear'), 'c', 'bolt')


@rich('1f381')
def gift(s):  # 🎁 the present hops, the bow wiggles
    s.loop = 1.2
    s.group('box', NOT(C('bow')) if False else ALL, A('gifthop', 1.2), 'b')
    feature(s, 'bow', 'bow', A('bowwiggle', 1.2), at_of(s, C('bow')), 'box')


@rich('270c')
def victory(s):  # ✌️ peace! the hand rocks from side to side
    s.loop = 1.2
    hand_move(s, 'peace', 1.2, 'b')


@rich('1faf6')
def heart_hands(s):  # 🫶 the hands in a heart, beating
    s.loop = 1.2
    s.group('hands', ALL, A('heartbeat', 1.2, 'ease-out'), 'c')


@rich('1f636')
def no_mouth(s):  # 😶 speechless: the eyes look from one side to the other, a blink
    par = head(s, None, 'b', 2.4)
    s.group('look', C('eye'), A('look2', 2.4), 'c')
    blink(s, 'look', 2.4)


@rich('1f635')
def dizzy_face(s):  # 😵 knocked out: the head wobbles, the X eyes spin
    par = head(s, A('woozy', 2.4), 'c', 2.4)
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'x{k}', sel, A('xspin', 1.2, 'linear'), 'c', par)
    feature(s, 'mouth', 'mouth', A('gasp', 1.2), 'c', par)


@rich('1f615', '1fae4')
def confused(s):  # 😕 puzzled: the head tilts, the eyes look up, the mouth twists
    par = head(s, A('puzzled', 2.4), 'b', 2.4)
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('glanceup', 2.4), 'c', par)
    feature(s, 'mouth', 'mouth', A('twist', 2.4), 'c', par)


@rich('1f632')
def astonished(s):  # 😲 wow! a jump, the brows fly up, the eyes and the mouth open wide
    par = head(s, A('wow', 2.4), 'b', 2.4)
    feature(s, 'brows', 'brow', A('browfly', 2.4), 'c', par)
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('pop', 2.4), 'c', par)
    feature(s, 'mouth', C('mouth', 'teeth', 'tongue'), A('mouthopen', 2.4), 'c', par)


@rich('1f630')
def anxious(s):  # 😰 anxious: a nervous tremble, the brows lift, a drop of cold sweat
    par = head(s, A('jitter', .4), 'b', 2.4, keep=('sweat', 'tear'))
    feature(s, 'brows', 'brow', A('browup', 2.4), 'c', par)
    s.each('sw', C('sweat', 'tear'), A('slide', 2.4), 'c')
    blink(s, par, 2.4)


@rich('1f629', '1f62b')
def weary(s):  # 😩 ugh: the head rolls from side to side, the mouth wails
    par = head(s, A('rollhead', 1.2), 'b', 1.2)
    feature(s, 'mouth', C('mouth', 'teeth', 'tongue'), A('wail', .6), 't', par)
    feature(s, 'eyes', 'eyec', A('squeeze', 1.2), 'c', par)


@rich('1f972')
def smiling_tear(s):  # 🥲 smiling through it: a tear rolls down, the smile trembles
    par = head(s, A('breathe', 2.4), 'b', 2.4, keep=('tear',))
    s.each('t', C('tear'), A('tearroll', 2.4, 'ease-in', -.48), 't')
    feature(s, 'mouth', 'mouth', A('mtremble', .4), 'c', par)
    blink(s, par, 2.4)


@rich('1f910')
def zipper(s):  # 🤐 the zipper slides open and shut, the eyes follow it
    par = head(s, None, 'b', 2.4)
    feature(s, 'slider', 'slider', A('zip', 2.4), 'c', None)
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('zipeyes', 2.4), 'c')


@rich('1f47f')
def angry_devil(s):  # 👿 stomping with rage, the brows press down, a grumble
    par = head(s, A('stomp', 1.2), 'b', 1.2)
    feature(s, 'brows', 'brow', A('browdown', .6), 'c', par)
    feature(s, 'mouth', 'mouth', A('mtremble', .4), 'c', par)


@rich('1f47e')
def invader(s):  # 👾 the pixel alien marches from side to side, step by step
    s.loop = 2.4
    s.group('inv', ALL, A('march', 2.4, 'steps(1)'), 'c')
    s.kf('march', '0%{transform:translateX(-2px)}25%{transform:translateX(0) translateY(-1px)}50%{transform:translateX(2px)}'
                  '75%{transform:translateX(0) translateY(-1px)}100%{transform:translateX(-2px)}')


@rich('1f639')
def cat_joy(s):  # 😹 the cat laughs to tears: the head bobs, the tears fly out
    par = head(s, A('laughshake', 1.2), 'b', 1.2, keep=('tear',))
    feature(s, 'eyes', 'eyec', A('squint', .6), 'c', par)
    feature(s, 'mouth', 'mouth', A('laugh', .6), 'c', par)
    for k, (sel, b) in enumerate(lr(s, 'tear')):
        side = -1 if k == 0 else 1
        s.group(f't{k}', sel, A(f'tf{k}', 1.2, 'ease-out', -.66), 'c')
        s.kf(f'tf{k}', tear_kf(-16 * side, -10, 0))


@rich('1f64a')
def speak_no_evil(s):  # 🙊 the hands pat the mouth shut, the eyes blink
    par = head(s, A('bob', 1.2), 'b', 1.2, keep=())
    for k, (sel, _) in enumerate(lr(s, 'hand')):
        s.group(f'hd{k}', sel, A('pat', .6, 'ease-in-out', -.3 * k), 'b', par)
    blink(s, par, 1.2)


@rich('1f498')
def cupid(s):  # 💘 the heart beats, the arrow quivers in it
    s.loop = 1.2
    s.group('all', ALL, A('quiver', .4), 'c')
    s.group('heart', C('heart'), A('beat', 1.2, 'ease-out'), 'c', 'all')


@rich('1f4ab')
def dizzy_star(s):  # 💫 the star twirls, its trail flickers
    s.loop = 2.4
    feature(s, 'star', 'star', A('twirl', 2.4, 'linear'), at_of(s, C('star')), None)
    feature(s, 'trail', 'trail', A('trailflick', 1.2), 'c', None)
    s.each('sp', C('sparkle'), A('twinkle', 1.2), 'c', stagger=.6)


@rich('1f4a4')
def zzz(s):  # 💤 the Zs float up one after the other
    s.loop = 2.4
    s.each('z', C('zzz'), A('zfloat', 2.4), 'c', stagger=.8)


@rich('1f308')
def rainbow(s):  # 🌈 the colours shimmer one after the other, the clouds bob
    s.loop = 2.4
    s.each('bd', C('band'), A('shimmerband', 2.4), (64, 98), stagger=.2)
    s.each('cl', C('cloud'), A('bob', 1.2), 'c', stagger=.6)


@rich('2600')
def sun(s):  # ☀️ the rays turn slowly, the sun glows
    s.loop = 4.8
    feature(s, 'glow', 'glow', A('glowp', 2.4), 'c', None)
    s.group('rays', C('rays'), A('raysturn', 4.8, 'linear'), (64, 64))
    feature(s, 'sun', 'sun', A('pulse', 2.4), 'c', None)


@rich('1f3c6')
def trophy(s):  # 🏆 the cup is lifted in triumph, the star twinkles, the shine glows
    s.loop = 2.4
    s.group('cup', ALL, A('lifted', 2.4), 'b')
    feature(s, 'star', 'star', A('twinkle', 1.2), 'c', 'cup')
    gleam(s, 2.4, .45, sel=NOT(C('star')), name='shine', parent='cup')


@rich('1f44c')
def ok_hand(s):  # 👌 okay! the hand rocks and nods
    s.loop = 1.2
    hand_move(s, 'okrock', 1.2, 'b')


@rich('1f44e')
def thumbs_down(s):  # 👎 boo: the thumb jabs down, twice
    s.loop = 1.2
    s.group('hand', NOT(C('cuff')) if s.has('cuff') else ALL, A('jabdown', 1.2), 'c')


@rich('1f48b')
def kiss_mark(s):  # 💋 the lips pucker up for a kiss
    s.loop = 1.2
    s.group('lips', ALL, A('kissmark', 1.2), 'c')


KF.update({
    'tighten': '0%,100%{transform:scale(1,1)}50%{transform:scale(.88,1)}',
    'slideeyes': '0%,20%,100%{transform:translateX(0)}40%,70%{transform:translateX(1.8px)}',
    'bubble': '0%,100%{transform:scale(1)}50%{transform:scale(.6)}',
    'dozenod': '0%,100%{transform:rotate(0) translateY(0)}60%{transform:rotate(3deg) translateY(1.5px)}75%{transform:rotate(0) translateY(-.5px)}',
    'throb': '0%,100%{transform:scale(1)}20%{transform:scale(1.04)}40%{transform:scale(1)}',
    'wince': '0%,100%{transform:scale(1,1)}20%{transform:scale(1,.8)}40%{transform:scale(1,1)}',
    'shiver': '0%,100%{transform:translateX(-.8px)}50%{transform:translateX(.8px)}',
    'sad': '0%,100%{transform:scale(1,1) translateY(0)}50%{transform:scale(1.04,.95) translateY(.8px)}',
    'no': '0%,100%{transform:translateX(0) rotate(0)}25%{transform:translateX(-1.5px) rotate(-3deg)}75%{transform:translateX(1.5px) rotate(3deg)}',
    'wobblem': '0%,100%{transform:scale(1,1)}25%{transform:scale(1.06,.94)}75%{transform:scale(.94,1.06)}',
    'sink': '0%,100%{transform:translateY(0)}50%{transform:translateY(1.6px)}',
    'monoclein': '0%,30%,100%{transform:scale(1) translate(0,0)}50%,75%{transform:scale(1.07) translate(-.8px,.6px)}',
    'twitchm': '0%,40%,60%,100%{transform:rotate(0) scaleX(1)}45%{transform:rotate(-4deg) scaleX(1.04)}55%{transform:rotate(4deg) scaleX(1.04)}',
    'patmouth': '0%,100%{transform:translateY(0)}50%{transform:translateY(-1.8px)}',
    'shakeall': '0%,100%{transform:translate(0,0) rotate(0)}25%{transform:translate(-1.2px,0) rotate(-2deg)}75%{transform:translate(1.2px,0) rotate(2deg)}',
    'linesflick': '0%,100%{opacity:1}50%{opacity:.6}',
    'fade': '0%,100%{opacity:1}50%{opacity:.65}',
    'catbob2': '0%,100%{transform:translateY(0) rotate(0)}50%{transform:translateY(-1.5px) rotate(2deg)}',
    'pawshake': '0%,100%{transform:rotate(-3deg)}50%{transform:rotate(3deg)}',
    'sing': '0%,100%{transform:scale(1,1)}50%{transform:scale(.85,1.15)}',
    'press2': '0%,100%{transform:translateX(0)}50%{transform:translateX(1.2px)}',
    'roar': '0%,30%,100%{transform:scale(1,1)}50%,70%{transform:scale(1.04,1.18)}',
    'sniff': '0%,100%{transform:rotate(0)}25%{transform:rotate(-3deg)}50%{transform:rotate(0)}75%{transform:rotate(-2deg)}',
    'drift3': '0%,100%{transform:translateX(-2px)}50%{transform:translateX(2px)}',
    'blow': '0%,20%,100%{transform:translate(0,0) scale(1);opacity:1}55%{transform:translate(4px,1px) scale(1.15);opacity:0}'
            '56%{transform:translate(0,0) scale(.5);opacity:0}',
    'droopeye': '0%,30%,100%{transform:scale(1,1)}60%,75%{transform:scale(1,.25)}',
    'bite': '0%,100%{transform:scale(1,1)}40%,60%{transform:scale(1.02,.96)}',
    'shakeh': '0%,100%{transform:translateX(0) rotate(0)}25%{transform:translateX(-3px) rotate(-4deg)}75%{transform:translateX(3px) rotate(4deg)}',
    'nodv': '0%,100%{transform:translateY(0) rotate(0)}25%{transform:translateY(2.5px) rotate(2deg)}75%{transform:translateY(-1.5px)}',
})


# ---------------------------------------------------------------- batch 4

@rich('1f617', '1f619')
def kissing(s):  # 😗 the lips pucker for a kiss, a blink
    par = head(s, A('bob', 1.2), 'b', 2.4)
    feature(s, 'mouth', 'mouth', A('pucker', 1.2), 'c', par)
    blink(s, par, 2.4)


@rich('1f61a')
def kissing_closed(s):  # 😚 a kiss with the eyes closed, the cheeks glow
    par = head(s, A('bob', 1.2), 'b', 1.2)
    feature(s, 'mouth', 'mouth', A('pucker', 1.2), 'c', par)
    feature(s, 'cheeks', 'cheek', A('cheekglow', 1.2), 'c', par)


@rich('1f611')
def expressionless(s):  # 😑 unimpressed: the head drops a little, the eyes slide, the mouth tightens
    par = head(s, A('sigh', 2.4), 'b', 2.4)
    feature(s, 'eyes', 'eyec', A('slideeyes', 2.4), 'c', par)
    feature(s, 'mouth', 'mouth', A('tighten', 2.4), 'c', par)


@rich('1f62a')
def sleepy(s):  # 😪 dozing off: the head nods, the bubble swells and shrinks
    par = head(s, A('dozenod', 2.4), 'b', 2.4)
    feature(s, 'bubble', 'bubble', A('bubble', 2.4), at_of(s, C('bubble')), par)


@rich('1f915')
def head_bandage(s):  # 🤕 ouch: the sore spot throbs, the head wobbles, the eyes wince
    par = head(s, A('wobble', 1.2), 'b', 1.2)
    feature(s, 'bandage', 'bandage', A('throb', 1.2), 'c', par)
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('wince', 1.2), 'c', par)


@rich('1f628', '1f627')
def fearful(s):  # 😨 scared: shaking, the brows fly up, the eyes widen, the mouth gasps
    par = head(s, A('shiver', .2), 'b', 1.2)
    feature(s, 'brows', 'brow', A('browfly', 1.2), 'c', par)
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('pop', 1.2), 'c', par)
    feature(s, 'mouth', C('mouth', 'teeth', 'tongue'), A('gasp', 1.2), 'c', par)


@rich('1f625')
def sad_relieved(s):  # 😥 phew, but sad: a sigh, the brows lift, a drop of sweat
    par = head(s, A('sigh', 2.4), 'b', 2.4, keep=('tear', 'sweat'))
    feature(s, 'brows', 'brow', A('browup', 2.4), 'c', par)
    s.each('sw', C('tear', 'sweat'), A('slide', 2.4), 'c')
    blink(s, par, 2.4)


@rich('1f616', '1f623')
def confounded(s):  # 😖 argh: the head shakes no, the eyes squeeze, the mouth wobbles
    par = head(s, A('no', .6), 'b', 1.2)
    feature(s, 'eyes', 'eyec', A('squeeze', .6), 'c', par)
    feature(s, 'mouth', 'mouth', A('wobblem', .6), 'c', par)


@rich('1f613')
def downcast_sweat(s):  # 😓 down, with a drop of cold sweat
    par = head(s, A('sink', 2.4), 'b', 2.4, keep=('tear', 'sweat'))
    s.each('sw', C('tear', 'sweat'), A('slide', 2.4), 'c')
    feature(s, 'mouth', 'mouth', A('sad', 2.4), 'c', par)


@rich('1f641', '2639', '1f61e', '1f61f')
def frowning(s):  # 🙁 a little sigh: the head sinks, the frown deepens, a blink
    par = head(s, A('sigh', 2.4), 'b', 2.4)
    feature(s, 'mouth', 'mouth', A('sad', 2.4), 'c', par)
    blink(s, par, 2.4)


@rich('1f626')
def frowning_open(s):  # 😦 uh-oh: the mouth drops open, the brows lift
    par = head(s, A('sink', 2.4), 'b', 2.4)
    feature(s, 'mouth', C('mouth', 'tongue'), A('gasp', 2.4), 'c', par)
    feature(s, 'brows', 'brow', A('browup', 2.4), 'c', par)
    blink(s, par, 2.4)


@rich('1f9d0')
def monocle(s):  # 🧐 inspecting: the brow goes up, the monocle leans in and glints
    par = head(s, A('leanback', 2.4), 'b', 2.4)
    feature(s, 'monocle', 'monocle', A('monoclein', 2.4), at_of(s, C('monocle')), par)
    brows = lr(s, 'brow')
    if brows:
        s.group('brow', brows[-1][0], A('browup', 2.4), 'c', par)
    gleam(s, 2.4, .5, sel=C('monocle'), name='mono', parent='monocle')


@rich('1f978')
def disguised(s):  # 🥸 in disguise: the moustache twitches, the brows waggle, the glasses bob
    par = head(s, A('bob', 1.2), 'b', 1.2)
    feature(s, 'disguise', 'disguise', A('waggle', 1.2), 'c', par)
    feature(s, 'stache', 'stache', A('twitchm', 1.2), at_of(s, C('stache')), par)


@rich('1fae2')
def hand_over_mouth(s):  # 🫢 oh my! the brows fly up, the eyes widen, the hand pats the mouth
    par = head(s, A('ohjump', 2.4), 'b', 2.4, keep=())
    feature(s, 'brows', 'brow', A('browfly', 2.4), 'c', par)
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('pop', 2.4), 'c', par)
    feature(s, 'hand', 'hand', A('patmouth', .6), 'b', par)


@rich('1fae8')
def shaking(s):  # 🫨 shaking all over, the lines flicker
    s.loop = 1.2
    s.group('head', NOT(C('lines')), A('shakeall', .2), 'c')
    s.each('ln', C('lines'), A('linesflick', .4), 'c', stagger=.2)


@rich('1fae5')
def dotted_face(s):  # 🫥 fading away: the face fades in and out, the eyes blink
    s.loop = 2.4
    s.group('face', ALL, A('fade', 2.4), 'c')
    blink(s, 'face', 2.4)


@rich('1f63a', '1f638')
def grinning_cat(s):  # 😺 a happy cat: a bob, the grin laughs, a blink
    s.loop = 1.2
    s.group('head', ALL, A('catbob', 1.2), 'b')
    feature(s, 'mouth', 'mouth', A('laugh', .6), 'c', 'head')
    blink(s, 'head', 1.2)


@rich('1f63c')
def smirk_cat(s):  # 😼 a sly cat: a glance to the side, the smirk grows
    s.loop = 2.4
    s.group('head', ALL, A('tilt', 2.4), 'b')
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('eyeside', 2.4), 'c', 'head')
    feature(s, 'mouth', 'mouth', A('smirk', 2.4), 'c', 'head')


@rich('1f63d')
def kissing_cat(s):  # 😽 a kiss from the cat, the cheeks glow
    s.loop = 1.2
    s.group('head', ALL, A('catbob2', 1.2), 'b')
    feature(s, 'mouth', 'mouth', A('pucker', 1.2), 'c', 'head')
    feature(s, 'cheeks', 'cheek', A('cheekglow', 1.2), 'c', 'head')


@rich('1f640')
def weary_cat(s):  # 🙀 a scared cat: shaking, eyes wide, mouth open, the paws on the cheeks
    s.loop = 1.2
    s.group('head', ALL, A('shiver', .2), 'c')
    feature(s, 'mouth', C('mouth', 'tongue'), A('gasp', 1.2), 'c', 'head')
    for k, (sel, _) in enumerate(lr(s, 'paw')):
        s.group(f'pw{k}', sel, A('pawshake', .4, 'ease-in-out', -.2 * k), 'b', 'head')


@rich('1f63f')
def crying_cat(s):  # 😿 a sad cat: a tear rolls down, the head sinks
    s.loop = 2.4
    s.group('head', NOT(C('tear')), A('sink', 2.4), 'b')
    s.each('t', C('tear'), A('tearroll', 2.4, 'ease-in', -.48), 't', stagger=.6)


@rich('1f63e')
def pouting_cat(s):  # 😾 a sulky cat: the head turns away a little, the mouth pouts
    s.loop = 2.4
    s.group('head', ALL, A('puzzled', 2.4), 'b')
    feature(s, 'mouth', 'mouth', A('pucker', 1.2), 'c', 'head')


@rich('1f649')
def hear_no_evil(s):  # 🙉 la la la: the hands press on the ears, the head bobs, the mouth sings "oo"
    s.loop = 1.2
    s.group('head', ALL, A('catbob', 1.2), 'b')
    for k, (sel, _) in enumerate(lr(s, 'hand')):
        d = 1 if k == 0 else -1
        s.group(f'hd{k}', sel, A(f'press{k}', .6), 'c', 'head')
        s.kf(f'press{k}', f'0%,100%{{transform:translateX(0)}}50%{{transform:translateX({1.4 * d}px)}}')
    feature(s, 'mouth', 'mouth', A('sing', .6), 'c', 'head')


@rich('1f435')
def monkey_face(s):  # 🐵 a curious monkey: the head tilts, a blink
    s.loop = 2.4
    s.group('head', ALL, A('tilt', 2.4), 'b')
    blink(s, 'head', 2.4)


@rich('1f479')
def ogre(s):  # 👹 a roar: the jaws open wide, the brows press down, the head shakes
    par = head(s, A('shiver', .4), 'b', 1.2, keep=())
    feature(s, 'mouth', C('mouth', 'teeth'), A('roar', 1.2), 't', par)
    feature(s, 'brows', 'brow', A('browdown', .6), 'c', par)


@rich('1f47a')
def goblin(s):  # 👺 the long nose sniffs up and down, a growl
    par = head(s, A('shiver', .4), 'b', 1.2, keep=())
    feature(s, 'nose', 'nose', A('sniff', 1.2), at_of(s, C('nose')), par)


@rich('1f636-200d-1f32b')
def face_in_clouds(s):  # 😶‍🌫️ lost in the clouds: they drift past, the eyes blink
    par = head(s, None, 'b', 2.4)
    s.each('cl', C('puff'), A('drift3', 2.4), 'c', stagger=.8)
    blink(s, None, 2.4)


@rich('1f62e-200d-1f4a8')
def exhaling(s):  # 😮‍💨 phew: the lips pucker and a puff of air blows out
    par = head(s, A('sigh', 2.4), 'b', 2.4, keep=('puff',))
    feature(s, 'mouth', 'mouth', A('pucker', 2.4), 'c', par)
    s.each('pf', C('puff'), A('blow', 2.4, 'ease-out'), 'c')


@rich('1f635-200d-1f4ab')
def spiral_eyes(s):  # 😵‍💫 so dizzy: the spirals in the eyes spin, the head wobbles
    par = head(s, A('woozy', 2.4), 'c', 2.4)
    for k, (sel, _) in enumerate(lr(s, 'spiral')):
        s.group(f'sp{k}', sel, A('xspin', 1.2, 'linear', alt=False), 'c', par)
    feature(s, 'mouth', 'mouth', A('wobblem', 1.2), 'c', par)


@rich('1fae9')
def bags_eyes(s):  # 🫩 so tired: the heavy eyelids droop and close, the head sways
    par = head(s, A('sway', 2.4), 'b', 2.4)
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('droopeye', 2.4), 'c', par)


@rich('1fae6')
def biting_lip(s):  # 🫦 the teeth bite down on the lower lip, which squishes under them
    s.loop = 1.2
    s.group('lips', ALL, A('bite', 1.2), 'c')


@rich('1f642-200d-2194')
def head_shake(s):  # 🙂‍↔️ no no: the head shakes from side to side, the lines flash
    par = head(s, A('shakeh', .6), 'b', 1.2, keep=('lines',))
    s.each('ln', C('lines'), A('linesflick', .6), 'c', stagger=.3)


@rich('1f642-200d-2195')
def head_nod(s):  # 🙂‍↕️ yes yes: the head nods, the lines flash
    par = head(s, A('nodv', .6), 'b', 1.2, keep=('lines',))
    s.each('ln', C('lines'), A('linesflick', .6), 'c', stagger=.3)


KF.update({
    'grow': '0%,100%{transform:scale(1)}50%{transform:scale(1.08)}',
    'innergrow': '0%,100%{transform:scale(1)}50%{transform:scale(.9)}',
    'throbl': '0%,40%,100%{transform:scale(1);opacity:1}15%{transform:scale(1.08);opacity:.7}',
    'orbit': '0%,100%{transform:rotate(0)}50%{transform:rotate(8deg)}',
    'dotbounce': '0%,40%,100%{transform:translateY(0) scale(1,1)}15%{transform:translateY(-3px) scale(.95,1.05)}30%{transform:translateY(0) scale(1.08,.92)}',
    'lick': '0%,100%{transform:scale(1,1) skewX(0)}33%{transform:scale(.95,1.06) skewX(-3deg)}66%{transform:scale(1.04,.95) skewX(3deg)}',
    'softbeat': '0%,100%{transform:scale(1)}30%{transform:scale(1.04)}60%{transform:scale(.99)}',
    'wiggle': '0%,100%{transform:rotate(0)}25%{transform:rotate(-3deg)}75%{transform:rotate(3deg)}',
    'dropwob': '0%,100%{transform:scale(1,1)}25%{transform:scale(1.06,.94)}50%{transform:scale(.96,1.04)}75%{transform:scale(1.02,.98)}',
    'streak': '0%,100%{transform:translateX(0);opacity:1}50%{transform:translateX(-3px);opacity:.6}',
    'puffswell': '0%,100%{transform:scale(1)}50%{transform:scale(1.06)}',
    'swayS': '0%,100%{transform:rotate(-3deg)}50%{transform:rotate(3deg)}',
    'bop': '0%,100%{transform:translateY(0) rotate(0)}25%{transform:translateY(-2.5px) rotate(-4deg)}50%{transform:translateY(0) rotate(0)}75%{transform:translateY(-2.5px) rotate(4deg)}',
    'slowturn': 'from{transform:rotate(0)}to{transform:rotate(60deg)}',
    'rock': '0%,100%{transform:rotate(-5deg)}50%{transform:rotate(5deg)}',
    'drift4': '0%,100%{transform:translateX(-2px)}50%{transform:translateX(2px)}',
    'rumble': '0%,100%{transform:translate(0,0)}25%{transform:translate(-.8px,.4px)}50%{transform:translate(.8px,0)}75%{transform:translate(-.4px,-.4px)}',
    'flash': '0%,10%,22%,100%{opacity:1}5%,16%{opacity:.25}',
    'surge': '0%,100%{transform:scale(1,1) skewX(0)}50%{transform:scale(1.02,1.04) skewX(-3deg)}',
    'flutterleaf': '0%,100%{transform:rotate(-6deg) scale(1,1)}25%{transform:rotate(0) scale(.96,1)}50%{transform:rotate(6deg) scale(1,1)}75%{transform:rotate(0) scale(.96,1)}',
    'hopP': '0%,50%,100%{transform:translateY(0) scale(1,1)}10%{transform:scale(1.04,.95)}25%{transform:translateY(-4px) scale(.98,1.03)}40%{transform:scale(1.03,.97)}',
    'flick': '0%,100%{opacity:1}20%{opacity:.7}40%{opacity:.95}60%{opacity:.6}80%{opacity:.9}',
    'baublelight': '0%,70%,100%{opacity:1;transform:scale(1)}85%{opacity:.6;transform:scale(1.25)}',
    'boom': '0%,70%,100%{transform:scale(1);opacity:1}76%{transform:scale(.4);opacity:0}84%{transform:scale(.7);opacity:1}93%{transform:scale(1.05);opacity:1}',
    'halfopen0': '0%,100%{transform:rotate(0)}50%{transform:rotate(8deg)}',
    'halfopen1': '0%,100%{transform:rotate(0)}50%{transform:rotate(-8deg)}',
    'flap2': '0%,100%{transform:scale(1,1)}50%{transform:scale(1.05,.94)}',
    'veinthrob': '0%,100%{transform:scale(1)}20%{transform:scale(1.12)}40%{transform:scale(.96)}60%{transform:scale(1.04)}',
    'typing': '0%,60%,100%{transform:translateY(0)}20%{transform:translateY(-4px)}40%{transform:translateY(0)}',
    'bubblepop': '0%,100%{transform:scale(1)}25%{transform:scale(.6)}50%{transform:scale(1.12)}65%{transform:scale(1)}',
})


# ---------------------------------------------------------------- batch 5

@rich('1f9e1', '1f49b', '1f49a', '1f499', '1fa75', '1f49c', '1f90e', '1f5a4', '1fa76', '1f90d', '1fa77')
def coloured_heart(s):  # 🧡 beating, like the red heart
    s.loop = 1.2
    s.group('beat', ALL, A('beat', 1.2, 'ease-out'), (64, 70))


@rich('1f497')
def growing_heart(s):  # 💗 the heart inside grows and shrinks, the heart outside beats
    s.loop = 1.2
    s.group('beat', ALL, A('beat', 1.2, 'ease-out'), (64, 70))
    feature(s, 'inner', 'inner', A('innergrow', 1.2), at_of(s, C('inner')), 'beat')


@rich('1f493')
def beating_heart(s):  # 💓 thump-thump: the heart beats, the lines throb
    s.loop = 1.2
    s.group('beat', NOT(C('lines')), A('beat', 1.2, 'ease-out'), (64, 66))
    for k, (sel, _) in enumerate(lr(s, 'lines')):
        s.group(f'ln{k}', sel, A('throbl', 1.2, 'ease-out'), (64, 64))


@rich('1f49e')
def revolving_hearts(s):  # 💞 the two hearts beat one after the other, the trail turns a little
    s.loop = 2.4
    s.group('orb', ALL, A('orbit', 2.4), (64, 64))
    s.each('h', C('heart'), A('beat', 1.2, 'ease-out'), 'c', 'orb', stagger=.6)


@rich('1f49d')
def heart_ribbon(s):  # 💝 the gift heart beats, the bow wiggles
    s.loop = 1.2
    s.group('beat', ALL, A('beat', 1.2, 'ease-out'), (64, 70))
    feature(s, 'bow', 'bow', A('bowwiggle', 1.2), at_of(s, C('bow')), 'beat')


@rich('2763')
def heart_exclamation(s):  # ❣️ the heart beats, the dot bounces
    s.loop = 1.2
    s.group('beat', NOT(C('dot')), A('beat', 1.2, 'ease-out'), (64, 48))
    feature(s, 'dot', 'dot', A('dotbounce', 1.2, 'ease-out', -.6), 'b', None)


@rich('2764-200d-1f525')
def heart_on_fire(s):  # ❤️‍🔥 the flames lick up, the heart beats
    s.loop = 1.2
    each_at(s, 'fl', 'flame', A('flickA', .6), stagger=.2)
    s.group('beat', C('heart'), A('beat', 1.2, 'ease-out'), (64, 86))


@rich('2764-200d-1fa79')
def mending_heart(s):  # ❤️‍🩹 the bandaged heart beats softly, healing
    s.loop = 2.4
    s.group('beat', ALL, A('softbeat', 1.2), (64, 70))


@rich('1f48c')
def love_letter(s):  # 💌 the envelope wiggles, the heart seal beats
    s.loop = 1.2
    s.group('env', ALL, A('wiggle', 1.2), 'b')
    s.group('seal', C('heart'), A('beat', 1.2, 'ease-out'), 'c', 'env')


@rich('1f49f')
def heart_decoration(s):  # 💟 the heart in the square beats, the square glows
    s.loop = 2.4
    s.group('beat', C('heart'), A('beat', 1.2, 'ease-out'), 'c')
    gleam(s, 2.4, .35, sel=NOT(C('heart')), name='tile')


@rich('1f4a6')
def droplets(s):  # 💦 the drops wobble one after the other
    s.loop = 1.2
    s.each('d', C('tear'), A('dropwob', 1.2), 'c', stagger=.4)


@rich('1f4a8')
def dash(s):  # 💨 whoosh: the lines streak, the puff swells
    s.loop = 1.2
    s.each('sp', C('speed'), A('streak', .6), at_of(s, C('speed')), stagger=.2)
    s.each('pf', C('puff'), A('puffswell', 1.2), 'c', stagger=.3)


@rich('1f31f')
def glowing_star(s):  # 🌟 the star glows, the halo pulses, the sparkles twinkle
    s.loop = 2.4
    feature(s, 'glow', 'glow', A('glowp', 1.2), 'c', None)
    feature(s, 'rays', 'rays', A('raysturn16', 4.8, 'linear'), (64, 66), None)
    s.kf('raysturn16', 'from{transform:rotate(0)}to{transform:rotate(45deg)}')    # 16 rays, alternating: 45° a period
    s.loop = 4.8
    feature(s, 'star', 'star', A('pulse', 1.2), at_of(s, C('star')), None)
    s.each('sp', C('sparkle'), A('twinkle', 1.2), 'c', stagger=.3)


@rich('1f38a')
def confetti_ball(s):  # 🎊 the ball's two halves open and close, the streamers sway, the confetti flutters
    s.loop = 2.4
    for k, (sel, b) in enumerate(lr(s, 'half')):
        s.group(f'hf{k}', sel, A(f'halfopen{k}', 2.4), (64, 26))
    s.each('st', C('streamer'), A('swayS', 1.2), at_of(s, C('streamer')), stagger=.3)
    s.each('cf', C('confetti'), A('wobble', .6), 'c', stagger=.1)


@rich('1f3b6', '1f3b5')
def notes(s):  # 🎶 the notes bop to the beat
    s.loop = 1.2
    s.group('n', ALL, A('bop', 1.2), 'b')


@rich('2744')
def snowflake(s):  # ❄️ the snowflake turns slowly
    s.loop = 4.8
    s.group('f', ALL, A('slowturn', 4.8, 'linear'), (64, 64))
    s.kf('slowturn', 'from{transform:rotate(0)}to{transform:rotate(60deg)}')


@rich('1f340')
def clover(s):  # 🍀 the leaves turn a little in the wind
    s.loop = 2.4
    s.group('all', ALL, A('sway', 2.4), 'b')
    each_at(s, 'lf', 'leaf', A('leaf', 1.2), 'all', stagger=.3)


@rich('1f319')
def crescent(s):  # 🌙 the moon rocks gently, its shine glows
    s.loop = 2.4
    s.group('moon', ALL, A('rock', 2.4), 'c')
    gleam(s, 2.4, .4, name='shine', parent='moon')


@rich('2601')
def cloud(s):  # ☁️ the cloud drifts and puffs
    s.loop = 2.4
    s.group('cl', ALL, A('drift4', 2.4), 'c')
    s.group('puff', ALL, A('puffswell', 1.2), 'c', 'cl')


@rich('26c5')
def sun_cloud(s):  # ⛅ the sun's rays turn behind the drifting cloud
    s.loop = 4.8
    s.group('rays', C('rays'), A('raysturn', 4.8, 'linear'), at_of(s, C('sun')))
    s.group('cloud', C('cloud'), A('drift4', 2.4), 'c')


@rich('26c8')
def storm(s):  # ⛈️ the storm: the cloud rumbles, the rain falls, the lightning flashes
    s.loop = 1.2
    s.group('cloud', C('cloud'), A('rumble', .4), 'c')
    s.each('r', C('drop'), A('rain', .6, 'linear'), 'c', stagger=.2)
    feature(s, 'bolt', 'bolt', A('flash', 1.2, 'linear'), 'c', None)


@rich('1f30a')
def wave(s):  # 🌊 the wave surges: it leans forward and back
    s.loop = 2.4
    s.group('w', ALL, A('surge', 2.4), 'b')


@rich('1f4a7')
def droplet(s):  # 💧 the drop wobbles, its shine glows
    s.loop = 2.4
    s.group('d', ALL, A('dropwob', 1.2), 'b')
    gleam(s, 2.4, .4, name='shine', parent='d')


@rich('1f338')
def blossom(s):  # 🌸 the flower sways in the breeze, the petals bloom
    s.loop = 2.4
    s.group('all', ALL, A('sway', 2.4), 'b')
    living_parts(s, 'all')


@rich('1f341')
def maple(s):  # 🍁 the leaf flutters in the wind
    s.loop = 2.4
    s.group('lf', ALL, A('flutterleaf', 2.4), 'b')


@rich('1f383')
def pumpkin(s):  # 🎃 the jack-o'-lantern hops, the light inside flickers
    s.loop = 1.2
    s.group('p', ALL, A('hopP', 1.2), 'b')
    feature(s, 'glow', 'glow', A('flick', .6, 'linear'), 'c', 'p')


@rich('1f384')
def xmas_tree(s):  # 🎄 the baubles light up one after the other, the star twinkles
    s.loop = 2.4
    s.each('b', C('bauble'), A('baublelight', 2.4), 'c', stagger=.3)
    feature(s, 'star', 'star', A('pulse', 1.2), at_of(s, C('star')), None)


@rich('1f386')
def fireworks(s):  # 🎆 the fireworks burst one after the other, the stars twinkle
    s.loop = 2.4
    bursts = s.instances(C('burst'))
    for k, n in enumerate(bursts):
        s.group(f'bu{k}', inst('burst', n), A('boom', 2.4, 'ease-out', -.8 * k), at_of(s, inst('burst', n)))
    s.each('sp', C('sparkle'), A('twinkle', 1.2), 'c', stagger=.3)


@rich('1f380')
def ribbon(s):  # 🎀 the bow flaps, the tails sway
    s.loop = 1.2
    s.group('bow', ALL, A('flap2', 1.2), (64, 52))
    s.group('sw', ALL, A('wiggle', 1.2), (64, 52), 'bow')


@rich('1f4a2')
def anger(s):  # 💢 the anger mark throbs
    s.loop = 1.2
    s.group('all', ALL, A('veinthrob', 1.2, 'ease-out'), (64, 64))


@rich('1f4ac')
def speech(s):  # 💬 typing: the dots bounce one after the other
    s.loop = 1.2
    s.each('d', C('dot'), A('typing', 1.2), 'c', stagger=.15)


@rich('1f4ad')
def thought(s):  # 💭 a thought comes: the bubbles pop up one after the other, then the cloud puffs
    s.loop = 2.4
    bubbles = lr(s, 'bubble')
    for k, (sel, _) in enumerate(sorted(bubbles, key=lambda sb: -sb[1][3])):
        s.group(f'bb{k}', sel, A('bubblepop', 2.4, 'ease-out', -.3 * (1 - k)), 'c')
    feature(s, 'cloud', 'cloud', A('puffswell', 2.4), 'b', None)


KF.update({
    'bang2': '0%,50%,100%{transform:rotate(0)}20%{transform:rotate(-7deg)}70%{transform:rotate(-7deg)}',
    'hangloose': '0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}',
    'punch': '0%,40%,100%{transform:scale(1)}15%{transform:scale(1.12)}',
    'moonrock': '0%,100%{transform:rotate(-4deg)}50%{transform:rotate(4deg)}',
    'twitchear': '0%,80%,100%{transform:rotate(0)}85%{transform:rotate(-6deg)}90%{transform:rotate(3deg)}',
    'nosewig': '0%,100%{transform:translateY(0)}25%{transform:translateY(-.8px)}75%{transform:translateY(.8px)}',
    'roll2': '0%,100%{transform:rotate(-4deg) translateX(-1px)}50%{transform:rotate(4deg) translateX(1px)}',
    'ribbit': '0%,60%,100%{transform:scale(1,1)}20%{transform:scale(1.06,.93)}40%{transform:scale(.98,1.03)}',
    'waddle': '0%,100%{transform:rotate(-5deg)}50%{transform:rotate(5deg)}',
    'hover': '0%,100%{transform:translateY(1.5px)}50%{transform:translateY(-1.5px)}',
    'kpop': '0%,70%,100%{transform:translateY(0) scale(1)}80%{transform:translateY(-4px) scale(1.08)}90%{transform:translateY(0) scale(.96)}',
    'boing2': '0%,100%{transform:translateY(0) scale(1,1)}15%{transform:translateY(0) scale(1.08,.9)}45%{transform:translateY(-4px) scale(.96,1.04)}75%{transform:translateY(0) scale(1.03,.97)}',
    'clinkL': '0%,30%,100%{transform:rotate(0)}15%{transform:rotate(4deg)}',
    'clinkR': '0%,30%,100%{transform:rotate(0)}15%{transform:rotate(-4deg)}',
    'clinkflash': '0%,10%,100%{transform:scale(1);opacity:1}20%{transform:scale(1.15);opacity:.7}40%{transform:scale(1);opacity:1}',
    'rumble2': '0%,50%,100%{transform:translate(0,0) rotate(0)}10%{transform:translate(-1px,0) rotate(-1.5deg)}20%{transform:translate(1px,0) rotate(1.5deg)}30%{transform:translate(-1px,0) rotate(-1deg)}40%{transform:translate(.5px,0) rotate(.5deg)}',
    'rattle': '0%,60%,100%{transform:translateY(0) rotate(0)}15%{transform:translateY(-3px) rotate(-8deg)}30%{transform:translateY(0) rotate(4deg)}45%{transform:translateY(-1.5px) rotate(-3deg)}',
    'ballbounce': '0%,100%{transform:translateY(0) scale(1.04,.95) rotate(0)}10%{transform:translateY(0) scale(1,1) rotate(10deg)}50%{transform:translateY(-6px) scale(.98,1.02) rotate(40deg)}90%{transform:translateY(0) scale(1,1) rotate(70deg)}',
    'strum': '0%,100%{transform:rotate(-4deg)}50%{transform:rotate(4deg)}',
    'micsway': '0%,100%{transform:rotate(-5deg)}50%{transform:rotate(5deg)}',
    'bass': '0%,50%,100%{transform:scale(1)}10%{transform:scale(1.05)}60%{transform:scale(1.03)}',
    'bagjump': '0%,50%,100%{transform:translateY(0) scale(1,1)}10%{transform:scale(1.05,.94)}25%{transform:translateY(-4px) scale(.97,1.03)}40%{transform:scale(1.03,.97)}',
    'wandwave': '0%,100%{transform:rotate(-8deg)}50%{transform:rotate(6deg)}',
    'streakS': '0%,100%{transform:translate(0,0)}50%{transform:translate(-3px,3px)}',
    'ringtilt': '0%,100%{transform:rotate(-4deg) translateY(1px)}50%{transform:rotate(4deg) translateY(-1.5px)}',
    'pinch': '0%,100%{transform:translateY(0) rotate(0)}25%{transform:translateY(-3px) rotate(-3deg)}50%{transform:translateY(0) rotate(0)}75%{transform:translateY(-3px) rotate(-3deg)}',
    'spock': '0%,100%{transform:rotate(-5deg)}50%{transform:rotate(5deg)}',
    'offer': '0%,100%{transform:translateY(0)}50%{transform:translateY(-3px)}',
    'thunk': '0%,60%,100%{transform:rotate(0)}65%{transform:rotate(2deg)}70%{transform:rotate(-2deg)}75%{transform:rotate(1deg)}80%{transform:rotate(0)}',
    'dartin': '0%,55%,100%{transform:translate(0,0)}56%{transform:translate(14px,-14px)}62%{transform:translate(0,0)}',
    'gemrock': '0%,100%{transform:rotate(-3deg)}50%{transform:rotate(3deg)}',
    'tick': '0%,60%,100%{transform:scale(1)}70%{transform:scale(1.15)}80%{transform:scale(.95)}90%{transform:scale(1.02)}',
    'crossno': '0%,50%,100%{transform:rotate(0)}10%{transform:rotate(-8deg)}20%{transform:rotate(8deg)}30%{transform:rotate(-5deg)}40%{transform:rotate(3deg)}',
    'fistpump': '0%,60%,100%{transform:translateY(0)}25%{transform:translateY(-5px)}',
    'hi': '0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}',
    'shakeud': '0%,100%{transform:translateY(0)}25%{transform:translateY(-3px)}75%{transform:translateY(3px)}',
})


# ---------------------------------------------------------------- batch 6

@rich('1f918')
def rock_on(s):  # 🤘 rock on: the hand bangs to the beat
    s.loop = 1.2
    hand_move(s, 'bang2', .6)


@rich('1f919')
def call_me(s):  # 🤙 hang loose: the hand shakes
    s.loop = 1.2
    hand_move(s, 'hangloose', .4)


@rich('1f44a')
def fist_bump(s):  # 👊 pow: the fist punches forward
    s.loop = 1.2
    s.group('fist', ALL, A('punch', 1.2, 'ease-out'), 'c')


@rich('1f31d')
def full_moon_face(s):  # 🌝 the full moon glows and smiles, rocking gently
    s.loop = 2.4
    s.group('head', ALL, A('moonrock', 2.4), 'c')
    feature(s, 'mouth', 'mouth', A('smile', 1.2), 'c', 'head')
    feature(s, 'cheeks', 'cheek', A('cheekglow', 1.2), 'c', 'head')


@rich('1f31a')
def new_moon_face(s):  # 🌚 the dark moon glances sideways with a sly look
    s.loop = 2.4
    s.group('head', ALL, A('tilt', 2.4), 'c')
    feature(s, 'mouth', 'mouth', A('smirk', 2.4), 'c', 'head')


@rich('1f31e')
def sun_face(s):  # 🌞 the sun smiles, its rays turn
    s.loop = 4.8
    s.group('rays', C('rays'), A('raysturn', 4.8, 'linear'), at_of(s, C('sun')))
    feature(s, 'mouth', 'mouth', A('smile', 1.2), 'c', None)
    feature(s, 'cheeks', 'cheek', A('cheekglow', 1.2), 'c', None)


@rich('1f31b', '1f31c')
def quarter_moon_face(s):  # 🌛 the moon rocks in its sleep
    s.loop = 2.4
    s.group('head', ALL, A('moonrock', 2.4), 'c')
    feature(s, 'mouth', 'mouth', A('snore', 2.4), 'c', 'head')


def animal_head(s, kf, dur=2.4, loop=2.4):
    s.loop = loop
    s.group('head', ALL, A(kf, dur), 'b')
    blink(s, 'head', loop)


@rich('1f431')
def cat_face(s):  # 🐱 a slow blink, the head tilts
    animal_head(s, 'tilt')


@rich('1f430')
def rabbit_face(s):  # 🐰 the nose wiggles, a blink, the head bobs
    animal_head(s, 'bob', 1.2)
    feature(s, 'whisker', 'whisker', A('nosewig', .4), 'c', 'head')


@rich('1f98a')
def fox_face(s):  # 🦊 a sly fox: the head tilts, a blink
    animal_head(s, 'puzzled')


@rich('1f43c')
def panda_face(s):  # 🐼 a sleepy panda: the head rolls, a blink
    animal_head(s, 'roll2')


@rich('1f438')
def frog_face(s):  # 🐸 ribbit: the body squashes
    s.loop = 1.2
    s.group('f', ALL, A('ribbit', 1.2), 'b')


@rich('1f427')
def penguin(s):  # 🐧 waddle waddle: the penguin rocks
    animal_head(s, 'waddle', 1.2)


@rich('1f984')
def unicorn(s):  # 🦄 the head nods proudly, a blink, the horn glints
    animal_head(s, 'nod')
    living_parts(s, 'head')


@rich('1f41d')
def bee(s):  # 🐝 buzz: the wings beat fast, the bee hovers
    s.loop = 1.2
    s.group('bee', ALL, A('hover', 1.2), 'c')
    living_parts(s, 'bee')


@rich('1f419')
def octopus(s):  # 🐙 the head bobs, a blink, the body sways
    animal_head(s, 'wobble', 1.2)


@rich('1f37f')
def popcorn(s):  # 🍿 pop pop: the kernels jump one after the other
    s.loop = 2.4
    s.each('k', C('kernel'), A('kpop', 2.4, 'ease-out'), 'b', stagger=.2)


@rich('1f369')
def doughnut(s):  # 🍩 boing: the doughnut bounces and squashes
    s.loop = 1.2
    s.group('d', ALL, A('boing2', 1.2), 'b')


@rich('1f942')
def clinking(s):  # 🥂 cheers! the glasses swing in and clink, the sparkle flashes
    s.loop = 1.2
    for k, (sel, b) in enumerate(lr(s, 'glass')):
        s.group(f'g{k}', sel, A('clinkL' if k == 0 else 'clinkR', 1.2), at_of(s, sel, 'b'))
    s.group('clink', NOT(C('glass')), A('clinkflash', 1.2, 'ease-out'), (64, 20))


@rich('1f3ae')
def game_controller(s):  # 🎮 game on: the controller rumbles
    s.loop = 1.2
    s.group('c', ALL, A('rumble2', 1.2, 'linear'), 'c')


@rich('1f3b2')
def die(s):  # 🎲 the die rattles and hops
    s.loop = 1.2
    s.group('d', ALL, A('rattle', 1.2), 'b')


@rich('1f3c0', '26bd')
def ball(s):  # 🏀 the ball bounces and spins
    s.loop = 1.2
    s.group('b', ALL, A('boing2', 1.2), 'b')


@rich('1f3b8')
def guitar(s):  # 🎸 strum: the guitar rocks to the beat
    s.loop = 1.2
    s.group('g', ALL, A('strum', .6), 'c')


@rich('1f3a4')
def microphone(s):  # 🎤 singing: the mic sways to the song
    s.loop = 2.4
    s.group('m', ALL, A('micsway', 1.2), 'b')


@rich('1f3a7')
def headphone(s):  # 🎧 boom boom: the headphones pump with the bass
    s.loop = 1.2
    s.group('h', ALL, A('bass', .6, 'ease-out'), 'c')


@rich('1f4b0')
def money_bag(s):  # 💰 cha-ching: the bag jumps, the gold shines
    s.loop = 2.4
    s.group('bag', ALL, A('bagjump', 1.2), 'b')
    gleam(s, 2.4, .4, name='shine', parent='bag')


@rich('1fa84')
def magic_wand(s):  # 🪄 abracadabra: the wand waves, the sparkles twinkle
    s.loop = 1.2
    s.group('w', ALL, A('wandwave', 1.2), 'bl')
    s.each('sp', C('sparkle'), A('twinkleW', 1.2), 'c', 'w', stagger=.24)
    s.kf('twinkleW', '0%,85%,100%{transform:scale(1);opacity:1}92.5%{transform:scale(.4);opacity:.4}')


@rich('1f320')
def shooting_star(s):  # 🌠 the star streaks across, the sparkles twinkle
    s.loop = 1.2
    s.group('st', ALL, A('streakS', 1.2), 'c')
    s.each('sp', C('sparkle'), A('twinkle', 1.2), 'c', 'st', stagger=.3)


@rich('1fa90')
def ringed_planet(s):  # 🪐 the planet floats, its ring tilts
    s.loop = 2.4
    s.group('p', ALL, A('ringtilt', 2.4), 'c')


@rich('1f339')
def rose(s):  # 🌹 the rose sways on its stem, the leaves flutter
    s.loop = 2.4
    s.group('all', ALL, A('sway', 2.4), 'b')
    living_parts(s, 'all')


@rich('1f90c')
def pinched(s):  # 🤌 ma che vuoi? the pinched fingers shake up and down
    s.loop = 1.2
    hand_move(s, 'pinch', 1.2)


@rich('1f596')
def vulcan(s):  # 🖖 live long and prosper: the hand rocks in the salute
    s.loop = 2.4
    hand_move(s, 'spock', 2.4)


@rich('1f449', '1f448', '1f446', '1f447', '261d')
def pointing(s):  # 👉 this way: the finger jabs where it points
    s.loop = 1.2
    v = {'1f449': (1, 0), '1f448': (-1, 0), '1f446': (0, -1), '261d': (0, -1), '1f447': (0, 1)}[base_of(s.name)]
    jab(s, v, 3, 1.2, sel=NOT(C('cuff')) if s.has('cuff') else ALL)


@rich('1f932')
def palms_up(s):  # 🤲 offering: the open hands lift up together
    s.loop = 2.4
    s.group('h', ALL, A('offer', 2.4), 'b')


@rich('1f3af')
def bullseye(s):  # 🎯 thunk: the target shakes
    s.loop = 2.4
    s.group('t', ALL, A('thunk', 2.4), 'b')


@rich('1f48e')
def gem(s):  # 💎 it glitters: a gleam sweeps across the facets, it rocks a little
    s.loop = 2.4
    s.group('g', ALL, A('gemrock', 2.4), 'b')
    gleam(s, 2.4, .5, name='glint', parent='g')


@rich('2705')
def check_mark(s):  # ✅ the tick pops, the box presses
    s.loop = 1.2
    s.group('c', ALL, A('tick', 1.2, 'ease-out'), 'c')


@rich('274c')
def cross_mark(s):  # ❌ no! the cross shakes
    s.loop = 1.2
    s.group('x', ALL, A('crossno', 1.2), 'c')


@rich('1f91f')
def love_you(s):  # 🤟 love you: the hand waves
    s.loop = 1.2
    hand_move(s, 'hi', 1.2)


@rich('270a')
def raised_fist(s):  # ✊ power: the fist pumps up
    s.loop = 1.2
    hand_move(s, 'fistpump', 1.2)


@rich('270b')
def raised_hand(s):  # ✋ hi there: the raised hand waves
    s.loop = 1.2
    hand_move(s, 'hi', 1.2)


@rich('1f91d')
def handshake(s):  # 🤝 the hands shake up and down
    s.loop = 1.2
    s.group('h', NOT(C('cuff')) if s.has('cuff') else ALL, A('shakeud', .6), 'c')


def _identity(t):
    return geo.css_matrix(geo.css_parse(t)) == geo.ID


def contain(scene, g, step):
    """Pull one group's movement inward (step 1, 2, 3...): its keyframes get a slight shrink on every moving stop
    (scale .97, .94, .91 around the group's origin: what moves toward the edge also comes in a little), then a smaller
    movement (half, a quarter), and at the end no movement at all. The resting state is unchanged."""
    name = re.match(r'\s*([\w-]+)', g.anim).group(1)
    base = g.base_kf if hasattr(g, 'base_kf') else (name, scene.keyframes.get(name, KF.get(name, '')))
    g.base_kf = base
    if step > 5:
        g.anim = None
        return
    shrink = (.97, .94, .91, .91, .91)[step - 1]
    amp = (1, 1, 1, .5, .25)[step - 1]
    if not any(_identity(t) for t in re.findall(r'transform:([^;}]+)', base[1])):
        # a swing with no resting stop: a shrink would stay on all the time (the first frame smaller than the
        # still), so the swing gets smaller instead
        shrink, amp = 1, (.85, .7, .55, .4, .25)[step - 1]
    body = scale_kf(base[1], amp)

    def f(m):
        t = m.group(1).strip()
        if t == 'none':
            t = 'translate(0,0)'
        if shrink == 1:
            return 'transform:' + t
        return 'transform:' + t + (' scale(1)' if _identity(t) else f' scale({shrink})')
    body = re.sub(r'transform:([^;}]+)', f, body)
    kname = f'{base[0]}-{g.name}'
    scene.keyframes[kname] = body
    g.anim = re.sub(r'^\s*[\w-]+', kname, g.anim)


FIRST = {}


def animate(name, meta):
    """The animated SVG of one emoji: its choreography (RICH) or its category motion, kept inside the tile: the groups
    that go out are pulled inward one by one (a slight shrink as they move); if that is not enough, every movement is
    made smaller and the groups pulled in again (at the smallest, a group may lose its movement)."""
    fn = RICH.get(base_of(name))
    levels = (1.0, .8, .6, .45)
    for k in levels:
        s = Scene(name)
        s.amp = k
        if fn:
            fn(s)
        else:
            category(s, meta)
        over, who = envelope(s)
        steps = {}
        limit = 6 if k == levels[-1] else 3          # step 6: the group stops moving
        for _ in range(40):
            if over <= .5:
                break
            moving = [g for g in s.assign()[who] if g.anim and steps.get(g.name, 0) < limit]
            if not moving:
                break
            best = None
            for g in moving:
                saved = (g.anim, dict(s.keyframes))
                contain(s, g, steps.get(g.name, 0) + 1)
                o, w = envelope(s)
                g.anim, s.keyframes = saved[0], saved[1]
                if best is None or o < best[0]:
                    best = (o, g)
            g = best[1]
            steps[g.name] = steps.get(g.name, 0) + 1
            contain(s, g, steps[g.name])
            over, who = envelope(s)
        if over <= .5:
            break
    tier = ('rich' if fn else 'category') + ('' if k == 1 else f' x{k}')
    if steps:
        tier += ' contained ' + ','.join(f'{n}:{v}' for n, v in steps.items())
    start_like_still(s)
    FIRST[name] = first_frame(s)
    return s.write(), s.loop, tier, over, who


def paused(svg_text, t):
    """The SVG stopped at time t (every animation paused, its delay moved back by t)."""
    css = re.search(r'<style>(.*?)</style>', svg_text, re.S).group(1)
    css_plain = re.sub(r'@media[^{]*\{.*\}\}$', '', css)
    css_plain = re.sub(r'@keyframes [\w-]+\{(?:[^{}]*\{[^{}]*\})*\}', '', css_plain)
    extra = []
    for sel, decl in re.findall(r'([^{}]+)\{([^{}]*animation:[^{}]*)\}', css_plain):
        m = re.search(r'animation:([^;}]+)', decl)
        secs = re.findall(r'(-?[\d.]+)s\b', m.group(1))
        delay = float(secs[1]) if len(secs) > 1 else 0
        extra.append(f'{sel.strip()}{{animation-delay:{delay - t:.4f}s!important;animation-play-state:paused!important}}')
    return svg_text.replace('</style>', ''.join(extra) + '</style>')


def frame_ms(n):
    """The duration of each of n frames in whole milliseconds, adding up to the exact loop (67, 66, 67... at 15 fps)."""
    return [round((i + 1) * 1000 / FPS) - round(i * 1000 / FPS) for i in range(n)]


CHROME_TIMEOUT = 240         # seconds for one page of frames: a Chrome that hangs fails the export, loudly


def _shot_ok(path, w, h):
    """A screenshot Chrome finished writing: it opens and has the page's size."""
    from PIL import Image
    try:
        with Image.open(path) as im:
            im.load()
            return im.size == (w, h)
    except Exception:
        return False


def render_frames(items, tmp, big=256, cols=16):
    """items: [(key, svg text, loop)] -> {key: [PNG paths]} (every frame of every loop, drawn by Chrome in pages)."""
    from PIL import Image
    cells = []
    for key, text, loop in items:
        for i in range(round(loop * FPS)):
            fn = f'{key}-{i:03d}.svg'
            open(os.path.join(tmp, fn), 'w', encoding='utf-8').write(paused(text, i / FPS))
            cells.append((key, i, fn))
    per_page = cols * 12
    os.makedirs(os.path.join(tmp, 'png'), exist_ok=True)
    out = {}
    for start in range(0, len(cells), per_page):
        page = cells[start:start + per_page]
        rows = (len(page) + cols - 1) // cols
        html = '<body style="margin:0;background:transparent">' + ''.join(
            f'<img src="{fn}" width="{big}" height="{big}" style="position:absolute;left:{(k % cols) * big}px;top:{(k // cols) * big}px">'
            for k, (_, _, fn) in enumerate(page))
        open(os.path.join(tmp, 'grid.html'), 'w').write(html)
        shot = os.path.join(tmp, 'grid.png')
        if os.path.exists(shot):
            os.remove(shot)
        # its own profile: several exports can run Chrome at the same time
        # a Chrome that fails (it happens now and then with many running at once) gets two more tries, then the
        # error goes up; one that hangs fails at once (timeout)
        for attempt in range(3):
            if os.path.exists(shot):
                os.remove(shot)
            try:
                subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--allow-file-access-from-files', '--hide-scrollbars',
                                '--force-device-scale-factor=1', '--default-background-color=00000000', '--no-first-run',
                                f'--user-data-dir={os.path.join(tmp, f"chrome{start}-{attempt}")}',
                                f'--window-size={cols * big},{rows * big}', '--virtual-time-budget=5000', f'--screenshot={shot}',
                                'file://' + os.path.join(tmp, 'grid.html')],
                               check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, timeout=CHROME_TIMEOUT)
                if os.path.exists(shot):
                    break
                why = 'no screenshot'
            except subprocess.CalledProcessError as e:
                # many Chromes at once: one may be slow to shut down ("Teardown watchdog expired") after it has
                # written the screenshot; a complete screenshot is all we need
                if _shot_ok(shot, cols * big, rows * big):
                    break
                if attempt == 2:
                    raise RuntimeError(f'Chrome failed 3 times on a page: {e.stderr.decode(errors="replace")[-600:]}') from e
                why = e.stderr.decode(errors='replace').strip().splitlines()[-1:] or [f'status {e.returncode}']
            print(f'  Chrome failed on a page ({why}), trying again ({attempt + 1})', flush=True)
            time.sleep(1)
        grid = Image.open(shot).convert('RGBA')
        for k, (key, i, _) in enumerate(page):
            x, y = (k % cols) * big, (k // cols) * big
            p = os.path.join(tmp, 'png', f'{key}-{i:03d}.png')
            grid.crop((x, y, x + big, y + big)).save(p)
            out.setdefault(key, []).append(p)
    return out


def export_chunk(names):
    """Worker: the WebP and GIF of these emojis, from their files in animated/svg/ -> [(name, webp bytes, gif bytes)]."""
    done = []
    with tempfile.TemporaryDirectory() as tmp:
        items = []
        for n in names:
            text = open(os.path.join(OUT, 'svg', f'{n}.svg'), encoding='utf-8').read()
            items.append((n, text, svg_loop(text)))
        # drawn by Chrome straight at 128 px (its own antialiasing: no visible difference from 256 px scaled down,
        # half the time), 24 to a row so that each Chrome page holds more frames
        frames = render_frames(items, tmp, big=SIZE, cols=24)
        for n in names:
            files = frames[n]
            webp = os.path.join(OUT, 'webp', f'{n}.webp')
            # method 4: about 6 % bigger than method 6 and ninety times faster
            args = ['img2webp', '-loop', '0', '-lossy', '-q', '75', '-m', '4']
            for f, ms in zip(files, frame_ms(len(files))):
                args += ['-d', str(ms), f]
            subprocess.run(args + ['-o', webp], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
            gif = os.path.join(OUT, 'gif', f'{n}.gif')
            lst = os.path.join(tmp, 'list.txt')
            open(lst, 'w').write(''.join(f"file '{f}'\nduration {1 / FPS}\n" for f in files) + f"file '{files[-1]}'\n")
            subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-filter_complex',
                            'split[a][b];[a]palettegen=reserve_transparent=1:max_colors=255[p];[b][p]paletteuse=alpha_threshold=128',
                            '-r', str(FPS), '-frames:v', str(len(files)), '-loop', '0', gif], check=True, timeout=120)
            done.append((n, os.path.getsize(webp), os.path.getsize(gif)))
    return done


def svg_loop(text):
    """The loop of an animated file: the shortest divisor of 4.8 s that every animation in it repeats in whole."""
    css = re.search(r'<style>(.*?)</style>', text, re.S).group(1)
    durs = []
    for decl in re.findall(r'animation:([^;}]+)', css):
        secs = re.findall(r'(-?[\d.]+)s\b', decl)
        if secs:
            durs.append(float(secs[0]) * (2 if 'alternate' in decl else 1))
    for k in range(1, 49):
        loop = CYCLE / (48 // k) if 48 % k == 0 else None
        if loop and loop * FPS == round(loop * FPS) and all(abs(loop / d - round(loop / d)) < 1e-6 for d in durs):
            return loop
    return CYCLE


CHUNK_TIMEOUT = 900          # seconds for one chunk of emojis: past it the whole export stops with an error


def export(names, jobs=1, chunk=12):
    """animated/webp|gif/<name> for these emojis (their SVG must be written already), in `jobs` processes. Progress
    on stdout; a chunk that takes longer than CHUNK_TIMEOUT (a hung Chrome or encoder) stops everything with an error
    instead of waiting for ever."""
    import multiprocessing as mp
    import time
    for tool in ('img2webp', 'ffmpeg'):
        if not shutil.which(tool):
            sys.exit(f'--export needs {tool}')
    for kind in ('webp', 'gif'):
        os.makedirs(os.path.join(OUT, kind), exist_ok=True)
    chunks = [names[i:i + chunk] for i in range(0, len(names), chunk)]
    t0, results = time.time(), []

    def progress():
        k = len(results)
        el = time.time() - t0
        eta = el / k * (len(names) - k) if k else 0
        print(f'export: {k}/{len(names)} emojis, {el / 60:.1f} min, about {eta / 60:.0f} min left', flush=True)

    if jobs <= 1:
        for c in chunks:
            results += export_chunk(c)
            progress()
    else:
        pool = mp.get_context('spawn').Pool(jobs)
        try:
            pending = [(c, pool.apply_async(export_chunk, (c,))) for c in chunks]
            for c, r in pending:
                # the chunks finish roughly in order; each gets its time from when the previous one was collected
                try:
                    results += r.get(timeout=CHUNK_TIMEOUT)
                except mp.TimeoutError:
                    pool.terminate()
                    sys.exit(f'export: FAILED, the chunk {c[0]}..{c[-1]} took more than {CHUNK_TIMEOUT}s '
                             f'(a hung Chrome or encoder); {len(results)} emojis were written')
                progress()
        except BaseException:
            pool.terminate()
            raise
        else:
            pool.close()
        finally:
            pool.join()
    w = sum(r[1] for r in results)
    g = sum(r[2] for r in results)
    print(f'{len(results)} emojis -> animated/webp/ and animated/gif/ ({SIZE} px, {FPS} fps): WebP {w / 2**20:.1f} MB '
          f'(average {w / len(results) / 1024:.0f} KB), GIF {g / 2**20:.1f} MB (average {g / len(results) / 1024:.0f} KB), '
          f'{(time.time() - t0) / 60:.1f} min')
    return results


def sheets(names, texts, loops, outdir, labels):
    """Review sheets of the sample: an animated WebP contact sheet at 128 px and at 24 px (looping over 4.8 s), and
    PNG frames of the 128 px sheet."""
    from PIL import Image, ImageDraw
    os.makedirs(outdir, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        frames = render_frames([(n, texts[n], loops[n]) for n in names], tmp)
        cols = 8
        rows = (len(names) + cols - 1) // cols
        n_frames = round(CYCLE * FPS)
        for cell, lab, tag in ((128, 18, '128'), (24, 0, '24')):
            pad = 8 if cell == 128 else 6
            W, H = cols * (cell + pad) + pad, rows * (cell + pad + lab) + pad
            files = []
            cache = {}
            for fi in range(n_frames):
                t = fi / FPS
                img = Image.new('RGB', (W, H), '#ffffff')
                dr = ImageDraw.Draw(img)
                for k, n in enumerate(names):
                    fr = frames[n]
                    idx = round(t * FPS) % len(fr)
                    key = (n, idx)
                    if key not in cache:
                        cache[key] = Image.open(fr[idx]).resize((cell, cell), Image.LANCZOS)
                    x = pad + (k % cols) * (cell + pad)
                    y = pad + (k // cols) * (cell + pad + lab)
                    img.paste(cache[key], (x, y), cache[key])
                    if lab:
                        dr.text((x + 2, y + cell + 2), labels.get(n, n).split(' ', 1)[-1][:22], fill='#666666')
                p = os.path.join(tmp, f'sheet{tag}-{fi:03d}.png')
                img.save(p)
                files.append(p)
                if tag == '128' and fi in (0, 5, 10, 15, 24):
                    img.save(os.path.join(outdir, f'sheet-128-frame-t{t:.2f}s.png'))
            out = os.path.join(outdir, f'sample-{tag}px.webp')
            args = ['img2webp', '-loop', '0', '-lossy', '-q', '85', '-m', '4']
            for f, ms in zip(files, frame_ms(len(files))):
                args += ['-d', str(ms), f]
            subprocess.run(args + ['-o', out], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            if tag == '24':
                big = [Image.open(f) for f in files[::1]]
                gif = os.path.join(outdir, 'sample-24px.gif')
                big[0].save(gif, save_all=True, append_images=big[1:], duration=frame_ms(len(big)), loop=0)
                Image.open(files[0]).resize((W * 3, H * 3), Image.NEAREST).save(os.path.join(outdir, 'sheet-24-frame0-x3.png'))
        # one strip per emoji: 6 frames of its loop side by side (to judge a motion without a player)
        strip_rows = []
        for n in names:
            fr = frames[n]
            picks = [fr[round(i * len(fr) / 6) % len(fr)] for i in range(6)]
            strip_rows.append((n, [Image.open(p).resize((96, 96), Image.LANCZOS) for p in picks]))
        S = Image.new('RGB', (6 * 100 + 180, len(strip_rows) * 100 + 4), '#ffffff')
        dr = ImageDraw.Draw(S)
        for r, (n, ims) in enumerate(strip_rows):
            dr.text((4, r * 100 + 44), labels.get(n, n).split(' ', 1)[-1][:28], fill='#444444')
            for i, im in enumerate(ims):
                S.paste(im, (180 + i * 100, r * 100 + 2), im)
        S.save(os.path.join(outdir, 'frames-per-emoji.png'))
    print(f'sheets -> {outdir}')


SAMPLE = [
    '1f602', '1f60d', '1f62d', '1f929', '1f607', '1f600', '1f634', '1f914', '1f92a', '1f628',
    '2764', '1f525', '1f44b', '1f44d-1f3fd', '1f64f', '1f91e', '1f449',
    '1f483', '1f6b4', '1f469-200d-1f680', '1f9d1-1f3fe-200d-1f373', '1f468-200d-2695', '1f468-200d-1f469-200d-1f467',
    '1f436', '1f98b', '1f33b', '1f333', '1f420',
    '1f355', '2615', '1f37e', '1f369', '26bd',
    '1f697', '1f680', '1f327', '23f0', '1f3e0',
    '1f514', '1f4a1', '1f4f1', '1f389', '2728',
    '1f3f3-200d-1f308', '1f1ee-1f1f9', '1f1ef-1f1f5', '267b', '1f4af', '27a1', '2648',
]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--mark', action='store_true', help='write animated/marked/ (the drawings with their parts named)')
    ap.add_argument('--set', choices=list(SETS), help='with --mark: one set only')
    ap.add_argument('--only', nargs='+', help='only these emojis (file names)')
    ap.add_argument('--sample', action='store_true', help='only the review sample')
    ap.add_argument('--export', action='store_true', help='also write the WebP and GIF files')
    ap.add_argument('--sheet', help='write review sheets of these emojis into this folder')
    ap.add_argument('--jobs', type=int, default=1, help='with --export: processes in parallel')
    ap.add_argument('--export-only', action='store_true', help='export the SVG files already in animated/svg/')
    args = ap.parse_args()
    meta = info()
    names = args.only or (SAMPLE if args.sample else None)
    if args.export_only:
        names = names or sorted(f[:-4] for f in os.listdir(os.path.join(OUT, 'svg')) if f.endswith('.svg'))
        export(names, args.jobs)
        return
    if args.mark:
        build_marked([args.set] if args.set else None, names)
        if not (args.sample or args.only):
            return
    if names is None:
        names = [f for f in meta if os.path.isfile(os.path.join(SVG3D, f'{f}.svg'))]
    missing = [n for n in names if not os.path.isfile(os.path.join(MARKED, f'{n}.svg'))]
    if missing:
        build_marked(None, missing)
    os.makedirs(os.path.join(OUT, 'svg'), exist_ok=True)
    texts, loops, tiers = {}, {}, {}
    for n in names:
        text, loop, tier, over, who = animate(n, meta[n])
        texts[n], loops[n], tiers[n] = text, loop, tier
        open(os.path.join(OUT, 'svg', f'{n}.svg'), 'w', encoding='utf-8').write(text)
        if over > .5:
            print(f'  {n} {meta[n][0]} goes {over:.1f} units past the tile (element {who})')
    sizes = [len(t.encode()) for t in texts.values()]
    count = {}
    for t in tiers.values():
        count[t.split(' ')[0]] = count.get(t.split(' ')[0], 0) + 1
    print(f'{len(names)} animated SVG files -> animated/svg/ ({", ".join(f"{k} {v}" for k, v in count.items())}); '
          f'average {sum(sizes) / len(sizes) / 1024:.1f} KB')
    off = [n for n in names if FIRST.get(n)]
    if off:
        print(f'  first frame not like the still: {len(off)} ({", ".join(f"{n} {FIRST[n][0][1]}" for n in off[:8])})')
    if args.export:
        export(names, args.jobs)
    if args.sheet:
        sheets(names, texts, loops, args.sheet, {f: f'{meta[f][0]} {meta[f][1]}' for f in names})


if __name__ == '__main__':
    main()
