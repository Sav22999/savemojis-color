"""SavEmojis Color 3D (style B) — objects: phones and computers (📲 ☎️ 📞 📟 📠 🔋 🪫 🔌 💻 🖥️ 🖨️ ⌨️ 🖱️ 🖲️ 💽 💾 💿 📀 🧮).

Plastic and metal cases are flat slabs with their thickness at the bottom right, screens show a soft sky
wallpaper and one diagonal reflection, as the sample phone 📱."""

from sets3d._objects_k import *  # noqa: F401,F403
from sets3d._things3d import phone as _phone

RED_PL = M('#e8303a', '#ffb0b0')
GREY_PL = dict(hi='#ffffff', light='#f2f4f7', base='#d4d9e0', shade='#a8b0bc', deep='#727c8a', bounce='#b8c0cc')


def screen_fill(art, x0, y0, x1, y1):
    return lg(art, [(0, '#8ad0ff'), (.55, '#4a8ef0'), (1, '#6a5ae0')], (x0, y0), (x1, y1))


def screen_content(art, x0, y0, x1, y1):
    """What makes a screen read as a lit computer screen even at 20 px: a bright wallpaper with a soft hill and an
    open app window (white, with a blue title bar)."""
    w, h = x1 - x0, y1 - y0
    out = [rect(x0, y0, w, h, 2, lg(art, [(0, '#bfe8ff'), (.5, '#5aa6ff'), (1, '#3a6ae8')], (x0, y0), (x1, y1)))]
    out.append(path(smooth_d([(x0, y0 + h * .78), (x0 + w * .35, y0 + h * .58), (x0 + w * .7, y0 + h * .7), (x1, y0 + h * .52),
                              (x1, y1), (x0, y1)], k=.6), '#ffffff', .3))
    wx, wy, ww, wh = x0 + w * .14, y0 + h * .18, w * .5, h * .5
    out.append(rect(wx + 1.2, wy + 2, ww, wh, 2, '#0a2a6a', .25))
    out.append(rect(wx, wy, ww, wh, 2, '#ffffff'))
    out.append(rect(wx, wy, ww, h * .12, 2, '#2f6fe0'))
    for k in range(3):
        out.append(rect(wx + ww * .12, wy + h * .2 + k * h * .09, ww * (.7 if k < 2 else .45), h * .045, 1, '#a8b4c8'))
    return out


def reflection(pts, x0, y0, x1, y1, op=.18):
    return path(poly_d(clip([(x0, y0 + (y1 - y0) * .7), (x0 + (x1 - x0) * .6, y0), (x0 + (x1 - x0) * .85, y0), (x0, y1)], pts)), WHITE, op)


def phone_arrow(art):
    out = [group(_phone(art), 'translate(30 6) scale(.82)')]
    # a bold arrow coming in from the left towards the phone
    pts = [(4, 56), (30, 56), (30, 44), (52, 66), (30, 88), (30, 76), (4, 76)]
    out.append(path(poly_d([(x + 1.5, y + 3) for x, y in pts]), '#0a3a6a', .2))
    out.append(path(poly_d(rounded_pts(pts, 2)), lg(art, [(0, '#8ad0ff'), (.5, '#2f8af0'), (1, '#1a5ec0')], (4, 44), (52, 88))))
    out.append(path(poly_d([(6, 58), (30, 58), (30, 61), (6, 61)]), WHITE, .45))
    return out


def telephone(art):
    out = [shadow(art, 64, 116, 54, 6, .25)]
    # the body: a sloping dome-topped box, the rotary dial on the front slope, the handset resting on the cradle
    body = [(14, 108), (22, 66), (36, 52), (92, 52), (106, 66), (114, 108), (64, 112)]
    out += solid(art, body, RED_PL, hl=.4, dots=1, lc=(.4, .3), r=.85, k=.5)
    out.append(path(smooth_d([(14, 108), (64, 112), (114, 108), (114, 112), (64, 117), (14, 112)], k=.5), '#7a0a14'))
    out.append(ellipse(64, 84, 25, 20, '#7a0a14', .3))
    out.append(ellipse(64, 82, 24, 19, lg(art, [(0, '#ffffff'), (1, '#c8ccd4')], (40, 63), (88, 101))))
    for k in range(10):
        x, y = 64 + 16 * math.cos(math.radians(150 + k * 26)), 82 + 12.6 * math.sin(math.radians(150 + k * 26))
        out.append(ellipse(x, y, 3.2, 2.6, '#9aa2ae'))
        out.append(ellipse(x, y - .4, 2.6, 2, '#2a2e35'))
    out.append(ellipse(64, 82, 7, 5.6, art.ball(RED_PL)))
    hand = [(10, 46), (14, 30), (26, 24), (38, 30), (50, 34), (78, 34), (90, 30), (102, 24), (114, 30), (118, 46), (104, 52),
            (96, 46), (86, 44), (42, 44), (32, 46), (24, 52)]
    out += solid(art, hand, RED_PL, hl=.5, dots=1, lc=(.4, .25), r=.85, k=.8)
    out += fold(art, [(42, 42), (64, 43), (86, 42)], 2, '#7a0a14', .35)
    return out


