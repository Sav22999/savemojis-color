"""SavEmojis Color 3D (style B) — time: the 24 clock faces (one wall clock, hands by parameter), hourglasses, the
watch, the alarm clock, the stopwatch, the kitchen timer and the mantelpiece clock."""

from sets3d._travel_k import *  # noqa: F401,F403

NAVY = '#1f2a44'


def hand(art, cx, cy, angle, length, w0, w1, tail=0.0, color=NAVY, shadow=True):
    """A tapered clock hand pointing to `angle` (degrees, 0 = 12 o'clock), with its soft shadow on the dial."""
    a = angle - 90
    tip = polar(cx, cy, length, a)
    back = polar(cx, cy, -tail, a) if tail else (cx, cy)
    out = []
    if shadow:
        sh = capsule_d((back[0] + 1.6, back[1] + 2.4), (tip[0] + 1.6, tip[1] + 2.4), w0, w1)
        out.append(path(sh, '#1a2440', .16))
    out.append(path(capsule_d(back, tip, w0, w1), art.lin([(0, lighter(color, .35)), (1, color)], 0, 0, 1, 1)))
    return out


def dial(art, cx, cy, r, hours, minutes, face='#ffffff', ticks=True, numerals_bold=True, seconds=None,
         hand_color=NAVY, centre='#e8343f'):
    """A clock dial: the white face slightly concave (shade under the rim at the top left), 4 bold ticks and 8 dots,
    the hour and minute hands, a red centre cap."""
    out = [circle(cx, cy, r, art.rad([(0, face), (.7, face), (.92, mix(face, '#c8d2e0', .6)), (1, '#aab6c8')],
                                     .56, .58, .62))]
    if ticks:
        for i in range(12):
            a = i * 30 - 90
            if i % 3 == 0:
                p0, p1 = polar(cx, cy, r * .88, a), polar(cx, cy, r * .75, a)
                out.append(path(capsule_d(p0, p1, r * .04), '#5a6680'))
            else:
                x, y = polar(cx, cy, r * .82, a)
                out.append(circle(x, y, r * .035, '#8a96aa'))
    ah = (hours % 12) * 30 + minutes * .5
    am = minutes * 6
    out += mark('hourhand', hand(art, cx, cy, ah, r * .54, r * .12, r * .08, color=hand_color), cx=cx, cy=cy)
    out += mark('minhand', hand(art, cx, cy, am, r * .8, r * .095, r * .06, color=hand_color), cx=cx, cy=cy)
    if seconds is not None:
        out += mark('sechand', hand(art, cx, cy, seconds, r * .8, r * .02, r * .015, tail=r * .16, color=centre, shadow=False),
                    cx=cx, cy=cy)
    out.append(circle(cx, cy, r * .13, art.ball(m_of(centre), .35, .3, .8)))
    return out


def wall_clock(art, h, m):
    cx, cy, R = 64, 64, 58
    blue = dict(hi='#bfe0ff', light='#6fb2ff', base='#2f7fe6', shade='#1d5fc0', deep='#123f8a', bounce='#2a6ad0')
    out = [circle(cx + 2, cy + 4, R, art.fade('#16305a', .25, .8))]
    # the bezel: a rounded ring (torus) — light on the outer top left, shade turning under at the bottom right
    out.append(circle(cx, cy, R, art.ball(blue, .36, .3, .76)))
    out.append(circle(cx, cy, R * .84, art.rad([(0, blue['deep']), (.9, blue['shade']), (1, blue['light'])], .55, .58, .55)))
    out.append(glass(art, circle_pts(cx, cy, R), '#9cd0ff', element=lambda f: circle(cx, cy, R, f), hl=.55, dots=1))
    out += dial(art, cx, cy, R * .8, h, m)
    # the glass over the dial: one faint curved reflection
    r = R * .8
    out.append(path(poly_d(clip(ellipse_pts(cx - r * .32, cy - r * .5, r * .55, r * .26, 30, -30), circle_pts(cx, cy, r * .96))),
                    art.lin([(0, WHITE, .4), (1, WHITE, 0)], 0, 0, 1, 1)))
    return out


