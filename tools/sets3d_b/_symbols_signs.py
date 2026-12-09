"""SavEmojis Color 3D — symbols: transport signs (blue keys with white pictograms, as real airport and station
signs) and warnings (the yellow warning plates, the red no-entry disc, the prohibition signs: a white plate with the
pictogram printed in dark and the red ring and bar raised on it, the yellow radiation and biohazard keys)."""

import math

from sets3d_b._symbols_base import *  # noqa: F401,F403

BLUE = PAL['blue']
PRINT = '#2266c8'          # details printed on the white pictograms of the blue keys

# ---------------------------------------------------------------- pictograms (one path each, any position/scale)


def X(cx, cy, k):
    return lambda x, y: (cx + x * k, cy + y * k)


def man_d(cx, cy, k):
    P = X(cx, cy, k)
    d = dot_d(P(0, -34), 9.5 * k)
    d += rrect_d(*P(-13, -22), 26 * k, 31 * k, 8 * k)
    d += capsule_d(P(-17, -16), P(-18.5, 6), 4.2 * k) + capsule_d(P(17, -16), P(18.5, 6), 4.2 * k)
    d += capsule_d(P(-6.5, 2), P(-6.5, 37), 5.6 * k) + capsule_d(P(6.5, 2), P(6.5, 37), 5.6 * k)
    return d


def woman_d(cx, cy, k):
    P = X(cx, cy, k)
    d = dot_d(P(0, -34), 9.5 * k)
    d += rpoly_d([P(-10, -23), P(10, -23), P(21, 16), P(-21, 16)], 7 * k)
    d += capsule_d(P(-14, -17), P(-20, 3), 4.2 * k) + capsule_d(P(14, -17), P(20, 3), 4.2 * k)
    d += capsule_d(P(-6.5, 12), P(-6.5, 37), 4.6 * k) + capsule_d(P(6.5, 12), P(6.5, 37), 4.6 * k)
    return d


def walker_d(cx, cy, k, t=8):
    """A person walking to the right."""
    P = X(cx, cy, k)
    d = dot_d(P(5, -31), 8.5 * k)
    d += capsule_d(P(2, -18), P(0, 2), 6.8 * k)
    leg = lambda *pts: ''.join(capsule_d(P(*a), P(*b), t / 2 * k) for a, b in zip(pts, pts[1:]))  # noqa: E731
    d += leg((0, 2), (8, 15), (9, 31)) + leg((0, 2), (-7, 15), (-15, 27))
    d += leg((2, -15), (10, -5), (16, -2)) + leg((1, -15), (-7, -6), (-10, 3))
    return d


def faucet_d(cx, cy, k):
    P = X(cx, cy, k)
    d = rrect_d(*P(-32, -30), 46 * k, 14 * k, 7 * k) + rrect_d(*P(0, -30), 14 * k, 30 * k, 7 * k)
    d += rrect_d(*P(-21, -40), 12 * k, 12 * k, 3 * k) + rrect_d(*P(-29, -46), 28 * k, 8 * k, 4 * k)
    return d


def drop_d(cx, cy, s):
    """A water drop of height ~2.2 s, its round end at (cx, cy)."""
    return (f'M{f(cx)} {f(cy - 2 * s)}C{f(cx + s * .4)} {f(cy - 1.3 * s)} {f(cx + s)} {f(cy - .6 * s)} {f(cx + s)} {f(cy)}'
            f'A{f(s)} {f(s)} 0 0 1 {f(cx - s)} {f(cy)}C{f(cx - s)} {f(cy - .6 * s)} {f(cx - s * .4)} {f(cy - 1.3 * s)} '
            f'{f(cx)} {f(cy - 2 * s)}Z')


def glass_d(cx, cy, k):
    P = X(cx, cy, k)
    return rpoly_d([P(-16, -14), P(16, -14), P(12, 15), P(-12, 15)], 4 * k)


def suitcase_d(cx, cy, w, h, straps=True):
    """A suitcase: handle on top, the case, its two straps cut out (holes)."""
    d = strokes_d([('L', cx - w * .17, cy - h / 2 + 2, cx - w * .17, cy - h / 2 - 9, cx + w * .17, cy - h / 2 - 9,
                    cx + w * .17, cy - h / 2 + 2)], 6.5)
    d += rrect_d(cx - w / 2, cy - h / 2, w, h, 8)
    if straps:
        for sx in (-1, 1):
            d += rrect_hole_d(cx + sx * w * .29 - 2.5, cy - h / 2 + 6, 5, h - 12, 2.5)
    return d


