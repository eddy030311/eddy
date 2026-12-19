# 2.4 M1 进度

分支 `ai-codex-2.4`。本次完成 A1、A2、A3 代码和 A4。行号对应本次提交的 `index.html`。第 1062 行的 `F24` 可逐项置 0 回退，第一世界漫游和所属剧场启用。没有改第二世界专属代码、资源或版本号。

## 实现

| 项目 | 函数与行号 | 行为 |
| --- | --- | --- |
| A1 | `spawnMK` 2360、`mkNext` 2435、`mkDown` 2469 | 每张脸独立轮换普招，三阶段另起游标。换脸和特殊技仍由原序号决定。 |
| A2 | `meleeHit24` 3312、`pickAttack24` 3316、`atkPick` 3332、`doMelee` 3339、`doRanged` 3369、`updPlayer` 3528、`owBegin` 8144 | 同一帧的图标和出手共用目标、方向、模式与末击范围。保留破障优先、手瞄和远程偏好。远转近向内收 6 像素，近转远不超出真实半径。挥刀时再次检查扇区与距离。 |
| A3 | `D5TEXT24` 1064、`EVX.route` 3788–3789、`owShop` 8814、`mechOutcome` 9504 | 禁物品时按现有每件 20 基础花瓣折算，提示实际余额差。B 线未持谱才陈列，确认时复核，拒绝可再选。复用旧商店的固定 0 花瓣价格和 `G.score`，绕开旋律计价。 |
| A4 委托 | `owBegin` 8144、`owqCredit24` 8773、`owqTick` 8778、`owqAccept` 8781、`owqBoard` 8796、`memRunEnd` 7349 | 开局先清委托再按档恢复。四座普通馆已清可追认第三页，已有落幕可追认第四页。只补主线，支线实际交付另记 `owq.sideDone`，结算兼容原支线。 |
| A4 评价 | `judgeHit` 2895、`comboUp` 2907、`dodgeJudge` 2916、`judgeFor24` 2930、`chapRes` 2936、`showJRes` 2937、`chJudge` 3163 | 宅邸与舞台按馆累计五档判定和最大连击，野外不计。每馆只结算一次，沿用不足 8 判不评级的规则。 |

`RUNVER` 仍为 1。新字段随已有的 `owq` 和 `thm[k].judge24` 保存，无需扩展顶层字段。旧档缺字段从零开始，不从混合总数猜测支线次数或各馆分数。

## 验证

以下命令从仓库根目录运行。

- 两段内联脚本分别抽出传给 `node --check`，均通过。`git diff --check` 通过。
- 修改前已全文检索新增全局名。修改后第一段各声明一次 `F24`、`D5TEXT24`、`meleeHit24`、`pickAttack24`、`judgeFor24`，第二段仅新增 `owqCredit24`，无重名。
- `node ave_mujica_roguelike/tools/test/mk24.cjs` 直接抽取游戏调度与转阶段代码，固定种子 24，每阶段 120 次。关闭与开启 A1 对比，特殊技和换脸逐次相同，二阶段近距及远距序列均相同。输出如下。

```text
P1 scepter 7, throw 7, conduct 12, claw 7, tears 7, bow 20, mask1 30, masq 13, decree 17
P2 mimic 40, claw4 20, barrage 20, grab 20, charge 20
P3 lash 27, sweepC 27, chain 26, fall 10, strings 10, solo 10, faceless 10
120/phase, keys 18 -> 21, special slots identical
```

- `python -I ave_mujica_roguelike/tools/test/smoke24.py ave_mujica_roguelike/index.html 12` 在本机无头 Chrome 开局、移动和攻击，返回 `state=play, hp=100, world=1, ow=True, errors 0`。

- 额外 Playwright 断言在常规 Chrome 和 SwiftShader 两种配置通过。后者首次渲染耗时过长，改用 640×360 并关闭 2D Canvas 硬件加速后完成。首名角色近战半径 27，检查了边界、6 像素滞回、末击、手瞄及模拟破障方向。非 B 线不陈列，B 线拒绝后可再选，确认后不重复上架。狂欢下家具奖励余额与提示均为 10 花瓣。
- 在开局页面注入委托和剧场状态，验证新局清空、第三和第四页追认、旧在接状态补认及支线单独计数。甲馆 2 次 PERFECT、乙馆 1 次 MISS、甲馆舞台再 1 次 PERFECT，甲馆结果为 3 次 PERFECT、0 次 MISS，最大连击 2。检查了 `owSnap()` 与 `runSnapG()` 中的判定和支线数据。

## 已知限制与未做项

- 第五乐章四句为 `TODO-24-TEXT` 占位，等待 Gemini 文案。规格未指定金额，暂沿用旧价。A5 等文案，本次未做。
- 尚未完整通关四种结局、实机复核手机手感或完成全套新旧档回归。后续里程碑、合并和发布未执行。
