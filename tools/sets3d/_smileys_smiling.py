"""SavEmojis Color 3D — smileys: the subgroup face-smiling (😃 😄 😁 😆 😅 🤣 🙂 🙃 🫠 🫫 😉 😊 😇).
😀 and 😂 are the approved sample drawings (smileys.py takes them from _faces3d)."""

from sets3d._smileys_kit import *  # noqa: F401,F403


def big_eyes(art):
    """😃 grinning face with big eyes: thrilled: much bigger, taller wide-open eyes than 😀 (the white showing all
    round the iris), brows lifted high, the grin opened wider and rounder."""
    return [face(art), eyes(art, 45, 20, 11.6, 17, look=(0, -.4)),
            brows(art, 20, 20, 18, 0, -4, 4.6),
            mouth_open(art, 71, 110, 30, curve=1.8)]


def smiling_eyes(art):
    """😄 grinning face with smiling eyes: the eyes squeezed into happy arcs by the cheeks, a big open laugh, a light
    blush."""
    return [face(art), blush(art, 76, 38, 11, 6.5, .5), happy_pair(art, 50, 21, 12, 7.6),
            brows(art, 28, 21, 19, 0, -3, 4.6),
            mouth_open(art, 66, 110, 37, curve=2, tongue_w=.55)]


def _edge_y(pts, x, pick):
    """Where the vertical line at x crosses the outline pts: the top (pick=min) or bottom (pick=max) crossing."""
    ys = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        if (x0 - x) * (x1 - x) <= 0 and x0 != x1:
            ys.append(y0 + (y1 - y0) * (x - x0) / (x1 - x0))
    return pick(ys)


def beaming(art):
    """😁 beaming face with smiling eyes: happy squeezed eyes over a very wide grin showing both rows of teeth,
    clenched (no open mouth, no tongue)."""
    pts = smile_pts(21, 107, 66, 74, 106)
    out = [face(art), blush(art, 70, 42, 9, 5.5, .4), happy_pair(art, 47, 21, 11, 7.4),
           brows(art, 31, 20, 19, 0, -2.5, 4.4)]
    out += mouth_hole(art, pts)
    out.append(path(poly_d(pts), art.lin([(0, '#efe8df'), (.3, WHITE), (1, '#ece5db')])))
    out.append(path(poly_d(pts), art.lin([(0, '#6a3a20', 0), (.6, '#6a3a20', 0), (1, '#6a3a20', .3)])))
    # the gaps between the teeth: from the top edge of the mouth to the bottom one, fanning out a little downwards
    for x in (43, 64, 85):
        xb = 64 + (x - 64) * 1.12
        top, bot = _edge_y(pts, x, min), _edge_y(pts, xb, max)
        out.append(path(poly_d(strip_pts([(x, top + .6), (xb, bot - .6)], 1.3, 1)), '#b8a898', .4))
    out.append(path(poly_d(clip(pts, [(0, 56), (128, 56), (128, 74), (0, 74)])), art.lin([(0, '#5a3020', .3), (1, '#5a3020', 0)])))
    return out


def squinting(art):
    """😆 grinning squinting face: the eyes shut tight as '>' '<' with laughter, the mouth wide open, the tongue
    showing."""
    return [face(art), blush(art, 76, 40, 9, 5.5, .4), squint_pair(art, 47, 22, 16, 8.2),
            brows(art, 25, 22, 18, 0, -2.5, 4.4),
            mouth_open(art, 67, 111, 37, curve=2, tongue_w=.6)]


def sweat_smile(art):
    """😅 grinning face with sweat: a nervous laugh: happy eyes, brows lifted a little in the middle, the open
    grin, a big cold drop of sweat on the forehead."""
    return [face(art), happy_pair(art, 54, 20, 10, 6), brows(art, 35, 20, 19, 4, -1, 4.4),
            mouth_open(art, 71, 106, 32, curve=2.5),
            tear3d(art, 103, 32, 19, -12)]