def bicycle_d():
    d = ring_d((40, 76), 14, 3.6) + ring_d((88, 76), 14, 3.6)
    d += strokes_d([('L', 40, 76, 55, 53, 81, 53, 88, 76), ('L', 55, 53, 65, 76, 40, 76), ('L', 65, 76, 81, 53),
                    ('L', 50, 45, 61, 45), ('L', 52, 46, 55, 53), ('L', 81, 53, 77, 42, 86, 40)], 5.4)
    return d


def phone_d(cx=64, cy=62, w=40, h=70):
    return (rrect_d(cx - w / 2, cy - h / 2, w, h, 9) + rrect_hole_d(cx - w / 2 + 5, cy - h / 2 + 9, w - 10, h - 22, 3)
            + hole_d((cx, cy + h / 2 - 6.5), 3))


# ---------------------------------------------------------------- transport signs (blue keys)

def atm(art):
    """🏧: 'ATM' over a bank card going into the slot."""
    d = text_d('ATM', 64, 36, 30, 8, 80)
    card = rrect_d(30, 60, 68, 42, 7) + rrect_hole_d(30, 68, 68, 8, 0) + rrect_hole_d(38, 84, 14, 10, 2.5)
    out = on_button(art, BLUE, d + card)
    return out


def litter(art):
    """🚮: the 'tidy man' dropping litter in a bin."""
    P = X(64, 62, 1.05)
    d = dot_d(P(-20, -30), 8.5 * 1.05)
    d += capsule_d(P(-22, -16), P(-22, 4), 6.8 * 1.05)
    seg = lambda *pts: ''.join(capsule_d(P(*a), P(*b), 4.2 * 1.05) for a, b in zip(pts, pts[1:]))  # noqa: E731
    d += seg((-22, 4), (-16, 18), (-16, 33)) + seg((-22, 4), (-29, 18), (-33, 32))
    d += seg((-20, -13), (-8, -9), (2, -15)) + seg((-24, -12), (-30, 0))
    d += rpoly_d([P(8, -2), P(36, -2), P(32, 33), P(12, 33)], 4)
    d += rrect_d(*P(5, -10), 34 * 1.05, 5.5 * 1.05, 2.75)
    d += rpoly_d([P(10, -28), P(18, -31), P(21, -23), P(13, -20)], 2)
    return on_button(art, BLUE, d)


def potable(art):
    """🚰: a tap, a drop falling from it, a glass under it."""
    d = faucet_d(66, 58, 1) + drop_d(73, 75, 4.5) + glass_d(64, 98, 1)
    return on_button(art, BLUE, d)


def wheelchair_d(cx=60, cy=60, k=1.0):
    P = X(cx, cy, k)
    seg = lambda w, *pts: ''.join(capsule_d(P(*a), P(*b), w / 2 * k) for a, b in zip(pts, pts[1:]))  # noqa: E731
    d = seg(11, (-10, -18), (-8, 6), (14, 6), (22, 28)) + seg(8, (-8, -8), (8, -8))
    d += band_d([P(x, y) for x, y in arc_pts(-8, 22, 22, -20, 250)], 4 * k)
    return d + dot_d(P(-11, -33), 8.5 * k)


def wheelchair(art):
    return on_button(art, BLUE, wheelchair_d(62, 60, 1.08))


def mens(art):
    return on_button(art, BLUE, man_d(64, 60, 1.25))


def womens(art):
    return on_button(art, BLUE, woman_d(64, 60, 1.25))


def restroom(art):
    d = man_d(37, 62, .95) + woman_d(91, 62, .95) + rrect_d(61.5, 22, 5, 80, 2.5)
    return on_button(art, BLUE, d)


def baby(art):
    """🚼: a baby's face with a curl, ears, a dummy in the mouth."""
    d = dot_d((64, 66), 30) + dot_d((36, 64), 7) + dot_d((92, 64), 7) + band_d(arc_pts(66, 30, 6, 90, 400, 20), 2.6)
    out = on_button(art, BLUE, d)
    out += [ellipse(53, 61, 3.6, 4.6, PRINT), ellipse(75, 61, 3.6, 4.6, PRINT),
            ellipse(47, 74, 5.5, 3.2, '#ff8fa6', .55), ellipse(81, 74, 5.5, 3.2, '#ff8fa6', .55),
            path(ring_d((64, 80), 6.5, 2.4), PRINT), circle(64, 80, 3, '#ff8fa6')]
    return out


def wc(art):
    return on_button(art, BLUE, text_d('WC', 64, 62, 48, 10, 84))


def passport(art):
    """🛂: a passport, the globe on its cover."""
    out = on_button(art, BLUE, rrect_d(38, 22, 52, 78, 8))
    g = ring_d((64, 52), 14, 1.6) + strokes_d([('L', 64, 38, 64, 66), ('L', 50, 52, 78, 52)], 3)
    g += band_d([(57, 39), (54, 52), (57, 65)], 1.4)
    g += band_d([(71, 39), (74, 52), (71, 65)], 1.4)
    g += capsule_d((50, 82), (78, 82), 3)
    return out + [path(g, PRINT)]


