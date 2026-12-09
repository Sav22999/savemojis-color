"""SavEmojis Color 3D (style B) — objects: sound (🔇 🔈 🔉 🔊 📢 📣 📯 🔔 🔕) and music (🎼 🎵 🎶 🎙️ 🎚️ 🎛️ 🎤 🎧 📻)."""

from sets3d._objects_k import *  # noqa: F401,F403

GREY = dict(hi='#ffffff', light='#eef0f4', base='#c4cad4', shade='#8e97a6', deep='#5a6472', bounce='#a2abb8')
WAVE = M('#2f9af0', '#c8e8ff')


def cone(art, p0, r0, p1, r1, m, k=.28, inner=None, rim_m=None):
    """A flaring cone (horn, megaphone, bell of a trumpet) from p0 (radius r0) to its open mouth at p1 (radius r1):
    the outside with a gradient across its axis, the mouth an ellipse (foreshortened by k) with its rim and the dark
    inside."""
    (x0, y0), (x1, y1) = p0, p1
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    nx, ny = -uy, ux
    rot = math.degrees(math.atan2(uy, ux))
    mouth = ellipse_pts(x1, y1, r1 * k, r1, 32, rot=rot)
    # the outline: the narrow end round, the two sides, the far half of the mouth
    body = [(x0 + nx * r0, y0 + ny * r0)] + ellipse_pts(x1, y1, r1 * k, r1, 24, rot=rot, a0=90, a1=-90) + \
        [(x0 - nx * r0, y0 - ny * r0)] + ellipse_pts(x0, y0, r0 * k, r0, 10, rot=rot, a0=270, a1=90)[1:-1]
    out = [path(poly_d(body), side_gradient(art, m, p0, p1, max(r0, r1) * .9))]
    out.append(glass(art, body, lighter(m['light'], .3), hl=.35, dots=1, edge=.25))
    rm = soft(rim_m or m)
    out.append(path(poly_d(mouth), lg(art, [(0, rm['hi']), (.5, rm['base']), (1, rm['deep'])],
                                      (x1 - nx * r1, y1 - ny * r1), (x1 + nx * r1, y1 + ny * r1))))
    inn = ellipse_pts(x1 + ux * .5, y1 + uy * .5, r1 * k * .78, r1 * .9, 32, rot=rot)
    out.append(path(poly_d(inn), inner or art.rad([(0, '#1a1d22'), (.6, '#3a404a'), (1, '#6a7280')], .5, .5, .6)))
    return out


def _speaker(art, waves=0, mute=False):
    out = [shadow(art, 40, 108, 30, 4, .22)]
    # the magnet housing at the back and the cone opening to the right, seen from the side and a little in front
    out += solid(art, [(10, 50), (34, 46), (36, 64), (34, 82), (10, 78), (8, 64)], M('#5a6472'), hl=.3, k=.5, edge=.2)
    out += cone(art, (34, 64), 16, (62, 64), 40, GREY, k=.26)
    out.append(ellipse(63, 64, 5, 12, art.rad([(0, '#b8c0cc'), (1, '#4a525e')], .4, .35, .7)))
    if mute:
        for a, b in (((78, 44), (116, 84)), ((116, 44), (78, 84))):
            out.append(path(capsule_d((a[0] + 1, a[1] + 3), (b[0] + 1, b[1] + 3), 8), '#5a0a0a', .2))
            out.append(path(capsule_d(a, b, 8), side_gradient(art, ramp('#ee3040'), a, b, 8)))
    for i in range(waves):
        r = 25 + i * 16
        out.append(path(band_d(64, 64, r, 10, -44, 44), lg(art, [(0, WAVE['light']), (1, WAVE['shade'])], (64, 30), (64 + r, 100))))
        out.append(path(band_d(64, 64, r - 1.2, 2.2, -36, -6), WHITE, .45))
    return out


def muted_speaker(art):
    return _speaker(art, 0, True)


def speaker_low(art):
    return _speaker(art, 1)


def speaker_medium(art):
    return _speaker(art, 2)


def speaker_high(art):
    return _speaker(art, 3)