def rofl(art):
    """🤣 rolling on the floor laughing: the whole face tipped over on its side (the features turned, the light
    staying top left), eyes squeezed shut, a huge laugh, tears flying off."""
    feats = [squint_pair(art, 48, 22, 15, 8), brows(art, 27, 22, 18, 0, -2.5, 4.4),
             mouth_open(art, 66, 110, 37, curve=2, tongue_w=.6),
             tear3d(art, 17, 52, 14, 80), tear3d(art, 111, 52, 14, -80)]
    return [face(art), group(feats, 'rotate(-32 64 64)')]


def slight_smile(art):
    """🙂 slightly smiling face: calm open eyes, relaxed brows, a small closed smile."""
    return [face(art), eyes(art, 50, 19, 9.2, 12.4), brows(art, 33, 20, 18, 0, -1.5, 4.4),
            smile_line(art, 64, 62, 27, 6.6, 40, 140)]


def upside_down(art):
    """🙃 upside-down face: 🙂 turned over (the light stays at the top left)."""
    feats = [eyes(art, 50, 19, 9.2, 12.4), brows(art, 33, 20, 18, 0, -1.5, 4.4),
             smile_line(art, 64, 62, 27, 6.6, 40, 140)]
    return [face(art), group(feats, 'rotate(180 64 64)')]


MELT = [(64, 9), (86, 13), (102, 26), (108, 44), (107, 62), (104, 74), (105, 84), (111, 91), (121, 98), (126, 107),
        (121, 116), (104, 119.5), (64, 120.5), (24, 119.5), (6, 116), (2.5, 108), (8, 100), (19, 93), (24, 82), (21, 66),
        (20, 46), (27, 27), (42, 14)]


def melting(art):
    """🫠 melting face: the upper half of the head still round, the rest sagging down the sides into a glossy puddle,
    the eyes and the smile sliding down with it."""
    m = soft(FACE, .4)
    pts = smooth_pts(MELT, 8)
    fill = art.rad([(0, m['hi']), (.3, m['light']), (.62, m['base']), (.88, m['shade']), (.98, m['deep']), (1, m['bounce'])],
                   cx=.4, cy=.32, r=.72)
    out = [path(smooth_d(MELT), fill),
           # the puddle: its flat top catches the light, a soft shade where the face sags into it
           path(smooth_d([(6, 106), (22, 99), (42, 101), (64, 103), (88, 101), (108, 98), (124, 106), (110, 111), (64, 112), (18, 111)]),
                art.lin([(0, FACE['hi'], .7), (1, FACE['light'], 0)])),
           ellipse(64, 97, 34, 6, art.fade(FACE['deep'], .3)),
           ellipse(38, 104, 14, 2, art.fade(WHITE, .6)), ellipse(104, 103, 8, 1.6, art.fade(WHITE, .5)),
           glass(art, pts, '#ffe46a', hl=.7, dot_at=(-.2, -.38))]
    out += [lidded(art, 47, 52, 8.4, 11, (0, 1.5), .26, -.2), lidded(art, 81, 55, 8.4, 11, (0, 1.5), .26, -.2),
            brow(art, 37, 37, 55, 37, 4, -1), brow(art, 72, 39, 90, 41, 4, -1)]
    out += ink(art, [(44, 80), (57, 88), (73, 88), (87, 82)], 5.6)
    return out


CRACKS = [[(14, 28), (25, 35), (26, 45), (36, 49), (37, 60)], [(25, 35), (35, 31), (44, 35)],
          [(117, 46), (105, 50), (107, 60), (97, 67)], [(72, 6), (69, 17), (77, 23), (74, 32)]]


