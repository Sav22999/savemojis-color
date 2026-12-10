"""SavEmojis Color 3D (B) — people: person-role. Each role is drawn from its own job: the real clothes and the
tools that say it at 20 px (a doctor's white coat and stethoscope, a cook's toque, a firefighter's helmet…), on the
people engine's bust (the same head and shirt as the approved 🧑 and 👩‍💻). The women's hairstyles vary naturally
with the role (tied back where the job asks for it)."""

from sets3d._people_engine import *  # noqa: F401,F403
from sets3d._people_hats import *  # noqa: F401,F403
from sets3d._people_props import *  # noqa: F401,F403
from sets3d._people_gestures import arm_body, cuff
from sets3d._people_hands import hand

SINGLE = {}


def reg(*keys):
    def f(fn):
        for k in keys:
            SINGLE[k] = fn
        return fn
    return f


def W(tone, g, w='wb', n='person', m='man', **kw):
    g = g or 'n'
    return Who(tone, g, hair={'n': n, 'm': m, 'w': w}[g], **kw)


def coat_front(art, coat='#f6f7fa', shirt='#5aa0e8', tie=None, deep=114):
    """An open coat (white lab or doctor's coat) over a shirt: the lapels and the shirt's V."""
    return lapels(art, coat, shirt, tie=tie, deep=deep)


def held_arm(art, who, color, elbow, cuff_at, kind='none', shoulder=(100, 106), r=(9.5, 7.4)):
    """A bust arm that holds something up: the sleeve from the shoulder down to the elbow and back up the forearm
    to the cuff, carved in front of the chest (a soft cast shadow along it); returns (body parts, cuff). The hand
    (with arm=([cuff_at], ...)) goes between the two, so its bare wrist comes out of the cuff."""
    arms = [([shoulder, elbow, cuff_at], r[0], r[1])]
    body_ = arm_body(art, who, color, arms, kind=kind, front=(0,))
    return body_, cuff(art, color, cuff_at, elbow, r[1])


# ---------------------------------------------------------------- health, school, law, farm, kitchen, workshop

@reg('2695')
def health_worker(art, tone, g):
    """🧑‍⚕️ a white doctor's coat open over teal scrubs, a stethoscope round the neck."""
    who = W(tone, g, 'wb')
    cross = [path(cd([(44, 104), (48, 104), (48, 108), (52, 108), (52, 112), (48, 112), (48, 116), (44, 116), (44, 112), (40, 112),
                      (40, 108), (44, 108)], k=.3), art.lin([(0, '#f2484e'), (1, '#c42a30')]))]
    return bust(art, who, '#f4f6f9', kind='none', over_body=coat_front(art, '#f4f6f9', '#3fb8a8', deep=112) + cross + stethoscope(art))


@reg('1f393')
def student(art, tone, g):
    """🧑‍🎓 a graduate: the black gown with a white collar and the mortarboard with its gold tassel."""
    who = W(tone, g, 'wb')
    gown = collar(art, '#ffffff', y=88)
    return bust(art, who, '#2e313c', kind='none', over_body=gown, on_head=[big(mortarboard(art, 30), 1.22, 64, 32)])


@reg('1f3eb')
def teacher(art, tone, g):
    """🧑‍🏫 a teacher in front of the chalkboard (a sum, a curve), glasses, a cardigan over a shirt."""
    who = W(tone, g, 'bob', glasses=True)
    return bust(art, who, '#5a8a52', kind='none', behind=chalkboard(art),
                over_body=lapels(art, '#5a8a52', '#f4f2ea', deep=110) + buttons(art, [64], [118, 127], 2, ramp('#3a5a34')))


@reg('2696')
def judge(art, tone, g):
    """🧑‍⚖️ a judge: the black robe with a white jabot, the gavel in the hand."""
    who = W(tone, g, 'bob')
    jabot = [path(cd([(56, 90), (64, 96), (72, 90), (71, 106), (64, 112), (57, 106)], k=.8), art.ball(ramp('#ffffff'), .4, .2, .9))]
    jabot += pcrease(art, [(60, 98), (64, 106), (68, 98)], 1.4, '#b8c0cc', .5)
    m = who.m
    body_, cf = held_arm(art, who, '#2a2c34', (124, 132), (114, 121))
    # a bigger gavel raised in the fist, its barrel head clear above the shoulder
    hold = gavel(art, 104, 94, -40, 1.35) + hand(art, m, 'fist', 105, 108, -10, 1.05, arm=([(114, 121.5)], 6.2, 5.4)) + cf
    return bust(art, who, body_parts=body_, over_body=jabot, front=hold)


