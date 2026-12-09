"""SavEmojis Color 3D (style B) — objects: books and paper (📔 📕 📖 📗 📘 📙 📚 📓 📒 📃 📜 📄 📰 🗞️ 📑 🔖 🏷️).

Closed books stand facing us with the page block showing at the right and the bottom, the rounded spine on the
left: one cover board of one material, the pages a cream block with a few page lines."""

from sets3d._objects_k import *  # noqa: F401,F403

CREAM = dict(hi='#ffffff', light='#fffdf6', base='#f6efdf', shade='#e2d6bc', deep='#bfae8a', bounce='#d8cab0')


def text_lines(x, y, w, n, gap=7, col='#a8a29a', op=.85, last=.6, h=2.6):
    out = []
    for k in range(n):
        ww = w * (last if k == n - 1 else (1 if k % 3 else .92))
        out.append(rect(x, y + k * gap, ww, h, h / 2, col, op))
    return out


def page_lines(x0, y0, x1, y1, n, col='#c8b894', op=.6):
    return [rect(x0, y0 + (y1 - y0) * (k + 1) / (n + 1), x1 - x0, .9, 0, col, op) for k in range(n)]


def closed_book(art, base, label=True, cover=None, hi=None):
    m = M(base, hi)
    sm = soft(m)
    out = [shadow(art, 68, 120, 46, 5, .25)]
    out.append(path(poly_d(rrect_pts(28, 16, 84, 103, 6)), lg(art, [(0, sm['shade']), (1, sm['deep'])], (28, 16), (112, 119))))
    out.append(path(poly_d(rrect_pts(24, 13, 85, 101, 3)), lg(art, [(0, CREAM['light']), (1, CREAM['shade'])], (24, 13), (109, 114))))
    for k in range(4):
        out.append(rect(97 + k * 2.6, 18, .9, 92, 0, '#c8b894', .7))
        out.append(rect(30, 106 + k * 2, 64, .9, 0, '#c8b894', .7))
    front = rrect_pts(16, 8, 80, 98, 6)
    out += slab(art, front, (1.5, 2), m, face=cover or lg(art, [(0, sm['light']), (.55, sm['base']), (1, sm['shade'])], (16, 8), (96, 106)),
                hl=.4, dots=1, edge=.3)
    # the rounded spine on the left with its hinge groove
    out.append(path(poly_d(rrect_pts(16, 8, 12, 98, 6)[:14] + [(28, 106), (28, 8)]), lg(art, [(0, sm['shade']), (.4, sm['light']), (1, sm['base'])], (16, 0), (28, 0))))
    out += fold(art, [(29, 10), (29.5, 58), (29, 104)], 1.6, sm['deep'], .5)
    if label:
        out.append(rect(42, 26, 40, 18, 3, lg(art, [(0, '#ffffff'), (1, '#e8e2d6')], (42, 26), (82, 44))))
        out += text_lines(48, 32, 28, 2, 6, '#b8b0a4')
    return out


def closed_red(art):
    return closed_book(art, '#e8303a', hi='#ffb0b0')


def green_book(art):
    return closed_book(art, '#2fb04a', hi='#c0f0c0')


def blue_book(art):
    return closed_book(art, '#2f86e8', hi='#c0dcff')


def orange_book(art):
    return closed_book(art, '#ff8a1a', hi='#ffd8a8')


def notebook(art):
    # the composition notebook: a black marbled cover, a white label, a black cloth spine
    out = closed_book(art, '#2a2e35', label=False, hi='#8a909a')
    for x, y, rx, ry, a in ((46, 64, 8, 4, 20), (76, 84, 10, 5, -30), (60, 96, 6, 3, 40), (86, 54, 7, 4, 60), (42, 90, 6, 3, -10),
                            (70, 24, 9, 4, 15)):
        out.append(ellipse(x - 2, y - 2, rx * .8, ry * .6, '#c8ccd4', .22, a))
    out.append(rect(40, 34, 44, 24, 3, lg(art, [(0, '#ffffff'), (1, '#e8e2d6')], (44, 36), (88, 60))))
    out += text_lines(46, 41, 32, 2, 7, '#8a96a8')
    return out


