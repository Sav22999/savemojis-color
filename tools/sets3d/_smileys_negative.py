"""SavEmojis Color 3D — smileys: face-negative (😤 😡 😠 🤬 😈 👿 💀 ☠️)."""

from sets3d._smileys_kit import *  # noqa: F401,F403

BONE = dict(hi='#ffffff', light='#fffcf2', base='#f1eadb', shade='#d8ccb4', deep='#ad9c80', bounce='#cbbd9f')
HORN = dict(hi='#c7a8ff', light='#9a72ee', base='#6f44cf', shade='#5530aa', deep='#3a1c7a', bounce='#5a36b0')


def glare(art, y=55, lid=.5, look=(0, 0), tilt=-8, m=None):
    """Narrowed glaring eyes (the lids slanting down to the nose) under brows pulled down hard in the middle."""
    return [eyes(art, y, 19, 9.4, 11.6, look=look, lid=lid, slant=.36, m=m), brows(art, y - 16, 20, 21, tilt * 1.2, 1, 6.2)]


def steam(art):
    """😤 face with steam from nose: huffing: eyes narrowed, brows down, lips pressed, two puffs of steam snorted out
    of the nose."""
    out = [face(art), glare(art, 50, .36, (0, 0), -7)]
    out += nose_bump(art, 64, 72, 7, .45)
    for s in (-1, 1):                                                   # the nostrils, flared
        out += [ellipse(64 + s * 5, 77, 2.6, 1.8, '#8a4a0a', .8)]
    out += ink(art, [(50, 98), (64, 93), (78, 98)], 7)
    for s in (-1, 1):                                                   # the steam snorted out of each nostril
        out += puff(art, 64 + s * 26, 86, 15, 10, 5, .2, .3 if s < 0 else .9)
        out += puff(art, 64 + s * 46, 96, 10, 8, 4, .2, .5)
    return out


def enraged(art):
    """😡 enraged face: boiling: the whole face red with rage, brows slammed down, a furious glare, a tight frown."""
    deep = dict(hi='#ff9a7a', light='#f8603e', base='#e23a22', shade='#c42416', deep='#94140c', bounce='#d0341e')
    return [face(art, deep, '#ff8a60'), wash(art, '#8a0c06', False, .5, .45), glare(art, 56, .42, (0, 0), -11, deep),
            smile_line(art, 64, 114, 26, 7.4, 236, 304)]


def angry(art):
    """😠 angry face: cross: brows pulled down, a stern glare, the mouth turned down."""
    return [face(art), glare(art, 55, .34, (0, 0), -9), smile_line(art, 64, 114, 25, 7.2, 236, 304)]


def grawlix(art, x0=30, x1=98, y0=77, y1=101):
    """The censored swear words: a black bar over the mouth with four clean bold symbols: # ! @ *."""
    out = [rect(x0 - 1, y0 + 1.8, x1 - x0 + 2, y1 - y0, 8, '#5a0a06', .35),
           rect(x0, y0, x1 - x0, y1 - y0, 8, art.lin([(0, '#3e3e46'), (.5, '#1a1a1e'), (1, '#08080a')])),
           rect(x0 + 3, y0 + 1.6, x1 - x0 - 6, 3, 1.5, WHITE, .12)]
    cy = (y0 + y1) / 2
    WH, YE, RE = ('#ffffff', '#dfe6ee'), ('#fff3a0', '#ffc81e'), ('#ff7a6a', '#ff3a2a')
    out = mark('bar', out)
    k = len(out)
    x = x0 + 10                                                              # '#'
    for d in (-2.9, 2.9):
        out += ink(art, [(x + d + 1.4, cy - 7.4), (x + d - 1.4, cy + 7.4)], 2.8, 1, 0, WH, k=2)
        out += ink(art, [(x - 6.4, cy + d), (x + 6.4, cy + d)], 2.8, 1, 0, WH, k=2)
    out[k:] = mark('symbol', out[k:])
    k = len(out)
    x = x0 + 25                                                              # '!'
    out += ink(art, [(x, cy - 8), (x, cy + 2.6)], 4.2, .55, 0, RE, k=2)
    out.append(circle(x, cy + 6.6, 2.3, '#ff4a3a'))
    out[k:] = mark('symbol', out[k:])
    k = len(out)
    x = x0 + 42                                                              # '@': a small 'a' inside an open ring
    out += ink(art, [polar(x, cy, 3.3, a) for a in range(0, 361, 30)], 2.6, 1, 0, WH, k=3)
    tail = [(x + 3.4, cy - 3.6), (x + 3.4, cy + 1.6), (x + 5.4, cy + 3.6), (x + 7.6, cy + 1.4)]
    tail += [polar(x, cy, 8, a) for a in range(-10, -321, -25)]
    out += ink(art, tail, 2.6, 1, 0, WH, k=3)
    out[k:] = mark('symbol', out[k:])
    k = len(out)
    x = x0 + 58                                                              # '*'
    for a in (90, 30, 150):
        out += ink(art, [polar(x, cy, 7.4, a), polar(x, cy, 7.4, a + 180)], 3, 1, 0, YE, k=2)
    out[k:] = mark('symbol', out[k:])
    return out


