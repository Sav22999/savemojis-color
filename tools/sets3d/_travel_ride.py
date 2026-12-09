"""SavEmojis Color 3D (style B) — two- and three-wheelers and small rides seen from the side (facing right):
motorcycle, scooter, auto rickshaw, bicycle, kick scooter, skateboard, roller skate, wheelchairs."""

from sets3d._travel_k import *  # noqa: F401,F403


def tubes(art, segs, m, w, user_box=(0, 0, 128, 128)):
    """Several tubes joined into ONE path (one solid, one gradient): segs are ((x0, y0), (x1, y1)) pairs."""
    d = ''.join(capsule_d(a, b, w) for a, b in segs)
    x0, y0, x1, y1 = user_box
    return path(d, art.lin([(0, m['light']), (.3, m['hi']), (.6, m['base']), (1, m['shade'])], x0, y0, x1, y1, user=True))


def spoked_wheel(art, x, y, r, tyre_w=4, spokes=10, hub='#c9ced6', rim_c='#d8dde4'):
    """A thin bicycle-like wheel: a dark tyre ring, a light metal rim, faint spokes, the hub."""
    out = [path(f'M{num(x - r)} {num(y)}a{num(r)} {num(r)} 0 1 0 {num(2 * r)} 0a{num(r)} {num(r)} 0 1 0 {num(-2 * r)} 0Z'
                f'M{num(x - r + tyre_w)} {num(y)}a{num(r - tyre_w)} {num(r - tyre_w)} 0 1 1 {num(2 * (r - tyre_w))} 0'
                f'a{num(r - tyre_w)} {num(r - tyre_w)} 0 1 1 {num(-2 * (r - tyre_w))} 0Z',
                art.rad([(0, '#5a5f68'), (.8, '#2a2d33'), (.94, '#141518'), (1, '#2e3138')], .4, .35, .6), evenodd=True)]
    ri = r - tyre_w
    out.append(path(f'M{num(x - ri)} {num(y)}a{num(ri)} {num(ri)} 0 1 0 {num(2 * ri)} 0a{num(ri)} {num(ri)} 0 1 0 {num(-2 * ri)} 0Z'
                    f'M{num(x - ri + 2)} {num(y)}a{num(ri - 2)} {num(ri - 2)} 0 1 1 {num(2 * (ri - 2))} 0'
                    f'a{num(ri - 2)} {num(ri - 2)} 0 1 1 {num(-2 * (ri - 2))} 0Z',
                    art.lin([(0, '#ffffff'), (.5, rim_c), (1, '#7a828e')], 0, 0, 1, 1), evenodd=True))
    d = ''
    for k in range(spokes):
        a = k * 360 / spokes
        p = polar(x, y, ri - 1.5, a)
        q = polar(x, y, 2.5, a + 90)
        d += poly_d(strip_pts([q, p], 1.1))
    out += mark('spokes', [path(d, '#8a929e', .75), circle(x, y, 3.6, art.ball(CHROME))], cx=x, cy=y)
    return mark('wheel', out, cx=x, cy=y, r=r)


