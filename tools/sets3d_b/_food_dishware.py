"""SavEmojis Color 3D (style B) — dishware: chopsticks, cutlery, knife, jar and amphora, in their real materials
(lacquered wood, polished steel, glass, terracotta)."""

from sets3d_b._food_k import *  # noqa: F401,F403
from sets3d_b._food_veg import rot_pts, scale_pts
from sets3d_b._food_dishes import METAL

STEEL = dict(hi='#ffffff', light='#f2f5f8', base='#c8ced6', shade='#8a94a2', deep='#4e5662', bounce='#a2aab6')


def steel_fill(art, x0, x1):
    return art.lin([(0, '#8a94a2'), (.2, '#ffffff'), (.42, '#dfe4ea'), (.6, '#aab3bf'), (.82, '#6e7886'), (1, '#4a525e')],
                   x0, 0, x1, 0, user=True)


def fork_pts(cx=64, top=6, bottom=122):
    """A table fork pointing up (local coordinates): four tines, the head, a slim neck and a long handle."""
    tine = [(-9, top + 2), (-7, top), (-5, top + 2), (-4.6, top + 26), (-2.6, top + 26), (-2.6, top + 2), (-1.4, top),
            (0, top + 2), (0, top + 26)]
    half = [(-10, top + 3)]
    pts = [(cx - 10, top + 34), (cx - 10, top + 2), (cx - 8.6, top), (cx - 7.2, top + 2), (cx - 7, top + 24),
           (cx - 4.2, top + 24), (cx - 4.4, top + 2), (cx - 3, top), (cx - 1.6, top + 2), (cx - 1.4, top + 24),
           (cx + 1.4, top + 24), (cx + 1.6, top + 2), (cx + 3, top), (cx + 4.4, top + 2), (cx + 4.2, top + 24),
           (cx + 7, top + 24), (cx + 7.2, top + 2), (cx + 8.6, top), (cx + 10, top + 2), (cx + 10, top + 34),
           (cx + 6, top + 42), (cx + 2.6, top + 50), (cx + 3, top + 62), (cx + 5, bottom - 6), (cx + 3.6, bottom - 1),
           (cx, bottom), (cx - 3.6, bottom - 1), (cx - 5, bottom - 6), (cx - 3, top + 62), (cx - 2.6, top + 50),
           (cx - 6, top + 42)]
    return pts


def knife_pts(cx=64, top=6, bottom=122):
    """A table knife pointing up: a rounded blade with a straight back, a slim bolster, the handle."""
    return [(cx - 6, top + 60), (cx - 6, top + 14), (cx - 4, top + 4), (cx, top), (cx + 3, top + 2), (cx + 6, top + 10),
            (cx + 6.6, top + 30), (cx + 5.6, top + 58), (cx + 3, top + 64), (cx + 4.6, bottom - 6), (cx + 3.4, bottom - 1),
            (cx, bottom), (cx - 3.4, bottom - 1), (cx - 4.6, bottom - 6), (cx - 3, top + 64)]


def spoon_pts(cx=64, top=6, bottom=122):
    bowl = [(cx + 13 * math.cos(math.radians(a)), top + 20 + 20 * math.sin(math.radians(a))) for a in range(-180, 1, 20)]
    return bowl + [(cx + 12, top + 28), (cx + 6, top + 40), (cx + 2.6, top + 50), (cx + 3.2, top + 64), (cx + 5, bottom - 6),
                   (cx + 3.6, bottom - 1), (cx, bottom), (cx - 3.6, bottom - 1), (cx - 5, bottom - 6), (cx - 3.2, top + 64),
                   (cx - 2.6, top + 50), (cx - 6, top + 40), (cx - 12, top + 28)]


def cutlery(art, pts, angle, c, x0, x1, shadow_off=(2.5, 3)):
    """A piece of polished cutlery: a soft shadow on the surface under it, the steel with a bright band along it."""
    p = rot_pts(pts, angle, c)
    d = sd(p, .45)
    return [path(sd([(x + shadow_off[0], y + shadow_off[1]) for x, y in p], .45), '#2a3040', .22),
            group([path(sd(pts, .45), steel_fill(art, x0, x1))], f'rotate({num(angle)} {num(c[0])} {num(c[1])})'),
            coat(art, p, '#ffffff', d=d, hl=.35, edge=.2, dots=1, k=.45)]


# ---------------------------------------------------------------- 🥢 chopsticks

