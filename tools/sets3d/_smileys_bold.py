"""SavEmojis Color 3D — smileys: the approved sample faces whose essential element the owner asked to make more
evident (😂 tears, 😍 heart eyes, 🥳 hat and horn, 😎 glasses, 😭 streams of tears, 😴 Zzz).

Each one is the sample drawing of _faces3d with the same parts and the same style, only its key element bigger and
bolder. _faces3d itself is untouched (😀 and 🤔 stay exactly as approved)."""

from sets3d._smileys_kit import *  # noqa: F401,F403
from sets3d._faces3d import party_hat, zee


def tears_of_joy(art):
    """😂 face with tears of joy: the sample face, the tears flying out of the eyes much bigger."""
    out = [face_sphere(art),
           closed_eye(art, 44, 54, 11, 7, up=True), closed_eye(art, 84, 54, 11, 7, up=True),
           brow(art, 30, 34, 52, 30, 4.6, -2), brow(art, 76, 30, 98, 34, 4.6, -2),
           mouth_open(art, 70, 108, 36, curve=2, tongue_w=.5),
           cheeks(art, 74, 40, 9, 6, .4)]
    out += tear3d(art, 21, 72, 20, 40) + tear3d(art, 107, 72, 20, -40)
    return out


def heart_eyes(art):
    """😍 smiling face with heart-eyes: the sample face, the hearts much bigger."""
    return [face_sphere(art),
            heart3d(art, 41, 49, 21, rot=-10), heart3d(art, 87, 49, 21, rot=10),
            mouth_open(art, 78, 104, 27, curve=2.5, tongue_w=.5),
            cheeks(art, 82, 41, 9, 5.5, .45)]


def party(art):
    """🥳 partying face: the sample face, a bigger party hat and a bigger, bolder party horn."""
    hat = group(party_hat(art), 'translate(35 45) rotate(-34) scale(.95)')
    horn = ramp('#ff5e8e')
    p0, p1 = (64, 88), (104, 99)
    L = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
    ux, uy = (p1[0] - p0[0]) / L, (p1[1] - p0[1]) / L
    tube = [path(capsule_d(p0, p1, 6, 8.4), side_gradient(art, horn, p0, p1, 8.4))]
    for u in (.35, .7):
        x, y = p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u
        q0, q1 = (x - ux * 3.2, y - uy * 3.2), (x + ux * 3.2, y + uy * 3.2)
        w = 6.2 + 2 * u
        tube.append(path(poly_d([(q0[0] - uy * w, q0[1] + ux * w), (q1[0] - uy * w, q1[1] + ux * w),
                                 (q1[0] + uy * w, q1[1] - ux * w), (q0[0] + uy * w, q0[1] - ux * w)]),
                         side_gradient(art, ramp('#ffd23a'), q0, q1, w)))
    curl = [path(band_d(107, 109, 10, 12, 250, 560), art.lin([(0, '#ff8db0'), (1, '#c8346a')])),
            circle(107, 109, 4.6, art.ball(ramp('#ffd23a')))]
    mouthpiece = [ellipse(63, 88, 9.5, 8.5, art.rad([(0, '#e9861a'), (.7, '#d06a12'), (1, '#b85c10')])),
                  ellipse(62.5, 87.5, 6, 5.2, art.lin([(0, '#7a2414'), (1, '#3d0c06')]))]
    confetti = [rect(12, 92, 7, 15, 2, art.face_lit(ramp('#3aa7f0')), rot=(-30, 15, 99)),
                rect(110, 36, 7, 15, 2, art.face_lit(ramp('#4cc35a')), rot=(25, 113, 43)),
                circle(14, 76, 4.6, art.ball(ramp('#ffd23a'))), circle(119, 62, 4.2, art.ball(ramp('#ff5e8e'))),
                circle(100, 12, 4, art.ball(ramp('#3aa7f0'))), rect(22, 110, 6, 13, 2, art.face_lit(ramp('#ff5e8e')), rot=(40, 25, 116)),
                rect(84, 9, 6, 12, 2, art.face_lit(ramp('#ffd23a')), rot=(-50, 87, 15))]
    return [face_sphere(art),
            closed_eye(art, 46, 58, 10, 6.4, up=True), closed_eye(art, 84, 56, 10, 6.4, up=True),
            cheeks(art, 76, 36, 10, 6, .55), mark('mouth', mouthpiece), mark('horn', tube, x=p0[0], y=p0[1]),
            mark('curl', curl, cx=107, cy=109), mark('hat', [hat]), [mark('confetti', [c]) for c in confetti]]


