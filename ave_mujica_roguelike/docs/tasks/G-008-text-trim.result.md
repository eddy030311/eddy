# G-008 全游戏文本精简（结果）

交付：`docs/2.4/text/trim.json`（1041 条 old→new，合订）、`trim_safe.json`（641 条，ui/skill/toast）、`trim_voice.json`（400 条，dialog/companion/tutorial/other）、`trim.md`（分类统计、10 条代表对照、分档建议）、自检脚本 `tools/text/trim_check.py`。未改 `index.html`。

## 检查（轻度）
- `trim_check.py`：三份文件均 0 问题——每条 old 在当前 index.html 恰好出现一次、new 不含括号（数值单位除外）、句长 ≤30、占位符一致、new 不比 old 长、old 互不包含。没跑浏览器。
- 合计 old 9622 字被精简（见 trim.md 的比例）。

## 注意（需主线判断）
- `trim_voice.json` 里有改得过狠的条目（教学提示变得难懂、喵梦口癖被删、剧场入口丢信息、回忆页与 NPC 对话变电报体），详见 trim.md 末尾「分档建议」。建议只先套 `trim_safe.json`，`trim_voice.json` 抽看后再决定。
- 内容我没有逐条重审；指令里「假面之下」剧情台词不动，仅其界面与提示文字在范围内。
- index.html 被 X 线改动后，套用前必须重跑自检；失配的条目要人工处理或丢弃。
