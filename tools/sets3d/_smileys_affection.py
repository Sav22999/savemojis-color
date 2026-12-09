"""SavEmojis Color 3D — smileys: face-affection (🥰 🤩 😘 😗 ☺️ 😚 😙 🥲) and face-tongue (😋 😛 😜 🤪 😝 🤑).
😍 is the approved sample drawing."""

from sets3d._smileys_kit import *  # noqa: F401,F403
from sets3d._symbols3d import faceted_star


def hearts_face(art):
    """🥰 smiling face with hearts: blissful closed eyes, rosy cheeks, a warm smile, three little red hearts
    floating around the head."""
    return [face(art), blush(art, 78, 37, 12, 7.5, .65), happy_pair(art, 56, 20, 10, 6),
            brows(art, 38, 20, 18, 0, -2, 4.2), smile_line(art, 64, 66, 25, 6, 34, 146),
            mini_heart(art, 21, 27, 17, -20), mini_heart(art, 107, 21, 15, 18), mini_heart(art, 106, 102, 17, 16)]


def star_struck(art):
    """🤩 star-struck: dazzled, the eyes turned into shining sky-blue stars (the owner's choice: azure, they stand out
    on the yellow face), a huge open grin."""
    m = dict(hi='#f0fbff', light='#8fd8ff', base='#3cb0f4', shade='#1d87d8', deep='#0f58a6', bounce='#5cbcf2')
    out = [face(art)]
    for x, rot in ((41, -96), (87, -84)):
        parts, outline = faceted_star(art, x, 47, 24, 10.8, m, 2.6, rot=rot)
        out += [ellipse(x + 1, 50, 22, 21, art.fade('#c86a06', .35))]
        out.append(mark('stareye', parts + [path(poly_d(outline), art.lin([(0, '#1e78c8', 0), (.6, '#1e78c8', 0), (1, '#0d4c96', .45)])),
                                            glint(x - 5, 41, 2.6, .9)], cx=x, cy=47))
    out.append(mouth_open(art, 75, 108, 30, curve=2.5))
    return out


def blowing_kiss(art):
    """😘 face blowing a kiss: a wink, puckered lips, and the kiss itself, a small red heart flying off."""
    out = [face(art), eye_real(art, 45, 50, 8.6, 11.6, look=(.6, 0)), closed_eye(art, 84, 54, 10, 6, up=True, rot=-6),
           brow(art, 35, 34, 55, 32, 4.5, -2.5), brow(art, 74, 37, 94, 41, 4.5, -1.5), blush(art, 78, 38, 9, 5.5, .35)]
    out += kiss_lips(art, 58, 87, 1.1)
    out.append(mini_heart(art, 97, 94, 22, 14))
    return out


def kissing(art):
    """😗 kissing face: open eyes, a neutral look, the lips puckered for a kiss."""
    return [face(art), eyes(art, 50, 19, 9, 12), brows(art, 33, 20, 18, 0, -2, 4.4)] + kiss_lips(art, 64, 87, 1.3)


def smiling(art):
    """☺️ smiling face: serene: the eyes peacefully closed (lids down), a soft smile, a light warm blush."""
    return [face(art), blush(art, 78, 37, 12, 7.5, .6), calm_pair(art, 56, 20, 11, 6.4),
            brows(art, 39, 20, 18, 0, -2.5, 4.4), smile_line(art, 64, 66, 26, 6.6, 34, 146)]


def kissing_closed(art):
    """😚 kissing face with closed eyes: eyes closed tenderly, cheeks blushing, lips puckered."""
    return [face(art), blush(art, 78, 36, 13, 8, .8), calm_pair(art, 56, 20, 11, 6.4),
            brows(art, 39, 20, 18, 0, -2.5, 4.4)] + kiss_lips(art, 64, 88, 1.3)


def kissing_smiling(art):
    """😙 kissing face with smiling eyes: happy squeezed eyes and puckered lips (whistling, a light kiss)."""
    return [face(art), happy_pair(art, 54, 20, 11, 7), brows(art, 36, 20, 18, 0, -2, 4.4)] + kiss_lips(art, 64, 88, 1.3)


def smile_tear(art):
    """🥲 smiling face with tear: smiling through it: eyes half closed and glistening, brows lifted in the middle,
    a brave smile, a single tear rolling down the cheek."""
    out = [face(art), eyes(art, 52, 19, 8.6, 11, look=(0, 1), lid=.38), brows(art, 36, 20, 18, 4, -.5, 4.2),
           smile_line(art, 64, 64, 24, 5.6, 38, 142)]
    out += tear_line(art, 88, 62, 92, 10)
    return out


