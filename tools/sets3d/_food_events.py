"""SavEmojis Color 3D (style B) — events: festivals, party things, ribbons and tickets. One maker per emoji, each drawn
from the real object and how it is used."""

from sets3d._food_k import *  # noqa: F401,F403
from sets3d._food_veg import rot_pts, scale_pts
from sets3d._food_dishes import METAL

GOLD_M = dict(hi='#fff7c2', light='#ffe25a', base='#ffc21a', shade='#f09a0c', deep='#b86a06', bounce='#f2a83a')
RED_M = dict(hi='#ffa0a0', light='#ff5a5a', base='#e8202e', shade='#b81222', deep='#760814', bounce='#c81c2a')
CONFETTI = ['#ff4a6a', '#ffc21a', '#3aa8f0', '#5ad06a', '#af52de', '#ff8a2a']
NIGHT = ('#24345e', '#0c1430')


def night_tile(art, x=6, y=6, w=116, h=116, r=24):
    pts = rounded_pts([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], r, 5)
    return [path(poly_d(r1([(px + 1.5, py + 3) for px, py in pts])), '#0a1024', .35),
            path(poly_d(r1(pts)), art.lin([(0, '#3a4c80'), (.5, '#1e2c58'), (1, '#0c1430')], 0, 0, .4, 1)),
            path(poly_d(r1(pts)), art.rad([(0, '#ffffff', .12), (.5, '#ffffff', 0), (1, '#ffffff', 0)], .25, .15, .6))]


def ribbon_band(pts, w):
    return strip(pts, w, w, per=6)


# ---------------------------------------------------------------- 🎃 jack-o-lantern

def jack_o_lantern(art):
    m = dict(hi='#ffd08a', light='#ffa040', base='#f4801c', shade='#d4600c', deep='#8e3604', bounce='#e06a14')
    out = [shadow(art, 64, 120, 52, 6, .3)]
    body = [(64, 30), (86, 24), (110, 36), (120, 64), (114, 94), (94, 114), (64, 119), (34, 114), (14, 94), (8, 64), (18, 36),
            (42, 24)]
    out.append(path(sd(body), art.ball(m, .38, .32, .8)))
    for x0, x1 in ((40, 34), (52, 48), (76, 80), (88, 94)):
        out += line(art, [((x0 + 64) / 2, 32), (x0 - (64 - x0) * .25, 70), (x1, 114)], 4.4, '#a84206', .35)
    # the carved face: holes glowing with the candle inside, a darker cut edge round each
    face = [[(30, 66), (40, 46), (52, 66)], [(76, 66), (88, 46), (98, 66)], [(58, 76), (64, 66), (70, 76)],
            [(28, 84), (40, 92), (46, 86), (54, 96), (64, 90), (74, 96), (82, 86), (88, 92), (100, 84), (92, 104), (64, 110),
             (36, 104)]]
    glow = art.rad([(0, '#fffbd0'), (.4, '#ffd84a'), (1, '#ff8a10')], 64, 80, 40, user=True)
    for h in face:
        out.append(path(poly_d(r1(rounded_pts(h, 2, 2))), '#6a2402'))
        out += mark('glow', [path(poly_d(r1(rounded_pts([(x + .8, y + 1.6) for x, y in h], 2, 2))), glow)])
    out.append(coat(art, body, '#ffc080', hl=.45, dots=1, edge=.35))
    out += stem_c(art, [(64, 32), (62, 22), (68, 12)], 9, 7, ramp('#6a7a2a'))
    out.append(ellipse(68, 12, 3.6, 2.2, '#c8c080', rot=-30))
    return out


# ---------------------------------------------------------------- 🎄 Christmas tree

def christmas_tree(art):
    m = dict(hi='#a8e090', light='#4eaa4a', base='#1e7a32', shade='#145e26', deep='#063a14', bounce='#186a2c')
    out = [shadow(art, 64, 122, 40, 5, .3)]
    out.append(path(poly_d(r1(rounded_pts([(56, 98), (72, 98), (72, 114), (56, 114)], 2))),
                    art.lin([(0, '#a8683a'), (1, '#5a3014')], 0, 0, 1, 0)))
    out += box(art, [(42, 108), (86, 108), (90, 112), (38, 112)], 10, (art.lin([(0, '#ff8080'), (1, '#c81c2a')]),
                                                                     art.lin([(0, '#e8303a'), (1, '#a01020')], 0, 0, 1, 0),
                                                                     '#760814'))
    # one silhouette: three tiers stepping out, the lower edge of each tier softly scalloped
    tree = [(64, 8), (78, 34), (72, 36), (94, 62), (84, 64), (112, 96), (96, 100), (80, 98), (64, 102), (48, 98), (32, 100),
            (16, 96), (44, 64), (34, 62), (56, 36), (50, 34)]
    out.append(path(sd(tree, .55), art.ball(m, .42, .3, .85)))
    for y, w in ((36, 12), (63, 20)):
        out += line(art, [(64 - w, y + 2), (64, y + 6), (64 + w, y + 2)], 4, '#063a14', .35)
    # a golden garland and the baubles
    for pts in (((40, 56), (64, 50), (84, 46)), ((30, 86), (62, 78), (98, 74))):
        out.append(path(poly_d(strip(list(pts), 3, 3)), art.lin([(0, '#fff2a0'), (1, '#e0a010')], 0, 0, 0, 1)))
    for x, y, c in ((52, 40, '#e8202e'), (74, 58, '#3aa8f0'), (46, 66, '#ffc21a'), (84, 88, '#e8202e'), (40, 92, '#3aa8f0'),
                    (64, 90, '#ffc21a'), (66, 30, '#ffc21a'), (98, 92, '#af52de')):
        out += mark('bauble', sphere(art, x, y, 4.6, ramp(c), hl=.5, dots=1, edge=.2))
    out.append(coat(art, tree, '#a0e080', hl=.35, edge=.3, k=.55))
    star = star_pts(64, 10, 11, 4.6)
    out += mark('star', solid(art, rounded_pts(star, 1.2, 2), GOLD_M, hl=.5, dots=1, edge=.3, poly=True), x=64, y=10)
    return out