@reg('1f33e')
def farmer(art, tone, g):
    """🧑‍🌾 a farmer: a wide straw hat with a red band, denim overalls with straps over a check shirt, a sheaf of
    wheat."""
    who = W(tone, g, 'wb')
    over = []
    bib = [(46, 108), (82, 108), (84, 136), (44, 136)]
    over += vol(art, bib, ramp('#4e77b8'), '#9ac0f0', .4, .2, .9, edge=.3, hl=.2, k=.4)
    for s in (-1, 1):
        strap = [(64 + s * 17, 109), (64 + s * 26, 91), (64 + s * 32, 92), (64 + s * 23, 110)]
        over.append(path(cd(strap, k=.4), art.tube(ramp('#4e77b8'), 0, 0, 1, 0)))
        over += buttons(art, [64 + s * 15.5], [112], 2.2)
    over += pcrease(art, [(48, 112), (64, 114), (80, 112)], 1.4, '#2a4a80', .4)
    front = wheat(art, 106, 98, 1.0)
    return bust(art, who, '#e2483d', kind='crew', over_body=over + plaid(art), on_head=straw_hat(art, 32), front=front)


def plaid(art):
    """A soft check on the farmer's shirt sleeves: a few darker bands (tone steps, not lines), clipped to the shirt's
    own silhouette so that nothing of them shows beyond it."""
    from sets3d._people_engine import SHIRT
    shirt = (('spoly', tuple(SHIRT)),)
    v = tuple(('poly', ((x0, 96), (x0 + 4, 96), (x0 + 2, 136), (x0 - 2, 136))) for x0 in (18, 30, 98, 110))
    h = tuple(('poly', ((8, y0), (44, y0 - 1), (44, y0 + 3), (8, y0 + 4))) for y0 in (110, 122))
    h += tuple(('poly', ((84, y0 - 1), (120, y0), (120, y0 + 4), (84, y0 + 3))) for y0 in (110, 122))
    out = regions_paths(outline_ops(v, (), shirt, .4, .3), '#a8222e', .35)
    out += regions_paths(outline_ops(h, (), shirt, .4, .3), '#a8222e', .3)
    return out


@reg('1f373')
def cook(art, tone, g):
    """🧑‍🍳 a cook: the tall white toque, the double-breasted white jacket with a red neckerchief, a frying pan with
    an egg."""
    who = W(tone, g, 'bob')
    over = [path(cd([(52, 90), (64, 102), (76, 90), (72, 98), (64, 106), (56, 98)], k=.7), art.ball(ramp('#e2383a'), .4, .3, .9))]
    over += pcrease(art, [(64, 104), (80, 116), (84, 134)], 1.6, '#b8c0cc', .45)
    over += buttons(art, [58, 72], [114, 126], 2.2, ramp('#c9ced6'))
    return fit_top(bust(art, who, '#f6f7fa', kind='none', over_body=over, on_head=[big(toque(art, 34), 1.1, 64, 34)],
                        front=frying_pan(art, 96, 112, 1.2, handle=(24, 9))), -4.5)


@reg('1f527')
def mechanic(art, tone, g):
    """🧑‍🔧 a mechanic: a navy work overall with a collar and a chest pocket, a spanner in the fist."""
    who = W(tone, g, 'pony')
    m = who.m
    body_, cf = held_arm(art, who, '#3a5a8c', (124, 136), (113, 126))
    over = collar(art, '#3a5a8c', y=88) + [path(pd([(42, 104), (54, 104), (54, 112), (42, 112)]), '#2a4470', .55)]
    over += pcrease(art, [(64, 98), (64, 134)], 1.6, '#22385c', .4)
    hold = wrench(art, 91, 87, -30, 1.35) + hand(art, m, 'fist', 104, 115, -8, 1.05, arm=([(113, 126.5)], 6.2, 5.4)) + cf
    return bust(art, who, body_parts=body_, over_body=over, front=hold)


@reg('1f3ed')
def factory_worker(art, tone, g):
    """🧑‍🏭 a factory worker (a welder): the welding helmet tipped up on the head, its dark visor, a heavy grey work
    suit."""
    who = W(tone, g, 'wb')
    helmet = []
    c = ramp('#2f68b8')
    shell = [(30, 40), (30, 22), (40, 9), (64, 3), (88, 9), (98, 22), (98, 40), (84, 36), (64, 34), (44, 36)]
    helmet += shade_on_head(art, 41, 30, .35)
    helmet += vol(art, shell, c, '#9ac0f0', .38, .25, .85, edge=.35, hl=.4)
    helmet += vol(art, [(38, 31), (40, 18), (64, 13.5), (88, 18), (90, 31), (64, 34)], ramp('#1c2630'), '#5a7890', .4, .3, .85,
                  edge=.3, hl=.5, dots=1)
    for s in (-1, 1):
        helmet.append(circle(64 + s * 33, 40, 4, art.ball(METAL, .35, .3, .8)))
    over = collar(art, '#ff8a2b', y=88) + pcrease(art, [(64, 98), (64, 134)], 1.6, '#4a525e', .4)
    return bust(art, who, '#7a828e', kind='none', over_body=over, on_head=helmet)


