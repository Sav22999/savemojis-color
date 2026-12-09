"""SavEmojis Color 3D (style B) — animals and nature: the group "Animals & Nature" of data/emoji-test.txt.

`drawings()` returns {file name: list of SVG elements}, like sample.py. The six emojis of the approved sample (🐶 🐱 🦊
🐧 🦋 🌻) are the sample's drawings (_animals3d), copied in _animals_sample with their defining features made bolder; every other drawing is in the modules _animals_*.py (one maker per emoji,
each drawn from the real animal or plant), which share the helpers of _animals_k.py."""

import importlib
import sys

from kit3d_b import Art
from sets3d_b import _animals3d

MODULES = ('_animals_faces', '_animals_mammals', '_animals_mammals2', '_animals_birds', '_animals_reptiles', '_animals_sea',
           '_animals_bugs', '_animals_flowers', '_animals_plants')


def makers():
    out = {}
    for mod in MODULES:
        try:
            m = importlib.import_module(f'sets3d_b.{mod}')
        except ModuleNotFoundError as e:
            if e.name != f'sets3d_b.{mod}':
                raise
            continue
        except Exception as e:          # a module being edited must not stop the others
            print(f'animals: {mod} skipped: {e!r}', file=sys.stderr)
            continue
        out.update(m.DRAW)
    out.update(_animals3d.DRAW)          # the approved sample...
    try:                                 # ...with its defining features made more evident (the owner's later rule)
        from sets3d_b import _animals_sample
        out.update(_animals_sample.DRAW)
    except Exception as e:
        print(f'animals: _animals_sample skipped: {e!r}', file=sys.stderr)
    return out


def drawings():
    result = {}
    for name, fn in makers().items():
        art = Art(name)
        try:
            result[name] = art.done(fn(art))
        except Exception as e:
            print(f'animals: {name} failed: {e!r}', file=sys.stderr)
    return result
