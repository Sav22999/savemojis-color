"""SavEmojis Color 3D (B) — the people engine: heads, faces, hair, beards and busts.

Every person of the set is built here, on the geometry of the approved 🧑 and 👩‍💻 (tools/sets3d/_hands3d.py:
`person()`, `woman_technologist()`, `face_person()`, `neck_and_shirt()`): the same head, features, neck and shirt, with
parameters:

- `Who(tone, gender, age, hair, color, beard, glasses)`: tone '' (the default yellow) or a Fitzpatrick code point,
  gender 'n' (person) / 'm' / 'w', age 'baby' / 'child' / 'adult' / 'older', a hairstyle of HAIRSTYLES, a hair colour of
  HAIRS (None: natural for the tone);
- `head(art, who, face=...)` → (behind, front): the back hair (drawn behind the body) and the head with its face, the
  front hair and the beard; `face` is an expression of FACES;
- `body(art, who, cloth, kind)`: neck, shoulders and arms as one continuous shape (the approved crew-neck shirt and its
  variants);
- `bust(art, who, ...)`: the whole bust, with slots for things behind, over the body, on the head and in front.

Hair is ONE or two flowing masses (back and front) with one gradient each, a parting, a few flow lines and one or two
light locks (B's level of detail); women keep the low hairline (STYLE3D.md).
"""

import math

from sets3d._people_kit import *  # noqa: F401,F403
from sets3d._hands3d import HAIR as HAIR_BROWN, WOMAN_HAIR_OUTER, WOMAN_HAIR

TONES = ('1f3fb', '1f3fc', '1f3fd', '1f3fe', '1f3ff')

# ---------------------------------------------------------------- colours

HAIRS = {
    'brown': HAIR_BROWN,
    'dark': dict(hi='#8a6a52', light='#5e4230', base='#3e2a1c', shade='#2a1c12', deep='#160d07', bounce='#352214'),
    'black': dict(hi='#6e6670', light='#47404a', base='#2c2628', shade='#1c1718', deep='#0c0909', bounce='#262022'),
    'blond': dict(hi='#fff6c8', light='#fbe39a', base='#efc766', shade='#d6a142', deep='#a8721f', bounce='#dcaa4c'),
    'red': dict(hi='#ffbe94', light='#f48e52', base='#dc6430', shade='#b8481e', deep='#842e0e', bounce='#c8542a'),
    'white': dict(hi='#ffffff', light='#f6f8fb', base='#e0e5ed', shade='#b8c1cf', deep='#7f8a9e', bounce='#c4ccd9'),
    'grey': dict(hi='#f2f2f2', light='#d6d9de', base='#b4b9c2', shade='#90969f', deep='#686e78', bounce='#a0a6ae'),
}


def natural_hair(tone):
    return {'': 'brown', '1f3fb': 'brown', '1f3fc': 'brown', '1f3fd': 'dark', '1f3fe': 'dark', '1f3ff': 'black'}[tone]


def skin(tone):
    return skin_ramp(tone)


def cloth(color):
    """A fabric ramp from one colour (or a ready ramp). A white fabric gets a cool grey shade side and edge, so it
    keeps its outline on a white background."""
    if isinstance(color, dict):
        return color
    r = ramp(color)
    c = color.lstrip('#')
    if len(c) == 6 and min(int(c[i:i + 2], 16) for i in (0, 2, 4)) > 228:
        r = dict(r, shade=mix(r['shade'], '#aab6c8', .55), deep='#8290a6', bounce=mix(r['bounce'], '#c2ccda', .55))
    return r


CLOTH = dict(teal='#2fb59a', blue='#4a86e6', purple='#9a6be0', red='#ec4a5c', pink='#e8577a', white='#f4f6f9',
             black='#3a3f4c', navy='#2f4b86', green='#4fb24a', orange='#ff8a2b', grey='#98a2b0', brown='#a46e3e',
             yellow='#ffcf3a', denim='#4e77b8', tan='#d8a868', gold='#ffc83a', sky='#7cc6f2', lilac='#c49bf0',
             darkgreen='#3d8a4a', maroon='#a83a4a')
GENDER_CLOTH = {'n': '#2fb59a', 'm': '#4a86e6', 'w': '#e8577a'}


class Who:
    """Who is drawn: tone, gender, age, hairstyle and colour, beard, glasses."""

    def __init__(self, tone='', gender='n', age='adult', hair=None, color=None, beard=False, glasses=False,
                 lashes=None):
        self.tone, self.gender, self.age = tone, gender, age
        self.m = skin(tone)
        self.hair = hair if hair is not None else default_style(gender, age)
        self.color = color or natural_hair(tone)
        self.hm = HAIRS[self.color] if isinstance(self.color, str) else self.color
        self.beard, self.glasses = beard, glasses
        self.lashes = False if lashes is None else lashes

    def copy(self, **kw):
        w = Who(self.tone, self.gender, self.age, self.hair, self.color, self.beard, self.glasses, self.lashes)
        for k, v in kw.items():
            setattr(w, k, v)
        if 'color' in kw:
            w.hm = HAIRS[w.color] if isinstance(w.color, str) else w.color
        if 'tone' in kw:
            w.m = skin(w.tone)
        return w


def default_style(gender, age):
    if age == 'baby':
        return 'baby'
    if age == 'child':
        return {'n': 'kid', 'm': 'boy', 'w': 'girl'}[gender]
    if age == 'older':
        return {'n': 'older', 'm': 'old_m', 'w': 'old_w'}[gender]
    return {'n': 'person', 'm': 'man', 'w': 'wb'}[gender]


def ink(who):
    """Brows and lashes: from the hair colour (the approved brown for the default)."""
    if who.color == 'brown':
        return '#5a3418'
    if who.color in ('white', 'grey'):
        return '#8c8a8e' if who.tone in ('', '1f3fb', '1f3fc') else '#5a5458'
    return mix(who.hm['deep'], who.hm['shade'], .25)


def lip_ink(m):
    return '#6e3a16' if m is SKIN else mix(deeper(m['deep'], .5), '#5a1a14', .35)


def eye_fill(art):
    return art.rad([(0, '#6b4424'), (.55, '#3b2210'), (1, '#140a04')], .42, .6, .6)


# ---------------------------------------------------------------- heads

