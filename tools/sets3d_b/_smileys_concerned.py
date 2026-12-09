"""SavEmojis Color 3D — smileys: face-concerned (😕 🫤 😟 🙁 ☹️ 😮 😯 😲 😳 🫪 🥺 🥹 😦 😧 😨 😰 😥 😢 😖 😣 😞 😓 😩 😫).
😭 is the approved sample drawing; 😱 and 🥱 are with the faces with hands."""

from sets3d_b._smileys_kit import *  # noqa: F401,F403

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
    return [face(art), eyes(art, 52, 19, 8.8, 12, look=(0, -1.5)), brows(art, 35, 20, 18, 7, 1.5, 4.6),
            ink(art, [(46, 94), (54, 88), (64, 86.5), (74, 88), (82, 94)], 6)]


def slight_frown(art):
    """🙁 slightly frowning face: a small frown, the eyes and brows still calm."""
    return [face(art), eyes(art, 51, 19, 8.6, 11.6), brows(art, 35, 20, 18, 1, -.5, 4.4),
            smile_line(art, 64, 104, 18, 5.6, 238, 302)]


def frowning(art):
    """☹️ frowning face: unhappy: a full frown, brows tilted in sadness."""
    return [face(art), eyes(art, 52, 19, 8.6, 11.4, look=(0, 1)), brows(art, 37, 20, 18, 4, 0, 4.4),
            smile_line(art, 64, 112, 26, 6, 236, 304)]


def open_mouth(art):
    """😮 face with open mouth: surprised: brows up, the mouth open in an 'oh'."""
    return [face(art), eyes(art, 50, 19, 8.8, 12), brows(art, 30, 20, 18, 0, -3, 4.4), o_mouth(art, 64, 89, 11, 12.5)]


def hushed(art):
    """😯 hushed face: quietly stunned: eyes wide, brows lifted high, a small round mouth."""
    return [face(art), eyes(art, 50, 19, 9.2, 12.6), brows(art, 28, 20, 17, 1, -3.5, 4.4), o_mouth(art, 64, 88, 6.4, 7.4, tongue=False)]


def astonished(art):
    """😲 astonished face: shocked: huge staring eyes, brows shot up, the jaw dropped in a tall open mouth."""
    return [face(art), eyes(art, 46, 20, 11, 14.5), brows(art, 24, 20, 18, 1, -4, 4.6),
            o_mouth(art, 64, 90, 12.5, 17, teeth=True)]


def flushed(art):
    """😳 flushed face: embarrassed: bright red cheeks, eyes wide open staring, the mouth a small tight line."""
    return [face(art), blush(art, 76, 36, 15, 10, .9), eyes(art, 51, 19, 10.4, 13.4, look=(0, 0)),
            brows(art, 32, 20, 17, 2, -2.5, 4.4), ink(art, [(56, 90), (64, 89), (72, 90)], 5.4, .6)]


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
    return [face(art), wet_eye(art, 44, 54, 12, 14.6, (0, -1.2)), wet_eye(art, 84, 54, 12, 14.6, (0, -1.2)),
            brows(art, 32, 21, 18, 6, 1.5, 4.4), smile_line(art, 64, 103, 12, 5.4, 235, 305)]


def holding_tears(art):
    """🥹 face holding back tears: moved: eyes welling up with water about to spill, brows lifted, a wobbly smile
    pressed tight."""
    out = [face(art), wet_eye(art, 44, 54, 10.6, 13, (0, -.6), .8), wet_eye(art, 84, 54, 10.6, 13, (0, -.6), .8),
           brows(art, 34, 20, 18, 6, 1, 4.4)]
    out += ink(art, [(46, 88), (53, 91), (60, 88.5), (68, 91), (75, 88.5), (82, 90)], 5.4)
    return out


def frown_open(art):
    """😦 frowning face with open mouth: dismayed: the mouth open and turned down, brows a little raised."""
    return [face(art), eyes(art, 50, 19, 8.8, 12), brows(art, 32, 20, 18, 3, -1.5, 4.4),
            frown_mouth(art, 64, 80, 98, 18, tongue=True)]


def anguished(art):
    """😧 anguished face: distressed: brows knotted up in the middle, eyes wide, the mouth wide open and down,
    the upper teeth showing."""
    return [face(art), eyes(art, 50, 19, 9.6, 12.6), brows(art, 32, 20, 18, 9, 2, 4.8),
            frown_mouth(art, 64, 78, 102, 22, teeth=True)]


def fearful(art):
    """😨 fearful face: scared: the colour drained from the forehead (blue), eyes wide, brows up, the mouth open
    and stretched down."""
    return [face(art), fear_wash(art, end=78), eyes(art, 54, 19, 9.6, 12.6), brows(art, 37, 20, 18, 7, 1.5, 4.6),
            frown_mouth(art, 64, 82, 102, 20, teeth=True)]