def crack(art, pts, w=3):
    """A crack in the shell: a dark jagged groove with its lit lower edge (the chipped side catching the light)."""
    disc = circle_pts(64, 64, 56.5, 64)
    lit = clip(strip_pts([(x + 1.2, y + 1.5) for x, y in pts], w * .9, w * .25), disc)
    dark = clip(strip_pts(pts, w, w * .3), disc)
    return [path(poly_d(lit), '#fff1b0', .95), path(poly_d(dark), art.lin([(0, '#5a2a06'), (1, '#2e1404')]))]


def cracking(art):
    """🫫 cracking face: someone at breaking point: cracks run through the shell of the head from the edges, the
    eyes wide and strained under worried brows, the mouth a tense wavy line."""
    out = [face(art)]
    for i, c in enumerate(CRACKS):
        out += crack(art, c, (6, 4.4, 6, 5)[i])
    out += [eyes(art, 56, 19, 8.6, 11.6), brows(art, 40, 20, 17, 5, 1, 4.4)]
    out += ink(art, [(42, 90), (50, 85), (58, 90), (66, 85), (74, 90), (82, 85), (88, 89)], 5)
    return out


def winking(art):
    """😉 winking face: one eye open, the other squeezed shut with its cheek raised and its brow lowered, a
    lopsided smile."""
    out = [face(art), eye_real(art, 44, 50, 9.6, 12.8, look=(.6, 0)), closed_eye(art, 84, 54, 12.5, 8, up=True, rot=-8),
           brow(art, 34, 33, 54, 31, 4.6, -2.5), brow(art, 72, 37, 96, 42, 5, -1.5)]
    out += ink(art, [(38, 79), (52, 90), (66, 92), (80, 88), (92, 77)], 7)
    return out


def smiling_blush(art):
    """😊 smiling face with smiling eyes: a warm, shy smile: the eyes closed into happy arcs, rosy cheeks, a wide
    closed smile."""
    return [face(art), blush(art, 76, 36, 13.5, 8.5, .85), happy_pair(art, 55, 20, 11, 7),
            brows(art, 37, 20, 18, 0, -2, 4.4), smile_line(art, 64, 64, 28, 7, 32, 148)]


@marked('halo')
def halo(art, front):
    cx, cy, rx, ry, w = 64, 19, 46, 13.5, 11
    a0, a1 = (0, 180) if front else (180, 360)
    outer = ellipse_pts(cx, cy, rx, ry, 32, a0=a0, a1=a1)
    inner = ellipse_pts(cx, cy + .6, rx - w, ry - w * .45, 32, a0=a1, a1=a0)
    pts = outer + inner
    col = [(0, '#e8fbff'), (.4, '#7fd6ff'), (1, '#1f94e8')] if front else [(0, '#5ab4ec'), (1, '#2a86d8')]
    out = [path(poly_d(pts), art.lin(col))]
    if front:
        out.append(path(poly_d(strip_pts(ellipse_pts(cx, cy + 2.4, rx - 4.5, ry - 3, 16, a0=150, a1=30), 2.2, .5)), WHITE, .8))
    return out


def halo_face(art):
    """😇 smiling face with halo: the gentle 😊 smile under a ring of pale blue light floating above the head (its
    back half behind the head, the front half over the forehead)."""
    return [mark('halo', ellipse(64, 19, 58, 16, art.fade('#7fd6ff', .4))), halo(art, False), face(art, cy=72, r=53),
            blush(art, 85, 35, 10.5, 6.6, .55), happy_pair(art, 66, 18, 9.6, 6.4), brows(art, 51, 18, 16, 0, -2, 4.2),
            smile_line(art, 64, 75, 22, 6.2, 34, 146), halo(art, True)]


DRAW = {
    '1f603': big_eyes,
    '1f604': smiling_eyes,
    '1f601': beaming,
    '1f606': squinting,
    '1f605': sweat_smile,
    '1f923': rofl,
    '1f642': slight_smile,
    '1f643': upside_down,
    '1fae0': melting,
    '1faeb': cracking,
    '1f609': winking,
    '1f60a': smiling_blush,
    '1f607': halo_face,
}
