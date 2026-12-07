"""SavEmojis Color — food, drink and activities.

Owns the emoji group(s): "Food & Drink", "Activities". `drawings()` returns {file name: list of SVG elements}; file names are
the code points in lowercase hex joined by "-", without fe0f (as in data/emoji-test.txt minus fe0f).
"""

from kit import *  # noqa: F401,F403

# The drawings live in helper modules (tools/sets/_food_*.py): plants (fruit, vegetables), dishes (prepared and asian food),
# sweets (sweets, drinks, dishware), events (events, award medals), sports, games (games, arts & crafts).


def pizza():
    """🍕 a slice of pizza, the tip down: the puffy golden crust, melted cheese over a rim of tomato with a drip at the
    side, pepperoni, a basil leaf."""
    from sets._food_kit import tr, C, P, leaf, shine
    def side(p0, p1, n=7, a=1.6):
        return [(p0[0] + (p1[0] - p0[0]) * i / n + (a if i % 2 else -a * .5), p0[1] + (p1[1] - p0[1]) * i / n) for i in range(1, n)]
    sauce = [(16, 28), (112, 28), *side((112, 28), (66, 122), 7, 0), (62, 122), *side((62, 122), (16, 28), 7, 0)]
    cheese = [(20, 30), (108, 30), *side((108, 30), (64, 116)), (64, 116), *side((64, 116), (20, 30))]
    out = [path(smooth_d(sauce), '#9e2a1a', transform=tr(3, 3.5)), path(smooth_d(sauce), '#d8452e'), path(smooth_d(cheese), '#ffd45a'),
           path('M92 58C96 58 98 62 97 68C96 74 92 74 91 68Z', '#ffd45a'), ellipse(64, 56, 30, 10, '#ffe38a', .7)]
    for x, y, r in ((44, 46, 9), (78, 50, 9), (60, 76, 8.5), (64, 102, 6)):
        out += C(x, y, r, ('#c8322e', '#8e1f1a'), 1.5) + [circle(x - 3, y - 2, 1.2, '#8e1f1a'), circle(x + 2, y + 3, 1.2, '#8e1f1a'),
                                                       circle(x - 3, y - 3.5, r * .3, WHITE, .3)]
    out += leaf(82, 72, 14, 6, 30, ('#4f9e3a', '#2f7a24'), False) + leaf(40, 64, 12, 5, 160, ('#4f9e3a', '#2f7a24'), False)
    crust = 'M10 24C10 14 30 10 64 10C98 10 118 14 118 24C118 32 110 36 64 36C18 36 10 32 10 24Z'
    out += P(crust, ('#e3a04a', '#b0702a'), 3) + [path('M18 20C30 14 98 14 110 20C98 18 30 18 18 20Z', '#f4c578'),
                                                  circle(34, 26, 1.4, '#b0702a'), circle(70, 28, 1.4, '#b0702a'), circle(96, 25, 1.4, '#b0702a'),
                                                  shine(30, 18, 10, 2.4, -6, .5)]
    return out


def party_popper():
    cone = path('M16 116L44 48L84 88Z', '#ffc83a')
    stripes = [path('M27 90L36 68L58 90L49 94Z', '#7b55e0'), path('M19 109L23 100L36 112L28 114Z', '#7b55e0')]
    confetti = [rect(64, 18, 6, 18, 3, '#ff6f9a', rotate=(30, 67, 27)), rect(96, 42, 6, 18, 3, '#4fb3f0', rotate=(-40, 99, 51)),
                circle(86, 20, 5, '#5cb34a'), circle(110, 70, 5, '#ffc83a'), circle(54, 34, 4, '#4fb3f0'),
                band(98, 24, 10, 4.5, 120, 300, '#e0403b'), band(80, 104, 9, 4.5, 280, 460, '#7b55e0')]
    return [path('M18 120L46 52L86 92Z', '#d98a1c'), cone] + stripes + [ellipse(40, 66, 3, 9, WHITE, .45, 22)] + confetti


def drawings():
    import importlib
    out = {}
    out['1f355'] = pizza()
    out['1f389'] = party_popper()
    for mod in ('plants', 'dishes', 'sweets', 'events', 'sports', 'games'):
        try:
            m = importlib.import_module(f'sets._food_{mod}')
        except ModuleNotFoundError as e:
            if e.name != f'sets._food_{mod}':
                raise
            continue
        out.update(m.drawings())
    return out
