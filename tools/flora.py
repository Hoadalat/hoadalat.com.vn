"""Minh họa tiêu bản hoa bằng SVG, vẽ bằng code cho hoadalat.com.vn.

flower(kind, c1, c2=None, size=None) -> chuỗi <svg> viewBox 0 0 120 140
Mỗi hình gồm thân, lá (màu mực lá) và phần hoa (màu c1, phụ c2).
"""
import math

INK = '#163828'
LEAF = '#3f6b4f'
LEAF2 = '#2c5340'


def _p(x, y):
    return '%.1f %.1f' % (x, y)


def petal(cx, cy, ang, length, width, fill, stroke='none', op=1):
    """Cánh hình giọt từ tâm (cx,cy) theo góc ang."""
    a = math.radians(ang)
    tx, ty = cx + length * math.cos(a), cy + length * math.sin(a)
    nx, ny = -math.sin(a), math.cos(a)
    m1 = (cx + length * .45 * math.cos(a) + width * nx, cy + length * .45 * math.sin(a) + width * ny)
    m2 = (cx + length * .45 * math.cos(a) - width * nx, cy + length * .45 * math.sin(a) - width * ny)
    return ('<path d="M%s Q%s %s Q%s %s Z" fill="%s" stroke="%s" stroke-width=".8" opacity="%s"/>'
            % (_p(cx, cy), _p(*m1), _p(tx, ty), _p(*m2), _p(cx, cy), fill, stroke, op))


def stem(x1, y1, x2, y2, bend=0, w=2.2):
    mx, my = (x1 + x2) / 2 + bend, (y1 + y2) / 2
    return '<path d="M%s Q%s %s" stroke="%s" stroke-width="%s" fill="none" stroke-linecap="round"/>' % (
        _p(x1, y1), _p(mx, my), _p(x2, y2), LEAF2, w)


def leaf(x, y, ang, l=22, w=7, c=LEAF):
    return petal(x, y, ang, l, w, c)


def circle(x, y, r, c, extra=''):
    return '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" %s/>' % (x, y, r, c, extra)


def _stem_leaves(top=60, bot=136, bend=4):
    return stem(60, bot, 60, top, bend) + leaf(61, 112, -35, 24, 7) + leaf(59, 98, 215, 22, 6, LEAF2)


def rose(c1, c2):
    s = _stem_leaves(56)
    s += circle(60, 44, 22, c1)
    for i, (r, a0) in enumerate([(18, 0), (13, 40), (8, 80)]):
        s += '<path d="M%s A%d %d 0 1 1 %s" stroke="%s" stroke-width="1.6" fill="none" opacity=".55"/>' % (
            _p(60 + r * math.cos(math.radians(a0)), 44 + r * math.sin(math.radians(a0))), r, r,
            _p(60 + r * math.cos(math.radians(a0 + 250)), 44 + r * math.sin(math.radians(a0 + 250))), c2)
    s += petal(52, 62, 200, 14, 6, LEAF) + petal(68, 62, -20, 14, 6, LEAF)
    return s


def chrys(c1, c2, n=26, r=24, cy=44):
    s = _stem_leaves(cy + 10)
    for k in range(2):
        for i in range(n):
            s += petal(60, cy, i * 360 / n + k * 7, r - k * 7, 3.2, c1 if k == 0 else c2, op=1)
    return s + circle(60, cy, 6, '#e2b340')


def gerbera(c1, c2):
    s = _stem_leaves(56, bend=0)
    for i in range(18):
        s += petal(60, 44, i * 20, 25, 5, c1)
    return s + circle(60, 44, 9, c2) + circle(60, 44, 4, '#e2b340')


def sunflower(c1, c2):
    s = _stem_leaves(58) + leaf(60, 80, -10, 26, 9)
    for i in range(22):
        s += petal(60, 44, i * 360 / 22, 26, 5, '#e2b340')
    s += circle(60, 44, 13, '#5a3a1e')
    for i in range(14):
        a = math.radians(i * 137.5)
        rr = 2.4 * math.sqrt(i + 1)
        s += circle(60 + rr * math.cos(a), 44 + rr * math.sin(a), 1, '#8a5a2b')
    return s