def clocks():
    out = {}
    codes = ['1f55b', '1f550', '1f551', '1f552', '1f553', '1f554', '1f555', '1f556', '1f557', '1f558', '1f559', '1f55a']
    half = ['1f567', '1f55c', '1f55d', '1f55e', '1f55f', '1f560', '1f561', '1f562', '1f563', '1f564', '1f565', '1f566']
    for i in range(12):
        hh = 12 if i == 0 else i
        out[codes[i]] = (lambda art, hh=hh: wall_clock(art, hh, 0))
        out[half[i]] = (lambda art, hh=hh: wall_clock(art, hh, 30))
    return out


# ---------------------------------------------------------------- the watch

def watch(art):
    cx, cy, R = 64, 64, 30
    out = []
    strap = dict(hi='#6a7080', light='#4a5060', base='#323744', shade='#22262f', deep='#14171d', bounce='#2a2e38')
    # the strap: one band behind the case, narrowing in perspective at both ends
    for sgn in (-1, 1):
        y0, y1 = cy + sgn * 20, cy + sgn * 60
        pts = [(cx - 19, y0), (cx + 19, y0), (cx + 17, y1), (cx - 17, y1)] if sgn > 0 else \
            [(cx - 17, y1), (cx + 17, y1), (cx + 19, y0), (cx - 19, y0)]
        out.append(path(poly_d(rounded_pts(pts, 3)), art.tube(strap, 0, 0, 1, 0)))
        for k in (1, 2):
            yy = cy + sgn * (20 + k * 11)
            out.append(rect(cx - 17, yy - 1, 34, 2, 1, '#000000', .18))
    out.append(path(poly_d(rounded_pts([(cx - 17, 116), (cx + 17, 116), (cx + 17, 121), (cx - 17, 121)], 2)), '#22262f', .5))
    # the lugs and the case (polished steel)
    out.append(rect(cx - 20, cy - 26, 40, 52, 10, art.tube(CHROME, 0, 0, 1, 0)))
    out.append(rect(cx + R - 2, cy - 5, 8, 10, 3, art.tube(CHROME, 0, 0, 0, 1)))     # the crown
    out.append(circle(cx, cy, R + 4, art.ball(CHROME, .34, .3, .78)))
    out.append(circle(cx, cy, R, art.rad([(0, '#3a3f48'), (1, '#0e1014')], .5, .55, .55)))
    out += dial(art, cx, cy, R * .94, 10, 9, face='#f6f8fb', ticks=True)
    out.append(glass(art, circle_pts(cx, cy, R + 4), '#ffffff', element=lambda f: circle(cx, cy, R + 4, f), hl=.6, dots=1))
    return out


# ---------------------------------------------------------------- the alarm clock

