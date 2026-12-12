"""両脇の柄(バウハウス調の幾何学パッチワーク)を images/side-pattern.svg に書き出す。

参考素材(AdobeStock_1074673690)の配色と形の雰囲気だけを借りて描き起こしたもの。
1マス120pxの4列×8行(480×960)を1枚とし、縦横にくり返して敷く。
"""
import math
import os

NAVY = '#3c495e'
CORAL = '#ea6e6e'
TEAL = '#007d9e'
CYAN = '#0c99ba'
SKY = '#86ced6'
CREAM = '#d7d5c4'

C = 120  # 1マスの大きさ
COLS, ROWS = 4, 8


def rect(x, y, w, h, fill):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>'


def checker(x, y, a, b, n=3):
    s = C / n
    out = [rect(x, y, C, C, a)]
    for i in range(n):
        for j in range(n):
            if (i + j) % 2:
                out.append(rect(x + i * s, y + j * s, s, s, b))
    return ''.join(out)


def triangles(x, y, bg, fg, n=3):
    s = C / n
    out = [rect(x, y, C, C, bg)]
    for j in range(n):
        for i in range(n):
            px, py = x + i * s, y + j * s
            out.append(f'<polygon points="{px},{py} {px + s},{py + s / 2} {px},{py + s}" fill="{fg}"/>')
    return ''.join(out)


def chevron(x, y, bg, fg, n=5):
    s = C / n
    out = [rect(x, y, C, C, bg), f'<g clip-path="url(#c{x}_{y})">']
    for j in range(-1, n + 1):
        py = y + j * s
        out.append(f'<polyline points="{x},{py + s / 2} {x + C / 2},{py} {x + C},{py + s / 2}" fill="none" stroke="{fg}" stroke-width="{s * .45:.1f}"/>')
    out.append('</g>')
    return ''.join(out)


def stripes(x, y, bg, fg):
    out = [rect(x, y, C, C, bg), f'<g clip-path="url(#c{x}_{y})">']
    for k in range(-C, C * 2, 24):
        out.append(f'<line x1="{x + k}" y1="{y}" x2="{x + k + C}" y2="{y + C}" stroke="{fg}" stroke-width="10"/>')
    out.append('</g>')
    return ''.join(out)


def circles(x, y, bg, fg):
    r = C / 6
    out = [rect(x, y, C, C, bg)]
    for i in range(3):
        for j in range(3):
            out.append(f'<circle cx="{x + r + i * 2 * r}" cy="{y + r + j * 2 * r}" r="{r * .92:.1f}" fill="{fg}"/>')
    return ''.join(out)


def half_circles(x, y, bg, a, b):
    r = C / 4
    out = [rect(x, y, C, C, bg)]
    for j in range(2):
        for i in range(2):
            cx, cy = x + r + i * 2 * r, y + j * 2 * r
            out.append(f'<path d="M{cx - r},{cy} A{r},{r} 0 0 0 {cx + r},{cy} Z" fill="{a if (i + j) % 2 else b}" transform="translate(0 {r})"/>')
    return ''.join(out)


def quarters(x, y, a, b):
    s = C / 2
    out = [rect(x, y, C, C, a)]
    for i, (dx, dy, cx, cy) in enumerate(((0, 0, 0, 0), (s, 0, s * 2, 0), (0, s, 0, s * 2), (s, s, s * 2, s * 2))):
        sx, sy = x + dx, y + dy
        ox, oy = x + cx, y + cy
        out.append(f'<path d="M{ox},{oy} L{ox + (s if cx == 0 else -s)},{oy} A{s},{s} 0 0 {1 if (cx == 0) == (cy == 0) else 0} {ox},{oy + (s if cy == 0 else -s)} Z" fill="{b}"/>')
    return ''.join(out)


def waves(x, y, bg, fg):
    out = [rect(x, y, C, C, bg), f'<g clip-path="url(#c{x}_{y})">']
    for j in range(5):
        py = y + 14 + j * 24
        d = f'M{x - 10},{py} ' + ' '.join(f'q15,-12 30,0 t30,0' for _ in range(5))
        out.append(f'<path d="{d}" fill="none" stroke="{fg}" stroke-width="7" stroke-linecap="round"/>')
    out.append('</g>')
    return ''.join(out)