def lily(c1, c2):
    s = _stem_leaves(58) + leaf(60, 70, -50, 20, 4) + leaf(60, 84, 230, 20, 4)
    for i in range(6):
        s += petal(60, 46, i * 60 - 90, 30, 7, c1, c2)
    for i in range(6):
        a = math.radians(i * 60 - 60)
        s += '<path d="M60 46 L%s" stroke="%s" stroke-width="1"/>' % (_p(60 + 16 * math.cos(a), 46 + 16 * math.sin(a)), INK)
        s += circle(60 + 16 * math.cos(a), 46 + 16 * math.sin(a), 1.8, '#a0522d')
    return s


def tulip(c1, c2):
    s = stem(60, 136, 60, 60, 2) + leaf(60, 120, -70, 40, 8) + leaf(60, 116, 250, 38, 7, LEAF2)
    s += '<path d="M42 40 Q40 68 60 70 Q80 68 78 40 Q70 50 66 34 Q60 46 54 34 Q50 50 42 40Z" fill="%s"/>' % c1
    s += '<path d="M54 34 Q60 46 66 34 Q64 60 60 70 Q56 60 54 34Z" fill="%s" opacity=".6"/>' % c2
    return s


def calla(c1, c2):
    s = stem(60, 136, 62, 64, 6) + leaf(60, 118, -60, 34, 10) + leaf(60, 122, 235, 30, 9, LEAF2)
    s += '<path d="M44 30 Q70 22 82 40 Q74 60 62 66 Q48 56 44 30Z" fill="%s"/>' % c1
    s += '<path d="M62 64 Q58 50 64 36" stroke="#e2b340" stroke-width="4" stroke-linecap="round" fill="none"/>'
    return s


def moth(x, y, sc, c1, c2):
    s = ''
    for a in (-35, 215):
        s += petal(x, y, a, 11 * sc, 6 * sc, c1)
    for a in (-90, 30, 150):
        s += petal(x, y, a, 10 * sc, 4.5 * sc, c1)
    return s + circle(x, y + 3 * sc, 2.6 * sc, c2)


def orchid(c1, c2):
    s = '<path d="M40 136 Q44 70 70 40 Q86 24 98 30" stroke="%s" stroke-width="2" fill="none"/>' % LEAF2
    s += leaf(42, 132, -20, 30, 9) + leaf(40, 132, 200, 26, 8, LEAF2)
    for (x, y, sc) in [(50, 86, 1.1), (60, 62, 1.15), (76, 42, 1), (92, 32, .7)]:
        s += moth(x, y, sc, c1, c2)
    return s


def spike(c1, c2, n=8, small=False):
    s = stem(60, 136, 60, 12, 2) + leaf(60, 126, -82, 52, 5) + leaf(60, 130, 258, 48, 5, LEAF2)
    k = .78 if small else 1
    for i in range(n):
        y = 102 - i * (86 / n)
        sc = (1.25 - i / (n * 1.4)) * k
        side = -1 if i % 2 else 1
        x = 60 + side * 5 * sc
        if i >= n - 2:
            s += petal(60, y, -90, 9 * sc, 3.4 * sc, c2 if small else c1, op=.9)
            continue
        s += petal(x, y, -90 + side * 25, 13 * sc, 7 * sc, c1)
        s += petal(x, y, side * 20, 12 * sc, 6.5 * sc, c1)
        s += petal(x, y, 180 - side * 160, 10 * sc, 5.5 * sc, c1, op=.9)
        s += circle(x, y, 2.6 * sc, c2)
    return s


def cymbidium(c1, c2):
    s = leaf(60, 136, -100, 70, 4) + leaf(60, 136, -75, 60, 4, LEAF2) + leaf(60, 136, -120, 56, 4, LEAF2)
    s += stem(60, 136, 66, 20, 8, 2)
    for i in range(6):
        y = 84 - i * 12
        x = 66 + (5 if i % 2 else -3)
        for a in (-90, -20, 200, 30, 150):
            s += petal(x, y, a, 7, 3, c1)
        s += circle(x, y + 2, 2, c2)
    return s


def hydrangea(c1, c2):
    s = _stem_leaves(64) + leaf(60, 80, -20, 28, 11) + leaf(60, 84, 200, 26, 10, LEAF2)
    pts = [(60 + r * math.cos(math.radians(a)), 44 + r * .85 * math.sin(math.radians(a)))
           for r, n in [(0, 1), (9, 6), (18, 12), (25, 14)] for a in [i * 360 / max(n, 1) + r for i in range(n)]]
    for k, (x, y) in enumerate(pts):
        c = c1 if k % 3 else c2
        for a in (0, 90, 180, 270):
            s += petal(x, y, a + 45, 4.6, 2.6, c)
    return s


