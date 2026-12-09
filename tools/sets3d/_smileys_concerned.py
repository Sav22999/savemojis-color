"""SavEmojis Color 3D — smileys: face-concerned (😕 🫤 😟 🙁 ☹️ 😮 😯 😲 😳 🫪 🥺 🥹 😦 😧 😨 😰 😥 😢 😖 😣 😞 😓 😩 😫).
😭 is the approved sample drawing; 😱 and 🥱 are with the faces with hands."""

from sets3d._smileys_kit import *  # noqa: F401,F403

FEAR = '#3f7cf2'


def confused(art):
    """😕 confused face: puzzled, not sure what is going on: one brow up and one knitted, the eyes glancing up to the
    side, the mouth a wobbly curve that sags at one corner."""
    out = [face(art), eyes(art, 52, 19, 8.6, 11.6, look=(-2, -2.4)), brow(art, 34, 36, 55, 39, 4.6, -1),
           brow(art, 73, 34, 94, 27, 4.6, -3.5)]
    out += ink(art, [(44, 88), (52, 85), (62, 86), (72, 90), (82, 96)], 5.8)
    return out


def diagonal_mouth(art):
    """🫤 face with diagonal mouth: meh, unimpressed: a level, half-lidded gaze, flat brows, the mouth one perfectly
    straight line on a steep slant."""
    return [face(art), eyes(art, 52, 19, 8.6, 11.4, lid=.3), brows(art, 37, 20, 18, 0, 0, 4.4),
            ink(art, [(42, 96), (64, 88), (86, 80)], 6, .75)]


def worried(art):
    """😟 worried face: brows pulled up in the middle, eyes wide and looking up, the mouth turned down."""
    return [face(art), eyes(art, 52, 19, 9.6, 13, look=(0, -1.5)), brows(art, 33, 20, 19, 9, 2, 5),
            ink(art, [(42, 97), (52, 89), (64, 87), (76, 89), (86, 97)], 7)]


def slight_frown(art):
    """🙁 slightly frowning face: a small frown, the eyes and brows still calm."""
    return [face(art), eyes(art, 51, 19, 9.2, 12.4), brows(art, 35, 20, 18, 1.5, -.5, 4.6),
            smile_line(art, 64, 106, 22, 6.6, 236, 304)]


def frowning(art):
    """☹️ frowning face: unhappy: a full frown, brows tilted in sadness."""
    return [face(art), eyes(art, 52, 19, 9.2, 12, look=(0, 1)), brows(art, 36, 20, 18, 5, 0, 4.8),
            smile_line(art, 64, 116, 32, 7.4, 234, 306)]


def open_mouth(art):
    """😮 face with open mouth: surprised: brows up, the mouth open in an 'oh'."""
    return [face(art), eyes(art, 48, 19, 9.6, 13), brows(art, 28, 20, 18, 0, -3, 4.6), o_mouth(art, 64, 90, 14, 16)]


def hushed(art):
    """😯 hushed face: quietly stunned: eyes wide, brows lifted high, a small round mouth."""
    return [face(art), eyes(art, 49, 19, 10, 13.6), brows(art, 26, 20, 17, 1, -3.5, 4.6), o_mouth(art, 64, 89, 8, 9.4, tongue=False)]


def astonished(art):
    """😲 astonished face: shocked: huge staring eyes, brows shot up, the jaw dropped in a tall open mouth."""
    return [face(art), eyes(art, 44, 21, 12.6, 16.6), brows(art, 19, 21, 18, 1, -4, 4.8),
            o_mouth(art, 64, 91, 14.5, 20, teeth=True)]


def flushed(art):
    """😳 flushed face: embarrassed: bright red cheeks, eyes wide open staring, the mouth a small tight line."""
    return [face(art), blush(art, 76, 35, 18, 12, 1), blush(art, 76, 35, 11, 7, .7), eyes(art, 50, 19, 11.4, 14.6, look=(0, 0)),
            brows(art, 30, 20, 17, 2, -2.5, 4.6), ink(art, [(55, 92), (64, 91), (73, 92)], 6, .6)]


