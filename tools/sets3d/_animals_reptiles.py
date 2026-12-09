"""SavEmojis Color 3D (style B) — reptiles: crocodile, turtle, lizard, snake, dragon, sauropod, T-Rex. Each body is one
silhouette with one volume (legs, tails, necks flowing out of it), the far legs a deeper tone behind; scales and
markings are soft tone areas, never separate glued pieces."""

import math

from sets3d._animals_k import *  # noqa: F401,F403


def uball(art, m, cx, cy, r):
    """One volume gradient in user space (pieces filled with it join without seams)."""
    m = soft(m)
    return art.rad([(0, m['hi']), (.25, m['light']), (.55, m['base']), (.85, m['shade']), (.97, m['deep']),
                    (1, m['bounce'])], cx, cy, r, user=True)


def arm(ctrl, w0, w1, per=2):
    c = smooth_pts(ctrl, per, closed=False)
    n = len(c)
    return limb(c, [w0 + (w1 - w0) * i / (n - 1) for i in range(n)])


def teeth(xs, y, h, down=True, w=2.6):
    s = 1 if down else -1
    return [path(poly_d([(x - w / 2, y), (x + w / 2, y), (x, y + s * h)]), '#fffdf4') for x in xs]


# ---------------------------------------------------------------- crocodile

def crocodile(art):
    """A crocodile in profile walking left: a thick armoured torso and a powerful tail, a long snout lined with
    interlocking teeth, the eye on a bump, sprawling legs (the upper leg out and down, elbow and knee bent) with
    splayed clawed toes; the far legs behind, a tone deeper; the scute ridges as soft tone."""
    m = mat('#5a7834', hi='#b0c878')
    fill = uball(art, m, 40, 56, 90)
    far = deeper(m['base'], .35)
    claw = '#e8e0c0'
    out = [shadow(art, 66, 100, 60, 4, .24)]

    def leg(joints, ws, toes, color):
        res = [path(sd(arm(joints, ws[0], ws[1])), color)]
        foot = joints[-1]
        for tx, ty in toes:
            res.append(path(sd(arm([foot, (tx, ty)], 3.6, 2.2)), color))
            res.append(circle(tx, ty, 1.2, claw))
        return res
    # far legs (behind the body, deeper)
    out += leg([(54, 80), (60, 89), (55, 95)], (9, 6), [(49, 98), (54, 99), (59, 98)], far)
    out += leg([(92, 78), (86, 87), (93, 94)], (11, 7), [(86, 97), (91, 98), (97, 97)], far)
    body = [(3, 72), (10, 68), (20, 66), (27, 61), (33, 58), (38, 61), (44, 60), (50, 56.5), (56, 58), (62, 55.5), (68, 57),
            (74, 55.5), (80, 57.5), (88, 59.5), (96, 62.5), (104, 66), (112, 70), (120, 74), (127, 78), (126, 81), (118, 80),
            (108, 79), (98, 78.5), (88, 80.5), (76, 84), (62, 86), (48, 84), (40, 80), (30, 77), (18, 76), (8, 75)]
    out.append(path(sd(body), fill))
    out.append(coat(art, body, '#c4dc8a', hl=.35))
    out.append(rtone(art, body, '#e0dc9a', .85, (44, 82), 30, mid=.6, sy=.14, rot=-2))       # the pale belly and throat
    # near legs, flowing out of the body (same volume): short and sprawling, elbow back, knee forward
    out += leg([(42, 80), (49, 90), (43, 96)], (11, 7), [(35, 99), (40, 100), (45, 100), (50, 99)], fill)
    out += leg([(80, 82), (71, 90), (79, 96)], (14, 8), [(69, 99), (74, 100), (80, 100), (86, 99)], fill)
    out.append(blob(art, 47, 88, 3.5, 5, '#24320e', .3, 30))
    out.append(blob(art, 74, 89, 4, 5, '#24320e', .3, -30))
    # the scute ridges: two rows of soft knobs along the back and onto the tail, a softer row on the flank
    for x, y in ((50, 57), (56, 58), (62, 56), (68, 57), (74, 56), (80, 58), (88, 60), (96, 63), (104, 66.5), (112, 70.5),
                 (119, 74)):
        out.append(blob(art, x, y + 2.2, 3.4, 2.4, '#1c2a08', .8, mid=.75))
    for x, y in ((52, 64.5), (62, 63.5), (72, 63.5), (82, 65.5), (92, 68)):
        out.append(blob(art, x, y, 3.8, 2.6, '#26360f', .6, mid=.75))
    # the jaw line with the interlocking teeth (the big fourth lower tooth shows), nostril, eye on its bump
    out.append(soft_line(art, [(5, 72.5), (16, 73), (26, 72), (34, 74)], 1.8, '#1c2408', .9))
    out += teeth((8, 13.5, 19, 24.5, 30), 72.2, 4.2, w=3.2) + teeth((10.5, 21.5, 27), 73.8, 3.8, down=False, w=3)
    out += teeth((16,), 74, 5.6, down=False, w=3.6)
    out.append(ellipse(6, 68.5, 1.6, .9, '#24300e'))
    out.append(ellipse(33, 60.5, 3.2, 2.7, art.rad([(0, '#ffe680'), (.7, '#c8a020'), (1, '#6a5008')], .45, .5, .6)))
    out.append(ellipse(33, 60.5, .8, 2.3, '#140c04'))
    out.append(path(band_d(33, 62, 4, 1.5, 200, 340), '#34481a'))
    return [group(out, 'translate(64 66) scale(.95 1.18) translate(-64 -78)')]     # a little taller, the tail inside