def sunglasses(art):
    """😎 smiling face with sunglasses: the sample face, the dark glasses bigger and bolder, a firmer smile."""
    out = [face_sphere(art), smile_line(art, 64, 72, 25, 6.8, 32, 148)]
    frame = art.lin([(0, '#4a4f5c'), (.5, '#1f222a'), (1, '#0c0d11')])
    out.append(path(poly_d(strip_pts(bezier_pts((9, 44), (64, 35), (119, 44), n=20), 7.4)), frame))
    for x0, s in ((14, 1), (114, -1)):
        x1 = x0 + 45 * s
        lens = [(x0, 40), (x1, 40), (x1 + 1 * s, 52), (x0 + 34 * s, 72), (x0 + 13 * s, 72), (x0 - 1 * s, 57)]
        lens = smooth_pts(lens, 8)
        out.append(path(poly_d([(x, y + 1.6) for x, y in lens]), '#0c0d11'))
        out.append(path(poly_d(lens), art.lin([(0, '#3c4a63'), (.45, '#151a26'), (1, '#05070b')])))
        cx = (x0 + x1) / 2
        band1 = clip([(cx - 15, 36), (cx - 6, 36), (cx - 20, 76), (cx - 29, 76)], lens)
        band2 = clip([(cx - 2, 36), (cx + 1.5, 36), (cx - 12, 76), (cx - 15.5, 76)], lens)
        out.append(path(poly_d(band1), WHITE, .22))
        out.append(path(poly_d(band2), WHITE, .14))
        out.append(glass(art, lens, '#5a7aa8', hl=0, rim=.6, edge=.45, dots=0))
        out.append(spec(art, x0 + 10 * s, 46, 6.6, 2.8, -15 * s, .6))
    out.append(path(poly_d(strip_pts(bezier_pts((55, 43), (64, 38.5), (73, 43), n=10), 5.4)), frame))
    return out[:2] + [mark('glasses', out[2:])]


def loudly_crying(art):
    """😭 loudly crying face: the sample face, the two streams of tears much wider and bolder."""
    out = [face_sphere(art)]
    disc = ellipse_pts(64, 64, 57.6, 57.6, 64)
    for x, s in ((42, -1), (86, 1)):
        river = smooth_pts([(x - 10, 59), (x + 10, 59), (x + 12 + 3 * s, 80), (x + 14 + 6 * s, 100), (x + 15 + 8 * s, 122),
                            (x - 15 + 8 * s, 122), (x - 13 + 6 * s, 100), (x - 11 + 3 * s, 80)], 6)
        hl = clip(smooth_pts([(x - 6, 64), (x - 2, 64), (x - 2 + 3 * s, 90), (x - 1 + 6 * s, 118), (x - 5 + 6 * s, 118),
                              (x - 7 + 3 * s, 90)], 6), ellipse_pts(64, 64, 57, 57, 64))
        out.append(mark('stream', [
            path(poly_d(clip(river, disc)), art.lin([(0, '#bfe9ff'), (.3, '#4cb4f5'), (.7, '#1f86e0'), (1, '#1462b8')], 0, 0, 1, 0)),
            path(poly_d(hl), art.lin([(0, WHITE, .75), (1, WHITE, .25)]))]))
    out += [closed_eye(art, 42, 58, 11, 7, up=True, rot=-14), closed_eye(art, 86, 58, 11, 7, up=True, rot=14),
            brow(art, 30, 38, 52, 32, 4.8, 2), brow(art, 76, 32, 98, 38, 4.8, 2)]
    wail = smooth_pts([(44, 80), (64, 74), (84, 80), (92, 104), (64, 111), (36, 104)], 10)
    out.append(mouth_open(art, 75, 111, 28, tongue_w=.55, teeth_h=5, outline=wail, curve=3))
    return out


def sleeping(art):
    """😴 sleeping face: the sample face, the Zzz much bigger and bolder."""
    return [face_sphere(art),
            closed_eye(art, 42, 62, 11, 6.2, up=False), closed_eye(art, 82, 62, 11, 6.2, up=False),
            brow(art, 30, 46, 50, 46, 4.4, -1.5), brow(art, 74, 46, 94, 46, 4.4, -1.5),
            ellipse(63, 93, 10.5, 12, art.lin([(0, FACE['shade']), (1, FACE['bounce'])])),
            ellipse(62.5, 92, 8.5, 10, art.lin([(0, MOUTH_IN[0]), (1, MOUTH_IN[1])])),
            ellipse(62.5, 97, 5.6, 4, art.rad([(0, TONGUE[0]), (1, TONGUE[2])])),
            zee(art, 76, 2, 22, '#3a5ce8'), zee(art, 100, 26, 16, '#4a6cf0'), zee(art, 114, 46, 11, '#5b7cf0')]


DRAW = {
    '1f602': tears_of_joy, '1f60d': heart_eyes, '1f973': party, '1f60e': sunglasses, '1f62d': loudly_crying,
    '1f634': sleeping,
}
