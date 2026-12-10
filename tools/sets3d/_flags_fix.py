"""SavEmojis Color 3D (style B) — flags: the country flags that do not simply take the flat design.

Every entry says why: square or odd-shaped flags (their own cloth, same folds and shading), flags that must not look
like a neighbour, emblems made cleaner or more faithful than in the flat set. Each one returns the drawing (design
on the cloth plus the shading), keyed by ISO code (or ENG / SCT / WLS).
"""

import math

from sets import _flags_kit as K
from sets._flags_data_m import keys, tiara, inset
from sets3d._flags_cloth import Cloth, FLAG
from sets3d._flags_designs import flat_layers, square_corners
from kit3d import rect, circle, path, poly_d, mark
from sets3d import _flags_emblems as E
from sets3d import _symbols3d

W, H = 108, 76

# a square cloth (🇨🇭 🇻🇦): the same folds over a narrower width, the same height as the other flags' cloth
SQUARE = Cloth(x0=24, W=80, H=80, w=76, h=76)


def g(parts, tr):
    return f'<g transform="{tr}">' + ''.join(parts) + '</g>'


def ch(art):
    """🇨🇭 square, red with a white cross (arms 6/32 wide, 20/32 long)."""
    u = 76 / 32
    d = [rect(0, 0, 76, 76, 0, '#da291c'), rect(13 * u, 6 * u, 6 * u, 20 * u, 0, '#ffffff'),
         rect(6 * u, 13 * u, 20 * u, 6 * u, 0, '#ffffff')]
    return SQUARE.flag(art, d)


def va(art):
    """🇻🇦 square, yellow and white halves; on the white half the crossed keys (gold over silver, tied by a red cord)
    under the papal tiara (the flat keys and tiara were too thin to read)."""
    d = [rect(0, 0, 38.4, 76, 0, '#ffe000'), rect(38, 0, 38, 76, 0, '#ffffff')]
    with square_corners():
        d += E.vatican_arms(57, 44)
    return SQUARE.flag(art, d, rigid_size=90)


def np_(art):
    """🇳🇵 the two stacked pennants: crimson with a blue border, the white moon above and the white sun below."""
    outline = [(0, 0), (76, 52), (30, 52), (82, 106), (0, 106)]
    inner = inset(outline, 4.5)
    with square_corners():
        moon = K.crescent(21, 37, 12, '#ffffff', .42, .82, -90) + K.star(21, 33.5, 6.4, '#ffffff', 8, .5)
        sun = K.sun(21, 84, 7.6, 12.6, '#ffffff', 12)
    d = [path(poly_d(outline), '#003893'), path(poly_d(inner), '#dc143c')] + moon + sun
    # a gentler wave with no rise or taper: the pennant keeps its shape (it read as sheared, the fly edge tilted)
    cloth = Cloth(x0=27, W=76, H=100, w=82, h=106, waves=2.2, amp=3.4, rise=0, taper=0)
    return cloth.flag(art, d, outline_local=outline, rigid_size=40)


def mc(art):
    """🇲🇨 red over white like 🇮🇩, but 4:5 (a squarer cloth, as the real flag) and crimson."""
    cloth = Cloth(x0=19, W=90, H=72)
    return cloth.flag(art, [rect(0, 0, W, H / 2 + .4, 0, '#ce1126'), rect(0, H / 2, W, H / 2, 0, '#ffffff')])


def id_(art):
    """🇮🇩 red over white, 2:3, the bright red of the real flag (🇲🇨 is squarer and crimson)."""
    return FLAG.flag(art, [rect(0, 0, W, H / 2 + .4, 0, '#e8101e'), rect(0, H / 2, W, H / 2, 0, '#ffffff')])


def td(art):
    """🇹🇩 blue, yellow, red like 🇷🇴, with the darker indigo blue of Chad (🇷🇴 keeps its cobalt)."""
    with square_corners():
        return FLAG.flag(art, K.vs('#0d2a5e', '#fecb00', '#c60c30'))


def ro(art):
    with square_corners():
        return FLAG.flag(art, K.vs('#0a3d9a', '#fcd116', '#ce1126'))