# ---------------------------------------------------------------- 🎆 fireworks

def burst(art, cx, cy, r, color, n=12, w=3.6):
    out = [circle(cx, cy, r * 1.05, art.fade(color, .25))]
    tip = lighter(color, .55)
    for i in range(n):
        a = i * 360 / n
        p0, p1 = polar(cx, cy, r * .25, a), polar(cx, cy, r * .92, a)
        q = [polar(p0[0], p0[1], w * .2, a + 90), polar(p1[0], p1[1], w * .5, a + 90), polar(p1[0], p1[1], w * .5, a - 90),
             polar(p0[0], p0[1], w * .2, a - 90)]
        out.append(path(poly_d(r1(q)), color, .9))
        out.append(circle(*polar(cx, cy, r, a), w * .7, tip))
    return out


def fireworks(art):
    out = night_tile(art)
    out += mark('burst', burst(art, 48, 48, 32, '#ff5a8a', 14) + burst(art, 48, 48, 14, '#ffd23a', 8, 2.6), x=48, y=48)
    out += mark('burst', burst(art, 90, 82, 26, '#4ab8ff', 12, 3.2) + burst(art, 90, 82, 10, '#ffffff', 6, 2.2), x=90, y=82)
    out += mark('burst', burst(art, 32, 96, 12, '#7ad65a', 8, 2.4), x=32, y=96)
    for x, y in ((100, 26), (112, 46), (20, 24), (74, 112)):
        out += mark('sparkle', [circle(x, y, 1.6, WHITE, .8)])
    return out


# ---------------------------------------------------------------- 🎇 sparkler

def sparkler(art):
    out = [shadow(art, 30, 120, 14, 2.5, .2)]
    out.append(path(poly_d(strip([(20, 122), (72, 56)], 4, 4)), art.lin([(0, '#8a929e'), (1, '#4a505a')], 0, 0, 1, 0)))
    out.append(path(poly_d(strip([(46, 89), (72, 56)], 6, 6)), art.lin([(0, '#6a5a4a'), (1, '#2a2420')], 0, 0, 1, 0)))
    cx, cy = 76, 50
    out.append(circle(cx, cy, 40, art.fade('#ffb02a', .35)))
    for i in range(16):
        a = i * 22.5 + 6
        L = 40 if i % 2 else 28
        p1 = polar(cx, cy, L, a)
        c = '#ff8a1a' if i % 3 == 0 else '#ffc21a'
        out.append(path(poly_d(strip([(cx, cy), p1], 3.4, .6)), c))
        if i % 2:
            q = polar(cx, cy, L * .7, a)
            for b in (-35, 35):
                out.append(path(poly_d(strip([q, polar(q[0], q[1], 8, a + b)], 1.8, .4)), '#ffe07a'))
    out.append(circle(cx, cy, 13, art.rad([(0, '#ffffff'), (.5, '#fff4b0'), (1, '#ffd84a', 0)])))
    out.append(sparkle(112, 16, 7, .95, '#ffc21a'))
    out.append(sparkle(36, 28, 5, .95, '#ff8a1a'))
    out.append(sparkle(114, 92, 5, .9, '#ffc21a'))
    return out


# ---------------------------------------------------------------- 🧨 firecracker

def firecracker(art):
    out = [shadow(art, 60, 120, 30, 4, .3)]
    g = []
    prof = [(36, 22), (118, 22)]
    g += vbody(art, 60, prof, RED_M, e=.26, hl=.45, dots=1, smooth=False)
    for y0, y1 in ((44, 52), (100, 108)):
        g.append(path(poly_d(lathe(60, [(y0, 22.3), (y1, 22.3)], .26, smooth=False)), art.tube(GOLD_M, 38, 0, 82, 0, user=True)))
    g.append(ellipse(60, 36, 22, 5.7, art.lin([(0, '#ff9a9a'), (1, '#c81c2a')])))
    g.append(ellipse(60, 36.5, 15, 3.6, art.rad([(0, '#a01020'), (1, '#e8505a')])))
    g.append(path(poly_d(strip([(60, 36), (64, 22), (74, 12)], 3, 2.4)), '#5a4a3a'))
    out.append(group(g, 'rotate(18 60 78)'))
    out.append(circle(84, 14, 12, art.fade('#ffb02a', .5)))
    out.append(sparkle(84, 14, 12, .95, '#ffc21a'))
    out.append(sparkle(84, 14, 6, 1, '#ffffff'))
    for x, y in ((100, 24), (96, 4), (72, 6), (102, 12)):
        out.append(circle(x, y, 1.8, '#ff8a1a'))
    return out


