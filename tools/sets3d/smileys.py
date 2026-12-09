"""SavEmojis Color 3D (style B) — the group "Smileys & Emotion": faces, cat faces, monkeys, hearts, emotion symbols.

`drawings()` returns {file name: list of SVG elements}, like sample.py. The approved sample emojis of this group
(😀 🤔 ❤️) are reused as they are, and 😂 😍 🥳 😎 😭 😴 are the sample drawings with their key element made
bigger (_smileys_bold.py); every other one is drawn in the modules _smileys_*.py with the
face vocabulary of _smileys_kit.py (the sample's face sphere and features). The style is in STYLE3D.md.
"""

from kit3d import Art, group, mark
from sets3d import _faces3d, _symbols3d, _hands_new
from sets3d._smileys_kit import compact, smooth_pts
from sets3d._smileys_hands import hand_rim, POINT

MODULES = ('_smileys_smiling', '_smileys_affection', '_smileys_neutral', '_smileys_unwell', '_smileys_concerned',
           '_smileys_negative', '_smileys_hands', '_smileys_costume', '_smileys_cats', '_smileys_hearts',
           '_smileys_emotion', '_smileys_bold')


def makers():
    out = {}
    for mod in MODULES:
        try:
            m = __import__(f'sets3d.{mod}', fromlist=['DRAW'])
        except ModuleNotFoundError as e:
            if e.name != f'sets3d.{mod}':
                raise
            continue
        out.update(m.DRAW)
    # the approved sample drawings, unchanged (😂 😍 🥳 😎 😭 😴 come from _smileys_bold: the same drawings with
    # their key element made more evident, as the owner asked)
    out['1f600'] = _faces3d.FACES['1f600']
    out['1f914'] = thinking_rim
    out['2764'] = _symbols3d.DRAW['2764']
    return out


def thinking_rim(art):
    """🤔 exactly as approved (_hands_new), with only the trial rim of the smiley hands under its hand (HAND_RIM)."""
    parts = _hands_new.DRAW['1f914'](art)
    rim = hand_rim(smooth_pts(POINT, 3), '#a8560c')        # the hand of 🤔 has the outline POINT, unmoved
    # (the approved drawing as it is, 4 % smaller from near the top so the fist clears the bottom edge)
    return [group(parts[:6] + mark('hand', rim + parts[6:]), 'translate(64 24) scale(.96) translate(-64 -24)')]


def drawings():
    result = {}
    for name, fn in makers().items():
        art = Art(name)
        result[name] = compact(art.done(fn(art)))
    return result
