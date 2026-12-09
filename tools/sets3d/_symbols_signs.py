"""SavEmojis Color 3D — symbols: transport signs (blue keys with white pictograms, as real airport and station
signs) and warnings (the yellow warning plates, the red no-entry disc, the prohibition signs: a white plate with the
pictogram printed in dark and the red ring and bar raised on it, the yellow radiation and biohazard keys)."""

import math

from sets3d._symbols_base import *  # noqa: F401,F403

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


def faucet_d(cx, cy, k, flip=False):
    """A tap, its spout down on the right (flip: on the left)."""
    def box(x, y, w, h, r):
        return rrect_d(cx + (-(x + w) if flip else x) * k, cy + y * k, w * k, h * k, r * k)
    return box(-32, -30, 46, 14, 7) + box(0, -30, 14, 30, 7) + box(-21, -40, 12, 12, 3) + box(-29, -46, 28, 8, 4)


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
    """🏧: 'ATM' over a bank card, the two centred on the key with an even margin."""
    d = text_d('ATM', 64, 35, 28, pen(28), 80)
    card = rrect_d(33, 58, 62, 38, 6.5) + rrect_hole_d(33, 65.5, 62, 7.5, 0) + rrect_hole_d(40, 80, 13, 9, 2.5)
    return on_button(art, BLUE, d + card, fit=(82, 78))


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
    # the curl: an open lock lying on the top of the head, rising from it and rolling over to the left
    curl = [(62 + (7.5 - 4.2 * u) * math.cos(math.radians(a)), 31 + (7.5 - 4.2 * u) * math.sin(math.radians(a)))
            for u, a in ((i / 16, 100 - 290 * i / 16) for i in range(17))]
    d = dot_d((64, 66), 30) + dot_d((36, 64), 7) + dot_d((92, 64), 7) + band_d(curl, 2.8)

    def face(art):
        return [ellipse(53, 61, 3.8, 4.8, PRINT), ellipse(75, 61, 3.8, 4.8, PRINT),
                ellipse(47, 74, 5.5, 3.2, '#ff8fa6', .55), ellipse(81, 74, 5.5, 3.2, '#ff8fa6', .55),
                path(ring_d((64, 80), 6.5, 2.4), PRINT), circle(64, 80, 3, '#ff8fa6')]
    return on_button(art, BLUE, d, overlay=face)


def wc(art):
    return on_button(art, BLUE, text_d('WC', 64, 62, 48, pen(48, .16), 84))


def passport(art):
    """🛂: a passport, the globe on its cover."""
    def cover(art):
        g = ring_d((64, 52), 14, 1.8) + strokes_d([('L', 64, 38, 64, 66), ('L', 50, 52, 78, 52)], 3.2)
        g += band_d([(57, 39), (54, 52), (57, 65)], 1.5) + band_d([(71, 39), (74, 52), (71, 65)], 1.5)
        g += capsule_d((50, 82), (78, 82), 3.2)
        return [path(g, PRINT)]
    return on_button(art, BLUE, rrect_d(38, 22, 52, 78, 8), overlay=cover)


def customs(art):
    """🛃: a suitcase under the magnifying glass of the customs officer."""
    d = suitcase_d(50, 78, 56, 36)
    d += ring_d((86, 42), 15, 5) + capsule_d((97, 53), (107, 64), 5.5)

    def lens(art):
        return [circle(86, 42, 12.5, art.lin([(0, '#bfe0ff', .55), (1, '#7fb8f5', .3)])),
                ellipse(81, 37, 5, 3, WHITE, .7, -35)]
    return on_button(art, BLUE, d, overlay=lens)


def baggage_claim(art):
    """🛄: a suitcase coming along the belt of the baggage carousel."""
    d = suitcase_d(60, 58, 52, 40) + rrect_d(18, 88, 92, 14, 7)
    for x in (32, 50, 68, 86):
        d += hole_d((x, 95), 3)
    return on_button(art, BLUE, d)


def left_luggage(art):
    """🛅: a suitcase locked away: a padlock on it, standing clear of the case."""
    d = suitcase_d(50, 64, 58, 44)
    lock = band_d(arc_pts(89, 80, 8.5, 180, 360), 2.8) + capsule_d((80.5, 80), (80.5, 86), 2.8)
    lock += capsule_d((97.5, 80), (97.5, 86), 2.8) + rrect_d(76, 84, 26, 21, 5)
    lock += hole_d((89, 92.5), 3) + rrect_hole_d(87.6, 93, 2.8, 7, 1.4)

    def padlock(art):
        return [path(rrect_d(71, 70, 36, 39, 9), BLUE['base'])] + emboss(art, lock, BLUE, dx=1.5, dy=3)
    return on_button(art, BLUE, d + rrect_d(76, 71, 26, 34, 5), overlay=padlock)


