# G-009 由 Gemini 重画 Doloris、Mortis、Oblivionis（取代 X-011）

线：G（Gemini 出图）。GPT 撞额度，主人指定改由 Gemini 画。GPT 版（X-011）主人不满意：气质 OOC，Mortis 面具整个错，Oblivionis 也有问题；主线已把游戏里的图换回旧版。

## 依据（G-007 成果）
- 参考图：`tools/art24/sprites_src/masks/`（9 张官方图，gitignored）与 `docs/2.4/masks/refs.md`。
- 气质与画法：`docs/2.4/masks/temperament.md`（每个动作行怎么演、OOC 禁止清单、提示词短句）。
- 面具以 G-007 更正为准（例：Mortis 是下半脸遮盖 + 画面一侧外翘蕾丝环翼、双眼露出、菊花纹样），不再沿用 G-005 / mask_ref.md 的旧描述。
- 画风标准：主人喜欢的 `assets/amoris.png`（喵梦）那种把气质画出来的效果；尺寸与格式照现有图。

## 交付
- `assets/doloris.png`、`mortis.png`、`oblivionis.png`（648×576，8 行动作 idle/run/dash/hurt/melee/ranged/skill/death，108×72 格，透明背景，脚底基线与现有一致），`mortis_icons.png` 第四格，`ride_doloris.png` / `ride_mortis.png` / `ride_oblivionis.png`（1664×150，8 格 208×150）。
- 前后对照 `docs/2.4/masks/compare_g_*.png`（旧图 / 新图 / 参考图并排）。
- 选角页与战斗中各截一张（浏览器测试守全机排队锁）。

## 自查（交付前跑完）
尺寸、格数、透明、基线逐张程序检查；每人新图与参考图并排自评面具是否一致、气质是否符合 temperament.md 的禁止清单；smoke24 0 报错。

## 完成后
写 `G-009-masks-redraw-gemini.result.md`，提交（Gemini 署名），不推送，回报一两句话。
