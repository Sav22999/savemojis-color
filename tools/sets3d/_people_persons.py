"""SavEmojis Color 3D (B) — people: the "person" subgroup (ages, genders, hair, beards) and the Component group."""

from sets3d_b._people_engine import *  # noqa: F401,F403
from sets3d_b._hands3d import person as approved_person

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
    return bust(art, Who(tone, 'm', 'child'), '#4a86e6')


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
        pts = [(64, 14), (88, 20), (102, 40), (104, 64), (100, 90), (90, 106), (38, 106), (28, 90), (24, 64), (26, 40), (40, 20)]
        m = SKIN
        d = cd(pts)
        return [path(d, art.ball(m, .4, .3, .8)), pglass(art, pts, lighter(m['light'], .3), hl=.5, edge=.4, rim=.6, d=d),
                spec(art, 50, 34, 14, 8, -25, .5)]
    if kind == 'curly':
        who = Who('', 'n', hair='curly_w')
        b, f = curly_hair(art, who, 'woman')
        return [tr(b + f, -6, -10, 1.12)]
    color = 'red' if kind == 'red' else 'white'
    who = Who('', 'w', hair='wb', color=color)
    b, f = hair(art, who)
    return [tr(b + f, -10, 2, 1.16)]