# ---------------------------------------------------------------- warnings

YELLOW = PAL['yellow']


def warning(art):
    """⚠️: the yellow warning triangle, a big black exclamation mark printed on it."""
    pts = [(64, 6), (123, 111), (5, 111)]
    out = plate(art, YELLOW, rpoly_d(pts, 15), rpoly_pts(pts, 15), dots=0)
    bang = rpoly_d([(53, 37), (75, 37), (70, 79), (58, 79)], 8) + dot_d((64, 95), 9.5)
    return out + emboss(art, bang, YELLOW, color=DARK, dx=1.4, dy=2.8, op=.3)


def children(art):
    """🚸: the yellow school-crossing sign: two children walking, the elder holding the younger's hand."""
    pts = [(64, 3), (125, 62), (64, 121), (3, 62)]
    out = plate(art, YELLOW, rpoly_d(pts, 15), rpoly_pts(pts, 15), dots=0)
    d = walker_d(52, 60, 1.0) + walker_d(78, 72, .72) + capsule_d((62, 57), (70, 62), 3)
    return out + fitted(emboss(art, d, YELLOW, color=DARK, dx=1.2, dy=2.5, op=.3), d, 70, 72, 64, 63)


def no_entry(art):
    """⛔: the red no-entry disc, its broad white bar."""
    return disc_button(art, 'red') + emboss(art, rrect_d(18, 48, 92, 26, 13), 'red')


RING_M = PAL['red']


def ring_bar(art, depth=4, ring=7.5, bar=7.5, r=44):
    d = ring_d((64, 61), r, ring) + capsule_d(polar(64, 61, r, 225), polar(64, 61, r, 45), bar)
    pd = lambda k: ring_d((64, 61), r, ring * k) + capsule_d(polar(64, 61, r - 2, 225), polar(64, 61, r - 2, 45), bar * k)  # noqa
    return solid(art, d, RING_M, depth, pd, sheen=.3)


def prohibited(art):
    """🚫: the red ring and bar alone, as a free-standing sign."""
    return solid_fit(ring_bar(art, 6, 9, 9, 46), ring_d((64, 61), 46, 9), 6)


def no_sign(draw_d, extra=None, box=64):
    """A prohibition sign as real ones are: a white round plate with its thickness, the pictogram printed big on it
    in dark, the red ring and a slimmer bar raised on top."""
    def draw(art):
        out = disc_button(art, 'white', hl=.35, dots=0)
        out.insert(2, circle(64, 61, 56, art.rad([(0, '#ffffff', 0), (.75, '#ffffff', 0), (.94, '#9aa4ba', .28),
                                                  (1, '#7f8aa2', .45)], .42, .38, .62)))
        d = draw_d()
        parts = emboss(art, d, 'white', color=DARK, dx=1, dy=2, op=.25)
        if extra:
            parts += extra(art)
        out += fitted(parts, d, box, box, 64, 61, 1.8)
        return out + ring_bar(art, 4, 6.5, 4.6, 47.5)
    return draw


def filter_tip(art):
    return [rect(80, 61, 18, 14, 3, art.lin([(0, '#f7a24a'), (1, '#d9781e')]))]


def no_smoking_d():
    """A short cigarette, two big wisps of smoke rising from its lit end."""
    smoke = strokes_d([('C', 34, 54, 24, 45, 42, 37, 31, 24), ('C', 47, 54, 37, 45, 55, 37, 44, 24)], 5.6)
    return smoke + rrect_d(28, 61, 54, 14, 3) + rrect_d(80, 61, 18, 14, 3)


def no_litter_d():
    """A person dropping a scrap of paper into a bin: the person on the right, so the bar of the sign (top left to
    bottom right) crosses only the legs and the head stays clear; the bin and the scrap on the left."""
    P = lambda x, y: (64 - x, 62 + y)  # noqa: E731
    d = dot_d(P(-14, -31), 8.5) + capsule_d(P(-16, -17), P(-16, 3), 6.8)
    seg = lambda *pts: ''.join(capsule_d(P(*a), P(*b), 4.4) for a, b in zip(pts, pts[1:]))  # noqa: E731
    d += seg((-16, 3), (-10, 17), (-10, 32)) + seg((-16, 3), (-23, 17), (-27, 31))
    d += seg((-14, -14), (-2, -10), (8, -16)) + seg((-18, -13), (-24, -1))
    d += rpoly_d([P(16, 0), P(40, 0), P(37, 32), P(19, 32)], 3) + rrect_d(*P(43, -7), 30, 5, 2.5)
    d += rpoly_d([P(12, -26), P(20, -29), P(23, -21), P(15, -18)], 2)
    return d


