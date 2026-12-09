"""SavEmojis Color 3D (style B) — the air: airliners (in flight, taking off, landing), the small plane, the
helicopter, the parachute, the seat, the cable cars and the suspension railway, the satellite, the flying saucer,
and the hotel things: the bellhop bell and the luggage."""

from sets3d._travel_k import *  # noqa: F401,F403

WHITE_M = dict(hi='#ffffff', light='#ffffff', base='#eef2f7', shade='#c4ccd8', deep='#8a96a8', bounce='#b0bac8')
BLUE = dict(hi='#bfe0ff', light='#6fb2ff', base='#2f7fe6', shade='#1d5fc0', deep='#123f8a', bounce='#2a6ad0')


def airliner_top(art):
    """✈️ an airliner seen from above, climbing to the top right: the white fuselage (a long tube with the dark cockpit
    windows at the nose), the swept grey-blue wings each carrying a big engine that sticks out ahead of the leading
    edge, the tailplane and the blue fin; a soft shadow under it keeps it clear of a white page."""
    parts = []
    wing = lambda s: [(s * 6, -4), (s * 56, 24), (s * 58, 32), (s * 6, 16)]
    tail = lambda s: [(s * 4, 42), (s * 24, 55), (s * 24, 60), (s * 4, 54)]
    tube = art.lin([(0, '#a8b4c6'), (.22, '#ffffff'), (.6, '#eef2f7'), (1, '#7a889e')], -9, 0, 9, 0, user=True)
    body = capsule_pts((0, -54), (0, 58), 9.5, 6.5, 10)
    shadow = [path(poly_d(rounded_pts(wing(s), 2.5, 3)), '#1a2a4a', .16) for s in (-1, 1)] + [path(poly_d(body), '#1a2a4a', .16)]
    parts.append(group(shadow, 'translate(3 5)'))
    for s in (-1, 1):
        parts.append(path(poly_d(rounded_pts(wing(s), 2.5, 3)), art.lin([(0, '#f4f7fb'), (.5, '#d4dbe6'), (1, '#8e9cb2')], 0, -4, 0, 32, user=True)))
        parts.append(path(poly_d(rounded_pts(tail(s), 2, 3)), art.lin([(0, '#f4f7fb'), (1, '#9aa8bc')], 0, 42, 0, 60, user=True)))
        x = s * 23
        parts.append(path(capsule_d((x, -3), (x, 17), 6.4, 5.4), art.lin([(0, '#8a96aa'), (.3, '#ffffff'), (.65, '#c4ccd8'), (1, '#4e5a6e')], x - 6, 0, x + 6, 0, user=True)))
        parts.append(ellipse(x, -2.4, 4.8, 2.4, art.lin([(0, '#3a4456'), (1, '#12161e')])))
    parts.append(path(poly_d(body), tube))
    parts.append(path(poly_d(rounded_pts([(-2.2, 36), (2.2, 36), (2.6, 63), (-2.6, 63)], 1.2, 3)), art.lin([(0, '#5a9aff'), (1, '#1a4ab8')])))
    parts.append(path(smooth_d([(-6.6, -45), (0, -51), (6.6, -45), (4.6, -41.5), (-4.6, -41.5)], k=.8), art.lin([(0, '#3a6a9a'), (1, '#16304e')])))
    parts.append(glass(art, body, '#ffffff', light=(-1, 0), hl=.4, dots=1))
    return [group(parts, 'translate(66 62) rotate(45) scale(.92)')]


