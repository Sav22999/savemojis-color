#!/usr/bin/env python3
"""
SavEmojis Color 3D: finds drawings that run past the edges of their 128 × 128 tile, which the tile then cuts off.

    python3 tools/clip3d.py                 # every file in svg3d/
    python3 tools/clip3d.py --set people    # one set (the groups of tools/draw.py SETS)

Every drawing is rendered with a wider viewBox (a margin of M units on every side). The ink found outside the real tile
is measured per side; files whose ink there goes past a faint threshold are listed, worst first, with the sides, and
preview/clip3d/<n>.png shows them with the tile outlined.
"""

import argparse
import os
import subprocess
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
sys.path.insert(0, HERE)
from draw import CHROME, unicode_list, owner  # noqa: E402

M = 24                  # margin in drawing units
SCALE = 0.5             # px per unit in the test render
CELL = int((128 + 2 * M) * SCALE)
COLS = 40
PER_PAGE = 800
TMP = os.path.join(ROOT, 'preview', 'clip3d', str(os.getpid()))  # one folder per run: runs may overlap


def render(files, page):
    """One page with every file drawn with the wider viewBox; returns the screenshot as an RGB array."""
    os.makedirs(TMP, exist_ok=True)
    cells = []
    for f in files:
        data = open(os.path.join(ROOT, 'svg3d', f'{f}.svg'), encoding='utf-8').read()
        data = data.replace('viewBox="0 0 128 128"', f'viewBox="{-M} {-M} {128 + 2 * M} {128 + 2 * M}" '
                            f'width="{CELL}" height="{CELL}"', 1)
        cells.append(f'<div>{data}</div>')
    html = os.path.join(TMP, f'test-{page}.html')
    open(html, 'w', encoding='utf-8').write(
        '<!doctype html><style>body{margin:0;background:#fff;display:grid;'
        f'grid-template-columns:repeat({COLS},{CELL}px)}}div{{width:{CELL}px;height:{CELL}px}}'
        'svg{display:block}</style>' + ''.join(cells))
    rows = (len(files) + COLS - 1) // COLS
    png = html[:-5] + '.png'
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                    f'--window-size={COLS * CELL},{rows * CELL}', f'--screenshot={png}', 'file://' + html],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=600)
    return np.asarray(Image.open(png).convert('RGB')).astype(np.int16)


def outside(cell):
    """Ink per side outside the tile: (left, top, right, bottom) counts of clearly non-white pixels."""
    ink = (255 * 3 - cell.sum(axis=2)) > 60          # skips the faintest shadow fringes
    a, b = int(M * SCALE), int((M + 128) * SCALE)
    return (int(ink[:, :a].sum()), int(ink[:a, :].sum()), int(ink[:, b:].sum()), int(ink[b:, :].sum()))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--set')
    ap.add_argument('--min', type=int, default=6, help='ink pixels outside the tile that count as cut (default 6)')
    args = ap.parse_args()
    labels, files = {}, []
    for f, e, n, g, s in unicode_list():
        if args.set and owner(g, s) != args.set:
            continue
        if os.path.isfile(os.path.join(ROOT, 'svg3d', f'{f}.svg')):
            files.append(f)
            labels[f] = f'{e} {n} [{owner(g, s)}]'
    found = []
    for p in range(0, len(files), PER_PAGE):
        part = files[p:p + PER_PAGE]
        img = render(part, p // PER_PAGE)
        for i, f in enumerate(part):
            r, c = divmod(i, COLS)
            sides = outside(img[r * CELL:(r + 1) * CELL, c * CELL:(c + 1) * CELL])
            if max(sides) >= args.min:
                found.append((sum(sides), f, sides))
    found.sort(reverse=True)
    for f in os.listdir(TMP):
        os.remove(os.path.join(TMP, f))
    os.rmdir(TMP)
    names = ('left', 'top', 'right', 'bottom')
    for total, f, sides in found:
        where = ', '.join(f'{n} {v}' for n, v in zip(names, sides) if v >= args.min)
        print(f'{f}\t{labels[f]}\t{where}')
    print(f'{len(found)} of {len(files)} drawings run past the tile')


if __name__ == '__main__':
    main()
