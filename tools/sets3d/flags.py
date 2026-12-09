"""SavEmojis Color 3D (style B) — the group "Flags": 🏁 🚩 🎌 🏴 🏳️ 🏳️‍🌈 🏳️‍⚧️ 🏴‍☠️, every country and region flag and
the flags of England, Scotland and Wales.

`drawings()` returns {file name: list of SVG elements}, like sample.py. Every flag is the waving cloth of the approved
🇮🇹 (`_flags_cloth.Cloth`: one silhouette, the same folds, the same shading, no pole), with the exact flat design of
the flat set mapped onto it (`_flags_designs`); the flags that need their own design are in `_flags_fix*.py`, the
symbol flags (on a pole where the emoji needs one) in `_flags_special.py`. The style is in STYLE3D.md.
"""

from kit3d import Art
from sets3d._flags_cloth import FLAG
from sets3d._flags_designs import ALIASES, all_codes, flat_layers
from sets3d._smileys_kit import compact


def fixes():
    out = {}
    for mod in ('_flags_fix', '_flags_special'):
        try:
            m = __import__(f'sets3d.{mod}', fromlist=['DRAW'])
        except ModuleNotFoundError as e:
            if e.name != f'sets3d.{mod}':
                raise
            continue
        out.update(m.DRAW)
    return out


FLY = (56, 0, 108, 76)     # the fly half: only the badge grows, never the pieces of the Union Jack

# the essential element made more evident (bigger, within the real proportions): emblem scale per flag
SCALE = {
    'CA': 1.38,     # the maple leaf filling the white square, as on the real flag
    'TR': 1.1,      # crescent and star
    'IL': 1.12,     # the star of David
    'LB': 1.3,      # the cedar as tall as the white band
    'CY': 1.3,      # the island and the olive branches
    'KH': 1.08,     # Angkor Wat
    'AR': 1.15, 'NE': 1.12, 'MT': 1.3, 'SO': 1.15, 'SN': 1.15, 'GH': 1.12, 'GE': 1.1, 'KZ': 1.08, 'ET': 1.12,
    'CL': 1.1, 'BF': 1.1, 'CM': 1.15, 'CU': 1.1, 'PR': 1.1,
    # the badges of the British ensigns, at about the real size (half the height or more)
    **{c: (1.3, FLY) for c in ('AC', 'BM', 'KY', 'VG', 'FK', 'MS', 'PN', 'SH', 'TA', 'TC', 'GS')},
    'FJ': (1.2, FLY),
}


SOFT_EDGE = {'CY', 'IL'}    # mostly white cloths: a soft grey hem so that they show on a white page at 20 px


def country(code):
    def draw(art):
        k = SCALE.get(code, 1.0)
        k, region = k if isinstance(k, tuple) else (k, None)
        return FLAG.flag(art, flat_layers(code), emblem_scale=k, emblem_region=region, soft_edge=code in SOFT_EDGE)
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
