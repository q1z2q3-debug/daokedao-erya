# -*- coding: utf-8 -*-
"""图一：纸本（1328×699），Pillow 分层手绘。
画布 760×400，三倍超采（SS=3），落盘 resize 1328×699。
五色：纸(245,238,222) 墨(52,48,44) 淡(118,112,102) 赭(164,92,48) 白(250,247,240)
用法：python3 scripts/fig/scene.py [n...]
"""
import os, sys, random
from PIL import Image, ImageDraw, ImageFont

SERIF = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc'
SERIF_B = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
W, H, SS = 760, 400, 3
KW = 0.95
PAPER = (245, 238, 222)
INK = (52, 48, 44)
FADE = (118, 112, 102)
ZHE = (164, 92, 48)
WHITE = (250, 247, 240)

def canvas():
    img = Image.new('RGB', (int(W * SS), int(H * SS)), PAPER)
    d = ImageDraw.Draw(img)
    rnd = random.Random(20261208)
    for _ in range(int(9000 * KW)):
        x, y = rnd.randrange(img.width), rnd.randrange(img.height)
        c = rnd.randrange(18)
        d.point((x, y), fill=(236 - c, 229 - c, 212 - c))
    for _ in range(240):
        x, y = rnd.randrange(img.width), rnd.randrange(img.height)
        r = rnd.randrange(30, 130) * SS // 3
        d.ellipse([x - r, y - r, x + r, y + r], outline=(238, 231, 214))
    return img, d

def P(x, y):
    return (int(x * SS), int(y * SS))

def ink(d, pts, w=2.2, col=INK, jit=0.7):
    """折线笔触：带轻微抖动，两遍叠画。"""
    rnd = random.Random(hash(tuple(pts[:3])) % 99991)
    for k in range(2):
        pp = []
        for (x, y) in pts:
            pp.append(P(x + rnd.uniform(-jit, jit), y + rnd.uniform(-jit, jit)))
        d.line(pp, fill=col, width=max(1, int(w * SS * 0.7)))

def box(d, x0, y0, x1, y1, w=1.8, col=INK):
    pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]
    ink(d, pts, w=w, col=col)

def dot(d, x, y, r=3, col=ZHE):
    d.ellipse([x * SS - r * SS, y * SS - r * SS, x * SS + r * SS, y * SS + r * SS], fill=col)

def txt(d, x, y, s, size=22, col=INK, bold=False, anchor='mm'):
    f = ImageFont.truetype(SERIF_B if bold else SERIF, int(size * SS))
    d.text((x * SS, y * SS), s, font=f, fill=col, anchor=anchor)

def caption(d, x, y, s, size=15, col=FADE):
    """竖排题款，右列先读。"""
    f = ImageFont.truetype(SERIF, int(size * SS))
    for i, ch in enumerate(s):
        d.text((x * SS, (y + i * size * 1.12) * SS), ch, font=f, fill=col, anchor='mt')

def seal(d, x, y, s=26):
    d.rectangle([x * SS, y * SS, (x + s) * SS, (y + s) * SS], fill=ZHE)
    f = ImageFont.truetype(SERIF, int(s * 0.62 * SS))
    d.text(((x + s / 2) * SS, ((y + s * 0.28) * SS)), '潤', font=f, fill=PAPER, anchor='mm')
    d.text(((x + s / 2) * SS, ((y + s * 0.74) * SS)), '澤', font=f, fill=PAPER, anchor='mm')

# ---------- 五个场景 ----------

def sc_gui(d):
    """001 释诂：八字环一训。中央「始」，四周八方各一字，以线连之。"""
    cx, cy = 300, 196
    box(d, cx - 46, cy - 26, cx + 46, cy + 26, w=2.4)
    txt(d, cx, cy, '始', 26, INK, True)
    ring = ['初', '哉', '首', '基', '肇', '祖', '元', '胎']
    import math
    for i, ch in enumerate(ring):
        a = -math.pi / 2 + i * math.pi / 4
        x, y = cx + 150 * math.cos(a), cy + 108 * math.sin(a)
        ink(d, [(cx + 44 * math.cos(a), cy + 26 * math.sin(a)), (x - 17 * math.cos(a), y - 14 * math.sin(a))],
            w=1.5, col=FADE)
        box(d, x - 19, y - 19, x + 19, y + 19, w=1.5, col=FADE)
        txt(d, x, y, ch, 21, INK)
        dot(d, x, y + 26, 2.6)
    caption(d, 600, 96, '釋詁第一　八字一訓　各據一面')
    caption(d, 622, 96, '')
    seal(d, 640, 292)

