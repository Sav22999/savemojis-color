"""SavEmojis Color 3D — smileys: face-neutral-skeptical (🤐 🤨 😐 😑 😶 🫥 😶‍🌫️ 😏 😒 🙄 😬 😮‍💨 🤥 🫨 🙂‍↔️ 🙂‍↕️) and
face-sleepy (😌 😔 😪 🤤 🫩). 😴 is the approved sample drawing."""

from sets3d_b._smileys_kit import *  # noqa: F401,F403

METAL = ('#f4f6f8', '#c3cad3', '#8a949f', '#5f6873')


def zipper(art, x0=34, x1=88, y=86):
    """A metal zip closing the mouth: two interlocking rows of teeth on a fabric tape, the slider and its pull tab
    at the right end."""
    out = [path(poly_d(strip_pts(bezier_pts((x0 - 3, y), (64, y + 3), (x1 + 2, y), n=12), 12)), '#7a4a26', .35),
           path(poly_d(strip_pts(bezier_pts((x0 - 3, y - 1), (64, y + 2), (x1 + 2, y - 1), n=12), 11)),
                art.lin([(0, '#6a6f78'), (.5, '#3c414a'), (1, '#2a2e35')]))]
    tooth = art.lin([(0, METAL[0]), (.5, METAL[1]), (1, METAL[2])])
    n = 11
    for i in range(n):
        x = x0 + (x1 - x0) * i / (n - 1)
        yy = y + 3 * 4 * ((x - x0 + 3) / (x1 - x0 + 5)) * (1 - (x - x0 + 3) / (x1 - x0 + 5)) * .5
        up = i % 2 == 0
        out.append(rect(x - 2.2, yy - (4.6 if up else -.4), 4.4, 4.2, 1.2, tooth))
    sx = x1 + 1
    out += [rect(sx - 5, y - 6.5, 11, 12, 3.5, art.lin([(0, METAL[0]), (.45, METAL[1]), (1, METAL[3])], 0, 0, 1, 1)),
            path(smooth_d([(sx - 1, y + 3), (sx + 4, y + 3), (sx + 5, y + 17), (sx + 1.5, y + 19), (sx - 2, y + 17)], k=.5),
                 art.lin([(0, METAL[0]), (.5, METAL[1]), (1, METAL[2])], 0, 0, 1, 0)),
            ellipse(sx + 1.6, y + 13.5, 1.5, 2.6, '#4a525c'), ellipse(sx - 2, y - 3, 2, 1.2, WHITE, .8)]
    return out


def zipper_mouth(art):
    """🤐 zipper-mouth face: the lips zipped shut, the eyes wide above them."""
    return [face(art), eyes(art, 50, 19, 8.8, 11.8), brows(art, 33, 20, 18, 1, -1.5, 4.4), zipper(art)]


def raised_brow(art):
    """🤨 face with raised eyebrow: skeptical: one brow arched high over a wide eye, the other low and straight over
    a narrowed one, the mouth a flat line pulled to one side."""
    out = [face(art), lidded(art, 45, 53, 8.4, 11, (1, 0), .3), eye_real(art, 83, 50, 9, 12.4, look=(-1, 0)),
           brow(art, 34, 40, 55, 40, 4.6, 0), brow(art, 72, 31, 95, 28, 5, -5.5)]
    out += ink(art, [(46, 88), (62, 87), (80, 85)], 6)
    return out


def neutral(art):
    """😐 neutral face: open eyes, straight brows, a straight closed mouth."""
    return [face(art), eyes(art, 50, 19, 8.8, 11.8), brows(art, 34, 20, 18, 0, -.5, 4.4),
            ink(art, [(44, 86), (64, 86), (84, 86)], 6, .6)]


def expressionless(art):
    """😑 expressionless face: the eyes shut as flat lines, a flat mouth: nothing at all."""
    return [face(art), brows(art, 36, 20, 18, 0, -.5, 4.4),
            ink(art, [(35, 53), (45, 53), (55, 53)], 6.4, .6), ink(art, [(73, 53), (83, 53), (93, 53)], 6.4, .6),
            ink(art, [(44, 86), (64, 86), (84, 86)], 6, .6)]


def no_mouth(art):
    """😶 face without mouth: speechless: open eyes, no mouth at all."""
    return [face(art), eyes(art, 54, 19, 8.8, 11.8), brows(art, 37, 20, 18, 0, -1.5, 4.4)]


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
        out += [ellipse(x, 56, 8, 10.6, '#fffaf0', .9), ellipse(x, 58, 5.4, 6, art.rad([(0, '#8a5a33'), (1, '#3a2210')]), .85),
                circle(x - 1.8, 55.5, 1.8, WHITE, .9)]
    return out


def in_clouds(art):
    """😶‍🌫️ face in clouds: a mouthless face half lost in fog: a soft cloud covering the lower face and wisps at the
    top."""
    out = [face(art), eyes(art, 50, 19, 8.6, 11.4), brows(art, 34, 20, 18, 0, -1.5, 4.4)]
    out += puff(art, 64, 98, 60, 25, 7, .17, .3, flat_bottom=.35)
    out += puff(art, 26, 22, 22, 11, 4, .2, .5)
    out += puff(art, 104, 16, 18, 9, 3, .2, .2)
    return out