def no_water_d():
    """A tap with a drop falling into a glass, the spout turned to the left so the bar crosses the tap's body and
    leaves the drop and the glass clear."""
    return faucet_d(58, 52, 1, flip=True) + drop_d(51, 72, 5.5) + glass_d(62, 94, 1)


def no_phone_d():
    return phone_d(64, 61, 34, 62)


def under18_d():
    return text_d('18', 64, 61, 44, pen(44, .16))


def radioactive(art):
    """☢️: the black trefoil on a yellow key, filling it."""
    d, r0, r1 = '', 12, 45
    for a in (90, 210, 330):
        p0, p1 = polar(64, 62, r0, a - 30), polar(64, 62, r1, a - 30)
        q0, q1 = polar(64, 62, r0, a + 30), polar(64, 62, r1, a + 30)
        d += f'M{pt(p0)}L{pt(p1)}A{r1} {r1} 0 0 1 {pt(q1)}L{pt(q0)}A{r0} {r0} 0 0 0 {pt(p0)}Z'
    d += dot_d((64, 62), 7.8)
    return dot_clear(button(art, YELLOW), d) + emboss(art, d, YELLOW, color=DARK, dx=1.5, dy=3, op=.3)


def biohazard_d(cx=64, cy=63, k=1.0):
    """The biohazard symbol as one outline with real holes, built as the standard drawing (unit u = k): three
    circles of radius 15u at 11u from the centre (the crescents) minus three inner circles of radius 10.5u at 15u,
    a small hole of 3u in the middle, thin gaps from it to each inner circle and a notch opening each crescent's
    tip; and the RING (radius 11.75u, 3.5u thick) seen inside the three inner circles, a thin gap all round it."""
    import numpy as np
    dirs = [math.radians(a) for a in (-90, 30, 150)]

    def sdf(Xa, Ya):
        Xr, Yr = (Xa - cx) / k, (Ya - cy) / k
        dist = np.hypot(Xr, Yr)
        out = np.full(Xr.shape, 1e9)
        for a in dirs:
            out = np.minimum(out, np.hypot(Xr - 11 * math.cos(a), Yr - 11 * math.sin(a)) - 15)
        inner = []
        for a in dirs:
            ci = np.hypot(Xr - 15 * math.cos(a), Yr - 15 * math.sin(a))
            inner.append(ci)
            out = np.maximum(out, -(ci - 10.5))
        out = np.maximum(out, -(dist - 3))
        for a in dirs:
            ux, uy = math.cos(a), math.sin(a)
            along, across = Xr * ux + Yr * uy, np.abs(-Xr * uy + Yr * ux)
            gap = np.maximum(np.maximum(across - .6, 1.5 - along), along - 6.5)      # centre gaps, 1.2u wide
            out = np.maximum(out, -gap)
            notch = np.maximum(np.maximum(across - 2, 23 - along), along - 28)       # the opening at the tip
            out = np.maximum(out, -notch)
        ring = np.abs(dist - 11.75) - 1.75
        inside_hole = np.minimum.reduce([ci - 9.2 for ci in inner])                  # 1.3u gap to the hole's edge
        out = np.minimum(out, np.maximum(ring, inside_hole))
        return out * k
    return trace_d(sdf, cx - 27 * k, cy - 28 * k, cx + 27 * k, cy + 24 * k, .3, .15)


def biohazard(art):
    """☣️: the biohazard symbol in black on a yellow key, its holes real."""
    d = biohazard_d(64, 64.5, 1.72)        # 26u up, 20.5u down: centred on the key with an even margin
    return dot_clear(button(art, YELLOW), d, evenodd=True) + emboss(art, d, YELLOW, color=DARK, dx=1.5, dy=3, op=.3,
                                                                    evenodd=True)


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
    '1f6ad': no_sign(no_smoking_d, filter_tip),
    '1f6af': no_sign(no_litter_d),
    '1f6b1': no_sign(no_water_d, box=68),
    '1f6b7': no_sign(lambda: walker_d(62, 62, 1.12)),
    '1f4f5': no_sign(no_phone_d),
    '1f51e': no_sign(under18_d),
    '2622': radioactive,
    '2623': biohazard,
}