# ---------------------------------------------------------------- ✨ sparkles

def sparkles(art):
    gold = dict(hi='#fffbd0', light='#ffe04a', base='#ffbc10', shade='#e8920a', deep='#a85a00', bounce='#f0a010')
    out = []
    for cx, cy, r in ((50, 70, 42), (100, 28, 21), (100, 98, 16)):
        # a fat four-point star, its sides curved inward
        star = []
        for i in range(4):
            tip, nxt = polar(cx, cy, r, i * 90 - 90), polar(cx, cy, r, i * 90)
            ctl = polar(cx, cy, r * .34, i * 90 - 45)
            for k in range(8):
                t = k / 8
                star.append(((1 - t) ** 2 * tip[0] + 2 * t * (1 - t) * ctl[0] + t * t * nxt[0],
                             (1 - t) ** 2 * tip[1] + 2 * t * (1 - t) * ctl[1] + t * t * nxt[1]))
        out += mark('sparkle', solid(art, star, gold, lc=(.4, .35), r=.7, hl=.5, dots=1, edge=.3, k=.55, poly=True))
    return out


# ---------------------------------------------------------------- 🎈 balloon

def balloon(art):
    out = []
    out += mark('string', [path(poly_d(strip([(64, 96), (58, 108), (66, 116), (60, 126)], 1.6, 1.6)), '#8a929e')])
    body = [(64, 6), (88, 10), (106, 30), (108, 56), (96, 80), (76, 94), (64, 96), (52, 94), (32, 80), (20, 56), (22, 30),
            (40, 10)]
    k = len(out)
    out += solid(art, body, RED_M, lc=(.36, .3), r=.8, tint='#ff8a90', hl=.6, dots=1, edge=.4)
    out.append(path(sd([(58, 94), (64, 92), (70, 94), (72, 101), (64, 99), (56, 101)], .7), art.lin([(0, '#e8303a'), (1, '#8a0a18')])))
    out[k:] = mark('balloon', out[k:], x=64, y=100)
    return out


# ---------------------------------------------------------------- 🎉 party popper

def party_popper(art):
    out = []
    # streamers and confetti bursting out of the mouth of the cone
    for i, pts in enumerate((((54, 64), (60, 40), (50, 24), (60, 6)), ((60, 70), (84, 52), (96, 30), (118, 24)),
                             ((62, 76), (90, 72), (104, 84), (124, 76)), ((56, 66), (40, 46), (28, 40), (16, 22)))):
        out.append(mark('streamer', path(poly_d(strip(list(pts), 4, 3)), CONFETTI[i])))
    for i, (x, y) in enumerate(((74, 30), (100, 50), (84, 14), (110, 64), (36, 22), (92, 92), (68, 46), (112, 10), (44, 50))):
        q = rot_pts([(x - 2.6, y - 4.4), (x + 2.6, y - 4.4), (x + 2.6, y + 4.4), (x - 2.6, y + 4.4)], i * 37, (x, y))
        out.append(mark('confetti', path(poly_d(r1(q)), CONFETTI[i % 6])))
    k0 = len(out)
    # the cone: gold paper with red spiral stripes, its open mouth towards the top right
    cone = [(10, 118), (48, 58), (70, 80)]
    out.append(path(poly_d(r1(cone)), art.lin([(0, '#fff2a0'), (.5, '#ffc21a'), (1, '#c87a06')], 0, 0, 1, 1)))
    for t in (.25, .5, .75):
        a, b = lerp((10, 118), (48, 58), t), lerp((10, 118), (70, 80), t)
        out.append(path(poly_d(r1(clip([a, (a[0] + 6, a[1] + 2), (b[0] + 2, b[1] + 6), b], cone))), '#e8202e', .9))
    out.append(ellipse(59, 69, 15.5, 6, art.lin([(0, '#c87a06'), (1, '#5a3002')]), rot=45))
    out.append(coat(art, cone, '#fff2a0', poly=True, hl=.4, edge=.2))
    out[k0:] = mark('cone', out[k0:])
    return out


# ---------------------------------------------------------------- 🎊 confetti ball