def alarm_clock(art):
    cx, cy, R = 64, 70, 40
    red = dict(hi='#ffb0a8', light='#ff6a5e', base='#e8303a', shade='#b01826', deep='#760c18', bounce='#c42634')
    out = [contact_shadow(art, 64, 120, 42, 5, .3)]
    # legs
    for s in (-1, 1):
        out.append(path(capsule_d((cx + s * 20, cy + 28), (cx + s * 31, 117), 5, 4), art.tube(CHROME, 0, 0, 1, 0)))
    # the bells sit on the shoulders of the drum (partly behind it), the hammer between them on a short post
    out.append(mark('hammer', [path(capsule_d((cx, cy - R - 7), (cx, cy - R + 4), 2.4), art.tube(CHROME, 0, 0, 1, 0)),
                               path(capsule_d((cx - 7, cy - R - 8), (cx + 7, cy - R - 8), 2.8), art.tube(CHROME, 0, 0, 0, 1))]))
    for s in (-1, 1):
        bx, by = polar(cx, cy, R * .9, -90 + s * 44)
        bell = [(x, y) for x, y in smooth_pts([(0, -19), (12, -14), (16, 0), (-16, 0), (-12, -14)], 6)]
        out.append(group([path(capsule_d((0, 4), (0, -2), 3), art.tube(CHROME, 0, 0, 1, 0)),
                          path(poly_d(bell), art.ball(red, .35, .25, .8)),
                          ellipse(0, 0, 16, 3.6, art.lin([(0, red['shade']), (1, red['deep'])])),
                          glass(art, bell, '#ff9a8a', hl=.5, dots=1)],
                         f'translate({num(bx)} {num(by)}) rotate({s * 40}) translate(0 -1)'))
    # the body: a red drum seen from the front, its rim in chrome
    out.append(circle(cx, cy, R, art.ball(red, .36, .3, .76)))
    out.append(glass(art, circle_pts(cx, cy, R), '#ff8a7a', element=lambda f: circle(cx, cy, R, f), hl=.5, dots=1))
    out.append(circle(cx, cy, R * .82, art.rad([(0, '#ffffff'), (.85, '#c9ced6'), (1, '#7a828e')], .62, .64, .6)))
    out += dial(art, cx, cy, R * .74, 10, 8)
    r = R * .74
    out.append(path(poly_d(clip(ellipse_pts(cx - r * .32, cy - r * .5, r * .55, r * .26, 30, -30), circle_pts(cx, cy, r * .96))),
                    art.lin([(0, WHITE, .4), (1, WHITE, 0)], 0, 0, 1, 1)))
    return out


# ---------------------------------------------------------------- the stopwatch

def stopwatch(art):
    cx, cy, R = 64, 72, 44
    out = [contact_shadow(art, 66, 121, 36, 4, .25)]
    # the crown button and its ring, the side button
    out.append(rect(cx - 7, 10, 14, 10, 3, art.tube(CHROME, 0, 0, 1, 0)))
    out.append(path(capsule_d((cx - 9, 10.5), (cx + 9, 10.5), 4), art.tube(m_of('#ff8a1e'), 0, 0, 0, 1)))
    out.append(rect(cx - 4, 19, 8, 10, 2, art.tube(CHROME, 0, 0, 1, 0)))
    out.append(group([rect(-4, -6, 8, 12, 3, art.tube(CHROME, 0, 0, 1, 0))], f'translate(97 39) rotate(45)'))
    orange = dict(hi='#ffe0a8', light='#ffb24a', base='#ff8a1e', shade='#e0660e', deep='#a8440a', bounce='#e8701a')
    out.append(circle(cx, cy, R, art.ball(orange, .36, .3, .76)))
    out.append(glass(art, circle_pts(cx, cy, R), '#ffc07a', element=lambda f: circle(cx, cy, R, f), hl=.5, dots=1))
    r = R * .8
    out.append(circle(cx, cy, r + 2, art.rad([(0, '#ffffff'), (.85, '#c9ced6'), (1, '#7a828e')], .62, .64, .6)))
    out.append(circle(cx, cy, r, art.rad([(0, '#ffffff'), (.75, '#ffffff'), (.93, '#d6dce6'), (1, '#b0bacb')], .56, .58, .62)))
    for i in range(12):
        a = i * 30 - 90
        p0, p1 = polar(cx, cy, r * .9, a), polar(cx, cy, r * (.7 if i % 3 == 0 else .78), a)
        out.append(path(capsule_d(p0, p1, r * (.05 if i % 3 == 0 else .03)), '#2a3550'))
    # the one long seconds hand and its small counter
    out += hand(art, cx, cy, 52, r * .82, r * .04, r * .025, tail=r * .18, color='#e8343f')
    out.append(circle(cx, cy, r * .09, art.ball(m_of('#e8343f'), .35, .3, .8)))
    out.append(path(poly_d(clip(ellipse_pts(cx - r * .32, cy - r * .5, r * .55, r * .26, 30, -30), circle_pts(cx, cy, r * .96))),
                    art.lin([(0, WHITE, .4), (1, WHITE, 0)], 0, 0, 1, 1)))
    return out


