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

## M2

基线 `6468282`，分支 `ai-codex-2.4`。下列行号对应本次提交的 `index.html`。第 1063 行的 `F24.a5 / b6 / b7 / b9` 可分别置 0 回退。

### 完成项

- **A5**　对基线逐字计数，24 条 `old` 各命中一次。MJF（1724）、MEET（1954）、CAPL / RESPL / PARTYL（4358–4363）取新文本。6 条共享项保留原表，第一世界由 `motto24`、`MOTTO24` 和 `RESCUE24`（1717–1718、4332）分流。仅取 `lines_24.json` 的 d5 四句放入 `D5TEXT24`（1064），接老人偶师和 `owShop`（9051），延用 M1 定价和触发条件。
- **B6 时间与反馈**　`HitClock24`、`resetHit24`（3457–3482）和 `frame`（7279）按真实冻结区间扣时，同帧取最大，250 ms 内最多 90 ms，余量不足 12 ms 不批。中断只取消尚未消费的部分。二重奏 90 ms 共用预算，Boss 终结 350 ms 单列，转阶段不加停顿。震屏默认开，存入 `amj_settings.shake`。
- **B6 参数**　`doMelee`（3402）、`impact24`（3520）、`hurtEnemy / killEnemy / hurtPlayer`（3619 / 3652 / 3665）使用以下「停顿 ms / 震幅」组合。近战普通 35 / 0.6、末击 85 / 2、暴击 55 / 1.5、击杀 45 / 1.2、精英击杀 90 / 3。远程普通 0 / 0、暴击 18 / 1.5、击杀 25 / 1.2、精英击杀 45 / 3。玩家掉血 0 / 2.5，方向暗角 280 ms，缺来源时弱提示。
- **B6 音画**　`sound24 / drawHit24 / pose24`（3507 / 3543 / 3564）、`update`（3692）、`render / tintFx / drawFx`（7295 附近、7328、7416）。非 Boss 受击 80 ms，拉宽至 1.12、压至 0.9，退 2 像素，精英幅度减半。白芯 120 ms，上限 3。火花 4 / 6 根，上限 24。瓷片 3 / 5 片，落地后淡出 0.5 s，上限 12，精英环 1。低档去芯、去碎片，火花减半。数字上限 40，1.2 倍在 100 ms 回落，暴击延长 0.8 s，拥挤阈值选为 24 条。复用噪声缓冲，每帧最多一组双层音，同时最多 4 组，音高 ±4%。
- **B7**　`dashInput24 / graze24 / doDash / updPlayer`（3483 / 3490 / 3571 / 3727）。键盘、触屏、手柄统一记录 100 ms，过滤键盘重复，骑车、游泳、倒地、弹窗、失焦清空。按 80 ms 线段最近点和实际弹丸半径 + 3.5 判定，单弹去重，每闪至多奖励一次。普通 +2，Oblivionis 保留近弹 +8，共用出口，不写 `pdN`。
- **B9**　`gfxRows24 / GFX / setGfx24 / gfxPanel24 / resize`（2112–2162）及 `showSettings`（4145）。触屏默认中，其余高，逐项设置自动转自定义，持久化到 `amj_settings.gfx`。规格列出的存档字段漏列了辉光，补用 `bloom`。自动降分辨率仅改运行值，按有效分辨率逐级下降。
- **B9 渲染**　`rayDraw` 至 `postDraw`（2250–2309）、`burst / updAmb`（2617 / 3855）、`note24`（3254）、`owBgScale`（8296）、`owShadows / shade24 / owAtmosUnder / owAtmosOver`（8341–8359）、`owOverlay / owEpic / owGrade`（8839 / 8853 / 8874）、`owHouseOver / thEpic`（9208 / 9603）。低中高光照图 1/4、1/2、1/2，弹光合计 20、60、不限，投影 0、1、2，粒子倍率 0.4、0.7、1，上限 110、180、260，地面纹理 1、1.5、2 倍。烘焙 2048、2048、4096，`prepRooms / r3room / R3F`（4121 / 5730 / 5747）将档位纳入 IndexedDB 键并隔离内存缓存。战争迷雾和危险预警保留。第二世界只应用分辨率和粒子设置。

### 验证

