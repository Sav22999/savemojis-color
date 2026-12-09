"""SavEmojis Color 3D (style B) — the group "Travel & Places": maps and geography, buildings, religious and other
places, ground, water and air transport, the hotel, time (clock faces, watches), sky and weather.

`drawings()` returns {file name: list of SVG elements}, like sample.py. The approved sample emojis of this group
(🚗 🚀 🏠 🌈 ☀️, and ⭐ 🔥 which are in this group too) are reused as they are; every other one is drawn in the modules _travel_*.py, each designed on its
own from the real vehicle, building or phenomenon. The style is in STYLE3D.md.
"""

from kit3d import Art, group, path, smooth_d, glow, mark
from sets3d import _things3d, _symbols3d
from sets3d._travel_k import compact

MODULES = ('_travel_geo', '_travel_buildings', '_travel_ground', '_travel_rail', '_travel_water',
           '_travel_air', '_travel_time', '_travel_sky', '_travel_weather', '_travel_ride', '_travel_road', '_travel_landmarks', '_travel_scenes')


def makers():
    out = {}
    for mod in MODULES:
        try:
            m = __import__(f'sets3d.{mod}', fromlist=['DRAW'])
        except ModuleNotFoundError as e:
            if e.name != f'sets3d.{mod}':
                raise
            continue
        out.update(m.DRAW)
    # the approved sample drawings, unchanged
    out['1f697'] = car_windscreen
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
    flame = [glow(art, 0, 54, 24, '#ff8a1a', .45),
             path(smooth_d([(-15, 32), (15, 32), (12, 52), (0, 78), (-12, 52)], k=.8), art.lin([(0, '#ff5a1a'), (.7, '#ff3a1c', .7), (1, '#ff3a1c', 0)], 0, 32, 0, 78, user=True)),
             path(smooth_d([(-10, 32), (10, 32), (8, 48), (0, 66), (-8, 48)], k=.8), art.lin([(0, '#ffe066'), (.6, '#ffa21a'), (1, '#ff7a1a', 0)], 0, 32, 0, 66, user=True))]
    return [mark('flame', group(flame, 'translate(66 62) rotate(45) scale(1.02)'))] + _things3d.DRAW['1f680'](art)


def car_windscreen(art):
    """🚗 the sample car with its glasshouse redrawn as crisp side windows with thin pillars and a raked
    windscreen (the two rounded window blobs read as bug eyes); everything else is the sample as approved."""
    from sets3d._travel_ground import car_windows
    from sets3d._travel_k import sky_glass
    parts = _things3d.DRAW['1f697'](art)
    return parts[:5] + car_windows(art, sky_glass(art, 40, 62)) + parts[9:]


def house_on_slab(art):
    """🏠 the sample house standing on a ground slab in its own oblique view (its flat lawn ellipse and the round
    shadow under it are left out; everything else is the sample as approved)."""
    from sets3d._travel_k import slab
    parts = _things3d.DRAW['1f3e0'](art)
    rest = [p for i, p in enumerate(parts) if not (i < 2 and isinstance(p, str) and p.startswith('<ellipse'))]
    return slab(art, 20, 88, 114, 1.0, m=(8, 4, 0.52, .1), walk=(44, 62)) + rest


def star_glow(art):
    """⭐ the sample star with a warm golden glow round it."""
    return mark('glow', [glow(art, 64, 66, 64, '#ffd23a', .5)]) + mark('star', _symbols3d.DRAW['2b50'](art), x=64, y=68)


def fire_glow(art):
    """🔥 the sample fire with the heat glowing round it."""
    return [mark('glow', glow(art, 64, 76, 62, '#ff7a1a', .4))] + _symbols3d.DRAW['1f525'](art)


# subjects that touched the tile edge, moved and scaled so they sit inside the 2-unit margin (from their ink box)
FIT = {
    '1f3db': 'translate(1.20 0.00) scale(1.000)',
    '1f3d7': 'translate(-0.70 0.00) scale(1.000)',
    '1f6d6': 'translate(0.00 2.20) scale(1.000)',
    '1f3e1': 'translate(2.20 0.00) scale(1.000)',
    '1f3e2': 'translate(0.00 0.70) scale(1.000)',
    '1f492': 'translate(0.00 0.70) scale(1.000)',
    '1f5fd': 'translate(0.00 0.70) scale(1.000)',
    '26ea': 'translate(0.80 4.67) scale(0.989)',
    '1f54c': 'translate(0.00 1.70) scale(1.000)',
    '1f6d5': 'translate(0.00 1.20) scale(1.000)',
    '26e9': 'translate(2.68 2.85) scale(0.958)',
    '26fa': 'translate(0.70 0.00) scale(1.000)',
    '1f6dd': 'translate(-1.70 0.00) scale(1.000)',
    '1f699': 'translate(1.20 0.22) scale(0.997)',
    '1f3cd': 'translate(4.63 1.92) scale(0.973)',
    '1f6f9': 'translate(2.20 0.00) scale(1.000)',
    '1f6d1': 'translate(0.00 -2.20) scale(1.000)',
    '2601': 'translate(-1.20 0.00) scale(1.000)',
    '26c8': 'translate(0.00 -3.70) scale(1.000)',
    '1f326': 'translate(0.00 0.70) scale(1.000)',
    '1f329': 'translate(0.00 -5.20) scale(1.000)',
    '1f32a': 'translate(4.00 3.20) scale(.950)',
    '1f32c': 'translate(3.68 1.00) scale(0.985)',
    '26a1': 'translate(0.23 -3.78) scale(0.997)',
    '2744': 'translate(1.71 1.71) scale(0.973)',
}


def drawings():
    result = {}
    for name, fn in makers().items():
        art = Art(name)
        parts = fn(art)
        if name in FIT:
            parts = [group(parts, FIT[name])]
        result[name] = compact(art.done(parts))
    return result