# ---------------------------------------------------------------- lizard

def lizard(art):
    """A green gecko seen from above, head at the top left: slim curving body, four sprawled legs with splayed
    padded toes, a long tail curling at the bottom right."""
    m = mat('#5cb33c', hi='#c6ee8a')
    fill = uball(art, m, 50, 44, 92)
    out = []
    legs = [([(50, 42), (36, 40), (26, 30)], (26, 30), (-140, -100, -60)),
            ([(58, 44), (74, 42), (84, 30)], (84, 30), (-120, -80, -40)),
            ([(62, 72), (46, 78), (38, 92)], (38, 92), (100, 140, 180)),
            ([(68, 70), (84, 72), (94, 62)], (94, 62), (-60, -20, 20))]
    for c, foot, angs in legs:
        out.append(path(sd(arm(c, 9, 6)), fill))
        for a in angs + ((angs[1] + angs[2]) / 2 + 20,) * 0:
            tip = polar(foot[0], foot[1], 9.5, a)
            out.append(path(sd(arm([foot, tip], 3.6, 3)), fill))
            out.append(circle(tip[0], tip[1], 3.2, fill))
            out.append(circle(tip[0] - .6, tip[1] - .6, 1.4, '#e8ffc0', .6))
    ctrl = [(36, 12), (44, 30), (54, 48), (64, 70), (78, 92), (98, 106), (114, 100), (116, 88), (108, 84)]
    c = smooth_pts(ctrl, 3, closed=False)
    n = len(c)
    prof = [(0, 13), (.06, 15), (.12, 10), (.24, 19), (.34, 17), (.42, 12), (1, 2.5)]

    def width(t):
        for (t0, w0), (t1, w1) in zip(prof, prof[1:]):
            if t <= t1:
                return w0 + (w1 - w0) * (t - t0) / (t1 - t0)
        return prof[-1][1]
    ws = [width(i / (n - 1)) for i in range(n)]
    body = limb(c, ws)
    out.append(path(sd(body), fill))
    out.append(coat(art, body, '#d0f4a0', hl=.4))
    # the paler stripe along the back and a few lighter spots
    for x, y in ((48, 40), (56, 54), (64, 70), (76, 88), (94, 102)):
        out.append(blob(art, x, y, 3.4, 3.4, '#f2ffb0', .65))
    out += dot_eye(art, 30, 18, 2.6) + dot_eye(art, 43, 13, 2.6)
    return out


# ---------------------------------------------------------------- turtle

