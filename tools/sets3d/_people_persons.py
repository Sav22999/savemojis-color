"""SavEmojis Color 3D (B) — people: the "person" subgroup (ages, genders, hair, beards) and the Component group."""

from sets3d._people_engine import *  # noqa: F401,F403
from sets3d._hands3d import person as approved_person

SINGLE = {}


def reg(*keys):
    def f(fn):
        for k in keys:
            SINGLE[k] = fn
        return fn
    return f


@reg('1f9d1')
def person(art, tone, g):
    return bust(art, Who(tone, 'n'))


@reg('1f468')
def man(art, tone, g):
    return bust(art, Who(tone, 'm'))


@reg('1f469')
def woman(art, tone, g):
    return bust(art, Who(tone, 'w'))


@reg('1f476')
def baby(art, tone, g):
    who = Who(tone, 'n', 'baby')
    # a soft onesie, rounded collar
    return bust(art, who, '#8fd0f5', kind='crew', face='smile')


@reg('1f9d2')
def child(art, tone, g):
    return bust(art, Who(tone, 'n', 'child'), '#ffb43a')


@reg('1f466')
def boy(art, tone, g):
    """👦 a boy: clearly younger than 👨: a fringe over the forehead, a bigger head on narrower, lower shoulders."""
    who = Who(tone, 'm', 'child')
    back, hd = head(art, who, 'smile')
    body_ = body(art, who, '#4a86e6', 'crew')
    k = 1.07
    return ([tr(back, 64 - 64 * k, 92 - 92 * k - 2, k)] + [tr(body_, 64 - 64 * .82, 128 - 128 * .82 + 4, .82)] +
            [tr(hd, 64 - 64 * k, 92 - 92 * k - 2, k)])


@reg('1f467')
def girl(art, tone, g):
    return bust(art, Who(tone, 'w', 'child'), '#ff79a6')


@reg('1f9d3')
def older(art, tone, g):
    return bust(art, Who(tone, 'n', 'older', color='white', glasses=True), '#8a7ad0')


@reg('1f474')
def old_man(art, tone, g):
    who = Who(tone, 'm', 'older', color='white', glasses=True)
    return bust(art, who, '#b08a5c', kind='none', over_body=collar(art, '#f4f2ee') + _cardigan_buttons(art))


def _cardigan_buttons(art):
    return [circle(64, y, 1.8, art.ball(ramp('#7a5634'), .35, .3, .8)) for y in (108, 118, 128)]


@reg('1f475')
def old_woman(art, tone, g):
    who = Who(tone, 'w', 'older', color='white', glasses=True)
    return bust(art, who, '#d784b8', kind='crew')


def blond_who(tone, g):
    style = {'n': 'person', 'm': 'man', 'w': 'wa'}[g]
    return Who(tone, g, hair=style, color='blond')


@reg('1f471')
def blond(art, tone, g):
    return bust(art, blond_who(tone, g or 'n'))


@reg('1f9d4')
def bearded(art, tone, g):
    g = g or 'n'
    who = Who(tone, g, beard='full')
    return bust(art, who)


HAIR_ROLE = {'1f9b0': 'red', '1f9b1': 'curly', '1f9b3': 'white', '1f9b2': 'bald'}


@reg('1f9b0', '1f9b1', '1f9b3', '1f9b2')
def hair_person(art, tone, g, code=None):
    kind = HAIR_ROLE[code]
    if kind == 'red':
        who = Who(tone, g, color='red', hair={'n': 'person', 'm': 'man', 'w': 'wc'}[g])
    elif kind == 'curly':
        who = Who(tone, g, hair={'n': 'curly_n', 'm': 'curly_m', 'w': 'curly_w'}[g])
    elif kind == 'white':
        who = Who(tone, g, color='white', hair={'n': 'person', 'm': 'man', 'w': 'bob'}[g])
    else:
        who = Who(tone, g, hair='bald')
        if g == 'w':
            # earrings
            return bust(art, who, extra_face=_earrings(art))
    return bust(art, who)


def _earrings(art):
    gold = ramp('#ffc83a')
    return [circle(x, 73.5, 2.4, art.ball(gold, .35, .3, .8)) for x in (31.5, 96.5)]


# ---------------------------------------------------------------- components

def skin_swatch(art, tone):
    """🏻–🏿: a soft rounded tile of the skin colour (the volume of the skin material)."""
    m = skin_ramp(tone)
    pts = rounded_pts([(14, 14), (114, 14), (114, 114), (14, 114)], 26, 5)
    d = pd(pts)
    return [contact_shadow(art, 64, 118, 46, 5, .18),
            path(d, art.ball(m, .38, .3, .85)),
            pglass(art, pts, lighter(m['light'], .3), hl=.45, edge=.4, rim=.6, d=d)]


def hair_swatch(art, code):
    """🦰 🦱 🦳 🦲: the hair component alone, as a head of hair seen from the front without a face."""
    kind = HAIR_ROLE[code]
    if kind == 'bald':
        who = Who('', 'n', hair='bald')
        # a bald head: the skull's dome wide and round on top, narrowing gently to the jaw, the one shine on the crown
        pts = [(64, 14), (86, 18), (102, 30), (110, 48), (110.5, 66), (106, 84), (98, 98), (86, 106), (64, 110), (42, 106), (30, 98),
               (22, 84), (17.5, 66), (18, 48), (26, 30), (42, 18)]
        m = SKIN
        d = smooth_d(pts, True, 1.0)
        ears_ = []
        for s_ in (-1, 1):
            ears_.append(path(cd(ellipse_pts(64 + s_ * 46, 70, 7.5, 11.5, 16)), art.ball(m, .3, .3, .85)))
            ears_ += pcrease(art, [(64 + s_ * 46, 63), (64 + s_ * 48.5, 70), (64 + s_ * 46, 77)], 1.8, m['deep'], .45)
        return [contact_shadow(art, 64, 116, 46, 4, .18)] + ears_ + [path(d, art.ball(m, .4, .3, .85)),
                pglass(art, pts, lighter(m['light'], .3), hl=.5, edge=.4, rim=.6, d=d), spec(art, 46, 34, 14, 8, -30, .55)]
    if kind == 'curly':
        who = Who('', 'n', hair='curly_w')
        b, f = curly_hair(art, who, 'woman')
        return [tr(b + f, -6, 3, 1.12)]
    color = 'red' if kind == 'red' else 'white'
    who = Who('', 'w', hair='wb', color=color)
    b, f = hair(art, who)
    return [tr(b + f, -10, 2, 1.16)]