def ledger(art):
    out = closed_book(art, '#ffc21e', label=False, hi='#fff2b0')
    out.append(rect(42, 28, 42, 20, 3, lg(art, [(0, '#ffffff'), (1, '#e8e2d6')], (42, 28), (84, 48))))
    out += text_lines(48, 34, 30, 2, 6, '#b8a880')
    # the wire spiral along the spine
    for k in range(9):
        y = 16 + k * 11
        out.append(path(band_d(22, y + 3, 6, 2.4, 140, 400), lg(art, [(0, '#ffffff'), (1, '#6e7684')], (18, y - 3), (30, y + 9))))
        out.append(circle(28, y + 3, 1.6, '#5a4a20', .5))
    return out


def decorative_notebook(art):
    out = closed_book(art, '#c8408a', label=False, hi='#ffc0e0')
    gold = lg(art, [(0, '#fff2b0'), (.5, '#e8b030'), (1, '#a87010')], (36, 18), (96, 104))
    frame = rrect_pts(36, 16, 54, 84, 4)
    inner = rrect_pts(39, 19, 48, 78, 3)[::-1]
    out.append(path(poly_d(frame) + poly_d(inner), gold))
    st = [polar(63, 58, 14 if i % 2 == 0 else 5, i * 45 - 90) for i in range(8)]
    out.append(path(poly_d(st), gold))
    out.append(circle(63, 58, 4, art.ball(M('#2fb0e8'))))
    for x, y in ((42, 22), (84, 22), (42, 94), (84, 94)):
        out.append(circle(x, y, 2.6, art.ball(GOLD)))
    return out


def open_book(art):
    out = [shadow(art, 64, 116, 58, 5, .25)]
    blue = M('#2f6fd6')
    # the cover under the pages, the two page blocks curving up from the gutter, lines of text
    out.append(path(smooth_d([(4, 36), (40, 32), (64, 42), (88, 32), (124, 36), (124, 104), (88, 100), (64, 110), (40, 100), (4, 104)], k=.4),
                    lg(art, [(0, '#4a8af0'), (1, '#1a4aa8')], (0, 30), (0, 110))))
    for s in (-1, 1):
        pts = [(64, 40), (64 + s * 20, 26), (64 + s * 52, 26), (64 + s * 56, 30), (64 + s * 56, 96), (64 + s * 52, 94), (64 + s * 20, 94), (64, 104)]
        if s > 0:
            pts = pts
        sh = (lg(art, [(0, '#e8dcc4'), (.2, '#fffaf0'), (1, '#f6efdf')], (64, 0), (8, 0)) if s < 0 else
              lg(art, [(0, '#d8c8a8'), (.25, '#f6efdf'), (1, '#ece2cc')], (64, 0), (120, 0)))
        out.append(path(smooth_d(pts, k=.5), sh))
        for k in range(6):
            y = 40 + k * 8.4
            x0, x1 = (64 + s * 12, 64 + s * 48)
            out.append(path(poly_d(strip_pts(smooth_pts([(min(x0, x1), y + (3 if s < 0 else 0)), ((x0 + x1) / 2, y - 1.5), (max(x0, x1), y + (0 if s < 0 else 3))], 4, closed=False), 2.2)),
                            '#a8a090', .75))
    out += fold(art, [(64, 40), (64, 70), (64, 104)], 3, '#8a7a5a', .45)
    for k in range(3):
        out.append(path(poly_d(strip_pts([(8 + k * 1.2, 96 + k * 2.4), (60, 98 + k * 2.4), (64, 104 + k * 2)], .8)), '#c8b894', .7))
        out.append(path(poly_d(strip_pts([(68, 104 + k * 2), (72, 98 + k * 2.4), (120 - k * 1.2, 96 + k * 2.4)], .8)), '#c8b894', .7))
    out.append(glass(art, [(8, 26), (120, 26), (120, 96), (8, 96)], '#ffffff', hl=.25, dots=0, edge=0))
    return out


