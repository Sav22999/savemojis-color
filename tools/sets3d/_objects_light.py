"""SavEmojis Color 3D (style B) — objects: light and video (🎥 🎞️ 📽️ 🎬 📺 📷 📸 📹 📼 🔍 🔎 🕯️ 🔦 🏮 🪔)."""

from sets3d._objects_k import *  # noqa: F401,F403
from sets3d._objects_tech import screen_fill, reflection, GREY_PL

LENS_GLASS = [(0, '#bfe8ff'), (.35, '#3a7ad8'), (.75, '#14204a'), (1, '#05070e')]


@marked('flame', at=lambda art, x, y, *r, **k: dict(x=x, y=y))
def flame(art, x, y, s=1.0, glow_=True):
    """A candle flame standing at (x, y) (its base): a soft glow, the orange outer flame, the pale core."""
    out = []
    if glow_:
        out += mark('glow', [circle(x, y - 12 * s, 22 * s, art.fade('#ffd25a', .45))])
    out.append(path(smooth_d([(x, y - 26 * s), (x + 7 * s, y - 10 * s), (x + 5 * s, y - 1 * s), (x, y + 1 * s), (x - 5 * s, y - 1 * s),
                              (x - 7 * s, y - 10 * s)], k=.8), lg(art, [(0, '#ff8a1e'), (.55, '#ffc83a'), (1, '#fff2b0')], (x, y - 26 * s), (x, y))))
    out.append(path(smooth_d([(x, y - 13 * s), (x + 3 * s, y - 4 * s), (x, y - .5 * s), (x - 3 * s, y - 4 * s)], k=.8), '#fffbe8', .9))
    return out


def lens(art, cx, cy, r, ring=True):
    """A camera lens seen from the front: the black barrel ring, the deep glass with its coloured reflections."""
    out = []
    if ring:
        out.append(circle(cx, cy, r, art.lin([(0, '#8a909a'), (.5, '#2a2e35'), (1, '#0c0d10')], 0, 0, 1, 1)))
        out.append(circle(cx, cy, r * .82, art.lin([(0, '#0c0d10'), (1, '#4a505a')], 0, 0, 1, 1)))
    out.append(circle(cx, cy, r * .7, art.rad(LENS_GLASS, .4, .36, .65)))
    out.append(ellipse(cx - r * .25, cy - r * .28, r * .22, r * .13, WHITE, .8, -35))
    out.append(circle(cx + r * .28, cy + r * .26, r * .08, WHITE, .5))
    out.append(path(band_d(cx, cy, r * .55, r * .08, 20, 80), '#b06aff', .35))
    return out


def _reel(art, cx, cy, r):
    out = [circle(cx + 1.5, cy + 2.5, r, '#000000', .25), circle(cx, cy, r, art.lin([(0, '#8a909a'), (.5, '#3a3f48'), (1, '#14171c')], 0, 0, 1, 1))]
    for k in range(5):
        x, y = polar(cx, cy, r * .55, k * 72 - 90)
        out.append(circle(x, y, r * .2, '#0c0d10'))
    out.append(circle(cx, cy, r * .16, art.ball(CHROME)))
    out.append(path(band_d(cx, cy, r * .88, r * .1, 200, 260), WHITE, .4))
    return out


def movie_camera(art):
    out = [shadow(art, 60, 116, 52, 5, .25)]
    out += _reel(art, 38, 34, 20)
    out += _reel(art, 80, 32, 22)
    body = [(14, 58), (86, 58), (92, 64), (92, 102), (86, 108), (14, 108), (8, 102), (8, 64)]
    out += slab(art, rounded_pts(body, 6), (3, 5), DARK, face=lg(art, [(0, '#5a606a'), (1, '#1e2228')], (8, 58), (92, 108)), hl=.35, dots=1)
    # the lens hood flaring forward on the right
    out.append(path(poly_d([(92, 70), (120, 58), (120, 108), (92, 96)]), lg(art, [(0, '#4a505a'), (1, '#14171c')], (92, 58), (120, 108))))
    out.append(ellipse(120, 83, 5, 25, art.rad([(0, '#3a7ad8'), (.6, '#14204a'), (1, '#4a505a')], .4, .4, .6)))
    out.append(rect(20, 70, 22, 10, 3, '#e8303a'))
    out.append(circle(74, 84, 6, art.ball(CHROME)))
    return out