HEADS = {
    'adult': [(64, 22), (82, 26), (92, 40), (93, 56), (89, 70), (81, 81), (72, 87.5), (64, 89), (56, 87.5), (47, 81),
              (39, 70), (35, 56), (36, 40), (46, 26)],
    'child': [(64, 24), (82, 27.5), (92.5, 41), (94, 57), (91, 71), (83, 82), (73, 88), (64, 89.5), (55, 88), (45, 82),
              (37, 71), (34, 57), (35.5, 41), (46, 27.5)],
    'baby': [(64, 21), (84, 25), (96, 40), (98.5, 58), (95, 75), (85, 87), (74, 92.5), (64, 93.5), (54, 92.5), (43, 87),
             (33, 75), (29.5, 58), (32, 40), (44, 25)],
}
# feature layout per age: eyes (left x, right x, y, rx, ry), brow y, nose y, mouth (y, half width), blush (dx, y)
LAYOUT = {
    'adult': dict(ex=(52.5, 75.5), ey=59, erx=3.6, ery=4.6, by=49, ny=69, my=75.5, mw=8, bl=(46, 82, 71)),
    'child': dict(ex=(52, 76), ey=61, erx=4, ery=5, by=51.5, ny=70.5, my=77, mw=7, bl=(45, 83, 72.5)),
    'baby': dict(ex=(51, 77), ey=63, erx=4.4, ery=5.4, by=None, ny=72, my=80, mw=6, bl=(43, 85, 75)),
}
LAYOUT['older'] = LAYOUT['adult']


def head_pts(age):
    return HEADS.get(age, HEADS['adult'])


def ears(art, who, lean=False, only=(-1, 1), dx=0):
    m = who.m
    out = []
    shift = 3.5 if who.age == 'baby' else (1 if who.age == 'child' else 0)
    for s in only:
        cx = 64 + s * shift + dx
        ear = [(cx + s * 28, 52), (cx + s * 34, 49), (cx + s * 37, 56), (cx + s * 35, 66), (cx + s * 30, 71), (cx + s * 27, 66)]
        if who.age == 'baby':
            ear = [(x, y + 4) for x, y in ear]
        out.append(path(cd(ear), art.ball(m, .3, .3, .85)))
        if not lean:
            dy = 4 if who.age == 'baby' else 0
            out += pcrease(art, [(cx + s * 33, 54 + dy), (cx + s * 34.5, 60 + dy), (cx + s * 32, 66 + dy)], 1.6, m['deep'], .45)
    return out


def skull(art, who, lean=False):
    """The head shape with its gradient and glass (no features)."""
    m = who.m
    return vol(art, head_pts(who.age), m, lighter(m['light'], .3), .42, .32, .78, edge=.45)


def eyes(art, who, kind='open', L=None, dx=0, lean=False, look=(0, 0)):
    L = L or LAYOUT[who.age]
    m = who.m
    out = []
    ey = L['ey']
    for i, x in enumerate(L['ex']):
        k0 = len(out)
        x += dx
        if kind == 'open':
            rx, ry = L['erx'], L['ery']
            out.append(ellipse(x + .4, ey + 1, rx + 1.4, ry + 1, art.fade(m['deep'], .3)))
            out.append(ellipse(x + look[0], ey + look[1], rx, ry, eye_fill(art)))
            out.append(glint(x + look[0] - rx * .3, ey + look[1] - ry * .39, rx * .39))
            if not lean and LOD[0] >= 1:
                out.append(glint(x + look[0] + rx * .33, ey + look[1] + ry * .35, rx * .17, .7))
            if who.lashes and who.age in ('adult', 'older'):
                s = -1 if i == 0 else 1
                out.append(path(cd([(x + s * (rx - .4), ey - ry * .55), (x + s * (rx + 2.6), ey - ry * 1.05),
                                    (x + s * (rx + 1.2), ey - ry * .2)]), '#2a160a'))
        elif kind in ('closed', 'happy'):
            # closed: relaxed lids (a soft downward arc with the lashes at the ends); happy: a laughing ∩
            w = L['erx'] + 2.4
            if kind == 'closed':
                pts = [(x - w, ey - .5), (x, ey + 2.6), (x + w, ey - .5)]
            else:
                pts = [(x - w, ey + 1.6), (x, ey - 2.6), (x + w, ey + 1.6)]
            out += pcrease(art, pts, 2.6, '#3b2210', .9, soft=False)
        elif kind == 'wide':
            rx, ry = L['erx'] * 1.1, L['ery'] * 1.15
            out.append(ellipse(x + .4, ey + 1, rx + 1.4, ry + 1, art.fade(m['deep'], .3)))
            out.append(ellipse(x, ey, rx, ry, eye_fill(art)))
            out.append(glint(x - rx * .3, ey - ry * .39, rx * .39))
        out[k0:] = mark('eye', out[k0:], cx=x, cy=ey)
    return out


def brows(art, who, kind='calm', L=None, dx=0):
    L = L or LAYOUT[who.age]
    if L['by'] is None and kind == 'calm':
        return []
    by = L['by'] if L['by'] is not None else 52
    c = ink(who)
    w = 2.4 if who.age in ('adult', 'older') else 2.0
    l, r = L['ex']
    l, r = l + dx, r + dx
    shapes = {
        'calm': ([(l - 5.5, by + 1), (l - .5, by - 1), (l + 5.5, by + .5)], [(r - 5.5, by + .5), (r + .5, by - 1), (r + 5.5, by + 1)]),
        'frown': ([(l - 5.5, by - 1), (l, by - .3), (l + 5.5, by + 2.6)], [(r - 5.5, by + 2.6), (r, by - .3), (r + 5.5, by - 1)]),
        'sad': ([(l - 5.5, by + 2), (l, by - .2), (l + 5.5, by - 1.6)], [(r - 5.5, by - 1.6), (r, by - .2), (r + 5.5, by + 2)]),
        'up': ([(l - 5.5, by - 1), (l - .5, by - 3.5), (l + 5.5, by - 1.5)], [(r - 5.5, by - 1.5), (r + .5, by - 3.5), (r + 5.5, by - 1)]),
    }
    a, b = shapes[kind]
    return mark('brow', pcrease(art, a, w, c, .8, soft=False) + pcrease(art, b, w, c, .8, soft=False))


