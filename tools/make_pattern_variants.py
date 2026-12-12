"""両脇を控えめにする案の柄を images/ に書き出す(比較用)。

side-a.svg: ネイビーの無地に、小さな柄のマスをところどころ置く「点在パッチ」
side-b.svg: ネイビーの無地に、小さな雪の結晶とギフトを散らした「小紋」
(案C=今の柄を淡く、案D=カラムの近くは無地で外側だけ柄、はCSSだけで作る)
"""
import math
import os

NAVY = '#3c495e'
CORAL = '#ea6e6e'
TEAL = '#007d9e'
SKY = '#86ced6'
CREAM = '#d7d5c4'
OUT = os.path.join(os.path.dirname(__file__), '..', 'images')


def rect(x, y, w, h, fill):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>'


def snowflake(cx, cy, r, color, width):
    out = []
    for k in range(6):
        a = math.radians(k * 60 + 90)
        ex, ey = cx + r * math.cos(a), cy - r * math.sin(a)
        out.append(f'<line x1="{cx}" y1="{cy}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>')
        mx, my = cx + r * .55 * math.cos(a), cy - r * .55 * math.sin(a)
        for s in (-1, 1):
            b = a + s * math.radians(50)
            out.append(f'<line x1="{mx:.1f}" y1="{my:.1f}" x2="{mx + r * .38 * math.cos(b):.1f}" y2="{my - r * .38 * math.sin(b):.1f}" stroke="{color}" stroke-width="{width * .85:.1f}" stroke-linecap="round"/>')
    return ''.join(out)


def gift(cx, cy, s, box, ribbon):
    x, y = cx - s / 2, cy - s / 2
    return (rect(x, y + s * .3, s, s * .7, box) + rect(x - s * .08, y + s * .18, s * 1.16, s * .2, box) +
            rect(cx - s * .08, y + s * .18, s * .16, s * .82, ribbon) +
            f'<circle cx="{cx - s * .16:.1f}" cy="{y + s * .08:.1f}" r="{s * .13:.1f}" fill="none" stroke="{ribbon}" stroke-width="{s * .09:.1f}"/>'
            f'<circle cx="{cx + s * .16:.1f}" cy="{y + s * .08:.1f}" r="{s * .13:.1f}" fill="none" stroke="{ribbon}" stroke-width="{s * .09:.1f}"/>')


def patch_a():
    c = 60
    w = h = c * 6
    body = [rect(0, 0, w, h, NAVY)]
    # 点在させるマス(36マス中6マス)
    x, y = 1 * c, 0
    body += [rect(x, y, c, c, CORAL)] + [rect(x + i * 20, y + j * 20, 20, 20, CREAM) for i in range(3) for j in range(3) if (i + j) % 2]
    x, y = 4 * c, 1 * c
    body += [rect(x, y, c, c, TEAL), gift(x + c / 2, y + c / 2 + 3, 30, SKY, CORAL)]
    x, y = 0, 3 * c
    body += [rect(x, y, c, c, SKY)] + [f'<polygon points="{x + i * 20},{y + j * 20} {x + i * 20 + 20},{y + j * 20 + 10} {x + i * 20},{y + j * 20 + 20}" fill="{TEAL}"/>' for i in range(3) for j in range(3)]
    x, y = 3 * c, 3 * c
    body += [rect(x, y, c, c, CORAL), snowflake(x + c / 2, y + c / 2, 22, CREAM, 4)]
    x, y = 5 * c, 4 * c
    body += [rect(x, y, c, c, CREAM)] + [f'<circle cx="{x + 10 + i * 20}" cy="{y + 10 + j * 20}" r="8" fill="{CORAL}"/>' for i in range(3) for j in range(3)]
    x, y = 2 * c, 5 * c
    body += [rect(x, y, c, c, TEAL)] + [f'<path d="M{x + i * 30},{y + 30 + j * 30} a15,15 0 0 1 30,0 z" fill="{SKY}"/>' for i in range(2) for j in range(2)]
    return w, h, ''.join(body)


def komon_b():
    w = h = 240
    body = [rect(0, 0, w, h, NAVY)]
    for cx, cy in ((40, 40), (160, 100), (80, 180), (210, 210)):
        body.append(snowflake(cx, cy, 14, SKY, 3))
    for cx, cy in ((120, 30), (30, 120), (200, 160)):
        body.append(gift(cx, cy, 20, CORAL, CREAM))
    for cx, cy in ((100, 100), (220, 40), (140, 220), (20, 230), (180, 60)):
        body.append(f'<circle cx="{cx}" cy="{cy}" r="3" fill="{CREAM}"/>')
    return w, h, ''.join(body)


for name, fn in (('side-a.svg', patch_a), ('side-b.svg', komon_b)):
    w, h, body = fn()
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'
    open(os.path.join(OUT, name), 'w', encoding='utf-8').write(svg)
    print(name, len(svg))