def motorcycle(art):
    """🏍️ a motorcycle (a classic standard bike, side view facing right): the glossy red teardrop tank on top, the long
    black seat behind it, the silver engine with its finned cylinders under the tank, the chrome exhaust sweeping
    back to the muffler, the rear shock and swingarm, the raked chrome fork, the round headlight, the handlebar,
    red mudguards over two spoked wheels."""
    red = dict(hi='#ffb8b0', light='#ff6a5e', base='#e02a34', shade='#a81624', deep='#6e0a16', bounce='#c02432')
    out = [contact_shadow(art, 64, 114, 60, 5, .35)]
    # wheels
    for x in (25, 103):
        out += spoked_wheel(art, x, 92, 21, 6, 10)
    # swingarm and rear shock, the frame backbone
    out.append(tubes(art, [((26, 92), (56, 86)), ((56, 86), (60, 64)), ((60, 62), (88, 48))], DARK, 2.6))
    out.append(path(capsule_d((30, 64), (27, 90), 2.4), art.tube(CHROME, 26, 0, 32, 0, user=True)))
    d = ''.join(poly_d(strip_pts([(31.6 - .1 * i * 4, 68 + i * 4), (28.4 - .1 * i * 4, 69 + i * 4)], .9)) for i in range(5))
    out.append(path(d, '#c8a020'))
    # the engine: crankcase below, two finned cylinders leaning forward
    case_ = rounded_pts([(52, 78), (84, 76), (86, 88), (80, 94), (56, 94), (50, 88)], 4, 3)
    out.append(path(poly_d(case_), art.lin([(0, '#d8dde4'), (.5, '#8a929e'), (1, '#4a505a')], 0, 76, 0, 94, user=True)))
    cyl = [(58, 60), (78, 58), (84, 78), (56, 80)]
    out.append(path(poly_d(rounded_pts(cyl, 2, 3)), art.lin([(0, '#f0f2f6'), (.4, '#b8bec8'), (1, '#5e6672')], 56, 0, 84, 0, user=True)))
    fins = ''
    for i in range(1, 6):
        t = i / 6
        y0, y1 = 60 - 2 * t + 20 * t, 0
        xl, xr = 58 + (56 - 58) * t, 78 + (84 - 78) * t
        yl, yr = 60 + 20 * t, 58 + 20 * t
        fins += poly_d(strip_pts([(xl, yl), (xr, yr)], .9))
    out.append(path(fins, '#3a404a', .55))
    out.append(circle(66, 86, 5, art.ball(CHROME)))
    # the exhaust: from the cylinder head down under the engine and back to the muffler
    pipe = smooth_pts([(84, 70), (88, 82), (82, 96), (64, 98), (46, 96)], 5, closed=False)
    out.append(path(poly_d(strip_pts(pipe, 3, 3)), art.tube(CHROME, 0, 94, 0, 101, user=True)))
    out.append(path(capsule_d((48, 96), (14, 86), 4.6, 3.6), art.tube(CHROME, 0, 84, 0, 100, user=True)))
    # the fork, the handlebar, the mirror
    out.append(tubes(art, [((88, 44), (103, 92))], CHROME, 3.2))
    out.append(path(capsule_d((88, 42), (76, 36), 2.2), art.tube(DARK, 0, 33, 0, 44, user=True)))
    out.append(path(capsule_d((80, 37.5), (74, 35), 3), art.tube(DARK, 0, 32, 0, 39, user=True)))
    out.append(path(capsule_d((86, 40), (84, 30), 1), '#5a626e'))
    out.append(ellipse(84, 28, 3.4, 2.2, art.ball(CHROME)))
    # rear mudguard + tail light, front mudguard
    out.append(path(band_d(25, 92, 26, 4.4, 195, 290), art.lin([(0, red['light']), (1, red['shade'])], 0, 0, 1, 1)))
    out.append(taillight(art, [(4, 74), (9, 71), (11, 76), (5, 78)]))
    out.append(path(band_d(103, 92, 25, 4, 215, 320), art.lin([(0, red['light']), (1, red['shade'])], 0, 0, 1, 1)))
    # side cover under the seat
    out.append(path(poly_d(rounded_pts([(36, 60), (56, 60), (54, 76), (40, 74)], 3, 3)), art.lin([(0, red['base']), (1, red['deep'])], 0, 0, 1, 1)))
    # the seat: long, padded, black
    seat = smooth_pts([(12, 62), (22, 56), (40, 53), (56, 52), (60, 57), (48, 61), (26, 64), (14, 66)], 5)
    out.append(path(poly_d(seat), art.lin([(0, '#6a707a'), (.4, '#2e3238'), (1, '#121418')], 0, 52, 0, 66, user=True)))
    # the tank: a big glossy teardrop, the rear tucked under the seat's nose
    tank = smooth_pts([(54, 54), (60, 44), (74, 38), (88, 40), (92, 46), (88, 56), (74, 62), (60, 62)], 6)
    out.append(path(poly_d(tank), art.ball(red, .45, .25, .85)))
    out.append(path(poly_d(strip_pts(smooth_pts([(60, 52), (72, 46), (88, 46)], 4, closed=False), 1.6, .6)), '#ffffff', .8))
    out.append(glass(art, tank, '#ff9a8a', hl=.55, dots=1))
    # the headlight: a chrome bucket with its lens facing forward
    out.append(circle(95, 50, 7.4, art.ball(CHROME)))
    out.append(ellipse(100.5, 50, 3, 6.4, art.rad([(0, '#ffffff'), (.6, '#fff2b0'), (1, '#c8a050')], .4, .4, .6)))
    return out