def mouth(art, who, kind='smile', L=None, dx=0, lean=False):
    L = L or LAYOUT[who.age]
    m = who.m
    y, hw = L['my'], L['mw']
    cx = 64 + dx
    li = lip_ink(m)
    out = []
    if kind == 'smile':
        out += pcrease(art, [(cx - hw, y), (cx, y + 4), (cx + hw, y)], 2.6, li, .9, soft=False)
        if not lean:
            out.append(spec(art, cx, y + 7, hw * .5, 1.4, 0, .35))
    elif kind == 'small':
        out += pcrease(art, [(cx - hw * .7, y + .5), (cx, y + 3), (cx + hw * .7, y + .5)], 2.4, li, .9, soft=False)
    elif kind == 'flat':
        out += pcrease(art, [(cx - hw * .75, y + 2.4), (cx, y + 2), (cx + hw * .75, y + 2.6)], 2.4, li, .85, soft=False)
    elif kind == 'frown':
        out += pcrease(art, [(cx - hw * .8, y + 4.4), (cx, y + 1.4), (cx + hw * .8, y + 4.4)], 2.6, li, .9, soft=False)
    elif kind == 'frown_deep':
        # dejected: a wide mouth with its corners pulled well down
        out += pcrease(art, [(cx - hw * 1.05, y + 6), (cx - hw * .5, y + 2.4), (cx, y + 1.6), (cx + hw * .5, y + 2.4),
                             (cx + hw * 1.05, y + 6)], 2.7, li, .9, soft=False)
    elif kind == 'sulk':
        # a sulky pout: a small tight mouth turned down, the lower lip pushed out a little, the cheeks puffed
        out += pcrease(art, [(cx - hw * .5, y + 4.6), (cx, y + 2.6), (cx + hw * .5, y + 4.6)], 2.6, li, .9, soft=False)
        out += pcrease(art, [(cx - 2.8, y + 7), (cx, y + 7.8), (cx + 2.8, y + 7)], 1.5, m['deep'], .5, soft=False)
        for bx in L['bl'][:2]:
            out.append(spec(art, bx + dx + (2 if bx < 64 else -2), L['bl'][2] - 1.5, 4.4, 2.6, 0, .4))
    elif kind == 'pout':
        # pursed lips pushed out: a small rounded mouth, a darker centre line, a light on the lower lip
        lip = mix(m['shade'], '#d0505a', .45) if m is not SKIN else '#e8704a'
        out.append(ellipse(cx + .3, y + 4.4, 5.6, 3.8, art.fade(m['deep'], .35)))
        out.append(path(cd([(cx - 4.6, y + 3), (cx, y + .6), (cx + 4.6, y + 3), (cx + 3.4, y + 6.4), (cx, y + 7.4),
                            (cx - 3.4, y + 6.4)]), art.ball(ramp(lip), .4, .3, .8)))
        out += pcrease(art, [(cx - 3.2, y + 3.6), (cx, y + 3.2), (cx + 3.2, y + 3.6)], 1.3, li, .8, soft=False)
        out.append(spec(art, cx - .6, y + 5.4, 2, 1, 0, .5))
    elif kind in ('open', 'grin'):
        # an open smile: a D shape, the teeth at the top, the tongue below
        h = 8 if kind == 'grin' else 6.5
        top = y - .5
        pts = [(cx - hw - .5, top), (cx, top + .8), (cx + hw + .5, top), (cx + hw * .6, top + h * .75), (cx, top + h),
               (cx - hw * .6, top + h * .75)]
        d = cd(pts, k=.9)
        out.append(path(d, art.lin([(0, MOUTH_IN[0]), (1, MOUTH_IN[1])])))
        out.append(path(cd([(cx - hw + .5, top + .4), (cx, top + 1.1), (cx + hw - .5, top + .4), (cx + hw * .5, top + 2.6),
                            (cx, top + 2.9), (cx - hw * .5, top + 2.6)], k=.9), '#ffffff', .95))
        out.append(ellipse(cx, top + h * .78, hw * .5, h * .22, '#f2647a'))
    elif kind == 'kiss':
        lip = mix(m['shade'], '#d0505a', .4) if m is not SKIN else '#e8704a'
        out.append(path(cd([(cx - 3.4, y + 2.2), (cx, y + .6), (cx + 3.4, y + 2.2), (cx + 2.6, y + 5.2), (cx, y + 6),
                            (cx - 2.6, y + 5.2)]), art.ball(ramp(lip), .4, .3, .8)))
        out += pcrease(art, [(cx - 2.4, y + 3.2), (cx + 2.4, y + 3.2)], 1.1, li, .8, soft=False)
    elif kind == 'o':
        out.append(ellipse(cx, y + 3.6, 3.4, 4.2, art.lin([(0, MOUTH_IN[0]), (1, MOUTH_IN[1])])))
    return mark('mouth', out)


def nose(art, who, L=None, dx=0, lean=False):
    L = L or LAYOUT[who.age]
    m = who.m
    y = L['ny']
    cx = 64 + dx
    if who.age == 'baby':
        return [spec(art, cx - 1, y - 1, 2.2, 1.5, 0, .45), ellipse(cx + .5, y + 1, 3, 1.6, art.fade(m['deep'], .3))]
    out = pcrease(art, [(cx - 3, y), (cx, y + 1.5), (cx + 3, y)], 1.6, m['deep'], .5)
    if not lean:
        out.append(spec(art, cx - 1, y - 3, 2.4, 1.6, 0, .45))
    return out


def blush(art, who, L=None, dx=0, op=None):
    L = L or LAYOUT[who.age]
    m = who.m
    if op is None:
        op = {'': .4, '1f3fb': .32, '1f3fc': .28, '1f3fd': .2, '1f3fe': .14, '1f3ff': .1}[who.tone]
    col = BLUSH if who.tone in ('', '1f3fb', '1f3fc') else '#e0506a'
    rx = 6 if who.age == 'adult' else 7
    return [ellipse(L['bl'][0] + dx, L['bl'][2], rx, 3.6, art.fade(col, op)),
            ellipse(L['bl'][1] + dx, L['bl'][2], rx, 3.6, art.fade(col, op))]


def wrinkles(art, who):
    """Older faces: soft smile lines and a faint crease under the eyes (few, soft)."""
    c = who.m['deep']
    return (pcrease(art, [(48, 70), (50, 76), (54, 80)], 1.6, c, .35) + pcrease(art, [(80, 70), (78, 76), (74, 80)], 1.6, c, .35)
            + pcrease(art, [(48, 65.5), (52.5, 66.6), (57, 65.5)], 1.2, c, .3) + pcrease(art, [(71, 65.5), (75.5, 66.6), (80, 65.5)], 1.2, c, .3))


FACES = {
    # expression: (eyes, brows, mouth)
    'smile': ('open', 'calm', 'smile'),
    'small': ('open', 'calm', 'small'),
    'happy': ('happy', 'calm', 'open'),
    'joy': ('open', 'up', 'open'),
    'frown': ('open', 'frown', 'frown'),
    'pout': ('open', 'frown', 'pout'),
    'dejected': ('open', 'sad', 'frown_deep'),
    'sulk': ('open', 'frown', 'sulk'),
    'sad': ('open', 'sad', 'frown'),
    'serene': ('closed', 'calm', 'small'),
    'sleep': ('closed', 'calm', 'o'),
    'kiss': ('closed', 'calm', 'kiss'),
    'flat': ('open', 'calm', 'flat'),
    'focus': ('open', 'frown', 'flat'),
    'wow': ('wide', 'up', 'o'),
    'grin': ('open', 'calm', 'grin'),
}