def airliner_side(art, angle=0.0, gear=False):
    """An airliner from the side (nose to the right), tilted by `angle` (negative = climbing): white fuselage with
    its window line, the wing and engine, the blue fin, the gear down when landing."""
    parts = []
    if gear:
        for x in (50, 92):
            parts.append(path(capsule_d((x, 70), (x, 80), 1.6), '#5a626e'))
            parts += small_wheel(art, x, 82, 4.5)
    # far wing (behind), fin
    parts.append(path(poly_d(rounded_pts([(56, 60), (72, 60), (58, 44), (50, 44)], 2, 3)), art.lin([(0, '#d6dce6'), (1, '#9aa6b8')])))
    parts.append(path(poly_d(rounded_pts([(8, 58), (26, 58), (14, 26), (4, 26)], 2.5, 3)), art.lin([(0, '#6fb2ff'), (.5, '#2f7fe6'), (1, '#1d5fc0')], 0, 0, 1, 1)))
    body = smooth_pts([(6, 56), (40, 52), (100, 52), (114, 54), (122, 60), (118, 66), (104, 70), (40, 70), (14, 66)], 6)
    parts.append(path(poly_d(body), art.lin([(0, '#ffffff'), (.4, '#eef2f7'), (1, '#a8b2c2')], 0, 52, 0, 70, user=True)))
    parts.append(path(poly_d(clip(body, [(0, 63), (128, 63), (128, 66), (0, 66)])), art.lin([(0, '#5a9aff'), (1, '#1a4ab8')])))
    for x in range(34, 102, 7):
        parts.append(rect(x, 56.5, 3.2, 3.6, 1.4, '#2a4a7a'))
    parts.append(path(smooth_d([(106, 56), (113, 56), (118, 60), (110, 60)], k=.6), art.lin([(0, '#3a6a9a'), (1, '#16304e')])))
    parts.append(glass(art, body, '#ffffff', hl=.4, dots=1))
    # near wing and engine
    parts.append(path(poly_d(rounded_pts([(50, 64), (74, 64), (52, 92), (42, 92)], 2.5, 3)), art.lin([(0, '#ffffff'), (1, '#b8c2d0')], 0, 0, 1, 1)))
    parts.append(path(capsule_d((54, 76), (72, 76), 5), art.lin([(0, '#ffffff'), (.5, '#c9ced6'), (1, '#6e7a8e')], 0, 71, 0, 81, user=True)))
    parts.append(ellipse(71.5, 76, 2, 4.4, '#3a3f48'))
    return group(parts, f'rotate({num(angle)} 64 64)')


def departure(art):
    """🛫 an airliner taking off: climbing nose up over the runway, its wheels just leaving the ground."""
    out = [path(poly_d(rrect_pts(4, 112, 120, 6, 3)), art.lin([(0, '#7a828e'), (1, '#3a3f48')]))]
    for x in range(12, 120, 20):
        out.append(rect(x, 114, 10, 2, 1, '#ffffff', .9))
    out.append(group([airliner_side(art, -22, gear=True)], 'translate(8.4 5.6) scale(.9)'))
    return out


def arrival(art):
    """🛬 an airliner coming in to land: gently nose down towards the runway, its landing gear out."""
    out = [path(poly_d(rrect_pts(4, 112, 120, 6, 3)), art.lin([(0, '#7a828e'), (1, '#3a3f48')]))]
    for x in range(12, 120, 20):
        out.append(rect(x, 114, 10, 2, 1, '#ffffff', .9))
    out.append(group([airliner_side(art, 12, gear=True)], 'translate(0 8)'))
    return out