def gift(x, y, bg, box, ribbon):
    cx = x + C / 2
    return (rect(x, y, C, C, bg) + rect(x + 26, y + 46, 68, 52, box) + rect(x + 20, y + 34, 80, 16, box) +
            rect(cx - 6, y + 34, 12, 64, ribbon) + rect(x + 20, y + 38, 80, 8, ribbon) +
            f'<circle cx="{cx - 13}" cy="{y + 27}" r="10" fill="none" stroke="{ribbon}" stroke-width="7"/>'
            f'<circle cx="{cx + 13}" cy="{y + 27}" r="10" fill="none" stroke="{ribbon}" stroke-width="7"/>')


def snowflake(x, y, size, bg, fg):
    cx, cy = x + size / 2, y + size / 2
    r = size * .4
    out = [rect(x, y, size, size, bg)]
    for k in range(6):
        a = math.radians(k * 60 + 90)
        ex, ey = cx + r * math.cos(a), cy - r * math.sin(a)
        out.append(f'<line x1="{cx}" y1="{cy}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{fg}" stroke-width="{size * .06:.1f}" stroke-linecap="round"/>')
        for t, ln in ((.55, .2), (.8, .14)):
            mx, my = cx + r * t * math.cos(a), cy - r * t * math.sin(a)
            for s in (-1, 1):
                b = a + s * math.radians(50)
                out.append(f'<line x1="{mx:.1f}" y1="{my:.1f}" x2="{mx + size * ln * math.cos(b):.1f}" y2="{my - size * ln * math.sin(b):.1f}" stroke="{fg}" stroke-width="{size * .05:.1f}" stroke-linecap="round"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{size * .08:.1f}" fill="{fg}"/>')
    return ''.join(out)


# 4列×8行の割り付け(大きい雪の結晶は2×2マス)。同じ形・色が隣り合わないように並べる
BIG = {(0, 0): (NAVY, CREAM), (2, 3): (CORAL, CREAM), (0, 6): (SKY, CREAM)}
CELLS = {
    (2, 0): lambda x, y: triangles(x, y, SKY, TEAL), (3, 0): lambda x, y: circles(x, y, NAVY, CYAN),
    (2, 1): lambda x, y: gift(x, y, CORAL, CREAM, NAVY), (3, 1): lambda x, y: checker(x, y, CORAL, NAVY),
    (0, 2): lambda x, y: chevron(x, y, CORAL, NAVY), (1, 2): lambda x, y: half_circles(x, y, SKY, CYAN, TEAL),
    (2, 2): lambda x, y: waves(x, y, SKY, CREAM), (3, 2): lambda x, y: quarters(x, y, CYAN, CORAL),
    (0, 3): lambda x, y: stripes(x, y, CYAN, TEAL), (1, 3): lambda x, y: gift(x, y, TEAL, SKY, CORAL),
    (0, 4): lambda x, y: triangles(x, y, NAVY, CORAL), (1, 4): lambda x, y: checker(x, y, SKY, TEAL),
    (0, 5): lambda x, y: quarters(x, y, NAVY, SKY), (1, 5): lambda x, y: waves(x, y, CORAL, CREAM),
    (2, 5): lambda x, y: stripes(x, y, CREAM, CORAL), (3, 5): lambda x, y: gift(x, y, NAVY, CORAL, CREAM),
    (2, 6): lambda x, y: chevron(x, y, TEAL, SKY), (3, 6): lambda x, y: circles(x, y, CORAL, CREAM),
    (2, 7): lambda x, y: half_circles(x, y, NAVY, CORAL, CYAN), (3, 7): lambda x, y: triangles(x, y, CYAN, NAVY),
}

W, H = C * COLS, C * ROWS
clips, body = [], []
for (i, j), fn in CELLS.items():
    x, y = i * C, j * C
    clips.append(f'<clipPath id="c{x}_{y}"><rect x="{x}" y="{y}" width="{C}" height="{C}"/></clipPath>')
    body.append(fn(x, y))
for (i, j), (bg, fg) in BIG.items():
    body.append(snowflake(i * C, j * C, C * 2, bg, fg))

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
       f'<defs>{"".join(clips)}</defs>{"".join(body)}</svg>')
dst = os.path.join(os.path.dirname(__file__), '..', 'images', 'side-pattern.svg')
open(dst, 'w', encoding='utf-8').write(svg)
print('ok', len(svg))
