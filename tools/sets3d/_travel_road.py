"""SavEmojis Color 3D (style B) — things of the road and the rail: bus stop, motorway, railway track, oil drum, fuel
pump, wheel, police light, traffic lights, stop sign, construction barrier."""

from sets3d._travel_k import *  # noqa: F401,F403

POLE = dict(hi='#ffffff', light='#e6eaf0', base='#b4bcc8', shade='#7e8896', deep='#4e5664', bounce='#8e98a6')


def pole(art, x, y0, y1, w=3.4):
    return path(capsule_d((x, y0), (x, y1), w), art.tube(POLE, x - w, 0, x + w, 0, user=True))


def bus_stop(art):
    """🚏 a bus stop: the pole with the round sign showing a bus, the timetable box below it."""
    out = [contact_shadow(art, 66, 120, 24, 4, .3)]
    out.append(pole(art, 64, 40, 120))
    out.append(path(poly_d(rrect_pts(46, 120, 36, 4, 2)), '#6a7280', .6))
    # the timetable, held to the pole by two clamps
    for y in (77, 93):
        out.append(path(poly_d(rrect_pts(59, y, 13, 4, 1.6)), art.tube(METAL, 0, y, 0, y + 4, user=True)))
    out.append(path(poly_d(rrect_pts(68, 72, 22, 28, 3)), art.lin([(0, '#5a9aff'), (1, '#1a4ab8')], 0, 0, 1, 1)))
    out.append(path(poly_d(rrect_pts(71, 75, 16, 22, 2)), art.lin([(0, '#ffffff'), (1, '#d6dce6')], 0, 0, 1, 1)))
    out.append(path(''.join(poly_d(rrect_pts(73.5, 79 + i * 5, 11 - (i % 2) * 4, 2, 1)) for i in range(4)), '#8a96aa'))
    # the sign: a green disc with a white rim and a little white bus
    cx, cy, R = 64, 34, 31
    out.append(circle(cx + 1.5, cy + 2.5, R, '#14301e', .25))
    out.append(circle(cx, cy, R, art.ball(m_of('#ffffff'), .35, .3, .8)))
    out.append(circle(cx, cy, R - 4.5, art.ball(m_of('#12a04a'), .38, .32, .78)))
    bus = rounded_pts([(45, 19), (83, 19), (83, 44), (45, 44)], 5, 3)
    out.append(path(poly_d(bus), '#ffffff'))
    out.append(path(poly_d(rrect_pts(49, 23, 13.5, 10, 1.6)) + poly_d(rrect_pts(66, 23, 13.5, 10, 1.6)), '#12a04a'))
    out.append(path(poly_d(rrect_pts(48, 37.5, 5, 3, 1)) + poly_d(rrect_pts(75, 37.5, 5, 3, 1)), '#ffd23a'))
    for x in (53, 75):
        out.append(circle(x, 45, 4.4, '#ffffff'))
        out.append(circle(x, 45, 2, '#12a04a'))
    out.append(glass(art, circle_pts(cx, cy, R), '#ffffff', element=lambda f: circle(cx, cy, R, f), hl=.5, dots=1))
    return out


