"""SavEmojis Color 3D (style B) — animals and nature: the group "Animals & Nature" of data/emoji-test.txt.

`drawings()` returns {file name: list of SVG elements}, like sample.py. The six emojis of the approved sample (🐶 🐱 🦊
🐧 🦋 🌻) are the sample's drawings (_animals3d), copied in _animals_sample with their defining features made bolder; every other drawing is in the modules _animals_*.py (one maker per emoji,
each drawn from the real animal or plant), which share the helpers of _animals_k.py."""

import importlib
import sys

from kit3d import Art
from sets3d import _animals3d

MODULES = ('_animals_faces', '_animals_mammals', '_animals_mammals2', '_animals_birds', '_animals_reptiles', '_animals_sea',
           '_animals_bugs', '_animals_flowers', '_animals_plants')


def makers():
    out = {}
    for mod in MODULES:
        try:
            m = importlib.import_module(f'sets3d.{mod}')
        except ModuleNotFoundError as e:
            if e.name != f'sets3d.{mod}':
                raise
            continue
        except Exception as e:          # a module being edited must not stop the others
            print(f'animals: {mod} skipped: {e!r}', file=sys.stderr)
            continue
        out.update(m.DRAW)
        FIT.update(getattr(m, 'FIT', {}))     # a module may fit its own drawings too
    out.update(_animals3d.DRAW)          # the approved sample...
    try:                                 # ...with its defining features made more evident (the owner's later rule)
        from sets3d import _animals_sample
        out.update(_animals_sample.DRAW)
    except Exception as e:
        print(f'animals: _animals_sample skipped: {e!r}', file=sys.stderr)
    return out


# drawings that ran past the tile (tools/clip3d.py): scaled and moved to sit inside it with about 2 units of margin
FIT = {
    '1fab3': (.932, .6, 6.7),
    '1f33e': (.954, 3, 7.2),
    '1f413': (1, -3.5, 0),
    '1f9a5': (.929, 4.8, 4.6),
    '1f985': (.925, 3.9, 4.8),
    '1f99c': (.939, 2, 3.9),
    # the drawings that still touched an edge (the review of December 2026), about 2 units in
    '1f33b': (1, 0, -4),
    '1fab9': (.98, 2.5, 1.5),
    '1faba': (.98, 2.5, 1.5),
    '1f339': (1, 0, -2),
    '1f343': (.996, 2, 0),
    '1f984': (.984, 1, 0),
    '1f990': (1, 2, 0),
    '1f3f5': (.992, .5, -.5),
    '1f409': (1, -1.5, 1),
    '1f415-200d-1f9ba': (.996, 1.5, .3),
    '1f41f': (1, -1.5, 0),
    '1f421': (1, -1.5, 0),
    '1f490': (1, 0, -1.5),
    '1f989': (.992, -.5, .5),
    '1f991': (.976, 1.5, 1.5),
    '1f998': (1, -1.5, 0),
    '1f337': (1, 0, -1),
    '1f426-200d-1f525': (1, -1, 0),
    '1f42c': (.988, .5, .6),
    '1f434': (1, -1, -1),
    '1f4ae': (.996, .3, -.5),
    '1f980': (1, 0, 1),
    '1fabb': (1, 0, -1),
    '1face': (.984, 1, 1),
}


def _fit(name, parts):
    if name not in FIT:
        return parts
    k, dx, dy = FIT[name]
    defs = [p for p in parts if p.startswith('<defs>')]
    rest = [p for p in parts if not p.startswith('<defs>')]
    t = f'translate({dx} {dy})' + (f' scale({k})' if k != 1 else '')
    return defs + [f'<g transform="{t}">' + ''.join(rest) + '</g>']


def drawings():
    result = {}
    for name, fn in makers().items():
        art = Art(name)
        try:
            result[name] = _fit(name, art.done(fn(art)))
        except Exception as e:
            print(f'animals: {name} failed: {e!r}', file=sys.stderr)
    return result
