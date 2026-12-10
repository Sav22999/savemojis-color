"""SavEmojis Color 3D (style B) — the face vocabulary of the smileys set.

Every face starts from the SAME sphere as the sample faces (`face_sphere` of kit3d: the warm yellow ball, one light
from the top left, the light glass coat) and the same features: real eyes (`eye_real`), closed eyes, brows, the open
mouth with teeth and tongue, creased smiles. What is here only extends that vocabulary (squeezed eyes, kisses, frowns,
teeth rows, tongues, sweat, coloured skins), so every face keeps the sample's look and reads at 20 px.

`compact()` makes a finished file smaller without changing how it looks (identical gradients merged, path
coordinates written with one decimal).
"""

import math
import re

from kit3d import *  # noqa: F401,F403
from kit3d import inside as _inside

INK_C = ('#6e3a16', '#3a1a08')


# ---------------------------------------------------------------- size

def compact(parts):
    """Merge identical gradient definitions and round the coordinates of plain paths to one decimal."""
    if not parts or not parts[0].startswith('<defs>'):
        return parts
    defs = parts[0][6:-7]
    grads = re.findall(r'(<(linear|radial)Gradient id="([^"]+)"(.*?)</\2Gradient>)', defs)
    seen, alias, keep = {}, {}, []
    for whole, kind, gid, body in grads:
        k = kind + body
        if k in seen:
            alias[gid] = seen[k]
        else:
            seen[k] = gid
            keep.append(whole)
    def fix(s):
        if alias:
            s = re.sub(r'url\(#([\w-]+)\)', lambda m: f'url(#{alias.get(m.group(1), m.group(1))})', s)
        if s.startswith('<path') and 'transform=' not in s:
            s = re.sub(r' d="([^"]+)"', lambda m: ' d="' + re.sub(r'-?\d+\.\d+', lambda n: num(round(float(n.group()), 1)), m.group(1)) + '"', s)
        return s
    return ['<defs>' + ''.join(keep) + '</defs>'] + [fix(p) for p in parts[1:]]


# ---------------------------------------------------------------- the face

def skin(base, hi=None):
    """A face material in another colour (red with anger, green with nausea, blue with cold...)."""
    m = ramp(base)
    if hi:
        m['hi'] = hi
    return m


RED_SKIN = dict(hi='#ffb48a', light='#ff7f58', base='#f2552f', shade='#d8391f', deep='#b02414', bounce='#e0502e')
HOT_SKIN = dict(hi='#ffc08a', light='#ff8d58', base='#f7622f', shade='#e0441d', deep='#bb2c12', bounce='#e85a2c')
GREEN_SKIN = dict(hi='#e9f5a8', light='#c4e06a', base='#9fca46', shade='#7eaf32', deep='#5a8a22', bounce='#86b23a')
BLUE_SKIN = dict(hi='#e2f6ff', light='#a6defc', base='#6cc0f2', shade='#3f9fe0', deep='#2479c2', bounce='#4aa6e2')
PURPLE_SKIN = dict(hi='#dccbff', light='#b393f5', base='#8e64e6', shade='#7148cc', deep='#4f2c9e', bounce='#7a52d2')


@marked('face')
def face(art, m=None, tint=None, cx=64, cy=64, r=58):
    """The face sphere of the sample (m=None) or the same sphere in another skin colour."""
    if m is None and (cx, cy, r) == (64, 64, 58):
        return face_sphere(art)
    m = soft(m or FACE, .4)
    fill = art.rad([(0, m['hi']), (.3, m['light']), (.6, m['base']), (.86, m['shade']), (.97, m['deep']),
                    (1, m['bounce'])], cx=.42, cy=.38, r=.68)
    return [circle(cx, cy, r, fill), face_glass(art, cx, cy, r, tint or lighter(m['light'], .35))]


