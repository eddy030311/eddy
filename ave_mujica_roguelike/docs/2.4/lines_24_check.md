# 《Ave Mujica 假面回廊》2.4 文案自检报告（M0）

> 校验对象：`docs/2.4/lines_24.json`、`docs/2.4/ooc_fixes_24.json`、`index.html`（只读比对）。  
> 校验工具：Node.js `JSON.parse` + 完整性/长度/唯一性/原文逐字比对脚本。  
> 总结：**0 错误，0 警告，全部通过。**

## 1. JSON 合法性与唯一性

| 检查项 | 结果 |
| --- | --- |
| `docs/2.4/lines_24.json` 解析 | 通过（`v: 1`，共 **348** 条顶级记录，含 `bond` 对话共 **83** 句 `turns`） |
| `docs/2.4/ooc_fixes_24.json` 解析 | 通过（`v: 1`，共 **24** 条修正） |
| `lines_24.json` ID 重复数 | **0** |
| `who` 字段合法性 | 全部属于规格书允许集合 |
| 睦 / Mortis `voice` 完整性 | 全部 `mortis` / `mutsumi` 台词（含 `bond.turns`）均已显式标注 `mutsumi` / `mortis` / `both` |

## 2. `lines_24.json` 分类条数统计

| `ev` | 规格要求 | 实际条数 | 覆盖明细 |
| --- | --- | ---: | --- |
| `start` | 每名本体 ≥ 2 | **13** | 5 名本体各 2 条 + 便服 3 人各 1 条 |
| `melody` | 每名本体 ≥ 2 | **13** | 5 名本体各 2 条 + 便服 3 人各 1 条 |
| `lowhp` | 每名本体 ≥ 2 | **13** | 5 名本体各 2 条 + 便服 3 人各 1 条 |
| `rescueOther` | 每名本体 ≥ 2 | **13** | 5 名本体各 2 条 + 便服 3 人各 1 条 |
| `rescued` | 每名本体 ≥ 2 | **13** | 5 名本体各 2 条 + 便服 3 人各 1 条 |
| `enterTheatre` | 每名本体 ≥ 2 | **13** | 5 名本体各 2 条 + 便服 3 人各 1 条 |
| `bossFace` | 每名本体 ≥ 2 | **13** | 5 名本体各 2 条 + 便服 3 人各 1 条 |
| `win` | 每名本体 ≥ 2 | **13** | 5 名本体各 2 条 + 便服 3 人各 1 条 |
| `lose` | 每名本体 ≥ 2 | **13** | 5 名本体各 2 条 + 便服 3 人各 1 条 |
| `camp` | 9 旗标 × 5 本体（≥ 45） | **48** | 5 名本体 × 9 旗标（45）+ 便服 3 人 `idle`（3） |
| `bond` | 10 对 × 3 档（30 段，每段 2–4 句） | **30** | 10 个字母序 `|` 键 × tier 1/3/5，共 **83** 句 `turns` |
| `bondTitle` | 10 对关系称号 | **10** | 10 对全部齐备，4–5 字 |
| `bubble` | 每名本体每种 ≥ 2，≥ 60，4–10 字 | **79** | `doloris`/`timoris`/`amoris`/`oblivionis` 各 5 类×3（60）+ `mortis` `persona`×4 与其余 5 类×3（19） |
| `kingIntro` | 与下列合计 ≥ 10 | **2** | 初见/再见开场 |
| `kingHint` | phase 1/2/3（只说阶段特征） | **3** | 1：空白面行礼反击；2：别贴太久防抓；3：提线拉向中央 |
| `kingRevenge` | — | **2** | 首次复仇成功 |
| `kingStreak` | — | **2** | 连败 ≥ 3 |
| `kingEmpty` | — | **2** | 无同伴直面王「空席」 |
| `pactRule` | 仅 4 条（`aff`/`encore`/`pain`/`price`） | **4** | 含 `name`/`desc`/`who`/`voice`/`text` |
| `pactTier` | tier 4 与 tier 8 各 5 句 | **10** | tier 4（5）+ tier 8（5） |
| `lvTitle` | Lv 10/20/30/45/60/90 × 5 本体（30） | **30** | 全部含 `title`（4–5 字）+ `text` |
| `d5` | 4 条 | **4** | `hint` / `shelf` / `buy` / `refuse` |
| `commander` | 5 条 | **5** | `name` / `subtitle` / `open` / `win` / `fail` |
| **合计** | — | **348** | 所有 `ev` 均达标或超额 |