def film_frames(art):
    out = [shadow(art, 64, 118, 44, 4, .2)]
    g = []
    g.append(rect(-24, -60, 48, 120, 3, lg(art, [(0, '#4a505a'), (.5, '#2a2e35'), (1, '#14171c')], (-24, 0), (24, 0))))
    for k in range(10):
        y = -55 + k * 11.6
        for x in (-20, 15):
            g.append(rect(x, y, 5, 6, 1.2, '#f3efe6'))
    for k, (sky, ground) in enumerate((('#8ad0ff', '#4cc85a'), ('#ffb86a', '#e8603a'), ('#8ad0ff', '#2fa3e0'))):
        y = -54 + k * 37
        g.append(rect(-12, y, 24, 32, 2, lg(art, [(0, lighter(sky, .3)), (1, sky)], (0, y), (0, y + 32))))
        g.append(path(poly_d([(-12, y + 32), (-12, y + 22), (-4, y + 14), (4, y + 22), (12, y + 16), (12, y + 32)]), ground))
        g.append(circle(5, y + 8, 4, '#fff2a0'))
    g.append(glass(art, [(-24, -60), (24, -60), (24, 60), (-24, 60)], '#ffffff', hl=.35, dots=1, edge=0))
    out.append(group(g, 'translate(64 62) rotate(-30) scale(.95)'))
    return out


def projector(art):
    out = [shadow(art, 60, 116, 52, 5, .25)]
    # the light beam spreading to the right, behind everything
    out.append(path(poly_d([(98, 78), (126, 56), (126, 112), (98, 92)]), lg(art, [(0, '#fff6c0', .9), (1, '#fff6c0', 0)], (98, 0), (126, 0))))
    out += _reel(art, 36, 34, 20)
    out += _reel(art, 76, 30, 22)
    out.append(bar(art, (36, 50), (44, 62), 3, DARK))
    out.append(bar(art, (76, 48), (70, 62), 3, DARK))
    body = [(12, 60), (88, 60), (94, 66), (94, 104), (88, 110), (12, 110), (6, 104), (6, 66)]
    out += slab(art, rounded_pts(body, 6), (3, 5), GREY_PL, hl=.35, dots=1)
    out += cylinder(art, 98, 72, 98, 7, 13, DARK, top=False, coat=False) if False else []
    out.append(rect(90, 74, 12, 22, 3, art.tube(DARK, 0, 74, 0, 96, user=True) if False else lg(art, [(0, '#6a707c'), (1, '#14171c')], (0, 74), (0, 96))))
    out.append(ellipse(102, 85, 3.6, 11, art.rad([(0, '#fffbe0'), (.6, '#ffe27a'), (1, '#c8a040')], .45, .45, .6)))
    for y in (74, 82, 90, 98):
        out.append(rect(14, y, 26, 2.4, 1.2, '#8a929e', .6))
    out.append(circle(60, 86, 7, art.ball(DARK)))
    return out


