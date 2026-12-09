#!/usr/bin/env python3
"""
SavEmojis Color 3D — writes svg3d/<code points>.svg from tools/sets3d/<set>.py, checks that every file uses only the
features the COLRv1 converter accepts, and draws a comparison page (current flat drawing / new 3D drawing).

    python3 tools/draw3d.py                    # the sample set -> svg3d/ + check
    python3 tools/draw3d.py --compare          # + preview/sample3d.html and preview/sample3d.png
    python3 tools/draw3d.py --sheet            # + a big review sheet of the 3D drawings only (preview/sample3d-big.png)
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
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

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


def shoot(html, png, w, h):
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--allow-file-access-from-files', '--hide-scrollbars',
                    '--force-device-scale-factor=1', f'--window-size={w},{h}', f'--screenshot={png}', 'file://' + html],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)


def compare(names, labels):
    """preview/sample3d.html (+ .png): flat and 3D side by side, 96 px and 24 px, on a light and a dark background."""
    def cell(f, bg, fg):
        a, b = f'../svg/{f}.svg', f'../svg3d/{f}.svg'
        return (f'<div class="c" style="background:{bg};color:{fg}"><img src="{a}" class="b"><img src="{b}" class="b">'
                f'<span class="s"><img src="{a}"><img src="{b}"></span></div>')
    rows = ''.join(f'<div class="e"><div class="l">{labels.get(f, f)}</div><div class="p">{cell(f, "#ffffff", "#333")}'
                   f'{cell(f, "#1e1f24", "#ddd")}</div></div>' for f in names)
    html = os.path.join(ROOT, 'preview', 'sample3d.html')
    open(html, 'w', encoding='utf-8').write(
        '<!doctype html><meta charset="utf-8"><title>SavEmojis Color 3D + glass — sample</title><style>'
        'body{margin:12px;font:12px system-ui,sans-serif;background:#f3f0ea;color:#333}'
        'h1{font-size:16px;margin:0 0 4px}p{margin:0 0 10px;color:#666}'
        '.g{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}'
        '.e{background:#fff;border-radius:10px;padding:6px;box-shadow:0 1px 2px #0001}.l{font-size:11px;color:#555;margin:0 0 4px 4px}'
        '.p{display:grid;grid-template-columns:1fr 1fr;gap:4px}.c{display:flex;align-items:center;gap:4px;border-radius:8px;padding:6px}'
        '.b{width:96px;height:96px}.s{display:flex;flex-direction:column;gap:6px;margin-left:2px}.s img{width:24px;height:24px}'
        '</style><h1>SavEmojis Color — 3D + glass sample</h1><p>In each box: current flat drawing, new 3D + glass drawing (96 px), then both at 24 px; '
        'light and dark background.</p><div class="g">' + rows + '</div>')
    png = html[:-5] + '.png'
    shoot(html, png, 1760, 80 + ((len(names) + 2) // 3) * 152)
    print(f'compare: {html}\n         {png}')


def sheet(names, labels):
    html = os.path.join(ROOT, 'preview', 'sample3d-big.html')
    cells = ''.join(f'<div><img src="../svg3d/{f}.svg" class="b"><div class="m"><img src="../svg3d/{f}.svg" class="s">'
                    f'<img src="../svg3d/{f}.svg" class="t"></div></div>' for f in names)
    open(html, 'w', encoding='utf-8').write(
        '<!doctype html><meta charset="utf-8"><style>body{margin:8px;background:#fff;display:grid;'
        'grid-template-columns:repeat(8,1fr);gap:6px}div{display:flex;align-items:center;gap:4px}'
        '.b{width:128px;height:128px}.m{flex-direction:column}.s{width:24px;height:24px}.t{width:20px;height:20px}</style>' + cells)
    png = html[:-5] + '.png'
    shoot(html, png, 1440, 20 + ((len(names) + 7) // 8) * 140)
    print(f'sheet: {png}')


def labels_from_data():
    out = {}
    try:
        from draw import unicode_list
        for f, e, n, g, s in unicode_list():
            out[f] = f'{e} {n}'
    except Exception:
        pass
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--set', default='sample')
    ap.add_argument('--only', help='comma separated file names to write')
    ap.add_argument('--compare', action='store_true')
    ap.add_argument('--sheet', action='store_true')
    args = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    result = importlib.import_module(f'sets3d.{args.set}').drawings()
    only = set(args.only.split(',')) if args.only else None
    bad = 0
    for f, parts in result.items():
        if only and f not in only:
            continue
        data = svg_doc(parts)
        problems = check(f, data)
        if problems:
            bad += 1
            print(f'{f}: ' + '; '.join(sorted(set(problems))[:8]))
        open(os.path.join(OUT, f'{f}.svg'), 'w', encoding='utf-8').write(data)
    print(f'{len(result)} drawings written to svg3d/, {bad} with problems')
    labels = labels_from_data()
    names = list(result)
    if args.compare:
        compare(names, labels)
    if args.sheet:
        sheet(names, labels)


if __name__ == '__main__':
    main()
