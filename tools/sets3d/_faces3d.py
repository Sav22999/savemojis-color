"""SavEmojis Color 3D — the faces of the sample (smileys)."""

import math

from kit3d import *  # noqa: F401,F403
from sets3d._hands3d import thinking_hand


def grinning(art):
    return [face_sphere(art),
            eye_real(art, 45, 49, 9, 12, look=(.5, 0)), eye_real(art, 83, 49, 9, 12, look=(-.5, 0)),
            brow(art, 34, 34, 54, 32, 4.5, -2.5), brow(art, 74, 32, 94, 34, 4.5, -2.5),
            mouth_open(art, 71, 104, 32, curve=2.5)]


def tears_of_joy(art):
    out = [face_sphere(art),
           closed_eye(art, 44, 54, 10, 6, up=True), closed_eye(art, 84, 54, 10, 6, up=True),
           brow(art, 30, 34, 52, 30, 4.5, -2), brow(art, 76, 30, 98, 34, 4.5, -2),
           mouth_open(art, 70, 107, 35, curve=2, tongue_w=.5),
           cheeks(art, 74, 40, 9, 6, .4)]
    # tears flying out from the corners of the eyes
    out += tear3d(art, 17, 70, 14, 40) + tear3d(art, 111, 70, 14, -40)
    out += tear3d(art, 9, 50, 7, 70) + tear3d(art, 119, 50, 7, -70)
    return out


def heart_eyes(art):
    return [face_sphere(art),
            heart3d(art, 43, 50, 16, rot=-10), heart3d(art, 85, 50, 16, rot=10),
            mouth_open(art, 76, 101, 27, curve=2.5, tongue_w=.5),
            cheeks(art, 80, 41, 9, 5.5, .45)]


def party_hat(art):
    """A striped cone with a pom-pom, in local coordinates (brim centre at 0, 0)."""
    H, W, E = 40, 18, 5.5
    def side(t):
        return W * (1 - t), -H * t
    def ring(t0, t1):
        w0, y0 = side(t0)
        w1, y1 = side(t1)
        e0, e1 = E * (1 - t0), E * (1 - t1)
        lo = ellipse_pts(0, y0, w0, e0, 24, a0=180, a1=0)[::-1]      # front half, left → right
        hi = ellipse_pts(0, y1, w1, e1, 24, a0=0, a1=180)             # right → left (front half)
        return lo + hi
    base = ramp('#7b4fe0')
    stripe = ramp('#ffd23a')
    across = dict(x1=0, y1=0, x2=1, y2=0)
    body = ellipse_pts(0, 0, W, E, 32, a0=0, a1=180) + [(0, -H)]
    out = [path(poly_d(body), art.tube(base, **across))]
    for t0, t1 in ((.18, .34), (.52, .66)):
        out.append(path(poly_d(ring(t0, t1)), art.tube(stripe, **across)))
    out.append(ellipse(0, 0, W + 1, E + 1.2, art.tube(ramp('#ff5e8e'), 0, 0, 1, .4)))
    out.append(ellipse(0, -1, W - 1, E - 1.5, art.lin([(0, '#c2366a'), (1, '#ff7aa5')])))
    out.append(circle(0, -H - 1, 7, art.ball(ramp('#ff5e8e'))))
    out.append(glass(art, body, '#c8a8ff', hl=.5, dots=.8, hl_shift=(-2, 0)))
    out.append(glass(art, circle_pts(0, -H - 1, 7), '#ffb0c8', element=lambda f: circle(0, -H - 1, 7, f), hl=.5))
    return out


