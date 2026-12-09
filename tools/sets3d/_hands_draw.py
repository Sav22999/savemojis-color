"""SavEmojis Color 3D, version B — hands of the set `hands` drawn one by one (see hands.py): each function takes
(art, tone) and draws its emoji from its own meaning and pose, as ONE solid per hand (the rules of _hands_new.py)."""

import math

from kit3d_b import *  # noqa: F401,F403
from sets3d_b import _hands_new as HN


def thumbs_down(art, tone):
    """👎 the hand of 👍 turned upside down (the same right hand, not a mirror): the thumb points to the ground, the
    curled fingers on the left, the cuff on the right; light from the top left as everywhere."""
    return HN.thumbs_a2(art, skin_ramp(tone), down=True)


def at_viewer(art, tone):
    """🫵 the index finger pointing at the viewer: the arm comes in from the bottom right, the fist in the middle, the
    index comes towards us so we see it very short, ending in a big round tip at the top left with its nail; the
    thumb lies under it pointing left, the three other fingers are curled in rows on the right. One solid."""
    m = skin_ramp(tone)
    sh = HN.SHADOW if m is SKIN else deeper(m['deep'], .3)
    tip = [(44 + 21 * math.cos(math.radians(a)), 44 + 21 * math.sin(math.radians(a))) for a in (195, 225, 255, 285, 315, 345)]
    contour = tip + [(70, 40), (80, 37), (92, 38.5), (102, 45), (108.5, 56), (110, 68), (106, 80), (104, 94), (106, 110),
                     (108, 126), (78, 126), (72, 113), (63, 103), (52, 99.5), (40, 96), (30, 90), (25.5, 81.5), (29, 73.5),
                     (31, 66), (25, 57)]
    h = HN.Lean(art, contour, m, light=(.36, .3), r=.85)
    out = h.body(drop=(1.4, 1.8, .16))
    # the short index going back to the knuckles, its lower side in the shade
    out += h.groove([(62, 60), (72, 60), (82, 58)], 4.6, .45, color=sh, taper=(.3, .3))
    # the thumb under it, pointing left
    out += h.groove([(30, 73), (44, 76), (58, 78), (72, 80)], 4.6, .55, color=sh, taper=(.2, .4))
    out += h.light_(46, 86, 12, 3.6, 6, .4)
    out += h.nail(31, 80.5, 3.4, 2.6, 10, .85, .35)
    # the curled fingers on the right
    for y in (56, 68, 80):
        out += h.groove([(84, y - 1), (96, y), (108, y + 1.5)], 3.6, .6, color=sh, taper=(.4, .05))
    for x, y in ((98, 49), (101, 62), (100, 74)):
        out += h.light_(x, y, 6, 2.6, 8, .38)
    out += h.blob(86, 102, 12, 14, 0, sh, .14)
    out += h.glass(hl=0, dots=0, rim=.45, edge=.18)
    # the fingertip coming at us: a dome over the end of the index, a soft shade where it meets the hand
    cx, cy, r = 43, 45, 19.5
    out += h.blob(cx + 4, cy + 5, r + 4, r + 3, 0, sh, .45, .75)
    t = HN.Lean(art, ellipse_pts(cx, cy, r, r * .95, 16, -20), m, light=(.36, .3), r=.85)
    out += t.body()
    out += t.blob(cx + 7, cy + 8, r * .75, r * .6, -30, sh, .25)
    out += t.nail(cx - 4, cy - 8, 9, 6.8, -22, .95, .7)
    out += t.glass(hl=.3, dots=.8, rim=.5, edge=.18)
    from sets3d_b._hands3d import sleeve
    out += sleeve(art, 72, 112, 116, 128, tilt=2)
    return out


PHONE_M = ramp('#4c566c')


def selfie(art, tone):
    """🤳 a hand holding up a phone for a selfie, seen from the back of the phone (its cameras), the screen towards
    the person: the heel of the hand wraps the left edge, the four fingers lie across the back of the phone one under
    the other, their tips with the nails at the right edge; the thumb is hidden on the screen side."""
    m = skin_ramp(tone)
    sh = HN.SHADOW if m is SKIN else deeper(m['deep'], .3)
    out = [rect(38.5, 8.5, 56, 108, 12, '#1f2430', .35)]
    out.append(rect(36, 6, 56, 108, 12, art.ball(PHONE_M, .3, .2, .95)))
    out.append(rect(42, 12, 22, 31, 8, art.lin([(0, '#2c3240'), (1, '#1d212b')])))
    for y in (21, 34):
        out += [circle(53, y, 5.2, '#0f1218'), circle(53, y, 3, art.rad([(0, '#6d8fc0'), (.6, '#2f4a70'), (1, '#16202f')], .4, .35, .7)),
                circle(51.8, y - 1.2, 1, '#dce6f5', .9)]
    out += [circle(59.5, 27.5, 1.9, art.rad([(0, '#fff7d6'), (1, '#e6c66a')])),
            rect(39, 48, 2.6, 30, 1.3, WHITE, .2)]
    out += glass(art, [(36, 6), (92, 6), (92, 114), (36, 114)], lighter(PHONE_M['base'], .4), hl=.45, dots=0, rim=.5,
                 edge=.25, element=lambda f: rect(36, 6, 56, 108, 12, f))
    contour = [(24, 126), (18, 104), (21, 82), (29, 63), (40, 58.6), (62, 58.4), (80, 59), (88, 61.5), (91, 66),
               (88, 71), (81, 72.2), (89, 73.2), (93.5, 78), (90.5, 83), (83, 84), (89, 85), (92, 89.5), (88.5, 94.5),
               (81, 95.4), (85, 97), (86, 101), (82, 105), (64, 106.4), (50, 108.5), (47, 126)]
    h = HN.Lean(art, contour, m, light=(.4, .3), r=.85)
    out += h.body(drop=(1.4, 1.8, .2))
    for y0, x1 in ((72, 82), (83.6, 84), (95, 82)):
        out += h.groove([(42, y0 - 1), (60, y0), (x1, y0)], 3.4, .7, color=sh, taper=(.5, .05))
    for y, tip in ((65.5, 90), (78, 92.5), (89.5, 91), (100.5, 85)):
        out += h.light_(62, y - 2, 18, 2.4, 0, .4)
        out += h.groove([(tip - 20, y - 3.4), (tip - 19.4, y), (tip - 20, y + 3.4)], 2, .5, color=sh, taper=(.3, .3))
        out += h.nail(tip - 5.5, y - .4, 3.6, 3, 0, .9, .4)
    out += h.light_(28, 90, 4, 16, 8, .4)
    out += h.groove([(34, 112), (42, 116)], 3, .3, color=sh)
    out += h.glass(hl=.25, dots=.7, rim=.5, edge=.18)
    return [group(out, 'rotate(8 64 64)')]