@reg('1f4bc')
def office_worker(art, tone, g):
    """🧑‍💼 an office worker: a dark suit, a white shirt and tie (a blouse for the woman), a briefcase."""
    who = W(tone, g, 'bob')
    tie = None if (g or 'n') == 'w' else '#3a6ad0'
    return bust(art, who, '#3a4152', kind='none', over_body=lapels(art, '#3a4152', '#ffffff', tie=tie), front=briefcase(art, 104, 116, .9))


@reg('1f52c')
def scientist(art, tone, g):
    """🧑‍🔬 a scientist: safety goggles pushed up on the head, a white lab coat, a flask of green liquid."""
    who = W(tone, g, 'wa')
    gog = []
    strap = [(30, 34), (64, 30), (98, 34), (98, 38), (64, 34), (30, 38)]
    gog.append(path(cd(strap, k=.6), '#3a3f4c'))
    for x in (51, 77):
        gog.append(ellipse(x, 33, 11, 7.4, art.ball(ramp('#3a3f4c'), .4, .3, .9)))
        gog.append(ellipse(x, 33, 8.6, 5.4, art.rad([(0, '#e8f8ff', .9), (1, '#8fd4ff', .8)], .4, .35, .7)))
        gog.append(path(pd([(x - 6, 33), (x - 2, 29), (x, 29), (x - 4, 34)]), WHITE, .7))
    return bust(art, who, '#f4f6f9', kind='none', over_body=coat_front(art, '#f4f6f9', '#7a6ad8'), on_head=gog,
                front=flask(art, 104, 112, 1.0))


@reg('1f4bb')
def technologist(art, tone, g):
    """🧑‍💻 the approved 👩‍💻: a T-shirt, the laptop seen from behind (the woman keeps the side-swept fringe)."""
    who = W(tone, g, 'wa')
    color = {'n': '#2fb59a', 'm': '#4a86e6', 'w': '#e8577a'}[who.gender]
    logo = {'n': '#2fb59a', 'm': '#4a86e6', 'w': '#e8577a'}[who.gender]
    return bust(art, who, color, front=laptop(art, logo))


@reg('1f3a4')
def singer(art, tone, g):
    """🧑‍🎤 a rock singer: spiky hair (long and wavy for the woman), a black leather jacket with a star, singing
    into a microphone."""
    who = W(tone, g, 'curly_w', n='person', m='spiky')
    m = who.m
    body_, cf = held_arm(art, who, '#2e313c', (122, 136), (110, 125))
    over = lapels(art, '#2e313c', '#9a6be0', deep=110) + star_badge(art, 42, 112, 6)
    # the microphone held low beside the chin: the open singing mouth stays in view
    hold = microphone(art, 90, 90, -28, 1.3) + hand(art, m, 'fist', 98, 108, -28, 1.1, arm=([(110, 125.5)], 6.2, 5.4)) + cf
    return bust(art, who, body_parts=body_, over_body=over, face=('closed', 'calm', 'open'), front=hold)


@reg('1f3a8')
def artist(art, tone, g):
    """🧑‍🎨 an artist: a red beret, a smock, the palette with blobs of paint and a brush."""
    who = W(tone, g, 'wb')
    front = palette(art, 98, 112, 1.1) + brush(art, 120, 128, 104, 98, '#3a7ae0')
    return bust(art, who, '#5ab0d8', kind='crew', on_head=beret(art, '#e2383a', 30), front=front)


@reg('2708')
def pilot(art, tone, g):
    """🧑‍✈️ a pilot: the peaked cap with the gold badge, a navy jacket with gold stripes, a white shirt and tie."""
    who = W(tone, g, 'wb')
    over = lapels(art, '#24365e', '#ffffff', tie='#24365e')
    for s in (-1, 1):
        over.append(path(cd([(64 + s * 30, 96), (64 + s * 44, 100), (64 + s * 43, 104), (64 + s * 29, 100)], k=.5), art.ball(GOLD_M, .4, .3, .9)))
    return bust(art, who, '#24365e', kind='none', over_body=over,
                on_head=peaked_cap(art, '#24365e', '#1a2440', '#16181e', False, 38, 34, white_top=True) + wings_badge(art, 64, 29, 1.0),
                front=wings_badge(art, 84, 108, .8))


def wings_badge(art, x, y, s=1.0):
    """The pilot's gold wings: two swept wings with feather steps either side of a round boss."""
    out = []
    for k in (-1, 1):
        w = [(x + k * 2, y - 2 * s), (x + k * 9 * s, y - 3.6 * s), (x + k * 15 * s, y - 3.4 * s), (x + k * 13 * s, y - .8 * s),
             (x + k * 10 * s, y + .4 * s), (x + k * 6 * s, y + 2 * s), (x + k * 2, y + 2.4 * s)]
        out.append(path(cd(w if k > 0 else w[::-1], k=.5), art.ball(GOLD_M, .4, .3, .9)))
        out += pcrease(art, [(x + k * 4 * s, y + .2 * s), (x + k * 12 * s, y - 1.6 * s)], .9 * s, '#8a6410', .5, soft=False)
    out.append(circle(x, y, 3.4 * s, art.ball(GOLD_M, .35, .3, .8)))
    return out


