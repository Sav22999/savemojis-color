"""SavEmojis Color 3D (style B) — objects: mail (✉️ 📧 📨 📩 📤 📥 📦 📫 📪 📬 📭 📮 🗳️)."""

from sets3d._objects_k import *  # noqa: F401,F403

ENV = dict(hi='#ffffff', light='#ffffff', base='#eef1f6', shade='#ccd3de', deep='#97a2b4', bounce='#bcc5d2')
GREEN = M('#2fb04a', '#c0f0c0')


def envelope(art, x, y, w, h, rot=0, open_=False):
    c = (x + w / 2, y + h / 2)
    T = lambda pts: tf(pts, rot=rot, c=c)
    body = T(rrect_pts(x, y, w, h, 4))
    out = slab(art, body, (2, 4), ENV, hl=.3, dots=0, edge=.2)
    # the folds: two side flaps and the bottom flap meeting under the closed top flap
    mid = (x + w / 2, y + h * .58)
    out.append(path(poly_d(T([(x + 2, y + h - 2), mid, (x + w - 2, y + h - 2)])), lg(art, [(0, '#e8ecf2'), (1, '#c8d0dc')], T([(x, y)])[0], T([(x + w, y + h)])[0])))
    out += fold(art, T([(x + 3, y + h - 3), mid]), 1.8, '#6a7688', .5)
    out += fold(art, T([(x + w - 3, y + h - 3), mid]), 1.8, '#6a7688', .55)
    flap = T([(x + 1, y + 2), (x + w / 2, y + h * .62), (x + w - 1, y + 2)])
    out.append(path(poly_d([(px + 1, py + 3) for px, py in flap]), '#4a5670', .3))
    out.append(path(poly_d(flap), lg(art, [(0, '#ffffff'), (1, '#e2e7ee')], flap[0], flap[1])))
    return out


def arrow_d(cx, cy, s, up=False):
    """A bold arrow pointing down (or up), centred on (cx, cy), s tall."""
    k = -1 if up else 1
    pts = [(-.18, -.5), (.18, -.5), (.18, 0), (.42, 0), (0, .5), (-.42, 0), (-.18, 0)]
    return [(cx + x * s, cy + y * s * k) for x, y in pts]


def bold_arrow(art, cx, cy, s, m, up=False):
    pts = rounded_pts(arrow_d(cx, cy, s, up), 2)
    return [path(poly_d([(x + 1.5, y + 3) for x, y in pts]), deeper(m['base'], .5), .25),
            path(poly_d(pts), lg(art, [(0, m['light']), (.5, m['base']), (1, m['shade'])], (cx - s * .4, cy - s * .5), (cx + s * .4, cy + s * .5))),
            path(poly_d(strip_pts([(cx - s * .1, cy - s * .44 * (-1 if up else 1)), (cx - s * .1, cy - s * .05 * (-1 if up else 1))], s * .06)), WHITE, .5)]


def envelope_plain(art):
    return [shadow(art, 64, 108, 54, 5, .2)] + envelope(art, 10, 30, 108, 72, rot=-5)


def email(art):
    out = [shadow(art, 64, 108, 54, 5, .2)] + envelope(art, 6, 24, 104, 70, rot=-5)
    # the blue badge with an @ sign
    c = (96, 92)
    out.append(circle(c[0] + 1, c[1] + 3, 22, '#0a3a6a', .25))
    out.append(circle(c[0], c[1], 22, art.ball(M('#2f8af0', '#c0e0ff'), .38, .3, .8)))
    out.append(path(ring_d(c[0] - 1, c[1], 7.4, 3.8), WHITE))
    out.append(path(band_d(c[0], c[1], 13, 3.4, 28, 318), WHITE))
    out.append(path(poly_d(strip_pts(smooth_pts([(c[0] + 6.6, c[1] - 7), (c[0] + 6.6, c[1] + 2), (c[0] + 8.6, c[1] + 6), (c[0] + 11.6, c[1] + 5.6)], 4, closed=False), 3.4)), WHITE))
    out.append(glass(art, circle_pts(c[0], c[1], 22), '#c0e0ff', element=lambda f: circle(c[0], c[1], 22, f), hl=.45, dots=1))
    return out