def motorway(art):
    """🛣️ a motorway running away to the horizon between green verges: the dark asphalt, white edge lines, the
    dashed lanes, under a blue sky."""
    pts, sky = tile(art, ['#6fc0ff', '#bfe6ff', '#e8f6ff'], None)
    out = [sky]
    hor = 50
    fields = clip([(4, hor), (124, hor), (124, 124), (4, 124)], pts)
    out.append(path(poly_d(fields), art.lin([(0, '#8ad45a'), (1, '#3a9a3a')], 0, hor, 0, 124, user=True)))
    out.append(path(poly_d(clip(smooth_pts([(4, hor + 2), (30, hor - 8), (60, hor - 2), (92, hor - 10), (124, hor - 2), (124, hor + 4),
                                            (4, hor + 4)], 4), pts)), art.lin([(0, '#6aa8d0'), (1, '#9ac8e0')])))
    road = clip([(58, hor), (70, hor), (124, 112), (124, 124), (4, 124), (4, 112)], pts)
    out.append(path(poly_d(road), art.lin([(0, '#7a828e'), (1, '#3a3f48')], 0, hor, 0, 124, user=True)))
    for a, b in (((59.5, hor), (8, 120)), ((68.5, hor), (120, 120))):
        out.append(path(poly_d(clip([a, (a[0] + 1, a[1]), (b[0] + 4, b[1]), b], pts)), '#ffffff', .95))
    # the dashes, longer as they come nearer
    for t0, t1 in ((.06, .12), (.2, .32), (.44, .64), (.78, 1.08)):
        y0, y1 = hor + (124 - hor) * t0, hor + (124 - hor) * t1
        w0, w1 = .6 + 5 * t0, .6 + 5 * t1
        out.append(path(poly_d(clip([(64 - w0 / 2, y0), (64 + w0 / 2, y0), (64 + w1 / 2, y1), (64 - w1 / 2, y1)], pts)), '#ffffff'))
    out += tile_coat(art, pts)
    return out


def railway_track(art):
    """🛤️ a railway track running away to the horizon: two steel rails on wooden sleepers, the ballast, green
    fields, the sky."""
    pts, sky = tile(art, ['#6fc0ff', '#bfe6ff', '#e8f6ff'], None)
    out = [sky]
    hor = 50
    out.append(path(poly_d(clip([(4, hor), (124, hor), (124, 124), (4, 124)], pts)), art.lin([(0, '#8ad45a'), (1, '#3a9a3a')], 0, hor, 0, 124, user=True)))
    out.append(path(poly_d(clip(smooth_pts([(4, hor + 2), (30, hor - 8), (60, hor - 2), (92, hor - 10), (124, hor - 2), (124, hor + 4),
                                            (4, hor + 4)], 4), pts)), art.lin([(0, '#6aa8d0'), (1, '#9ac8e0')])))
    bed = clip([(58, hor), (70, hor), (124, 124), (4, 124)], pts)
    out.append(path(poly_d(bed), art.lin([(0, '#b8aa98'), (1, '#7a6a58')], 0, hor, 0, 124, user=True)))
    # sleepers (closer and bigger towards us)
    for i in range(9):
        t = (i / 8) ** 1.7
        y = hor + 2 + (124 - hor) * t
        h = 1 + 7 * t
        half = 6 + 52 * t
        out.append(path(poly_d(clip([(64 - half, y), (64 + half, y), (64 + half * 1.04, y + h), (64 - half * 1.04, y + h)], pts)),
                        art.lin([(0, '#a8784a'), (1, '#6a4422')])))
    for side in (-1, 1):
        a = (64 + side * 3, hor)
        b = (64 + side * 38, 124)
        out.append(path(poly_d(clip([a, (a[0] + .8 * side, a[1]), (b[0] + 5 * side, b[1]), b], pts)),
                        art.lin([(0, '#ffffff'), (.5, '#c9ced6'), (1, '#6e7684')], 0, 0, 1, 0)))
    out += tile_coat(art, pts)
    return out


def oil_drum(art):
    """🛢️ a steel oil drum seen a little from above: a blue cylinder with two rolling hoops, the top with its
    rim and two caps."""
    blue = dict(hi='#bfe0ff', light='#6fb2ff', base='#2f7fe6', shade='#1d5fc0', deep='#123f8a', bounce='#2a6ad0')
    out = [contact_shadow(art, 66, 120, 42, 6, .3)]
    x0, x1, yt, yb, ry = 24, 104, 20, 112, 10
    cx = (x0 + x1) / 2
    w = (x1 - x0) / 2
    side = [(x0, yt)] + ellipse_pts(cx, yb, w, ry, 24, a0=180, a1=0)[::-1][::-1] + [(x1, yt)]
    side = [(x0, yt)] + [(cx - w * math.cos(math.radians(a)), yb + ry * math.sin(math.radians(a))) for a in range(0, 181, 10)] + [(x1, yt)]
    out.append(path(poly_d(side), art.tube(blue, x0, 0, x1, 0, user=True)))
    for y in (50, 82):
        band = [(cx - w * math.cos(math.radians(a)), y + ry * math.sin(math.radians(a))) for a in range(0, 181, 15)]
        out += crease(art, band[::3] + [band[-1]], 3.2, blue['deep'], .5)
        out += crease(art, [(p[0], p[1] - 3) for p in band[::3] + [band[-1]]], 2, '#ffffff', .35, soft=False)
    out.append(glass(art, side, '#9cd0ff', hl=.45, dots=1, edge=.3))
    out.append(ellipse(cx, yt, w, ry, art.lin([(0, blue['shade']), (1, blue['light'])])))
    out.append(ellipse(cx, yt + .8, w - 4, ry - 3, art.lin([(0, blue['deep']), (1, blue['base'])])))
    for x, r in ((cx - 18, 4.2), (cx + 20, 2.8)):
        out.append(ellipse(x, yt + 1, r, r * .45, art.lin([(0, '#ffffff'), (1, '#8a929e')])))
    return out


