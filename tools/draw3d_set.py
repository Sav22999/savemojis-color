#!/usr/bin/env python3
"""
SavEmojis Color 3D (style B) — writes the SVG files of the full 3D sets, checks them, draws review sheets.

    python3 tools/draw3d_set.py --set animals              # tools/sets3d_b/animals.py -> svg3d-b/
    python3 tools/draw3d_set.py --set animals --missing    # what that set still has to draw
    python3 tools/draw3d_set.py --set animals --sheet      # + preview/sheets3d/animals-<n>.png (flat | 3D, 64 px and 20 px)
    python3 tools/draw3d_set.py --set animals --sheet --only 1f436,1f431   # a sheet of some drawings only
    python3 tools/draw3d_set.py                            # every set that exists

The sets are tools/sets3d_b/<set>.py with drawings() -> {file name: [SVG elements]} (as the sample), and they own the
same groups of data/emoji-test.txt as tools/sets/ (see SETS in tools/draw.py). Every file is checked for the features
the font converter accepts (tools/draw3d.py check) and its size is reported. The style is in STYLE3D-B.md.
"""

import argparse
import importlib
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
OUT = os.path.join(ROOT, 'svg3d-b')
sys.path.insert(0, HERE)
from draw import SETS, CHROME, unicode_list, owner  # noqa: E402
from draw3d import check, svg_doc  # noqa: E402

PER_SHEET = 96


def write_sheets(name, files, labels):
    """Contact sheets: for every drawing the flat one and the 3D one at 64 px, then the 3D one at 20 px."""
    d = os.path.join(ROOT, 'preview', 'sheets3d')
    os.makedirs(d, exist_ok=True)
    for i in range(0, len(files), PER_SHEET):
        part = files[i:i + PER_SHEET]
        cells = ''.join(
            f'<div><span class="r"><img src="../../svg/{f}.svg"><img src="../../svg3d-b/{f}.svg">'
            f'<img class="s" src="../../svg3d-b/{f}.svg"></span><span class="l">{labels.get(f, f)}</span></div>'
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


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--set', choices=list(SETS))
    ap.add_argument('--missing', action='store_true')
    ap.add_argument('--sheet', action='store_true')
    ap.add_argument('--only', help='comma-separated file names: write and show only these')
    args = ap.parse_args()

    wanted, labels = {}, {}
    for f, e, n, g, s in unicode_list():
        wanted.setdefault(owner(g, s), []).append(f)
        labels[f] = f'{e} {n}'
    only = set(args.only.split(',')) if args.only else None
    os.makedirs(OUT, exist_ok=True)

    names = [args.set] if args.set else [n for n in SETS if os.path.isfile(os.path.join(HERE, 'sets3d_b', f'{n}.py'))]
    for name in names:
        result = importlib.import_module(f'sets3d_b.{name}').drawings()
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


if __name__ == '__main__':
    main()