# ---------------------------------------------------------------- the kitchen timer

def timer_clock(art):
    """A wind-up kitchen timer: a white dome-like drum, a dial with the remaining time as an orange sector, the
    pointer at the top, a chrome base."""
    cx, cy, R = 64, 66, 48
    out = [contact_shadow(art, 64, 118, 52, 6, .28)]
    base = [(18, 100), (110, 100), (116, 114), (12, 114)]
    out.append(path(poly_d(rounded_pts(base, [3, 3, 4, 4])), art.tube(CHROME, 0, 0, 1, 0)))
    white = dict(hi='#ffffff', light='#ffffff', base='#f1f3f6', shade='#c6ccd6', deep='#8e98a8', bounce='#b0b8c6')
    out.append(circle(cx, cy, R, art.ball(white, .38, .3, .76)))
    out.append(glass(art, circle_pts(cx, cy, R), '#ffffff', element=lambda f: circle(cx, cy, R, f), hl=.5, dots=1))
    r = R * .78
    out.append(circle(cx, cy, r, art.rad([(0, '#ffffff'), (.8, '#fbfcfd'), (.95, '#dfe4ea'), (1, '#c4ccd8')], .55, .58, .6)))
    # the remaining time: a sector from 12 o'clock clockwise to the hand at about 4
    a0, a1 = -90, 30
    sector = [(cx, cy)] + ellipse_pts(cx, cy, r * .9, r * .9, 20, a0=a0, a1=a1)
    out.append(path(poly_d(sector), art.lin([(0, '#ffb44a'), (1, '#ff7a1a')], 0, 0, 1, 1)))
    for i in range(12):
        a = i * 30 - 90
        p0, p1 = polar(cx, cy, r * .96, a), polar(cx, cy, r * (.8 if i % 3 == 0 else .87), a)
        out.append(path(capsule_d(p0, p1, r * (.045 if i % 3 == 0 else .028)), '#3a4560'))
    # the knob (a chrome cap with a grip bar) at the centre, the pointer mark at the top of the drum
    out.append(path(poly_d([(cx - 5, cy - R - 1), (cx + 5, cy - R - 1), (cx, cy - R + 9)]), art.lin([(0, '#ff5a3a'), (1, '#c42010')])))
    out.append(circle(cx + 1.5, cy + 2.5, r * .36, '#1a2440', .15))
    out.append(circle(cx, cy, r * .34, art.ball(CHROME, .35, .3, .8)))
    out.append(path(capsule_d(polar(cx, cy, r * .3, a1 + 180), polar(cx, cy, r * .3, a1), r * .09),
                    art.lin([(0, '#ffffff'), (1, '#8e98a8')], 0, 0, 1, 1)))
    out.append(path(capsule_d((cx, cy), polar(cx, cy, r * .86, a1), r * .035), '#e8343f'))
    return out


# ---------------------------------------------------------------- the mantelpiece clock

