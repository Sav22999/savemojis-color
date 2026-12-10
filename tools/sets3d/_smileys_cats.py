"""SavEmojis Color 3D — smileys: cat faces (😺 😸 😹 😻 😼 😽 🙀 😿 😾) and monkeys (🙈 🙉 🙊).

The cat is the approved ginger tabby of the sample (🐱: the same fur, cream muzzle, green eyes, pink nose, two
whiskers a side) redrawn as ONE solid head: the ears are part of the head's outline, the pink inside of the ears, the
cream muzzle and the stripes are soft overlays inside it. Each cat emoji only changes the eyes and the mouth (and adds
tears, hearts or paws). The monkey is one solid head too (round ears in its outline), with its bare face as a soft
overlay; its hands are built like the hands of the faces (`flat_hand`, one solid each) in a monkey's skin colour.
"""

from sets3d._smileys_kit import *  # noqa: F401,F403
from sets3d._animals3d import animal_eye
from sets3d._smileys_hands import flat_hand, hand_rim, open_hand

FUR = dict(hi='#ffd9a0', light='#ffb96a', base='#f59a3e', shade='#d97a24', deep='#a65412', bounce='#e08a34')
CREAM = '#fff4e2'
STRIPE = '#c4651a'
CAT = [(64, 113), (86, 111), (104, 99), (114, 78), (114, 58), (114, 44), (115.5, 28), (112, 12), (107, 6.5), (101, 10),
       (91, 22), (80, 31), (64, 28), (48, 31), (37, 22), (27, 10), (21, 6.5), (16, 12), (12.5, 28), (14, 44), (14, 58),
       (14, 78), (24, 99), (42, 111)]


def cat_head(art, m=FUR, wash_=None):  # wash_: a colour washing down from the forehead
    """The ginger tabby's head (ears included in its one outline), the soft pink of the ears, the stripes, the cream
    muzzle and chin."""
    pts = smooth_pts(CAT, 6)
    out = [path(smooth_d(CAT), art.ball(m, .42, .34, .8))]
    for d in (-1, 1):
        ear = [(64 + d * 24, 29), (64 + d * 33, 20), (64 + d * 41, 12), (64 + d * 44, 18), (64 + d * 46, 34), (64 + d * 38, 34)]
        tip, base = (64 + d * 43, 13), (64 + d * 36, 34)
        out.append(path(smooth_d(ear), art.lin([(0, '#f39aa8'), (.6, '#ffc6cc', .9), (1, '#ffc6cc', 0)], *tip, *base, user=True)))
    out.append(glass(art, pts, '#ffd08a', hl=.42, dots=0, edge=.4))
    soft_stripe = art.lin([(0, STRIPE, .85), (1, STRIPE, 0)])
    for x, w, l in ((64, 3.8, 15), (55, 3, 11), (73, 3, 11)):
        out.append(path(poly_d(strip_pts([(x, 30), (x, 30 + l)], w, .6)), soft_stripe))
    for d in (-1, 1):
        for dy in (0, 8):
            out.append(path(poly_d(strip_pts([(64 + d * 49, 66 + dy), (64 + d * 37, 69 + dy)], 3.4, .6)),
                            art.lin([(0, STRIPE, .8), (1, STRIPE, 0)], 0 if d < 0 else 1, 0, 1 if d < 0 else 0, 0)))
    out.append(ellipse(64, 91, 27, 20, art.rad([(0, CREAM), (.6, CREAM, .95), (1, CREAM, 0)], .5, .45, .55)))
    if wash_:
        out.append(path(smooth_d(CAT), art.lin([(0, wash_, .9), (.24, wash_, .8), (.36, '#a8c4f4', .7), (.46, '#f4eee0', .45),
                                                (.54, '#fff0d8', 0)])))
    return out


def cat_nose(art, y=79):
    return [path(smooth_d([(58, y - 1), (70, y - 1), (64, y + 6)], k=.5), art.lin([(0, '#ffa0b0'), (1, '#d9607a')])),
            ellipse(62, y + .5, 2.2, 1, WHITE, .6)]


