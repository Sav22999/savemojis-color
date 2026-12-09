#!/usr/bin/env python3
"""
SavEmojis Color 3D — writes svg3d/<code points>.svg from tools/sets3d/, checks every file, draws review sheets.

    python3 tools/draw3d.py --set animals              # tools/sets3d/animals.py -> svg3d/
    python3 tools/draw3d.py --set animals --missing    # what that set still has to draw
    python3 tools/draw3d.py --set animals --sheet      # + preview/sheets3d/animals-<n>.png (flat | 3D, 64 px and 20 px)
    python3 tools/draw3d.py --set animals --sheet --only 1f436,1f431   # a sheet of some drawings only
    python3 tools/draw3d.py                            # every set that exists
    python3 tools/draw3d.py --gallery                  # preview/gallery3d/<set>.png: every base emoji (no skin tones)

The sets are tools/sets3d/<set>.py with drawings() -> {file name: [SVG elements]}, and they own the
same groups of data/emoji-test.txt as tools/sets/ (see SETS in tools/draw.py). Every file is checked for the features
the font converter accepts (check() below) and its size is reported. The style is in STYLE3D.md.
"""

import argparse
import importlib
import os
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
OUT = os.path.join(ROOT, 'svg3d')
sys.path.insert(0, HERE)
from draw import SETS, CHROME, unicode_list, owner  # noqa: E402

PER_SHEET = 96
TONES = ('1f3fb', '1f3fc', '1f3fd', '1f3fe', '1f3ff')

ALLOWED = {
    'svg': {'xmlns', 'viewBox'},
    'g': {'transform'},
    'defs': set(),
    'circle': {'cx', 'cy', 'r', 'fill', 'fill-opacity', 'transform', 'fill-rule'},
    'ellipse': {'cx', 'cy', 'rx', 'ry', 'fill', 'fill-opacity', 'transform', 'fill-rule'},
    'rect': {'x', 'y', 'width', 'height', 'rx', 'ry', 'fill', 'fill-opacity', 'transform', 'fill-rule'},
    'path': {'d', 'fill', 'fill-opacity', 'transform', 'fill-rule'},
    'polygon': {'points', 'fill', 'fill-opacity', 'transform', 'fill-rule'},
    'linearGradient': {'id', 'x1', 'y1', 'x2', 'y2', 'gradientUnits', 'gradientTransform'},
    'radialGradient': {'id', 'cx', 'cy', 'r', 'fx', 'fy', 'gradientUnits', 'gradientTransform'},
    'stop': {'offset', 'stop-color', 'stop-opacity'},
}
HEX = re.compile(r'^#[0-9a-f]{6}$')


def svg_doc(parts):
    body = '\n  '.join(p for p in parts if p)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128">\n  {body}\n</svg>\n'


def check(name, data):
    """Problems of one file: unknown elements or attributes, bad colours, missing or duplicate gradient ids."""
    problems = []
    try:
        root = ET.fromstring(data)
    except ET.ParseError as e:
        return [f'not XML: {e}']
    ids, refs = set(), set()
    for el in root.iter():
        tag = el.tag.split('}')[-1]
        if tag not in ALLOWED:
            problems.append(f'element <{tag}>')
            continue
        for k, v in el.attrib.items():
            if k not in ALLOWED[tag]:
                problems.append(f'<{tag}> attribute {k}')
            if k == 'id':
                if v in ids:
                    problems.append(f'duplicate id {v}')
                ids.add(v)
            if k in ('fill', 'stop-color'):
                m = re.match(r'^url\(#([\w-]+)\)$', v)
                if m:
                    refs.add(m.group(1))
                elif not HEX.match(v):
                    problems.append(f'colour {v}')
            if k == 'gradientUnits' and v not in ('userSpaceOnUse', 'objectBoundingBox'):
                problems.append(f'gradientUnits {v}')
        if tag in ('linearGradient', 'radialGradient') and not list(el):
            problems.append(f'gradient without stops {el.get("id")}')
    for r in refs - ids:
        problems.append(f'url(#{r}) not defined')
    key = 'g' + name.replace('-', '_') + '_'
    for i in ids:
        if not i.startswith(key):
            problems.append(f'id {i} not prefixed with {key}')
    return problems