def receiver(art):
    out = [shadow(art, 64, 118, 40, 4, .2)]
    # the handset alone, turned: the ear cup at the top right, the mouth cup at the bottom left, one solid
    pts = [(78, 8), (98, 12), (116, 26), (118, 38), (102, 46), (90, 40), (82, 38), (60, 52), (44, 74), (40, 86), (46, 92),
           (52, 104), (42, 120), (26, 120), (10, 102), (8, 82), (18, 54), (40, 28), (62, 14)]
    out += solid(art, pts, RED_PL, hl=.5, dots=1, lc=(.35, .25), r=.85, k=.85)
    out += fold(art, [(84, 32), (100, 36), (112, 34)], 2.4, '#7a0a14', .35)
    out += fold(art, [(42, 84), (36, 100), (40, 114)], 2.4, '#7a0a14', .35)
    return out


def pager(art):
    out = [shadow(art, 64, 108, 54, 5, .25)]
    out += slab(art, rrect_pts(10, 30, 108, 70, 14), (3, 6), DARK, face=lg(art, [(0, '#5a606a'), (1, '#262a31')], (10, 30), (118, 100)), hl=.35, dots=1)
    out.append(rect(20, 40, 88, 34, 6, '#14171c'))
    out.append(rect(23, 43, 82, 28, 4, lg(art, [(0, '#c8f0a0'), (1, '#7ac84a')], (23, 43), (105, 71))))
    for y, w in ((49, 54), (56, 70), (63, 40)):
        out.append(rect(28, y, w, 3, 1, '#2a5a1a', .75))
    for x, col in ((32, '#9aa2ae'), (56, '#9aa2ae'), (88, '#e8303a')):
        out.append(rect(x - 10, 80, 20 if x < 80 else 24, 10, 5, art.lin([(0, lighter(col, .4)), (1, deeper(col, .2))])))
    return out


def fax(art):
    out = [shadow(art, 64, 116, 56, 6, .25)]
    # the sheet coming out of the top, the grey body with a display and keypad, the handset on the left
    out.append(path(poly_d([(54, 6), (98, 6), (100, 40), (52, 40)]), lg(art, [(0, '#ffffff'), (1, '#e2dcd0')], (0, 6), (0, 40))))
    for y in (14, 20, 26):
        out.append(rect(60, y, 30, 2, 1, '#9a9488', .7))
    body = rrect_pts(8, 34, 112, 76, 10)
    out += slab(art, body, (3, 6), GREY_PL, hl=.35, dots=1)
    out.append(rect(46, 36, 60, 6, 3, '#4a525e'))
    out += solid(art, [(14, 44), (30, 40), (36, 52), (34, 92), (30, 104), (14, 100), (12, 72)], DARK, hl=.35, k=.7)
    out.append(rect(48, 50, 56, 18, 3, lg(art, [(0, '#c8f0ff'), (1, '#6ab8e8')], (48, 50), (104, 68))))
    for r in range(3):
        for c in range(4):
            out.append(rect(50 + c * 14, 74 + r * 10, 10, 7, 2, art.lin([(0, '#ffffff'), (1, '#9aa2ae')])))
    return out


def _battery(art, level, col):
    out = [shadow(art, 64, 98, 54, 5, .25)]
    case = rrect_pts(8, 36, 104, 56, 12)
    out += slab(art, case, (2, 5), DARK, face=lg(art, [(0, '#4a505a'), (1, '#1a1d22')], (8, 36), (112, 92)), hl=0)
    out.append(rect(112, 52, 10, 24, 4, art.tube(CHROME, 0, 52, 0, 76, user=True) if False else lg(art, [(0, '#c9ced6'), (1, '#4a525e')], (0, 52), (0, 76))))
    out.append(rect(14, 42, 92, 44, 8, '#0c0d10'))
    w = 88 * max(level, .24)
    m = M(col)
    out.append(rect(16, 44, w, 40, 6, lg(art, [(0, lighter(col, .45)), (.45, col), (1, deeper(col, .3))], (0, 44), (0, 84))))
    out.append(rect(20, 47, w - 8 if w > 12 else 2, 5, 2.5, WHITE, .45))
    out.append(glass(art, case, '#ffffff', hl=.35, dots=1, edge=0))
    return out