@reg('1f680')
def astronaut(art, tone, g):
    """🧑‍🚀 an astronaut: the white space helmet round the head, the visor open showing the face, a white suit with
    a mission patch."""
    who = W(tone, g, 'bob')
    wsuit = ramp('#eef1f5')
    back_shell = vol(art, circle_pts(64, 56, 50, 48), wsuit, '#ffffff', .38, .3, .85, edge=.35, hl=0)
    visor_hole = circle_pts(64, 58, 38, 40)
    ring = [path(cd(circle_pts(64, 56, 50, 32)) + cd(ellipse_pts(64, 58, 38, 38, 32)), art.ball(wsuit, .38, .3, .85), evenodd=True)]
    ring += pglass(art, circle_pts(64, 56, 50, 32), '#ffffff', hl=.45, edge=.3)
    ring.append(path(cd(ellipse_pts(64, 58, 38.5, 38.5, 32)) + cd(ellipse_pts(64, 58, 36.5, 36.5, 32)), '#9aa4b2', evenodd=True))
    glass_ = [path(cd(visor_hole), '#bfe4ff', .05), path(pd([(34, 42), (42, 30), (46, 30), (37, 44)]), WHITE, .35)]
    over = [rect(36, 104, 56, 30, 6, art.lin([(0, '#dfe4ea'), (1, '#c4ccd6')]))]
    over.append(circle(78, 116, 6.5, art.ball(ramp('#3a6ad0'), .35, .3, .8)))
    over.append(circle(78, 116, 2.4, '#ffffff'))
    over.append(rect(44, 110, 18, 3, 1.5, '#e2383a'))
    over.append(rect(44, 116, 18, 3, 1.5, '#3a6ad0'))
    body_ = body(art, who, '#eef1f5', 'none', folds=True)
    back, hd = head(art, who, 'smile')
    return back_shell + body_ + over + back + hd + glass_ + ring


@reg('1f692')
def firefighter(art, tone, g):
    """🧑‍🚒 a firefighter: the red helmet with the gold shield, a dark turnout coat with bright reflective bands."""
    who = W(tone, g, 'wb')
    over = collar(art, '#3a3f4c', y=88)
    for y0 in (110, 122):
        over.append(path(pd([(12, y0), (116, y0), (116, y0 + 5), (12, y0 + 5)]), art.lin([(0, '#fff07a'), (1, '#e8c020')])))
        over.append(path(pd([(12, y0 + 1.6), (116, y0 + 1.6), (116, y0 + 3.2), (12, y0 + 3.2)]), '#e8eef4', .9))
    over += pcrease(art, [(64, 98), (64, 134)], 1.8, '#1c1f26', .5)
    return bust(art, who, '#454b58', kind='none', over_body=over, on_head=fire_helmet(art, '#e63a2e', 36))


@reg('1f46e')
def police(art, tone, g):
    """👮 a police officer: the peaked cap with its badge, a navy uniform shirt with epaulettes, a star badge on the
    chest."""
    who = W(tone, g, 'wb')
    over = collar(art, '#2a3f70', y=88) + buttons(art, [64], [104, 116, 128], 2, ramp('#c9ced6'))
    for s in (-1, 1):
        over.append(path(cd([(64 + s * 28, 95), (64 + s * 42, 99), (64 + s * 41, 103), (64 + s * 27, 99)], k=.5), '#1f2f56'))
    over += star_badge(art, 82, 110, 9)
    return bust(art, who, '#2f4b86', kind='none', over_body=over, on_head=peaked_cap(art, '#2a3f70', '#1a2440', '#16181e', True, 38, 34))


@reg('1f575')
def detective(art, tone, g):
    """🕵️ a detective: a fedora, a beige trench coat with the collar turned up, a magnifying glass."""
    who = W(tone, g, 'wa')
    over = []
    for s in (-1, 1):
        flap = [(64 + s * 6, 106), (64 + s * 14, 86), (64 + s * 24, 86), (64 + s * 22, 98), (64 + s * 14, 108)]
        over += vol(art, flap if s > 0 else flap[::-1], ramp('#d8b47a'), '#fff0c8', .35 if s < 0 else .2, .2, .9, edge=.3, hl=.2)
    over += buttons(art, [56, 72], [114, 126], 2.2, ramp('#7a5636'))
    over.append(path(pd([(52, 88), (64, 106), (76, 88), (70, 92), (64, 96), (58, 92)]), '#7a5636'))
    return bust(art, who, '#c8a46a', kind='none', over_body=over, on_head=fedora(art, '#6a4c30', 32),
                front=magnifier(art, 100, 104, 12, 30))


@reg('1f482')
def guard(art, tone, g):
    """💂 a royal guard: the tall black bearskin with its gold chin strap, a red tunic with gold buttons."""
    who = W(tone, g, 'wb')
    over = collar(art, '#1f2f56', y=88) + buttons(art, [64], [104, 114, 124], 2.4)
    over.append(path(pd([(12, 128), (116, 128), (116, 134), (12, 134)]), '#f4f6f9'))
    return [tr(bust(art, who, '#d8323c', kind='none', over_body=over, on_head=chin_strap(art) + bearskin(art, 36)), 12.8, 26, .8)]