def books(art):
    out = [shadow(art, 64, 118, 58, 5, .25)]
    # three books lying in a stack, seen from the spine side: each a cover with the page edges at the right
    for (x0, y0, w, h, base) in ((14, 84, 96, 28, '#e8303a'), (22, 56, 90, 26, '#2f86e8'), (16, 30, 88, 24, '#2fb04a')):
        m = M(base)
        sm = soft(m)
        out.append(path(poly_d(rrect_pts(x0 + w - 6, y0 + 3, 12, h - 6, 2)), lg(art, [(0, CREAM['light']), (1, CREAM['shade'])], (0, y0), (0, y0 + h))))
        for k in range(3):
            out.append(rect(x0 + w - 6, y0 + 6 + k * (h - 12) / 2, 11, .8, 0, '#c8b894', .7))
        sp = rrect_pts(x0, y0, w, h, 6)
        out.append(path(poly_d(sp), lg(art, [(0, sm['light']), (.5, sm['base']), (1, sm['deep'])], (0, y0), (0, y0 + h))))
        for yy in (y0 + 5, y0 + h - 7):
            out.append(rect(x0 + 10, yy, w - 24, 2.4, 1.2, '#ffd23a', .9))
        out.append(rect(x0 + 24, y0 + h / 2 - 4, w - 52, 8, 2, '#ffffff', .85))
        out.append(glass(art, sp, lighter(base, .5), hl=.3, dots=1, edge=.2))
    return out


def page_facing_up(art):
    out = [shadow(art, 66, 120, 40, 4, .2)]
    # a sheet with its top right corner folded down: a big dog-ear, the fold's back face in shade
    sheet = [(20, 8), (78, 8), (108, 38), (108, 116), (20, 116)]
    out += slab(art, sheet, (2, 3), PAPER, hl=.3, edge=.2)
    out.append(path(poly_d([(78, 38), (108, 38), (104, 43), (80, 43)]), '#6a5a3a', .22))
    out.append(path(poly_d([(78, 8), (78, 38), (108, 38)]), lg(art, [(0, '#ffffff'), (.5, '#e8e0d0'), (1, '#c0b49c')], (78, 38), (96, 20))))
    out += text_lines(32, 50, 60, 8, 7.6, '#a8a29a')
    out += text_lines(32, 20, 36, 3, 7.6, '#a8a29a', last=.8)
    return out


def page_with_curl(art):
    out = [shadow(art, 66, 120, 42, 4, .22)]
    # the sheet whose bottom edge rolls up and over towards us in a big curl: its back side shows, shaded,
    # and the roll casts a shadow on the page
    sheet = [(20, 8), (108, 8), (108, 92), (20, 96)]
    out.append(path(poly_d([(22, 10), (110, 10), (110, 94), (22, 98)]), '#bdb4a2', .5))
    out.append(path(poly_d(sheet), lg(art, [(0, '#ffffff'), (.7, '#f7f4ee'), (1, '#e2dccf')], (20, 8), (108, 96))))
    out += text_lines(32, 22, 64, 7, 7.6, '#a8a29a')
    out.append(path(poly_d([(20, 86), (108, 82), (108, 92), (20, 96)]), lg(art, [(0, '#6a5a3a', 0), (1, '#6a5a3a', .3)], (0, 82), (0, 94))))
    a_, b_ = (31, 101), (97, 97)   # the roll is the page's own bottom edge: the same width as the page
    out.append(path(capsule_d((a_[0] + 1, a_[1] + 4), (b_[0] + 1, b_[1] + 4), 11), '#5a4a2a', .2))
    out.append(path(capsule_d(a_, b_, 11), lg(art, [(0, '#ffffff'), (.4, '#f2ece0'), (.8, '#c8bca2'), (1, '#a89a7e')], (0, 88), (0, 113))))
    out.append(ellipse(a_[0] - 5, a_[1], 5.4, 10.5, lg(art, [(0, '#e8e0d0'), (1, '#b0a284')], (16, 92), (28, 112))))
    out.append(path(ring_d(a_[0] - 4.6, a_[1], 3.2, 1.5, 1.8), '#8a7a5a', .7))
    out.append(path(capsule_d((32, 94), (96, 90.4), 1.8), WHITE, .8))
    return out