# ---------------------------------------------------------------- face-tongue

def savoring(art):
    """😋 face savoring food: yum: happy closed eyes, a contented smile, the tongue licking the corner of the lips."""
    out = [face(art), blush(art, 76, 38, 10, 6, .4), happy_pair(art, 54, 20, 10, 6), brows(art, 36, 20, 18, 0, -2, 4.2)]
    line = [(36, 75), (52, 87), (68, 89), (82, 84), (94, 75)]
    out += tongue_out(art, 78, 82, 13, 22, -36, under=line)
    out += ink(art, line, 6.6)
    return out


def tongue(art):
    """😛 face with tongue: open eyes, a playful smile, the tongue stuck straight out."""
    out = [face(art), eyes(art, 49, 19, 8.8, 11.8), brows(art, 32, 20, 18, 0, -2.5, 4.4)]
    line = [(34, 76), (50, 84), (66, 85.5), (82, 84), (96, 76)]
    out += tongue_out(art, 66, 82, 17, 38, under=line)
    out += ink(art, line, 6.6)
    return out


def wink_tongue(art):
    """😜 winking face with tongue: cheeky: one eye open wide, the other winking, the tongue out to one side."""
    out = [face(art), eye_real(art, 45, 49, 9.4, 12.6, look=(.6, 0)), closed_eye(art, 84, 54, 10, 6.2, up=True, rot=-6),
           brow(art, 34, 31, 55, 29, 4.6, -3), brow(art, 74, 38, 94, 42, 4.6, -1.5)]
    line = [(36, 79), (52, 86), (68, 87), (84, 83), (95, 74)]
    out += tongue_out(art, 70, 82, 16, 36, -16, under=line)
    out += ink(art, line, 6.6)
    return out


def zany(art):
    """🤪 zany face: goofy: one eye wide open, the other small, the brows all over the place, a big grin with the
    tongue hanging out sideways, the whole face tipped."""
    feats = [eye_real(art, 44, 48, 11, 14.5, look=(1.5, -1)), eye_real(art, 86, 54, 6.6, 8.6, look=(-1, 1)),
             brow(art, 31, 28, 55, 26, 4.8, -4), brow(art, 76, 44, 95, 40, 4.4, -1)]
    pts = smile_pts(34, 96, 74, 77, 98)
    feats += mouth_hole(art, pts)
    feats += tongue_out(art, 75, 85, 16, 35, -24, root='straight')   # its flat root hides behind the teeth
    feats += teeth_band(art, pts, 70, 81)          # after the tongue: the tongue comes out from behind the teeth
    return [face(art), group(feats, 'rotate(-10 64 64)')]


def squint_tongue(art):
    """😝 squinting face with tongue: eyes screwed shut, mouth stretched in a grin, the tongue out as far as it goes."""
    out = [face(art), squint_pair(art, 46, 22, 15, 8), brows(art, 25, 22, 18, 0, -2, 4.4)]
    pts = smile_pts(28, 100, 68, 71, 90)
    out += mouth_hole(art, pts)
    out += tongue_out(art, 64, 80, 18, 42)
    out += teeth_band(art, pts, 64, 75)            # after the tongue: the tongue comes out from behind the teeth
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
    out = [face(art), mark('eye', dollar(art, 42, 46, 1.35), cx=42, cy=46), mark('eye', dollar(art, 86, 46, 1.35), cx=86, cy=46),
           brows(art, 20, 22, 18, 0, -3, 4.4)]
    pts = smile_pts(33, 95, 74, 77, 96)
    out += mouth_hole(art, pts)
    out += teeth_band(art, pts, 70, 81)
    bill = [(45, 84), (83, 84), (85, 121), (43, 121)]
    out += mark('tongue', [path(smooth_d([(x + 1.5, y + 2) for x, y in bill], k=.25), '#1a5a24', .3),
            path(smooth_d(bill, k=.25), art.lin([(0, '#c8f0a8'), (.5, '#8fd27a'), (1, '#3f9a48')])),
            path(poly_d(rounded_pts([(49, 89), (79, 89), (80, 116), (48, 116)], 2.5)), '#2e8a3e', .45),
            path(poly_d(rounded_pts([(51.5, 91.5), (76.5, 91.5), (77.2, 113.5), (50.8, 113.5)], 2.5)), '#aee494'),
            ellipse(64, 102.5, 7.5, 8.5, art.lin([(0, '#3c9a4a'), (1, '#1e6a32')])),
            ellipse(56, 96, 6, 2, art.fade(WHITE, .6)),
            path(smooth_d([(45, 84), (64, 89), (83, 84)], closed=False) + 'Z', '#2a5a2a', .3)])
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
