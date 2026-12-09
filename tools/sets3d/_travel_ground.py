"""SavEmojis Color 3D (style B) — road vehicles seen from the side (facing right, like the sample car 🚗) and
from the front (the oncoming ones). Each is drawn from the real vehicle: its body profile, its windows, the features
that tell it apart (the taxi sign, the light bar, the ladder, the trolley poles...)."""

from sets3d._travel_k import *  # noqa: F401,F403

WY = 96          # wheel centre line (the sample car)

CAR_BODY = [(11, 97), (7, 88), (7.5, 76), (13, 67), (28, 62.5), (41, 60.5), (50, 41), (60, 35.5), (81, 35.5), (93, 43),
            (104, 57.5), (117, 61.5), (122.5, 68), (123.5, 82), (121.5, 93), (115, 97), (112.5, 96.5), (110.5, 86), (104, 79),
            (96, 76.5), (88, 79), (82, 86), (79.5, 96.5), (48.5, 96.5), (46, 86), (40, 79), (32, 76.5), (24, 79), (18, 86),
            (15.5, 96.5)]


def car_windows(art, gf):
    """The sedan's glasshouse in side view: the rear side window, a thin B-pillar, the front side window, a thin
    A-pillar and the raked windscreen seen edge-on, with crisp corners (no rounded blobs)."""
    w1 = rounded_pts([(45.5, 59.5), (52.5, 44), (59.5, 39.8), (68.4, 39.8), (68.4, 59.5)], [1.5, 3, 3, 1, 1], 3)
    w2 = rounded_pts([(71.4, 59.5), (71.4, 39.8), (81, 39.8), (87.6, 43.4), (96.6, 59.5)], [1, 1, 3, 2, 1.5], 3)
    ws = rounded_pts([(90.4, 43.6), (93.4, 45.2), (103.4, 58.4), (99.8, 59.4)], 1, 2)
    out = [path(poly_d(w1), gf), path(poly_d(w2), gf), path(poly_d(ws), art.lin([(0, '#bfe0f8'), (1, '#2a5a8a')], 0, 0, 1, 1))]
    out.append(path(poly_d(clip([(54, 38), (60, 38), (50, 62), (44, 62)], w1)), WHITE, .3))
    out.append(path(poly_d(clip([(82, 38), (86, 38), (77, 62), (73, 62)], w2)), WHITE, .25))
    return out


def sedan(art, base, roof=None, band=None, light=None, glass_tint=None, shade=None):
    """The sample car's sedan body in another paint (taxi, police car): same profile, windows, trims and wheels.
    roof(out): things on the roof (drawn behind the body); band(out): markings on the doors."""
    out = [contact_shadow(art, 64, 112, 58, 6, .35)]
    if roof:
        out += roof
    for x in (32, 96):
        out.append(circle(x, 95, 17.5, art.rad([(0, '#0e0e10'), (1, '#2e2e34')])))
    out.append(path(smooth_d(CAR_BODY, k=.9), paint(art, base, 34, 104, light=light, shade=shade)))
    pts = smooth_pts(CAR_BODY, 6)
    if band:
        out += band
    out.append(glass(art, pts, glass_tint or lighter(base, .3), hl=.45, dots=1, hl_shift=(0, -8)))
    out += car_windows(art, sky_glass(art, 40, 62))
    dk = deeper(base, .55)
    out += crease(art, [(70.2, 60), (70.6, 76), (70.2, 93)], 1.3, dk, .6)
    out += crease(art, [(100, 62), (101.5, 74), (100, 84)], 1.2, dk, .45)
    out.append(path(smooth_d([(76, 68.4), (84, 67.8), (85, 69.6), (77, 70.4)], k=.7), art.lin([(0, '#ffffff'), (1, '#9aa2ae')])))
    out += crease(art, [(12, 70), (40, 65.5), (70, 64.5), (118, 67)], 2.4, '#ffffff', .5, soft=False)
    out.append(headlight(art, [(113, 66), (120, 66.5), (122.3, 72), (117, 74.5)]))
    out.append(taillight(art, [(8.4, 72), (13, 69.5), (14, 76), (8.6, 78)]))
    out.append(chrome_trim(art, [(7.5, 87), (16, 87.5), (16.5, 92.5), (9.5, 93)]))
    out.append(chrome_trim(art, [(112, 87.5), (123, 86), (122, 92.5), (113, 92.5)]))
    for x in (32, 96):
        out += wheel(art, x, 96, 14.5, well=False)
    return out


def taxi(art):
    """🚕 a yellow sedan with the big lit TAXI sign on its roof and a bold black-and-white checker band on the doors."""
    sign = [path(poly_d(rounded_pts([(54, 38), (57, 21), (85, 21), (88, 38)], [1, 4, 4, 1])),
                 art.lin([(0, '#fffbe0'), (.45, '#ffe066'), (1, '#e8a01a')])),
            path(poly_d(rounded_pts([(59, 26.5), (83, 26.5), (83, 33), (59, 33)], 1.4)), '#2a1e08', .9),
            path(''.join(poly_d(rrect_pts(61.5 + i * 5.6, 28, 3.6, 3.6, .6)) for i in range(4)), '#ffe066')]
    band = []
    d = ''
    for i in range(10):
        x = 14 + i * 10.4
        y = 75.5 - (i * .2)
        d += poly_d(rrect_pts(x, y, 5.2, 5.2, .6)) + poly_d(rrect_pts(x + 5.2, y + 5.2, 5.2, 5.2, .6))
    band.append(path(d, '#1e2026'))
    return sedan(art, '#ffc21a', roof=sign, band=band, light='#fff2a0', glass_tint='#fff09a', shade='#c86400')


