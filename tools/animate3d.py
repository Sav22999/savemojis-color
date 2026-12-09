#!/usr/bin/env python3
"""
SavEmojis Color Animated 2.0 — every 3D emoji of svg3d/ with a short loop (tools/animate.py is the 1.x set, on svg/).

    python3 tools/animate3d.py --mark                    # animated3d/marked/: the 3D drawings with their parts named
    python3 tools/animate3d.py --sample --export         # the review sample -> animated3d/svg|webp|gif
    python3 tools/animate3d.py --only 1f602 2764 --export
    python3 tools/animate3d.py                           # every emoji (needs --mark first)
    python3 tools/animate3d.py --sample --sheet DIR      # + contact sheets of the sample (animated WebP and PNG frames)

How it works :

1. The parts. The drawings are code: the shared helpers of the kits that draw an eye, a closed eye, a brow, a mouth,
   a tongue, a tear, a heart, a cheek, a wheel and its spokes, a cloud, a rain drop, a sun's rays, a wisp of steam, a
   sparkle, a flag's cloth, a person's head... name what they draw with kit3d.mark() (some drawings also name their
   own key parts the same way). With markers off (svg3d/, the fonts) nothing changes, byte for byte. `--mark` runs the
   sets with markers on and writes animated3d/marked/<file>.svg: the same drawing, each element with class="<part>"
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

--export needs Google Chrome (frames), img2webp (libwebp) and ffmpeg: animated3d/webp/ (256 px), animated3d/gif/ (160 px).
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
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
sys.path.insert(0, HERE)
from draw import SETS, CHROME, unicode_list, owner  # noqa: E402
import anim3d_geom as geo  # noqa: E402

SVG3D = os.path.join(ROOT, 'svg3d')
OUT = os.path.join(ROOT, 'animated3d')
MARKED = os.path.join(OUT, 'marked')
NS = 'http://www.w3.org/2000/svg'
ET.register_namespace('', NS)
FPS = 25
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
    """Run the sets with markers on; write animated3d/marked/; check marked - markers == svg3d."""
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
    print(f'marked: {n} files -> animated3d/marked/; markers removed == svg3d: {n - len(bad)} of {n}')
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
    'twinkle': '0%,100%{transform:scale(1);opacity:1}50%{transform:scale(.4);opacity:.4}',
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
    'steam': '0%{transform:translateY(10px) scale(.8,.6);opacity:0}35%{opacity:1}100%{transform:translateY(-1px) scale(1,1);opacity:0}',
    'rain': '0%{transform:translateY(-8px);opacity:0}30%{opacity:1}75%{opacity:1}100%{transform:translateY(3px);opacity:0}',
    'tick': '0%,45%,50%,95%,100%{transform:rotate(0)}47%{transform:rotate(1.5deg)}97%{transform:rotate(-1.5deg)}',
    'swing': '0%,100%{transform:rotate(-5deg)}50%{transform:rotate(5deg)}',
    'flutter': '0%,100%{transform:scale(1,1)}50%{transform:scale(1,.82)}',
    'flap': '0%{transform:scaleX(1)}100%{transform:scaleX(.35)}',
    'gleam': '0%,55%{transform:translateX(0)}100%{transform:translateX(250px)}',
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

def gleam(scene, loop=2.4, op=.35):
    """A soft band of light sweeps across the drawing (clipped to its silhouette): for things that do not move."""
    gid = f'gl_{scene.name.replace("-", "_")}'
    g = scene.group('all', ALL)
    scene.extra_defs += (f'<linearGradient id="{gid}b" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
                         f'<stop offset=".5" stop-color="#fff" stop-opacity="{num(op)}"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>'
                         f'</linearGradient><filter id="{gid}f"><feColorMatrix values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 1 0"/></filter>')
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
            return jab(scene, _dir(name), 3 * k)
        if sub == 'hand-fingers-open':
            return whole(scene, 'wave', .6, piv, alt=True)
        if sub == 'hand-fingers-closed':
            return W('pump', .6, piv)
        if sub == 'hands':
            return W('press', 1.2, 'b')
        if sub == 'body-parts':
            eyes_blink(scene, None, 2.4)
            scene.loop = 2.4
            return W('breathe', 2.4, 'b')
        return W('hope', .6, piv)
    if set_ == 'people':
        return people(scene, meta)
    if group_ == 'Animals & Nature':
        scene.loop = 2.4
        if sub.startswith('plant'):
            return W('sway', 2.4, 'b')
        if sub == 'animal-bug':
            if 'butterfly' in lname or 'bee' in lname or 'fly' in lname:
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
    s.group('hand', NOT(C('lines')), A('wave', .6, alt=True), 'b')
    s.group('la', AND(C('lines'), lambda lf: lf.data.get('side') == '0'), A('lines', .6, alt=True), 'c')
    s.group('lb', AND(C('lines'), lambda lf: lf.data.get('side') == '1'), A('lines', .6, 'ease-in-out', -.6, alt=True), 'c')
    s.kf('lines', '0%{opacity:1}100%{opacity:.15}')


@rich('1f44d')
def thumbs_up(s):  # 👍 pumped up, twice (around the wrist in the cuff, on the left)
    s.loop = 1.6
    s.group('hand', ALL, A('pumpt', .8), lambda b: (b[0] + 18, b[3] - 18))
    s.kf('pumpt', '0%,70%,100%{transform:translateY(0) rotate(0)}35%{transform:translateY(-3px) rotate(-4deg)}')


@rich('1f64f')
def folded_hands(s):  # 🙏 the hands press together, the rays glow
    s.loop = 2.4
    s.group('hands', NOT(C('rays')), A('press', 2.4), 'b')
    s.each('r', C('rays'), A('rays', 1.2), 'c', stagger=.6)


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
    s.each('r', C('drop'), A('rain', .6, 'ease-in'), 'c', stagger=.15)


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
    s.each('s', C('sparkle'), A('sparkle', 1.2), 'c', stagger=.4)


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

def animate(name, meta):
    """The animated SVG of one emoji: its choreography (RICH) or its category motion, made gentler until nothing
    leaves the tile."""
    fn = RICH.get(base_of(name))
    for k in (1.0, .8, .6, .45, .3):
        s = Scene(name)
        s.amp = k
        if fn:
            fn(s)
        else:
            category(s, meta)
        over, who = envelope(s)
        if over <= .5:
            break
    tier = ('rich' if fn else 'category') + ('' if k == 1 else f' x{k}')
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


def render_frames(items, tmp, big=256):
    """items: [(key, svg text, loop)] -> {key: [PNG paths]} (every frame of every loop, drawn by Chrome in pages)."""
    from PIL import Image
    cells = []
    for key, text, loop in items:
        for i in range(round(loop * FPS)):
            fn = f'{key}-{i:03d}.svg'
            open(os.path.join(tmp, fn), 'w', encoding='utf-8').write(paused(text, i / FPS))
            cells.append((key, i, fn))
    cols = 16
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
        subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--allow-file-access-from-files', '--hide-scrollbars',
                        '--force-device-scale-factor=1', '--default-background-color=00000000',
                        f'--window-size={cols * big},{rows * big}', '--virtual-time-budget=5000', f'--screenshot={shot}',
                        'file://' + os.path.join(tmp, 'grid.html')],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        grid = Image.open(shot).convert('RGBA')
        for k, (key, i, _) in enumerate(page):
            x, y = (k % cols) * big, (k // cols) * big
            p = os.path.join(tmp, 'png', f'{key}-{i:03d}.png')
            grid.crop((x, y, x + big, y + big)).save(p)
            out.setdefault(key, []).append(p)
    return out


def export(names, texts, loops, sizes=(('webp', 256), ('gif', 160))):
    from PIL import Image
    for tool in ('img2webp', 'ffmpeg'):
        if not shutil.which(tool):
            sys.exit(f'--export needs {tool}')
    with tempfile.TemporaryDirectory() as tmp:
        frames = render_frames([(n, texts[n], loops[n]) for n in names], tmp)
        for kind, _ in sizes:
            os.makedirs(os.path.join(OUT, kind), exist_ok=True)
        for n in names:
            for kind, size in sizes:
                files = frames[n]
                if size != 256:
                    files = []
                    for f in frames[n]:
                        g = f[:-4] + f'-{size}.png'
                        Image.open(f).resize((size, size), Image.LANCZOS).save(g)
                        files.append(g)
                out = os.path.join(OUT, kind, f'{n}.{kind}')
                if kind == 'webp':
                    subprocess.run(['img2webp', '-loop', '0', '-lossy', '-q', '82', '-m', '4', '-d', str(1000 // FPS)] + files + ['-o', out],
                                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                else:
                    lst = os.path.join(tmp, 'list.txt')
                    open(lst, 'w').write(''.join(f"file '{f}'\nduration {1 / FPS}\n" for f in files))
                    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-filter_complex',
                                    'split[a][b];[a]palettegen=reserve_transparent=1:max_colors=255[p];[b][p]paletteuse=alpha_threshold=128',
                                    '-r', str(FPS), '-loop', '0', out], check=True)
    print(f'{len(names)} emojis -> animated3d/webp/ (256 px), animated3d/gif/ (160 px)')


def sheets(names, texts, loops, outdir, labels):
    """Review sheets of the sample: an animated WebP contact sheet at 128 px and at 24 px (looping over 4.8 s), and
    PNG frames of the 128 px sheet."""
    from PIL import Image, ImageDraw
    os.makedirs(outdir, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        frames = render_frames([(n, texts[n], loops[n]) for n in names], tmp)
        cols = 8
        rows = (len(names) + cols - 1) // cols
        n_frames = round(CYCLE * FPS / 2)            # 12.5 fps for the sheets
        for cell, lab, tag in ((128, 18, '128'), (24, 0, '24')):
            pad = 8 if cell == 128 else 6
            W, H = cols * (cell + pad) + pad, rows * (cell + pad + lab) + pad
            files = []
            cache = {}
            for fi in range(n_frames):
                t = fi * 2 / FPS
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
                if tag == '128' and fi in (0, 8, 16, 24, 40):
                    img.save(os.path.join(outdir, f'sheet-128-frame-t{t:.2f}s.png'))
            out = os.path.join(outdir, f'sample-{tag}px.webp')
            subprocess.run(['img2webp', '-loop', '0', '-lossy', '-q', '85', '-m', '4', '-d', str(2000 // FPS)] + files + ['-o', out],
                           check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            if tag == '24':
                big = [Image.open(f) for f in files[::1]]
                gif = os.path.join(outdir, 'sample-24px.gif')
                big[0].save(gif, save_all=True, append_images=big[1:], duration=2000 // FPS, loop=0)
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
    ap.add_argument('--mark', action='store_true', help='write animated3d/marked/ (the drawings with their parts named)')
    ap.add_argument('--set', choices=list(SETS), help='with --mark: one set only')
    ap.add_argument('--only', nargs='+', help='only these emojis (file names)')
    ap.add_argument('--sample', action='store_true', help='only the review sample')
    ap.add_argument('--export', action='store_true', help='also write the WebP and GIF files')
    ap.add_argument('--sheet', help='write review sheets of these emojis into this folder')
    args = ap.parse_args()
    meta = info()
    names = args.only or (SAMPLE if args.sample else None)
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
    print(f'{len(names)} animated SVG files -> animated3d/svg/ ({", ".join(f"{k} {v}" for k, v in count.items())}); '
          f'average {sum(sizes) / len(sizes) / 1024:.1f} KB')
    if args.export:
        export(names, texts, loops)
    if args.sheet:
        sheets(names, texts, loops, args.sheet, {f: f'{meta[f][0]} {meta[f][1]}' for f in names})


if __name__ == '__main__':
    main()
