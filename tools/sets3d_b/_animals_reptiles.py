"""SavEmojis Color 3D (style B) — reptiles: crocodile, turtle, lizard, snake, dragon, sauropod, T-Rex. Each body is one
silhouette with one volume (legs, tails, necks flowing out of it), the far legs a deeper tone behind; scales and
markings are soft tone areas, never separate glued pieces."""

import math

from sets3d_b._animals_k import *  # noqa: F401,F403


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
    """A crocodile in profile walking left: long low armoured body, long snout lined with teeth, the eye on a bump,
    ridged back and tail, short splayed legs."""
    m = mat('#5e7a36', hi='#b4cc7a')
    out = [shadow(art, 66, 92, 58, 4, .22)]
    for p in ([(64, 74), (68, 82), (74, 86), (62, 87), (60, 80)], [(108, 70), (112, 79), (118, 84), (106, 85), (102, 76)]):
        out.append(path(sd(p), deeper(m['base'], .35)))                # the far legs
    body = [(3, 71), (8, 66), (20, 63), (32, 60), (39, 55), (45, 51), (51, 54), (58, 56), (64, 54), (70, 56), (76, 53),
            (82, 56), (88, 53), (94, 56), (100, 54), (106, 57), (114, 57), (121, 54), (126, 51), (124, 57), (116, 63),
            (104, 67), (98, 72), (101, 79), (106, 84), (92, 86), (88, 80), (84, 75), (70, 77), (56, 77), (55, 82), (59, 86),
            (45, 87), (43, 81), (38, 76), (28, 75), (14, 75), (6, 74)]
    out += solid(art, body, m, (.4, .25), .85, '#c4dc8a', hl=.35)
    out.append(rtone(art, body, '#e2dc9a', .85, (40, 76), 30, mid=.6, sy=.12))          # the pale belly and jaw
    # the scutes: soft dark knobs along the back and the tail
    for x, y in ((62, 57), (70, 58), (78, 56), (86, 57), (94, 58), (102, 58), (110, 59), (117, 58)):
        out.append(blob(art, x, y + 1.5, 3.2, 2, '#2e3e18', .45))
    for x, y in ((60, 64), (70, 64), (80, 64), (90, 64)):
        out.append(blob(art, x, y, 3.5, 2.2, '#3a4e1e', .35))
    # the jaw line with the teeth, the nostril, the eye
    out.append(soft_line(art, [(5, 71), (20, 71.5), (34, 70), (40, 72)], 1.6, '#24300e', .8))
    out += teeth((10, 15, 21, 27, 33), 70.6, 3.2) + teeth((12.5, 18, 24, 30), 72.2, 3, down=False)
    out.append(ellipse(7, 66, 1.8, 1, '#24300e'))
    out.append(ellipse(46, 54.5, 3.6, 3, art.rad([(0, '#ffe680'), (.7, '#c8a020'), (1, '#6a5008')], .45, .5, .6)))
    out.append(ellipse(46, 54.5, .9, 2.6, '#140c04'))
    out.append(path(band_d(46, 56, 4.4, 1.6, 200, 340), '#3a4e1e'))
    return [out[0], group(out[1:], 'translate(0 -16.5) scale(1 1.23)')]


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
        out.append(path(sd(arm(c, 8, 5)), fill))
        for a in angs:
            tip = polar(foot[0], foot[1], 7, a)
            out.append(path(sd(arm([foot, tip], 3, 2.4)), fill))
            out.append(circle(tip[0], tip[1], 2.2, fill))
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
    out.append(strip(art, [(42, 26), (52, 46), (62, 66), (76, 88)], 5, 2, '#d2f08a', .55))
    for x, y in ((48, 40), (58, 58), (66, 74), (90, 100)):
        out.append(blob(art, x, y, 3, 3, '#f2ffb0', .5))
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
    out.append(tone(art, shell, [(0, '#c8b060', 0), (.82, '#c8b060', 0), (.86, '#d8c070', .9), (1, '#a88a40', .95)],
                    (68, 30), (68, 90)))
    for poly in ([(48, 52), (62, 42), (74, 42), (78, 56), (68, 70), (52, 70)], [(80, 44), (94, 48), (102, 62), (96, 74),
                                                                               (82, 72), (80, 58)],
                 [(34, 70), (40, 56), (46, 60), (50, 74), (40, 80)]):
        out.append(path(sd(poly), art.rad([(0, '#8ccc5a', .9), (.7, '#6aae48', .6), (1, '#3a6a28', .5)], .4, .35, .7)))
    out.append(soft_line(art, [(28, 80), (64, 84), (110, 80)], 1.6, '#3a5a20', .5))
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
    ws = [4 + 14 * min(1, (i / (n - 1)) / .4) for i in range(n)]
    body = limb(c, ws)
    fill = uball(art, m, 50, 60, 90)
    out.append(strip(art, [(26, 30), (12, 32), (6, 28)], 2, 1.4, '#e02a3a'))       # the forked tongue
    out.append(strip(art, [(12, 32), (5, 35)], 1.4, 1, '#e02a3a'))
    out.append(path(sd(body), fill))
    head = [(44, 32), (36, 20), (26, 18), (18, 22), (16, 30), (24, 36), (36, 40), (48, 42)]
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
    """A sauropod walking left: small head on a long rising neck, a heavy body on four pillar legs, a long tail."""
    m = mat('#62a85a', hi='#c4e8a0')
    out = [shadow(art, 76, 117, 44, 4, .22)]
    for p in ([(66, 92), (72, 104), (74, 114), (62, 114), (60, 100)], [(104, 88), (110, 102), (112, 114), (100, 114), (98, 98)]):
        out.append(path(sd(p), deeper(m['base'], .3)))
    body = [(13, 22), (18, 14), (28, 10), (36, 13), (39, 20), (42, 32), (48, 47), (57, 56), (72, 52), (88, 53), (100, 59),
            (110, 62), (120, 64), (127, 63), (124, 69), (112, 75), (104, 84), (102, 97), (103, 110), (105, 116), (88, 116),
            (88, 104), (84, 95), (70, 96), (64, 98), (64, 110), (66, 116), (50, 116), (50, 104), (47, 92), (40, 80), (35, 63),
            (30, 44), (27, 31), (22, 28), (15, 27)]
    out += solid(art, body, m, (.42, .3), .85, '#c8f0a0', hl=.4)
    out.append(rtone(art, body, '#e4f0b0', .6, (72, 90), 26, mid=.5, sy=.25))
    out.append(rtone(art, body, '#2e5a24', .35, (60, 100), 10))
    for x, y, r in ((70, 62, 3), (82, 60, 3.4), (94, 66, 3), (78, 72, 2.4), (108, 68, 2.2), (52, 56, 2.4)):
        out.append(blob(art, x, y, r * 1.3, r, '#3a6e2e', .45))
    out += dot_eye(art, 27, 17, 2.4)
    out.append(soft_line(art, [(14, 24), (20, 25), (24, 24)], 1.2, '#2e5a24', .7))
    return out