def small_plane(art):
    """🛩️ a small propeller plane: a red-and-white high-wing monoplane from the side, the spinning propeller as a
    soft disc, the fixed wheels."""
    red = dict(hi='#ffb0a8', light='#ff6a5e', base='#e8303a', shade='#b01826', deep='#760c18', bounce='#c42634')
    out = [contact_shadow(art, 64, 116, 50, 4, .25)]
    for x in (52, 98):
        out.append(path(capsule_d((x, 82), (x - 4, 96), 1.6), '#5a626e'))
        out += small_wheel(art, x - 4, 98, 6)
    out.append(path(poly_d(rounded_pts([(6, 74), (22, 74), (14, 44), (4, 44)], 2.5, 3)), art.lin([(0, red['light']), (1, red['shade'])], 0, 0, 1, 1)))
    out.append(path(poly_d(rounded_pts([(2, 70), (28, 70), (28, 74), (2, 74)], 1.5, 3)), art.lin([(0, '#ffffff'), (1, '#b8c2d0')])))
    body = smooth_pts([(6, 72), (40, 64), (70, 58), (100, 62), (112, 70), (110, 82), (94, 86), (40, 82)], 6)
    out.append(path(poly_d(body), art.lin([(0, '#ffffff'), (.4, '#eef2f7'), (1, '#a8b2c2')], 0, 58, 0, 86, user=True)))
    out.append(path(poly_d(clip(body, [(0, 72), (128, 72), (128, 78), (0, 78)])), art.lin([(0, red['light']), (1, red['shade'])])))
    out.append(path(poly_d(rounded_pts([(70, 60), (86, 60), (92, 70), (72, 70)], 2.5, 3)), sky_glass(art, 60, 70)))
    out.append(glass(art, body, '#ffffff', hl=.4, dots=1))
    # the high wing (seen edge-on with a little thickness) and its strut
    # the high wing sitting on the cabin roof, a fairing joining them, the strut from the wing down to the fuselage
    out.append(path(poly_d(rounded_pts([(62, 61), (66, 56), (86, 56), (90, 61)], 2, 2)), art.lin([(0, '#ffffff'), (1, '#b8c2d0')])))
    out.append(path(poly_d(rounded_pts([(34, 54), (104, 54), (104, 60), (34, 60)], 3, 3)), art.lin([(0, red['light']), (1, red['shade'])])))
    out.append(path(capsule_d((48, 60), (60, 79), 1.5), '#8a929e'))
    out.append(path(smooth_d([(110, 70), (118, 72), (110, 76)], k=.6), art.ball(CHROME)))
    out.append(ellipse(119, 72, 3.4, 22, art.lin([(0, '#3a3f48', .05), (.5, '#3a3f48', .35), (1, '#3a3f48', .05)])))
    return out


def helicopter(art):
    """🚁 a helicopter: the rounded orange cabin with the big glass bubble at the front, the tail boom with its
    fin and rotor, the main rotor as a long blurred blade, the skids."""
    orange = dict(hi='#ffe0a8', light='#ffb24a', base='#ff8a1e', shade='#e0660e', deep='#a8440a', bounce='#e8701a')
    out = [contact_shadow(art, 64, 120, 48, 4, .25)]
    # skids
    for dx in (0,):
        out.append(path(poly_d(strip_pts([(28, 108), (100, 108), (110, 102)], 3.2)), '#4a505a'))
        for x in (46, 84):
            out.append(path(capsule_d((x, 92), (x - 4, 108), 1.8), '#5a626e'))
    # tail boom, fin, tail rotor
    out.append(path(poly_d(rounded_pts([(4, 52), (14, 50), (44, 62), (44, 76), (14, 62), (6, 62)], 2, 3)), art.lin([(0, orange['light']), (1, orange['shade'])], 0, 50, 0, 76, user=True)))
    out.append(path(poly_d(rounded_pts([(4, 34), (12, 34), (16, 56), (6, 56)], 2, 3)), art.lin([(0, orange['light']), (1, orange['shade'])], 0, 0, 1, 1)))
    # the tail rotor: a soft blur disc with two dark blades across it, on its hub
    out.append(circle(11, 44, 10, art.rad([(0, '#c8d0dc', .55), (.8, '#9aa4b4', .35), (1, '#9aa4b4', 0)])))
    out.append(path(poly_d(strip_pts([polar(11, 44, 9.5, 35), polar(11, 44, 9.5, 215)], 2.4, 1.4)), '#2a2e36'))
    out.append(circle(11, 44, 2.2, art.ball(CHROME)))
    # cabin
    cab = smooth_pts([(36, 64), (44, 46), (64, 38), (92, 40), (112, 56), (114, 76), (100, 92), (56, 94), (40, 84)], 6)
    out.append(path(poly_d(cab), art.ball(orange, .4, .28, .85)))
    bubble = smooth_pts([(76, 44), (94, 44), (110, 58), (112, 74), (96, 80), (80, 74), (74, 58)], 6)
    out.append(path(poly_d(bubble), art.lin([(0, '#d8f0ff'), (.45, '#7ab8e8'), (.5, '#3a6a9a'), (1, '#24486e')], 0, 44, 0, 80, user=True)))
    out.append(path(poly_d(clip([(84, 40), (92, 40), (80, 82), (72, 82)], bubble)), WHITE, .3))
    out.append(path(poly_d(rrect_pts(52, 54, 16, 18, 3)), sky_glass(art, 54, 72)))
    out.append(glass(art, cab, '#ffc07a', hl=.5, dots=1))
    # rotor mast and blades
    out.append(rect(62, 28, 6, 12, 2, art.tube(DARK, 0, 0, 1, 0)))
    out.append(path(capsule_d((6, 26), (122, 26), 2.6), art.lin([(0, '#3a3f48', .3), (.4, '#3a3f48', .9), (.6, '#3a3f48', .9), (1, '#3a3f48', .3)], 6, 0, 122, 0, user=True)))
    out.append(ellipse(65, 26, 6, 3, art.ball(CHROME)))
    return out


