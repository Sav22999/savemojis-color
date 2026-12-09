"""SavEmojis Color 3D — smileys: face-affection (🥰 🤩 😘 😗 ☺️ 😚 😙 🥲) and face-tongue (😋 😛 😜 🤪 😝 🤑).
😍 is the approved sample drawing."""

from sets3d_b._smileys_kit import *  # noqa: F401,F403
from sets3d_b._symbols3d import faceted_star


def hearts_face(art):
    """🥰 smiling face with hearts: blissful closed eyes, rosy cheeks, a warm smile, three little red hearts
    floating around the head."""
    return [face(art), blush(art, 78, 37, 12, 7.5, .65), happy_pair(art, 56, 20, 10, 6),
            brows(art, 38, 20, 18, 0, -2, 4.2), smile_line(art, 64, 66, 25, 6, 34, 146),
            mini_heart(art, 17, 30, 13, -20), mini_heart(art, 113, 24, 11, 18), mini_heart(art, 112, 104, 13, 16)]


def star_struck(art):
    """🤩 star-struck: dazzled, the eyes turned into shining gold stars, a huge open grin."""
    m = dict(hi='#fff8c8', light='#ffe45a', base='#ffc81e', shade='#f59f0e', deep='#c87006', bounce='#f0a83a')
    out = [face(art)]
    for x, rot in ((43, -96), (85, -84)):
        parts, outline = faceted_star(art, x, 49, 19, 8.6, m, 2.4, rot=rot)
        out += [ellipse(x + 1, 51, 18, 17, art.fade('#c86a06', .35))] + parts
        out.append(path(poly_d(outline), art.lin([(0, '#ff7a1a', 0), (.6, '#ff7a1a', 0), (1, '#e0560a', .45)])))
        out.append(glint(x - 4, 44, 2.2, .9))
    out.append(mouth_open(art, 72, 106, 31, curve=2.5))
    return out


def blowing_kiss(art):
    """😘 face blowing a kiss: a wink, puckered lips, and the kiss itself, a small red heart flying off."""
    out = [face(art), eye_real(art, 45, 50, 8.6, 11.6, look=(.6, 0)), closed_eye(art, 84, 54, 10, 6, up=True, rot=-6),
           brow(art, 35, 34, 55, 32, 4.5, -2.5), brow(art, 74, 37, 94, 41, 4.5, -1.5), blush(art, 78, 38, 9, 5.5, .35)]
    out += kiss_lips(art, 62, 86)
    out.append(mini_heart(art, 99, 95, 13, 14))
    return out


def kissing(art):
    """😗 kissing face: open eyes, a neutral look, the lips puckered for a kiss."""
    return [face(art), eyes(art, 50, 19, 8.6, 11.6), brows(art, 33, 20, 18, 0, -2, 4.2)] + kiss_lips(art, 64, 86)


def smiling(art):
    """☺️ smiling face: serene: the eyes peacefully closed (lids down), a soft smile, a light warm blush."""
    return [face(art), blush(art, 78, 37, 11, 7, .45), calm_pair(art, 56, 20, 10, 5.2),
            brows(art, 39, 20, 18, 0, -2.5, 4.2), smile_line(art, 64, 66, 24, 5.6, 36, 144)]


def kissing_closed(art):
    """😚 kissing face with closed eyes: eyes closed tenderly, cheeks blushing, lips puckered."""
    return [face(art), blush(art, 78, 37, 12, 7.5, .65), calm_pair(art, 56, 20, 10, 5.2),
            brows(art, 39, 20, 18, 0, -2.5, 4.2)] + kiss_lips(art, 64, 87)


def kissing_smiling(art):
    """😙 kissing face with smiling eyes: happy squeezed eyes and puckered lips (whistling, a light kiss)."""
    return [face(art), happy_pair(art, 55, 20, 10, 6), brows(art, 37, 20, 18, 0, -2, 4.2)] + kiss_lips(art, 64, 87)


def smile_tear(art):
    """🥲 smiling face with tear: smiling through it: eyes half closed and glistening, brows lifted in the middle,
    a brave smile, a single tear rolling down the cheek."""
    out = [face(art), eyes(art, 52, 19, 8.6, 11, look=(0, 1), lid=.38), brows(art, 36, 20, 18, 4, -.5, 4.2),
           smile_line(art, 64, 64, 24, 5.6, 38, 142)]
    out += tear_line(art, 88, 62, 86, 7)
    return out


# ---------------------------------------------------------------- face-tongue

def savoring(art):
    """😋 face savoring food: yum: happy closed eyes, a contented smile, the tongue licking the corner of the lips."""
    out = [face(art), blush(art, 76, 38, 10, 6, .4), happy_pair(art, 54, 20, 10, 6), brows(art, 36, 20, 18, 0, -2, 4.2)]
    out += tongue_out(art, 79, 82, 9, 15, -38)
    out += ink(art, [(38, 76), (52, 87), (68, 89), (82, 84), (92, 76)], 6)
    return out