def light_bar(art, x0, x1, y0, y1):
    """A roof light bar: a white housing with a big red lamp and a big blue lamp, both glowing."""
    xm = (x0 + x1) / 2
    h = y1 - y0
    return [glow(art, (x0 + xm) / 2, y0 + h * .5, h * 1.6, '#ff3a3a', .45), glow(art, (xm + x1) / 2, y0 + h * .5, h * 1.6, '#3a8aff', .45),
            path(poly_d(rounded_pts([(x0, y1), (x0 + 2, y0), (x1 - 2, y0), (x1, y1)], [1, 3, 3, 1])), art.lin([(0, '#ffffff'), (1, '#8a929e')])),
            path(poly_d(rrect_pts(x0 + 2.4, y0 + 1.4, xm - x0 - 3.4, h - 3, 2)), art.lin([(0, '#ffb0b0'), (.5, '#ff3a3a'), (1, '#b0101e')])),
            path(poly_d(rrect_pts(xm + 1, y0 + 1.4, x1 - xm - 3.4, h - 3, 2)), art.lin([(0, '#b0d4ff'), (.5, '#3a8aff'), (1, '#103aa8')])),
            ellipse((x0 + xm) / 2 - 1, y0 + h * .38, (xm - x0) * .28, h * .14, WHITE, .75),
            ellipse((xm + x1) / 2 - 1, y0 + h * .38, (x1 - xm) * .28, h * .14, WHITE, .75)]


def police_car(art):
    """🚓 a white police sedan: the big red-and-blue light bar glowing on the roof, bold blue doors with a white
    stripe and a gold star badge."""
    bar = light_bar(art, 50, 94, 25, 38)
    blue = art.lin([(0, '#3a7aff'), (1, '#123a9a')], 0, 64, 0, 92, user=True)
    door = clip(smooth_pts(CAR_BODY, 6), [(40, 64), (108, 64), (108, 92), (40, 92)])
    band = [path(poly_d(door), blue)] if len(door) > 2 else []
    band.append(path(poly_d(clip(door, [(0, 74), (128, 74), (128, 77), (0, 77)])), '#ffffff', .9))
    band.append(path(poly_d([polar(56, 84, 5.4 if i % 2 == 0 else 2.3, i * 36 - 90) for i in range(10)]), art.ball(GOLD)))
    return sedan(art, '#f2f4f7', roof=bar, band=band, light='#ffffff', glass_tint='#ffffff')


# ---------------------------------------------------------------- SUV, pickup

def suv(art):
    """🚙 a tall boxy sport utility vehicle: high roof with rails, three side windows, a spare wheel on the back."""
    base = '#1fa3a0'
    out = [contact_shadow(art, 64, 112, 60, 6, .35)]
    # the spare wheel on the rear door
    out.append(path(poly_d(rrect_pts(1, 52, 10, 30, 4)), art.tube(DARK, 0, 0, 1, 0)))
    top = [(9, 97), (6, 88), (6, 50), (8, 38), (14, 30), (24, 28), (90, 28), (96, 31), (106, 52), (116, 55), (122, 60),
           (124, 70), (124, 90), (120, 97)]
    outline = arch_outline(rounded_pts(top, 4, 4), 97, (32, 98), 18)
    for x in (32, 98):
        out.append(circle(x, 96, 17.5, art.rad([(0, '#0e0e10'), (1, '#2e2e34')])))
    out += body(art, outline, paint(art, base, 26, 104, horizon=.55), lighter(base, .35), hl_shift=(0, -10))
    # roof rails
    out.append(path(poly_d(rrect_pts(20, 23, 70, 3.4, 1.7)), art.lin([(0, '#6a7280'), (1, '#2a2e36')])))
    for x in (24, 84):
        out.append(rect(x, 24, 4, 5, 1, '#2a2e36'))
    # windows: rear, middle, front (the front one following the windshield slope)
    for pts in ([(12, 36), (16, 33), (36, 33), (36, 54), (12, 54)], [(41, 33), (64, 33), (64, 54), (41, 54)],
                [(69, 33), (89, 33), (100, 54), (69, 54)]):
        out += win_band(art, rounded_pts(pts, 2.5, 3), 33, 54)
    dk = deeper(base, .55)
    out += crease(art, [(66.5, 56), (67, 75), (66.5, 92)], 1.3, dk, .55)
    out += crease(art, [(38.5, 56), (39, 75), (38.5, 80)], 1.2, dk, .4)
    out += crease(art, [(8, 62), (60, 60.5), (114, 61)], 2.4, '#ffffff', .45, soft=False)
    out.append(path(poly_d(rrect_pts(70, 62, 9, 2.4, 1.2)), art.lin([(0, '#ffffff'), (1, '#9aa2ae')])))
    out.append(path(poly_d(rrect_pts(44, 62, 9, 2.4, 1.2)), art.lin([(0, '#ffffff'), (1, '#9aa2ae')])))
    out.append(headlight(art, [(114, 60), (122, 61), (123.5, 67), (116, 68)]))
    out.append(taillight(art, [(6.5, 60), (10, 59), (10.5, 70), (6.5, 70)]))
    out.append(path(poly_d(rrect_pts(5, 84, 120, 8, 4)), art.lin([(0, '#4a505a'), (1, '#1e2228')]), .9))
    for x in (32, 98):
        out += wheel(art, x, 96, 15, well=False)
    return out