def scooter(art):
    """🛵 a motor scooter: the rounded rear cowl over the engine, the low floor, the curved leg shield up to the
    handlebar with its headlight, the seat, small wheels."""
    mint = '#4cc9a4'
    m = m_of(mint)
    out = [contact_shadow(art, 64, 114, 56, 5, .35)]
    for x in (32, 100):
        out += wheel(art, x, 98, 13, well=False, spokes=0)
    # the steering column
    out.append(path(capsule_d((92, 34), (100, 96), 3), art.tube(CHROME, 0, 0, 1, 0)))
    shape = [(10, 84), (12, 68), (24, 58), (44, 58), (56, 66), (58, 82), (82, 82), (86, 60), (88, 42), (96, 40), (100, 50), (98, 70),
             (96, 90), (60, 92), (14, 92)]
    pts = smooth_pts(shape, 6)
    out.append(path(poly_d(pts), art.ball(m, .38, .25, .85)))
    out.append(glass(art, pts, lighter(mint, .4), hl=.5, dots=1))
    out += crease(art, [(58, 68), (60, 80), (64, 84)], 1.6, deeper(mint, .4), .35)
    out.append(path(smooth_d([(18, 58), (28, 51), (50, 51), (56, 56), (44, 60), (22, 61)], k=.8), art.lin([(0, '#a86e4a'), (1, '#5a3418')])))
    # handlebar head and headlight
    out.append(path(poly_d(rounded_pts([(84, 30), (102, 30), (104, 38), (86, 40)], 3, 3)), art.ball(m, .35, .3, .8)))
    out.append(path(capsule_d((78, 30), (90, 31), 2), art.tube(DARK, 0, 0, 0, 1)))
    out.append(circle(102, 35, 4.5, art.rad([(0, '#ffffff'), (.6, '#fff2b0'), (1, '#c8a050')], .4, .4, .6)))
    out.append(taillight(art, [(9, 72), (13, 70), (13, 76), (9, 77)]))
    return out


def rickshaw(art):
    """🛺 an auto rickshaw: three wheels, the green body, the yellow canopy rounded over the open passenger cabin,
    the driver's windscreen at the front."""
    out = [contact_shadow(art, 64, 114, 58, 5, .35)]
    yellow = '#ffc21a'
    green = '#2fa84a'
    # the canopy: one rounded hood from the windscreen over to the back
    hood = smooth_pts([(10, 76), (8, 48), (14, 30), (30, 22), (80, 22), (98, 28), (104, 40), (98, 42), (84, 30), (30, 30), (18, 40),
                       (18, 76)], 6)
    out.append(path(poly_d(hood), art.lin([(0, '#fff2a0'), (.4, yellow), (1, '#d88a0a')], 0, 20, 0, 80, user=True)))
    # the open cabin: dark inside, the seat
    cab = rounded_pts([(18, 40), (30, 30), (84, 30), (90, 40), (90, 76), (18, 76)], [6, 3, 3, 3, 1, 1], 4)
    out.append(path(poly_d(cab), art.lin([(0, '#3a2e24'), (1, '#1a1410')], 0, 0, 1, 1)))
    out.append(path(poly_d(rrect_pts(24, 56, 34, 10, 4)), art.lin([(0, '#3a6aa8'), (1, '#1a3a6e')])))
    out.append(path(poly_d(rrect_pts(22, 40, 8, 26, 3)), art.lin([(0, '#3a6aa8'), (1, '#1a3a6e')])))
    # windscreen
    ws = rounded_pts([(90, 36), (98, 34), (106, 52), (92, 54)], 2, 3)
    out.append(path(poly_d(ws), sky_glass(art, 34, 54)))
    out.append(path(capsule_d((80, 50), (90, 46), 2), art.tube(DARK, 0, 0, 0, 1)))
    # the body
    shape = [(6, 92), (6, 74), (12, 72), (90, 72), (96, 56), (108, 54), (116, 62), (118, 92)]
    outline = arch_outline(rounded_pts(shape, 4, 4), 92, (30, 104), 14)
    out += body(art, outline, paint(art, green, 52, 100, horizon=.45), '#9af0a8', hl_shift=(0, 0))
    out.append(glass(art, hood, '#fff6a0', hl=.45, dots=1))
    out.append(headlight(art, [(110, 60), (116, 60), (117, 66), (111, 66)]))
    for x in (30, 104):
        out += wheel(art, x, 96, 12.5, well=False, spokes=0)
    return out