@reg('1f977')
def ninja(art, tone, g):
    """🥷 a ninja: a black hood and mask wrapping the head, only a band of the face round the eyes showing."""
    who = Who(tone, 'n', hair='none')
    m = who.m
    blk = dict(hi='#6a6e7a', light='#454a56', base='#2a2e38', shade='#1c1f27', deep='#0e1014', bounce='#262a33')
    body_ = body(art, who, blk, 'none')
    hood = [(28, 60), (27, 38), (36, 20), (50, 10), (64, 7), (78, 10), (92, 20), (101, 38), (100, 60), (98, 80), (90, 94), (64, 102),
            (38, 94), (30, 80)]
    out = body_ + vol(art, hood, blk, '#7a808c', .38, .25, .85, edge=.35, hl=.35)
    slot = [(38, 52), (50, 47.5), (64, 47), (78, 47.5), (90, 52), (88, 65), (64, 67), (40, 65)]
    out += vol(art, slot, m, lighter(m['light'], .3), .42, .3, .85, edge=.3, hl=0)
    out.append(path(cd(slot), art.lin([(0, '#000000', .35), (.35, '#000000', 0), (.8, '#000000', 0), (1, '#000000', .25)])))
    for x in (52, 76):
        out.append(ellipse(x, 57, 3.6, 4.4, art.rad([(0, '#6b4424'), (.55, '#3b2210'), (1, '#140a04')], .42, .6, .6)))
        out.append(circle(x - 1.1, 55.3, 1.4, WHITE, .95))
    out += pcrease(art, [(45, 50.5), (52, 49.5), (58, 51)], 2.2, '#2a1a10', .85, soft=False)
    out += pcrease(art, [(70, 51), (76, 49.5), (83, 50.5)], 2.2, '#2a1a10', .85, soft=False)
    out += pcrease(art, [(36, 70), (64, 74), (92, 70)], 2.4, '#000000', .4)
    out.append(path(cd([(92, 30), (108, 22), (118, 28), (106, 34), (96, 38)], k=.7), art.ball(ramp('#e2383a'), .35, .3, .9)))
    out.append(path(cd([(96, 36), (112, 40), (116, 50), (104, 44), (94, 42)], k=.7), art.ball(ramp('#c02a32'), .35, .3, .9)))
    out.append(path(cd([(26, 34), (64, 26), (102, 34), (101, 41), (64, 33), (27, 41)], k=.6), art.ball(ramp('#e2383a'), .4, .3, .9)))
    return out


@reg('1f477')
def construction(art, tone, g):
    """👷 a construction worker: the yellow hard hat, an orange high-visibility vest with silver reflective bands."""
    who = W(tone, g, 'wb')
    over = []
    vest = ramp('#ff7a1a')
    for s in (-1, 1):
        side = [(64 + s * 8, 98), (64 + s * 14, 90), (64 + s * 30, 94), (64 + s * 44, 104), (64 + s * 50, 134), (64 + s * 8, 134)]
        over += vol(art, side if s > 0 else side[::-1], vest, '#ffc080', .35 if s < 0 else .2, .2, .9, edge=.3, hl=.25)
    for y0 in (112, 124):
        for s in (-1, 1):
            band = [(64 + s * 9, y0), (64 + s * 47, y0 - 1), (64 + s * 48, y0 + 4), (64 + s * 9, y0 + 4.6)]
            over.append(path(pd(band), art.lin([(0, '#f4f6f9'), (1, '#b8c0cc')])))
    return bust(art, who, '#5a8ad0', kind='crew', over_body=over, on_head=hard_hat(art, '#ffc21a', 36))


# ---------------------------------------------------------------- royalty and dress

def ermine(art, pts):
    out = vol(art, pts, ramp('#fbfbf8'), '#ffffff', .4, .25, .9, edge=.25, hl=.2)
    return out


@reg('1fac5')
def person_crown(art, tone, g):
    """🫅 a monarch: a gold crown with gems, a red velvet robe with an ermine collar."""
    who = Who(tone, 'n', hair='person')
    over = ermine(art, [(28, 96), (44, 89), (64, 100), (84, 89), (100, 96), (96, 106), (64, 112), (32, 106)])
    for x, y in ((40, 99), (52, 104), (64, 107), (76, 104), (88, 99)):
        over.append(path(cd([(x, y - 2), (x + 1.4, y + 1), (x, y + 2.6), (x - 1.4, y + 1)], k=.7), '#22262f'))
    return fit_top(bust(art, who, '#b0243a', kind='none', over_body=over, on_head=crown(art, 20, 32, 23)), -6.5)