def battery(art):
    return _battery(art, 1, '#4cd05a')


def low_battery(art):
    return _battery(art, .2, '#ee3a3a')


def plug(art):
    out = [shadow(art, 64, 122, 30, 4, .2)]
    # the cable coming down, the moulded plug body with its grip ridges, the two brass pins
    out += pipe(art, [(64, 84), (64, 100), (56, 112), (40, 120)], 8, DARK)
    for x in (49, 79):
        out.append(rect(x - 5.5, 4, 11, 34, 3, art.tube(BRASS, x - 5.5, 0, x + 5.5, 0, user=True)))
        out.append(rect(x - 3.5, 7, 2.2, 26, 1.1, WHITE, .6))
    body = [(34, 36), (64, 32), (94, 36), (92, 60), (82, 80), (72, 88), (56, 88), (46, 80), (36, 60)]
    out += solid(art, body, BLACK, hl=.4, dots=1, lc=(.38, .25), r=.85, k=.7)
    for y in (56, 64, 72):
        out += fold(art, [(44, y), (64, y + 1), (84, y)], 1.8, '#000000', .35)
    return out


def laptop(art):
    out = [shadow(art, 64, 114, 60, 6, .25)]
    # the lid with the screen, then the base in perspective with the keyboard and the trackpad
    lid = rrect_pts(20, 14, 88, 62, 6)
    out += slab(art, lid, (0, 3), GREY_PL, hl=0, coat=False)
    out.append(rect(24, 18, 80, 54, 3, '#14171c'))
    sp = [(27, 21), (101, 21), (101, 69), (27, 69)]
    out += screen_content(art, 27, 21, 101, 69)
    out.append(reflection(sp, 27, 21, 101, 69, .12))
    base = [(20, 78), (108, 78), (124, 104), (4, 104)]
    out.append(path(poly_d([(4, 104), (124, 104), (122, 109), (6, 109)]), lg(art, [(0, '#a8b0bc'), (1, '#6a7280')], (0, 104), (0, 109))))
    out.append(path(poly_d(base), lg(art, [(0, '#f6f8fa'), (1, '#c9ced6')], (0, 78), (0, 104))))
    kb = [(26, 81), (102, 81), (110, 94), (18, 94)]
    out.append(path(poly_d(kb), '#4a525e'))
    for r in range(3):
        y0 = 82.4 + r * 4
        t0, t1 = (y0 - 81) / 13, (y0 + 3 - 81) / 13
        for c in range(12):
            u0, u1 = c / 12 + .006, (c + 1) / 12 - .006
            def P(u, t):
                return (26 + (18 - 26) * t + ((102 + 8 * t) - (26 - 8 * t)) * u, 81 + 13 * t)
            out.append(path(poly_d([P(u0, t0), P(u1, t0), P(u1, t1), P(u0, t1)]), '#e8ecf0'))
    out.append(path(poly_d([(52, 96), (76, 96), (78, 102), (50, 102)]), '#b8c0cc'))
    out.append(path(poly_d(base), art.lin([(0, WHITE, .3), (.4, WHITE, 0)])))
    return out


def desktop(art):
    out = [shadow(art, 64, 118, 40, 5, .25)]
    # the stand and its foot, the monitor with a thin bezel and the sky wallpaper
    out.append(path(poly_d([(56, 84), (72, 84), (76, 108), (52, 108)]), lg(art, [(0, '#e2e6ec'), (1, '#8a929e')], (52, 0), (76, 0))))
    out.append(ellipse(64, 110, 28, 6, lg(art, [(0, '#ffffff'), (1, '#8a929e')], (36, 104), (92, 116))))
    mon = rrect_pts(6, 14, 116, 76, 8)
    out += slab(art, mon, (2, 4), GREY_PL, hl=.3, dots=1)
    out.append(rect(12, 20, 104, 60, 3, '#14171c'))
    sp = [(15, 23), (113, 23), (113, 77), (15, 77)]
    out += screen_content(art, 15, 23, 113, 77)
    out.append(reflection(sp, 15, 23, 113, 77, .12))
    out.append(circle(64, 85, 1.8, '#8a929e'))
    return out


