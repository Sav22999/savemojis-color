"""SavEmojis Color 3D — symbols: keycaps (one keyboard key for all of them), the input keys, the letter keys and
the Japanese keys (raised white glyphs drawn with the pen)."""

from sets3d_b._symbols_base import *  # noqa: F401,F403

KEY = PAL['key']


# ---------------------------------------------------------------- keycaps

def keycap(text, size=56, t=11.5, max_w=70):
    """A keyboard key: the skirt sloping down on every side (lit at the top, in shade at the bottom), the slightly
    dished top face, the legend raised on it."""
    def draw(art):
        out = [rect(8, 13, 112, 110, 24, side_fill(art, KEY)),
               rect(8, 8, 112, 110, 24, art.lin([(0, '#c2cee6'), (.22, '#8d9fc4'), (1, '#5f7299')])),
               rect(19, 14, 90, 88, 17, art.lin([(0, '#53668f'), (.2, '#677ba5'), (1, '#7a8db6')])),
               rect(19, 14, 90, 88, 17, art.rad([(0, '#ffffff', .14), (.6, '#ffffff', .04), (1, '#ffffff', 0)], .4, .3, .7))]
        out += glass(art, rounded_pts([(8, 8), (120, 8), (120, 118), (8, 118)], 24), KEY['tint'], hl=.45, dots=0,
                     element=lambda f: rect(8, 8, 112, 110, 24, f))
        d = text_d(text, 64, 57, size, t, max_w)
        out += fitted(emboss(art, d, KEY, dx=1.5, dy=3.5, op=.5), d, 66, 64, 64, 57, 1.4)
        return out
    return draw


# ---------------------------------------------------------------- input keys

def two_rows(top, bottom, key='blue', size=32, t=8):
    def draw(art):
        d = text_d(top, 64, 42, size, t, 86) + text_d(bottom, 64, 82, size, t, 86)
        return on_button(art, key, d, fit=(88, 84))
    return draw


def word(key, text, size, t, max_w=86, cy=CY):
    return lambda art: on_button(art, key, text_d(text, 64, cy, size, t, max_w), fit=(94, 76))


def info(art):
    """ℹ️: the lowercase i of information points, with its dot."""
    d = dot_d((64, 30), 9.5) + rrect_d(56, 46, 16, 52, 6) + rrect_d(48, 46, 18, 11, 4) + rrect_d(48, 88, 32, 11, 4)
    return on_button(art, 'blue', d, fit=(60, 82))


def circled_m(art):
    d = text_d('M', 64, 61, 56, 12)
    return disc_button(art, 'blue') + fitted(emboss(art, d, 'blue'), d, 70, 64, 64, 61)


def kanji(ch, key, size=74, t=7.5):
    return lambda art: on_button(art, key, text_d([ch], 64, 62, size, t), fit=(88, 86))


def kanji_disc(ch):
    return lambda art: disc_button(art, 'red') + fitted(emboss(art, text_d([ch], 64, 61, 66, 7), 'red'), text_d([ch], 64, 61, 66, 7), 72, 72, 64, 61)


DRAW = {
    '23-20e3': keycap('#', 62),
    '2a-20e3': keycap('*', 64),
    '1f51f': keycap('10', 50, 10.5, 70),
    '1f520': two_rows('AB', 'CD'),
    '1f521': lambda art: on_button(art, 'blue', text_d('ab', 64, 34, 42, 8, 84) + text_d('cd', 64, 76, 42, 8, 84)),
    '1f522': two_rows('12', '34'),
    '1f523': lambda art: on_button(art, 'blue', text_d('&%', 64, 42, 32, 8, 86) + text_d('#♪', 64, 82, 32, 8, 86)),
    '1f524': lambda art: on_button(art, 'blue', text_d('abc', 64, 50, 46, 8.5, 90)),
    '1f170': word('red', 'A', 66, 14),
    '1f18e': word('red', 'AB', 56, 12.5),
    '1f171': word('red', 'B', 66, 14),
    '1f17e': word('red', 'O', 66, 14),
    '1f191': word('red', 'CL', 54, 12),
    '1f198': word('red', 'SOS', 46, 10, 92),
    '1f192': word('blue', 'COOL', 40, 8, 94),
    '1f193': word('blue', 'FREE', 40, 8, 94),
    '1f195': word('blue', 'NEW', 42, 9.5, 90),
    '1f197': word('blue', 'OK', 54, 12),
    '1f199': word('blue', 'UP!', 48, 10.5, 90),
    '1f17f': word('blue', 'P', 66, 14),
    '2139': info,
    '1f194': word('purple', 'ID', 56, 12.5),
    '1f196': word('orange', 'NG', 54, 12),
    '1f19a': word('orange', 'VS', 54, 12),
    '24c2': circled_m,
    '1f201': kanji('ココ', 'blue', 68),
    '1f202': kanji('サ', 'blue'),
    '1f237': kanji('月', 'orange'),
    '1f236': kanji('有', 'orange'),
    '1f22f': kanji('指', 'green'),
    '1f250': kanji('得', 'red'),
    '1f239': kanji('割', 'red'),
    '1f21a': kanji('無', 'orange'),
    '1f232': kanji('禁', 'red'),
    '1f251': kanji('可', 'red'),
    '1f238': kanji('申', 'orange'),
    '1f234': kanji('合', 'red'),
    '1f233': kanji('空', 'blue'),
    '3297': kanji_disc('祝'),
    '3299': kanji_disc('秘'),
    '1f23a': kanji('営', 'orange'),
    '1f235': kanji('満', 'red'),
}
DRAW.update({f'{0x30 + i:x}-20e3': keycap(str(i)) for i in range(10)})