def confetti_ball(art):
    out = []
    for i, pts in enumerate((((56, 34), (44, 62), (50, 90), (38, 118)), ((61, 34), (58, 64), (64, 92), (56, 114)),
                             ((67, 34), (72, 62), (66, 90), (76, 120)), ((72, 34), (86, 60), (82, 88), (94, 116)))):
        out += mark('streamer', [path(poly_d(strip(list(pts), 4, 3)), CONFETTI[i])], x=pts[0][0], y=pts[0][1])
    for i, (x, y) in enumerate(((20, 84), (110, 86), (30, 106), (100, 104), (64, 104), (14, 112), (116, 112), (44, 82), (86, 80))):
        q = rot_pts([(x - 2.6, y - 4.4), (x + 2.6, y - 4.4), (x + 2.6, y + 4.4), (x - 2.6, y + 4.4)], i * 41, (x, y))
        out += mark('confetti', [path(poly_d(r1(q)), CONFETTI[i % 6])])
    # the two golden halves of the kusudama ball, hinged at the top and swung open like a clam
    H = (64, 26)
    for a0, sweep in ((150, 1), (30, -1)):
        P = polar(H[0], H[1], 46, a0)
        c = lerp(H, P, .5)
        half = [polar(c[0], c[1], 23, a0 + sweep * k * 15) for k in range(13)]
        out += mark('half', solid(art, half, GOLD_M, lc=(.42, .3), r=.8, hl=.45, dots=1, edge=.3, poly=True)
                    + [ellipse(c[0], c[1], 23, 6.5, art.lin([(0, '#8a4a04'), (1, '#e0a010')]), rot=a0 - 90 + (180 if sweep < 0 else 0)),
                       ellipse(c[0], c[1], 20, 4.4, art.lin([(0, '#5a2a02'), (1, '#a86a08')]), rot=a0 - 90 + (180 if sweep < 0 else 0))],
                    x=H[0], y=H[1], side=sweep)
    out.append(path(poly_d(strip([(64, 6), (64, 26)], 3, 3)), '#c87a06'))
    out += sphere(art, 64, 26, 5, RED_M, hl=.5, dots=1, edge=.2)
    return out


# ---------------------------------------------------------------- 🎋 tanabata tree

def tanabata(art):
    bamboo = dict(hi='#d8f8a0', light='#8ad05a', base='#5aa83a', shade='#3e8a2a', deep='#1e5a14', bounce='#4e9a32')
    out = [shadow(art, 54, 122, 18, 3, .25)]
    out.append(path(poly_d(strip([(72, 4), (54, 124)], 8, 9)), side_gradient(art, bamboo, (72, 4), (54, 124), 4.5)))
    for y in (40, 80):
        x = 72 - (y - 4) * 18 / 120
        out.append(path(poly_d(strip([(x - 6, y + 1), (x + 6, y - 1)], 3, 3)), '#2e7a20'))
    for b, t in (((68, 30), (104, 18)), ((64, 52), (24, 40)), ((60, 76), (98, 66)), ((66, 40), (40, 18)),
                 ((58, 90), (16, 84))):
        out += leaf_c(art, b, t, 9, ramp('#4ea534'), bend=.06, veins=0, hl=.3)
    # the paper wishes (tanzaku) hanging on threads
    for x, y, c, a in ((94, 32, '#ff5a8a', 8), (30, 56, '#ffc21a', -8), (96, 80, '#3aa8f0', 6), (22, 98, '#af52de', -6)):
        out.append(path(poly_d(strip([(x, y - (8 if x < 25 else 12)), (x, y - 4)], 1.2, 1.2)), '#8a929e'))
        q = rot_pts([(x - 7, y - 4), (x + 7, y - 4), (x + 7, y + 26), (x - 7, y + 26)], a, (x, y))
        out.append(path(poly_d(r1(q)), art.lin([(0, lighter(c, .35)), (1, c)], 0, 0, 1, 1)))
    return out


# ---------------------------------------------------------------- 🎍 pine decoration

def pine_decoration(art):
    bamboo = dict(hi='#e0f8b0', light='#9ad86a', base='#68b242', shade='#4a922e', deep='#245a14', bounce='#58a238')
    out = [shadow(art, 64, 122, 46, 5, .3)]
    # pine sprigs behind, three bamboo stalks cut on a slant, a woven straw base tied with rope
    for x, y in ((26, 74), (102, 72), (40, 62), (90, 60)):
        tuft = [polar(x, y, 15 if i % 2 else 9, i * 24) for i in range(15)]
        out.append(path(sd(tuft, .6), art.ball(ramp('#2e7a3a'), .4, .3, .8)))
    for x, top, cut in ((46, 28, 10), (64, 10, 12), (82, 32, 10)):
        stalk = [(x - 8, top + cut), (x + 8, top), (x + 8, 100), (x - 8, 100)]
        out.append(path(poly_d(r1(stalk)), art.tube(bamboo, x - 8, 0, x + 8, 0, user=True)))
        out.append(path(poly_d(r1([(x - 8, top + cut), (x + 8, top), (x + 6, top + 4), (x - 6, top + cut + 2.6)])), '#f0f8d8'))
        out.append(ellipse(x, top + cut / 2 + 1.4, 7, 2.6, '#fbfde8', rot=-math.degrees(math.atan2(cut, 16))))
        out.append(path(poly_d(r1([(x - 8, top + 46), (x + 8, top + 46), (x + 8, top + 49), (x - 8, top + 49)])), '#2e7a20', .7))
    straw = dict(hi='#fff2c0', light='#f0d088', base='#d8b060', shade='#b48c40', deep='#7a5a1e', bounce='#c49c4a')
    out += vbody(art, 64, [(86, 42), (122, 38)], straw, e=.22, hl=.3, smooth=False)
    for k in range(-5, 6):
        x = 64 + k * 7.5
        out.append(path(poly_d(r1([(x - 1, 92), (x + 1, 92), (x + 1, 120), (x - 1, 120)])), '#9a7430', .35))
    out.append(path(poly_d(r1(lathe(64, [(98, 41.8), (103, 41.2)], .22, smooth=False))), '#c8302a'))
    out.append(ellipse(64, 86, 42, 9.2, art.lin([(0, '#f0d088'), (1, '#9a7430')])))
    return out