def fuel_pump(art):
    """⛽ a fuel pump: the red cabinet with its display, the nozzle in its holster and the black hose curling down."""
    red = dict(hi='#ffb0a8', light='#ff6a5e', base='#e8303a', shade='#b01826', deep='#760c18', bounce='#c42634')
    out = [contact_shadow(art, 60, 120, 44, 5, .3)]
    # hose and nozzle on the right side
    hose = [(86, 60), (104, 62), (112, 80), (108, 100), (96, 110), (86, 106)]
    out.append(path(poly_d(strip_pts(smooth_pts(hose, 6, closed=False), 7)), art.lin([(0, '#5a606a'), (1, '#14171c')], 0, 0, 1, 0)))
    # the nozzle hanging in its holster on the side: grip, trigger guard, spout
    noz = rounded_pts([(88, 34), (104, 30), (110, 34), (110, 62), (100, 64), (98, 44), (88, 44)], 2.5, 3)
    out.append(path(poly_d(noz), art.lin([(0, '#6a707a'), (.4, '#3a3f48'), (1, '#121418')], 88, 0, 110, 0, user=True)))
    out.append(path(poly_d(strip_pts([(90, 32), (90, 22), (84, 18)], 3.4, 2.6)), art.tube(CHROME, 0, 0, 1, 0)))
    out.append(path(poly_d(rounded_pts([(86, 46), (96, 46), (96, 52), (86, 52)], 2, 3)), '#16181c'))
    cab = rrect_pts(18, 12, 70, 104, 8)
    out.append(path(poly_d(cab), art.lin([(0, red['light']), (.3, red['base']), (1, red['shade'])], 0, 0, 1, 0)))
    out.append(glass(art, cab, '#ff9a8a', hl=.5, dots=1))
    out.append(path(poly_d(rrect_pts(26, 22, 54, 30, 4)), '#1e2228'))
    out.append(path(poly_d(rrect_pts(29, 25, 48, 24, 3)), art.lin([(0, '#bff0ff'), (1, '#4ab4e8')], 0, 0, 1, 1)))
    out.append(path(poly_d(rrect_pts(34, 30, 30, 5, 1)) + poly_d(rrect_pts(34, 39, 20, 5, 1)), '#1a4a6a', .7))
    out.append(path(poly_d(rrect_pts(28, 60, 50, 40, 5)), art.lin([(0, '#ffffff'), (1, '#d6dce6')], 0, 0, 1, 1)))
    out += drop(art, 53, 82, 16, dict(hi='#ffe0d8', light='#ff8a7a', base='#e8303a', shade='#b01826', deep='#760c18', bounce='#c42634'))
    out.append(path(poly_d(rrect_pts(14, 110, 78, 8, 3)), art.lin([(0, '#6a7280'), (1, '#2a2e36')])))
    return out