def cuff(art, pts, color):
    """A light cuff for the two-hand drawings: the fabric's rounded gradient, a soft rim light, a fold crease."""
    c = ramp(color)
    d = smooth_d(pts, k=.8)
    return [path(d, art.ball(c, .3, .25, .95, rich=True)),
            path(d, art.rad([(0, WHITE, 0), (.82, WHITE, 0), (.96, WHITE, .35), (1, WHITE, .1)], .4, .4, .62))]


def handshake(art, t1, t2=None):
    """🤝 two right hands shaking, seen from the side: the left person's hand comes in from the left, the back of it
    in front with its four fingers curling down over the other hand; the right person's hand comes in from the right
    behind it, its fingertips peeking out under the first hand on the left and its thumb lying over the top of it.
    Two solids (one per hand, each in its own tone), a soft shade where they overlap."""
    t2 = t1 if t2 is None else t2
    ma, mb = skin_ramp(t1), skin_ramp(t2)
    sa = HN.SHADOW if ma is SKIN else deeper(ma['deep'], .3)
    sb = HN.SHADOW if mb is SKIN else deeper(mb['deep'], .3)
    out = [contact_shadow(art, 64, 112, 50, 3, .16)]
    # B: the right person's hand, behind
    cb = [(126, 44), (106, 44), (90, 49), (72, 57), (54, 64), (38, 70), (27, 77), (24.5, 84), (29, 90.5), (40, 93),
          (56, 94), (76, 96), (96, 96), (112, 94), (126, 94)]
    b = HN.Lean(art, cb, mb, light=(.6, .3), r=.9)
    out += b.body(drop=(1.4, 1.8, .16))
    for y in (83, 89):
        out += b.groove([(26, y), (36, y + .5), (46, y + 1)], 2.8, .6, color=sb, taper=(0, .5), step=5)
    out += b.nail(29.5, 84, 2.8, 2.2, 10, .85, .35)
    out += b.light_(110, 58, 12, 5, -6, .35)
    out += b.glass(hl=.2, dots=0, rim=.45, edge=0)
    # A: the left person's hand, in front
    ca = [(2, 40), (22, 38), (44, 36.5), (62, 38), (77, 42), (90, 46.5), (98.5, 54), (100, 66), (99, 80), (96, 90),
          (90, 95.5), (84, 92.5), (78, 96.5), (72, 93), (66, 96), (60, 92.5), (54, 94), (48, 88), (32, 85), (2, 86)]
    a = HN.Lean(art, ca, ma, light=(.36, .3), r=.88)
    out += a.blob(64, 92, 40, 7, 0, sb, .35)            # A's shade on B
    out += a.body(drop=(1.4, 1.8, .2))
    for x in (66, 75, 84, 92):
        out += a.groove([(x, 58), (x + .5, 74), (x - 1, 92)], 3.4, .65, color=sa, taper=(.25, 0), step=8)
    for x in (61, 70, 79, 88):
        out += a.light_(x + 1, 76, 2.6, 12, 0, .38)
    out += a.groove([(58, 54), (74, 54), (92, 58)], 4, .4, color=sa, taper=(0, 0), step=7)      # the knuckles' fold
    out += a.light_(36, 50, 18, 6, -3, .45)
    out += a.blob(40, 78, 22, 6, 0, sa, .18)
    out += a.glass(hl=.25, dots=.7, rim=.5, edge=0)
    # B's thumb over the top of A
    th = [(108, 47), (94, 39.5), (78, 36.5), (64, 37.5), (57.5, 42.5), (61, 48.5), (76, 50.5), (92, 54), (104, 60)]
    t = HN.Lean(art, th, mb, light=(.4, .2), r=.9)
    out.append(path(t.d, sa, .25, transform='translate(1.2 2.4)'))
    out += t.body()
    out += t.light_(80, 41, 14, 2.6, 2, .4)
    out += t.groove([(64, 48.5), (78, 50.5), (92, 54)], 3, .45, color=sb, taper=(0, 0), step=6)
    out += t.nail(63.5, 42, 4.2, 3.2, -6, .9, .4)
    out += t.glass(hl=.2, dots=.6, rim=.45, edge=0)
    out += cuff(art, [(-2, 34), (8, 33), (13, 46), (14, 63), (13, 80), (8, 93), (-2, 92)], '#4f86e8')
    out += cuff(art, [(130, 40), (120, 39), (115, 52), (114, 69), (115, 86), (120, 99), (130, 98)], '#8a63d2')
    return out


DRAW = {
    '1f91d': lambda art, tone: handshake(art, tone),
    'handshake': handshake,
    '1f933': selfie,
    '1faf5': at_viewer,
    '1f44e': thumbs_down,
}