def cat_omega(art, y=87):
    """The closed cat mouth: a little ω under the nose."""
    ink_ = art.lin([(0, '#6a3412'), (1, '#3a1a08')])
    return [path(band_d(58.5, y, 5.5, 2.6, 10, 170), ink_), path(band_d(69.5, y, 5.5, 2.6, 10, 170), ink_),
            path(poly_d([(63.1, y - 3), (64.9, y - 3), (64.9, y + 1), (63.1, y + 1)]), '#4a2410')]


def whiskers(art, y=88):
    out = []
    for s in (-1, 1):
        for a, dy in ((-5, -1), (5, 6)):
            p0, p1 = (64 + s * 27, y + dy), (64 + s * 58, y - 2 + dy + a)
            out.append(path(poly_d(strip_pts([(p0[0], p0[1] + 1.2), (p1[0], p1[1] + 1.2)], 1.6, .4)), '#8a4a14', .45))
            out.append(path(poly_d(strip_pts([p0, p1], 1.8, .5)), '#fffaf2'))
    return out


def cat_eyes(art, y=60, slit=True, r=8.6):
    iris = ('#6aa82a', '#d4f07a')
    return animal_eye(art, 44, y, r, r * 1.05, iris[0], slit=slit, iris_light=iris[1]) + \
        animal_eye(art, 84, y, r, r * 1.05, iris[0], slit=slit, iris_light=iris[1])


def cat_grin(art, top=84, bottom=104, half=17, teeth=True):
    out = mouth_open(art, top, bottom, half, curve=1.6, tongue_w=.5, teeth=False)
    if teeth:
        for x, s in ((64 - half * .6, 1), (64 + half * .6, -1)):
            out.append(path(poly_d([(x - 2.6, top + 1), (x + 2.6, top + 1), (x + .4 * s, top + 7.5)]), art.lin([(0, WHITE), (1, '#e6ddd2')])))
    return out


def fur_lids(art, y, lid=.45, slant=0.0):
    return [lidded_fur(art, 44, y, lid, slant), lidded_fur(art, 84, y, lid, slant)]


def lidded_fur(art, cx, cy, lid, slant):
    """A cat's eye with its lid lowered (in the fur colour)."""
    out = animal_eye(art, cx, cy, 8.6, 9, '#6aa82a', slit=True, iris_light='#d4f07a')
    top = cy - 9
    inner = 1 if cx < 64 else -1
    y_in = top + 18 * min(.95, lid + slant * .5)
    y_out = top + 18 * max(0, lid - slant * .5)
    xa, xb = cx - 10, cx + 10
    ya, yb = (y_out, y_in) if inner > 0 else (y_in, y_out)
    lidp = clip(ellipse_pts(cx, cy, 9.4, 9.8, 40), [(xa, top - 12), (xb, top - 12), (xb, yb), (xa, ya)])
    if len(lidp) > 2:
        out += [path(poly_d(lidp), art.lin([(0, FUR['light']), (1, FUR['base'])])),
                path(poly_d(strip_pts([(xa + 1, ya), (xb - 1, yb)], 2, 1.4)), '#7a3a0a')]
    return out


def cat_closed(art, y=60, up=True, r=10.5):
    return [closed_eye(art, 43, y, r, 7, up=up), closed_eye(art, 85, y, r, 7, up=up)]


def grinning_cat(art):
    """😺 grinning cat: bright round eyes, a wide open grin with little fangs."""
    return cat_head(art) + cat_eyes(art, 57, False, 10.4) + cat_nose(art, 76) + cat_grin(art, 83, 109, 22) + whiskers(art, 86)


def smiling_eyes_cat(art):
    """😸 grinning cat with smiling eyes: eyes squeezed into happy arcs, a big grin showing the fangs."""
    return cat_head(art) + cat_closed(art, 60) + cat_nose(art, 76) + cat_grin(art, 83, 111, 24) + whiskers(art, 86)