def scroll(art):
    out = [shadow(art, 64, 120, 46, 5, .22)]
    parch = M('#f2dcaa', '#fff6dc')
    sm = soft(parch)
    out.append(path(poly_d([(24, 22), (104, 22), (104, 106), (24, 106)]), lg(art, [(0, sm['light']), (.6, sm['base']), (1, sm['shade'])], (24, 22), (104, 106))))
    out += text_lines(34, 36, 60, 8, 8, '#b89a6a')
    out.append(blob(art, 82, 92, 16, 10, '#c8a060', .25))
    for y in (22, 106):
        out.append(path(poly_d(rrect_pts(14, y - 9, 100, 18, 9)), art.tube(parch, 0, y - 9, 0, y + 9, user=True) if False else
                        lg(art, [(0, '#fff6dc'), (.35, '#f2dcaa'), (1, '#b8945a')], (0, y - 9), (0, y + 9))))
        out.append(ellipse(14, y, 5, 9, lg(art, [(0, '#c8a060'), (1, '#8a6a3a')], (9, 0), (19, 0))))
        out.append(ellipse(14, y, 2.4, 5, '#6a4a20', .6))
        out.append(rect(20, y - 6, 88, 2.4, 1.2, WHITE, .4))
    return out


def newspaper(art):
    out = [shadow(art, 66, 120, 50, 5, .22)]
    sheet = rrect_pts(10, 12, 108, 102, 3)
    out += slab(art, sheet, (2, 4), PAPER, hl=.3, edge=.2)
    out.append(rect(18, 20, 92, 12, 2, '#2a2e35'))
    out.append(rect(18, 36, 92, 2, 1, '#2a2e35', .6))
    out.append(rect(18, 44, 44, 32, 2, lg(art, [(0, '#8ad0ff'), (1, '#4a8ef0')], (18, 44), (62, 76))))
    out.append(path(poly_d([(18, 76), (18, 64), (30, 54), (42, 64), (50, 58), (62, 68), (62, 76)]), '#4cb848'))
    out.append(circle(52, 52, 4, '#fff2a0'))
    out += text_lines(68, 46, 42, 4, 7.6, '#a8a29a', last=.8)
    out += text_lines(18, 84, 92, 3, 7.6, '#a8a29a', last=.7)
    out += fold(art, [(64, 14), (64.5, 60), (64, 112)], 2, '#8a7a5a', .2)
    return out


def rolled_newspaper(art):
    out = [shadow(art, 64, 114, 52, 5, .22)]
    # built lying along x and turned: the paper tube shaded round its length (light on top), the front page
    # showing a bold headline, a photo and columns of print, the red rubber band, the open end with its spiral
    g = []
    L, R = 22, 9
    g.append(path(poly_d([(-48, -L + 2.5), (50, -L + 2.5), (50, L + 2.5)] + ellipse_pts(-48, 2.5, R, L, 12, a0=90, a1=270)), '#3a3020', .25))
    body = [(-48, -L), (50, -L), (50, L)] + ellipse_pts(-48, 0, R, L, 12, a0=90, a1=270)
    g.append(path(poly_d(body), lg(art, [(0, '#ffffff'), (.35, '#f6f2ea'), (.75, '#ddd4c4'), (1, '#b8ad98')], (0, -L), (0, L))))
    g.append(rect(-42, -15, 46, 7, 1.5, '#2a2e35', .9))
    g.append(rect(12, -15, 30, 19, 2, lg(art, [(0, '#8ab4e0'), (1, '#4a72a8')], (12, -15), (42, 4))))
    g.append(path(smooth_d([(12, 4), (20, -4), (28, 0), (36, -6), (42, -2), (42, 4)], k=.5), '#5a8a4a', .9))
    for y in (-3, 3, 9):
        g.append(rect(-42, y, 20, 2.4, 1.2, '#8a857c', .85))
        g.append(rect(-18, y, 22, 2.4, 1.2, '#8a857c', .85))
    for y in (9, 14):
        g.append(rect(12, y, 30, 2.2, 1.1, '#8a857c', .7))
    g.append(rect(-42, 14, 20, 2.2, 1.1, '#8a857c', .6))
    g.append(path(poly_d([(-48, L - 5), (50, L - 7), (50, L - 6), (-48, L - 4)]), '#9a8e78', .6))
    g.append(path(smooth_d([(-17, -L), (-11, -L), (-8, 0), (-11, L), (-17, L), (-14, 0)], k=.5), lg(art, [(0, '#ff7a6a'), (1, '#a8101e')], (0, -L), (0, L))))
    g.append(path(poly_d(strip_pts(ellipse_pts(-48, 0, R - 1, L - 1, 12, a0=95, a1=265), 2)), '#9a8e78', .8))   # the far end's rim
    g.append(ellipse(50, 0, R, L, lg(art, [(0, '#ffffff'), (1, '#d8cebc')], (41, -L), (59, L))))
    for ro, ri in ((7, 6), (4.6, 3.6), (2.2, 1.2)):
        g.append(path(ring_d(50.5, 0, ro, ri, L / R), '#a89c84', .8))
    g.append(rect(-44, -L + 3, 90, 2.4, 1.2, WHITE, .7))
    out.append(group(g, 'translate(62 64) rotate(-35) scale(1.05)'))
    return out


