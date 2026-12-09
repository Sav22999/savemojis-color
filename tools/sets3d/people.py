"""SavEmojis Color 3D (B) — people: every People & Body emoji except the hands and the body parts, and the Component
group (skin tones, hair).

`drawings()` returns {file name: list of SVG elements}, like tools/sets3d/sample.py. Every sequence of
data/emoji-test.txt is split into its persons, skin tones, gender signs (♂ ♀), roles (🧑‍⚕️ …) and the ➡️ direction,
then drawn by the 3D people engine (_people_engine: heads, faces, hair, busts; _people_figure: whole figures in poses)
with the drawings of the _people_* modules. Every skin tone comes from the one drawing of each emoji, by parameter.
The style is STYLE3D.md; the approved 🧑 and 👩‍💻 are the reference of every person.
"""

import importlib

from sets3d._people_kit import PArt, compact, mirror_parts, merge_flat
from sets3d import _people_persons

TONES = ('1f3fb', '1f3fc', '1f3fd', '1f3fe', '1f3ff')
PERSON = {'1f9d1': 'n', '1f468': 'm', '1f469': 'w'}
GENDER_SIGN = {'2642': 'm', '2640': 'w'}
MODULES = ('_people_persons', '_people_gestures', '_people_roles', '_people_fantasy', '_people_activity',
           '_people_sport', '_people_family')


def units_of(name):
    """'1f9d1-1f3fb-200d-1f430-200d-1f9d1-1f3fc' -> [('1f9d1', '1f3fb'), ('1f430', ''), ('1f9d1', '1f3fc')]."""
    out = []
    for s in name.split('-200d-'):
        p = s.split('-')
        out.append((p[0], p[1] if len(p) > 1 and p[1] in TONES else ''))
    return out


def tables():
    single, groups = {}, []
    for mod in MODULES:
        try:
            m = importlib.import_module(f'sets3d.{mod}')
        except ModuleNotFoundError as e:
            if e.name == f'sets3d.{mod}':
                continue
            raise
        single.update(getattr(m, 'SINGLE', {}))
        if hasattr(m, 'group_or_none'):
            groups.append(m.group_or_none)
    return single, groups


def draw_one(art, name, single, groups):
    units = units_of(name)
    codes = [u[0] for u in units]
    if len(units) == 1 and codes[0] in TONES:
        return _people_persons.skin_swatch(art, codes[0])
    if len(units) == 1 and codes[0] in _people_persons.HAIR_ROLE:
        return _people_persons.hair_swatch(art, codes[0])
    for gfn in groups:
        r = gfn(art, name, units)
        if r is not None:
            return r
    code, tone = units[0]
    rest = codes[1:]
    flip = '27a1' in rest
    gender = None
    roles = []
    for c in rest:
        if c in GENDER_SIGN:
            gender = GENDER_SIGN[c]
        elif c != '27a1':
            roles.append(c)
    if code in PERSON and roles:
        key, gender = roles[0], PERSON[code]
    else:
        key = code
    if key not in single:
        return None
    fn = single[key]
    if key in _people_persons.HAIR_ROLE:
        parts = fn(art, tone, gender or 'n', code=key)
    else:
        parts = fn(art, tone, gender)
    if flip:
        parts = [mirror_parts(parts)]
    return parts


def drawings(only=None):
    from draw import unicode_list, owner
    single, groups = tables()
    out = {}
    for f, e, n, g_, s in unicode_list():
        if owner(g_, s) != 'people':
            continue
        if only and f not in only:
            continue
        art = PArt(f)
        parts = draw_one(art, f, single, groups)
        if parts is not None:
            out[f] = merge_flat([compact(p) for p in art.done(parts)])
    return out
