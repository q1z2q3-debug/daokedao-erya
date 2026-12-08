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

def sc_qi(d):
    """006 释器：三鼎并列，金分二等。"""
    # 鼐（绝大）
    box(d, 96, 196, 216, 300, w=2.2)
    ink(d, [(100, 196), (104, 170), (132, 170), (136, 196)], w=1.5)
    ink(d, [(176, 196), (180, 170), (208, 170), (212, 196)], w=1.5)
    ink(d, [(110, 300), (104, 326)], w=1.5)
    ink(d, [(156, 300), (156, 328)], w=1.5)
    ink(d, [(202, 300), (208, 326)], w=1.5)
    txt(d, 156, 252, '鼐', 30, INK, True)
    txt(d, 156, 344, '絕大', 14, FADE)
    # 鼒（圆弇上）
    ink(d, [(300, 236), (312, 208), (348, 198), (388, 208), (400, 236)], w=1.9)
    box(d, 300, 236, 400, 300, w=1.9)
    ink(d, [(324, 300), (320, 322)], w=1.3)
    ink(d, [(376, 300), (380, 322)], w=1.3)
    txt(d, 350, 268, '鼒', 26, INK, True)
    txt(d, 350, 344, '圓弇上', 14, FADE)
    # 釴（附耳外）
    box(d, 470, 206, 570, 300, w=1.9)
    box(d, 448, 208, 468, 240, w=1.4, col=ZHE)
    box(d, 572, 208, 592, 240, w=1.4, col=ZHE)
    ink(d, [(492, 300), (488, 324)], w=1.3)
    ink(d, [(548, 300), (552, 324)], w=1.3)
    txt(d, 520, 264, '釴', 26, INK, True)
    txt(d, 520, 344, '附耳外', 14, FADE)
    ink(d, [(96, 366), (560, 366)], w=0.9, col=FADE)
    txt(d, 100, 380, '金　璗／其美者鏐　　銀／其美者鐐', 11, FADE, anchor='lm')
    caption(d, 690, 96, '釋器第六　形質分名', size=16)
    seal(d, 690, 290)

def sc_yue(d):
    """007 释乐：五音两号，大小二鼓，独作四名。"""
    names = [('宮', '重'), ('商', '敏'), ('角', '經'), ('徵', '迭'), ('羽', '柳')]
    for i, (a, b) in enumerate(names):
        x = 70 + i * 96
        box(d, x, 92, x + 76, 148, w=1.6)
        txt(d, x + 38, 120, a, 22, INK, True)
        txt(d, x + 38, 172, b, 16, FADE)
        ink(d, [(x + 38, 148), (x + 38, 160)], w=0.9, col=FADE)
    txt(d, 70, 204, '正名定其位　別名記其用', 12, FADE, anchor='lm')
    # 大鼓 鼖
    ink(d, [(110, 300), (110, 252), (168, 236), (226, 252), (226, 300)], w=2.0)
    ink(d, [(110, 300), (226, 300)], w=2.0)
    txt(d, 168, 280, '鼖', 20, INK, True)
    txt(d, 168, 322, '大鼓', 13, FADE)
    # 小鼓 應
    ink(d, [(276, 300), (276, 268), (306, 258), (336, 268), (336, 300)], w=1.6)
    ink(d, [(276, 300), (336, 300)], w=1.6)
    txt(d, 306, 288, '應', 14, INK, True)
    txt(d, 306, 322, '小者', 13, FADE)
    ink(d, [(380, 366), (640, 366)], w=0.9, col=FADE)
    txt(d, 100, 380, '徒鼓瑟謂之步　徒吹謂之和　徒歌謂之謠　徒擊鼓謂之咢', 10, FADE, anchor='lm')
    caption(d, 690, 96, '釋樂第七　一音兩號', size=16)
    seal(d, 690, 290)