WARP = [(30, 16), (62, 6), (94, 10), (116, 30), (122, 60), (112, 92), (88, 116), (56, 122), (26, 112), (8, 86), (8, 52)]


def distorted(art):
    """🫪 distorted face: everything warped: the head squashed out of shape like a soft toy, the features pulled
    askew, the mouth a twisted wavy line."""
    m = soft(FACE, .4)
    pts = smooth_pts(WARP, 8)
    fill = art.rad([(0, m['hi']), (.3, m['light']), (.6, m['base']), (.86, m['shade']), (.97, m['deep']), (1, m['bounce'])],
                   cx=.42, cy=.36, r=.7)
    out = [path(smooth_d(WARP), fill), glass(art, pts, '#ffe46a', hl=.7, dot_at=(-.24, -.36))]
    out += [eye_real(art, 46, 46, 8, 12.4, look=(1, 0)), eye_real(art, 86, 56, 9.6, 9, look=(-1, 0)),
            brow(art, 34, 30, 54, 26, 4.4, -2), brow(art, 76, 44, 98, 40, 4.4, 2)]
    out += ink(art, [(36, 88), (48, 80), (60, 92), (74, 84), (88, 96)], 5.6)
    return out


def pleading(art):
    """🥺 pleading face: puppy eyes: huge glistening eyes brimming with tears, brows tilted up, a small trembling
    frown."""
    return [face(art), wet_eye(art, 42, 54, 14.6, 17.6, (0, -1.2)), wet_eye(art, 86, 54, 14.6, 17.6, (0, -1.2)),
            brows(art, 28, 22, 18, 7, 1.5, 4.6), smile_line(art, 64, 106, 14, 6, 235, 305)]


def holding_tears(art):
    """🥹 face holding back tears: moved: eyes welling up with water about to spill, brows lifted, a wobbly smile
    pressed tight."""
    out = [face(art), wet_eye(art, 43, 54, 12.6, 15, (0, -.6), .9), wet_eye(art, 85, 54, 12.6, 15, (0, -.6), .9),
           brows(art, 31, 21, 18, 7, 1, 4.6)]
    out += ink(art, [(42, 89), (50, 93), (58, 89), (66, 93), (74, 89), (82, 93), (88, 90)], 6.4)
    return out


def frown_open(art):
    """😦 frowning face with open mouth: dismayed: the mouth open and turned down, brows a little raised."""
    return [face(art), eyes(art, 49, 19, 9.4, 12.6), brows(art, 30, 20, 18, 4, -1.5, 4.6),
            frown_mouth(art, 64, 78, 102, 22, tongue=True)]


def anguished(art):
    """😧 anguished face: distressed: brows knotted up in the middle, eyes wide, the mouth wide open and down,
    the upper teeth showing."""
    return [face(art), eyes(art, 49, 19, 10, 13.2), brows(art, 30, 20, 19, 11, 2, 5.2),
            frown_mouth(art, 64, 76, 106, 26, teeth=True)]


def fearful(art):
    """😨 fearful face: scared: the colour drained from the forehead (blue), eyes wide, brows up, the mouth open
    and stretched down."""
    return [face(art), fear_wash(art, end=84), eyes(art, 54, 19, 10.4, 13.6), brows(art, 36, 20, 18, 8, 1.5, 4.8),
            frown_mouth(art, 64, 82, 106, 24, teeth=True)]


def anxious_sweat(art):
    """😰 anxious face with sweat: in a cold sweat: blue forehead, a big drop of sweat, worried eyes, the mouth open
    and down."""
    return [face(art), fear_wash(art, end=82), eyes(art, 56, 19, 9.6, 12.6, look=(-.6, .4)), brows(art, 40, 20, 18, 8, 1.5, 4.8),
            frown_mouth(art, 64, 84, 104, 20), bold_drop(art, 105, 38, 17, -12)]


