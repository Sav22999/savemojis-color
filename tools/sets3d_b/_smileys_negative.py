"""SavEmojis Color 3D — smileys: face-negative (😤 😡 😠 🤬 😈 👿 💀 ☠️)."""

from sets3d_b._smileys_kit import *  # noqa: F401,F403

BONE = dict(hi='#ffffff', light='#fffcf2', base='#f1eadb', shade='#d8ccb4', deep='#ad9c80', bounce='#cbbd9f')
HORN = dict(hi='#c7a8ff', light='#9a72ee', base='#6f44cf', shade='#5530aa', deep='#3a1c7a', bounce='#5a36b0')


def glare(art, y=55, lid=.5, look=(0, 0), tilt=-8, m=None):
    """Narrowed glaring eyes (the lids slanting down to the nose) under brows pulled down hard in the middle."""
    return [eyes(art, y, 19, 8.8, 11, look=look, lid=lid, slant=.3, m=m), brows(art, y - 16, 20, 20, tilt, 1, 5.2)]


def steam(art):
    """😤 face with steam from nose: huffing: eyes narrowed, brows down, lips pressed, two puffs of steam snorted out
    of the nose."""
    out = [face(art), glare(art, 50, .36, (0, 0), -7)]
    out += nose_bump(art, 64, 72, 6, .4)
    out += ink(art, [(52, 94), (64, 91), (76, 94)], 6)
    for s in (-1, 1):
        out += puff(art, 64 + s * 34, 96, 17, 11, 5, .2, .3 if s < 0 else .9)
        out += puff(art, 64 + s * 52, 104, 9, 7, 4, .2, .5)
    return out


def enraged(art):
    """😡 enraged face: boiling: the whole face red with rage, brows slammed down, a furious glare, a tight frown."""
    return [face(art, RED_SKIN, '#ff9a70'), wash(art, '#b01a10', False, .45, .35), glare(art, 56, .4, (0, 0), -10, RED_SKIN),
            smile_line(art, 64, 110, 20, 6, 236, 304)]


def angry(art):
    """😠 angry face: cross: brows pulled down, a stern glare, the mouth turned down."""
    return [face(art), glare(art, 55, .32, (0, 0), -8), smile_line(art, 64, 110, 19, 6, 238, 302)]


def grawlix(art, x0=30, x1=98, y0=77, y1=101):
    """The censored swear words: a black bar over the mouth with four clean bold symbols: # ! @ *."""
    out = [rect(x0 - 1, y0 + 1.8, x1 - x0 + 2, y1 - y0, 8, '#5a0a06', .35),
           rect(x0, y0, x1 - x0, y1 - y0, 8, art.lin([(0, '#3e3e46'), (.5, '#1a1a1e'), (1, '#08080a')])),
           rect(x0 + 3, y0 + 1.6, x1 - x0 - 6, 3, 1.5, WHITE, .12)]
    cy = (y0 + y1) / 2
    WH, YE, RE = ('#ffffff', '#dfe6ee'), ('#fff3a0', '#ffc81e'), ('#ff7a6a', '#ff3a2a')
    x = x0 + 10                                                              # '#'
    for d in (-2.9, 2.9):
        out += ink(art, [(x + d + 1.4, cy - 7.4), (x + d - 1.4, cy + 7.4)], 2.8, 1, 0, WH, k=2)
        out += ink(art, [(x - 6.4, cy + d), (x + 6.4, cy + d)], 2.8, 1, 0, WH, k=2)
    x = x0 + 25                                                              # '!'
    out += ink(art, [(x, cy - 8), (x, cy + 2.6)], 4.2, .55, 0, RE, k=2)
    out.append(circle(x, cy + 6.6, 2.3, '#ff4a3a'))
    x = x0 + 42                                                              # '@': a small 'a' inside an open ring
    out += ink(art, [polar(x, cy, 3.3, a) for a in range(0, 361, 30)], 2.6, 1, 0, WH, k=3)
    tail = [(x + 3.4, cy - 3.6), (x + 3.4, cy + 1.6), (x + 5.4, cy + 3.6), (x + 7.6, cy + 1.4)]
    tail += [polar(x, cy, 8, a) for a in range(-10, -321, -25)]
    out += ink(art, tail, 2.6, 1, 0, WH, k=3)
    x = x0 + 58                                                              # '*'
    for a in (90, 30, 150):
        out += ink(art, [polar(x, cy, 7.4, a), polar(x, cy, 7.4, a + 180)], 3, 1, 0, YE, k=2)
    return out