def joy_cat(art):
    """😹 cat with tears of joy: laughing so hard it cries: happy eyes, a wide laugh, tears flying off."""
    out = cat_head(art) + cat_closed(art, 60) + cat_nose(art, 76) + cat_grin(art, 83, 112, 24) + whiskers(art, 86)
    return out + tear3d(art, 18, 70, 15, 40) + tear3d(art, 110, 70, 15, -40)


def heart_eyes_cat(art):
    """😻 smiling cat with heart-eyes: in love: red hearts for eyes, an open happy grin."""
    out = cat_head(art) + [heart3d(art, 42, 58, 17.5, rot=-10), heart3d(art, 86, 58, 17.5, rot=10)]
    return out + cat_nose(art, 78) + cat_grin(art, 85, 106, 18) + whiskers(art, 88)


def wry_cat(art):
    """😼 cat with wry smile: smug: lids half down over a sideways look, one corner of the mouth curled up."""
    out = cat_head(art) + fur_lids(art, 60, .45, .1) + cat_nose(art, 78)
    # kept well inside the cream muzzle (the first one, ending at x 90, ran out onto the fur): a level line that curls up
    # at the right corner only. Chosen by the owner over the cat-mouth variants of wry_mouth_rejected().
    out += mark('mouth', ink(art, [(52.5, 90.6), (60, 92), (69, 91.2), (75.5, 88.6), (79.4, 84.8)], 4.8, .5, .3))
    return out + whiskers(art, 88)


def wry_mouth_rejected(art, v='B'):
    """😼's smirk, inside the cream muzzle. Archived: the first line (52,91)-(90,79), 6 wide, ran out onto the fur; the
    second, a plain line (52.5,90.6)-(79.4,84.8) 4.8 wide, stayed inside but read as a bare stroke, not a cat's mouth. Rejected 2026-12-10 (A, B, C): the owner prefers the plain line (in wry_cat)."""
    if v == 'A':  # a cat's mouth: the line down from the nose, a small flat left half, the right half curled up + dimple
        return (ink(art, [(64, 84.6), (64, 89.4)], 3.2, .8, .25, k=2) +
                ink(art, [(64, 89.2), (60.6, 91), (56.6, 90.8), (54, 89.4)], 3.6, .55, .3, k=6) +
                ink(art, [(64, 89.2), (68.6, 91), (73.6, 90), (77.4, 86.8), (78.8, 83.6)], 3.8, .5, .3, k=6) +
                ink(art, [(76.6, 82.6), (79.6, 84), (81.2, 86.4)], 2.6, .6, .2, k=4))
    if v == 'B':  # a lopsided ω: the left lobe small and low, the right lobe bigger and lifted into a smirk
        return (ink(art, [(64, 84.6), (64, 88.6)], 3.2, .8, .25, k=2) +
                ink(art, [(64, 88.4), (61.4, 91), (57.8, 91.2), (55.4, 89.6)], 3.6, .55, .3, k=6) +
                ink(art, [(64, 88.4), (67.4, 90.6), (72, 90.4), (75.8, 87.6), (77.6, 84.2)], 3.8, .5, .3, k=6))
    # C: one smooth smirk under the nose, a short line down to it, a dimple at the raised corner
    return (ink(art, [(64, 84.6), (64.4, 89.6)], 3, .8, .25, k=2) +
            ink(art, [(54.6, 90.4), (60, 91.6), (66.6, 91.2), (72.6, 89.2), (77, 85.4)], 4, .5, .3, k=6) +
            ink(art, [(75.4, 83.4), (78.4, 84.8), (79.6, 87.2)], 2.6, .6, .2, k=4))


def kissing_cat(art):
    """😽 kissing cat: eyes closed tenderly, the little mouth puckered for a kiss."""
    out = cat_head(art) + cat_closed(art, 61, False) + cat_nose(art, 78)
    out += kiss_lips(art, 64, 91, .9)
    return out + whiskers(art, 88)