def anxious_sweat(art):
    """😰 anxious face with sweat: in a cold sweat: blue forehead, a big drop of sweat, worried eyes, the mouth open
    and down."""
    return [face(art), fear_wash(art, end=76), eyes(art, 55, 19, 9, 12, look=(-.6, .4)), brows(art, 39, 20, 18, 7, 1.5, 4.6),
            frown_mouth(art, 64, 84, 101, 17), tear3d(art, 104, 34, 12.5, -12)]


def sad_relieved(art):
    """😥 sad but relieved face: phew, but sad: sad eyes and brows, a little frown, a drop of sweat on the side of the
    forehead."""
    return [face(art), eyes(art, 53, 19, 8.6, 11, look=(0, 1.4), lid=.3), brows(art, 37, 20, 18, 6, .5, 4.4),
            smile_line(art, 64, 106, 16, 5.6, 238, 302), tear3d(art, 106, 38, 11, -10)]


def crying(art):
    """😢 crying face: sad: brows tilted, a frown, one big tear rolling down from an eye."""
    out = [face(art), eyes(art, 52, 19, 8.8, 11.6, look=(0, 1)), brows(art, 36, 20, 18, 6, 1, 4.4),
           smile_line(art, 64, 108, 20, 5.8, 237, 303)]
    out += tear_line(art, 87, 62, 90, 9)
    return out


def confounded(art):
    """😖 confounded face: frustrated: eyes screwed shut, brows knotted, the mouth a tight zigzag."""
    out = [face(art), squint_pair(art, 54, 21, 11, 6.2), brows(art, 37, 20, 18, 6, 1, 4.4)]
    out += ink(art, [(42, 90), (50, 84), (58, 92), (66, 84), (74, 92), (82, 84), (88, 89)], 5.4, .5, k=3)
    return out


def persevering(art):
    """😣 persevering face: straining through it: eyes squeezed shut, brows tilted, the lips pressed into a bent
    line."""
    out = [face(art), squint_pair(art, 55, 21, 11, 6.2), brows(art, 38, 20, 18, 5, 0, 4.4)]
    out += ink(art, [(46, 96), (56, 88), (64, 86.5), (72, 88), (82, 96)], 6.2, .5)
    return out


def disappointed(art):
    """😞 disappointed face: let down: eyes lowered under heavy lids, sad brows, a clear frown."""
    return [face(art), eyes(art, 55, 19, 8.6, 10.6, look=(0, 3), lid=.55), brows(art, 39, 20, 18, 6, .5, 4.4),
            smile_line(art, 64, 112, 22, 5.8, 238, 302)]


def downcast_sweat(art):
    """😓 downcast face with sweat: dejected after an effort: eyes closed and lowered, sad brows, a frown, a drop of
    sweat."""
    return [face(art), calm_pair(art, 58, 20, 10, 5.2), brows(art, 40, 20, 18, 5, .5, 4.4),
            smile_line(art, 64, 110, 18, 5.6, 238, 302), tear3d(art, 104, 32, 12, -12)]


def weary(art):
    """😩 weary face: fed up and worn out: eyes shut in sad arcs, brows high in the middle, the mouth open in a
    long groan."""
    return [face(art), happy_pair(art, 57, 20, 9.5, 6, 14), brows(art, 37, 20, 18, 8, 1.5, 4.6),
            frown_mouth(art, 64, 78, 104, 20, teeth=True)]


def tired(art):
    """😫 tired face: exhausted and complaining: eyes screwed shut, the mouth wide open showing the teeth, brows
    tilted."""
    pts = smooth_pts([(42, 84), (64, 79), (86, 84), (88, 98), (82, 104), (64, 105), (46, 104), (40, 98)], 6)
    out = [face(art), squint_pair(art, 53, 21, 11.5, 6.4), brows(art, 35, 20, 18, 6, 1, 4.4)]
    out += mouth_hole(art, pts)
    out += teeth_band(art, pts, 76, 88) + tongue_in(art, pts, 64, 104, 13, 6)
    return out


DRAW = {
    '1f615': confused, '1fae4': diagonal_mouth, '1f61f': worried, '1f641': slight_frown, '2639': frowning,
    '1f62e': open_mouth, '1f62f': hushed, '1f632': astonished, '1f633': flushed, '1faea': distorted,
    '1f97a': pleading, '1f979': holding_tears, '1f626': frown_open, '1f627': anguished, '1f628': fearful,
    '1f630': anxious_sweat, '1f625': sad_relieved, '1f622': crying, '1f616': confounded, '1f623': persevering,
    '1f61e': disappointed, '1f613': downcast_sweat, '1f629': weary, '1f62b': tired,
}