# ---------------------------------------------------------------- 🎎 Japanese dolls

SKIN = dict(hi='#ffffff', light='#ffffff', base='#fbf4ec', shade='#e8d6c4', deep='#a89078', bounce='#d8c4b0')
HAIR = '#16121a'


def _hina(art, cx, robe, layers, emperor):
    out = []
    # the seated figure: wide stiff robes spreading to the floor, sleeves meeting in front
    body = [(cx - 30, 110), (cx - 31, 92), (cx - 26, 72), (cx - 15, 60), (cx, 57), (cx + 15, 60), (cx + 26, 72), (cx + 31, 92),
            (cx + 30, 110)]
    out += solid(art, body, robe, lc=(.38, .25), r=.9, hl=.35, edge=.25, k=.7)
    # the layered collars of the robes beneath, in a V down the chest
    for i, c in enumerate(layers):
        out.append(path(poly_d(strip([(cx - 13 + i * 2.6, 59), (cx, 86 - i * 3.4), (cx + 13 - i * 2.6, 59)], 3.4, 3.4, per=1)), c))
    # the sleeves folded over each other, the hands holding the baton (shaku) or the fan
    for sx in (-1, 1):
        out += line(art, [(cx + sx * 26, 74), (cx + sx * 14, 90), (cx + sx * 4, 92)], 3, robe['deep'], .45)
    if emperor:
        out.append(path(poly_d(strip([(cx, 96), (cx + 1, 70)], 4.4, 3.2)), art.lin([(0, '#e8c890'), (1, '#a07a40')], 0, 0, 1, 0)))
    else:
        fan = [(cx - 9, 72), (cx + 9, 72), (cx + 3, 94), (cx - 3, 94)]
        out.append(path(poly_d(r1(fan)), art.lin([(0, '#fff2a0'), (1, '#e0a010')], 0, 0, 1, 1)))
        for k in (-4, 0, 4):
            out += line(art, [(cx + k * .3, 92), (cx + k * 1.8, 74)], 1.2, '#e8303a', .7, taper=1)
    out.append(ellipse(cx, 92, 6, 3, SKIN['shade']))
    # the head: white face, black hair, the emperor's lacquered cap with its tall tail, the empress's gold crown
    if not emperor:
        for sx in (-1, 1):
            out.append(path(poly_d(strip([(cx + sx * 10, 40), (cx + sx * 13, 56), (cx + sx * 15, 70)], 6, 4)), HAIR))
    out += sphere(art, cx, 45, 12, SKIN, hl=.35, dots=0, edge=.2)
    out.append(path(sd([(cx - 13, 46), (cx - 12, 36), (cx, 31), (cx + 12, 36), (cx + 13, 46), (cx + 7, 38), (cx, 37),
                        (cx - 7, 38)], .8), HAIR))
    for sx in (-1, 1):
        out.append(ellipse(cx + sx * 4.6, 47, 1.7, 1.1, '#2a1a10'))
        out.append(blob(art, cx + sx * 7, 51, 3, 2, '#ff8a9a', .45))
    out.append(ellipse(cx, 53, 1.9, 1.1, '#e8303a'))
    if emperor:
        out.append(path(sd([(cx - 9, 34), (cx - 8, 26), (cx, 23), (cx + 8, 26), (cx + 9, 34)], .7), HAIR))
        out.append(path(poly_d(strip([(cx + 2, 26), (cx + 4, 12), (cx + 3, 2)], 5, 4)), HAIR))
    else:
        crown = [(cx - 10, 34), (cx - 9, 26), (cx - 5, 30), (cx, 22), (cx + 5, 30), (cx + 9, 26), (cx + 10, 34)]
        out.append(path(poly_d(r1(crown)), art.lin([(0, '#fff2a0'), (1, '#d08a10')], 0, 0, 1, 1)))
        for x in (cx - 9, cx, cx + 9):
            out.append(circle(x, 24 if x == cx else 27, 1.8, '#e8303a'))
    return out


def japanese_dolls(art):
    out = [shadow(art, 64, 122, 60, 4, .3)]
    # the gold folding screen behind, six panels catching the light in turn
    for i in range(6):
        x0 = 6 + i * 19.33
        c = ('#ffe27a', '#f0b830') if i % 2 == 0 else ('#f6c844', '#d8961a')
        out.append(path(poly_d(r1([(x0, 12 + (i % 2) * 2), (x0 + 19.33, 12 + ((i + 1) % 2) * 2), (x0 + 19.33, 104),
                                   (x0, 104)])), art.lin([(0, c[0]), (1, c[1])], 0, 0, 1, 1)))
    out.append(path(poly_d(r1([(6, 10), (122, 10), (122, 15), (6, 15)])), '#3a1a0a'))
    # the red felt dais
    out += box(art, [(4, 104), (124, 104), (126, 110), (2, 110)], 10, (art.lin([(0, '#ff5a4a'), (1, '#c81c1a')]), '#a01410',
                                                                      '#760808'))
    navy = dict(hi='#8a9ad8', light='#3a4a90', base='#1e2a64', shade='#141c48', deep='#060a22', bounce='#18225a')
    crimson = dict(hi='#ffb0b0', light='#ff5a5a', base='#d81e2a', shade='#a8121e', deep='#600610', bounce='#b81824')
    out += _hina(art, 36, navy, ('#ffffff', '#c8302a', '#ffffff'), True)
    out += _hina(art, 92, crimson, ('#3ea84a', '#ffc21a', '#8a4ac8', '#ffffff'), False)
    return out