def features(art, who, face='smile', dx=0, lean=False, look=(0, 0), skip=()):
    e, b, mo = FACES[face] if isinstance(face, str) else face
    out = []
    if 'eyes' not in skip:
        out += eyes(art, who, e, dx=dx, lean=lean, look=look)
    if 'brows' not in skip:
        out += brows(art, who, b, dx=dx)
    out += nose(art, who, dx=dx, lean=lean)
    if 'blush' not in skip:
        out += blush(art, who, dx=dx)
    if who.age == 'older' and not lean:
        out += wrinkles(art, who)
    if 'mouth' not in skip:
        out += mouth(art, who, mo, dx=dx, lean=lean)
    return out


# ---------------------------------------------------------------- hair

def under_hat(who, pts, m=2.5):
    """Hair under a hat: nothing of it rises above the hat's top line (who.hat, from hat_profile); it shows only below
    the brim, at the sides and at the back."""
    f = getattr(who, 'hat', None)
    if not f:
        return list(pts)
    return [(x, max(y, f(x) + m)) for x, y in pts]


def hair_mass(art, who, anchors, light=(.4, .22), hl=.3, edge=.4, k=1.0, glass_on=True, holes=()):
    anchors = under_hat(who, anchors)
    return vol(art, anchors, who.hm, lighter(who.hm['light'], .35), light[0], light[1], .85, edge=edge if glass_on else 0,
               hl=hl if glass_on else 0, k=k, holes=holes)


def locks(art, who, flows=(), lights=(), parting=None):
    hm = who.hm
    out = []
    if parting:
        out += pcrease(art, parting, 2.6, hm['deep'], .7)
    f = getattr(who, 'hat', None)

    def hidden(pts):
        return f is not None and any(y < f(x) + 3 for x, y in pts)
    for pts, w in flows:
        if not hidden(pts):
            out += pcrease(art, pts, w, hm['deep'], .5)
    lc = '#e8b888' if who.color == 'brown' else lighter(hm['light'], .5)
    for pts, w in lights:
        if not hidden(pts):
            out += pcrease(art, pts, w, lc, .35, soft=False)
    return out


PERSON_BACK = [(34, 60), (31, 42), (38, 26), (52, 16), (68, 14), (84, 18), (95, 31), (97, 47), (94, 62), (88, 46), (64, 38),
               (40, 46)]
PERSON_FRONT = [(35, 63), (33, 47), (36, 32), (44, 22), (55, 15.5), (69, 13), (84, 17), (94, 28), (97, 44), (94.5, 60),
                (92, 65), (89.5, 53), (87, 43), (80, 40), (73, 44.5), (67, 37.5), (59, 39), (52.5, 45), (50, 35),
                (45.5, 38.5), (41, 47), (38.5, 56)]
WOMAN_BACK = [(30, 52), (29, 30), (40, 14), (64, 7.5), (88, 14), (99, 30), (98, 52), (100, 74), (104, 94), (98, 104),
              (90, 98), (78, 104), (50, 104), (38, 98), (30, 104), (24, 94), (28, 74)]
MAN_FRONT = [(37.5, 57), (35, 49), (34, 39), (37, 29), (44, 20.5), (54, 14.5), (66, 12), (79, 14), (89, 21), (94.5, 32),
             (95.5, 44), (93, 56), (91, 50), (89, 43.5), (84.5, 39.5), (78.5, 38.5), (73, 41.5), (68, 36.5), (61, 37.5),
             (55, 41.5), (52.5, 34.5), (48, 36.5), (43, 42), (40, 50)]
# 🧑: medium, tousled, over the ears to the jaw; the tips of the locks make a soft uneven edge
PERSON_MID_BACK = [(31, 50), (30, 30), (41, 14), (64, 8), (87, 14), (98, 30), (98, 50), (100, 70), (98, 78.3), (88, 81.1), (64, 82.5),
                   (40, 81.1), (30, 78.3), (28, 70)]
PERSON_MID_OUTER = [(33, 76.9), (29, 79.7), (28.5, 71.3), (26.5, 60), (27, 44), (32, 29), (42, 17), (55, 10.5), (69, 9.5), (82, 13),
                    (92, 21.5), (99, 34), (101.5, 50), (101, 66), (99, 74.1), (101, 80.4), (94, 77.6)]
PERSON_MID_INNER = [(91.5, 78.3), (92.5, 69.9), (92, 58), (89.5, 48), (86, 51.5), (83, 44), (77, 41.5), (74, 46), (70, 39.5), (63, 37),
                    (58, 39.5), (55, 33.5), (50, 31), (46.5, 34), (42.5, 41), (39.5, 51), (38, 63), (37.5, 72), (38.5, 78.3),
                    (35, 81.1)]
BOB_OUTER = [(33, 84), (29.5, 70), (28, 54), (30, 37), (38, 22), (51, 12.5), (64, 10), (78, 12), (90.5, 21), (98.5, 37),
             (100, 54), (98.5, 70), (95, 84), (90, 87)]
BOB_INNER = [(92, 80), (92, 68), (91.5, 54), (89, 45.5), (83, 40.5), (75, 37.5), (66, 35.5), (58, 33.5), (52.5, 30.5), (50, 26.5),
             (46.5, 32), (41.5, 41), (38, 53), (36.5, 68), (37, 80), (36, 87)]


def _woman(style):
    s = WOMAN_HAIR[style]
    return dict(back=WOMAN_BACK, front=WOMAN_HAIR_OUTER + s['inner'], flows=s['flows'], lights=s['lights'])


def _curly_mass(cx, cy, rx, ry, n, r, a0=180, a1=360, jitter=.0):
    """('ell', ...) lumps along an elliptic arc: the scalloped edge of curly hair."""
    out = []
    for i in range(n):
        a = math.radians(a0 + (a1 - a0) * i / (n - 1))
        rr = r * (1 + jitter * math.sin(i * 2.3))
        out.append(('ell', cx + rx * math.cos(a), cy + ry * math.sin(a), rr, rr * .92, 0))
    return out


def curly_shapes(kind):
    if kind == 'man':        # short curls hugging the skull
        lumps = _curly_mass(64, 42, 28.5, 25, 11, 7.2, 172, 368, .08)
        return tuple(lumps + [('ell', 64, 34, 29, 19, 0)]), 6
    if kind == 'person':     # medium curls to the cheeks
        lumps = _curly_mass(64, 46, 31.5, 31, 13, 8, 150, 390, .1)
        return tuple(lumps + [('ell', 64, 38, 31, 22, 0)]), 6.5
    # woman: a big cloud of curls down to the shoulders
    lumps = _curly_mass(64, 52, 38, 44, 17, 9.5, 110, 430, .1)
    return tuple(lumps + [('ell', 64, 46, 36, 34, 0)]), 7