def tyre_wheel(art):
    """🛞 a wheel seen from the side: the thick tyre with the blocks of its tread, the alloy rim with five spokes,
    the hub with its nuts."""
    cx, cy, R = 64, 64, 56
    out = [contact_shadow(art, 66, 122, 40, 4, .25)]
    tread = []
    for i in range(24):
        a = i * 15
        tread += [polar(cx, cy, R - 2, a - 7.5), polar(cx, cy, R, a - 5), polar(cx, cy, R, a + 3), polar(cx, cy, R - 2, a + 5)]
    out.append(path(poly_d(tread), art.rad([(0, '#6a6f78'), (.7, '#2e3138'), (.9, '#16181c'), (1, '#2a2d33')], .4, .35, .62)))
    out.append(circle(cx, cy, R * .72, art.rad([(0, '#1a1c20'), (1, '#3a3d44')], .55, .6, .55)))
    rr = R * .62
    out.append(circle(cx, cy, rr, art.rad([(0, '#ffffff'), (.5, '#c9ced6'), (.85, '#7a828e'), (1, '#4a525e')], .4, .35, .65)))
    d = ''
    for k in range(5):
        a = k * 72 - 90
        d += smooth_d([polar(cx, cy, rr * .32, a + 30), polar(cx, cy, rr * .88, a + 20), polar(cx, cy, rr * .88, a + 52),
                       polar(cx, cy, rr * .32, a + 42)], k=.5)
    out.append(path(d, art.rad([(0, '#3a3f48'), (1, '#14171c')])))
    out.append(circle(cx, cy, rr * .3, art.ball(CHROME)))
    for k in range(5):
        x, y = polar(cx, cy, rr * .18, k * 72 - 90)
        out.append(circle(x, y, 1.8, '#5a626e'))
    out.append(glass(art, circle_pts(cx, cy, R), '#9aa2ae', element=lambda f: circle(cx, cy, R, f), hl=.3, dots=.8, edge=.3))
    return out


def police_light(art):
    """🚨 a rotating police light: the red glass dome glowing, the beams thrown to both sides, the black base."""
    out = mark('glow', [glow(art, 64, 60, 62, '#ff4a4a', .35)])
    for s in (-1, 1):
        beam = [(64 + s * 20, 56), (64 + s * 62, 30), (64 + s * 62, 84), (64 + s * 20, 70)]
        out += mark('beam', [path(poly_d(beam), art.lin([(0, '#ff6a6a', .55), (1, '#ff6a6a', 0)], 64 + s * 20, 0, 64 + s * 62, 0, user=True))],
                    x=64 + s * 20, y=63, side=s)
    out.append(contact_shadow(art, 64, 116, 46, 5, .3))
    out.append(path(poly_d(rounded_pts([(20, 92), (108, 92), (112, 112), (16, 112)], 4, 4)), art.lin([(0, '#5a606a'), (.5, '#2a2e36'), (1, '#14171c')], 0, 0, 1, 1)))
    dome = [(30, 92)] + [polar(64, 72, 34, a) for a in range(180, 361, 10)] + [(98, 92)]
    red = dict(hi='#ffd0c8', light='#ff7a6a', base='#f0303a', shade='#c01826', deep='#800c18', bounce='#d02a34')
    out.append(path(poly_d(dome), art.ball(red, .4, .3, .8)))
    out.append(ellipse(64, 66, 16, 12, art.fade('#ffffff', .55)))
    out.append(glass(art, dome, '#ffb0a8', hl=.55, dots=1.2))
    out.append(rect(26, 88, 76, 6, 2, art.tube(CHROME, 0, 0, 0, 1)))
    return out