def customs(art):
    """🛃: a suitcase under the magnifying glass of the customs officer."""
    d = suitcase_d(50, 78, 56, 36)
    d += ring_d((86, 42), 15, 5) + capsule_d((97, 53), (107, 64), 5.5)
    out = on_button(art, BLUE, d)
    out += [circle(86, 42, 12.5, art.lin([(0, '#bfe0ff', .55), (1, '#7fb8f5', .3)])),
            ellipse(81, 37, 5, 3, WHITE, .7, -35)]
    return out


def baggage_claim(art):
    """🛄: a suitcase coming along the belt of the baggage carousel."""
    d = suitcase_d(60, 58, 52, 40) + rrect_d(18, 88, 92, 14, 7)
    for x in (32, 50, 68, 86):
        d += hole_d((x, 95), 3)
    return on_button(art, BLUE, d)


def left_luggage(art):
    """🛅: a suitcase locked away: a padlock on it."""
    d = suitcase_d(52, 64, 58, 44)
    out = on_button(art, BLUE, d)
    out += [rect(72, 72, 34, 34, 9, BLUE['base'])]
    lock = band_d(arc_pts(89, 80, 8.5, 180, 360), 2.8) + capsule_d((80.5, 80), (80.5, 86), 2.8)
    lock += capsule_d((97.5, 80), (97.5, 86), 2.8) + rrect_d(76, 84, 26, 21, 5)
    lock += hole_d((89, 92.5), 3) + rrect_hole_d(87.6, 93, 2.8, 7, 1.4)
    return out + emboss(art, lock, BLUE, dx=1.5, dy=3)


# ---------------------------------------------------------------- warnings

YELLOW = PAL['yellow']


def warning(art):
    """⚠️: the yellow warning triangle, a black exclamation mark printed on it."""
    pts = [(64, 8), (122, 110), (6, 110)]
    out = plate(art, YELLOW, rpoly_d(pts, 16), rpoly_pts(pts, 16), dots=0)
    bang = rpoly_d([(56, 42), (72, 42), (68, 80), (60, 80)], 6) + dot_d((64, 94), 7.5)
    return out + emboss(art, bang, YELLOW, color=DARK, dx=1.2, dy=2.5, op=.3)


def children(art):
    """🚸: the yellow school-crossing sign: two children walking, the elder holding the younger's hand."""
    pts = [(64, 4), (124, 62), (64, 120), (4, 62)]
    out = plate(art, YELLOW, rpoly_d(pts, 16), rpoly_pts(pts, 16), dots=0)
    d = walker_d(52, 60, 1.0) + walker_d(78, 72, .72) + capsule_d((62, 57), (70, 62), 3)
    return out + emboss(art, d, YELLOW, color=DARK, dx=1.2, dy=2.5, op=.3)


def no_entry(art):
    """⛔: the red no-entry disc, its white bar."""
    out = disc_button(art, 'red')
    return out + emboss(art, rrect_d(24, 51, 80, 20, 10), 'red')


RING_M = PAL['red']


def ring_bar(art, depth=4):
    d = ring_d((64, 61), 44, 7.5) + capsule_d(polar(64, 61, 44, 225), polar(64, 61, 44, 45), 7.5)
    pd = ring_d((63.4, 60.4), 44, 3) + capsule_d(polar(64, 61, 40, 225), polar(64, 61, 40, 45), 3)
    return solid(art, d, RING_M, depth, pd, sheen=.3)


def prohibited(art):
    """🚫: the red ring and bar alone, as a free-standing sign."""
    return ring_bar(art, 6)


def no_sign(draw_d, extra=None):
    """A prohibition sign: a white round plate with its thickness, the pictogram printed on it in dark, the red ring
    and bar raised on top."""
    def draw(art):
        out = disc_button(art, 'white', hl=.35, dots=0)
        out.insert(2, circle(64, 61, 56, art.rad([(0, '#ffffff', 0), (.75, '#ffffff', 0), (.94, '#9aa4ba', .28),
                                                  (1, '#7f8aa2', .45)], .42, .38, .62)))
        out += emboss(art, draw_d(), 'white', color=DARK, dx=1, dy=2, op=.25)
        if extra:
            out += extra(art)
        return out + ring_bar(art)
    return draw


def cigarette(art):
    return [rect(26, 61, 54, 14, 3, art.lin([(0, '#3e4456'), (1, '#262a36')])),
            rect(80, 61, 18, 14, 3, art.lin([(0, '#f7a24a'), (1, '#d9781e')]))]


def no_smoking_d():
    return strokes_d([('C', 40, 54, 32, 46, 48, 40, 40, 30), ('C', 56, 54, 48, 46, 64, 40, 56, 30)], 4.6)


