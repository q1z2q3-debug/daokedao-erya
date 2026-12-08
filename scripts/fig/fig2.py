# -*- coding: utf-8 -*-
"""图二：义理 SVG，viewBox 760×400，纸墨五色，一图一断语。
用法：python3 scripts/fig/fig2.py [n...]
"""
import os, sys

PAPER = '#F5EEDE'
INK = '#34302C'
FADE = '#766C62'
ZHE = '#A45C30'

def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;')

def T(x, y, s, size=18, col=INK, anchor='start', bold=False, weight=None):
    w = ' font-weight="700"' if bold else ''
    return ('<text x="%d" y="%d" font-size="%d" fill="%s" text-anchor="%s"%s>%s</text>'
            % (x, y, size, col, anchor, w, esc(s)))

def R(x, y, w, h, sw=1.4, col=INK):
    return '<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="%s" stroke-width="%s"/>' % (x, y, w, h, col, sw)

def L(x1, y1, x2, y2, sw=1.2, col=FADE, dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="%s"%s/>' % (x1, y1, x2, y2, col, sw, d)

def DOT(x, y, r=3, col=ZHE):
    return '<circle cx="%d" cy="%d" r="%d" fill="%s"/>' % (x, y, r, col)

def arrow(x1, y1, x2, y2, col=FADE, sw=1.2):
    return L(x1, y1, x2, y2, sw, col) + '<path d="M%d,%d l-7,-3 l0,6 z" fill="%s"/>' % (x2, y2, col)

def frame():
    out = ['<rect x="0" y="0" width="760" height="400" fill="%s"/>' % PAPER]
    out.append(R(30, 20, 700, 360, 1.2, ZHE))
    out.append(R(38, 28, 684, 344, 0.6, ZHE))
    return out

def title_block(t):
    y = 62
    parts = []
    for ch in t:
        parts.append(T(700, y, ch, 17, FADE, 'middle'))
        y += 21
    return [''.join(parts)], y

def concl(y, s):
    return [L(120, y - 8, 640, y - 8, 0.6, ZHE), T(380, y + 22, s, 19, ZHE, 'middle', True)]

def seal():
    return ('<rect x="672" y="322" width="26" height="26" fill="%s"/>'
            '<text x="685" y="336" font-size="11" fill="%s" text-anchor="middle">潤</text>'
            '<text x="685" y="347" font-size="11" fill="%s" text-anchor="middle">澤</text>' % (ZHE, PAPER, PAPER))

# ---------- 五帧 ----------

def f1():
    s, _ = title_block('釋詁第一　八字一訓')
    s += [R(300, 150, 160, 56, 2.0), T(380, 186, '始', 26, INK, 'middle', True)]
    cells = [('一年之始', '哉・胎', 96, 74), ('一物之始', '初・基', 530, 74),
             ('一位之始', '祖・元', 96, 252), ('一動之始', '肇・首', 530, 252)]
    for (lb, zh, x, y) in cells:
        s += [R(x, y, 134, 62, 1.3, FADE), T(x + 67, y + 24, lb, 13, FADE, 'middle'),
              T(x + 67, y + 48, zh, 18, INK, 'middle', True)]
    s += [L(240, 105, 300, 150, 1.0), L(530, 105, 460, 150, 1.0),
          L(240, 283, 300, 206, 1.0), L(530, 283, 460, 206, 1.0)]
    s += concl(316, '始者，非一義之共名，乃八面之合訓')
    s += [seal()]
    return s

def f2():
    s, _ = title_block('釋言第二　還復同訓')
    s += [R(120, 96, 200, 60, 1.4), T(220, 132, '還　（緩）', 18, INK, 'middle')]
    s += [R(120, 226, 200, 60, 1.4), T(220, 262, '復　（促）', 18, INK, 'middle')]
    s += [R(400, 152, 140, 66, 2.0), T(470, 193, '返', 26, INK, 'middle', True)]
    s += [arrow(320, 126, 400, 172), arrow(320, 256, 400, 200)]
    s += [T(560, 150, '義同？', 15, FADE), T(560, 186, '用同？', 15, FADE), T(560, 222, '聲轉？', 15, FADE)]
    s += [L(548, 228, 548, 138, 0.8, ZHE), DOT(548, 138), DOT(548, 186), DOT(548, 222)]
    s += concl(316, '言者，非義之謂，乃語之通用')
    s += [seal()]
    return s

def f3():
    s, _ = title_block('釋訓第三　疊而成貌')
    s += [R(140, 120, 150, 120, 1.3, FADE), R(160, 136, 150, 120, 2.0, INK)]
    s += [T(235, 210, '穆穆', 26, INK, 'middle', True)]
    s += [T(390, 120, '一不可拆', 15, INK), T(390, 150, '二不可望文', 15, INK), T(390, 180, '三不可抹其別', 15, INK)]
    s += [L(320, 200, 380, 112, 0.8), L(320, 210, 380, 142, 0.8), L(320, 220, 380, 172, 0.8)]
    s += [T(120, 286, '穆穆：和之敬', 14, FADE), T(560, 286, '肅肅：嚴之敬', 14, FADE)]
    s += concl(316, '訓者，非字之謂，乃貌之定')
    s += [seal()]
    return s

def f4():
    s, _ = title_block('釋親第四　一己三黨')
    s += [R(340, 190, 80, 50, 2.0), T(380, 222, '己', 22, INK, 'middle', True)]
    s += [R(110, 96, 130, 48, 1.3, FADE), T(175, 126, '宗族', 16, INK, 'middle')]
    s += [R(110, 268, 130, 48, 1.3, FADE), T(175, 298, '母黨', 16, INK, 'middle')]
    s += [R(520, 268, 130, 48, 1.3, FADE), T(585, 298, '妻黨', 16, INK, 'middle')]
    s += [L(380, 190, 380, 144, 1.2), L(340, 214, 240, 292, 1.2), L(420, 214, 520, 292, 1.2)]
    s += [T(246, 100, '婚', 14, ZHE, 'middle'), T(512, 100, '姻', 14, ZHE, 'middle'),
          L(260, 108, 496, 108, 1.0, ZHE)]
    s += concl(344, '親者，非情之謂，乃位之謂')
    s += [seal()]
    return s

def f5():
    s, _ = title_block('釋宮第五　以地定步')
    steps = [('門', 120), ('庭', 220), ('堂', 330), ('室', 460)]
    for (lb, x) in steps:
        s += [R(x, 120, 78, 130, 1.3), T(x + 39, 150, lb, 20, INK, 'middle', True)]
    s += [L(198, 186, 220, 186, 0.9), L(298, 186, 330, 186, 0.9), L(408, 186, 460, 186, 0.9)]
    s += [L(110, 276, 620, 276, 1.0, ZHE)]
    for (x, lb) in ((150, '門外・趨'), (250, '中庭・走'), (520, '大路・奔')):
        s += [DOT(x, 276, 3), T(x, 296, lb, 13, FADE, 'middle')]
    s += concl(330, '宮室者，非物之謂，乃位之謂')
    s += [seal()]
    return s

FIGS = {1: f1, 2: f2, 3: f3, 4: f4, 5: f5}

def build(n):
    out = os.path.join(os.path.dirname(__file__), '..', '..', 'docs', 'assets', 'fig2')
    os.makedirs(out, exist_ok=True)
    body = frame() + FIGS[n]()
    svg = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400" width="760" height="400">'
           + ''.join(body) + '</svg>')
    p = os.path.join(out, '%03d.svg' % n)
    open(p, 'w', encoding='utf-8').write(svg)
    print('fig2', n, '->', p)

if __name__ == '__main__':
    ns = [int(a) for a in sys.argv[1:]] or list(FIGS)
    for n in ns:
        build(n)
