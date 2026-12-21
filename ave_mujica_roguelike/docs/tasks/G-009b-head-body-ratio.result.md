# G-010 头身比例：Oblivionis 奔跑帧修正 + 全员规范

## 做了什么
- 量了全员 8 个精灵（idle/run/攻击等所有帧）：发顶/脚底/总高、头部面积占比（`tools/art24/check_head.py`）。
- 规范写进 `docs/2.4/char_design_ref.md` 第 5 节（画布基线、头高、面积占比、各动作允许浮动、画新图时的做法）。
- 修 Oblivionis 奔跑帧（`assets/oblivionis.png` 第 2 行，6 帧）：头缩到 0.9 倍（22→20 px）、躯干补 2 行，脚底仍在 y=68。没用生图，用现有帧改的（脚本 `tools/art24/fix_run_head.py`，可重现）。
- 对照表：`docs/2.4/masks/compare_obl_run_headfix.png`（上：旧图；中：新图；下：其它动作帧未改；带参考线）。**请主人看过再合并。**

## 发现
- Oblivionis 奔跑帧的头**高度**和 idle 一样（22 px），不是头变大；问题是 3/4 侧脸 + 披发让头部面积占整帧 47–48%（idle 39%，+9，全员涨幅最大），躯干又细（宽 20–24，idle 30），所以「头大身体小」。
- 修后头部面积 41–42%（+3），总高 58–59，脚底 68，合格。
- 其它动作帧（hurt/melee/ranged/skill）36–40%，合格，未改。
- 全员超标帧共 20 个，只列出没改（见规范 5.5）：Doloris run×4、Mortis run×5 等 11 帧（skill 5 是蹲姿，需人工看）、Uika run×3、Mutsumi ranged×2。面积占比是粗判据，请以对照图为准。

## 自检
- `check_head.py oblivionis`：OK；全员脚底基线、奔跑总高全合格（面积占比 20 帧超标，已列）。
- 两个内联 script 各 `node --check`：通过（index.html 未改）。
- 帧载入：`check_head.py` 逐帧读取 8 个图集，尺寸 648×576，没有空帧。
- 没有开浏览器，没跑 smoke24（轻度测试规则）。

## 限制
- 头高 H 是我在 5 倍标尺图上用眼睛读的，不是程序量的（程序只量发顶、脚底和面积）。
- 修图是缩放 + 复制行，像素风有轻微糊边（已把颜色吸回原调色板）；若主人嫌糙，等生图额度回来重画奔跑帧。
- Mortis 全套、Doloris 骑行图照旧等额度。
