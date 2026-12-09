import math
"""SavEmojis Color 3D — smileys: face-neutral-skeptical (🤐 🤨 😐 😑 😶 🫥 😶‍🌫️ 😏 😒 🙄 😬 😮‍💨 🤥 🫨 🙂‍↔️ 🙂‍↕️) and
face-sleepy (😌 😔 😪 🤤 🫩). 😴 is the approved sample drawing."""

from sets3d._smileys_kit import *  # noqa: F401,F403

METAL = ('#f4f6f8', '#c3cad3', '#8a949f', '#5f6873')


def zipper(art, x0=28, x1=92, y=86):
    """A metal zip closing the mouth: two interlocking rows of teeth on a fabric tape, the slider and its pull tab
    at the right end."""
    out = [path(poly_d(strip_pts(bezier_pts((x0 - 3, y + 1), (64, y + 4), (x1 + 2, y + 1), n=12), 16)), '#7a4a26', .35),
           path(poly_d(strip_pts(bezier_pts((x0 - 3, y - 1), (64, y + 2), (x1 + 2, y - 1), n=12), 15)),
                art.lin([(0, '#6a6f78'), (.5, '#3c414a'), (1, '#2a2e35')]))]
    tooth = art.lin([(0, METAL[0]), (.5, METAL[1]), (1, METAL[2])])
    n = 11
    for i in range(n):
        x = x0 + (x1 - x0) * i / (n - 1)
        yy = y + 3 * 4 * ((x - x0 + 3) / (x1 - x0 + 5)) * (1 - (x - x0 + 3) / (x1 - x0 + 5)) * .5
        up = i % 2 == 0
        out.append(rect(x - 2.8, yy - (6 if up else -.4), 5.6, 5.6, 1.4, tooth))
    sx = x1 + 1
    out += mark('slider', [rect(sx - 6.5, y - 8.5, 14, 15, 4.5, art.lin([(0, METAL[0]), (.45, METAL[1]), (1, METAL[3])], 0, 0, 1, 1)),
            path(smooth_d([(sx - 2, y + 4), (sx + 5, y + 4), (sx + 6.5, y + 23), (sx + 1.5, y + 26), (sx - 3.5, y + 23)], k=.5),
                 art.lin([(0, METAL[0]), (.5, METAL[1]), (1, METAL[2])], 0, 0, 1, 0)),
            ellipse(sx + 1.5, y + 18, 2, 3.4, '#4a525c'), ellipse(sx - 2.5, y - 4.5, 2.6, 1.5, WHITE, .8)], x=sx, y=y)
    return out


def zipper_mouth(art):
    """🤐 zipper-mouth face: the lips zipped shut, the eyes wide above them."""
    return [face(art), eyes(art, 48, 19, 9.4, 12.6), brows(art, 31, 20, 18, 1, -1.5, 4.4), zipper(art)]


def raised_brow(art):
    """🤨 face with raised eyebrow: skeptical: one brow arched high over a wide eye, the other low and straight over
    a narrowed one, the mouth a flat line pulled to one side."""
    out = [face(art), lidded(art, 45, 54, 8.6, 11, (1, 0), .35), eye_real(art, 83, 51, 10, 13.6, look=(-1, 0)),
           brow(art, 33, 41, 56, 41, 5.6, 0), brow(art, 70, 30, 97, 25, 6.4, -8)]
    out += ink(art, [(46, 89), (62, 88), (82, 85)], 6.8)
    return out


def neutral(art):
    """😐 neutral face: open eyes, straight brows, a straight closed mouth."""
    return [face(art), eyes(art, 50, 19, 9.2, 12.4), brows(art, 34, 20, 18, 0, -.5, 4.6),
            ink(art, [(40, 87), (64, 87), (88, 87)], 8, .7)]


def expressionless(art):
    """😑 expressionless face: the eyes shut as flat lines, a flat mouth: nothing at all."""
    return [face(art), brows(art, 36, 20, 18, 0, -.5, 4.4),
            mark('eyec', ink(art, [(31, 54), (44, 54), (57, 54)], 8.4, .7)), mark('eyec', ink(art, [(71, 54), (84, 54), (97, 54)], 8.4, .7)),
            mark('mouth', ink(art, [(40, 87), (64, 87), (88, 87)], 8, .7))]


def no_mouth(art):
    """😶 face without mouth: speechless: open eyes, no mouth at all."""
    return [face(art), eyes(art, 56, 20, 10.4, 14), brows(art, 36, 20, 18, 0, -1.5, 4.6)]