def pickup(art):
    """🛻 a pickup truck: the cab with its windows, the open cargo bed behind it (its far wall seen inside)."""
    base = '#ff8a1e'
    out = [contact_shadow(art, 64, 112, 60, 6, .35)]
    top = [(8, 97), (5, 88), (5, 60), (8, 57), (58, 57), (60, 34), (64, 30), (88, 30), (93, 33), (103, 52), (116, 55), (122, 60),
           (124, 70), (124, 90), (120, 97)]
    outline = arch_outline(rounded_pts(top, 3, 4), 97, (30, 98), 18)
    for x in (30, 98):
        out.append(circle(x, 96, 17.5, art.rad([(0, '#0e0e10'), (1, '#2e2e34')])))
    out += body(art, outline, paint(art, base, 28, 104, horizon=.6), lighter(base, .35), hl_shift=(0, -2))
    # the bed: the inside of the far wall seen above the near rail, the rail cap catching the light
    out.append(path(poly_d([(8, 57), (58, 57), (58, 62), (8, 62)]), art.lin([(0, deeper(base, .5)), (1, deeper(base, .3))])))
    out.append(path(poly_d(rrect_pts(5, 55.5, 54, 3.2, 1.5)), art.lin([(0, lighter(base, .5)), (1, base)])))
    out += win_band(art, rounded_pts([(64, 35), (88, 35), (98, 54), (64, 54)], 2.5, 3), 35, 54)
    dk = deeper(base, .55)
    out += crease(art, [(61, 57), (61.5, 75), (61, 92)], 1.3, dk, .5)
    out += crease(art, [(100, 58), (101.5, 72), (100, 82)], 1.2, dk, .4)
    out.append(path(poly_d(rrect_pts(66, 61, 9, 2.4, 1.2)), art.lin([(0, '#ffffff'), (1, '#9aa2ae')])))
    out += crease(art, [(8, 66), (60, 65), (116, 64)], 2.4, '#ffffff', .45, soft=False)
    out.append(headlight(art, [(114, 60), (122, 61), (123.5, 67), (116, 68)]))
    out.append(taillight(art, [(5.5, 62), (9, 62), (9, 72), (5.5, 72)]))
    out.append(chrome_trim(art, [(4, 86), (14, 86), (14, 92), (5, 92)]))
    out.append(chrome_trim(art, [(112, 86), (125, 85), (124, 92), (113, 92)]))
    for x in (30, 98):
        out += wheel(art, x, 96, 15, well=False)
    return out


# ---------------------------------------------------------------- vans

def van_body(art, base, top, wheels=(30, 100), ar=17, horizon=.55, y0=24):
    out = [contact_shadow(art, 64, 112, 60, 6, .35)]
    outline = arch_outline(rounded_pts(top, 4, 4), 97, wheels, ar)
    for x in wheels:
        out.append(circle(x, 96, ar - .5, art.rad([(0, '#0e0e10'), (1, '#2e2e34')])))
    out += body(art, outline, flat_paint(art, base, y0, 104), lighter(base, .35), hl_shift=(0, -10))
    return out, outline


def minibus(art):
    """🚐 a minibus: one rounded box from the windscreen to the back, a band of passenger windows, the sliding door."""
    base = '#3fbf9a'
    top = [(8, 97), (5, 88), (5, 38), (9, 29), (18, 26), (92, 26), (100, 29), (113, 48), (122, 58), (124, 68), (124, 90),
           (120, 97)]
    out, outline = van_body(art, base, top)
    out.append(path(poly_d(clip(outline, [(0, 62), (128, 62), (128, 70), (0, 70)])), '#ffffff', .85))
    for pts in ([(11, 34), (16, 32), (36, 32), (36, 54), (11, 54)], [(41, 32), (64, 32), (64, 54), (41, 54)],
                [(69, 32), (92, 32), (92, 54), (69, 54)], [(96, 33), (99, 33), (110, 50), (110, 54), (96, 54)]):
        out += win_band(art, rounded_pts(pts, 2.5, 3), 32, 54)
    dk = deeper(base, .5)
    for x in (38.5, 66.5):
        out += crease(art, [(x, 30), (x + .4, 70), (x, 92)], 1.3, dk, .5)
    out.append(path(poly_d(rrect_pts(58, 72, 6, 2.4, 1.2)), art.lin([(0, '#ffffff'), (1, '#9aa2ae')])))
    out.append(headlight(art, [(115, 66), (122.5, 66), (123.5, 73), (116, 73)]))
    out.append(taillight(art, [(5.5, 58), (9, 58), (9, 72), (5.5, 72)]))
    out.append(path(poly_d(rrect_pts(4, 86, 121, 7, 3.5)), art.lin([(0, '#4a505a'), (1, '#1e2228')]), .9))
    for x in (30, 100):
        out += wheel(art, x, 96, 14.5, well=False)
    return out