def incoming_envelope(art):
    out = [shadow(art, 70, 112, 46, 5, .2)]
    for k, (y, l) in enumerate(((52, 26), (66, 36), (80, 22))):
        out.append(path(capsule_d((6, y), (6 + l, y), 2.6, 1.2), lg(art, [(0, '#8ad0ff', .3), (1, '#2f8af0')], (6, 0), (6 + l, 0))))
    out += envelope(art, 32, 34, 90, 60, rot=-16)
    return out


def envelope_arrow(art):
    out = [shadow(art, 64, 116, 54, 5, .2)] + envelope(art, 10, 48, 108, 66, rot=0)
    out += bold_arrow(art, 64, 34, 46, M('#ee3a4a', '#ffb0b0'))
    return out


def _tray(art, up):
    out = [shadow(art, 64, 118, 56, 5, .25)]
    blue = M('#2f8af0', '#c0e0ff')
    sm = soft(blue)
    # the tray seen from the front and above: back wall, papers inside, front wall with a finger cut
    out.append(path(poly_d([(14, 66), (114, 66), (110, 72), (18, 72)]), sm['deep']))
    for k in range(2):
        out.append(path(poly_d(rrect_pts(26 + k * 4, 52 + k * 6 - (0 if up else -8), 72, 40, 2)), lg(art, [(0, '#ffffff'), (1, '#e2dcd0')], (0, 50), (0, 100))))
        out += [rect(36 + k * 4, 62 + k * 6 + (0 if up else 8) + j * 6, 44, 2.2, 1.1, '#b8b0a4') for j in range(2)]
    front = [(8, 74), (120, 74), (114, 112), (14, 112)]
    out.append(path(poly_d([(8, 74), (14, 66), (114, 66), (120, 74)]), lg(art, [(0, sm['light']), (1, sm['shade'])], (0, 66), (0, 74))))
    out += slab(art, rounded_pts(front, 5), (0, 3), blue, hl=.35, dots=1)
    out.append(path(smooth_d([(48, 74), (80, 74), (74, 84), (54, 84)], k=.6), sm['deep'], .6))
    out += bold_arrow(art, 64, 30 if up else 34, 50, GREEN, up=up)
    return out


def outbox(art):
    return _tray(art, True)


def inbox(art):
    return _tray(art, False)


def package(art):
    out = [shadow(art, 66, 118, 56, 6, .28)]
    card = M('#d8a060', '#f6dcb0')
    T, L, R, B = (60, 18), (10, 38), (118, 34), (68, 56)
    h = 58
    left = [L, B, (B[0], B[1] + h), (L[0], L[1] + h)]
    right = [B, R, (R[0], R[1] + h), (B[0], B[1] + h)]
    top = [L, T, R, B]
    out.append(path(poly_d(left), lg(art, [(0, '#e8b070'), (1, '#c8884a')], L, (B[0], B[1] + h))))
    out.append(path(poly_d(right), lg(art, [(0, '#b0743a'), (1, '#7a4a20')], B, (R[0], R[1] + h))))
    out.append(path(poly_d(top), lg(art, [(0, '#f6d6a0'), (1, '#e0aa6a')], L, R)))
    # the flaps' seam and the tape along it and down the front
    mid0, mid1 = lerp(L, T, .5), lerp(B, R, .5)
    tape = lg(art, [(0, '#c88a40'), (1, '#9a6020')], mid0, mid1)
    out.append(path(poly_d(strip_pts([mid0, mid1], 15)), tape))
    out.append(path(poly_d(strip_pts([(mid0[0] + 1, mid0[1] - 4), (mid1[0] + 1, mid1[1] - 4)], 2.4)), '#ffe0a8', .7))
    out += fold(art, [mid0, mid1], 1.2, '#5a3410', .5)
    p0, p1 = lerp(B, R, .42), lerp(B, R, .58)
    out.append(path(poly_d([p0, p1, (p1[0], p1[1] + 30), (p0[0], p0[1] + 30)]), lg(art, [(0, '#a86a28'), (1, '#7a4a18')], p0, (p1[0], p1[1] + 30))))
    out.append(path(poly_d([(22, 70), (40, 77), (40, 88), (22, 81)]), '#ffffff', .8))
    out.append(path(poly_d([(25, 74), (37, 79), (37, 81), (25, 76)]), '#8a7a6a', .7))
    out.append(path(poly_d([L, B, (B[0], B[1] + 1.4), (L[0], L[1] + 1.4)]), WHITE, .4))
    out.append(glass(art, [L, T, R, (R[0], R[1] + h), (B[0], B[1] + h), (L[0], L[1] + h)], '#ffe0b0', hl=.3, dots=0))
    return out