def parachute(art):
    """🪂 a parachute: the big domed canopy in coloured panels, the lines running down to the parachutist."""
    cols = ['#e8303a', '#ffc21a', '#2f7fe6', '#ffc21a', '#e8303a']
    cx, rim, w, h = 64, 54, 56, 44
    n = 5
    xs = [cx - w + 2 * w * i / n for i in range(n + 1)]

    def rib(i, k=8):
        return [(cx + (xs[i] - cx) * math.sin(math.pi / 2 * j / k), rim - h * math.cos(math.pi / 2 * j / k)) for j in range(k + 1)]

    def lower(i0, i1, k=8):
        return [(xs[i0] + (xs[i1] - xs[i0]) * j / k, rim + math.sin(math.pi * j / k) * 5) for j in range(k + 1)]
    out = []
    for i in range(n + 1):                      # the lines run to the harness at the shoulders
        sh = (59, 101) if xs[i] < cx else (69, 101) if xs[i] > cx else (64, 100)
        out.append(path(poly_d(strip_pts([(xs[i], rim + 1), sh], .9)), '#5a626e', .8))
    for i in range(n):
        panel = rib(i) + lower(i, i + 1)[1:-1] + rib(i + 1)[::-1]
        m = m_of(cols[i])
        out.append(path(poly_d(panel), art.lin([(0, m['hi']), (.4, m['light']), (1, m['shade'])], 0, rim - h, 0, rim + 5, user=True)))
        u = (i + .5) / n
        if u > .5:
            out.append(path(poly_d(panel), '#1a1030', .3 * (u - .5) * 2))
    outline = rib(0)[::-1] + rib(n)[1:][::-1][::-1]
    outline = [p for i in range(n) for p in lower(i, i + 1)[:-1]] + rib(n)[::-1] + rib(0)[1:-1]
    out.append(glass(art, outline, '#ffffff', hl=.45, dots=1))
    # the parachutist: helmet and face, the harness at the shoulders, arms up to the risers, bent legs
    suit = art.tube(m_of('#2f7fe6'), 0, 0, 1, 0)
    for x0, x1 in ((60, 56), (68, 72)):
        out.append(path(capsule_d((x0, 113), (x1, 119), 2.6) + capsule_d((x1, 119), (x0 + (x0 - 64) * .2, 124), 2.3), art.tube(DARK, 0, 0, 1, 0)))
    out.append(path(poly_d(rounded_pts([(57, 100), (71, 100), (72, 115), (56, 115)], 3, 3)), art.lin([(0, '#5a9aff'), (1, '#1a4ab8')])))
    out.append(path(capsule_d((58, 102), (55, 93), 2.3) + capsule_d((70, 102), (73, 93), 2.3), suit))
    out.append(path(poly_d(strip_pts([(57, 101), (64, 108), (71, 101)], 1.4)), '#2a2e36'))
    out.append(circle(64, 93, 6, art.ball(m_of('#ffcfa0'), .4, .35, .8)))
    out.append(path(poly_d([polar(64, 93, 6.6, a) for a in range(180, 361, 15)] + [(70.6, 93.6), (57.4, 93.6)]), art.ball(m_of('#e8303a'), .35, .3, .85)))
    for x in (62, 66):
        out.append(circle(x, 95.4, .8, '#2a1a10'))
    return out


