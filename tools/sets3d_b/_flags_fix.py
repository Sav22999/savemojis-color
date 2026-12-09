"""SavEmojis Color 3D (style B) — flags: the country flags that do not simply take the flat design.

Every entry says why: square or odd-shaped flags (their own cloth, same folds and shading), flags that must not look
like a neighbour, emblems made cleaner or more faithful than in the flat set. Each one returns the drawing (design
on the cloth plus the shading), keyed by ISO code (or ENG / SCT / WLS).
"""

from sets import _flags_kit as K
from sets._flags_data_m import keys, tiara, inset
from sets3d_b._flags_cloth import Cloth, FLAG
from sets3d_b._flags_designs import flat_layers, square_corners
from kit3d_b import rect, circle, path, poly_d
from sets3d_b import _flags_emblems as E

W, H = 108, 76

# a square cloth (🇨🇭 🇻🇦): the same folds over a narrower width, the same height as the other flags' cloth
SQUARE = Cloth(x0=24, W=80, H=80, w=76, h=76)


def g(parts, tr):
    return f'<g transform="{tr}">' + ''.join(parts) + '</g>'


def ch(art):
    """🇨🇭 square, red with a white cross (arms 6/32 wide, 20/32 long)."""
    u = 76 / 32
    d = [rect(0, 0, 76, 76, 0, '#da291c'), rect(13 * u, 6 * u, 6 * u, 20 * u, 0, '#ffffff'),
         rect(6 * u, 13 * u, 20 * u, 6 * u, 0, '#ffffff')]
    return SQUARE.flag(art, d)


def va(art):
    """🇻🇦 square, yellow and white halves; on the white half the crossed keys (gold over silver, tied by a red cord)
    under the papal tiara (the flat keys and tiara were too thin to read)."""
    d = [rect(0, 0, 38.4, 76, 0, '#ffe000'), rect(38, 0, 38, 76, 0, '#ffffff')]
    with square_corners():
        d += E.vatican_arms(57, 44)
    return SQUARE.flag(art, d, rigid_size=90)


def np_(art):
    """🇳🇵 the two stacked pennants: crimson with a blue border, the white moon above and the white sun below."""
    outline = [(0, 0), (76, 52), (30, 52), (82, 106), (0, 106)]
    inner = inset(outline, 4.5)
    with square_corners():
        moon = K.crescent(20, 36, 10, '#ffffff', .42, .82, -90) + K.star(20, 33, 5.5, '#ffffff', 8, .5)
        sun = K.sun(20, 84, 6.5, 11, '#ffffff', 12)
    d = [path(poly_d(outline), '#003893'), path(poly_d(inner), '#dc143c')] + moon + sun
    cloth = Cloth(x0=30, W=70, H=92, w=82, h=106, waves=2.2)
    return cloth.flag(art, d, outline_local=outline, rigid_size=40)


def mc(art):
    """🇲🇨 red over white like 🇮🇩, but 4:5 (a squarer cloth, as the real flag) and crimson."""
    cloth = Cloth(x0=19, W=90, H=72)
    return cloth.flag(art, [rect(0, 0, W, H / 2 + .4, 0, '#ce1126'), rect(0, H / 2, W, H / 2, 0, '#ffffff')])


def id_(art):
    """🇮🇩 red over white, 2:3, the bright red of the real flag (🇲🇨 is squarer and crimson)."""
    return FLAG.flag(art, [rect(0, 0, W, H / 2 + .4, 0, '#e8101e'), rect(0, H / 2, W, H / 2, 0, '#ffffff')])


def td(art):
    """🇹🇩 blue, yellow, red like 🇷🇴, with the darker indigo blue of Chad (🇷🇴 keeps its cobalt)."""
    with square_corners():
        return FLAG.flag(art, K.vs('#0d2a5e', '#fecb00', '#c60c30'))


def ro(art):
    with square_corners():
        return FLAG.flag(art, K.vs('#0a3d9a', '#fcd116', '#ce1126'))


def recolour(code, pairs, rigid_size=64):
    def draw(art):
        els = flat_layers(code)
        for a, b in pairs:
            els = [e.replace(a, b) for e in els]
        return FLAG.flag(art, els, rigid_size=rigid_size)
    return draw


def al(art):
    """🇦🇱 red with the black double-headed eagle: two heads looking out, raised feathered wings, fanned tail
    (the flat eagle was a spiky blob)."""
    return FLAG.flag(art, [rect(0, 0, W, H, 0, '#e41e20')] + E.eagle_al(54, 37, 1.1), rigid_size=90)


def mx(art):
    """🇲🇽 green, white, red; the coat of arms redrawn: the eagle with the snake on the nopal, in the wreath."""
    with square_corners():
        d = K.vs('#006847', '#ffffff', '#ce1126')
    return FLAG.flag(art, d + E.mexico_arms(54, 38), rigid_size=90)


def gt(art):
    """🇬🇹 sky blue, white, sky blue; the arms redrawn: the quetzal on the scroll, rifles, swords, laurel."""
    with square_corners():
        d = K.vs('#4997d0', '#ffffff', '#4997d0')
    return FLAG.flag(art, d + E.guatemala_arms(54, 38), rigid_size=90)


def ao(art):
    """🇦🇴 red over black; the yellow half cog wheel now with the machete and the star (missing in the flat set)."""
    with square_corners():
        d = K.hs('#cc092f', '#141414')
    return FLAG.flag(art, d + E.angola_arms(54, 38), rigid_size=90)


def es(art):
    """🇪🇸 red, yellow (double), red; the coat of arms redrawn: the quartered shield (Castile, León, Aragon,
    Navarre) under the crown, between the crowned pillars with their red ribbons."""
    with square_corners():
        d = K.hs('#aa151b', '#f1bf00', '#aa151b', r=[1, 2, 1])
    return FLAG.flag(art, d + E.spain_arms(36, 39), rigid_size=90)


def bt(art):
    """🇧🇹 yellow and orange halves; the white dragon redrawn as one serpentine body (the flat one was a chain of
    discs) with its legs holding jewels, the spines and the head with the mane at the top right."""
    with square_corners():
        d = K.poly([(0, 0), (W, 0), (0, H)], '#ffd520') + K.poly([(W, 0), (W, H), (0, H)], '#ff4e12')
    return FLAG.flag(art, d + E.bhutan_dragon())


def it(art):
    """🇮🇹 the approved sample's colours (the cloth is the engine itself)."""
    with square_corners():
        return FLAG.flag(art, K.vs('#1fa356', '#ffffff', '#e8354a'))


DRAW = {
    'IT': it,
    'BT': bt,
    'ES': es,
    'AO': ao,
    'AL': al,
    'MX': mx,
    'GT': gt,
    # 🇸🇮 the real blue and red (the flat set had pure #0000ff and #ff0000)
    'SI': recolour('SI', [('#0000ff', '#005da4'), ('#ff0000', '#ed1c24')]),
    'CH': ch,
    'VA': va,
    'NP': np_,
    'MC': mc,
    'ID': id_,
    'TD': td,
    'RO': ro,
}