def _mailbox(art, flag_up, open_, letter):
    out = [shadow(art, 66, 120, 46, 5, .25)]
    out.append(rect(58, 76, 12, 46, 2, art.tube(WOOD, 58, 0, 70, 0, user=True)))
    blue = M('#2f6fe0', '#c0d8ff')
    sm = soft(blue)
    arch = [(16, 84)] + ellipse_pts(34, 60, 18, 18, 20, a0=180, a1=360) + [(52, 84)]
    d = (62, -14)
    body = extrude_pts(arch, d)
    xs = [p[0] for p in body]
    out.append(path(poly_d(body), lg(art, [(0, sm['light']), (.45, sm['base']), (1, sm['deep'])], (40, 30), (70, 90))))
    out.append(path(poly_d([(34 + d[0] * t, 42 + d[1] * t) for t in (0, 1)] + [(34 + d[0], 48 + d[1]), (34, 48)]), WHITE, .25))
    out.append(glass(art, body, '#c0d8ff', hl=.35, dots=1, edge=.2))
    # the flag on the far side, raised or lowered
    px, py = 94, 62
    if flag_up:
        out.append(bar(art, (px, py), (px, 20), 4, M('#e8303a')))
        out.append(path(poly_d(rrect_pts(px - 1, 18, 22, 14, 3)), lg(art, [(0, '#ff6a6a'), (1, '#b81a2a')], (px, 18), (px + 22, 32))))
    else:
        out.append(bar(art, (px, py), (px + 30, py), 4, M('#e8303a')))
        out.append(path(poly_d(rrect_pts(px + 20, py - 2, 14, 18, 3)), lg(art, [(0, '#ff6a6a'), (1, '#b81a2a')], (px, py), (px + 34, py + 16))))
    out.append(circle(px, py, 3.4, art.ball(CHROME)))
    if open_:
        # the dark inside seen through the open front, the door hanging down
        inside = [(18, 84)] + ellipse_pts(34, 60, 16, 16, 20, a0=180, a1=360) + [(50, 84)]
        out.append(path(poly_d(inside), lg(art, [(0, '#0e1a3a'), (1, '#2a3e6a')], (18, 44), (50, 84))))
        if letter:
            out += envelope(art, 20, 58, 30, 20, rot=-8)
        door = [(16, 84), (52, 84), (54, 92)] + [(x, 84 + (84 - y) * .35 + 6) for x, y in ellipse_pts(34, 60, 18, 18, 16, a0=360, a1=180)] + [(14, 92)]
        door = [(16, 84), (52, 84), (53, 93)] + ellipse_pts(34.5, 93, 18.5, 13, 16, a0=0, a1=180)[1:-1] + [(16, 93)]
        out.append(path(poly_d(door), lg(art, [(0, sm['light']), (1, sm['shade'])], (16, 84), (52, 106))))
        out.append(path(poly_d(tf(door, s=.78, c=(34, 94))), sm['deep'], .25))
        out.append(rect(30, 99, 8, 3, 1.5, art.ball(CHROME)))
    else:
        out.append(path(poly_d(arch), lg(art, [(0, lighter(blue['base'], .2)), (1, deeper(blue['base'], .1))], (16, 42), (52, 84))))
        out.append(path(poly_d(tf(arch, s=.82, c=(34, 66))), lg(art, [(0, deeper(blue['base'], .12)), (1, lighter(blue['base'], .15))], (16, 42), (52, 84)), .6))
        out.append(rect(30, 64, 8, 4, 2, art.ball(CHROME)))
    return out


def mailbox_closed_up(art):
    return _mailbox(art, True, False, False)


def mailbox_closed_down(art):
    return _mailbox(art, False, False, False)


def mailbox_open_up(art):
    return _mailbox(art, True, True, True)