# ---------------------------------------------------------------- 🎏 carp streamer

def _carp(art, x0, y, L, H, color, wave=0):
    m = ramp(color)
    body = []
    for i in range(9):
        t = i / 8
        body.append((x0 + t * L, y - H / 2 * (1 - .25 * t) + 2 * math.sin(t * 6 + wave)))
    tail = [(x0 + L + 10, y - H * .6), (x0 + L + 4, y), (x0 + L + 10, y + H * .6)]
    lower = [(x0 + t * L, y + H / 2 * (1 - .25 * t) + 2 * math.sin(t * 6 + wave)) for t in (i / 8 for i in range(8, -1, -1))]
    pts = body + tail + lower
    out = [path(poly_d(r1(pts)), art.lin([(0, m['light']), (.5, m['base']), (1, m['deep'])], 0, 0, 0, 1))]
    for k in range(3):
        sx = x0 + 14 + k * 10
        out += line(art, [(sx, y - H * .35), (sx + 4, y), (sx, y + H * .35)], 2, m['hi'], .55)
    out.append(ellipse(x0 + 2, y, 3.2, H / 2, art.lin([(0, '#ffffff'), (1, '#d8d8d8')])))
    out.append(circle(x0 + 9, y - H * .12, 4.4, '#ffffff'))
    out.append(circle(x0 + 9.6, y - H * .1, 2.4, '#1a1414'))
    out.append(coat(art, pts, lighter(m['light'], .3), poly=True, hl=.35, edge=.2))
    return out


def carp_streamer(art):
    out = [shadow(art, 18, 122, 10, 2, .25)]
    out.append(path(poly_d(strip([(16, 4), (18, 124)], 4.4, 4.4)), art.lin([(0, '#eef1f5'), (1, '#6a7280')], 0, 0, 1, 0)))
    out += sphere(art, 16, 6, 5, GOLD_M, hl=.5, dots=1, edge=.2)
    for i, (y, L, H, c) in enumerate(((28, 90, 24, '#2a2a3a'), (62, 82, 22, '#e8303a'), (94, 72, 20, '#3a7ae8'))):
        out.append(path(poly_d(strip([(18, y - H / 2 + 1), (22, y - H / 2 + 2)], 1, 1)), '#6a7280'))
        out += _carp(art, 22, y, L, H, c, i)
    return out


# ---------------------------------------------------------------- 🎐 wind chime

def wind_chime(art):
    out = []
    out.append(path(poly_d(strip([(64, 2), (64, 18)], 1.4, 1.4)), '#8a929e'))
    # a glass bell (furin) painted with a goldfish, the clapper and the paper strip that catches the wind
    out.append(path(poly_d(strip([(64, 54), (64, 74)], 1.2, 1.2)), '#8a929e'))
    paper = [(56, 74), (72, 74), (76, 120), (60, 122)]
    out.append(path(poly_d(r1(paper)), art.lin([(0, '#ffffff'), (1, '#c8d8f0')], 0, 0, 1, 1)))
    out.append(path(poly_d(r1([(60, 84), (68, 84), (68, 86), (60, 86)])), '#3a7ae8', .7))
    out.append(path(poly_d(r1([(61, 92), (70, 92), (70, 94), (61, 94)])), '#e8303a', .6))
    bell = [(64, 16), (80, 20), (90, 34), (92, 52), (96, 58), (64, 60), (32, 58), (36, 52), (38, 34), (48, 20)]
    out.append(path(sd(bell, .8), art.lin([(0, '#4e7290', .95), (.15, '#b8d4ea', .7), (.5, '#eaf4fc', .5), (.85, '#a8c8e4', .7),
                                           (1, '#3e6280', .95)], 0, 0, 1, 0)))
    out.append(path(sd([(36, 50), (64, 46), (92, 50), (93, 56), (64, 54), (35, 56)], .7), '#3a7ae8', .8))
    for x, y, a in ((52, 34, -20), (76, 38, 20)):
        f = rot_pts([(x - 9, y), (x - 3, y - 6), (x + 5, y - 4), (x + 10, y - 8), (x + 10, y + 6), (x + 4, y + 3), (x - 3, y + 6)],
                    a, (x, y))
        out.append(path(sd(f, .7), '#ff5a3a', .95))
    out.append(ellipse(64, 58, 30, 5, art.lin([(0, '#7f9cb4', .4), (1, '#ffffff', .6)])))
    out.append(ellipse(64, 58, 26, 3.6, '#ffffff', .3))
    out.append(streak(art, 46, 24, 54, 3, .7))
    out.append(ellipse(64, 18, 6, 2.4, '#c8302a'))
    return out


