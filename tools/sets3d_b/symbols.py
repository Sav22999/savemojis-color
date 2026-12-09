"""SavEmojis Color 3D (style B) — the group "Symbols": signs, warnings, arrows, religion, zodiac, audio-video keys,
marks, keycaps, letters and Japanese buttons, geometric shapes.

`drawings()` returns {file name: list of SVG elements}, like sample.py. The approved ✅ of the sample is reused as it
is; every other emoji is drawn in the modules _symbols_*.py with the button family, the raised glyphs, the
free-standing solids and the pen of _symbols_base.py. The style is in STYLE3D-B.md.
"""

from kit3d_b import Art
from sets3d_b import _symbols3d
from sets3d_b._symbols_base import compact

MODULES = ('_symbols_signs', '_symbols_arrows', '_symbols_faith', '_symbols_marks', '_symbols_alnum',
           '_symbols_shapes')


def makers():
    out = {}
    for mod in MODULES:
        try:
            m = __import__(f'sets3d_b.{mod}', fromlist=['DRAW'])
        except ModuleNotFoundError as e:
            if e.name != f'sets3d_b.{mod}':
                raise
            continue
        out.update(m.DRAW)
    out['2705'] = _symbols3d.DRAW['2705']          # the approved sample, unchanged
    return out


def drawings():
    result = {}
    for name, fn in makers().items():
        art = Art(name)
        parts = art.done(fn(art))
        result[name] = parts if name == '2705' else compact(parts)
    return result