- 两段内联脚本分别通过 `node --check`，合并编译通过。用 Acorn 枚举顶层声明，与基线全文及另一段脚本交叉核对，新增 26 + 1 个名字无冲突。`git diff --check` 通过。
- `python -I ave_mujica_roguelike/tools/test/smoke24.py ave_mujica_roguelike/index.html 12` 默认、低、中、高四次均为 `state=play, world=1, ow=True, errors 0`。分档额外 JS 用 `()=>{setGfx24('low');endCut();return [GFX.preset,QUAL,G.paused]}`，另两档替换为 mid、high。
- `node ave_mujica_roguelike/tools/test/hitstop24.cjs` 直接抽取游戏时钟，各模拟 12 秒快速命中，检查所有冻结区间的起止点和各点后移 250 ms 的窗口。30 / 60 / 120 Hz 分别产生 222 / 178 / 230 段，峰值均为 90.000 ms。另检查了部分帧消费、同帧取最大、清余额、12 ms 门槛和 Boss 例外。
- Playwright 额外断言通过。检查预设转自定义、震屏开关、充能恢复后闪避、101 ms 过期、同弹去重、+2 与 +8、不增加 `pdN` 或慢动作，以及 32 次连续暴击和精英击杀时的 24 根火花、12 片瓷片和 1 个金环。
- **第二世界**　用修改前保留的 `6468282` 页面副本和本次页面，在 640×360 无头 Chrome、SwiftShader、高档下固定随机种子。注入 `WORLD=2;OWLAST=0;startRun(CHARS.findIndex(c=>c.id==='oblivionis'))`，跳过过场和章节卡，第一战斗房间向右移动 100 次 1/60 秒，两边均有 3 名敌人，角色坐标相同，无页面错误。Playwright 全屏截图用 Pillow 逐像素比较 RGB，230400 像素中差异 **0**。结论限于该开局画面。

### 三档帧耗

复测入口为 `python -I ave_mujica_roguelike/tools/test/gfx24.py`。本机无头 Chrome，960×540 CSS 像素，DPR 2，关闭 2D Canvas 硬件加速及浏览器帧率限制。固定档位，跳过游戏帧率限制和自动降档，按 RAF 调用实际 `update` 与 `render`，用 `performance.now()` 计算连续至少 10 秒的平均帧间隔。森林大世界由 `owBegin` 生成，共 266 名敌人。剧场通过 `thBuild` 进入第一馆首个战场，跳过已读章节卡，5 名敌人，玩家无敌，战斗未暂停。每格为毫秒 / 帧，括号为采样帧数。

| 场景 | 低 | 中 | 高 | 低档较高档帧耗下降 |
| --- | ---: | ---: | ---: | ---: |
| 大世界 | 37.86（265） | 52.34（192） | 289.98（35） | 86.94% |
| 剧场战斗 | 30.94（324） | 46.76（214） | 220.43（46） | 85.96% |

两场均超过 35% 目标。三张对比截图位于 `tools/test/gfx_low.png`、`gfx_mid.png`、`gfx_high.png`，未纳入版本控制。相同房间和五发来弹，敌人站位有差异，低档能看清敌人、弹丸及地形边界。软件渲染下高档 1920×1080 的整屏合成成本很高，绝对帧耗不代表手机或硬件加速环境。

### 未做项

B8 气泡留给 M4。尚未在实体手机上复核手感和性能，未做全部结局及新旧档完整回归。未发布，未推送。

## A6

本项由 Claude 代做（GPT 额度暂停）。基线 `6378542`，分支 `ai-codex-2.4`。下列行号对应本次提交的 `index.html`。第 1066 行的 `F24.a6` 置 0 即回退 A6-1、A6-3、A6-4 的行为改动（A6-2 只删不可达代码，不需要回退）。新逻辑都用 `a6on()`（`F24.a6 && G.world===1 && G.ow`）守卫，第二世界及以后不受影响。

### A6-1 强音槽

- `a6on / accGain24 / accTick24 / accTeach24 / mortAcc24 / comboPct24`（3086–3094），`skHit(fin)`（3084）。槽存 `G.acc24`（开局在 `startRun` 清零，不进存档）。
- 命中 +1：沿用 `skHit` 的 0.06 s 节流，同一瞬间打中多个敌人只算一次。终结击 +2：`hurtEnemy` 把 `o.fin` 传给 `skHit`，这一下记 2 格（不是 1+2）。擦弹 +2：`graze24`（3456），与 B7 同一判定。受伤 −2：`hurtPlayer`（3631）里 `skHurt()` 之后，闪避、替身、忘却、幻影等免伤分支已先返回，不扣。流失：`updRhythm`（3011）调 `accTick24`，最后一次命中 3 秒后每满 1 秒扣 1 格。满 8 格 `accent()`、清零、播 `S.acc24`（1379，正弦 + 三角两声「叮」）。
- `comboUp`（2952）里 `G.rc%8===0` 只在 `!a6on()` 时触发。谱面 PERFECT 的 `accent(1)` 保留。被动数值没改。
- HUD：`#acc24`（985，CSS 367）放在乐章条下方，8 个菱形，满格时 0.45 s 金光；`updHud`（4055）只在格数或闪光变化时写 DOM。第一世界开局即显示，不受图形档位影响；第二世界保持 `hidden`。
- 说明：`selAbil`（4081）在被动一行下加灰字「强音：攻击、终结击与擦弹积满 8 格时触发」（仅 `WORLD===1`）。首次触发 toast，读写 `amj_story24.flags.acc`，每次启动最多读一次存储（`ACC24` 缓存）。
- Mortis 送葬时序：`hurtEnemy`（3585）在 `skHit` 之后检查本次命中是否刚刚填满强音槽，是则 `mortAcc24(e)` 对这一下的目标按同样门槛（25%，Fever 中 40%，非 Boss）送葬；同一挥的后续目标走原来的 `P.mPfT` 0.35 s 窗口。