def mailbox_open_down(art):
    return _mailbox(art, False, True, False)


def postbox(art):
    out = [shadow(art, 64, 120, 38, 5, .28)]
    red = M('#e8303a', '#ffb0b0')
    # a pillar box: the base plinth, the red cylinder, the domed cap, the slot and the white collection plate
    out += cylinder(art, 64, 108, 116, 34, 7, DARK, hl=0, coat=False)
    out += cylinder(art, 64, 36, 110, 30, 8, red, top=False, hl=.4, dots=1)
    dome = [(30, 38), (34, 24), (48, 14), (64, 12), (80, 14), (94, 24), (98, 38), (64, 46)]
    out += solid(art, dome, red, hl=.45, dots=1, lc=(.38, .3), r=.85, k=.7)
    out += ring_pipe(art, 64, 38, 34, 8, 4, red, a0=0, a1=180)
    out.append(rect(42, 50, 44, 7, 3.5, '#1a0406'))
    out.append(rect(42, 50, 44, 2, 1, '#000000', .4))
    out.append(rect(48, 66, 32, 18, 3, lg(art, [(0, '#ffffff'), (1, '#dfe3e8')], (48, 66), (80, 84))))
    for y in (71, 77):
        out.append(rect(53, y, 22, 2, 1, '#9aa2ae'))
    return out


def ballot_box(art):
    out = [shadow(art, 66, 120, 56, 6, .28)]
    blue = M('#3a9af0', '#c8e4ff')
    T, L, R, B = (60, 52), (12, 66), (116, 60), (68, 76)
    h = 44
    left = [L, B, (B[0], B[1] + h), (L[0], L[1] + h)]
    right = [B, R, (R[0], R[1] + h), (B[0], B[1] + h)]
    top = [L, T, R, B]
    sm = soft(blue)
    out.append(path(poly_d(left), lg(art, [(0, sm['light']), (1, sm['base'])], L, (B[0], B[1] + h))))
    out.append(path(poly_d(right), lg(art, [(0, sm['shade']), (1, sm['deep'])], B, (R[0], R[1] + h))))
    out.append(path(poly_d(top), lg(art, [(0, lighter(blue['base'], .45)), (1, lighter(blue['base'], .2))], L, R)))
    s0, s1 = lerp(lerp(L, T, .5), lerp(B, R, .5), .3), lerp(lerp(L, T, .5), lerp(B, R, .5), .7)
    # the ballot going in through the slot: paper with a check mark
    paper = [(44, 10), (88, 16), (84, 66), (40, 60)]
    out.append(path(poly_d(paper), lg(art, [(0, '#ffffff'), (1, '#e2dcd0')], (40, 10), (88, 66))))
    out.append(path(poly_d(strip_pts([(52, 34), (60, 44), (78, 22)], 6)), '#2fb04a'))
    out.append(path(poly_d(strip_pts([s0, s1], 5)), '#0e2a5a'))
    out.append(path(poly_d(strip_pts([(s0[0], s0[1] + 1.6), (s1[0], s1[1] + 1.6)], 1.6)), '#ffffff', .4))
    # the check printed on the front
    out.append(path(poly_d([(24, 80), (52, 92), (52, 110), (24, 98)]), '#ffffff', .9))
    out.append(path(poly_d(strip_pts([(30, 90), (36, 97), (47, 89)], 3.4)), '#2f6fd0'))
    out.append(glass(art, [L, T, R, (R[0], R[1] + h), (B[0], B[1] + h), (L[0], L[1] + h)], '#c8e4ff', hl=.3, dots=0))
    return out


DRAW = {
    '2709': envelope_plain, '1f4e7': email, '1f4e8': fitted(incoming_envelope, 'translate(60 64) scale(0.94) translate(-64 -64)'), '1f4e9': envelope_arrow, '1f4e4': outbox,
    '1f4e5': inbox, '1f4e6': package, '1f4eb': mailbox_closed_up, '1f4ea': fitted(mailbox_closed_down, 'translate(-6 0)'),
    '1f4ec': mailbox_open_up, '1f4ed': fitted(mailbox_open_down, 'translate(-6 0)'), '1f4ee': postbox, '1f5f3': ballot_box,
}