def recolour(code, pairs, rigid_size=64):
    def draw(art):
        els = flat_layers(code)
        for a, b in pairs:
            els = [e.replace(a, b) for e in els]
        return FLAG.flag(art, els, rigid_size=rigid_size)
    return draw


def al(art):
    """🇦🇱 red with the black double-headed eagle: two heads looking out, raised feathered wings, fanned tail
    (the flat eagle was a spiky blob)."""
    return FLAG.flag(art, [rect(0, 0, W, H, 0, '#e41e20')] + E.eagle_al(54, 38, 1.16), rigid_size=90)


def mx(art):
    """🇲🇽 green, white, red; the coat of arms redrawn: the eagle with the snake on the nopal, in the wreath."""
    with square_corners():
        d = K.vs('#006847', '#ffffff', '#ce1126')
    return FLAG.flag(art, d + E.mexico_bold(54, 37), rigid_size=90, one_emblem=True)


def gt(art):
    """🇬🇹 sky blue, white, sky blue; the arms redrawn: the quetzal on the scroll, rifles, swords, laurel."""
    with square_corners():
        d = K.vs('#4997d0', '#ffffff', '#4997d0')
    return FLAG.flag(art, d + E.guatemala_bold(54, 38), rigid_size=90, one_emblem=True)


def es(art):
    """🇪🇸 red, yellow (double), red; the coat of arms redrawn: the quartered shield (Castile, León, Aragon,
    Navarre) under the crown, between the crowned pillars with their red ribbons."""
    with square_corners():
        d = K.hs('#aa151b', '#f1bf00', '#aa151b', r=[1, 2, 1])
    return FLAG.flag(art, d + [g(E.spain_arms(36, 39), 'translate(36 39) scale(1.2) translate(-36 -39)')], rigid_size=90, one_emblem=True)


def bt(art):
    """🇧🇹 yellow and orange halves; the white dragon redrawn as one serpentine body (the flat one was a chain of
    discs) with its legs holding jewels, the spines and the head with the mane at the top right."""
    with square_corners():
        d = K.poly([(0, 0), (W, 0), (0, H)], '#ffd520') + K.poly([(W, 0), (W, H), (0, H)], '#ff4e12')
    return FLAG.flag(art, d + E.bhutan_druk())


def it(art):
    """🇮🇹 the approved sample drawing itself, unchanged (the white stripe stays white at the bottom)."""
    return _symbols3d.flag_it(art)


ANGOLA_D = (
    '<path d="M390.858 205.797h36.644l11.112-34.537 11.41 34.537h36.64l-29.433 21.926 11.409 35.135-30.026-21.324'
    '-29.731 21.324 11.41-35.135z" fill="#ffcb00"/>'
    '<path d="M524.801 394.706l-28.827-22.53c29.127-23.724 48.052-60.064 48.052-100.605 0-61.866-44.144-113.824'
    '-102.411-126.137l4.504-21.025c8.11 1.803 17.624 5.217 25.432 7.916l7.51-12.608c8.1 3.9 17.118 7.803 24.621 12.608'
    'l-5.703 13.518c7.51 4.808 16.575 12.251 21.616 18.112l11.277-8.809c6.008 6.604 13.218 13.507 18.323 20.721'
    'l-10.211 10.512c6.594 9.68 9.143 14.135 14.004 25.287l14.327-3.36c2.706 8.408 6.814 18.702 8.32 27.408'
    'l-13.566 5.332c1.62 6.766 3.718 18.584 3.583 28.525-.011.598-.056 1.276-.056 1.878l14.167 2.021'
    'c-.6 8.712-.897 18.625-2.704 27.333h-14.714c-2.1 9.005-4.81 20.02-8.11 28.425l12.308 7.213'
    'c-3.901 7.805-7.8 17.117-12.908 24.626l-13.514-5.703c-5.11 7.505-10.81 14.71-17.118 21.321l8.706 11.41'
    'c-2.398 2.1-4.502 4.205-6.908 6.61z" fill="#ffcb00"/>'
    '<path d="M461.439 392.002l21.772 13.12c-2.03 1.857-8.112 5.006-9.724 5.644l3.56 13.666c-8.407 2.708-17.42 6.608'
    '-26.724 8.412l-5.405-13.513c-8.71 1.8-17.416 3-26.427 3l-1.807 14.114c-8.406-.598-18.617 0-27.928-2.102v-14.11'
    'c-8.411-1.506-16.519-3.606-24.324-6.312l-6.91 12.322c-7.207-3.01-16.816-6.615-24.628-11.416l5.108-13.514'
    'c-6.31-3.307-12.015-7.509-17.42-11.72l13.515-17.118c22.226 17.722 50.153 28.228 80.787 28.228'
    ' 16.221 0 32.132-2.697 46.555-8.7z" fill="#ffcb00"/>'
    '<path d="M552.192 426.811L408.462 317.43l-1.31 1.866 143.36 109.573-8.509 10.647-139.753-89.64'
    'c-37.839-23.726-36.337-42.344-28.528-62.466l6.608-16.217c3.605 21.023 25.223 36.944 47.748 54.658'
    'l126.914 97.497z" fill="#ffcb00"/>'
    '<path d="M587.73 458.8l-43.065-33.365-12.514 16.127 37.41 26.235c3.005 2.1 3.3 11.718 14.407 13.222'
    ' 4.513.596 7.508-2.71 7.508-2.71 4.84-5.892 3.521-14.003-3.746-19.51z" fill="#ffcb00"/>')