def chopsticks(art):
    out = [shadow(art, 70, 112, 50, 5, .22)]
    lac = dict(hi='#ff9a8a', light='#e8463a', base='#c0281e', shade='#901a14', deep='#520a06', bounce='#a82018')
    # a ceramic rest, then the two lacquered chopsticks lying on it, tapering to bare wooden tips
    rest = [(30, 46), (36, 38), (48, 34), (56, 40), (52, 50), (38, 52)]
    out.append(shadow(art, 44, 52, 16, 3, .3))
    out += solid(art, rest, dict(hi='#ffffff', light='#ffffff', base='#eef1f5', shade='#c4cad3', deep='#8e97a4',
                                 bounce='#b8c0cc'), hl=.4, edge=.2)
    for (a, b), off in ((((8, 26), (116, 110)), 0), (((22, 14), (124, 100)), 1)):
        out.append(path(poly_d(strip([(a[0] + 2, a[1] + 6), (b[0] + 2, b[1] + 8)], 8, 3.6)), '#2a1a10', .2))
        out.append(path(poly_d(strip([a, b], 8, 3.4)), side_gradient(art, lac, a, b, 4)))
        t0 = lerp(a, b, .78)
        out.append(path(poly_d(strip([t0, b], 4.4, 3.4)), side_gradient(art, ramp('#e8c08a'), t0, b, 2.4)))
        out.append(path(poly_d(strip([lerp(a, b, .12), lerp(a, b, .2)], 7.6, 7.2)), '#ffd23a', .9))
        out += line(art, [lerp(a, b, .02), lerp(a, b, .7)], 1.6, '#ffffff', .55)
    return out


# ---------------------------------------------------------------- 🍽️ fork and knife with plate

def plate_cutlery(art):
    out = [shadow(art, 64, 108, 62, 8, .25)]
    out += plate(art, 64, 76, 44, 30, well=.7)
    out += cutlery(art, fork_pts(14, 18, 116), 0, (14, 64), 4, 24)
    out += cutlery(art, knife_pts(114, 18, 116), 0, (114, 64), 108, 120)
    return out


# ---------------------------------------------------------------- 🍴 fork and knife

def fork_and_knife(art):
    out = [shadow(art, 64, 118, 40, 5, .2)]
    out += cutlery(art, knife_pts(64, 4, 124), 30, (64, 64), 58, 70)
    out += cutlery(art, fork_pts(64, 4, 124), -30, (64, 64), 54, 74)
    return out


# ---------------------------------------------------------------- 🥄 spoon

def spoon(art):
    out = [shadow(art, 64, 118, 40, 5, .2)]
    out += cutlery(art, spoon_pts(64, 2, 126), 35, (64, 64), 51, 77)
    # the hollow of the bowl: dark at the top edge, bright where it curves up at the bottom
    c = rot_pts([(64, 22)], 35, (64, 64))[0]
    out.append(ellipse(c[0], c[1], 9.5, 15, art.lin([(0, '#5a6270', .55), (.45, '#ffffff', 0), (1, '#ffffff', .7)], 0, 0, 0, 1),
                       rot=35))
    return out


# ---------------------------------------------------------------- 🔪 kitchen knife

def kitchen_knife(art):
    out = [shadow(art, 64, 116, 50, 5, .2)]
    g = []
    blade = [(52, 4), (58, 6), (70, 18), (76, 40), (76, 76), (52, 76), (50, 40), (48, 16)]
    blade = [(54, 4), (62, 12), (72, 30), (76, 52), (76, 78), (54, 78), (52, 50), (52, 22)]
    g.append(path(sd(blade, .6), steel_fill(art, 50, 78)))
    g.append(path(poly_d(r1([(52, 22), (54, 4), (56, 6), (55, 24), (55, 78), (52, 78), (52, 50)])), '#ffffff', .65))
    g.append(path(poly_d(r1([(73, 34), (76, 52), (76, 78), (74, 78), (74, 52), (71, 34)])), '#6a7280', .5))
    g.append(path(poly_d(r1(rounded_pts([(50, 78), (78, 78), (76, 84), (52, 84)], 2))), art.lin([(0, '#eef1f5'), (1, '#6a7280')],
                                                                                       0, 0, 1, 0)))
    handle = [(53, 84), (75, 84), (76, 100), (75, 120), (70, 125), (58, 125), (53, 120), (52, 100)]
    g.append(path(sd(handle, .6), art.lin([(0, '#5a5f68'), (.25, '#2e3238'), (1, '#0e1014')], 52, 0, 76, 0, user=True)))
    for y in (92, 104, 116):
        g.append(circle(64, y, 2.4, art.ball(METAL)))
    out.append(group(g, 'rotate(40 64 64)'))
    out.append(coat(art, rot_pts(blade, 40, (64, 64)), '#ffffff', hl=.35, edge=.15, dots=1, k=.6))
    return out


# ---------------------------------------------------------------- 🫙 jar

