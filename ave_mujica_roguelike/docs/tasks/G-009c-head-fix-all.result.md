# G-009c 其余超标帧头身修正

## 做了什么
- 按 `docs/2.4/char_design_ref.md` 第 5 节与 `tools/art24/fix_run_head.py`，修了奔跑行（row 1，6 帧）：
  - Doloris：头 0.9 倍（22→20），躯干补 2 行；头部面积占比 44–47% → 38–41%（idle 39%）。
  - Uika：头 0.92 倍（24→22），躯干补 2 行；50–55% → 42–47%（idle 47%）。
  - Mortis：头 0.93 倍（24→22），躯干补 1 行；40–44% → 36–39%（idle 34%）。
- 目视合格、只登记不改（写在 `check_head.py` 的 `OKFRAMES`，带理由）：Mortis hurt 0、melee 1/2/4、ranged 1（她的 idle 占比只有 34%，披风裙摆大，不是头大）；Mortis skill 5（蹲姿施法）；Mutsumi ranged 3/4（前倾弹奏，头没变大）。
- `check_head.py` 更新：新增 `HROW`（Doloris/Uika/Mortis 奔跑头高）与 `OKFRAMES`；全员现在 `head check: OK`。
- 对照图：`docs/2.4/masks/compare_all_headfix.png`（每角色旧/新两排：左 idle、右 run0–5，带红黄青绿参考线；最下排是登记不改的 7 帧）。**请主人看过再合并。**

## 自检
- `check_head.py` 全员通过（脚底基线、奔跑总高、面积占比）。
- 图集尺寸 648×576 未变；`index.html` 未改，所以没跑 node --check / smoke24（轻度测试）。

## 限制
- 缩放+补行修法，边缘略软；Doloris 脸部的面具缩小后更像一团深色，主人觉得糙的话等重画。
- 对照图里新图的「青线」是该帧自己的下巴线（登记的新头高），黄线是 idle 下巴。
