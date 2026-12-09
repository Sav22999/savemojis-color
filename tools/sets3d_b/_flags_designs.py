"""SavEmojis Color 3D (style B) — flags: the flat designs of the country and region flags, ready for the cloth.

The exact designs come from the flat set (tools/sets/_flags_data_a.py, _flags_data_m.py: one spec per ISO code, in
local coordinates on the 108 x 76 field). They are read with the flat set's rounded corners turned off (a real cloth
has square corners): `_flags_kit.FLAG` (the clipping shape) and `R` (the corner of the field) are set to a plain
rectangle while the specs run, then put back.

FIXES replaces the flat design of a flag where the 3D cloth needs something different (a correction, an emblem made
cleaner, a square or odd-shaped flag): every entry says why.
"""

import contextlib

from sets import _flags_kit as K
from sets._flags_data_a import SPECS as SPECS_A
from sets._flags_data_m import SPECS as SPECS_M

SPECS = {**SPECS_A, **SPECS_M}

# same design as another flag (as in the flat set)
ALIASES = {
    'BV': 'NO', 'SJ': 'NO', 'UM': 'US', 'MF': 'FR', 'BL': 'FR', 'CP': 'FR', 'GF': 'FR', 'GP': 'FR', 'RE': 'FR',
    'YT': 'FR', 'EA': 'ES', 'HM': 'AU', 'DG': 'IO', 'BQ': 'NL',
}
SUBDIVISIONS = {'gbeng': 'ENG', 'gbsct': 'SCT', 'gbwls': 'WLS'}


@contextlib.contextmanager
def square_corners():
    saved = K.FLAG, K.R
    K.FLAG = K.rect_pts(0, 0, K.W, K.H)
    K.R = 0
    try:
        yield
    finally:
        K.FLAG, K.R = saved


def flat_layers(code):
    """The flat set's layers of a flag (ISO code or ENG/SCT/WLS), with square corners."""
    code = ALIASES.get(code, code)
    with square_corners():
        return SPECS[code]()


def regional(code):
    return '-'.join(f'{0x1F1E6 + ord(ch) - 65:x}' for ch in code)


def tag_name(sub):
    return '1f3f4-' + '-'.join(f'{0xE0000 + ord(ch):x}' for ch in sub) + '-e007f'


def all_codes():
    """{file name: code} of every country, region and subdivision flag the flat set has."""
    out = {}
    for code in sorted(set(SPECS) | set(ALIASES) | {'NP'}):
        if len(code) == 2:
            out[regional(code)] = code
    for sub, code in SUBDIVISIONS.items():
        out[tag_name(sub)] = code
    return out
