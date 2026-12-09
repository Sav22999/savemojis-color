#!/usr/bin/env python3
"""
SavEmojis Color 3D, version B — writes svg3d-b/<code points>.svg from tools/sets3d_b/, checks every file for the
features the COLRv1 converter accepts (the same check as draw3d.py), and draws the review pages:

    python3 tools/draw3d_b.py            # svg3d-b/ + check
    python3 tools/draw3d_b.py --pages    # + preview/sample3d-ab.html/.png (flat | A | B),
                                         #   preview/sample3d-b-big.png, preview/sample3d-b-hands.png,
                                         #   preview/thumbs-variants.png, preview/hair-variants.png,
                                         #   preview/hands-new.png (+ the variant SVGs in preview/hands-new/)
    python3 tools/draw3d_b.py --variants # + only the thumb and hair variants pages
Version A (tools/sets3d/, svg3d/) is left untouched.
"""

import argparse
import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
OUT = os.path.join(ROOT, 'svg3d-b')
sys.path.insert(0, HERE)
from draw3d import check, svg_doc, shoot, labels_from_data  # noqa: E402

HANDS = ['1f44d', '1f44b', '1f64f', '1f914']


def page_ab(names, labels):
    def cell(f, bg):
        srcs = (f'../svg/{f}.svg', f'../svg3d/{f}.svg', f'../svg3d-b/{f}.svg')
        big = ''.join(f'<img src="{s}" class="b">' for s in srcs)
        small = ''.join(f'<span class="s"><img src="{s}" class="m"><img src="{s}" class="t"></span>' for s in srcs)
        return f'<div class="c" style="background:{bg}">{big}<div class="sm">{small}</div></div>'
    rows = ''.join(f'<div class="e"><div class="l">{labels.get(f, f)}</div><div class="p">{cell(f, "#ffffff")}'
                   f'{cell(f, "#1e1f24")}</div></div>' for f in names)
    html = os.path.join(ROOT, 'preview', 'sample3d-ab.html')
    open(html, 'w', encoding='utf-8').write(
        '<!doctype html><meta charset="utf-8"><title>SavEmojis Color — flat | A | B</title><style>'
        'body{margin:12px;font:12px system-ui,sans-serif;background:#f3f0ea;color:#333}h1{font-size:16px;margin:0 0 4px}'
        'p{margin:0 0 10px;color:#666}.g{display:grid;grid-template-columns:repeat(2,1fr);gap:8px}'
        '.e{background:#fff;border-radius:10px;padding:6px;box-shadow:0 1px 2px #0001}.l{font-size:11px;color:#555;margin:0 0 4px 4px}'
        '.p{display:grid;grid-template-columns:1fr 1fr;gap:4px}.c{display:flex;align-items:center;gap:3px;border-radius:8px;padding:5px}'
        '.b{width:96px;height:96px}.sm{display:flex;gap:5px;margin-left:4px}.s{display:flex;flex-direction:column;gap:6px;'
        'align-items:center}.m{width:24px;height:24px}.t{width:20px;height:20px}</style>'
        '<h1>SavEmojis Color — current flat | 3D A | 3D B</h1><p>In each box: flat, A, B at 96 px, then flat, A, B at 24 px '
        '(top) and 20 px (bottom); light and dark background.</p><div class="g">' + rows + '</div>')
    png = html[:-5] + '.png'
    shoot(html, png, 1760, 100 + ((len(names) + 1) // 2) * 150)
    print(f'page: {png}')


def page_big(names):
    html = os.path.join(ROOT, 'preview', 'sample3d-b-big.html')
    cells = ''.join(f'<div><img src="../svg3d-b/{f}.svg" class="b"><div class="m"><img src="../svg3d-b/{f}.svg" class="s">'
                    f'<img src="../svg3d-b/{f}.svg" class="t"></div></div>' for f in names)
    open(html, 'w', encoding='utf-8').write(
        '<!doctype html><meta charset="utf-8"><style>body{margin:8px;background:#fff;display:grid;'
        'grid-template-columns:repeat(8,1fr);gap:6px}div{display:flex;align-items:center;gap:4px}'
        '.b{width:128px;height:128px}.m{flex-direction:column}.s{width:24px;height:24px}.t{width:20px;height:20px}</style>' + cells)
    png = html[:-5] + '.png'
    shoot(html, png, 1440, 20 + ((len(names) + 7) // 8) * 140)
    print(f'page: {png}')


def page_hands():
    """The four hand emojis at 300 px (final), then flat | A before | B before | final at 24 px and 20 px, on light and
    dark. The "before" copies are in preview/hands-before/a and /b."""
    big = ''.join(f'<img src="../svg3d-b/{f}.svg" class="h">' for f in HANDS)
    rows = ''
    for size in (24, 20):
        for d, name in (('svg', 'flat'), ('preview/hands-before/a', 'A before'), ('preview/hands-before/b', 'B before'),
                        ('preview/hands-before/v2', 'B v2 before'), ('svg3d-b', 'final')):
            for bg in ('#ffffff', '#1e1f24'):
                imgs = ''.join(f'<img src="../{d}/{f}.svg" style="width:{size}px;height:{size}px">' for f in HANDS)
                rows += (f'<div class="r" style="background:{bg};color:{"#333" if bg == "#ffffff" else "#ccc"}">'
                         f'<span>{name} {size}px</span>{imgs}</div>')
    html = os.path.join(ROOT, 'preview', 'sample3d-b-hands.html')
    open(html, 'w', encoding='utf-8').write(
        '<!doctype html><meta charset="utf-8"><style>body{margin:8px;background:#fff;font:12px system-ui,sans-serif}'
        '.h{width:300px;height:300px}.rows{display:grid;grid-template-columns:repeat(2,1fr);gap:4px;margin-top:8px}'
        '.r{display:flex;align-items:center;gap:8px;padding:6px 10px;border-radius:6px}.r span{width:120px}</style>'
        f'<div>{big}</div><div class="rows">{rows}</div>')
    png = html[:-5] + '.png'
    shoot(html, png, 1220, 330 + 10 * 42 + 20)
    print(f'page: {png}')


def page_variants():
    """preview/thumbs-variants.html (+ .png): the thumb variants tried for 👍 at 300 px, 24 px and 20 px."""
    from kit3d_b import Art
    hands = importlib.import_module('sets3d_b._hands3d')
    vdir = os.path.join(ROOT, 'preview', 'thumbs-variants')
    os.makedirs(vdir, exist_ok=True)
    cells = ''
    for v in hands.THUMBS_UP:
        art = Art('1f44d')
        data = svg_doc(art.done(hands.thumbs_up(art, variant=v)))
        problems = check('1f44d', data)
        if problems:
            print(f'variant {v}: ' + '; '.join(sorted(set(problems))[:8]))
        open(os.path.join(vdir, f'{v}.svg'), 'w', encoding='utf-8').write(data)
        src = f'thumbs-variants/{v}.svg'
        used = ' (used)' if v == hands.THUMB_USED else ''
        cells += (f'<div class="v"><div class="n">{v}{used}: {hands.THUMBS_UP_NOTES[v]}</div><img src="{src}" class="h">'
                  f'<div class="s"><img src="{src}" style="width:24px"><img src="{src}" style="width:20px">'
                  f'<span class="d"><img src="{src}" style="width:24px"><img src="{src}" style="width:20px"></span>'
                  f'<img src="../svg/1f44d.svg" style="width:24px" title="flat"></div></div>')
    html = os.path.join(ROOT, 'preview', 'thumbs-variants.html')
    open(html, 'w', encoding='utf-8').write(
        '<!doctype html><meta charset="utf-8"><title>👍 thumb variants</title><style>body{margin:8px;background:#fff;'
        'font:12px system-ui,sans-serif;display:flex;gap:10px;flex-wrap:wrap}.v{width:300px}.n{height:30px;color:#444}'
        '.h{width:300px;height:300px}.s{display:flex;align-items:center;gap:10px;margin-top:6px}'
        '.d{background:#1e1f24;padding:5px;display:flex;gap:8px;align-items:center;border-radius:5px}</style>' + cells)
    n = len(hands.THUMBS_UP)
    png = html[:-5] + '.png'
    shoot(html, png, 16 + n * 310, 390)
    print(f'page: {png}')


def page_hair():
    """preview/hair-variants.html (+ .png): the women's hairstyles tried for 👩‍💻 at 300 px, 24 px and 20 px."""
    from kit3d_b import Art
    hands = importlib.import_module('sets3d_b._hands3d')
    vdir = os.path.join(ROOT, 'preview', 'hair-variants')
    os.makedirs(vdir, exist_ok=True)
    f = '1f469-200d-1f4bb'
    cells = ''
    for v, style in hands.WOMAN_HAIR.items():
        art = Art(f)
        data = svg_doc(art.done(hands.woman_technologist(art, hair=v)))
        problems = check(f, data)
        if problems:
            print(f'hair {v}: ' + '; '.join(sorted(set(problems))[:8]))
        open(os.path.join(vdir, f'{v}.svg'), 'w', encoding='utf-8').write(data)
        src = f'hair-variants/{v}.svg'
        used = ' (used)' if v == hands.WOMAN_HAIR_USED else ''
        cells += (f'<div class="v"><div class="n">{v}{used}: {style["note"]}</div><img src="{src}" class="h">'
                  f'<div class="s"><img src="{src}" style="width:24px"><img src="{src}" style="width:20px">'
                  f'<span class="d"><img src="{src}" style="width:24px"><img src="{src}" style="width:20px"></span>'
                  f'<img src="../svg/{f}.svg" style="width:24px" title="flat"></div></div>')
    big = f'<div class="v"><div class="n">before (B)</div><img src="hands-before/b/{f}.svg" class="h"></div>'
    html = os.path.join(ROOT, 'preview', 'hair-variants.html')
    open(html, 'w', encoding='utf-8').write(
        '<!doctype html><meta charset="utf-8"><title>👩‍💻 hair variants</title><style>body{margin:8px;background:#fff;'
        'font:12px system-ui,sans-serif;display:flex;gap:10px;flex-wrap:wrap}.v{width:300px}.n{height:30px;color:#444}'
        '.h{width:300px;height:300px}.s{display:flex;align-items:center;gap:10px;margin-top:6px}'
        '.d{background:#1e1f24;padding:5px;display:flex;gap:8px;align-items:center;border-radius:5px}</style>' + big + cells)
    png = html[:-5] + '.png'
    shoot(html, png, 16 + (len(hands.WOMAN_HAIR) + 1) * 310, 390)
    print(f'page: {png}')


def page_hands_new():
    """preview/hands-new.html (+ .png): the hands redrawn as one solid each (sets3d_b/_hands_new.py). For each of 👍 🙏
    🤔: the previous version (preview/hands-before/v2, `BEFORE`) and every variant at 300 px (the rejected v3 🙏
    attempts only small), then all of them at 24 px and 20 px on a light and a dark background. The variant SVGs are written to preview/hands-new/<code>-<v>.svg."""
    from kit3d_b import Art
    hn = importlib.import_module('sets3d_b._hands_new')
    vdir = os.path.join(ROOT, 'preview', 'hands-new')
    os.makedirs(vdir, exist_ok=True)
    rows = ''
    for code, variants in hn.VARIANTS.items():
        items = [(k, src, f'previous ({k})') for k, src in hn.BEFORE[code]]
        for v, fn in variants.items():
            art = Art(code)
            data = svg_doc(art.done(fn(art)))
            problems = check(code, data)
            if problems:
                print(f'{code}-{v}: ' + '; '.join(sorted(set(problems))[:8]))
            open(os.path.join(vdir, f'{code}-{v}.svg'), 'w', encoding='utf-8').write(data)
            used = ' — USED' if hn.USED[code] == v else ''
            items.append((v, f'hands-new/{code}-{v}.svg', f'{v}: {hn.NOTES[code][v]}{used}'))
        items.append(('flat', f'../svg/{code}.svg', 'flat SavEmojis'))
        big = ''.join(f'<div class="v"><div class="n">{label}</div><img src="{src}" class="h"></div>'
                      for k, src, label in items if k != 'flat' and not k.startswith('v3 '))
        small = ''
        for bg, fg in (('#ffffff', '#444'), ('#1e1f24', '#ccc')):
            cells = ''.join(f'<div class="sc"><img src="{src}" style="width:24px;height:24px">'
                            f'<img src="{src}" style="width:20px;height:20px"><span>{k}</span></div>' for k, src, _ in items)
            small += f'<div class="sr" style="background:{bg};color:{fg}">{cells}</div>'
        rows += f'<div class="e"><div class="row">{big}</div><div class="smalls">{small}</div></div>'
    html = os.path.join(ROOT, 'preview', 'hands-new.html')
    open(html, 'w', encoding='utf-8').write(
        '<!doctype html><meta charset="utf-8"><title>Hands redrawn as one solid</title><style>body{margin:8px;'
        'background:#fff;font:12px system-ui,sans-serif;color:#333}.e{margin-bottom:10px}.row{display:flex;gap:8px}'
        '.row{flex-wrap:wrap}.smalls{flex-wrap:wrap}.v{width:300px}.n{height:18px;color:#444}.h{width:300px;height:300px}.smalls{display:flex;gap:8px;margin-top:4px}'
        '.sr{display:flex;gap:14px;padding:6px 12px;border-radius:6px}.sc{display:flex;align-items:center;gap:6px}'
        '.sc span{font-size:11px;margin-left:2px}</style>' + rows)
    png = html[:-5] + '.png'
    rows_n = sum((len(v) + sum(1 for k, _ in hn.BEFORE[c] if not k.startswith('v3 ')) + 3) // 4
                 for c, v in hn.VARIANTS.items())
    shoot(html, png, 1250, 16 + rows_n * 322 + len(hn.VARIANTS) * 100)
    print(f'page: {png}')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--pages', action='store_true')
    ap.add_argument('--hands', action='store_true', help='only the hands page')
    ap.add_argument('--variants', action='store_true', help='the thumb and hair variants pages')
    args = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    result = importlib.import_module('sets3d_b.sample').drawings()
    bad = 0
    for f, parts in result.items():
        data = svg_doc(parts)
        problems = check(f, data)
        if problems:
            bad += 1
            print(f'{f}: ' + '; '.join(sorted(set(problems))[:8]))
        open(os.path.join(OUT, f'{f}.svg'), 'w', encoding='utf-8').write(data)
    print(f'{len(result)} drawings written to svg3d-b/, {bad} with problems')
    if args.pages or args.hands:
        page_hands()
    if args.pages or args.variants:
        page_variants()
        page_hair()
    if args.pages or args.hands:
        page_hands_new()
    if args.pages:
        names = list(result)
        page_ab(names, labels_from_data())
        page_big(names)


if __name__ == '__main__':
    main()