def ao(art):
    """🇦🇴 red over black; the yellow emblem traced from the real flag (900 x 600): the half cog wheel round the right
    and the bottom, the machete from its handle at the bottom right to the blade at the upper left, the star above."""
    with square_corners():
        d = K.hs('#cc092f', '#141414')
    d.append(g([ANGOLA_D], 'translate(54 38) scale(.122) translate(-450 -300)'))
    return FLAG.flag(art, d, rigid_size=90)


def sa(art):
    """🇸🇦 green; the shahada as a stylised script line (no longer a row of bars) over the sword pointing left."""
    return FLAG.flag(art, [rect(0, 0, W, H, 0, '#006c35')] + E.saudi_arms(), rigid_size=90, one_emblem=True)


def bn(art):
    """🇧🇳 yellow with the white and black diagonal bands; the red emblem redrawn bolder: the crescent with its
    ribbon, the mast with the wings, the parasol and the flag, the two raised hands."""
    with square_corners():
        d = (K.bg('#f7e017') + K.bar(0, 10, W, 56, 13, '#ffffff', ext=20) + K.bar(0, 23, W, 69, 11, '#1b1b1f', ext=20))
    return FLAG.flag(art, d + E.brunei_arms(54, 37), rigid_size=90, one_emblem=True)


def un(art):
    """🇺🇳 UN blue; the white emblem redrawn bolder: the polar world map (rings, meridians, continents) in the
    olive branches."""
    return FLAG.flag(art, [rect(0, 0, W, H, 0, '#4b92db')] + E.un_arms(54, 36), rigid_size=90, one_emblem=True)


def jp(art):
    """🇯🇵 the disc at its real size (3/5 of the height), a touch larger and a clear crimson for contrast."""
    return FLAG.flag(art, [rect(0, 0, W, H, 0, '#ffffff'), circle(54, 38, 24, '#c8102e')], soft_edge=True)