def jar(art):
    out = [shadow(art, 64, 120, 44, 6, .32)]
    # an empty mason jar: thick clear glass with a faint blue-green tint, so its sides read darker than its middle,
    # the heavy glass base, the threaded neck and a screw lid of brushed steel
    prof = [(30, 32), (36, 32), (42, 40), (48, 43), (112, 43), (118, 39)]
    pts = lathe(64, prof, e=.2, smooth=False)
    out.append(path(poly_d(pts), art.lin([(0, '#4e7290', .9), (.1, '#a8c4d8', .6), (.3, '#f4faff', .3), (.62, '#eef6fb', .3),
                                          (.86, '#94b4c8', .65), (1, '#3e6280', .95)], 21, 0, 107, 0, user=True)))
    out.append(path(poly_d(r1(ellipse_pts(64, 112, 41, 8, 24, a0=0, a1=180) + ellipse_pts(64, 104, 40, 8, 24, a0=180, a1=0))),
                    art.lin([(0, '#6a90aa', .55), (1, '#b8d4e4', .7)], 0, 0, 0, 1)))
    out.append(ellipse(64, 104, 38, 7, '#ffffff', .35))
    out.append(path(poly_d(r1(ellipse_pts(64, 43, 43, 8.6, 24, a0=0, a1=180) + ellipse_pts(64, 46, 42, 8.4, 24, a0=180, a1=0))),
                    '#6a8ea8', .45))
    out.append(streak(art, 32, 52, 106, 6, .8))
    out.append(streak(art, 92, 56, 102, 3, .45))
    out.append(coat(art, pts, '#e8f4ff', poly=True, hl=.35, edge=0, dots=1))
    # the lid
    lid = lathe(64, [(14, 33), (32, 33)], e=.2, smooth=False)
    out.append(path(poly_d(lid), art.tube(METAL, 31, 0, 97, 0, user=True)))
    for y in (19, 24, 29):
        out += line(art, ellipse_pts(64, y, 32, 6.4, 10, a0=172, a1=8), 1.6, '#4a525e', .45)
    out.append(ellipse(64, 14, 33, 6.6, art.lin([(0, '#ffffff'), (1, '#8e97a4')])))
    out.append(ellipse(64, 14, 25, 4.6, art.lin([(0, '#b4bcc8'), (1, '#eef1f5')])))
    return out


# ---------------------------------------------------------------- 🏺 amphora

def amphora(art):
    clay = dict(hi='#ffd0a0', light='#f0a060', base='#d27a3a', shade='#ac5a24', deep='#6a300e', bounce='#ba6a30')
    out = [shadow(art, 64, 122, 26, 4, .3)]
    # the two handles from the neck to the shoulders, behind the body
    for s in (-1, 1):
        h = [(64 + s * 10, 24), (64 + s * 26, 20), (64 + s * 34, 30), (64 + s * 30, 44)]
        out.append(path(poly_d(strip(h, 6, 6)), art.lin([(0, clay['light']), (1, clay['deep'])], 0, 0, 1, 1)))
    prof = [(12, 15), (16, 12), (22, 10), (34, 11), (44, 28), (60, 36), (80, 34), (98, 24), (110, 13), (116, 9), (120, 13)]
    out += vbody(art, 64, prof, clay, e=.2, hl=.45, dots=0, per=4)
    body = lathe(64, prof, .2)
    # black-figure decoration: a dark band with a running meander, a frieze of leaves round the shoulder
    def bandpts(y0, y1):
        return clip([(10, y0), (118, y0), (118, y1), (10, y1)], body)
    out.append(path(poly_d(r1(bandpts(56, 76))), '#1e1410', .9))
    for k in range(-3, 4):
        x = 64 + k * 9.5
        out.append(path(poly_d(r1([(x - 3.5, 60), (x + 3.5, 60), (x + 3.5, 71), (x - 1, 71), (x - 1, 65), (x + 1.4, 65),
                                   (x + 1.4, 62.4), (x - 3.5, 62.4)])), '#e8904a', .9))
    out.append(path(poly_d(r1(bandpts(44, 47))), '#1e1410', .85))
    out.append(path(poly_d(r1(bandpts(84, 87))), '#1e1410', .85))
    for k in range(-4, 5):
        out.append(ellipse(64 + k * 6.5, 40, 2.2, 3.6, '#1e1410', .8))
    out.append(path(poly_d(body), art.lin([(0, '#ffffff', .14), (.3, '#ffffff', 0), (.75, '#2a0c00', 0), (1, '#2a0c00', .35)],
                                          30, 0, 100, 0, user=True)))
    out.append(ellipse(64, 12, 15, 3, art.lin([(0, '#ffd0a0'), (1, '#8a4418')])))
    out.append(ellipse(64, 12.4, 11, 2, '#3a1a08'))
    return out


DRAW = {
    '1f962': chopsticks,
    '1f37d': plate_cutlery,
    '1f374': fork_and_knife,
    '1f944': spoon,
    '1f52a': kitchen_knife,
    '1fad9': jar,
    '1f3fa': amphora,
}