def loudspeaker(art):
    out = [shadow(art, 60, 116, 34, 4, .22)]
    # a hand-held public-address horn: the pistol grip below, the driver at the back, the grey horn opening up-right
    grip = [(34, 74), (46, 74), (50, 98), (46, 114), (36, 114), (32, 98)]
    out += solid(art, tf(grip, rot=-12, c=(40, 90)), BLACK, hl=.3, k=.6, edge=.2)
    out += solid(art, [(18, 70), (36, 58), (46, 70), (46, 84), (28, 90), (16, 84)], M('#4a525e'), hl=.3, k=.5, edge=.2)
    out += cone(art, (38, 72), 14, (98, 38), 34, GREY, k=.3)
    out.append(rect(46, 76, 6, 9, 2, '#e8303a'))
    return out


def megaphone(art):
    out = [shadow(art, 60, 116, 36, 4, .22)]
    out += solid(art, tf([(44, 76), (54, 76), (58, 100), (54, 114), (44, 114), (40, 100)], rot=-14, c=(48, 92)), BLACK, hl=.3, k=.6, edge=.2)
    out += cone(art, (28, 80), 9, (100, 40), 34, WHITEP, k=.3, rim_m=M('#e8303a'))
    # (the red rim closes the mouth as one clean ellipse) and the mouthpiece
    out += solid(art, [(14, 82), (24, 74), (32, 80), (30, 90), (20, 94), (12, 90)], M('#3a3f48'), hl=.3, k=.6, edge=.2)
    return out


def postal_horn(art):
    out = [shadow(art, 64, 112, 44, 5, .2)]
    # a coiled brass horn: the round coil, the mouthpiece on the left, the bell flaring to the right, the red cord
    # the cord: a loose loop hanging from the coil, a knot and a tassel at its lowest point
    out.append(path(poly_d(strip_pts(smooth_pts([(34, 80), (40, 98), (56, 106), (72, 98), (78, 80)], 6, closed=False), 3)), '#c81a2a'))
    out += ring_pipe(art, 56, 62, 30, 28, 7, BRASS)
    out += ring_pipe(art, 56, 62, 20, 18, 5, BRASS, a0=200, a1=520)
    out.append(path(smooth_d([(53, 109), (59, 109), (63, 121), (49, 121)], k=.4), lg(art, [(0, '#ff5a5a'), (1, '#a8101e')], (49, 0), (63, 0))))
    out.append(circle(56, 107, 3.6, art.ball(M('#e8303a'))))
    # the inner end of the coil runs out over the outer turn into the mouthpiece pipe
    out += pipe(art, [(37.5, 68), (28, 65), (16, 60.4), (8, 58)], 4, BRASS)
    out.append(ellipse(7, 58, 2.6, 4.6, art.ball(BRASS)))
    out += cone(art, (78, 50), 5, (112, 36), 18, BRASS, k=.32, inner=art.rad([(0, '#7a5210'), (1, '#e8b84a')], .5, .5, .6))
    return out


def _bell(art):
    gold = GOLD
    out = [shadow(art, 64, 114, 44, 6, .25)]
    out.append(path(band_d(64, 18, 8, 4.5, 180, 360), lg(art, [(0, '#fff2b0'), (1, '#b07a10')], (56, 10), (72, 20))))
    bell = [(64, 16), (82, 20), (92, 36), (94, 60), (100, 84), (114, 98), (116, 104), (64, 108), (12, 104), (14, 98), (28, 84),
            (34, 60), (36, 36), (46, 20)]
    out += solid(art, bell, gold, hl=.5, dots=1, lc=(.36, .3), r=.85, k=.8)
    # the lip: a bright rolled edge, the dark inside and the clapper
    out.append(ellipse(64, 104, 50, 9, lg(art, [(0, '#fff6c0'), (.5, '#ffc21e'), (1, '#b06a06')], (14, 95), (114, 113))))
    out.append(ellipse(64, 104, 44, 6, art.rad([(0, '#3a2408'), (.7, '#7a4a0a'), (1, '#c08a20')], .5, .3, .7)))
    out.append(mark('clapper', [path(poly_d(strip_pts([(64, 100), (64, 108)], 3)), '#5a3a08'),
                                circle(64, 112, 10.5, art.ball(M('#a86a10', '#ffe08a'), .36, .3, .8)),
                                circle(60.5, 108.5, 2.6, WHITE, .8)]))
    out += fold(art, [(30, 86), (64, 92), (98, 86)], 2.4, '#a86206', .3)
    return out