def bicycle(art):
    """🚲 a bicycle: the red diamond frame (top tube, down tube, seat tube, stays) as one solid, two thin spoked wheels,
    the black saddle and handlebar, the chain ring."""
    red = dict(hi='#ffb0a8', light='#ff6a5e', base='#e8303a', shade='#b01826', deep='#760c18', bounce='#c42634')
    out = [contact_shadow(art, 64, 116, 58, 4, .3)]
    for x in (28, 100):
        out += spoked_wheel(art, x, 90, 24, 4, 12)
    hub_r, hub_f, crank = (28, 90), (100, 90), (60, 90)
    seat, head_t, head_b = (52, 50), (88, 48), (90, 58)
    out.append(tubes(art, [(hub_r, crank), (hub_r, seat), (seat, crank), (crank, head_b), (seat, head_t), (head_t, head_b)], red, 3.2))
    out.append(path(capsule_d(head_t, hub_f, 2.6), art.tube(CHROME, 0, 0, 1, 0)))
    out.append(path(capsule_d((50, 50), (48, 42), 1.8), art.tube(CHROME, 0, 0, 1, 0)))
    out.append(path(smooth_d([(38, 41), (46, 38), (58, 39), (56, 43), (42, 44)], k=.8), art.lin([(0, '#5a606a'), (1, '#16181c')])))
    out.append(path(capsule_d((88, 48), (86, 38), 2), art.tube(CHROME, 0, 0, 1, 0)))
    out.append(path(smooth_d([(80, 38), (88, 36), (96, 37), (95, 40), (86, 40)], k=.7), art.tube(DARK, 0, 0, 0, 1)))
    out.append(circle(60, 90, 6.5, art.ball(CHROME)))
    out.append(path(capsule_d((60, 90), (66, 100), 1.8), art.tube(DARK, 0, 0, 1, 0)))
    out.append(glass(art, [(28, 90), (52, 50), (88, 48), (90, 58), (60, 90)], '#ff9a8a', hl=.3, dots=0, edge=0))
    return out


def kick_scooter(art):
    """🛴 a kick scooter: the long low deck with its grip, the tilted stem to the T handlebar, two small wheels."""
    blue = m_of('#2f7fe6')
    out = [contact_shadow(art, 64, 114, 54, 4, .3)]
    out.append(path(capsule_d((88, 24), (104, 96), 4), art.tube(blue, 0, 0, 1, 0)))
    out.append(path(capsule_d((80, 22), (98, 20), 3.6), art.tube(DARK, 0, 0, 0, 1)))
    out.append(path(capsule_d((78, 22), (84, 21.5), 4.2), art.lin([(0, '#5a606a'), (1, '#16181c')])))
    deck = rounded_pts([(16, 90), (98, 90), (100, 97), (18, 98)], 3, 4)
    out.append(path(poly_d(deck), art.lin([(0, '#c9ced6'), (1, '#6e7684')], 0, 0, 0, 1)))
    out.append(path(poly_d(rounded_pts([(20, 88), (94, 88), (96, 91), (20, 91)], 1.5, 3)), '#2a2e36'))
    out.append(path(capsule_d((14, 92), (26, 92), 3), art.tube(DARK, 0, 0, 0, 1)))
    for x in (22, 104):
        out += small_wheel(art, x, 102, 10, '#ffd21e')
    return out