def turtle(art):
    """A turtle walking left: a high domed shell with soft scute plates and a rim, the head and legs out of it."""
    skin = mat('#8db84a', hi='#dcf0a0')
    shellm = mat('#4f8a3a', hi='#a8d47a')
    sfill = uball(art, skin, 30, 60, 90)
    out = [shadow(art, 66, 104, 50, 5, .25)]
    out.append(path(sd([(86, 82), (92, 96), (96, 102), (86, 103), (80, 92)]), deeper(skin['base'], .3)))
    out.append(path(sd([(36, 82), (34, 96), (38, 102), (28, 102), (26, 90)]), deeper(skin['base'], .3)))
    head = [(20, 82), (14, 74), (10, 64), (12, 54), (20, 48), (30, 50), (36, 60), (40, 76)]
    out.append(path(sd(head), sfill))
    for leg in ([(46, 82), (44, 96), (48, 104), (36, 104), (34, 92)], [(98, 80), (104, 94), (108, 102), (96, 104), (90, 90)],
                [(108, 74), (118, 76), (122, 72), (114, 70)]):
        out.append(path(sd(leg), sfill))
    shell = [(24, 84), (26, 66), (36, 46), (52, 34), (68, 30), (86, 34), (102, 46), (112, 64), (114, 84), (100, 88), (64, 90),
             (34, 88)]
    out += solid(art, shell, shellm, (.4, .25), .85, '#b8e090', hl=.4)
    # the rim of marginal plates and the central scutes, as soft tone plates with grooves
    out.append(path(sd(shell), '#24461a', .55))          # the dark grooves show between the plates
    for poly in ([(47, 52), (60, 40), (76, 40), (80, 54), (70, 70), (52, 70)],
                 [(84, 42), (98, 50), (106, 64), (100, 76), (84, 72), (82, 56)],
                 [(30, 72), (36, 56), (44, 52), (49, 72), (40, 80)],
                 [(54, 74), (70, 74), (80, 78), (78, 82), (52, 82)], [(84, 78), (102, 80), (108, 82), (84, 82)]):
        out.append(path(sd(poly), art.rad([(0, '#b6e47a'), (.55, '#86c454'), (1, '#5a9a3a')], .4, .35, .75)))
    rim = [(24, 82), (64, 86), (114, 82), (112, 90), (64, 92), (26, 90)]
    out.append(path(sd(rim), art.lin([(0, '#e2c878'), (1, '#a88a40')])))
    for x in (36, 50, 64, 78, 92, 104):
        out.append(soft_line(art, [(x, 84.5), (x + .5, 91)], 1.4, '#6a5420', .6))
    out += dot_eye(art, 20, 58, 3)
    out.append(soft_line(art, [(10, 64), (16, 66), (20, 66)], 1.3, '#3a5a20', .7))
    return out


# ---------------------------------------------------------------- snake

def snake(art):
    """A green snake in an S curve, the head raised at the top left with its red forked tongue out, pale belly scales
    along the inner side, a few darker marks."""
    m = mat('#58a83a', hi='#c4ec8a')
    out = [shadow(art, 70, 118, 50, 4, .2)]
    ctrl = [(118, 116), (92, 116), (62, 112), (34, 104), (22, 90), (32, 78), (62, 76), (92, 72), (104, 58), (96, 44),
            (72, 40), (52, 36), (44, 28)]
    c = smooth_pts(ctrl, 4, closed=False)
    n = len(c)
    ws = [5 + 16 * min(1, (i / (n - 1)) / .4) for i in range(n)]
    body = limb(c, ws)
    fill = uball(art, m, 50, 60, 90)
    out.append(strip(art, [(22, 31), (12, 32), (4, 26)], 3, 2, '#e8243a'))       # the forked tongue
    out.append(strip(art, [(12, 32), (3, 37)], 2.4, 1.8, '#e8243a'))
    out.append(path(sd(body), fill))
    head = [(46, 31), (38, 18), (26, 15), (16, 20), (14, 30), (22, 37), (36, 42), (50, 43)]
    out.append(path(sd(head), fill))
    out.append(coat(art, body, '#d0f4a0', hl=.35))
    out.append(coat(art, head, '#d0f4a0', hl=.4))
    # the pale belly along the underside of each bend
    # darker saddle marks along the back
    for t in (.2, .3, .4, .5, .6, .7, .8, .9):
        i = int(t * (n - 1))
        (x0, y0), (x1, y1) = c[i - 1], c[i + 1]
        x, y = c[i]
        out.append(blob(art, x, y - ws[i] * .12, ws[i] * .3, ws[i] * .18, '#24561a', .7,
                        math.degrees(math.atan2(y1 - y0, x1 - x0)), mid=.8))
    out += dot_eye(art, 28, 25, 3)
    out.append(blob(art, 18, 28, 1.4, 1, '#1a3a0e', .8))
    return out


