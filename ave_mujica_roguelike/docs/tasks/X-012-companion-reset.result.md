# X-012 同伴系统重置（第一阶段）结果

分支：`ai-codex-gpt`（未切分支、未 commit、未推送）。仅改动第一世界；「假面之下」与喵梦线未改动；`CPASS` 共用对象保持原样，便服角色（uika / mutsumi / sakiko）与 Amoris / Oblivionis 的战斗被动未改动。

## 一、实现摘要

1. **选人页精简（第一世界）**（`index.html`）
   - `buildTabs()` 隐藏第一世界角色卡片上的 `Lv` 角标；`selChar()` 在 `WORLD===1` 时隐藏 `#sLv` 等级卡和 `#sStats` 数值格（个人等级系统与存档保留）。
   - `selAbil()` 在 `WORLD===1` 时不再显示「探索」行，且不显示 `CROLE` 的 `pro` / `con` / 定位标签；Doloris / Mortis / Timoris 显示「被动」与「同伴」两行新文案。
   - `cr()` 在 `G.world===1` 时将 `['sight','sound','sense','sell','buy','coin','talk','loot']` 统一返回 `1`；`cpas()` 在 `G.world===1` 时返回 `PASSIVE24[ch().id]?.id||null`，消除第一世界角色间的探索差异。
   - `OWEV` 中的 `piano` / `telescope` / `cucumber` 移除按角色区分的探索收益差异，仅保留台词彩蛋。

2. **三位人偶新被动（第一世界）**（`index.html`）
   - 新建独立对象 `PASSIVE24`（`chorus` / `twins` / `guard`），未修改与便服角色共用的 `CPASS` 旧对象（`resonance` / `mirrorloot` / `silent` / `hidden` / `value`）。
   - **Doloris**（`accentHeal24` / `perfPassive`）：每次触发强音治疗自己与所有存活同伴 10% 最大生命；作为存活同伴时，玩家触发强音全队恢复 `Math.min(0.1, 0.02 * G.allies.length)` 最大生命（每多一位同伴 +2%，上限 10%）。
   - **Mortis**（`mirrorEntry24` / `addAlly` / `owBegin` / `updMirrors` / `runSnapG`）：移除 `CROLE.mortis.clone`、`owCloneTick` 与 Fever 补召（`doSkill` 第一世界不补召，文案改为 `mortisFever24`）；入场或作为同伴加入时召唤 2 个无定时消失（`life: undefined`、`dm: .45`）的镜中 Mortis，仅在生命耗尽时移除，并通过 `g.mirrorHp` 保存/恢复存活镜像（空数组不补召）。
     - **本次续做补充修复**：`runSnapG()` 第 10631 行增加空值防御 `(G.mirrors||[]).filter(...)`，避免 `G.mirrors` 未初始化时抛异常。
   - **Timoris**（`teamGuard24` / `hurtPlayer` / `allyHurt`）：第一世界 Timoris 主角自身受到伤害 ×0.6（−40%）；作为存活同伴时，玩家与全部同伴受到伤害 ×0.75（−25%），倒下后不再提供团队减伤。

3. **过时测试断言更新**（`tools/test/sk3.cjs`）
   - 因主线 2.4.3 / 2.4.4 现行三技能数值调整（`SK3={signature:40,legacy:30,...}`、`SK3T.requiem={cd:40,...}`、`sk3Active(i)` 仅在 `s.sig && G.feverT>0` 时冻结冷却、`requiem` 在 `sk3On()` 下仅回血 25% 与复活倒下同伴而不再附加 `regen` buff），更新了原写死 `18` 秒冷却和旧行为的断言：
     - 传承冷却：`[30, 40]`（`meteor` 30、`requiem` 40），验证 `G.sk3fx.meteor && !G.sk3buff.requiem && P.hp >= P.maxHp * 0.75`。
     - 专属技能冷却：`40`（回忆满 6/6 后 ×0.8 = `32`）。
     - `skHit()` 冷却返还：Fever 激活期间第 0 槽冻结（减 `0`），第 1、2 槽各减 `0.15`。

