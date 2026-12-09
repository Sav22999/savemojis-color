"""SavEmojis Color 3D (style B) — the group "Travel & Places": maps and geography, buildings, religious and other
places, ground, water and air transport, the hotel, time (clock faces, watches), sky and weather.

`drawings()` returns {file name: list of SVG elements}, like sample.py. The approved sample emojis of this group
(🚗 🚀 🏠 🌈 ☀️, and ⭐ 🔥 which are in this group too) are reused as they are; every other one is drawn in the modules _travel_*.py, each designed on its
own from the real vehicle, building or phenomenon. The style is in STYLE3D-B.md.
"""

from kit3d_b import Art
from sets3d_b import _things3d, _symbols3d
from sets3d_b._travel_k import compact

MODULES = ('_travel_geo', '_travel_buildings', '_travel_ground', '_travel_rail', '_travel_water',
           '_travel_air', '_travel_time', '_travel_sky', '_travel_weather', '_travel_ride', '_travel_road', '_travel_landmarks', '_travel_scenes')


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
    # the approved sample drawings, unchanged
    out['1f697'] = _things3d.DRAW['1f697']
    out['1f680'] = _things3d.DRAW['1f680']
    out['1f3e0'] = _things3d.DRAW['1f3e0']
    out['1f308'] = _symbols3d.DRAW['1f308']
    out['2600'] = _symbols3d.DRAW['2600']
    out['2b50'] = _symbols3d.DRAW['2b50']
    out['1f525'] = _symbols3d.DRAW['1f525']
    return out


def drawings():
    result = {}
    for name, fn in makers().items():
        art = Art(name)
        result[name] = compact(art.done(fn(art)))
    return result