### A6-2 删除不可达代码（删前均全文 grep）

| 删除项 | 调用者 / 证据 |
| --- | --- |
| `judgeHit` | 调用者：无（全文 1 处，仅定义） |
| `dodgeJudge` | 调用者：无（全文 1 处，仅定义） |
| `drawLane` | 调用者：无（全文 1 处，仅定义） |
| `LANE` / `lanePop` / `laneMark` / `laneRR` | 调用者：无。`lanePop` 仅被 `judgeHit`、`dodgeJudge`、`perfectFx` 调用，`laneMark` 仅被前两者调用，`laneRR`、`LANE` 仅在 lane 函数与 `drawLane` 内；`perfectFx`（2994）去掉 `lanePop('P')` |
| `JUD.mul` / `JUD.fv` | 调用者：无（只在 `judgeHit` 里读）；`JUD`（2938）保留 `.t` `.c`，谱面仍在用 |
| `doMelee` / `doRanged` 的 `pf` 与弹体 `o.pf` | 调用者：无。`hitJ()` 恒返回 `k:'N'`，`pf` 恒为假；`.pf` 全文只有写入一处。`J.mul`（连击加成）保留 |
| `stillCrit` / `stillNeed` | 调用者：无效（`stillCrit` 首句 `return false`，`P.stillT` 无写入）；两处 `beat()||stillCrit()` 改为 `beat()` |
| `ghostOn` | 调用者：仅 `setTrack`，且恒为 `false&&…`；连同该分支删除 |
| `m.shDelay` | 调用者：无（只写不读）。删 `bday` 里的写入、已从 `UPS` 剔除的「呼吸」卡、剔除名单里的 `'shDelay'` 与 `G.mods` 默认值；图标表 `EMBUP` 等的 `shDelay` 键未动 |
| `perfPassive` 的 `l5` | 调用者：无。`G.bsL` 只由 `bsApply()` 写成 0 |
| `feverAdd` 的 `G.bsL>=4` / `fvBoostT` / `potB.pFever` | 调用者：无。`bsL` 恒 0；`fvBoostT`、`pFever` 只由已关闭的道具（`NOITEMS=1`）写入 |
| `G.perk===` 各分支（萨姬、Doloris、Amoris、Mortis、睦） | 调用者：无。`memPerkApply` 首句 `G.perk=null;return;`，现改为空函数 `function memPerkApply(){G.perk=null}`（7525）以兼容存档 |
| `P.teaT` / `chocoT` / `macT` 的读数 | 调用者：无。只由道具写入；删 `jWin`、`hurtEnemy` 里的三处读数，道具表与计时递减保留 |

与「假面之下」共用、门槛不可达的 N1–N9 与 `AFX` 门词缀分支：**未动**，只记录。另见但不在清单内、未删：`hurtEnemy` 里 Mortis 送葬线与 Amoris 暴击回血的 `G.bsL>=5`（恒假）；`jConvert` 仍被谱面 `chJudge` 使用，保留。

### A6-3 文字与提示

- 结算 `summaryHtml0`（4027）：`PERFECT 闪避 N` → `全 PERFECT 谱面 N`（第一世界）。
- `drawBeatRing`（2993）在 `a6on()` 时不再切 `body.onbeat`（攻击键金光），并清掉残留的类；`drawReticle`（2064）准星固定半径、不随拍变色。
- `upCard`（3891）流派标签 `beat` 显示为「强音」（第一世界）。`presto` `kiss` `tremolo` `storm` 的卡面已用「强音」一词，未再改。
- `bday`（1828）卡面原本已无「护盾延迟」字样，本次删掉其不存在的 `shDelay` 效果代码。
- `bigshot`（1838）源码名 `n:'强音'` → `'宏亮的音色'`（与 `UPREV` 显示一致）。
- 「静默」场地文案：**未改**（只被第二世界以后使用）。

### A6-4 连击