def bell(art):
    return _bell(art)


def bell_slash(art):
    return _bell(art) + slash(art)


# ---------------------------------------------------------------- music

def musical_score(art):
    out = [shadow(art, 66, 120, 42, 4, .2)]
    sheet = rrect_pts(20, 10, 84, 106, 3)
    out += slab(art, sheet, (3, 4), PAPER, hl=.3, edge=.2)
    out.append(path(poly_d([(104, 10), (104, 26), (88, 10)]), '#d6cfc0'))
    ink = '#2a2420'
    for y0 in (32, 74):
        for k in range(5):
            out.append(rect(28, y0 + k * 6, 68, 1.2, 0, '#8a8078', .8))
    notes = ((40, 44, 1), (54, 41, 1), (70, 47, 0), (84, 38, 0), (42, 86, 1), (58, 92, 0), (72, 83, 1), (88, 89, 0))
    for x, y, up in notes:
        out.append(ellipse(x, y, 5.6, 4.2, ink, rot=-25))
        out.append(rect(x + 3.6, y - 20, 2.4, 20, 0, ink))
    out.append(path(poly_d([(43.6, 24), (60, 21), (60, 25), (43.6, 28)]), ink))
    out.append(path(poly_d([(75.6, 63), (93.6, 69), (93.6, 73), (75.6, 67)]), ink))
    return out


def _note_d(heads, stems, beam=None, flag=None):
    """Heads, stems, beam and flag as subpaths of one path, all wound the same way, so that where they overlap
    (stem into head, stem into beam or flag) the fill stays solid instead of cancelling out."""
    cw = lambda pts: pts if area(pts) > 0 else pts[::-1]
    d = ''
    for x, y in heads:
        d += poly_d(cw(ellipse_pts(x, y, 15, 11, 24, -24)))
    for x, y0, y1 in stems:
        x += 1.2
        d += poly_d(cw([(x, y1), (x + 7, y1), (x + 7, y0), (x, y0)]))
    if beam:
        d += poly_d(cw(beam))
    if flag:
        d += smooth_d(cw(flag), closed=True, k=.8)
    return d


def path_ellipse(cx, cy, rx, ry, rot):
    pts = ellipse_pts(cx, cy, rx, ry, 24, rot)
    return poly_d(pts)


def musical_note(art):
    m = M('#8a4ae8', '#e2d0ff')
    out = [shadow(art, 52, 118, 24, 4, .2)]
    flag = [(66, 13), (72, 13), (80, 26), (98, 38), (106, 58), (100, 84), (98, 62), (88, 50), (66, 44)]
    d = _note_d([(56, 96)], [(62.5, 14, 96)], flag=flag)
    sm = soft(m)
    out.append(path(d, lg(art, [(0, sm['hi']), (.35, sm['light']), (.7, sm['base']), (1, sm['deep'])], (40, 14), (100, 108))))
    out.append(glass(art, [(44, 104), (44, 88), (62, 84), (62, 12), (80, 12), (104, 50), (96, 80), (70, 104)], '#d0b8ff', hl=.3, dots=0, edge=0))
    out.append(ellipse(49, 90, 5.4, 2.8, WHITE, .75, -24))
    out.append(rect(64.4, 18, 1.6, 62, .8, WHITE, .4))
    return out


def musical_notes(art):
    m = M('#2f7ae8', '#c8dcff')
    out = [shadow(art, 64, 118, 40, 4, .2)]
    beam = [(37.7, 18), (109.7, 6.4), (109.7, 22.4), (37.7, 34)]
    d = _note_d([(30, 96), (96, 86)], [(36.5, 24, 96), (102.5, 14, 86)], beam=beam)
    sm = soft(m)
    out.append(path(d, lg(art, [(0, sm['hi']), (.35, sm['light']), (.7, sm['base']), (1, sm['deep'])], (18, 8), (110, 104))))
    for x, y in ((23, 90), (89, 80)):
        out.append(ellipse(x, y, 5.4, 2.8, WHITE, .75, -24))
    out.append(path(poly_d([(38, 20), (100, 10.6), (100, 12.6), (38, 22)]), WHITE, .45))
    return out