def symbols_mouth(art):
    """🤬 face with symbols on mouth: cursing: a red face, a fierce glare, the mouth hidden behind a black bar of
    swear symbols."""
    return [face(art, RED_SKIN, '#ff9a70'), wash(art, '#a01408', False, .5, .4), glare(art, 50, .4, (0, 0), -10, RED_SKIN)] + grawlix(art)


def horns(art, s=1.0):
    """Two curved devil horns on top of the head, darker purple, one solid each, lit from the top left."""
    out = []
    for d in (-1, 1):
        # (the horns grow from behind the head: no drop shadow, which would only fall on the empty background)
        pts = [(64 + d * 20, 30), (64 + d * 30, 20), (64 + d * 40, 10), (64 + d * 49, 3.6), (64 + d * 54, 10), (64 + d * 58, 24),
               (64 + d * 56, 40), (64 + d * 46, 40)]
        out.append(path(smooth_d(pts), art.ball(HORN, .3 if d < 0 else .55, .2, .9)))
        out.append(ellipse(64 + d * 46, 16, 2.2, 7, art.fade(WHITE, .6), rot=d * 25))
    return out


def smiling_horns(art):
    """😈 smiling face with horns: up to no good: a purple devil with little horns, a wicked grin and brows slanting
    down in mischief."""
    out = horns(art) + [face(art, PURPLE_SKIN, '#c8a8ff', cy=68, r=55)]
    out += [eyes(art, 58, 19, 9, 11, look=(0, 0), lid=.3, slant=.34, m=PURPLE_SKIN), brows(art, 43, 20, 20, -11, 1, 5.8)]
    pts = smile_pts(28, 100, 76, 80, 106)
    out += mouth_hole(art, pts) + teeth_band(art, pts, 70, 88)
    out += tongue_in(art, pts, 66, 106, 20, 9)
    return out


def angry_horns(art):
    """👿 angry face with horns: a furious purple imp: horns, brows slammed down, a glare, a frown baring the teeth."""
    out = horns(art) + [face(art, PURPLE_SKIN, '#c8a8ff', cy=68, r=55)]
    out += [eyes(art, 60, 19, 9, 11, lid=.38, slant=.4, m=PURPLE_SKIN), brows(art, 45, 20, 21, -12, 1, 6)]
    out += frown_mouth(art, 64, 86, 108, 24, teeth=True, tongue=False)
    return out


SKULL = [(64, 6), (90, 10), (110, 28), (116, 52), (112, 72), (104, 82), (96, 92), (92, 104), (88, 114), (76, 120),
         (64, 121), (52, 120), (40, 114), (36, 104), (32, 92), (24, 82), (16, 72), (12, 52), (18, 28), (38, 10)]