def sc_yan(d):
    """002 释言：两路一长一短，汇于「返」。"""
    ink(d, [(70, 300), (170, 300), (250, 250), (330, 200), (400, 196)], w=2.2)
    ink(d, [(70, 120), (150, 120), (215, 165), (330, 190), (400, 196)], w=1.6, col=FADE)
    txt(d, 78, 300, '還', 26, INK, True)
    txt(d, 78, 120, '復', 26, INK, True)
    box(d, 400, 172, 476, 220, w=2.4)
    txt(d, 438, 196, '返', 26, INK, True)
    ink(d, [(330, 196), (400, 196)], w=1.4, col=FADE)
    caption(d, 600, 96, '釋言第二　還復同訓　一緩一促')
    seal(d, 640, 292)

def sc_xun(d):
    """003 释训：叠字成影。"""
    box(d, 190, 120, 330, 260, w=1.6, col=FADE)
    box(d, 210, 132, 350, 272, w=2.2, col=INK)
    txt(d, 280, 202, '穆穆', 30, INK, True)
    ink(d, [(350, 150), (400, 120)], w=1.2, col=FADE)
    ink(d, [(350, 250), (400, 280)], w=1.2, col=FADE)
    txt(d, 470, 120, '敬', 24, INK, True)
    txt(d, 470, 280, '敬', 24, INK, True)
    ink(d, [(470, 152), (470, 244)], w=1, col=FADE)
    caption(d, 600, 96, '釋訓第三　一字疊而成貌　穆穆是和之敬')
    seal(d, 640, 292)

def sc_qin(d):
    """004 释亲：一己三党。"""
    cx, cy = 240, 214
    box(d, cx - 26, cy - 20, cx + 26, cy + 20, w=2.2)
    txt(d, cx, cy - 1, '己', 22, INK, True)
    ink(d, [(cx, cy - 20), (cx, 104)], w=2.0)
    ink(d, [(cx - 20, cy + 16), (144, 292)], w=1.8)
    ink(d, [(cx + 20, cy + 16), (352, 292)], w=1.8)
    for x, y, s in ((cx, 90, '宗族'), (110, 300, '母黨'), (370, 300, '妻黨')):
        box(d, x - 34, y - 15, x + 34, y + 15, w=1.4, col=FADE)
        txt(d, x, y, s, 17, INK)
    caption(d, 600, 96, '釋親第四　一己三黨　線盡見位')
    seal(d, 640, 292)

def sc_gong(d):
    """005 宫室：一堂四向的剖面。"""
    ink(d, [(60, 320), (700, 320)], w=1.2, col=FADE)
    # 门
    box(d, 96, 190, 136, 320, w=2.0)
    txt(d, 116, 130, '門', 20, INK)
    # 屏
    box(d, 160, 250, 184, 320, w=1.6, col=FADE)
    txt(d, 172, 232, '屏', 16, FADE)
    # 庭
    ink(d, [(200, 320), (200, 320)], w=1)
    txt(d, 240, 340, '庭', 18, FADE)
    # 堂
    box(d, 300, 150, 520, 320, w=2.4)
    ink(d, [(300, 150), (410, 90), (520, 150)], w=1.8)
    txt(d, 410, 168, '堂', 24, INK, True)
    # 室
    box(d, 520, 190, 640, 320, w=2.0)
    txt(d, 580, 210, '室', 22, INK, True)
    # 六步：门外趋、中庭走、大路上奔
    txt(d, 80, 356, '門外　趨', 14, FADE)
    txt(d, 226, 356, '中庭　走', 14, FADE)
    txt(d, 470, 356, '大路　奔', 14, FADE)
    caption(d, 690, 110, '釋宮第五　以地定步', size=16)
    seal(d, 690, 290)

SCENES = {1: sc_gui, 2: sc_yan, 3: sc_xun, 4: sc_qin, 5: sc_gong}

def build(n):
    out = os.path.join(os.path.dirname(__file__), '..', '..', 'docs', 'assets', 'fig1')
    os.makedirs(out, exist_ok=True)
    img, d = canvas()
    SCENES[n](d)
    img = img.resize((1328, 699), Image.LANCZOS)
    p = os.path.join(out, '%03da-tu1.jpg' % n)
    img.save(p, quality=92)
    print('fig1', n, '->', p)

if __name__ == '__main__':
    ns = [int(a) for a in sys.argv[1:]] or list(SCENES)
    for n in ns:
        if n in SCENES:
            build(n)