def clapper(art):
    out = [shadow(art, 64, 118, 52, 5, .25)]
    # the slate with its chalk lines, the striped clapstick hinged at the top left and lifted open
    slate = rrect_pts(12, 46, 104, 66, 6)
    out += slab(art, slate, (3, 5), BLACK, face=lg(art, [(0, '#4a505a'), (1, '#14171c')], (12, 46), (116, 112)), hl=.3)
    for y in (66, 82, 98):
        out.append(rect(20, y, 88, 2, 1, '#e8ecf0', .7))
    out.append(rect(60, 58, 2, 48, 1, '#e8ecf0', .5))
    out.append(path(poly_d(strip_pts([(12, 46), (116, 46)], 10)), lg(art, [(0, '#3a3f48'), (1, '#0c0d10')], (0, 41), (0, 51))))
    for k in range(5):
        x = 22 + k * 20
        out.append(path(poly_d([(x, 41), (x + 10, 41), (x + 4, 51), (x - 6, 51)]), '#ffffff'))
    stick = [(10, 38), (114, 14), (116, 24), (12, 48)]
    out.append(path(poly_d([(x + 1, y + 4) for x, y in stick]), '#000000', .3))
    out.append(path(poly_d(stick), lg(art, [(0, '#4a505a'), (1, '#0c0d10')], (0, 14), (0, 48))))
    for k in range(5):
        u0, u1 = .08 + k * .19, .17 + k * .19
        a, b = lerp((10, 38), (114, 14), u0), lerp((10, 38), (114, 14), u1)
        c, d_ = lerp((12, 48), (116, 24), u1 - .06), lerp((12, 48), (116, 24), u0 - .06)
        out.append(path(poly_d([a, b, c, d_]), '#ffffff'))
    out.append(circle(14, 44, 4, art.ball(CHROME)))
    return out


def television(art):
    out = [shadow(art, 64, 118, 54, 5, .25)]
    for a, b in (((60, 24), (40, 4)), ((68, 24), (92, 6))):
        out.append(bar(art, a, b, 2.6, CHROME))
        out.append(circle(b[0], b[1], 3, art.ball(CHROME)))
    out += solid(art, [(48, 26), (64, 18), (80, 26), (76, 30), (52, 30)], DARK, hl=.2, k=.6, edge=0)
    cab = rrect_pts(6, 28, 116, 82, 12)
    out += slab(art, cab, (3, 6), WOOD, hl=.4, dots=1)
    out.append(path(poly_d(rrect_pts(14, 36, 78, 66, 14)), '#2a1408'))
    sp = rrect_pts(17, 39, 72, 60, 12)
    out.append(path(poly_d(sp), screen_fill(art, 17, 39, 89, 99)))
    out.append(path(smooth_d([(17, 86), (40, 74), (66, 80), (89, 68), (89, 99), (17, 99)], k=.6), '#ffffff', .15))
    out.append(reflection(sp, 17, 39, 89, 99, .22))
    for y in (52, 72):
        out.append(circle(106, y, 6.5, '#5a3418', .4))
        out.append(circle(106, y - .5, 6, art.ball(M('#f6e8d0'))))
    for k in range(4):
        out.append(rect(98, 84 + k * 4.5, 16, 2, 1, '#5a3418', .55))
    return out


def _camera(art, flash=False):
    out = [shadow(art, 64, 114, 56, 5, .25)]
    out += solid(art, [(22, 30), (42, 30), (46, 38), (18, 38)], DARK, hl=.2, k=.4, edge=0)
    out += solid(art, [(48, 22), (80, 22), (88, 36), (40, 36)], DARK, hl=.3, k=.4, edge=0)
    out.append(rect(90, 28, 14, 8, 3, '#e8303a'))
    body = rrect_pts(6, 34, 116, 74, 12)
    out += slab(art, body, (3, 5), DARK, face=lg(art, [(0, '#5a606a'), (.5, '#2e3239'), (1, '#16191e')], (6, 34), (122, 108)), hl=.35, dots=1)
    out.append(path(poly_d(rrect_pts(6, 34, 116, 16, 8)[:12] + [(122, 50), (6, 50)]), lg(art, [(0, '#f4f6f9'), (1, '#9aa2ae')], (0, 34), (0, 50))))
    out.append(rect(6, 46, 116, 4, 0, '#c9ced6'))
    out.append(rect(16, 56, 14, 8, 2, lg(art, [(0, '#a8e0ff'), (1, '#2a5a8a')], (16, 56), (30, 64))))
    out += lens(art, 64, 76, 28)
    if flash:
        st = [polar(104, 18, 20 if i % 2 == 0 else 7, i * 30 - 90) for i in range(12)]
        out.append(circle(104, 18, 26, art.fade('#fff2a0', .85)))
        out.append(path(poly_d(st), lg(art, [(0, '#fffbe0'), (1, '#ffc21e')], (88, 2), (120, 34))))
        out.append(circle(104, 18, 6.5, WHITE))
    return out