def seat(art):
    """💺 an aircraft seat at three-quarters: the padded blue back with its white headrest cover, the cushion, the
    armrest, the metal legs."""
    blue = dict(hi='#8ab8ff', light='#4a8aff', base='#2a62d8', shade='#1a44a8', deep='#0e2a70', bounce='#1e4aa8')
    out = [contact_shadow(art, 66, 120, 46, 5, .3)]
    for x0, x1 in ((40, 36), (86, 92)):
        out.append(path(capsule_d((x0, 96), (x1, 118), 2.6), art.tube(CHROME, 0, 0, 1, 0)))
    back = smooth_pts([(34, 12), (78, 8), (86, 16), (88, 76), (40, 84), (32, 76), (30, 20)], 6)
    out.append(path(poly_d(back), art.ball(blue, .38, .25, .85)))
    out += crease(art, [(40, 46), (60, 44), (82, 42)], 2, blue['deep'], .3)
    out.append(path(poly_d(rounded_pts([(36, 12), (80, 8), (82, 28), (36, 32)], 4, 3)), art.lin([(0, '#ffffff'), (1, '#d6dce6')], 0, 0, 1, 1)))
    out.append(glass(art, back, '#9ac0ff', hl=.4, dots=0))
    cushion = smooth_pts([(30, 80), (86, 72), (110, 82), (108, 96), (52, 104), (28, 94)], 6)
    out.append(path(poly_d(cushion), art.ball(blue, .38, .3, .85)))
    out.append(glass(art, cushion, '#9ac0ff', hl=.35, dots=0))
    out.append(path(poly_d(rounded_pts([(88, 60), (112, 66), (112, 74), (88, 68)], 3, 3)), art.lin([(0, '#6a7280'), (1, '#2a2e36')])))
    out.append(path(capsule_d((104, 72), (104, 88), 2.4), art.tube(DARK, 0, 0, 1, 0)))
    return out


def cabin(art, x, y, w, h, base, windows=3, rot=0):
    """A cable-car cabin: a rounded box with a band of windows, the hanger arm up to the wheel on the cable."""
    parts = []
    parts.append(path(capsule_d((x + w / 2, y - 18), (x + w / 2, y + 2), 1.8), art.tube(DARK, 0, 0, 1, 0)))
    parts.append(path(poly_d(rrect_pts(x + w / 2 - 8, y - 22, 16, 6, 3)), art.lin([(0, '#8a929e'), (1, '#3a3f48')])))
    box = rrect_pts(x, y, w, h, 6)
    parts.append(path(poly_d(box), flat_paint(art, base, y, y + h)))
    ww = (w - 8 - (windows - 1) * 3) / windows
    for i in range(windows):
        parts += win_band(art, rrect_pts(x + 4 + i * (ww + 3), y + 6, ww, h * .4, 2.5), y + 6, y + 6 + h * .4)
    parts.append(path(poly_d(rrect_pts(x, y, w, 4, 2)), '#ffffff', .5))
    parts.append(glass(art, box, lighter(base, .35), hl=.4, dots=0))
    return group(parts, f'rotate({num(rot)} {num(x + w / 2)} {num(y - 20)})')