def skull_parts(art, ox=0, oy=0, s=1.0):
    T = lambda pts: [(64 + (x - 64) * s + ox, 64 + (y - 64) * s + oy) for x, y in pts]
    Tp = lambda x, y: (64 + (x - 64) * s + ox, 64 + (y - 64) * s + oy)
    pts = T(SKULL)
    out = [path(smooth_d(pts), art.ball(BONE, .4, .28, .8))]
    # the cheekbones and the temples: soft shade
    for x in (36, 92):
        out.append(ellipse(*Tp(x, 92), 9 * s, 7 * s, art.fade(BONE['deep'], .35)))
    out.append(glass(art, smooth_pts(pts, 5), '#ffffff', hl=.45, dots=0, edge=.25))
    socket = art.rad([(0, '#3a2a24'), (.7, '#24160f'), (1, '#120a06')], .5, .6, .6)
    for d in (-1, 1):
        sp = T([(64 + d * 6, 60), (64 + d * 13, 49), (64 + d * 27, 46), (64 + d * 37, 56), (64 + d * 35, 73), (64 + d * 23, 80),
                (64 + d * 10, 76)])
        out += [path(smooth_d([(x, y - 1.5 * s) for x, y in sp]), BONE['deep'], .35), path(smooth_d(sp), socket)]
    nose = T([(64, 80), (71, 92), (67, 96), (64, 93), (61, 96), (57, 92)])
    out.append(path(smooth_d(nose, k=.7), socket))
    # the teeth: a row of rounded teeth with dark gaps
    k = len(out)
    out.append(path(smooth_d(T([(42, 101), (64, 103), (86, 101), (84, 112), (64, 116), (44, 112)])), '#4a3428', .55))
    for i in range(6):
        x = 46.5 + i * 7
        out.append(rect(*Tp(x - 3, 101.5), 6 * s, 11 * s, 2.6 * s, art.lin([(0, '#fffdf6'), (1, '#d8ccb4')])))
    out += crease(art, T([(44, 107), (64, 108.5), (84, 107)]), 1.2 * s, '#4a3428', .55, soft=False)
    out[k:] = mark('teeth', out[k:])
    return out


def skull(art):
    """💀 skull: a human skull in polished bone: round cranium, deep eye sockets, the nasal cavity, a row of teeth."""
    return skull_parts(art)


def bone(art, p0, p1, w=7):
    """A long bone: a shaft that widens at each end into two rounded knobs (one outline, one gradient)."""
    (x0, y0), (x1, y1) = p0, p1
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    nx, ny = -uy, ux
    P = lambda a, b: (x0 + ux * a + nx * b, y0 + uy * a + ny * b)
    k = w
    loc = [(k * .9, -k * .55), (L * .5, -k * .42), (L - k * .9, -k * .55), (L - k * .4, -k * 1.5), (L + k * .5, -k * 1.4),
           (L + k * .7, -k * .4), (L + k * .3, 0), (L + k * .7, k * .4), (L + k * .5, k * 1.4), (L - k * .4, k * 1.5),
           (L - k * .9, k * .55), (L * .5, k * .42), (k * .9, k * .55), (k * .4, k * 1.5), (-k * .5, k * 1.4), (-k * .7, k * .4),
           (-k * .3, 0), (-k * .7, -k * .4), (-k * .5, -k * 1.4), (k * .4, -k * 1.5)]
    pts = [P(a, b) for a, b in loc]
    return [path(smooth_d(pts), side_gradient(art, BONE, p0, p1, w * 1.6)),
            glass(art, smooth_pts(pts, 4), '#ffffff', hl=.3, dots=0, edge=.25)]


def skull_bones(art):
    """☠️ skull and crossbones: the warning sign: a skull over two crossed long bones."""
    out = bone(art, (16, 108), (112, 28), 8.4) + bone(art, (16, 28), (112, 108), 8.4)
    out += skull_parts(art, 0, -4, .72)
    return out


DRAW = {
    '1f624': steam, '1f621': enraged, '1f620': angry, '1f92c': symbols_mouth, '1f608': smiling_horns,
    '1f47f': angry_horns, '1f480': skull, '2620': skull_bones,
}