def smirk(art):
    """😏 smirking face: sly: eyes glancing aside under lowered lids, one brow up, a one-sided grin."""
    out = [face(art), eyes(art, 52, 19, 8.8, 11.4, look=(3.4, .6), lid=.42),
           brow(art, 35, 40, 55, 40, 4.6, 0), brow(art, 73, 35, 94, 30, 4.6, -3)]
    out += ink(art, [(46, 88), (64, 88), (80, 84), (90, 74)], 6)
    return out


def unamused(art):
    """😒 unamused face: fed up: eyes looking aside, lids half down, brows low, the corners of the mouth down."""
    out = [face(art), eyes(art, 53, 19, 8.8, 11, look=(3.2, 2), lid=.48), brows(art, 39, 20, 18, -1, 1, 4.4)]
    out += ink(art, [(48, 92), (64, 87), (80, 92)], 6)
    return out


def rolling_eyes(art):
    """🙄 face with rolling eyes: the eyes turned up so the irises sit under the lids, brows lifted, a flat mouth."""
    out = [face(art), eyes(art, 52, 19, 9, 12, look=(1.5, -6)), brows(art, 32, 20, 18, 1.5, -2.5, 4.4)]
    out += ink(art, [(48, 89), (64, 87), (80, 89)], 6)
    return out


def grimacing(art):
    """😬 grimacing face: awkward: a wide mouth with both rows of teeth clenched, wide eyes, brows up in the middle."""
    pts = rounded_pts([(28, 75), (100, 75), (98, 100), (30, 100)], 10, 5)
    out = [face(art), eyes(art, 49, 19, 8.8, 11.8, look=(0, 1)), brows(art, 33, 20, 18, 4, -1, 4.4)]
    out += mouth_hole(art, pts)
    gaps = (40, 52, 64, 76, 88)
    out += teeth_band(art, pts, 70, 86.6, True, gaps, .35)
    out += teeth_band(art, pts, 88.6, 105, False, gaps, .35)
    out.append(path(poly_d(clip(pts, [(0, 70), (128, 70), (128, 79), (0, 79)])), art.lin([(0, '#5a3020', .25), (1, '#5a3020', 0)])))
    return out


def exhaling(art):
    """😮‍💨 face exhaling: a long sigh: eyes closed, the lips rounded, a puff of breath blown out to the side."""
    out = [face(art), calm_pair(art, 54, 20, 10, 5.2), brows(art, 37, 20, 18, 2, -1, 4.4)]
    out += o_mouth(art, 58, 88, 6, 7, tongue=False)
    out += puff(art, 94, 98, 22, 11, 5, .2, .4, op=.95)
    out += puff(art, 118, 92, 9, 6, 3, .2, .1, op=.9)
    return out


NOSE = dict(hi='#ffdcaa', light='#ffb866', base='#ef9638', shade='#cf7220', deep='#984a0e', bounce='#c46a24')


def lying(art):
    """🤥 lying face (Pinocchio): the nose grown long and straight out to the side, a deeper warm tone than the face
    so it stands out, casting its shadow on the cheek; eyes glancing away, an uneasy smile."""
    nose = [(56, 57.5), (80, 56.5), (104, 55.5), (117, 55), (124.5, 58.5), (124.5, 66), (117, 69.5), (103, 70),
            (80, 71.5), (57, 75)]
    out = [face(art), eyes(art, 46, 19, 8.6, 11.4, look=(-3, 0), lid=.15), brows(art, 30, 20, 18, 2, -1.5, 4.4)]
    out += ink(art, [(42, 92), (56, 96), (72, 95), (84, 90)], 5.6)
    out += [ellipse(84, 79, 32, 6.5, art.fade('#a8520a', .5)), ellipse(98, 77, 14, 4, art.fade('#a8520a', .4)),
            ellipse(58, 66, 9, 11, art.fade('#a8520a', .45)),
            path(smooth_d(nose, k=.8), art.lin([(0, NOSE['hi']), (.25, NOSE['light']), (.6, NOSE['base']), (.9, NOSE['shade']), (1, NOSE['deep'])],
                                              0, 0, 0, 1)),
            path(smooth_d(nose, k=.8), art.lin([(0, FACE['base'], .9), (.18, FACE['base'], 0)], 0, 0, 1, 0)),
            ellipse(119, 59.5, 4, 2, art.fade(WHITE, .75)), ellipse(94, 59.5, 22, 1.8, art.fade(WHITE, .55))]
    return out


SMALL = 'translate(64 64) scale(.88) translate(-64 -64)'