def camera(art):
    return _camera(art)


def camera_flash(art):
    return _camera(art, True)


def video_camera(art):
    out = [shadow(art, 66, 114, 54, 5, .25)]
    # the camcorder body, the lens barrel to the left, the viewfinder on top at the back, the side screen open
    out += solid(art, [(70, 22), (100, 20), (104, 34), (72, 38)], DARK, hl=.3, k=.5, edge=0)
    body = rrect_pts(30, 34, 76, 56, 12)
    out += slab(art, body, (3, 5), DARK, face=lg(art, [(0, '#5a606a'), (1, '#1e2228')], (30, 34), (106, 90)), hl=.35, dots=1)
    out.append(path(poly_d([(8, 44), (32, 40), (32, 84), (8, 80)]), lg(art, [(0, '#6a707c'), (.5, '#2e3239'), (1, '#14171c')], (0, 40), (0, 84))))
    out.append(ellipse(8, 62, 6, 18, art.rad(LENS_GLASS, .4, .38, .6)))
    out.append(ellipse(6, 56, 2, 5, WHITE, .7, 10))
    scr = [(106, 42), (124, 46), (124, 82), (106, 84)]
    out.append(path(poly_d(scr), '#14171c'))
    out.append(path(poly_d([(108, 45), (122, 48), (122, 79), (108, 81)]), screen_fill(art, 108, 45, 122, 81)))
    out.append(circle(44, 46, 3, '#e8303a'))
    out.append(rect(40, 92, 56, 10, 5, lg(art, [(0, '#4a505a'), (1, '#14171c')], (0, 92), (0, 102))))
    return out


def videocassette(art):
    out = [shadow(art, 64, 108, 58, 5, .25)]
    case = rrect_pts(6, 28, 116, 74, 6)
    out += slab(art, case, (3, 5), BLACK, face=lg(art, [(0, '#4a505a'), (1, '#16191e')], (6, 28), (122, 102)), hl=.35)
    out.append(rect(18, 34, 92, 30, 3, lg(art, [(0, '#ffffff'), (1, '#e2dcd0')], (0, 34), (0, 64))))
    out.append(rect(18, 34, 92, 8, 2, '#ee3a3a'))
    for y, w in ((48, 60), (55, 40)):
        out.append(rect(26, y, w, 2.6, 1.3, '#9aa2ae'))
    out.append(rect(30, 70, 68, 22, 4, '#0c0d10'))
    for x, r in ((46, 9), (82, 6)):
        out.append(circle(x, 81, r + 2.5, '#3a2a20'))
        out.append(circle(x, 81, r, art.ball(M('#e8ecf0'))))
        for k in range(6):
            px, py = polar(x, 81, r * .6, k * 60)
            out.append(circle(px, py, 1.1, '#5a606a'))
    out.append(rect(30, 70, 68, 22, 4, art.lin([(0, WHITE, .25), (.5, WHITE, 0)], 0, 0, 1, 1)))
    return out