@reg('1f934')
def prince(art, tone, g):
    """🤴 a prince: a small gold crown, a blue dress jacket with gold epaulettes and a red sash."""
    who = Who(tone, 'm', hair='man')
    over = collar(art, '#24365e', y=88)
    over.append(path(cd([(32, 98), (40, 96), (96, 132), (84, 134)], k=.5), art.tube(ramp('#d8323c'), 0, 0, 1, 1)))
    for s in (-1, 1):
        ep = [(64 + s * 26, 94), (64 + s * 44, 98), (64 + s * 46, 104), (64 + s * 26, 100)]
        over += vol(art, ep if s > 0 else ep[::-1], GOLD_M, '#fff2a0', .4, .3, .9, edge=.3, hl=.3, k=.6)
    over += buttons(art, [56], [108, 118, 128], 2.2)
    return bust(art, who, '#2f4b86', kind='none', over_body=over, on_head=crown(art, 22, 27, 19))


@reg('1f478')
def princess(art, tone, g):
    """👸 a princess: a tiara on long hair, a pink gown with puffed sleeves and a jewelled neckline."""
    who = Who(tone, 'w', hair='wb')
    over = []
    for s in (-1, 1):
        puff = [(64 + s * 30, 92), (64 + s * 44, 94), (64 + s * 54, 104), (64 + s * 52, 116), (64 + s * 38, 112), (64 + s * 28, 100)]
        over += vol(art, puff if s > 0 else puff[::-1], ramp('#ff8ab8'), '#ffd0e4', .35, .25, .9, edge=.3, hl=.35)
    over.append(path(pd(strip(smooth_pts([(46, 94), (64, 104), (82, 94)], 5, False), 2.6, .1)), art.lin([(0, '#ffe25a'), (1, '#e0960c')])))
    over.append(circle(64, 104, 2.8, art.ball(ramp('#7ac8ff'), .35, .3, .8)))
    return bust(art, who, '#ff6fa8', kind='v', over_body=over, on_head=tiara(art, 26))


@reg('1f473')
def turbaned(art, tone, g):
    """👳 a person wearing a turban: the wrapped cloth over the head (the man with a full beard)."""
    g = g or 'n'
    who = Who(tone, g, hair='none', beard='full' if g == 'm' else False)
    color = {'n': '#f08a24', 'm': '#f4f2ee', 'w': '#d84a8a'}[g]
    return fit_top(bust(art, who, {'n': '#2f8a7a', 'm': '#4a7ad0', 'w': '#7a5ad0'}[g], on_head=turban(art, color, 36)), -5)


@reg('1f472')
def skullcap_person(art, tone, g):
    """👲 a person with a skullcap (gua pi mao)."""
    who = Who(tone, 'm', hair='man')
    return bust(art, who, '#2a62b8', kind='none', over_body=collar(art, '#2a62b8', y=88) + buttons(art, [64], [106, 118], 2.2, ramp('#ffd23f')),
                on_head=skullcap(art, 34))


@reg('1f9d5')
def headscarf(art, tone, g):
    """🧕 a woman with a headscarf: the scarf frames the face and covers the hair, the neck and the shoulders, in
    soft folds."""
    who = Who(tone, 'w', hair='none')
    c = ramp('#2fa58a')
    body_ = body(art, who, '#2a7a68', 'none')
    scarf = [(26, 64), (25, 40), (34, 20), (48, 9), (64, 6), (80, 9), (94, 20), (103, 40), (102, 64), (104, 86), (112, 98), (100, 108),
             (64, 114), (28, 108), (16, 98), (24, 86)]
    face_hole = [(38, 58), (40, 42), (48, 31), (64, 27), (80, 31), (88, 42), (90, 58), (86, 74), (78, 84), (64, 89), (50, 84), (42, 74)]
    back, hd = head(art, who, 'smile')
    out = body_ + vol(art, scarf, c, '#9ae8d0', .38, .25, .85, edge=.35, hl=.35)
    out += hd
    # the scarf over the face's edge (the hole a little smaller than the face)
    out += vol(art, scarf, c, '#9ae8d0', .38, .25, .85, edge=.35, hl=0, holes=[face_hole[::-1]])
    for pts in (([(30, 70), (36, 92), (52, 106)]), ([(98, 70), (92, 92), (76, 106)]), ([(40, 30), (36, 50), (37, 66)])):
        out += pcrease(art, pts, 2, '#15705c', .35)
    return out


@reg('1f935')
def tuxedo(art, tone, g):
    """🤵 a person in a tuxedo: a black dinner jacket with satin lapels, a white shirt and a black bow tie."""
    who = W(tone, g, 'wb')
    return bust(art, who, '#262932', kind='none', over_body=lapels(art, '#262932', '#ffffff', bow=True))