def bookmark_tabs(art):
    out = [shadow(art, 62, 120, 40, 4, .2)]
    for k, col in enumerate(('#ee3a4a', '#ffc21e', '#2fb04a', '#2f86e8')):
        y = 26 + k * 18
        out.append(path(poly_d(rrect_pts(90, y, 22, 13, 3)), lg(art, [(0, lighter(col, .3)), (1, deeper(col, .15))], (90, y), (112, y + 13))))
    sheet = rrect_pts(16, 8, 84, 108, 3)
    out += slab(art, sheet, (2, 3), PAPER, hl=.3, edge=.2)
    out += text_lines(28, 22, 58, 10, 8.2, '#a8a29a')
    return out


def bookmark(art):
    out = [shadow(art, 64, 120, 26, 4, .18)]
    rib = [(40, 4), (88, 4), (88, 120), (64, 100), (40, 120)]
    out.append(path(poly_d(rib), lg(art, [(0, '#ff6a6a'), (.4, '#e8303a'), (1, '#a8101e')], (40, 0), (88, 0))))
    out += fold(art, [(46, 8), (48, 60), (46, 110)], 3, WHITE, .14)
    out += fold(art, [(80, 8), (82, 60), (82, 110)], 3, '#5a0810', .22)
    st = [polar(64, 40, 13 if i % 2 == 0 else 5.4, i * 36 - 90) for i in range(10)]
    out.append(path(poly_d(st), lg(art, [(0, '#fff2a0'), (1, '#e8a81a')], (52, 28), (76, 54))))
    out.append(glass(art, rib, '#ffb0b0', hl=.3, dots=0, edge=0))
    return out


def label(art):
    out = [shadow(art, 66, 116, 40, 4, .2)]
    # a manila tag hanging by its string, the reinforced hole
    out.append(path(poly_d(strip_pts(smooth_pts([(84, 34), (98, 18), (114, 14), (122, 22)], 6, closed=False), 2)), '#c81a2a'))
    tag = [(60, 22), (100, 52), (64, 108), (18, 76), (30, 46)]
    t2 = [(56, 20), (98, 50), (102, 58), (68, 110), (60, 112), (16, 80), (14, 72), (28, 44)]
    out += solid(art, t2, M('#ffc24a', '#fff0c0'), hl=.35, lc=(.4, .3), r=.85, k=.3, edge=.3)
    out.append(circle(80, 42, 8, art.ball(M('#f6e8d0'))))
    out.append(circle(80, 42, 4, '#7a5a20'))
    for k in range(3):
        y = 60 + k * 10
        out.append(path(poly_d([(36 + k * 4, y + 4), (64 + k * 4, y + 24), (66 + k * 4, y + 21), (38 + k * 4, y + 1)]), '#c8901a', .6))
    return out


DRAW = {
    '1f4d4': decorative_notebook, '1f4d5': closed_red, '1f4d6': open_book, '1f4d7': green_book, '1f4d8': blue_book,
    '1f4d9': orange_book, '1f4da': books, '1f4d3': notebook, '1f4d2': ledger, '1f4c3': page_with_curl, '1f4dc': scroll,
    '1f4c4': page_facing_up, '1f4f0': newspaper, '1f5de': rolled_newspaper, '1f4d1': bookmark_tabs, '1f516': bookmark,
    '1f3f7': label,
}
