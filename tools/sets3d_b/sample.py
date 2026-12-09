"""SavEmojis Color 3D — the sample set: about forty emojis drawn in the volumetric style, to judge it before the
whole set is redrawn. `drawings()` returns {file name: list of SVG elements}, like the sets of tools/sets/."""

from kit3d_b import Art
from sets3d_b import _faces3d

ORDER = ['1f600', '1f602', '1f60d', '1f973', '1f60e', '1f62d', '1f914', '1f634', '2764', '1f525', '2b50', '1f44d',
         '1f44b', '1f64f', '1f9d1', '1f469-200d-1f4bb', '1f436', '1f431', '1f98a', '1f427', '1f98b', '1f33b', '1f34e',
         '1f355', '1f354', '2615', '1f382', '26bd', '1f381', '1f697', '1f680', '1f3e0', '1f308', '2600', '1f4a1',
         '1f4f1', '1f48e', '1f1ee-1f1f9', '2705']


def makers():
    out = {}
    out.update(_faces3d.FACES)
    # _hands_new comes after _faces3d and _hands3d: its 👍, 🙏 and 🤔 (the hands redrawn as one solid each) replace
    # the previous ones
    for mod in ('_symbols3d', '_hands3d', '_animals3d', '_things3d', '_hands_new'):
        try:
            m = __import__(f'sets3d_b.{mod}', fromlist=['DRAW'])
            out.update(m.DRAW)
        except ModuleNotFoundError:
            pass
    return out


def drawings():
    mk = makers()
    result = {}
    for name in ORDER:
        if name in mk:
            art = Art(name)
            result[name] = art.done(mk[name](art))
    return result