def tongue(art):
    """😛 face with tongue: open eyes, a playful smile, the tongue stuck straight out."""
    out = [face(art), eyes(art, 49, 19, 8.8, 11.8), brows(art, 32, 20, 18, 0, -2.5, 4.4)]
    out += tongue_out(art, 66, 84, 12.5, 26)
    out += ink(art, [(38, 78), (52, 85), (66, 86.5), (80, 85), (92, 78)], 6)
    return out


def wink_tongue(art):
    """😜 winking face with tongue: cheeky: one eye open wide, the other winking, the tongue out to one side."""
    out = [face(art), eye_real(art, 45, 49, 9.4, 12.6, look=(.6, 0)), closed_eye(art, 84, 54, 10, 6.2, up=True, rot=-6),
           brow(art, 34, 31, 55, 29, 4.6, -3), brow(art, 74, 38, 94, 42, 4.6, -1.5)]
    out += tongue_out(art, 70, 84, 12, 24, -14)
    out += ink(art, [(38, 80), (52, 87), (68, 88), (82, 84), (92, 75)], 6)
    return out


def zany(art):
    """🤪 zany face: goofy: one eye wide open, the other small, the brows all over the place, a big grin with the
    tongue hanging out sideways, the whole face tipped."""
    feats = [eye_real(art, 44, 48, 11, 14.5, look=(1.5, -1)), eye_real(art, 86, 54, 6.6, 8.6, look=(-1, 1)),
             brow(art, 31, 28, 55, 26, 4.8, -4), brow(art, 76, 44, 95, 40, 4.4, -1)]
    pts = smile_pts(34, 96, 74, 77, 98)
    feats += mouth_hole(art, pts)
    feats += teeth_band(art, pts, 70, 81)
    feats += tongue_out(art, 76, 86, 12, 25, -24)
    return [face(art), group(feats, 'rotate(-10 64 64)')]


def squint_tongue(art):
    """😝 squinting face with tongue: eyes screwed shut, mouth stretched in a grin, the tongue out as far as it goes."""
    out = [face(art), squint_pair(art, 50, 21, 12, 6.6), brows(art, 31, 21, 18, 0, -2, 4.2)]
    pts = smile_pts(32, 96, 74, 77, 95)
    out += mouth_hole(art, pts)
    out += teeth_band(art, pts, 70, 81)
    out += tongue_out(art, 64, 86, 13, 28)
    return out


def dollar(art, x, y, s=1.0):
    """A bold green dollar sign (the eyes of 🤑)."""
    col = ('#4fd06a', '#138a3a')
    S = lambda pts: [(x + a * s, y + b * s) for a, b in pts]
    out = [ellipse(x + 1, y + 1.5, 13 * s, 15 * s, art.fade('#1a6a2a', .25))]
    out += ink(art, S([(0, -15), (0, 15)]), 3.8 * s, .9, .25, col)
    out += ink(art, S([(8, -8), (2, -11), (-6, -9.5), (-7.5, -3.5), (0, 0), (7.5, 3.5), (6, 9.5), (-2, 11), (-8, 8)]), 6 * s, .7, .3, col)
    return out


def money_mouth(art):
    """🤑 money-mouth face: dollar signs for eyes, a greedy grin, the tongue a green banknote."""
    out = [face(art), dollar(art, 44, 48), dollar(art, 84, 48), brows(art, 26, 20, 18, 0, -3, 4.4)]
    pts = smile_pts(33, 95, 74, 77, 96)
    out += mouth_hole(art, pts)
    out += teeth_band(art, pts, 70, 81)
    bill = [(50, 85), (78, 85), (79, 112), (49, 112)]
    out += [path(smooth_d(bill, k=.25), art.lin([(0, '#bfeaa0'), (.5, '#8fd27a'), (1, '#4fa654')])),
            path(poly_d(rounded_pts([(53, 89), (75, 89), (75.6, 108), (52.4, 108)], 2)), '#2e8a3e', .35),
            path(poly_d(rounded_pts([(55, 91), (73, 91), (73.4, 106), (54.6, 106)], 2)), '#a8e08e'),
            ellipse(64, 98.5, 5.5, 6, art.lin([(0, '#3c9a4a'), (1, '#24723a')])),
            path(smooth_d([(50, 85), (64, 89), (78, 85)], closed=False) + 'Z', '#2a5a2a', .3)]
    return out


DRAW = {
    '1f970': hearts_face,
    '1f929': star_struck,
    '1f618': blowing_kiss,
    '1f617': kissing,
    '263a': smiling,
    '1f61a': kissing_closed,
    '1f619': kissing_smiling,
    '1f972': smile_tear,
    '1f60b': savoring,
    '1f61b': tongue,
    '1f61c': wink_tongue,
    '1f92a': zany,
    '1f61d': squint_tongue,
    '1f911': money_mouth,
}