def printer(art):
    out = [shadow(art, 64, 118, 58, 6, .25)]
    # the paper standing in the back tray, the dark printer body, the printed sheet coming out of the front
    out.append(path(poly_d([(32.8, 13), (95.2, 13), (97.2, 40), (30.8, 40)]), '#a8a090'))
    out.append(path(poly_d([(34, 14.2), (94, 14.2), (96, 40), (32, 40)]), lg(art, [(0, '#ffffff'), (1, '#e2dcd0')], (0, 14), (0, 40))))
    body = rrect_pts(6, 34, 116, 52, 10)
    out += slab(art, body, (2, 5), DARK, face=lg(art, [(0, '#6a707c'), (.5, '#3a3f48'), (1, '#262a31')], (0, 34), (0, 86)), hl=.35, dots=1)
    out.append(rect(10, 38, 108, 8, 4, lg(art, [(0, '#8a909a'), (1, '#4a505a')], (0, 38), (0, 46))))
    out.append(rect(18, 62, 92, 8, 3, '#0c0d10'))
    out.append(circle(102, 52, 3, '#4cd05a'))
    sheet = [(24, 66), (104, 66), (110, 116), (18, 116)]
    out.append(path(poly_d(sheet), lg(art, [(0, '#e8e2d6'), (.2, '#ffffff'), (1, '#f2ede4')], (0, 66), (0, 116))))
    for k, w in enumerate((60, 70, 50, 66)):
        y = 78 + k * 9
        out.append(path(poly_d([(30 - k * 1.1, y), (30 - k * 1.1 + w, y), (30 - k * 1.1 + w, y + 3), (30 - k * 1.1, y + 3)]), '#9aa2ae', .8))
    return out


def keyboard(art):
    out = [shadow(art, 64, 102, 60, 6, .25)]
    # a keyboard seen from the front and above: the case, rows of keycaps (each a small raised block)
    case = [(14, 36), (114, 36), (124, 92), (4, 92)]
    out.append(path(poly_d([(4, 92), (124, 92), (123, 98), (5, 98)]), lg(art, [(0, '#a8b0bc'), (1, '#6a7280')], (0, 92), (0, 98))))
    out.append(path(poly_d(case), lg(art, [(0, '#f2f4f7'), (1, '#c4cad4')], (0, 36), (0, 92))))
    rows = 5
    sh, tops = '', ''
    for r in range(rows):
        t0, t1 = (r + .15) / rows, (r + .85) / rows
        n = 12 if r < 4 else 1
        for c in range(n):
            u0, u1 = (.25, .75) if r == 4 else ((c + .1) / n, (c + .9) / n)

            def P(u, t):
                xl, xr = 18 + (8 - 18) * t, 110 + (120 - 110) * t
                return xl + (xr - xl) * u, 40 + 48 * t
            top = [P(u0, t0), P(u1, t0), P(u1, t1), P(u0, t1)]
            sh += poly_d([(x, y + 1.8) for x, y in top])
            tops += poly_d(top)
    out.append(path(sh, '#8a929e'))
    out.append(path(tops, lg(art, [(0, '#ffffff'), (1, '#e4e8ec')], (0, 40), (0, 88))))
    out.append(glass(art, case, '#ffffff', hl=.25, dots=0, edge=0))
    return out


def mouse(art):
    out = [shadow(art, 66, 116, 34, 6, .25)]
    out += pipe(art, [(64, 26), (66, 14), (78, 6), (96, 8)], 4, DARK, hi=.3)
    # one smooth shell (an egg seen from above and a little in front), the button split and the scroll wheel
    shell = [(64, 24), (84, 28), (96, 46), (98, 76), (90, 102), (64, 114), (38, 102), (30, 76), (32, 46), (44, 28)]
    out += solid(art, shell, GREY_PL, hl=.5, dots=1, lc=(.38, .28), r=.85)
    out += fold(art, [(64, 26), (64, 44), (64, 62)], 1.6, '#6a7482', .5)
    out += fold(art, [(33, 62), (64, 66), (95, 62)], 1.6, '#6a7482', .35)
    out.append(rect(60.5, 34, 7, 16, 3.5, lg(art, [(0, '#5a606a'), (1, '#14171c')], (60, 0), (68, 0))))
    return out