def _magnifier(art, flip=False):
    out = [shadow(art, 72, 118, 40, 4, .2)]
    c, r = (48, 48), 34
    a, b = (76, 76), (112, 112)
    out.append(path(capsule_d(a, b, 7, 9), side_gradient(art, BLACK, a, b, 9)))
    out.append(path(capsule_d((70, 70), (80, 80), 5.5), side_gradient(art, CHROME, (70, 70), (80, 80), 5.5)))
    out.append(circle(c[0] + 1.5, c[1] + 3, r, '#0a2a4a', .2))
    out.append(circle(c[0], c[1], r - 4, art.rad([(0, '#ffffff', .6), (.7, '#d8f0ff', .65), (1, '#8ac4ec', .85)], .4, .35, .7)))
    out.append(path(poly_d(clip([(10, 54), (46, 12), (62, 12), (14, 72)], circle_pts(c[0], c[1], r - 4, 40))), WHITE, .7))
    ring = (f'M{c[0] + r} {c[1]}A{r} {r} 0 1 1 {c[0] - r} {c[1]}A{r} {r} 0 1 1 {c[0] + r} {c[1]}Z'
            f'M{c[0] + r - 6} {c[1]}A{r - 6} {r - 6} 0 1 0 {c[0] - r + 6} {c[1]}A{r - 6} {r - 6} 0 1 0 {c[0] + r - 6} {c[1]}Z')
    out.append(path(ring, art.lin([(0, '#6aa8ff'), (.5, '#2a62d0'), (1, '#12307a')], 0, 0, 1, 1)))
    out.append(path(band_d(c[0], c[1], r - 3, 2, 190, 260), WHITE, .5))
    if flip:
        return [group(out, 'translate(128 0) scale(-1 1)')]
    return out


def magnifier_left(art):
    return _magnifier(art)


def magnifier_right(art):
    return _magnifier(art, True)


def candle(art):
    out = [shadow(art, 64, 118, 46, 5, .25)]
    # the brass dish with its finger ring, the white wax candle with soft drips, the wick and the flame
    out.append(path(band_d(108, 104, 8, 4, 270, 450 + 60), lg(art, [(0, '#fff2b0'), (1, '#b07a10')], (100, 96), (116, 112))))
    out.append(ellipse(64, 108, 48, 11, lg(art, [(0, '#fff2b0'), (.5, '#e8b030'), (1, '#9a6a10')], (16, 97), (112, 119))))
    out.append(ellipse(64, 106, 40, 8, lg(art, [(0, '#c08a20'), (1, '#ffe27a')], (24, 98), (104, 114))))
    wax = M('#fff4e2', '#ffffff')
    out += cylinder(art, 64, 48, 106, 17, 5, wax, top=False, hl=.4)
    out.append(ellipse(64, 48, 17, 5, lg(art, [(0, '#ffffff'), (1, '#ecdcc0')], (47, 43), (81, 53))))
    for x, h in ((52, 18), (70, 26), (78, 12)):
        out.append(path(capsule_d((x, 49), (x, 49 + h), 2.6, 3.2), lg(art, [(0, '#ffffff'), (1, '#e8d8bc')], (x - 3, 0), (x + 3, 0))))
    out += crease(art, [(64, 48), (63.5, 44), (64.5, 40)], 1.6, '#2a1a0e', 1, soft=False)
    out += flame(art, 64, 40, 1.15)
    return out


def flashlight(art):
    out = [shadow(art, 70, 116, 40, 4, .22)]
    # the beam from the head, the red body tilted up to the left, the chrome head, the switch
    # the beam: a bright cone of light widening from the lens towards the top left
    out.append(path(poly_d([(36, 60), (0, 44), (0, 0), (44, 0), (60, 36)]), lg(art, [(0, '#ffe45a', .95), (.5, '#ffe866', .55), (1, '#fff2a0', .1)], (48, 48), (6, 6))))
    out.append(path(poly_d([(42, 54), (10, 30), (10, 10), (30, 10), (54, 42)]), lg(art, [(0, '#ffffff', .95), (1, '#fffbe0', 0)], (48, 48), (14, 14))))
    out.append(circle(47, 47, 22, art.fade('#fff2a0', .9)))
    a, b = (70, 70), (112, 112)
    out.append(path(capsule_d(a, b, 13, 12), side_gradient(art, RED, a, b, 13)))
    out.append(path(poly_d(strip_pts([(96, 96), (100, 100)], 25)), '#7a0a14', .35))
    out.append(path(capsule_d((48, 48), (72, 72), 19, 13), side_gradient(art, CHROME, (48, 48), (72, 72), 19)))
    out.append(ellipse(47, 47, 9, 20, art.rad([(0, '#ffffff'), (.5, '#fff6c0'), (1, '#e8c860')], .45, .45, .6), rot=45))
    out.append(rect(80, 72, 10, 7, 3, '#2a2e35', rot=(45, 85, 75)))
    return out