def symbols_mouth(art):
    """🤬 face with symbols on mouth: cursing: a red face, a fierce glare, the mouth hidden behind a black bar of
    swear symbols."""
    return [face(art, RED_SKIN, '#ff9a70'), wash(art, '#a01408', False, .5, .4), glare(art, 50, .4, (0, 0), -10, RED_SKIN)] + grawlix(art)


def horns(art, s=1.0):
    """Two curved devil horns on top of the head, darker purple, one solid each, lit from the top left."""
    out = []
    for d in (-1, 1):
        pts = [(64 + d * 27, 24), (64 + d * 35, 17), (64 + d * 42, 8), (64 + d * 46, 3), (64 + d * 48.5, 9), (64 + d * 51, 20),
               (64 + d * 50, 32), (64 + d * 45, 32)]
        out += [path(smooth_d([(x + 1.2, y + 2) for x, y in pts]), HORN['deep'], .35),
                path(smooth_d(pts), art.ball(HORN, .3 if d < 0 else .55, .2, .9))]
        out.append(ellipse(64 + d * 44, 13, 1.6, 5, art.fade(WHITE, .55), rot=d * 25))
    return out


def smiling_horns(art):
    """😈 smiling face with horns: up to no good: a purple devil with little horns, a wicked grin and brows slanting
    down in mischief."""
    out = horns(art) + [face(art, PURPLE_SKIN, '#c8a8ff')]
    out += [eyes(art, 54, 19, 8.6, 10.6, look=(0, 0), lid=.3, slant=.3, m=PURPLE_SKIN), brows(art, 39, 20, 20, -9, 1, 5)]
    pts = smile_pts(30, 98, 72, 76, 100)
    out += mouth_hole(art, pts) + teeth_band(art, pts, 66, 84)
    out += tongue_in(art, pts, 66, 100, 18, 8)
    return out


def angry_horns(art):
    """👿 angry face with horns: a furious purple imp: horns, brows slammed down, a glare, a frown baring the teeth."""
    out = horns(art) + [face(art, PURPLE_SKIN, '#c8a8ff')]
    out += [eyes(art, 56, 19, 8.6, 10.6, lid=.36, slant=.35, m=PURPLE_SKIN), brows(art, 41, 20, 20, -10, 1, 5.2)]
    out += frown_mouth(art, 64, 84, 100, 20, teeth=True, tongue=False)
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
        sp = T([(64 + d * 8, 60), (64 + d * 14, 52), (64 + d * 26, 50), (64 + d * 33, 58), (64 + d * 32, 72), (64 + d * 22, 78),
                (64 + d * 11, 74)])
        out += [path(smooth_d([(x, y - 1.5 * s) for x, y in sp]), BONE['deep'], .35), path(smooth_d(sp), socket)]
    nose = T([(64, 80), (69, 91), (66, 94), (64, 92), (62, 94), (59, 91)])
    out.append(path(smooth_d(nose, k=.7), socket))
    # the teeth: a row of rounded teeth with dark gaps
    out.append(path(smooth_d(T([(42, 101), (64, 103), (86, 101), (84, 112), (64, 116), (44, 112)])), '#4a3428', .55))
    for i in range(6):
        x = 46.5 + i * 7
        out.append(rect(*Tp(x - 3, 101.5), 6 * s, 11 * s, 2.6 * s, art.lin([(0, '#fffdf6'), (1, '#d8ccb4')])))
    out += crease(art, T([(44, 107), (64, 108.5), (84, 107)]), 1.2 * s, '#4a3428', .55, soft=False)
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
    out = bone(art, (18, 104), (110, 30), 6.6) + bone(art, (18, 30), (110, 104), 6.6)
    out += skull_parts(art, 0, -4, .72)
    return out


DRAW = {
    '1f624': steam, '1f621': enraged, '1f620': angry, '1f92c': symbols_mouth, '1f608': smiling_horns,
    '1f47f': angry_horns, '1f480': skull, '2620': skull_bones,
}