def mountain_cableway(art):
    """🚠 a mountain cableway: a small red gondola hanging from a cable that climbs over the green mountains."""
    tp, sky = tile(art, ['#7ec0f2', '#cfeafc'], None)          # the scene in a rounded tile, like 🏞️
    out = [sky]
    mt = clip(smooth_pts([(-8, 130), (-8, 92), (24, 74), (44, 84), (78, 50), (100, 62), (136, 44), (136, 130)], 6), tp)
    out.append(path(poly_d(mt), art.lin([(0, '#9ade6a'), (.5, '#4cb04a'), (1, '#2a7a34')], 0, 40, 0, 124, user=True)))
    out.append(path(poly_d(clip(strip_pts([(-8, 57), (136, 8)], 1.8), tp)), '#3a3f48'))
    out.append(cabin(art, 44, 56, 40, 32, '#e8303a', 2, rot=0))
    out += tile_coat(art, tp)
    return out


def aerial_tramway(art):
    """🚡 an aerial tramway: a big yellow cabin hanging under its carriage from two parallel cables."""
    out = []
    out.append(path(poly_d(strip_pts([(0, 18), (128, 6)], 1.8)), '#3a3f48'))
    out.append(path(poly_d(strip_pts([(0, 26), (128, 14)], 1.8)), '#3a3f48'))
    out.append(path(poly_d(rrect_pts(44, 8, 40, 12, 4)), art.lin([(0, '#8a929e'), (1, '#3a3f48')])))
    out.append(path(poly_d(strip_pts([(64, 18), (64, 40)], 3)), art.tube(DARK, 0, 0, 1, 0)))
    box = rrect_pts(18, 40, 92, 60, 8)
    out.append(path(poly_d(box), flat_paint(art, '#ffc21a', 40, 104, '#c86400')))
    for i in range(4):
        out += win_band(art, rrect_pts(24 + i * 21, 48, 17, 24, 3), 48, 72)
    out.append(path(poly_d(clip(box, [(0, 84), (128, 84), (128, 90), (0, 90)])), '#e8402a', .85))
    out.append(glass(art, box, '#fff09a', hl=.4, dots=0))
    out.append(path(poly_d(rrect_pts(14, 100, 100, 6, 3)), art.lin([(0, '#6a7280'), (1, '#2a2e36')])))
    return out


def suspension_railway(art):
    """🚟 a suspension railway: the train car hanging beneath its overhead rail beam, held on short hangers."""
    out = []
    steel = dict(hi='#ffffff', light='#d8dde4', base='#9aa4b2', shade='#6a7482', deep='#3e4652', bounce='#7a8492')
    out.append(path(poly_d(rrect_pts(0, 14, 128, 14, 2)), art.lin([(0, steel['light']), (1, steel['deep'])])))
    out.append(path(poly_d(rrect_pts(0, 14, 128, 3, 1)), '#ffffff', .6))
    for x in (40, 88):
        out.append(path(poly_d(strip_pts([(x, 28), (x, 42)], 4)), art.tube(DARK, 0, 0, 1, 0)))
        out.append(ellipse(x, 28, 7, 3, art.lin([(0, '#8a929e'), (1, '#2a2e36')])))
    car = rounded_pts([(8, 42), (112, 42), (124, 60), (124, 92), (8, 92)], [10, 6, 10, 10, 10], 5)
    out.append(path(poly_d(car), flat_paint(art, '#2f7fe6', 42, 96)))
    for x in (16, 40, 64, 88):
        out += win_band(art, rrect_pts(x, 52, 18, 18, 3), 52, 70)
    out += win_band(art, rounded_pts([(110, 52), (114, 52), (122, 64), (122, 70), (110, 70)], 2, 3), 52, 70)
    out.append(path(poly_d(clip(car, [(0, 78), (128, 78), (128, 82), (0, 82)])), '#ffffff', .85))
    out.append(glass(art, car, '#9cd0ff', hl=.4, dots=0))
    return out