def ambulance(art):
    """🚑 an ambulance: a white box van with the low cab in front, the red stripe and red cross, the roof lights."""
    base = '#f4f6f9'
    out = []
    # roof lights (behind the body line)
    out += light_bar(art, 56, 90, 13, 25)
    top = [(8, 97), (4, 88), (4, 28), (8, 23), (88, 23), (90, 26), (90, 36), (100, 38), (112, 54), (121, 58), (124, 68),
           (124, 90), (120, 97)]
    bout, outline = van_body(art, base, top, wheels=(30, 102))
    out = bout[:1] + out + bout[1:]
    out.append(path(poly_d(clip(outline, [(0, 76), (128, 76), (128, 84), (0, 84)])), art.lin([(0, '#ff5a5a'), (1, '#c81a28')])))
    # the red cross on the box
    red = art.lin([(0, '#ff5a5a'), (1, '#c81a28')], 0, 0, 1, 1)
    out.append(path(poly_d(rrect_pts(33, 28, 18, 44, 2.4)) + poly_d(rrect_pts(20, 41, 44, 18, 2.4)), red))
    out += win_band(art, rounded_pts([(93, 41), (99, 41), (110, 56), (93, 56)], 2.5, 3), 41, 56)
    out += crease(art, [(90.5, 40), (91, 70), (90.5, 92)], 1.3, '#6a7280', .45)
    out.append(headlight(art, [(116, 62), (122.5, 62), (123.5, 68), (117, 68)]))
    out.append(taillight(art, [(4.5, 32), (8, 32), (8, 44), (4.5, 44)]))
    out.append(path(poly_d(rrect_pts(3, 86, 122, 7, 3.5)), art.lin([(0, '#6a7280'), (1, '#2a2e36')]), .9))
    for x in (30, 102):
        out += wheel(art, x, 96, 14.5, well=False)
    return out


# ---------------------------------------------------------------- trucks

def fire_engine(art):
    """🚒 a fire engine: the long red body with chrome lockers, the cab in front with its red light, the silver
    ladder along the top."""
    base = '#e8262f'
    out = [contact_shadow(art, 64, 112, 62, 6, .35)]
    top = [(6, 97), (3, 88), (3, 46), (6, 42), (88, 42), (90, 30), (94, 27), (110, 27), (114, 31), (120, 50), (124, 56),
           (124, 90), (121, 97)]
    wheels = (24, 52, 104)
    outline = arch_outline(rounded_pts(top, 3, 4), 97, wheels, 15)
    for x in wheels:
        out.append(circle(x, 96, 14.5, art.rad([(0, '#0e0e10'), (1, '#2e2e34')])))
    out += body(art, outline, paint(art, base, 26, 104, horizon=.5), '#ff7a7a', hl_shift=(0, -4))
    # lockers: brushed metal shutters
    for x0, x1 in ((8, 40), (44, 84)):
        out.append(path(poly_d(rrect_pts(x0, 49, x1 - x0, 27, 2.5)), art.lin([(0, '#f4f6f9'), (.5, '#c9ced6'), (1, '#8a929e')], 0, 0, 1, 1)))
        out.append(path(''.join(poly_d(rrect_pts(x0 + 1.5, y, x1 - x0 - 3, 1.2, .6)) for y in (57, 64, 71)), '#6a7280', .45))
    # the cab window, the light, the ladder
    out += win_band(art, rounded_pts([(94, 33), (110, 33), (116, 50), (94, 50)], 2.5, 3), 33, 50)
    out.append(glow(art, 104, 22, 14, '#ff3a3a', .5))
    out.append(path(poly_d(rounded_pts([(94, 28), (96, 17), (112, 17), (114, 28)], [1, 3, 3, 1])), art.lin([(0, '#ffffff'), (1, '#8a929e')])))
    out.append(path(poly_d(rrect_pts(97, 18.4, 14, 8, 2.4)), art.lin([(0, '#ffb0b0'), (.5, '#ff3a3a'), (1, '#b0101e')])))
    out.append(ellipse(102, 21, 4, 1.4, WHITE, .75))
    out.append(path(poly_d(clip(outline, [(0, 79), (128, 79), (128, 84), (0, 84)])), art.lin([(0, '#ffffff'), (1, '#c9ced6')])))
    ladder = art.lin([(0, '#ffffff'), (.5, '#c9ced6'), (1, '#7a828e')], 0, 30, 0, 40, user=True)
    out.append(path(poly_d(rrect_pts(6, 31, 88, 3, 1.5)), ladder))
    out.append(path(poly_d(rrect_pts(6, 37, 88, 3, 1.5)), ladder))
    for i in range(9):
        out.append(rect(10 + i * 9.6, 33, 2, 5, .5, '#9aa2ae'))
    for x in (14, 80):
        out.append(rect(x, 39.5, 3, 3.5, .5, '#5a626e'))
    out.append(headlight(art, [(117, 62), (123, 62), (123.5, 69), (118, 69)]))
    out.append(path(poly_d(rrect_pts(2, 86, 123, 7, 3.5)), art.lin([(0, '#f0f3f6'), (.5, '#9aa2ae'), (1, '#4a525e')])))
    for x in wheels:
        out += wheel(art, x, 96, 12.5, well=False)
    return out