`updHud`：第一世界连击计数在 `fightRoom()` 或 `inCombat()` 时都显示（大世界、剧场），数字右侧附 `comboPct24()` 的当前伤害加成（连击 10/30/50/100 档 × `comboX`，有 `comboDmg` 时一并计入），0% 时不显示。

### A6-5 README

顶部玩法说明改写为现状：去掉判拍攻击、节拍轨道、PERFECT 闪避、判定充 Fever、N1–N9、71 首旋律、回忆能力；写入强音槽规则、连击加成、技能谱面、难度默认 / 困难、无道具。未写 2.4 版本条目（发布时由主线写）。

### 验证

- 两段内联脚本分别 `node --check` 通过；新增全局名 `a6on ACC24 accGain24 accTick24 accTeach24 mortAcc24 comboPct24` 各只在第一段声明一次，第二段无同名。`git diff --check` 通过。
- `python -I ave_mujica_roguelike/tools/test/smoke24.py ave_mujica_roguelike/index.html 15`：`state=play, hp=100, world=1, ow=True, errors 0`。
- `node ave_mujica_roguelike/tools/test/acc24.cjs`（借 smoke24 开局后在页面同步执行）全部断言通过、页面报错 0：7 次命中 7 格不触发、第 8 次触发 1 次并清零；0.06 s 内第二次命中不计；4 次终结击触发 1 次；擦弹 +2；受伤 5→3；3 秒内不流失、第 4 秒 4 格、第 6 秒 2 格；`F24.a6=0` 时 8 次命中按旧规则触发 1 次、16 次触发 2 次。5 名本体在强音时：Doloris 回血（50→52.2）、Timoris 护盾 +3、Amoris 两次强音射出 10 颗爱心、Oblivionis 抹去近身敌弹、Mortis 填满强音槽的那一下把 30%→约 25% 以下的目标送葬（旧规则同场景不送葬）。
- 60 秒持续战斗（第一世界开局处，自动攻击，身边保持 5 只人偶 / 面具怪，玩家生命每帧回满）。单次实测，波动较大：

| 场景 | 新规则强音 | 旧规则强音 | 计数命中（新 / 旧） |
| --- | ---: | ---: | ---: |
| 站在怪堆里挨打（受击帧约 50） | 5 | 3 | 56 / 167 |
| 无敌、纯输出 | 23 | 23 | 171 / 185 |

  纯输出时约每 2.6 秒一次，在规格的 2–4 秒内，与旧规则相当。频繁挨打时新规则每次 −2 格，旧规则每次受伤清零连击，两者都偏少；新规则不比旧规则少。早先两次运行（脚本还在调整时）分别为挨打 12 / 0，以及挨打 7 / 2、无敌 7 / 2，同样新 ≥ 旧。
- **第二世界**：新增 `tools/test/w2cmp24.py`。修改前页面取 `git show HEAD:…/index.html` 放在同目录，640×360 无头 Chrome、SwiftShader、高档；固定 `Math.random` 与 `performance.now`，停掉 RAF，并停掉配乐渲染（`renderTrack / pumpRender / renderNow` 会在异步计时器里取随机数，使房间布局每次不同），每次 `enterRoom` 重设种子。`WORLD=2` 以 Oblivionis 开局，跳过过场与章节卡，第一战斗房间先走 90 帧等第一波，再按住 D 走 100 帧（1/60 s），手动 `render()`，等房间横幅的 CSS 动画结束后截图。基线对基线差异 0（先验证方法可重复）；基线对新版两次都是 230400 像素中差异 **0**，两边 4 名敌人、角色坐标相同，无页面错误。结论限于该开局画面。

### 已知问题与未做

- 60 秒对比是单次模拟，命中数波动大；未在实体手机上试手感。
- 强音槽 HUD 为空心菱形，较细，手机上的可读性未实测；造型如需调整等 C 线。
- 未推送、未发布。

## X-002 喵梦的线 · 2.5D 越肩试玩关

本项由 Claude 做。详见 `docs/tasks/X-002-nyamu-proto.result.md`。

- 新代码集中在第一段脚本末尾的 `W5_ON` 块（`G.world=5`）；外部只改了 `frame()`、`showPause()`、`w3Branch()` 和 `#game.w5` 的 CSS，都有守卫。
- `W5_ON=0` 时分岔页 HTML 与修改前一致；第二世界逐像素对比差异 0；第一、三、四世界开局 0 报错。
- 新测试：`python -I ave_mujica_roguelike/tools/test/w5proto.py [index.html] [截图目录] [--no-time]`。
- 人物贴图接口：`W5SPR` / `w5dir()` / `w5sheet()`，按镜头夹角分五个方向，侧向镜像；目前全部退回侧面帧，等 X-005。