def baby(c1, c2):
    s = ''
    tips = []
    for a, l in [(-60, 60), (-80, 76), (-100, 70), (-120, 58), (-90, 40), (-70, 44)]:
        x, y = 60 + l * math.cos(math.radians(a)), 136 + l * math.sin(math.radians(a))
        s += stem(60, 136, x, y, 3, 1.2)
        tips.append((x, y))
    for (x, y) in tips:
        for k in range(9):
            ang = k * 40
            rr = 3 + (k % 3) * 4
            s += circle(x + rr * math.cos(math.radians(ang)), y + rr * math.sin(math.radians(ang)), 2.2, c1, 'stroke="%s" stroke-width=".4"' % c2)
    return s


def carnation(c1, c2):
    s = _stem_leaves(58) + leaf(60, 74, -60, 16, 3) + leaf(60, 74, 240, 16, 3)
    pts = ' '.join(_p(60 + (22 if i % 2 else 17) * math.cos(math.radians(i * 12)), 42 + (22 if i % 2 else 17) * .8 * math.sin(math.radians(i * 12))) for i in range(30))
    s += '<polygon points="%s" fill="%s"/>' % (pts, c1)
    pts2 = ' '.join(_p(60 + (13 if i % 2 else 9) * math.cos(math.radians(i * 15)), 40 + (13 if i % 2 else 9) * .8 * math.sin(math.radians(i * 15))) for i in range(24))
    s += '<polygon points="%s" fill="%s" opacity=".7"/>' % (pts2, c2)
    s += '<path d="M54 58 Q60 66 66 58 L64 50 L56 50Z" fill="%s"/>' % LEAF
    return s


def lisianthus(c1, c2):
    s = _stem_leaves(60) + leaf(60, 76, -40, 18, 6)
    s += '<path d="M38 38 Q36 64 60 66 Q84 64 82 38 Q72 46 60 34 Q48 46 38 38Z" fill="%s"/>' % c1
    s += '<path d="M46 40 Q48 58 60 58 Q72 58 74 40 Q66 46 60 40 Q54 46 46 40Z" fill="%s" opacity=".55"/>' % c2
    s += moth(84, 72, .5, c1, c2).replace(c2, c1)
    return s


