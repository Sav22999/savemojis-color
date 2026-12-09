"""SavEmojis Color 3D (B) — people: whole figures in poses (walking, running, kneeling, sports…).

A pose is a skeleton: the neck and the pelvis (the torso's axis), the elbows, wrists, knees, ankles and toes, and which
side is near the viewer. The body is built the way the hands are (STYLE3D.md): the torso, the arms and the legs are
unioned into ONE silhouette with soft fillets at every join (`_people_kit.outline`), filled with the skin; the clothes
are regions of that same silhouette (the top over the torso and the sleeves, the bottoms over the pelvis and the
legs), each with ONE volume gradient. A limb in front of the body is carved inside the solid with a soft cast shadow
along its edge, the far limbs are a tone deeper: no separately outlined tubes glued together.
The head is the people engine's head (`_people_engine.head`), scaled down, turned towards where the figure goes.
"""

import functools
import math

from sets3d._people_kit import *  # noqa: F401,F403
from sets3d._people_kit import _px
from sets3d._people_engine import Who, head, cloth, skin, mouth, neck

EPS = .7                     # outline simplification of figure parts (units)
HEAD_S = .5                  # the head of a figure is the bust head scaled down


def V(a, b):
    return b[0] - a[0], b[1] - a[1]


def unit(v):
    L = math.hypot(*v) or 1
    return v[0] / L, v[1] / L


def add(p, v, k=1.0):
    return p[0] + v[0] * k, p[1] + v[1] * k


def perp(v):
    return -v[1], v[0]


def R(p):
    return (round(p[0], 1), round(p[1], 1))


class Pose:
    """A skeleton. Points are (x, y) on the 128 grid. Limbs: arms [(shoulder side, elbow, wrist, hand kind)],
    legs [(hip side, knee, ankle, toe point)]; side -1 = the viewer's left, +1 = right. near: the side in front."""

    def __init__(self, neck, pelvis, arms, legs, head=None, tilt=0, turn=0, near=1, sw=11, ww=8, hw=9.5,
                 chest=0.0, belly=0.0):
        self.neck, self.pelvis = neck, pelvis
        self.arms, self.legs = arms, legs
        ax = unit(V(neck, pelvis))
        self.ax = ax
        self.pp = perp(ax)                            # points to the figure's right on screen when upright: (-ay, ax)
        if self.pp[0] < 0:
            self.pp = (-self.pp[0], -self.pp[1])
        self.head_given = head is not None
        self.head = head or add(neck, ax, -14)
        self.tilt, self.turn, self.near = tilt, turn, near
        self.sw, self.ww, self.hw = sw, ww, hw
        self.chest, self.belly = chest, belly

    def shoulder(self, s):
        return add(add(self.neck, self.pp, s * (self.sw - 3.2)), self.ax, 3.2)

    def hip(self, s):
        # the thigh's outer edge on the line of the hip (no bulge under the hip)
        return add(add(self.pelvis, self.pp, s * max(2.6, self.hw - THIGH + .8)), self.ax, -1)

    def torso_anchors(self, top_only=False):
        n, p, ax, pp = self.neck, self.pelvis, self.ax, self.pp
        L = math.hypot(*V(n, p))
        mid = add(n, ax, L * .55)
        f = self.turn          # a turned torso: the chest (front) side bulges a little
        cl = self.chest if f < 0 else 0
        cr = self.chest if f > 0 else 0
        bl = self.belly if f < 0 else 0
        br = self.belly if f > 0 else 0
        sw, ww, hw = self.sw, self.ww, self.hw

        def T(a, b):
            return add(add(n, ax, a), pp, b)
        # rounded shoulders sloping from the neck, the chest, a gentle waist, the hips: a soft tapering torso
        pts = [T(-1.5, -4.2), T(.6, -(sw - 4.5)), T(2.2, -(sw - 1.6)), T(5.2, -sw), T(10, -(sw - .8)),
               T(L * .42, -(ww + 1.6 + cl)), T(L * .7, -(ww + .4 + bl)), T(L - 1, -hw), T(L + 3.5, -hw * .85), T(L + 5, 0),
               T(L + 3.5, hw * .85), T(L - 1, hw), T(L * .7, ww + .4 + br), T(L * .42, ww + 1.6 + cr), T(10, sw - .8),
               T(5.2, sw), T(2.2, sw - 1.6), T(.6, sw - 4.5), T(-1.5, 4.2)]
        return [R(q) for q in pts]