@reg('1f470')
def veil(art, tone, g):
    """👰 a person with a veil: a sheer white veil from a crown of small flowers down over the shoulders, a white
    dress or suit."""
    who = W(tone, g, 'wb')
    vb = [(30, 30), (40, 14), (64, 8), (88, 14), (98, 30), (106, 70), (114, 112), (104, 128), (24, 128), (14, 112), (22, 70)]
    # a sheer veil with a cool blue-grey tint and a visible edge, darker where it falls behind the shoulders
    behind = [path(cd([(x + (x - 64) * .025, y + (y - 64) * .02) for x, y in vb]), '#9cb0cc', .8)]
    behind += [path(cd(vb), art.lin([(0, '#f4f8fd'), (.55, '#dce6f3'), (1, '#b8c8de')]))]
    behind += pcrease(art, [(30, 50), (24, 90), (20, 120)], 2.6, '#8ea2c0', .45) + pcrease(art, [(98, 50), (104, 90), (108, 120)], 2.6, '#8ea2c0', .45)
    flowers = []
    for i, x in enumerate(range(40, 92, 9)):
        y = 24 - 6 * (1 - ((x - 64) / 28) ** 2)
        flowers.append(circle(x, y, 4, art.ball(ramp('#ffffff' if i % 2 else '#ffd0e0'), .35, .3, .85)))
        flowers.append(circle(x, y, 1.4, '#ffc83a'))
    front_veil = [path(cd([(36, 26), (64, 18), (92, 26), (100, 60), (92, 34), (64, 26), (36, 34), (28, 60)], k=.8), '#dde7f4', .7)]
    tie = None
    over = lapels(art, '#f4f6f9', '#ffffff', bow='#d8dee8') if (g or 'n') == 'm' else []
    return bust(art, who, '#f6f7fa', kind='v' if (g or 'n') != 'm' else 'none', behind=behind, over_body=over,
                on_head=front_veil + flowers)


# ---------------------------------------------------------------- pregnancy and babies

def pregnant_figure(art, who, top):
    """Head to hips, a little turned: the round belly pushing the shirt out in front, one hand resting on top of the
    belly, the other holding it from below; a calm happy face. The shirt and the belly are one piece of cloth."""
    from sets3d._people_gestures import limb_shadow
    from sets3d._people_engine import SHIRT, neck as _neck
    c = cloth(top)
    m = who.m
    # the torso a little turned (narrower) and long enough for the belly, which is a bulge of the same shirt pushing
    # out to the right: ONE silhouette. The head is the bust head, a little smaller, on top.
    torso = ('spoly', ((48, 76), (60, 79), (72, 76), (86, 82), (92, 92), (88, 104), (86, 150), (28, 150), (24, 110), (26, 88),
                       (34, 80)))
    belly = ('ell', 94, 124, 27, 23, -8)
    regs = outline((torso, belly), 2.6, .45)
    body_ = []
    for reg_ in regs:
        body_ += vol(art, list(reg_[0]), c, lighter(c['base'], .4), .34, .15, .95, edge=.35, hl=0, bs=True,
                     holes=[list(h) for h in reg_[1]])
    # the round of the belly: a soft light on its top and the shade underneath (part of the cloth, no separate lump)
    body_.append(ellipse(102, 112, 14, 9, art.fade('#ffffff', .3), rot=-30))
    body_ += pcrease(art, [(76, 144), (98, 147), (118, 134)], 4.4, c['deep'], .4)
    body_ += pcrease(art, [(54, 80), (62, 84), (72, 80)], 2.2, deeper(c['base'], .35), .45, soft=False)
    # the arms: the far one comes down and round under the belly, the near one rests on top of it
    # the sleeves a tone deeper than the shirt with a soft cast shadow all along, so each arm reads from the shoulder
    # to the cuff; the bare wrists flow out of the cuffs into the hands
    from sets3d._people_figure import _carve
    sc = cloth(deeper(top, .1))
    sl = []
    arm_a = [(32, 88), (26, 116), (42, 136), (64, 142)]
    arm_b = [(84, 88), (92, 102), (98, 106)]
    for pts in (arm_a, arm_b):
        n = len(pts)
        lim = ('limb', tuple(pts), tuple(8.8 - 2.6 * (i / (n - 1)) ** .8 for i in range(n)), ((.8, .4),) + ((.5, .3),) * (n - 2))
        reg_ = biggest(outline((lim,), 1.4, .45))
        sl += _carve(art, (reg_,), (torso, belly), c['deep'], .32, 3.2, 1.2)
        sl += vol(art, list(reg_[0]), sc, lighter(sc['base'], .4), .38, .2, .9, edge=.35, hl=0, bs=True)
    # each hand goes on from its arm (2026-12-10: they were turned back over their own wrists, under the cuffs)
    hands = (hand(art, m, 'back', 71, 142.4, 78, .82, spread=.2, arm=([(64, 142)], 5.4, 4.6)) +
             hand(art, m, 'back', 100.4, 109.4, 146, .8, spread=.2, arm=([(97, 106)], 5.4, 4.6)))
    hands += cuff(art, deeper(top, .1), (64, 142), (42, 136), 6.4) + cuff(art, deeper(top, .1), (97.4, 105.6), (92, 102), 6.6)
    back, hd = head(art, who, 'serene', turn=.3)
    nk = _neck(art, who)
    hp = lambda parts: [tr(parts, 60 - 64 * .8, 74 - 92 * .8, .8)]
    parts = hp(back) + hp(nk) + body_ + sl + hands + hp(hd)
    return [tr(parts, 5, 0, .86)]