def skateboard(art):
    """🛹 a skateboard from the side, a little from above: the long deck (its grip-taped top and its pink edge) with
    both kicktails curving up, the metal trucks beneath it, the four wheels (the far ones peeking out behind)."""
    out = [contact_shadow(art, 64, 106, 56, 5, .3)]
    t = 'rotate(-10 64 72)'
    parts = []
    whl = lambda x, y, r, far=False: [
        circle(x, y, r, art.rad([(0, '#fff6a0'), (.6, '#ffc21a'), (1, '#c88a0a')], .4, .35, .65) if not far else '#c88a0a'),
        circle(x, y, r * .38, art.ball(CHROME) if not far else '#8a929e')]
    for x in (30, 98):
        parts += whl(x + 6, 87, 8, True)
    for x in (30, 98):
        parts.append(path(poly_d(rounded_pts([(x - 6, 74), (x + 10, 74), (x + 7, 86), (x - 3, 86)], 2, 3)), art.tube(CHROME, 0, 0, 1, 0)))
    m = dict(hi='#ffc0d8', light='#ff7aa8', base='#e8407a', shade='#b82058', deep='#7a0c38', bounce='#c42a62')
    top = smooth_pts([(4, 54), (10, 62), (24, 68), (104, 68), (118, 62), (124, 54), (126, 58), (120, 68), (104, 72), (24, 72), (8, 68), (2, 58)], 6)
    edge = smooth_pts([(2, 58), (8, 68), (24, 72), (104, 72), (120, 68), (126, 58), (126, 63), (120, 74), (104, 79), (24, 79), (8, 74),
                       (2, 63)], 6)
    parts.append(path(poly_d(edge), art.lin([(0, m['light']), (.5, m['base']), (1, m['shade'])], 0, 70, 0, 80, user=True)))
    parts.append(path(poly_d(top), art.lin([(0, '#5a606a'), (1, '#2a2e36')], 0, 54, 0, 72, user=True)))
    parts.append(glass(art, edge, '#ffb0c8', hl=.4, dots=0, edge=.2))
    for x in (30, 98):
        parts += whl(x, 90, 9.5)
    out.append(group(parts, t))
    return out


def roller_skate(art):
    """🛼 a retro roller skate: the high red boot with white laces, the sole on its plate, four wheels in two
    pairs, the toe stop."""
    red = dict(hi='#ffc0c8', light='#ff7a8a', base='#ec3a52', shade='#c01a36', deep='#860a22', bounce='#c42640')
    out = [contact_shadow(art, 64, 120, 54, 5, .3)]
    boot = smooth_pts([(28, 10), (60, 8), (64, 30), (70, 52), (96, 62), (116, 72), (118, 88), (24, 88), (22, 60), (26, 30)], 6)
    out.append(path(poly_d(boot), art.ball(red, .35, .25, .85)))
    out.append(path(poly_d(rounded_pts([(24, 6), (62, 4), (63, 12), (25, 14)], 3, 3)), art.lin([(0, '#ffffff'), (1, '#d6dce4')])))
    out += crease(art, [(64, 40), (74, 56), (96, 64)], 2, red['deep'], .3)
    # crossed laces between two lines of eyelets along the front of the boot
    L = [(52 + i * 3, 20 + i * 7.5) for i in range(5)]
    R = [(64 + i * 3, 18 + i * 7.5) for i in range(5)]
    d = ''
    for i in range(4):
        d += poly_d(strip_pts([L[i], R[i + 1]], 2)) + poly_d(strip_pts([R[i], L[i + 1]], 2))
    out.append(path(d, '#ffffff'))
    for x, y in L + R:
        out.append(circle(x, y, 1.6, art.ball(CHROME)))
    out.append(glass(art, boot, '#ff9aaa', hl=.5, dots=1))
    out.append(path(poly_d(rrect_pts(20, 86, 100, 8, 3)), art.lin([(0, '#f4f0ea'), (1, '#b8b0a4')])))
    out.append(path(poly_d(rrect_pts(26, 94, 86, 5, 2)), art.tube(CHROME, 0, 0, 0, 1)))
    # the toe stop: a rubber stopper under the toe, screwed to the front of the plate
    out.append(path(poly_d(rrect_pts(108, 94, 6, 6, 1)), art.tube(CHROME, 0, 0, 0, 1)))
    out.append(path(poly_d(rounded_pts([(106, 98), (118, 98), (120, 108), (108, 110)], [2, 2, 4, 4], 3)), art.lin([(0, '#ffd0d8'), (1, '#c84a5e')], 0, 0, 1, 1)))
    for x in (34, 54, 82, 102):
        out.append(circle(x, 106, 9, art.rad([(0, '#fff6a0'), (.6, '#ffc21a'), (1, '#c88a0a')], .4, .35, .65)))
        out.append(circle(x, 106, 3, art.ball(CHROME)))
    return out