def mantel_clock(art):
    """🕰️ a mantelpiece clock: a polished wooden 'camel-back' case (a tall rounded hump in the middle, low wings to
    the sides, a moulded plinth with brass feet) built round a big cream dial in a brass bezel, so the time reads."""
    wood = dict(hi='#f0b88a', light='#c8804a', base='#9a5a2a', shade='#723e18', deep='#48240c', bounce='#84481e')
    out = [contact_shadow(art, 64, 116, 60, 6, .3)]
    # plinth: a moulded step, brass bun feet
    for x in (14, 114):
        out.append(ellipse(x, 112, 7, 4.4, art.ball(GOLD, .35, .3, .8)))
    out.append(path(poly_d(rounded_pts([(4, 98), (124, 98), (126, 110), (2, 110)], 3)), art.tube(wood, 0, 98, 0, 110, user=True)))
    out.append(path(poly_d(rounded_pts([(4, 98), (124, 98), (124, 101.5), (4, 101.5)], 1)), lighter(wood['hi'], .1), .55))
    # the case: low wings rising in an S to the round hump that holds the dial; one outline
    prof = [(10, 99), (10, 84), (14, 77), (24, 72), (32, 66), (34, 46), (40, 28), (52, 15), (64, 12), (76, 15), (88, 28),
            (94, 46), (96, 66), (104, 72), (114, 77), (118, 84), (118, 99)]
    case = smooth_pts(prof, 5, closed=False)
    out.append(path(poly_d(case), art.lin([(0, wood['light']), (.3, wood['base']), (1, wood['shade'])], 0, 12, 0, 99, user=True)))
    out.append(path(poly_d(case), art.lin([(0, '#ffffff', .18), (.3, '#ffffff', 0), (.75, '#000000', 0), (1, '#000000', .22)], 10, 0, 118, 0, user=True)))
    # a lighter inlaid line following the profile, a small brass escutcheon on each wing
    inlay = [(16, 99), (16, 86), (20, 81), (28, 77), (36, 72)]
    out += crease(art, inlay, 1.2, wood['hi'], .45)
    out += crease(art, [(128 - x, y) for x, y in inlay], 1.2, wood['hi'], .45)
    out.append(glass(art, case, '#f6c090', hl=.4, dots=0, edge=.2))
    # the bezel and the big dial
    cx, cy, R = 64, 60, 27
    out.append(path(poly_d(smooth_pts([(64, 18), (80, 22), (88, 36)], 5, closed=False) + smooth_pts([(84, 38), (78, 26), (64, 22)], 5, closed=False)), wood['hi'], .35))
    out.append(circle(cx + 1, cy + 2, R + 5, '#2a1406', .3))
    out.append(circle(cx, cy, R + 5, art.ball(GOLD, .34, .28, .8)))
    out.append(circle(cx, cy, R + 1.6, art.lin([(0, '#a8780a'), (1, '#fff2b0')], 0, 0, 1, 1)))
    out += dial(art, cx, cy, R, 10, 10, face='#fffaf0', hand_color='#1a1a22', centre='#c8901a')
    out.append(path(poly_d(clip(ellipse_pts(cx - R * .3, cy - R * .5, R * .55, R * .24, 30, -30), circle_pts(cx, cy, R * .96))),
                    art.lin([(0, WHITE, .45), (1, WHITE, 0)], 0, 0, 1, 1)))
    return out


# ---------------------------------------------------------------- the hourglasses