# ---------------------------------------------------------------- dinosaurs and dragon

def sauropod(art):
    """A sauropod walking left: small head on a long rising neck, a heavy body on four pillar legs, a long tail. The
    near legs are part of the body's outline, set apart by a soft shade at the top of each; the far legs behind, a
    tone deeper, shaded as rounded pillars."""
    m = mat('#62a85a', hi='#c4e8a0')
    out = [shadow(art, 76, 117, 44, 4, .22)]
    fm = mat(deeper(m['base'], .25), hi=deeper(m['light'], .2))
    for p in ([(64, 90), (72, 104), (74, 114), (62, 114), (60, 100)], [(100, 86), (110, 102), (112, 114), (100, 114), (98, 98)]):
        out.append(path(sd(p), uball(art, fm, p[0][0] + 2, 98, 22)))
        out.append(rtone(art, p, '#1a3a14', .55, (p[0][0] + 2, p[0][1]), 10, sy=.8))
    body = [(8, 18), (13, 9), (24, 5), (34, 8), (37, 16), (40, 30), (47, 46), (57, 56), (72, 52), (88, 53), (100, 59),
            (110, 62), (118, 63), (124, 61), (122, 67), (112, 75), (104, 84), (102, 97), (103, 110), (105, 116), (88, 116),
            (88, 104), (84, 95), (70, 96), (64, 98), (64, 110), (66, 116), (50, 116), (50, 104), (47, 92), (40, 80), (33, 63),
            (27, 44), (24, 28), (18, 24), (10, 24)]
    out += solid(art, body, m, (.42, .3), .85, '#c8f0a0', hl=.4)
    out.append(rtone(art, body, '#2e5a24', .4, (76, 98), 14, sx=1.1, sy=.32))            # the belly's underside
    out.append(rtone(art, body, '#2e5a24', .5, (62, 104), 6, sx=.45, sy=1.4))            # the back of the front leg
    out.append(rtone(art, body, '#2e5a24', .5, (88, 101), 6, sx=.45, sy=1.4))            # the front of the hind leg
    out.append(rtone(art, body, '#2e5a24', .35, (102, 104), 6, sx=.45, sy=1.6))          # the back of the hind leg
    for x, y, r in ((72, 62, 3), (86, 61, 3.4), (98, 67, 3)):
        out.append(blob(art, x, y, r * 1.3, r, '#3a6e2e', .45))
    out += dot_eye(art, 24, 12, 2.8)
    out.append(soft_line(art, [(9, 20), (16, 21), (21, 20)], 1.3, '#2e5a24', .7))
    return out


def _rex_leg(dx=0.0, dy=0.0):
    """The hind leg of the T-Rex, as the anchors of its outline from the back of the thigh down and round the toes up
    to the front of the thigh: the big drumstick thigh, the knee forward, the shin going back to the ankle, the
    metatarsus down to the foot, three clawed toes fanning forward (the near one lowest)."""
    pts = [(102, 79), (104, 89), (97, 99), (95, 104), (97, 111), (94, 118.4), (86, 121.2), (71, 121.6), (69.5, 120),
           (72, 118.9), (79, 118.4), (73.5, 116.6), (72.6, 115.2), (76, 114.4), (81, 114.6), (78, 112.6), (78.6, 111.3),
           (83, 110.6), (85, 107.5), (80, 102.5), (72, 98), (66, 91), (64, 85)]
    return [(x + dx, y + dy) for x, y in pts]