PAW = [(0, 22), (-12, 18), (-15, 4), (-14, -8), (-12, -15), (-8, -19), (-4, -16), (0, -21), (4, -17), (8, -19), (12, -15),
       (14, -6), (15, 6), (12, 18)]


def paw(art, cx, cy, rot=0, s=1.0):
    """A cat's front paw raised: one furry solid with three toes on top, soft grooves between them."""
    t = f'translate({num(cx)} {num(cy)}) rotate({num(rot)}) scale({num(s)})'
    parts = [path(smooth_d([(x + 1.5, y + 2.5) for x, y in PAW]), '#a65412', .3)]
    parts += hand_rim(smooth_pts(PAW, 3), '#8a3e08', 1 / s)
    parts.append(path(smooth_d(PAW), art.ball(FUR, .4, .3, .85)))
    for x in (-5.5, 5.5):                                               # the toes: clear notches
        parts.append(path(poly_d(strip_pts([(x, -18), (x * .9, -6)], 2.6, .6)), '#8a3e08', .75))
    for x, y in ((-8.6, -13), (0, -15.4), (8.6, -13)):                 # each toe's round tip catching the light
        parts.append(ellipse(x, y, 2.6, 2, art.fade(WHITE, .5)))
    parts.append(ellipse(-4, -2, 6, 10, art.fade(WHITE, .3)))
    return [group(parts, t)]


def weary_cat(art):
    """🙀 weary cat: aghast: eyes wide with tiny pupils, the mouth open in a shocked 'oh', both paws up at the
    cheeks, the forehead gone pale."""
    out = cat_head(art, wash_='#5a8af0')
    for x in (44, 84):
        out += [ellipse(x + .5, 59, 12.5, 13.5, art.fade('#3a1a05', .3)), ellipse(x, 58, 11.6, 12.8, art.rad([(0, '#ffffff'), (1, '#e8e2d6')])),
                ellipse(x, 59, 5, 5.4, art.rad([(0, '#d4f07a'), (1, '#4a8a1a')])), circle(x, 59, 2.4, '#120a04'), glint(x - 2.6, 54.5, 2)]
    out += cat_nose(art, 77) + mark('mouth', o_mouth(art, 64, 95, 10, 13)) + whiskers(art, 87)
    out += mark('paw', paw(art, 22, 98, -12), x=22, y=110) + mark('paw', paw(art, 106, 98, 12), x=106, y=110)
    return out


def crying_cat(art):
    """😿 crying cat: sad lowered eyes, a frown, a tear rolling down."""
    out = cat_head(art) + fur_lids(art, 60, .3, -.4) + cat_nose(art, 78)
    out += ink(art, [(50, 96), (64, 89), (78, 96)], 6, .5, .3)
    return out + whiskers(art, 88) + tear_line(art, 87, 66, 100, 12)


def pouting_cat(art):
    """😾 pouting cat: grumpy: the lids slanted down in a scowl, the mouth a sulky downturn."""
    out = cat_head(art) + fur_lids(art, 60, .45, .7) + cat_nose(art, 78)
    out += mark('mouth', ink(art, [(50, 97), (64, 89), (78, 97)], 6.4, .5, .3))
    return out + whiskers(art, 88)


# ---------------------------------------------------------------- monkeys

MFUR = dict(hi='#d9a878', light='#b47c4c', base='#8e5a32', shade='#6e4020', deep='#4a2810', bounce='#5e3618')
MSKIN = dict(hi='#fff0dc', light='#fbd8b4', base='#eebf92', shade='#d9a274', deep='#b47c52', bounce='#c89064')
MHAND = dict(hi='#ffe2c8', light='#f4bf98', base='#e09a72', shade='#c27650', deep='#8e4a2c', bounce='#b0684a')
MONKEY = [(64, 10), (86, 13), (102, 26), (106, 40), (112, 43), (121, 46), (126, 58), (124, 72), (116, 80), (107, 79),
          (108, 92), (98, 110), (80, 120), (64, 122), (48, 120), (30, 110), (20, 92), (21, 79), (12, 80), (4, 72), (2, 58),
          (7, 46), (16, 43), (22, 40), (26, 26), (42, 13)]