def wheelchair(art, motor=False):
    """🦽 a manual wheelchair: the big rear wheel with its push rim, the seat and back, the push handle, the small
    caster and the footrest. 🦼 a power chair: a padded seat with armrests and the joystick, a deep base with the
    battery, small wheels."""
    out = [contact_shadow(art, 64, 118, 56, 5, .3)]
    blue = m_of('#2f7fe6')
    if not motor:
        # the frame: push-handle post, seat rail, the front post down to the footplate, the caster fork, armrest
        out.append(tubes(art, [((30, 18), (38, 64)), ((38, 64), (94, 64)), ((88, 64), (100, 100)), ((100, 100), (114, 102)),
                               ((84, 66), (98, 102)), ((40, 46), (42, 62)), ((70, 46), (72, 62))], CHROME, 2.4))
        out.append(path(capsule_d((20, 18), (31, 18), 3.4), art.tube(DARK, 0, 14, 0, 22, user=True)))
        # the backrest and the seat cushion, padded
        out.append(path(poly_d(rounded_pts([(31, 24), (42, 22), (49, 60), (38, 62)], 3, 3)), art.tube(blue, 31, 0, 49, 0, user=True)))
        out.append(path(poly_d(rounded_pts([(38, 54), (96, 54), (98, 64), (38, 64)], 4, 3)), art.lin([(0, lighter('#2f7fe6', .4)), (.5, '#2f7fe6'), (1, deeper('#2f7fe6', .35))], 0, 54, 0, 64, user=True)))
        out.append(path(capsule_d((38, 45), (74, 45), 3.2), art.tube(DARK, 0, 41, 0, 49, user=True)))
        # the big rear wheel with its push rim, in front of the seat; the small caster at the front
        out += spoked_wheel(art, 48, 84, 30, 5, 12)
        out.append(path(f'M22 84a26 26 0 1 0 52 0a26 26 0 1 0 -52 0ZM24.4 84a23.6 23.6 0 1 1 47.2 0a23.6 23.6 0 1 1 -47.2 0Z',
                        art.lin([(0, '#ffffff'), (1, '#7a828e')], 0, 0, 1, 1), evenodd=True))
        out += small_wheel(art, 100, 108, 6.5)
    else:
        out.append(path(poly_d(rrect_pts(26, 76, 76, 20, 5)), art.lin([(0, '#5a606a'), (1, '#1e2228')], 0, 0, 0, 1)))
        out.append(path(poly_d(rounded_pts([(30, 14), (44, 12), (50, 60), (36, 62)], 4, 3)), art.ball(blue, .35, .3, .8)))
        out.append(path(poly_d(rrect_pts(36, 56, 58, 14, 5)), art.ball(blue, .35, .3, .8)))
        out.append(path(poly_d(rrect_pts(40, 44, 50, 7, 3)), art.tube(DARK, 0, 0, 0, 1)))
        out.append(path(capsule_d((84, 44), (86, 34), 2), art.tube(DARK, 0, 0, 1, 0)))
        out.append(circle(86, 33, 3.4, art.ball(m_of('#e8343f'))))
        out.append(tubes(art, [((90, 70), (102, 100)), ((100, 100), (114, 100))], CHROME, 2.6))
        out += wheel(art, 42, 98, 16, well=False, spokes=0)
        out += small_wheel(art, 94, 108, 8)
        out += small_wheel(art, 22, 108, 7)
    return out


DRAW = {
    '1f3cd': motorcycle,
    '1f6f5': scooter,
    '1f6fa': rickshaw,
    '1f6b2': bicycle,
    '1f6f4': kick_scooter,
    '1f6f9': skateboard,
    '1f6fc': roller_skate,
    '1f9bd': lambda art: wheelchair(art, False),
    '1f9bc': lambda art: wheelchair(art, True),
}
