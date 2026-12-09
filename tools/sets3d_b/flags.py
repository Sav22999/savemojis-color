"""SavEmojis Color 3D (style B) — the group "Flags": 🏁 🚩 🎌 🏴 🏳️ 🏳️‍🌈 🏳️‍⚧️ 🏴‍☠️, every country and region flag and
the flags of England, Scotland and Wales.

`drawings()` returns {file name: list of SVG elements}, like sample.py. Every flag is the waving cloth of the approved
🇮🇹 (`_flags_cloth.Cloth`: one silhouette, the same folds, the same shading, no pole), with the exact flat design of
the flat set mapped onto it (`_flags_designs`); the flags that need their own design are in `_flags_fix*.py`, the
symbol flags (on a pole where the emoji needs one) in `_flags_special.py`. The style is in STYLE3D-B.md.
"""

from kit3d_b import Art
from sets3d_b._flags_cloth import FLAG
from sets3d_b._flags_designs import ALIASES, all_codes, flat_layers
from sets3d_b._smileys_kit import compact


def fixes():
    out = {}
    for mod in ('_flags_fix', '_flags_special'):
        try:
            m = __import__(f'sets3d_b.{mod}', fromlist=['DRAW'])
        except ModuleNotFoundError as e:
            if e.name != f'sets3d_b.{mod}':
                raise
            continue
        out.update(m.DRAW)
    return out


def country(code):
    def draw(art):
        return FLAG.flag(art, flat_layers(code))
    return draw


def makers():
    out = {name: country(code) for name, code in all_codes().items()}
    fx = fixes()
    for name, code in all_codes().items():
        code = code if code in fx else ALIASES.get(code, code)
        if code in fx:
            out[name] = fx[code]
    for k, fn in fx.items():
        if len(k) > 3:            # file names (the symbol flags)
            out[k] = fn
    return out


def drawings():
    result = {}
    for name, fn in makers().items():
        art = Art(name)
        result[name] = compact(art.done(fn(art)))
    return result