## 二、截图产物

- 选人页电脑（1280×720）：`docs/2.4/companion/select_desktop.png`（已目检，无 Lv/数值格/探索/优缺点，被动与同伴两行显示清晰）
- 选人页手机（844×390）：`docs/2.4/companion/select_mobile.png`（已目检，布局正常）
- `sk3` 运行更新：`docs/2.4/sk3/desktop.png`、`docs/2.4/sk3/mobile.png`

## 三、自查结果

所有浏览器测试均遵守全机排队锁 `C:/Users/yu696/OneDrive/Desktop/AveMujica/.chrome.lock`（内容 `X2`），测试结束已删锁、关浏览器，临时基线文件与对比目录已清理。

1. **内联 `<script>` 语法检查（`node --check`）**：通过
   - `script[0] node --check OK (999995 bytes)`
   - `script[1] node --check OK (419929 bytes)`
   - `combined scripts node --check OK`

2. **三被动与 `CPASS` 数值验证脚本（Node `vm` 沙盒直接提取运行 `index.html` 实际函数）**：全部通过
   - `PASS 0`: `CPASS` 与便服共用对象引用及内容未变，`PASSIVE24` 使用独立新 ID；第一世界全角色 8 项探索倍率全部为 `1`，`cpas()` 仅三位返回 `chorus`/`twins`/`guard`、其余返回 `null`；第二世界仍保留原 `value`/`silent` 与倍率（`sell=1.2`、`sight=0.7`）。
   - `PASS 1`（Doloris）: 主角强音 `+10%`（玩家 100→120，存活同伴 50→65，倒下同伴不回血）；作为同伴 1~6 人时分别恢复 `1=+2%, 2=+4%, 3=+6%, 4=+8%, 5=+10%, 6=+10%`，Doloris 倒下时 `0%`。
   - `PASS 2`（Mortis）: 入场召唤 `2` 个镜像（`life=undefined`、`dm=0.45`）；推进 120 秒仍存活 `2` 个；分别击杀后 `2 -> 1 -> 0`；从 `mirrorHp=[]` 恢复为 `0` 个（不补召），从 `[{hp:37,...}]` 恢复为 `1` 个且 `hp=37`；确认 `owCloneTick` 已移除。
   - `PASS 3`（Timoris）: 实跑 `hurtPlayer` 与 `allyHurt`——Timoris 主角受击 `100 -> 40`（−40%）；Timoris 作为存活同伴时，玩家受击 `40 -> 30`（−25%）、Timoris 同伴与另一同伴受击均 `40 -> 30`（−25%）；Timoris 倒下后减伤消失（恢复受满 40）。

3. **`smoke24`**（`python -I tools/test/smoke24.py index.html 12`）：通过
   - `state {'state': 'play', 'hp': 100, 'world': 1, 'ow': True, 'ver': None}`
   - `errors 0`

4. **`sk3`**（`node tools/test/sk3.cjs`）：通过
   - `(1, false)`、`casts: 4, cooldowns: [32, 0, 0], enhanced: 1.495, rewards: 2, legacy 1 chart`
   - `(1, true)`、`casts: 4, cooldowns: [32, 0, 0], enhanced: 1.495, rewards: 2, legacy 1 chart`
   - `(3, false)`、`legacy 3 chart`
   - `(4, false)`、`legacy 4 chart`
   - `sk3 OK, errors 0`

5. **`w2cmp24`**（`HEAD` 导出临时基线对比当前 `index.html`）：通过
   - `base ({'x': 414.333, 'y': 254, 'en': 4, 'type': 'combat', 'world': 2}, {'en': [], 'wv': 2, 'obs': 3, 'px': 256, 'py': 254, 't': 0, 'room': 1, 'act': 1}, [])`
   - `new  ({'x': 414.333, 'y': 254, 'en': 4, 'type': 'combat', 'world': 2}, {'en': [], 'wv': 2, 'obs': 3, 'px': 256, 'py': 254, 't': 0, 'room': 1, 'act': 1}, [])`
   - `pixels 230400 diff 0`