def sc_tian(d):
    """008 释天：一天弧，四时四色，中为玉烛。"""
    import math
    cx, cy, r = 380, 330, 300
    pts = []
    for i in range(41):
        a = math.pi + i * math.pi / 40
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    ink(d, pts, w=1.8, col=FADE)
    txt(d, 380, 150, '蒼', 30, INK, True)
    txt(d, 380, 186, '穹蒼・蒼天', 13, FADE)
    cells = [('青陽', '春', 96, 96), ('朱明', '夏', 540, 96),
             ('白藏', '秋', 96, 268), ('玄英', '冬', 540, 268)]
    for (nm, ss, x, y) in cells:
        box(d, x, y, x + 96, y + 52, w=1.4, col=FADE)
        txt(d, x + 48, y + 22, nm, 19, INK, True)
        txt(d, x + 48, y + 42, ss, 12, FADE)
    dot(d, 380, 262, 3.4)
    txt(d, 380, 284, '玉燭', 15, ZHE)
    txt(d, 380, 306, '四氣和', 11, FADE)
    caption(d, 690, 110, '釋天第八　四時以象　四氣曰玉燭', size=15)
    seal(d, 690, 290)

def sc_di(d):
    """009 释地：四水横界，州名散置。"""
    import math
    for y, nm in ((126, '河'), (188, '濟'), (250, '漢'), (312, '江')):
        pts = []
        for k in range(0, 141):
            x = 64 + k * 4
            pts.append((x, y + 3.2 * math.sin(k / 11.0)))
        ink(d, pts, w=1.5, col=FADE)
        txt(d, 640, y, nm, 13, FADE)
    txt(d, 300, 108, '冀', 20, INK, True)
    txt(d, 140, 108, '雝', 18, INK)
    txt(d, 470, 108, '幽', 16, INK)
    txt(d, 200, 170, '豫', 16, INK)
    txt(d, 400, 170, '兗', 16, INK)
    txt(d, 540, 170, '徐', 15, FADE)
    txt(d, 180, 232, '荊', 15, INK)
    txt(d, 360, 336, '楊', 15, INK)
    txt(d, 140, 356, '九名之中八以水界　燕齊以國為界　是變例', 11, FADE, anchor='lm')
    caption(d, 690, 96, '釋地第九　以水為界', size=16)
    seal(d, 690, 290)

def sc_qiu(d):
    """010 释丘：一成、再成、三成，绝高为京。"""
    ink(d, [(70, 330), (700, 330)], w=1.2, col=FADE)
    # 一成 敦丘
    ink(d, [(96, 330), (132, 264), (214, 264), (250, 330)], w=1.8)
    txt(d, 173, 298, '敦丘', 15, INK, True)
    txt(d, 173, 350, '一成', 12, FADE)
    # 再成 融丘（锐上）
    ink(d, [(280, 330), (306, 292), (430, 292), (456, 330)], w=1.8)
    ink(d, [(352, 292), (370, 252), (392, 292)], w=1.8)
    txt(d, 380, 316, '融丘', 13, INK, True)
    txt(d, 388, 350, '再成　銳上', 12, FADE)
    # 三成 昆仑丘
    ink(d, [(486, 330), (506, 294), (536, 294), (536, 264), (562, 264), (562, 234),
            (576, 234), (576, 208), (590, 208), (590, 234), (604, 234), (604, 264),
            (630, 264), (630, 294), (660, 294), (680, 330)], w=1.8)
    txt(d, 584, 302, '崑崙丘', 12, INK, True)
    txt(d, 584, 350, '三成', 12, FADE)
    ink(d, [(92, 366), (660, 366)], w=0.9, col=FADE)
    txt(d, 100, 380, '絕高為京　非人為之丘　　天下名丘五　三在河南其二在河北', 10, FADE, anchor='lm')
    caption(d, 690, 96, '釋丘第十　以形為名', size=15)
    seal(d, 690, 290)

SCENES = {1: sc_gui, 2: sc_yan, 3: sc_xun, 4: sc_qin, 5: sc_gong,
          6: sc_qi, 7: sc_yue, 8: sc_tian, 9: sc_di, 10: sc_qiu}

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
