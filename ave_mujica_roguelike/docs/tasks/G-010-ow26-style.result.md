# G-010 文风规范与 events.json 校订（2.6）

## 交付
- `docs/2.6/text/STYLE.md`：文风规范（定位与 6 组好/坏句、五位舞台代号和三种非角色声音的口吻、四时语气、禁用词、硬性数字与标点规则、5 种 JSON 格式含 2 个完整示例、写作清单）。**其它线（X/C）以这份为依据。**
- `docs/2.6/text/events.json`：旧 114 个事件按新规范校订并转成新格式（9 区；`id/region/type/where/who/phase/text(页数组)/requires/next/gives`，choice 带 `options`）。
- `tools/text/check_ow26.py`：本线自检脚本（后续各任务都用它）。

## 校订说明
- 事件 id 与 `requires/next/gives` 与旧版逐项对照：全部一致，没增没删。类型：ambient→whisper 16 个；泪之泉、血之祭坛改成 `choice`（接受 / 离开两个选项，数值代价留给代码）。
- 旧稿里的非口语引号（告示、纸条等）已按规范改成冒号或直述。
- 事件时段：107 个四时全出现，7 个限定时段。

## 自检（`check_ow26.py`）
OK：JSON 可解析；id 不重复；region/type/phase 合法；单句 ≤24 汉字（最长 20）、每页 ≤3 句、事件 ≤6 页；低语一页一句；无括号/感叹号/英文夹杂/本名；`gives` 4–6 字；`requires/next` 无悬空。

## 没做 / 限制
- 文字内容和文风我没逐句复核（按规矩不重审），规则类的由脚本把关；「文风是否到位」请主线或主人抽查几区。
- `where` 在 `choice` 等事件里是否合适、`who` 与时段分配未经游戏内验证。
- 五个格式（mainline/notes/companions/misc）只定了格式，内容在 G-013–G-016 里写；脚本已内置对它们的检查。