def curly_hair(art, who, kind):
    """Curly hair (🦱): ONE scalloped mass (the curls are lumps of its own outline), the face cut out of it with a low,
    curly hairline; inside, a few soft curl shades and lights."""
    shapes, r = curly_shapes(kind)
    hm = who.hm
    # the back mass: the whole cloud
    back = biggest(outline(shapes, 1.0, .35))
    # the front: the cloud minus the face below the curly hairline
    if kind == 'man':
        face_cut = (('spoly', ((38, 90), (37, 52), (41, 42), (50, 37.5), (58, 39), (64, 36.5), (70, 39), (78, 37.5), (87, 42),
                               (91, 52), (90, 90))),)
    elif kind == 'person':
        face_cut = (('spoly', ((40, 96), (38, 60), (41, 46), (49, 39), (57, 41), (64, 38), (71, 41), (79, 39), (87, 46),
                               (90, 60), (88, 96))),)
    else:
        face_cut = (('spoly', ((40, 100), (37.5, 62), (40, 46), (48, 37.5), (56, 39.5), (64, 36), (72, 39.5), (80, 37.5),
                               (88, 46), (90.5, 62), (88, 100))),)
    front_regs = outline_ops(shapes, face_cut, (), 1.0, .35, .6)
    tint = lighter(hm['light'], .35)
    out_back = vol(art, list(back[0]), hm, tint, .4, .25, .85, edge=.3, hl=0, bs=True) if kind != 'man' else []
    out_front = []
    fr = biggest(front_regs)
    for reg in front_regs:
        out_front += vol(art, list(reg[0]), hm, tint, .4, .22, .85, edge=.35, hl=.35 if reg is fr else 0,
                         holes=[list(h) for h in reg[1]], bs=True)
    # curl shading: under a few of the lumps a soft curved shade (the lump's lower edge, lit from above), on their tops
    # a faint light; all with the same orientation (the light comes from one side), only on the upper hair
    if kind == 'man':
        spots = [(46, 26), (60, 20), (74, 21), (86, 30), (54, 31), (70, 31)]
    elif kind == 'person':
        spots = [(44, 28), (58, 19), (73, 20), (87, 30), (37, 47), (92, 47), (52, 31), (68, 31)]
    else:
        spots = [(42, 24), (56, 15), (71, 15), (85, 22), (34, 42), (95, 42), (31, 62), (98, 62), (50, 28), (66, 27), (80, 30)]
    sh = deeper(hm['deep'], .1)
    lc = lighter(hm['light'], .5) if who.color != 'brown' else '#e8b888'
    for x, y in spots:
        tilt = (x - 64) * .06
        out_front += pcrease(art, [(x - r * .55, y + tilt * -1), (x, y + r * .42), (x + r * .55, y + tilt)], r * .26, sh, .3,
                             soft=False)
        out_front += pcrease(art, [(x - r * .4, y - r * .32), (x - r * .05, y - r * .5), (x + r * .3, y - r * .38)], r * .18, lc,
                             .28, soft=False)
    return out_back, out_front


