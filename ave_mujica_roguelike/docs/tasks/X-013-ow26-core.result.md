# X-013 框架（开关、数据、存档）· 结果

线：X 线（`ai-claude-2.6-x`）。

## 交付

- `index.html` 新区块 `/* ==== 2.6 OWEX26 logic ==== */`（在 `owExplorePct` 之后、`per-frame` 之前；区块末尾有 `/*<OW26-END>*/` 标记，后续 X 任务的代码都插在它前面）。
  - `OWEX26={on:0,noAtk,noMon,ev,chop,hide,shades,light,safe,night,comp,notes,houses,bikeNoise}`：总开关默认 0，各子开关默认 1。开发期打开：网址加 `?owex26=1`，或 `localStorage.amj_owex26='1'`。
  - `owex26()`：第一世界大世界室外或其房屋内（不含剧场、守护者场地、其它世界）才为真；`ow26Out()` 只算室外。
  - `ow26F(name)`：取 C 线的 `ow26*` 函数，没有就返回 null（各处用占位画法）。
  - `OW26TXT`：内嵌文字数据（见下）。读取用 `ow26Data()` / `ow26Ev(id)` / `ow26M('a.b.c', 缺省)`（读 misc.json）。
  - 本局存档 `o.ex`：`{v,done,keys,safe,ph,ev,chop,cnt,comp,q,notes,stat}`，`owSnap` 多存一个 `ex` 字段（开关关时 `o.ex` 不存在，存档内容与原来完全一样）；`owRestore` 读到就还原，旧存档没有时 `ow26Ex()` 自动补默认值。开关关掉后再读档，`ex` 原样透传不丢。
  - 永久手札 `localStorage.amj_notes = {v,got:{id:时间},sets:{组:时间},seen:{id:1}}`；给 C 线图鉴读的 `OW26NOTES`：`list()`（每篇带 got/seen）、`sets()`（每组 n/got/done/幕后 title/body）、`count()`、`got(id)`、`seen(id)`。
  - `OWEX26DBG()`：开关状态、数据来源、当前时段、事件总数/已落位/已触发、各区覆盖表、文字占比（读对话框时间 + 低语时间 ÷ 室外时间）、手札收录、花瓣来源。
  - 钩子：`owBegin` 建好世界后 `ow26Begin(resumed)`；`owUpdate0` 每帧尾 `ow26Tick(dt)`（都先判断 `OWEX26.on`）。
- `tools/ow26/embed.py`：读 `docs/2.6/text/{events,notes,companions,misc}.json`，校验后整段写进 `/*<OW26TXT>*/…/*</OW26TXT>*/`。
  - events 接受三种外形（平铺数组 / `{events:[]}` / 2.4 的 `{regions:[{id,events}]}`），文字字段 `text`（字符串或数组）或 `lines`；字段压成 `id r t l req nx gv ph who w`。
  - 校验：id 重复 → 报错退出；未知区域/时段、空文字、悬空 `requires/next` → 警告（悬空引用会被去掉）。`--check` 只检查不写。
  - G 线还没交：events 退回 `docs/2.4/overworld/events.json`（114 个）；notes 暂用其中 20 个 `document` 事件当占位手札（标 `ph:1`）。G 线交货后重跑一次脚本即可。
- `tools/ow26/t26.py`：本线的轻度浏览器测试（守全机锁、一个浏览器一个分页：先开关关跑一段，再开关开跑一段并执行检查脚本）。

## 检查

- 两段 `node --check`：通过。
- t26（见下）。

## 已知 / 没做

- 文字占比的计时点（对话框、低语）在 X-015 接上；本件只建计数器。
- 时段判定 `ow26PhaseNow()` 已写（0 座黄昏、1–2 入夜、3–4 深夜、四座外围已落幕且终幕剧场已标出 → 黎明前），切换效果在 X-017。