def lantern(art):
    out = mark('glow', [glow(art, 64, 62, 60, '#ff6a3a', .25)])
    # the gold cap and hanging ring, the ribbed red paper body, the bottom cap and the tassel
    out.append(path(band_d(64, 10, 6, 3, 180, 360), '#c88a20'))
    body = [(64, 18), (96, 26), (114, 50), (114, 74), (96, 98), (64, 106), (32, 98), (14, 74), (14, 50), (32, 26)]
    out += solid(art, body, M('#e8303a', '#ffb0a0'), hl=.4, lc=(.4, .3), r=.85, edge=.4)
    for k in range(1, 6):
        x = 14 + k * 100 / 6
        bow = (x - 64) * .35
        out += fold(art, [(64 + (x - 64) * .5, 20), (x + bow * .2, 62), (64 + (x - 64) * .5, 104)], 2.2, '#7a0a14', .3)
    out.append(rect(38, 14, 52, 12, 4, art.tube(GOLD, 38, 0, 90, 0, user=True)))
    out.append(rect(38, 98, 52, 12, 4, art.tube(GOLD, 38, 0, 90, 0, user=True)))
    out.append(path(poly_d([(58, 110), (70, 110), (74, 126), (54, 126)]), lg(art, [(0, '#ffd23a'), (1, '#c8780a')], (54, 0), (74, 0))))
    out.append(circle(64, 112, 4, art.ball(GOLD)))
    return out


def diya(art):
    out = [shadow(art, 64, 112, 50, 6, .25)]
    clay = M('#d8783a', '#ffc89a')
    # the clay bowl pinched into a spout on the right, the oil inside, the wick and the flame on the spout
    bowl = [(10, 70), (30, 64), (64, 62), (96, 64), (122, 56), (114, 74), (98, 92), (64, 106), (32, 100), (14, 86)]
    out += solid(art, bowl, clay, hl=.4, lc=(.4, .3), r=.85, k=.7)
    out.append(path(smooth_d([(16, 70), (40, 64), (70, 63), (96, 64), (118, 58), (100, 74), (64, 80), (30, 78)], k=.7),
                    lg(art, [(0, '#ffe27a'), (.6, '#e8a81a'), (1, '#b87a06')], (16, 58), (118, 80))))
    out.append(ellipse(50, 70, 16, 3.4, WHITE, .4))
    for x in (34, 54, 74, 92):
        out.append(path(poly_d([(x, 90 - (x - 64) * .1), (x + 6, 84), (x + 12, 90 - (x - 64) * .1), (x + 6, 96)]), '#fff2a0', .8))
    out += crease(art, [(112, 60), (114, 56), (116, 52)], 2, '#3a1a0e', 1, soft=False)
    out += flame(art, 115, 52, 1.1)
    return out


DRAW = {
    '1f3a5': movie_camera, '1f39e': film_frames, '1f4fd': projector, '1f3ac': clapper, '1f4fa': television,
    '1f4f7': camera, '1f4f8': fitted(camera_flash, 'translate(64 66) scale(0.9) translate(-64 -64)'), '1f4f9': video_camera, '1f4fc': videocassette, '1f50d': magnifier_left,
    '1f50e': magnifier_right, '1f56f': candle, '1f526': flashlight, '1f3ee': lantern, '1fa94': fitted(diya, 'translate(56 66) scale(.86) translate(-64 -64)'),
}