def no_litter_d():
    P = X(63, 60, .7)
    d = dot_d(P(-20, -30), 8.5 * .7) + capsule_d(P(-22, -16), P(-22, 4), 6.8 * .7)
    seg = lambda *pts: ''.join(capsule_d(P(*a), P(*b), 4.2 * .7) for a, b in zip(pts, pts[1:]))  # noqa: E731
    d += seg((-22, 4), (-16, 18), (-16, 33)) + seg((-22, 4), (-29, 18), (-33, 32))
    d += seg((-20, -13), (-8, -9), (4, -14)) + seg((-24, -12), (-30, 0))
    d += rpoly_d([P(10, 2), P(38, 2), P(34, 34), P(14, 34)], 3) + rpoly_d([P(8, -22), P(16, -25), P(19, -17), P(11, -14)], 2)
    return d


def no_water_d():
    return faucet_d(70, 60, .64) + drop_d(74.5, 69, 3) + glass_d(64, 86, .64)


def no_phone_d():
    return phone_d(64, 61, 34, 62)


def under18_d():
    return text_d('18', 64, 61, 44, 10)


def radioactive(art):
    """☢️: the black trefoil on a yellow key."""
    d = ''
    for a in (90, 210, 330):
        p0, p1 = polar(64, 62, 14, a - 30), polar(64, 62, 42, a - 30)
        q0, q1 = polar(64, 62, 14, a + 30), polar(64, 62, 42, a + 30)
        d += f'M{pt(p0)}L{pt(p1)}A42 42 0 0 1 {pt(q1)}L{pt(q0)}A14 14 0 0 0 {pt(p0)}Z'
    d += dot_d((64, 62), 9)
    return button(art, YELLOW) + emboss(art, d, YELLOW, color=DARK, dx=1.5, dy=3, op=.3)


def lobe_pts(c1, r1, c2, r2, n=28):
    """Circle 1 minus circle 2 (circle 2 crossing it on its far side) as a sampled outline."""
    dx, dy = c2[0] - c1[0], c2[1] - c1[1]
    dd = math.hypot(dx, dy)
    ux, uy = dx / dd, dy / dd
    a = (r1 * r1 - r2 * r2 + dd * dd) / (2 * dd)
    h = math.sqrt(max(0, r1 * r1 - a * a))
    base = math.degrees(math.atan2(uy, ux))
    t1 = math.degrees(math.atan2(h, a))                        # half-angle of the crossing points seen from c1
    t2 = math.degrees(math.atan2(h, a - dd))                   # the same seen from c2
    out = [polar(*c1, r1, base + t1 + (360 - 2 * t1) * i / n) for i in range(n + 1)]
    out += [polar(*c2, r2, base - t2 + (2 * t2 - 360) * i / n + 360) for i in range(n + 1)][::-1][::-1]
    return out


def biohazard(art):
    """☣️: the biohazard symbol (three interlocking crescents, a ring round the middle, the small gaps) in black on
    a yellow key."""
    cx, cy = 64, 63
    d = ''
    for a in (-90, 30, 150):
        d += poly_cw(lobe_pts(polar(cx, cy, 19, a), 22, polar(cx, cy, 27, a), 15))
    d += ring_d((cx, cy), 16, 3.6)
    out = button(art, YELLOW) + emboss(art, d, YELLOW, color=DARK, dx=1.5, dy=3, op=.3)
    cut = mix(YELLOW['base'], YELLOW['light'], .15)
    out.append(circle(cx, cy, 6, cut))
    for a in (90, 210, 330):
        out.append(path(capsule_d(polar(cx, cy, 8, a), polar(cx, cy, 21, a), 1.7), cut))
    return out


DRAW = {
    '1f3e7': atm,
    '1f6ae': litter,
    '1f6b0': potable,
    '267f': wheelchair,
    '1f6b9': mens,
    '1f6ba': womens,
    '1f6bb': restroom,
    '1f6bc': baby,
    '1f6be': wc,
    '1f6c2': passport,
    '1f6c3': customs,
    '1f6c4': baggage_claim,
    '1f6c5': left_luggage,
    '26a0': warning,
    '1f6b8': children,
    '26d4': no_entry,
    '1f6ab': prohibited,
    '1f6b3': no_sign(bicycle_d),
    '1f6ad': no_sign(no_smoking_d, cigarette),
    '1f6af': no_sign(no_litter_d),
    '1f6b1': no_sign(no_water_d),
    '1f6b7': no_sign(lambda: walker_d(62, 62, 1.12)),
    '1f4f5': no_sign(no_phone_d),
    '1f51e': no_sign(under18_d),
    '2622': radioactive,
    '2623': biohazard,
}