def delivery_truck(art):
    """🚚 a delivery truck: the tall white cargo box, the blue cab in front, the chassis under the box."""
    out = [contact_shadow(art, 64, 112, 62, 6, .35)]
    blue = '#2f7fe6'
    # chassis
    out.append(path(poly_d(rrect_pts(6, 86, 80, 8, 2)), art.lin([(0, '#4a505a'), (1, '#1e2228')])))
    # cargo box
    box = rrect_pts(3, 16, 78, 72, 5)
    white = dict(hi='#ffffff', light='#ffffff', base='#eef1f5', shade='#c9d0da', deep='#9aa4b4', bounce='#b4bcc8')
    out.append(path(poly_d(box), art.lin([(0, '#ffffff'), (.6, '#eef1f5'), (1, '#c9d0da')], 0, 0, 1, 1)))
    out.append(path(poly_d(rrect_pts(3, 16, 78, 4, 2)), '#ffffff'))
    out.append(path(poly_d(rrect_pts(3, 62, 78, 6, 0)), art.lin([(0, '#4a9aff'), (1, '#1a5ad0')])))
    out.append(glass(art, box, '#ffffff', hl=.4, dots=0))
    out += crease(art, [(80, 20), (80.5, 50), (80, 86)], 1.4, '#5a6474', .4)
    # the cab
    top = [(82, 97), (82, 40), (86, 34), (102, 34), (107, 37), (116, 58), (122, 62), (124, 70), (124, 90), (120, 97)]
    outline = arch_outline(rounded_pts(top, 3, 4), 97, (102,), 16)
    out.append(circle(102, 96, 15.5, art.rad([(0, '#0e0e10'), (1, '#2e2e34')])))
    out.append(circle(28, 96, 15.5, art.rad([(0, '#0e0e10'), (1, '#2e2e34')])))
    out += body(art, outline, paint(art, blue, 30, 104, horizon=.55), '#8ac0ff', hl_shift=(0, -4))
    out += win_band(art, rounded_pts([(88, 40), (103, 40), (111, 58), (88, 58)], 2.5, 3), 40, 58)
    out.append(headlight(art, [(117, 64), (123, 64), (123.5, 71), (118, 71)]))
    out.append(path(poly_d(rrect_pts(82, 86, 43, 7, 3.5)), art.lin([(0, '#4a505a'), (1, '#1e2228')]), .9))
    out += wheel(art, 28, 96, 14, well=False)
    out += wheel(art, 102, 96, 14, well=False)
    return out


def lorry(art):
    """🚛 an articulated lorry: the long trailer on its rear axles, hitched to the red tractor unit with the tall cab."""
    out = [contact_shadow(art, 64, 112, 63, 6, .35)]
    # the trailer (long box, dark chassis), its two axles at the back
    trailer = rrect_pts(2, 26, 86, 60, 4)
    out.append(path(poly_d(rrect_pts(4, 84, 90, 6, 2)), art.lin([(0, '#4a505a'), (1, '#1e2228')])))
    # a flat box side: lit evenly from above, ribbed panels, a bright top rail and a dark bottom rail (no dome light)
    out.append(path(poly_d(trailer), art.lin([(0, '#a68cff'), (.15, '#8a68f4'), (.85, '#6a44d8'), (1, '#4a2aa8')], 0, 26, 0, 86, user=True)))
    ribs_l = ''.join(poly_d([(x, 31), (x + 1.2, 31), (x + 1.2, 81), (x, 81)]) for x in range(10, 86, 9))
    ribs_d = ''.join(poly_d([(x + 1.2, 31), (x + 2.2, 31), (x + 2.2, 81), (x + 1.2, 81)]) for x in range(10, 86, 9))
    out.append(path(ribs_l, '#ffffff', .22))
    out.append(path(ribs_d, '#2a1070', .22))
    out.append(path(poly_d(rrect_pts(2, 26, 86, 5, 2)), art.lin([(0, '#e8e0ff'), (1, '#9a80f0')])))
    out.append(path(poly_d(rrect_pts(2, 80, 86, 6, 2)), art.lin([(0, '#5a3ac0'), (1, '#2e1880')])))
    out.append(path(poly_d([(2, 31), (88, 31), (88, 44), (2, 52)]), art.lin([(0, '#ffffff', .18), (1, '#ffffff', 0)], 0, 31, 0, 50, user=True)))
    # the tractor unit
    base = '#e8303a'
    top = [(84, 97), (84, 74), (88, 70), (92, 70), (92, 30), (96, 24), (114, 24), (118, 28), (122, 52), (124, 58), (124, 90),
           (120, 97)]
    outline = arch_outline(rounded_pts(top, 3, 4), 97, (106,), 14)
    out.append(circle(106, 97, 13.5, art.rad([(0, '#0e0e10'), (1, '#2e2e34')])))
    out += body(art, outline, paint(art, base, 22, 104, horizon=.55), '#ff8a8a', hl_shift=(0, -6))
    out += win_band(art, rounded_pts([(97, 31), (113, 31), (118, 50), (97, 50)], 2.5, 3), 31, 50)
    out += crease(art, [(95, 54), (95.5, 75), (95, 92)], 1.2, deeper(base, .5), .45)
    out.append(path(capsule_d((90, 18), (90, 62), 2.2), art.tube(CHROME, 0, 0, 1, 0)))
    out.append(headlight(art, [(118, 66), (123.5, 66), (124, 72), (119, 72)]))
    out.append(path(poly_d(rrect_pts(84, 87, 41, 7, 3.5)), art.lin([(0, '#f0f3f6'), (.5, '#9aa2ae'), (1, '#4a525e')])))
    for x in (16, 40, 82, 106):
        out += wheel(art, x, 97, 11.5, well=False)
    return out


