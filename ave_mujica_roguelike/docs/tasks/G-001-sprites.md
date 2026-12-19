# G-001 像素小人按官方设定重做（2.4 必做）

线：G（Gemini 执行）。来源：主人「先重点把小人的那些东西补好，并且发布 2.4」。

## 要做
把 8 个可玩角色的动作图集 `assets/<id>.png` 重画成和官方设定一致（目标约 95% 相似）：
`doloris mortis timoris amoris oblivionis uika mutsumi sakiko`。

## 材料
- 官方设定（已查证）：`docs/2.4/char_design_ref.md`。
- 官方立绘（本机，不提交）：`C:/Users/yu696/OneDrive/Desktop/AveMujica/eddy/ave_mujica_roguelike/tools/anim24/ref/img_<uika|mutsumi|umiri|nyamu|sakiko>_<1|2>.png`；`_1` = 便服、`_2` = 舞台装。工作树里没有这些文件，先复制到自己工作树的同一路径。
- 提示词：`python -I tools/art24/sprite24.py show <id> <A|B>`（A = 待机/跑/闪避/受击，B = 近战/远程/技能/倒下；帧数已和 `ART.meta` 对齐）。
- 切图：`python -I tools/art24/slice_sprite.py <id> --preview`，读 `tools/art24/sprites_src/<id>_A.png` 和 `_B.png`，写 `assets/<id>.png`（648×576，每格 108×72，代码不用改）。
- 已有试作：`timoris_A.png` 合格（黑色及肩直发、只遮口鼻的面具、红披肩、淡紫贝斯），在主工作树 `tools/art24/sprites_src/`，复制过来直接用。注意它跑步第 5、6 帧几乎相同，可重生或接受。

## 已知偏差（优先修）
Timoris 发型发色；Doloris 发色（浅金不带粉）；Oblivionis / 祥子发色（浅天蓝）；Mortis 面具（只露左眼）。

## 做法
1. Gemini 先对照官方立绘确认每个角色的外观描述无误（有疑问写进 result，不要编造）。
2. 生图（Gemini image-generator，洋红底 6×4 网格），每张生成后由 Gemini 自己对照官方立绘检查发色、面具、服装、乐器，不合格重生。
3. 切图，看 `tools/art24/<id>_sprite_preview.png` 确认没有缺帧、没有残留洋红边。
4. `*_icons.png`、`ride_*.png`、`portraits.png` 本任务不改，只在 result 里列出哪些明显不符，留给后续任务。

## 完成标准
- 8 个 `assets/<id>.png` 更新，尺寸与格子不变。
- 跑一次 `python -I tools/test/smoke24.py index.html 15` 无报错。
- `docs/tasks/G-001-sprites.result.md`：每个角色一行（是否完成、重生次数、剩余偏差）。
- 提交到 G 线分支，不推送。