def party(art):
    hat = group(party_hat(art), 'translate(36 38) rotate(-32) scale(.85)')
    # the party horn: a striped tube from the lips to the right, curling at its end
    horn = ramp('#ff5e8e')
    p0, p1 = (66, 88), (104, 98)
    tube = [path(capsule_d(p0, p1, 4.5, 6), side_gradient(art, horn, p0, p1, 6))]
    for u in (.35, .7):
        x, y = p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u
        ux, uy = (p1[0] - p0[0]) / 37.4, (p1[1] - p0[1]) / 37.4
        q0, q1 = (x - ux * 2.5, y - uy * 2.5), (x + ux * 2.5, y + uy * 2.5)
        w = 4.6 + 1.5 * u
        tube.append(path(poly_d([(q0[0] - uy * w, q0[1] + ux * w), (q1[0] - uy * w, q1[1] + ux * w),
                                 (q1[0] + uy * w, q1[1] - ux * w), (q0[0] + uy * w, q0[1] - ux * w)]),
                         side_gradient(art, ramp('#ffd23a'), q0, q1, w)))
    curl = [path(band_d(108, 106, 7.5, 9, 250, 560), art.lin([(0, '#ff8db0'), (1, '#c8346a')])),
            circle(108, 106, 3.5, art.ball(ramp('#ffd23a')))]
    mouthpiece = [ellipse(65, 88, 8, 7, art.rad([(0, '#e9861a'), (.7, '#d06a12'), (1, '#b85c10')])),
                  ellipse(64.5, 87.5, 5, 4.4, art.lin([(0, '#7a2414'), (1, '#3d0c06')]))]
    confetti = [rect(10, 92, 6, 13, 2, art.face_lit(ramp('#3aa7f0')), rot=(-30, 13, 98)),
                rect(110, 38, 6, 13, 2, art.face_lit(ramp('#4cc35a')), rot=(25, 113, 44)),
                circle(15, 76, 4, art.ball(ramp('#ffd23a'))), circle(118, 64, 3.6, art.ball(ramp('#ff5e8e'))),
                circle(100, 14, 3.4, art.ball(ramp('#3aa7f0'))), rect(22, 110, 5, 11, 2, art.face_lit(ramp('#ff5e8e')), rot=(40, 24, 115)),
                rect(84, 8, 5, 10, 2, art.face_lit(ramp('#ffd23a')), rot=(-50, 86, 13))]
    return [face_sphere(art),
            closed_eye(art, 46, 58, 9, 5.5, up=True), closed_eye(art, 84, 56, 9, 5.5, up=True),
            cheeks(art, 76, 36, 10, 6, .55), mark('horn', [mouthpiece, tube], x=65, y=88), mark('curl', curl, x=104, y=98),
            mark('hat', hat, x=36, y=38), [mark('confetti', [c])[0] for c in confetti]]


def sunglasses(art):
    out = [face_sphere(art), smile_line(art, 64, 70, 24, 5.5, 32, 148)]
    frame = art.lin([(0, '#4a4f5c'), (.5, '#1f222a'), (1, '#0c0d11')])
    out.append(path(poly_d(strip_pts(bezier_pts((14, 46), (64, 38), (114, 46), n=20), 6)), frame))
    for x0, s in ((20, 1), (108, -1)):
        x1 = x0 + 40 * s
        lens = [(x0, 42), (x1, 42), (x1 + 1 * s, 52), (x0 + 30 * s, 68), (x0 + 12 * s, 68), (x0 - 1 * s, 56)]
        lens = smooth_pts(lens, 8)
        out.append(path(poly_d([(x + .8 * s * 0, y + 1.5) for x, y in lens]), '#0c0d11'))
        out.append(path(poly_d(lens), art.lin([(0, '#3c4a63'), (.45, '#151a26'), (1, '#05070b')])))
        # the reflection of the sky on the glass: a bright diagonal band
        refl = clip([(0, 30), (128, 30), (128, 33), (0, 75)] if s == 1 else [(0, 30), (128, 30), (128, 75), (0, 33)], lens)
        cx = (x0 + x1) / 2
        band1 = clip([(cx - 14, 38), (cx - 6, 38), (cx - 18, 72), (cx - 26, 72)], lens)
        band2 = clip([(cx - 2, 38), (cx + 1, 38), (cx - 11, 72), (cx - 14, 72)], lens)
        out.append(path(poly_d(band1), WHITE, .22))
        out.append(path(poly_d(band2), WHITE, .14))
        out.append(glass(art, lens, '#5a7aa8', hl=0, rim=.6, edge=.45, dots=0))
        out.append(spec(art, x0 + 9 * s, 47, 6, 2.6, -15 * s, .6))
    out.append(path(poly_d(strip_pts(bezier_pts((54, 45), (64, 41), (74, 45), n=10), 4.5)), frame))
    return out[:2] + [mark('glasses', out[2:])]