REX_CLAWS = ((69.5, 120.6), (72.6, 115.8), (78.6, 111.9))


def t_rex(art):
    """A T-Rex in profile facing left: a big head with open jaws and teeth, tiny two-fingered arms, the powerful hind
    legs (a big muscular thigh, the shin going back to the ankle, three clawed toes forward), the tail held out behind.
    The near leg and the arm are part of the body's one outline; the far leg, a tone deeper, comes out from under the
    hip behind it."""
    m = mat('#5a9e46', hi='#bce48a')
    out = [shadow(art, 88, 122, 32, 3.5, .22)]

    def claws(dx, dy, col):
        return [path(sd([(x + 1.6 + dx, y - 1.5 + dy), (x - 3.4 + dx, y + .5 + dy), (x + 1.4 + dx, y + 1.5 + dy)], .6), col)
                for x, y in REX_CLAWS]
    # the far leg: the same leg a step behind, a tone deeper, its thigh hidden under the hip
    far = [(98, 70), (109, 77), (115, 83), (118, 89.5)] + _rex_leg(18, -1.6)[2:-4] + [(88, 92), (86, 78)]
    fm = mat(deeper(m['base'], .22), hi=deeper(m['light'], .15))
    out.append(path(sd(far), uball(art, fm, 98, 96, 30)))
    out.append(rtone(art, far, '#12280a', .6, (104, 76), 14, sy=.7))          # the body's shadow on the far thigh
    out.append(path(sd([(8, 35), (38, 40), (10, 52)]), art.lin([(0, '#8a1e1e'), (1, '#3a0808')])))
    body = ([(8, 34), (6, 28), (14, 20), (30, 15), (46, 15), (55, 22), (60, 32), (76, 40), (94, 50), (108, 61), (118, 71),
             (124, 79), (120, 82), (108, 78)] + _rex_leg() +
            [(60, 78), (60, 81), (56, 86), (50.5, 87.6), (50, 85.4), (53.5, 83), (55, 80), (52, 73), (46, 62), (42, 57),
             (32, 58), (18, 57), (8, 54), (9, 50), (26, 47), (38, 40), (24, 38), (12, 37)])
    out += solid(art, body, m, (.4, .28), .85, '#c8f0a0', hl=.3)
    out.append(rtone(art, body, '#e2eeb0', .55, (54, 66), 18, mid=.5, sx=.6, rot=-35))     # the pale throat and chest
    # the thigh: a big rounded muscle lit on its upper front; a soft crease in front of it and its shadow on the shin
    out.append(rtone(art, body, '#d8f2a6', .4, (77, 80), 14, mid=.35, sx=.9, rot=25))   # light on its upper front
    out.append(rtone(art, body, '#1e4a16', .32, (66, 90), 8, mid=.4, sx=.55, rot=-25))  # where it meets the belly
    out.append(rtone(art, body, '#1e4a16', .28, (98, 80), 9, mid=.4, sy=.6))            # where it meets the tail
    out.append(rtone(art, body, '#1e4a16', .5, (90, 102), 10, sx=1.4, sy=.55, rot=-30))
    out.append(rtone(art, body, '#1e4a16', .4, (102, 86), 7, sx=.5))
    out.append(rtone(art, body, '#1e4a16', .4, (80, 117), 8, sx=1.5, sy=.6))
    out.append(rtone(art, body, '#1e4a16', .4, (57, 79), 5, sx=.6))                      # the arm against the chest
    for x, y in ((66, 38), (78, 44), (90, 52), (102, 60), (112, 69)):
        out.append(blob(art, x, y + 2.5, 4.5, 2.4, '#2e6a22', .5, -30))
    out += claws(0, 0, '#f6f0da')
    for tx, ty in ((50, 87.4), (51.6, 85)):
        out.append(path(sd([(tx + 1.4, ty - 1.2), (tx - 2.6, ty + .6), (tx + 1, ty + 1.4)], .6), '#f6f0da'))
    out += teeth((12, 18.5, 25, 31.5), 37.4, 5.2, w=3.8) + teeth((15, 21.5, 28), 49, 4.6, down=False, w=3.6)
    out += round_eye(art, 40, 26, 3.4, '#e8a010', '#ffe070', .5)
    out.append(blob(art, 40, 21, 6, 2.2, '#2a5a1e', .5, -10))                           # the brow ridge
    out.append(ellipse(10, 27, 1.6, 1, '#1e3a12'))
    return out