# limb radii (units): kept for the props that size themselves on them
UPPER, FORE, WRIST = 5.2, 4.0, 2.8
THIGH, KNEE, ANKLE = 7.4, 4.6, 3.3
# organic limbs (`_people_kit.limb_samples`): the radius at the joints and the swell of each segment
ARM_W = (5.2, 3.7, 2.8)                   # shoulder (the rounded deltoid cap), elbow, wrist
ARM_B = ((.7, .4), (.65, .3))             # the upper arm, the forearm (fuller near the elbow)
LEG_W = (7.4, 4.6, 3.3)                   # hip, knee, ankle
LEG_B = ((.5, .4), (.95, .32))            # the thigh, the calf


def _scaled(ws, r):
    return tuple(round(w * r, 2) for w in ws)


def arm_shapes(pose, arm, r=1.0):
    s, el, wr = arm[0], arm[1], arm[2]
    sh = pose.shoulder(s)
    return [('limb', (R(sh), R(el), R(wr)), _scaled(ARM_W, r), ARM_B)]


def sleeve_shapes(pose, arm, r=1.06, k=.8):
    """A long sleeve: the arm in the shirt's fabric down to just above the wrist (a little fuller than the arm)."""
    s, el, wr = arm[0], arm[1], arm[2]
    sh = pose.shoulder(s)
    end = lerp(el, wr, k)
    w_end = ARM_W[1] + (ARM_W[2] - ARM_W[1]) * k
    return [('limb', (R(sh), R(el), R(end)), _scaled((ARM_W[0], ARM_W[1], w_end + .25), r), ARM_B)]


def upper_arm_shapes(pose, arm, r=1.0, k=.55):
    s, el, wr = arm[0], arm[1], arm[2]
    sh = pose.shoulder(s)
    mid = lerp(sh, el, min(1.0, k + .45))
    return [('limb', (R(sh), R(mid)), _scaled((ARM_W[0] * 1.08, ARM_W[1] * 1.2 + .3), r), ((.6, .45),))]


def leg_shapes(pose, leg, r=1.0):
    s, kn, an = leg[0], leg[1], leg[2]
    hp = pose.hip(s)
    return [('limb', (R(hp), R(kn), R(an)), _scaled(LEG_W, r), LEG_B)]


def thigh_shapes(pose, leg, r=1.0, k=.85):
    s, kn = leg[0], leg[1]
    hp = pose.hip(s)
    return [('limb', (R(hp), R(lerp(hp, kn, k))), _scaled((LEG_W[0] * 1.06, LEG_W[1] * 1.25), r), ((.5, .4),))]


@functools.lru_cache(maxsize=512)
def skin_regions(all_shapes, covered, hands):
    """The bare skin of a figure: its silhouette minus what the garments cover, the hands always kept."""
    m = raster(all_shapes, 1.1)
    cov = cv2.bitwise_and(raster(covered, 0), cv2.bitwise_not(raster(hands, 0))) if hands else raster(covered, 0)
    m = cv2.bitwise_and(m, cv2.bitwise_not(cov))
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    return tuple((tuple(o), tuple(tuple(h) for h in hs)) for o, hs in trace(m, EPS))