# ---------------------------------------------------------------- 🎑 moon viewing ceremony

def moon_viewing(art):
    out = night_tile(art)
    out.append(circle(80, 40, 30, art.fade('#fff4c0', .3)))
    out += sphere(art, 80, 40, 20, dict(hi='#ffffff', light='#fffbe0', base='#fff0a8', shade='#f0d070', deep='#c8a040',
                                        bounce='#e8c860'), hl=.35, dots=0, edge=.2)
    for x, y, r in ((74, 34, 4), (86, 46, 3), (84, 32, 2)):
        out.append(circle(x, y, r, '#e8d080', .5))
    # pampas grass on the left, the stand of dango in front
    for x0, x1, top in ((20, 14, 30), (28, 32, 22), (36, 46, 36)):
        out.append(path(poly_d(strip([(x0, 116), (x1, top)], 2, 1.2)), '#a8b870'))
        out.append(path(sd([(x1 - 4, top + 14), (x1, top - 4), (x1 + 4, top + 14), (x1, top + 22)], .7),
                        art.lin([(0, '#fff8e0'), (1, '#c8b890')])))
    out += box(art, [(50, 98), (110, 98), (116, 104), (44, 104)], 12, ('#e8c890', '#c8a060', '#9a7a3a'))
    for x, y in ((62, 92), (78, 92), (94, 92), (70, 80), (86, 80), (78, 68)):
        out += sphere(art, x, y, 8, dict(hi='#ffffff', light='#ffffff', base='#f6f0e2', shade='#dcd0bc', deep='#a8987c',
                                         bounce='#d0c4ae'), hl=.4, dots=0, edge=.2)
    return out


# ---------------------------------------------------------------- 🧧 red envelope

def red_envelope(art):
    out = [shadow(art, 64, 120, 42, 5, .3)]
    env = [(24, 10), (104, 10), (104, 116), (24, 116)]
    out.append(path(poly_d(r1(rounded_pts(env, 5, 3))), art.lin([(0, '#ff5a5a'), (.5, '#e8202e'), (1, '#9a0a18')], 0, 0, 1, 1)))
    flap = [(24, 14), (104, 14), (104, 30), (64, 56), (24, 30)]
    out.append(path(poly_d(r1([(x + 1, y + 3) for x, y in rounded_pts(flap, 4, 3)])), '#5a0410', .35))
    out.append(path(poly_d(r1(rounded_pts(flap, 4, 3))), art.lin([(0, '#ff6a6a'), (1, '#c81424')], 0, 0, 0, 1)))
    # a gold seal and gold borders
    out += sphere(art, 64, 54, 12, GOLD_M, hl=.5, dots=1, edge=.3)
    out.append(path(poly_d(r1(star_pts(64, 54, 7, 3.2, 4, -90))), '#c87a06', .85))
    for y in (100, 106):
        out.append(path(poly_d(r1([(32, y), (96, y), (96, y + 2), (32, y + 2)])), '#ffd23a', .85))
    out.append(coat(art, env, '#ff8a8a', poly=True, hl=.38, edge=.3))
    return out


# ---------------------------------------------------------------- 🎀 ribbon

def bow(art, cx, cy, s, m, tails=True):
    out = []
    if tails:
        for sgn in (-1, 1):
            t = [(cx + sgn * 4 * s, cy + 4 * s), (cx + sgn * 14 * s, cy + 30 * s), (cx + sgn * 30 * s, cy + 52 * s),
                 (cx + sgn * 20 * s, cy + 52 * s), (cx + sgn * 16 * s, cy + 46 * s), (cx + sgn * 10 * s, cy + 52 * s),
                 (cx + sgn * 2 * s, cy + 30 * s), (cx - sgn * 4 * s, cy + 6 * s)]
            out.append(path(sd(t, .6), art.lin([(0, m['light']), (1, m['deep'])], 0, 0, 1, 1)))
    for sgn in (-1, 1):
        loop = [(cx, cy), (cx + sgn * 14 * s, cy - 20 * s), (cx + sgn * 34 * s, cy - 26 * s), (cx + sgn * 44 * s, cy - 12 * s),
                (cx + sgn * 40 * s, cy + 8 * s), (cx + sgn * 24 * s, cy + 14 * s), (cx + sgn * 8 * s, cy + 6 * s)]
        out += solid(art, loop, m, lc=(.4, .3), r=.85, hl=.42, edge=.3)
        hole = [(cx + sgn * 12 * s, cy - 4 * s), (cx + sgn * 26 * s, cy - 14 * s), (cx + sgn * 36 * s, cy - 10 * s),
                (cx + sgn * 30 * s, cy + 2 * s)]
        out.append(path(sd(hole), art.lin([(0, m['deep']), (1, m['shade'])], 0, 0, 0, 1)))
    knot = [(cx - 9 * s, cy - 8 * s), (cx + 9 * s, cy - 8 * s), (cx + 10 * s, cy + 8 * s), (cx - 10 * s, cy + 8 * s)]
    out += solid(art, knot, m, lc=(.4, .3), r=.85, hl=.45, edge=.3, k=.6)
    return out