def dragon(art):
    """A green western dragon walking left: horned head on a raised neck, a bat-like wing, spines along the back, a
    long tail ending in a spade, a cream ridged belly."""
    m = mat('#3fa548', hi='#b4ec8a')
    wing = mat('#b8e04a', hi='#f6ffc0')
    horn = mat('#f0d488', hi='#fff6d8')
    out = [shadow(art, 72, 114, 46, 4, .22)]
    for p in ([(60, 90), (64, 102), (66, 110), (54, 110), (54, 98)], [(102, 86), (108, 98), (112, 108), (100, 108), (98, 96)]):
        out.append(path(sd(p), deeper(m['base'], .3)))
    # the far wing a tone deeper, the near wing rising from the shoulder, its bones as soft ridges
    out.append(path(sd([(60, 58), (70, 26), (84, 16), (90, 28), (98, 38), (84, 56)]), deeper(wing['base'], .25)))
    w = [(50, 60), (54, 32), (62, 10), (78, 2), (100, 3), (124, 16), (114, 24), (110, 36), (98, 40), (92, 52), (80, 52),
         (72, 62)]
    out += solid(art, w, wing, (.4, .3), .85, '#f4ffd0', hl=.35)
    for tip in ((62, 10), (100, 3), (124, 16)):
        out.append(strip(art, [(56, 58), ((56 + tip[0]) / 2, (58 + tip[1]) / 2 + 2), tip], 3.4, 1.4, '#3e7a1e', .85))
    for p in ((27, 30), (37, 28)):
        out += solid(art, [(p[0] - 4, p[1] + 2), (p[0] + 4, p[1] - 12), (p[0] + 12, p[1] - 24), (p[0] + 8, p[1] - 10),
                           (p[0] + 4, p[1] + 3)], horn, glass=False)
    for x, y in ((44, 48), (52, 58), (62, 60), (98, 64), (108, 68), (116, 66)):
        out.append(path(sd([(x - 4, y + 2), (x, y - 6), (x + 4, y + 2)], k=.5), horn['shade']))
    body = [(6, 46), (9, 37), (18, 29), (30, 28), (36, 32), (40, 42), (48, 54), (62, 60), (80, 62), (96, 66), (106, 70),
            (114, 70), (120, 64), (121, 56), (127, 62), (124, 72), (116, 80), (104, 84), (98, 86), (101, 96), (106, 104),
            (108, 110), (92, 110), (90, 100), (84, 94), (70, 94), (58, 92), (55, 100), (58, 110), (42, 110), (42, 100), (38, 92),
            (32, 80), (28, 64), (22, 52), (14, 50)]
    out += solid(art, body, m, (.38, .3), .85, '#b8f0a0', hl=.4)
    belly = [(26, 54), (32, 66), (38, 82), (50, 90), (72, 92), (90, 90), (80, 86), (60, 84), (44, 76), (36, 62)]
    out.append(path(sd(belly), art.lin([(0, '#f6e8a8'), (1, '#e0c878')])))
    for a in ([(34, 64), (40, 63)], [(38, 74), (45, 72)], [(46, 82), (52, 79)], [(58, 87), (62, 83)], [(70, 89), (72, 85)]):
        out.append(soft_line(art, a, 1.2, '#b89a48', .6))
    out += animal_eye(art, 24, 36, 3.6, 3.4, '#e8a010', slit=True, iris_light='#ffe85a')
    out.append(ellipse(9, 41, 1.6, 1, '#1e4a1e'))
    out.append(soft_line(art, [(7, 46), (14, 46), (20, 44)], 1.3, '#1e4a1e', .7))
    return out


DRAW = {
    '1f40a': crocodile,
    '1f98e': lizard,
    '1f422': turtle,
    '1f40d': snake,
    '1f995': sauropod,
    '1f996': t_rex,
    '1f409': dragon,
}
