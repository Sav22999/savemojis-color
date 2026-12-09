"""SavEmojis Color 3D (style B) — food, drink and activities: the groups "Food & Drink" and "Activities" of
data/emoji-test.txt.

`drawings()` returns {file name: list of SVG elements}, like sample.py. The seven emojis of the approved sample
(🍎 ☕ 🎂 ⚽ 🎁) come unchanged from _things3d, 🍕 and 🍔 from _food_sample (the same drawings, bolder); every other drawing is in the modules _food_*.py (one maker per
emoji, each drawn from the real food or object), which share the helpers of _food_k.py."""

import importlib
import sys

from kit3d_b import Art
from sets3d_b import _things3d
from sets3d_b._food_k import compact

MODULES = ('_food_fruit', '_food_veg', '_food_bread', '_food_dishes', '_food_asian', '_food_sweets', '_food_drinks',
           '_food_dishware', '_food_events', '_food_awards', '_food_sports', '_food_games', '_food_arts')

SAMPLE = ('1f34e', '1f355', '1f354', '2615', '1f382', '26bd', '1f381')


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
            print(f'food: {mod} skipped: {e!r}', file=sys.stderr)
            continue
        out.update(m.DRAW)
    for code in SAMPLE:                  # the approved sample, as it is
        out[code] = _things3d.DRAW[code]
    from sets3d_b import _food_sample   # 🍕 and 🍔: the sample drawings with bolder essential elements
    out.update(_food_sample.DRAW)
    return out


def drawings():
    result = {}
    for name, fn in makers().items():
        art = Art(name)
        try:
            parts = art.done(fn(art))
        except Exception as e:
            print(f'food: {name} failed: {e!r}', file=sys.stderr)
            continue
        result[name] = parts if name in SAMPLE and name not in ('1f355', '1f354') else compact(parts)
    return result
