# P-001 徘徊影精灵 · 待美术确认

[打开 3 倍对照图](../2.6/art/P-001_sheet.png)。左侧为初华第 0 格，右侧依次为引座影、蜡影、盲影、潮音影和瓷人偶。所有格子按原始像素比例并排，使用最近邻放大。

## 交接

- 五张 RGBA 图集和 shade_frames.json 在 assets/ow26/。行列从 0 起算，列范围包含两端。
- 四套徘徊影每格 40×64，脚底 y=62。行依次朝下、朝右、朝上，朝左水平翻转第 1 行。待机 0–1，巡逻 2–5，警戒转身 6–7，逼近 8–11。
- 瓷人偶每格 32×48，脚底 y=46，按背对、侧脸、正视裂面排列。
- 内置 imagegen 生成五组三视图母版 tools/ow26/src/P-001.png。由同目录 build.py 用 Pillow 最近邻采样，分层处理步态、提灯、烛火、翅膀和潮带，再限制色板并对齐脚底。原图和构建脚本留在本地。
- 在游戏目录运行 python -I tools/ow26/check_shades.py，五张全部 PASS，共 147 格。检查包含帧表、格数、边界、透明度、可见差异、居中、基线、色键残留和色板。造型和动作可读性由对照图复核。
- 未接入游戏，未操作 Git。等待主人确认后再由主线整合。

## 母版生成提示词

```text
Design ONE unified transparent pixel-art production sprite atlas, vertical 2:3 portrait. EXACTLY FIVE horizontal rows of THREE sprites each, 15 distinct full-body figures in total. All 5 rows equal height. Three equally spaced columns centered at 1/6, 1/2, 5/6 width. Broad transparent gutters, no overlap. Each row is ONE original gothic Japanese midnight theatre RPG character in three orthographic views, same design and scale across that row. Columns LEFT front facing camera, MIDDLE strict side profile facing RIGHT stepping forward, RIGHT back facing away. Feet level, clearly separated dark boots beneath split coattails. No ground shadows, scenery, text, grid lines or particles. Crisp chunky low resolution pixel art, dark ink outlines, flat clustered highlights, limited colors, as if each figure 36x60 pixels enlarged with nearest neighbor. Strong readable lavender edges on near black plum, simple shapes, theatrical eerie silhouettes.
ROW 1: tall impossibly thin faceless black shadow theatre usher, tiny lilac eyes, peaked bellhop cap, violet epaulettes and long split tailcoat, one outstretched hand holding a clearly visible EMPTY unlit antique cage lantern with pale brass frame and hollow panes at hip height, to viewer RIGHT in front view and LEFT in rear view. 
ROW 2: wax sentry, slender black violet shade in long coat with dripping ivory melted candle wax mantle and a thick candle as head with small amber flame on top.
ROW 3: blind raven shade, pale silk blindfold tied over eyes, black purple high collar, large raised folded feathered raven wings on both shoulders, dark magenta feather tips, slim legs.
ROW 4: tidal shade, elongated cloaked sea spirit with a swept curling wave crest for hair, dark purple robes trimmed with luminous muted turquoise foam and flowing seaweed ribbons, visible boots.
ROW 5: small antique porcelain doll, oversized head, ivory bob hair, burgundy bow, black plum frilly bell dress, white stockings and mary janes. This last row ONLY reverse the order: LEFT back of doll, MIDDLE right profile, RIGHT facing camera porcelain white face with dark jagged crack through one black eye. All fully visible. Transparent background.
```

## P 线收尾（转派会话补记）
- 调用方式：`codex exec -s workspace-write -c 'windows.sandbox="unelevated"' -c approval_policy=never`（默认设置下 Windows 沙箱每条命令都要审批，exec 模式无法审批会全部被拒）。
- 独立格式复核（尺寸、透明、杂点、出格、基线一致、水平居中、相邻帧不重复、帧表 JSON）：5/5 PASS。
- `tools/ow26/src/` 的生图原图（约 2 MB）只留本机不提交；`build.py` 切图脚本一并提交以便重做。
- 内容是否合格由主人看 `docs/2.6/art/P-001_sheet.png` 决定，未合并。
