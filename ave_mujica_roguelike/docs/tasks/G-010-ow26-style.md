# G-010 文风规范与 events.json 校订

线：G 线。属于 2.6「深夜回廊」（`docs/2.6/PLAN_2.6.md`）。

## 要做的

1. 写 `docs/2.6/text/STYLE.md`：大世界文字的语气（冷、短、留白、哥特剧场比喻）、五位舞台代号各自说话的口吻（参考 `docs/2.4/gemini_characters.md`、`docs/2.4/companion/` 与 G-007 的 temperament）、禁用词与句式、字数上限、标点规则。
2. 定 `docs/2.6/text/` 的 JSON 格式（沿用 `events.json` 字段：id、region、type、text、requires、next、gives，加 `phase`（dusk/night/deep/dawn，可多选）与 `who`）。写进 STYLE.md。
3. 按新规范把 `docs/2.4/overworld/events.json` 全部 114 个事件校订一遍，存为 `docs/2.6/text/events.json`（同一格式，之后各任务往里加）。

## 规矩
- 先读 `docs/2.6/PLAN_2.6.md` 和 `docs/2.4/overworld/story.md`。G 线固定顺序：先找资料 → 查证是否合我们的方向 → 再写。
- 只写文字数据：`docs/2.6/text/` 下的 JSON（格式见 G-010 定的规范），不改 `index.html`。
- 句子短：单句 ≤ 24 字，每页 ≤ 3 句；不用括号；不写冗言赘字；不照搬《夜回》《深夜回》任何文字或设定。
- 角色名在大世界一律用舞台代号；不写本名。
- 自查：脚本检查 JSON 能解析、字数上限、id 不重复、`requires/next/gives` 引用都存在。
- 额度用完：在 result 记下做到哪，提交，后台每 30 分钟试一次，恢复后接着做。

## 完成后
写 `G-010-ow26-style.result.md`，提交到自己分支，不推送，回报一两句话。