def traffic_light(art, vertical=True):
    """🚦 / 🚥 a traffic light: the dark housing with a visor over each lamp; vertical: red lit at the top;
    horizontal: green lit at the right."""
    on = dict(red=('#ffd0c8', '#ff3a2a', '#a8100a'), amber=('#fff0b0', '#ffb01a', '#a86006'), green=('#d8ffc8', '#3ad04a', '#0a7a1a'))
    off = dict(red=('#b05a52', '#7a2a24', '#3a0e0a'), amber=('#b08a3a', '#7a5a16', '#3a2a08'), green=('#4a8a4a', '#24522a', '#0c2a10'))
    lit = 'red' if vertical else 'green'
    out = []
    if vertical:
        out.append(contact_shadow(art, 66, 122, 26, 4, .3))
        out.append(pole(art, 64, 100, 122, 4))
        box = rrect_pts(34, 2, 60, 102, 16)
        centres = [(64, 20, 'red'), (64, 53, 'amber'), (64, 86, 'green')]
    else:
        box = rrect_pts(4, 36, 120, 56, 16)
        centres = [(25, 64, 'red'), (64, 64, 'amber'), (103, 64, 'green')]
    out.append(path(poly_d(box), art.lin([(0, '#5a606a'), (.4, '#3a3f48'), (1, '#16181c')], 0, 0, 1, 1)))
    out.append(glass(art, box, '#9aa2ae', hl=.4, dots=0, edge=.2))
    for x, y, c in centres:
        col = on[c] if c == lit else off[c]
        if c == lit:
            out.append(glow(art, x, y, 30, col[1], .6))
        out.append(circle(x, y + 1, 14.5, '#0a0c10'))
        out.append(circle(x, y, 13, art.rad([(0, col[0]), (.45, col[1]), (1, col[2])], .4, .38, .62)))
        out.append(glint(x - 4.6, y - 5.2, 2.6 if c == lit else 1.4, .9 if c == lit else .4))
        # the visor: a dark hood over the top of the lamp
        visor = [polar(x, y, 16.5, a) for a in range(200, 341, 14)] + [polar(x, y, 14, a) for a in range(340, 199, -14)]
        out.append(path(poly_d(visor), art.lin([(0, '#4a505a'), (1, '#16181c')])))
    if vertical:            # a little smaller, so the lit lamp's glow stays inside the tile
        return [group(out, 'translate(6.4 12.4) scale(.9)')]
    return out


def stop_word(x0, top, w, h, t, gap):
    """The word STOP as four filled letter shapes (path data; O and P carry their counters, filled even-odd): bold
    condensed sans, each letter w wide and h tall with stroke t, gap between letters."""
    bot = top + h
    out = []

    def outline(c):                       # a centre line made into a band of width t
        L, R = [], []
        for k, (x, y) in enumerate(c):
            ax, ay = c[max(k - 1, 0)]
            bx, by = c[min(k + 1, len(c) - 1)]
            dx, dy = bx - ax, by - ay
            n = math.hypot(dx, dy) or 1
            nx, ny = -dy / n * t / 2, dx / n * t / 2
            L.append((x + nx, y + ny))
            R.append((x - nx, y - ny))
        return L + R[::-1]
    # S: two even bowls on one spine
    xc = x0 + w / 2
    rx, ry = (w - t) / 2, (h / 2 - t / 2) / 2
    yt, yb = top + t / 2 + ry, bot - t / 2 - ry
    c = [(xc + rx * math.cos(math.radians(a)), yt - ry * math.sin(math.radians(a))) for a in range(28, 271, 9)]
    c += [(xc + rx * math.cos(math.radians(a)), yb - ry * math.sin(math.radians(a))) for a in range(81, -209, -9)]
    out.append(poly_d(outline(c)))
    # T
    x = x0 + w + gap
    m = x + w / 2
    out.append(poly_d([(x, top), (x + w, top), (x + w, top + t), (m + t / 2, top + t), (m + t / 2, bot), (m - t / 2, bot),
                       (m - t / 2, top + t), (x, top + t)]))
    # O: a tall rounded oval with its counter
    x += w + gap
    out.append(poly_d(rrect_pts(x - .3, top - .4, w + .6, h + .8, (w + .6) / 2 * .98))
               + poly_d(rrect_pts(x + t, top + t, w - 2 * t, h - 2 * t, (w - 2 * t) / 2 * .98)[::-1]))
    # P: the stem and the bowl, with the bowl's counter
    x += w + gap
    rb = h * .3
    cx_ = x + w - rb
    outer = [(x, top), (cx_, top)] + [polar(cx_, top + rb, rb, a) for a in range(-90, 91, 10)] + [(x + t, top + 2 * rb), (x + t, bot), (x, bot)]
    inner = [(x + t, top + t), (cx_, top + t)] + [polar(cx_, top + rb, rb - t, a) for a in range(-90, 91, 15)] + [(x + t, top + 2 * rb - t)]
    out.append(poly_d(outer) + poly_d(inner))
    return out


