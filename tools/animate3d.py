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
        auto_turn(scene, head)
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
        # a ripple running along, less where it was at the start: the cloth is exactly the still at the first frame
        # (and its light and shade are nil there), the ripple runs a whole wavelength in each loop
        u = max(0.0, min(1.0, (x - x0) / W)) if W > 0 else max(0.0, min(1.0, (x0 - x) / -W))
        k = 2 * math.pi * (x - x0) / lam * (1 if W > 0 else -1)
        return amp * u ** .8 * (math.sin(k - 2 * math.pi * ph) - math.sin(k))

    g = scene.group('cloth', C('cloth'))
    cid = f'cl_{scene.name.replace("-", "_")}'
    clips, uses, css = '', '', ''
    # the light on the folds: the cloth darkens where it faces down the wave and brightens where it faces up it, so
    # the light and the shade travel along it with the ripple: a shading clipped to the cloth's own silhouette, its
    # strength following the slope at every strip edge (gradients across each strip, so it has no steps)
    def slope(x, ph):
        return disp(x + .5, ph) - disp(x - .5, ph)
    amax = max(1e-6, max(abs(slope(x, s / steps)) for x in edges for s in range(steps + 1)))
    fid = _mask_filter(scene)
    clips += f'<mask id="{cid}m" maskUnits="userSpaceOnUse" x="-64" y="-64" width="256" height="256"><use href="#{cid}" filter="url(#{fid})"/></mask>'
    for e, x in enumerate(edges):
        for kind, col, kk, sg in (('d', '#1a1426', .26, 1), ('l', '#ffffff', .22, -1)):
            scene.kf(f'w{kind}e{e}', ''.join(f'{num(100 * s / steps)}%{{stop-opacity:{num(round(kk * max(0, sg * slope(x, s / steps) / amax), 3))}}}'
                                             for s in range(steps + 1)))
            css += f'.w{kind}e{e}{{stop-color:{col};stop-opacity:0;animation:w{kind}e{e} {num(loop)}s linear infinite}}'
    for k, (ea, eb) in enumerate(zip(edges, edges[1:])):
        frames = []
        for s in range(steps + 1):
            ph = s / steps
            ya, yb = disp(ea, ph), disp(eb, ph)
            ang = math.degrees(math.atan2(yb - ya, eb - ea))
            frames.append(f'{num(100 * s / steps)}%{{transform:translateY({num(ya)}px) skewY({num(ang)}deg)}}')
        scene.kf(f'w{k}', ''.join(frames))
        for kind in 'dl':
            clips += (f'<linearGradient id="{cid}{kind}{k}" gradientUnits="userSpaceOnUse" x1="{num(ea)}" y1="0" x2="{num(eb)}" y2="0">'
                      f'<stop offset="0" class="w{kind}e{k}"/><stop offset="1" class="w{kind}e{k + 1}"/></linearGradient>')
        # each strip's clip overlaps its neighbours a little, so no hairline of background shows at the joins
        clips += (f'<clipPath id="{cid}{k}"><rect x="{num(ea - .6)}" y="-40" width="{num(eb - ea + 1.2)}" height="208" shape-rendering="crispEdges"/></clipPath>')
        sh = ''.join(f'<rect x="{num(ea - .6)}" y="-40" width="{num(eb - ea + 1.2)}" height="208" fill="url(#{cid}{kind}{k})"/>' for kind in 'dl')
        # the strip is painted as one layer before its clip (opacity just under 1): clipped shape by shape, the
        # translucent layers of the drawing would leave a hairline at every join
        uses += f'<g class="w{k}"><g clip-path="url(#{cid}{k})" opacity=".999"><use href="#{cid}"/><g mask="url(#{cid}m)">{sh}</g></g></g>'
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
        if cloth_wave(scene, amp=1.5):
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
    if sub == 'person-symbol' and lname.startswith('family'):
        fig, head, sub = None, A('nod', 1.2), 'family'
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
    if scene.has('eye'):
        scene.each('e', C('eye'), A('blink', 2.4, 'linear'), 'c', 'fig' if fig else None)
    if scene.has('front') and not fig:
        scene.group('front', C('front'), A('bob', 1.2), 'c')
    # the head turns in 3D, it does not slide: a look round, a nod, a shake of the head
    if 'bowing' in lname and not fig:
        # a bow: the whole upper body tips forward towards the viewer (shorter, nearer) and comes back up
        scene.kf('bow3d', kf3d([(0,), (35, 0, 20, 0, 1.03, 0, 2), (70, 0, 20, 0, 1.03, 0, 2), (100,)]))
        scene.group('fig', ALL, A('bow3d', 2.4), 'b')
        return
    for words, (stops, dur, timing) in PT_BY_NAME:
        if any(w in lname for w in words) and scene.has('head'):
            _pturn(scene, stops, dur, timing, fig)
            return
    if head and scene.has('head'):
        hn = head.split()[0]
        if hn == 'headshake':
            _pturn(scene, _pt_swing(28), 1.2, 'linear', fig)
        elif hn == 'nod':
            if sub == 'family':
                for k, n in enumerate(head_units(scene)):
                    sh = 12 * k
                    st = [(0, 0, 0), (min(95, sh + 1), 0, 0), (min(96, sh + 30), 0, -16), (min(97, sh + 55), 0, 5),
                          (min(98, sh + 75), 0, 0), (100, 0, 0)]
                    person_turn(scene, st, 2.4, inst=n)
            else:
                _pturn(scene, PT_NOD, 2.4 if sub == 'person-role' else 1.2, 'ease-in-out', fig)
        else:
            _pturn(scene, PT_LOOK, 2.4, 'ease-in-out', fig)
    elif sub in ('person-activity', 'person-sport', 'person-fantasy') and scene.has('eye'):
        person_turn(scene, PT_LOOK, 2.4)          # looking round as they go


def head_units(scene):
    """The heads of a drawing: {key: ids of the elements of that head}. The kit marks a head and, inside it, its eyes,
    brows and mouth (each mark its own instance), so a head is put together again: the plain head marks (merged when
    they overlap), and every element of class head goes to the smallest of them that contains its centre."""
    plain = {}
    for lf in scene.leaves:
        if lf.classes == ('head',) and lf.box:
            plain.setdefault(lf.data.get('n', '?'), []).append(lf)
    boxes = {n: geo.union([lf.box for lf in lfs]) for n, lfs in plain.items()}
    area = {n: (b[2] - b[0]) * (b[3] - b[1]) for n, b in boxes.items()}
    keys = sorted(boxes, key=lambda n: -area[n])
    units = []                    # [(key, box)]
    for n in keys:
        b = boxes[n]
        for k, (key, ub) in enumerate(units):
            ix = min(b[2], ub[2]) - max(b[0], ub[0])
            iy = min(b[3], ub[3]) - max(b[1], ub[1])
            if ix > 0 and iy > 0 and ix * iy > .5 * area[n]:
                break
        else:
            units.append((n, b))
    out = {key: set() for key, _ in units}
    for lf in scene.leaves:
        if 'head' not in lf.classes or not lf.box:
            continue
        cx, cy = (lf.box[0] + lf.box[2]) / 2, (lf.box[1] + lf.box[3]) / 2
        inside = [(key, ub) for key, ub in units if ub[0] - 1 <= cx <= ub[2] + 1 and ub[1] - 1 <= cy <= ub[3] + 1]
        if not inside:
            inside = sorted(units, key=lambda u: math.hypot(cx - (u[1][0] + u[1][2]) / 2, cy - (u[1][1] + u[1][3]) / 2))[:1]
        if inside:
            key = min(inside, key=lambda u: (u[1][2] - u[1][0]) * (u[1][3] - u[1][1]))[0]
            out[key].add(lf.i)
    order = sorted(out, key=lambda k: min(out[k]) if out[k] else 10 ** 6)
    return {k: frozenset(out[k]) for k in order if out[k]}


def person_turn(scene, stops, dur, timing='ease-in-out', delay=0.0, inst=None, name='pt'):
    """A person's head turns in 3D (not sliding): the face's features (eyes, brows, nose, cheeks, mouth, glasses) go
    round the head as on a ball, foreshortened; the face itself narrows (yaw) or shortens (pitch) a little; the hair,
    the ears and the body stay. stops: [(pct, yaw, pitch)] as for turn3d. inst: the head instance (families: one turn
    per person); the sphere comes from the eyes. Returns False if there is no face to turn (a back, a mask)."""
    units = head_units(scene)
    if inst is not None:
        units = {k: v for k, v in units.items() if k == inst or any(scene.leaves[i].data.get('n') == inst for i in v)}
    done = False
    for hn, ids in units.items():
        def mine(lf, ids=ids):
            return lf.i in ids
        eyes = [lf for lf in scene.leaves if mine(lf) and 'eye' in lf.classes and lf.box]
        if not eyes:
            continue
        xs = sorted({round(float(lf.data.get('cx', (lf.box[0] + lf.box[2]) / 2)), 1) for lf in eyes})
        ys = [float(lf.data.get('cy', (lf.box[1] + lf.box[3]) / 2)) for lf in eyes]
        ex, ey = (xs[0] + xs[-1]) / 2, sum(ys) / len(ys)
        ew = max(lf.box[2] for lf in eyes) - min(lf.box[0] for lf in eyes)
        # one eye (a face in profile), or both eyes drawn as one shape (closed, laughing): about .7 of its width
        d = xs[-1] - xs[0] if len(xs) > 1 else (ew * .7 if ew > 16 else ew * 2)
        r = min(42.0, max(8.0, 1.3 * d))
        cx, cy = ex, ey - .1 * r
        paths = scene.assign()
        slide, squash, hair = {}, [], []
        # the top of the face: the brows (or a little above the eyes); above it the hair, a hat, its trim stay
        brows = [lf for lf in scene.leaves if mine(lf) and 'brow' in lf.classes and lf.box]
        top = (min(lf.box[1] for lf in brows) - 3) if brows else (min(lf.box[1] for lf in eyes) - .3 * r)
        fbox = {}
        for lf in scene.leaves:
            if mine(lf) and lf.box and lf.classes[1:2]:
                k = lf.classes[1:2]
                fbox[k] = geo.union([fbox[k], lf.box]) if k in fbox else lf.box
        for lf, pth in zip(scene.leaves, paths):
            if not mine(lf) or not lf.box:
                continue
            w, h = lf.box[2] - lf.box[0], lf.box[3] - lf.box[1]
            # a named feature (the mouth, the eyes) is judged whole: not cut in two by the edge of the region
            fb = fbox.get(lf.classes[1:2]) if lf.classes[1:2] else None
            bb = fb or lf.box
            bx, by = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2
            inside = math.hypot(bx - cx, by - cy) < .9 * r and by >= top
            if inside and w < 1.9 * r and h < .8 * r:
                key = ('eye', lf.data.get('cx')) if 'eye' in lf.classes else (lf.classes[1:2] or (lf.i,))
                par = pth[-1].name if pth else None
                slide.setdefault((par, tuple(key) if isinstance(key, tuple) else key), []).append(lf)
            elif (lf.box[0] >= cx - r - 6 and lf.box[2] <= cx + r + 6 and lf.box[1] >= cy - 1.3 * r and h >= .8 * r) or inside:
                squash.append(lf)
            elif lf.box[1] < top and by < cy + r:
                hair.append(lf)            # the hair, a hat: above the brows (see hair_warp)
        if not slide:
            continue
        done = True
        tag = f'{name}{hn if hn is not None else ""}'.replace('-', '_')
        items = list(slide.items())
        for cl in _rigid([(geo.union([lf.box for lf in lfs]),) for _, lfs in items], 1.5 * r):
            b = geo.union([lf.box for k in cl for lf in items[k][1]])
            bx, by = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
            kname = f'{tag}x{cl[0]}'
            anc = _anchor(cx, cy, r, b)
            scene.kf(kname, _turn_kf(cx, cy, r, bx, by, stops, 1.0, anc))
            for k in cl:
                (par, _), lfs = items[k]
                ids = frozenset(lf.i for lf in lfs)
                scene.group(f'{tag}x{k}', lambda lf, ids=ids: lf.i in ids, A(kname, dur, timing, delay), anc, par)
        if hair:
            hair_warp(scene, tag, hair, cx, r, stops, dur, timing, delay)
        if squash:
            body = ''.join(f'{num(pct)}%{{transform:scale({num(round(1 - .5 * (1 - math.cos(math.radians(y))), 4))},'
                           f'{num(round(1 - .5 * (1 - math.cos(math.radians(pi))), 4))})}}' for pct, y, pi in stops)
            gname = f'{tag}f'
            scene.kf(gname, body)
            ids = frozenset(lf.i for lf in squash)
            par = scene.assign()[squash[0].i]
            scene.group(gname, lambda lf, ids=ids: lf.i in ids, A(gname, dur, timing, delay), (cx, cy),
                        par[-1].name if par else None)
    return done


def hair_warp(scene, tag, lfs, cx, r, stops, dur, timing='ease-in-out', delay=0.0, n=8):
    """The hair (a hat, a crown, a headscarf) going round with a turning head as a volume on it: cut into upright
    strips, each moved and narrowed as a band of a sphere, so the parting and the fringe shift with the yaw (less than
    the face, sitting further back), the side the face turns away from tucks in and narrows, the near side widens;
    its outer edges stay where they are (the outline stays on the head: no gap); a shading over the narrowing side
    follows. lfs: its elements (any parents: one group per parent)."""
    b = geo.union([lf.box for lf in lfs])
    R = max(cx - b[0], b[2] - cx) + 1
    if R < 6:
        return
    edges = [cx - R + 2 * R * k / n for k in range(n + 1)]
    sid = f'{tag}h_{scene.name.replace("-", "_")}'
    css = ''
    shifts = []
    for pct, yaw, pitch in stops:
        u1 = _sphere_point(0, 0, 1, yaw, 0)[0]
        shifts.append((pct, max(-.42, min(.42, .55 * u1 * r / R))))
    clips = ''
    for k, (e0, e1) in enumerate(zip(edges, edges[1:])):
        u0, u1_ = (e0 - cx) / R, (e1 - cx) / R
        fr = ''
        for pct, aa in shifts:
            f0, f1 = u0 + aa * (1 - u0 * u0), u1_ + aa * (1 - u1_ * u1_)
            sx = (f1 - f0) / (u1_ - u0)
            fr += f'{num(pct)}%{{transform:translateX({num(round((f0 - u0) * R, 2))}px) scaleX({num(round(sx, 4))})}}'
        scene.kf(f'{sid}s{k}', fr)
        css += f'.{sid}s{k}{{transform-origin:{num(round(e0, 2))}px 0;animation:{A(f"{sid}s{k}", dur, timing, delay)}}}'
        x0 = e0 if k else -64
        x1 = e1 + .9 if k < n - 1 else 192           # a little over the next strip: no seam
        clips += (f'<clipPath id="{sid}c{k}"><rect x="{num(round(x0, 2))}" y="-64" width="{num(round(x1 - x0, 2))}" '
                  f'height="256" shape-rendering="crispEdges"/></clipPath>')
    # the shading: dark over the side going away (the side the hair narrows on)
    for side in 'lr':
        sg = 1 if side == 'r' else -1
        scene.kf(f'{sid}o{side}', ''.join(f'{num(pct)}%{{opacity:{num(round(min(1, max(0, sg * aa) / .3) * .3, 3))}}}' for pct, aa in shifts))
        css += f'.{sid}o{side}{{animation:{A(f"{sid}o{side}", dur, timing, delay)}}}'
        x1, x2 = (1, 0) if side == 'r' else (0, 1)
        clips += (f'<linearGradient id="{sid}g{side}" x1="{x1}" y1="0" x2="{x2}" y2="0"><stop offset="0" stop-color="#1a0e08" '
                  f'stop-opacity=".8"/><stop offset=".45" stop-color="#1a0e08" stop-opacity="0"/></linearGradient>')
    scene.extra_defs += clips
    scene.extra_css += css
    fid = _mask_filter(scene)
    runs = [0]

    def render(inner):
        runs[0] += 1
        rid = f'{sid}r{runs[0]}'
        strips = ''.join(f'<g class="{sid}s{k}"><g clip-path="url(#{sid}c{k})"><use href="#{rid}"/></g></g>' for k in range(n))
        shade = ''.join(f'<rect class="{sid}o{sd}" x="{num(b[0])}" y="{num(b[1])}" width="{num(b[2] - b[0])}" '
                        f'height="{num(b[3] - b[1])}" fill="url(#{sid}g{sd})" opacity="0"/>' for sd in 'lr')
        return (f'<defs><g id="{rid}">{inner}</g><mask id="{rid}m" maskUnits="userSpaceOnUse" x="-64" y="-64" width="256" '
                f'height="256"><use href="#{rid}" filter="url(#{fid})"/></mask></defs>{strips}<g mask="url(#{rid}m)">{shade}</g>')
    paths = scene.assign()
    bypar = {}
    for lf in lfs:
        p_ = paths[lf.i]
        bypar.setdefault(p_[-1].name if p_ else None, set()).add(lf.i)
    for k, (par, ids) in enumerate(bypar.items()):
        g = scene.group(f'{sid}{k}', lambda lf, ids=frozenset(ids): lf.i in ids, None, 'c', par)
        g.render = render


PT_BY_NAME = [
    # words in the name: (stops, duration, timing) - the head's own gesture, in 3D
    (('frowning',), ([(0, 0, 0), (40, -8, -14), (70, -8, -14), (100, 0, 0)], 2.4, 'ease-in-out')),
    (('pouting',), ([(0, 0, 0), (35, -24, 9), (75, -24, 9), (100, 0, 0)], 2.4, 'ease-in-out')),
    (('tipping hand',), ([(0, 0, 0), (35, 18, 7), (75, 18, 7), (100, 0, 0)], 2.4, 'ease-in-out')),
    (('raising hand',), ([(0, 0, 0), (35, 6, 14), (75, 6, 14), (100, 0, 0)], 2.4, 'ease-in-out')),
    (('deaf',), ([(0, 0, 0), (35, -24, 0), (75, -24, 0), (100, 0, 0)], 2.4, 'ease-in-out')),
    (('bowing',), ([(0, 0, 0), (35, 0, -22), (70, 0, -22), (100, 0, 0)], 2.4, 'ease-in-out')),
    (('facepalm',), ([(0, 0, 0), (20, -12, -8), (45, 12, -8), (70, -10, -8), (100, 0, 0)], 2.4, 'ease-in-out')),
    (('shrugging',), ([(0, 0, 0), (30, 16, 6), (60, 16, 6), (100, 0, 0)], 2.4, 'ease-in-out')),
]

PT_LOOK = [(0, 0, 0), (25, -20, 3), (40, -20, 3), (65, 18, 3), (80, 18, 3), (100, 0, 0)]
PT_NOD = [(0, 0, 0), (30, 0, -16), (55, 0, 5), (75, 0, 0), (100, 0, 0)]


def _pt_swing(amp, n=16):
    return [(round(100 * i / n, 3), amp * math.sin(2 * math.pi * i / n), 0) for i in range(n + 1)]


def _pturn(scene, stops, dur, timing, fig):
    """person_turn, or - with no face to turn (covered by a hand, a mask) - the head as a whole turning (narrowing)."""
    if not person_turn(scene, stops, dur, timing):
        scene.kf('head3d', kf3d([(pct, y, pi) for pct, y, pi in stops]))
        scene.group('head', C('head'), A('head3d', dur, timing), 'b', 'fig' if fig else None)


# ---------------------------------------------------------------- turning in 3D

TURN_STILL = ('face',) + FACE_FLY + ('hand', 'arm', 'cuff')          # what a turning face leaves where it is


def sphere_of(scene, part='face'):
    """The sphere a face is drawn on: (cx, cy, r) from the box of its part (the head disc)."""
    b = scene.box(C(part)) if scene.has(part) else scene.box()
    return (b[0] + b[2]) / 2, (b[1] + b[3]) / 2, min(b[2] - b[0], b[3] - b[1]) / 2


def turn3d(scene, stops, dur, timing='ease-in-out', delay=0.0, sel=None, sphere=None, still=TURN_STILL, depth=1.0,
           alt=False, parent=None, disc=None, rest=(0.0, 0.0), follow=True, surf=None):
    """The head turns in 3D: the head disc stays where it is (a sphere looks the same from every side, and the light
    and its shading do not move), while everything drawn on it (eyes, brows, mouth, cheeks, hats...) slides across
    it and is foreshortened as on a turning ball. stops: [(percent, yaw, pitch)] in degrees; yaw > 0 turns the face
    to the viewer's right, pitch > 0 lifts it (looking up). Done when the scene is complete (apply_turns): every
    group of features gets an innermost group with its own keyframes, so the other movements still apply."""
    if not hasattr(scene, 'turns'):
        scene.turns = []
    # disc: the head disc itself narrows a little as it turns (to .92 at 30 degrees), and its far side (the side the
    # face turns away from) darkens; rest: the turn the still is drawn with (yaw, pitch), so the narrowing is
    # measured from the front and frame 0 stays the still
    scene.turns.append(dict(stops=stops, dur=dur, timing=timing, delay=delay, alt=alt,
                            sel=sel or NOT(C(*still)), sphere=sphere, depth=depth, disc=disc, rest=rest, follow=follow, surf=surf))


def auto_turn(scene, anim, yaw_per_deg=3.5, yaw_per_px=4.0, pitch_per_px=5.0, **kw):
    """The 3D side of a head movement written flat: its tilt and its sideways shift become a turn of the face to that
    side, its rise a lift of the chin (same timing, so the two move together)."""
    m = re.match(r'\s*([\w-]+)\s+(-?[\d.]+)s\s*([\w-]+(?:\([^)]*\))?)?\s*(-?[\d.]+s)?', anim)
    name, dur = m.group(1), float(m.group(2))
    timing = m.group(3) if m.group(3) and m.group(3) not in ('infinite', 'alternate') else 'ease-in-out'
    delay = float(m.group(4)[:-1]) if m.group(4) else 0.0
    body = scene.keyframes.get(name, KF.get(name, ''))
    stops = []
    for t, fns in _kf_stops(body):
        yaw = pitch = 0.0
        for fn, v in fns:
            if fn == 'rotate':
                yaw += v[0] * yaw_per_deg
            elif fn in ('translate', 'translateX'):
                yaw += v[0] * yaw_per_px
                if fn == 'translate' and len(v) > 1:
                    pitch -= v[1] * pitch_per_px
            elif fn == 'translateY':
                pitch -= v[0] * pitch_per_px
        stops.append((round(t * 100, 3), max(-35, min(35, yaw)), max(-25, min(25, pitch))))
    if all(abs(y) < .5 and abs(p) < .5 for _, y, p in stops):
        return False
    turn3d(scene, stops, dur, timing, delay, alt='alternate' in anim, **kw)
    return True


def _sphere_point(u, v, z, yaw, pitch):
    cy_, sy_ = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    cp, sp = math.cos(math.radians(pitch)), math.sin(math.radians(pitch))
    u1, z1 = u * cy_ + z * sy_, -u * sy_ + z * cy_
    v1, z2 = v * cp - z1 * sp, v * sp + z1 * cp
    return u1, v1, z2


def _anchor(cx, cy, r, b):
    """The point a part is carried round by: its centre, or for a part out at the rim (an ear, whiskers) the point of
    it nearest the middle of the head, where it is attached."""
    bx, by = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
    if ((bx - cx) ** 2 + (by - cy) ** 2) / (r * r) <= .75:
        return bx, by
    return min(max(cx, b[0]), b[2]), min(max(cy, b[1]), b[3])


def _turn_kf(cx, cy, r, bx, by, stops, depth, anchor=None, fore=True, damp=1.0, surface=False):
    if anchor and anchor != (bx, by) and not fore:
        # inside the head's still outline (a cat's inner ear): it may only shift a little, or it would leave the
        # outline that holds it
        body = _turn_kf(cx, cy, r, anchor[0], anchor[1], stops, depth)
        body = re.sub(r'translate\(([-\d.]+)px,([-\d.]+)px\)',
                      lambda m: f'translate({num(round(float(m[1]) * .3, 2))}px,{num(round(float(m[2]) * .3, 2))}px)', body)
        return re.sub(r'scale\([^)]*\)', 'scale(1,1)', body)
    if anchor and anchor != (bx, by):
        # out at the rim (an ear, whiskers, a wig's tuft): carried round by its attachment, and foreshortened round it
        # - on the side the face turns away from it tucks in behind (narrower), on the other it comes round to the
        # front (wider); the group's origin is the attachment (see apply_turns)
        body = _turn_kf(cx, cy, r, anchor[0], anchor[1], stops, depth)
        if damp != 1.0:
            # drawn behind the head (a wig's tuft): going round to the front it would slip under the head and vanish -
            # it only shifts a little, its widening shows it coming round
            body = re.sub(r'translate\(([-\d.]+)px,([-\d.]+)px\)',
                          lambda m: f'translate({num(round(float(m[1]) * damp, 2))}px,{num(round(float(m[2]) * damp, 2))}px)', body)
        u, v = (bx - cx) / r, (by - cy) / r
        sxs = []
        for pct, yaw, pitch in stops:
            sx = 1 - .55 * math.sin(math.radians(yaw)) * (1 if u > .25 else -1 if u < -.25 else 0)
            sy = 1 - .55 * math.sin(math.radians(pitch)) * (-1 if v < -.25 else 1 if v > .25 else 0)
            sxs.append(f'scale({num(round(min(1.3, max(.45, sx)), 3))},{num(round(min(1.3, max(.45, sy)), 3))})')
        parts = re.split(r'scale\([^)]*\)', body)
        return ''.join(p + (sxs[i] if i < len(sxs) else '') for i, p in enumerate(parts))
    u, v = (bx - cx) / r, (by - cy) / r
    z = math.sqrt(max(1 - u * u - v * v, .04)) * depth
    e = .06
    body = ''
    rim = u * u + v * v > .75 and not surface      # a liquid on the face (surface) goes round like the features
    for pct, yaw, pitch in stops:
        u1, v1, _ = _sphere_point(u, v, z, yaw, pitch)
        if rim:
            # a part out at the edge going further out is going round to the back: on screen it stays at the edge
            if abs(u1) > abs(u) and u1 * u > 0:
                u1 = u
            if abs(v1) > abs(v) and v1 * v > 0:
                v1 = v
        dx, dy = (u1 - u) * r, (v1 - v) * r
        # the foreshortening: how much a small step across the surface shrinks on screen
        za = math.sqrt(max(1 - (u + e) ** 2 - v * v, .04)) * depth
        zb = math.sqrt(max(1 - (u - e) ** 2 - v * v, .04)) * depth
        sx = (_sphere_point(u + e, v, za, yaw, pitch)[0] - _sphere_point(u - e, v, zb, yaw, pitch)[0]) / (2 * e)
        za = math.sqrt(max(1 - u * u - (v + e) ** 2, .04)) * depth
        zb = math.sqrt(max(1 - u * u - (v - e) ** 2, .04)) * depth
        sy = (_sphere_point(u, v + e, za, yaw, pitch)[1] - _sphere_point(u, v - e, zb, yaw, pitch)[1]) / (2 * e)
        sx, sy = min(max(sx, .45), 1.3), min(max(sy, .45), 1.3)
        if rim:
            sx = sy = 1.0          # out at the rim or beyond (ears, horns, a hat brim): carried round, not flattened
        if surface:
            # a drop is a little bead of liquid, round: it rides the surface but keeps its volume (foreshortened far
            # less than the face, at most ~15%); its shine stays towards the light (it does not turn)
            sx = min(max(1 + (sx - 1) * .3, .85), 1.06)
            sy = min(max(1 + (sy - 1) * .3, .85), 1.06)
        tr = f'translate({num(round(dx, 2))}px,{num(round(dy, 2))}px) scale({num(round(sx, 3))},{num(round(sy, 3))})'
        body += f'{num(pct)}%{{transform:{tr}}}'
    return body


def _rigid(items, limit=1e9):
    """Clusters of the buckets of a turn that must move as one piece: those whose boxes overlap (the teeth and the
    tongue inside a mouth, a tear on its eye): items [(box, ...)] -> [[indices]]."""
    n = len(items)
    up = list(range(n))

    def find(i):
        while up[i] != i:
            up[i] = up[up[i]]
            i = up[i]
        return i
    for i in range(n):
        for j in range(i + 1, n):
            a, b = items[i][0], items[j][0]
            if not a or not b:
                continue
            ix = min(a[2], b[2]) - max(a[0], b[0])
            iy = min(a[3], b[3]) - max(a[1], b[1])
            if ix <= 0 or iy <= 0:
                continue
            sa = max(.01, (a[2] - a[0]) * (a[3] - a[1]))
            sb = max(.01, (b[2] - b[0]) * (b[3] - b[1]))
            big = a if sa >= sb else b
            # the smaller mostly inside the larger, and the larger a feature, not the whole face (no chains of
            # overlaps that would glue every feature into one block)
            if ix * iy >= .5 * min(sa, sb) and big[2] - big[0] <= limit:
                up[find(i)] = find(j)
    out = {}
    for i in range(n):
        out.setdefault(find(i), []).append(i)
    return list(out.values())


def _followers(scene, cx, cy, r):
    """The ids of the parts that follow a turn (see _follower), whole instances at a time: a hand on the chin goes
    round with the face in one piece, even its parts that reach further out."""
    out, inst = set(), {}
    for lf in scene.leaves:
        if lf.classes:
            inst.setdefault((lf.classes[0], lf.data.get('n', '?')), []).append(lf)
        elif _follower(lf, cx, cy, r):
            out.add(lf.i)
    for lfs in inst.values():
        ok = [lf for lf in lfs if _follower(lf, cx, cy, r)]
        if not ok:
            continue
        b = geo.union([lf.box for lf in lfs if lf.box])
        if math.hypot((b[0] + b[2]) / 2 - cx, (b[1] + b[3]) / 2 - cy) < 1.3 * r:
            out.update(lf.i for lf in lfs if lf.box and 'face' not in lf.classes and not C('arm', 'cuff', 'shadow')(lf))
    return out


def _follower(lf, cx, cy, r):
    """A part left out of a turn's selection that still belongs to the turning face, so it must go round with it (on
    top of its own movement): a tear, a drop of sweat, teeth, a hand on the face, a hat, horns, a halo... Not the head
    disc and its shading (class face, or unnamed and as wide as the head), not arms and cuffs (they hold on to the
    body or the tile's edge), not a shadow on the ground."""
    if not lf.box or 'face' in lf.classes or C('arm', 'cuff', 'shadow')(lf) or GROUND(lf):
        return False
    bx, by = (lf.box[0] + lf.box[2]) / 2, (lf.box[1] + lf.box[3]) / 2
    return math.hypot(bx - cx, by - cy) < 1.3 * r


MARKS = ('lines', 'rays', 'speed', 'trail')      # marks drawn beside a thing to suggest movement: they stay put in the tile
LIQUIDS = ('sweat', 'tear', 'drool', 'bubble', 'stream', 'drop', 'snot')   # lying ON the face: they turn exactly like the features


def apply_turns(scene):
    """The turns asked for with turn3d, as groups (see there). Everything on the face goes round with it, as rigid
    pieces: overlapping parts (a mouth and its teeth) share one movement; the parts the turn's selection leaves out
    but that sit on the face (tears, sweat, hands on it, hats, horns) follow it too, their own movement on top."""
    for ti, T in enumerate(getattr(scene, 'turns', [])):
        cx, cy, r = T['sphere'] or sphere_of(scene)
        solid = _solid_head(scene, T, r)
        if solid:
            # a head that is not a ball (a skull, an alien, a ghost, a robot, a cat): the solid itself turns (see the
            # end of the loop); what is drawn on it only adds a little parallax, so it never leaves the outline
            T['full'] = T['stops']
            T['stops'] = [(p, y * .35, pi * .35) for p, y, pi in T['stops']]
            T['disc'] = False
        paths = scene.assign()
        buckets, order, run, last = {}, [], 0, None
        fw = T.get('follow', True)
        fol = _followers(scene, cx, cy, r) if fw else set()
        if isinstance(fw, tuple):          # followers, but not these (drops flying off on their own)
            fol = {i for i in fol if not set(scene.leaves[i].classes) & set(fw)}
        # the motion marks (lines, rays beside a face or a hand) are never carried by a turn
        fol = {i for i in fol if not set(scene.leaves[i].classes) & set(MARKS)}
        tsel = T["sel"]
        T["sel"] = lambda lf, tsel=tsel: tsel(lf) and not set(lf.classes) & set(MARKS)
        takes = [lf for lf in scene.leaves if lf.classes and lf.box and 'face' not in lf.classes and
                 (T["sel"](lf) or lf.i in fol)]

        def surface(lf):
            # unnamed shapes as big as the head are its surface (its body, a shading, a tint): they stay - unless
            # they lie inside a named part that moves (the teeth of a wide grin inside its mouth); a smaller marking
            # (a clown's painted mouth) goes round with the face
            if lf.classes or not lf.box:
                return False
            w, h = lf.box[2] - lf.box[0], lf.box[3] - lf.box[1]
            sf = T.get('surf')
            if not (w > 1.6 * r or (w > 1.3 * r and h > 1.3 * r) or (sf and w > sf * r and h > .8 * sf * r)):
                return False
            return not any(lf.box[0] >= q.box[0] - 1 and lf.box[1] >= q.box[1] - 1 and lf.box[2] <= q.box[2] + 1 and
                           lf.box[3] <= q.box[3] + 1 for q in takes)
        for lf, p in zip(scene.leaves, paths):
            if not (T["sel"](lf) or lf.i in fol or (not lf.classes and lf.box and lf.box[2] - lf.box[0] > 1.1 * r)) or surface(lf):
                last = None
                continue
            par = p[-1].name if p else None
            if lf.classes:
                key = (par, lf.classes[0], lf.data.get('n', '?'))
            else:
                # unnamed shapes go together while they touch (the layers of one ear), not two ears apart
                prev = buckets.get((par, '_', run)) if last == ('_', par) else None
                pb = geo.union([q.box for q in prev if q.box]) if prev else None
                near = pb and lf.box and not (lf.box[0] > pb[2] + 2 or lf.box[2] < pb[0] - 2 or
                                              lf.box[1] > pb[3] + 2 or lf.box[3] < pb[1] - 2)
                if not near:
                    run += 1
                key = (par, '_', run)
            last = ('_', par) if not lf.classes else None
            if key not in buckets:
                buckets[key] = []
                order.append(key)
            buckets[key].append(lf)
        boxes = [(geo.union([lf.box for lf in buckets[key] if lf.box]),) for key in order]
        moving = {lf.i for key in order for lf in buckets[key]}
        still_boxes = [lf.box for lf in scene.leaves if lf.box and lf.i not in moving and ('face' in lf.classes or surface(lf))
                       and lf.box[2] - lf.box[0] > 1.5 * r]
        disc_i = min((lf.i for lf in scene.leaves if 'face' in lf.classes and lf.box and lf.box[2] - lf.box[0] > 1.5 * r), default=None)
        for cl in _rigid(boxes, 1.8 * r):
            b = geo.union([boxes[k][0] for k in cl if boxes[k][0]])
            if not b:
                continue
            bx, by = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
            kname = f'q{ti}x{cl[0]}'
            anc = _anchor(cx, cy, r, b)
            # a part drawn inside the head's still outline (a cat's inner ear) is only carried; one sticking out of it
            # (a wig's tuft) is foreshortened too
            held = any(sb[0] - 1 <= b[0] and sb[1] - 1 <= b[1] and b[2] <= sb[2] + 1 and b[3] <= sb[3] + 1 for sb in still_boxes)
            ids_cl = [lf.i for k in cl for lf in buckets[order[k]]]
            # behind the head and sticking out of it (a wig's tuft): carried round its attachment, like a rim part
            behind = disc_i is not None and max(ids_cl) < disc_i and (b[0] < cx - r + 2 or b[2] > cx + r - 2 or b[1] < cy - r + 2)
            if behind:
                anc = (min(max(cx, b[0]), b[2]), min(max(cy, b[1]), b[3]))
                if anc == (bx, by):
                    behind = False
            if any(set(scene.leaves[i].classes) & (set(LIQUIDS) | set(BALLS.get(scene.name.split('-')[0], ()))) for i in ids_cl):
                # a drop, a tear, drool, a bubble lies on the face's surface: the full shift and foreshortening of the
                # surface where it is (its own movement plays on top), never the reduced shift of a rim part
                anc = (bx, by)
                scene.kf(kname, _turn_kf(cx, cy, r, bx, by, T['stops'], T['depth'], None, True, 1.0, surface=True))
            else:
                scene.kf(kname, _turn_kf(cx, cy, r, bx, by, T['stops'], T['depth'], anc, not held, .25 if behind else 1.0))
            for k in cl:
                key = order[k]
                ids = frozenset(lf.i for lf in buckets[key])
                scene.group(f'q{ti}x{k}', lambda lf, ids=ids: lf.i in ids, A(kname, T['dur'], T['timing'], T['delay'], T['alt']),
                            anc, key[0])
        if solid:
            _turn_solid(scene, ti, T, cx, cy, r)
        if T.get('disc') is not False:
            _turn_disc(scene, ti, T, cx, cy, r)
    scene.turns = []


SOLID_BEHIND = {'2620': (0, 6)}     # leaves behind a solid head that turn apart from it, by index
BALLS = {'1f921': ('nose',)}      # round parts on a face that keep their volume while it turns (a clown's red nose)
_INFO = {}


def _solid_head(scene, T, r):
    """Does this turn need the head itself to turn as a solid: a face that is not a plain ball (a skull, an alien, a
    ghost, a robot, a cat, an animal's face, a moon with a face) - not a person (a face under hair keeps its turn)."""
    if getattr(scene, 'solid_face', False):     # an animal's face (an_face): never a plain ball, whatever its name
        return True
    disc = [lf for lf in scene.leaves if 'face' in lf.classes and lf.box and lf.box[2] - lf.box[0] > 1.5 * r]
    if not disc:       # an unnamed head (a poo swirl, a moon, a sun): its big unnamed shapes
        disc = [lf for lf in scene.leaves if not lf.classes and lf.box and lf.box[2] - lf.box[0] > 1.5 * r and not GROUND(lf)]
    if disc and all(lf.xml.lstrip().startswith(('<circle', '<ellipse')) for lf in disc):
        return False
    if not _INFO:
        _INFO.update(info())
    e = _INFO.get(scene.name.split('-')[0]) or _INFO.get(scene.name)
    if not e:
        return False
    g, n = e[2], e[1]
    return g == 'Smileys & Emotion' or ('face' in n and g in ('Animals & Nature', 'Travel & Places'))


def _turn_solid(scene, ti, T, cx, cy, r):
    """The head of a solid turn (see _solid_head): the whole head turns in depth - its outline narrowing and
    leaning, its far side shading - carrying everything drawn on it; parts much wider than the head (crossed bones
    behind a skull) stay out of it."""
    names = {g.name for g in scene.groups}
    name = next(f'hd{k}' for k in range(ti, ti + 99) if f'hd{k}' not in names)      # turns applied twice: hd0, hd1
    stops = [_st(p, yaw=y * .8, pitch=pi * .8, dx=math.sin(math.radians(y)) * r * .1) for p, y, pi in T['full']]
    out = SOLID_BEHIND.get(scene.name.split('-')[0])
    back = (lambda lf: out[0] <= lf.i <= out[1]) if out else (lambda lf: False)       # noqa: E731
    sel = lambda lf: not GROUND(lf) and not back(lf) and not (lf.box and lf.box[2] - lf.box[0] > 2.3 * r)  # noqa: E731
    if out:
        # the crossed bones behind a skull turn a little, much less than the head
        solid3d(scene, name.replace('hd', 'hb'), back, [_st(p, yaw=y * .25, pitch=pi * .25) for p, y, pi in T['full']], T['dur'],
                (cx, cy), None, T['timing'], T['delay'], .2, T['alt'])
    tops = [g for g in scene.groups if g.parent is None]
    n0 = min((scene.groups.index(g) for g in tops), default=len(scene.groups))
    g = solid3d(scene, name, sel, stops, T['dur'], (cx, cy), None, T['timing'], T['delay'], .34, T['alt'])
    scene.groups.remove(g)
    scene.groups.insert(n0, g)
    for q in tops:
        if q is not g and all(sel(lf) for lf in scene.leaves if q.sel(lf)):
            q.parent = name


def _turn_disc(scene, ti, T, cx, cy, r):
    """The head disc of a turn (see turn3d): narrowed across the turn, and shaded on its far side."""
    disc = [lf for lf in scene.leaves if 'face' in lf.classes and lf.box and lf.box[2] - lf.box[0] > 1.5 * r]
    if not disc:
        return
    if T['disc'] is None and not all(lf.xml.lstrip().startswith(('<circle', '<ellipse')) for lf in disc):
        return             # by default only a round head (a smiley's ball), not a person's face under the hair
    y0, p0 = T['rest']

    def squash(a):
        return 1 - .6 * (1 - math.cos(math.radians(a)))

    sk, ok = '', {'l': '', 'r': '', 't': '', 'b': ''}
    for pct, yaw, pitch in T['stops']:
        sx = squash(y0 + yaw) / squash(y0)
        sy = squash(p0 + pitch) / squash(p0)
        sk += f'{num(pct)}%{{transform:scale({num(round(sx, 4))},{num(round(sy, 4))})}}'
        op = {'l': max(0, yaw), 'r': max(0, -yaw), 't': max(0, -pitch), 'b': max(0, pitch)}
        for side in ok:
            ok[side] += f'{num(pct)}%{{opacity:{num(round(.4 * min(1, op[side] / 30), 3))}}}'
    name = f'qd{ti}'
    scene.kf(name, sk)
    ids = frozenset(lf.i for lf in disc)
    scene.group(name, lambda lf, ids=ids: lf.i in ids, A(name, T['dur'], T['timing'], T['delay'], T['alt']), (cx, cy))
    used = [sd for sd in ok if re.search(r'opacity:0?\.\d*[1-9]', ok[sd])]
    grad = {'l': (0, 0, 1, 0), 'r': (1, 0, 0, 0), 't': (0, 0, 0, 1), 'b': (0, 1, 0, 0)}
    xml = ''
    for sd in used:
        gid = f'qs{ti}{sd}{scene.name.replace("-", "_")}'
        x1, y1, x2, y2 = grad[sd]
        scene.extra_defs += (f'<linearGradient id="{gid}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">'
                             f'<stop offset="0" stop-color="#3a1800" stop-opacity=".85"/>'
                             f'<stop offset=".22" stop-color="#3a1800" stop-opacity=".35"/>'
                             f'<stop offset=".5" stop-color="#3a1800" stop-opacity="0"/></linearGradient>')
        xml += (f'<circle class="{gid}" cx="{num(cx)}" cy="{num(cy)}" r="{num(r)}" fill="url(#{gid})" opacity="0"/>')
        scene.kf(gid, ok[sd])
        scene.extra_css += f'.{gid}{{animation:{A(gid, T["dur"], T["timing"], T["delay"], T["alt"])}}}'
    disc[-1].xml += xml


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


def head(s, anim, origin='b', loop=2.4, keep=FACE_FLY, turn=True):
    """The face moves (all but what flies off it); returns the parent name for its features."""
    s.loop = loop
    if anim:
        s.group('head', NOT(C(*keep)), anim, origin)
        if turn:
            auto_turn(s, anim)
        return 'head'
    return None


def blink(s, par, dur=2.4, part='eye', delay=0.0):
    for k, (sel, _) in enumerate(lr(s, part)):
        s.group(f'bl{k}', sel, A('blink', dur, 'linear', delay), 'c', par)


def feature(s, name, part, anim, origin='c', par='head'):
    """A named part with its own movement; with it the unnamed shapes drawn inside it (the teeth and the tongue in a
    mouth), which would otherwise be left behind."""
    if s.has(part) if isinstance(part, str) else s.sel(part):
        sel = C(part) if isinstance(part, str) else part
        if isinstance(part, str):
            b = s.box(sel)
            inner = frozenset(lf.i for lf in s.leaves if not lf.classes and lf.box and b and lf.box[0] >= b[0] - 1 and
                              lf.box[1] >= b[1] - 1 and lf.box[2] <= b[2] + 1 and lf.box[3] <= b[3] + 1)
            if inner:
                sel = OR(sel, lambda lf, inner=inner: lf.i in inner)
        s.group(name, sel, anim, origin, par)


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
    # with the hat's dark inside drawn under it (it would stay behind as a ghost)
    feature(s, 'hat', OR(C('hat'), lambda lf: not lf.classes and lf.box == (15, 15, 114, 56) or (lf.box and list(lf.box) == [15, 15, 114, 56])), A('hattip', 2.4),
            lambda b: (b[2] - 12, b[3] - 6), par)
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


def _swing(amp, rest, n=16):
    """A swing of +-amp degrees through the front, started where the still is drawn (rest), as stops relative to it."""
    ph = math.asin(max(-1, min(1, rest / amp)))
    return [(round(100 * i / n, 3), amp * math.sin(2 * math.pi * i / n + ph) - rest) for i in range(n + 1)]


@rich('1f642-200d-2194')
def head_shake(s):  # 🙂‍↔️ no no: the head turns round its upright axis, right and left (no sliding): the face
    # (eyes, brows, mouth and the shine) goes round the ball, the disc narrows a little at each side and its far side
    # darkens; the lines flash
    s.loop = 1.2
    rest = -9                                    # the still is drawn turned a little to the left
    hl = [lf.i for lf in s.leaves if 'face' in lf.classes and lf.box and lf.box[2] - lf.box[0] < 60]
    sel = lambda lf: NOT(C(*TURN_STILL))(lf) or lf.i in hl
    turn3d(s, [(t, y, 0) for t, y in _swing(30, rest)], 1.2, 'linear', sel=sel, disc=True, rest=(rest, 0))
    s.each('ln', C('lines'), A('linesflick', .6), 'c', stagger=.3)


@rich('1f642-200d-2195')
def head_nod(s):  # 🙂‍↕️ yes yes: the head tips round its crosswise axis, down and up (no sliding): the features go
    # down the ball and up again, the disc shortens a little, the shine moves the other way; the lines flash
    s.loop = 1.2
    rest = -7                                    # the still is drawn nodding a little down
    sw = _swing(20, rest)
    turn3d(s, [(t, 0, p) for t, p in sw], 1.2, 'linear', disc=True, rest=(0, rest))
    r = 51
    body = ''.join(f'{num(t)}%{{transform:translateY({num(round(.25 * r * (math.sin(math.radians(rest + p)) - math.sin(math.radians(rest))), 2))}px)}}'
                   for t, p in sw)
    s.kf('shine', body)
    hl = frozenset(lf.i for lf in s.leaves if 'face' in lf.classes and lf.box and lf.box[2] - lf.box[0] < 60)
    s.group('shine', lambda lf: lf.i in hl, A('shine', 1.2, 'linear'), 'c')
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


# ====================================================================== 8. the review pass: one emoji at a time
# Every emoji looked at on its own: a movement that fits what it means, and that moves in depth (a face turns round
# its ball, things open, unroll, come towards the viewer) rather than sliding or spinning flat. These replace the
# choreographies above for the same emojis.

def redo(*names):
    def reg(fn):
        for n in names:
            RICH[n] = fn
        return fn
    return reg


def T_look(y=14, p=0.0):
    """Looking to one side, then the other, and back to the front."""
    return [(0, 0, 0), (15, -y, p), (40, -y, p), (60, y, p), (85, y, p), (100, 0, 0)]


def T_side(y=16, p=0.0, hold=(20, 70)):
    """Turning to one side (yaw y), staying there, and back."""
    return [(0, 0, 0), (hold[0], y, p), (hold[1], y, p), (min(hold[1] + 20, 100), 0, 0), (100, 0, 0)]


def T_nod(p=-12):
    return [(0, 0, 0), (50, 0, p), (100, 0, 0)]


def T_laugh(p=14, y=6):
    """Laughing: the head thrown back (chin up), rocking a little from side to side."""
    return [(0, 0, 0), (25, -y, p), (50, 0, p * .5), (75, y, p), (100, 0, 0)]


def T_shake(y=20):
    return [(0, 0, 0), (25, -y, 0), (75, y, 0), (100, 0, 0)]


def T_droop(p=-14, y=0.0):
    """The head sinks (chin down), stays, and comes back up."""
    return [(0, 0, 0), (35, y, p), (75, y, p), (100, 0, 0)]


def face_head(s, kf=None, dur=2.4, origin='b', keep=FACE_FLY):
    """The face as a whole (bob, rock...): the parent of its features. No turn of its own (see turn3d)."""
    if kf:
        s.group('head', NOT(C(*keep)), A(kf, dur), origin)
        return 'head'
    return None


KF.update({
    'rockr': '0%,100%{transform:rotate(0)}25%{transform:rotate(-9deg)}75%{transform:rotate(9deg)}',
    'bounce2': '0%,100%{transform:translateY(0)}50%{transform:translateY(-2px)}',
    'laughbob': '0%,100%{transform:translateY(0)}50%{transform:translateY(-1.6px)}',
    'meltpitch': '0%,100%{transform:translateY(0)}50%{transform:translateY(1px)}',
})


@redo('1f600', '1f603')
def r_grinning(s):  # 😀 😃 happy: bouncing with the grin, looking to one side and the other (the face turns round)
    s.loop = 2.4
    par = face_head(s, 'bob', .6)
    turn3d(s, T_look(14, 4), 2.4)
    feature(s, 'mouth', 'mouth', A('smile', 1.2), 'c', par)
    blink(s, par, 2.4)


@redo('1f604')
def r_smiley(s):  # 😄 laughing with the eyes closed: the head goes back with each laugh and rocks from side to side
    s.loop = 1.2
    par = face_head(s, 'laughbob', .6)
    turn3d(s, T_laugh(12, 10), 1.2)
    feature(s, 'eyes', 'eyec', A('squint', .6), 'c', par)
    feature(s, 'mouth', 'mouth', A('laugh', .6), 'c', par)


@redo('1f601')
def r_beaming(s):  # 😁 a proud grin: the chin lifts and the face turns a little to show off the teeth, which grin wider
    s.loop = 2.4
    par = face_head(s)
    turn3d(s, [(0, 0, 0), (30, -10, 10), (50, -10, 10), (75, 10, 6), (90, 0, 0), (100, 0, 0)], 2.4)
    feature(s, 'mouth', 'mouth', A('widen', 1.2), 'c', par)
    feature(s, 'eyes', 'eyec', A('squint', 1.2), 'c', par)
    feature(s, 'cheeks', 'cheek', A('cheekglow', 1.2), 'c', par)


@redo('1f606')
def r_laughing(s):  # 😆 laughing hard: the head thrown back, shaking with the laugh, eyes squeezed shut
    s.loop = 1.2
    par = face_head(s, 'laughbob', .6)
    turn3d(s, [(0, 0, 0), (12, -12, 14), (25, 0, 8), (37, 12, 14), (50, 0, 6), (62, -10, 12), (75, 0, 8),
               (87, 10, 12), (100, 0, 0)], 1.2)
    feature(s, 'eyes', 'eyec', A('squeeze', .6), 'c', par)
    feature(s, 'mouth', 'mouth', A('laugh', .6), 'c', par)


@redo('1f605')
def r_sweat_smile(s):  # 😅 a nervous laugh: the face turns away a little, chin tucked, laughing it off; the drop runs down
    s.loop = 2.4
    par = face_head(s, 'laughbob', .6, keep=('tear', 'sweat'))
    turn3d(s, [(0, 0, 0), (25, -14, -6), (60, -14, -6), (80, 4, 2), (100, 0, 0)], 2.4, sel=NOT(C('face', 'tear', 'sweat')))
    feature(s, 'mouth', 'mouth', A('laugh', .6), 'c', par)
    feature(s, 'eyes', 'eyec', A('squint', .6), 'c', par)
    s.each('sw', C('tear', 'sweat'), A('slide', 2.4), 'c')


@redo('1f923')
def r_rofl(s):  # 🤣 rolling with laughter: the ball rolls one way and the other, the face turning with it; the tears fly
    s.loop = 1.2
    par = face_head(s, 'rockr', 1.2, 'c', keep=('tear',))
    turn3d(s, [(0, 0, 0), (25, -22, 6), (75, 22, 6), (100, 0, 0)], 1.2)
    feature(s, 'eyes', 'eyec', A('squint', .6), 'c', par)
    feature(s, 'mouth', 'mouth', A('laugh', .6), 'c', par)
    for k, (sel, b) in enumerate(lr(s, 'tear')):
        side = -1 if k == 0 else 1
        s.group(f't{k}', sel, A(f'tf{k}', 1.2, 'ease-out', -.66), 'c')
        s.kf(f'tf{k}', tear_kf(-18 * side, -10, 0))


@redo('1f602')
def r_joy(s):  # 😂 tears of joy: the head thrown back laughing, rocking; the tears keep flying out of the eyes
    s.loop = 1.2
    par = face_head(s, 'laughbob', .6, keep=('tear',))
    turn3d(s, T_laugh(14, 10), 1.2)
    s.group('eyes', C('eyec'), A('squint', .6), 'c', par)
    s.group('mouth', C('mouth'), A('laugh', .6), 'c', par)
    for k, (inst, side) in enumerate(zip(s.instances(C('tear')), (1, -1))):
        s.group(f't{k}', AND(C('tear'), lambda lf, i=inst: lf.data.get('n') == i), A(f'tf{k}', 1.2, 'ease-out', -.66), 'c')
        s.kf(f'tf{k}', tear_kf(22 * side, -12, 0))


@redo('1f642')
def r_slight_smile(s):  # 🙂 calm and content: the face turns slowly to look one way and the other, a blink
    s.loop = 4.8
    turn3d(s, T_look(16, 2), 4.8)
    feature(s, 'mouth', 'mouth', A('smile', 2.4), 'c')
    blink(s, None, 2.4)


@redo('1f643')
def r_upside_down(s):  # 🙃 silly: the upside-down head rocks and turns from side to side, a blink
    s.loop = 2.4
    par = face_head(s, 'wobble', 2.4, 'c')
    turn3d(s, T_shake(16), 2.4)
    blink(s, par, 2.4)
    feature(s, 'mouth', 'mouth', A('smile', 1.2), 'c', par)


@redo('1fae0')
def r_melting(s):  # 🫠 melting: the head sinks and spreads into the puddle, the face tipping forward with it, then pulls up
    s.loop = 2.4
    par = face_head(s, 'melt', 2.4, 'b', keep=())
    turn3d(s, [(0, 0, 0), (50, 0, -14), (100, 0, 0)], 2.4)
    blink(s, par, 2.4)


@redo('1faeb')
def r_cracking(s):  # 🫫 cracking under the strain: the face trembles (turning a little each way), the brows lift
    s.loop = 2.4
    turn3d(s, [(0, 0, 0), (10, -5, 0), (20, 5, 0), (30, -5, 0), (40, 5, 0), (50, 0, 0), (100, 0, 0)], 1.2)
    feature(s, 'brows', 'brow', A('browlift', 2.4), 'c', None)
    blink(s, None, 2.4)


def orbit3d(s, part, dur=2.4, rx=6.0, ry=2.5, near=1.15, far=.8, parent=None, stagger=None):
    """Small things (hearts, stars) going round the head in depth: along an ellipse, bigger and brighter in front,
    smaller and fainter behind; each starts where it is drawn (frame 0 = the still)."""
    insts = s.instances(C(part))
    for k, n in enumerate(insts):
        side = 1 if k % 2 == 0 else -1                               # every other one goes round the other way
        name = f'orb{part}{k % 2}'
        body = ''
        for i in range(9):
            a = 2 * math.pi * i / 8
            dx, dy = side * rx * math.sin(a), ry * (1 - math.cos(a))      # 0: where it is drawn (in front)
            depth = (1 + math.cos(a)) / 2                            # 1 in front, 0 behind
            sc = far + (near - far) * depth
            sc0 = far + (near - far)
            sc /= sc0
            op = .55 + .45 * depth
            body += f'{num(round(100 * i / 8, 2))}%{{transform:translate({num(round(dx, 2))}px,{num(round(-dy, 2))}px) scale({num(round(sc, 3))});opacity:{num(round(op, 2))}}}'
        s.kf(name, body)
        st = stagger or 0
        s.group(f'ob{k}', inst(part, n), A(name, dur, 'ease-in-out', -k * st if k else 0), 'c', parent)


KF.update({
    'tiltd': '0%,100%{transform:rotate(0)}50%{transform:rotate(-5deg)}',
    'halo3d': '0%,100%{transform:translateY(0) scale(1,1);opacity:1}50%{transform:translateY(2px) scale(.96,.7);opacity:.85}',
    'kissfly3d': '0%,30%{transform:translate(0,0) scale(1);opacity:1}75%{transform:translate(-5px,-9px) scale(1.3);opacity:.9}'
                 '90%{transform:translate(-6px,-11px) scale(1.4);opacity:0}91%{transform:translate(-2px,2px) scale(.3);opacity:0}100%{transform:translate(0,0) scale(1);opacity:1}',
    'pushkiss': '0%,100%{transform:scale(1,1)}50%{transform:scale(1.18,1.22)}',
    'heartpop': '0%,40%,100%{transform:scale(1)}10%{transform:scale(1.2)}20%{transform:scale(1.02)}30%{transform:scale(1.12)}',
})


@redo('1f609')
def r_wink(s):  # 😉 a knowing wink: the head tips to the winking side with a little nod, the eye squeezes, the smile widens
    s.loop = 2.4
    par = face_head(s, 'tiltd', 2.4)
    turn3d(s, [(0, 0, 0), (35, 12, -8), (65, 12, -8), (100, 0, 0)], 2.4)
    feature(s, 'wink', 'eyec', A('squeeze', 1.2), 'c', par)
    feature(s, 'mouth', 'mouth', A('widen', 1.2), 'c', par)
    blink(s, par, 2.4)


@redo('1f60a', '263a')
def r_blushing(s):  # 😊 ☺️ shy and happy: the face turns a little away and down, coyly, and back; the cheeks glow
    s.loop = 2.4
    par = face_head(s, 'tilt', 2.4)
    turn3d(s, [(0, 0, 0), (30, -12, -8), (60, -12, -8), (85, 6, 0), (100, 0, 0)], 2.4)
    feature(s, 'cheeks', 'cheek', A('cheekglow', 1.2), 'c', par)
    feature(s, 'mouth', 'mouth', A('smile', 1.2), 'c', par)


@redo('1f607')
def r_halo(s):  # 😇 innocent: the eyes and face lift to the sky, the head tilts sweetly; the halo floats and tips in depth
    s.loop = 2.4
    s.group('halo', C('halo'), A('halo3d', 2.4), 'c')
    par = face_head(s, 'tilt', 2.4, keep=('halo',))
    turn3d(s, [(0, 0, 0), (40, -8, 10), (70, 8, 10), (100, 0, 0)], 2.4, sel=NOT(C('face', 'halo')))
    feature(s, 'cheeks', 'cheek', A('cheekglow', 1.2), 'c', par)


@redo('1f970')
def r_hearts_around(s):  # 🥰 in love: the hearts go round the head in depth, the face sways dreamily, cheeks glow
    s.loop = 2.4
    par = face_head(s, 'tilt', 2.4, keep=('heart',))
    turn3d(s, [(0, 0, 0), (25, -12, 6), (75, 12, 6), (100, 0, 0)], 2.4, sel=NOT(C('face', 'heart')))
    orbit3d(s, 'heart', 2.4, 4.5, 2.0)
    feature(s, 'cheeks', 'cheek', A('cheekglow', 1.2), 'c', par)
    feature(s, 'mouth', 'mouth', A('smile', 1.2), 'c', par)


@redo('1f60d')
def r_heart_eyes(s):  # 😍 smitten: the heart eyes beat out towards the viewer, the face looks around and bobs, the grin grows
    s.loop = 2.4
    par = face_head(s, 'bob', .6)
    turn3d(s, T_look(12, 6), 2.4)
    s.each('h', C('heart'), A('heartpop', 1.2, 'ease-out'), 'c', par)
    s.group('mouth', C('mouth'), A('smile', .6), 'c', par)


@redo('1f929')
def r_star_struck(s):  # 🤩 dazzled: the face looks to one side and the other, and each time it stops the star eyes twinkle
    # (a pop with a small tilt, then they settle). No full spin: the stars' light and facets would turn with them.
    s.loop = 2.4
    par = face_head(s, 'bob', 1.2)
    turn3d(s, T_look(10, 6), 2.4)
    s.each('st', C('stareye'), A('starpop', 2.4), 'c', par)
    s.kf('starpop', '0%,10%,44%,60%,94%,100%{transform:rotate(0) scale(1)}'
                    '20%{transform:rotate(-8deg) scale(1.1)}28%{transform:rotate(-8deg) scale(.97)}36%{transform:rotate(-4deg) scale(1.03)}'
                    '70%{transform:rotate(8deg) scale(1.1)}78%{transform:rotate(8deg) scale(.97)}86%{transform:rotate(4deg) scale(1.03)}')
    s.group('mouth', C('mouth'), A('smile', 1.2), 'c', par)


@redo('1f618')
def r_kiss(s):  # 😘 blowing a kiss: the face turns to send it, the lips pucker, the heart flies off towards the viewer
    s.loop = 2.4
    par = face_head(s, 'tiltd', 2.4, keep=('heart',))
    turn3d(s, [(0, 0, 0), (25, 14, 4), (60, 14, 4), (90, 0, 0), (100, 0, 0)], 2.4, sel=NOT(C('face', 'heart')))
    feature(s, 'mouth', 'mouth', A('pushkiss', 1.2), 'c', par)
    blink(s, par, 2.4)
    s.each('h', C('heart'), A('kissfly3d', 2.4, 'ease-in-out'), 'c')


@redo('1f617', '1f619', '1f61a')
def r_kissing(s):  # 😗 😙 😚 a kiss: the face leans in, the puckered lips push out towards the viewer, a blink / cheeks glow
    s.loop = 2.4
    par = face_head(s)
    turn3d(s, [(0, 0, 0), (40, 6, -8), (60, 6, -8), (100, 0, 0)], 2.4)
    feature(s, 'mouth', 'mouth', A('pushkiss', 1.2), 'c', par)
    feature(s, 'cheeks', 'cheek', A('cheekglow', 1.2), 'c', par)
    blink(s, par, 2.4)


@redo('1f972')
def r_smiling_tear(s):  # 🥲 smiling through tears: the head drops a little and turns aside, a tear rolls down, the smile trembles
    s.loop = 2.4
    par = face_head(s, 'breathe', 2.4, keep=('tear',))
    turn3d(s, T_droop(-10, -8), 2.4, sel=NOT(C('face', 'tear')))
    s.each('t', C('tear'), A('tearroll', 2.4, 'ease-in', -.48), 't')
    feature(s, 'mouth', 'mouth', A('mtremble', .4), 'c', par)
    blink(s, par, 2.4)


KF.update({
    'wag3d': '0%,100%{transform:rotate(0) scale(1,1)}25%{transform:rotate(-9deg) scale(1,1.08)}75%{transform:rotate(9deg) scale(1,1.08)}',
    'wagfast3d': '0%,100%{transform:rotate(0) scale(1,1)}25%{transform:rotate(-13deg) scale(1,1.06)}75%{transform:rotate(13deg) scale(1,1.06)}',
    'pullback': '0%,70%,100%{transform:scale(1) translateY(0)}15%,50%{transform:scale(.96) translateY(-1px)}',
    'wobble0': '0%,100%{transform:rotate(0)}25%{transform:rotate(-5deg)}75%{transform:rotate(5deg)}',
})


def T_circle(y=16, p=10, n=8):
    """The head rolling round: the face goes round in a circle on the ball (from the front, back to the front)."""
    out = [(0, 0, 0)]
    for i in range(1, n + 1):
        a = 2 * math.pi * i / n
        out.append((round(100 * i / n, 2), round(y * math.sin(a), 2), round(p * (1 - math.cos(a)) / 2 * (1 if i <= n // 2 else 1), 2)))
    return out


@redo('1f60b')
def r_yum(s):  # 😋 savouring: "mmm" - the face turns towards the corner the tongue licks and nods, the cheeks glow
    s.loop = 2.4
    par = face_head(s, 'bob', 1.2)
    turn3d(s, [(0, 0, 0), (30, 12, -6), (55, 12, -6), (80, 0, 4), (100, 0, 0)], 2.4)
    feature(s, 'tongue', 'tongue', A('lick', 1.2), 't', par)
    feature(s, 'cheeks', 'cheek', A('cheekglow', 1.2), 'c', par)


@redo('1f61b')
def r_tongue_out(s):  # 😛 teasing: the face turns from side to side, the tongue wags and stretches out, a blink
    s.loop = 2.4
    par = face_head(s, 'tilt', 2.4)
    turn3d(s, T_shake(14), 2.4)
    feature(s, 'tongue', 'tongue', A('wag3d', .6), 't', par)
    blink(s, par, 2.4)


@redo('1f61c')
def r_winking_tongue(s):  # 😜 cheeky: a wink as the head tips and turns to that side, the tongue wags
    s.loop = 2.4
    par = face_head(s, 'tiltd', 2.4)
    turn3d(s, [(0, 0, 0), (30, 14, -4), (65, 14, -4), (100, 0, 0)], 2.4)
    feature(s, 'wink', 'eyec', A('squeeze', 1.2), 'c', par)
    feature(s, 'tongue', 'tongue', A('wag3d', .6), 't', par)
    blink(s, par, 2.4)


@redo('1f92a')
def r_zany(s):  # 🤪 crazy: the head rolls round in a circle (in 3D), the big and the small eye swap, the tongue wags fast
    s.loop = 1.2
    par = face_head(s, 'wobble0', 1.2)
    turn3d(s, T_circle(16, 12), 1.2, 'linear')
    eyes = lr(s, 'eye')
    big = max(range(len(eyes)), key=lambda k: eyes[k][1][2] - eyes[k][1][0]) if eyes else 0
    for k, (sel, _) in enumerate(eyes):
        s.group(f'z{k}', sel, A('zshrink' if k == big else 'zgrow', 1.2), 'c', par)
    s.kf('zshrink', '0%,100%{transform:scale(1)}50%{transform:scale(.86)}')
    s.kf('zgrow', '0%,100%{transform:scale(1)}50%{transform:scale(1.16)}')
    feature(s, 'tongue', 'tongue', A('wagfast3d', .4), 't', par)


@redo('1f61d')
def r_squinting_tongue(s):  # 😝 laughing with the tongue out: the head thrown back and shaking, the tongue wags
    s.loop = 1.2
    par = face_head(s, 'laughbob', .6)
    turn3d(s, T_laugh(12, 12), 1.2)
    feature(s, 'tongue', 'tongue', A('wagfast3d', .4), 't', par)
    feature(s, 'eyes', 'eyec', A('squeeze', .6), 'c', par)


@redo('1f911')
def r_money(s):  # 🤑 greedy delight: the dollar eyes pop out at the viewer, the face looks around, the tongue wags
    s.loop = 2.4
    par = face_head(s, 'bob', .6)
    turn3d(s, T_look(12, 4), 2.4)
    s.each('e', C('eye'), A('heartpop', 1.2), 'c', par)
    feature(s, 'tongue', 'tongue', A('wag3d', .6), 't', par)


@redo('1f917')
def r_hugging(s):  # 🤗 a hug: the hands reach out towards the viewer and squeeze in, the face leans in smiling
    s.loop = 2.4
    par = face_head(s, 'bob', 1.2, keep=('hand',))
    turn3d(s, [(0, 0, 0), (40, 0, -8), (60, 0, -8), (100, 0, 0)], 2.4)
    for k, (sel, b) in enumerate(lr(s, 'hand')):
        d = 1 if k == 0 else -1
        s.group(f'hd{k}', sel, A(f'hug{k}', 2.4), 'b')
        s.kf(f'hug{k}', f'0%,100%{{transform:translateX(0) rotate(0) scale(1)}}'
                        f'40%,60%{{transform:translateX({2.5 * d}px) rotate({7 * d}deg) scale(1.1)}}')
    feature(s, 'mouth', 'mouth', A('smile', 1.2), 'c', par)
    feature(s, 'cheeks', 'cheek', A('cheekglow', 1.2), 'c', par)


@redo('1f92d')
def r_giggle(s):  # 🤭 giggling behind the hand: the face turns a little away and down, shaking with giggles; the hand pats
    s.loop = 1.2
    par = face_head(s, 'laughshake', 1.2, keep=())
    turn3d(s, [(0, 0, 0), (25, -10, -4), (50, -6, -2), (75, -10, -4), (100, 0, 0)], 1.2)
    feature(s, 'hand', 'hand', A('pat', .6), 'c', par)
    feature(s, 'eyes', 'eyec', A('squint', .6), 'c', par)


@redo('1fae2')
def r_hand_over_mouth(s):  # 🫢 oh my! the head pulls back (chin up, smaller), the brows fly up, the eyes widen, the hand pats
    s.loop = 2.4
    par = face_head(s, 'pullback', 2.4, keep=())
    turn3d(s, [(0, 0, 0), (15, 0, 10), (50, 0, 10), (70, 0, 0), (100, 0, 0)], 2.4)
    feature(s, 'brows', 'brow', A('browfly', 2.4), 'c', par)
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('pop', 2.4), 'c', par)
    feature(s, 'hand', 'hand', A('patmouth', .6), 'b', par)


@redo('1fae3')
def r_peeking(s):  # 🫣 peeking: the face turns to look past the hand as it slides away from the eye, then hides again
    s.loop = 2.4
    par = face_head(s, 'breathe', 2.4, keep=('hand',))
    turn3d(s, [(0, 0, 0), (30, -12, 0), (60, -12, 0), (85, 0, 0), (100, 0, 0)], 2.4)
    hands = lr(s, 'hand')
    if hands:
        s.group('peek', hands[-1][0], A('peek', 2.4), lambda b: ((b[0] + b[2]) / 2, b[3]))
    blink(s, par, 2.4)


@redo('1f92b')
def r_shushing(s):  # 🤫 shh: the finger taps the lips, the face turns to check one side, then the other
    s.loop = 2.4
    turn3d(s, T_look(12, -4), 2.4, sel=NOT(C('face')))          # the finger stays on the lips as the face turns
    feature(s, 'hand', 'hand', A('tap', .6), 'c', None)
    blink(s, None, 2.4)


@redo('1f914')
def r_thinking(s):  # 🤔 pondering: the face turns up and aside to think, the hand strokes the chin, one brow lifts
    s.loop = 2.4
    par = face_head(s, 'tilt', 2.4, keep=())
    turn3d(s, [(0, 0, 0), (30, -12, 10), (70, -12, 10), (100, 0, 0)], 2.4)
    feature(s, 'hand', 'hand', A('stroke', 1.2), lambda b: (b[0] + (b[2] - b[0]) * .3, b[1] + 6), par)
    brows = lr(s, 'brow')
    if brows:
        s.group('brow', brows[-1][0], A('browup', 2.4), 'c', par)


@redo('1f910')
def r_zipper(s):  # 🤐 the zip really opens: the slider runs along, the two rows of teeth part behind it and the mouth
    # opens between them in a V (widest at the far end), then it runs back and the rows close again; the eyes follow it
    s.loop = 4.8
    sl = s.box(C('slider'))
    sx = (sl[0] + sl[2]) / 2 - 1                      # where the slider's middle sits on the teeth
    x0, x1 = 40.0, 95.0                               # how far it runs; the open end of the zip
    teeth = [lf for lf in s.leaves if not lf.classes and lf.xml.startswith('<rect') and lf.box
             and abs(lf.box[2] - lf.box[0] - 5.6) < .3 and lf.box[1] > 75]
    if not teeth:
        return
    band = s.leaves[teeth[0].i - 1]                   # the tape the teeth sit on
    yc = lambda x: 87.6 - .0012 * (x - 60) ** 2       # the line between the rows (it follows the smile)
    open_at = lambda x: .13 * (x - x0)                # how far each row has moved off that line, fully open
    top = [(x, yc(x) - open_at(x)) for x in [x0 + i * (x1 - x0) / 10 for i in range(11)]]
    bot = [(x, yc(x) + open_at(x)) for x, _ in reversed(top)]
    d = 'M' + 'L'.join(f'{num(round(x, 1))} {num(round(y, 1))}' for x, y in top + bot) + 'Z'
    s.extra_defs += ('<linearGradient id="zipgap" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a0c04"/>'
                     '<stop offset=".6" stop-color="#5a1c0c"/><stop offset="1" stop-color="#7a2a14"/></linearGradient>')
    band.xml += f'<g class="zipgap"><path d="{d}" fill="url(#zipgap)"/></g>'
    k0 = (x1 - sx) / (x1 - x0)
    s.extra_css += (f'.zipgap{{transform-box:view-box;transform-origin:{num(x1)}px {num(round(yc(x1), 1))}px;'
                    f'animation:zipgap 4.8s linear infinite}}')
    s.kf('zipgap', f'0%,10%{{transform:scale({num(round(k0, 3))});opacity:0}}12%{{opacity:1}}45%,60%{{transform:scale(1);opacity:1}}'
                   f'88%{{opacity:1}}90%,100%{{transform:scale({num(round(k0, 3))});opacity:0}}')
    s.kf('zipsl', f'0%,10%,90%,100%{{transform:translateX(0)}}45%,60%{{transform:translateX({num(round(x0 - sx, 1))}px)}}')
    s.group('slider', C('slider'), A('zipsl', 4.8, 'linear'), 'c')
    for k, lf in enumerate(teeth):
        x = (lf.box[0] + lf.box[2]) / 2
        if x <= x0 + 1 or x >= sx:
            continue
        up = -1 if (lf.box[1] + lf.box[3]) / 2 < yc(x) else 1
        ta = 10 + 35 * (sx - x) / (sx - x0)           # the slider passes it going out
        tc = 60 + 30 * (x - x0) / (sx - x0)           # and coming back
        sep = up * open_at(x)
        s.kf(f'zt{k}', f'0%,{num(round(ta, 1))}%,{num(round(tc, 1))}%,100%{{transform:translateY(0)}}'
                       f'45%,60%{{transform:translateY({num(round(sep, 2))}px)}}')
        s.group(f'zt{k}', lambda l, i=lf.i: l.i == i, A(f'zt{k}', 4.8, 'linear'), 'c')
    s.kf('zipeyes3', '0%,10%,90%,100%{transform:translate(0,0)}45%,60%{transform:translate(-2.4px,.8px)}')
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('zipeyes3', 4.8, 'linear'), 'c')
        s.group(f'b{k}', sel, A('blink', 2.4, 'linear'), 'c', f'e{k}')


KF.update({
    'fade3d': '0%,15%,90%,100%{opacity:1}50%,65%{opacity:.25}',
    'drift3d0': '0%,100%{transform:translateX(0) scale(1)}50%{transform:translateX(5px) scale(1.1)}',
    'drift3d1': '0%,100%{transform:translateX(0) scale(1)}50%{transform:translateX(-4px) scale(.9)}',
    'cringe': '0%,100%{transform:scale(1) translateY(0)}20%,70%{transform:scale(.97) translateY(1px)}',
})


@redo('1fae1')
def r_salute(s):  # 🫡 at attention: the hand snaps up to the brow, the chin lifts and the face looks straight ahead
    s.loop = 2.4
    par = face_head(s, 'nod', 2.4, keep=())
    turn3d(s, [(0, 0, 0), (20, 0, 8), (70, 0, 8), (90, 0, 0), (100, 0, 0)], 2.4)
    feature(s, 'hand', 'hand', A('salute', 2.4), lambda b: (b[0] + 6, b[3]), par)
    blink(s, par, 2.4)


@redo('1f928')
def r_raised_eyebrow(s):  # 🤨 skeptical: the head leans back and turns a little to eye you sideways, the brow goes up
    s.loop = 2.4
    par = face_head(s, 'leanback', 2.4)
    turn3d(s, [(0, 0, 0), (35, 12, 6), (75, 12, 6), (100, 0, 0)], 2.4)
    brows = lr(s, 'brow')
    if brows:
        s.group('brow', brows[-1][0], A('browup', 2.4), 'c', par)


@redo('1f611')
def r_expressionless(s):  # 😑 unimpressed: a sigh - the face sinks a little and turns aside, the mouth tightens
    s.loop = 2.4
    par = face_head(s, 'sigh', 2.4)
    turn3d(s, T_droop(-10, -6), 2.4)
    feature(s, 'mouth', 'mouth', A('tighten', 2.4), 'c', par)


@redo('1f636')
def r_no_mouth(s):  # 😶 speechless: the face turns to look to one side and the other, at a loss for words; a blink
    s.loop = 2.4
    turn3d(s, T_look(16, 0), 2.4)
    blink(s, None, 2.4)


@redo('1fae5')
def r_dotted_face(s):  # 🫥 wishing to vanish: the face turns away as it fades out, then comes back
    s.loop = 2.4
    s.group('face', ALL, A('fade3d', 2.4), 'c')
    turn3d(s, [(0, 0, 0), (40, -18, -4), (70, -18, -4), (95, 0, 0), (100, 0, 0)], 2.4, sel=C('eye'))
    blink(s, 'face', 2.4)


@redo('1f636-200d-1f32b')
def r_face_in_clouds(s):  # 😶‍🌫️ lost in the clouds: the puffs drift past at different depths, the face looks around, dazed
    s.loop = 2.4
    turn3d(s, T_look(12, 4), 2.4)
    for k, (sel, _) in enumerate(lr(s, 'puff')):
        s.group(f'cl{k}', sel, A(f'drift3d{k % 2}', 2.4), 'c')
    blink(s, None, 2.4)


@redo('1f60f')
def r_smirk(s):  # 😏 sly: the face turns to the side and the chin tips up, the smirk grows
    s.loop = 2.4
    par = face_head(s, 'tilt', 2.4)
    turn3d(s, [(0, 0, 0), (35, 14, 4), (75, 14, 4), (100, 0, 0)], 2.4)
    feature(s, 'mouth', 'mouth', A('smirk', 2.4), 'c', par)


@redo('1f612')
def r_unamused(s):  # 😒 not impressed: the face turns away and sinks a little
    s.loop = 2.4
    par = face_head(s, 'sigh', 2.4)
    turn3d(s, [(0, 0, 0), (35, 16, -8), (75, 16, -8), (100, 0, 0)], 2.4)


@redo('1f644')
def r_eye_roll(s):  # 🙄 an eye roll: the face tips back and sweeps from one side to the other while the eyes roll up
    s.loop = 2.4
    par = face_head(s, 'tilt', 2.4)
    turn3d(s, [(0, 0, 0), (20, -10, 4), (45, 0, 12), (70, 10, 4), (100, 0, 0)], 2.4, sel=NOT(C('face', 'eye')))
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('roll', 2.4), 'c', par)


@redo('1f62c')
def r_grimacing(s):  # 😬 awkward: the head pulls in and turns away, cringing, with a tremble; the teeth stretch wide
    s.loop = 2.4
    par = face_head(s, 'cringe', 2.4)
    turn3d(s, [(0, 0, 0), (20, -12, -6), (25, -10, -6), (30, -12, -6), (35, -10, -6), (40, -12, -6), (70, -12, -6),
               (90, 0, 0), (100, 0, 0)], 2.4)
    feature(s, 'mouth', C('mouth', 'teeth'), A('widen', 1.2), 'c', par)


KF.update({
    'wobblet0': '0%,100%{transform:rotate(0)}25%{transform:rotate(-6deg)}75%{transform:rotate(6deg)}',
    'cough': '0%,55%,80%,100%{transform:translateY(0) scale(1)}62%{transform:translateY(1.5px) scale(.98)}70%{transform:translateY(-.5px) scale(1)}',
    'coughmask': '0%,55%,80%,100%{transform:scale(1,1)}62%{transform:scale(1.06,1.05)}',
    'ouch': '0%,10%,100%{transform:translateY(0) scale(1)}18%{transform:translateY(-1px) scale(.97)}40%{transform:translateY(0) scale(1)}',
})


@redo('1f62e-200d-1f4a8')
def r_exhaling(s):  # 😮‍💨 phew: the chin lifts as the breath is blown out, the puff flies off, then the head relaxes
    s.loop = 2.4
    par = face_head(s, 'sigh', 2.4, keep=('puff',))
    turn3d(s, [(0, 0, 0), (25, -6, 10), (55, -6, 10), (85, 0, -4), (100, 0, 0)], 2.4, sel=NOT(C('face', 'puff')))
    feature(s, 'mouth', 'mouth', A('pucker', 2.4), 'c', par)
    s.each('pf', C('puff'), A('blow3d', 2.4, 'ease-out'), 'c')
    s.kf('blow3d', '0%,20%,100%{transform:translate(0,0) scale(1);opacity:1}55%{transform:translate(5px,2px) scale(1.3);opacity:0}'
                   '56%{transform:translate(0,0) scale(.4);opacity:0}')


@redo('1f925')
def r_lying(s):  # 🤥 the nose grows with the lie while the face turns away guiltily and the eyes dodge
    s.loop = 2.4
    turn3d(s, [(0, 0, 0), (30, -8, -3), (80, -8, -3), (100, 0, 0)], 2.4, sel=NOT(C('face', 'nose')))
    s.group('nose', C('nose'), A('nosegrow', 2.4), at_of(s, C('nose'), 'l'))
    blink(s, None, 2.4)


@redo('1fae8')
def r_shaking(s):  # 🫨 shaking all over: the head vibrates, turning rapidly from side to side; the lines flicker
    s.loop = 1.2
    s.group('head', NOT(C('lines')), A('shakeall', .2), 'c')
    turn3d(s, [(0, 0, 0), (25, -12, 0), (75, 12, 0), (100, 0, 0)], .2, sel=NOT(C('face', 'lines')))
    s.each('ln', C('lines'), A('linesflick', .4), 'c', stagger=.2)


@redo('1f60c')
def r_relieved(s):  # 😌 relief: the head tips back with a long breath out, then settles, smiling
    s.loop = 2.4
    par = face_head(s, 'sigh', 2.4)
    turn3d(s, [(0, 0, 0), (25, 0, 10), (50, 0, 10), (80, 0, -5), (100, 0, 0)], 2.4)
    feature(s, 'mouth', 'mouth', A('smile', 2.4), 'c', par)


@redo('1f614')
def r_pensive(s):  # 😔 lost in sad thoughts: the head drops forward and a little aside, the brows lift
    s.loop = 2.4
    par = face_head(s, 'sigh', 2.4)
    turn3d(s, T_droop(-16, -6), 2.4)
    feature(s, 'brows', 'brow', A('browup', 2.4), 'c', par)


@redo('1f62a')
def r_sleepy(s):  # 😪 nodding off: the head sinks forward slowly, then jerks back up; the bubble swells and shrinks
    s.loop = 2.4
    par = face_head(s, 'dozenod', 2.4, keep=('bubble',))
    feature(s, 'bubble', 'bubble', A('bubble', 2.4), at_of(s, C('bubble')), None)
    turn3d(s, [(0, 0, 0), (60, 4, -18), (72, 0, 4), (85, 0, 0), (100, 0, 0)], 2.4)       # the bubble stays on the nose


@redo('1f924')
def r_drooling(s):  # 🤤 dreaming of food: the face tips up dreamily to one side, the drool drips longer, then a slurp
    s.loop = 2.4
    par = face_head(s, 'tilt', 2.4)
    turn3d(s, [(0, 0, 0), (30, 10, 10), (70, 10, 10), (100, 0, 0)], 2.4, sel=NOT(C('face', 'drool')))
    s.group('drool', C('drool'), A('droop', 2.4), at_of(s, C('drool'), 't'), par)
    blink(s, par, 2.4)


@redo('1f634')
def r_sleeping(s):  # 😴 asleep: slow deep breaths, the head nodding gently forward, a snore; the Zs float up
    s.loop = 4.8
    par = face_head(s, 'slow', 4.8, keep=('zzz',))
    turn3d(s, [(0, 0, 0), (50, 4, -8), (100, 0, 0)], 4.8, sel=NOT(C('face', 'zzz')))
    feature(s, 'mouth', 'mouth', A('snore', 2.4), 'c', par)
    s.each('z', C('zzz'), A('zfloat', 2.4), 'c', stagger=.8)


@redo('1fae9')
def r_bags_eyes(s):  # 🫩 exhausted: the head hangs and sways slowly, the heavy lids droop and close
    s.loop = 2.4
    par = face_head(s, 'tilt', 2.4)
    turn3d(s, [(0, 0, 0), (25, -10, -10), (50, 0, -14), (75, 10, -10), (100, 0, 0)], 2.4, sel=NOT(C('face', 'eye')))
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('droopeye', 2.4), 'c', par)


@redo('1f637')
def r_mask(s):  # 😷 ill: breathing through the mask, then a cough - the head jerks forward and the mask puffs out
    s.loop = 2.4
    par = face_head(s, 'cough', 2.4)
    turn3d(s, [(0, 0, 0), (55, 0, 0), (62, -4, -10), (72, 0, 2), (85, 0, 0), (100, 0, 0)], 2.4, sel=NOT(C('face', 'mask')))
    feature(s, 'mask', 'mask', A('coughmask', 2.4), 'c', par)
    blink(s, par, 2.4)


@redo('1f912')
def r_fever(s):  # 🤒 feverish: the head sways weakly in 3D, the thermometer bobs in the mouth, the cheeks burn
    s.loop = 2.4
    par = face_head(s, 'tilt', 2.4)
    turn3d(s, [(0, 0, 0), (25, -10, -6), (75, 10, -6), (100, 0, 0)], 2.4)
    feature(s, 'thermo', 'thermo', A('wobblet0', 1.2), at_of(s, C('thermo')), par)
    feature(s, 'cheeks', 'cheek', A('cheekglow', 1.2), 'c', par)
    blink(s, par, 2.4)


@redo('1f915')
def r_head_bandage(s):  # 🤕 ouch: the head flinches back and turns away from the hurt, the sore spot throbs, a wince
    s.loop = 1.2
    par = face_head(s, 'ouch', 1.2)
    turn3d(s, [(0, 0, 0), (15, -10, 6), (45, -6, 2), (100, 0, 0)], 1.2)
    feature(s, 'bandage', 'bandage', A('throb', 1.2), 'c', par)
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('wince', 1.2), 'c', par)


KF.update({
    'woozy0': '0%,100%{transform:rotate(0)}25%{transform:rotate(-4deg)}50%{transform:rotate(0) translateY(-1px)}75%{transform:rotate(4deg)}',
    'shiver': '0%,100%{transform:translateX(0)}25%{transform:translateX(-.8px)}75%{transform:translateX(.8px)}',
    'jolt': '0%,30%,100%{transform:translateY(0) scale(1)}38%{transform:translateY(-2px) scale(1.03)}55%{transform:translateY(0) scale(1)}',
    'spray3d': '0%,40%,100%{transform:translate(0,0) scale(1);opacity:1}62%{transform:translate(0,3px) scale(1.45);opacity:0}'
               '63%{transform:translate(0,0) scale(.3);opacity:0}80%{transform:translate(0,0) scale(1);opacity:1}',
    'flip3d': '0%,100%{transform:translateY(0) scale(1,1)}25%{transform:translateY(1px) scale(-.1,1)}50%{transform:translateY(2px) scale(-1,1)}'
              '75%{transform:translateY(1px) scale(.1,1)}',
    'hornroll': '0%,15%,80%,100%{transform:rotate(15.4deg) scaleX(1) rotate(-15.4deg)}'
                '50%,62%{transform:rotate(15.4deg) scaleX(.22) rotate(-15.4deg)}',
    'cheekpuff': '0%,15%,80%,100%{transform:scale(1)}50%,62%{transform:scale(.88)}',
    'drip0': '0%,100%{transform:translateY(0);opacity:1}60%{transform:translateY(5px);opacity:1}75%{transform:translateY(7px);opacity:0}'
             '76%{transform:translateY(-2px);opacity:0}',
})


def flip3d_at(s, name, sel, dur, at, parent=None, drop=1.5):
    """A flat piece (confetti, a card, a leaf) tumbling over once in depth: it narrows to its edge, shows its back
    (mirrored) and comes round again, sinking a little; the turn starts at `at` percent, at rest before and after."""
    a0, a1, a2, a3 = at, at + 12.5, at + 25, at + 50
    s.kf(name, f'0%,{num(a0)}%,{num(a3)}%,100%{{transform:translateY(0) scale(1,1)}}'
               f'{num(a1)}%{{transform:translateY({num(drop / 2)}px) scale(-.05,1)}}'
               f'{num(a2)}%{{transform:translateY({num(drop)}px) scale(-1,1)}}'
               f'{num(at + 37.5)}%{{transform:translateY({num(drop / 2)}px) scale(.05,1)}}')
    s.group(name, sel, A(name, dur, 'linear'), 'c', parent)


@redo('1f922')
def r_nauseated(s):  # 🤢 queasy: the head rolls slowly and droops, the cheeks swell with a gulp, the mouth trembles
    s.loop = 2.4
    par = face_head(s, 'tilt', 2.4)
    turn3d(s, [(0, 0, 0), (25, -10, -8), (50, 0, -12), (75, 10, -8), (100, 0, 0)], 2.4)
    s.each('ch', C('cheek'), A('gulp', 2.4), 'c', par)
    feature(s, 'mouth', 'mouth', A('mtremble', .4), 'c', par)


@redo('1f92e')
def r_vomiting(s):  # 🤮 retching: the head heaves forward (chin down) as the stream gushes
    s.loop = 1.2
    par = face_head(s, 'heave', 1.2, keep=('stream',))
    turn3d(s, [(0, 0, 0), (40, 0, 0), (60, 0, -8), (75, 0, -8), (100, 0, 0)], 1.2, sel=NOT(C('face', 'stream', 'mouth')))
    s.group('stream', C('stream'), A('gush', .6), at_of(s, C('stream'), 't'))


@redo('1f927')
def r_sneezing(s):  # 🤧 a-a-a... the head tips back; choo! it snaps forward and the drops fly out at the viewer
    s.loop = 2.4
    par = face_head(s, 'achoo', 2.4, keep=('tear', 'sweat'))
    turn3d(s, [(0, 0, 0), (45, 0, 12), (55, 0, -12), (70, 0, -4), (100, 0, 0)], 2.4, sel=NOT(C('face', 'tear', 'sweat', 'hand')))
    s.each('dr', C('tear', 'sweat'), A('spray3d', 2.4, 'ease-out'), 'c')


@redo('1f975')
def r_hot(s):  # 🥵 overheated: panting with the tongue out, the head lolling in 3D, the sweat runs down
    s.loop = 1.2
    par = face_head(s, 'bob', .6, keep=('tear', 'sweat'))
    turn3d(s, [(0, 0, 0), (25, -8, -6), (75, 8, -6), (100, 0, 0)], 1.2, sel=NOT(C('face', 'tear', 'sweat')))
    feature(s, 'tongue', 'tongue', A('pant', .6), 't', par)
    s.each('sw', C('tear', 'sweat'), A('drip0', 1.2, 'ease-in'), 'c')


@redo('1f976')
def r_cold(s):  # 🥶 freezing: the whole head shivers fast and small (frost and icicles with it), hunched it looks slowly
    # from side to side, the lower teeth chatter against the upper ones
    # (the first one turned the features ±6 deg five times a second: the eyes and mouth slid about, the icicles came
    # loose from the frost; and both rows of teeth moved together inside the mouth)
    s.loop = 1.2
    par = face_head(s, 'shiver', .2, 'c', keep=())
    turn3d(s, [(0, 0, 0), (25, -5, -3), (75, 5, -3), (100, 0, 0)], 1.2)
    lower = AND(C('teeth'), lambda lf: lf.box and lf.box[1] >= 99.6)
    feature(s, 'jaw', lower, A('chatterup', .2), 'c', par)
    s.kf('chatterup', '0%,100%{transform:translateY(0)}50%{transform:translateY(-1.6px)}')
    blink(s, par, 1.2)


@redo('1f974')
def r_woozy(s):  # 🥴 tipsy: the head rolls round and round (in 3D), the eyes drift apart
    s.loop = 2.4
    par = face_head(s, 'woozy0', 2.4, 'c')
    turn3d(s, T_circle(16, 12), 2.4, 'linear', sel=NOT(C('face', 'eye')))
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        d = -1 if k == 0 else 1
        s.group(f'e{k}', sel, A(f'drift{k}', 2.4), 'c', par)
        s.kf(f'drift{k}', f'0%,100%{{transform:translate(0,0)}}50%{{transform:translate({1.4 * d}px,{-.8 * d}px)}}')


@redo('1f635')
def r_dizzy_face(s):  # 😵 knocked out: the head rolls round, dazed (in 3D), the X eyes spin, the mouth gasps
    s.loop = 2.4
    par = face_head(s, 'woozy0', 2.4, 'c')
    turn3d(s, T_circle(14, 10), 2.4, 'linear')
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'x{k}', sel, A('xspin', 1.2, 'linear'), 'c', par)
    feature(s, 'mouth', 'mouth', A('gasp', 1.2), 'c', par)


@redo('1f635-200d-1f4ab')
def r_spiral_eyes(s):  # 😵‍💫 so dizzy: the head rolls round (in 3D), the spirals in the eyes spin
    s.loop = 2.4
    par = face_head(s, 'woozy0', 2.4, 'c')
    turn3d(s, T_circle(14, 10), 2.4, 'linear')
    for k, (sel, _) in enumerate(lr(s, 'spiral')):
        s.group(f'sp{k}', sel, A('xspin', 1.2, 'linear'), 'c', par)
    feature(s, 'mouth', 'mouth', A('wobblem', 1.2), 'c', par)


@redo('1f92f')
def r_mind_blown(s):  # 🤯 mind blown: the head jolts back as the top blows, the smoke billows out towards the viewer, eyes pop
    s.loop = 1.2
    par = face_head(s, 'jolt', 1.2, keep=('puff',))
    turn3d(s, [(0, 0, 0), (30, 0, 0), (38, 0, 12), (60, 0, 4), (100, 0, 0)], 1.2, sel=NOT(C('face', 'puff')))
    s.each('pf', C('puff'), A('puffout', 1.2, 'ease-out'), 'b', stagger=.3)
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('pop', 1.2), 'c', par)
    feature(s, 'mouth', 'mouth', A('gasp', 1.2), 'c', par)


@redo('1f920')
def r_cowboy(s):  # 🤠 howdy: a nod (the face dips in 3D) as the hat tips, a smile, a blink
    s.loop = 2.4
    par = face_head(s, 'nod', 2.4)
    turn3d(s, [(0, 0, 0), (50, 0, 0), (65, 6, -10), (80, 6, -10), (100, 0, 0)], 2.4, sel=NOT(C('face', 'hat')), follow=('hat',))
    hb = s.box(C('hat'))
    # with the hat's dark inside drawn under it (it would stay behind as a ghost)
    feature(s, 'hat', OR(C('hat'), lambda lf: not lf.classes and lf.box == (15, 15, 114, 56) or (lf.box and list(lf.box) == [15, 15, 114, 56])), A('hattip', 2.4),
            lambda b: (b[2] - 12, b[3] - 6), par)
    feature(s, 'mouth', 'mouth', A('smile', 1.2), 'c', par)
    # the hat goes round with the head as a volume (see hair_warp)
    hair_warp(s, 'hat', [lf for lf in s.leaves if 'hat' in lf.classes], 64, 55, [(0, 0, 0), (50, 0, 0), (65, 6, -10), (80, 6, -10), (100, 0, 0)], 2.4)
    blink(s, par, 2.4)


@redo('1f973')
def r_party(s):  # 🥳 the party horn rolls back up short into a coil and unrolls long again with a toot (the cheeks
    # puff as it blows), the hat bobs, the confetti tumbles over in 3D
    s.loop = 2.4
    par = face_head(s, 'bob', 1.2, keep=('confetti',))
    s.group('hat', C('hat'), A('hatbob', 1.2), at_of(s, C('hat')), par)
    s.kf('hatbob', '0%,100%{transform:rotate(0)}50%{transform:rotate(-6deg)}')
    hx, hy = at_of(s, C('horn'), (64, 88))
    cx, cy = at_of(s, C('curl'), (107, 109))
    s.group('horn', C('horn'), A('hornroll', 2.4), (hx, hy), par)
    # the coil follows the end of the tube back to the mouth, turning over and over and growing as it rolls up
    k = .22
    tx, ty = (hx + (cx - 3 - hx) * k) - (cx - 3), (hy + (cy - 10 - hy) * k) - (cy - 10)
    s.kf('curlroll', f'0%,15%,80%,100%{{transform:translate(0,0) rotate(0) scale(1)}}'
                     f'50%,62%{{transform:translate({num(round(tx, 1))}px,{num(round(ty, 1))}px) rotate(-400deg) scale(1.15)}}')
    s.group('curl', C('curl'), A('curlroll', 2.4), (cx, cy), par)
    s.each('ch', C('cheek'), A('cheekpuff', 2.4), 'c', par)
    for k2, n in enumerate(s.instances(C('confetti'))):
        flip3d_at(s, f'cf{k2}', inst('confetti', n), 1.2, (k2 * 7) % 50)
    blink(s, par, 2.4, 'eyec')


@redo('1f978')
def r_disguised(s):  # 🥸 incognito: the face glances around furtively (3D), the moustache twitches, the brows waggle
    s.loop = 2.4
    par = face_head(s, 'bob', 1.2)
    turn3d(s, T_look(14, -3), 2.4)
    feature(s, 'disguise', 'disguise', A('waggle', 1.2), 'c', par)
    feature(s, 'stache', 'stache', A('twitchm', 1.2), at_of(s, C('stache')), par)


KF.update({
    'leanin': '0%,100%{transform:scale(1) translateY(0)}35%,75%{transform:scale(1.05) translateY(1px)}',
    'startle': '0%,100%{transform:scale(1) translateY(0)}12%,55%{transform:scale(.96) translateY(-1.5px)}',
    'sad0': '0%,100%{transform:scale(1,1)}50%{transform:scale(.94,1.06)}',
})


@redo('1f60e')
def r_cool(s):  # 😎 cool: a slow "sup" nod - the chin lifts and drops, the face turning a little; a glint slides across the shades
    s.loop = 2.4
    par = face_head(s)
    turn3d(s, [(0, 0, 0), (25, 6, 10), (50, 6, 10), (70, 0, -4), (100, 0, 0)], 2.4)
    gleam(s, 2.4, .55, sel=C('glasses'), name='glasses', parent=par)
    feature(s, 'mouth', 'mouth', A('smile', 1.2), 'c', par)


@redo('1f913')
def r_nerd(s):  # 🤓 the face dips to peer over the glasses, then they are pushed back up; a blink, a toothy smile
    s.loop = 2.4
    par = face_head(s, 'bob', 1.2)
    turn3d(s, [(0, 0, 0), (35, 0, -10), (60, 0, -10), (75, 0, 2), (100, 0, 0)], 2.4)
    feature(s, 'glasses', 'glasses', A('pushup', 2.4), 'c', par)
    blink(s, 'glasses', 2.4)
    feature(s, 'mouth', 'mouth', A('smile', 1.2), 'c', par)


@redo('1f9d0')
def r_monocle(s):  # 🧐 inspecting: the face leans in towards the viewer, turning to bring the monocle closer; the brow goes up
    s.loop = 2.4
    par = face_head(s, 'leanin', 2.4)
    turn3d(s, [(0, 0, 0), (35, 10, -6), (75, 10, -6), (100, 0, 0)], 2.4)
    brows = lr(s, 'brow')
    if brows:
        s.group('brow', brows[-1][0], A('browup', 2.4), 'c', par)
    gleam(s, 2.4, .5, sel=C('monocle'), name='mono', parent=par)


@redo('1f615', '1fae4')
def r_confused(s):  # 😕 🫤 puzzled: the head tilts and turns aside, the eyes look up, the mouth twists
    s.loop = 2.4
    par = face_head(s, 'puzzled', 2.4)
    turn3d(s, [(0, 0, 0), (40, -12, 6), (70, -12, 6), (100, 0, 0)], 2.4, sel=NOT(C('face', 'eye')))
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('glanceup', 2.4), 'c', par)
    feature(s, 'mouth', 'mouth', A('twist', 2.4), 'c', par)


@redo('1f641', '2639')
def r_frowning(s):  # 🙁 ☹️ sad: a little sigh - the face sinks forward, the frown deepens, a blink
    s.loop = 2.4
    par = face_head(s, 'sigh', 2.4)
    turn3d(s, T_droop(-10), 2.4)
    feature(s, 'mouth', 'mouth', A('sad0', 2.4), 'c', par)
    blink(s, par, 2.4)


@redo('1f61e')
def r_disappointed(s):  # 😞 let down: the head drops low and turns away, slowly
    s.loop = 2.4
    par = face_head(s, 'sigh', 2.4)
    turn3d(s, T_droop(-16, -8), 2.4)
    feature(s, 'mouth', 'mouth', A('sad0', 2.4), 'c', par)


@redo('1f61f')
def r_worried(s):  # 😟 worried: the face glances anxiously one way and the other, the brows lift, a blink
    s.loop = 2.4
    par = face_head(s, 'jitter0', .4)
    turn3d(s, [(0, 0, 0), (20, -10, -4), (40, -10, -4), (60, 10, -4), (80, 10, -4), (100, 0, 0)], 2.4)
    feature(s, 'brows', 'brow', A('browlift', 2.4), 'c', par)
    blink(s, par, 2.4)


@redo('1f62e', '1f62f')
def r_open_mouth(s):  # 😮 😯 oh! the head pulls back (chin up, a little smaller), the mouth opens, the eyes widen
    s.loop = 2.4
    par = face_head(s, 'startle', 2.4)
    turn3d(s, [(0, 0, 0), (12, 0, 10), (55, 0, 10), (80, 0, 0), (100, 0, 0)], 2.4)
    feature(s, 'mouth', C('mouth', 'tongue'), A('mouthopen', 2.4), 'c', par)
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('pop', 2.4), 'c', par)


@redo('1f632')
def r_astonished(s):  # 😲 wow! the head jerks back, chin up, the brows fly up, the eyes and the mouth open wide
    s.loop = 2.4
    par = face_head(s, 'wow', 2.4)
    turn3d(s, [(0, 0, 0), (12, 0, 14), (50, 0, 12), (75, 0, 0), (100, 0, 0)], 2.4)
    feature(s, 'brows', 'brow', A('browfly', 2.4), 'c', par)
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('pop', 2.4), 'c', par)
    feature(s, 'mouth', C('mouth', 'teeth', 'tongue'), A('mouthopen', 2.4), 'c', par)


@redo('1f633')
def r_flushed(s):  # 😳 embarrassed: the head pulls back and turns away a little, the eyes widen, the cheeks burn
    s.loop = 2.4
    par = face_head(s, 'startle', 2.4)
    turn3d(s, [(0, 0, 0), (15, -8, 6), (60, -8, 6), (85, 0, 0), (100, 0, 0)], 2.4)
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('pop', 2.4), 'c', par)
    feature(s, 'cheeks', 'cheek', A('cheekglow', .6), 'c', par)


KF.update({
    'warp': '0%,100%{transform:skewX(0) scale(1,1)}25%{transform:skewX(6deg) scale(1.03,.97)}50%{transform:skewX(0) scale(.97,1.03)}'
            '75%{transform:skewX(-6deg) scale(1.03,.97)}',
    'shrinkback': '0%,100%{transform:scale(1) translateY(0)}20%,70%{transform:scale(.95) translateY(-1px)}',
    'sobbob': '0%,100%{transform:translateY(0)}50%{transform:translateY(1.5px)}',
    'strain': '0%,100%{transform:scale(1,1)}50%{transform:scale(1.02,.97)}',
})


@redo('1faea')
def r_distorted(s):  # 🫪 distorted: the whole face warps like a reflection in a funhouse mirror, the features sliding round
    s.loop = 2.4
    par = face_head(s, 'warp', 2.4, 'c')
    turn3d(s, [(0, 0, 0), (25, 12, -6), (50, 0, 6), (75, -12, -6), (100, 0, 0)], 2.4)
    blink(s, par, 2.4)


@redo('1f97a')
def r_pleading(s):  # 🥺 puppy eyes: the head tilts and leans in pleadingly, the big eyes grow and shimmer, the mouth trembles
    s.loop = 2.4
    par = face_head(s, 'tiltd', 2.4)
    turn3d(s, [(0, 0, 0), (35, 6, -8), (75, 6, -8), (100, 0, 0)], 2.4, sel=NOT(C('face', 'eye')))
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('grow', 2.4), 'c', par)
    s.kf('grow', '0%,100%{transform:scale(1)}50%{transform:scale(1.08)}')
    feature(s, 'brows', 'brow', A('browup', 2.4), 'c', par)
    feature(s, 'mouth', 'mouth', A('mtremble', .4), 'c', par)


@redo('1f979')
def r_holding_tears(s):  # 🥹 holding back tears: the chin lifts to keep them in, the eyes shimmer, the mouth trembles
    s.loop = 2.4
    par = face_head(s, 'breathe', 2.4)
    turn3d(s, [(0, 0, 0), (35, -4, 10), (75, -4, 10), (100, 0, 0)], 2.4, sel=NOT(C('face', 'eye')))
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('shimmer', 1.2), 'c', par)
    feature(s, 'brows', 'brow', A('browup', 2.4), 'c', par)
    feature(s, 'mouth', 'mouth', A('mtremble', .4), 'c', par)


@redo('1f626')
def r_frowning_open(s):  # 😦 uh-oh: the face sinks forward a little, the mouth drops open, the brows lift
    s.loop = 2.4
    par = face_head(s, 'sink', 2.4)
    turn3d(s, T_droop(-10, 4), 2.4)
    feature(s, 'mouth', C('mouth', 'tongue'), A('gasp', 2.4), 'c', par)
    feature(s, 'brows', 'brow', A('browup', 2.4), 'c', par)
    blink(s, par, 2.4)


@redo('1f628')
def r_fearful(s):  # 😨 scared: shrinking back and turning away, shaking, the brows fly up, the mouth gasps
    s.loop = 2.4
    par = face_head(s, 'shrinkback', 2.4)
    turn3d(s, [(0, 0, 0), (20, -12, 8), (70, -12, 8), (90, 0, 0), (100, 0, 0)], 2.4)
    s.group('shake', NOT(C('face')), A('shiver', .2), 'c', par)
    feature(s, 'brows', 'brow', A('browfly', 2.4), 'c', 'shake')
    feature(s, 'mouth', C('mouth', 'teeth', 'tongue'), A('gasp', 1.2), 'c', 'shake')


@redo('1f627')
def r_anguished(s):  # 😧 anguish: the head rolls back in distress and turns from side to side, the mouth gasps, eyes pop
    s.loop = 2.4
    par = face_head(s, 'tilt', 2.4)
    turn3d(s, [(0, 0, 0), (25, -12, 10), (75, 12, 10), (100, 0, 0)], 2.4)
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('pop', 1.2), 'c', par)
    feature(s, 'mouth', C('mouth', 'teeth', 'tongue'), A('gasp', 1.2), 'c', par)


@redo('1f630')
def r_anxious(s):  # 😰 anxious: nervous glances to each side with a tremble, the brows lift, the cold sweat runs down
    s.loop = 2.4
    par = face_head(s, 'jitter0', .4, keep=('sweat', 'tear'))
    turn3d(s, [(0, 0, 0), (20, -12, -4), (40, -12, -4), (60, 12, -4), (80, 12, -4), (100, 0, 0)], 2.4,
           sel=NOT(C('face', 'sweat', 'tear')))
    feature(s, 'brows', 'brow', A('browup', 2.4), 'c', par)
    s.each('sw', C('sweat', 'tear'), A('slide', 2.4), 'c')
    blink(s, par, 2.4)


@redo('1f625')
def r_sad_relieved(s):  # 😥 phew, but sad: a sigh - the face sinks and turns aside, the brows lift, the drop of sweat runs
    s.loop = 2.4
    par = face_head(s, 'sigh', 2.4, keep=('tear', 'sweat'))
    turn3d(s, T_droop(-10, 8), 2.4, sel=NOT(C('face', 'sweat', 'tear')))
    feature(s, 'brows', 'brow', A('browup', 2.4), 'c', par)
    s.each('sw', C('tear', 'sweat'), A('slide', 2.4), 'c')
    blink(s, par, 2.4)


@redo('1f622')
def r_crying(s):  # 😢 crying: the head drops a little to one side, a tear wells up and rolls down, the mouth trembles
    s.loop = 2.4
    par = face_head(s, 'breathe', 2.4, keep=('tear',))
    turn3d(s, T_droop(-10, -6), 2.4, sel=NOT(C('face', 'tear')))
    s.each('t', C('tear'), A('drip', 2.4, 'ease-in', -.6), 't', stagger=1.2)
    feature(s, 'mouth', 'mouth', A('mtremble', .4), 'c', par)
    blink(s, par, 2.4)


@redo('1f62d')
def r_sobbing(s):  # 😭 wailing: the head lifts with each sob (chin up) and rocks, the streams of tears flow, the mouth wails
    s.loop = 1.2
    par = face_head(s, 'sobbob', .6, 'c')
    turn3d(s, [(0, 0, 0), (25, -6, 10), (50, 0, 4), (75, 6, 10), (100, 0, 0)], 1.2, sel=NOT(C('face', 'stream')))
    s.each('st', C('stream'), A('stream', .6), 't', par, stagger=.3)
    s.group('mouth', C('mouth'), A('sob', .6), 't', par)
    s.group('eyes', C('eyec'), A('squint', .6), 'c', par)


@redo('1f631')
def r_scream(s):  # 😱 terror: the head shrinks back with a shiver, chin up, the hands shake, the eyes pop, the mouth stretches
    s.loop = 1.2
    par = face_head(s, 'shrinkback', 1.2, keep=('hand',))
    turn3d(s, [(0, 0, 0), (20, 0, 10), (70, 0, 10), (100, 0, 0)], 1.2)
    for k, (sel, b) in enumerate(lr(s, 'hand')):
        s.group(f'hd{k}', sel, A('tremble', .2, 'ease-in-out', -.1 * k), 'c')
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        s.group(f'e{k}', sel, A('pop', 1.2), 'c', par)
    feature(s, 'mouth', 'mouth', A('gasp', .6), 't', par)


@redo('1f616')
def r_confounded(s):  # 😖 argh: the head shakes "no" (turning in 3D), the eyes squeeze, the mouth wobbles
    s.loop = 1.2
    par = face_head(s)
    turn3d(s, T_shake(16), .6)
    feature(s, 'eyes', 'eyec', A('squeeze', .6), 'c', par)
    feature(s, 'mouth', 'mouth', A('wobblem', .6), 'c', par)


@redo('1f623')
def r_persevering(s):  # 😣 persevering: straining, the head pushes forward and down, trembling with the effort; eyes squeezed
    s.loop = 1.2
    par = face_head(s, 'strain', 1.2)
    turn3d(s, [(0, 0, 0), (20, 0, -10), (30, -3, -10), (40, 3, -10), (50, -3, -10), (60, 3, -10), (70, 0, -10),
               (100, 0, 0)], 1.2)
    feature(s, 'eyes', 'eyec', A('squeeze', .6), 'c', par)
    feature(s, 'mouth', 'mouth', A('wobblem', .6), 'c', par)


KF.update({
    'tremble0': '0%,100%{transform:translateX(0)}25%{transform:translateX(-1px)}75%{transform:translateX(1px)}',
    'glare': '0%,100%{transform:scale(1)}40%,80%{transform:scale(1.05)}',
    'puff3d': '0%,100%{transform:translate(0,0) scale(1);opacity:1}45%{transform:translate(0,2px) scale(1.5);opacity:0}'
              '46%{transform:translate(0,0) scale(.3);opacity:0}70%{transform:translate(0,0) scale(1);opacity:1}',
    'jump3d': '0%,30%,100%{transform:translateY(0) scale(1)}15%{transform:translateY(-3px) scale(1.25)}',
    'butt': '0%,100%{transform:translateY(0) scale(1)}35%{transform:translateY(1.5px) scale(1.04)}50%{transform:translateY(0) scale(1)}',
})


@redo('1f613')
def r_downcast_sweat(s):  # 😓 downcast: the head hangs, turned aside, the drop of cold sweat runs down
    s.loop = 2.4
    par = face_head(s, 'sink', 2.4, keep=('tear', 'sweat'))
    turn3d(s, T_droop(-14, -8), 2.4, sel=NOT(C('face', 'tear', 'sweat')))
    s.each('sw', C('tear', 'sweat'), A('slide', 2.4), 'c')
    feature(s, 'mouth', 'mouth', A('sad0', 2.4), 'c', par)


@redo('1f629')
def r_weary(s):  # 😩 "ugh!": the head rolls back and from side to side in exasperation, the mouth wails
    s.loop = 1.2
    par = face_head(s, 'tilt', 1.2)
    turn3d(s, [(0, 0, 0), (25, -14, 10), (50, 0, 14), (75, 14, 10), (100, 0, 0)], 1.2)
    feature(s, 'mouth', C('mouth', 'teeth', 'tongue'), A('wail', .6), 't', par)
    feature(s, 'eyes', 'eyec', A('squeeze', 1.2), 'c', par)


@redo('1f62b')
def r_tired(s):  # 😫 worn out: the head flops back with a groan, then drops forward
    s.loop = 2.4
    par = face_head(s, 'sigh', 2.4)
    turn3d(s, [(0, 0, 0), (25, 0, 14), (45, 0, 14), (70, 0, -10), (90, 0, -10), (100, 0, 0)], 2.4)
    feature(s, 'mouth', C('mouth', 'teeth', 'tongue'), A('wail', 1.2), 't', par)
    feature(s, 'eyes', 'eyec', A('squeeze', 1.2), 'c', par)


@redo('1f971')
def r_yawning(s):  # 🥱 a big slow yawn: the head tips back as the mouth opens behind the hand, the brows lift
    s.loop = 2.4
    par = face_head(s, 'leanback', 2.4, keep=())
    turn3d(s, [(0, 0, 0), (40, 0, 14), (70, 0, 14), (100, 0, 0)], 2.4, sel=NOT(C('face')))
    feature(s, 'mouth', 'mouth', A('yawn', 2.4), 'c', par)
    feature(s, 'brows', 'brow', A('browup', 2.4), 'c', par)


@redo('1f624')
def r_huffing(s):  # 😤 snorting: the head pushes forward with each snort, the puffs of steam shoot out at the viewer
    s.loop = 1.2
    par = face_head(s, 'tremble0', .4, 'c', keep=('puff',))
    turn3d(s, [(0, 0, 0), (20, 0, -8), (50, 0, -4), (100, 0, 0)], 1.2, sel=NOT(C('face', 'puff')))
    s.each('pf', C('puff'), A('puff3d', 1.2, 'ease-out'), 'c')
    feature(s, 'brows', 'brow', A('browdown', .6), 'c', par)


@redo('1f621')
def r_enraged(s):  # 😡 enraged: the red face pushes out at the viewer, trembling, glaring, the brows press down
    s.loop = 1.2
    par = face_head(s, 'glare', 1.2, 'c')
    turn3d(s, [(0, 0, 0), (20, 0, -8), (80, 0, -8), (100, 0, 0)], 1.2)
    s.group('shake', NOT(C('face')), A('tremble0', .2), 'c', par)
    feature(s, 'brows', 'brow', A('browdown', .6), 'c', 'shake')
    feature(s, 'mouth', 'mouth', A('mtremble', .4), 'c', 'shake')


@redo('1f620')
def r_angry(s):  # 😠 angry: the head lowers to glare and turns a little, trembling; the brows press down
    s.loop = 2.4
    par = face_head(s, 'tremble0', .4, 'c')
    turn3d(s, [(0, 0, 0), (30, 8, -10), (75, 8, -10), (100, 0, 0)], 2.4)
    feature(s, 'brows', 'brow', A('browdown', .6), 'c', par)
    feature(s, 'mouth', 'mouth', A('mtremble', .4), 'c', par)


@redo('1f92c')
def r_cursing(s):  # 🤬 swearing: the face trembles and juts forward, the symbols over the mouth jump out one after another
    s.loop = 1.2
    par = face_head(s, 'glare', 1.2, 'c')
    turn3d(s, [(0, 0, 0), (25, -6, -6), (75, 6, -6), (100, 0, 0)], 1.2, sel=NOT(C('face', 'symbol', 'bar')))
    s.group('shake', NOT(C('face')), A('tremble0', .2), 'c', par)
    s.each('sy', C('symbol'), A('jump3d', 1.2), 'c', 'shake', stagger=.3)
    feature(s, 'brows', 'brow', A('browdown', .6), 'c', 'shake')


@redo('1f608')
def r_devil(s):  # 😈 scheming: the face turns aside and dips with a sly look, the brows waggle, the grin widens
    s.loop = 2.4
    par = face_head(s, 'tiltd', 2.4)
    turn3d(s, [(0, 0, 0), (30, -12, -8), (70, -12, -8), (100, 0, 0)], 2.4)
    feature(s, 'brows', 'brow', A('waggle', 1.2), 'c', par)
    feature(s, 'mouth', 'mouth', A('widen', 1.2), 'c', par)


@redo('1f47f')
def r_angry_devil(s):  # 👿 raging: the head lowers its horns and butts forward, again and again; the brows press down
    s.loop = 1.2
    par = face_head(s, 'butt', 1.2)
    turn3d(s, [(0, 0, 0), (35, 0, -12), (55, 0, -2), (100, 0, 0)], 1.2)
    feature(s, 'brows', 'brow', A('browdown', .6), 'c', par)
    feature(s, 'mouth', 'mouth', A('mtremble', .4), 'c', par)


@redo('1f480', '2620')
def r_skull(s):  # 💀 ☠️ the skull turns its empty eyes to one side and the other, the jaw chatters
    s.loop = 2.4
    par = face_head(s, 'bob', .6)
    turn3d(s, T_look(20, 0), 2.4, sel=NOT(C('teeth')))
    feature(s, 'teeth', 'teeth', A('chatter', .3), 't', par)


KF.update({
    'ghost3d': '0%,100%{transform:translateY(0) rotate(0) scale(1)}30%{transform:translateY(-2px) rotate(3deg) scale(1)}'
               '60%{transform:translateY(1px) rotate(-2deg) scale(1)}75%{transform:translateY(0) rotate(0) scale(1.08)}85%{transform:translateY(0) scale(1)}',
    'boo3d': '0%,60%,90%,100%{transform:scale(1)}75%{transform:scale(1.3,1.35)}',
    'honk3d': '0%,50%,70%,100%{transform:scale(1)}60%{transform:scale(1.35)}',
    'roarpush': '0%,30%,90%,100%{transform:scale(1) translateY(0)}50%,75%{transform:scale(1.05) translateY(-1px)}',
    'hover': '0%,100%{transform:translateY(0)}50%{transform:translateY(-2px)}',
})


@redo('1f4a9')
def r_poo(s):  # 💩 cheeky: a jelly wobble while the face looks round to one side and the other, a blink, a grin
    s.loop = 2.4
    par = face_head(s, 'jelly', 1.2, keep=())
    turn3d(s, T_look(14, 0), 2.4, sel=C('eye', 'mouth', 'teeth', 'tongue'))      # the swirl stays, the face turns on it
    blink(s, par, 2.4)
    feature(s, 'mouth', 'mouth', A('smile', 1.2), 'c', par)


@redo('1f921')
def r_clown(s):  # 🤡 clowning: bouncing and turning to the crowd, the red nose honks out at the viewer, a laugh
    s.loop = 2.4
    par = face_head(s, 'bob', .6, keep=())
    turn3d(s, T_look(14, 4), 2.4, sel=NOT(C('face', 'puff')))
    feature(s, 'nose', 'nose', A('honk3d', 1.2), 'c', par)
    blink(s, par, 1.2)
    feature(s, 'mouth', 'mouth', A('laugh', .6), 'c', par)


@redo('1f479')
def r_ogre(s):  # 👹 a roar: the head thrusts forward and tips up as the jaws open wide, the brows press down
    s.loop = 1.2
    par = face_head(s, 'roarpush', 1.2, keep=())
    turn3d(s, [(0, 0, 0), (30, 0, 0), (50, 0, 10), (75, 0, 10), (100, 0, 0)], 1.2)
    feature(s, 'mouth', C('mouth', 'teeth'), A('roar', 1.2), 't', par)
    feature(s, 'brows', 'brow', A('browdown', .6), 'c', par)


@redo('1f47a')
def r_goblin(s):  # 👺 the tengu turns its long nose from side to side, sniffing, with a growl
    s.loop = 2.4
    par = face_head(s, 'tremble0', .4, keep=())
    turn3d(s, T_shake(10), 2.4, sel=NOT(C('face', 'nose')))
    feature(s, 'nose', 'nose', A('sniff', 1.2), at_of(s, C('nose')), par)


@redo('1f47b')
def r_ghost(s):  # 👻 floating and swaying, looking around, then "boo!": it swoops at the viewer with the mouth wide open
    s.loop = 2.4
    par = face_head(s, 'ghost3d', 2.4, 'c', keep=())
    turn3d(s, [(0, 0, 0), (25, -12, 0), (50, 12, 0), (70, 0, 0), (100, 0, 0)], 2.4)
    blink(s, par, 2.4)
    feature(s, 'mouth', 'mouth', A('boo3d', 2.4), 'c', par)
    feature(s, 'tongue', 'tongue', A('wag3d', .6), 't', par)


@redo('1f47d')
def r_alien(s):  # 👽 hovering, the big head tilts and turns curiously to look at you, a slow blink, an "o"
    s.loop = 2.4
    par = face_head(s, 'hover', 2.4, 'c', keep=())
    turn3d(s, [(0, 0, 0), (30, 12, -6), (70, -8, 4), (100, 0, 0)], 2.4)
    blink(s, par, 2.4)
    feature(s, 'mouth', 'mouth', A('gasp', 2.4), 'c', par)


@redo('1f916')
def r_robot(s):  # 🤖 the robot head turns in quick mechanical moves, stops, turns again; the antenna boings, its light blinks
    s.loop = 2.4
    par = face_head(s, keep=())
    turn3d(s, [(0, 0, 0), (8, -16, 0), (40, -16, 0), (48, 0, 0), (58, 16, 0), (90, 16, 0), (98, 0, 0), (100, 0, 0)],
           2.4, 'linear', sel=NOT(C('antenna', 'light')))
    feature(s, 'antenna', 'antenna', A('boing', 1.2), at_of(s, C('antenna'), 'b'), par)
    feature(s, 'light', 'light', A('lightblink', 1.2), 'c', 'antenna')
    blink(s, par, 2.4)


@redo('1f63a')
def r_grinning_cat(s):  # 😺 a happy cat: bobbing, the head turns to look one way and the other, the grin laughs, a blink
    s.loop = 2.4
    par = face_head(s, 'bob', .6)
    turn3d(s, T_look(14, 4), 2.4)
    feature(s, 'mouth', 'mouth', A('laugh', .6), 'c', par)
    blink(s, par, 1.2)


@redo('1f638')
def r_grinning_cat_eyes(s):  # 😸 a laughing cat: the head goes back with each laugh and rocks (3D), the grin laughs
    s.loop = 1.2
    par = face_head(s, 'laughbob', .6)
    turn3d(s, T_laugh(12, 10), 1.2)
    feature(s, 'eyes', 'eyec', A('squint', .6), 'c', par)
    feature(s, 'mouth', 'mouth', A('laugh', .6), 'c', par)


@redo('1f639')
def r_cat_joy(s):  # 😹 the cat laughs to tears: the head thrown back and rocking (3D), the tears fly out
    s.loop = 1.2
    par = face_head(s, 'laughbob', .6, keep=('tear',))
    turn3d(s, T_laugh(14, 10), 1.2, sel=NOT(C('face', 'tear')))
    feature(s, 'eyes', 'eyec', A('squint', .6), 'c', par)
    feature(s, 'mouth', 'mouth', A('laugh', .6), 'c', par)
    for k, (sel, b) in enumerate(lr(s, 'tear')):
        side = -1 if k == 0 else 1
        s.group(f't{k}', sel, A(f'tf{k}', 1.2, 'ease-out', -.66), 'c')
        s.kf(f'tf{k}', tear_kf(-16 * side, -10, 0))


@redo('1f63b')
def r_heart_eyes_cat(s):  # 😻 a smitten cat: the heart eyes beat out at the viewer, the head sways dreamily (3D)
    s.loop = 2.4
    par = face_head(s, 'bob', 1.2)
    turn3d(s, [(0, 0, 0), (25, -12, 6), (75, 12, 6), (100, 0, 0)], 2.4)
    s.each('h', C('heart'), A('heartpop', 1.2, 'ease-out'), 'c', par)
    feature(s, 'mouth', 'mouth', A('smile', .6), 'c', par)


@redo('1f63c')
def r_smirk_cat(s):  # 😼 a sly cat: the head turns aside with the chin up, the smirk grows
    s.loop = 2.4
    par = face_head(s)
    turn3d(s, [(0, 0, 0), (35, 14, 5), (75, 14, 5), (100, 0, 0)], 2.4)
    # the smirk grows from its left end: only the right corner curls up, so it never runs off the cream muzzle
    feature(s, 'mouth', 'mouth', A('smirkcurl', 2.4), lambda b: (b[0] + 1.5, b[3] - 2), par)
    s.kf('smirkcurl', '0%,100%{transform:rotate(0) scale(1,1)}35%,75%{transform:rotate(-5deg) scale(1.02,1.12)}')


@redo('1f63d')
def r_kissing_cat(s):  # 😽 a kiss from the cat: it leans in, the lips push out at the viewer, the cheeks glow
    s.loop = 2.4
    par = face_head(s, 'bob', 1.2)
    turn3d(s, [(0, 0, 0), (40, 6, -8), (60, 6, -8), (100, 0, 0)], 2.4)
    feature(s, 'mouth', 'mouth', A('pushkiss', 1.2), 'c', par)
    feature(s, 'cheeks', 'cheek', A('cheekglow', 1.2), 'c', par)


@redo('1f640')
def r_weary_cat(s):  # 🙀 a terrified cat: it shrinks back, chin up, shaking, eyes wide, mouth open, paws on the cheeks
    s.loop = 1.2
    par = face_head(s, 'shrinkback', 1.2, 'c')
    turn3d(s, [(0, 0, 0), (20, 0, 10), (70, 0, 10), (100, 0, 0)], 1.2, sel=NOT(C('paw')))
    s.group('shake', ALL, A('shiver', .2), 'c', par)
    feature(s, 'mouth', C('mouth', 'tongue'), A('gasp', 1.2), 'c', 'shake')
    for k, (sel, _) in enumerate(lr(s, 'paw')):
        s.group(f'pw{k}', sel, A('pawshake', .4, 'ease-in-out', -.2 * k), 'b', 'shake')


@redo('1f63f')
def r_crying_cat(s):  # 😿 a sad cat: the head sinks to one side (3D), a tear rolls down
    s.loop = 2.4
    par = face_head(s, 'sink', 2.4, keep=('tear',))
    turn3d(s, T_droop(-12, -8), 2.4, sel=NOT(C('tear')))
    s.each('t', C('tear'), A('tearroll', 2.4, 'ease-in', -.48), 't', stagger=.6)


@redo('1f63e')
def r_pouting_cat(s):  # 😾 a sulky cat: it turns its head away with the chin up, the mouth pouts
    s.loop = 2.4
    par = face_head(s)
    turn3d(s, [(0, 0, 0), (35, -18, 6), (75, -18, 6), (100, 0, 0)], 2.4)
    feature(s, 'mouth', 'mouth', A('pucker', 1.2), 'c', par)


@redo('1f648')
def r_see_no_evil(s):  # 🙈 shy: the head turns away and ducks with the hands kept over the eyes, peeking a little
    s.loop = 2.4
    par = face_head(s, 'bob', 1.2, keep=())
    turn3d(s, [(0, 0, 0), (30, -14, -8), (70, -14, -8), (100, 0, 0)], 2.4, sel=ALL)
    for k, (sel, _) in enumerate(lr(s, 'hand')):
        s.group(f'hd{k}', sel, A('shuffle', .6, 'ease-in-out', -.3 * k), 'b', par)
    feature(s, 'mouth', 'mouth', A('smile', 1.2), 'c', par)


@redo('1f649')
def r_hear_no_evil(s):  # 🙉 "la la la": the head rocks from side to side with the hands pressed on the ears, singing "oo"
    s.loop = 1.2
    par = face_head(s, 'bob', .6)
    turn3d(s, T_shake(14), 1.2, sel=ALL)
    for k, (sel, _) in enumerate(lr(s, 'hand')):
        d = 1 if k == 0 else -1
        s.group(f'hd{k}', sel, A(f'press{k}', .6), 'c', par)
        s.kf(f'press{k}', f'0%,100%{{transform:translateX(0)}}50%{{transform:translateX({1.4 * d}px)}}')
    feature(s, 'mouth', 'mouth', A('sing', .6), 'c', par)


@redo('1f64a')
def r_speak_no_evil(s):  # 🙊 oops: the head ducks down and turns away with the hands over the mouth, the eyes blink
    s.loop = 1.2
    par = face_head(s, 'bob', 1.2, keep=())
    turn3d(s, [(0, 0, 0), (30, 10, -10), (70, 10, -10), (100, 0, 0)], 1.2, sel=ALL)
    for k, (sel, _) in enumerate(lr(s, 'hand')):
        s.group(f'hd{k}', sel, A('pat', .6, 'ease-in-out', -.3 * k), 'b', par)
    blink(s, par, 1.2)


def rock3d(s, name, sel, dur, yaw=24.0, parent=None, timing='ease-in-out', delay=0.0, pivot=None, gloss=.55, keyname=None):
    """A solid thing (a heart, a badge, a box) turning a little one way and the other round its upright axis: it
    narrows as it turns (with a slight perspective skew), and its shine slides the other way, held by the light.
    gloss: the parts narrower than this share of the thing's width are its shine. Returns the group name."""
    b = s.box(sel)
    if not b:
        return None
    w = b[2] - b[0]
    c = math.cos(math.radians(yaw))
    k = math.sin(math.radians(yaw))
    kn = keyname or f'{name}k'
    s.kf(kn, f'0%,100%{{transform:scaleX(1) skewY(0)}}25%{{transform:scaleX({num(round(c, 3))}) skewY({num(round(3 * k, 2))}deg)}}'
             f'50%{{transform:scaleX(1) skewY(0)}}75%{{transform:scaleX({num(round(c, 3))}) skewY({num(round(-3 * k, 2))}deg)}}')
    s.group(name, sel, A(kn, dur, timing, delay), pivot or 'c', parent)
    shine = [lf.i for lf in s.leaves if sel(lf) and lf.box and lf.box[2] - lf.box[0] < gloss * w]
    if shine:
        d = round(w * .08 * k, 2)
        s.kf(f'{kn}g', f'0%,50%,100%{{transform:translateX(0)}}25%{{transform:translateX({num(-d)}px)}}75%{{transform:translateX({num(d)}px)}}')
        ids = frozenset(shine)
        s.group(f'{name}g', lambda lf, ids=ids: lf.i in ids, A(f'{kn}g', dur, timing, delay), 'c', name)
    return name


KF.update({
    'jitter0': '0%,100%{transform:translateX(0)}25%{transform:translateX(-.6px)}75%{transform:translateX(.6px)}',
    'tipx': '0%,100%{transform:scale(1,1) translateY(0)}25%{transform:scale(1.02,.9) translateY(1px)}75%{transform:scale(.98,1.04) translateY(-1px)}',
    'near0': '0%,100%{transform:scale(1);opacity:1}50%{transform:scale(1.15);opacity:1}',
    'far1': '0%,100%{transform:scale(1);opacity:1}50%{transform:scale(.85);opacity:.85}',
    'hinge0': '0%,30%,100%{transform:rotate(0) scaleX(1) translateX(0)}55%,75%{transform:rotate(-6deg) scaleX(.9) translateX(-2px)}',
    'hinge1': '0%,30%,100%{transform:rotate(0) scaleX(1) translateX(0)}55%,75%{transform:rotate(6deg) scaleX(.9) translateX(2px)}',
})


@redo('2764', '1f9e1', '1f49b', '1f49a', '1f499', '1fa75', '1f49c', '1f90e', '1f5a4', '1fa76', '1f90d', '1fa77')
def r_heart(s):  # ❤️ (and the coloured hearts) a heartbeat - two beats swelling out at the viewer and a rest - while the
    # heart turns a little one way and the other in 3D, its shine held by the light
    s.loop = 2.4
    s.group('beat', ALL, A('beat', 1.2, 'ease-out'), (64, 70))
    rock3d(s, 'rk', ALL, 2.4, 24, 'beat')


@redo('1f48c')
def r_love_letter(s):  # 💌 the envelope tips towards the viewer and back (in depth), the heart seal beats out
    s.loop = 2.4
    s.group('env', ALL, A('tipx', 2.4), 'b')
    s.group('seal', C('heart'), A('beat', 1.2, 'ease-out'), 'c', 'env')


@redo('1f498')
def r_cupid(s):  # 💘 struck by the arrow: the heart beats and turns in 3D, the arrow quivering in it
    s.loop = 2.4
    s.group('all', ALL, A('quiver', .4), 'c')
    s.group('heart', C('heart'), A('beat', 1.2, 'ease-out'), 'c', 'all')
    rock3d(s, 'rk', C('heart'), 2.4, 20, 'heart')


@redo('1f49d')
def r_heart_ribbon(s):  # 💝 a heart-shaped gift: it beats and turns in 3D, the bow wiggles
    s.loop = 2.4
    s.group('beat', ALL, A('beat', 1.2, 'ease-out'), (64, 70))
    rock3d(s, 'rk', ALL, 2.4, 20, 'beat', gloss=0)
    feature(s, 'bow', 'bow', A('bowwiggle', 1.2), at_of(s, C('bow')), 'rk')


@redo('1f496')
def r_sparkling_heart(s):  # 💖 the heart beats and turns in 3D, the sparkles twinkle one after the other
    s.loop = 2.4
    s.group('heart', C('heart'), A('beat', 1.2, 'ease-out'), 'c')
    rock3d(s, 'rk', C('heart'), 2.4, 22, 'heart')
    s.each('sp', C('sparkle'), A('twinkle', 1.2), 'c', stagger=.3)


@redo('1f497')
def r_growing_heart(s):  # 💗 the heart inside grows out at the viewer and shrinks, the heart beats and turns in 3D
    s.loop = 2.4
    s.group('beat', ALL, A('beat', 1.2, 'ease-out'), (64, 70))
    rock3d(s, 'rk', ALL, 2.4, 20, 'beat', gloss=0)
    feature(s, 'inner', 'inner', A('innergrow', 1.2), at_of(s, C('inner')), 'rk')


@redo('1f493')
def r_beating_heart(s):  # 💓 thump-thump: the heart beats out at the viewer and turns in 3D, the lines throb
    s.loop = 2.4
    s.group('beat', NOT(C('lines')), A('beat', 1.2, 'ease-out'), (64, 66))
    rock3d(s, 'rk', NOT(C('lines')), 2.4, 20, 'beat')
    for k, (sel, _) in enumerate(lr(s, 'lines')):
        s.group(f'ln{k}', sel, A('throbl', 1.2, 'ease-out'), (64, 64))


@redo('1f49e')
def r_revolving_hearts(s):  # 💞 the two hearts go round each other in depth: one comes forward (bigger) as the other goes back
    s.loop = 4.8
    hs = lr(s, 'heart')
    s.group('orb', ALL, A('spin', 4.8, 'linear'), (64, 64))
    s.kf('unspin', 'from{transform:rotate(0)}to{transform:rotate(-360deg)}')
    for k, (sel, b) in enumerate(hs):
        sg = 1 if k == 0 else -1
        body = ''.join(f'{num(i * 12.5)}%{{transform:scale({num(round(1 + .16 * sg * math.sin(math.pi * i / 4), 3))})}}'
                       for i in range(9))
        s.kf(f'depth{k}', body)
        s.group(f'u{k}', sel, A('unspin', 4.8, 'linear'), 'c', 'orb')
        s.group(f'h{k}', sel, A(f'depth{k}', 4.8, 'linear'), 'c', f'u{k}')
        s.group(f'hb{k}', sel, A('beat', 1.2, 'ease-out'), 'c', f'h{k}')


@redo('1f495')
def r_two_hearts(s):  # 💕 the two hearts beat in turn, one swelling forward as the other sinks back (in depth)
    s.loop = 2.4
    hs = lr(s, 'heart')
    for k, (sel, b) in enumerate(hs):
        s.group(f'h{k}', sel, A('near0' if k == 0 else 'far1', 2.4), 'c')
        rock3d(s, f'r{k}', sel, 2.4, 20, f'h{k}', delay=0)


@redo('1f49f')
def r_heart_decoration(s):  # 💟 the badge turns a little in 3D (narrowing, its gloss sliding), the heart on it beats
    s.loop = 2.4
    rock3d(s, 'rk', ALL, 2.4, 22, gloss=0)
    s.group('beat', C('heart'), A('beat', 1.2, 'ease-out'), 'c', 'rk')
    gleam(s, 2.4, .35, sel=NOT(C('heart')), name='tile', parent='rk')


@redo('2763')
def r_heart_exclamation(s):  # ❣️ the heart beats and turns in 3D, the dot bounces and squashes under it
    s.loop = 2.4
    s.group('beat', NOT(C('dot')), A('beat', 1.2, 'ease-out'), (64, 48))
    rock3d(s, 'rk', NOT(C('dot')), 2.4, 20, 'beat')
    feature(s, 'dot', 'dot', A('dotbounce', 1.2, 'ease-out'), 'b', None)


@redo('1f494')
def r_broken_heart(s):  # 💔 the two halves swing open like a hinge (each turning away, narrower), then close again
    s.loop = 2.4
    for k, (sel, b) in enumerate(lr(s, 'half')):
        s.group(f'hf{k}', sel, A(f'hinge{k}', 2.4), (64, 112))


@redo('2764-200d-1f525')
def r_heart_on_fire(s):  # ❤️‍🔥 the flames lick up, the heart beats and turns in 3D
    s.loop = 2.4
    each_at(s, 'fl', 'flame', A('flickA', .6), stagger=.2)
    s.group('beat', C('heart'), A('beat', 1.2, 'ease-out'), (64, 86))
    rock3d(s, 'rk', C('heart'), 2.4, 18, 'beat')


@redo('2764-200d-1fa79')
def r_mending_heart(s):  # ❤️‍🩹 the bandaged heart beats softly and turns a little in 3D, healing
    s.loop = 2.4
    s.group('beat', ALL, A('softbeat', 1.2), (64, 70))
    rock3d(s, 'rk', ALL, 2.4, 16, 'beat', gloss=0)


def IDS(*spans):
    """The elements with these indices (spans: (first, last) pairs or single indices)."""
    ids = set()
    for sp in spans:
        if isinstance(sp, tuple):
            ids.update(range(sp[0], sp[1] + 1))
        else:
            ids.add(sp)
    ids = frozenset(ids)
    return lambda lf: lf.i in ids


def pulse_at(s, name, peak, move=(0, 0), scale=1.15, width=12.0, extra=''):
    """A keyframe set that is at rest except around `peak` percent, where the piece comes out at the viewer (scale)
    and a little along `move`: no delay, so frame 0 is the still."""
    a, b = max(0.0, peak - width), min(100.0, peak + width)
    s.kf(name, f'0%,{num(round(a, 2))}%,{num(round(b, 2))}%,100%{{transform:translate(0,0) scale(1)}}'
               f'{num(round(peak, 2))}%{{transform:translate({num(move[0])}px,{num(move[1])}px) scale({num(scale)}){extra}}}')
    return name


def coin_kf(s, name, n=16):
    """A coin-like spin round the upright axis: the width follows the cosine (its back shows mirrored)."""
    s.kf(name, ''.join(f'{num(round(100 * i / n, 3))}%{{transform:scaleX({num(round(math.cos(2 * math.pi * i / n), 3))})}}'
                       for i in range(n + 1)))
    return name


KF.update({
    'kisspush': '0%,70%,100%{transform:scale(1,1)}20%{transform:scale(.86,1.08)}40%{transform:scale(1.12,1.14)}55%{transform:scale(1.02,1.02)}',
    'stamp3d': '0%,40%,100%{transform:scale(1,1) rotate(0)}15%{transform:scale(1.14,1.04) rotate(-5deg)}25%{transform:scale(.9,.94) rotate(1deg)}32%{transform:scale(1.03,1) rotate(0)}',
    'whoosh': '0%,100%{transform:translate(0,0) scale(1)}30%{transform:translate(-1px,0) scale(1.08)}65%{transform:translate(6px,-1px) scale(.84)}',
    'streak3d': '0%,100%{transform:scaleX(1)}50%{transform:scaleX(1.35)}',
    'gape': '0%,100%{transform:scale(1,1)}50%{transform:scale(1.07,1.28)}',
    'deepen': '0%,100%{transform:scale(1)}50%{transform:scale(.8)}',
    'speakpop': '0%,60%,100%{transform:scale(1,1)}15%{transform:scale(1.1,1.07)}30%{transform:scale(.97,.99)}42%{transform:scale(1.02,1.01)}',
    'angerpop': '0%,50%,100%{transform:scale(1) rotate(0)}8%{transform:scale(1.12) rotate(-3deg)}16%{transform:scale(.96) rotate(2deg)}24%{transform:scale(1.08) rotate(-1deg)}34%{transform:scale(1) rotate(0)}',
    'irislook': '0%,100%{transform:translate(0,0) scale(1,1)}15%,38%{transform:translate(-8px,0) scale(.82,1)}62%,85%{transform:translate(8px,0) scale(.82,1)}',
    'eyeblink': '0%,46%,54%,100%{transform:scaleY(1)}50%{transform:scaleY(.1)}',
})


@redo('1f48b')
def r_kiss_mark(s):  # 💋 a kiss: the lips pucker, push out at the viewer and settle, turning a little in 3D
    s.loop = 2.4
    s.group('lips', ALL, A('kisspush', 2.4), 'c')
    rock3d(s, 'rk', ALL, 2.4, 16, 'lips')


@redo('1f4af')
def r_hundred(s):  # 💯 stamped: lifted towards the viewer and tipped, slammed down (squashed), the lines drawn again
    s.loop = 2.4
    s.group('stamp', ALL, A('stamp3d', 2.4, 'ease-out'), 'c')
    s.group('ul', C('underline'), A('underline', 2.4), 'l', 'stamp')
    s.kf('underline', '0%,30%{transform:scale(1,1)}40%{transform:scale(0,1)}60%,100%{transform:scale(1,1)}')


@redo('1f4a2')
def r_anger(s):  # 💢 the anger mark throbs: each of its four veins bulges out at the viewer in turn, the mark turns a
    # little in 3D
    s.loop = 2.4
    rock3d(s, 'rk', ALL, 2.4, 16, gloss=0)
    for k, n in enumerate(s.instances(C('vein'))):
        sel = inst('vein', n)
        b = s.box(sel)
        dx, dy = ((b[0] + b[2]) / 2 - 64) / 18, ((b[1] + b[3]) / 2 - 64) / 18
        pulse_at(s, f'vp{k}', 12 + 12 * k, (round(dx, 2), round(dy, 2)), 1.12, 9)
        s.group(f'v{k}', sel, A(f'vp{k}', 1.2, 'ease-out'), 'c', 'rk')


@redo('1faef')
def r_fight_cloud(s):  # 🫯 a brawl: the fists punch out of the dust cloud at the viewer one after the other, the
    # stars spin round in 3D, the cloud puffs
    s.loop = 1.2
    fists = [(IDS((4, 23)), (-3, -3), 15), (IDS((24, 43)), (3, 3), 48), (IDS((44, 63)), (3, -3), 80)]
    s.group('cloud', C('puff'), A('puffswell', 1.2), 'c')
    for k, (sel, mv, pk) in enumerate(fists):
        pulse_at(s, f'pn{k}', pk, mv, 1.22, 12)
        s.group(f'f{k}', sel, A(f'pn{k}', 1.2, 'ease-out'), 'c')
    coin_kf(s, 'starspin')
    for k, sel in enumerate((IDS((69, 79)), IDS((80, 90)), IDS((91, 101)))):
        s.group(f'st{k}', sel, A('starspin', 1.2, 'linear'), 'c')
    s.each('sp', C('sparkle'), A('twinkle', 1.2), 'c', stagger=.3)


@redo('1f4ab')
def r_dizzy_star(s):  # 💫 dizzy: the star spins round like a coin (in 3D) at the head of its trail, which flickers
    s.loop = 2.4
    slab_spin(s, 1.2, 0, 100, sel=C('star'), push=1.06, depth=4)   # with its thickness (the first: paper-thin, rejected 2026-12-10)
    feature(s, 'trail', 'trail', A('trailflick', 1.2), 'c', None)
    s.each('sp', C('sparkle'), A('twinkle', 1.2), 'c', stagger=.6)


@redo('1f4a6')
def r_droplets(s):  # 💦 splash: the drops spring out at the viewer one after the other, each away from the middle
    s.loop = 1.2
    for k, n in enumerate(s.instances(C('tear'))):
        sel = inst('tear', n)
        b = s.box(sel)
        dx, dy = ((b[0] + b[2]) / 2 - 64) / 12, ((b[1] + b[3]) / 2 - 64) / 12
        pulse_at(s, f'dp{k}', 18 + 30 * k, (round(dx, 2), round(dy, 2)), 1.14, 14)
        s.group(f'd{k}', sel, A(f'dp{k}', 1.2, 'ease-out'), 'c')


@redo('1f4a8')
def r_dash(s):  # 💨 dashing away: the puff swells, then shoots off into the distance (smaller) and comes back; the
    # speed lines stretch
    s.loop = 1.2
    for k, n in enumerate(s.instances(C('speed'))):
        pk = 20 + 15 * k
        s.kf(f'sk{k}', f'0%,{num(pk - 15)}%,{num(pk + 15)}%,100%{{transform:scaleX(1)}}{num(pk)}%{{transform:scaleX(1.4)}}')
        sel = inst('speed', n)
        s.group(f'sp{k}', sel, A(f'sk{k}', 1.2), at_of(s, sel, 'r'))
    s.group('pf', C('puff'), A('whoosh', 1.2), 'c')


@redo('1f573')
def r_hole(s):  # 🕳️ the hole gapes: its mouth opens wider towards the viewer and the dark inside deepens
    s.loop = 2.4
    s.group('hole', ALL, A('gape', 2.4), 'c')
    s.group('deep', IDS(3), A('deepen', 2.4), 'c', 'hole')


@redo('1f4ac')
def r_speech(s):  # 💬 typing: the dots rise one after the other, coming forward at the viewer; the bubble pops
    s.loop = 2.4
    s.group('bub', ALL, A('speakpop', 2.4), (22, 118))
    for k, n in enumerate(s.instances(C('dot'))):
        pulse_at(s, f'tp{k}', 14 + 14 * k, (0, -4), 1.2, 10)
        s.group(f'd{k}', inst('dot', n), A(f'tp{k}', 1.2, 'ease-out'), 'c', 'bub')


@redo('1f441-200d-1f5e8')
def r_eye_bubble(s):  # 👁️‍🗨️ the eye in the bubble looks one way and the other (the iris goes round the eyeball,
    # narrowing at the sides) and blinks
    s.loop = 2.4
    s.group('eye', IDS((5, 10)), A('eyeblink', 2.4), 'c')
    s.group('iris', IDS(6, 7), A('irislook', 2.4), 'c', 'eye')


@redo('1f5e8')
def r_left_bubble(s):  # 🗨️ said: the bubble pops out at the viewer from its tail and turns a little in 3D
    s.loop = 2.4
    s.group('bub', ALL, A('speakpop', 2.4), (22, 118))
    rock3d(s, 'rk', ALL, 2.4, 14, 'bub', gloss=0)


@redo('1f5ef')
def r_anger_bubble(s):  # 🗯️ shouted: the jagged bubble jolts out at the viewer, then turns a little in 3D
    s.loop = 2.4
    s.group('bub', ALL, A('angerpop', 2.4), 'c')
    rock3d(s, 'rk', ALL, 2.4, 14, 'bub', gloss=0)


@redo('1f4ad')
def r_thought(s):  # 💭 a thought comes: the bubbles pop up one after the other, the cloud puffs and drifts a little
    # in 3D
    s.loop = 2.4
    bubbles = lr(s, 'bubble')
    for k, (sel, _) in enumerate(sorted(bubbles, key=lambda sb: -sb[1][3])):
        s.group(f'bb{k}', sel, A('bubblepop', 2.4, 'ease-out', -.3 * (1 - k)), 'c')
    feature(s, 'cloud', 'cloud', A('puffswell', 2.4), 'b', None)
    rock3d(s, 'crk', C('cloud'), 2.4, 16, 'cloud', gloss=0)


@redo('1f4a4')
def r_zzz(s):  # 💤 asleep: the Zs float up one after the other, growing as they drift towards the viewer and turning
    s.loop = 2.4
    for k, n in enumerate(s.instances(C('zzz'))):
        pk = 20 + 28 * k
        s.kf(f'zf{k}', f'0%,{num(pk - 18)}%,{num(min(100, pk + 18))}%,100%{{transform:translate(0,0) scale(1,1)}}'
                       f'{num(pk)}%{{transform:translate(2px,-4px) scale(.8,1.16)}}')
        s.group(f'z{k}', inst('zzz', n), A(f'zf{k}', 2.4), 'c')


# ---------------------------------------------------------------- hands: whole-hand movements in depth

def kf3d(stops):
    """Keyframes of a solid piece moving in depth. stops: [(pct, yaw, pitch, roll, push, dx, dy)]: yaw turns it round
    its upright axis (it narrows, with a slight perspective skew), pitch tips it towards (>0) or away from the viewer
    round its crosswise axis (it shortens), roll turns it in the picture's plane, push > 1 brings it nearer (bigger),
    dx, dy move it."""
    out = ''
    for st in stops:
        pct, yaw, pitch, roll, push, dx, dy = list(st) + [0, 0, 0, 0, 1, 0, 0][len(st):]
        yr, pr = math.radians(yaw), math.radians(pitch)
        sx, sy = push * math.cos(yr), push * math.cos(pr)
        t = []
        if dx or dy:
            t.append(f'translate({num(dx)}px,{num(dy)}px)')
        t.append(f'rotate({num(roll)}deg)')
        t.append(f'skew({num(round(-4 * math.sin(pr), 2))}deg,{num(round(4 * math.sin(yr), 2))}deg)')
        t.append(f'scale({num(round(sx, 4))},{num(round(sy, 4))})')
        out += f'{num(pct)}%{{transform:{" ".join(t)}}}'
    return out


def hand3d(s, name, stops, dur, piv='b', timing='ease-in-out', sel=None):
    """A hand moving in depth (see kf3d). A hand coming out of a sleeve cut by the tile's edge turns round the sleeve's
    opening, its cuff still (see hand_move); sel: only these parts move (the rest - motion lines, rays - stays)."""
    s.kf(name, kf3d(stops))
    if sel is not None:
        return s.group('hand', sel, A(name, dur, timing), piv)
    return hand_move(s, name, dur, piv, timing=timing)


def _mirror(stops):
    return [(p, -y, pi, -r, pu, -dx, dy) for p, y, pi, r, pu, dx, dy in [list(st) + [0, 0, 0, 0, 1, 0, 0][len(st):] for st in stops]]


Z = (0, 0, 0, 0, 1, 0, 0)          # at rest


def _st(pct, yaw=0, pitch=0, roll=0, push=1, dx=0, dy=0):
    return (pct, yaw, pitch, roll, push, dx, dy)


HAND3D = {
    # code: (loop, dur, stops, pivot, comment)
    '1f91a': (2.4, 2.4, [_st(0), _st(30, yaw=-28, dy=-1), _st(70, yaw=26, dy=-1), _st(100)], 'b',
              '🤚 raised: the hand turns a little to one side and the other (round its upright axis), held up'),
    '1f590': (2.4, 2.4, [_st(0), _st(25, yaw=-22, push=1.06), _st(50, push=1.1), _st(75, yaw=22, push=1.06), _st(100)], 'b',
              '🖐️ fingers splayed: the hand comes forward at the viewer, turning one way and the other'),
    '270b': (1.2, 1.2, [_st(0), _st(30, pitch=-18, push=.96), _st(50, pitch=10, push=1.16), _st(70, push=1.02), _st(100)], 'b',
             '✋ high five: the hand draws back, then slaps forward at the viewer'),
    '1f596': (2.4, 2.4, [_st(0), _st(25, pitch=14, push=1.08, dy=-2), _st(60, yaw=-14, pitch=14, push=1.08, dy=-2), _st(100)], 'b',
              '🖖 live long and prosper: the hand rises towards the viewer, holds the salute and turns a little'),
    '1faf1': (2.4, 2.4, [_st(0), _st(30, pitch=32, push=1.04), _st(60, pitch=-20, push=1.06), _st(100)], 'l',
              '🫱 reaching out: the hand turns round its length (the palm rolls), offered for a handshake'),
    '1faf2': (2.4, 2.4, [_st(0), _st(30, pitch=32, push=1.04), _st(60, pitch=-20, push=1.06), _st(100)], 'r',
              '🫲 reaching out: the hand turns round its length (the palm rolls), offered for a handshake'),
    '1faf3': (1.2, 1.2, [_st(0), _st(25, pitch=-30, roll=4), _st(45), _st(70, pitch=-24, roll=3), _st(100)], 'l',
              '🫳 calm down / drop it: the palm pats down, tipping away from the viewer, twice'),
    '1faf4': (2.4, 2.4, [_st(0), _st(40, pitch=24, push=1.07, roll=-4), _st(70, pitch=24, push=1.07, roll=-4), _st(100)], 'l',
              '🫴 offering: the open palm lifts and tips up towards the viewer, holds, and goes back'),
    '1f44c': (1.2, 1.2, [_st(0), _st(25, pitch=22, push=1.05), _st(50), _st(75, pitch=16, push=1.03), _st(100)], 'b',
              '👌 okay!: the hand nods towards the viewer twice'),
    '1f90c': (1.2, .6, [_st(0), _st(50, pitch=26, push=1.04, dy=-2), _st(100)], 'b',
              '🤌 "ma che vuoi?": the pinched fingers shake up and down from the wrist (tipping towards the viewer)'),
    '1f90f': (2.4, 2.4, [_st(0), _st(35, yaw=26, push=1.06), _st(70, yaw=26, push=1.06), _st(100)], 'r',
              '🤏 a tiny bit: the hand turns to show the small gap and holds it up nearer'),
    '270c': (2.4, 2.4, [_st(0), _st(30, yaw=-16, push=1.1, dy=-2), _st(70, yaw=16, push=1.1, dy=-2), _st(100)], 'b',
             '✌️ peace: the hand comes up towards the viewer, turning one way and the other'),
    '1f91e': (1.2, 1.2, [_st(0), _st(15, roll=-5, push=1.04), _st(30, roll=4, push=1.06), _st(45, roll=-4, push=1.06),
                         _st(60, roll=3, push=1.04), _st(80, yaw=10), _st(100)], 'b',
              '🤞 fingers crossed: the hand shakes eagerly, hoping, held towards the viewer'),
    '1f91f': (2.4, 2.4, [_st(0), _st(30, yaw=-24, push=1.06), _st(70, yaw=24, push=1.06), _st(100)], 'b',
              '🤟 love you: the hand turns one way and the other towards the viewer'),
    '1f918': (1.2, .6, [_st(0), _st(40, pitch=28, push=1.06, dy=-2), _st(100)], 'b',
              '🤘 rock on: the hand bangs to the beat, tipping forward at the viewer'),
    '1f919': (1.2, 1.2, [_st(0), _st(25, roll=-12, yaw=-22), _st(75, roll=12, yaw=22), _st(100)], 'c',
              '🤙 call me / hang loose: the hand rocks, turning round as it tips side to side'),
    '1f448': (1.2, 1.2, [_st(0), _st(25, yaw=-22, push=1.1, dx=-4), _st(60), _st(100)], 'r',
              '👈 this way: the hand jabs left, turning into the direction'),
    '1f449': (1.2, 1.2, [_st(0), _st(25, yaw=22, push=1.1, dx=4), _st(60), _st(100)], 'l',
              '👉 this way: the hand jabs right, turning into the direction'),
    '1f446': (1.2, 1.2, [_st(0), _st(25, pitch=-20, push=1.05, dy=-4), _st(60), _st(100)], 'b',
              '👆 up there: the hand jabs up, tipping back'),
    '261d': (1.2, 1.2, [_st(0), _st(25, pitch=-20, push=1.05, dy=-4), _st(60), _st(100)], 'b',
             '☝️ one moment / attention: the raised finger jabs up, tipping back'),
    '1f447': (1.2, 1.2, [_st(0), _st(25, pitch=20, push=1.1, dy=4), _st(60), _st(100)], 't',
              '👇 down here: the hand jabs down, tipping forward'),
    '1f595': (1.2, 1.2, [_st(0), _st(25, pitch=-14, push=1.0), _st(45, pitch=12, push=1.16), _st(65, push=1.04), _st(100)], 'b',
              '🖕 the hand thrusts forward at the viewer'),
    '1faf5': (1.2, 1.2, [_st(0), _st(20, push=1.2), _st(40), _st(60, push=1.14), _st(80), _st(100)], 'c',
              '🫵 you!: the finger jabs at the viewer twice (comes nearer)'),
    '1f44d': (1.2, 1.2, [_st(0), _st(30, pitch=16, push=1.08, dy=-3, roll=-4), _st(55, push=1.02), _st(100)], 'b',
              '👍 good!: the thumb pumps up, the fist tipping towards the viewer'),
    '1f44e': (1.2, 1.2, [_st(0), _st(30, pitch=-16, push=1.06, dy=3, roll=4), _st(55, push=1.01), _st(100)], 't',
              '👎 no good: the thumb jabs down, the fist tipping away'),
    '1faf9': (1.2, 1.2, [_st(0), _st(30, yaw=-22, push=1.1, dx=-4), _st(60), _st(100)], 'r',
              '🫹 over there: the thumb jabs left, the fist turning into the direction'),
    '1fafa': (1.2, 1.2, [_st(0), _st(30, yaw=22, push=1.1, dx=4), _st(60), _st(100)], 'l',
              '🫺 over there: the thumb jabs right, the fist turning into the direction'),
    '270a': (1.2, 1.2, [_st(0), _st(30, pitch=18, push=1.08, dy=-5), _st(55, push=1.01), _st(100)], 'b',
             '✊ solidarity / power: the fist pumps up, tipping towards the viewer'),
    '1f44a': (1.2, 1.2, [_st(0), _st(20, push=.92, pitch=-10), _st(40, push=1.24), _st(60, push=1.04), _st(100)], 'c',
              '👊 pow: the fist draws back, then punches out at the viewer'),
    '1f91b': (1.2, 1.2, [_st(0), _st(25, yaw=10, dx=3), _st(50, yaw=-18, push=1.08, dx=-5), _st(70), _st(100)], 'r',
              '🤛 fist bump: the fist draws back and bumps to the left, turning into the bump'),
    '1f91c': (1.2, 1.2, [_st(0), _st(25, yaw=-10, dx=-3), _st(50, yaw=18, push=1.08, dx=5), _st(70), _st(100)], 'l',
              '🤜 fist bump: the fist draws back and bumps to the right, turning into the bump'),
    '1faf6': (1.2, 1.2, [_st(0), _st(10, push=1.08), _st(20, push=.98), _st(30, push=1.05), _st(40), _st(100)], 'c',
              '🫶 heart hands: the heart beats out at the viewer'),
    '1f450': (2.4, 2.4, [_st(0), _st(40, pitch=22, push=1.08, dy=-2), _st(70, pitch=22, push=1.08, dy=-2), _st(100)], 'b',
              '👐 open hands: the hands open up and tip towards the viewer, offering'),
    '1f932': (2.4, 2.4, [_st(0), _st(40, pitch=24, push=1.06, dy=-3), _st(70, pitch=24, push=1.06, dy=-3), _st(100)], 'b',
              '🤲 palms up: the cupped hands lift and tip up towards the viewer, praying or offering'),
    '1f91d': (1.2, .6, [_st(0), _st(50, pitch=20, dy=-2), _st(100)], 'c',
              '🤝 deal: the joined hands pump up and down, tipping forward from the wrists'),
    '270d': (2.4, 1.2, [_st(0), _st(25, dx=2, dy=-1, roll=-3, yaw=8), _st(50, dx=4), _st(75, dx=2, dy=1, roll=3, yaw=-6), _st(100)], 'c',
             '✍️ writing: the hand writes in small loops, the pen tipping and turning'),
    '1f485': (2.4, 2.4, [_st(0), _st(30, yaw=-30, roll=-4), _st(70, yaw=26, roll=3), _st(100)], 'b',
              '💅 admiring the nails: the hand turns one way and the other to show them'),
    '1f933': (2.4, 2.4, [_st(0), _st(30, pitch=14, yaw=-12, push=1.04), _st(70, pitch=14, yaw=12, push=1.04), _st(100)], 'b',
              '🤳 selfie: the phone is tipped and turned to frame the picture'),
}


HAND_SEL = {
    '1f90c': NOT(IDS((70, 73))),          # the motion lines at the sides stay
    '1f44a': NOT(IDS((60, 63))),          # the impact marks stay
    '1f485': NOT(IDS((43, 60))),          # the polish bottle stays on the table
    '270d': NOT(IDS(0)),                  # the written line stays on the paper while the pen writes
}


def _hand_redo(code, loop, dur, stops, piv, sel=None):
    def fn(s):
        s.loop = loop
        hand3d(s, 'h3', stops, dur, piv, sel=sel)
    fn.__name__ = f'r_hand_{code}'
    return fn


for _c, (_lp, _d, _sts, _pv, _cm) in HAND3D.items():
    redo(_c)(_hand_redo(_c, _lp, _d, _sts, _pv, HAND_SEL.get(_c)))


@redo('1f44b')
def r_waving(s):  # 👋 hello: the hand waves from the wrist, turning round as it swings (the palm faces one way then
    # the other); the motion lines blink
    s.loop = 1.2
    s.kf('wave3d', kf3d([_st(0), _st(25, roll=12, yaw=-24, push=.97), _st(75, roll=-9, yaw=22, push=.97), _st(100)]))
    s.group('hand', NOT(C('lines')), A('wave3d', 1.2), lambda b: ((b[0] + b[2]) / 2, b[3] - 40))
    s.kf('lnA', '0%,50%,100%{opacity:1}25%{opacity:.4}')
    s.kf('lnB', '0%,50%,100%{opacity:1}75%{opacity:.4}')
    s.group('la', AND(C('lines'), lambda lf: lf.data.get('side') == '0'), A('lnA', 1.2), 'c')
    s.group('lb', AND(C('lines'), lambda lf: lf.data.get('side') == '1'), A('lnB', 1.2), 'c')


def _push_lines(s, side):
    b = s.box(ALL)
    if side > 0:
        return lambda lf: lf.box and lf.box[0] > b[2] - 26
    return lambda lf: lf.box and lf.box[2] < b[0] + 26


@redo('1faf7', '1faf8')
def r_pushing(s):  # 🫷 🫸 stop / push away: the palm shoves to its side and forward at the viewer; the motion lines flash
    s.loop = 1.2
    d = -1 if base_of(s.name) == '1faf7' else 1
    lines = _push_lines(s, -d)
    s.kf('push3d', kf3d([_st(0), _st(20, yaw=10 * d, dx=2 * d), _st(45, yaw=-16 * d, push=1.1, dx=-5 * d), _st(70), _st(100)]))
    s.group('hand', NOT(lines), A('push3d', 1.2), 'c')
    s.kf('pl', '0%,30%,70%,100%{opacity:1}45%{opacity:.3}')
    s.group('pl', lines, A('pl', 1.2), 'c')


@redo('1faf0')
def r_finger_heart(s):  # 🫰 finger heart / snap: the fingers snap (the hand flicks towards the viewer) and the
    # little heart pops out at the viewer
    s.loop = 1.2
    s.kf('snap3d', kf3d([_st(0), _st(20, pitch=-12), _st(30, pitch=16, push=1.05), _st(50), _st(100)]))
    s.group('hand', NOT(C('heart')), A('snap3d', 1.2), 'b')
    pulse_at(s, 'hp', 40, (2, -3), 1.3, 18)
    s.group('heart', C('heart'), A('hp', 1.2, 'ease-out'), 'c')


@redo('1f44f')
def r_clapping(s):  # 👏 clapping: the near hand swings in to the far one, turning round its wrist into the clap;
    # the lines flash at each clap
    s.loop = 1.2
    hb = s.box(C('hand'))
    s.kf('clap3d', kf3d([_st(0), _st(50, roll=9, yaw=-28, push=.97, dx=3), _st(100)]))
    s.group('near', C('hand'), A('clap3d', .6), (hb[2], hb[3]) if hb else 'br')
    s.group('lines', C('lines'), A('flash', .6), 'c')
    s.kf('flash', '0%,30%,100%{opacity:1}55%,80%{opacity:0}')


@redo('1f64c')
def r_raising_hands(s):  # 🙌 hooray: the hands go up in turn, waving towards the viewer; the lines flash
    s.loop = 1.2
    for k, (sel, _) in enumerate(lr(s, 'hand')):
        pk = 25 + 50 * k
        s.kf(f'hr{k}', kf3d([_st(0), _st(max(0, pk - 25)), _st(pk, pitch=18, push=1.06, dy=-4, roll=-6 if k == 0 else 6),
                             _st(min(100, pk + 25)), _st(100)]))
        s.group(f'hd{k}', sel, A(f'hr{k}', 1.2), 'b')
    feature(s, 'lines', 'lines', A('flash', .6), 'c', None)
    s.kf('flash', '0%,30%,100%{opacity:1}55%,80%{opacity:0}')


@redo('1f64f')
def r_folded_hands(s):  # 🙏 praying / thank you: the joined hands bow forward towards the viewer and rise again, the
    # rays glow
    s.loop = 2.4
    s.kf('bow3d', kf3d([_st(0), _st(40, pitch=22, push=1.03, dy=2), _st(65, pitch=22, push=1.03, dy=2), _st(100)]))
    s.group('hands', NOT(C('rays')), A('bow3d', 2.4), 'b')
    s.each('r', C('rays'), A('raysB', 1.2), 'c', stagger=.6)
    s.kf('raysB', '0%,100%{transform:scale(1);opacity:1}50%{transform:scale(.93);opacity:.6}')


@redo('1f4aa')
def r_flexed(s):  # 💪 strong: the arm curls tighter and turns towards the viewer, the biceps swelling nearer
    s.loop = 1.2
    s.kf('flex3d', kf3d([_st(0), _st(50, roll=-5, yaw=-16, push=1.06), _st(100)]))
    hand_move(s, 'flex3d', 1.2, lambda b: (b[0] + 10, b[3]))


# ---------------------------------------------------------------- body parts

BODY3D = {
    '1f9bf': (2.4, 2.4, [_st(0), _st(30, roll=-10, pitch=16, push=1.06), _st(45, roll=-12, pitch=18, push=1.08), _st(70), _st(100)], 't',
              'mechanical leg: a kick: the leg swings forward from the hip towards the viewer and back'),
    '1f9b5': (2.4, 2.4, [_st(0), _st(30, roll=-10, pitch=16, push=1.06), _st(45, roll=-12, pitch=18, push=1.08), _st(70), _st(100)], 't',
              'leg: a kick: the leg swings forward towards the viewer and back'),
    '1f9b6': (1.2, 1.2, [_st(0), _st(25, pitch=-22, dy=-1), _st(50), _st(75, pitch=-16), _st(100)], 'b',
              'foot: tapping: the foot tips up from the heel and down again, twice'),
    '1f442': (2.4, 2.4, [_st(0), _st(35, yaw=-30, push=1.06), _st(70, yaw=-30, push=1.06), _st(100)], 'c',
              'ear: listening: the ear turns towards the sound (round its upright axis), holds, and turns back'),
    '1f9bb': (2.4, 2.4, [_st(0), _st(35, yaw=-30, push=1.06), _st(70, yaw=-30, push=1.06), _st(100)], 'c',
              'ear with hearing aid: listening: the ear turns towards the sound, holds, and turns back'),
    '1f443': (1.2, 1.2, [_st(0), _st(12, pitch=-12, push=1.04, dy=-1), _st(24), _st(36, pitch=-12, push=1.04, dy=-1), _st(48), _st(100)], 'b',
              'nose: sniffing: two quick sniffs, the nose tipping up towards the viewer, then a rest'),
    '1f9e0': (2.4, 2.4, [_st(0), _st(30, yaw=-26, push=1.03), _st(70, yaw=26, push=1.03), _st(100)], 'c',
              'brain: thinking: the brain turns one way and the other, round its upright axis'),
    '1f9b7': (2.4, 2.4, [_st(0), _st(30, yaw=-38), _st(70, yaw=38), _st(100)], 'c',
              'tooth: the tooth turns one way and the other to show its sides'),
    '1f9b4': (2.4, 2.4, [_st(0), _st(25, pitch=40, dy=-3, roll=-6), _st(50, dy=-4), _st(75, pitch=-40, dy=-3, roll=6), _st(100)], 'c',
              'bone: tossed: the bone flips over round its length as it hops up and comes down'),
    '1f444': (2.4, 2.4, [_st(0), _st(20, push=.92), _st(40, yaw=-14, push=1.12), _st(55, push=1.02), _st(70), _st(100)], 'c',
              'mouth: a kiss: the lips pucker, push out at the viewer turning a little, and settle'),
}

for _c, (_lp, _d, _sts, _pv, _cm) in BODY3D.items():
    redo(_c)(_hand_redo(_c, _lp, _d, _sts, _pv))


@redo('1f9be')
def r_mech_arm(s):  # 🦾 mechanical arm: strong: the arm curls tighter and turns towards the viewer, the biceps swelling nearer
    r_flexed(s)


@redo('1fac0')
def r_anatomical_heart(s):  # 🫀 anatomical heart: beating: two beats out at the viewer and a rest, the heart turning a
    # little in 3D
    s.loop = 2.4
    s.group('beat', ALL, A('beat', 1.2, 'ease-out'), (64, 74))
    rock3d(s, 'rk', ALL, 2.4, 18, 'beat', gloss=0)


@redo('1fac1')
def r_lungs(s):  # 🫁 lungs: breathing: they fill out (wider and nearer) and empty again
    s.loop = 2.4
    s.kf('breathe3d', '0%,100%{transform:scale(1,1)}45%,55%{transform:scale(1.08,1.04)}')
    s.group('lungs', ALL, A('breathe3d', 2.4), 'b')


@redo('1f440')
def r_eyes(s):  # 👀 eyes: looking around: the irises go round the eyeballs (to the side, then up), narrowing as they
    # turn away; a blink
    s.loop = 2.4
    s.kf('iris3d', '0%,10%,90%,100%{transform:translate(0,0) scale(1,1)}20%,38%{transform:translate(-7px,1px) scale(.8,1)}'
                   '50%,66%{transform:translate(0,-7px) scale(1,.82)}')
    for k, n in enumerate(s.instances(C('eye'))):
        s.group(f'bl{k}', inst('eye', n), A('blink', 2.4, 'linear'), 'c')
        ir = [lf.i for lf in s.leaves if lf.data.get('n') == n and 'eye' in lf.classes][1:3]
        s.group(f'ir{k}', IDS(*ir), A('iris3d', 2.4), 'c', f'bl{k}')


@redo('1f441')
def r_eye(s):  # 👁️ eye: watching: the iris goes round the eyeball to one side and the other (narrowing at the sides),
    # the eye blinks
    s.loop = 2.4
    s.group('eye', ALL, A('eyeblink', 2.4), 'c')
    s.kf('iris1', '0%,100%{transform:translate(0,0) scale(1,1)}15%,38%{transform:translate(-14px,0) scale(.78,1)}'
                  '62%,85%{transform:translate(14px,0) scale(.78,1)}')
    s.group('iris', IDS(2, 3), A('iris1', 2.4), 'c', 'eye')


@redo('1f445')
def r_tongue(s):  # 👅 tongue: sticking out: the tongue pushes out at the viewer and wags side to side (turning round)
    s.loop = 1.2
    tongue = IDS((7, 18))
    s.kf('tg3d', kf3d([_st(0), _st(25, yaw=-18, roll=-6, push=1.05), _st(50, push=1.08), _st(75, yaw=18, roll=6, push=1.05), _st(100)]))
    s.group('tg', tongue, A('tg3d', 1.2), (64, 36))


@redo('1fae6')
def r_biting_lip(s):  # 🫦 biting lip: flirty: the teeth bite down on the lower lip, which squishes, as the mouth turns a
    # little in 3D
    s.loop = 2.4
    s.group('lips', ALL, A('bite', 1.2), 'c')
    rock3d(s, 'rk', ALL, 2.4, 14, 'lips', gloss=0)


# ---------------------------------------------------------------- person symbols, the dancer

@redo('1f5e3')
def r_speaking_head(s):  # 🗣️ speaking head: speaking out: the head pushes forward with each word (towards the
    # viewer), the sound wave bursts out in front
    s.loop = 1.2
    s.kf('speak3d', kf3d([_st(0), _st(25, yaw=-10, pitch=6, push=1.04), _st(50), _st(100)]))
    s.group('head', NOT(IDS(3)), A('speak3d', 1.2), 'b')
    pulse_at(s, 'wave', 30, (-3, 0), 1.25, 18)
    s.group('wave', IDS(3), A('wave', 1.2, 'ease-out'), (20, 76))


@redo('1f464')
def r_bust(s):  # 👤 bust in silhouette: someone: the bust turns a little one way and the other, its shine held
    s.loop = 2.4
    rock3d(s, 'rk', ALL, 2.4, 22, pivot='b')


@redo('1f465')
def r_busts(s):  # 👥 busts in silhouette: people: the two busts turn in turn, one way and the other
    s.loop = 2.4
    rock3d(s, 'rkA', IDS(0, 1), 2.4, 20, pivot='b')
    s.kf('rkBk', kf3d([_st(0), _st(25, yaw=-20), _st(50), _st(75, yaw=20), _st(100)]))
    s.group('rkB', IDS(2, 3), A('rkBk', 2.4, 'ease-in-out', 0), 'b')


@redo('1fac2')
def r_hugging(s):  # 🫂 people hugging: a warm hug: they squeeze each other tight (narrower, nearer) twice and rock
    s.loop = 2.4
    s.kf('hug3d', kf3d([_st(0), _st(15, push=1.03, yaw=12), _st(30), _st(45, push=1.03, yaw=-12), _st(60), _st(100)]))
    s.group('hug', ALL, A('hug3d', 2.4), 'b')


@redo('1f463')
def r_footprints(s):  # 👣 footprints: walking: the feet step in turn, each lifting towards the viewer and pressing down
    s.loop = 1.2
    for k, sel in enumerate((IDS((0, 6)), IDS((7, 13)))):
        s.kf(f'step{k}', kf3d([_st(0), _st(25 + 50 * k - 25 if k else 0), _st(25 + 50 * k, pitch=18, push=1.1, dy=-2),
                               _st(min(100, 50 + 50 * k)), _st(100)]))
        s.group(f'f{k}', sel, A(f'step{k}', 1.2), 'b')


@redo('1fac6')
def r_fingerprint(s):  # 🫆 fingerprint: identity: the print is pressed in (away from the viewer) and comes back,
    # tipping a little
    s.loop = 2.4
    s.kf('press3d', kf3d([_st(0), _st(30, pitch=-14, push=.93), _st(50, pitch=-14, push=.93), _st(75), _st(100)]))
    s.group('fp', ALL, A('press3d', 2.4), 'c')


@redo('1f483')
def r_dancer(s):  # 💃 dancing: the dancer twirls from the feet (turning round one way and the other, the dress
    # swinging), the head looks round in 3D
    s.loop = 2.4
    s.kf('twirl3d', kf3d([_st(0), _st(25, yaw=-32, roll=3, dy=-1.5), _st(50), _st(75, yaw=32, roll=-3, dy=-1.5), _st(100)]))
    s.group('fig', NOT(C('shadow')), A('twirl3d', 1.2), 'b')
    s.each('e', C('eye'), A('blink', 2.4, 'linear'), 'c', 'fig')
    person_turn(s, PT_LOOK, 2.4)


# ====================================================================== 9. the review pass, part 2: the things
# Animals & Nature, Food & Drink, Travel & Places, Activities, Objects, Symbols, Flags: each emoji looked at on its own,
# with a movement in depth that fits it. The shared tools first: a solid piece turning in depth with its shading
# following (solid3d), a leaf turning round its midrib (flutter3d), a tail wagging towards and away from the viewer.

def _full(st):
    return tuple(list(st) + [0, 0, 0, 0, 1, 0, 0][len(st):])


def _mask_filter(s):
    fid = f'wf_{s.name.replace("-", "_")}'
    if fid not in s.extra_defs:
        s.extra_defs += f'<filter id="{fid}"><feColorMatrix values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 1 0"/></filter>'
    return fid


def _ang(a):
    """A turn past a quarter seen as the shading sees it: a coin turned 135 degrees shows its back turned 45 degrees."""
    return a if -90 <= a <= 90 else math.degrees(math.asin(math.sin(math.radians(a))))


def shade_render(s, name, box, stops, dur, timing='ease-in-out', delay=0.0, op=.34, alt=False, tint='#140c1c', wrap=True):
    """A render function for the group `name`: its elements, then a soft dark gradient over the side turning away
    (yaw > 0 darkens the left side, yaw < 0 the right, pitch < 0 the top, pitch > 0 the bottom), clipped to the
    group's own silhouette (a mask made of its elements), its opacity following the turn (0 at rest)."""
    gid = f'sh_{s.name.replace("-", "_")}_{name}'
    fid = _mask_filter(s)
    x0, y0, x1, y1 = box
    rects = ''
    grad = {'l': (0, 0, 1, 0), 'r': (1, 0, 0, 0), 't': (0, 0, 0, 1), 'b': (0, 1, 0, 0)}
    for side, f in (('l', lambda y, p: max(0, y)), ('r', lambda y, p: max(0, -y)),
                    ('t', lambda y, p: max(0, -p)), ('b', lambda y, p: max(0, p))):
        vals = [(st[0], round(op * min(1, f(_ang(st[1]), _ang(st[2])) / 30), 3)) for st in stops]
        if not any(v > .005 for _, v in vals):
            continue
        s.kf(f'{gid}{side}', ''.join(f'{num(p)}%{{opacity:{num(v)}}}' for p, v in vals))
        a, b, c, d = grad[side]
        s.extra_defs += (f'<linearGradient id="{gid}{side}g" x1="{a}" y1="{b}" x2="{c}" y2="{d}">'
                         f'<stop offset="0" stop-color="{tint}" stop-opacity=".9"/><stop offset=".35" stop-color="{tint}" '
                         f'stop-opacity=".35"/><stop offset=".7" stop-color="{tint}" stop-opacity="0"/></linearGradient>')
        s.extra_css += f'.{gid}{side}{{animation:{A(f"{gid}{side}", dur, timing, delay, alt)}}}'
        rects += (f'<rect class="{gid}{side}" x="{num(x0 - 1)}" y="{num(y0 - 1)}" width="{num(x1 - x0 + 2)}" '
                  f'height="{num(y1 - y0 + 2)}" fill="url(#{gid}{side}g)" opacity="0"/>')
    if not rects:
        return None

    def render(inner):
        body = (f'<g id="{gid}">{inner}</g><mask id="{gid}m" maskUnits="userSpaceOnUse" x="-64" y="-64" width="256" '
                f'height="256"><use href="#{gid}" filter="url(#{fid})"/></mask><g mask="url(#{gid}m)">{rects}</g>')
        return f'<g class="{name}">{body}</g>' if wrap else body
    return render


def solid3d(s, name, sel, stops, dur, origin='b', parent=None, timing='ease-in-out', delay=0.0, shade=.34, alt=False):
    """A solid piece moving in depth (kf3d stops: (pct, yaw, pitch, roll, push, dx, dy)), the side that turns away
    darkening (see shade_render). Returns the group."""
    stops = [_full(st) for st in stops]
    s.kf(name, kf3d(stops))
    g = s.group(name, sel, A(name, dur, timing, delay, alt), origin, parent)
    if shade and s.box(sel):
        g.render = shade_render(s, name, s.box(sel), stops, dur, timing, delay, shade, alt)
    return g


def shade_only(s, name, sel, stops, dur, parent=None, timing='ease-in-out', delay=0.0, op=.34):
    """The shading of a turn (see shade_render) on a group that does not move itself (its parts turn: turn3d)."""
    stops = [_full(st) for st in stops]
    g = s.group(name, sel, None, 'c', parent)
    r = shade_render(s, name, s.box(sel), stops, dur, timing, delay, op, wrap=False)
    g.render = r
    return g


def GROUND(lf):
    """A soft shadow on the ground under a thing (a flat ellipse fading out at its edge)."""
    return bool(lf.soft and lf.box and lf.box[3] - lf.box[1] < 16 and lf.box[2] - lf.box[0] > 14 and lf.box[1] > 84)


def axis_kf(s, name, ang, vals, scale_x=False):
    """Keyframes squashing a piece across (or along) a direction `ang` (degrees, from its base to its tip) by the
    factors vals [(pct, k)]: a leaf turning round its midrib (it narrows across), a tail swinging towards the viewer
    (it shortens along)."""
    a = num(round(ang, 1))
    fn = 'scaleX' if scale_x else 'scaleY'
    s.kf(name, ''.join(f'{num(p)}%{{transform:rotate({a}deg) {fn}({num(k)}) rotate({num(round(-ang, 1))}deg)}}' for p, k in vals))
    return name


def flutter3d(s, part, dur=2.4, depth=.55, stagger=.37, parent=None, prefix='lf', sel=None):
    """Every instance of a part (leaves) turns round its own midrib in the breeze, from its base (the point its
    helper wrote, else the end of its box nearest the drawing's middle): it narrows across and widens back."""
    base = sel or C(part)
    insts = s.instances(base)
    for k, n in enumerate(insts):
        sl = AND(base, lambda lf, n=n: lf.data.get('n', '?') == n)
        b = s.box(sl)
        if not b:
            continue
        o = at_of(s, sl, None)
        if o is None:
            o = root_of(s)(b)
        cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
        ang = math.degrees(math.atan2(cy - o[1], cx - o[0])) if (cx, cy) != tuple(o) else -90
        # one after the other, but each at rest at the start of the loop (frame 0 is the still): its turn happens in
        # its own window of the loop
        w0 = round(45 * ((k * stagger) % 1), 1)
        kn = axis_kf(s, f'{prefix}k{k}', ang, [(0, 1), (w0, 1), (w0 + 18, round(1 - depth, 3)), (w0 + 34, 1),
                                               (w0 + 45, round(1 - depth * .4, 3)), (w0 + 55, 1), (100, 1)])
        s.group(f'{prefix}{k}', sl, A(kn, dur, 'ease-in-out'), o, parent)


def wag3d(s, sel, dur=.6, parent=None, name='tail', depth=.45, origin=None):
    """A tail wagging towards and away from the viewer: it shortens along its length (from its root), a little bigger
    on the near swing, smaller on the far one."""
    b = s.box(sel)
    if not b:
        return None
    o = origin or at_of(s, sel, None) or root_of(s)(b)
    cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
    ang = math.degrees(math.atan2(cy - o[1], cx - o[0]))
    k = round(1 - depth, 3)
    a, na = num(round(ang, 1)), num(round(-ang, 1))
    s.kf(f'{name}w', f'0%,50%,100%{{transform:rotate({a}deg) scale(1,1) rotate({na}deg)}}'
                     f'25%{{transform:rotate({a}deg) scale({k},1.06) rotate({na}deg)}}75%{{transform:rotate({a}deg) scale({k},.94) rotate({na}deg)}}')
    return s.group(name, sel, A(f'{name}w', dur), o, parent)


def ROUGH(*boxes):
    """Elements whose box lies inside one of these regions (x0, y0, x1, y1), with 1 unit of slack."""
    def f(lf):
        if not lf.box:
            return False
        return any(lf.box[0] >= b[0] - 1 and lf.box[1] >= b[1] - 1 and lf.box[2] <= b[2] + 1 and lf.box[3] <= b[3] + 1 for b in boxes)
    return f


REVIEW2 = {}          # code: the verdict line of the review list (written by the review, for the record)


def rv(codes, fn, **kw):
    """Register a recipe with its arguments for these codes."""
    for c in codes.split():
        RICH[c] = (lambda s, fn=fn, kw=kw: fn(s, **kw))
        RICH[c].__name__ = f'{fn.__name__}'


# ---------------------------------------------------------------- animals: faces seen from the front

def an_face(s, stops, dur=2.4, loop=None, sphere=None, depth=1.0, blinkd=None, extra=None, shade=.26, timing='ease-in-out'):
    """An animal's face seen from the front turns in 3D like a smiley's (the markings, eyes, nose slide across the
    head, the ears are carried round), the far side of the head shading; a blink."""
    s.loop = loop or dur
    s.solid_face = True       # the head turns as a solid, carrying the features (they never slide off a still head)
    keep = GROUND
    head = NOT(keep)
    # no shade_only here: the solid head shades its own far side (a second, still shading showed as a ghost of the
    # head left behind, 🦁 🐮)
    s.group('hd', head)
    turn3d(s, stops, dur, timing, sel=AND(head, NOT(C(*FACE_FLY))), sphere=sphere, still=(), depth=depth, surf=.9)
    if s.has('eye'):
        blink(s, 'hd', blinkd or s.loop)
    if extra:
        extra(s)


# ---------------------------------------------------------------- animals: whole bodies

def an_body(s, stops, dur=2.4, loop=None, origin='b', tail=None, taild=.6, blinkd=None, shade=.3, timing='ease-in-out', sel=None):
    """A whole animal (or plant, or thing) moving in depth: turning a little towards the viewer and back on its feet,
    stepping, tipping (kf3d stops), its far side shading; the ground shadow stays; a blink; the tail (a part or a
    selector) wags towards and away from the viewer."""
    s.loop = loop or dur
    body = sel or NOT(GROUND)
    solid3d(s, 'bd', body, stops, dur, origin, timing=timing, shade=shade)
    if tail is not None:
        tsel = C(tail) if isinstance(tail, str) else tail
        if s.sel(tsel):
            wag3d(s, tsel, taild, 'bd')
    if s.has('eye'):
        blink(s, 'bd', blinkd or s.loop)


def turnaround(y=22, p=0, bob=0, push=1.0):
    """A turn to one side and to the other and back (kf3d stops)."""
    return [_st(0), _st(25, yaw=y, pitch=p, dy=-bob, push=push), _st(50, dy=0), _st(75, yaw=-y, pitch=p, dy=-bob, push=push), _st(100)]


def look_at_viewer(y=24, p=6, hold=(25, 65), push=1.04):
    """Turning towards the viewer, holding, turning back."""
    return [_st(0), _st(hold[0], yaw=y, pitch=p, push=push), _st(hold[1], yaw=y, pitch=p, push=push), _st(min(100, hold[1] + 25)), _st(100)]


# ---------------------------------------------------------------- the animals & nature recipes

# ---------------------------------------------------------------- the top 500: shared movements in depth

def TURN(y=24, p=0, bob=0, push=1.0, roll=0):
    """Turning to one side and to the other (round the upright axis), back to the front between."""
    return [_st(0), _st(25, yaw=y, pitch=p, roll=roll, push=push, dy=-bob), _st(50), _st(75, yaw=-y, pitch=p, roll=-roll, push=push, dy=-bob), _st(100)]


def POP(push=1.14, pitch=12, at=20, yaw=0):
    """Coming out at the viewer once (nearer, tipping towards them) and settling."""
    return [_st(0), _st(at, yaw=yaw, pitch=pitch, push=push, dy=-1.5), _st(at + 18, push=.97), _st(at + 30), _st(100)]


def PRESS(push=.93, pitch=-12, at=20):
    """Pressed in, away from the viewer, and springing back."""
    return [_st(0), _st(at, pitch=pitch, push=push), _st(at + 15, pitch=4, push=1.04), _st(at + 28), _st(100)]


def HOP(h=5, push=1.08, yaw=0, at=35):
    """A hop towards the viewer: a crouch, up and nearer (tipping forward), down with a squash."""
    return [_st(0), _st(at - 20, push=.97, pitch=-6, dy=1), _st(at, yaw=yaw, pitch=8, push=push, dy=-h), _st(at + 20, push=1, dy=0),
            (at + 27, 0, -6, 0, .98, 0, .5), _st(at + 35), _st(100)]


def NOD(p=12, at=30):
    return [_st(0), _st(at, pitch=p), _st(at + 30, pitch=-p / 3), _st(min(100, at + 50)), _st(100)]


def SHAKE(y=28, roll=0, end=50):
    """A quick shake round the upright axis (a "no", a rattle, a buzz), then a rest."""
    k = end / 5
    return [_st(0), _st(k, yaw=y, roll=roll), _st(2 * k, yaw=-y, roll=-roll), _st(3 * k, yaw=y * .7, roll=roll * .7),
            _st(4 * k, yaw=-y * .5, roll=-roll * .5), _st(end), _st(100)]


def BEAT(push=1.1):
    return [_st(0), _st(10, push=push), _st(20, push=.98), _st(30, push=push * .96), _st(40), _st(100)]


def ob(s, stops, dur=2.4, loop=None, origin='c', sel=None, shade=.3, timing='ease-in-out'):
    """A thing moving in depth as a whole (see an_body): the group 'bd'."""
    an_body(s, stops, dur, loop, origin, shade=shade, timing=timing, sel=sel)
    return 'bd'


def wrap3d(s, fn, stops, dur, origin='c', shade=.3, sel=None):
    """A choreography (fn) inside a whole movement in depth: its top groups go into the group 'bd'."""
    n0 = len(s.groups)
    fn(s)
    for g in s.groups[n0:]:
        if g.parent is None:
            g.parent = 'bd'
    loop = s.loop
    g = solid3d(s, 'bd', sel or NOT(GROUND), stops, dur, origin, shade=shade)
    s.groups.remove(g)
    s.groups.insert(n0, g)
    s.loop = max(loop, dur)


def SIDE(s, left=True):
    """The elements on the left (or right) half of the drawing (by their centre)."""
    b = s.box()
    mid = (b[0] + b[2]) / 2
    return (lambda lf: lf.box and ((lf.box[0] + lf.box[2]) / 2 < mid) == left)


def fl_flower(s, stops=None, dur=2.4, origin='b'):
    """A flower in the breeze: it turns a little one way and the other on its stem (in depth, the far side shading),
    its leaves turning round their midribs."""
    ob(s, stops or TURN(20, 4, roll=2), dur, origin=origin)
    if s.has('leaf'):
        flutter3d(s, 'leaf', dur, .5, parent='bd')


def coin_spin(s, sel, name, dur, parent=None, origin='c', at=None):
    """A piece spinning once round its upright axis like a coin (its width following the cosine)."""
    return s.group(name, sel, A(coin_kf(s, f'{name}c'), dur, 'linear'), origin, parent)


def r_split_pop(s, dur=1.2):
    """Two marks side by side (‼️ ⁉️): each comes out at the viewer in turn."""
    s.loop = dur
    for k, left in enumerate((True, False)):
        st = [_full(x) for x in POP(1.16, 14, 12 + 45 * k)]
        solid3d(s, f'm{k}', AND(SIDE(s, left), NOT(GROUND)), st, dur, 'b')


def r_sparkles3d(s):
    """✨ the stars twinkle one after the other: each spins round like a coin and flashes out at the viewer (each in
    its own window of the loop, all at rest at its start)."""
    s.loop = 2.4
    insts = s.instances(C('sparkle'))
    for k, n in enumerate(insts):
        w0 = 30 * k
        st = [(0, 0)] + [(w0 + 40 * v, v) for v in (0, .125, .25, .375, .5, .625, .75, .875, 1)] + [(100, 1)]
        s.kf(f'sp{k}', ''.join(f'{num(round(p, 2))}%{{transform:scale({num(round(math.cos(math.pi * 2 * v) * (1 + .18 * math.sin(math.pi * v)), 3))},'
                               f'{num(round(1 + .18 * math.sin(math.pi * v), 3))})}}' for p, v in st))
        s.group(f'sp{k}', inst('sparkle', n), A(f'sp{k}', 2.4, 'linear'), 'c')


def r_popper3d(s):
    """🎉 the popper kicks back towards the viewer (tipping up, nearer) as it fires, the confetti bursts out, the
    streamers unroll"""
    popper(s)
    s.kf('recoil', kf3d([_st(0), _st(6, pitch=16, roll=-6, push=1.1, dx=-2, dy=2), _st(25), _st(100)]))


def r_bulbless(s):
    pass


def r_fire3d(s):  # 🔥 the flames flicker, each at its own pace, while the fire turns a little in depth (the far side shading)
    wrap3d(s, fire, TURN(16, 0, roll=1.5), 2.4, 'b')


def r_sun3d(s):  # ☀️ shining: the rays reach out towards the viewer and back in turn, the glow swells, the ball comes a little nearer
    s.loop = 2.4
    feature(s, 'glow', 'glow', A('glowp', 2.4), 'c', None)
    s.kf('rayout', '0%,100%{transform:scale(1);opacity:1}50%{transform:scale(1.12);opacity:.85}')
    s.group('rays', C('rays'), A('rayout', 2.4), (64, 64))
    solid3d(s, 'ball', C('sun'), [_st(0), _st(50, push=1.05, pitch=6), _st(100)], 2.4, 'c')


def r_glowing_star3d(s):  # 🌟 the star turns a little each way in depth, its far side shading, the glow and the halo pulse, the sparkles twinkle
    s.loop = 2.4
    feature(s, 'glow', 'glow', A('glowp', 1.2), 'c', None)
    s.kf('rayout', '0%,100%{transform:scale(1);opacity:1}50%{transform:scale(1.1);opacity:.8}')
    feature(s, 'rays', 'rays', A('rayout', 1.2), (64, 66), None)
    solid3d(s, 'star', C('star'), TURN(30, 6, push=1.04), 2.4, 'c')
    s.each('sp', C('sparkle'), A('twinkle', 1.2), 'c', stagger=.3)


def r_cake3d(s):  # 🎂 the cake turns on its stand (in depth, its far side shading), the candle flames flicker
    wrap3d(s, cake, TURN(20, 4), 2.4, 'b')


def r_rainbow3d(s):  # 🌈 the arch tips towards the viewer and back, the colours shimmer one after the other, the clouds puff out at different depths
    s.loop = 2.4
    ob(s, NOD(10), 2.4, origin='b', sel=NOT(OR(C('cloud'), GROUND)))
    s.each('bn', C('band'), A('shimmerband', 2.4), (64, 98), 'bd', stagger=.2)
    for k, n in enumerate(s.instances(C('cloud'))):
        solid3d(s, f'cl{k}', inst('cloud', n), [_st(0), _st(30 + 40 * (k % 2), push=1.08, yaw=12), _st(100)], 2.4, 'c', shade=0)


def r_confetti3d(s):  # 🎊 the ball's two halves swing open in depth like the shells of a hinge (each turning away, its far side shading) and close again; the streamers sway, the confetti flutters
    s.loop = 2.4
    for k, (sel, b) in enumerate(lr(s, 'half')):
        sg = 1 if k else -1
        solid3d(s, f'hf{k}', sel, [_st(0), _st(30, yaw=-34 * sg, roll=-14 * sg), _st(70, yaw=-34 * sg, roll=-14 * sg), _st(100)], 2.4, (64, 26))
    for k, n in enumerate(s.instances(C('streamer'))):
        sel = inst('streamer', n)
        b = s.box(sel)
        w0 = 15 * k
        s.group(f'st{k}', sel, A(axis_kf(s, f'stk{k}', 90, [(0, 1), (w0, 1), (w0 + 25, .7), (w0 + 50, 1), (100, 1)], scale_x=False), 1.2), ((b[0] + b[2]) / 2, b[1]))
    s.each('cf', C('confetti'), A(coin_kf(s, 'cfc', 8), 1.2, 'linear'), 'c')


def r_sunflower3d(s):  # 🌻 the head turns to follow the sun (in depth, tipping up, its far side shading), the leaves turn round their midribs
    s.loop = 2.4
    hb = s.box(C('flowerhead'))
    solid3d(s, 'head', C('flowerhead'), [_st(0), _st(30, yaw=26, pitch=10), _st(60, yaw=-18, pitch=8), _st(100)], 2.4,
            ((hb[0] + hb[2]) / 2, hb[3] + 4))
    flutter3d(s, 'leaf', 2.4, .5)


def r_dog_face3d(s):  # 🐶 a happy, curious dog: the head tips and turns to one side (in 3D, the far side shading), panting, a blink
    an_face(s, [(0, 0, 0), (30, 22, 6), (60, 22, 6), (80, -8, 2), (100, 0, 0)], 2.4)
    s.group('tongue', C('tongue'), A('pant', .3), 't', 'hd')


def r_beacon(s):  # 🚨 the beacon turns: its beams sweep round (each narrowing to nothing as it turns away, then widening back), the glow pulses
    s.loop = 1.2
    s.group('gl', C('glow'), A('glowp', .6), 'c')
    for k, (sel, b) in enumerate(lr(s, 'beam')):
        s.kf(f'bm{k}', ''.join(f'{num(p)}%{{transform:scaleX({num(round(abs(math.cos(math.pi * p / 100)), 3))})}}' for p in range(0, 101, 10)))
        s.group(f'bm{k}', sel, A(f'bm{k}', 1.2, 'linear'), 'r' if k == 0 else 'l')
    solid3d(s, 'dome', NOT(OR(C('glow', 'beam'), GROUND)), [_st(0), _st(50, yaw=0, push=1.03), _st(100)], 1.2, 'b', shade=0)


def r_clink3d(s):  # 🥂 cheers! the glasses swing in towards each other, tipping in depth (the far side shading), and clink; the sparkle flashes
    s.loop = 1.2
    for k, (sel, b) in enumerate(lr(s, 'glass')):
        sg = 1 if k == 0 else -1
        solid3d(s, f'g{k}', sel, [_st(0), _st(30, roll=8 * sg, yaw=-18 * sg, push=1.04), _st(40, roll=10 * sg, yaw=-20 * sg, push=1.05), _st(60, roll=6 * sg), _st(100)],
                1.2, at_of(s, sel, 'b'), shade=.12)
    s.group('clink', NOT(C('glass')), A('clinkflash', 1.2, 'ease-out'), (64, 20))


def r_mugs3d(s):  # 🍻 cheers! the two mugs swing in towards each other, tipping in depth, and clink
    s.loop = 1.2
    for k, left in enumerate((True, False)):
        sg = 1 if left else -1
        solid3d(s, f'm{k}', AND(SIDE(s, left), NOT(GROUND)), [_st(0), _st(30, roll=8 * sg, yaw=-18 * sg, push=1.04, dy=-2), _st(40, roll=10 * sg, yaw=-20 * sg, push=1.05, dy=-2), _st(65), _st(100)], 1.2, 'b', shade=.12)


def r_paws(s):  # 🐾 walking: the paws press down in turn, each lifting towards the viewer and pressing into the ground
    s.loop = 1.2
    for k, sel in enumerate((IDS((0, 5)), IDS((6, 11)))):
        solid3d(s, f'p{k}', sel, [_st(0), _st(10 + 50 * k, pitch=18, push=1.12, dy=-2), _st(30 + 50 * k, pitch=-6, push=.96), _st(min(100, 45 + 50 * k)), _st(100)], 1.2, 'c')


def r_dove3d(s):  # 🕊️ flying with the olive branch: the wings beat (folding towards the viewer and opening again), the body bobs and banks in depth
    s.loop = 1.2
    ob(s, [_st(0), _st(25, dy=-2.5, roll=-3, yaw=10), _st(50), _st(75, dy=1, roll=2, yaw=-6), _st(100)], 1.2)
    b = s.box(IDS((0, 1)))
    s.kf('beat', '0%,100%{transform:scale(1,1)}50%{transform:scale(1.04,.35)}')
    s.group('wing', IDS((0, 1)), A('beat', .6), ((b[0] + b[2]) / 2, b[3]), 'bd')


def r_fish3d(s):  # 🐟 swimming: the fish turns from side to side as it swims (in depth, its far side shading), bobbing
    ob(s, [_st(0), _st(25, yaw=26, roll=2, dy=-1.5), _st(50), _st(75, yaw=-26, roll=-2, dy=1), _st(100)], 1.2)


def r_ball3d(s):  # ⚽ 🏀 bouncing: the ball bounces up towards the viewer (nearer at the top), squashes on landing, its pattern turning round
    s.loop = 1.2
    ob(s, [_st(0), (8, 0, 28, 0, 1.03, 0, 1), (16, 0, 0, 0, 1, 0, 0), _st(45, yaw=40, pitch=14, push=1.1, dy=-7), _st(80, yaw=0), (94, 0, 20, 0, 1.02, 0, .8), _st(100)], 1.2, origin='b', timing='ease-in-out')


def r_champagne3d(s):  # 🍾 pop! the bottle shakes (turning quickly each way in depth), the cork flies off at the viewer, the foam bursts out
    champagne(s)
    s.kf('shakebottle', kf3d([_st(0), _st(5, yaw=14), _st(10, yaw=-14), _st(15, yaw=12), _st(20, yaw=-10), _st(25, yaw=6), _st(30), _st(100)]))


R = lambda codes, fn: [RICH.__setitem__(c, fn) for c in codes.split()]       # noqa: E731

# ---- batch 1 of the top 500 (ranks 1-100 of the ones not reviewed yet)
R('2665', r_heart)
R('1f525', r_fire3d)
R('1f339 1f33a 1f33c 1f337 1f338', lambda s: fl_flower(s))
R('1f389', r_popper3d)
R('203c 2049', lambda s: ob(s, [_st(0), _st(12, pitch=12, push=1.12, dy=-1.5), _st(28, push=.97), _st(40), _st(55, yaw=16, pitch=12, push=1.12, dy=-1.5), _st(72, push=.97), _st(85), _st(100)], 1.2, origin='b'))
R('2728', r_sparkles3d)
R('1f3b6 1f3b5', lambda s: ob(s, [_st(0), _st(25, yaw=22, pitch=10, push=1.06, dy=-2.5), _st(50), _st(75, yaw=-22, pitch=10, push=1.06, dy=-2.5), _st(100)], 1.2, origin='b'))
R('2757 2753', lambda s: ob(s, POP(1.14, 12, 15) if s.name == '2757' else TURN(26, 4, roll=4), 1.2 if s.name == '2757' else 2.4, origin='b'))
R('2600', r_sun3d)
R('1f31f', r_glowing_star3d)
R('1f340 2618 1f33f', lambda s: fl_flower(s, TURN(16, 6, roll=1.5)))
R('2b50', lambda s: (ob(s, TURN(32, 6, push=1.04), 2.4, sel=NOT(OR(C('glow'), GROUND))), feature(s, 'glow', 'glow', A('glowp', 1.2), 'c', None)))
R('2705 25b6', lambda s: ob(s, PRESS(.93, -14, 15), 1.2, origin='c'))
R('2714', lambda s: ob(s, POP(1.12, 14, 15), 1.2, origin='b'))
R('1f308', r_rainbow3d)
R('1f490', lambda s: fl_flower(s, TURN(16, 4, roll=1.5)))
R('1f38a', r_confetti3d)
R('1f382', r_cake3d)
R('1f33b', r_sunflower3d)
R('1f451 1f370', lambda s: ob(s, TURN(28, 6), 2.4, origin='b'))
R('1f534 1f535 26ab', lambda s: ob(s, TURN(34, 8), 2.4))
R('26bd 1f3c0', r_ball3d)
def r_coffee3d(s):  # ☕ the steam rises in wisps, one after the other, while the cup turns a little in depth
    s.loop = 1.6
    for k, n in enumerate(s.instances(C('steam'))):
        s.group(f'st{k}', inst('steam', n), A('steam', 1.6, 'ease-out', -1.6 * (.55 + .12 * k)), 'b')
    ob(s, TURN(14, 4), 1.6, origin='b', sel=NOT(OR(C('steam'), GROUND)))


R('2615', r_coffee3d)
R('1f3c6', lambda s: (ob(s, TURN(32, 6, push=1.03), 2.4, origin='b'), s.each('tw', C('star'), A('twinkle', 1.2), 'c', 'bd', stagger=.6)))
R('1f381', lambda s: ob(s, HOP(5, 1.08, 18), 1.2, origin='b'))
R('26a1', lambda s: (ob(s, POP(1.18, 14, 12, 10), 1.2), s.kf('zapfl', '0%,30%,100%{opacity:1}14%{opacity:.55}20%{opacity:1}24%{opacity:.7}'),
                     s.group('fl', NOT(GROUND), A('zapfl', 1.2), 'c', 'bd')))
R('1f31e', lambda s: (s.__setattr__('loop', 2.4), turn3d(s, T_look(18, 6), 2.4, sel=NOT(C('rays', 'sun', 'glow'))),
                      s.kf('rayout', '0%,100%{transform:scale(1)}50%{transform:scale(1.08)}'), s.group('rays', C('rays'), A('rayout', 1.2), (64, 64))))
R('1f388', lambda s: (ob(s, [_st(0), _st(25, yaw=26, roll=-3, dy=-2), _st(50, dy=-3), _st(75, yaw=-26, roll=3, dy=-2), _st(100)], 2.4, origin='b')))
R('274c', lambda s: ob(s, SHAKE(34, 0, 60), 1.2))
R('1f343', lambda s: (ob(s, [_st(0), _st(30, yaw=30, roll=-5, dx=2, dy=-2), _st(65, yaw=-20, roll=4, dx=-1, dy=1), _st(100)], 2.4), flutter3d(s, 'leaf', 1.2, .6, parent='bd')))
R('1f37b', r_mugs3d)
R('1f436', r_dog_face3d)
R('1f4b0', lambda s: ob(s, HOP(5, 1.07, 20), 1.2, origin='b'))
R('1f353 1f352', lambda s: ob(s, [_st(0), _st(25, yaw=30, roll=-4), _st(50), _st(75, yaw=-30, roll=4), _st(100)], 2.4, origin='t'))
R('1f6a8', r_beacon)
R('2708', lambda s: ob(s, [_st(0), _st(25, yaw=20, roll=-8, dy=-2.5), _st(50, dy=-1), _st(75, yaw=-16, roll=6, dy=1), _st(100)], 2.4))
R('1f380', lambda s: ob(s, TURN(26, 8), 2.4))
R('1f37a', lambda s: ob(s, [_st(0), _st(30, pitch=14, roll=-8, push=1.08, dy=-3), _st(60, pitch=14, roll=-8, push=1.08, dy=-3), _st(85), _st(100)], 2.4, origin='b'))
R('1f331', lambda s: fl_flower(s, TURN(12, 4, roll=1)))
R('27a1 2b07 2935', lambda s: ob(s, {'27a1': [_st(0), _st(30, yaw=28, push=1.04, dx=4), _st(50), _st(100)],
                                        '2b07': [_st(0), _st(30, pitch=22, push=1.04, dy=4), _st(50), _st(100)],
                                        '2935': [_st(0), _st(30, yaw=22, pitch=18, push=1.04, dx=2, dy=3), _st(50), _st(100)]}[s.name], 1.2,
                                 sel=NOT(OR(C('button'), GROUND)) if s.has('button') else None))
R('1f48e', lambda s: (ob(s, TURN(34, 6), 2.4, origin='b'), gleam(s, 2.4, .5, name='glint', parent='bd')))
R('1f4b8', lambda s: ob(s, [_st(0), _st(30, yaw=24, roll=-6, push=.94, dx=3, dy=-4), _st(60, yaw=-14, roll=4, push=.96, dx=-1, dy=-2), _st(100)], 2.4))
R('1f31a', lambda s: (s.__setattr__('loop', 2.4), turn3d(s, T_side(-20, 4), 2.4)))
R('26a0', lambda s: ob(s, [_st(0), _st(10, pitch=10, push=1.1), _st(20), _st(30, pitch=10, push=1.1), _st(40), _st(100)], 1.2, origin='b'))
R('1f4cc 1f4cd', lambda s: ob(s, [_st(0), _st(20, pitch=14, push=1.08, dy=-5), _st(40, pitch=-10, push=.94, dy=1), _st(55), _st(100)], 1.2, origin='b'))
R('1f43e', r_paws)
R('1f680', lambda s: ob(s, [_st(0), _st(25, yaw=18, push=1.06, dx=1.5, dy=-1.5), _st(50, push=1.02), _st(75, yaw=-14, push=1.06, dx=1.5, dy=-1.5), _st(100)], .8))
R('1f30a', lambda s: ob(s, [_st(0), _st(40, pitch=16, push=1.06, dy=-1), _st(70, pitch=-4), _st(100)], 2.4, origin='b'))
R('1f437', lambda s: an_face(s, T_look(22, 4), 2.4))
R('260e 1f4f1 1f4f2', lambda s: ob(s, SHAKE(18, 3, 40) if s.name != '1f4f2' else POP(1.1, 10, 15), 1.2, origin='b'))
R('1f4a7', lambda s: ob(s, [_st(0), _st(25, yaw=22, dy=-1.5), _st(45, pitch=-14, push=1.03, dy=1), _st(60), _st(75, yaw=-22), _st(100)], 2.4, origin='b'))
R('1f3a4', lambda s: ob(s, [_st(0), _st(30, yaw=20, pitch=12, roll=-6, push=1.06), _st(60, yaw=-12, pitch=6, roll=4), _st(100)], 2.4, origin='b'))
R('1f351 1f34e 1f34a', lambda s: (ob(s, TURN(30, 6), 2.4, origin='b'), flutter3d(s, 'leaf', 2.4, .5, parent='bd') if s.has('leaf') else None))
R('2744 1f341', lambda s: ob(s, [_st(0), _st(25, yaw=55, roll=6, dy=1), _st(50, roll=8, dy=2), _st(75, yaw=-55, roll=4, dy=1), _st(100)], 4.8))
R('1f334', lambda s: ob(s, TURN(14, 0, roll=2), 2.4, origin='b'))
R('1f4a3', lambda s: ob(s, [_st(0), _st(20, yaw=8), _st(30, yaw=-8), _st(40, yaw=8), _st(55, push=1.1, pitch=8), _st(70), _st(100)], 1.2, origin='b'))
R('1f438', lambda s: ob(s, HOP(6, 1.12), 1.2, origin='b'))
R('1f940', lambda s: fl_flower(s, [_st(0), _st(45, pitch=-12, roll=4, yaw=10), _st(75, pitch=-12, roll=4, yaw=10), _st(100)], 4.8))
R('1f4f8', lambda s: ob(s, POP(1.1, 10, 15), 1.2))
R('1f3bc', lambda s: ob(s, [_st(0), _st(30, yaw=18, pitch=10), _st(70, yaw=-14, pitch=-6), _st(100)], 2.4))
R('1f48d', lambda s: (ob(s, TURN(40, 6), 2.4, origin='b'), s.each('tw', C('sparkle'), A('twinkle', 1.2), 'c', stagger=.5)))
R('1f4e3', lambda s: ob(s, [_st(0), _st(10, pitch=6, push=1.08), _st(20), _st(30, pitch=6, push=1.08), _st(40), _st(100)], 1.2))
R('1f942', r_clink3d)
R('2614', lambda s: (ob(s, TURN(20, 4), 2.4, origin='b', sel=NOT(OR(C('drop'), GROUND))), s.each('r', C('drop'), A('rain', .6, 'ease-in'), 'c', stagger=.15)))
R('1f319', lambda s: ob(s, TURN(30, 4), 4.8))
R('1f37e', r_champagne3d)
R('1f3a7', lambda s: ob(s, [_st(0), _st(12, push=1.06, pitch=6), _st(25), _st(50, yaw=24), _st(62, push=1.06, pitch=6, yaw=24), _st(75), _st(100)], 1.2))
R('2b55', lambda s: ob(s, TURN(48, 6), 2.4))
R('1f3af', lambda s: ob(s, [_st(0), _st(8, pitch=-16, push=.95), _st(18, pitch=8), _st(28, pitch=-4), _st(38), _st(100)], 1.2, origin='b'))
R('1f377', lambda s: ob(s, TURN(20, 6, roll=4), 2.4, origin='b'))
R('1f41f', r_fish3d)
R('1f54a', r_dove3d)




# ---------------------------------------------------------------- the owner's second look at the smileys

def inner(s, name, sel, anim, origin='c'):
    """A movement of its own for a part of a turning face, applied inside the turn (so a spin turns the part where the
    turn has carried it, instead of swinging the turn's offset round): the pending turns are made now, and the part
    gets a group inside each innermost group it is in."""
    apply_turns(s)
    paths = s.assign()
    seen = {}
    for lf, p in zip(s.leaves, paths):
        if sel(lf):
            seen.setdefault(p[-1].name if p else None, []).append(lf.i)
    for k, (par, ids) in enumerate(seen.items()):
        ids = frozenset(ids)
        s.group(f'{name}{k}', lambda lf, ids=ids: lf.i in ids, anim, origin, par)


def flow_render(s, name, sel, dur=.6, period=9.0, op=.5, fade=2.4):
    """A render for the group `name`: its elements with light running down them (bright bands travelling down,
    clipped to their own silhouette): water flowing."""
    gid = f'fw_{s.name.replace("-", "_")}_{name}'
    fid = _mask_filter(s)
    b = s.box(sel)
    s.extra_defs += (f'<linearGradient id="{gid}g" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="{num(period)}" '
                     f'spreadMethod="repeat"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".3" '
                     f'stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity="{num(op)}"/>'
                     f'<stop offset=".7" stop-color="#fff" stop-opacity="0"/>'
                     f'<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>')
    s.kf(f'{gid}k', f'from{{transform:translateY(0)}}to{{transform:translateY({num(period)}px)}}')
    # faded in and out over the loop: the first frame is the still
    s.kf(f'{gid}o', '0%,100%{opacity:0}12%,88%{opacity:1}')
    s.extra_css += f'.{gid}r{{animation:{gid}k {num(dur)}s linear infinite}}.{gid}f{{animation:{gid}o {num(fade)}s linear infinite}}'
    rect = (f'<rect class="{gid}r" x="{num(b[0] - 1)}" y="{num(b[1] - period)}" width="{num(b[2] - b[0] + 2)}" '
            f'height="{num(b[3] - b[1] + period + 1)}" fill="url(#{gid}g)"/>')

    def render(inner_):
        return (f'<g class="{name}"><g id="{gid}">{inner_}</g><mask id="{gid}m" maskUnits="userSpaceOnUse" x="-64" y="-64" '
                f'width="256" height="256"><use href="#{gid}" filter="url(#{fid})"/></mask><g mask="url(#{gid}m)"><g class="{gid}f">{rect}</g></g></g>')
    return render


@redo('1f927')
def r_sneezing2(s):  # 🤧 a-a-a... the head tips back; choo! it snaps forward and the spray bursts OUT of the tissue, away
    # from the face (each drop from the tissue's edge out through where it is drawn, coming nearer), then fades
    s.loop = 2.4
    par = face_head(s, 'achoo', 2.4, keep=('tear', 'sweat'))
    turn3d(s, [(0, 0, 0), (45, 0, 12), (55, 0, -12), (70, 0, -4), (100, 0, 0)], 2.4, sel=NOT(C('face', 'tear', 'sweat', 'hand')),
           follow=('tear', 'sweat'))
    tissue = s.box(AND(NOT(C('face', 'eye', 'eyec', 'brow', 'tear', 'sweat', 'hand')), lambda lf: lf.box and lf.box[2] - lf.box[0] < 80))
    drops = s.box(C('tear', 'sweat'))
    left = (drops[0] + drops[2]) / 2 < (tissue[0] + tissue[2]) / 2
    src = (tissue[0] + 4 if left else tissue[2] - 4, (tissue[1] + tissue[3]) / 2)
    for k, (sel, b) in enumerate(lr(s, 'tear') + lr(s, 'sweat')):
        cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
        vx, vy = cx - src[0], cy - src[1]
        s.kf(f'spr{k}', f'0%,38%{{transform:translate(0,0) scale(1);opacity:1}}46%{{transform:translate(0,0) scale(.8);opacity:0}}'
                        f'53%{{transform:translate({num(round(-vx * .85, 1))}px,{num(round(-vy * .85, 1))}px) scale(.3);opacity:0}}'
                        f'56%{{opacity:1}}68%{{transform:translate(0,0) scale(1);opacity:1}}'
                        f'84%{{transform:translate({num(round(vx * .18, 1))}px,{num(round(vy * .18, 1))}px) scale(1.15);opacity:0}}'
                        f'90%{{transform:translate(0,0) scale(.6);opacity:0}}100%{{transform:translate(0,0) scale(1);opacity:1}}')
        s.group(f'dr{k}', sel, A(f'spr{k}', 2.4, 'ease-out'), 'c')


@redo('1f635')
def r_dizzy_face2(s):  # 😵 knocked out: the head rolls round, dazed (in 3D), the X eyes spin in their places, the mouth gasps
    s.loop = 2.4
    par = face_head(s, 'woozy0', 2.4, 'c')
    turn3d(s, T_circle(14, 10), 2.4, 'linear')
    feature(s, 'mouth', 'mouth', A('gasp', 1.2), 'c', par)
    for k, (sel, _) in enumerate(lr(s, 'eye')):
        inner(s, f'x{k}', sel, A('xspin', 1.2, 'linear'), 'c')


@redo('1f635-200d-1f4ab')
def r_spiral_eyes2(s):  # 😵‍💫 so dizzy: the head rolls round (in 3D), the spirals spin in the eyes, in their places
    s.loop = 2.4
    par = face_head(s, 'woozy0', 2.4, 'c')
    turn3d(s, T_circle(14, 10), 2.4, 'linear')
    feature(s, 'mouth', 'mouth', A('wobblem', 1.2), 'c', par)
    for k, (sel, _) in enumerate(lr(s, 'spiral')):
        inner(s, f'sp{k}', sel, A('xspin', 1.2, 'linear'), 'c')


@redo('1f62d')
def r_sobbing2(s):  # 😭 wailing: the head lifts with each sob (chin up) and rocks in 3D, the tears pour down the streams
    # (light running down them, without end), the mouth wails
    s.loop = 2.4
    par = face_head(s, 'sobbob', .6, 'c')
    turn3d(s, [(0, 0, 0), (25, -6, 10), (50, 0, 4), (75, 6, 10), (100, 0, 0)], 1.2, sel=NOT(C('face', 'stream')))
    for k, (sel, b) in enumerate(lr(s, 'stream')):
        g = s.group(f'st{k}', sel, A('stream', .6), 't', par)
        g.render = flow_render(s, f'st{k}', sel, .6, 22, .32, 2.4)
    s.group('mouth', C('mouth'), A('sob', .6), 't', par)
    s.group('eyes', C('eyec'), A('squint', .6), 'c', par)


@redo('1f4a9')
def r_poo2(s):  # 💩 cheeky: a squishy bounce, the whole swirl turning a little each way in depth (its far side shading),
    # the face on it looking round with it, a blink, a grin
    s.loop = 2.4
    ob(s, [_st(0), (12, 0, 22, 0, 1.03, 0, 1), _st(25, yaw=18, dy=-3), (40, 0, 18, 0, 1.02, 0, .8), _st(50), (62, 0, 22, 0, 1.03, 0, 1),
           _st(75, yaw=-18, dy=-3), (90, 0, 18, 0, 1.02, 0, .8), _st(100)], 2.4, origin='b')
    fb = s.box(C('eye', 'mouth'))
    turn3d(s, [(0, 0, 0), (25, 16, 0), (50, 0, 0), (75, -16, 0), (100, 0, 0)], 2.4, sel=C('eye', 'mouth', 'teeth', 'tongue'),
           sphere=((fb[0] + fb[2]) / 2, (fb[1] + fb[3]) / 2, (fb[2] - fb[0]) * .62), follow=False, disc=False)




def r_swimmer(s):
    """🏊 swimming the crawl: the arm pulls under the water and comes out again behind the head, arcs over it in depth
    (shorter as it rises, nearer and larger at the top) and reaches forward into the water; the head turns to the side
    to breathe as the arm comes out; the water splashes up where the hand goes in and where the feet kick, the foam
    ripples; the swimmer rides the water."""
    s.loop = 2.4
    s.kf('swbob', '0%,100%{transform:translateY(0)}50%{transform:translateY(1.2px)}')
    s.group('sw', IDS((0, 33)), A('swbob', 1.2), 'c')
    # the recovery seen from the front: the arm rises out of the water edge-on (thin, coming at the viewer), then opens
    # out over the head, larger at the top
    s.kf('stroke', '0%{transform:rotate(0) scale(1,1)}22%{transform:rotate(12deg) scale(1,.8)}40%{transform:rotate(20deg) scale(.6,.2)}'
                   '50%{transform:rotate(0deg) scale(.16,.08)}60%{transform:rotate(-8deg) scale(.16,.9)}72%{transform:rotate(-4deg) scale(.5,1.12)}'
                   '86%{transform:rotate(0) scale(.95,1.1)}100%{transform:rotate(0) scale(1,1)}')
    s.group('arm', IDS((27, 33)), A('stroke', 2.4, 'ease-in-out'), (40, 73), 'sw')
    stops = [(0, 0, 0), (40, 0, 0), (60, -26, 6), (80, -26, 6), (100, 0, 0)]
    turn3d(s, stops, 2.4, sel=IDS((4, 17), (20, 26)), sphere=(58, 66, 16), follow=False, disc=False)
    apply_turns(s)
    hair_warp(s, 'swc', [s.leaves[18], s.leaves[19]], 58, 16, stops, 2.4)
    for k, (i, t0) in enumerate(((39, 14), (36, 58), (37, 62), (38, 66))):
        lf = s.leaves[i]
        bx, by = (lf.box[0] + lf.box[2]) / 2, (lf.box[1] + lf.box[3]) / 2
        sx, sy = (100 - bx, 77 - by) if i == 39 else (22 - bx, 76 - by)
        s.kf(f'spl{k}', f'0%,{t0 - 8}%{{transform:translate(0,0) scale(1);opacity:1}}{t0 - 4}%{{transform:translate(0,0) scale(.6);opacity:0}}'
                         f'{t0}%{{transform:translate({num(sx)}px,{num(sy)}px) scale(.3);opacity:0}}{t0 + 2}%{{opacity:1}}'
                         f'{t0 + 12}%{{transform:translate(0,0) scale(1);opacity:1}}{t0 + 22}%{{transform:translate({num(-sx * .3)}px,6px) scale(.8);opacity:0}}'
                         f'{t0 + 26}%{{transform:translate(0,0) scale(.6);opacity:0}}{min(99, t0 + 32)}%,100%{{transform:translate(0,0) scale(1);opacity:1}}')
        s.group(f'spl{k}', IDS(i), A(f'spl{k}', 2.4, 'ease-out'), 'c')
    s.kf('ripple', '0%,10%,100%{transform:scale(1,1);opacity:1}30%{transform:scale(1.18,1.3);opacity:.45}60%{transform:scale(1,1);opacity:1}'
                   '72%{transform:scale(1.1,1.2);opacity:.6}')
    s.group('foam', IDS(35), A('ripple', 2.4), (61, 82))


for _c in ('1f3ca', '1f3ca-1f3fb', '1f3ca-1f3fc', '1f3ca-1f3fd', '1f3ca-1f3fe', '1f3ca-1f3ff'):
    RICH[_c] = r_swimmer




def r_broken_heart3d(s):
    """💔 the heart cracks: the two halves part along the break, each turning away about its own upright axis (the
    edges at the crack going back, shaded), then come together again."""
    s.loop = 2.4
    for k, (sel, b) in enumerate(lr(s, 'half')):
        sg = -1 if k == 0 else 1
        st = _st(32, yaw=30 * sg, roll=7 * sg, dx=5 * sg, dy=1)
        solid3d(s, f'hf{k}', sel, [_st(0), _st(8), st, _st(62, yaw=30 * sg, roll=7 * sg, dx=5 * sg, dy=1), _st(86), _st(100)], 2.4,
                (b[0], (b[1] + b[3]) / 2) if k == 0 else (b[2], (b[1] + b[3]) / 2), shade=.4)


RICH['1f494'] = r_broken_heart3d
# 💪 the arm flexes twice: it swings up towards the viewer from the shoulder, the biceps coming nearer (larger, shaded)
# (it fills the tile: it draws back first, then comes forward to its full size, so the push reads)
RICH['1f4aa'] = lambda s: ob(s, [_st(0), _st(15, roll=7, yaw=10, push=.86, dy=3), _st(30, roll=-5, yaw=-14), _st(44), _st(59, roll=7, yaw=10, push=.86, dy=3),
                                 _st(74, roll=-5, yaw=-14), _st(88), _st(100)], 1.2, origin=(16, 112))
# 👍 the thumbs-up pumps forward at the viewer twice (drawn back, then thrust out tipping towards them)
RICH['1f44d'] = lambda s: ob(s, [_st(0), _st(14, pitch=-14, push=.86, dy=3), _st(28, pitch=14), _st(42), _st(56, pitch=-14, push=.86, dy=3),
                                 _st(70, pitch=14), _st(84), _st(100)], 1.2, origin='b')
# 🙏 thank you: the joined hands bow towards the viewer (tipping forward, the top coming nearer and shaded) and rise
# again; the sparkles twinkle


def r_folded_hands3d(s):
    s.loop = 2.4
    ob(s, [_st(0), _st(35, pitch=28, push=1.08, dy=3), _st(62, pitch=28, push=1.08, dy=3), _st(92), _st(100)], 2.4, origin='b',
       sel=NOT(OR(C('rays'), GROUND)), shade=.36)
    for k, n in enumerate(s.instances(C('rays'))):
        w = 22 * k
        s.kf(f'rays{k}', f'0%,{w}%,{w + 24}%,100%{{transform:scale(1);opacity:1}}{w + 12}%{{transform:scale(.8);opacity:.35}}')
        s.group(f'r{k}', inst('rays', n), A(f'rays{k}', 2.4), 'c')


RICH['1f64f'] = r_folded_hands3d




# ---------------------------------------------------------------- the review: Animals (the kept sections)

def _tail(s):
    return 'tail' if s.has('tail') else None


def AB(stops, dur=2.4, origin='b', **kw):
    """A whole animal moving in depth (an_body), its tail wagging if it has one."""
    return lambda s: an_body(s, stops, dur, origin=origin, tail=_tail(s), **kw)


def AF(stops, dur=2.4, **kw):
    """An animal's face turning in 3D (an_face)."""
    return lambda s: an_face(s, stops, dur, **kw)


STEP = lambda y=16, bob=1.5: [_st(0), _st(25, yaw=y, dy=-bob, push=1.03), _st(50), _st(75, yaw=-y * .7, dy=-bob), _st(100)]      # noqa: E731
LOOKV = lambda y=24, p=4: look_at_viewer(y, p, (25, 65), 1.04)                                                                  # noqa: E731
PECK = lambda: [_st(0), _st(18, pitch=16, roll=6, push=1.03, dy=2), _st(30), _st(48, pitch=16, roll=6, push=1.03, dy=2), _st(60), _st(80, yaw=18), _st(100)]  # noqa: E731
CALL = lambda: [_st(0), _st(30, pitch=-14, roll=-5, push=1.06, dy=-2), _st(65, pitch=-14, roll=-5, push=1.06, dy=-2), _st(85), _st(100)]  # noqa: E731
SWIM = lambda y=24, bob=1.5: [_st(0), _st(25, yaw=y, roll=2, dy=-bob), _st(50), _st(75, yaw=-y, roll=-2, dy=bob * .7), _st(100)]    # noqa: E731
HANG = lambda: [_st(0), _st(25, yaw=16, roll=-5), _st(50), _st(75, yaw=-16, roll=5), _st(100)]                                     # noqa: E731
HOP3 = lambda h=6: [_st(0), (10, 0, 22, 0, 1.03, 0, 1), _st(35, pitch=-8, push=1.08, dy=-h), (60, 0, 18, 0, 1.02, 0, .8), _st(72), _st(100)]  # noqa: E731
TT = lambda y=30, p=6: [_st(0), _st(25, yaw=y, pitch=p), _st(50), _st(75, yaw=-y, pitch=p), _st(100)]                                # noqa: E731

for _c in ('1f415 1f9ae 1f415-200d-1f9ba 1f429').split():
    RICH[_c] = AB(turnaround(24, 0, 1.5), taild=.4)
for _c in '1f408 1f408-200d-2b1b 1f40e 1f993 1f98c 1f402 1f403 1f404 1f416 1f40f 1f411 1f410 1f42a 1f42b 1f999 1f992 1f98f 1f99b 1f9ac 1f9a3 1f9ab 1f9a8 1f9a6'.split():
    RICH[_c] = AB(LOOKV(22, 3))
for _c in '1f405 1f406 1f417 1f9a1 1f401 1f400 1f43f 1f994 1f40a 1f98e 1f41c 1fab2 1fab3 1f41b 1f980 1f99e'.split():
    RICH[_c] = AB(STEP(16, 1.2), 1.2)
for _c in '1f998 1f407 1f997 1f425 1f424'.split():
    RICH[_c] = AB(HOP3(6), 1.2)
for _c in '1f414 1f983 1f986 1fabf 1f9a4 1f9a2 1f9a9 1f426 1f426-200d-2b1b'.split():
    RICH[_c] = AB(PECK(), 2.4)
for _c in '1f413 1f418 1f99a 1f99c 1f985 1f996 1f995 1f409'.split():
    RICH[_c] = AB(CALL(), 2.4)
# hanging from a branch: the animal swings and turns below it, the branch (and its twig) stays
BRANCH = lambda lf: lf.box and lf.box[1] < 34 and ((lf.box[2] - lf.box[0] > 70 and lf.box[3] - lf.box[1] < 20) or lf.box[3] < 23)   # noqa: E731
for _c in '1f9a7 1f9a5'.split():
    RICH[_c] = lambda s: an_body(s, HANG(), 2.4, origin=at_of(s, AND(NOT(GROUND), NOT(BRANCH)), 't'), sel=AND(NOT(GROUND), NOT(BRANCH)))
RICH['1f577'] = AB(HANG(), 2.4, origin='t')
for _c in '1f433 1f40b 1f42c 1facd 1f420 1f988 1f990 1f991 1f9ad'.split():
    RICH[_c] = AB(SWIM(22, 1.5), 2.4, origin='c')
for _c in '1f422 1f40c 1fab1 1f40d'.split():
    RICH[_c] = AB(SWIM(18, 1) if _c in ('1fab1', '1f40d') else STEP(12, .8), 4.8 if _c in ('1f422', '1f40c') else 2.4)
for _c in '1f41a 1f95a 1fab9 1faba 1f41e 1f43d'.split():
    RICH[_c] = AB(TT(30, 6), 2.4)
RICH['1f43d'] = AB([_st(0), _st(12, push=1.08, pitch=-6), _st(22), _st(34, push=1.08, pitch=-6), _st(46), _st(75, yaw=20), _st(100)], 2.4, origin='c')   # 🐽 sniff, sniff
RICH['1f95a'] = AB([_st(0), _st(15, yaw=14, roll=6), _st(30, yaw=-12, roll=-5), _st(45, yaw=6, roll=3), _st(60), _st(100)], 2.4)                         # 🥚 the egg wobbles
for _c in '1f98d 1f412'.split():                                                                                                                          # 🦍 🐒 chest beats
    RICH[_c] = AB([_st(0), _st(12, push=1.06, pitch=-6), _st(22), _st(34, push=1.06, pitch=-6), _st(46), _st(70, yaw=18), _st(100)], 2.4)
# faces from the front
for _c, st in (('1f99d', T_look(22, 4)), ('1f981', T_laugh(12, 8)), ('1f42f', T_look(22, 4)), ('1f42e', T_look(20, 4)),
               ('1f42d', T_look(24, 4)), ('1f43a', [(0, 0, 0), (35, -8, 16), (70, -8, 16), (100, 0, 0)]), ('1f439', T_look(20, 6)), ('1f43b', T_look(22, 4)), ('1f428', T_side(-22, 6)),
               ('1f43b-200d-2744', T_look(22, 4)), ('1f432', T_laugh(12, 10)), ('1face', T_look(18, 4)), ('1facf', T_look(20, 4)), ('1f989', [(0, 0, 0), (20, 24, 0), (45, 24, 0), (60, -24, 0), (85, -24, 0), (100, 0, 0)])):
    RICH[_c] = AF(st, 2.4)
# birds on a perch: the branch stays where it is, the bird moves round its feet on it (it used to tip with the bird)
PERCH = lambda lf: bool(lf.box and lf.box[2] - lf.box[0] > 80 and lf.box[1] > 60 and lf.box[3] - lf.box[1] < 30)   # noqa: E731


def perched(stops, dur=2.4):
    def run(s):
        bird = AND(NOT(GROUND), NOT(PERCH))
        bb, pb = s.box(bird), s.box(PERCH)
        origin = ((bb[0] + bb[2]) / 2, pb[1] + 2) if pb else 'b'
        an_body(s, stops, dur, origin=origin, tail=_tail(s), sel=bird)
    return run


RICH['1f985'] = perched(CALL())                                                                                    # 🦅 calls out
RICH['1f99c'] = perched(CALL())                                                                                    # 🦜 squawks
RICH['1f989'] = perched([_st(0), _st(20, yaw=20), _st(45, yaw=20), _st(60, yaw=-20), _st(85, yaw=-20), _st(100)])  # 🦉 looks round
RICH['1f434'] = AB([_st(0), _st(25, pitch=14, push=1.03), _st(45), _st(65, pitch=14, push=1.03), _st(85), _st(100)], 2.4)                          # 🐴 a nod
RICH['1f421'] = AB([_st(0), _st(30, push=1.14, yaw=10), _st(60, push=1.14, yaw=-10), _st(85), _st(100)], 2.4, origin='c')                      # 🐡 puffs up
RICH['1fabc'] = AB([_st(0), (25, 0, 0, 0, 1.0, 0, -2.5), _st(45, pitch=10, dy=-4), (70, 0, -6, 0, 1.0, 0, -1), _st(100)], 2.4, origin='t')    # 🪼 pulses up
RICH['1f99f'] = lambda s: (an_body(s, [_st(0), _st(25, yaw=16, dy=-2.5), _st(50, dy=-1), _st(75, yaw=-16, dy=-2.5), _st(100)], 1.2, origin='c'),
                           flutter3d(s, 'wing', .3, .7, parent='bd'))                                                                    # 🦟 hovering
RICH['1fab0'] = RICH['1f99f']
RICH['1f987'] = AB([_st(0), _st(25, yaw=18, roll=-4, dy=-3), _st(50, dy=-1), _st(75, yaw=-18, roll=4, dy=-3), _st(100)], 1.2, origin='c')   # 🦇 flitting
RICH['1f982'] = AB([_st(0), _st(20, pitch=-10, push=1.06), _st(30, pitch=14, push=1.1), _st(45), _st(100)], 1.2)                             # 🦂 strikes
RICH['1f423'] = AB([_st(0), _st(15, yaw=12, roll=5), _st(30, yaw=-12, roll=-5), _st(45), _st(60, pitch=-10, push=1.06, dy=-2), _st(80), _st(100)], 2.4)  # 🐣
RICH['1f426-200d-1f525'] = lambda s: (an_body(s, CALL(), 2.4), s.each('fl', C('flame'), A('flame', .6), 'b', 'bd', stagger=.2) if s.has('flame') else None)



# a few of the remaining smileys and body parts, clearer in depth
RICH['1f47e'] = lambda s: ob(s, HOP3(6), 1.2, origin='b')                                                                  # 👾 hops at the viewer
RICH['1f465'] = lambda s: ob(s, TT(26, 4), 2.4, origin='b')                                                                 # 👥 turn in depth
RICH['1fac2'] = lambda s: ob(s, [_st(0), _st(30, push=1.06, pitch=8, roll=-4), _st(60, push=1.06, pitch=8, roll=4), _st(85), _st(100)], 2.4, origin='b')  # 🫂 a squeeze, rocking
RICH['1f9e0'] = lambda s: ob(s, TT(28, 8), 2.4)                                                                             # 🧠 turns in depth
RICH['1f9b7'] = lambda s: ob(s, TT(32, 6), 2.4, origin='b')                                                                 # 🦷 a turntable
RICH['1fac1'] = lambda s: ob(s, [_st(0), _st(40, push=1.08, pitch=-6, dy=-1), _st(55, push=1.08, pitch=-6, dy=-1), _st(100)], 2.4, origin='b')  # 🫁 breathing in
RICH['1fae6'] = lambda s: ob(s, [_st(0), _st(20, pitch=14, push=.96), _st(35), _st(55, pitch=14, push=.96), _st(70), _st(100)], 2.4)             # 🫦 biting




def bend3d(s, name, sel, dur=1.2, head_left=True, body=16.0, tail=38.0, lag=1.1, n=14, parent=None, steps=12, D=260.0):
    """A swimmer's body bending in depth (seen from the side): cut into upright strips, each turned about the upright
    axis by an angle that grows towards the tail (the body turns a little, the tail swings much more, a beat later),
    each strip's place and width from the bent body in 3D seen in perspective - the part turning away narrows and
    goes farther (smaller), the part coming round widens and comes nearer; light and shade on each strip follow its
    turn. The head end stays where it is drawn at rest (frame 0 is the still)."""
    b = s.box(sel)
    x0, x1 = b[0] - 1, b[2] + 1
    cy = (b[1] + b[3]) / 2
    L = x1 - x0
    edges = [x0 + L * k / n for k in range(n + 1)]
    sid = f'{name}_{s.name.replace("-", "_")}'

    def ang(x, ph):
        u = (x - x0) / L if not head_left else (x - x0) / L          # 0 at the left end
        t = u if head_left else 1 - u                                 # 0 at the head, 1 at the tail
        return (body * math.sin(2 * math.pi * ph) + tail * max(0.0, (t - .45) / .55) ** 1.6 * math.sin(2 * math.pi * ph - lag))

    def frame(ph):
        # 3D positions of the edges, integrated from the head end; then perspective
        hx = x0 if head_left else x1
        order = edges if head_left else edges[::-1]
        pos, X, Z = {}, hx, 0.0
        pos[order[0]] = (X, Z)
        for e0, e1 in zip(order, order[1:]):
            th = math.radians(ang((e0 + e1) / 2, ph))
            d = e1 - e0
            X += d * math.cos(th)
            Z += abs(d) * math.sin(th) * (1 if head_left else -1)
            pos[e1] = (X, Z)
        out = {e: (hx + (X_ - hx) * D / (D - Z_), D / (D - Z_)) for e, (X_, Z_) in pos.items()}
        # kept in the tile: if the tail coming nearer would reach past its edge, the body is shortened about the head
        ends = [v[0] for v in out.values()]
        k_ = 1.0
        if max(ends) > 126.5 and max(ends) > hx:
            k_ = min(k_, (126.5 - hx) / (max(ends) - hx))
        if min(ends) < 1.5 and min(ends) < hx:
            k_ = min(k_, (hx - 1.5) / (hx - min(ends)))
        return {e: (hx + (v[0] - hx) * k_, v[1]) for e, v in out.items()}
    css, defs = '', ''
    frames = [frame(st / steps) for st in range(steps + 1)]
    for k, (e0, e1) in enumerate(zip(edges, edges[1:])):
        fr, dk, lt = '', '', ''
        for st in range(steps + 1):
            f = frames[st]
            (a0, p0), (a1, p1) = f[e0], f[e1]
            sx = (a1 - a0) / (e1 - e0)
            sy = (p0 + p1) / 2
            pct = num(round(100 * st / steps, 2))
            fr += f'{pct}%{{transform:translateX({num(round(a0 - e0, 2))}px) scale({num(round(sx, 4))},{num(round(sy, 4))})}}'
            th = math.sin(math.radians(ang((e0 + e1) / 2, st / steps)))
            dk += f'{pct}%{{opacity:{num(round(.34 * max(0, th), 3))}}}'
            lt += f'{pct}%{{opacity:{num(round(.26 * max(0, -th), 3))}}}'
        for nm, body_ in ((f'{sid}s{k}', fr), (f'{sid}d{k}', dk), (f'{sid}l{k}', lt)):
            s.kf(nm, body_)
        css += (f'.{sid}s{k}{{transform-origin:{num(round(e0, 2))}px {num(round(cy, 2))}px;animation:{A(f"{sid}s{k}", dur, "linear")}}}'
                f'.{sid}d{k}{{animation:{A(f"{sid}d{k}", dur, "linear")}}}.{sid}l{k}{{animation:{A(f"{sid}l{k}", dur, "linear")}}}')
        xa = e0 if k else -64
        xb = e1 + .9 if k < n - 1 else 192
        defs += (f'<clipPath id="{sid}c{k}"><rect x="{num(round(xa, 2))}" y="-64" width="{num(round(xb - xa, 2))}" height="256" '
                 f'shape-rendering="crispEdges"/></clipPath>')
    s.extra_defs += defs
    s.extra_css += css
    fid = _mask_filter(s)

    def render(inner):
        out = f'<defs><g id="{sid}">{inner}</g><mask id="{sid}m" maskUnits="userSpaceOnUse" x="-64" y="-64" width="256" height="256"><use href="#{sid}" filter="url(#{fid})"/></mask></defs>'
        for k, (e0, e1) in enumerate(zip(edges, edges[1:])):
            sh = (f'<g mask="url(#{sid}m)"><rect class="{sid}d{k}" x="{num(round(e0, 2))}" y="-64" width="{num(round(e1 - e0 + .9, 2))}" height="256" fill="#0c1430" opacity="0"/>'
                  f'<rect class="{sid}l{k}" x="{num(round(e0, 2))}" y="-64" width="{num(round(e1 - e0 + .9, 2))}" height="256" fill="#ffffff" opacity="0"/></g>')
            out += f'<g class="{sid}s{k}"><g clip-path="url(#{sid}c{k})"><use href="#{sid}"/>{sh}</g></g>'
        return out
    g = s.group(name, sel, None, 'c', parent)
    g.render = render
    return g


def swim3d(s, dur=1.2, body=14.0, tail=40.0, bob=1.5):
    """A fish (whale, dolphin, shark...) swimming, seen from the side, as a 3D body: it bobs and rolls a little while
    its body bends in depth (bend3d), the head end turning a little, the tail swinging round towards and away from the
    viewer a beat later, the light and shade running along it."""
    s.loop = dur
    eye = s.box(C('eye')) if s.has('eye') else None
    b = s.box(NOT(GROUND))
    head_left = (eye[0] + eye[2]) / 2 < (b[0] + b[2]) / 2 if eye else True
    s.kf('swbob', f'0%,100%{{transform:translateY(0) rotate(0)}}25%{{transform:translateY({num(-bob)}px) rotate({-1.5 if head_left else 1.5}deg)}}'
                  f'75%{{transform:translateY({num(bob * .6)}px) rotate({1.5 if head_left else -1.5}deg)}}')
    s.group('sw', NOT(GROUND), A('swbob', dur), 'c')
    bend3d(s, 'bend', NOT(GROUND), dur, head_left, body, tail, parent='sw')
    if s.has('eye'):
        blink(s, 'bend', dur)


for _c in '1f41f 1f420 1f988 1f42c 1facd 1f40b 1f433 1f421'.split():
    RICH[_c] = (lambda s: swim3d(s, 1.2, 12, 42)) if _c not in ('1f40b', '1f433', '1f421') else (lambda s: swim3d(s, 2.4, 8, 30, 1.2))


def fluke_beat(s, dur, region, pivot, amp, cut='l', body=1.6, bob=1.2, ph=.25):
    """A whale, dolphin or seal swimming: the tail flukes beat UP AND DOWN (not from side to side as a fish's tail):
    seen from the side that is a turn in the picture's plane about the root of the tail (`pivot`), while the body
    rocks a little the other way and bobs. region: (x0, y0, x1, y1), the tail, cut from the body along its `cut` side
    ('l' left, 't' top) - drawn a little over the body there, so no seam opens as it turns."""
    s.loop = dur
    s.kf('flkbody', f'0%,100%{{transform:translateY(0) rotate(0)}}25%{{transform:translateY({num(-bob)}px) rotate({num(body)}deg)}}'
                    f'75%{{transform:translateY({num(bob * .6)}px) rotate({num(-body)}deg)}}')
    s.group('sw', NOT(GROUND), A('flkbody', dur), 'c')
    sid = f'flk_{s.name.replace("-", "_")}'
    # region: a box, or a polygon (to leave out what is near the tail but not on it, a drop of the spout)
    poly = [(region[0], region[1]), (region[0], region[3]), (region[2], region[3]), (region[2], region[1])] if len(region) == 4 else list(region)
    lo = min(x for x, _ in poly) if cut == 'l' else min(y for _, y in poly)
    ov = 2.0          # the tail drawn this far over the body at the cut: no notch opens as it turns
    over = [((x - ov, y) if cut == 'l' and x == lo else (x, y - ov) if cut == 't' and y == lo else (x, y)) for x, y in poly]
    d_ = lambda pts: 'M' + 'L'.join(f'{num(x)} {num(y)}' for x, y in pts) + 'Z'     # noqa: E731
    s.extra_defs += (f'<clipPath id="{sid}b"><path clip-rule="evenodd" d="M-64 -64H192V192H-64Z{d_(poly[::-1])}"/></clipPath>'
                     f'<clipPath id="{sid}c"><path d="{d_(over)}"/></clipPath>')
    # a beat a little behind the body's rock: down-stroke, up-stroke
    s.kf(f'{sid}k', f'0%,100%{{transform:rotate(0)}}{num(100 * ph)}%{{transform:rotate({num(-amp)}deg)}}{num(100 * (ph + .5))}%{{transform:rotate({num(amp)}deg)}}')
    s.extra_css += f'.{sid}k{{transform-origin:{num(pivot[0])}px {num(pivot[1])}px;animation:{A(f"{sid}k", dur)}}}'

    def render(inner):
        return (f'<defs><g id="{sid}">{inner}</g></defs><g clip-path="url(#{sid}b)"><use href="#{sid}"/></g>'
                f'<g class="{sid}k"><g clip-path="url(#{sid}c)"><use href="#{sid}"/></g></g>')
    g = s.group('flk', NOT(GROUND), None, 'c', 'sw')
    g.render = render
    if s.has('eye'):
        blink(s, 'flk', dur)


# the cetaceans (and the seal, at the owner's wish) beat their tails up and down, each cut at the root of its tail
FLUKES = {'1f40b': ((89, 14, 128, 94), (89, 64), 8, 'l'),
          '1f433': ([(101, 96), (101, 52), (106.5, 40), (112, 22), (128, 22), (128, 96)], (101, 76), 8, 'l'),
          '1facd': ((106, 36, 128, 96), (106, 64), 12, 'l'), '1f42c': ((96, 82, 128, 100), (112, 82), 14, 't'),
          '1f9ad': ((106, 50, 128, 98), (106, 80), 9, 'l')}
for _c, (_r, _p, _a, _cut) in FLUKES.items():
    RICH[_c] = (lambda r, p, a_, c_, d_: lambda s: fluke_beat(s, d_, r, p, a_, c_))(_r, _p, _a, _cut, 1.2 if _c == '1f42c' else 2.4)




def split_parts(s, name, sel, regions, dur, parent=None):
    """Pieces of one drawn shape moving on their own (fingers drawn as one outline with the hand): the group's content
    is drawn once, clipped outside the regions, and again inside each region with that region's movement.
    regions: [((x0, y0, x1, y1), (px, py), keyframes)] - each turning or moving about its pivot."""
    sid = f'{name}_{s.name.replace("-", "_")}'
    defs = f'<clipPath id="{sid}b"><path clip-rule="evenodd" d="M-64 -64H192V192H-64Z'
    for (x0, y0, x1, y1), _, _ in regions:
        defs += f'M{num(x0)} {num(y0)}V{num(y1)}H{num(x1)}V{num(y0)}Z'
    defs += '"/></clipPath>'
    css = ''
    for k, ((x0, y0, x1, y1), (px, py), kf) in enumerate(regions):
        # a little over the rest on the side of its pivot: no seam where it turns
        defs += f'<clipPath id="{sid}c{k}"><rect x="{num(x0 - 1.5)}" y="{num(y0)}" width="{num(x1 - x0 + 1.5)}" height="{num(y1 - y0)}"/></clipPath>'
        s.kf(f'{sid}k{k}', kf)
        css += f'.{sid}k{k}{{transform-origin:{num(px)}px {num(py)}px;animation:{A(f"{sid}k{k}", dur)}}}'
    s.extra_defs += defs
    s.extra_css += css

    def render(inner):
        out = f'<defs><g id="{sid}">{inner}</g></defs><g clip-path="url(#{sid}b)"><use href="#{sid}"/></g>'
        for k in range(len(regions)):
            out += f'<g class="{sid}k{k}"><g clip-path="url(#{sid}c{k})"><use href="#{sid}"/></g></g>'
        return out
    g = s.group(name, sel, None, 'c', parent)
    g.render = render
    return g


def r_pinch3d(s):
    """🤏 "a tiny bit": the index and the thumb close a little towards each other and open again (a small gap stays,
    they never touch), while the hand turns a little in depth."""
    s.loop = 2.4
    ob(s, [_st(0), _st(30, yaw=-14, pitch=4), _st(70, yaw=-14, pitch=4), _st(100)], 2.4, origin='b')
    close = lambda d: f'0%,12%,52%,62%,100%{{transform:rotate(0)}}30%,40%{{transform:rotate({d}deg)}}76%{{transform:rotate({d * .7}deg)}}86%{{transform:rotate(0)}}'  # noqa: E731
    split_parts(s, 'fing', NOT(GROUND), [((88, 24, 128, 50.5), (88, 45), close(4)), ((88, 50.5, 128, 70), (88, 61), close(-4))], 2.4, 'bd')


def r_handshake3d(s):
    """🤝 a handshake: the clasped hands pump up and down together twice, as one, tipping in depth on each pump."""
    s.loop = 1.2
    ob(s, [_st(0), _st(15, pitch=14, push=1.02, dy=4), _st(30, pitch=-6, dy=-2), _st(45, pitch=14, push=1.02, dy=4), _st(60, pitch=-6, dy=-2),
           _st(75), _st(100)], 1.2, origin='c', shade=.32)


RICH['1f90f'] = r_pinch3d
RICH['1f91d'] = r_handshake3d




# ---------------------------------------------------------------- the review: Food and drinks

def food3d(s, stops=None, dur=2.4, origin='b'):
    """A food shown off: it turns each way in depth on its own (a turntable), its far side shading; a leaf on it turns
    round its midrib; steam rises from it in wisps, one after the other."""
    s.loop = dur
    st = stops or TT(28, 6)
    sel = NOT(OR(C('steam'), GROUND)) if s.has('steam') else None
    ob(s, st, dur, origin=origin, sel=sel)
    if s.has('leaf'):
        flutter3d(s, 'leaf', dur, .5, parent='bd')
    if s.has('steam'):
        for k, n in enumerate(s.instances(C('steam'))):
            s.group(f'stm{k}', inst('steam', n), A('steam', dur, 'ease-out', -dur * (.55 + .12 * k)), 'b')


TIPV = lambda: [_st(0), _st(30, pitch=16, roll=-6, push=1.06, dy=-2), _st(60, pitch=16, roll=-6, push=1.06, dy=-2), _st(85), _st(100)]   # noqa: E731
SHAKE3 = lambda: [_st(0), _st(8, yaw=12, roll=8), _st(16, yaw=-12, roll=-8), _st(24, yaw=10, roll=6), _st(32, yaw=-8, roll=-4), _st(40), _st(100)]  # noqa: E731
for _c in ('1f347 1f348 1f349 1f34b 1f34c 1f34d 1f96d 1f34f 1f350 1f95d 1f345 1f965 1f951 1f346 1f954 1f955 1f33d 1f952 1f96c 1f966 '
           '1f34b-200d-1f7e9 1fadc 1f344 1f344-200d-1f7eb 1f330 1f35e 1f950 1f956 1f968 1f96f 1f95e 1f9c0 1f356 1f357 1f969 1f953 1f354 '
           '1f35f 1f32d 1f96a 1f32e 1f32f 1f959 1f958 1f372 1f963 1f957 1f96b 1f371 1f358 1f359 1f35a 1f35b 1f35c 1f35d 1f360 1f362 '
           '1f363 1f364 1f365 1f96e 1f361 1f95f 1f960 1f961 1f366 1f367 1f368 1f36a 1f9c1 1f967 1f36b 1f36c 1f36d 1f36e 1f36f 1f375 '
           '1f962 1f37d 1f374 1f944 1f9c4 1f9c5 1f9c7 1f9c6 1f9c8 1f9aa 1fad2 1fad0 1fad1 1fad3 1fad4 1fad5 1f9ca 1fad8').split():
    RICH[_c] = food3d
for _c in '1f378 1f379 1f943 1f964 1f9cb 1f9c3 1f95b 1f376 1f37c 1f9c9'.split():
    RICH[_c] = lambda s: food3d(s, TIPV())                                   # a drink raised towards the viewer
RICH['1f336'] = lambda s: food3d(s, SHAKE3(), 1.2)                           # 🌶️ hot! it trembles
RICH['1f9c2'] = lambda s: food3d(s, [_st(0), _st(12, pitch=-18, push=1.04, dy=-3), _st(24, pitch=10), _st(36, pitch=-18, push=1.04, dy=-3), _st(48, pitch=10), _st(60), _st(100)], 1.2)  # 🧂 shaken
RICH['1f373'] = lambda s: food3d(s, [_st(0), _st(15, pitch=10, dy=-3), _st(30), _st(45, pitch=10, dy=-3), _st(60), _st(100)], 1.2)        # 🍳 the pan is tossed
RICH['1fad7'] = lambda s: food3d(s, [_st(0), _st(40, pitch=8, roll=-10, push=1.04), _st(70, pitch=8, roll=-10, push=1.04), _st(100)], 2.4)  # 🫗 pouring more
RICH['1f95c'] = lambda s: food3d(s, HOP3(5), 1.2)                            # 🥜 peanuts hop


#@@P3BEGIN@@
# ====================================================================== 10. the review pass, part 3: the objects and the signs
# Technologies and office, Symbols, Other: each emoji doing what it is for (a clock's hands go round, paper comes out of
# a printer, a book's cover opens, a chart draws itself), the movements in depth. The shared tools first.

def _sid(s, name):
    return f'{name}_{s.name.replace("-", "_")}'


def tkf(s, name, stops):
    """Keyframes from [(pct, css)]: css is a transform, or a full declaration if it holds a ':' (opacity...)."""
    return s.kf(name, ''.join(f'{num(round(p, 3))}%{{{c if ":" in c.split(";")[0] else "transform:" + c}}}' for p, c in stops))


def mv(s, name, sel, stops, dur, origin='c', parent=None, timing='ease-in-out'):
    """A part moved by plain keyframes [(pct, css)] (frame 0 must be at rest)."""
    tkf(s, name, stops)
    return s.group(name, sel, A(name, dur, timing), origin, parent)


def spin(s, name, sel, dur, pivot, parent=None, deg=360, k=1.0, steps=0, timing='linear', stops=None):
    """A part turning round a point in its own plane (a clock's hand, a reel, a disc's sheen, a knob's mark): a whole
    turn (deg) in dur, or by stops [(pct, deg)]; k < 1: the plane is seen tipped (a knob's top, an ellipse), the turn
    follows the ellipse; steps: it ticks."""
    def rot(a):
        if k == 1:
            return f'rotate({num(round(a, 2))}deg)'
        return f'scale(1,{num(k)}) rotate({num(round(a, 2))}deg) scale(1,{num(round(1 / k, 4))})'
    st = stops or [(0, 0), (100, deg)]
    tkf(s, name, [(p, rot(a)) for p, a in st])
    return s.group(name, sel, A(name, dur, f'steps({steps},end)' if steps else timing), pivot, parent)


def ring3d(n=6, yaw=14, roll=6, end=40, push=1.03, start=0):
    """Ringing / buzzing: quick turns each way in depth (round the upright axis, a little roll), then a rest."""
    st = [_st(0)] if start == 0 else [_st(0), _st(start)]
    for k in range(n):
        sg = 1 if k % 2 == 0 else -1
        f = 1 - .5 * k / n
        st.append(_st(start + (end - start) * (k + 1) / (n + 1), yaw=yaw * sg * f, roll=roll * sg * f, push=push))
    st += [_st(end), _st(100)]
    return st


def window(s, name, sel, win, stops, dur, origin='c', parent=None, timing='ease-in-out'):
    """A part moving inside a fixed window (paper coming out of a slot, a ballot going into a box, an arrow into a
    tray): drawn only inside win - (x0, y0, x1, y1) or a path's d. stops [(pct, css)]."""
    tkf(s, name, stops)
    g = s.group(name, sel, A(name, dur, timing), origin, parent)
    sid = _sid(s, name)
    shape = (f'<path d="{win}"/>' if isinstance(win, str) else
             f'<rect x="{num(win[0])}" y="{num(win[1])}" width="{num(win[2] - win[0])}" height="{num(win[3] - win[1])}"/>')
    s.extra_defs += f'<clipPath id="{sid}w">{shape}</clipPath>'
    g.render = lambda inner: f'<g clip-path="url(#{sid}w)"><g class="{name}">{inner}</g></g>'
    return g


def wipe(s, name, sel, dur, side='l', t=(10, 18, 22, 60), parent=None, box=None, erase='fade', timing='ease-in-out'):
    """A part drawn again: it goes (erase 'fade': fades out; 'shrink': shrinks back to the side it grows from - a
    battery draining) between t[0] and t[1], then is drawn on from `side` ('l' 'r' 't' 'b') between t[2] and t[3]: a
    mask over it whose window grows from that side (the line of a chart, a tick, a written line, a charge filling)."""
    b = box or s.box(sel)
    x0, y0, x1, y1 = b[0] - 1.5, b[1] - 1.5, b[2] + 1.5, b[3] + 1.5
    sid = _sid(s, name)
    ox, oy = {'l': (x0, y0), 'r': (x1, y0), 't': (x0, y0), 'b': (x0, y1)}[side]
    fn = 'scaleX' if side in 'lr' else 'scaleY'
    t0, t1, t2, t3 = t
    lo = .001
    if erase == 'shrink':
        body = f'0%,{t0}%{{transform:{fn}(1)}}{t1}%,{t2}%{{transform:{fn}({lo})}}{t3}%,100%{{transform:{fn}(1)}}'
        op = ''
    else:
        op = f'0%,{t0}%{{opacity:1}}{t1}%{{opacity:0}}{t1 + .01}%,100%{{opacity:1}}'
        # the window collapses only once the part has faded: it is shut from t1 on
        body = f'0%,{t1}%{{transform:{fn}(1)}}{t1 + .01}%,{t2}%{{transform:{fn}({lo})}}{t3}%,100%{{transform:{fn}(1)}}'
    s.kf(f'{sid}m', body)
    s.extra_css += (f'.{sid}m{{transform-box:view-box;transform-origin:{num(ox)}px {num(oy)}px;'
                    f'animation:{A(f"{sid}m", dur, timing)}}}')
    anim = None
    if op:
        s.kf(f'{sid}o', op)
        anim = A(f'{sid}o', dur, 'linear')
    s.extra_defs += (f'<mask id="{sid}k" maskUnits="userSpaceOnUse" x="-64" y="-64" width="256" height="256">'
                     f'<rect class="{sid}m" x="{num(x0)}" y="{num(y0)}" width="{num(x1 - x0)}" height="{num(y1 - y0)}" fill="#fff"/></mask>')
    g = s.group(name, sel, anim, 'c', parent)
    g.render = lambda inner: f'<g mask="url(#{sid}k)"><g class="{name}">{inner}</g></g>'
    return g


def _clip_shape(lf):
    """An element as a clip path's shape: its paint dropped, its group transforms moved onto it (a clip path takes
    no groups)."""
    x = re.sub(r' (fill|stroke|stroke-width|opacity|filter|fill-opacity|stroke-opacity)="[^"]*"', '', lf.xml)
    if lf.chain:
        tr = ' '.join(lf.chain)
        m = re.search(r' transform="([^"]*)"', x)
        if m:
            x = x.replace(m.group(0), f' transform="{tr} {m.group(1)}"')
        else:
            x = re.sub(r'^<(\w+)', lambda mm: f'<{mm.group(1)} transform="{tr}"', x)
    return x


def scroll(s, name, sel, step, dur, clip=None, parent=None):
    """A row of things running along (a film's frames, its sprocket holes): moved by one step (dx, dy) in dur, a copy
    one step behind coming in, all clipped to `clip` (a selector whose elements make the clip, or a box)."""
    sid = _sid(s, name)
    dx, dy = step
    tkf(s, name, [(0, 'translate(0px,0px)'), (100, f'translate({num(dx)}px,{num(dy)}px)')])
    g = s.group(name, sel, A(name, dur, 'linear'), 'c', parent)
    if clip is None:
        cl = ''
    elif callable(clip):
        cl = ''.join(_clip_shape(lf) for lf in s.leaves if clip(lf))
    else:
        cl = f'<rect x="{num(clip[0])}" y="{num(clip[1])}" width="{num(clip[2] - clip[0])}" height="{num(clip[3] - clip[1])}"/>'
    if cl:
        s.extra_defs += f'<clipPath id="{sid}c">{cl}</clipPath>'

    def render(inner):
        body = f'<g class="{name}">{inner}<g transform="translate({num(-dx)},{num(-dy)})">{inner}</g></g>'
        return f'<g clip-path="url(#{sid}c)">{body}</g>' if cl else body
    g.render = render
    return g


def overlay(s, name, sel, body, dur, origin, timing='ease-in-out', clip=None):
    """A copy of the selected elements drawn over everything, moved by the keyframes `body` (at rest at frame 0, so the
    still is unchanged): a page torn off a pad flies away while the same page stays beneath."""
    lfs = [lf for lf in s.leaves if sel(lf)]
    s.kf(name, body)
    s.extra_css += f'.{name}{{transform-box:view-box;transform-origin:{num(origin[0])}px {num(origin[1])}px;animation:{A(name, dur, timing)}}}'
    inner = _plain(lfs)
    if clip:
        sid = _sid(s, name)
        s.extra_defs += f'<clipPath id="{sid}c"><rect x="{num(clip[0])}" y="{num(clip[1])}" width="{num(clip[2] - clip[0])}" height="{num(clip[3] - clip[1])}"/></clipPath>'
        inner = f'<g clip-path="url(#{sid}c)">{inner}</g>'
    s.after += f'<g class="{name}">{inner}</g>'


def seg(stops, a, b):
    """kf3d stops (0..100) squeezed into a..b percent of the loop."""
    return [(a + (b - a) * st[0] / 100,) + tuple(_full(st)[1:]) for st in stops]


def with_extra(g, before='', after=''):
    """Still shapes drawn just before (under) or after the group's moving elements: a page under a cover that opens,
    hidden by it in the still."""
    r0 = g.render
    done = []

    def render(inner):
        out = (before if not done else '') + (r0(inner) if r0 else f'<g class="{g.name}">{inner}</g>') + (after if not done else '')
        done.append(1)
        return out
    g.render = render
    return g


def flash(s, name, cx, cy, r, dur, at=20, width=8, color='#ffffff', op=.95):
    """A burst of light at (cx, cy) (a camera's flash, a spark): drawn over everything, invisible but at `at`."""
    sid = _sid(s, name)
    s.extra_defs += (f'<radialGradient id="{sid}g"><stop offset="0" stop-color="{color}" stop-opacity="{op}"/>'
                     f'<stop offset=".35" stop-color="{color}" stop-opacity="{op * .7}"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>')
    s.kf(f'{sid}f', f'0%,{max(0, at - width / 2)}%,{min(100, at + width)}%,100%{{opacity:0;transform:scale(.4)}}{at}%{{opacity:1;transform:scale(1)}}')
    s.extra_css += f'.{sid}f{{transform-box:view-box;transform-origin:{num(cx)}px {num(cy)}px;animation:{A(f"{sid}f", dur, "ease-out")}}}'
    s.after += f'<circle class="{sid}f" cx="{num(cx)}" cy="{num(cy)}" r="{num(r)}" fill="url(#{sid}g)" opacity="0"/>'


def flap(s, name, sel, hinge, ang, vals, dur, parent=None, shade=.35, timing='ease-in-out'):
    """A flap turning round a hinge line through `hinge` (x, y) at angle `ang` (degrees, the direction across the
    hinge that gets foreshortened): vals [(pct, k)] - 1 at rest, 0 edge-on, -1 folded over to the other side; the
    side turning away darkens."""
    axis_kf(s, f'{name}k', ang, vals)
    g = s.group(name, sel, A(f'{name}k', dur, timing), hinge, parent)
    if shade:
        sid = _sid(s, name)
        b = s.box(sel)
        s.kf(f'{sid}d', ''.join(f'{num(p)}%{{opacity:{num(round(shade * (1 - abs(k)), 3))}}}' for p, k in vals))
        s.extra_css += f'.{sid}d{{animation:{A(f"{sid}d", dur, timing)}}}'
        fid = _mask_filter(s)
        rect = (f'<rect class="{sid}d" x="{num(b[0] - 2)}" y="{num(b[1] - 2)}" width="{num(b[2] - b[0] + 4)}" '
                f'height="{num(b[3] - b[1] + 4)}" fill="#140c1c" opacity="0"/>')

        def render(inner):
            return (f'<g class="{name}"><g id="{sid}i">{inner}</g><mask id="{sid}mk" maskUnits="userSpaceOnUse" x="-64" y="-64" '
                    f'width="256" height="256"><use href="#{sid}i" filter="url(#{fid})"/></mask><g mask="url(#{sid}mk)">{rect}</g></g>')
        g.render = render
    return g


def page_flip(s, name, sel, fold_x, dur, stops, parent=None, keep=None, shade=.4, timing='ease-in-out'):
    """A page turning over a fold (an upright line at fold_x): a copy of the page (clipped to its side of the fold)
    swings round it in depth - narrowing, edge-on, then over to the other side, mirrored like its back - while the same
    page stays underneath. stops [(pct, deg)]: 0 at rest, 180 turned over."""
    sid = _sid(s, name)
    b = s.box(sel)
    right = (b[0] + b[2]) / 2 > fold_x
    rows = []
    for p, d in stops:
        c = math.cos(math.radians(d))
        sk = round(6 * math.sin(math.radians(d)) * (1 if right else -1), 2)
        rows.append((p, f'skewY({num(sk)}deg) scaleX({num(round(c if abs(c) > .002 else .002, 4))})'))
    tkf(s, f'{sid}p', rows)
    s.kf(f'{sid}d', ''.join(f'{num(p)}%{{opacity:{num(round(shade * math.sin(math.radians(d)) ** 2, 3))}}}' for p, d in stops))
    cy = (b[1] + b[3]) / 2
    s.extra_css += (f'.{sid}p{{transform-box:view-box;transform-origin:{num(fold_x)}px {num(cy)}px;animation:{A(f"{sid}p", dur, timing)}}}'
                    f'.{sid}d{{animation:{A(f"{sid}d", dur, timing)}}}')
    x0, x1 = (fold_x, b[2] + 2) if right else (b[0] - 2, fold_x)
    s.extra_defs += f'<clipPath id="{sid}c"><rect x="{num(x0)}" y="{num(b[1] - 2)}" width="{num(x1 - x0)}" height="{num(b[3] - b[1] + 4)}"/></clipPath>'
    fid = _mask_filter(s)
    g = s.group(name, sel, None, 'c', parent)

    def render(inner):
        rect = f'<rect class="{sid}d" x="{num(x0)}" y="{num(b[1] - 2)}" width="{num(x1 - x0)}" height="{num(b[3] - b[1] + 4)}" fill="#140c1c" opacity="0"/>'
        page = (f'<g id="{sid}i" clip-path="url(#{sid}c)">{inner}</g><mask id="{sid}mk" maskUnits="userSpaceOnUse" x="-64" y="-64" '
                f'width="256" height="256"><use href="#{sid}i" filter="url(#{fid})"/></mask><g mask="url(#{sid}mk)">{rect}</g>')
        return f'<g class="{name}">{inner}<g class="{sid}p">{page}</g></g>'
    g.render = render
    return g


def T3(*rows):
    """kf3d stops from short rows (pct, yaw, pitch, roll, push, dx, dy)."""
    return [_full(r) for r in rows]


WRITE = lambda: [_st(0), _st(12, dx=2.5, dy=-2, roll=-3, pitch=6), _st(24, dx=5, dy=1, roll=1), _st(36, dx=7.5, dy=-2, roll=-3, pitch=6),   # noqa: E731
                 _st(48, dx=10, dy=1, roll=1), _st(62, dx=10, dy=-3, pitch=-10, push=1.03), _st(85, pitch=-6, push=1.02), _st(100)]

# ---------------------------------------------------------------- the review: Technologies and office

def t_watch(s):  # ⌚ the wrist turns to look at the watch (the face tips towards the viewer, its far side shading); the minute hand goes round, the hour hand creeps on
    s.loop = 4.8
    ob(s, T3((0,), (25, -10, 14, 0, 1.04), (65, -10, 14, 0, 1.04), (90,), (100,)), 4.8, origin='c')
    spin(s, 'mh', C('minhand'), 4.8, (64, 64), 'bd')
    spin(s, 'hh', C('hourhand'), 4.8, (64, 64), 'bd', stops=[(0, 0), (50, 15), (100, 0)], timing='ease-in-out')


def t_alarm(s):  # ⏰ brrring: the clock rattles, turning quickly each way in depth, the hammer drums between the bells; then a rest while the minute hand moves on
    s.loop = 2.4
    ob(s, ring3d(10, 12, 5, 50, 1.03), 2.4, origin='b')
    mv(s, 'ham', C('hammer'), [(0, 'rotate(0deg)')] + [(2.5 + 5 * k, f'rotate({16 if k % 2 == 0 else -16}deg)') for k in range(10)] + [(52, 'rotate(0deg)'), (100, 'rotate(0deg)')],
       2.4, (64, 36), 'bd', 'linear')
    spin(s, 'mh', C('minhand'), 2.4, (64, 70), 'bd', stops=[(0, 0), (55, 0), (75, 30), (100, 0)], timing='ease-in-out')


def t_stopwatch(s):  # ⏱️ click: the crown is pressed (the watch tips back with it), and the hand ticks once round the dial
    s.loop = 2.4
    ob(s, T3((0,), (4, 0, -10, 0, .97, 0, 1), (10,), (100,)), 2.4, origin='c')
    mv(s, 'crown', IDS((1, 3)), [(0, 'translateY(0px)'), (4, 'translateY(3.5px)'), (10, 'translateY(0px)'), (100, 'translateY(0px)')], 2.4, 'c', 'bd')
    spin(s, 'hand', IDS(23, 24), 2.4, (64, 72), 'bd', steps=12)


def t_timer(s):  # ⏲️ counting down: the hand goes back towards twelve and the orange time left shrinks with it; at zero it rings (it rattles in depth) and is wound up again
    s.loop = 4.8
    th0, th = 120.0, 117.0
    ob(s, [_st(0), _st(72)] + seg(ring3d(6, 12, 5, 100, 1.03), 72, 92)[1:] + [_st(100)], 4.8, origin='b')
    stops = [(0, 0), (6, 0), (72, -th), (92, -th), (99, 0), (100, 0)]
    spin(s, 'hand', IDS(24), 4.8, (65, 68), 'bd', stops=stops, timing='linear')
    sid = _sid(s, 'wedge')
    tkf(s, f'{sid}r', [(p, f'rotate({num(th0 + a)}deg)') for p, a in stops])
    s.extra_css += f'.{sid}r{{transform-box:view-box;transform-origin:65px 68px;animation:{A(f"{sid}r", 4.8, "linear")}}}'
    s.extra_defs += f'<clipPath id="{sid}c"><rect class="{sid}r" x="-135" y="-132" width="200" height="400"/></clipPath>'
    g = s.group('wedge', IDS(7), None, 'c', 'bd')
    g.render = lambda inner: f'<g clip-path="url(#{sid}c)">{inner}</g>'


def t_mantel(s):  # 🕰️ the clock turns a little to the viewer on its shelf (in depth, its far side shading); the minute hand goes round
    s.loop = 4.8
    ob(s, TURN(14, 0), 4.8, origin='b')
    spin(s, 'mh', C('minhand'), 4.8, (64, 60), 'bd')


def t_compass(s):  # 🧭 the compass is turned in the hand (tipping in depth): its needle lags, swings past north and settles, pointing north all the time
    s.loop = 4.8
    ob(s, T3((0,), (10, 0, 8), (20, 0, 10, 25), (55, 0, 10, 25), (65, 0, 8), (100,)), 4.8, origin='c')
    rel = [(0, 0), (10, 0), (20, -10), (28, -33), (36, -21), (44, -25), (55, -25), (65, -15), (73, 8), (81, -4), (89, 0), (100, 0)]
    spin(s, 'ndl', IDS(21, 22), 4.8, (64, 68), 'bd', stops=rel, timing='ease-in-out')


def t_joystick(s):  # 🕹️ playing: the stick is pushed each way, tipping in depth from its socket (the ball nearer, then farther), the buttons are pressed
    s.loop = 2.4
    solid3d(s, 'stick', IDS((5, 8)), T3((0,), (15, 0, 0, -16), (30, 0, 18, 0, 1.08), (45, 0, 0, 16), (60, 0, -14, 0, .94), (75,), (100,)), 2.4, (64, 88), shade=.25)
    mv(s, 'b1', IDS(10), [(0, 'translateY(0)'), (78, 'translateY(0)'), (82, 'translateY(1.8px)'), (88, 'translateY(0)'), (100, 'translateY(0)')], 2.4)
    mv(s, 'b2', IDS(12), [(0, 'translateY(0)'), (86, 'translateY(0)'), (90, 'translateY(1.8px)'), (96, 'translateY(0)'), (100, 'translateY(0)')], 2.4)


def t_studio_mic(s):  # 🎙️ the microphone swings in its yoke: the head tips towards the singer (foreshortened, its top shading) and back
    s.loop = 2.4
    solid3d(s, 'head', IDS((7, 18)), T3((0,), (30, 0, 24, 0, 1.03), (60, 0, 24, 0, 1.03), (80, 0, -8), (100,)), 2.4, (64, 64), shade=.4)


def t_slider(s):  # 🎚️ mixing: the three faders slide up and down their tracks, each its own way, while the desk tips a little towards the viewer
    s.loop = 2.4
    ob(s, T3((0,), (40, 0, 8, 0, 1.02), (80,), (100,)), 2.4, origin='b')
    for k, (sel, d) in enumerate(((IDS((12, 18)), -28), (IDS((25, 31)), 28), (IDS((38, 44)), -32))):
        w = 12 * k
        mv(s, f'f{k}', sel, [(0, 'translateY(0px)'), (w + 8, 'translateY(0px)'), (w + 38, f'translateY({d}px)'), (w + 58, f'translateY({d}px)'),
                              (min(98, w + 86), 'translateY(0px)'), (100, 'translateY(0px)')], 2.4, 'c', 'bd')


def t_knobs(s):  # 🎛️ the two big knobs are turned (their marks go round the tipped tops), the small buttons are pressed in turn
    s.loop = 2.4
    spin(s, 'k0', IDS(9), 2.4, (36, 47), None, k=.73, stops=[(0, 0), (35, -110), (60, -110), (90, 0), (100, 0)], timing='ease-in-out')
    spin(s, 'k1', IDS(13), 2.4, (92, 47), None, k=.73, stops=[(0, 0), (20, 0), (50, 120), (75, 120), (100, 0)], timing='ease-in-out')
    for k, (top, side) in enumerate(((IDS(16, 17), IDS(15)), (IDS(20, 21), IDS(19)), (IDS(24, 25), IDS(23)))):
        a = 15 + 25 * k
        mv(s, f'bt{k}', top, [(0, 'translateY(0)'), (a, 'translateY(0)'), (a + 5, 'translateY(2.5px)'), (a + 14, 'translateY(0)'), (100, 'translateY(0)')], 2.4)
        b = s.box(side)
        mv(s, f'bs{k}', side, [(0, 'scaleY(1)'), (a, 'scaleY(1)'), (a + 5, 'scaleY(.8)'), (a + 14, 'scaleY(1)'), (100, 'scaleY(1)')], 2.4, 'b')


def t_radio(s):  # 📻 music: the radio bounces to the beat in depth, the speaker cone thumps out at the viewer, the tuning needle slides along the dial
    s.loop = 2.4
    ob(s, T3((0,), (8, 0, -6, 0, 1.04, 0, -1), (25,), (50,), (58, 0, -6, 0, 1.04, 0, -1), (75,), (100,)), 1.2, origin='b')
    s.loop = 2.4
    mv(s, 'cone', IDS((11, 15)), [(0, 'scale(1)'), (8, 'scale(1.09)'), (20, 'scale(.98)'), (30, 'scale(1)'), (100, 'scale(1)')], .6, (42, 75), 'bd')
    mv(s, 'ndl', IDS(24), [(0, 'translateX(0px)'), (40, 'translateX(-14px)'), (60, 'translateX(-14px)'), (90, 'translateX(0px)'), (100, 'translateX(0px)')], 2.4, 'c', 'bd')


def t_receiver(s):  # 📞 ringing: the handset rattles, turning quickly each way in depth, twice, then a rest
    s.loop = 2.4
    st = ring3d(6, 16, 7, 30, 1.04)
    st2 = [(p + 40,) + tuple(r) for p, *r in [list(x) for x in ring3d(6, 16, 7, 30, 1.04)[1:-1]]]
    ob(s, st[:-1] + st2 + [_st(100)], 2.4, origin='c')


def t_pager(s):  # 📟 beep beep: the pager buzzes in depth, then the message types itself on the screen line by line
    s.loop = 2.4
    ob(s, ring3d(8, 10, 4, 25, 1.03), 2.4, origin='b')
    for k, i in enumerate((8, 9, 10)):
        wipe(s, f'ln{k}', IDS(i), 2.4, 'l', (25, 30, 34 + 14 * k, 46 + 14 * k), 'bd')


def t_fax(s):  # 📠 a fax comes in: a number is keyed, then the sheet feeds out of the slot line by line
    s.loop = 2.4
    for k, i in enumerate((16, 21, 26)):
        a = 4 + 7 * k
        mv(s, f'key{k}', IDS(i), [(0, 'translate(0,0) scale(1)'), (a, 'translate(0,0) scale(1)'), (a + 3, 'translate(0,1.2px) scale(.9)'), (a + 6, 'translate(0,0) scale(1)'), (100, 'translate(0,0) scale(1)')], 2.4)
    window(s, 'paper', IDS((1, 4)), (0, -10, 128, 39), [(0, 'translateY(0px);opacity:1'), (25, 'translateY(0px);opacity:1'), (30, 'translateY(0px);opacity:0'),
                                                      (30.5, 'translateY(35px);opacity:1'), (88, 'translateY(0px);opacity:1'), (100, 'translateY(0px);opacity:1')], 2.4, 'c', None, 'steps(20,end)')


def t_battery(s):  # 🔋 the battery drains, then charges up again, bar by bar, while it tips a little towards the viewer
    s.loop = 2.4
    ob(s, T3((0,), (45, 0, 10, 0, 1.03), (85,), (100,)), 2.4, origin='c')
    wipe(s, 'chg', IDS((6, 8)), 2.4, 'l', (8, 28, 34, 84), 'bd', erase='shrink', timing='steps(5,end)')


def t_plug(s):  # 🔌 the plug pushes in (up, tipping in depth towards the socket above) and is pulled out again, the cord stretching with it, twice
    s.loop = 2.4
    pl = IDS((4, 17))
    st = T3((0,), (18, 0, 10, 0, 1.0, 0, -6), (32, 0, 10, 0, 1.0, 0, -6), (45,), (100,))
    solid3d(s, 'plug', pl, st, 1.2, 'b')
    s.loop = 2.4
    mv(s, 'cord', IDS((1, 3)), [(0, 'scaleY(1)'), (18, 'scaleY(1.15)'), (32, 'scaleY(1.15)'), (45, 'scaleY(1)'), (100, 'scaleY(1)')], 1.2, (54, 124))


def t_laptop(s):  # 💻 typing: keys go down one after another, the lines of the document on the screen write themselves
    s.loop = 2.4
    ob(s, T3((0,), (40, 0, 8, 0, 1.02), (80,), (100,)), 2.4, origin='b', sel=NOT(GROUND))
    order = [30, 44, 19, 35, 47, 22, 33, 41, 26, 38]
    for k, i in enumerate(order):
        a = 4 + 9 * k
        mv(s, f'k{k}', IDS(i), [(0, 'translateY(0px)'), (a, 'translateY(0px)'), (a + 3, 'translateY(1px)'), (a + 7, 'translateY(0px)'), (100, 'translateY(0px)')], 2.4, 'c', 'bd')
    for k, i in enumerate((9, 10, 11)):
        wipe(s, f'ln{k}', IDS(i), 2.4, 'l', (2, 6, 10 + 25 * k, 32 + 25 * k), 'bd')


def t_desktop(s):  # 🖥️ the screen turns a little on its stand (in depth, its far side shading), the document's lines write themselves
    s.loop = 2.4
    ob(s, TURN(16, 0), 2.4, origin='b')
    for k, i in enumerate((14, 15, 16)):
        wipe(s, f'ln{k}', IDS(i), 2.4, 'l', (2, 6, 10 + 25 * k, 32 + 25 * k), 'bd')


def t_printer(s):  # 🖨️ printing: the blank sheet is drawn in at the top, the printed sheet comes out at the front line by line, the light blinks
    s.loop = 2.4
    window(s, 'pin', IDS(1, 2), (0, -10, 128, 38), [(0, 'translateY(0px)'), (30, 'translateY(0px)'), (90, 'translateY(10px)'), (99.9, 'translateY(10px)'), (100, 'translateY(0px)')], 2.4, 'c', None, 'linear')
    window(s, 'pout', IDS((11, 15)), (0, 66, 128, 128), [(0, 'translateY(0px);opacity:1'), (20, 'translateY(0px);opacity:1'), (26, 'translateY(0px);opacity:0'),
                                                         (26.5, 'translateY(-48px);opacity:1'), (90, 'translateY(0px);opacity:1'), (100, 'translateY(0px);opacity:1')], 2.4, 'c', None, 'linear')
    mv(s, 'led', IDS(10), [(0, 'opacity:1'), (30, 'opacity:1'), (40, 'opacity:.3'), (50, 'opacity:1'), (60, 'opacity:.3'), (70, 'opacity:1'), (100, 'opacity:1')], 2.4)


def _key_regions(s, i, pick):
    """The keys of a keyboard drawn as one path (leaf i): boxes of the subpaths picked by index."""
    d = re.search(r' d="([^"]*)"', s.leaves[i].xml).group(1)
    out = []
    for sub in re.findall(r'M[^M]*', d):
        v = [float(x) for x in re.findall(r'-?[\d.]+', sub)]
        xs, ys = v[0::2], v[1::2]
        out.append((min(xs), min(ys), max(xs), max(ys)))
    return [out[k] for k in pick if k < len(out)]


def t_keyboard(s):  # ⌨️ typing: the keys go down one after another (and the space bar), while the keyboard tips a little towards the viewer
    s.loop = 2.4
    ob(s, T3((0,), (40, 0, 10, 0, 1.02), (80,), (100,)), 2.4, origin='b')
    keys = _key_regions(s, 4, [14, 30, 3, 22, 40, 9, 26, 48, 17, 35])
    regs = []
    for k, (x0, y0, x1, y1) in enumerate(keys):
        a = 4 + 9 * k
        kf = f'0%,{a}%,{a + 7}%,100%{{transform:translateY(0)}}{a + 3}%{{transform:translateY(1.6px)}}'
        regs.append(((x0 - .4, y0 - .4, x1 + .4, y1 + 2.4), ((x0 + x1) / 2, y1), kf))
    split_parts(s, 'keys', IDS(3, 4), regs, 2.4, 'bd')


def t_mouse(s):  # 🖱️ click click: the mouse glides a little, turning in depth, and its left button is pressed twice; the cable follows
    s.loop = 2.4
    ob(s, T3((0,), (20, 12, 0, -3, 1, 3), (45, 12, 0, -3, 1, 3), (70, -8, 0, 2, 1, -2), (100,)), 2.4, origin='b')
    reg = [((30, 24, 63.6, 62.5), (46, 62), '0%,50%,56%,62%,68%,100%{transform:translateY(0) scaleY(1)}53%,65%{transform:translateY(.8px) scaleY(.97)}')]
    split_parts(s, 'btn', IDS((4, 7)), reg, 2.4, 'bd')


def t_trackball(s):  # 🖲️ the ball is rolled under the hand: it shifts in its socket each way, the device turning a little in depth; the button is clicked
    s.loop = 2.4
    ob(s, TURN(12, 4), 2.4, origin='b')
    mv(s, 'ball', IDS((6, 9)), [(0, 'translate(0,0)'), (20, 'translate(2px,-1px)'), (45, 'translate(-2px,.5px)'), (70, 'translate(1px,1px)'), (90, 'translate(0,0)'), (100, 'translate(0,0)')], 2.4, 'c', 'bd')
    mv(s, 'btn', IDS(12, 13), [(0, 'translateY(0)'), (76, 'translateY(0)'), (80, 'translateY(1.5px)'), (86, 'translateY(0)'), (100, 'translateY(0)')], 2.4, 'c', 'bd')


def t_minidisc(s):  # 💽 the disc spins in its window (its shine goes round), the cartridge turns a little in depth
    s.loop = 2.4
    ob(s, TURN(18, 6), 2.4)
    spin(s, 'disc', IDS(8, 9), 1.2, (64, 45), 'bd')


def t_floppy(s):  # 💾 the metal shutter slides open and springs back, the disk turns a little in depth
    s.loop = 2.4
    ob(s, TURN(16, 6), 2.4)
    mv(s, 'shut', IDS(6, 7), [(0, 'translateX(0px)'), (15, 'translateX(0px)'), (35, 'translateX(-16px)'), (60, 'translateX(-16px)'), (72, 'translateX(0px)'), (100, 'translateX(0px)')], 2.4, 'c', 'bd')


def t_disc(s):  # 💿 📀 the disc spins (its rainbow sheen goes round) while it tips in depth, catching the light
    s.loop = 2.4
    ob(s, T3((0,), (30, 20, 16), (60, -12, 20), (100,)), 2.4)
    spin(s, 'rb', IDS((3, 26)), 1.2, (64, 62), 'bd')


def t_movie_cam(s):  # 🎥 filming: the two reels turn, the red light blinks, the camera pans a little in depth
    s.loop = 2.4
    ob(s, TURN(14, 0), 2.4, origin='b')
    spin(s, 'r0', IDS((3, 8)), 1.2, (38, 34), 'bd')
    spin(s, 'r1', IDS((12, 17)), 1.2, (80, 32), 'bd')
    mv(s, 'rec', IDS(26), [(0, 'opacity:1'), (40, 'opacity:1'), (50, 'opacity:.25'), (90, 'opacity:.25'), (100, 'opacity:1')], 1.2, 'c', 'bd')


def t_film(s):  # 🎞️ the film runs: the pictures and the sprocket holes slide along the strip, while it sways a little in depth
    s.loop = 4.8
    ob(s, TURN(12, 0, roll=2), 4.8)
    strip = IDS(1)
    scroll(s, 'fr', IDS((22, 30)), (54.75, 90.75), 4.8, strip, 'bd')
    scroll(s, 'ho', IDS((2, 21)), (5.6, 9.6), .48, strip, 'bd')


def t_projector(s):  # 📽️ the reels turn, the beam of light flickers, the projector hums
    s.loop = 2.4
    ob(s, T3((0,), (25, 0, 0, 0, 1, 0, -.6), (50,), (75, 0, 0, 0, 1, 0, -.6), (100,)), .4, origin='b')
    s.loop = 2.4
    spin(s, 'r0', IDS((4, 9)), 1.2, (36, 34), 'bd')
    spin(s, 'r1', IDS((13, 18)), 1.2, (76, 30), 'bd')
    mv(s, 'beam', IDS(1), [(0, 'opacity:1'), (15, 'opacity:.6'), (30, 'opacity:1'), (55, 'opacity:.7'), (75, 'opacity:1'), (100, 'opacity:1')], .6)


def t_tv(s):  # 📺 changing channel: the antennas are turned, the picture shrinks to a line and comes back, the knob turns
    s.loop = 2.4
    ob(s, TURN(10, 0), 2.4, origin='b')
    mv(s, 'ant', IDS((1, 4)), [(0, 'rotate(0)'), (20, 'rotate(-10deg)'), (40, 'rotate(8deg)'), (55, 'rotate(0)'), (100, 'rotate(0)')], 2.4, (64, 25), 'bd')
    mv(s, 'pic', IDS((14, 16)), [(0, 'scale(1,1)'), (60, 'scale(1,1)'), (66, 'scale(1,.03)'), (70, 'scale(.02,.03)'), (76, 'scale(1,.03)'), (82, 'scale(1,1)'), (100, 'scale(1,1)')], 2.4, 'c', 'bd')
    spin(s, 'knob', IDS(18), 2.4, (106, 52), 'bd', stops=[(0, 0), (60, 0), (70, 90), (100, 90)])


def t_camera(s):  # 📷 snap: the shutter button is pressed, the flash fires, the camera kicks back in depth; then the lens zooms out at the viewer and back
    s.loop = 2.4
    ob(s, T3((0,), (14, 0, 0, 0, 1), (18, 0, -8, 0, .96), (28,), (100,)), 2.4, origin='c')
    mv(s, 'btn', IDS((1, 3)), [(0, 'translateY(0)'), (10, 'translateY(0)'), (14, 'translateY(2px)'), (22, 'translateY(0)'), (100, 'translateY(0)')], 2.4, 'c', 'bd')
    mv(s, 'lens', IDS((16, 21)), [(0, 'scale(1)'), (50, 'scale(1)'), (62, 'scale(1.1)'), (78, 'scale(1.1)'), (90, 'scale(1)'), (100, 'scale(1)')], 2.4, (64, 76), 'bd')
    flash(s, 'fl', 97, 32, 24, 2.4, 18, 14)


def t_video_cam(s):  # 📹 recording: the camera pans in depth, the lens focuses, the light blinks
    s.loop = 2.4
    ob(s, TURN(16, 0), 2.4, origin='c')
    mv(s, 'lens', IDS((9, 11)), [(0, 'scaleX(1)'), (30, 'scaleX(1.12)'), (60, 'scaleX(1)'), (100, 'scaleX(1)')], 2.4, (32, 62), 'bd')
    mv(s, 'rec', IDS(14), [(0, 'opacity:1'), (40, 'opacity:1'), (50, 'opacity:.25'), (90, 'opacity:.25'), (100, 'opacity:1')], 1.2, 'c', 'bd')


def t_vhs(s):  # 📼 the tape winds: both reels turn in the window, the cassette turns a little in depth
    s.loop = 2.4
    ob(s, TURN(16, 6), 2.4)
    spin(s, 'r0', IDS((12, 18)), 1.2, (46, 81), 'bd')
    spin(s, 'r1', IDS((20, 26)), 1.2, (82, 81), 'bd')


def t_card(s):  # 💳 tap to pay: the card draws back, then tips forward at the viewer (the near edge nearer, shaded) and taps, twice
    s.loop = 2.4
    ob(s, T3((0,), (15, -10, -16, 0, .94, 0, 2), (28, 8, 22, 0, 1.08), (36, 0, 14, 0, 1.04), (44,), (100,)), 1.2, origin='c')


def t_email(s):  # 📧 the @ badge pops out at the viewer and spins round once like a coin, the envelope tips with it
    s.loop = 2.4
    ob(s, T3((0,), (20, 0, 10, 0, 1.03), (60,), (100,)), 2.4, origin='c')
    slab_spin(s, sel=IDS((13, 20)), parent='bd', a=10, b=62, push=1.16, depth=4)   # with its thickness (the first: paper-thin, rejected 2026-12-10)


def t_incoming(s):  # 📨 the letter swoops in from the distance (small, turned), comes nearer than its place and settles; the speed lines flash where they are
    s.loop = 2.4
    env = NOT(OR(GROUND, IDS((1, 3))))
    mv(s, 'fade', env, [(0, 'opacity:1'), (6, 'opacity:1'), (10, 'opacity:0'), (16, 'opacity:1'), (100, 'opacity:1')], 2.4, 'c', None, 'linear')
    solid3d(s, 'bd', env, T3((0,), (6,), (10, 30, 0, -6, .7, -12, -3), (30, -10, 6, 3, 1.08, 2), (42,), (100,)), 2.4, 'c', 'fade')
    mv(s, 'sl', IDS((1, 3)), [(0, 'opacity:1'), (12, 'opacity:.2'), (24, 'opacity:1'), (32, 'opacity:.4'), (44, 'opacity:1'), (100, 'opacity:1')], 2.4)


def t_env_arrow(s):  # 📩 the arrow drives down into the envelope (going in, farther), the envelope dips as it lands; a new arrow comes down again
    s.loop = 2.4
    ob(s, T3((0,), (28,), (34, 0, -8, 0, .98, 0, 2), (44,), (100,)), 2.4, origin='b', sel=NOT(OR(GROUND, IDS((13, 15)))))
    window(s, 'arr', IDS((13, 15)), (0, -10, 128, 78), [(0, 'translateY(0px) scale(1);opacity:1'), (10, 'translateY(0px) scale(1);opacity:1'), (32, 'translateY(28px) scale(.9);opacity:1'),
                                                       (34, 'translateY(28px) scale(.9);opacity:0'), (60, 'translateY(-14px) scale(1);opacity:0'), (80, 'translateY(0px) scale(1);opacity:1'), (100, 'translateY(0px) scale(1);opacity:1')], 2.4)


def t_outbox(s):  # 📤 the arrow flies up out of the tray and away, a new one rises out of the tray in its place; the papers lift with it
    s.loop = 2.4
    window(s, 'arr', IDS((15, 17)), (-10, -30, 138, 70), [(0, 'translateY(0px);opacity:1'), (8, 'translateY(0px);opacity:1'), (28, 'translateY(-14px);opacity:0'),
                                                         (30, 'translateY(56px);opacity:1'), (75, 'translateY(0px);opacity:1'), (100, 'translateY(0px);opacity:1')], 2.4)
    mv(s, 'pp', IDS((2, 7)), [(0, 'translateY(0)'), (55, 'translateY(0)'), (68, 'translateY(-3px)'), (82, 'translateY(0)'), (100, 'translateY(0)')], 2.4, 'b')


def t_inbox(s):  # 📥 the arrow drives down into the tray and disappears in it, a new one comes down from above; the papers bounce as it lands
    s.loop = 2.4
    window(s, 'arr', IDS((15, 17)), (-10, -30, 138, 72), [(0, 'translateY(0px);opacity:1'), (10, 'translateY(0px);opacity:1'), (38, 'translateY(56px);opacity:1'),
                                                         (39, 'translateY(56px);opacity:0'), (55, 'translateY(-16px);opacity:0'), (80, 'translateY(0px);opacity:1'), (100, 'translateY(0px);opacity:1')], 2.4)
    mv(s, 'pp', IDS((2, 7)), [(0, 'translateY(0)'), (30, 'translateY(0)'), (38, 'translateY(3px)'), (48, 'translateY(0)'), (100, 'translateY(0)')], 2.4, 'b')


def t_postbox(s):  # 📮 a letter is posted: it appears at the slot and slides in, the box turning a little in depth
    s.loop = 2.4
    ob(s, TURN(12, 0), 2.4, origin='b')
    sid = _sid(s, 'let')
    s.kf(f'{sid}l', '0%,15%{transform:translateY(-14px);opacity:0}25%{transform:translateY(-14px);opacity:1}35%{transform:translateY(-14px);opacity:1}'
                    '60%{transform:translateY(12px);opacity:1}61%,100%{transform:translateY(12px);opacity:0}')
    s.extra_css += f'.{sid}l{{animation:{A(f"{sid}l", 2.4)}}}'
    s.extra_defs += f'<clipPath id="{sid}c"><rect x="0" y="0" width="128" height="53.5"/></clipPath>'
    letter = (f'<g clip-path="url(#{sid}c)"><g class="{sid}l" opacity="0"><rect x="52" y="44" width="24" height="15" rx="1.5" fill="#fbfbf8" stroke="#c9c9c2" stroke-width=".8"/>'
              f'<path d="M52.6 44.6L64 52.6L75.4 44.6" fill="none" stroke="#b8b8b0" stroke-width=".9"/></g></g>')
    g = s.group('slot', IDS(14, 15), None, 'c', 'bd')
    with_extra(g, after=letter)


def t_folder(s):  # 📁 the folder opens: its front tips forward on the bottom fold (foreshortened, shading) and closes again
    s.loop = 2.4
    flap(s, 'front', IDS((2, 8)), (64, 110), 0, [(0, 1), (15, 1), (40, .55), (65, .55), (88, 1), (100, 1)], 2.4)


def t_folder_open(s):  # 📂 the papers lift out of the open folder and drop back, its front flaps a little wider and back
    s.loop = 2.4
    mv(s, 'pp', IDS((2, 7)), [(0, 'translateY(0)'), (20, 'translateY(0)'), (40, 'translateY(-8px)'), (60, 'translateY(-8px)'), (80, 'translateY(0)'), (100, 'translateY(0)')], 2.4, 'b')
    flap(s, 'front', IDS((8, 13)), (66, 112), 0, [(0, 1), (30, .8), (70, .8), (90, 1), (100, 1)], 2.4)


def t_cards_box(s, cards):  # 🗂️ 🗃️ flicking through: the cards lift one after the other out of the box, tipping towards the viewer
    s.loop = 2.4
    for k, sel in enumerate(cards):
        a = 6 + 20 * k
        solid3d(s, f'c{k}', sel, [_st(0), _st(a), _st(a + 10, pitch=14, push=1.04, dy=-7), _st(a + 22), _st(100)], 2.4, 'b', shade=.2)


def t_calendar(s, mark):  # 📅 🗓️ today is marked: the red marker lifts off the page at the viewer and presses down again, the calendar tips a little
    s.loop = 2.4
    ob(s, T3((0,), (40, 0, 10, 0, 1.02), (80,), (100,)), 2.4, origin='b')
    solid3d(s, 'mk', mark, [_st(0), _st(15), _st(30, pitch=16, push=1.25, dy=-3), _st(42, push=.92), _st(50, push=1.03), _st(56), _st(100)], 2.4, 'c', 'bd', shade=.2)


def t_tearoff(s):  # 📆 a new day: the page is torn off (it lifts at the bottom towards the viewer, then flies up and away, fading), the next page is beneath
    s.loop = 2.4
    st = kf3d([_st(0), _st(20), _st(38, pitch=55, push=1.06, dy=-2, roll=-4), _st(54, pitch=75, push=1.1, dy=-28, roll=-12), _st(99.9, pitch=75, push=1.1, dy=-28, roll=-12), _st(100)])
    st = st.replace('38%{', '38%{opacity:1;').replace('54%{', '54%{opacity:0;').replace('99.9%{', '99.9%{opacity:0;').replace('100%{', '100%{opacity:1;')
    overlay(s, 'pgc', IDS(2, 3, 4, 11, 12, 13), st, 2.4, (64, 38), clip=(0, 37.5, 128, 128))


def t_chart(s, line):  # 📈 📉 the line of the chart is drawn again from the left, its arrow arriving last; the card tips a little
    s.loop = 2.4
    ob(s, T3((0,), (45, 0, 8, 0, 1.02), (85,), (100,)), 2.4, origin='b')
    wipe(s, 'ln', line, 2.4, 'l', (6, 14, 18, 70), 'bd')


def t_bars(s):  # 📊 the bars grow up from the base one after the other, the card tips a little
    s.loop = 2.4
    ob(s, T3((0,), (45, 0, 8, 0, 1.02), (85,), (100,)), 2.4, origin='b')
    for k, sel in enumerate((IDS((10, 12)), IDS((13, 15)), IDS((16, 18)), IDS((19, 21)))):
        b = s.box(sel)
        a = 16 + 12 * k
        mv(s, f'b{k}', sel, [(0, 'scaleY(1)'), (6, 'scaleY(1)'), (12, 'scaleY(.05)'), (a, 'scaleY(.05)'), (a + 18, 'scaleY(1.04)'), (a + 22, 'scaleY(1)'), (100, 'scaleY(1)')], 2.4, ((b[0] + b[2]) / 2, 104), 'bd')


def t_clipboard(s):  # 📋 the list is ticked off: the ticks are drawn one after the other, the board tips a little
    s.loop = 2.4
    ob(s, T3((0,), (45, 0, 8, 0, 1.02), (85,), (100,)), 2.4, origin='b')
    for k, i in enumerate((9, 13, 17, 21)):
        wipe(s, f't{k}', IDS(i), 2.4, 'l', (4, 10, 14 + 16 * k, 26 + 16 * k), 'bd')


def t_scissors(s):  # ✂️ snip snip: the blades open and close round the screw, the rings opening with them, twice
    s.loop = 1.2
    st = lambda d: [(0, 'rotate(0deg)'), (20, f'rotate({d}deg)'), (40, 'rotate(0deg)'), (60, f'rotate({d}deg)'), (80, 'rotate(0deg)'), (100, 'rotate(0deg)')]  # noqa: E731
    mv(s, 'ba', IDS(2, 3, 4, 7, 8, 10), st(-12), 1.2, (62, 64))
    mv(s, 'bb', IDS(1, 5, 6, 9), st(12), 1.2, (62, 64))


def t_write(s, tip, stops=None, dur=2.4):  # ✏️ ✒️ 🖋️ 🖊️ 🖍️ writing: the tip runs along a line in little loops, the pen tipping in depth as it goes, then lifts back
    s.loop = dur
    ob(s, stops or WRITE(), dur, origin=tip)


def t_memo(s):  # 📝 the pencil writes, and the wavy lines of the memo are written again one after the other
    s.loop = 2.4
    solid3d(s, 'pen', IDS((21, 31)), [_st(0), _st(10, dx=-2, dy=-1, roll=-3, pitch=6), _st(20, dx=1, dy=1), _st(30, dx=-2, dy=-1, roll=-3, pitch=6), _st(40, dx=1, dy=1),
                                     _st(50, dx=-2, dy=-1, roll=-3, pitch=6), _st(60, dx=1, dy=1), _st(70, dx=-2, dy=-1, roll=-3), _st(85, pitch=-8, push=1.03), _st(100)], 2.4, (76, 106), shade=.2)
    for k, i in enumerate((16, 17, 18, 19, 20)):
        wipe(s, f'w{k}', IDS(i), 2.4, 'l', (2, 6, 8 + 13 * k, 20 + 13 * k))


def t_bin(s):  # 🗑️ something is thrown in: the bin takes the knock - it tips back in depth and wobbles to rest
    s.loop = 2.4
    ob(s, T3((0,), (20,), (26, 0, -10, 0, .97, 0, 1), (36, 8, 6, 4), (46, -6, -3, -3), (56, 3, 1, 1), (66,), (100,)), 2.4, origin='b')


def t_dish(s):  # 📡 the dish turns on its stand to find the signal (in depth, its far side shading), the waves pulse out where they are
    s.loop = 2.4
    solid3d(s, 'dish', IDS((5, 8)), T3((0,), (25, 26, 6), (50,), (75, -22, -6), (100,)), 2.4, (60, 72), shade=.35)
    for k, i in enumerate((9, 10)):
        a = 10 + 15 * k
        mv(s, f'wv{k}', IDS(i), [(0, 'opacity:1'), (a, 'opacity:.25'), (a + 15, 'opacity:1'), (a + 50, 'opacity:.25'), (a + 65, 'opacity:1'), (100, 'opacity:1')], 2.4)


def t_telescope(s):  # 🔭 stargazing: the tube pans across the sky on its tripod (turning in depth, tipping up), the tripod stays
    s.loop = 4.8
    solid3d(s, 'tube', IDS((4, 9)), T3((0,), (25, 20, 0, -8), (50, 0, 0, -12, 1.02), (75, -18, 0, 4), (100,)), 4.8, (68, 67), shade=.35)


def t_microscope(s):  # 🔬 focusing: the tube comes down towards the slide and goes back up
    s.loop = 2.4
    mv(s, 'tube', IDS((9, 11)), [(0, 'translateY(0px)'), (15, 'translateY(0px)'), (45, 'translateY(4px)'), (65, 'translateY(4px)'), (90, 'translateY(0px)'), (100, 'translateY(0px)')], 2.4)


def t_mailbox(s, kind):  # 📭 📬 📪 📫 the mailbox: the door swings, the flag is raised or lowered, the letter peeks out
    s.loop = 2.4
    if kind == 'open_low':        # 📭 empty: the door swings up (towards the viewer, foreshortened) and drops open again
        flap(s, 'door', IDS((11, 13)), (28, 84), 0, [(0, 1), (15, 1), (40, .3), (60, .3), (85, 1), (100, 1)], 2.4)
    elif kind == 'open_up':       # 📬 the letter is pulled up out of the box and slips back, the raised flag wags
        mv(s, 'let', IDS((15, 22)), [(0, 'translate(0,0) rotate(0)'), (15, 'translate(0,0) rotate(0)'), (40, 'translate(-2px,-7px) rotate(-8deg)'), (60, 'translate(-2px,-7px) rotate(-8deg)'), (85, 'translate(0,0) rotate(0)'), (100, 'translate(0,0) rotate(0)')], 2.4)
        mv(s, 'flag', IDS(7, 8), [(0, 'rotate(0)'), (10, 'rotate(8deg)'), (20, 'rotate(-6deg)'), (30, 'rotate(4deg)'), (40, 'rotate(0)'), (100, 'rotate(0)')], 2.4, (94, 62))
    elif kind == 'closed_low':    # 📪 the flag is raised up and lowered again
        mv(s, 'flag', IDS(7, 8), [(0, 'rotate(0)'), (15, 'rotate(0)'), (35, 'rotate(-90deg)'), (65, 'rotate(-90deg)'), (85, 'rotate(0)'), (100, 'rotate(0)')], 2.4, (88, 62))
    else:                         # 📫 mail! the raised flag dips and snaps up again, wagging; the box rattles with it
        ob(s, [_st(0), _st(38)] + seg(ring3d(4, 8, 3, 100, 1.02), 38, 58)[1:] + [_st(100)], 2.4, origin='b')
        mv(s, 'flag', IDS(7, 8), [(0, 'rotate(0)'), (15, 'rotate(0)'), (32, 'rotate(15deg)'), (40, 'rotate(15deg)'), (46, 'rotate(-10deg)'), (52, 'rotate(6deg)'), (58, 'rotate(-3deg)'), (64, 'rotate(0)'), (100, 'rotate(0)')], 2.4, (94, 62), 'bd')


def t_newspaper(s):  # 📰 reading: the right page is turned over the fold (it swings round in depth, its back showing), then turned back
    s.loop = 2.4
    page_flip(s, 'pg', IDS((2, 17)), 64, 2.4, [(0, 0), (15, 0), (45, 180), (60, 180), (90, 0), (100, 0)])


def t_rolled(s):  # 🗞️ the rolled paper is tossed: it turns over in depth as it goes up and comes down, landing with a bounce
    s.loop = 2.4
    ob(s, T3((0,), (10, 0, 0, 4, .97, 0, 2), (30, 40, 0, -14, 1.06, 0, -8), (50, 0, 0, -18, 1.02, 0, -4), (65, 0, 0, 0, 1, 0, 1), (74, 0, 0, 2, 1, 0, -1), (82,), (100,)), 2.4, origin='c')


def t_page(s):  # 📄 the folded corner opens out and folds back, the sheet tipping a little towards the viewer
    s.loop = 2.4
    ob(s, T3((0,), (45, 0, 8, 0, 1.02), (85,), (100,)), 2.4, origin='b')
    flap(s, 'corner', IDS(7), (93, 23), 45, [(0, 1), (15, 1), (40, -1), (60, -1), (85, 1), (100, 1)], 2.4, 'bd')
    mv(s, 'sh', IDS(6), [(0, 'opacity:1'), (15, 'opacity:1'), (25, 'opacity:0'), (75, 'opacity:0'), (85, 'opacity:1'), (100, 'opacity:1')], 2.4, 'c', 'bd')


def t_scroll(s):  # 📜 the scroll rolls up (the bottom roller climbs, winding the paper in) and unrolls again
    s.loop = 2.4
    d = -56
    rows = [(0, 0), (15, 0), (45, d), (60, d), (90, 0), (100, 0)]
    mv(s, 'roll', IDS((15, 18)), [(p, f'translateY({num(v)}px)') for p, v in rows], 2.4)
    sid = _sid(s, 'pap')
    tkf(s, f'{sid}r', [(p, f'translateY({num(v)}px)') for p, v in rows])
    s.extra_css += f'.{sid}r{{animation:{A(f"{sid}r", 2.4)}}}'
    s.extra_defs += f'<clipPath id="{sid}c"><rect class="{sid}r" x="0" y="0" width="128" height="106"/></clipPath>'
    g = s.group('pap', IDS((1, 10)), None, 'c')
    g.render = lambda inner: f'<g clip-path="url(#{sid}c)">{inner}</g>'


def t_curl(s):  # 📃 the curled end rolls up the page and unrolls again
    s.loop = 2.4
    d = -26
    rows = [(0, 0), (15, 0), (45, d), (60, d), (90, 0), (100, 0)]
    mv(s, 'roll', IDS((10, 15)), [(p, f'translateY({num(v)}px)') for p, v in rows], 2.4)
    sid = _sid(s, 'pap')
    tkf(s, f'{sid}r', [(p, f'translateY({num(v)}px)') for p, v in rows])
    s.extra_css += f'.{sid}r{{animation:{A(f"{sid}r", 2.4)}}}'
    s.extra_defs += f'<clipPath id="{sid}c"><rect class="{sid}r" x="0" y="0" width="128" height="96"/></clipPath>'
    g = s.group('pap', IDS((1, 9)), None, 'c')
    g.render = lambda inner: f'<g clip-path="url(#{sid}c)">{inner}</g>'


def t_book(s):  # 📓 📔 📕 📗 📘 📙 the cover opens on its spine (it swings round in depth, narrowing and shading) to show the first page, and closes
    s.loop = 2.4
    cov = IDS((11, 30))
    b = s.box(IDS(12))
    hx = 28
    rows = [(0, 0), (15, 0), (40, 72), (65, 72), (90, 0), (100, 0)]
    g = solid3d(s, 'cov', cov, [_st(p, yaw=-a) for p, a in rows], 2.4, (hx, (b[1] + b[3]) / 2), shade=.4)
    y0, y1 = b[1] + 3, b[3] - 3
    lines = ''.join(f'<rect x="38" y="{num(y)}" width="{48 if k % 3 else 34}" height="2" rx="1" fill="#d9d2c0"/>' for k, y in enumerate(range(int(y0) + 14, int(y1) - 10, 9)))
    page = f'<rect x="{hx}" y="{num(y0)}" width="{num(b[2] - hx - 3)}" height="{num(y1 - y0)}" fill="#fbf7ec"/>{lines}'
    with_extra(g, before=page)


def t_open_book(s):  # 📖 reading: the right page turns over the spine (swinging round in depth, its back showing) and back
    s.loop = 2.4
    page_flip(s, 'pg', IDS((9, 15)), 64, 2.4, [(0, 0), (15, 0), (45, 180), (60, 180), (90, 0), (100, 0)])


def t_books(s):  # 📚 a book is pulled out of the pile: the top one slides out towards the viewer (turning, shading) and is pushed back, then the middle one
    s.loop = 2.4
    solid3d(s, 'b3', IDS((23, 33)), [_st(0), _st(10), _st(28, yaw=-14, push=1.05, dx=-8, dy=-2), _st(40, yaw=-14, push=1.05, dx=-8, dy=-2), _st(55), _st(100)], 2.4, 'c', shade=.25)
    solid3d(s, 'b2', IDS((12, 22)), [_st(0), _st(55), _st(70, yaw=12, push=1.04, dx=7), _st(80, yaw=12, push=1.04, dx=7), _st(94), _st(100)], 2.4, 'c', shade=.25)


def t_ballot(s):  # 🗳️ voting: the ballot is pushed down into the slot and vanishes in the box, a new one comes down to the slot; the box turns a little
    s.loop = 2.4
    ob(s, TURN(10, 0), 2.4, origin='b')
    window(s, 'bal', IDS(4, 5), (-10, -30, 138, 63.5), [(0, 'translateY(0px);opacity:1'), (12, 'translateY(0px);opacity:1'), (40, 'translateY(52px);opacity:1'),
                                                       (41, 'translateY(52px);opacity:0'), (55, 'translateY(-14px);opacity:0'), (82, 'translateY(0px);opacity:1'), (100, 'translateY(0px);opacity:1')], 2.4, 'c', 'bd')


def t_cabinet(s):  # 🗄️ the drawers are pulled out towards the viewer one after the other (nearer, larger) and pushed back in
    s.loop = 2.4
    for k, sel in enumerate((IDS((8, 12)), IDS((13, 17)), IDS((18, 22)))):
        a = 6 + 28 * k
        solid3d(s, f'd{k}', sel, [_st(0), _st(a), _st(a + 10, pitch=-8, push=1.08, dy=-1), _st(a + 18, pitch=-8, push=1.08, dy=-1), _st(a + 28), _st(100)], 2.4, 'b', shade=.2)


def t_links(s):  # 🖇️ the lower clip swings on the link like a pendulum, turning in depth as it goes
    s.loop = 2.4
    solid3d(s, 'low', IDS(1, 2, 3, 7, 8, 9), T3((0,), (25, 20, 0, 12), (50,), (75, -20, 0, -12), (100,)), 2.4, (66, 70), shade=0)


R('231a', t_watch)
R('23f0', t_alarm)
R('23f1', t_stopwatch)
R('23f2', t_timer)
R('1f570', t_mantel)
R('1f9ed', t_compass)
R('1f579', t_joystick)
R('1f399', t_studio_mic)
R('1f39a', t_slider)
R('1f39b', t_knobs)
R('1f4fb', t_radio)
R('1f4de', t_receiver)
R('1f4df', t_pager)
R('1f4e0', t_fax)
R('1f50b', t_battery)
R('1f50c', t_plug)
R('1f4bb', t_laptop)
R('1f5a5', t_desktop)
R('1f5a8', t_printer)
R('2328', t_keyboard)
R('1f5b1', t_mouse)
R('1f5b2', t_trackball)
R('1f4bd', t_minidisc)
R('1f4be', t_floppy)
R('1f4bf 1f4c0', t_disc)
R('1f3a5', t_movie_cam)
R('1f39e', t_film)
R('1f4fd', t_projector)
R('1f4fa', t_tv)
R('1f4f7', t_camera)
R('1f4f9', t_video_cam)
R('1f4fc', t_vhs)
R('1f4b3', t_card)
R('1f4e7', t_email)
R('1f4e8', t_incoming)
R('1f4e9', t_env_arrow)
R('1f4e4', t_outbox)
R('1f4e5', t_inbox)
R('1f4ee', t_postbox)
R('1f4c1', t_folder)
R('1f4c2', t_folder_open)
R('1f5c2', lambda s: t_cards_box(s, [IDS(2, 3), IDS(4, 5), IDS(6, 7), IDS(8, 9)]))
R('1f5c3', lambda s: t_cards_box(s, [IDS(2, 3), IDS(4, 5), IDS(6, 7), IDS(8, 9)]))
R('1f4c5', lambda s: t_calendar(s, IDS((30, 32))))
R('1f5d3', lambda s: t_calendar(s, IDS((35, 37))))
R('1f4c6', t_tearoff)
R('1f4c8 1f4c9', lambda s: t_chart(s, IDS((10, 13))))
R('1f4ca', t_bars)
R('1f4cb', t_clipboard)
R('1f4ce', lambda s: ob(s, TT(32, 8), 2.4))
R('1f4cf', lambda s: (ob(s, TT(26, 10), 2.4), gleam(s, 2.4, .45, name='glint', parent='bd')))
R('1f4d0', lambda s: ob(s, TT(34, 8), 2.4, origin='b'))
R('2702', t_scissors)
R('270f', lambda s: t_write(s, (22, 106)))
R('2712', lambda s: t_write(s, (26, 102)))
R('1f58b', lambda s: t_write(s, (20, 108)))
R('1f58a', lambda s: t_write(s, (20, 108)))
R('1f58c', lambda s: t_write(s, (20, 108), [_st(0), _st(15, dx=8, dy=-4, roll=-6, pitch=8), _st(30, dx=-2, dy=1, roll=3), _st(45, dx=8, dy=-4, roll=-6, pitch=8), _st(60, dx=-2, dy=1, roll=3), _st(80, pitch=-8, push=1.03), _st(100)]))
R('1f58d', lambda s: t_write(s, (22, 106), [_st(0), _st(10, dx=3, dy=-4, roll=-4, pitch=6), _st(20, dx=5, dy=2), _st(30, dx=8, dy=-4, roll=-4, pitch=6), _st(40, dx=10, dy=2), _st(50, dx=13, dy=-4, roll=-4, pitch=6), _st(60, dx=13, dy=0), _st(82, pitch=-8, push=1.03), _st(100)]))
R('1f4dd', t_memo)
R('1f5d1', t_bin)
R('1f4e1', t_dish)
R('1f52d', t_telescope)
R('1f52c', t_microscope)
R('1f4ed', lambda s: t_mailbox(s, 'open_low'))
R('1f4ec', lambda s: t_mailbox(s, 'open_up'))
R('1f4ea', lambda s: t_mailbox(s, 'closed_low'))
R('1f4eb', lambda s: t_mailbox(s, 'closed_up'))
R('1f4f0', t_newspaper)
R('1f5de', t_rolled)
R('1f4c4', t_page)
R('1f4dc', t_scroll)
R('1f4c3', t_curl)
R('1f4d3 1f4d4 1f4d5 1f4d7 1f4d8 1f4d9', t_book)
R('1f4d6', t_open_book)
R('1f4da', t_books)
R('1f5f3', t_ballot)
R('1f5c4', t_cabinet)
R('1f587', t_links)


# ---------------------------------------------------------------- the review: Symbols

P3DESC = {}


def RS(codes, fn, desc):
    """Register a recipe for these codes with the words for the review list."""
    for c in codes.split():
        RICH[c] = fn
        P3DESC[c] = desc


def _smooth(u):
    return u * u * (3 - 2 * u)


def COIN(a=0, b=45, deg=360, push=1.06, n=24, pitch=0):
    """A whole turn round the upright axis (a coin, a token, an extruded sign spinning), eased in and out between a and b
    percent (sampled finely: run it with linear timing)."""
    out = [_st(0)] if a > 0 else []
    for i in range(n + 1):
        u = i / n
        out.append(_st(a + (b - a) * _smooth(u), yaw=deg * u, pitch=pitch * math.sin(math.pi * u), push=1 + (push - 1) * math.sin(math.pi * u)))
    if b < 100:
        out.append(_st(100))
    return out


def FLIP(a=0, b=45, deg=360, push=1.05, n=24):
    """A whole turn round the crosswise axis (a bar rolling over, a ribbon twisting), eased, sampled finely."""
    out = [_st(0)] if a > 0 else []
    for i in range(n + 1):
        u = i / n
        out.append(_st(a + (b - a) * _smooth(u), pitch=deg * u, push=1 + (push - 1) * math.sin(math.pi * u)))
    if b < 100:
        out.append(_st(100))
    return out


def WOBBLE(amp=14, a=0, b=100, turns=1, n=24, push=1.03):
    """The tile tips round in a circle (its edge coming nearer all the way round), the tipping growing and dying away."""
    out = []
    for i in range(n + 1):
        u = i / n
        k = amp * math.sin(math.pi * u)
        ph = 2 * math.pi * turns * u
        out.append(_st(a + (b - a) * u, yaw=k * math.sin(ph), pitch=k * (1 - math.cos(ph)) / 2 * 1.4 - k * .2, push=1 + (push - 1) * math.sin(math.pi * u)))
    if b < 100:
        out.append(_st(100))
    return out


def _tile(s):
    """A sign tile: the tile's own parts (up to its last 'button' part) and the glyph's parts after them."""
    last = max((lf.i for lf in s.leaves if 'button' in lf.classes), default=-1)
    return [lf.i for lf in s.leaves if lf.i <= last], [lf.i for lf in s.leaves if lf.i > last]


def _gl(s, gl):
    """A glyph's drop shadow (its first part, drawn lower) and the glyph itself."""
    if len(gl) >= 2 and s.leaves[gl[0]].box and s.leaves[gl[1]].box and s.leaves[gl[0]].box[3] > s.leaves[gl[1]].box[3] + 1:
        return [gl[0]], gl[1:]
    return [], gl


def _ctr(s, ids):
    b = s.box(IDS(*ids))
    return ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)


def g3(s, name, ids, stops, dur, origin='c', parent='bd', shade=0, timing='ease-in-out'):
    """A part moving in depth (kf3d stops) inside the whole."""
    return solid3d(s, name, IDS(*ids), stops, dur, origin, parent, timing, shade=shade)


def lift(s, ids, stops, dur=2.4, parent='bd', timing='ease-in-out', shade=0, base=False):
    """The glyph moves in depth off its tile (kf3d stops), its drop shadow following less (it stays on the tile): the
    gap between them shows the height."""
    sh, top = _gl(s, ids)

    def org(x):
        c = _ctr(s, x)
        return (c[0], s.box(IDS(*x))[3] - 4) if base else c
    g3(s, 'gt', top, stops, dur, org(top), parent, shade, timing)
    if sh:
        half = [(st[0], st[1], st[2], st[3], 1 + (st[4] - 1) * .45, st[5] * .5, st[6] * .3 + (st[4] - 1) * 8)
                for st in [_full(x) for x in stops]]
        g3(s, 'gs', sh, half, dur, org(sh), parent, 0, timing)


def gspin(s, ids, stops, dur=2.4, parent='bd', timing='ease-in-out', piv=None):
    """The glyph turns in its own plane (stops [(pct, deg)]), its shadow turning round its own middle (it stays below)."""
    sh, top = _gl(s, ids)
    c = piv or _ctr(s, top)
    spin(s, 'gt', IDS(*top), dur, c, parent, stops=stops, timing=timing)
    if sh:
        cs = _ctr(s, sh)
        spin(s, 'gs', IDS(*sh), dur, (c[0] + cs[0] - _ctr(s, top)[0], c[1] + cs[1] - _ctr(s, top)[1]), parent, stops=stops, timing=timing)


def LIFTS(at=(15,), push=1.14, dy=-3, hold=18, up=10, pitch=0):
    """The glyph rising off the tile at these moments, holding, settling."""
    out = [_st(0)]
    for a in at:
        out += [_st(a), _st(a + up, pitch=pitch, push=push, dy=dy), _st(a + up + hold, pitch=pitch, push=push, dy=dy), _st(a + up + hold + 10, push=.98), _st(a + up + hold + 16)]
    return out + [_st(100)]


def THRUST(ux, uy, at=(12, 52), d=7, push=1.08):
    """Pushing in a direction (ux, uy): drawn back a little, then thrust out, nearer, and back."""
    out = [_st(0)]
    for a in at:
        out += [_st(a, push=.98, dx=-2 * ux, dy=-2 * uy), _st(a + 12, push=push, dx=d * ux, dy=d * uy), _st(a + 26)]
    return out + [_st(100)]


def TIPTO(ux, uy, at=(12, 52), k=10, push=1.02):
    """The tile leaning with a thrust (round its axes, towards the direction)."""
    out = [_st(0)]
    for a in at:
        out += [_st(a), _st(a + 12, yaw=-k * ux, pitch=k * uy, push=push), _st(a + 26)]
    return out + [_st(100)]


def split_regions(s, name, sel, regions, dur, parent=None):
    """split_parts with regions given as a box or a path's d (a piece next to another part of the same shape)."""
    sid = f'{name}_{s.name.replace("-", "_")}'
    def shape(r):
        return r if isinstance(r, str) else f'M{num(r[0])} {num(r[1])}V{num(r[3])}H{num(r[2])}V{num(r[1])}Z'
    defs = f'<clipPath id="{sid}b"><path clip-rule="evenodd" d="M-64 -64H192V192H-64Z' + ''.join(shape(r) for r, _, _ in regions) + '"/></clipPath>'
    css = ''
    for k, (r, (px, py), kf) in enumerate(regions):
        defs += f'<clipPath id="{sid}c{k}"><path d="{shape(r)}"/></clipPath>'
        s.kf(f'{sid}k{k}', kf)
        css += f'.{sid}k{k}{{transform-box:view-box;transform-origin:{num(px)}px {num(py)}px;animation:{A(f"{sid}k{k}", dur, "linear" if kf.count("%") > 12 else "ease-in-out")}}}'
    s.extra_defs += defs
    s.extra_css += css

    def render(inner):
        out = f'<defs><g id="{sid}">{inner}</g></defs><g clip-path="url(#{sid}b)"><use href="#{sid}"/></g>'
        for k in range(len(regions)):
            out += f'<g class="{sid}k{k}"><g clip-path="url(#{sid}c{k})"><use href="#{sid}"/></g></g>'
        return out
    g = s.group(name, sel, None, 'c', parent)
    g.render = render
    return g


def k3(stops):
    """kf3d keyframes as a string (for split regions)."""
    return kf3d([_full(x) for x in stops])


# --- families

def s_keycap(s):  # pressed: the key sinks into its socket and springs back, twice, the keycap tipping a little towards the viewer
    s.loop = 2.4
    ob(s, T3((0,), (12, 0, 6, 0, 1.0), (24,), (40, 0, 6), (52,), (100,)), 2.4, origin='c', shade=.2)
    n = len(s.leaves) - 1
    g3(s, 'key', [(1, n)], T3((0,), (8,), (12, 0, -4, 0, .975, 0, 3.6), (18,), (36,), (40, 0, -4, 0, .975, 0, 3.6), (46,), (100,)), 2.4, (64, 118))


def s_zodiac(s):  # the tile tips round in a circle in depth (its edge coming nearer all the way round) and the sign rises off it
    s.loop = 4.8
    t, g = _tile(s)
    ob(s, WOBBLE(14, 0, 60), 4.8, origin='c', timing='linear')
    lift(s, g, LIFTS((55,), 1.12, -3, 20), 4.8)


def s_arrow(ux, uy, desc=None):
    def fn(s):
        s.loop = 2.4
        t, g = _tile(s)
        ob(s, TIPTO(ux, uy), 2.4)
        lift(s, g, THRUST(ux, uy), 2.4)
    return fn


def s_stretch(horizontal):
    def fn(s):  # the double arrow pushes out both ways (it stretches, nearer) and back, twice
        s.loop = 2.4
        t, g = _tile(s)
        ob(s, T3((0,), (20, 0, 0, 0, 1.03), (40,), (60, 0, 0, 0, 1.03), (80,), (100,)), 2.4)
        f = 'scaleX' if horizontal else 'scaleY'
        sh, top = _gl(s, g)
        for nm, ids in (('gt', top), ('gs', sh)):
            if ids:
                mv(s, nm, IDS(*ids), [(0, f'{f}(1)'), (8, f'{f}(.95)'), (20, f'{f}(1.12)'), (34, f'{f}(1)'), (48, f'{f}(.95)'), (60, f'{f}(1.12)'), (74, f'{f}(1)'), (100, f'{f}(1)')],
                   2.4, _ctr(s, ids), 'bd')
    return fn


def s_turn_arrows(cw):
    def fn(s):  # the arrows go round (the glyph turns a whole turn in its plane) while the tile tips in depth
        s.loop = 2.4
        t, g = _tile(s)
        ob(s, T3((0,), (25, 0, 10, 0, 1.03), (50,), (100,)), 2.4)
        gspin(s, g, [(0, 0), (8, 0), (55, 360 if cw else -360), (100, 360 if cw else -360)], 2.4)
    return fn


def s_word_arrow(box, ux, uy, both=False):
    def fn(s):  # the arrow under the word pushes the way it points (nearer), twice; the word stays
        s.loop = 2.4
        t, g = _tile(s)
        ob(s, TIPTO(ux, uy, k=7), 2.4)
        if both:
            kf = '0%,40%,74%,100%{transform:scaleX(1)}8%,48%{transform:scaleX(.94)}22%,62%{transform:scaleX(1.12)}'
        else:
            kf = k3(THRUST(ux, uy, d=6))
        c = ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2)
        split_regions(s, 'arw', IDS(*g), [(box, c, kf)], 2.4, 'bd')
    return fn


def s_press(glyph=None):
    def fn(s):  # the button is pressed: it goes in, away from the viewer, and springs back, the symbol on it with it
        s.loop = 2.4
        t, g = _tile(s)
        ob(s, PRESS(.92, -12, 20) + [], 2.4)
        if glyph:
            glyph(s, g)
    return fn


def s_label(at=(15,), push=1.14):
    def fn(s):  # the label rises off the tile towards the viewer (its shadow stays on the tile), holds and settles; the tile tips back a little
        s.loop = 2.4
        t, g = _tile(s)
        ob(s, T3((0,), (at[0] + 10, 0, -8, 0, .99), (at[0] + 38, 0, -8, 0, .99), (at[0] + 52,), (100,)), 2.4)
        lift(s, g, LIFTS(at, push, -3, 18), 2.4)
    return fn


def s_stamp(s):  # stamped like a seal: the tile lifts at the viewer, tips, and stamps down (pressed in), the sign lifting off it as it lands
    s.loop = 2.4
    t, g = _tile(s)
    ob(s, T3((0,), (18, 0, 16, 0, 1.1, 0, -3), (30, 0, 0, 0, .93, 0, 1), (38, 0, -4, 0, 1.02), (46,), (100,)), 2.4)
    lift(s, g, LIFTS((34,), 1.1, -2, 16, 8), 2.4)


def slab_spin(s, dur=2.4, a=5, b=50, depth=None, n=14, push=1.05, steps=36, sel=None, parent=None, turns=1, axis='y'):
    """A flat solid (a tile, a token, a gem) turning a whole turn round its upright axis WITH ITS THICKNESS: drawn as
    its front face, its back face `depth` behind it and, between them, n layers of its silhouette a shade darker (the
    side of the slab). As it turns (eased between a% and b%) each layer slides across by its depth times the sine of
    the turn and narrows with the cosine; the face towards the viewer is the one shown (front, then back), darkening
    as it turns away, and edge on the dark side remains - never a sheet of paper vanishing into a line."""
    s.loop = dur
    sel = sel or NOT(GROUND)
    b_ = s.box(sel)
    cx, cy = (b_[0] + b_[2]) / 2, (b_[1] + b_[3]) / 2
    depth = depth or max(2.4, .08 * (b_[2] - b_[0] if axis == 'y' else b_[3] - b_[1] + 30))          # the thickness follows the size (a small square, a thin slab)
    push = max(1.0, min(push, 126 / max(1.0, b_[2] - b_[0], b_[3] - b_[1])))     # coming nearer only as far as the tile allows
    sid = f'slab_{s.name.replace("-", "_")}'
    s.extra_defs += (f'<filter id="{sid}f" color-interpolation-filters="sRGB"><feComponentTransfer><feFuncR type="linear" slope=".5"/>'
                     f'<feFuncG type="linear" slope=".5"/><feFuncB type="linear" slope=".5"/></feComponentTransfer></filter>')
    pts = []
    for i in range(steps + 1):
        u = i / steps
        pts.append((a + (b - a) * u, math.radians(360 * turns * _smooth(u)), 1 + (push - 1) * math.sin(math.pi * u)))
    rest = (lambda p: f'{num(round(p, 3))}%')

    def kf(name, z, face=None, side=False):
        body = '0%{transform:translate(0,0) scale(1,1)' + (';opacity:' + ('1' if face != 'back' else '0') if face else '') + \
               (';filter:brightness(1)' if face else '') + '}'
        for p, th, k in pts:
            c, sn = math.cos(th), math.sin(th)
            sx = c if not side else (math.copysign(max(abs(c), .05), c) if c else .05)
            if axis == 'x':                    # rolling over on its long (level) axis: the same, upright
                body += f'{rest(p)}{{transform:translateY({num(round(z * sn * k, 3))}px) scale({num(round(k, 4))},{num(round(sx * k, 4))})'
            else:
                body += f'{rest(p)}{{transform:translateX({num(round(z * sn * k, 3))}px) scale({num(round(sx * k, 4))},{num(round(k, 4))})'
            if face:
                vis = (c > 0) if face == 'front' else (c < 0)
                body += f';opacity:{1 if vis else 0};filter:brightness({num(round(1 - .28 * abs(sn), 3))})'
            body += '}'
        body += '100%{transform:translate(0,0) scale(1,1)' + (';opacity:' + ('1' if face != 'back' else '0') if face else '') + \
                (';filter:brightness(1)' if face else '') + '}'
        s.kf(name, body)
        s.extra_css += f'.{name}{{transform-origin:{num(cx)}px {num(cy)}px;animation:{A(name, dur, "linear")}}}'

    for k in range(n):
        kf(f'{sid}s{k}', -depth * (k + .5) / n, side=True)
    kf(f'{sid}bk', -depth, 'back')
    kf(f'{sid}fr', 0.0, 'front')

    def render(inner):
        out = f'<defs><g id="{sid}">{inner}</g></defs>'
        out += ''.join(f'<use class="{sid}s{k}" href="#{sid}" filter="url(#{sid}f)"/>' for k in range(n))
        return out + f'<use class="{sid}bk" href="#{sid}"/><use class="{sid}fr" href="#{sid}"/>'
    g = s.group('slab', sel, None, 'c', parent)
    g.render = render
    return g


def s_coin_tile(s):  # the tile turns round on itself like a token (a whole turn round its upright axis, its far side shading)
    s.loop = 2.4
    ob(s, COIN(5, 50), 2.4, timing='linear', shade=.35)


def s_coin(push=1.06, origin='c'):
    def fn(s):  # the solid sign spins round its upright axis like a coin, coming a little nearer, its far side shading
        s.loop = 2.4
        ob(s, COIN(5, 50, push=push), 2.4, origin=origin, timing='linear', shade=.38)
    return fn


def s_glyph_coin(s):  # the emblem turns round on its tile like a medallion (a whole turn in depth, shading), the tile tipping with it
    s.loop = 2.4
    t, g = _tile(s)
    ob(s, T3((0,), (28, 0, 8, 0, 1.02), (55,), (100,)), 2.4)
    sh, top = _gl(s, g)                        # the emblem turns with its thickness (the first: a paper-thin turn, rejected 2026-12-10)
    slab_spin(s, sel=IDS(*top), parent='bd', push=1.06)


def s_ball(s):  # the ball hops towards the viewer: a crouch, up and nearer, down with a squash
    s.loop = 2.4
    ob(s, HOP(6, 1.1, 0, 30), 2.4, origin='b')


def s_no(s):  # "no!": the sign shakes its head, turning quickly each way in depth, then holds still
    s.loop = 2.4
    ob(s, SHAKE(30, 4, 50), 2.4, origin='c', shade=.35)


def s_trefoil(s):  # warning: the tile tips towards the viewer and the trefoil turns (a third of a turn, its blades back where they were)
    s.loop = 2.4
    t, g = _tile(s)
    ob(s, T3((0,), (20, 0, 14, 0, 1.06), (60, 0, 14, 0, 1.06), (80,), (100,)), 2.4)
    gspin(s, g, [(0, 0), (15, 0), (75, 120), (100, 120)], 2.4)


# --- single symbols

def s_bell(s):  # ding dong: the bell swings on its loop, tipping each way in depth, the clapper swinging the other way and striking
    s.loop = 2.4
    st = [_st(0), _st(14, yaw=10, roll=14), _st(32, yaw=-10, roll=-14), _st(50, yaw=8, roll=10), _st(66, yaw=-5, roll=-6), _st(80), _st(100)]
    solid3d(s, 'bell', IDS((1, 12)), st, 2.4, (64, 14), shade=.32)
    mv(s, 'clap', IDS(8, 9, 10), [(0, 'rotate(0deg)'), (10, 'rotate(-16deg)'), (18, 'rotate(6deg)'), (28, 'rotate(16deg)'), (36, 'rotate(-6deg)'), (46, 'rotate(-12deg)'),
                                  (54, 'rotate(4deg)'), (64, 'rotate(8deg)'), (74, 'rotate(-3deg)'), (84, 'rotate(0deg)'), (100, 'rotate(0deg)')], 2.4, (64, 98), 'bell')


def s_bell_off(s):  # silenced: the bell tries to swing but only quivers in depth, the clapper still; the slash holds it
    s.loop = 2.4
    solid3d(s, 'bell', IDS((1, 12)), [_st(0), _st(10, yaw=5, roll=4), _st(20, yaw=-5, roll=-4), _st(30, yaw=3, roll=2), _st(40), _st(100)], 2.4, (64, 14), shade=.3)
    mv(s, 'sl', IDS((13, 15)), [(0, 'scale(1)'), (35, 'scale(1)'), (45, 'scale(1.06)'), (58, 'scale(1)'), (100, 'scale(1)')], 2.4, (64, 64))


def s_speaker(waves):
    def fn(s):  # sound: the speaker cone thumps out at the viewer to the beat, the sound waves pulsing out one after another, in place
        s.loop = 1.2
        solid3d(s, 'spk', IDS((1, 11)), [_st(0), _st(12, yaw=-8, push=1.06), _st(30), _st(52, yaw=-8, push=1.06), _st(70), _st(100)], 1.2, (36, 64), shade=.25)
        for k, ids in enumerate(waves):
            a = 10 + 14 * k
            mv(s, f'w{k}', IDS(*ids), [(0, 'opacity:1;transform:scale(1)'), (a, 'opacity:1;transform:scale(1)'), (a + 12, 'opacity:.35;transform:scale(1.08)'),
                                       (a + 30, 'opacity:1;transform:scale(1)'), (100, 'opacity:1;transform:scale(1)')], 1.2, (40, 64))
    return fn


def s_muted(s):  # muted: the speaker thumps but no sound comes, the red cross pops out at the viewer and shakes "no"
    s.loop = 2.4
    solid3d(s, 'spk', IDS((1, 11)), [_st(0), _st(10, yaw=-8, push=1.06), _st(22), _st(100)], 2.4, (36, 64), shade=.25)
    solid3d(s, 'x', IDS((12, 15)), [_st(0), _st(25), _st(35, push=1.18), _st(43, yaw=24, push=1.1), _st(51, yaw=-20, push=1.1), _st(59, yaw=10, push=1.05), _st(70), _st(100)],
            2.4, (98, 66), shade=.3)


def s_megaphone(s):  # an announcement: the loudspeaker rattles in depth as it blares, its mouth thrust towards the listeners, twice
    s.loop = 2.4
    ob(s, [_st(0)] + seg(ring3d(6, 10, 4, 100, 1.06), 8, 40)[1:] + seg(ring3d(6, 10, 4, 100, 1.06), 52, 84)[1:] + [_st(100)], 2.4, origin=(40, 100))


def s_atm(s):  # cash: the card goes into the slot (away from the viewer, tipping in, smaller) and comes back out
    s.loop = 2.4
    t, g = _tile(s)
    ob(s, T3((0,), (30, 0, 6), (60, 0, 6), (80,), (100,)), 2.4)
    kf = k3([_st(0), _st(10), _st(32, pitch=68, push=.72, dy=-16), _st(52, pitch=68, push=.72, dy=-16), _st(72, push=1.03), _st(80), _st(100)])
    split_regions(s, 'card', IDS(*g), [((24, 56, 104, 106), (64, 60), kf)], 2.4, 'bd')


def s_radio(s):  # the radio button is pressed: its dot sinks in and springs back, the tile tipping with it
    s.loop = 2.4
    ob(s, PRESS(.95, -8, 20), 2.4)
    g3(s, 'dot', [(7, 10)], T3((0,), (18,), (26, 0, 0, 0, .8), (40, 0, 0, 0, 1.06), (50,), (100,)), 2.4, (64, 61))


def s_sqbtn(inner):
    def fn(s):  # the square button is pressed: its inner square sinks in (smaller, away) and springs back, the tile tipping with it
        s.loop = 2.4
        ob(s, PRESS(.95, -8, 20), 2.4)
        g3(s, 'in', inner, T3((0,), (18,), (26, 0, 0, 0, .88), (40, 0, 0, 0, 1.04), (50,), (100,)), 2.4, _ctr(s, inner))
    return fn


def s_check_box(s):  # ticked: the tick lifts off the box and is drawn on again from its short stroke to its long one, the box pressed as it lands
    s.loop = 2.4
    ob(s, T3((0,), (52,), (60, 0, -8, 0, .96), (70,), (100,)), 2.4)
    wipe(s, 'tick', IDS(7, 8), 2.4, 'l', (8, 18, 22, 55), 'bd', erase='fade')


def s_tick_tile(s):  # done: the cross is stamped on again: it lifts off at the viewer and stamps down, the tile pressed under it
    s.loop = 2.4
    t, g = _tile(s)
    ob(s, T3((0,), (30,), (38, 0, -10, 0, .93), (48,), (100,)), 2.4)
    lift(s, g, [_st(0), _st(10), _st(26, pitch=14, push=1.25, dy=-4), _st(36, push=.97), _st(44), _st(100)], 2.4)


def s_cross_pop(s):  # wrong!: the cross shakes "no", turning each way in depth, and comes out at the viewer
    s.loop = 2.4
    ob(s, [_st(0), _st(10, push=1.12), _st(20, yaw=26, push=1.1), _st(30, yaw=-22, push=1.1), _st(40, yaw=12, push=1.05), _st(50), _st(100)], 2.4, shade=.35)


def s_plus(deg):
    def fn(s):  # the sign comes out at the viewer and turns in its plane (back to where it was), settling back
        s.loop = 2.4
        ob(s, [_st(0), _st(10, push=1.04)] + [_st(10 + 4 * k, roll=deg * k / 10, pitch=10 * math.sin(math.pi * k / 10), push=1.04 + .1 * math.sin(math.pi * k / 10)) for k in range(1, 11)]
           + [_st(56, roll=deg), _st(100, roll=deg)], 2.4, timing='linear', shade=.35)
    return fn


def s_flip(s):  # the bar rolls over on its long axis (a whole turn in depth, its far side shading), coming a little nearer
    s.loop = 2.4
    slab_spin(s, axis='x')          # with its thickness (the first: paper-thin, rejected 2026-12-10)


def s_infinity(s):  # endless: the loop rocks round in depth, one end coming nearer and then the other, never stopping
    s.loop = 2.4
    ob(s, [_st(100 * k / 16, yaw=50 * math.sin(2 * math.pi * k / 16), pitch=14 * math.sin(4 * math.pi * k / 16), push=1 + .04 * math.sin(math.pi * k / 8) ** 2) for k in range(17)],
       2.4, timing='linear', shade=.38)


def s_question(s):  # puzzled: the question mark tips its head to one side and the other, turning in depth
    s.loop = 2.4
    ob(s, [_st(0), _st(20, yaw=22, roll=12, push=1.03), _st(40, yaw=22, roll=12, push=1.03), _st(60, yaw=-20, roll=-10, push=1.03), _st(80, yaw=-20, roll=-10, push=1.03), _st(100)], 2.4,
       origin='b', shade=.35)


def s_exclaim(s):  # watch out!: the exclamation mark jolts out at the viewer, twice, and settles
    s.loop = 2.4
    ob(s, [_st(0), _st(8, pitch=-8, push=.95), _st(16, pitch=12, push=1.18), _st(26), _st(34, pitch=-8, push=.95), _st(42, pitch=12, push=1.18), _st(54), _st(100)], 2.4,
       origin='b', shade=.35)


def s_dollar(s):  # money: the dollar sign spins round like a coin tossed (two quick turns in depth), catching the light
    s.loop = 2.4
    slab_spin(s, a=5, b=55, turns=2, push=1.06)     # two turns, with its thickness (the first: paper-thin, rejected 2026-12-10)


def s_exchange(s):  # exchanging: the dollar and the euro swap places - one passing in front, nearer, the other behind, farther - and swap back; the arrow stretches both ways
    s.loop = 4.8
    mv(s, 'usd', IDS((0, 5)), [(0, 'translate(0px,0px) scale(1)'), (10, 'translate(0px,0px) scale(1)'), (25, 'translate(24px,0px) scale(.8)'),
                              (40, 'translate(48px,4px) scale(1)'), (55, 'translate(48px,4px) scale(1)'), (70, 'translate(24px,2px) scale(1.18)'), (85, 'translate(0px,0px) scale(1)'), (100, 'translate(0px,0px) scale(1)')], 4.8, (36, 48))
    mv(s, 'eur', IDS((6, 11)), [(0, 'translate(0px,0px) scale(1)'), (10, 'translate(0px,0px) scale(1)'), (25, 'translate(-24px,0px) scale(1.18)'),
                               (40, 'translate(-50px,-4px) scale(1)'), (55, 'translate(-50px,-4px) scale(1)'), (70, 'translate(-24px,-2px) scale(.8)'), (85, 'translate(0px,0px) scale(1)'), (100, 'translate(0px,0px) scale(1)')], 4.8, (88, 46))
    mv(s, 'arr', IDS((12, 17)), [(0, 'scaleX(1)'), (14, 'scaleX(1)'), (25, 'scaleX(1.1)'), (36, 'scaleX(1)'), (60, 'scaleX(1)'), (70, 'scaleX(1.1)'), (80, 'scaleX(1)'), (100, 'scaleX(1)')], 4.8, (64, 105))


def s_recycle(s):  # recycling: the three arrows chase round (a third of a turn, each where the next one was), the sign tipping in depth
    s.loop = 2.4
    ob(s, T3((0,), (30, 0, 12, 0, 1.03), (60,), (100,)), 2.4, shade=.3)
    c1 = _ctr(s, [(1, 5)])
    spin(s, 'arr', IDS((1, 5)), 2.4, c1, 'bd', stops=[(0, 0), (10, 0), (65, 120), (100, 120)], timing='ease-in-out')
    c0 = _ctr(s, [0])
    spin(s, 'sh', IDS(0), 2.4, c0, 'bd', stops=[(0, 0), (10, 0), (65, 120), (100, 120)], timing='ease-in-out')


def s_trident(s):  # the trident thrusts at the viewer (tipping forward, nearer), twice, and draws back
    s.loop = 2.4
    ob(s, [_st(0), _st(10, pitch=-10, push=.95, dy=3), _st(20, pitch=16, push=1.15, dy=-4), _st(32), _st(44, pitch=-10, push=.95, dy=3), _st(54, pitch=16, push=1.15, dy=-4), _st(66), _st(100)],
       2.4, origin='b', shade=.35)


def s_badge(s):  # the name badge is held up and turned to show it, each way in depth, its far side shading
    s.loop = 2.4
    ob(s, TURN(30, 6, 1, 1.04), 2.4, origin='c', shade=.35)


def s_beginner(s):  # the beginner's mark folds a little on its middle crease (both halves turning in depth towards each other) and opens flat again
    s.loop = 2.4
    solid3d(s, 'l', IDS((0, 5)), [_st(0), _st(15), _st(40, yaw=38), _st(60, yaw=38), _st(85), _st(100)], 2.4, (62, 64), shade=.4)
    solid3d(s, 'r', IDS((6, 11)), [_st(0), _st(15), _st(40, yaw=-38), _st(60, yaw=-38), _st(85), _st(100)], 2.4, (66, 64), shade=.4)


def s_loop3d(s):  # the loop turns round in depth: a whole turn with the tube's thickness (the first: paper-thin, rejected 2026-12-10)
    slab_spin(s, b=55, depth=9)


def s_wavy(s):  # the wavy ribbon twists over on its long axis (a whole turn in depth): its waves roll through
    s.loop = 2.4
    slab_spin(s, a=0, b=100, axis='x', depth=6)   # with its thickness (the first: paper-thin, rejected 2026-12-10)


def s_part_mark(s):  # the mark is sung again: drawn on from its start to its end, the tile-less line tipping towards the viewer
    s.loop = 2.4
    ob(s, T3((0,), (40, 0, 10, 0, 1.03), (80,), (100,)), 2.4, shade=.3)
    wipe(s, 'ln', ALL, 2.4, 'l', (6, 16, 20, 62), 'bd')


def s_twinkle(deg, push=1.12):
    def fn(s):  # it twinkles: the star turns in its plane (back to the same look) and swells at the viewer, the tile tipping
        s.loop = 2.4
        t, g = _tile(s)
        ob(s, T3((0,), (25, 0, 10, 0, 1.03), (50,), (100,)), 2.4)
        sh, top = _gl(s, g)
        c = _ctr(s, top)
        tkf(s, 'tw', [(0, 'rotate(0deg) scale(1)'), (10, 'rotate(0deg) scale(1)'), (35, f'rotate({deg / 2}deg) scale({push})'), (60, f'rotate({deg}deg) scale(1)'), (100, f'rotate({deg}deg) scale(1)')])
        s.group('tw', IDS(*top), A('tw', 2.4), c, 'bd')
        if sh:
            cs = _ctr(s, sh)
            tkf(s, 'tws', [(0, 'rotate(0deg)'), (10, 'rotate(0deg)'), (60, f'rotate({deg}deg)'), (100, f'rotate({deg}deg)')])
            s.group('tws', IDS(*sh), A('tws', 2.4), cs, 'bd')
    return fn


def s_stop(s):  # STOP!: the sign is thrust out at the viewer on its post (tipping forward, nearer), held, and back
    s.loop = 2.4
    ob(s, [_st(0), _st(10, pitch=-8, push=.97), _st(22, pitch=16, push=1.08), _st(50, pitch=16, push=1.08), _st(64, pitch=-4), _st(74), _st(100)], 2.4, origin='b', shade=.35)


def s_staff(s):  # the staff turns round on its own axis (a whole turn in depth), the snake winding round with it
    s.loop = 2.4
    ob(s, [_st(0), _st(25, yaw=32, roll=3, push=1.03), _st(50), _st(75, yaw=-32, roll=-3, push=1.03), _st(100)], 2.4, origin='b', shade=.3)   # a round staff turns each way (the first: a whole turn, paper-thin edge on, rejected 2026-12-10)


def s_elevator(s):  # the lift arrives: the up button lights, the floor light slides along, the doors slide open into the frame (the lit car behind) and close
    s.loop = 4.8
    sid = _sid(s, 'car')
    s.extra_defs += (f'<linearGradient id="{sid}g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6dc"/><stop offset=".75" stop-color="#d9c9a4"/>'
                     f'<stop offset="1" stop-color="#9c8a68"/></linearGradient>')
    car = (f'<rect x="16" y="18" width="70" height="100" fill="url(#{sid}g)"/><rect x="16" y="104" width="70" height="14" fill="#7b6a4f" opacity=".55"/>'
           f'<rect x="22" y="22" width="58" height="6" rx="2" fill="#fffbe9" opacity=".9"/>')
    win = (16, 18, 86, 118)
    st_l = [(0, 'translateX(0px)'), (40, 'translateX(0px)'), (55, 'translateX(-33px)'), (75, 'translateX(-33px)'), (90, 'translateX(0px)'), (100, 'translateX(0px)')]
    st_r = [(p, c.replace('-33', '33')) for p, c in st_l]
    g = window(s, 'dl', IDS(2, 3, 6), win, st_l, 4.8)
    with_extra(g, before=car)
    window(s, 'dr', IDS(4, 5), win, st_r, 4.8)
    mv(s, 'ind', IDS(8), [(0, 'translateX(0px)'), (10, 'translateX(0px)'), (18, 'translateX(-20px)'), (36, 'translateX(0px)'), (100, 'translateX(0px)')], 4.8)
    mv(s, 'up', IDS(10, 11), [(0, 'scale(1)'), (4, 'scale(1)'), (8, 'scale(.8)'), (12, 'scale(1.12)'), (36, 'scale(1.12)'), (42, 'scale(1)'), (100, 'scale(1)')], 4.8, (103, 56))


def s_hang_sign(s):  # the sign hangs on its nail and swings, turning a little in depth as it goes, then comes to rest
    s.loop = 2.4
    ob(s, [_st(0), _st(15, yaw=14, roll=7), _st(35, yaw=-12, roll=-6), _st(55, yaw=7, roll=3), _st(72, yaw=-3, roll=-1), _st(85), _st(100)], 2.4, origin=(64, 6), shade=.3)


def s_baby(s):  # the baby on the sign blinks and tips its head one way and the other, the sign turning a little in depth
    s.loop = 2.4
    ob(s, T3((0,), (30, 12, 0, 0, 1.02), (60, -12, 0, 0, 1.02), (85,), (100,)), 2.4)
    g3(s, 'head', [(5, 12)], T3((0,), (30, 0, 0, 8), (60, 0, 0, -8), (85,), (100,)), 2.4, (64, 96))
    for k, ids in enumerate(((7,), (8,))):
        c = _ctr(s, ids)
        mv(s, f'e{k}', IDS(*ids), [(0, 'scaleY(1)'), (40, 'scaleY(1)'), (43, 'scaleY(.1)'), (47, 'scaleY(1)'), (100, 'scaleY(1)')], 2.4, c, 'head')


def s_glyph_region(regions, tile=None, desc=None):
    def fn(s):  # a piece of the symbol does its own action (see the list), the tile tipping a little
        s.loop = 2.4
        t, g = _tile(s)
        ob(s, tile or T3((0,), (30, 0, 8, 0, 1.02), (60,), (100,)), 2.4)
        split_regions(s, 'pc', IDS(*g), regions, 2.4, 'bd')
    return fn


DROP = '0%,12%{transform:translateY(0px) scale(1);opacity:1}32%{transform:translateY(11px) scale(.9,1.15);opacity:0}33%{transform:translateY(-4px) scale(.2);opacity:0}60%,100%{transform:translateY(0px) scale(1);opacity:1}'
TOSS = '0%,10%{transform:translate(0px,0px) rotate(0deg);opacity:1}22%{transform:translate(4px,-6px) rotate(40deg);opacity:1}38%{transform:translate(8px,16px) rotate(120deg);opacity:0}39%{transform:translate(-6px,4px) rotate(0deg) scale(.3);opacity:0}62%,100%{transform:translate(0px,0px) rotate(0deg) scale(1);opacity:1}'
RIDE = '0%,8%{transform:translate(0px,0px);opacity:1}14%,26%,38%{transform:translate(3px,-1px)}20%,32%{transform:translate(6px,0px)}46%{transform:translate(12px,-.5px);opacity:0}47%{transform:translate(-12px,0px);opacity:0}60%{transform:translate(-8px,-1px);opacity:1}72%{transform:translate(-4px,0px)}84%{transform:translate(-2px,-1px)}92%,100%{transform:translate(0px,0px);opacity:1}'
SHACKLE = '0%,12%,62%,100%{transform:translateY(0px) rotate(0deg)}24%{transform:translateY(-5px) rotate(0deg)}34%,46%{transform:translateY(-5px) rotate(-28deg)}54%{transform:translateY(-5px) rotate(0deg)}58%{transform:translateY(.8px)}'
SCAN = '0%,8%,92%,100%{transform:translate(0px,0px) scale(1)}24%{transform:translate(-8px,4px) scale(1.12)}42%{transform:translate(-14px,10px) scale(1.12)}60%{transform:translate(-4px,12px) scale(1.12)}76%{transform:translate(0px,2px) scale(1.06)}'
EJECT = '0%,10%{transform:translateY(0px) scale(1)}24%{transform:translateY(-8px) scale(1.08)}44%{transform:translateY(-8px) scale(1.08)}58%{transform:translateY(1px) scale(.98)}66%,100%{transform:translateY(0px) scale(1)}'


def s_magnifier(s):  # customs: the magnifying glass comes nearer and searches over the suitcase, then goes back
    s.loop = 2.4
    ob(s, T3((0,), (30, 0, 8, 0, 1.02), (60,), (100,)), 2.4)
    split_regions(s, 'mag', IDS(5, 6, 7, 8), [('M58 18H118V80H74V50H58Z', (88, 46), SCAN)], 2.4, 'bd')


def s_lock(s):  # left luggage: the padlock is opened (its shackle springs up and swings) and clicked shut again
    s.loop = 2.4
    ob(s, T3((0,), (30, 0, 8, 0, 1.02), (60,), (100,)), 2.4)
    split_regions(s, 'shk', IDS(8, 9), [((79, 56, 108, 80.5), (101, 78), SHACKLE)], 2.4, 'bd')


def s_passport(s):  # passport control: the passport is stamped - the stamp comes down on it (pressed in, away) twice, the tile tipping
    s.loop = 2.4
    ob(s, T3((0,), (12, 0, 10, 0, 1.03), (20, 0, -6, 0, .95), (30,), (42, 0, 10, 0, 1.03), (50, 0, -6, 0, .95), (60,), (100,)), 2.4)
    g3(s, 'gl', [7], T3((0,), (18,), (21, 0, 0, 0, .9), (28,), (48,), (51, 0, 0, 0, .9), (58,), (100,)), 2.4, _ctr(s, [7]))


def s_wheelchair(s):  # on the move: the wheelchair rolls forward a little (the tile leaning with it) and back
    s.loop = 2.4
    t, g = _tile(s)
    ob(s, T3((0,), (30, -10, 0, 0, 1.02), (60,), (100,)), 2.4)
    lift(s, g, [_st(0), _st(10), _st(32, push=1.05, dx=6, roll=-2), _st(52, push=1.05, dx=6, roll=-2), _st(72, dx=-1), _st(80), _st(100)], 2.4)


def s_crossing(s):  # children crossing: the road sign rocks towards the viewer on its post and the walkers step along, bobbing
    s.loop = 2.4
    ob(s, T3((0,), (25, 0, 12, 0, 1.03), (50,), (75, 0, -6), (100,)), 2.4, origin='b')
    sh, top = _gl(s, _tile(s)[1])
    tkf(s, 'walk', [(0, 'translate(0px,0px)'), (12, 'translate(1.5px,-2px)'), (25, 'translate(3px,0px)'), (37, 'translate(4.5px,-2px)'), (50, 'translate(6px,0px)'),
                    (75, 'translate(3px,-1px)'), (100, 'translate(0px,0px)')])
    s.group('walk', IDS(*(sh + top)), A('walk', 2.4), 'c', 'bd')


def s_vibrate(s):  # buzz buzz: the phone rattles, turning quickly each way in depth, twice, the tile still
    s.loop = 2.4
    t, g = _tile(s)
    ob(s, T3((0,), (100,)), 2.4, shade=0)
    lift(s, g, [_st(0)] + seg(ring3d(8, 16, 4, 100, 1.06), 5, 40)[1:] + seg(ring3d(8, 16, 4, 100, 1.06), 50, 85)[1:] + [_st(100)], 2.4, shade=.3)


def s_phone_off(s):  # off: the power button is pressed (it sinks in), the screen goes dark and lights again
    s.loop = 2.4
    ob(s, PRESS(.96, -8, 15), 2.4)
    g3(s, 'pw', [8], T3((0,), (12,), (17, 0, 0, 0, .8), (26,), (100,)), 2.4, _ctr(s, [8]))
    mv(s, 'scr', IDS(7, 8), [(0, 'opacity:1'), (22, 'opacity:1'), (30, 'opacity:.25'), (62, 'opacity:.25'), (72, 'opacity:1'), (100, 'opacity:1')], 2.4, 'c', 'bd')


def s_bright(deg, push):
    def fn(s):  # brightness: the sun turns slowly in its plane and swells as it brightens, the tile tipping towards the viewer
        s.loop = 2.4
        t, g = _tile(s)
        ob(s, T3((0,), (40, 0, 10, 0, 1.03), (80,), (100,)), 2.4)
        sh, top = _gl(s, g)
        for nm, ids in (('gt', top), ('gs', sh)):
            if ids:
                mv(s, nm, IDS(*ids), [(0, 'rotate(0deg) scale(1)'), (45, f'rotate({deg / 2}deg) scale({push})'), (100, f'rotate({deg}deg) scale(1)')], 2.4, _ctr(s, ids), 'bd', 'ease-in-out')
    return fn


def s_cinema(s):  # cinema: the film camera pans across in depth, turning one way and the other on the tile
    s.loop = 2.4
    t, g = _tile(s)
    ob(s, T3((0,), (30, 0, 6, 0, 1.02), (60,), (100,)), 2.4)
    lift(s, g, TURN(30, 0, 0, 1.06), 2.4, shade=.3)


def s_bars(side, n):
    def fn(s):  # the signal comes in: the symbol empties and is lit again piece by piece, from its first bar to its last
        s.loop = 2.4
        t, g = _tile(s)
        ob(s, T3((0,), (60,), (75, 0, 8, 0, 1.03), (90,), (100,)), 2.4)
        wipe(s, 'bars', IDS(*g), 2.4, side, (8, 14, 16, 64), 'bd', timing=f'steps({n},end)')
    return fn


def s_eject(s):  # eject: the triangle rises off the bar (nearer, up) and drops back, the button pressed with it
    s.loop = 2.4
    ob(s, PRESS(.95, -8, 50), 2.4)
    split_regions(s, 'tri', IDS(5, 6), [((28, 18, 100, 72.5), (64, 70), EJECT)], 2.4, 'bd')


def s_shuffle(s):  # shuffle: the button is pressed and the crossed arrows flip over (a half turn in depth: they swap), and back
    s.loop = 2.4
    t, g = _tile(s)
    ob(s, PRESS(.95, -8, 8), 2.4)
    lift(s, g, [_st(0), _st(10)] + [_st(10 + 2.5 * k, pitch=18 * k, push=1 + .08 * math.sin(math.pi * k / 10)) for k in range(1, 11)]
         + [_st(50, pitch=180), _st(55, pitch=180)] + [_st(55 + 2.5 * k, pitch=180 + 18 * k, push=1 + .08 * math.sin(math.pi * k / 10)) for k in range(1, 11)] + [_st(100, pitch=360)],
         2.4, timing='linear', shade=.3)


def s_yinyang(s):  # balance: yin and yang chase each other round (the sign turns a whole turn in its plane), the tile tipping with it
    s.loop = 4.8
    t, g = _tile(s)
    ob(s, T3((0,), (25, 0, 10, 0, 1.03), (50,), (75, 0, 10, 0, 1.03), (100,)), 4.8)
    gspin(s, g, [(0, 0), (100, 360)], 4.8, timing='linear')


def s_wheel(s):  # the wheel of dharma turns (an eighth of a turn at a time, eased), the tile tipping in depth
    s.loop = 2.4
    t, g = _tile(s)
    ob(s, T3((0,), (30, 0, 10, 0, 1.03), (60,), (100,)), 2.4)
    gspin(s, g, [(0, 0), (10, 0), (70, 90), (100, 90)], 2.4)


def s_atom(s):  # the atom spins in depth like a gyroscope (round its upright axis, a whole turn), the tile tipping
    s.loop = 2.4
    t, g = _tile(s)
    ob(s, T3((0,), (30, 0, 8, 0, 1.02), (60,), (100,)), 2.4)
    sh, top = _gl(s, g)                        # with its thickness (the first vanished edge on, rejected 2026-12-10)
    slab_spin(s, sel=IDS(*top), parent='bd', push=1.04, a=0, b=100)


def s_menorah(s):  # the candles' flames flicker (each stretching and leaning in its own time) and the menorah tips a little towards the viewer
    s.loop = 2.4
    ob(s, T3((0,), (40, 0, 8, 0, 1.02), (80,), (100,)), 2.4)
    tkf(s, 'fl', [(0, 'scale(1,1) skewX(0deg)'), (20, 'scale(1.05,.8) skewX(5deg)'), (40, 'scale(.95,1.15) skewX(-4deg)'), (60, 'scale(1.05,.85) skewX(3deg)'), (80, 'scale(.97,1.1) skewX(-3deg)'), (100, 'scale(1,1) skewX(0deg)')])
    s.group('fl', IDS(7), A('fl', 1.2), (64, 38), 'bd')


def s_worship(s):  # worship: the kneeling figure bows forward (its top tipping away from the viewer, round its knees) and rises again
    s.loop = 2.4
    t, g = _tile(s)
    ob(s, T3((0,), (40, 0, 6, 0, 1.02), (80,), (100,)), 2.4)
    lift(s, g, [_st(0), _st(15), _st(40, pitch=-35, roll=-8, push=.98), _st(60, pitch=-35, roll=-8, push=.98), _st(82), _st(100)], 2.4, shade=.3, base=True)


def s_diamond(s):  # the gem turns round on its point (a whole turn in depth, its far side shading), catching the light
    s.loop = 2.4
    ob(s, COIN(5, 50, 360, 1.05), 2.4, timing='linear', shade=.38)


def s_sparkle_gem(s):  # the diamond turns round in depth and its star twinkles, turning and swelling
    s.loop = 2.4
    ob(s, COIN(5, 50, 360, 1.04), 2.4, timing='linear', shade=.35)
    tkf(s, 'st', [(0, 'rotate(0deg) scale(1)'), (55, 'rotate(0deg) scale(1)'), (70, 'rotate(45deg) scale(1.3)'), (85, 'rotate(90deg) scale(1)'), (100, 'rotate(90deg) scale(1)')])
    s.group('st', IDS((5, 10)), A('st', 2.4), (64, 62), 'bd')


def s_triangle(uy):
    def fn(s):  # the triangle pushes the way it points (nearer, tipping), twice
        s.loop = 2.4
        ob(s, THRUST(0, uy, d=6), 2.4, shade=.3)
    return fn


def _sink(s, g):
    lift(s, g, T3((0,), (18,), (26, 0, 0, 0, .9, 0, 1), (40, 0, 0, 0, 1.04), (50,), (100,)), 2.4)


# --- the symbols, one by one
RS('2660 2666 2663', lambda s: slab_spin(s), 'a card suit -> the suit spins round its upright axis like a token, coming a little nearer, its far side shading')
RS('1f3e7', s_atm, 'cash machine -> the card goes into the slot (away from the viewer, tipping in, smaller) and comes back out')
RS('1f514', s_bell, 'ding dong -> the bell swings on its loop, tipping each way in depth, the clapper swinging the other way and striking')
RS('1f515', s_bell_off, 'silenced -> the bell tries to swing but only quivers in depth, the clapper still; the slash swells as it holds it')
RS('1f508', s_speaker([(12, 13)]), 'low volume -> the speaker cone thumps out at the viewer to the beat, its one small wave pulsing out in place')
RS('1f509', s_speaker([(12, 13), (14, 15)]), 'medium volume -> the speaker cone thumps out at the viewer, the two waves pulsing out one after the other, in place')
RS('1f50a', s_speaker([(12, 13), (14, 15), (16, 17)]), 'loud -> the speaker cone thumps out at the viewer, the three waves pulsing out one after another, in place')
RS('1f507', s_muted, 'muted -> the speaker thumps but no sound comes; the red cross pops out at the viewer and shakes "no" in depth')
RS('1f4e2', s_megaphone, 'an announcement -> the loudspeaker rattles in depth as it blares, twice, coming nearer')
RS('26d4 1f6ab 1f6b3 1f6ad 1f6af 1f6b1 1f6b7 1f51e 1f4f5', s_no, 'forbidden -> "no!": the sign shakes its head, turning quickly each way in depth, then holds still')
RS('2622 2623', s_trefoil, 'danger -> the tile tips towards the viewer and the trefoil turns a third of a turn (its blades back where they were)')
_DIRS = {'2b06': (0, -1, 'up'), '2197': (.71, -.71, 'up and right'), '2198': (.71, .71, 'down and right'), '2199': (-.71, .71, 'down and left'),
         '2b05': (-1, 0, 'left'), '2196': (-.71, -.71, 'up and left'), '21a9': (-1, 0, 'left, round its hook'), '21aa': (1, 0, 'right, round its hook'),
         '2934': (0, -1, 'up, round its bend')}
for _c, (_x, _y, _w) in _DIRS.items():
    RS(_c, s_arrow(_x, _y), f'an arrow -> it pushes {_w} (drawn back, then thrust out and nearer, twice), the tile leaning that way in depth')
_MEDIA = {'25c0': (-1, 0, 'back'), '1f53c': (0, -1, 'up'), '1f53d': (0, 1, 'down'), '23e9': (1, 0, 'fast forward'), '23ea': (-1, 0, 'fast back'),
          '23eb': (0, -1, 'fast up'), '23ec': (0, 1, 'fast down'), '23ed': (1, 0, 'on to the next track'), '23ee': (-1, 0, 'back to the last track')}
for _c, (_x, _y, _w) in _MEDIA.items():
    RS(_c, s_arrow(_x, _y), f'a player button -> its arrows push {_w} (drawn back, then thrust out and nearer, twice), the button leaning that way in depth')
RS('2195', s_stretch(False), 'up and down -> the double arrow pushes out both ways (it stretches, nearer) and back, twice')
RS('2194', s_stretch(True), 'left and right -> the double arrow pushes out both ways (it stretches, nearer) and back, twice')
RS('1f503', s_turn_arrows(True), 'clockwise -> the arrows go round clockwise (a whole turn in their plane), the tile tipping in depth')
RS('1f504', s_turn_arrows(False), 'anticlockwise -> the arrows go round anticlockwise (a whole turn in their plane), the tile tipping in depth')
RS('1f501 1f502', s_turn_arrows(True), 'repeat -> the looping arrows go round once more (a whole turn in their plane), the button tipping in depth')
RS('1f519', s_word_arrow((26, 62, 106, 98), -1, 0), 'back -> the arrow under the word pushes left (nearer), twice; the word stays')
RS('1f51a', s_word_arrow((24, 62, 106, 98), -1, 0), 'the end -> the arrow under the word pushes left (nearer), twice; the word stays')
RS('1f51b', s_word_arrow((22, 62, 106, 98), 0, 0, True), 'on -> the double arrow under the word pushes out both ways (stretching), twice; the word stays')
RS('1f51c', s_word_arrow((22, 62, 106, 98), 1, 0), 'soon -> the arrow under the word pushes right, onwards (nearer), twice; the word stays')
RS('1f51d', s_word_arrow((40, 18, 88, 67), 0, -1), 'top -> the arrow over the word pushes up (nearer), twice; the word stays')
RS('1f6d0', s_worship, 'worship -> the kneeling figure bows forward (tipping away from the viewer round its knees) and rises again')
RS('269b', s_atom, 'the atom -> it spins in depth like a gyroscope (a whole turn round its upright axis), the tile tipping')
RS('2721 1f52f 271d 2626 262e 1faaf 262a', s_glyph_coin, 'a holy sign -> the emblem turns round on its tile like a medallion (a whole turn in depth, shading), the tile tipping with it')
RS('1f549', s_zodiac, 'om -> the tile tips round in a circle in depth (its edge coming nearer all the way round) and the sign rises off it')
RS('2638', s_wheel, 'the wheel of dharma -> it turns (a quarter turn, eased) on its tile, the tile tipping in depth')
RS('262f', s_yinyang, 'balance -> yin and yang chase each other round (a whole turn in the plane), the tile tipping with it')
RS('1f54e', s_menorah, 'the menorah -> the candle flames flicker, stretching and leaning, the menorah tipping a little towards the viewer')
RS('23f8 23f9 23fa 23ef', s_press(_sink), 'a player button -> it is pressed: it goes in, away from the viewer, its symbol sinking, and springs back')
RS('2648 2649 264a 264b 264c 264d 264e 264f 2650 2651 2652 2653 26ce', s_zodiac, 'a sign of the zodiac -> the tile tips round in a circle in depth (its edge coming nearer all the way round) and the sign rises off it')
RS('1f500', s_shuffle, 'shuffle -> the button is pressed and the crossed arrows flip over (a half turn in depth: they swap places), and again')
RS('23cf', s_eject, 'eject -> the triangle rises off the bar (nearer, up) and drops back, the button pressed with it')
RS('1f3a6', s_cinema, 'cinema -> the film camera pans across in depth, turning one way and the other on its tile')
RS('1f4f6', s_bars('l', 4), 'the signal -> the bars go out and light again one by one, from the shortest to the tallest, the tile tipping as it is full')
RS('1f6dc', s_bars('b', 4), 'wireless -> the arcs go out and light again one by one, from the dot outwards, the tile tipping as it is full')
RS('2716', lambda s: slab_spin(s), 'multiply -> the solid cross spins round its upright axis like a coin, coming nearer, its far side shading')
RS('2795', s_plus(90), 'a sign -> it comes out at the viewer, turning a quarter turn in its plane (the same again), and settles back')
RS('2797', s_plus(180), 'divide -> it comes out at the viewer, turning a half turn in its plane (the same again), and settles back')
RS('2796 1f7f0', s_flip, 'a bar sign -> the bar rolls over on its long axis (a whole turn in depth, its far side shading), coming a little nearer')
RS('267e', s_infinity, 'endless -> the loop rocks round in depth, one end coming nearer and then the other, in a figure of eight that never stops')
RS('2754', s_question, 'puzzled -> the question mark tips its head to one side and the other, turning in depth')
RS('2755', s_exclaim, 'watch out -> the exclamation mark jolts out at the viewer, twice, and settles')
RS('2611', s_check_box, 'ticked -> the tick goes and is drawn on again from its short stroke to its long one, the box pressed as it lands')
RS('274e', s_tick_tile, 'a cross mark -> the cross is stamped again: it lifts off at the viewer and stamps down, the tile pressed under it')
RS('23-20e3 2a-20e3 30-20e3 31-20e3 32-20e3 33-20e3 34-20e3 35-20e3 36-20e3 37-20e3 38-20e3 39-20e3 1f51f', s_keycap,
   'a key -> pressed: the key sinks into its socket and springs back, twice, the keycap tipping a little towards the viewer')
RS('1f520 1f521 1f522 1f523 1f524', s_bars('l', 5), 'typing in -> the characters go and are typed in again one by one from the left, the tile tipping as it is full')
RS('1f170 1f18e 1f171 1f191 1f192 1f193 1f194 1f195 1f17e 1f197 1f17f 1f196 1f19a 1f201', s_label(),
   'a label -> the word rises off the tile towards the viewer (its shadow stays on the tile), holds and settles; the tile tips back a little')
RS('1f198', s_label((5, 35, 65), 1.12), 'SOS -> the letters flash out at the viewer three times (rising off the tile, settling), like a signal')
RS('1f199', lambda s: (setattr(s, 'loop', 2.4), ob(s, T3((0,), (25, 0, -8), (60, 0, -8), (75,), (100,)), 2.4), lift(s, _tile(s)[1], LIFTS((12,), 1.1, -8, 30), 2.4)),
   'up -> the word rises up off the tile and towards the viewer, holds and comes down')
RS('2139', lambda s: (setattr(s, 'loop', 2.4), ob(s, T3((0,), (40, 0, 8), (80,), (100,)), 2.4), lift(s, _tile(s)[1], HOP(7, 1.1, 0, 30), 2.4)),
   'information -> the i hops off its tile towards the viewer: a crouch, up and nearer, down with a squash')
RS('24c2', lambda s: slab_spin(s), 'the metro sign -> the round sign turns round on itself like a token (a whole turn in depth, shading)')
RS('1f202 1f237 1f236 1f22f 1f250 1f239 1f21a 1f232 1f251 1f238 1f234 1f233 3297 3299 1f23a 1f235', s_stamp,
   'a Japanese sign -> stamped like a seal: the tile lifts at the viewer and stamps down (pressed in), the sign lifting off it as it lands')
RS('1f7e0 1f7e1 1f7e2 1f7e3 1f7e4 26aa', s_ball, 'a ball -> it hops towards the viewer: a crouch, up and nearer, down with a squash')
RS('1f7e5 1f7e7 1f7e8 1f7e9 1f7e6 1f7ea 1f7eb 2b1b 2b1c 25fc 25fb 25fe 25fd 25aa 25ab', lambda s: slab_spin(s),
   'a square tile -> it turns round on itself like a token, a whole turn round its upright axis, showing its thickness')
RS('1f536 1f537 1f538 1f539', lambda s: slab_spin(s), 'a diamond -> the gem turns round on its point, a whole turn in depth showing its thickness')
RS('1f4a0', lambda s: slab_spin(s), 'a diamond with a dot -> the gem turns round in depth, a whole turn showing its thickness')
RS('1f53a', s_triangle(-1), 'pointing up -> the triangle pushes up (drawn back, then thrust out and nearer), twice')
RS('1f53b', s_triangle(1), 'pointing down -> the triangle pushes down (drawn back, then thrust out and nearer), twice')
RS('1f533', s_sqbtn([6, 7]), 'a square button -> pressed: its inner square sinks in (smaller, away) and springs back, the tile tipping with it')
RS('1f532', s_sqbtn([5, 6]), 'a square button -> pressed: its inner square sinks in (smaller, away) and springs back, the tile tipping with it')
RS('1f518', s_radio, 'a radio button -> pressed: its dot sinks in and springs back, the tile tipping with it')
RS('a9 ae 2122 26a7 2642 2640', lambda s: slab_spin(s), 'a solid sign -> it spins round its upright axis like a coin, showing its thickness')
RS('1f6c5', s_lock, 'left luggage -> the padlock is opened (its shackle springs up and swings) and clicked shut again')
RS('1f6c4', s_glyph_region([((40, 20, 92, 81), (66, 76), RIDE)]), 'baggage claim -> the suitcase rides along the belt, bumping over the rollers, off and round again')
RS('1f6c3', s_magnifier, 'customs -> the magnifying glass comes nearer and searches over the suitcase, then goes back')
RS('1f6c2', s_passport, 'passport control -> the passport is stamped: it is pressed in, away from the viewer, twice, the tile tipping')
RS('1f6b0', s_glyph_region([((68, 59, 85, 77.5), (76, 62), DROP)]), 'drinking water -> a drop falls from the tap into the glass and the next one forms at the spout')
RS('1f6ae', s_glyph_region([((70, 25, 90, 45), (80, 35), TOSS)]), 'litter in the bin -> the litter is tossed, tumbling, into the bin; the hand has the next')
RS('267f', s_wheelchair, 'on the move -> the wheelchair rolls forward a little (the tile leaning with it) and back')
RS('1f6b9 1f6ba 1f6bb 1f6be', s_hang_sign, 'a door sign -> the sign hangs on its nail and swings, turning a little in depth as it goes, then comes to rest')
RS('1f6bc', s_baby, 'baby -> the baby blinks and tips its head one way and the other, the sign turning a little in depth')
RS('1f6b8', s_crossing, 'children crossing -> the road sign rocks towards the viewer and the walkers step along, bobbing')
RS('1f505', s_bright(45, 1.06), 'dim -> the small sun turns slowly in its plane and swells a little as it brightens, the tile tipping')
RS('1f506', s_bright(45, 1.14), 'bright -> the sun turns slowly in its plane and swells as it shines, the tile tipping')
RS('1f4f3', s_vibrate, 'vibration -> the phone rattles, turning quickly each way in depth, twice, on its still tile')
RS('1f4f4', s_phone_off, 'phone off -> the power button is pressed (it sinks in), the screen goes dark and lights again')
RS('3030', s_wavy, 'a wavy dash -> the ribbon twists over on its long axis (a whole turn in depth): its waves roll through')
RS('1f4b1', s_exchange, 'exchanging money -> the dollar and the euro swap places, one passing in front (nearer), the other behind (farther), and back; the arrow stretches')
RS('1f4b2', s_dollar, 'money -> the dollar sign spins round like a tossed coin, two quick turns in depth, catching the light')
RS('267b', s_recycle, 'recycling -> the three arrows chase round a third of a turn (each where the next was), the sign tipping in depth')
RS('1f531', s_trident, 'the trident -> it thrusts at the viewer (tipping forward, nearer), twice, and draws back')
RS('1f4db', s_badge, 'a name badge -> it is held up and turned to show it, each way in depth, its far side shading')
RS('1f530', s_beginner, 'beginner -> the mark folds a little on its middle crease (both halves turning in depth) and opens flat again')
RS('27b0 27bf', s_loop3d, 'a curly loop -> the loop turns round in depth like a twisted ribbon (a whole turn, its far side shading)')
RS('303d', s_part_mark, 'part alternation mark -> the mark is drawn on again from its start to its end, tipping towards the viewer')
RS('2733', s_twinkle(45), 'an asterisk -> it turns an eighth of a turn in its plane and swells at the viewer, the tile tipping')
RS('2734', s_twinkle(45, 1.16), 'an eight-pointed star -> it turns in its plane and swells at the viewer as it twinkles, the tile tipping')
RS('2747', s_twinkle(90, 1.2), 'a sparkle -> it twinkles: it turns a quarter in its plane and swells at the viewer, the tile tipping')
RS('1f6d1', s_stop, 'STOP -> the sign is thrust out at the viewer on its post (tipping forward, nearer), held, and back')
RS('2695', s_staff, 'the medical staff -> it turns round on its own axis (a whole turn in depth), the snake winding round with it')
RS('1f6d7', s_elevator, 'the lift arrives -> the button lights, the floor light slides along, the doors slide open into the frame (the lit car behind) and close')



# ---------------------------------------------------------------- the review: Other (objects, weather, plants, time)

def OBR(codes, stops, dur, origin, desc, shade=.32, timing='ease-in-out', extra=None, loop=None):
    """A whole thing moving in depth (kf3d stops), an optional extra part movement (fn(s)) inside it."""
    def fn(s):
        s.loop = loop or dur
        ob(s, stops, dur, origin=origin, shade=shade, timing=timing)
        if extra:
            extra(s)
    RS(codes, fn, desc)


SWAY = lambda a=10, r=4: [_st(0), _st(25, yaw=a, roll=r), _st(50), _st(75, yaw=-a, roll=-r), _st(100)]      # noqa: E731
PEND = lambda a=14: [_st(0), _st(25, roll=a, yaw=a * .6), _st(50), _st(75, roll=-a, yaw=-a * .6), _st(100)]   # noqa: E731
STRIKE = lambda r=28: [_st(0), _st(25, roll=-r, pitch=-10, push=.97), _st(38, roll=r * .25, pitch=16, push=1.08), _st(46), _st(52, roll=-r * .08), _st(60), _st(100)]  # noqa: E731
SAW = lambda dx=6, dy=3: [_st(0), _st(15, dx=-dx, dy=-dy, roll=-3), _st(30, dx=dx, dy=dy, roll=2), _st(45, dx=-dx, dy=-dy, roll=-3), _st(60, dx=dx, dy=dy, roll=2), _st(75), _st(100)]  # noqa: E731
TIPF = lambda p=18, push=1.05: T3((0,), (30, 0, p, 0, push), (60, 0, p, 0, push), (85,), (100,))  # noqa: E731
BOB = lambda h=4: [_st(0), _st(25, dy=-h, pitch=6, push=1.03, roll=3), _st(50), _st(75, dy=h * .5, pitch=-4, roll=-3), _st(100)]  # noqa: E731
POUR = lambda r=-32: [_st(0), _st(30, roll=r, yaw=10, push=1.03), _st(60, roll=r, yaw=10, push=1.03), _st(85), _st(100)]  # noqa: E731
SEARCH = [_st(0), _st(20, dx=-7, dy=-5, push=1.1, yaw=12), _st(45, dx=7, dy=-3, push=1.1, yaw=-12), _st(70, dy=5, push=1.1, pitch=10), _st(90), _st(100)]
FLUTTER = [_st(0), _st(20, pitch=22, yaw=10, push=1.04), _st(40, pitch=-12, yaw=-8), _st(60, pitch=10, yaw=4), _st(80), _st(100)]
ROCK = lambda r=8: [_st(0), _st(20, roll=r, yaw=6), _st(45, roll=-r, yaw=-6), _st(65, roll=r * .4), _st(80), _st(100)]  # noqa: E731
BLOW = [_st(0), _st(10, pitch=-6, push=.97), _st(20, pitch=8, push=1.1), _st(30), _st(40, push=1.08), _st(50), _st(100)]
SPINR = lambda deg=360: [_st(100 * k / 12, roll=deg * k / 12) for k in range(13)]  # noqa: E731
RING2 = [_st(0)] + seg(ring3d(6, 12, 5, 100, 1.04), 5, 35)[1:] + seg(ring3d(6, 12, 5, 100, 1.04), 55, 85)[1:] + [_st(100)]


def _flick(s, sel, origin, dur=1.2, parent='bd', name='fl'):
    tkf(s, name, [(0, 'scale(1,1) skewX(0deg)'), (20, 'scale(1.06,.82) skewX(5deg)'), (40, 'scale(.95,1.14) skewX(-4deg)'), (60, 'scale(1.05,.86) skewX(3deg)'),
                  (80, 'scale(.97,1.1) skewX(-3deg)'), (100, 'scale(1,1) skewX(0deg)')])
    return s.group(name, sel, A(name, dur), origin, parent)


def _blink(s, sel, name, dur=2.4, at=(0, 100), lo=.35, parent='bd'):
    tkf(s, name, [(0, 'opacity:1'), (at[0], 'opacity:1'), ((at[0] + at[1]) / 2, f'opacity:{lo}'), (at[1], 'opacity:1'), (100, 'opacity:1')])
    return s.group(name, sel, A(name, dur), 'c', parent)


def _twinkle_each(s, sel, dur=2.4, parent='bd', name='tw', push=1.4):
    for k, n in enumerate(s.instances(sel)):
        sl = AND(sel, lambda lf, n=n: lf.data.get('n', '?') == n)
        if not s.box(sl):
            continue
        a = (k * 23) % 70
        tkf(s, f'{name}{k}', [(0, 'scale(1) rotate(0deg);opacity:1'), (a, 'scale(1) rotate(0deg);opacity:1'), (a + 12, f'scale({push}) rotate(45deg);opacity:1'),
                              (a + 24, 'scale(.6) rotate(90deg);opacity:.5'), (a + 30, 'scale(1) rotate(90deg);opacity:1'), (100, 'scale(1) rotate(90deg);opacity:1')])
        b = s.box(sl)
        s.group(f'{name}{k}', sl, A(f'{name}{k}', dur), ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2), parent)


def _fall(s, sel, dist=10, dur=.8, parent='bd', name='dr', spin_deg=0):
    """Drops (or flakes) falling from where they hang, fading, a new one forming in their place - each in its own time."""
    ids = [lf.i for lf in s.leaves if sel(lf)]
    insts = s.instances(sel)
    groups = []
    if len(insts) > 1:
        groups = [AND(sel, lambda lf, n=n: lf.data.get('n', '?') == n) for n in insts]
    else:
        # by position: leaves whose boxes overlap belong together
        clusters = []
        for i in ids:
            b = s.leaves[i].box
            for cl in clusters:
                cb = s.box(IDS(*cl))
                if b[0] < cb[2] and cb[0] < b[2] and b[1] < cb[3] and cb[1] < b[3]:
                    cl.append(i)
                    break
            else:
                clusters.append([i])
        groups = [IDS(*cl) for cl in clusters]
    for k, g in enumerate(groups):
        d = dur
        ok = [x for x in (.4, .6, .8, 1.2, 1.6, 2.4, 4.8) if abs(s.loop / x - round(s.loop / x)) < 1e-6]
        d = min((x for x in ok if x >= d), default=max(ok))
        sp = f' rotate({spin_deg}deg)' if spin_deg else ''
        o = (k * 17) % 30
        tkf(s, f'{name}{k}', [(0, 'translateY(0px) scale(1) rotate(0deg);opacity:1'), (o, 'translateY(0px) scale(1) rotate(0deg);opacity:1'), (o + 40, f'translateY({dist}px) scale(.9){sp};opacity:0'),
                              (o + 41, 'translateY(-3px) scale(.3) rotate(0deg);opacity:0'), (o + 68, 'translateY(0px) scale(1) rotate(0deg);opacity:1'), (100, 'translateY(0px) scale(1) rotate(0deg);opacity:1')])
        b = s.box(g)
        s.group(f'{name}{k}', g, A(f'{name}{k}', d, 'linear'), ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2), parent)


def _clock(s):
    s.loop = 4.8
    ob(s, T3((0,), (20, 0, 14, 0, 1.05), (75, 0, 14, 0, 1.05), (92,), (100,)), 4.8, origin='c')
    b = s.box(C('minhand', 'hourhand'))
    hb = s.box(C('hourhand'))
    mb = s.box(C('minhand'))
    # the pivot: where the two hands' boxes meet (both start at the centre)
    cx = max(hb[0], mb[0]) if min(hb[2], mb[2]) - max(hb[0], mb[0]) < 6 else (max(hb[0], mb[0]) + min(hb[2], mb[2])) / 2
    face = s.box(NOT(GROUND))
    c = ((face[0] + face[2]) / 2, (face[1] + face[3]) / 2)
    spin(s, 'mh', C('minhand'), 4.8, c, 'bd', stops=[(0, 0), (15, 0), (80, 360), (100, 360)], timing='ease-in-out')


def _ferris(s):
    s.loop = 4.8
    ob(s, T3((0,), (50, 8, 4), (100,)), 4.8, origin='b', shade=.2)
    c = (64, 54)
    spin(s, 'wh', IDS((4, 38)), 4.8, c, 'bd', deg=45)
    for k in range(8):
        a = 7 + 4 * k
        g = IDS((a, a + 3))
        b = s.box(g)
        spin(s, f'gd{k}', g, 4.8, ((b[0] + b[2]) / 2, b[1]), 'wh', deg=-45)


def _lights(s, groups, lit):
    """Traffic lights: the lights take their turn, one bright, the others dimmed."""
    s.loop = 4.8
    ob(s, T3((0,), (50, 10, 0, 0, 1.02), (100,)), 4.8, origin='b', shade=.2)
    n = len(groups)
    order = list(range(lit, n)) + list(range(0, lit))
    for k, ids in enumerate(groups):
        pos = order.index(k)
        a, b = 100 * pos / n, 100 * (pos + 1) / n
        if pos == 0:
            st = [(0, 'filter:brightness(1)'), (b - 4, 'filter:brightness(1)'), (b, 'filter:brightness(.55)'), (96, 'filter:brightness(.55)'), (100, 'filter:brightness(1)')]
        else:
            st = [(0, 'filter:brightness(1)'), (a, 'filter:brightness(1)'), (a + 4, 'filter:brightness(1.45)'), (b - 4, 'filter:brightness(1.45)'), (b, 'filter:brightness(1)'), (100, 'filter:brightness(1)')]
        tkf(s, f'lt{k}', st)
        s.group(f'lt{k}', IDS(*ids), A(f'lt{k}', 4.8, 'linear'), 'c', 'bd')


def _doors(s):
    s.loop = 2.4
    ob(s, T3((0,), (100,)), 2.4, origin='b', shade=0)
    sid = _sid(s, 'room')
    g = solid3d(s, 'door', IDS((2, 16)), [_st(0), _st(15), _st(45, yaw=-62), _st(70, yaw=-62), _st(92), _st(100)], 2.4, (26, 68), 'bd', shade=.45)
    with_extra(g, before=f'<rect x="26" y="14" width="76" height="108" fill="#3b2d24"/><rect x="26" y="96" width="76" height="26" fill="#6b5442" opacity=".8"/>')


def _wheels(s, dur=1.2, deg=360, parent='bd', sel=None):
    sel = sel or C('wheel')
    clusters = []
    for lf in s.leaves:
        if not sel(lf) or not lf.box:
            continue
        b = lf.box
        for cl in clusters:
            cb = s.box(IDS(*cl))
            if b[0] < cb[2] and cb[0] < b[2] and b[1] < cb[3] and cb[1] < b[3]:
                cl.append(lf.i)
                break
        else:
            clusters.append([lf.i])
    for k, cl in enumerate(clusters):
        b = s.box(IDS(*cl))
        spin(s, f'wh{k}', IDS(*cl), dur, ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2), parent, deg=deg)


def _region(s, box, kf, dur=2.4, parent='bd', name='pc', sel=None):
    c = ((box[0] + box[2]) / 2, box[3])
    split_regions(s, name, sel or NOT(GROUND), [(box, c, kf)], dur, parent)


def _hourglass(s):
    s.loop = 4.8
    ob(s, [_st(0), _st(82)] + [_st(82 + 18 * _smooth(k / 12), yaw=360 * k / 12, push=1 + .05 * math.sin(math.pi * k / 12)) for k in range(1, 13)], 4.8, origin='c', timing='linear', shade=.35)
    mv(s, 'top', IDS(2), [(0, 'scaleY(1)'), (80, 'scaleY(.55)'), (90, 'scaleY(1)'), (100, 'scaleY(1)')], 4.8, (64, 63), 'bd', 'linear')
    mv(s, 'bot', IDS(3), [(0, 'scaleY(1)'), (80, 'scaleY(1.45)'), (90, 'scaleY(1)'), (100, 'scaleY(1)')], 4.8, (64, 108), 'bd', 'linear')
    _fall(s, IDS(5, 6, 7), 9, .6, 'bd', 'gr')


def _sticks(s):
    s.loop = 1.2
    ob(s, [_st(0), _st(18, push=.98, dy=1), _st(30), _st(68, push=.98, dy=1), _st(80), _st(100)], 1.2, origin='b', shade=.2)
    mv(s, 'st1', IDS(12, 13), [(0, 'rotate(0deg)'), (8, 'rotate(-8deg)'), (18, 'rotate(5deg)'), (30, 'rotate(0deg)'), (100, 'rotate(0deg)')], 1.2, (30, 14), 'bd')
    mv(s, 'st2', IDS(14, 15), [(0, 'rotate(0deg)'), (50, 'rotate(0deg)'), (58, 'rotate(8deg)'), (68, 'rotate(-5deg)'), (80, 'rotate(0deg)'), (100, 'rotate(0deg)')], 1.2, (98, 14), 'bd')


def _steam(s):
    s.loop = 2.4
    ob(s, T3((0,), (50, 0, 8, 0, 1.02), (100,)), 2.4, origin='b', shade=.2)
    for k, ids in enumerate(((2, 3), (4, 5), (6, 7))):
        a = 12 * k
        b = s.box(IDS(*ids))
        tkf(s, f'w{k}', [(0, 'translateY(0px) skewX(0deg) scale(1);opacity:1'), (a + 20, 'translateY(-3px) skewX(8deg) scale(1.02);opacity:.8'), (a + 45, 'translateY(-6px) skewX(-8deg) scale(1.04);opacity:.35'),
                         (a + 46, 'translateY(4px) skewX(0deg) scale(.7);opacity:0'), (a + 75, 'translateY(0px) skewX(0deg) scale(1);opacity:1'), (100, 'translateY(0px) skewX(0deg) scale(1);opacity:1')])
        s.group(f'w{k}', IDS(*ids), A(f'w{k}', 2.4), ((b[0] + b[2]) / 2, b[3]), 'bd')


# --- one by one
OBR('1f9f3', [_st(0), _st(25, roll=-10, dx=-4, yaw=8), _st(50, roll=-10, dx=4, yaw=8), _st(75), _st(100)], 2.4, (30, 118),
    'luggage -> the case is tipped onto its wheels and pulled along, the wheels turning, and set upright again', extra=lambda s: _wheels(s, .6))
# (the first: two whole turns round the upright axis, which crosses the slanting umbrella - it narrowed to a line, a
# flat sheet splitting; rejected 2026-12-10)
OBR('1f302', [_st(0), _st(25, roll=9, yaw=16, push=1.02), _st(50), _st(75, roll=-7, yaw=-14, push=1.02), _st(100)], 2.4, (40, 100),
    'a closed umbrella -> carried like a walking stick: it swings from the hand holding its hook, turning a little in depth')
OBR('2602', [_st(0), _st(25, roll=10, yaw=16, push=1.03), _st(50), _st(75, roll=-10, yaw=-16, push=1.03), _st(100)], 2.4, (64, 118),
    'an umbrella -> it is held up and turned on its shaft each way in depth, tipping, sheltering')
OBR('1f9f5', [_st(0), _st(25, yaw=32, roll=3, push=1.03), _st(50), _st(75, yaw=-32, roll=-3, push=1.03), _st(100)], 2.4, 'c', 'a spool of thread -> it turns each way in depth (the first: a whole turn, paper-thin edge on, rejected 2026-12-10)')
OBR('1f9f6', [_st(100 * k / 12, roll=30 * math.sin(2 * math.pi * k / 12), dx=5 * math.sin(2 * math.pi * k / 12), yaw=10 * math.sin(2 * math.pi * k / 12)) for k in range(13)], 2.4, (64, 110),
    'a ball of yarn -> it rolls a little one way and back, turning in depth', timing='linear')
OBR('1f484', [_st(0), _st(25, yaw=40, push=1.04), _st(50), _st(75, yaw=-40, push=1.04), _st(100)], 2.4, 'c', 'lipstick -> it is turned in the hand to show its colour, each way in depth, shading')
OBR('1f32c', BLOW, 2.4, 'c', 'wind face -> the cloud puffs out its cheeks and blows at the viewer, coming nearer twice')
OBR('1f578', [_st(0), _st(25, pitch=10, roll=3, push=1.02), _st(50, pitch=-6, roll=-2), _st(75, pitch=5), _st(100)], 2.4, (64, 4), 'a spider web -> it trembles in the breeze, billowing towards the viewer and back')
OBR('1f9a0', [_st(0), _st(25, roll=12, yaw=10, push=1.06), _st(50, roll=0, push=.96), _st(75, roll=-12, yaw=-10, push=1.06), _st(100)], 2.4, 'c', 'a microbe -> it wriggles, turning and swelling in depth')
OBR('1f30d 1f30e 1f30f 1f310', TURN(26, 8, 0, 1.03), 4.8, 'c', 'the globe -> it turns on its axis each way in depth, its far side shading, tipping a little')
OBR('1f311 1f312 1f313 1f314 1f315 1f316 1f317 1f318', [_st(0), _st(25, yaw=18, pitch=8, dy=-3, push=1.03), _st(50), _st(75, yaw=-18, pitch=-6, dy=2, push=1.03), _st(100)], 4.8, 'c',
    'the moon -> it floats and turns a little each way in depth, its far side shading')
OBR('1f324 1f325', [_st(0), _st(50, dx=4, yaw=-10, push=1.04), _st(100)], 4.8, 'c', 'sun and cloud -> the cloud drifts across, turning in depth, while the sun turns slowly and shines',
    extra=lambda s: spin(s, 'sun', C('sun'), 4.8, (lambda b: ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2))(s.box(C('sun'))), 'bd', stops=[(0, 0), (100, 45)], timing='linear'))
OBR('1f326', [_st(0), _st(50, dx=3, yaw=-8, push=1.03), _st(100)], 2.4, 'c', 'sun, cloud and rain -> the drops fall from the cloud one after another while the cloud drifts in depth',
    extra=lambda s: _fall(s, C('drop'), 10, .8))
OBR('1f328', [_st(0), _st(50, dx=3, yaw=-8, push=1.03), _st(100)], 2.4, 'c', 'snow -> the flakes fall from the cloud, turning, while the cloud drifts in depth',
    extra=lambda s: _fall(s, IDS((10, 15)), 8, 1.2, spin_deg=60))
OBR('1f329', [_st(0), _st(10, push=1.04), _st(20), _st(100)], 2.4, 'c', 'lightning -> the bolt strikes: it flashes out at the viewer and flickers, the cloud jolting',
    extra=lambda s: (mv(s, 'bolt', IDS((10, 14)), [(0, 'scale(1);opacity:1'), (8, 'scale(1.15);opacity:1'), (14, 'scale(1);opacity:.3'), (18, 'scale(1.1);opacity:1'), (26, 'scale(1);opacity:1'), (100, 'scale(1);opacity:1')], 2.4, (70, 64), 'bd'),
                     flash(s, 'fl', 70, 90, 34, 2.4, 9, 10)))
OBR('1f32a', [_st(100 * k / 12, roll=6 * math.sin(2 * math.pi * k / 12), dx=4 * math.sin(2 * math.pi * k / 12), yaw=14 * math.sin(4 * math.pi * k / 12)) for k in range(13)], 2.4, (64, 120),
    'a tornado -> it twists and snakes across, leaning, its funnel turning in depth', timing='linear')
OBR('1f32b', [_st(0), _st(50, dx=5, push=1.03, yaw=-8), _st(100)], 4.8, 'c', 'fog -> the banks of mist drift across and back, coming a little nearer')
OBR('1f300', SPINR(-360), 2.4, (71, 59), 'a cyclone -> the spiral turns round and round', timing='linear')
OBR('2603 26c4', ROCK(7), 2.4, (64, 120), 'a snowman -> he rocks on his base, turning a little in depth, and settles')
OBR('2604', [_st(0), _st(30, dx=-5, dy=5, push=1.1, pitch=8), _st(55), _st(100)], 2.4, 'c', 'a comet -> it streaks towards the viewer along its tail and back, the sparkles twinkling',
    extra=lambda s: _twinkle_each(s, C('sparkle')))
OBR('1fadf', [_st(0), _st(10, push=.85), _st(20, push=1.12, pitch=10), _st(30, push=.97), _st(38), _st(100)], 2.4, 'c', 'a splatter -> it splats at the viewer (squashed, then flung out nearer) and settles')
OBR('1f4ae', SPINR(45), 4.8, 'c', 'a white flower -> it turns slowly in its plane like a pinwheel, petal by petal', timing='linear')
OBR('1f3f5', [_st(100 * k / 12, roll=45 * k / 12, pitch=8 * math.sin(2 * math.pi * k / 12)) for k in range(13)], 4.8, 'c', 'a rosette -> it turns slowly in its plane, tipping towards the viewer', timing='linear')
OBR('1f332 1f333 1fabe 1f335 1f33e 1fab4 1fab8 1fab7 1fabb 1f38b 1f38d', SWAY(10, 4), 2.4, 'b', 'a plant -> it sways in the breeze from its base, turning a little each way in depth')
OBR('1f342', [_st(0), _st(25, roll=14, pitch=20, dx=3, dy=2), _st(50, roll=-6, pitch=-10, dx=-2, dy=4), _st(75, roll=8, pitch=12, dx=2, dy=2), _st(100)], 2.4, 'c',
    'fallen leaves -> they tumble in the breeze, tipping over in depth')
OBR('1fadb', [_st(0), _st(20, pitch=14, push=1.04), _st(30, push=1.08), _st(40), _st(100)], 2.4, 'c', 'a pea pod -> it tips towards the viewer and the peas push out, plump')
OBR('1fada', TURN(28, 6, 0, 1.03), 2.4, 'c', 'ginger -> the root is turned to show it, each way in depth')
OBR('1f511 1f5dd', [_st(0), _st(20, push=.94, dx=-3, dy=-3), _st(35, push=.94, dx=-3, dy=-3, yaw=60), _st(55, push=.94, dx=-3, dy=-3, yaw=60), _st(70, push=.94, dx=-3, dy=-3), _st(85), _st(100)],
    2.4, 'c', 'a key -> it goes into the lock (away from the viewer), turns (narrowing in depth), turns back and comes out')
OBR('1f528 26cf 1fa93 2692 1f6e0', STRIKE(28), 2.4, (26, 112), 'a striking tool -> it is raised back and struck forward at the viewer, with a little rebound')
OBR('1fa9a', SAW(7, -3), 1.2, 'c', 'a saw -> it saws back and forth along its blade, tipping')
OBR('1fa9b 1f529', [_st(0), _st(15, yaw=50), _st(30), _st(45, yaw=50), _st(60), _st(100)], 2.4, 'c', 'turning a screw -> it twists round its long axis (narrowing in depth), twice')
OBR('1fa9d 1f390 1f3f7', PEND(14), 2.4, (64, 4), 'hanging -> it swings from its top, turning a little in depth, and settles')
OBR('1faa0', [_st(0), _st(20, dy=7, push=.96, pitch=-6), _st(32, dy=-2), _st(45), _st(60, dy=7, push=.96, pitch=-6), _st(72, dy=-2), _st(85), _st(100)], 2.4, 'b',
    'a plunger -> it plunges down (its cup squashing) and pulls back up, twice')
OBR('1faa3', PEND(10), 2.4, (64, 10), 'a bucket -> it swings on its handle, turning a little in depth')
OBR('1f5dc', PRESS(.93, 0, 25), 2.4, 'c', 'a clamp -> it is tightened: it squeezes in and springs back')
OBR('1f512', TIPF(10, 1.03), 2.4, 'c', 'locked -> the shackle springs up out of the body and snaps shut again, the lock tipping',
    extra=lambda s: mv(s, 'sh', IDS((1, 3)), [(0, 'translateY(0px)'), (20, 'translateY(0px)'), (32, 'translateY(-9px)'), (55, 'translateY(-9px)'), (64, 'translateY(1px)'), (70, 'translateY(0px)'), (100, 'translateY(0px)')], 2.4, 'c', 'bd'))
OBR('1f513', TIPF(10, 1.03), 2.4, 'c', 'unlocked -> the open shackle swings round and drops back into the lock with a click, and springs open again',
    extra=lambda s: mv(s, 'sh', IDS((1, 4)), [(0, 'translateY(0px) rotate(0deg)'), (20, 'translateY(0px) rotate(0deg)'), (35, 'translateY(0px) rotate(-8deg)'), (45, 'translateY(9px) rotate(0deg)'), (65, 'translateY(9px) rotate(0deg)'), (80, 'translateY(0px) rotate(0deg)'), (100, 'translateY(0px) rotate(0deg)')], 2.4, (44, 70), 'bd'))
OBR('1f50f 1f510', RING2, 2.4, (64, 120), 'locked with a pen or key -> the lock is rattled to check it, turning quickly each way in depth, twice')
OBR('1f5e1', [_st(0), _st(20, roll=-14, push=.97), _st(32, roll=10, pitch=12, push=1.08), _st(42), _st(100)], 2.4, (30, 100), 'a dagger -> it is drawn back and thrust forward at the viewer, flashing',
    extra=lambda s: gleam(s, 2.4, .4, NOT(GROUND), 'gl', 'bd'))
OBR('2694', RING2, 2.4, 'c', 'crossed swords -> they clash, the swords rattling quickly each way in depth, twice')
OBR('1f52b', [_st(0), _st(12, roll=-10, dx=-3, push=.97), _st(22), _st(44, roll=-10, dx=-3, push=.97), _st(54), _st(100)], 2.4, (90, 100), 'a water pistol -> it squirts, kicking back in the hand, twice')
OBR('1f9f0', HOP(5, 1.06, 0, 30), 2.4, 'b', 'a toolbox -> it is picked up by its handle and set down with a bump')
OBR('1f9f2', [_st(0), _st(15, pitch=12, push=1.1), _st(22, yaw=8, push=1.08), _st(29, yaw=-8, push=1.08), _st(36, push=1.06), _st(50), _st(100)], 2.4, 'c', 'a magnet -> it pulls towards the viewer, quivering with the pull, and lets go')
OBR('1f489', [_st(0), _st(20, dx=3, dy=-3, push=.98), _st(40, dx=-6, dy=6, push=1.06), _st(60, dx=-6, dy=6, push=1.06), _st(80), _st(100)], 2.4, 'c', 'a syringe -> it goes in (down along its needle, nearer) and draws back')
OBR('1f9ec', [_st(0), _st(25, yaw=32, roll=3, push=1.03), _st(50), _st(75, yaw=-32, roll=-3, push=1.03), _st(100)], 4.8, 'c', 'DNA -> the double helix turns each way in depth (the first: a whole turn, paper-thin edge on, rejected 2026-12-10)')
OBR('1f9ea 2697', ROCK(12), 2.4, (64, 118), 'a flask -> it is swirled, rocking each way in depth so the liquid moves')
OBR('1f6cf', [_st(0), _st(25, dy=2, push=.98, pitch=-6), _st(40, dy=-1), _st(55), _st(100)], 2.4, 'b', 'a bed -> it gives as someone lies down, sinking and bouncing back')
OBR('1f6cb', PRESS(.95, -8, 25), 2.4, 'b', 'a couch -> it gives as someone sits down, sinking in and bouncing back')
OBR('1fa91', [_st(0), _st(25, pitch=-14, roll=-4), _st(50), _st(75, pitch=8, roll=3), _st(100)], 2.4, (64, 120), 'a chair -> it rocks back on its legs and forward again, in depth')
RS('1f6aa', _doors, 'a door -> it swings open on its hinges (turning in depth, its far side shading), showing the room beyond, and closes')
OBR('1fa9f', TURN(18, 6, 0, 1.02), 2.4, 'c', 'a window -> it is seen from one side and the other, turning in depth, light on its glass',
    extra=lambda s: gleam(s, 2.4, .4, NOT(GROUND), 'gl', 'bd'))
OBR('1fa9c', [_st(0), _st(25, roll=4, pitch=8), _st(50), _st(75, roll=-4, pitch=8), _st(100)], 2.4, 'b', 'a ladder -> it wobbles as it is climbed, tipping in depth')
OBR('1fa9e', TURN(30, 0, 0, 1.03), 2.4, 'b', 'a mirror -> it is turned on its stand each way in depth, a gleam crossing its glass',
    extra=lambda s: gleam(s, 2.4, .5, NOT(GROUND), 'gl', 'bd'))
OBR('1f6bd', RING2, 2.4, 'b', 'a toilet -> it is flushed: it rumbles, turning quickly each way in depth, twice')
OBR('1f6bf', [_st(0), _st(50, roll=4, push=1.02), _st(100)], 1.2, (100, 26), 'a shower -> the water falls from the head in drops, one after another',
    extra=lambda s: _fall(s, IDS((8, 29)), 9, .8))
OBR('1f6c1', [_st(0), _st(30, pitch=8, push=1.03), _st(60), _st(100)], 2.4, 'b', 'a bathtub -> the bubbles rise from the bath and pop, the tub tipping a little',
    extra=lambda s: _fall(s, INBOX(0, 0, 128, 60), -8, 1.2, 'bd', 'bb'))
OBR('1f9f4', [_st(0), _st(18, dy=3, push=.97), _st(28), _st(46, dy=3, push=.97), _st(56), _st(100)], 2.4, 'b', 'lotion -> the pump is pressed (the bottle sinks), twice')
OBR('1f9f7', TURN(30, 8, 0, 1.03), 2.4, 'c', 'a safety pin -> it is turned to show it, each way in depth')
OBR('1f9fa 1f4e6', HOP(5, 1.06, 0, 30), 2.4, 'b', 'a parcel to carry -> it is picked up and set down with a bump, tipping towards the viewer')
OBR('1f9fb', [_st(0), _st(25, roll=-25, push=1.03), _st(50, roll=-45, push=1.03), _st(75, roll=-25), _st(100)], 2.4, (64, 64), 'a toilet roll -> it rolls round on its axis, unrolling a little, and back')
OBR('1f9fc', [_st(0), _st(20, dx=5, roll=6, yaw=-10), _st(40, dx=-5, roll=-6, yaw=10), _st(60, dx=3, roll=3), _st(80), _st(100)], 2.4, 'b', 'soap -> it slips about, sliding and turning in depth')
OBR('1f9fd', [_st(0), _st(20, push=.9, pitch=-10, dy=3), _st(35, push=1.05), _st(45), _st(60, push=.9, pitch=-10, dy=3), _st(75, push=1.05), _st(85), _st(100)], 2.4, 'b', 'a sponge -> it is squeezed (squashed, away) and springs back, twice')
OBR('1f9ef', RING2, 2.4, 'b', 'a fire extinguisher -> it sprays: it shakes with the jet, turning quickly in depth, twice')
OBR('1f6ac', TIPF(10, 1.02), 2.4, 'c', 'a cigarette -> its smoke curls up and fades while it tips a little',
    extra=lambda s: _fall(s, INBOX(90, 0, 128, 60), -10, 2.4, 'bd', 'sm'))
OBR('26b0 26b1 1f3fa', TURN(22, 4, 0, 1.02), 4.8, 'b', 'an old vessel -> it turns slowly each way in depth, its far side shading')
OBR('1f6e1', [_st(0), _st(20, pitch=14, push=1.14), _st(30, push=1.06), _st(36, push=1.12), _st(60, push=1.12), _st(80), _st(100)], 2.4, 'c', 'a shield -> it is raised at the viewer to block (nearer), takes a knock and lowers')
OBR('2699', [_st(0), _st(50, pitch=10, push=1.02), _st(100)], 4.8, 'c', 'a gear -> it turns steadily round in its plane, tipping a little in depth',
    extra=lambda s: spin(s, 'gr', NOT(GROUND), 4.8, (lambda b: ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2))(s.box(NOT(GROUND))), 'bd', deg=360))
OBR('1f527', [_st(0), _st(25, roll=30), _st(45), _st(70, roll=30), _st(90), _st(100)], 2.4, (98, 30), 'a wrench -> it turns a nut, swinging round its jaw and back, twice')
OBR('1f4d2 1f5d2 1f4d1 1f9fe 1f4b9', TIPF(16, 1.04), 2.4, 'c', 'paper -> it tips towards the viewer to be read, holds and settles back')
OBR('2709', [_st(0), _st(25, pitch=14, yaw=-10, push=1.05), _st(55, pitch=14, yaw=-10, push=1.05), _st(80), _st(100)], 2.4, 'c', 'an envelope -> it is turned towards the viewer, tipping, to be opened, and back')
OBR('2696', [_st(0), _st(25, roll=8), _st(50, roll=-6), _st(70, roll=3), _st(85), _st(100)], 2.4, (64, 30), 'balance scales -> the beam tips one way and the other, settling level')
OBR('26d3 1f517', PEND(12), 2.4, (100, 10), 'a chain -> it swings from its top link, turning in depth')
OBR('26d3-200d-1f4a5', [_st(0), _st(10, push=1.1), _st(20, yaw=10, push=1.06), _st(30, yaw=-10), _st(40), _st(100)], 2.4, 'c', 'a broken chain -> it snaps: it jolts out at the viewer and shakes',
    extra=lambda s: flash(s, 'fl', 64, 64, 24, 2.4, 10, 10))
RS('1f3a1', _ferris, 'a ferris wheel -> the wheel turns, its cabins hanging upright as they go round')
OBR('26fd', TIPF(8, 1.02), 2.4, 'b', 'a fuel pump -> the fuel drop pulses while the pump tips a little',
    extra=lambda s: mv(s, 'dp', C('drop'), [(0, 'scale(1)'), (25, 'scale(1.2)'), (50, 'scale(1)'), (100, 'scale(1)')], 1.2, (lambda b: ((b[0] + b[2]) / 2, b[3]))(s.box(C('drop'))), 'bd'))
RS('1f6a5', lambda s: _lights(s, [(4, 7), (8, 11), (12, 16)], 2), 'traffic light -> the lights take their turn, one lit and the others dimmed, round and round')
RS('1f6a6', lambda s: _lights(s, [(7, 10), (11, 14), (15, 18)], 0), 'traffic light -> the lights take their turn, red, amber, green, one lit and the others dimmed')
OBR('2693', PEND(12), 2.4, (64, 12), 'an anchor -> it swings from its ring, turning in depth, and settles')
OBR('1f6a7', TIPF(6, 1.02), 1.2, 'b', 'roadworks -> the warning lamp flashes on top of the barrier',
    extra=lambda s: flash(s, 'fl', 64, 20, 18, 1.2, 25, 20, '#ffd35a'))
OBR('1fa82', [_st(0), _st(25, roll=10, yaw=8, dy=-2), _st(50, dy=2), _st(75, roll=-10, yaw=-8, dy=-2), _st(100)], 2.4, (64, 10), 'a parachute -> it drifts down, swaying under the canopy, turning in depth')
OBR('1f4ba', [_st(0), _st(30, pitch=-12, roll=-4), _st(60, pitch=-12, roll=-4), _st(85), _st(100)], 2.4, 'b', 'a seat -> it reclines back (tipping away) and comes up again')
OBR('1f387', [_st(0), _st(50, roll=6), _st(100)], 1.2, (30, 120), 'a sparkler -> its sparks fly and twinkle while it is waved a little',
    extra=lambda s: _twinkle_each(s, C('sparkle'), 1.2))
OBR('1f4b7 1f4b6 1f4b5 1f4b4', FLUTTER, 2.4, 'c', 'banknotes -> the notes flutter, tipping over in depth as if counted')
OBR('26fa 1f3aa', SWAY(6, 2), 2.4, 'b', 'a tent -> it billows in the wind, turning a little each way in depth')
OBR('26f2', TIPF(6, 1.02), 1.2, 'b', 'a fountain -> the jets of water rise and fall',
    extra=lambda s: _region(s, (6, 2, 122, 57), '0%,100%{transform:scaleY(1)}50%{transform:scaleY(.86)}', 1.2))
OBR('1fa8e', [_st(0), _st(20, push=.98, dy=1), _st(35, pitch=10, push=1.06, dy=-4), _st(50), _st(100)], 2.4, 'b', 'treasure -> the chest jumps and its gold sparkles, twinkling',
    extra=lambda s: _twinkle_each(s, C('sparkle')))
OBR('1f516', FLUTTER, 2.4, (64, 6), 'a bookmark -> it flutters, tipping in depth from its top')
OBR('1f4ef 1fa8a 1f3ba 1f3b7 1fa88', BLOW, 2.4, 'c', 'a wind instrument -> it is blown: it pushes out at the viewer with each note, twice')
OBR('1fa81', [_st(0), _st(25, roll=10, yaw=12, dy=-3), _st(50, dy=1), _st(75, roll=-10, yaw=-12, dy=-3), _st(100)], 2.4, (64, 40), 'a kite -> it flies, swaying and turning in the wind, tugging on its string')
OBR('1fa80', [_st(0), _st(30, dy=10, roll=180, push=1.04), _st(60, roll=360), _st(100, roll=360)], 2.4, 'c', 'a yo-yo -> it drops down its string spinning and climbs back up')
OBR('1f321', TIPF(10, 1.03), 2.4, 'c', 'a thermometer -> it tips towards the viewer to be read, light running down its glass',
    extra=lambda s: gleam(s, 2.4, .4, NOT(GROUND), 'gl', 'bd'))
OBR('1f6e2', [_st(0), _st(25, roll=6, yaw=14), _st(50), _st(75, roll=-6, yaw=-14), _st(100)], 2.4, 'b', 'an oil drum -> it rocks on its rim, turning in depth')
OBR('1f52a', [_st(0), _st(20, pitch=-14, roll=-10), _st(30, pitch=12, roll=6, push=1.05), _st(40), _st(60, pitch=-14, roll=-10), _st(70, pitch=12, roll=6, push=1.05), _st(80), _st(100)], 2.4, (40, 100),
    'a knife -> it chops, its blade coming down at the viewer, twice')
OBR('1f5fa', [_st(0), _st(25, pitch=18, push=1.04), _st(60, pitch=18, push=1.04), _st(85), _st(100)], 2.4, 'c', 'a map -> it is held out towards the viewer to be read, and settles')
OBR('1f3ac', [_st(0), _st(30, pitch=6), _st(60), _st(100)], 2.4, 'b', 'action! -> the clapstick lifts and snaps shut',
    extra=lambda s: mv(s, 'clap', IDS((16, 23)), [(0, 'rotate(0deg)'), (15, 'rotate(0deg)'), (35, 'rotate(-22deg)'), (45, 'rotate(-22deg)'), (50, 'rotate(2deg)'), (54, 'rotate(0deg)'), (100, 'rotate(0deg)')], 2.4, (14, 48), 'bd'))
OBR('1f3bb 1fa95 1fa89', RING2, 2.4, 'b', 'a stringed instrument -> it is played: it trembles with the notes, turning quickly in depth')
RS('1f941', _sticks, 'a drum -> the sticks strike it in turn, the drum bouncing under each beat')
OBR('1f3b9', RING2, 2.4, 'b', 'a keyboard -> it is played: it trembles with the chords, turning quickly in depth')
OBR('1fa97', [_st(0), _st(25, push=.94, yaw=10), _st(50), _st(75, push=.94, yaw=-10), _st(100)], 2.4, 'c', 'an accordion -> it is squeezed and pulled, turning one way and the other in depth')
OBR('1fa98 1fa87', [_st(0)] + seg(ring3d(8, 14, 6, 100, 1.05), 5, 45)[1:] + seg(ring3d(8, 14, 6, 100, 1.05), 55, 95)[1:] + [_st(100)], 1.2, 'b', 'a percussion instrument -> it is shaken / beaten, rattling quickly in depth')
OBR('1f3a8', TIPF(14, 1.04), 2.4, 'c', 'a palette -> it is held up towards the viewer, the paint catching the light')
OBR('1f9e9', [_st(0), _st(20, push=1.15, dy=-6, roll=8, pitch=12), _st(40, push=.97), _st(48), _st(100)], 2.4, 'c', 'a puzzle piece -> it is lifted and pressed into place with a click')
OBR('1f3ad', [_st(0), _st(25, yaw=26, roll=6, push=1.04), _st(50), _st(75, yaw=-26, roll=-6, push=1.04), _st(100)], 2.4, 'c', 'the masks -> they turn one way and the other in depth, comedy and tragedy')
OBR('1f50d 1f50e', SEARCH, 2.4, 'c', 'a magnifying glass -> it searches, coming nearer and moving about, then goes back')
RS('231b', lambda s: (setattr(s, 'loop', 2.4), ob(s, [_st(0), _st(10)] + [_st(10 + 50 * _smooth(k / 12), roll=360 * k / 12, push=1 - .2 * math.sin(math.pi * k / 12)) for k in range(1, 13)] + [_st(100, roll=360)], 2.4, origin='c', timing='linear', shade=.3)),
   'time is up -> the hourglass is turned over and over in the hand (a whole turn), and stands again')
RS('23f3', _hourglass, 'time passing -> the sand runs: the top empties, the pile grows, grains falling; then it is turned round in depth and starts again')
RS('1f550 1f55c 1f551 1f55d 1f552 1f55e 1f553 1f55f 1f554 1f560 1f555 1f561 1f556 1f562 1f557 1f563 1f558 1f564 1f559 1f565 1f55a 1f566 1f55b 1f567', _clock,
   'a clock -> it tips towards the viewer and the minute hand goes once round the dial, the hour hand keeping the time shown')
RS('2668', _steam, 'hot springs -> the three wisps of steam rise, waving and fading, one after another')
RS('1f488', lambda s: (setattr(s, 'loop', 2.4), ob(s, TURN(10, 0), 2.4, origin='b', shade=.2), scroll(s, 'str', IDS((2, 11)), (0, -18), 2.4, (46, 22, 82, 104), 'bd')),
   'a barber pole -> its stripes climb round and round the pole')
OBR('1f48a', [_st(0)] + [_st(10 + 45 * _smooth(k / 12), roll=360 * k / 12, push=1 - .18 * math.sin(math.pi * k / 12)) for k in range(1, 13)] + [_st(100, roll=360)], 2.4, 'c',
    'a pill -> it tumbles over end over end (a whole turn) and lands', timing='linear')
OBR('1f38e', NOD(10, 30), 2.4, 'b', 'the dolls -> they bow, tipping forward in depth, and straighten')
OBR('1f38f', SWAY(8, 3), 2.4, (16, 120), 'carp streamers -> they wave in the wind on their pole, turning in depth')
OBR('1f3ab 1f39f 1faaa', [_st(0), _st(25, yaw=30, pitch=10, push=1.04), _st(55, yaw=30, pitch=10, push=1.04), _st(80), _st(100)], 2.4, 'c', 'a ticket / card -> it is turned to show it, tipping in depth, and back')
OBR('1f0cf', [_st(0), _st(25, yaw=-35, push=1.05), _st(55, yaw=-35, push=1.05), _st(80), _st(100)], 2.4, 'c', 'the joker -> the card is turned in the hand to show it, in depth')
OBR('1f526', [_st(0), _st(25, roll=-8), _st(50), _st(75, roll=6), _st(100)], 2.4, (100, 100), 'a flashlight -> it sweeps its beam about, the beam flickering',
    extra=lambda s: _blink(s, IDS(1, 2, 3), 'bm', 2.4, (40, 52), .2))
OBR('1f3ee', PEND(8), 2.4, (64, 2), 'a lantern -> it sways from its cord, its glow pulsing',
    extra=lambda s: _blink(s, IDS(0), 'gw', 2.4, (0, 100), .4))
OBR('1f4c7', TURN(22, 8, 0, 1.03), 2.4, 'b', 'a card index -> it is turned to show its cards, each way in depth')
RS('269c 1fa99', lambda s: slab_spin(s), 'a gold emblem -> it spins round like a coin, with its thickness')
OBR('1f56f', TIPF(4, 1.01), 2.4, 'b', 'a candle -> its flame flickers, stretching and leaning',
    extra=lambda s: _flick(s, C('flame'), (64, 50)))
OBR('1fa94', TIPF(6, 1.02), 2.4, 'b', 'a diya lamp -> its flame flickers, stretching and leaning',
    extra=lambda s: _flick(s, C('flame'), (100, 64)))
OBR('1f5bc', PEND(6), 2.4, (64, 4), 'a framed picture -> it swings a little on its nail, turning in depth')
OBR('1f6cd', PEND(10), 2.4, (64, 10), 'shopping bags -> they swing from their handles, turning in depth')
OBR('1f6d2', [_st(0), _st(25, dx=6, roll=-3, yaw=-8), _st(50), _st(75, dx=-6, roll=3, yaw=8), _st(100)], 2.4, 'b', 'a shopping cart -> it is pushed along and back, turning in depth')
OBR('1f6ce', [_st(0), _st(10, dy=1, push=.98)] + seg(ring3d(6, 8, 3, 100, 1.03), 12, 50)[1:] + [_st(100)], 2.4, 'b', 'ding! -> the button is pressed and the bell rings, trembling in depth',
    extra=lambda s: mv(s, 'bt', IDS(8, 9), [(0, 'translateY(0px)'), (6, 'translateY(0px)'), (11, 'translateY(3px)'), (16, 'translateY(0px)'), (100, 'translateY(0px)')], 2.4, 'c', 'bd'))
OBR('1f9ee', RING2, 2.4, 'c', 'an abacus -> it is shaken as the beads are counted, turning quickly in depth')
OBR('1f9eb', TIPF(20, 1.04), 2.4, 'c', 'a petri dish -> it is tipped towards the viewer to look in, and back')
OBR('1f9f9', [_st(0), _st(25, roll=14, dx=4), _st(50), _st(75, roll=-14, dx=-4), _st(100)], 1.2, (70, 10), 'a broom -> it sweeps from side to side')
OBR('1f3b0', RING2, 2.4, 'b', 'a slot machine -> the lever is pulled and the machine rattles as the reels spin',
    extra=lambda s: mv(s, 'lv', IDS((12, 15)), [(0, 'rotate(0deg)'), (8, 'rotate(0deg)'), (18, 'rotate(40deg)'), (30, 'rotate(0deg)'), (100, 'rotate(0deg)')], 2.4, (110, 84), 'bd'))
OBR('1f9bd 1f9bc', [_st(0), _st(30, dx=6, yaw=-8), _st(60, dx=6, yaw=-8), _st(90), _st(100)], 2.4, 'b', 'a wheelchair -> it rolls forward and back, its wheels turning',
    extra=lambda s: _wheels(s, 1.2, 360))
OBR('1f9af', [_st(0), _st(20, roll=-12), _st(30, roll=0), _st(50, roll=12), _st(60), _st(100)], 2.4, (64, 6), 'a white cane -> it taps, sweeping one way and the other')
OBR('1fa78', [_st(0), _st(30, push=1.04, dy=-2), _st(45, dy=3, push=.95), _st(55), _st(100)], 2.4, 'b', 'a drop of blood -> it wells up, swelling, and drips with a squash')
OBR('1fa79', PRESS(.94, -10, 25), 2.4, 'c', 'a plaster -> it is pressed on, flattening, and springs back')
OBR('1fa7a', TURN(24, 6, 0, 1.03), 2.4, 'c', 'a stethoscope -> it turns, listening, each way in depth')
OBR('1fab6', [_st(0), _st(25, roll=16, dx=4, dy=2, yaw=12), _st(50, dy=4), _st(75, roll=-16, dx=-4, dy=2, yaw=-12), _st(100)], 2.4, 'c', 'a feather -> it floats down, rocking from side to side in depth')
OBR('1faa4', [_st(0), _st(30), _st(34, push=1.06, pitch=8), _st(38, yaw=8), _st(42, yaw=-6), _st(48), _st(100)], 2.4, 'b', 'a mousetrap -> it snaps: it jumps at the viewer and shakes')
OBR('1fad6', POUR(-30), 2.4, (64, 110), 'a teapot -> it tips forward to pour and rights itself')
OBR('1faa8 1fab5', TURN(16, 4, 0, 1.02), 4.8, 'b', 'a heavy thing -> it is turned slowly each way in depth')
OBR('1f52e', [_st(0), _st(50, push=1.04), _st(100)], 2.4, 'b', 'a crystal ball -> its glow swells and its sparkle twinkles',
    extra=lambda s: _twinkle_each(s, C('sparkle')))
OBR('1fa85', PEND(12), 2.4, (64, 4), 'a piñata -> it swings from its string, turning in depth')
OBR('1fa86 1f9f8', ROCK(8), 2.4, (64, 120), 'a doll -> it wobbles on its base, turning in depth')
OBR('1faa1', [_st(0), _st(25, dx=-5, dy=5, push=.97), _st(45, dx=4, dy=-4, push=1.05), _st(65, dx=-5, dy=5, push=.97), _st(85), _st(100)], 2.4, 'c', 'a needle -> it stitches, in and out along its length')
OBR('1faa2', [_st(0), _st(30, push=.94, yaw=10), _st(45, push=1.02), _st(55), _st(100)], 2.4, 'c', 'a knot -> it is pulled tight, drawing in, and eases')
OBR('1fa83', [_st(0)] + [_st(5 + 50 * k / 12, roll=360 * k / 12, dx=4 * math.sin(math.pi * k / 12), push=1 - .25 * math.sin(math.pi * k / 12)) for k in range(1, 13)] + [_st(100, roll=360)], 2.4, 'c',
    'a boomerang -> it spins round, flying out and coming back', timing='linear')
OBR('1faa5 1faae 1fa92', SAW(5, -3), 1.2, 'c', 'brushing / combing / shaving -> it strokes back and forth, tipping')
OBR('1faa6', [_st(0), _st(40, pitch=6, push=1.01), _st(80), _st(100)], 4.8, 'b', 'a headstone -> it stands still in the grass, tipping just a little in depth')
OBR('1faa7', [_st(0), _st(25, roll=8, yaw=10), _st(50), _st(75, roll=-8, yaw=-10), _st(100)], 2.4, (64, 124), 'a placard -> it is waved, held up on its stick, turning in depth')
OBR('1fad9', [_st(0), _st(30, yaw=28, push=1.03), _st(60), _st(100)], 2.4, 'b', 'a jar -> it is turned to show it, in depth')
OBR('1f6de', T3((0,), (50, 0, 6, 0, 1.02), (100,)), 2.4, 'c', 'a wheel -> it rolls round and round, tipping a little in depth',
    extra=lambda s: spin(s, 'wl', NOT(GROUND), 2.4, (lambda b: ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2))(s.box(NOT(GROUND))), 'bd'))
OBR('1f6df', BOB(4), 2.4, 'c', 'a ring buoy -> it bobs on the waves, tipping')
OBR('1faac 1f9ff', TURN(22, 6, 0, 1.04), 2.4, 'c', 'a protective charm -> it turns each way in depth, its eye catching the light')
def r_mirror_ball(s, frames=48, dur=4.8):
    """🪩 the mirror ball spins: its round outline stays, the little mirrors go round on it (each frame drawn again
    from the ball's own geometry, turned a little more: a whole turn in `dur`), the light on the mirrors and the
    shine of the ball stay where they are, the sparkles twinkle. (The first squeezed the whole ball to a line and
    back, like a flat disc: rejected 2026-12-10.)"""
    from sets3d import _food_games as fg
    s.loop = dur
    s.kf('mbf', f'0%{{opacity:1}}{num(round(100 / frames, 4))}%,100%{{opacity:0}}')
    out = ''
    for k in range(frames):
        tiles = ''.join(f'<path d="{fg.poly_d(fg.r1(pts))}" fill="{c}"/>' for pts, c in fg.mirror_tiles(spin=-360 * k / frames))
        out += f'<g class="mbf{k}" opacity="{1 if k == 0 else 0}">{tiles}</g>'
        s.extra_css += f'.mbf{k}{{animation:mbf {num(dur)}s step-end {num(round(k * dur / frames - dur, 4))}s infinite}}'
    g = s.group('mb', C('tiles'), None, 'c')
    g.render = lambda inner: out
    _twinkle_each(s, C('sparkle'))


RS('1faa9', r_mirror_ball, 'a mirror ball -> it spins: the round ball stays, its little mirrors go round on it, the light stays; sparkles twinkle')
OBR('1faab', TIPF(6, 1.02), 2.4, 'c', 'a low battery -> its last red bar blinks, the battery tipping a little',
    extra=lambda s: _blink(s, IDS((3, 5)), 'bl', 1.2, (20, 70), .15))
OBR('1fa7b', TIPF(12, 1.03), 2.4, 'c', 'an x-ray -> it is held up to the light, a gleam crossing it',
    extra=lambda s: gleam(s, 2.4, .45, NOT(GROUND), 'gl', 'bd'))
OBR('1fae7', [_st(0), _st(25, dy=-5, push=1.05, roll=4), _st(50, dy=-2), _st(75, dy=-6, push=1.04, roll=-4), _st(100)], 2.4, 'c', 'bubbles -> they float up, wobbling and swelling')
OBR('1fabd', [_st(0), _st(25, yaw=45, push=1.03), _st(50), _st(75, yaw=45, push=1.03), _st(100)], 1.2, (112, 60), 'a wing -> it flaps, turning in depth from its root')
OBR('1faad', [_st(0), _st(25, roll=-12, yaw=10), _st(50), _st(75, roll=12, yaw=-10), _st(100)], 1.2, (64, 112), 'a folding fan -> it fans, turning one way and the other')
OBR('1fa8f', STRIKE(20), 2.4, (88, 20), 'a shovel -> it digs, its blade pushed forward at the viewer and lifted')
OBR('1f9e8', RING2, 2.4, 'b', 'a firecracker -> its fuse sparks and it rattles, about to go off',
    extra=lambda s: _twinkle_each(s, C('sparkle'), 1.2))
OBR('1f9e7', TIPF(14, 1.04), 2.4, 'c', 'a red envelope -> it is held out towards the viewer, a gleam crossing it',
    extra=lambda s: gleam(s, 2.4, .4, NOT(GROUND), 'gl', 'bd'))
OBR('1f3a0', [_st(0), _st(25, dy=-6, pitch=8), _st(50), _st(75, dy=4, pitch=-6), _st(100)], 2.4, 'c', 'a carousel horse -> it rides up and down its pole, rocking in depth')

# ---------------------------------------------------------------- P3: flags

def f_crossed(s):  # 🎌 the two crossed flags flap in depth round their poles, one after the other
    s.loop = 2.4
    for k, neg in enumerate((True, False)):
        sel = lambda lf, neg=neg: 'cloth' in lf.classes and (float(lf.data.get('W', 1)) < 0) == neg   # noqa: E731
        b = s.box(sel)
        hx = b[2] if neg else b[0]                      # the hoist: the side along the pole
        sg = 1 if neg else -1
        o = 50 * k
        pts = [(0, 0), (20, 34), (38, -8), (58, 22), (78, -4), (100, 0)]
        stops = sorted({(((p + o) % 100), y) for p, y in pts} | {(0, 0), (100, 0)})
        if o:
            stops = [(p, y) for p, y in stops if p not in (0, 100) or y == 0]
            stops = [(0, 0)] + [(p, y) for p, y in stops if 0 < p < 50] + [(50, 0)] + [(p, y) for p, y in stops if 50 < p < 100] + [(100, 0)]
            stops = [(p, 0) if p < 50 else (p, y) for p, y in stops]
            stops = [(0, 0), (50, 0)] + [(50 + q * .5, y) for q, y in pts[1:-1]] + [(100, 0)]
            stops = sorted(set(stops))
        else:
            stops = [(q * .5, y) for q, y in pts[:-1]] + [(50, 0), (100, 0)]
        solid3d(s, f'fl{k}', sel, [_st(p, yaw=sg * y) for p, y in stops], 2.4, (hx, (b[1] + b[3]) / 2), None, 'ease-in-out', 0.0, .4)


RS('1f38c', f_crossed, 'crossed flags -> the two flags flap round their poles in depth, one after the other, catching the light')


#@@P3END@@


#@@NEXT@@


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
        apply_turns(s)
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


TOP = os.path.join(HERE, 'animated-keep.txt')     # the emojis kept animated (by section of the add-on), one per line


def _top():
    try:
        return {ln.strip() for ln in open(TOP, encoding='utf-8') if ln.strip() and not ln.lstrip().startswith('#')}
    except FileNotFoundError:
        return None


KEEP = _top()


def kept(name):
    """Is this emoji animated: its base (the skin tones taken out) is in animated-top500.txt."""
    return KEEP is None or re.sub(r'-1f3f[b-f]', '', name) in KEEP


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
    if names is not None:
        names = [n for n in names if kept(n)]          # only the kept emojis are animated
    if args.export_only:
        names = names or sorted(f[:-4] for f in os.listdir(os.path.join(OUT, 'svg')) if f.endswith('.svg') and kept(f[:-4]))
        export(names, args.jobs)
        return
    if args.mark:
        sets = [args.set] if args.set else None
        if names is None:
            build_marked(sets, [f for f in meta if kept(f) and (sets is None or meta[f][4] in sets)])
            return
        build_marked(sets, names)
    if names is None:
        names = [f for f in meta if kept(f) and os.path.isfile(os.path.join(SVG3D, f'{f}.svg'))]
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
