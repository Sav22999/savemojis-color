"""SavEmojis Color 3D (style B) — the group "Travel & Places": maps and geography, buildings, religious and other
places, ground, water and air transport, the hotel, time (clock faces, watches), sky and weather.

`drawings()` returns {file name: list of SVG elements}, like sample.py. The approved sample emojis of this group
(🚗 🚀 🏠 🌈 ☀️, and ⭐ 🔥 which are in this group too) are reused as they are; every other one is drawn in the modules _travel_*.py, each designed on its
own from the real vehicle, building or phenomenon. The style is in STYLE3D-B.md.
"""

from kit3d_b import Art, group, path, smooth_d, glow
from sets3d_b import _things3d, _symbols3d
from sets3d_b._travel_k import compact, roomy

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
    out['1f680'] = rocket_flame
    out['1f3e0'] = house_on_slab
    out['1f308'] = _symbols3d.DRAW['1f308']
    out['2600'] = _symbols3d.DRAW['2600']
    out['2b50'] = star_glow
    out['1f525'] = fire_glow
    return out


# The owner's rule for this set: the defining element must be bigger, bolder, with more contrast. The sample
# drawings stay untouched; these add to them from behind.

def rocket_flame(art):
    """🚀 the sample rocket with a bigger, brighter exhaust flame and its glow behind it."""
    flame = [glow(art, 0, 58, 30, '#ff8a1a', .45),
             path(smooth_d([(-15, 32), (15, 32), (12, 54), (0, 86), (-12, 54)], k=.8), art.lin([(0, '#ff5a1a'), (.7, '#ff3a1c', .7), (1, '#ff3a1c', 0)], 0, 32, 0, 86, user=True)),
             path(smooth_d([(-10, 32), (10, 32), (8, 50), (0, 72), (-8, 50)], k=.8), art.lin([(0, '#ffe066'), (.6, '#ffa21a'), (1, '#ff7a1a', 0)], 0, 32, 0, 72, user=True))]
    return [group(flame, 'translate(66 62) rotate(45) scale(1.02)')] + _things3d.DRAW['1f680'](art)


def house_on_slab(art):
    """🏠 the sample house standing on a ground slab in its own oblique view (its flat lawn ellipse and the round
    shadow under it are left out; everything else is the sample as approved)."""
    from sets3d_b._travel_k import slab
    parts = _things3d.DRAW['1f3e0'](art)
    rest = [p for i, p in enumerate(parts) if not (i < 2 and isinstance(p, str) and p.startswith('<ellipse'))]
    return slab(art, 20, 88, 114, 1.0, m=(8, 4, 0.52, .1), walk=(44, 62)) + rest


def star_glow(art):
    """⭐ the sample star with a warm golden glow round it."""
    return [glow(art, 64, 66, 64, '#ffd23a', .5)] + _symbols3d.DRAW['2b50'](art)


def fire_glow(art):
    """🔥 the sample fire with the heat glowing round it."""
    return [glow(art, 64, 76, 62, '#ff7a1a', .4)] + _symbols3d.DRAW['1f525'](art)


def drawings():
    result = {}
    for name, fn in makers().items():
        art = Art(name)
        art._slabs = []
        out = fn(art)
        if art._slabs:         # buildings on a ground slab: smaller, with a wide band of lawn or paving round them
            out = roomy(art, out)
        result[name] = compact(art.done(out))
    return result
