"""SavEmojis Color 3D (style B) — food, drink and activities: the groups "Food & Drink" and "Activities" of
data/emoji-test.txt.

`drawings()` returns {file name: list of SVG elements}, like sample.py. The seven emojis of the approved sample
(🍎 ☕ 🎂 ⚽ 🎁) come unchanged from _things3d, 🍕 and 🍔 from _food_sample (the same drawings, bolder); every other drawing is in the modules _food_*.py (one maker per
emoji, each drawn from the real food or object), which share the helpers of _food_k.py."""

import importlib
import sys

from kit3d import Art, group
from sets3d import _things3d
from sets3d._food_k import compact

MODULES = ('_food_fruit', '_food_veg', '_food_bread', '_food_dishes', '_food_asian', '_food_sweets', '_food_drinks',
           '_food_dishware', '_food_events', '_food_awards', '_food_sports', '_food_games', '_food_arts')

# drawings that ran past the tile, brought inside with about 2 units of margin (checked with tools/clip3d.py)
FIT = {
    '1fa86': 'translate(10.2 0) scale(.957)',
    '1f96c': 'translate(6.6 0) scale(.901)',
    '1f397': 'translate(0 6.3) scale(.939)',
    '1f38d': 'translate(0 -6)',
    '1faa2': 'translate(7.4 0) scale(.891)',
    '1f35b': 'translate(5.7 0) scale(.914)',
    '1f942': 'translate(0 8.2) scale(.946)',
    '1f3bf': 'translate(0 5.4) scale(.953)',
    '1f52e': 'translate(0 -4)',
    '1f32e': 'translate(3.2 3.4) scale(0.95)',
    '1fad4': 'translate(7.7 8.6) scale(0.88)',
    '1f36c': 'translate(6.4 6.4) scale(0.9)',
    '1f3d1': 'translate(1.8 3.7) scale(0.97)',
    '1f3d2': 'translate(2.1 4.3) scale(0.965)',
    '1f52b': 'translate(5.5 0)',
    '1f35c': 'translate(6.4 3) scale(.9)',
    '1f37b': 'translate(8.3 8.3) scale(.87)',
    '1f37e': 'translate(7.7 7.7) scale(.88)',
    '1f3c6': 'translate(9 9.5) scale(.86)',
    '1f34d': 'translate(0.0 4.4) scale(0.973)',
    '1f958': 'translate(1.5 0.0) scale(0.98)',
    '1f957': 'translate(2.5 0.0) scale(0.965)',
    '1f9c1': 'translate(0.0 3.0) scale(0.988)',
    '1f964': 'translate(0.0 2.0)',
    '1f9cb': 'translate(0.0 1.5)',
    '1f9c3': 'translate(0.0 2.5)',
    '1f384': 'translate(0.0 2.5) scale(0.98)',
    '1f38f': 'translate(0.0 1.5)',
    '1f94d': 'translate(0.0 1.5)',
    '1f3f8': 'translate(0.0 -2.0)',
    '1f3af': 'translate(0.0 2.0)',
    '1fa85': 'translate(1.0 2.5)',
    '1f355': 'translate(0.0 -2.0)',
}

SAMPLE = ('1f34e', '1f355', '1f354', '2615', '1f382', '26bd', '1f381')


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
            print(f'food: {mod} skipped: {e!r}', file=sys.stderr)
            continue
        out.update(m.DRAW)
    for code in SAMPLE:                  # the approved sample, as it is
        out[code] = _things3d.DRAW[code]
    from sets3d import _food_sample   # 🍕 and 🍔: the sample drawings with bolder essential elements
    out.update(_food_sample.DRAW)
    return out


def drawings():
    result = {}
    for name, fn in makers().items():
        art = Art(name)
        try:
            raw = fn(art)
            if name in FIT:
                raw = [group(raw, FIT[name])]
            parts = art.done(raw)
        except Exception as e:
            print(f'food: {name} failed: {e!r}', file=sys.stderr)
            continue
        result[name] = parts if name in SAMPLE and name not in ('1f355', '1f354') else compact(parts)
    return result