MASK = [(64, 42), (78, 33), (94, 38), (100, 54), (94, 70), (100, 86), (92, 106), (64, 116), (36, 106), (28, 86), (34, 70),
        (28, 54), (34, 38), (50, 33)]


def monkey_head(art, mouth='smile'):
    pts = smooth_pts(MONKEY, 6)
    out = [path(smooth_d(MONKEY), art.ball(MFUR, .42, .32, .8))]
    for d in (-1, 1):
        out.append(ellipse(64 + d * 52, 62, 9, 11, art.rad([(0, MSKIN['base']), (.6, MSKIN['shade'], .9), (1, MSKIN['shade'], 0)])))
    out.append(glass(art, pts, '#e0b080', hl=.35, dots=0, edge=.35))
    m = soft(MSKIN, .35)
    out += [path(smooth_d([(x, y + 1.5) for x, y in MASK]), MFUR['deep'], .3),
            path(smooth_d(MASK), art.rad([(0, m['hi']), (.45, m['light']), (.8, m['base']), (1, m['shade'])], .42, .35, .75)),
            ellipse(64, 92, 24, 17, art.fade(WHITE, .35)),
            ellipse(60, 84, 2, 1.4, '#5a3018'), ellipse(68, 84, 2, 1.4, '#5a3018')]
    if mouth == 'smile':
        out += smile_line(art, 64, 88, 13, 4.4, 30, 150)
    elif mouth == 'o':
        out += o_mouth(art, 64, 100, 6, 7, tongue=False)
    return out


def monkey_eyes(art, y=60, wide=False):
    r = 7.2 if wide else 6.4
    return [ellipse(46, y, r + 3, r + 3.5, art.fade(MSKIN['deep'], .35))] + animal_eye(art, 46, y, r, r * 1.1) + \
        [ellipse(82, y, r + 3, r + 3.5, art.fade(MSKIN['deep'], .35))] + animal_eye(art, 82, y, r, r * 1.1)


def see_no_evil(art):
    """🙈 see-no-evil monkey: a hand pressed over each eye, fingers up to the brows, a sheepish grin below."""
    out = monkey_head(art, 'smile')
    out += flat_hand(art, (45, 70), 16, .5, back=True, m=MHAND, shadow='#3a1a08', lite=True)
    out += flat_hand(art, (83, 70), -16, .5, flip=True, back=True, m=MHAND, shadow='#3a1a08', lite=True)
    return out


def hear_no_evil(art):
    """🙉 hear-no-evil monkey: hands clapped over its ears, eyes wide, mouth in a little 'oh'."""
    out = monkey_head(art, 'o') + monkey_eyes(art, 58, True)
    out += flat_hand(art, (19, 68), 6, .45, flip=True, back=True, m=MHAND, shadow='#3a1a08', lite=True)
    out += flat_hand(art, (109, 68), -6, .45, back=True, m=MHAND, shadow='#3a1a08', lite=True)
    return out


def speak_no_evil(art):
    """🙊 speak-no-evil monkey: both hands pressed over its mouth, eyes wide above them."""
    out = monkey_head(art, 'o') + monkey_eyes(art, 56, True)
    out += flat_hand(art, (52, 99), 14, .46, back=True, m=MHAND, shadow='#3a1a08', lite=True)
    out += flat_hand(art, (77, 99), -14, .46, flip=True, back=True, m=MHAND, shadow='#3a1a08', lite=True)
    return out


DRAW = {
    '1f63a': grinning_cat, '1f638': smiling_eyes_cat, '1f639': joy_cat, '1f63b': heart_eyes_cat, '1f63c': wry_cat,
    '1f63d': kissing_cat, '1f640': weary_cat, '1f63f': crying_cat, '1f63e': pouting_cat,
    '1f648': see_no_evil, '1f649': hear_no_evil, '1f64a': speak_no_evil,
}