def studio_mic(art):
    out = [shadow(art, 64, 118, 34, 5, .25)]
    # the round base and the stand, the U-shaped yoke holding the capsule
    out.append(ellipse(64, 112, 30, 7, lg(art, [(0, '#6a707c'), (1, '#1a1d22')], (34, 105), (94, 119))))
    out.append(ellipse(64, 110, 26, 5, lg(art, [(0, '#8a909a'), (1, '#3a3f48')], (38, 105), (90, 115))))
    out.append(bar(art, (64, 110), (64, 82), 6, DARK))
    out += pipe(art, [(40, 52), (40, 76), (52, 84), (76, 84), (88, 76), (88, 52)], 5, DARK)
    # the capsule: a rounded cylinder with a mesh grille top and a polished band
    cap = [(46, 20), (52, 10), (64, 7), (76, 10), (82, 20), (82, 74), (64, 80), (46, 74)]
    out += solid(art, cap, GREY, hl=.45, dots=1, lc=(.35, .28), r=.85, k=.7)
    for y in range(16, 50, 5):
        out.append(path(poly_d(strip_pts([(48, y), (64, y + 1.6), (80, y)], 1.1)), '#6a7482', .45))
    out.append(path(poly_d(rrect_pts(45.5, 52, 37, 7, 2)), art.tube(CHROME, 45, 0, 83, 0, user=True)))
    out.append(circle(40, 64, 4, art.ball(CHROME)))
    out.append(circle(88, 64, 4, art.ball(CHROME)))
    return out


def level_slider(art):
    out = [shadow(art, 64, 118, 52, 5, .25)]
    panel = rrect_pts(12, 12, 104, 100, 12)
    out += slab(art, panel, (3, 5), DARK, face=lg(art, [(0, '#5a606a'), (1, '#2a2e35')], (12, 12), (116, 112)), hl=.3)
    for x, y, col in ((38, 74, '#ff9a2a'), (64, 44, '#4cd05a'), (90, 84, '#3aa6f0')):
        out.append(rect(x - 2.5, 22, 5, 80, 2.5, '#0c0d10'))
        for k in range(5):
            out.append(rect(x + 7, 26 + k * 18, 6, 1.4, .7, '#9aa2ae', .6))
        out.append(rect(x - 10, y - 6 + 3, 20, 12, 3, '#000000', .3))
        out += slab(art, rrect_pts(x - 11, y - 7, 22, 12, 3), (0, 3), M(col), hl=.35, edge=.2)
        out.append(rect(x - 9, y - 1.6, 18, 1.6, .8, WHITE, .7))
    return out


def control_knobs(art):
    out = [shadow(art, 64, 114, 56, 5, .25)]
    panel = rrect_pts(8, 22, 112, 84, 12)
    out += slab(art, panel, (3, 5), DARK, face=lg(art, [(0, '#5a606a'), (1, '#2a2e35')], (8, 22), (120, 106)), hl=.3)

    def knob(x, y, r, col):
        m = M(col)
        o = [ellipse(x + 2, y + 5, r + 1, r * .8, '#000000', .35)]
        o += cylinder(art, x, y - 3, y + 3, r, r * .75, m, hl=0, coat=False,
                      top_fill=art.ball(m, .4, .3, .8))
        o.append(path(poly_d(strip_pts([(x, y - 3), (x - r * .45, y - 3 - r * .55)], max(1.6, r * .15))), WHITE, .85))
        return o
    out += knob(36, 50, 15, '#ff8a2a')
    out += knob(92, 50, 15, '#4cc85a')
    out += knob(30, 86, 8, '#3a8af0')
    out += knob(64, 86, 8, '#ee3a4a')
    out += knob(98, 86, 8, '#a85ae8')
    return out