def kr(art):
    """🇰🇷 the real construction, bolder: the taegeuk H/2 across, tilted along the diagonal; the four trigrams
    (☰ ☵ ☲ ☷) H/4 long on the diagonals, bars a little thicker than the real H/24 so they read at 20 px."""
    cx, cy = 54, 38
    r = 19
    # as on the official construction sheet (and Wikimedia's Flag_of_South_Korea.svg): red on top, blue below; the
    # red head swells down next to the hoist end of the diagonal, the blue head up next to the fly end
    top = (f'M{cx - r} {cy}A{r} {r} 0 0 1 {cx + r} {cy}A{r / 2} {r / 2} 0 0 0 {cx} {cy}'
           f'A{r / 2} {r / 2} 0 0 1 {cx - r} {cy}Z')
    d = [rect(0, 0, W, H, 0, '#ffffff'),
         g([circle(cx, cy, r, '#0047a0'), path(top, '#cd2e3a')], f'rotate(35.1 {cx} {cy})')]
    bar, gap, L = 3.8, 2, 19
    for (sx, sy), pattern in (((-1, -1), (1, 1, 1)), ((1, -1), (0, 1, 0)), ((-1, 1), (1, 0, 1)), ((1, 1), (0, 0, 0))):
        ang = math.atan2(sy * 38, sx * 54)
        ux, uy = math.cos(ang), math.sin(ang)
        px, py = -uy, ux
        for k, solid in enumerate(pattern):
            dist = r + 8 + bar / 2 + k * (bar + gap)
            mx, my = cx + ux * dist, cy + uy * dist
            parts = [(-L / 2, L / 2)] if solid else [(-L / 2, -1.6), (1.6, L / 2)]
            for a, b in parts:
                d += K.seg(mx + px * a, my + py * a, mx + px * b, my + py * b, bar, '#000000')
    return FLAG.flag(art, d, rigid_size=40, soft_edge=True)


def in_(art):
    """🇮🇳 saffron, white, green; the Ashoka chakra in navy, bolder (thicker rim, hub and 24 spokes)."""
    with square_corners():
        d = K.hs('#ff9933', '#ffffff', '#138808')
    cx, cy, r = 54, 38, 11
    d += K.ring(cx, cy, r, r - 2, '#000080') + K.disc(cx, cy, 2.4, '#000080')
    for i in range(12):
        a = 15 * i
        x0, y0 = K.polar(cx, cy, r - 1, a)
        x1, y1 = K.polar(cx, cy, r - 1, a + 180)
        d += K.seg(x0, y0, x1, y1, .9, '#000080')
    return FLAG.flag(art, d, one_emblem=True)


def br(art):
    """🇧🇷 the globe at its real size (7/20 of the width across) on the yellow rhombus."""
    els = flat_layers('BR')
    return FLAG.flag(art, els[:2] + [g(els[2:], 'translate(54 38) scale(1.12) translate(-54 -38)')])


def pm(art):
    """🇵🇲 redrawn bolder: a bigger ship with clear sails and masts, two thick white waves, and the three hoist panels
    with fewer, bigger marks (the green saltire, five ermine spots, two gold lions)."""
    with square_corners():
        d = E.saint_pierre()
    return FLAG.flag(art, d, rigid_size=40)


def ai(art):
    """🇦🇮 the blue ensign with the badge redrawn: three orange dolphins leaping in a ring on the white shield over
    the turquoise sea, bigger (the badge of every British ensign is made more evident)."""
    with square_corners():
        d = K.ensign()
    return FLAG.flag(art, d + E.anguilla_badge(81, 38), emblem_scale=1.3, emblem_region=(56, 0, 108, 76))


def ma(art):
    """🇲🇦 red with the green pentagram, a little bigger and with bolder lines (the flat lines vanished at 20 px)."""
    with square_corners():
        d = K.bg('#c1272d') + K.pentagram(54, 39, 17, 3.6, '#006233')
    return FLAG.flag(art, d, one_emblem=True)


def lk(art):
    """🇱🇰 gold border, the green and saffron stripes at the hoist, the maroon panel with the four bo leaves and the
    lion holding the sword, redrawn heavy and bold (the flat lion was a stick figure that read as a dog)."""
    with square_corners():
        d = K.bg('#ffbe29') + K.box(5, 5, 11, 66, '#00534e') + K.box(16, 5, 11, 66, '#eb7400') + K.box(31, 5, 72, 66, '#8d153a')
        d += sum((K.leaf(x, y, 6, 4, '#ffbe29', a) for x, y, a in ((36, 10, 45), (98, 10, 135), (36, 66, -45),
                                                                   (98, 66, -135))), [])
    return FLAG.flag(art, d + E.lion_lk(), rigid_size=90, one_emblem=True)