def statice(c1, c2):
    s = ''
    for a, l in [(-70, 70), (-90, 84), (-110, 72), (-80, 52), (-100, 56)]:
        x, y = 60 + l * math.cos(math.radians(a)), 136 + l * math.sin(math.radians(a))
        s += stem(60, 136, x, y, 2, 1.4)
        for k in range(7):
            s += circle(x + (k % 3 - 1) * 4, y + (k // 3) * 4, 3, c1 if k % 2 else c2)
    return s


def aster(c1, c2):
    s = ''
    for (x, y, sc) in [(46, 40, .7), (74, 34, .75), (60, 58, .8), (84, 62, .6), (38, 70, .6)]:
        s += stem(60, 136, x, y + 6, 4, 1.2)
        for i in range(16):
            s += petal(x, y, i * 22.5, 13 * sc, 2 * sc, c1)
        s += circle(x, y, 3.5 * sc, '#e2b340')
    return s


def lavender(c1, c2):
    s = ''
    for x0, top in [(46, 30), (60, 18), (74, 28), (54, 40), (68, 38)]:
        s += stem(60, 136, x0, top, (x0 - 60) * .3, 1.3)
        for i in range(9):
            y = top + i * 4.5
            s += circle(x0 - 1.6, y, 2.2, c1) + circle(x0 + 1.6, y + 2, 2.2, c2)
    return s


def succulent(c1, c2):
    s = '<path d="M30 112 H90 L84 136 H36Z" fill="#c9a27a"/><path d="M28 108 H92 V114 H28Z" fill="#b48c63"/>'
    for ring, (n, l, w, col) in enumerate([(10, 30, 9, c1), (8, 22, 8, c2), (6, 14, 6, c1)]):
        for i in range(n):
            s += petal(60, 88, i * 360 / n + ring * 15, l, w, col, LEAF2)
    return s


def poinsettia(c1, c2):
    s = stem(60, 136, 60, 70, 2, 3) + leaf(60, 100, -30, 26, 9) + leaf(60, 96, 210, 26, 9, LEAF2)
    for i in range(8):
        s += petal(60, 48, i * 45, 30, 8, c1)
    for i in range(6):
        s += petal(60, 48, i * 60 + 20, 17, 6, c2)
    for i in range(5):
        s += circle(60 + 4 * math.cos(i * 1.25), 48 + 4 * math.sin(i * 1.25), 1.8, '#e2b340')
    return s


def dahlia(c1, c2):
    s = _stem_leaves(58)
    for k, (n, l, w, c) in enumerate([(16, 26, 5, c1), (14, 19, 4.5, c2), (12, 12, 4, c1)]):
        for i in range(n):
            s += petal(60, 44, i * 360 / n + k * 10, l, w, c, INK if k == 0 else 'none', op=1)
    return s + circle(60, 44, 3, '#e2b340')


def iris(c1, c2):
    s = stem(60, 136, 60, 60, 2) + leaf(60, 132, -95, 60, 4) + leaf(60, 132, -78, 50, 4, LEAF2)
    for a in (90, 210, 330):
        s += petal(60, 50, a, 26, 9, c1)
    for a in (-90, 30, 150):
        s += petal(60, 50, a, 22, 6, c2)
    s += petal(60, 50, 90, 12, 2, '#e2b340')
    return s


def ranunculus(c1, c2):
    s = _stem_leaves(62)
    for r, c in [(22, c1), (17, c2), (12, c1), (7, c2), (3, c1)]:
        s += circle(60, 44, r, c, 'stroke="%s" stroke-width=".7" stroke-opacity=".35"' % INK)
    return s


def pansy(c1, c2):
    s = stem(60, 136, 60, 64, 3) + leaf(60, 110, -30, 22, 9) + leaf(60, 104, 210, 20, 8, LEAF2)
    for a, l, w in [(-125, 22, 12), (-55, 22, 12)]:
        s += petal(60, 50, a, l, w, c2)
    for a, l, w in [(165, 20, 11), (15, 20, 11), (90, 22, 14)]:
        s += petal(60, 50, a, l, w, c1)
    s += '<path d="M54 54 L60 66 L66 54" stroke="%s" stroke-width="1.4" fill="none"/>' % INK
    return s + circle(60, 50, 3, '#e2b340')


def anthurium(c1, c2):
    s = stem(60, 136, 58, 66, -6) + '<path d="M60 122 Q30 100 40 84 Q56 86 60 122Z" fill="%s"/>' % LEAF
    s += '<path d="M60 70 Q30 64 34 40 Q48 24 60 40 Q72 24 86 40 Q90 64 60 70Z" fill="%s"/>' % c1
    s += '<path d="M60 52 Q62 38 72 28" stroke="#e2b340" stroke-width="4" stroke-linecap="round" fill="none"/>'
    return s


def strawflower(c1, c2):
    s = ''
    for (x, y, sc) in [(46, 46, .8), (74, 40, .85), (62, 66, .75)]:
        s += stem(60, 136, x, y + 8, 3, 1.4)
        for k in range(3):
            for i in range(12):
                s += petal(x, y, i * 30 + k * 10, (16 - k * 4) * sc, 4 * sc, c1 if k != 1 else c2, INK)
        s += circle(x, y, 3.5 * sc, '#e2b340')
    return s


# ---- biểu tượng cho bài hướng dẫn ----
def vase(c1, c2):
    s = rose(c1, c2).replace('M60.0 136.0', 'M60.0 100.0')
    s = ''.join([stem(60, 104, 44, 40, -4, 1.6), stem(60, 104, 76, 36, 4, 1.6), stem(60, 104, 60, 26, 0, 1.6)])
    s += circle(44, 38, 9, c1) + circle(76, 34, 8, c2) + circle(60, 24, 10, c1) + circle(60, 24, 4, c2)
    s += leaf(58, 66, -40, 16, 5) + leaf(62, 70, 220, 16, 5, LEAF2)
    s += '<path d="M44 96 Q40 120 48 136 H72 Q80 120 76 96 Q60 90 44 96Z" fill="#cfd9d0" stroke="%s" stroke-width="1.2"/>' % INK
    return s


def basket(c1, c2):
    s = ''
    for i, (x, c) in enumerate([(40, c1), (56, c2), (72, c1), (86, c2), (48, c2), (66, c1)]):
        s += circle(x, 74 - (i % 2) * 8 - (i // 4) * 10, 9, c)
    s += '<path d="M24 84 H96 L88 128 H32Z" fill="#c9a27a"/><path d="M30 96 H90 M34 110 H86" stroke="#9c7650" stroke-width="2"/>'
    s += '<path d="M34 84 Q60 30 86 84" stroke="#9c7650" stroke-width="3" fill="none"/>'
    return s


def box(c1, c2):
    s = '<path d="M26 80 L60 66 L94 80 L94 120 L60 134 L26 120Z" fill="#d8b98f"/><path d="M26 80 L60 94 L94 80 M60 94 V134" stroke="#9c7650" stroke-width="1.6" fill="none"/>'
    for x, c in [(46, c1), (60, c2), (74, c1)]:
        s += stem(x, 84, x, 44, 2, 1.6) + circle(x, 42, 8, c)
    return s


def calendar(c1, c2):
    s = '<rect x="22" y="34" width="76" height="80" rx="4" fill="#fafbf8" stroke="%s" stroke-width="1.4"/>' % INK
    s += '<rect x="22" y="34" width="76" height="16" fill="%s"/>' % LEAF2
    for r in range(4):
        for c in range(5):
            col = c1 if (r * 5 + c) in (3, 11, 17) else ('#dfe7df' if (r + c) % 2 else '#eef2ec')
            s += '<rect x="%d" y="%d" width="11" height="11" rx="2" fill="%s"/>' % (28 + c * 14, 56 + r * 14, col)
    return s + chrys(c1, c2, 14, 12, 118).split('</path>')[0] if False else s + ''.join(petal(94, 112, i * 30, 12, 2.6, c2) for i in range(12)) + circle(94, 112, 3, '#e2b340')


def pin(c1, c2):
    s = '<path d="M20 120 Q60 100 100 120 V136 H20Z" fill="#cfd9d0"/>'
    for i in range(6):
        s += '<path d="M%d 126 l6 -10 l6 10z" fill="#fafbf8" stroke="%s" stroke-width=".8"/>' % (24 + i * 14, INK)
    s += '<path d="M60 104 C40 78 38 66 38 56 A22 22 0 0 1 82 56 C82 66 80 78 60 104Z" fill="%s"/>' % c1
    return s + circle(60, 56, 9, '#fafbf8') + circle(60, 56, 4, c2)


def cart(c1, c2):
    s = '<rect x="26" y="70" width="68" height="44" rx="3" fill="#d8b98f"/><path d="M26 84 H94" stroke="#9c7650" stroke-width="1.6"/>'
    s += circle(40, 122, 6, INK) + circle(80, 122, 6, INK)
    for x, c in [(38, c1), (52, c2), (66, c1), (80, c2)]:
        s += stem(x, 72, x - 2, 40, 2, 1.4) + petal(x - 2, 40, -90, 14, 5, c)
    return s


def bouquet(c1, c2):
    s = ''
    for (x, y, c) in [(44, 44, c1), (62, 32, c2), (78, 46, c1), (54, 58, c2), (70, 62, c1)]:
        s += stem(60, 120, x, y, 0, 1.4) + circle(x, y, 9, c)
    s += '<path d="M42 80 L60 128 L78 80 Q60 90 42 80Z" fill="#d8b98f" stroke="#9c7650" stroke-width="1"/>'
    return s


KINDS = dict(rose=rose, chrys=chrys, gerbera=gerbera, sunflower=sunflower, lily=lily, tulip=tulip, calla=calla,
             orchid=orchid, spike=spike, snap=lambda a, b: spike(a, b, 11, True), cymbidium=cymbidium,
             hydrangea=hydrangea, baby=baby, carnation=carnation, lisianthus=lisianthus, statice=statice,
             aster=aster, lavender=lavender, succulent=succulent, poinsettia=poinsettia, dahlia=dahlia,
             iris=iris, ranunculus=ranunculus, pansy=pansy, anthurium=anthurium, strawflower=strawflower,
             vase=vase, basket=basket, box=box, calendar=calendar, pin=pin, cart=cart, bouquet=bouquet)


def flower(kind, c1, c2=None, cls='', label=''):
    c2 = c2 or c1
    body = KINDS[kind](c1, c2)
    aria = ('role="img" aria-label="%s"' % label) if label else 'aria-hidden="true"'
    return '<svg class="fl %s" viewBox="0 0 120 140" %s>%s</svg>' % (cls, aria, body)