def stop_sign(art):
    """🛑 a stop sign: the red octagon with its white border, STOP in white letters, on a short grey post."""
    out = [contact_shadow(art, 66, 124, 20, 3, .25), pole(art, 64, 100, 124, 4)]
    octa = lambda r, cx=64, cy=60: [polar(cx, cy, r, 22.5 + i * 45) for i in range(8)]
    red = dict(hi='#ffb0a8', light='#ff5a5a', base='#e02a36', shade='#b01826', deep='#760c18', bounce='#c42634')
    out.append(path(poly_d(rounded_pts([(x + 2, y + 3) for x, y in octa(58)], 6, 3)), '#3a0a10', .2))
    out.append(path(poly_d(rounded_pts(octa(58), 6, 3)), art.lin([(0, '#ffffff'), (1, '#cfd5de')], 0, 0, 1, 1)))
    inner = rounded_pts(octa(52), 5, 3)
    out.append(path(poly_d(inner), art.ball(red, .38, .3, .8)))
    # STOP: one word in a bold condensed sans, the four letters the same cap height and stroke, evenly spaced
    letters = stop_word(26.9, 46.0, 15.4, 28.0, 5.4, 4.2)
    white = art.lin([(0, '#ffffff'), (1, '#e2e6ec')], 0, 44, 0, 76, user=True)
    for d in letters:
        out.append(path(d, '#6a0a14', .28, transform='translate(.8 1.4)', evenodd=True))
    for d in letters:
        out.append(path(d, white, evenodd=True))
    out.append(glass(art, inner, '#ff9a8a', hl=.5, dots=0))
    return out


def construction(art):
    """🚧 a construction barrier: a board with orange and white diagonal stripes on two legs, a warning lamp on top."""
    out = [contact_shadow(art, 64, 120, 56, 5, .3)]
    for x in (26, 102):
        out.append(path(poly_d(rounded_pts([(x - 4, 40), (x + 4, 40), (x + 10, 118), (x - 10, 118)], 2, 3)),
                        art.lin([(0, '#f4f6f8'), (1, '#8a929e')], 0, 0, 1, 0)))
        out.append(path(poly_d(rrect_pts(x - 13, 112, 26, 7, 3)), art.lin([(0, '#5a606a'), (1, '#1e2228')])))
    for y0 in (46, 78):
        board = rrect_pts(8, y0, 112, 22, 4)
        out.append(path(poly_d(board), art.lin([(0, '#ffffff'), (1, '#d6dce4')], 0, 0, 0, 1)))
        for i in range(-1, 7):
            x = 8 + i * 20
            st = clip([(x, y0 + 22), (x + 10, y0 + 22), (x + 22, y0), (x + 12, y0)], board)
            if len(st) > 2:
                out.append(path(poly_d(st), art.lin([(0, '#ffa04a'), (1, '#e8600a')], 0, 0, 0, 1)))
        out.append(glass(art, board, '#ffffff', hl=.4, dots=0, edge=.2))
    out.append(glow(art, 64, 30, 22, '#ffb01a', .45))
    out.append(rect(56, 38, 16, 8, 2, art.lin([(0, '#5a606a'), (1, '#1e2228')])))
    out.append(path(poly_d([(54, 38)] + [polar(64, 30, 10, a) for a in range(180, 361, 15)] + [(74, 38)]),
                    art.ball(m_of('#ffb01a'), .4, .35, .8)))
    out.append(glint(60, 26, 2))
    return out


DRAW = {
    '1f68f': bus_stop,
    '1f6e3': motorway,
    '1f6e4': railway_track,
    '1f6e2': oil_drum,
    '26fd': fuel_pump,
    '1f6de': tyre_wheel,
    '1f6a8': police_light,
    '1f6a5': lambda art: traffic_light(art, False),
    '1f6a6': lambda art: traffic_light(art, True),
    '1f6d1': stop_sign,
    '1f6a7': construction,
}