def t_rex(art):
    """A T-Rex in profile facing left: a big head with open jaws and teeth, tiny arms, powerful hind legs, the tail
    held out behind."""
    m = mat('#5a9e46', hi='#bce48a')
    out = [shadow(art, 84, 122, 30, 3.5, .22)]
    out.append(path(sd([(100, 82), (104, 96), (108, 108), (112, 116), (98, 118), (96, 104), (92, 92)]), deeper(m['base'], .3)))
    out.append(path(sd([(10, 36), (34, 40), (14, 46)]), art.lin([(0, '#7a1a1a'), (1, '#3a0808')])))
    body = [(8, 34), (6, 28), (14, 20), (30, 15), (46, 15), (55, 22), (60, 32), (76, 40), (94, 50), (110, 62), (127, 80),
            (123, 84), (106, 75), (92, 73), (91, 83), (87, 95), (90, 106), (93, 114), (99, 119), (95, 122), (73, 122), (69, 118),
            (78, 114), (77, 104), (71, 94), (62, 84), (52, 74), (46, 62), (42, 55), (32, 54), (18, 52), (10, 49), (12, 45),
            (26, 44), (36, 40), (24, 38), (14, 37)]
    out += solid(art, body, m, (.4, .28), .85, '#c8f0a0', hl=.4)
    out.append(rtone(art, body, '#e2eeb0', .55, (54, 70), 20, mid=.5, sx=.6, rot=-35))
    out.append(rtone(art, body, '#2a5a1e', .35, (82, 92), 14))         # the thigh's shade
    for x, y in ((66, 38), (78, 44), (90, 52), (102, 60), (114, 70)):
        out.append(blob(art, x, y + 1, 4.5, 2.6, '#2e6a22', .5, -30))
    out += teeth((12, 17, 22, 27, 32), 37.6, 3.4) + teeth((14, 19, 24, 29), 44.6, 3, down=False)
    out.append(path(sd(arm([(54, 70), (60, 78), (58, 84)], 5, 3)), uball(art, m, 40, 50, 60)))      # the tiny arm
    out.append(blob(art, 56, 72, 4, 3, '#2a5a1e', .3))
    out += round_eye(art, 40, 26, 3.4, '#e8a010', '#ffe070', .5)
    out.append(blob(art, 40, 21, 6, 2.2, '#2a5a1e', .5, -10))
    out.append(ellipse(10, 27, 1.6, 1, '#1e3a12'))
    return out


def dragon(art):
    """A green western dragon walking left: horned head on a raised neck, a bat-like wing, spines along the back, a
    long tail ending in a spade, a cream ridged belly."""
    m = mat('#3fa548', hi='#b4ec8a')
    wing = mat('#a6d860', hi='#effcc0')
    horn = mat('#f0d488', hi='#fff6d8')
    out = [shadow(art, 72, 114, 46, 4, .22)]
    for p in ([(60, 90), (64, 102), (66, 110), (54, 110), (54, 98)], [(102, 86), (108, 98), (112, 108), (100, 108), (98, 96)]):
        out.append(path(sd(p), deeper(m['base'], .3)))
    # the far wing a tone deeper, the near wing rising from the shoulder, its bones as soft ridges
    out.append(path(sd([(60, 58), (70, 26), (84, 16), (90, 28), (98, 38), (84, 56)]), deeper(wing['base'], .25)))
    w = [(52, 60), (58, 34), (66, 14), (80, 6), (96, 8), (112, 18), (106, 26), (102, 36), (94, 40), (90, 50), (80, 52),
         (72, 62)]
    out += solid(art, w, wing, (.4, .3), .85, '#f4ffd0', hl=.35)
    for tip in ((66, 14), (96, 8), (112, 18)):
        out.append(strip(art, [(56, 58), ((56 + tip[0]) / 2, (58 + tip[1]) / 2 + 2), tip], 2.6, 1.2, '#5a8a2a', .7))
    for p in ((30, 28), (38, 26)):
        out += solid(art, [(p[0] - 3, p[1] + 2), (p[0] + 6, p[1] - 10), (p[0] + 9, p[1] - 14), (p[0] + 6, p[1] - 6),
                           (p[0] + 3, p[1] + 3)], horn, glass=False)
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