## 3. 长度校验结果（含标点，按 Unicode 字符数计）

| 类别 | 规格上限/范围 | 实际最小 | 实际最大 | 越界条数 |
| --- | --- | ---: | ---: | ---: |
| 对话 / 弹窗（含 `bond.turns`、`camp`、`king*`、`lvTitle.text`、`d5`、`commander` 除名称外） | ≤ 30 字 | 11 | 25 | **0** |
| 战斗气泡 `bubble` | 严格 4–10 字 | 5 | 8 | **0** |
| 名称 / 称号（`bondTitle`、`lvTitle.title`、`pactRule.name`、`commander.name`） | 4–6 字 | 4 | 5 | **0** |
| 契约说明 `pactRule.desc` | ≤ 25 字 | 17 | 20 | **0** |
| 契约台词 `pactRule.text` | ≤ 20 字 | 15 | 15 | **0** |
| OOC 修正新句 `ooc_fixes_24.json` `new`（不含 `motto:'...'` 外壳） | ≤ 30 字 | 10 | 29 | **0** |

> 备注：初审时发现 `MEET.timoris.line` 新句含引号共 31 字，已精简为 27 字并通过复检。

## 4. `ooc_fixes_24.json` 与 `index.html` 逐字核对

共 **24** 条修正，**全部在 `index.html` 中精准出现 1 次且标注行号完全一致**（无缺失、无歧义）。其中标记 `"shared": true` 的共享项共 **6** 条，交由 Codex 决定在第一世界改读新表或确认隔离策略：

| `where` | 行号 | 匹配次数 | `shared` | 新句字数 |
| --- | ---: | ---: | :---: | ---: |
| `MJF[2].crack` | 1719 | 1 | 否 | 10 |
| `CAPL.doloris` | 4108 | 1 | 否 | 25 |
| `CAPL.mortis` | 4108 | 1 | 否 | 26 |
| `CAPL.amoris` | 4109 | 1 | 否 | 24 |
| `CAPL.oblivionis` | 4110 | 1 | 否 | 22 |
| `RESCUE.mortis` | 1714 | 1 | **是** | 29 |
| `RESCUE.timoris` | 1714 | 1 | **是** | 25 |
| `RESCUE.amoris` | 1715 | 1 | **是** | 26 |
| `RESCUE.oblivionis` | 1715 | 1 | **是** | 25 |
| `RESPL.doloris` | 4111 | 1 | 否 | 24 |
| `RESPL.mortis` | 4111 | 1 | 否 | 24 |
| `RESPL.amoris` | 4112 | 1 | 否 | 22 |
| `PARTYL.doloris` | 4113 | 1 | 否 | 21 |
| `PARTYL.mortis` | 4113 | 1 | 否 | 22 |
| `PARTYL.amoris` | 4113 | 1 | 否 | 22 |
| `MEET.doloris.line` | 1950 | 1 | 否 | 29 |
| `MEET.doloris.thanks` | 1951 | 1 | 否 | 25 |
| `MEET.timoris.line` | 1954 | 1 | 否 | 27 |
| `MEET.timoris.thanks` | 1955 | 1 | 否 | 25 |
| `MEET.amoris.line` | 1956 | 1 | 否 | 28 |
| `MEET.amoris.thanks` | 1957 | 1 | 否 | 27 |
| `MEET.oblivionis.line` | 1958 | 1 | 否 | 28 |
| `CHARS.uika.motto` | 1623 | 1 | **是** | 15 |
| `CHARS.sakiko.motto` | 1631 | 1 | **是** | 14 |