def hair(art, who, hat=None):
    """(back, front) layers of the hairstyle `who.hair`. hat: 'cap' etc. trims what a hat hides (the hat itself is
    drawn by the caller)."""
    st = who.hair
    hm = who.hm
    if st in (None, 'none', 'bald'):
        return [], ([spec(art, 54, 30, 9, 5, -20, .4)] if st == 'bald' else [])
    if st == 'person':
        # 🧑's own cut (not the man's crop, not the woman's long hair): medium length, soft and tousled, over the ears
        # down to the jaw, a fringe swept from a left parting across the forehead to the right, with a low hairline
        back = hair_mass(art, who, PERSON_MID_BACK, light=(.35, .2), hl=0, edge=.35)
        front = hair_mass(art, who, PERSON_MID_OUTER + PERSON_MID_INNER)
        front += locks(art, who, [([(50, 18), (62, 22), (76, 30), (86, 42)], 1.8), ([(44, 22), (35, 38), (31, 58), (32, 76)], 1.6),
                                  ([(80, 18), (92, 32), (96, 52), (96, 72)], 1.6), ([(60, 30), (68, 36), (74, 42)], 1.3)],
                       [([(52, 14), (66, 15), (80, 21)], 2.2)], parting=[(47, 14), (46, 21), (47, 28)])
        return back, front
    if st == 'man':
        front = hair_mass(art, who, MAN_FRONT)
        front += locks(art, who, [([(56, 18), (69, 20), (82, 26), (90, 36)], 1.7), ([(58, 27), (66, 31), (72, 38)], 1.4)],
                       [([(58, 16), (71, 16.5), (83, 21.5)], 2.1)], parting=[(52, 16), (51.5, 25), (52, 33)])
        return [], front
    if st in ('wa', 'wb', 'wc'):
        s = _woman(st[1])
        back = hair_mass(art, who, s['back'], light=(.35, .2), hl=0, edge=.35)
        front = hair_mass(art, who, s['front'])
        front += locks(art, who, s['flows'], s['lights'])
        return back, front
    if st == 'bob':
        back = hair_mass(art, who, [(31, 50), (30, 30), (41, 14), (64, 8), (87, 14), (98, 30), (97, 50), (99, 72), (98, 86),
                                    (90, 92), (64, 94), (38, 92), (30, 86), (29, 72)], light=(.35, .2), hl=0, edge=.35)
        front = hair_mass(art, who, BOB_OUTER + BOB_INNER)
        front += locks(art, who, [([(52, 16), (64, 20), (78, 28), (88, 40)], 1.8), ([(46, 20), (37, 36), (33, 60), (34, 80)], 1.6),
                                  ([(82, 18), (92, 34), (96, 58), (95, 80)], 1.6)],
                       [([(56, 13.5), (70, 15.5), (84, 23)], 2.2)])
        return back, front
    if st in ('bun', 'pony', 'old_w'):
        # hair drawn back from a low hairline (a soft centre parting), a bun on the crown or a ponytail behind
        if st == 'pony':
            tail = [(86, 26), (98, 30), (106, 44), (108, 62), (104, 80), (98, 88), (97, 74), (98, 58), (94, 44), (86, 36)]
            fl = [([(97, 36), (103, 52), (102, 72)], 1.6)]
            li = [([(94, 32), (100, 42)], 1.6)]
            if getattr(who, 'turned', 0) > .3:
                # the face turned to the right: the ponytail falls behind, on the left
                tail = [(128 - x, y) for x, y in tail]
                fl = [([(128 - x, y) for x, y in p], w) for p, w in fl]
                li = [([(128 - x, y) for x, y in p], w) for p, w in li]
            back = hair_mass(art, who, tail, light=(.3, .2), hl=.3, edge=.35)
            back += locks(art, who, fl, li)
        else:
            bx, by, br = (64, 12, 12.5) if st == 'bun' else (64, 13, 12)
            bun = [(bx - br, by + 2), (bx - br * .7, by - br * .75), (bx, by - br), (bx + br * .75, by - br * .7),
                   (bx + br, by + 1), (bx + br * .6, by + br * .8), (bx, by + br * .9), (bx - br * .6, by + br * .8)]
            back = hair_mass(art, who, bun, light=(.38, .28), hl=.35, edge=.35)
            back += locks(art, who, [([(bx - 8, by + 2), (bx - 2, by - 6), (bx + 7, by - 5)], 1.6),
                                     ([(bx - 5, by + 7), (bx + 3, by + 4), (bx + 9, by - 2)], 1.4)], [])
        front_pts = [(36.5, 66), (33.5, 54), (33.5, 40), (38, 28), (47, 19.5), (57, 15.5), (64, 14.8), (71, 15.5), (81, 19.5),
                     (90, 28), (94.5, 40), (94.5, 54), (91.5, 66), (90, 58), (88.5, 48), (84, 41), (76, 36.5), (69, 34.5),
                     (64, 31), (59, 34.5), (52, 36.5), (44, 41), (39.5, 48), (38, 58)]
        front = hair_mass(art, who, front_pts)
        front += locks(art, who, [([(62, 18), (52, 21), (42, 30), (37, 44)], 1.6), ([(66, 18), (76, 21), (86, 30), (91, 44)], 1.6),
                                  ([(63, 17), (64, 24), (63.5, 30)], 1.8)],
                       [([(55, 17.5), (46, 22), (40, 31)], 2.0), ([(73, 17.5), (82, 22)], 1.6)])
        return back, front
    if st == 'curly_m':
        return curly_hair(art, who, 'man')
    if st == 'curly_n':
        return curly_hair(art, who, 'person')
    if st == 'curly_w':
        return curly_hair(art, who, 'woman')
    if st == 'old_m':
        # bald on top, a fringe of hair over the ears and round the back
        out_b = []
        for s in (-1, 1):
            side = [(64 + s * 26, 34), (64 + s * 31, 40), (64 + s * 32, 52), (64 + s * 30.5, 62), (64 + s * 28, 60),
                    (64 + s * 27.5, 50), (64 + s * 26.5, 42)]
            out_b += hair_mass(art, who, side if s > 0 else side[::-1], light=(.4, .3), hl=.2, edge=.3)
        return [], out_b + [spec(art, 54, 30, 10, 5.5, -20, .45)]
    if st == 'older':
        back = hair_mass(art, who, PERSON_BACK, light=(.4, .25), glass_on=False)
        front = hair_mass(art, who, [(35, 60), (33, 46), (36, 32), (44, 22), (55, 16.5), (69, 14.5), (84, 18), (94, 28.5), (96.5, 44),
                                     (94, 58), (91.5, 62), (89.5, 52), (86.5, 43), (79, 38.5), (70, 37), (61, 37.5), (53, 39.5),
                                     (46, 42), (41.5, 48), (38.5, 55)])
        front += locks(art, who, [([(48, 24), (62, 21), (78, 24), (90, 34)], 1.6), ([(44, 32), (58, 29), (74, 31)], 1.4)],
                       [([(54, 18.5), (68, 18), (82, 22)], 2.0)])
        return back, front
    if st == 'boy':
        front = hair_mass(art, who, [(37.5, 58), (35, 49), (35, 38), (39, 28), (47, 20.5), (57, 16.5), (69, 16), (80, 18.5), (89, 25),
                                     (93.5, 35), (93.5, 47), (91.5, 57), (89.5, 52), (87, 46), (81, 44.5), (76, 47), (70, 44),
                                     (64, 46.5), (58, 44), (52, 47), (46, 44.5), (42, 48), (39.5, 53)])
        front += locks(art, who, [([(52, 22), (58, 31), (59, 38)], 1.6), ([(68, 21), (72, 30), (71, 37)], 1.6),
                                  ([(82, 25), (86, 34)], 1.5)], [([(56, 19), (68, 18.5), (80, 22)], 2.1)])
        return [], front
    if st == 'kid':
        back = hair_mass(art, who, [(35, 62), (32, 44), (38, 28), (52, 18), (68, 16), (84, 20), (94, 32), (96, 48), (93, 62),
                                    (88, 48), (64, 40), (40, 48)], light=(.4, .25), glass_on=False)
        front = hair_mass(art, who, [(36, 64), (34, 48), (37, 34), (45, 24), (56, 18.5), (69, 16.5), (83, 20), (92, 30), (95, 45),
                                     (93, 60), (91, 65), (89, 54), (86, 45), (79, 42), (72, 44.5), (65, 40), (58, 43), (51, 41),
                                     (45, 45), (41, 52), (38.5, 59)])
        front += locks(art, who, [([(55, 22), (60, 32), (62, 40)], 1.6), ([(72, 22), (76, 32), (78, 40)], 1.5)],
                       [([(58, 20), (70, 19.5), (82, 24)], 2.1)])
        return back, front
    if st == 'girl':
        # a centre parting with soft bangs to the side, two bunches tied low at the sides (pigtails)
        back = []
        for s in (-1, 1):
            tail = [(64 + s * 27, 54), (64 + s * 36, 52), (64 + s * 42, 60), (64 + s * 44, 74), (64 + s * 41, 88), (64 + s * 37, 94),
                    (64 + s * 34, 86), (64 + s * 33, 72), (64 + s * 30, 62)]
            back += hair_mass(art, who, tail if s > 0 else tail[::-1], light=(.4, .2), hl=.3, edge=.35)
            back += locks(art, who, [([(64 + s * 37, 60), (64 + s * 39.5, 72), (64 + s * 38, 86)], 1.5)], [])
        front = hair_mass(art, who, [(35, 62), (33.5, 47), (36.5, 33), (45, 23), (56, 17.5), (64, 16.5), (72, 17.5), (83, 23),
                                     (91.5, 33), (94.5, 47), (93, 62), (90, 56), (88, 47), (83, 41.5), (75, 39), (68, 37.5),
                                     (64, 33.5), (60, 37.5), (53, 39), (45, 41.5), (40, 47), (38, 56)])
        front += locks(art, who, [([(62, 20), (52, 24), (43, 33), (38, 46)], 1.6), ([(66, 20), (76, 24), (85, 33), (90, 46)], 1.6)],
                       [([(56, 20), (47, 25), (41, 34)], 1.9)])
        # the hair ties
        for s in (-1, 1):
            front.append(ellipse(64 + s * 34.5, 56.5, 3.6, 3.2, art.ball(ramp('#ff5e8e'), .35, .3, .8)))
        return back, front
    if st == 'baby':
        curl = [(60, 22), (58, 15), (62, 9.5), (69, 9), (72, 13), (69, 16), (66, 14.5), (64.5, 17), (65.5, 22)]
        return [], hair_mass(art, who, curl, light=(.4, .3), hl=.3, edge=.3)
    if st == 'spiky':
        front = hair_mass(art, who, [(37, 57), (34.5, 47), (31, 38), (37, 33), (33, 24), (42, 22), (42, 12), (52, 16), (57, 5),
                                     (65, 13), (73, 4), (78, 15), (88, 9), (88, 21), (97, 22), (93.5, 32), (98, 39), (94.5, 47),
                                     (92.5, 57), (90.5, 49), (88, 42), (82, 38), (74, 37), (64, 37.5), (54, 37), (46, 39), (41, 44),
                                     (39.5, 51)], k=.85)
        front += locks(art, who, [([(45, 30), (50, 22), (53, 14)], 1.5), ([(63, 30), (65, 20), (68, 12)], 1.5),
                                  ([(80, 30), (83, 22), (86, 15)], 1.5)], [([(56, 22), (60, 12)], 1.8)])
        return [], front
    if st == 'long_m':      # long hair for mages, genies, elves (shoulder length, centre parting)
        back = hair_mass(art, who, [(31, 50), (30, 30), (41, 14), (64, 9), (87, 14), (98, 30), (97, 50), (100, 76), (98, 94), (88, 96),
                                    (64, 92), (40, 96), (30, 94), (28, 76)], light=(.35, .2), hl=0, edge=.35)
        s = WOMAN_HAIR['b']
        front = hair_mass(art, who, [(35, 92), (30, 80), (28.5, 62), (30, 40), (37, 23), (50, 13), (64, 10.5), (78, 13), (91, 23),
                                     (98, 40), (99.5, 62), (98, 80), (93, 92)] + s['inner'][:-1] + [(36, 84)])
        front += locks(art, who, s['flows'], s['lights'])
        return back, front
    raise ValueError(st)