def arm_marks(art, joints, widths, bulges, torso_pts, color, op=.42, w=1.7, elbow=True, t0=.22, t1=None):
    """The carved shading that makes an arm read against the body it lies on, without an outline: a soft fold along
    the arm's inner edge wherever it touches the torso (from the armpit down), and a small fold inside the elbow's
    bend."""
    samp = limb_samples(joints, widths, bulges, with_t=True)
    poly = np.array(torso_pts, np.float32).reshape(-1, 1, 2)
    cx = sum(p[0] for p in torso_pts) / len(torso_pts)
    cy = sum(p[1] for p in torso_pts) / len(torso_pts)
    t1 = len(joints) - 1.15 if t1 is None else t1
    out, run = [], []
    for k in range(1, len(samp) - 1):
        (x, y), r, t = samp[k]
        (xa, ya), (xb, yb) = samp[k - 1][0], samp[k + 1][0]
        dx, dy = xb - xa, yb - ya
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        if (cx - x) * nx + (cy - y) * ny < 0:
            nx, ny = -nx, -ny
        touch = cv2.pointPolygonTest(poly, (float(x + nx * (r + 1.8)), float(y + ny * (r + 1.8))), True) > -1.2
        if t0 <= t <= t1 and touch:
            run.append((x + nx * (r - .7), y + ny * (r - .7)))
        elif run:
            if len(run) > 6:
                out += pcrease(art, run[::max(1, len(run) // 6)] + [run[-1]], w, color, op)
            run = []
    if len(run) > 6:
        out += pcrease(art, run[::max(1, len(run) // 6)] + [run[-1]], w, color, op)
    if elbow and len(joints) == 3:
        a, b, c = joints
        cr = (b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0])
        u1, u2 = unit(V(a, b)), unit(V(b, c))
        bend = math.degrees(math.acos(max(-1, min(1, u1[0] * u2[0] + u1[1] * u2[1]))))
        if 18 < bend < 120:
            # the concave side of the bend: where the two segments' directions turn to
            nb = unit((u2[0] - u1[0], u2[1] - u1[1]))
            r = widths[1]
            k = 1.1 if bend < 70 else .75
            pts = [add(add(b, u1, -r * k), nb, r * .4), add(b, nb, r * (.55 if bend < 70 else .5)), add(add(b, u2, r * k), nb, r * .4)]
            out += pcrease(art, pts, w * .9, color, op * .9)
    return out


def _carve(art, shape_regions, inside_mask_shapes, color, op=.32, w=2.6, off=1.0):
    """Soft cast shadow along the outline of a part where it lies inside another (a limb in front of the body)."""
    out = []
    inner = raster(inside_mask_shapes, 1.2)
    inner = cv2.erode(inner, np.ones((int(1.5 * RS), int(1.5 * RS)), np.uint8))
    for outer, _ in shape_regions:
        pts = list(outer)
        cx = sum(p[0] for p in pts) / len(pts)
        cy = sum(p[1] for p in pts) / len(pts)
        flags = []
        for x, y in pts:
            px, py = _px((x, y))
            flags.append(0 <= px < SIZE and 0 <= py < SIZE and inner[py, px] > 0)
        n = len(pts)
        if all(flags) or not any(flags):
            runs = [list(range(n))] if all(flags) else []
        else:
            start = flags.index(False)
            runs, cur = [], []
            for j in range(n):
                i = (start + j) % n
                if flags[i]:
                    cur.append(i)
                elif cur:
                    runs.append(cur)
                    cur = []
            if cur:
                runs.append(cur)
        for run in runs:
            seq = [pts[i] for i in run]
            # push outwards (away from the part's centre): the shadow falls on what is behind
            seq = [(x + (x - cx) / (math.hypot(x - cx, y - cy) or 1) * off + .6, y + (y - cy) / (math.hypot(x - cx, y - cy) or 1) * off + .9)
                   for x, y in seq]
            # chunks of about 18 units
            acc, chunk = 0, [seq[0]]
            for a, b in zip(seq, seq[1:]):
                acc += math.hypot(b[0] - a[0], b[1] - a[1])
                chunk.append(b)
                if acc > 18:
                    if len(chunk) >= 2:
                        out += pcrease(art, chunk if len(chunk) > 2 else chunk, w, color, op, soft=True)
                    chunk, acc = [b], 0
            if len(chunk) >= 2 and acc > 3:
                out += pcrease(art, chunk, w, color, op, soft=True)
    return out


def hand_pts(wr, el, kind='open', size=1.0):
    """The outline of a small figure hand at the end of a forearm: a soft mitten (fingers together, the thumb a small
    bump) or a fist, flowing out of the wrist."""
    d = unit(V(el, wr))
    n = perp(d)
    L = 8.4 * size
    W = 4.0 * size

    def P(a, b):
        return wr[0] + d[0] * a + n[0] * b, wr[1] + d[1] * a + n[1] * b
    if kind == 'fist':
        pts = [P(-2.5, -W * .7), P(L * .3, -W * 1.12), P(L * .72, -W * .9), P(L * .84, 0), P(L * .7, W * 1.0),
               P(L * .3, W * 1.12), P(-2.5, W * .7)]
    else:
        pts = [P(-2.5, -W * .7), P(L * .45, -W * 1.02), P(L * .9, -W * .62), P(L * 1.04, 0), P(L * .9, W * .58),
               P(L * .55, W * .86), P(L * .42, W * 1.42), P(L * .16, W * 1.18), P(-2.5, W * .7)]
    return [R(p) for p in pts], P, L, W


def hand_detail(art, m, wr, el, kind='open', size=1.0):
    """The small marks that make a merged hand read: the thumb's cleft, the knuckles of a fist."""
    _, P, L, W = hand_pts(wr, el, kind, size)
    c = m['deep']
    if kind == 'fist':
        return pcrease(art, [P(L * .5, -W * .8), P(L * .62, 0), P(L * .52, W * .7)], .9 * size, c, .4, soft=False)
    return pcrease(art, [P(L * .14, W * .62), P(L * .4, W * .66), P(L * .58, W * .5)], .9 * size, c, .4, soft=False)


def hand_shape(art, m, wr, el, kind='open', size=1.0, rich=False):
    """A small separate hand (figure scale) where it cannot join an arm (a hand resting on a knee): one solid."""
    pts = hand_pts(wr, el, kind, size)[0]
    return vol(art, pts, m, lighter(m['light'], .3), .38, .3, .85, edge=.35, hl=0) + hand_detail(art, m, wr, el, kind, size)


def shoe_shape(art, an, toe, color='#3a3f4c', size=1.0, sole='#2a2d36'):
    """A shoe: the heel under the ankle, the toe pointing to `toe`; one rounded volume and a thin sole."""
    d = unit(V(an, toe))
    n = perp(d)
    if n[1] < 0:
        n = (-n[0], -n[1])                     # n points down (to the sole)
    L = math.hypot(*V(an, toe)) * size
    H = 3.9 * size

    def P(a, b):
        return an[0] + d[0] * a + n[0] * b, an[1] + d[1] * a + n[1] * b
    pts = [P(-2.6, -H * .6), P(L * .3, -H * .9), P(L * .75, -H * .35), P(L + 1.2, H * .35), P(L + .6, H * 1.05),
           P(L * .4, H * 1.15), P(-2.8, H * 1.05), P(-3.6, H * .2)]
    c = cloth(color)
    out = vol(art, pts, c, lighter(c['base'], .4), .35, .25, .85, edge=.3, hl=.25)
    out += pcrease(art, [P(-2.6, H * .95), P(L * .4, H * 1.0), P(L + .2, H * .85)], 1.4, sole, .55, soft=False)
    return out


HEAD_TOP = 60     # the hair's top above the head frame's (64, 56), in head units


def figure(art, who, pose, top='#2fb59a', bottom='#4e77b8', shoes='#3a3f4c', sleeves='long', legs='long',
           face='smile', hands=None, behind=(), front=(), skirt=None, head_extra=(), on_head=(), lean=True,
           top_extra=(), bottom_extra=(), hide_far_hand=False, collar=None, belt=None, head_s=None, fit=True, bottom_hl=.2):
    """A whole figure. sleeves 'long' / 'short' / 'none'; legs 'long' / 'shorts' / 'bare' (a skirt or a dress covers
    them: skirt = (colour, length 0..1) drawn from the waist)."""
    m = who.m
    out = list(behind)
    torso = ('spoly', tuple(pose.torso_anchors()))
    arm_s = [arm_shapes(pose, a) for a in pose.arms]
    leg_s = [leg_shapes(pose, l_) for l_ in pose.legs]
    hide = lambda a: hide_far_hand and a[0] != pose.near
    hand_k = [(a, a[3] if len(a) > 3 else 'open') for a in pose.arms]
    hand_s = {id(a): ('spoly', tuple(hand_pts(a[2], a[1], k)[0])) for a, k in hand_k if k != 'none' and not hide(a)}
    near_arms = [a for a in pose.arms if a[0] == pose.near or len(a) > 4 and a[4] == 'front' or abs(pose.turn) < .3]
    near_hands = tuple(hand_s[id(a)] for a in near_arms if id(a) in hand_s)
    limbs = tuple([torso] + [s_ for a in arm_s for s_ in a] + [s_ for l_ in leg_s for s_ in l_])
    all_shapes = limbs + tuple(hand_s.values())
    tm = cloth(top)
    bm = cloth(bottom)
    hs = head_s or HEAD_S
    if not pose.head_given:
        # the head sits on the neck: the head frame's chin-neck point (64, 90) on the figure's neck
        pose.head = add(pose.neck, pose.ax, -33 * hs)

    # the head: back hair behind everything
    who.hat = hat_profile(on_head) if on_head else None
    with lod(.5):
        back, hd = head(art, who, face, lean=lean, extra_face=head_extra,
                        turn=getattr(pose, 'hturn', pose.turn * .55))
    who.hat = None
    hx, hy = pose.head
    turn = pose.turn

    def place(parts):
        if not parts:
            return []
        t = f'translate({num(hx)} {num(hy)})'
        if pose.tilt:
            t += f' rotate({num(pose.tilt)})'
        t += f' scale({num(hs)}) translate(-64 -56)'
        return [group(parts, t)]
    out += mark('head', place(back))

    # the skin: ONE silhouette of the torso, the organic limbs and the hands (a hand flows out of its wrist); the
    # clothes are regions of that same silhouette laid over it
    pel = ('spoly', tuple(R(p) for p in _pelvis_anchors(pose)))
    if legs == 'long':
        bshapes = [pel] + [s_ for l_ in leg_s for s_ in l_]
    elif legs == 'shorts':
        bshapes = [pel] + [s_ for l_ in pose.legs for s_ in thigh_shapes(pose, l_, k=.55)]
    else:
        bshapes = [pel]
    if sleeves == 'long':
        sl_shapes = [s_ for a in pose.arms for s_ in sleeve_shapes(pose, a)]
    elif sleeves == 'short':
        sl_shapes = [s_ for a in pose.arms for s_ in upper_arm_shapes(pose, a)]
    else:
        sl_shapes = []
    # the skin only where no garment covers it (a hand in front of the clothes stays): nothing of it can peep out
    # along the edges of the clothes
    sil = skin_regions(all_shapes, tuple([torso] + bshapes + sl_shapes), tuple(hand_s.values()))
    for reg in sil:
        out += vol(art, list(reg[0]), m, lighter(m['light'], .3), .4, .25, .9, edge=.35, hl=0,
                   holes=[list(h) for h in reg[1]], bs=True)
    breg = outline_ops(tuple(bshapes), near_hands, limbs, 1.1, EPS, grow=1.0)
    for reg in breg:
        out += vol(art, list(reg[0]), bm, lighter(bm['base'], .4), .38, .2, .95, edge=.3, hl=bottom_hl,
                   holes=[list(h) for h in reg[1]], bs=True)
    # carving between the legs: the near leg's edge casts a soft shadow on the far one
    nl = [l_ for l_ in pose.legs if l_[0] == pose.near]
    fl = [l_ for l_ in pose.legs if l_[0] != pose.near]
    leg_col = bm['deep'] if legs == 'long' else m['deep']
    if nl and fl:
        near_reg = outline(tuple(leg_shapes(pose, nl[0])), 1.1, EPS)
        out += _carve(art, near_reg, tuple(leg_shapes(pose, fl[0])), leg_col, .3, 2.4)
    out += list(bottom_extra)
    # the skirt or dress
    if skirt:
        out += skirt_shape(art, pose, skirt)
    # the neck, under the collar
    out += place(neck(art, who))
    # top: torso + sleeves, the same fabric from the shoulder cap to the cuff
    tshapes = [torso] + sl_shapes
    treg = outline_ops(tuple(tshapes), near_hands, limbs, 1.1, EPS, grow=1.0)
    for reg in treg:
        out += vol(art, list(reg[0]), tm, lighter(tm['base'], .4), .36, .15, .95, edge=.35, hl=.3,
                   holes=[list(h) for h in reg[1]], bs=True)
    # carving: a near arm (and its hand) in front of the torso casts a soft shadow on it
    for a in near_arms:
        if abs(pose.turn) < .3 and not (len(a) > 4 and a[4] == 'front'):
            continue               # seen from the front an arm lies beside the torso: arm_marks below
        a_shapes = tuple(arm_shapes(pose, a)) + ((hand_s[id(a)],) if id(a) in hand_s else ())
        a_reg = outline(a_shapes, 1.1, EPS)
        out += _carve(art, a_reg, (torso,), deeper(tm['base'], .45), .3, 2.6)
    # the far arm's sleeve a tone deeper where it shows beside the torso
    fa = [a for a in pose.arms if a not in near_arms]
    for a in fa:
        sl = tuple(sleeve_shapes(pose, a) if sleeves == 'long' else upper_arm_shapes(pose, a) if sleeves == 'short' else ())
        if sl:
            far = outline_ops(sl, (torso,), limbs, 1.1, EPS, 0)
            out += regions_paths(far, deeper(tm['base'], .35), .22)
    # every arm reads against the body: a soft fold along its inner edge where it touches the torso, one in the elbow
    t_pts = smooth_pts(list(torso[1]), 4)
    for a in pose.arms:
        if hide(a) and len(a) > 3 and a[3] == 'none':
            continue
        sh = pose.shoulder(a[0])
        col = deeper(tm['base'], .5) if sleeves != 'none' else m['deep']
        out += arm_marks(art, (R(sh), R(a[1]), R(a[2])), ARM_W, ARM_B, t_pts, col, .4, 1.6,
                         t1=1.6 if sleeves == 'long' else .9)
    if belt:
        out += belt_shape(art, pose, belt)
    out += list(top_extra)
    if collar:
        out += collar_shape(art, pose, collar)
    # the hands' marks (the thumb's cleft, a fist's knuckles) and the shoes
    for a, k in hand_k:
        if id(a) in hand_s:
            out += hand_detail(art, m, a[2], a[1], k)
    for l_ in pose.legs:
        if shoes and len(l_) > 3 and l_[3]:
            out += shoe_shape(art, l_[2], l_[3], shoes)
    # the neck and the head
    out += mark('head', place(hd + list(on_head)))
    out += mark('front', list(front))
    if fit:
        # with the emoji's big head the figure may reach over the top: scale it down about its feet (on the ground)
        tops = [pose.head[1] - HEAD_TOP * hs] + [a[2][1] - 8 for a in pose.arms]
        feet = [l_[2] for l_ in pose.legs] + [l_[3] for l_ in pose.legs if len(l_) > 3 and l_[3]]
        G = max(p[1] for p in feet) + 3
        top = min(tops)
        if top < 2.5 and G > top + 20:
            k = (G - 2.5) / (G - top)
            fx = sum(p[0] for p in feet) / len(feet)
            out = [group(out, f'translate({num(round(fx * (1 - k), 2))} {num(round(G * (1 - k), 2))}) scale({num(round(k, 3))})')]
    return out


def _pelvis_anchors(pose):
    p, ax, pp = pose.pelvis, pose.ax, pose.pp
    return [add(add(p, ax, -6.5), pp, -pose.ww - .5), add(add(p, ax, -1), pp, -pose.hw - .3), add(add(p, ax, 3.5), pp, -pose.hw * .8),
            add(add(p, ax, 5), pp, 0), add(add(p, ax, 3.5), pp, pose.hw * .8), add(add(p, ax, -1), pp, pose.hw + .3),
            add(add(p, ax, -6.5), pp, pose.ww + .5)]


def skirt_shape(art, pose, skirt):
    color, length = skirt[0], skirt[1]
    flare = skirt[2] if len(skirt) > 2 else 1.0
    p, ax, pp = pose.pelvis, pose.ax, pose.pp
    top = -7
    bot = 6 + 26 * length
    w0, w1 = pose.ww + 1, pose.hw + 4 + 9 * length * flare
    pts = [add(add(p, ax, top), pp, -w0), add(add(p, ax, bot * .45), pp, -(w0 + w1) / 2 - 1.5),
           add(add(p, ax, bot), pp, -w1), add(add(p, ax, bot + 1.5), pp, -w1 * .4), add(add(p, ax, bot + 2), pp, 0),
           add(add(p, ax, bot + 1.5), pp, w1 * .4),
           add(add(p, ax, bot), pp, w1), add(add(p, ax, bot * .45), pp, (w0 + w1) / 2 + 1.5), add(add(p, ax, top), pp, w0)]
    c = cloth(color)
    out = vol(art, pts, c, lighter(c['base'], .4), .36, .2, .95, edge=.35, hl=.25)
    for k in (-.45, .1, .55):
        out += pcrease(art, [add(add(p, ax, bot * .25), pp, k * w0), add(add(p, ax, bot - 1), pp, k * w1 * 1.1)], 1.6,
                       deeper(c['base'], .35), .3)
    return out


def belt_shape(art, pose, color):
    p, ax, pp = pose.pelvis, pose.ax, pose.pp
    pts = [add(add(p, ax, -7.8), pp, -pose.ww - 1), add(add(p, ax, -7.8), pp, pose.ww + 1),
           add(add(p, ax, -5), pp, pose.ww + 1.2), add(add(p, ax, -5), pp, -pose.ww - 1.2)]
    return [path(pd(pts), color)]


def collar_shape(art, pose, color):
    n, ax, pp = pose.neck, pose.ax, pose.pp
    c = cloth(color)
    pts = [add(add(n, ax, -1), pp, -5), add(add(n, ax, 4), pp, -3), add(n, ax, 6.5), add(add(n, ax, 4), pp, 3),
           add(add(n, ax, -1), pp, 5), add(add(n, ax, 1), pp, 0)]
    return [path(cd(pts, k=.8), art.ball(c, .4, .3, .9))]


def ground_shadow(art, cx=64, cy=122, rx=30, ry=3.6, op=.22):
    return contact_shadow(art, cx, cy, rx, ry, op)