def satellite(art):
    """🛰️ a satellite: the gold-foil body, two long blue solar panels on their arms, the dish antenna."""
    t = 'rotate(-30 64 64)'
    parts = []
    panel = art.lin([(0, '#6fb2ff'), (.5, '#2a5ad0'), (1, '#16307a')], 0, 0, 1, 1)
    for x0 in (4, 82):
        parts.append(path(poly_d(strip_pts([(x0 + (38 if x0 < 64 else 0), 64), (64 + (-14 if x0 < 64 else 14), 64)], 3)), '#9aa2ae'))
        p = rrect_pts(x0, 50, 42, 28, 2)
        parts.append(path(poly_d(p), panel))
        for i in range(1, 4):
            parts.append(rect(x0 + i * 10.5 - .5, 50, 1, 28, 0, '#bfe0ff', .45))
        parts.append(rect(x0, 63.5, 42, 1, 0, '#bfe0ff', .45))
        parts.append(glass(art, p, '#bfe0ff', hl=.4, dots=1, edge=.2))
    body = rrect_pts(50, 46, 28, 36, 4)
    parts.append(path(poly_d(body), art.lin([(0, '#fff2a0'), (.4, '#ffc21a'), (.7, '#e8a01a'), (1, '#a86e08')], 0, 0, 1, 1)))
    for y in (57, 70):                          # straight panel seams on the foil
        parts.append(rect(51, y, 26, 1.3, 0, '#a86e08', .45))
    parts.append(rect(63.4, 47, 1.2, 34, 0, '#a86e08', .3))
    parts.append(glass(art, body, '#fff2a0', hl=.5, dots=1))
    parts.append(path(capsule_d((64, 46), (64, 36), 1.6), '#8a929e'))
    dish = [polar(64, 40, 14, a) for a in range(200, 341, 10)]
    parts.append(path(poly_d(dish + [(64, 34)]), art.lin([(0, '#ffffff'), (1, '#9aa2ae')])))
    parts.append(circle(64, 30, 2, art.ball(CHROME)))
    return [group(parts, t)]


def flying_saucer(art):
    """🛸 a flying saucer: the wide metal disc with a ring of lights, the glass dome on top, the soft beam below."""
    beam = [glow(art, 64, 100, 40, '#9aff7a', .35),
            path(poly_d([(42, 60), (86, 60), (116, 122), (12, 122)]), art.lin([(0, '#a8ff80', .9), (.6, '#c8ffa8', .55), (1, '#c8ffa8', .15)], 0, 60, 0, 124, user=True)),
            path(poly_d([(54, 60), (74, 60), (88, 122), (40, 122)]), art.lin([(0, '#ffffff', .85), (1, '#f0ffe0', .1)], 0, 60, 0, 124, user=True)),
            ellipse(64, 120, 50, 5, art.fade('#7aff5a', .7))]
    out = []
    dome = [polar(64, 56, 24, a) for a in range(180, 361, 10)]
    out.append(path(poly_d(dome), art.rad([(0, '#ffffff', .9), (.4, '#c8f6e0', .8), (1, '#4ab49a', .9)], .4, .35, .7)))
    out.append(glass(art, dome, '#ffffff', hl=.6, dots=1.2))
    disc = smooth_pts([(4, 64), (30, 52), (64, 48), (98, 52), (124, 64), (110, 76), (64, 82), (18, 76)], 6)
    out.append(path(poly_d(disc), art.lin([(0, '#ffffff'), (.35, '#d8dde4'), (.55, '#9aa4b2'), (1, '#4e5664')], 0, 48, 0, 82, user=True)))
    out.append(path(poly_d(clip(disc, [(0, 64), (128, 64), (128, 66), (0, 66)])), '#ffffff', .6))
    for i, x in enumerate((20, 42, 64, 86, 108)):
        y = 70 + (3 if 30 < x < 98 else 0)
        col = '#ffd23a' if i % 2 == 0 else '#5affb0'
        out.append(glow(art, x, y, 6, col, .6))
        out.append(circle(x, y, 2.8, art.ball(m_of(col))))
    out.append(glass(art, disc, '#ffffff', hl=.45, dots=1, edge=.2))
    return beam + [group(out, 'translate(0 -16)')]