def im(art):
    """🇮🇲 red with the triskelion, bigger: three armoured legs (silver-white plates, a grey line at each joint), gold
    garters on the thighs and gold spurs at the heels, running clockwise, joined at a gold-studded hub."""
    cx, cy, s = 54, 38, 1.32
    wh, gold, joint = '#ffffff', '#f8c300', '#b9c0ca'
    d = [rect(0, 0, W, H, 0, '#cf142b')]
    with square_corners():
        for a in (-80, 40, 160):
            knee = K.polar(cx, cy, 16 * s, a)
            sa = math.radians(a + 95)
            ankle = (knee[0] + 13.4 * s * math.cos(sa), knee[1] + 13.4 * s * math.sin(sa))
            hip_l, hip_r = K.polar(cx, cy, 5 * s, a - 90), K.polar(cx, cy, 5 * s, a + 90)
            k_l, k_r = K.polar(*knee, 3.6 * s, a - 90), K.polar(*knee, 3.6 * s, a + 90)
            d += K.shape([hip_l, k_l, k_r, hip_r], wh) + K.disc(*knee, 3.8 * s, wh)
            d += K.seg(*knee, *ankle, 5.6 * s, wh)
            # the foot, pointing on round the wheel, and the gold spur at the heel
            fa = math.radians(a + 185)
            toe = (ankle[0] + 7.4 * s * math.cos(fa), ankle[1] + 7.4 * s * math.sin(fa))
            d += K.seg(*ankle, *toe, 4.4 * s, wh) + K.disc(*ankle, 3 * s, wh)
            heel = (ankle[0] - 3.4 * s * math.cos(fa), ankle[1] - 3.4 * s * math.sin(fa))
            d += K.seg(*ankle, *heel, 1.6 * s, gold) + K.disc(*heel, 1.3 * s, gold)
            # the armour joints: knee and ankle lines, the gold garter on the thigh
            mid = K.polar(cx, cy, 10 * s, a)
            d += K.seg(*K.polar(*mid, 4.4 * s, a - 90), *K.polar(*mid, 4.4 * s, a + 90), 2 * s, gold)
            sm = (knee[0] + (ankle[0] - knee[0]) * .5, knee[1] + (ankle[1] - knee[1]) * .5)
            px, py = -math.sin(sa) * 2.6 * s, math.cos(sa) * 2.6 * s
            d += K.seg(sm[0] - px, sm[1] - py, sm[0] + px, sm[1] + py, .9 * s, joint)
            d += K.seg(*K.polar(*knee, 3.2 * s, a + 10), *K.polar(*knee, 3.2 * s, a + 170), .9 * s, joint)
        d += K.disc(cx, cy, 6 * s, wh) + K.disc(cx, cy, 2.6 * s, gold)
    return FLAG.flag(art, d, rigid_size=90, one_emblem=True)


def _lion_cq(x, y, c, s=1.0):
    """A gold lion passant facing the hoist: body, maned head, four legs, raised tail with a tuft."""
    P = lambda pts: path(poly_d([(x + u * s, y + v * s) for u, v in pts]), c)
    return [rect(x - 7 * s, y - 2.6 * s, 14 * s, 5.2 * s, 2.6 * s, c), circle(x - 7.6 * s, y - 3 * s, 3.6 * s, c),
            P([(-11.6, -2.4), (-14.4, -1.2), (-11, .4)]),                        # the muzzle
            rect(x - 6.6 * s, y, 2 * s, 6 * s, 1 * s, c), rect(x - 3.4 * s, y, 2 * s, 6 * s, 1 * s, c),
            rect(x + 2.4 * s, y, 2 * s, 6 * s, 1 * s, c), rect(x + 5.4 * s, y - .6 * s, 2 * s, 6.6 * s, 1 * s, c)] \
        + E._curve([(x + 6.6 * s, y - 1.4 * s), (x + 10 * s, y - 4 * s), (x + 9 * s, y - 7.6 * s)], 1.4 * s, 1 * s, c) \
        + [circle(x + 8.6 * s, y - 8 * s, 1.7 * s, c)]