@reg('1f930')
def pregnant_woman(art, tone, g):
    """🤰 a pregnant woman: her hands on the round belly."""
    return pregnant_figure(art, Who(tone, 'w', hair='wb'), '#e8577a')


@reg('1fac3')
def pregnant_man(art, tone, g):
    """🫃 a pregnant man."""
    return pregnant_figure(art, Who(tone, 'm', hair='man'), '#4a86e6')


@reg('1fac4')
def pregnant_person(art, tone, g):
    """🫄 a pregnant person."""
    return pregnant_figure(art, Who(tone, 'n', hair='person'), '#2fb59a')


def baby_bundle(art, tone, x, y, s=1.0, blanket='#ffd0e0', bottle=False, side=1):
    """A baby wrapped in a blanket, its little head out (the baby has the same skin tone)."""
    from sets3d._people_engine import Who as _W, head as _head
    bw = _W(tone, 'n', 'baby')
    c = ramp(blanket)
    out = []
    bl = [(x - 22 * s, y + 4 * s), (x - 16 * s, y - 8 * s), (x, y - 12 * s), (x + 18 * s, y - 8 * s), (x + 24 * s, y + 4 * s),
          (x + 14 * s, y + 14 * s), (x - 14 * s, y + 14 * s)]
    out += vol(art, bl, c, '#ffffff', .38, .25, .9, edge=.3, hl=.3)
    back, hd = _head(art, bw, 'serene', lean=True)
    hx, hy = x - 8 * s * side, y - 12 * s
    out.append(group(back + hd, f'translate({num(hx)} {num(hy)}) scale({num(.34 * s)}) translate(-64 -60)'))
    out += pcrease(art, [(x - 14 * s, y + 2 * s), (x, y + 5 * s), (x + 16 * s, y)], 1.6 * s, deeper(c['base'], .3), .35)
    if bottle:
        bx, by = hx + 14 * s * side, hy + 4 * s
        out.append(path(cd([(bx - 3 * s, by - 1 * s), (bx + 10 * s, by - 9 * s), (bx + 13 * s, by - 5 * s), (bx + 1 * s, by + 3 * s)], k=.5),
                        art.lin([(0, '#ffffff'), (1, '#dfe8f2')])))
        out.append(path(cd([(bx + 2 * s, by - 3 * s), (bx + 10 * s, by - 8.4 * s), (bx + 12 * s, by - 5.6 * s), (bx + 4 * s, by)], k=.5),
                        '#fff6e0'))
        out.append(path(cd([(bx - 6 * s, by + 1 * s), (bx - 3 * s, by - 2 * s), (bx, by + 1.4 * s), (bx - 3 * s, by + 3 * s)], k=.6), '#ffb43a'))
    return out


@reg('1f931')
def breast_feeding(art, tone, g):
    """🤱 breast-feeding: a woman holding her baby close against her chest, wrapped in a soft blanket, looking down
    at it tenderly."""
    who = Who(tone, 'w', hair='wa')
    m = who.m
    arms = [([(22, 112), (34, 134), (70, 122)], 9.5, 7.6)]
    body_ = arm_body(art, who, '#9a6be0', arms, kind='crew', front=(0,))
    baby = baby_bundle(art, tone, 70, 112, 1.25, '#ffd0e0')
    hnd = hand(art, m, 'back', 84, 120, 70, .9, arm=([(66, 125)], 6.4, 5))
    hnd += cuff(art, '#9a6be0', (67, 124.6), (34, 134), 7.4)
    return bust(art, who, body_parts=body_, face='serene', front=baby + hnd)


@reg('1f37c')
def feeding_baby(art, tone, g):
    """🍼 feeding a baby: the baby in the crook of the arm, the bottle held to its mouth."""
    g = g or 'n'
    who = W(tone, g, 'wb')
    col = {'n': '#2fb59a', 'm': '#4a86e6', 'w': '#e8577a'}[g]
    m = who.m
    arms = [([(22, 112), (34, 134), (70, 122)], 9.5, 7.6), ([(104, 106), (122, 124), (112, 104)], 9.5, 7.2)]
    body_ = arm_body(art, who, col, arms, kind='crew', front=(0, 1))
    baby = baby_bundle(art, tone, 62, 112, 1.25, '#bfe4ff', side=1)
    # a bigger bottle with its milk and a bright ring, held by the near hand: the bare wrist out of the sleeve's cuff
    feed = bottle(art, 55, 100, 104, 74, 15, ring='#ff7a3a') + hand(art, m, 'fist', 98, 88, -58, 1.0, arm=([(112, 104.5)], 6, 5.2))
    feed += cuff(art, col, (112, 104.5), (122, 124), 7.2)
    return bust(art, who, body_parts=body_, face='smile', front=baby + feed)
