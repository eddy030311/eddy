# G-001 像素小人重做：结果

状态：**部分完成**（Gemini 生图配额用尽，主人决定先收尾，其余以后再派）。

| 角色 | 状态 | 重生次数 | 剩余偏差 |
|---|---|---|---|
| doloris | **已换**（`assets/doloris.png`） | A 张 Gemini 自检上报 0 次；B 张自检后重生 1 次（日志里写的是进行中，终稿以 `sprites_src/doloris_B.png` 为准） | 白金发、不对称蕾丝面具、黑色 7 弦吉他已对。Gemini 自报：A 张受击两帧没画吉他；侧身行面具简化为遮靠近镜头一侧；A 张 DASH 第 1 帧瞳色略偏蓝紫。我只看了缩小的切图预览，没逐帧对官方立绘 |
| mortis | **已换**（`assets/mortis.png`） | 未逐次统计 | 灰绿发、贝雷帽、粉闪吉他已对。面具是否做到「仅露左眼」只在缩小预览里看过，未逐帧核对，建议主线抽看 |
| timoris | 未换 | — | 只有 `timoris_A.png`（试作，合格）；B 张因配额用尽没生成，`assets/` 保留旧图 |
| amoris | 未换 | — | A、B 均因配额用尽没生成 |
| oblivionis | 未换 | — | 未生成（浅天蓝发色仍是旧图的偏差） |
| uika | 未换 | — | 未生成 |
| mutsumi | 未换 | — | 未生成 |
| sakiko | 未换 | — | 未生成（浅天蓝发色仍是旧图的偏差） |

## 检查
- `slice_sprite.py doloris|mortis --preview`：missing 0；缩小预览里没有缺帧、没有洋红残边。
- `python -I tools/test/smoke24.py index.html 15`：errors 0。

## 说明
- 只有 A、B 两张都齐的角色才套用；其余 `assets/<id>.png` 未动。
- 官方立绘与 `sprites_src/` 里的原图都在 .gitignore 内，没有提交。
- 提示词生成脚本、日志在会话临时目录，没进仓库。以后续做时用 `sprite24.py show <id> <A|B>` 的提示词即可。
- `*_icons.png`、`ride_*.png`、`portraits.png` 本任务未改；旧图与官方的明显不符见 `docs/2.4/char_design_ref.md`。
- 续做顺序建议：timoris B → oblivionis → sakiko → amoris → uika → mutsumi（已知偏差最大的优先）。