def shaking(art):
    """🫨 shaking face: rattled: the head (a little smaller, to leave room) vibrating between shake lines on both
    sides, eyes wide, teeth clenched."""
    pts = rounded_pts([(40, 79), (88, 79), (86, 97), (42, 97)], 8, 5)
    feats = [eyes(art, 50, 19, 9.8, 13, look=(0, 0)), brows(art, 31, 20, 18, 3, -2, 4.6)]
    feats += mouth_hole(art, pts)
    feats += teeth_band(art, pts, 70, 87, True, (52, 64, 76), .3) + teeth_band(art, pts, 89, 105, False, (52, 64, 76), .3)
    out = [face(art, FACE, r=51), group(feats, SMALL)]
    for a in (180, 0):
        out += motion_arcs(art, 64, 64, 56, a - 32, a + 32, 2, 5.5, 4.4)
    return out


def head_shake(art, vertical=False):
    feats = [eyes(art, 50, 19, 8.8, 11.8), brows(art, 34, 20, 18, 0, -1.5, 4.4), ink(art, [(48, 86), (64, 87), (80, 86)], 6)]
    shift = 'translate(0 7)' if vertical else 'translate(-9 0)'
    out = [face(art, FACE, r=51), group([group(feats, shift)], SMALL)]
    for a in ((-90, 90) if vertical else (180, 0)):
        out += motion_arcs(art, 64, 64, 56, a - 30, a + 30, 2, 5.5, 4.4)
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
    return [face(art), calm_pair(art, 56, 20, 10, 5.2), brows(art, 38, 20, 18, 3.5, -.5, 4.2),
            smile_line(art, 64, 70, 20, 5.4, 40, 140)]


def pensive(art):
    """😔 pensive face: lost in sad thoughts: eyes closed and lowered, brows slanted, the mouth a small sad line."""
    return [face(art), calm_pair(art, 60, 20, 9.5, 5.2, 8), brows(art, 41, 20, 18, 5, 1, 4.2),
            ink(art, [(52, 92), (64, 89), (76, 92)], 5.6)]


def sleepy(art):
    """😪 sleepy face: nodding off: eyes closed, the mouth slightly open, a bubble swelling from the nose."""
    out = [face(art), calm_pair(art, 56, 20, 10, 5.2), brows(art, 40, 20, 18, 2, -1, 4.2)]
    out += o_mouth(art, 62, 92, 7, 6, tongue=False)
    m = soft(dict(hi='#ffffff', light='#e4f6ff', base='#9ad8fb', shade='#58b4ee', deep='#2f8ad6', bounce='#4aa2e2'), .2)
    out += [ellipse(78, 76, 12.5, 12, art.rad([(0, WHITE, .4), (.55, m['light'], .55), (.85, m['base'], .75), (1, m['shade'], .9)], .4, .35, .6)),
            ellipse(73.5, 71, 3.8, 2.6, WHITE, .85, -30), ellipse(82, 82, 4, 2, art.fade(WHITE, .6), 30)]
    return out


def drooling(art):
    """🤤 drooling face: daydreaming of something delicious: eyes half closed and dreamy, a dopey open smile,
    drool running from the corner of the mouth."""
    out = [face(art), eyes(art, 53, 19, 8.6, 11, look=(1.5, -2), lid=.42), brows(art, 36, 20, 18, 0, -2.5, 4.2)]
    pts = smile_pts(38, 92, 76, 79, 96)
    out += mouth_hole(art, pts) + tongue_in(art, pts, 66, 96, 15, 8)
    d = [(84, 85), (88.5, 84), (89, 96), (91.5, 104), (88.5, 111), (84, 110.5), (82.5, 104), (85, 96)]
    out += [path(smooth_d(d, k=.8), art.lin([(0, '#bfe9ff', .85), (.5, '#6cc4f5'), (1, '#2d8fe0')], 0, 0, 1, 0)),
            ellipse(85.6, 104, 1.4, 3, WHITE, .8, 10)]
    return out


def bags(art):
    """🫩 face with bags under eyes: exhausted: heavy half-closed lids, dark puffy bags under the eyes, a flat
    mouth."""
    out = [face(art)]
    for x in (45, 83):
        out += [ellipse(x + .5, 64, 12, 6.5, art.fade('#8a4a9a', .7)),
                path(band_d(x, 58, 9.5, 2.6, 30, 150), art.fade('#7a3a8a', .7))]
    out += [eyes(art, 52, 19, 8.6, 10, look=(0, 2), lid=.55), brows(art, 37, 20, 18, 1, 0, 4.2),
            ink(art, [(48, 90), (64, 89), (80, 90)], 5.6)]
    return out


DRAW = {
    '1f910': zipper_mouth, '1f928': raised_brow, '1f610': neutral, '1f611': expressionless, '1f636': no_mouth,
    '1fae5': dotted, '1f636-200d-1f32b': in_clouds, '1f60f': smirk, '1f612': unamused, '1f644': rolling_eyes,
    '1f62c': grimacing, '1f62e-200d-1f4a8': exhaling, '1f925': lying, '1fae8': shaking,
    '1f642-200d-2194': shake_h, '1f642-200d-2195': shake_v,
    '1f60c': relieved, '1f614': pensive, '1f62a': sleepy, '1f924': drooling, '1fae9': bags,
}