def write_sheets(name, files, labels):
    """Contact sheets: for every drawing the flat one and the 3D one at 64 px, then the 3D one at 20 px."""
    d = os.path.join(ROOT, 'preview', 'sheets3d')
    os.makedirs(d, exist_ok=True)
    for i in range(0, len(files), PER_SHEET):
        part = files[i:i + PER_SHEET]
        cells = ''.join(
            f'<div><span class="r"><img src="../../svg/{f}.svg"><img src="../../svg3d/{f}.svg">'
            f'<img class="s" src="../../svg3d/{f}.svg"></span><span class="l">{labels.get(f, f)}</span></div>'
            for f in part)
        html = os.path.join(d, f'{name}-{i // PER_SHEET + 1}.html')
        open(html, 'w', encoding='utf-8').write(
            '<!doctype html><meta charset="utf-8"><style>body{margin:8px;font:9px sans-serif;background:#f3efe6;'
            'display:grid;grid-template-columns:repeat(8,1fr);gap:4px}div{display:grid;justify-items:center;'
            'background:#fff;border-radius:8px;padding:4px}.r{display:flex;align-items:center;gap:3px}'
            'img{width:64px;height:64px}img.s{width:20px;height:20px}.l{color:#666;text-align:center;overflow:hidden;'
            'max-height:22px}</style>' + cells)
        rows = (len(part) + 7) // 8
        png = html[:-5] + '.png'
        subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--allow-file-access-from-files', '--hide-scrollbars',
                        f'--window-size=1500,{max(200, rows * 104 + 20)}', f'--screenshot={png}', 'file://' + html],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300)
        print(f'sheet: {png}')


def write_gallery(name, files, labels):
    """One page per set with every 3D drawing at 72 px (skin-tone variants left out), for looking at the whole set."""
    d = os.path.join(ROOT, 'preview', 'gallery3d')
    os.makedirs(d, exist_ok=True)
    files = [f for f in files if not any(t in f.split('-') for t in TONES)]
    cells = ''.join(f'<img src="../../svg3d/{f}.svg" title="{labels.get(f, f)}">' for f in files)
    html = os.path.join(d, f'{name}.html')
    open(html, 'w', encoding='utf-8').write(
        '<!doctype html><meta charset="utf-8"><style>body{margin:12px;background:#fff;display:grid;'
        'grid-template-columns:repeat(16,72px);gap:6px}img{width:72px;height:72px}</style>' + cells)
    rows = (len(files) + 15) // 16
    png = html[:-5] + '.png'
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--allow-file-access-from-files', '--hide-scrollbars',
                    '--force-device-scale-factor=1', f'--window-size={16 * 78 + 18},{rows * 78 + 24}',
                    f'--screenshot={png}', 'file://' + html],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300)
    print(f'gallery: {png} ({len(files)} emojis)')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--set', choices=list(SETS))
    ap.add_argument('--missing', action='store_true')
    ap.add_argument('--sheet', action='store_true')
    ap.add_argument('--gallery', action='store_true')
    ap.add_argument('--only', help='comma-separated file names: write and show only these')
    args = ap.parse_args()

    wanted, labels = {}, {}
    for f, e, n, g, s in unicode_list():
        wanted.setdefault(owner(g, s), []).append(f)
        labels[f] = f'{e} {n}'
    only = set(args.only.split(',')) if args.only else None
    os.makedirs(OUT, exist_ok=True)

    names = [args.set] if args.set else [n for n in SETS if os.path.isfile(os.path.join(HERE, 'sets3d', f'{n}.py'))]
    for name in names:
        result = importlib.import_module(f'sets3d.{name}').drawings()
        mine = wanted.get(name, [])
        foreign = sorted(set(result) - set(mine))
        if foreign:
            print(f'{name}: not in its groups (or not in emoji-test.txt): {", ".join(foreign[:20])}')
        bad, sizes = 0, []
        for f, parts in result.items():
            if only and f not in only:
                continue
            data = parts if isinstance(parts, str) else svg_doc(parts)
            problems = check(f, data)
            if problems:
                bad += 1
                print(f'  {f}: ' + '; '.join(sorted(set(problems))[:8]))
            sizes.append((len(data.encode()), f))
            path = os.path.join(OUT, f'{f}.svg')
            if not os.path.isfile(path) or open(path, encoding='utf-8').read() != data:
                open(path, 'w', encoding='utf-8').write(data)
        todo = [f for f in mine if f not in result]
        if sizes:
            avg = sum(s for s, _ in sizes) / len(sizes) / 1024
            big = ', '.join(f'{f} {s // 1024} KB' for s, f in sorted(sizes, reverse=True)[:5])
            print(f'{name}: {len(sizes)} written, {bad} with problems, {len(todo)} missing of {len(mine)}; '
                  f'average {avg:.1f} KB, largest: {big}')
        if args.missing:
            for f in todo:
                print(f'  {f}  {labels[f]}')
        if args.sheet:
            files = [f for f in mine if f in result] + foreign
            write_sheets(name, [f for f in files if not only or f in only], labels)
        if args.gallery:
            write_gallery(name, [f for f in mine if f in result] + foreign, labels)


if __name__ == '__main__':
    main()