def dotted(art):
    """🫥 dotted line face: fading out of sight: the face half transparent, its outline breaking into bold dashes, the
    eyes still there, the mouth gone."""
    m = soft(FACE, .4)
    out = [circle(64, 64, 55, art.rad([(0, m['hi'], .75), (.6, m['light'], .62), (1, m['base'], .55)], .42, .38, .68))]
    n = 16
    for i in range(n):
        a0 = i * 360 / n + 4
        pts = [polar(64, 64, 56.5, a0 + 13 * j / 3) for j in range(4)]
        out += ink(art, pts, 6.4, .7, 0, ('#ffbf2a', '#e8860e'), k=4)
    out.append(glass(art, circle_pts(64, 64, 55), '#ffe46a', element=lambda f: circle(64, 64, 55, f), hl=.5, dots=0, edge=0))
    for x in (45, 83):
        out += mark('eye', [ellipse(x, 56, 8, 10.6, '#fffaf0', .9), ellipse(x, 58, 5.4, 6, art.rad([(0, '#8a5a33'), (1, '#3a2210')]), .85),
                            circle(x - 1.8, 55.5, 1.8, WHITE, .9)], cx=x, cy=56)
    for i in range(5):                                         # the mouth, fading too: a line of dashes
        x = 46 + i * 9
        out += ink(art, [(x - 2.6, 88), (x + 2.6, 88)], 5, .8, 0, ('#d8901e', '#b0700e'), k=2)
    return out


def in_clouds(art):
    """😶‍🌫️ face in clouds: a mouthless face half lost in fog: a soft cloud covering the lower face and wisps at the
    top."""
    out = [face(art), eyes(art, 50, 19, 8.6, 11.4), brows(art, 34, 20, 18, 0, -1.5, 4.4)]
    out += puff(art, 64, 97, 51, 25, 7, .17, .3, flat_bottom=.35)
    out += puff(art, 30, 26, 19, 9.5, 4, .2, .5)
    out += puff(art, 96, 20, 13, 7, 3, .2, .2)
    return out


def smirk(art):
    """😏 smirking face: sly: eyes glancing aside under lowered lids, one brow up, a one-sided grin."""
    out = [face(art), eyes(art, 52, 19, 8.8, 11.4, look=(3.4, .6), lid=.42),
           brow(art, 35, 40, 55, 40, 4.6, 0), brow(art, 73, 35, 94, 30, 4.6, -3)]
    out += ink(art, [(44, 89), (64, 89), (82, 84), (94, 71)], 7.2)
    return out


def unamused(art):
    """😒 unamused face: fed up: eyes looking aside, lids half down, brows low, the corners of the mouth down."""
    out = [face(art), eyes(art, 53, 19, 9.4, 11.4, look=(3.6, 2), lid=.5), brows(art, 38, 20, 18, -1, 1, 4.8)]
    out += ink(art, [(44, 95), (64, 87), (84, 95)], 7.2)
    return out


def rolling_eyes(art):
    """🙄 face with rolling eyes: the eyes turned up so the irises sit under the lids, brows lifted, a flat mouth."""
    out = [face(art), eyes(art, 50, 20, 11, 14.5, look=(1.5, -8)), brows(art, 27, 20, 18, 1.5, -3, 4.6)]
    out += ink(art, [(46, 91), (64, 89), (82, 91)], 6.8)
    return out


def grimacing(art):
    """😬 grimacing face: awkward: a wide mouth with both rows of teeth clenched, wide eyes, brows up in the middle."""
    pts = rounded_pts([(22, 72), (106, 72), (104, 103), (24, 103)], 11, 5)
    out = [face(art), eyes(art, 47, 19, 9.4, 12.6, look=(0, 1)), brows(art, 30, 20, 18, 4, -1, 4.6)]
    out += mouth_hole(art, pts)
    gaps = (36, 50, 64, 78, 92)
    out += teeth_band(art, pts, 67, 86.4, True, gaps, .4)
    out += teeth_band(art, pts, 89, 108, False, gaps, .4)
    out.append(path(poly_d(clip(pts, [(0, 67), (128, 67), (128, 76), (0, 76)])), art.lin([(0, '#5a3020', .25), (1, '#5a3020', 0)])))
    return out