# ---------------------------------------------------------------- beard, glasses

BEARD = [(36.5, 50), (38, 62), (41.5, 74), (47, 84), (55, 92), (64, 95), (73, 92), (81, 84), (86.5, 74), (90, 62), (91.5, 50),
         (90, 52), (88, 60), (85, 68.5), (79, 72.5), (72, 71.5), (64, 70.5), (56, 71.5), (49, 72.5), (43, 68.5), (40, 60),
         (38, 52)]


def beard(art, who, kind='full'):
    """A full beard: ONE mass from the sideburns round the jaw, the moustache part of it; the mouth shows through."""
    hm = who.hm
    if kind == 'moustache':
        mo = [(51, 77), (55, 72.5), (60, 71), (64, 72.5), (68, 71), (73, 72.5), (77, 77), (71, 75.5), (64, 76), (57, 75.5)]
        return hair_mass(art, who, mo, light=(.4, .3), hl=.3, edge=.3)
    if kind == 'long':        # a long white beard (Santa, mages)
        outer = [(36.5, 50), (37, 66), (40, 84), (46, 100), (54, 112), (64, 117), (74, 112), (82, 100), (88, 84), (91, 66), (91.5, 50)]
    else:
        outer = BEARD[:11]
    inner = BEARD[11:]
    pts = outer + inner
    hole = [(57, 77.6), (64, 75.2), (71, 77.6), (68, 81.2), (64, 82.4), (60, 81.2)]
    out = hair_mass(art, who, pts, light=(.42, .3), hl=.3, edge=.35, holes=[hole])
    out += locks(art, who, [([(48, 80), (55, 88), (64, 91)], 1.6), ([(80, 80), (73, 88), (64, 91)], 1.6)] +
                 ([([(56, 96), (60, 106), (64, 113)], 1.5), ([(72, 96), (68, 106), (64, 113)], 1.5)] if kind == 'long' else []),
                 [([(43, 66), (46, 76)], 1.6)])
    # the moustache's lower edge over the lips
    out += pcrease(art, [(55, 74), (64, 73), (73, 74)], 1.4, hm['deep'], .5)
    return out


def glasses(art, who, color='#3a3f4c', y=None, lens=None):
    """Round glasses: two rims and the bridge as one ring shape (even-odd), a light glass tint and a reflection."""
    L = LAYOUT[who.age]
    y = y or L['ey']
    l, r = L['ex']
    out = []
    rx, ry = 8.4, 7.6
    d = ''
    for x in (l, r):
        d += cd(ellipse_pts(x, y, rx, ry, 16)) + cd(ellipse_pts(x, y, rx - 1.6, ry - 1.6, 16))
    out.append(path(d, color, evenodd=True))
    out.append(path(pd(strip([(l + rx - 1, y - 1.2), (64, y - 2.8), (r - rx + 1, y - 1.2)], 1.8, .1)), color))
    for x in (l, r):
        out.append(ellipse(x, y, rx - 1.6, ry - 1.6, lens or WHITE, .16 if lens is None else .85))
        out.append(path(pd([(x - 4.5, y - 1), (x - 1.5, y - 4.8), (x + .5, y - 4.8), (x - 3.5, y + 1)]), WHITE, .45))
    # the temples to the ears
    for s, x in ((-1, l), (1, r)):
        out.append(path(pd(strip([(x + s * rx, y - 1), (x + s * (rx + 6), y - 2)], 1.8, .05)), color))
    return out


# ---------------------------------------------------------------- the body of a bust

SHIRT = [(50, 88), (38, 92), (25, 98), (16, 108), (12, 120), (11, 134), (117, 134), (116, 120), (112, 108), (103, 98), (90, 92),
         (78, 88), (71, 94), (64, 96.5), (57, 94)]
NECK = [(54, 70), (55, 84), (51, 92), (64, 96), (77, 92), (73, 84), (74, 70)]