def ribbon(art):
    pink = dict(hi='#ffe0ec', light='#ff9ac0', base='#ff5a94', shade='#e0306e', deep='#9a1044', bounce='#e8407a')
    return [shadow(art, 64, 118, 40, 4, .2)] + bow(art, 64, 52, 1.25, pink)


# ---------------------------------------------------------------- 🎗️ reminder ribbon

def reminder_ribbon(art):
    m = dict(hi='#fff8c0', light='#ffe66a', base='#ffc81e', shade='#e8a00c', deep='#9a6004', bounce='#f0b02a')
    out = [shadow(art, 64, 122, 34, 4, .2)]
    # the awareness ribbon: one band crossing itself under a big open loop, the two tails cut in a V
    path_ = smooth_pts([(30, 122), (48, 98), (64, 76), (84, 50), (90, 26), (78, 8), (64, 5), (50, 8), (38, 26), (44, 50),
                        (64, 76), (80, 98), (98, 122)], 4, closed=False)
    fill = art.lin([(0, m['light']), (.5, m['base']), (1, m['shade'])], 20, 0, 108, 0, user=True)
    n = len(path_)

    out.append(path(poly_d(r1(strip_pts(path_, 18))), m['deep'], .5))
    out.append(path(poly_d(r1(strip_pts(path_, 15.6))), fill))
    out += line(art, path_[n // 2 + 2:n - 4], 3, m['hi'], .55)
    out += line(art, path_[6:n // 2 - 4], 3, m['hi'], .5)
    # the crossing: the second passage lies on top, with a soft shadow on the band beneath
    sub = path_[int(n * .64):int(n * .92)]
    out.append(path(poly_d(r1(strip_pts(sub[4:-4], 21))), '#6a4002', .25))
    out.append(path(poly_d(r1(strip_pts(sub[4:-4], 18))), m['deep'], .5))
    out.append(path(poly_d(r1(strip_pts(sub, 15.6))), fill))
    out += line(art, sub[3:-3], 3, m['hi'], .55)
    return out


# ---------------------------------------------------------------- 🎟️ admission tickets / 🎫 ticket

def ticket_shape(x, y, w, h, stub, notch=7):
    """A ticket with semicircle notches at the stub line, as anchors."""
    pts = [(x, y), (x + stub - notch, y)]
    pts += [polar(x + stub, y, notch, a) for a in range(180, -1, -30)]
    pts += [(x + stub + notch, y), (x + w, y), (x + w, y + h), (x + stub + notch, y + h)]
    pts += [polar(x + stub, y + h, notch, a) for a in range(0, -181, -30)]
    pts += [(x + stub - notch, y + h), (x, y + h)]
    return pts


def _ticket(art, x, y, w, h, stub, m, angle, c):
    pts = rot_pts(ticket_shape(x, y, w, h, stub), angle, c)
    out = [path(poly_d(r1([(px + 1.5, py + 3) for px, py in pts])), '#3a1a0a', .25),
           path(poly_d(r1(pts)), art.lin([(0, m['light']), (.6, m['base']), (1, m['shade'])], 0, 0, 1, 1))]
    perf = [rot_pts([(x + stub, y + 11 + k * 6.5)], angle, c)[0] for k in range(int((h - 20) / 6.5) + 1)]
    for px, py in perf:
        out.append(circle(px, py, 2.1, m['deep'], .9))
    inner = rot_pts([(x + stub + 8, y + 6), (x + w - 6, y + 6), (x + w - 6, y + h - 6), (x + stub + 8, y + h - 6)], angle, c)
    out.append(path(poly_d(r1(inner)), m['hi'], .35))
    star = rot_pts(star_pts(x + stub + (w - stub) / 2, y + h / 2, h * .26, h * .11), angle, c)
    out.append(path(poly_d(r1(star)), m['deep'], .7))
    sl = rot_pts([(x + 4, y + h * .3), (x + stub - 7, y + h * .3), (x + stub - 7, y + h * .3 + 3), (x + 4, y + h * .3 + 3)],
                 angle, c)
    out.append(path(poly_d(r1(sl)), m['deep'], .5))
    out.append(coat(art, pts, '#ffffff', poly=True, hl=.3, edge=.2))
    return out


def admission_tickets(art):
    out = []
    out += _ticket(art, 10, 30, 100, 44, 26, ramp('#3aa8f0'), -18, (64, 52))
    out += _ticket(art, 18, 56, 100, 44, 26, ramp('#ff8a2a'), 6, (64, 78))
    return out


def ticket(art):
    return _ticket(art, 8, 38, 112, 52, 30, ramp('#e8303a'), -12, (64, 64))


DRAW = {
    '1f383': jack_o_lantern,
    '1f384': christmas_tree,
    '1f386': fireworks,
    '1f387': sparkler,
    '1f9e8': firecracker,
    '2728': sparkles,
    '1f388': balloon,
    '1f389': party_popper,
    '1f38a': confetti_ball,
    '1f38b': tanabata,
    '1f38d': pine_decoration,
    '1f38e': japanese_dolls,
    '1f38f': carp_streamer,
    '1f390': wind_chime,
    '1f391': moon_viewing,
    '1f9e7': red_envelope,
    '1f380': ribbon,
    '1f397': reminder_ribbon,
    '1f39f': admission_tickets,
    '1f3ab': ticket,
}