def exhaling(art):
    """😮‍💨 face exhaling: a long sigh: eyes closed, the lips rounded, a puff of breath blown out to the side."""
    out = [face(art), calm_pair(art, 54, 20, 10, 5.2), brows(art, 37, 20, 18, 2, -1, 4.4)]
    out += o_mouth(art, 56, 88, 7, 8, tongue=False)
    out += puff(art, 86, 96, 22, 13, 5, .2, .4, op=1)
    out += puff(art, 112, 88, 9, 7, 3, .2, .1, op=.95)
    return out


NOSE = dict(hi='#ffdcaa', light='#ffb866', base='#ef9638', shade='#cf7220', deep='#984a0e', bounce='#c46a24')


def lying(art):
    """🤥 lying face (Pinocchio): the nose grown long and straight out to the side, a deeper warm tone than the face
    so it stands out, casting its shadow on the cheek; eyes glancing away, an uneasy smile.
    The nose grows out of a soft bulb in the middle of the face (it melts into the skin there), tapers along the
    shaft and ends in a round knob, lit from above like a rod: no hard root, no specular dot."""
    tip_x, tip_y, tip_r = 115, 64.6, 6.2
    arc = [(tip_x + tip_r * math.cos(math.radians(a)), tip_y + tip_r * math.sin(math.radians(a))) for a in range(-100, 101, 25)]
    nose = ([(55, 64), (63, 58.4), (77, 58.4), (91, 59), (104, 59.9)] + arc +
            [(104, 69.5), (91, 71), (77, 73), (63, 76.6), (55, 72)])
    shaft = art.lin([(0, NOSE['hi']), (.22, NOSE['light']), (.55, NOSE['base']), (.85, NOSE['shade']), (1, NOSE['deep'])],
                    0, 0, 0, 1)
    out = [face(art), eyes(art, 46, 19, 8.6, 11.4, look=(-3, 0), lid=.15), brows(art, 30, 20, 18, 2, -1.5, 4.4)]
    out += ink(art, [(42, 92), (56, 96), (72, 95), (84, 90)], 5.6)
    out += mark('nose', [
        ellipse(91, 80, 27, 5.2, art.fade('#a8520a', .32)),                       # its shadow on the cheek
        ellipse(64, 68, 11, 12.5, art.fade('#d07a1e', .3)),                        # the bulb where it grows out of the face
        path(smooth_d(nose, k=.8), shaft),
        path(smooth_d(nose, k=.8), art.lin([(0, FACE['base'], 1), (.1, FACE['base'], .8), (.3, FACE['base'], 0)], 0, 0, 1, 0)),   # melts into the skin
        ellipse(tip_x - .5, tip_y + .5, tip_r, tip_r, art.rad([(0, NOSE['light'], .0), (.7, NOSE['shade'], 0), (1, NOSE['deep'], .35)],
                                                         .38, .35, .62)),         # the round knob of the tip
        path(smooth_d([(72, 60.6), (94, 60.8), (109, 61.4), (94, 64.4), (72, 64.6)], k=.8), art.lin([(0, WHITE, 0), (.3, WHITE, .28), (.85, WHITE, .2), (1, WHITE, 0)], 0, 0, 1, 0)),
    ], x=62, y=67)
    return out


SMALL = 'translate(64 64) scale(.88) translate(-64 -64)'


def shaking(art):
    """🫨 shaking face: rattled: the head (a little smaller, to leave room) vibrating between shake lines on both
    sides, eyes wide, teeth clenched."""
    pts = rounded_pts([(34, 78), (94, 78), (92, 100), (36, 100)], 9, 5)
    feats = [eyes(art, 47, 21, 12, 16, look=(0, 0)), brows(art, 24, 21, 18, 3, -2, 5)]
    feats += mouth_hole(art, pts)
    feats += teeth_band(art, pts, 70, 88, True, (49, 64, 79), .35) + teeth_band(art, pts, 90, 108, False, (49, 64, 79), .35)
    out = [face(art, FACE, r=51), group(feats, SMALL)]
    for a in (180, 0):
        out += motion_arcs(art, 64, 64, 53, a - 34, a + 34, 2, 5.4, 5.2, op=.9)
    return out


def head_shake(art, vertical=False):
    feats = [eyes(art, 50, 19, 8.8, 11.8), brows(art, 34, 20, 18, 0, -1.5, 4.4), ink(art, [(48, 86), (64, 87), (80, 86)], 6)]
    shift = 'translate(0 7)' if vertical else 'translate(-9 0)'
    out = [face(art, FACE, r=51), group([group(feats, shift)], SMALL)]
    for a in ((-90, 90) if vertical else (180, 0)):
        out += motion_arcs(art, 64, 64, 53, a - 32, a + 32, 2, 5.4, 5.2, op=.9)
    return out


