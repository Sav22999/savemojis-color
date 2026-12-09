"""SavEmojis Color 3D, version B — the set `hands`: every People & Body emoji of the subgroups hand-fingers-open,
hand-fingers-partial, hand-single-finger, hand-fingers-closed, hands, hand-prop and body-parts, with the five skin
tones where Unicode has them (and the 20 mixed handshakes). `drawings()` returns {file name: list of SVG elements},
like sample.py.

- 👍 👋 🙏 are the hands the owner approved (_hands_new.thumbs_a2, _hands3d.waving, _hands_new.praying_a2), drawn
  for every tone with the ramp of that tone (skin_ramp(tone)).
- The other hands are drawn one by one in _hands_draw*.py (one function per emoji, from its own meaning and pose);
  what is not drawn there yet falls back to the flat gesture rendered as one 3D solid (_hands_render.py).
- Body parts: _hands_body3d.py.
"""

import re

from kit3d_b import Art, skin_ramp
import kit as FK
from sets3d_b import _hands_new as HN
from sets3d_b import _hands3d as H3
from sets3d_b import _hands_render as HR
from sets import hands as FH

TONES = ['', '1f3fb', '1f3fc', '1f3fd', '1f3fe', '1f3ff']

APPROVED = {
    '1f44d': lambda art, m: HN.thumbs_a2(art, m),
    '1f44b': lambda art, m: H3.waving(art, m),
    '1f64f': lambda art, m: HN.praying_a2(art, m),
}


def _modules():
    """The emoji-by-emoji drawings: {code: fn(art, tone) -> elements}, later modules win."""
    out = {}
    for mod in ('_hands_draw', '_hands_draw2', '_hands_draw3', '_hands_two3d', '_hands_body3d'):
        try:
            m = __import__(f'sets3d_b.{mod}', fromlist=['DRAW'])
        except ModuleNotFoundError:
            continue
        out.update(getattr(m, 'DRAW', {}))
    return out


_NUM = re.compile(r'-?\d+\.\d{2,}')


def _round_d(m):
    d = _NUM.sub(lambda n: f'{float(n.group(0)):.1f}'.rstrip('0').rstrip('.'), m.group(1))
    # a polyline: drop the points that the rounding made equal to the previous one
    d = re.sub(r'L(-?[\d.]+) (-?[\d.]+)(?:L\1 \2)+', r'L\1 \2', d)
    return f'd="{_thin(d)}"'


_POLY = re.compile(r'^M-?[\d.]+ -?[\d.]+(?:L-?[\d.]+ -?[\d.]+)+Z$')


def _rdp(pts, eps):
    """Douglas-Peucker: the fewest points within eps of the polyline."""
    if len(pts) < 3:
        return pts
    (x0, y0), (x1, y1) = pts[0], pts[-1]
    dx, dy = x1 - x0, y1 - y0
    L = (dx * dx + dy * dy) ** .5 or 1e-9
    i, dmax = 0, -1.0
    for k in range(1, len(pts) - 1):
        d = abs((pts[k][0] - x0) * dy - (pts[k][1] - y0) * dx) / L
        if d > dmax:
            i, dmax = k, d
    if dmax <= eps:
        return [pts[0], pts[-1]]
    return _rdp(pts[:i + 1], eps)[:-1] + _rdp(pts[i:], eps)


def _thin(d, eps=.2):
    if len(d) < 120 or not _POLY.match(d):
        return d
    nums = [float(v) for v in re.findall(r'-?[\d.]+', d)]
    pts = list(zip(nums[::2], nums[1::2]))
    # a closed outline: cut it in two at the point farthest from the start, thin each half
    x0, y0 = pts[0]
    far = max(range(len(pts)), key=lambda k: (pts[k][0] - x0) ** 2 + (pts[k][1] - y0) ** 2)
    if far == 0:
        return d
    pts = _rdp(pts[:far + 1], eps)[:-1] + _rdp(pts[far:] + [pts[0]], eps)[:-1]
    f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
    return 'M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in pts) + 'Z'


def compact(els):
    """Path data with one decimal (0.05 of a unit on a 128 grid: invisible), so that the files stay small."""
    return [re.sub(r'd="([^"]*)"', _round_d, e) if isinstance(e, str) else e for e in els]


def name(code, tone):
    return code if not tone else f'{code}-{tone}'


def drawings():
    own = _modules()
    flat = FH.drawings()           # only for the list of file names and the fallbacks
    out = {}
    for fname in flat:
        parts = fname.split('-')
        art = Art(fname)
        if fname.startswith('1faf1-') and '200d' in parts:          # a mixed handshake: 1faf1-T1-200d-1faf2-T2
            t1, t2 = parts[1], parts[4]
            fn = own.get('handshake')
            els = fn(art, t1, t2) if fn else HR.use(lambda t: FH.W.handshake(t1, t2), '', art)
            out[fname] = compact(art.done(els))
            continue
        tone = parts[-1] if parts[-1] in TONES[1:] else ''
        code = fname[:-len(tone) - 1] if tone else fname
        if code in APPROVED:
            out[fname] = art.done(APPROVED[code](art, skin_ramp(tone)))
        elif code in own:
            out[fname] = art.done(own[code](art, tone))
        else:
            fn = FH.GESTURES.get(code) or FH.TONED.get(code)
            if fn is not None:
                out[fname] = art.done(HR.use(fn, tone, art))
            else:
                out[fname] = art.done(HR.use(lambda t: FH.PLAIN[code](), '', art))
        out[fname] = compact(out[fname])
    return out