def bellhop_bell(art):
    """🛎️ a bellhop bell: the golden dome on its dark round base, the plunger button on top."""
    out = [contact_shadow(art, 64, 114, 56, 6, .3)]
    out.append(path(poly_d(rounded_pts([(8, 96), (120, 96), (116, 110), (12, 110)], 4, 4)), art.lin([(0, '#5a3a24'), (.4, '#3a2214'), (1, '#1e1008')], 0, 0, 1, 1)))
    out.append(ellipse(64, 96, 56, 7, art.lin([(0, '#7a5034'), (1, '#4a2c18')])))
    dome = [(14, 94)] + [polar(64, 94, 50, a) for a in range(180, 361, 8)][1:-1] + [(114, 94)]
    dome = [polar(64, 94, 50, a) for a in range(180, 361, 6)]
    out.append(path(poly_d(dome), art.ball(GOLD, .36, .3, .82)))
    out.append(ellipse(64, 94, 50, 5, art.lin([(0, '#c88a0a'), (1, '#8a5a06')])))
    out.append(glass(art, dome, '#fff2a0', hl=.55, dots=1.2))
    out.append(path(capsule_d((64, 44), (64, 34), 3), art.tube(CHROME, 0, 0, 1, 0)))
    out.append(ellipse(64, 32, 9, 4, art.ball(CHROME, .35, .3, .8)))
    return out


def luggage(art):
    """🧳 a suitcase: the hard orange shell with rounded corners and ribs, the handle on top, two straps, wheels."""
    orange = dict(hi='#ffd8a0', light='#ffa24a', base='#f07a1e', shade='#c8580e', deep='#8a3a06', bounce='#d0601a')
    out = [contact_shadow(art, 64, 120, 46, 5, .3)]
    out.append(path(f'M50 30V20a6 6 0 0 1 6-6h16a6 6 0 0 1 6 6v10h-6V20.5H56V30Z', art.lin([(0, '#5a606a'), (1, '#1e2228')])))
    case = rrect_pts(18, 28, 92, 84, 12)
    out.append(path(poly_d(case), art.ball(orange, .36, .28, .85)))
    for x in (40, 88):
        out.append(path(poly_d(rrect_pts(x - 4, 28, 8, 84, 1)), art.lin([(0, '#8a5a3a'), (1, '#4a2a14')], 0, 0, 1, 0)))
        out.append(path(poly_d(rrect_pts(x - 5, 66, 10, 8, 1.5)), art.ball(GOLD)))
    out += crease(art, [(22, 70), (64, 70.5), (106, 70)], 1.6, orange['deep'], .3)
    out.append(glass(art, case, '#ffc07a', hl=.5, dots=1))
    for x in (30, 98):
        out += small_wheel(art, x, 114, 5.5)
    return out


DRAW = {
    '2708': airliner_top,
    '1f6e9': small_plane,
    '1f6eb': departure,
    '1f6ec': arrival,
    '1fa82': parachute,
    '1f4ba': seat,
    '1f681': helicopter,
    '1f69f': suspension_railway,
    '1f6a0': mountain_cableway,
    '1f6a1': aerial_tramway,
    '1f6f0': satellite,
    '1f6f8': flying_saucer,
    '1f6ce': bellhop_bell,
    '1f9f3': luggage,
}