def shake_h(art):
    """🙂‍↔️ head shaking horizontally: 'no': the head turned to one side mid-shake (the features shifted toward the
    edge), motion lines left and right."""
    return head_shake(art)


def shake_v(art):
    """🙂‍↕️ head shaking vertically: 'yes': a nod (the features dipped), motion lines above and below."""
    return head_shake(art, True)


# ---------------------------------------------------------------- face-sleepy

def relieved(art):
    """😌 relieved face: the tension gone: eyes closed calmly, brows lifted in the middle, a soft smile."""
    return [face(art), calm_pair(art, 56, 20, 11, 6.4), brows(art, 37, 20, 18, 4, -.5, 4.6),
            smile_line(art, 64, 68, 24, 6.6, 38, 142)]


def pensive(art):
    """😔 pensive face: lost in sad thoughts: eyes closed and lowered, brows slanted, the mouth a small sad line."""
    return [face(art), calm_pair(art, 61, 20, 11, 6.4, 10), brows(art, 41, 20, 19, 6.5, 1, 4.8),
            ink(art, [(48, 95), (64, 90), (80, 95)], 6.8)]


def sleepy(art):
    """😪 sleepy face: nodding off: eyes closed, the mouth slightly open, a bubble swelling from the nose."""
    out = [face(art), calm_pair(art, 56, 20, 10, 5.2), brows(art, 40, 20, 18, 2, -1, 4.2)]
    out += o_mouth(art, 62, 92, 7, 6, tongue=False)
    m = soft(dict(hi='#ffffff', light='#e4f6ff', base='#9ad8fb', shade='#58b4ee', deep='#2f8ad6', bounce='#4aa2e2'), .2)
    out += mark('bubble', [ellipse(84, 76, 18, 17, art.rad([(0, WHITE, .45), (.55, m['light'], .6), (.85, m['base'], .85), (1, m['shade'], 1)], .4, .35, .6)),
                           ellipse(77.5, 69, 5.4, 3.6, WHITE, .9, -30), ellipse(90, 85, 5.5, 2.6, art.fade(WHITE, .6), 30)], x=72, y=66)
    return out


def drooling(art):
    """🤤 drooling face: daydreaming of something delicious: eyes half closed and dreamy, a dopey open smile,
    drool running from the corner of the mouth."""
    out = [face(art), eyes(art, 53, 19, 8.6, 11, look=(1.5, -2), lid=.42), brows(art, 36, 20, 18, 0, -2.5, 4.2)]
    pts = smile_pts(38, 92, 76, 79, 96)
    out += mouth_hole(art, pts) + tongue_in(art, pts, 66, 96, 15, 8)
    d = [(82, 85), (90, 83), (91, 96), (95, 108), (90.5, 118), (83, 117.5), (80.5, 108), (84, 96)]
    out += mark('drool', [path(smooth_d(d, k=.8), art.lin([(0, '#bfe9ff', .9), (.5, '#5cbcf5'), (1, '#1f7fd6')], 0, 0, 1, 0)),
                          ellipse(85, 108, 2, 4.5, WHITE, .85, 10)], x=86, y=84)
    return out


def bags(art):
    """🫩 face with bags under eyes: exhausted: heavy half-closed lids, dark puffy bags under the eyes, a flat
    mouth."""
    out = [face(art)]
    for x in (45, 83):
        out += [ellipse(x + .5, 65, 14, 8, art.fade('#7a3a8a', .85)),
                path(band_d(x, 58, 10.5, 3.4, 30, 150), art.fade('#5e2470', .85))]
    out += [eyes(art, 52, 19, 8.6, 10, look=(0, 2), lid=.55), brows(art, 37, 20, 18, 1, 0, 4.2),
            mark('mouth', ink(art, [(48, 90), (64, 89), (80, 90)], 5.6))]
    return out


DRAW = {
    '1f910': zipper_mouth, '1f928': raised_brow, '1f610': neutral, '1f611': expressionless, '1f636': no_mouth,
    '1fae5': dotted, '1f636-200d-1f32b': in_clouds, '1f60f': smirk, '1f612': unamused, '1f644': rolling_eyes,
    '1f62c': grimacing, '1f62e-200d-1f4a8': exhaling, '1f925': lying, '1fae8': shaking,
    '1f642-200d-2194': shake_h, '1f642-200d-2195': shake_v,
    '1f60c': relieved, '1f614': pensive, '1f62a': sleepy, '1f924': drooling, '1fae9': bags,
}