def bus_side(art, base, trolley=False, shade=None):
    """🚌 / 🚎 a city bus: a long box with rounded ends, the row of windows, the front door, the destination sign;
    the trolleybus adds its two poles to the overhead wires."""
    out = [contact_shadow(art, 64, 112, 62, 6, .35)]
    if trolley:
        for dx in (0, 6):
            out.append(path(poly_d(strip_pts([(40 + dx, 24), (82 + dx, 6)], 2.4)), art.lin([(0, '#6a7280'), (1, '#2a2e36')])))
        out.append(rect(0, 4, 128, 2, 1, '#3a3f48'))
        out.append(rect(30, 21, 22, 5, 2, '#3a3f48'))
    top = [(6, 97), (4, 88), (4, 32), (7, 26), (14, 24), (114, 24), (120, 27), (122, 34), (124, 60), (124, 90), (121, 97)]
    wheels = (28, 100)
    outline = arch_outline(rounded_pts(top, 4, 4), 97, wheels, 16)
    for x in wheels:
        out.append(circle(x, 96, 15.5, art.rad([(0, '#0e0e10'), (1, '#2e2e34')])))
    out += body(art, outline, flat_paint(art, base, 22, 104, shade), lighter(base, .35), hl_shift=(0, -10))
    # the window band: one dark glass strip split by body-coloured pillars
    band = rounded_pts([(9, 32), (120, 32), (122, 58), (9, 58)], 3, 3)
    out += win_band(art, band, 32, 58)
    pillar = flat_paint(art, base, 22, 104, shade)
    for x in (32, 56, 80):
        out.append(rect(x, 31, 3.4, 28, 0, pillar))
    # the door (two glass leaves) between the windows and the front wheel
    out.append(path(poly_d(rrect_pts(83, 33, 18, 60, 2)), deeper(base, .45)))
    for x in (84.5, 92.5):
        out.append(path(poly_d(rrect_pts(x, 35, 7, 56, 1.5)), sky_glass(art, 35, 91)))
    out.append(path(poly_d(rrect_pts(104, 27.5, 16, 4, 1.5)), '#2a2e36'))
    out.append(path(poly_d(rrect_pts(106, 28.3, 10, 2.4, 1)), '#ffb02a'))
    out += crease(art, [(8, 64), (60, 63), (82, 63)], 2.2, '#ffffff', .45, soft=False)
    out.append(headlight(art, [(117, 76), (123.5, 76), (123.8, 83), (118, 83)]))
    out.append(taillight(art, [(4.5, 74), (8, 74), (8, 84), (4.5, 84)]))
    out.append(path(poly_d(rrect_pts(3, 87, 122, 6, 3)), art.lin([(0, '#4a505a'), (1, '#1e2228')]), .9))
    for x in wheels:
        out += wheel(art, x, 96, 13.5, well=False)
    return out


def tractor(art):
    """🚜 a farm tractor: the big rear wheel with its lugs under a mudguard, the small front wheel, the long green
    bonnet with its exhaust pipe, the glass cab."""
    green = '#2fa84a'
    out = [contact_shadow(art, 64, 116, 60, 6, .35)]
    # the cab: a frame of green posts round the glass, the roof
    out.append(path(poly_d(rrect_pts(20, 22, 42, 46, 3)), art.lin([(0, '#cfeaff', .85), (1, '#5a9ad0', .9)], 0, 0, 1, 1)))
    out.append(path(poly_d(clip([(26, 22), (34, 22), (24, 68), (20, 68)], rrect_pts(20, 22, 42, 46, 3))), WHITE, .3))
    post = art.tube(m_of(green), 0, 0, 1, 0)
    for x in (18, 58):
        out.append(rect(x, 22, 5, 50, 1.5, post))
    out.append(path(poly_d(rrect_pts(14, 16, 54, 8, 3)), art.lin([(0, lighter(green, .35)), (1, deeper(green, .25))])))
    # the bonnet and the body
    bon = rounded_pts([(56, 56), (110, 56), (120, 62), (122, 86), (60, 88), (54, 80)], [3, 6, 6, 4, 3, 3], 4)
    out.append(path(poly_d(bon), paint(art, green, 54, 92, horizon=.4)))
    out.append(glass(art, bon, '#9af0a8', hl=.45, dots=1))
    for y in (66, 71, 76):
        out.append(rect(100, y, 16, 2, 1, '#14481e', .5))
    out.append(path(capsule_d((84, 30), (84, 58), 2.6), art.tube(DARK, 0, 0, 1, 0)))
    out.append(headlight(art, [(118, 62), (122, 64), (122, 70), (118, 70)]))
    # the rear wheel: a big tyre with lugs, a yellow rim, the mudguard over it
    cx, cy, R = 40, 88, 28
    lugs = []
    for i in range(16):
        a = i * 22.5
        lugs += [polar(cx, cy, R, a - 6), polar(cx, cy, R + 3, a - 4), polar(cx, cy, R + 3, a + 4), polar(cx, cy, R, a + 6),
                 polar(cx, cy, R, a + 16.5)]
    out.append(path(poly_d(lugs), art.rad([(0, '#5a5f68'), (.75, '#2a2d33'), (.92, '#141518'), (1, '#2e3138')], .4, .35, .62)))
    out.append(circle(cx, cy, R * .55, art.rad([(0, '#fff2a0'), (.5, '#ffc21a'), (.85, '#d08a0a'), (1, '#8a5a06')], .4, .35, .65)))
    out.append(circle(cx, cy, R * .2, art.ball(CHROME)))
    out.append(glass(art, circle_pts(cx, cy, R), '#9aa2ae', element=lambda f: circle(cx, cy, R, f), hl=.25, dots=.6, edge=.3))
    guard = band_d(cx, cy, R + 6, 6, 190, 350)
    out.append(path(guard, art.lin([(0, lighter(green, .35)), (1, deeper(green, .3))])))
    # the front wheel
    out.append(circle(104, 100, 15, art.rad([(0, '#5a5f68'), (.75, '#2a2d33'), (1, '#141518')], .4, .35, .65)))
    out.append(circle(104, 100, 8, art.rad([(0, '#fff2a0'), (.5, '#ffc21a'), (1, '#a86e08')], .4, .35, .65)))
    out.append(circle(104, 100, 3, art.ball(CHROME)))
    return out