def microphone(art):
    out = [shadow(art, 60, 118, 28, 4, .22)]
    # a hand-held mic tilted to the right: the black handle tapering down, the silver ball grille
    p0, p1 = (74, 50), (46, 116)
    out.append(path(capsule_d(p0, p1, 10, 6), side_gradient(art, BLACK, p0, p1, 10)))
    out.append(path(capsule_d((72, 56), (70.5, 60), 9.5), side_gradient(art, CHROME, (72, 56), (70, 60), 9)))
    out.append(rect(60, 72, 6, 8, 2, '#e8303a', rot=(23, 63, 76)))
    c = (82, 34)
    out.append(circle(c[0], c[1], 24, art.ball(GREY, .36, .3, .8)))
    for k in range(-2, 3):
        out.append(path(band_d(c[0] + k * 9, c[1], 24, 1.1, 230, 310) if False else poly_d(
            ellipse_pts(c[0], c[1] + k * 8, 23 * math.sqrt(max(.05, 1 - (k * 8 / 24) ** 2)), 2.4, 24, a0=0, a1=180)), '#6a7482', .35))
    out.append(glass(art, circle_pts(c[0], c[1], 24), '#ffffff', element=lambda f: circle(c[0], c[1], 24, f), hl=.5, dots=1))
    return out


def headphone(art):
    out = [shadow(art, 64, 116, 50, 5, .22)]
    # the padded headband arching over, the sliders, two ear cups with soft cushions
    out += pipe(art, [(22, 74), (20, 46), (34, 20), (64, 10), (94, 20), (108, 46), (106, 74)], 9, DARK)
    out += pipe(art, [(30, 40), (44, 22), (64, 16), (84, 22), (98, 40)], 4, M('#e8303a'), hi=.4)
    for s in (-1, 1):
        x = 64 + s * 44
        cup = [(x - 13, 66), (x, 58), (x + 13, 66), (x + 14, 92), (x, 104), (x - 14, 92)]
        cushion = [(x + s * 4 - 11, 64), (x + s * 4, 60), (x + s * 4 + 11, 64), (x + s * 4 + 12, 94), (x + s * 4, 102), (x + s * 4 - 12, 94)]
        out += solid(art, [(px - s * 6, py) for px, py in cup], M('#e8303a', '#ffb0b0'), hl=.4, dots=1, k=.8)
        out += solid(art, cushion, M('#3a3f48'), hl=.3, k=.8, edge=.2)
    return out


def radio(art):
    out = [shadow(art, 64, 118, 54, 5, .25)]
    # the antenna and the carrying handle behind the case
    out.append(bar(art, (88, 40), (112, 8), 3, CHROME))
    out.append(circle(112, 8, 3.5, art.ball(CHROME)))
    out += pipe(art, [(36, 42), (40, 28), (64, 24), (88, 28), (92, 42)], 6, DARK)
    case = rrect_pts(10, 40, 108, 70, 12)
    out += slab(art, case, (3, 6), M('#ff8a2a', '#ffd0a0'), hl=.4, dots=1)
    # the speaker grille, the tuning window with its dial, two knobs
    out.append(circle(42, 75, 23, '#7a3a08', .3))
    out.append(circle(42, 74, 22, lg(art, [(0, '#2a2e35'), (1, '#5a606a')], (20, 52), (64, 96))))
    out.append(circle(42, 74, 18, art.rad([(0, '#5a606a'), (.7, '#2a2e35'), (1, '#14171c')], .45, .4, .6)))
    out.append(circle(42, 74, 7, art.ball(DARK)))
    out.append(path(band_d(42, 74, 13, 1.6, 200, 260), WHITE, .3))
    out.append(rect(72, 52, 38, 18, 4, lg(art, [(0, '#fff6d8'), (1, '#e8d0a0')], (72, 52), (110, 70))))
    for k in range(7):
        out.append(rect(76 + k * 5, 56 + (k % 2) * 3, 1.2, 8 - (k % 2) * 3, 0, '#7a5a3a', .7))
    out.append(rect(91, 53, 2, 16, 1, '#e8303a'))
    for x in (80, 102):
        out.append(circle(x, 90, 8, '#7a3a08', .3))
        out.append(circle(x, 89, 7.5, art.ball(M('#f6e8d0'))))
    return out


DRAW = {
    '1f507': muted_speaker, '1f508': speaker_low, '1f509': speaker_medium, '1f50a': speaker_high, '1f4e2': loudspeaker,
    '1f4e3': megaphone, '1f4ef': postal_horn, '1f514': bell, '1f515': bell_slash, '1f3bc': musical_score,
    '1f3b5': musical_note, '1f3b6': musical_notes, '1f399': studio_mic, '1f39a': level_slider, '1f39b': control_knobs,
    '1f3a4': microphone, '1f3a7': headphone, '1f4fb': radio,
}
