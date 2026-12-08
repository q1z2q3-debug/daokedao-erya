# 润泽说 道可道之尔雅

> 润泽（润泽博士）《道可道》系列读本。《说文》五百四十部之后，转读《尔雅》十九篇：说文讲形，尔雅讲义；形立而后义周，义周而后经通。
> 本期为**一篇一导读**（v1.0.0，十九篇全满）：导读五段（篇题、所训、条例、读法、图说），一课双图（纸本＋义理 SVG）＋田字格。下一阶段为**一篇之内逐条读**（一条一课，体例已立于 `book/体例.md`，尚未开卷）。

## 条目

- 站点：https://q1z2q3-debug.github.io/daokedao-erya/
- 叙（说文之后，为什么读尔雅）：https://q1z2q3-debug.github.io/daokedao-erya/intro.html
- 十九篇总目：https://q1z2q3-debug.github.io/daokedao-erya/mulu.html
- 第一课：https://q1z2q3-debug.github.io/daokedao-erya/k/001.html
- 安卓离线包：https://q1z2q3-debug.github.io/daokedao-erya/dl/daokedao-erya-v1.0.2.apk （2.6 MB，零权限、断网可读）
- 仓库：https://github.com/q1z2q3-debug/daokedao-erya

## 底本与参校

底本：《尔雅》经文，《十三经注疏》本（郭璞注、邢昺疏）。参校：郝懿行《尔雅义疏》、邵晋涵《尔雅正义》、王念孙《尔雅郝疏刊误》、段玉裁《说文解字注》。字形回接《说文》五百四十部；两书不合者两存。

## 结构

```
book/体例.md        体例（两类读法、段式、双图、缺字硬线）
book/叙.md          卷首
book/chapters.json  课次表
book/19.json        十九篇全表
book/k/NNN.md       课稿
scripts/build_site.py   站点构建
scripts/fig/scene.py    图一（纸本 Pillow）
scripts/fig/fig2.py     图二（义理 SVG 760×400）
scripts/fig/grid.py     田字格
docs/               站点（Pages 走 main:/docs）
```

## 许可

正文 CC BY-NC-SA 4.0；`scripts/` MIT。