def racing_car(art):
    """🏎️ a formula racing car from the side: the long low nose with the front wing, the open cockpit with the
    driver's helmet, the air intake, the rear wing, the big bare wheels."""
    blue = '#1f6fe8'
    out = [contact_shadow(art, 64, 112, 60, 5, .35)]
    # the rear wing (endplate and planes)
    out.append(path(poly_d(rounded_pts([(4, 50), (20, 50), (22, 84), (8, 84)], 2, 3)), paint(art, blue, 48, 86, horizon=.4)))
    out.append(path(poly_d(rrect_pts(2, 46, 24, 6, 2)), art.lin([(0, '#3a3f48'), (1, '#14171c')])))
    # the body: one long tapered shape (sidepod, engine cover rising to the intake, the nose)
    shape = [(14, 92), (12, 80), (20, 72), (38, 68), (48, 54), (58, 52), (62, 62), (80, 66), (104, 74), (122, 84), (124, 90),
             (116, 93), (60, 94)]
    pts = smooth_pts(shape, 6)
    out.append(path(poly_d(pts), paint(art, blue, 50, 96, horizon=.55)))
    out.append(glass(art, pts, '#8ab8ff', hl=.5, dots=1, hl_shift=(0, -4)))
    # white racing stripe, number disc
    out += crease(art, [(22, 80), (60, 77), (100, 80), (120, 87)], 3.2, '#ffffff', .85, soft=False)
    # helmet
    out.append(circle(66, 60, 8, art.ball(m_of('#ffd21e'), .35, .3, .8)))
    out.append(path(poly_d(rounded_pts([(66, 57), (74, 57), (74, 62), (66, 62)], 2, 3)), '#1a2440'))
    out.append(glint(63, 56, 1.6))
    # front wing
    out.append(path(poly_d(rounded_pts([(106, 92), (126, 90), (126, 96), (104, 96)], 1.5, 3)), art.lin([(0, '#3a3f48'), (1, '#14171c')])))
    for x, r in ((30, 17), (100, 14)):
        out += wheel(art, x, 94, r, rim=.5, well=False, spokes=0, hub_m=m_of('#ffd21e'))
    return out


def front_car(art, base, kind='car', shade=None):
    """An oncoming car seen from the front: the windscreen with the sky, the bonnet, the grille between the
    headlights, the bumper, the tyres under the sides, the mirrors. kind: car, taxi, police."""
    out = [contact_shadow(art, 64, 116, 56, 6, .35)]
    for x in (24, 104):
        out.append(path(poly_d(rrect_pts(x - 9, 92, 18, 22, 4)), art.lin([(0, '#3a3f48'), (1, '#0e1014')], 0, 0, 1, 0)))
    if kind == 'taxi':
        out.append(path(poly_d(rounded_pts([(44, 29), (48, 10), (80, 10), (84, 29)], [1, 4, 4, 1])),
                        art.lin([(0, '#fffbe0'), (.45, '#ffe066'), (1, '#e8a01a')])))
        out.append(path(poly_d(rrect_pts(50, 15, 28, 7.4, 1.4)), '#2a1e08', .9))
        out.append(path(''.join(poly_d(rrect_pts(52.6 + i * 6.4, 16.6, 4.2, 4.2, .6)) for i in range(4)), '#ffe066'))
    if kind == 'police':
        out += light_bar(art, 32, 96, 14, 29)
    # mirrors
    for s in (-1, 1):
        x = 64 + s * 52
        out.append(ellipse(x, 58, 7, 5, art.ball(m_of(base), .35, .3, .8)))
    shell = [(30, 28), (98, 28), (106, 34), (114, 56), (120, 64), (122, 96), (116, 102), (12, 102), (6, 96), (8, 64), (14, 56), (22, 34)]
    pts = rounded_pts(shell, [8, 8, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6], 4)
    out.append(path(poly_d(pts), art.lin([(0, lighter(base, .25)), (.25, lighter(base, .4)), (.55, base), (.9, dk(base, .2, shade)),
                                        (1, dk(base, .32, shade))], 0, 0, 1, 0)))
    out.append(path(poly_d(pts), art.lin([(0, '#ffffff', .25), (.4, '#ffffff', 0), (.7, '#000000', 0), (1, '#000000', .2)], 0, 0, 0, 1)))
    out.append(glass(art, pts, lighter(base, .35), hl=.45, dots=1, hl_shift=(0, 6)))
    # windscreen
    ws = rounded_pts([(32, 33), (96, 33), (106, 58), (22, 58)], 4, 4)
    out.append(path(poly_d(ws), sky_glass(art, 33, 58)))
    out.append(path(poly_d(clip([(40, 30), (54, 30), (40, 62), (26, 62)], ws)), WHITE, .3))
    if kind == 'police':
        out.append(path(poly_d(clip(pts, [(0, 66), (128, 66), (128, 74), (0, 74)])), art.lin([(0, '#4a8aff'), (1, '#1a4ab8')])))
    if kind == 'taxi':
        d = ''
        for i in range(9):
            x = 10 + i * 12
            d += poly_d(rrect_pts(x, 64, 6, 5, .5)) + poly_d(rrect_pts(x + 6, 69, 6, 5, .5))
        out.append(path(clip_d(d, pts) if False else d, '#1e2026'))
    # headlights, grille, plate, bumper
    for s in (-1, 1):
        cx = 64 + s * 40
        out.append(ellipse(cx, 80, 11, 7, art.rad([(0, '#ffffff'), (.6, '#fff2b0'), (1, '#c8a050')], .4, .4, .6)))
        out.append(glint(cx - 3, 77.5, 2))
    out.append(path(poly_d(rrect_pts(42, 74, 44, 14, 5)), art.lin([(0, '#4a505a'), (1, '#14171c')])))
    for y in (78, 82):
        out.append(rect(45, y, 38, 1.4, .7, '#8a929e', .6))
    out.append(path(poly_d(rrect_pts(8, 92, 112, 10, 5)), art.lin([(0, '#f0f3f6'), (.5, '#9aa2ae'), (1, '#4a525e')])))
    out.append(path(poly_d(rrect_pts(50, 93, 28, 8, 1.5)), '#ffffff'))
    return out