def trackball(art):
    out = [shadow(art, 64, 112, 56, 6, .25)]
    base = [(10, 92), (16, 70), (40, 60), (88, 60), (112, 70), (118, 92), (110, 104), (64, 108), (18, 104)]
    out += solid(art, base, DARK, hl=.35, lc=(.4, .25), r=.85, k=.6)
    out.append(ellipse(56, 70, 32, 10, '#0c0d10'))
    out.append(circle(56, 50, 30, art.ball(M('#ee3040', '#ffb8b8'), .36, .3, .8)))
    out.append(glass(art, circle_pts(56, 50, 30), '#ff9a9a', element=lambda f: circle(56, 50, 30, f), hl=.55, dots=1))
    out += solid(art, [(92, 72), (108, 72), (112, 84), (104, 92), (92, 90)], GREY_PL, hl=.3, k=.6, edge=.2)
    return out


def minidisc(art):
    out = [shadow(art, 64, 116, 50, 5, .25)]
    case = rrect_pts(12, 12, 104, 100, 8)
    out += slab(art, case, (3, 5), DARK, face=lg(art, [(0, '#5a606a'), (1, '#262a31')], (12, 12), (116, 112)), hl=.35)
    # the metal shutter window showing the disc, the red label strip
    out.append(rect(36, 18, 56, 54, 4, art.lin([(0, '#f4f6f9'), (.5, '#b8bec8'), (1, '#6e7684')], 0, 0, 1, 1)))
    out.append(circle(64, 45, 21, art.rad([(0, '#ffffff'), (.3, '#d8e0ea'), (.6, '#a8b4c4'), (1, '#6a7688')], .4, .35, .7)))
    out.append(path(band_d(64, 45, 15, 6, 200, 250), '#ff9ad8', .35))
    out.append(path(band_d(64, 45, 15, 6, 20, 70), '#9adfff', .4))
    out.append(circle(64, 45, 5, '#3a3f48'))
    out.append(rect(22, 82, 84, 22, 3, lg(art, [(0, '#ff6a6a'), (1, '#c81a2a')], (0, 82), (0, 104))))
    out.append(rect(30, 88, 50, 3, 1.5, WHITE, .7))
    return out


def floppy(art):
    out = [shadow(art, 64, 116, 50, 5, .25)]
    case = [(12, 12), (106, 12), (116, 22), (116, 112), (12, 112)]
    out += slab(art, rounded_pts(case, 5), (3, 5), M('#2f6fe0'), hl=.35, dots=1)
    out.append(path(poly_d(rounded_pts([(34, 12), (92, 12), (92, 44), (34, 44)], 2)), art.lin([(0, '#f4f6f9'), (.5, '#b8bec8'), (1, '#6e7684')], 0, 0, 1, 1)))
    out.append(rect(74, 16, 10, 24, 2, '#2a2e35'))
    out.append(path(poly_d(rounded_pts([(24, 58), (104, 58), (104, 112), (24, 112)], 4)), lg(art, [(0, '#ffffff'), (1, '#e2dcd0')], (0, 58), (0, 112))))
    out.append(rect(24, 58, 80, 7, 0, '#ee3a3a'))
    for y in (74, 84, 94):
        out.append(rect(32, y, 64, 2.4, 1.2, '#9aa2ae', .8))
    return out