def sad_relieved(art):
    """😥 sad but relieved face: phew, but sad: sad eyes and brows, a little frown, a drop of sweat on the side of the
    forehead."""
    return [face(art), eyes(art, 53, 19, 9.2, 11.6, look=(0, 1.4), lid=.3), brows(art, 37, 20, 18, 7, .5, 4.6),
            smile_line(art, 64, 108, 20, 6.4, 238, 302), tear3d(art, 104, 38, 17, -10)]


def crying(art):
    """😢 crying face: sad: brows tilted, a frown, one big tear rolling down from an eye."""
    out = [face(art), eyes(art, 52, 19, 9.2, 12.2, look=(0, 1)), brows(art, 36, 20, 18, 7, 1, 4.6),
           smile_line(art, 64, 110, 24, 6.6, 237, 303)]
    out += tear_line(art, 86, 62, 98, 13)
    return out


def confounded(art):
    """😖 confounded face: frustrated: eyes screwed shut, brows knotted, the mouth a tight zigzag."""
    out = [face(art), squint_pair(art, 52, 22, 14, 7.6), brows(art, 33, 21, 18, 7, 1, 4.8)]
    out += ink(art, [(36, 92), (45, 83), (55, 94), (64, 83), (73, 94), (83, 83), (92, 91)], 7, .5, k=3)
    return out


def persevering(art):
    """😣 persevering face: straining through it: eyes squeezed shut, brows tilted, the lips pressed into a bent
    line."""
    out = [face(art), squint_pair(art, 53, 22, 14, 7.6), brows(art, 34, 21, 18, 6, 0, 4.8)]
    out += ink(art, [(40, 99), (54, 89), (64, 87), (74, 89), (88, 99)], 7.4, .5)
    return out


def disappointed(art):
    """😞 disappointed face: let down: eyes lowered under heavy lids, sad brows, a clear frown."""
    return [face(art), eyes(art, 55, 19, 9.4, 11.4, look=(0, 3), lid=.58), brows(art, 38, 20, 18, 7, .5, 4.8),
            smile_line(art, 64, 116, 30, 7.2, 236, 304)]


def downcast_sweat(art):
    """😓 downcast face with sweat: dejected after an effort: eyes closed and lowered, sad brows, a frown, a drop of
    sweat."""
    return [face(art), calm_pair(art, 58, 20, 11, 6.4), brows(art, 40, 20, 18, 6, .5, 4.6),
            smile_line(art, 64, 113, 24, 6.6, 238, 302), tear3d(art, 103, 32, 18, -12)]


def weary(art):
    """😩 weary face: fed up and worn out: eyes shut in sad arcs, brows high in the middle, the mouth open in a
    long groan."""
    return [face(art), happy_pair(art, 56, 21, 11, 7.4, 16), brows(art, 35, 21, 18, 10, 1.5, 5),
            frown_mouth(art, 64, 76, 108, 25, teeth=True)]


def tired(art):
    """😫 tired face: exhausted and complaining: eyes screwed shut, the mouth wide open showing the teeth, brows
    tilted."""
    pts = smooth_pts([(36, 82), (64, 76), (92, 82), (94, 100), (86, 108), (64, 109), (42, 108), (34, 100)], 6)
    out = [face(art), squint_pair(art, 50, 22, 15, 8), brows(art, 30, 21, 18, 7, 1, 4.8)]
    out += mouth_hole(art, pts)
    out += teeth_band(art, pts, 72, 87) + tongue_in(art, pts, 64, 108, 16, 7)
    return out


DRAW = {
    '1f615': confused, '1fae4': diagonal_mouth, '1f61f': worried, '1f641': slight_frown, '2639': frowning,
    '1f62e': open_mouth, '1f62f': hushed, '1f632': astonished, '1f633': flushed, '1faea': distorted,
    '1f97a': pleading, '1f979': holding_tears, '1f626': frown_open, '1f627': anguished, '1f628': fearful,
    '1f630': anxious_sweat, '1f625': sad_relieved, '1f622': crying, '1f616': confounded, '1f623': persevering,
    '1f61e': disappointed, '1f613': downcast_sweat, '1f629': weary, '1f62b': tired,
}