def loudly_crying(art):
    out = [face_sphere(art)]
    # rivers of tears from the eyes to the chin
    for x, s in ((42, -1), (86, 1)):
        river = smooth_pts([(x - 7, 60), (x + 7, 60), (x + 8 + 3 * s, 80), (x + 10 + 6 * s, 100), (x + 10 + 8 * s, 122),
                            (x - 10 + 8 * s, 122), (x - 9 + 6 * s, 100), (x - 7 + 3 * s, 80)], 6)
        river = clip(river, ellipse_pts(64, 64, 57.6, 57.6, 64))
        out.append(path(poly_d(river), art.lin([(0, '#bfe9ff'), (.3, '#5cbcf5'), (.7, '#2d8fe0'), (1, '#1d6fc0')], 0, 0, 1, 0)))
        hl = clip(smooth_pts([(x - 4, 64), (x - 1, 64), (x - 1 + 3 * s, 90), (x + 6 * s, 118), (x - 3 + 6 * s, 118), (x - 5 + 3 * s, 90)], 6),
                  ellipse_pts(64, 64, 57, 57, 64))
        out.append(path(poly_d(hl), art.lin([(0, WHITE, .75), (1, WHITE, .25)])))
    out += [closed_eye(art, 42, 60, 10, 6, up=True, rot=-14), closed_eye(art, 86, 60, 10, 6, up=True, rot=14),
            brow(art, 30, 40, 52, 34, 4.5, 2), brow(art, 76, 34, 98, 40, 4.5, 2)]
    # the wailing mouth: wide open, upper teeth and tongue
    wail = smooth_pts([(46, 82), (64, 76), (82, 82), (90, 104), (64, 110), (38, 104)], 10)
    out.append(mouth_open(art, 77, 110, 26, tongue_w=.55, teeth_h=5, outline=wail, curve=3))
    return out


def thinking_face(art):
    """The face of 🤔 without its hand (the hand is drawn by sets3d._hands_new, see sample.py)."""
    return [face_sphere(art),
            eye_real(art, 46, 53, 8.5, 11.2, look=(-1.5, -2)), eye_real(art, 84, 51, 8.5, 11.2, look=(-1.5, -2)),
            brow(art, 35, 39, 55, 39, 4.5, 0), brow(art, 73, 32, 95, 28, 5, -4),
            mouth_line(art, [(58, 84), (70, 82), (84, 77)], 6)]


def thinking(art):
    """The previous 🤔 (face + the old hand of _hands3d); the set uses _hands_new.thinking instead."""
    return thinking_face(art) + [thinking_hand(art)]


@marked('zzz')
def zee(art, x, y, s, base):
    """A thick Z letter as a polygon, extruded."""
    pts = [(0, 0), (1, 0), (1, .22), (.38, .78), (1, .78), (1, 1), (0, 1), (0, .78), (.62, .22), (0, .22)]
    P = [(x + px * s, y + py * s) for px, py in pts]
    D = [(px + s * .09, py + s * .09) for px, py in P]
    return [path(poly_d(D), deeper(base, .35)), path(poly_d(P), art.lin([(0, lighter(base, .45)), (1, base)]))]


def sleeping(art):
    return [face_sphere(art),
            closed_eye(art, 44, 60, 10, 5, up=False), closed_eye(art, 84, 60, 10, 5, up=False),
            brow(art, 32, 44, 52, 44, 4, -1.5), brow(art, 76, 44, 96, 44, 4, -1.5),
            ellipse(65, 91, 9.5, 11, art.lin([(0, FACE['shade']), (1, FACE['bounce'])])),
            ellipse(64.5, 90, 7.5, 9, art.lin([(0, MOUTH_IN[0]), (1, MOUTH_IN[1])])),
            ellipse(64.5, 95, 5, 3.5, art.rad([(0, TONGUE[0]), (1, TONGUE[2])])),
            zee(art, 88, 4, 13, '#5b7cf0'), zee(art, 104, 20, 10, '#5b7cf0'), zee(art, 116, 34, 7, '#5b7cf0')]


FACES = {
    '1f600': grinning,
    '1f602': tears_of_joy,
    '1f60d': heart_eyes,
    '1f973': party,
    '1f60e': sunglasses,
    '1f62d': loudly_crying,
    '1f914': thinking,
    '1f634': sleeping,
}