def body_pts(age='adult'):
    if age == 'child':
        return [(52, 89), (42, 92.5), (31, 98), (23, 107), (19, 119), (18, 134), (110, 134), (109, 119), (105, 107), (97, 98),
                (86, 92.5), (76, 89), (70, 94), (64, 96), (58, 94)]
    if age == 'baby':
        return [(52, 92), (42, 95), (33, 101), (27, 111), (24, 122), (23, 134), (105, 134), (104, 122), (101, 111), (95, 101),
                (86, 95), (76, 92), (70, 96), (64, 97.5), (58, 96)]
    return SHIRT


def neck(art, who):
    m = who.m
    pts = NECK if who.age != 'baby' else [(55, 80), (55.5, 88), (52, 94), (64, 98), (76, 94), (72.5, 88), (73, 80)]
    return [path(cd(pts), art.lin([(0, m['deep']), (.35, m['shade']), (1, m['base'])]))]


def body(art, who, color, kind='crew', folds=True, neck_on=True):
    """Neck, shoulders and arms as continuous curves (the approved shirt): kind 'crew' (crew neckline), 'v' (a V neck),
    'none' (just the shape: the caller adds a collar)."""
    c = cloth(color)
    col = c['base']
    pts = body_pts(who.age)
    out = neck(art, who) if neck_on else []
    out += vol(art, pts, c, lighter(col, .4), .36, .15, .95, edge=.35, hl=.3)
    sh = deeper(col, .35)
    if kind == 'crew':
        out += pcrease(art, [(48, 90), (57, 96), (64, 98.5), (71, 96), (80, 90)], 2.4, sh, .45)
    elif kind == 'v':
        out.append(path(cd([(53, 90), (64, 108), (75, 90), (70, 94), (64, 97), (58, 94)], k=.8), who.m['shade']))
        out += pcrease(art, [(52, 90), (58, 99), (64, 109), (70, 99), (76, 90)], 2.2, sh, .45)
    if folds:
        xa, xb = (30, 98) if who.age == 'adult' or who.age == 'older' else (35, 93)
        out += pcrease(art, [(xa, 104), (xa + 4, 116), (xa + 3, 128)], 2, deeper(col, .3), .3)
        out += pcrease(art, [(xb, 104), (xb - 3, 116), (xb - 2, 128)], 2, deeper(col, .3), .3)
    return out


def collar(art, color, open_v=True, y=88):
    """A shirt collar: two soft pointed flaps either side of the neck."""
    c = cloth(color)
    out = []
    for s in (-1, 1):
        flap = [(64 + s * 1, y + 10), (64 + s * 13, y - 1.5), (64 + s * 15.5, y + 1), (64 + s * 10, y + 12.5), (64 + s * 4, y + 13)]
        out.append(path(cd(flap if s > 0 else flap[::-1], k=.7), art.ball(c, .35 if s < 0 else .2, .2, .9)))
    return out


def lapels(art, jacket, shirt='#ffffff', tie=None, bow=False, y=88, deep=110):
    """The front of a jacket: the shirt's V, the lapels folded over it, an optional tie or bow tie."""
    j = cloth(jacket)
    out = [path(cd([(52, y + 1), (64, y + 6), (76, y + 1), (72.5, deep - 6), (64, deep), (55.5, deep - 6)], k=.7),
                art.ball(cloth(shirt), .4, .2, .9))]
    out += collar(art, shirt, y=y)
    if tie:
        t = cloth(tie)
        out.append(path(cd([(61, y + 12), (64, y + 10.5), (67, y + 12), (65.5, y + 15.5), (62.5, y + 15.5)], k=.7), t['shade']))
        out.append(path(cd([(62.4, y + 15), (65.6, y + 15), (68, y + 36), (64, y + 41), (60, y + 36)], k=.6),
                        art.tube(t, 0, 0, 1, 0)))
    if bow:
        b = cloth(bow if isinstance(bow, str) else '#2a2d36')
        out.append(path(cd([(64, y + 12.5), (56, y + 8.5), (54.5, y + 13), (56, y + 17.5), (64, y + 14), (72, y + 17.5),
                            (73.5, y + 13), (72, y + 8.5)], k=.8), art.ball(b, .4, .3, .9)))
        out.append(ellipse(64, y + 13.2, 2.4, 2.6, b['base']))
    for s in (-1, 1):
        lap = [(64 + s * 12, y - 1), (64 + s * 17, y + 1), (64 + s * 15, y + 9), (64 + s * 10, y + 13), (64 + s * 3.5, deep + 2),
               (64 + s * 7, y + 14), (64 + s * 8, y + 4)]
        out.append(path(cd(lap if s > 0 else lap[::-1], k=.7), art.ball(j, .3 if s < 0 else .15, .2, .95)))
        out += pcrease(art, [(64 + s * 16, y + 3), (64 + s * 10.5, y + 13), (64 + s * 5, deep)], 1.2, deeper(j['base'], .4), .4)
    return out


# ---------------------------------------------------------------- the whole bust

def head(art, who, face='smile', hat_trim=False, lean=False, face_skip=(), extra_face=(), turn=0, neck_on=False):
    """(behind, front) of a head: the back hair behind the body; the ears, the face, the beard, the front hair.
    turn (-1..1): the face turned to the viewer's left (-) or right (+): the features shift, the far ear hides."""
    who.turned = turn
    back, front = hair(art, who)
    if hat_trim:
        back = []
    out = neck(art, who) if neck_on else []
    only = (-1, 1) if abs(turn) < .3 else ((1,) if turn < 0 else (-1,))
    edx = turn * 5 if abs(turn) >= .3 else 0
    out += ears(art, who, lean or who.hair in ('wa', 'wb', 'wc', 'long_m', 'curly_w', 'curly_n', 'bob'), only, edx)
    out += skull(art, who, lean)
    out += features(art, who, face, dx=turn * 6, lean=lean, skip=face_skip)
    out += list(extra_face)
    if who.beard:
        out += beard(art, who, who.beard if isinstance(who.beard, str) else 'full')
    out += front
    if who.glasses:
        out += glasses(art, who)
    return mark('head', back), mark('head', out)


def bust(art, who, color=None, kind='crew', face='smile', behind=(), over_body=(), on_head=(), front=(), under_hair=(),
         hat_trim=False, body_parts=None, face_skip=(), extra_face=()):
    """A bust: things behind, the back hair, the body (or body_parts), over_body, the head, on_head, front."""
    color = color or GENDER_CLOTH[who.gender]
    who.hat = hat_profile(on_head) if on_head else None
    back, hd = head(art, who, face, hat_trim, face_skip=face_skip, extra_face=extra_face)
    who.hat = None
    out = list(behind) + back
    out += body_parts if body_parts is not None else body(art, who, color, kind)
    out += list(over_body)
    out += list(under_hair)
    out += hd
    out += mark('head', list(on_head))
    out += mark('front', list(front))
    return out
