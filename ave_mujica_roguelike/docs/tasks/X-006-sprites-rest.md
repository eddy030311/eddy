# X-006 其余 6 个角色的像素小人（GPT 生图，接续 G-001）

线：X（GPT 执行）。来源：主人「一起交给 GPT」。G-001 因 Gemini 生图额度用完只换了 Doloris、Mortis，其余改由 GPT 画。

## 要做
按 `G-001-sprites.md` 同样的要求，重做：**timoris（只缺 B）、oblivionis、sakiko、amoris、uika、mutsumi**（按此顺序）。
- 提示词：`python -I tools/art24/sprite24.py show <id> <A|B>`（A = 待机 / 跑 / 闪避 / 受击，B = 近战 / 远程 / 技能 / 倒下）。
- 官方立绘已复制到本工作树 `tools/anim24/ref/`（`_2` 舞台装给 timoris、oblivionis、amoris；`_1` 便服给 uika、mutsumi、sakiko），不提交。
- 已有原图在 `tools/art24/sprites_src/`（doloris A/B、mortis A/B、timoris A，供画风对齐），不提交。新图也放这里，命名 `<id>_A.png` / `<id>_B.png`，洋红底 6×4 网格。
- 每张生成后由 GPT 对照官方立绘自检发色、面具、服装、乐器，不合格重生；画风、比例与已换好的 doloris / mortis 一致。
- 切图：`python -I tools/art24/slice_sprite.py <id> --preview`，写 `assets/<id>.png`（尺寸与格子不变，代码不用改）。
- 只碰 `tools/art24/sprites_src/` 与 `assets/<id>.png`，**不碰 index.html**。

## 完成后
smoke24 0 报错；写 `X-006-sprites-rest.result.md`（每个角色：是否完成、重生次数、剩余偏差）；提交，不推送，回报一两句话。
