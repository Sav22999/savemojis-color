"""SavEmojis Color 3D (style B) — the group "Objects" of data/emoji-test.txt: clothing, sound, music, instruments,
phones, computers, light and video, books and paper, money, mail, writing, office, locks, tools, science, medical,
household and other objects.

`drawings()` returns {file name: list of SVG elements}, like sample.py. The approved sample emojis of this group
(💡 📱 💎) are reused as they are; every other one is drawn individually, from the real object, in the modules
_objects_*.py, which share the materials and helpers of _objects_k.py. The style is in STYLE3D.md.
"""

import importlib
import sys

from kit3d import Art, circle, mark
from sets3d import _things3d, _symbols3d
from sets3d._objects_k import compact

MODULES = ('_objects_wear', '_objects_wear2', '_objects_sound', '_objects_music', '_objects_tech', '_objects_light', '_objects_paper',
           '_objects_money', '_objects_mail', '_objects_office', '_objects_lock', '_objects_tools', '_objects_tools2',
           '_objects_science', '_objects_house', '_objects_house2', '_objects_other')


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
            print(f'objects: {mod} skipped: {e!r}', file=sys.stderr)
            continue
        out.update(m.DRAW)
    # the approved sample drawings, unchanged
    out['1f4a1'] = _bulb_glowing
    out['1f4f1'] = _things3d.DRAW['1f4f1']
    out['1f48e'] = _symbols3d.DRAW['1f48e']
    return out


def _bulb_glowing(art):
    """The approved 💡, unchanged, with a stronger warm glow behind the bulb (its defining element)."""
    return mark('glow', [circle(64, 48, 58, art.fade('#ffd84a', .55)), circle(64, 48, 40, art.fade('#fff2a0', .6))]) + _things3d.DRAW['1f4a1'](art)


def drawings():
    result = {}
    for name, fn in makers().items():
        art = Art(name)
        try:
            result[name] = compact(art.done(fn(art)))
        except Exception as e:
            print(f'objects: {name} failed: {e!r}', file=sys.stderr)
    return result