def oncoming_bus(art):
    """🚍 a bus coming towards us: the tall flat front, the big windscreen, the lit destination sign above it, the
    headlights low on the corners, the tyres under the sides."""
    base = '#1fb0a0'
    out = [contact_shadow(art, 64, 120, 56, 6, .35)]
    for x in (24, 104):
        out.append(path(poly_d(rrect_pts(x - 9, 96, 18, 22, 4)), art.lin([(0, '#3a3f48'), (1, '#0e1014')], 0, 0, 1, 0)))
    for s in (-1, 1):
        x = 64 + s * 54
        out.append(path(capsule_d((64 + s * 46, 34), (x, 40), 1.6), '#3a3f48'))
        out.append(ellipse(x, 46, 4.5, 8, art.ball(DARK)))
    shell = rounded_pts([(14, 8), (114, 8), (118, 106), (10, 106)], [12, 12, 6, 6], 4)
    out.append(path(poly_d(shell), art.lin([(0, lighter(base, .25)), (.25, lighter(base, .4)), (.55, base), (.9, deeper(base, .2)),
                                          (1, deeper(base, .32))], 0, 0, 1, 0)))
    out.append(glass(art, shell, lighter(base, .35), hl=.45, dots=1))
    out.append(path(poly_d(rrect_pts(30, 13, 68, 10, 3)), '#1e2228'))
    out.append(path(poly_d(rrect_pts(36, 15.5, 56, 5, 2)), art.lin([(0, '#ffd86a'), (1, '#ff9a1a')])))
    ws = rrect_pts(18, 27, 92, 46, 5)
    out.append(path(poly_d(ws), sky_glass(art, 27, 73)))
    out.append(path(poly_d(clip([(34, 24), (50, 24), (30, 76), (14, 76)], ws)), WHITE, .3))
    out.append(rect(62.5, 27, 3, 46, 1, deeper(base, .3)))
    for s in (-1, 1):
        cx = 64 + s * 38
        out.append(path(poly_d(rrect_pts(cx - 12, 82, 24, 10, 4)), art.lin([(0, '#ffffff'), (.6, '#fff2b0'), (1, '#c8a050')])))
        out.append(glint(cx - 6, 85, 1.8))
    out.append(path(poly_d(rrect_pts(46, 82, 36, 10, 3)), art.lin([(0, '#4a505a'), (1, '#14171c')])))
    out.append(path(poly_d(rrect_pts(10, 96, 108, 10, 4)), art.lin([(0, '#f0f3f6'), (.5, '#9aa2ae'), (1, '#4a525e')])))
    return out


DRAW = {
    '1f695': taxi,
    '1f693': police_car,
    '1f699': suv,
    '1f6fb': pickup,
    '1f690': minibus,
    '1f691': ambulance,
    '1f692': fire_engine,
    '1f69a': delivery_truck,
    '1f69b': lorry,
    '1f68c': lambda art: bus_side(art, '#ffb81a', shade='#c86400'),
    '1f68e': lambda art: bus_side(art, '#e8303a', trolley=True),
    '1f69c': tractor,
    '1f3ce': racing_car,
    '1f698': lambda art: front_car(art, '#e01c30'),
    '1f696': lambda art: front_car(art, '#ffc21a', 'taxi', shade='#c86400'),
    '1f694': lambda art: front_car(art, '#f2f4f7', 'police'),
    '1f68d': oncoming_bus,
}