def hourglass(art, done):
    """A wooden frame (two turned caps, three posts) holding the glass: two bulbs joined at a narrow neck; the sand in
    the bottom (done) or still running (not done)."""
    cx = 64
    wood = dict(hi='#f0c890', light='#d8a060', base='#b87a3e', shade='#8a5424', deep='#5a3212', bounce='#9a6230')
    sand_m = dict(hi='#fff4c8', light='#ffd98a', base='#f0b44a', shade='#d08a24', deep='#a86412', bounce='#d8902a')
    out = [contact_shadow(art, 64, 121, 46, 5, .3)]
    # the glass bulbs: one smooth outline, wide round bulbs, a narrow neck
    L, T, B = 28, 20, 108
    bulb = [(cx, 64), (cx + 5, 58), (cx + 20, 46), (cx + 28, 32), (cx + 26, 20), (cx - 26, 20), (cx - 28, 32), (cx - 20, 46),
            (cx - 5, 58), (cx - 5, 70), (cx - 20, 82), (cx - 28, 96), (cx - 26, 108), (cx + 26, 108), (cx + 28, 96),
            (cx + 20, 82), (cx + 5, 70)]
    gp = smooth_pts([(cx, 64), (cx + 4.5, 59), (cx + 21, 47), (cx + 28, 32), (cx + 25, 21), (cx, 20), (cx - 25, 21),
                     (cx - 28, 32), (cx - 21, 47), (cx - 4.5, 59), (cx, 64), (cx - 4.5, 69), (cx - 21, 81), (cx - 28, 96),
                     (cx - 25, 107), (cx, 108), (cx + 25, 107), (cx + 28, 96), (cx + 21, 81), (cx + 4.5, 69)], 6)
    out.append(path(poly_d(gp), art.rad([(0, '#f4fbff', .45), (.7, '#cfe9fa', .55), (1, '#7fb4dc', .85)], .4, .4, .7)))
    sand = art.lin([(0, sand_m['light']), (.5, sand_m['base']), (1, sand_m['shade'])], 0, 0, 1, 1)

    def inside_bottom(level):
        # the lower bulb's part below `level` (a heap: higher in the middle)
        poly = [p for p in gp if p[1] > 64]
        heap = [(cx - 40, level + 6), (cx - 14, level + 1), (cx, level - 4), (cx + 14, level + 1), (cx + 40, level + 6),
                (cx + 40, 130), (cx - 40, 130)]
        return clip_concave(poly, heap)

    def inside_top(level):
        poly = [p for p in gp if p[1] < 64]
        cut = [(cx - 40, level + 2), (cx, level - 1), (cx + 40, level + 2), (cx + 40, 66), (cx - 40, 66)]
        return clip_concave(poly, cut)

    if done:
        out.append(path(poly_d(inside_bottom(84)), sand))
    else:
        out.append(path(poly_d(inside_top(40)), sand))
        out.append(path(poly_d(inside_bottom(97)), sand))
        # the thin stream of sand falling through the neck onto the heap, a few grains around it
        out.append(path(poly_d(strip_pts([(cx, 61), (cx, 94)], 2.6, 2)), art.lin([(0, sand_m['base']), (1, sand_m['shade'])], 0, 0, 0, 1)))
        for x, y in ((cx - 2.6, 80), (cx + 2.4, 86), (cx - 1.8, 90)):
            out.append(circle(x, y, .9, sand_m['shade']))
    out.append(glass(art, gp, '#cfefff', hl=.55, edge=.35, dots=1.2, hl_shift=(-6, -4)))
    out.append(path(poly_d(strip_pts([(cx - 19, 30), (cx - 17, 44)], 3)), WHITE, .45))
    out.append(path(poly_d(strip_pts([(cx - 19, 86), (cx - 21, 98)], 3)), WHITE, .35))
    # the front posts
    for x in (cx - 33, cx + 33):
        out.append(path(poly_d(rounded_pts([(x - 3, 18), (x + 3, 18), (x + 2.4, 64), (x + 3, 110), (x - 3, 110), (x - 2.4, 64)], 1.5)),
                        art.tube(wood, x - 3, 0, x + 3, 0, user=True)))
    # the caps: thick wooden discs seen slightly from above / below
    for y0, y1, top in ((8, 20, True), (108, 120, False)):
        out.append(path(poly_d(rounded_pts([(cx - 44, y0), (cx + 44, y0), (cx + 44, y1), (cx - 44, y1)], 4)),
                        art.lin([(0, wood['light']), (.45, wood['base']), (1, wood['shade'])], 0, y0, 0, y1, user=True)))
        out.append(path(poly_d(rounded_pts([(cx - 42, y0 + 1.5), (cx + 42, y0 + 1.5), (cx + 42, y0 + 4), (cx - 42, y0 + 4)], 1.2)),
                        WHITE, .3))
    return out


def clip_concave(subject, clipper):
    """Clip `subject` (any simple polygon) by a convex-ish `clipper` region (works by the convex clip of kit3d when
    the clipper is convex; here the clipper is a heap, convex enough)."""
    return clip(subject, clipper)


DRAW = {
    '231a': watch,
    '23f0': alarm_clock,
    '23f1': stopwatch,
    '23f2': timer_clock,
    '1f570': mantel_clock,
    '231b': lambda art: hourglass(art, True),
    '23f3': lambda art: hourglass(art, False),
}
DRAW.update(clocks())
