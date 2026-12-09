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
    for mod in ('_hands_draw', '_hands_draw2', '_hands_draw3', '_hands_two3d', '_hands_body3d', '_hands_parts3d'):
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


def _tenths(v):
    return int(round(float(v) * 10))


def _fmt(t):
    """A length in tenths, written as short as possible: 5 -> '.5', -12 -> '-1.2', 30 -> '3'."""
    if t % 10 == 0:
        return str(t // 10)
    s = f'{abs(t) / 10:.1f}'.lstrip('0')
    return ('-' if t < 0 else '') + s


def _join(nums):
    out = ''
    for n in nums:
        if out and not n.startswith('-') and not (n.startswith('.') and '.' in out.split()[-1].split('-')[-1]):
            out += ' '
        out += n
    return out


def _relative(d):
    """M/C/L/Z path data rewritten with relative commands (the same points on the 0.1 grid, fewer characters):
    each segment as offsets from the current point, a repeated command letter left out."""
    toks = re.findall(r'[MCLZ]|-?\d*\.?\d+', d)
    if not toks or toks[0] != 'M' or any(c.isalpha() and c not in 'MCLZ' for c in toks) or re.search(r'\.\d\d', d):
        return d                                       # finer data (a unit shape scaled by a transform): as it is
    out, cmd, i = [], None, 0
    cx = cy = sx = sy = 0
    last = None
    while i < len(toks):
        t = toks[i]
        if t in 'MCLZ':
            cmd = t
            i += 1
            if t == 'Z':
                out.append('z')
                cx, cy, last = sx, sy, 'z'
            continue
        n = {'M': 2, 'L': 2, 'C': 6}[cmd]
        vals = [_tenths(v) for v in toks[i:i + n]]
        i += n
        if cmd == 'M':
            if not out:
                letter, nums = 'M', [_fmt(vals[0]), _fmt(vals[1])]
            else:
                letter, nums = 'm', [_fmt(vals[0] - cx), _fmt(vals[1] - cy)]
            cx, cy = sx, sy = vals
            cmd = 'L'                                  # coordinates after an M are line-tos
            out.append(letter + _join(nums))
            last = 'l' if letter == 'm' else 'L'       # after 'M' the implicit coordinates would be absolute
            continue
        rel = [v - (cx if k % 2 == 0 else cy) for k, v in enumerate(vals)]
        letter = cmd.lower()
        body = _join([_fmt(v) for v in rel])
        if last == letter:
            out.append(body if body.startswith('-') else ' ' + body)
        else:
            out.append(letter + body)
        last = letter
        cx, cy = vals[-2], vals[-1]
    return ''.join(out)


def _rot(m):
    """An ellipse turned by a; turned by a +- 180 it is the same ellipse: keep the angle within -90..90."""
    a = float(m.group(1))
    while a > 90:
        a -= 180
    while a < -90:
        a += 180
    return f'rotate({a:g} {m.group(2)})'


def compact(els):
    """Path data with one decimal (0.05 of a unit on a 128 grid: invisible), written with relative commands; numbers
    without their leading zero; radial gradients without the default centre and radius: the files stay small, the
    drawing is the same."""
    out = []
    for e in els:
        if isinstance(e, str):
            e = re.sub(r'd="([^"]*)"', _round_d, e)
            e = re.sub(r' d="([^"]*)"', lambda m: f' d="{_relative(m.group(1))}"', e)
            e = e.replace(' cx="0.5" cy="0.5" r="0.5"', '')
            e = re.sub(r'="(-?)0\.(\d)', r'="\1.\2', e)
            if e.startswith('<ellipse'):
                e = re.sub(r'rotate\((-?[\d.]+) ([^)]*)\)', _rot, e)
        out.append(e)
    return out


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