def _disc(art, rim, tint):
    out = [shadow(art, 66, 116, 48, 6, .22)]
    # a disc tilted a little towards us. The recording side is mirror-like: where the light catches it, two
    # opposite streaks through the hub split it into a rainbow that runs from the hub out to the rim (violet
    # inside, red outside), fading softly at their sides; the clear hub ring and the hole in the middle
    cx, cy, rx, ry = 64, 62, 56, 52
    out.append(ellipse(cx + 2, cy + 4, rx, ry, '#3a3f48', .25))
    out.append(ellipse(cx, cy, rx, ry, art.rad(rim, .4, .36, .7)))
    if tint:
        rainbow = [(0, tint), (.3, tint), (.6, '#ffffff'), (1, tint)]
    else:
        rainbow = [(0, '#b07aff'), (.32, '#5aa8ff'), (.48, '#4ae0e0'), (.62, '#7aeb6a'), (.76, '#ffe24a'), (.88, '#ffa04a'), (1, '#ff6a9a')]
    fill = rg(art, rainbow, cx, cy, rx)
    fall = (.15, .35, .6, .85, .95, .85, .6, .35, .15)
    for mid in (128, 308):
        for k, op in enumerate(fall):
            a0 = mid - 31.5 + k * 7
            pts = ellipse_pts(cx, cy, rx * .96, ry * .96, 3, a0=a0, a1=a0 + 7) + ellipse_pts(cx, cy, rx * .3, ry * .3, 2, a0=a0 + 7, a1=a0)
            out.append(path(poly_d(pts), fill, op * (.8 if tint else 1)))
    # a faint second pair of streaks across, and the fine edge of the data area
    for mid in (38, 218):
        for k, op in enumerate((.1, .2, .1)):
            a0 = mid - 9 + k * 6
            pts = ellipse_pts(cx, cy, rx * .96, ry * .96, 3, a0=a0, a1=a0 + 6) + ellipse_pts(cx, cy, rx * .3, ry * .3, 2, a0=a0 + 6, a1=a0)
            out.append(path(poly_d(pts), fill, op))
    out.append(path(ring_d(cx, cy, rx * .965, rx * .94, ry / rx), '#ffffff', .5))
    out.append(ellipse(cx, cy, rx * .3, ry * .3, '#8a96a8', .35))
    out.append(ellipse(cx, cy, rx * .27, ry * .27, art.lin([(0, '#ffffff', .95), (1, '#c8ccd4', .9)], 0, 0, 1, 1)))
    out.append(ellipse(cx, cy, rx * .17, ry * .17, art.lin([(0, '#d8dee6'), (1, '#ffffff')], 0, 0, 1, 1)))
    out.append(ellipse(cx, cy, rx * .1, ry * .1, '#f3efe6'))
    out.append(ellipse(cx, cy, rx * .1, ry * .1, art.lin([(0, '#6a7280'), (1, '#c8ccd4')], 0, 0, 1, 1)))
    out.append(path(poly_d(clip([(10, 70), (70, 8), (80, 10), (14, 80)], ellipse_pts(cx, cy, rx, ry, 40))), WHITE, .35))
    return out


def optical_disk(art):
    return _disc(art, [(0, '#ffffff'), (.5, '#dfe5ec'), (.85, '#aab4c2'), (1, '#8a96a8')], None)


def dvd(art):
    return _disc(art, [(0, '#fff8d0'), (.5, '#ffd84a'), (.85, '#e8a414'), (1, '#b87a06')], '#fff2a0')


def abacus(art):
    out = [shadow(art, 64, 118, 56, 5, .25)]
    cols = ['#ee3a3a', '#ff9a2a', '#ffd23a', '#4cc85a', '#3a8af0', '#a85ae8']
    # the rods with their beads, the divider bar, inside a wooden frame
    for r in range(6):
        y = 26 + r * 14.6
        out.append(rect(16, y - 1.2, 96, 2.4, 1.2, '#b8bec8'))
        for k in range(4):
            x = 26 + k * 13 + (0 if r % 2 else 4)
            if k == 3:                          # one bead pushed across the divider, fully on its rod
                x = 90 + (r * 5) % 14
            out.append(ellipse(x, y, 6, 6, art.ball(M(cols[r]), .38, .3, .8)))
    out.append(rect(78, 18, 4, 92, 2, art.tube(DWOOD, 78, 0, 82, 0, user=True)))
    frame = rrect_pts(6, 10, 116, 106, 8)
    inner = rrect_pts(15, 18, 98, 90, 3)[::-1]
    out.append(path(poly_d(frame) + poly_d(inner), lg(art, [(0, '#e2a86a'), (.5, '#b8743a'), (1, '#7a4a20')], (6, 10), (122, 116))))
    out.append(path(poly_d([(x + 2, y + 3) for x, y in inner[::-1]]) + poly_d(inner), '#3a2008', .0))
    out.append(glass(art, frame, '#ffd8a0', hl=.3, dots=0, edge=.2))
    return out


DRAW = {
    '1f4f2': phone_arrow, '260e': telephone, '1f4de': receiver, '1f4df': pager, '1f4e0': fax, '1f50b': battery,
    '1faab': low_battery, '1f50c': plug, '1f4bb': laptop, '1f5a5': desktop, '1f5a8': printer, '2328': keyboard,
    '1f5b1': mouse, '1f5b2': trackball, '1f4bd': minidisc, '1f4be': floppy, '1f4bf': optical_disk, '1f4c0': dvd,
    '1f9ee': abacus,
}