def wash(art, color, top=True, k=.55, op=.9):
    """A colour wash over the face from the top (fear drains the forehead blue) or from the bottom (redness rising)."""
    stops = [(0, color, op), (k * .45, color, op * .85), (k * .8, color, op * .3), (k, color, 0)]
    g = art.lin(stops, 0, 0 if top else 1, 0, 1 if top else 0)
    return circle(64, 64, 58, g)


def blush(art, y=78, dx=36, rx=11, ry=7, op=.55):
    return cheeks(art, y, dx, rx, ry, op)


# ---------------------------------------------------------------- strokes

def ink(art, pts, t=5.5, ends=.45, shade=.35, col=INK_C, k=8):
    """A tapered dark stroke through pts (closed eyes, brows, lines of mouths) with a soft shade under it."""
    curve = smooth_pts(pts, k, closed=False)
    n = len(curve)
    left, right = [], []
    for i, (x, y) in enumerate(curve):
        u = i / (n - 1)
        w = t * (ends + (1 - ends) * math.sin(math.pi * u)) / 2
        a, b = curve[max(i - 1, 0)], curve[min(i + 1, n - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        l = math.hypot(dx, dy) or 1
        left.append((x - dy / l * w, y + dx / l * w))
        right.append((x + dy / l * w, y - dx / l * w))
    out = []
    if shade:
        sh = [(x + .4, y + 1.6) for x, y in left] + [(x + .4, y + 1) for x, y in right[::-1]]
        out.append(path(poly_d(sh), FACE['deep'], shade))
    out.append(path(poly_d(left + right[::-1]), art.lin([(0, col[0]), (1, col[1])])))
    return out


@marked('eyec')
def chevron(art, cx, cy, s=10, d=1, t=6, open_=.62):
    """A squeezed-shut eye as a soft '>' (d=1, the left eye) or '<' (d=-1)."""
    return ink(art, [(cx - s * .5 * d, cy - s * open_), (cx + s * .55 * d, cy), (cx - s * .5 * d, cy + s * open_)], t, .55, k=6)


def squint_pair(art, y=54, dx=21, s=11, t=6.2):
    return [chevron(art, 64 - dx, y, s, 1, t), chevron(art, 64 + dx, y, s, -1, t)]


def happy_pair(art, y=54, dx=20, r=10, t=6, rot=0):
    """Smiling eyes: closed, curved up (cheeks pushing them)."""
    return [closed_eye(art, 64 - dx, y, r, t, up=True, rot=-rot), closed_eye(art, 64 + dx, y, r, t, up=True, rot=rot)]


def calm_pair(art, y=58, dx=20, r=10, t=5, rot=0):
    """Closed relaxed eyes, curved down (lids lowered)."""
    return [closed_eye(art, 64 - dx, y, r, t, up=False, rot=rot), closed_eye(art, 64 + dx, y, r, t, up=False, rot=-rot)]


@marked('eye')
def lidded(art, cx, cy, rx, ry, look=(0, 0), lid=.4, slant=0.0, m=None):
    """The sample eye with its upper lid lowered, in the colour of the face (m) and optionally slanted (slant > 0
    lowers the inner end: anger; < 0 raises it: sadness). side: -1 left eye, 1 right eye (for the slant)."""
    m = m or FACE
    out = eye_real(art, cx, cy, rx, ry, look=look)
    top = cy - ry
    inner = 1 if cx < 64 else -1                     # the direction of the nose
    y_in = top + 2 * ry * min(.95, lid + slant * .5)
    y_out = top + 2 * ry * max(0, lid - slant * .5)
    xa, xb = cx - rx - 1, cx + rx + 1
    ya, yb = (y_out, y_in) if inner > 0 else (y_in, y_out)
    cut = [(xa, top - 12), (xb, top - 12), (xb, yb), (xa, ya)]
    lidp = clip(ellipse_pts(cx, cy, rx + .7, ry + .7, 48), cut)
    if len(lidp) > 2:
        out.append(path(poly_d(lidp), art.lin([(0, m['light']), (1, m['base'])])))
        out.append(path(poly_d(strip_pts([(xa + .6, ya), (xb - .6, yb)], 1.8, 1.2)), art.lin([(0, deeper(m['shade'], .35)), (1, deeper(m['deep'], .3))])))
    return out


def eyes(art, y=49, dx=19, rx=9, ry=12, look=(0, 0), lid=0.0, lid2=None, look2=None, slant=0.0, m=None):
    """A pair of the sample's real eyes. look2/lid2 for the right eye when it differs; lid lowers the upper lids
    (in the face's colour m), slant tilts them (anger > 0, sadness < 0)."""
    out = []
    for cx, lk, ld in ((64 - dx, look, lid), (64 + dx, look2 or look, lid if lid2 is None else lid2)):
        out.append(lidded(art, cx, y, rx, ry, lk, ld, slant, m) if ld or slant else eye_real(art, cx, y, rx, ry, look=lk))
    return out


def brows(art, y=34, dx=20, w=20, tilt=0, bend=-2, t=4.6):
    """A pair of brows; tilt > 0 lifts the inner ends (worry, sadness), tilt < 0 lowers them (anger)."""
    l0, l1 = (64 - dx - w / 2, y + tilt * .5), (64 - dx + w / 2, y - tilt * .5)
    return [brow(art, l0[0], l0[1], l1[0], l1[1], t, bend), brow(art, 128 - l1[0], l1[1], 128 - l0[0], l0[1], t, bend)]


# ---------------------------------------------------------------- mouths

def mouth_rim(art, pts, k=1.06, op=.55):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    rim = [(cx + (x - cx) * k, cy + (y - cy) * (k + .02) + .8) for x, y in pts]
    return path(poly_d(rim), art.lin([(0, FACE['deep'], op * .45), (.6, FACE['deep'], op), (1, '#c0620e', op * 1.3)]))


@marked('mouth')
def mouth_hole(art, pts, rim=True):
    """The dark inside of an open mouth of any outline."""
    out = [mouth_rim(art, pts)] if rim else []
    out.append(path(poly_d(pts), art.lin([(0, MOUTH_IN[0]), (.55, MOUTH_IN[1]), (1, '#5a160c')])))
    return out


@marked('tongue')
def tongue_in(art, pts, cx, cy, rx, ry):
    """A tongue lying at the bottom of an open mouth (clipped to it when the mouth is convex)."""
    t = clip(ellipse_pts(cx, cy, rx, ry, 36), pts)
    if len(t) < 3:
        return []
    return [path(poly_d(t), art.rad([(0, TONGUE[0]), (.5, TONGUE[1]), (1, TONGUE[2])], cx=.45, cy=.3, r=.7))]


@marked('teeth')
def teeth_band(art, pts, y0, y1, upper=True, gaps=(), gap_op=.18):
    """Teeth inside a mouth outline between y0 and y1 (upper row: white at the top; lower row: at the bottom)."""
    poly = clip(pts, [(-500, y0), (500, y0), (500, y1), (-500, y1)])
    if len(poly) < 3:
        return []
    g = art.lin([(0, '#f3eee8'), (.3, TEETH[0]), (.8, TEETH[0]), (1, TEETH[1])] if upper
                else [(0, TEETH[1]), (.3, TEETH[0]), (1, '#f6f1ea')])
    out = [path(poly_d(poly), g)]
    for x in gaps:
        g2 = clip([(x - .7, y0), (x + .7, y0), (x + .7, y1), (x - .7, y1)], pts)
        if len(g2) > 2:
            out.append(path(poly_d(g2), '#a89a8a', gap_op))
    return out


def smile_pts(x0, x1, top_y, mid_top, bot_y, n=14):
    """The outline of a wide crescent smile: the top edge from (x0, top_y) through mid_top, the bottom through bot_y."""
    cx = (x0 + x1) / 2
    top = bezier_pts((x0, top_y), (cx, 2 * mid_top - top_y), (x1, top_y), n=n)
    bot = bezier_pts((x1, top_y), (x1 - (x1 - x0) * .12, bot_y), (x0 + (x1 - x0) * .12, bot_y), (x0, top_y), n=n)
    return top[:-1] + bot[:-1]


@marked('mouth')
def o_mouth(art, cx, cy, rx, ry, tongue=True, teeth=False):
    """A round open mouth (surprise, 'oh'): lip rim, deep inside, a small tongue at the bottom."""
    pts = ellipse_pts(cx, cy, rx, ry, 36)
    out = mouth_hole(art, pts)
    if teeth:
        out += teeth_band(art, pts, cy - ry - 1, cy - ry * .55)
    if tongue:
        out += tongue_in(art, pts, cx + rx * .1, cy + ry * .8, rx * .7, ry * .45)
    return out


@marked('tongue')
def tongue_out(art, cx, top, w=13, l=20, rot=0, groove=True, root='round', under=None):
    """A tongue sticking out of the mouth: a rounded pink lobe hanging from y=top, a groove down its middle, the
    shade of the lip on its root. rot turns it around its root. root='straight' cuts the root flat, for a tongue
    coming out from under a line mouth (round, its top bulges above the line); 'round' for an open mouth."""
    pts = [(cx - w, top), (cx - w * 1.02, top + l * .5), (cx - w * .7, top + l * .9), (cx, top + l), (cx + w * .7, top + l * .9),
           (cx + w * 1.02, top + l * .5), (cx + w, top)]
    if under is not None:
        return _tongue_under(art, pts, cx, top, w, l, rot, groove, under)
    body = smooth_d(pts, closed=False, k=.9) + 'Z' if root == 'straight' else smooth_d(pts, k=.9)
    out = [path(body, art.rad([(0, '#ffb3bc'), (.45, TONGUE[1]), (1, TONGUE[2])], cx=.4, cy=.35, r=.75)),
           path(smooth_d([(cx - w * .95, top), (cx - w * .5, top + 4), (cx + w * .5, top + 4), (cx + w * .95, top)], closed=False) + 'Z',
                '#a8304a', .4)]
    if groove:
        out.append(path(poly_d(strip_pts([(cx, top + 2), (cx + .3, top + l * .55)], 2.4, .6)), '#c23a56', .45))
    out.append(ellipse(cx - w * .42, top + l * .5, w * .22, l * .2, art.fade(WHITE, .55)))
    return [group(out, f'rotate({num(rot)} {num(cx)} {num(top)})')] if rot else out


def _tongue_under(art, pts, cx, top, w, l, rot, groove, line):
    """tongue_out for a tongue coming out from under a line mouth (`line`: the points given to ink()): the shapes are
    turned by hand and every point above the centre of the line is pushed down onto it, so the root follows the
    curve of the mouth and nothing pink shows over the line, whatever the turn."""
    a = math.radians(rot)
    ca, sa = math.cos(a), math.sin(a)
    turn = lambda p: (cx + (p[0] - cx) * ca - (p[1] - top) * sa, top + (p[0] - cx) * sa + (p[1] - top) * ca)
    curve = smooth_pts(line, 8, closed=False)

    def line_y(x):
        for (x0, y0), (x1, y1) in zip(curve, curve[1:]):
            if min(x0, x1) <= x <= max(x0, x1) and x0 != x1:
                return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
        return None

    def under_line(poly, gap=0.0):
        out = []
        for x, y in poly:
            ly = line_y(x)
            out.append((x, max(y, ly + gap)) if ly is not None else (x, y))
        return out

    def root_edge(p, q, n=14):
        return [(p[0] + (q[0] - p[0]) * i / n, p[1] + (q[1] - p[1]) * i / n) for i in range(1, n)]

    lobe = smooth_pts(pts, 8, closed=False)
    body = under_line([turn(p) for p in lobe + root_edge(pts[-1], pts[0])])
    lip = smooth_pts([(cx - w * .95, top), (cx - w * .5, top + 4), (cx + w * .5, top + 4), (cx + w * .95, top)], 8, closed=False)
    lip = under_line([turn(p) for p in lip + root_edge((cx + w * .95, top), (cx - w * .95, top))])
    out = [path(poly_d(body), art.rad([(0, '#ffb3bc'), (.45, TONGUE[1]), (1, TONGUE[2])], cx=.4, cy=.35, r=.75)),
           path(poly_d(lip), '#a8304a', .4)]
    if groove:
        g0, g1 = turn((cx, top + 2)), turn((cx + .3, top + l * .55))
        ly = line_y(g0[0])
        if ly is not None and g0[1] < ly + 2:
            g0 = (g0[0], ly + 2)
        out.append(path(poly_d(strip_pts([g0, g1], 2.4, .6)), '#c23a56', .45))
    hx, hy = turn((cx - w * .42, top + l * .5))
    out.append(group([ellipse(hx, hy, w * .22, l * .2, art.fade(WHITE, .55))], f'rotate({num(rot)} {num(hx)} {num(hy)})') if rot
               else ellipse(hx, hy, w * .22, l * .2, art.fade(WHITE, .55)))
    return out


@marked('mouth')
def kiss_lips(art, cx=66, cy=86, s=1.0, heart=False):
    """Puckered lips seen from the front: a small '3' of two soft lobes (the lips pushed forward), a rosy tint."""
    S = lambda pts: [(cx + x * s, cy + y * s) for x, y in pts]
    out = [ellipse(cx + 1, cy, 9 * s, 12 * s, art.fade('#e86a50', .35))]
    out += ink(art, S([(-5, -11), (3, -9.5), (4, -4), (-2, 0), (4, 4), (3, 9.5), (-5, 11)]), 5.6 * s, .5, k=6)
    return out


@marked('sweat')
def drop_sweat(art, cx, cy, s=11, rot=-15):
    """A big cool drop of sweat on the forehead."""
    return tear3d(art, cx, cy, s, rot)


@marked('tear')
def tear_line(art, x, y0, y1, w=6):
    """A tear running down the cheek: a narrow glassy trail ending in a round drop."""
    pts = [(x - w * .22, y0), (x + w * .22, y0), (x + w * .45, y1 - w * .8), (x - w * .45, y1 - w * .8)]
    return [path(smooth_d(pts, k=.6), art.lin([(0, '#8fd4ff', .6), (1, '#3aa3ec', .9)])),
            tear3d(art, x, y1, w * 1.05, 0)]


# ---------------------------------------------------------------- small symbols

def mini_heart(art, cx, cy, s, rot=0, m=RED):
    return heart3d(art, cx, cy, s, m, rot=rot)


@marked('sparkle')
def sparkle4(art, x, y, s, color='#ffe25a', op=1.0):
    """A four-pointed twinkle with a soft glow."""
    pts = []
    for i in range(8):
        r = s if i % 2 == 0 else s * .26
        pts.append(polar(x, y, r, i * 45 - 90))
    return [circle(x, y, s * .9, art.fade(color, .35 * op)), path(smooth_d(pts, k=.35), art.rad([(0, WHITE), (.5, lighter(color, .4)), (1, color)]), op)]


# ---------------------------------------------------------------- clouds, puffs, motion

CLOUD = dict(hi='#ffffff', light='#ffffff', base='#f4f7fb', shade='#d9e3ef', deep='#b9c8da', bounce='#cfdbe8')


def puff_pts(cx, cy, rx, ry, bumps=7, depth=.16, phase=0, flat_bottom=0.0, n=8):
    """The outline of a cloud or a puff of smoke: an ellipse whose edge swells into round bumps (ONE outline, so the
    cloud is one soft solid, not balls glued together). flat_bottom flattens the lower edge (0..1)."""
    pts = []
    total = bumps * n
    for i in range(total):
        t = 2 * math.pi * i / total
        k = abs(math.sin(bumps * t / 2 + phase))
        r = 1 - depth + depth * 2 * k ** .45
        x, y = cx + rx * r * math.cos(t), cy + ry * r * math.sin(t)
        if flat_bottom and y > cy:
            y = cy + (y - cy) * (1 - flat_bottom)
        pts.append((x, y))
    return pts


@marked('puff')
def puff(art, cx, cy, rx, ry, bumps=7, depth=.16, phase=0, m=CLOUD, flat_bottom=0.0, op=1.0, gloss=True):
    pts = puff_pts(cx, cy, rx, ry, bumps, depth, phase, flat_bottom)
    s = soft(m, .2)
    stops = [(0, s['hi'], op), (.45, s['base'], op), (.85, s['shade'], op), (1, s['deep'], op)]
    out = [path(poly_d(pts), art.rad(stops, .4, .3, .75))]
    if gloss:
        out.append(glass(art, pts, '#ffffff', hl=.35, dots=0, edge=.3))
    return out


@marked('lines')
def motion_arcs(art, cx, cy, r, a0, a1, n=2, gap=7, w=4, color='#c98a1e', op=.75):
    """Curved motion lines beside a shaking thing (arcs concentric with it)."""
    out = []
    for i in range(n):
        rr = r + i * gap
        pts = [polar(cx, cy, rr, a0 + (a1 - a0) * j / 10) for j in range(11)]
        out += ink(art, pts, w * (1 - i * .25), .3, 0, (lighter(color, .2), color))
    return out


def echo(art, dx, dy, op=.28):
    """A faint ghost of the face beside it (it is moving fast)."""
    return circle(64 + dx, 64 + dy, 58, art.rad([(0, FACE['light'], op), (.85, FACE['base'], op), (1, FACE['shade'], op * .6)]))


def nose_bump(art, cx, cy, w=7, op=.35):
    """A hint of a nose (only where a face needs one: Pinocchio, steam): a soft light above a soft shade."""
    return [ellipse(cx + 1, cy + 2.5, w, w * .6, art.fade(FACE['deep'], op)), ellipse(cx - 1, cy - 1, w * .7, w * .5, art.fade(WHITE, op))]


def frown_pts(cx, top, bottom, half, n=14):
    """The outline of an open mouth turned down: an arch on top, a flatter lower lip."""
    l, r = cx - half, cx + half
    arch = bezier_pts((l, bottom), (l + half * .1, top), (r - half * .1, top), (r, bottom), n=n)
    low = bezier_pts((r, bottom), (cx + half * .4, bottom + (bottom - top) * .12), (cx - half * .4, bottom + (bottom - top) * .12), (l, bottom), n=8)
    return arch[:-1] + low[:-1]


@marked('mouth')
def frown_mouth(art, cx, top, bottom, half, teeth=False, tongue=True):
    pts = frown_pts(cx, top, bottom, half)
    out = mouth_hole(art, pts)
    if teeth:
        out += teeth_band(art, pts, top - 2, top + (bottom - top) * .3)
    if tongue:
        out += tongue_in(art, pts, cx, bottom + 2, half * .6, (bottom - top) * .4)
    return out


@marked('eye')
def wet_eye(art, cx, cy, rx, ry, look=(0, 0), well=.5):
    """A big pleading eye brimming with tears: the sample eye with a larger iris, a line of water along the lower
    lid and an extra sparkle."""
    out = eye_real(art, cx, cy, rx, ry, look=look, iris_r=rx * .92)
    sclera = ellipse_pts(cx, cy, rx, ry, 40)
    water = clip(ellipse_pts(cx, cy + ry * (1.25 - well * .5), rx * 1.2, ry * .62, 36), sclera)
    if len(water) > 2:
        out.append(path(poly_d(water), art.lin([(0, '#bfe9ff', .15), (.6, '#6cc4f5', .55), (1, '#2d8fe0', .75)])))
    out += [glint(cx - rx * .05 + look[0], cy + ry * .22, rx * .2, .9), glint(cx + rx * .4 + look[0], cy - ry * .2, rx * .12, .85)]
    out.append(path(poly_d(strip_pts(ellipse_pts(cx, cy + 1, rx * .95, ry * .95, 10, a0=30, a1=150), 1.6, .6)), WHITE, .7))
    return out


def fear_wash(art, end=76, op=.95, color='#3f7cf2'):
    """Fear draining the colour from the forehead: a blue fading out downwards that keeps the sphere's roundness: a
    deeper blue crescent along the top rim (tapering to nothing at its ends, so there is no edge), and the face's glass
    highlight laid again on top."""
    k = end / 128
    # blue over yellow at half strength turns olive: the blue lightens to a pale sky tone as it fades, and the last
    # stretch is a pale warm cream, so the blend passes through light colours only
    out = [circle(64, 64, 58, art.lin([(0, color, op), (k * .45, color, op * .9), (k * .66, '#9cc0f6', .85),
                                       (k * .82, '#f2f2e4', .6), (k, '#fff6c8', 0)]))]
    outer = ellipse_pts(64, 64, 58, 58, 40, a0=180, a1=360)
    inner = [(x, y + 22) for x, y in ellipse_pts(64, 64, 58, 58, 40, a0=360, a1=180)]
    cres = clip(outer + inner, circle_pts(64, 64, 57.8, 72))
    out.append(path(poly_d(cres), art.rad([(0, '#1a3aa0', 0), (.78, '#1a3aa0', 0), (.93, '#1a3aa0', .28), (1, '#1a3aa0', .45)],
                                          64, 64, 58, user=True)))
    disc = circle_pts(64, 64, 58, 72)
    out.append(glass(art, disc, '#cfe2ff', element=lambda f: circle(64, 64, 58, f), hl=.7, edge=0, dot_at=(-.25, -.36)))
    return out


@marked('sweat')
def bold_drop(art, cx, cy, s, rot=0):
    """A drop of sweat that must read on a blue (or pale) ground, as a glass bead: a soft shadow cast on the face, a
    deep blue body (dark at its edge away from the light), a thin bright rim on the lit side only, the bright
    refraction at the bottom and a sharp highlight. (bold_drop_v1, the drop inside a full white rim, read flat.)"""
    t = f'translate({num(cx)} {num(cy)}) rotate({num(rot)})'
    fill = art.rad([(0, '#e8f7ff'), (.28, '#74c2fa'), (.62, '#2c82e4'), (.88, '#1652bc'), (1, '#0b3888')], cx=.36, cy=.58, r=.66)
    shadow = group([path(DROP_D, '#0a2c6a', .3)], f'translate({num(cx + s * .1)} {num(cy + s * .13)}) rotate({num(rot)}) scale({num(s * 1.02)})')
    return [shadow, group([group([path(DROP_D, '#f2fbff', .9)], f'scale({num(s * 1.06)})'),
                           group([path(DROP_D, fill), ellipse(.1, .56, .34, .24, art.fade('#ffffff', .6)),
                                  ellipse(-.24, .04, .12, .3, WHITE, .95, 15), ellipse(-.06, -.32, .05, .07, WHITE, .8)],
                                 f'translate({num(s * .035)} {num(s * .04)}) scale({num(s)})')], t)]


def bold_drop_v1(art, cx, cy, s, rot=0):
    """Rejected 2026-12-10 (read flat, like a sticker): a deeper blue drop inside a thin white rim."""
    t = f'translate({num(cx)} {num(cy)}) rotate({num(rot)})'
    fill = art.rad([(0, '#d4f0ff'), (.35, '#4aa8f4'), (.8, '#1a62cc'), (1, '#0e449a')], cx=.4, cy=.62, r=.6)
    return [group([group([path(DROP_D, WHITE)], f'translate(0 .02) scale({num(s * 1.2)})'),
                   group([path(DROP_D, fill), ellipse(.08, .55, .35, .25, art.fade('#ffffff', .55)),
                          ellipse(-.25, .05, .12, .3, WHITE, .9, 15)], f'scale({num(s)})')], t)]