def cq(art):
    """🇨🇶 white with St George's cross and the red canton; the two gold lions bigger, with heads, manes, legs and
    tails (they read as worms)."""
    with square_corners():
        d = K.bg('#f6f6f2') + K.cross('#da2a2a', 14) + K.box(0, 0, 47.4, 31.4, '#da2a2a')
    d += _lion_cq(24.4, 9.2, '#f8c300', 1.06) + _lion_cq(24.4, 23.2, '#f8c300', 1.06)
    return FLAG.flag(art, d, rigid_size=40)


def wf(art):
    """🇼🇫 red with the French tricolour canton; the saltire of four triangles pure white, a little broader and
    longer (thin, they took the folds' grey and looked translucent)."""
    with square_corners():
        d = K.bg('#ed2939') + K.box(0, 0, 42, 29, '#f6f6f2') + K.vs('#002395', '#f6f6f2', '#ed2939', area=(0, 0, 39.5, 26.5))
        tri = [[K.polar(73, 46, 1.4, a), K.polar(73, 46, 16, a - 18), K.polar(73, 46, 16, a + 18)]
               for a in (45, 135, 225, 315)]
        d += sum((K.shape(t, '#ffffff') for t in tri), [])
        lift = sum((K.shape(t, '#ffffff', .5) for t in tri), [])
    # they sit in the deepest fold: half of their white is laid again over the shading, so they stay white
    # (marked as cloth too: the animation carries them with the waving cloth)
    return FLAG.flag(art, d, rigid_size=40) + mark('cloth', FLAG.design(lift, rigid_size=40), x0=FLAG.x0, W=FLAG.W,
                                                    amp=FLAG.amp, waves=FLAG.waves, phase=FLAG.phase)


def sz(art):
    """🇸🇿 blue, yellow, crimson, yellow, blue; behind the Nguni shield the two spears (gold, with their blades at
    the fly) and the staff with the blue tassels, as on the real flag (only the staff was drawn)."""
    WH, BK, gold = '#f6f6f2', '#000000', '#ffd900'
    cx, cy = 54, 38
    with square_corners():
        d = K.hs('#3e5eb9', gold, '#b10c0c', gold, '#3e5eb9', r=[3, 1, 6, 1, 3])
        for dy in (-4.2, 4.2):            # the spears
            d += K.seg(16, cy + dy, 88, cy + dy, 1.4, gold)
            d += K.shape([(86, cy + dy - 2), (96, cy + dy), (86, cy + dy + 2)], gold)
        d += K.seg(16, cy, 92, cy, 2.2, gold)          # the staff
        d += sum((K.shape(K.ellipse_pts(x, cy - 4, 1.4, 3), '#3e5eb9') for x in (24, 30, 78, 84)), [])
        d += K.shape(K.ellipse_pts(cx, cy, 20, 10), WH) \
            + K.poly(K.rect_pts(30, 20, 24, 36), BK, [K.ellipse_pts(cx, cy, 20, 10)], edge=False)
        d += sum((K.shape(K.ellipse_pts(x, y, 1.6, 1.2), BK if x > cx else WH) for x, y in
                  ((44, 34), (44, 42), (64, 34), (64, 42), (40, 38), (68, 38))), [])
    return FLAG.flag(art, d, rigid_size=40)


DRAW = {
    'IM': im,
    'CQ': cq,
    'WF': wf,
    'SZ': sz,
    'LK': lk,
    'MA': ma,
    'AI': ai,
    'PM': pm,
    'JP': jp,
    'KR': kr,
    'IN': in_,
    'BR': br,
    'BN': bn,
    'UN': un,
    'SA': sa,
    'IT': it,
    'BT': bt,
    'ES': es,
    'AO': ao,
    'AL': al,
    'MX': mx,
    'GT': gt,
    # 🇸🇮 the real blue and red (the flat set had pure #0000ff and #ff0000)
    'SI': recolour('SI', [('#0000ff', '#005da4'), ('#ff0000', '#ed1c24')]),
    'CH': ch,
    'VA': va,
    'NP': np_,
    'MC': mc,
    'ID': id_,
    'TD': td,
    'RO': ro,
}
