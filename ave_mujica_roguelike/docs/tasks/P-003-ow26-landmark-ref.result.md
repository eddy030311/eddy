# P-003 前庭地标与宅邸参考图

供 C-008 缩绘，待主人看过对照图后再决定是否合并。未操作 Git，未接入游戏。

## 交付与缩绘建议

每个文件名对应本机 `tools/ow26/src/ref/<名>.png` 和文档 `docs/2.6/art/ref/<名>.webp`，均为 512×512。PNG 只在本机保留，WebP 使用 Pillow quality=75、method=6。

| 文件名 | 题材 | 32–64 px 优先保留 |
| --- | --- | --- |
| landmark_candles | 融化烛阵 | 五点火光围成椭圆，前缘留出垂蜡 |
| landmark_birdcage | 破损鸟笼 | 顶环、断栏和右侧敞开的门，笼内留黑 |
| landmark_buoys | 红白浮标 | 中高侧低的三角构图、白腰带与两弧系绳 |
| landmark_thorns | 带刺花环与玻璃温室 | 浅紫玻璃穹顶前压一圈深色荆棘，红花分组 |
| landmark_mask | 裂纹巨型瓷面具 | 空眼、额心菱形、穿过画面右侧眼孔的主裂纹 |
| house_a | 剧团旧宅 | 双塔和酒红舞台帷幕 |
| house_b | 钟表匠之家 | 偏置钟塔和圆表盘 |
| house_c | 废弃花店 | 低宽屋顶、褪色雨棚与枯花盆 |

三宅门口均保留暖灯，提示可进入。地标温室不设门灯。

[查看对照图](../2.6/art/P-003_sheet.png)（`docs/2.6/art/P-003_sheet.png`）。按表格顺序横排四列两行，每张 256×256。右侧取 `assets/uika.png` 左上 108×72 第 0 格，最近邻放大两倍，另附 48 px 缩略图。

## 生图提示词

使用内置 image_generation 逐张生成。每次将以下公共段与对应主题直接拼接。

> Square 1:1 original gothic pixel art overworld prop reference, single isolated sprite centered on plain uniform near-black plum #140e1c background, small contact shadow only. Elevated 3/4 top-down RPG map view looking down 35 degrees, front facing south towards viewer, clearly visible top planes. Entire object fits within central 80%, no cropping. Hand placed chunky crisp square pixels as if 96x96 enlarged nearest neighbor, bold silhouette readable at 48 px, black outlines, restrained clustered shading, deep aubergine and dusty lavender moonlight, wine red, aged rose gold, pale pink ivory, tiny warm apricot highlights. No scenery, horizon, frame, UI, letters, numbers, words, watermark, people or smooth rendering. Subject:

- `landmark_candles` — Melting candle circle. Five uneven ivory pillar candles arranged in a hollow ellipse on one low dark round stone dais with a narrow antique gold rim. Tallest candle at back, stubs in front. Dramatic thick cascading wax spilling over the front step, small golden flames, a few fallen burgundy petals.
- `landmark_birdcage` — Broken empty antique birdcage. Tarnished brass moonlit lavender iron ribs, domed top with hanging ring, round wine velvet base. Huge ragged breach on front right with bent bars curling outwards, small hinged door hanging open. A single pale feather on ground by opening. No bird.
- `landmark_buoys` — Three weathered maritime red and ivory striped navigation spar buoys bobbing together in a tiny oval patch of deep purple rippling water. One tall upright, two shorter tilting apart. Distinct round metal loops on top, broad bulbous floats with wide alternating red and white bands. A slack dark mooring rope links them. Few silver ripple pixels.
- `landmark_thorns` — A small ruined gothic glass conservatory, faceted pale violet broken panes and black iron pointed roof, wrapped in a huge upright circular wreath of jagged thorn vines around the front arch. Several dark red roses on thorns. Wreath is bold foreground silhouette, greenhouse visible through center.
- `landmark_mask` — A monumental cracked ivory porcelain theatrical full-face mask lying tilted face up on a few dark broken slate stones. Hollow black almond eye holes, tiny wine lips, thin antique gold forehead diamond ornament. One bold branching black fracture from forehead across one eye through chipped cheek, two loose porcelain shards. No head or hair.
- `house_a` — Old theatre troupe mansion facade, compact symmetrical two storey gothic manor, twin pointed purple slate turrets, burgundy velvet stage curtains swept apart around central arched double door, gold diamond crest, one glowing amber entrance lantern next to door, short front steps. Dark windows. Whole building.
- `house_b` — Clockmaker home facade. Narrow asymmetrical gothic townhouse with a tall offset steep gabled tower containing a huge round cream clock face with two hands and plain ticks only, exposed brass pendulum below, low side wing, one glowing amber lantern beside arched door. Purple slate roofs, dark windows. Whole building.
- `house_c` — Abandoned florist home facade. Wide low gothic cottage with sagging violet mansard roof, shuttered bay window, faded burgundy scalloped fabric awning, dead cascading vines and pots of withered pink roses outside. One still lit amber lantern beside recessed arched entrance. Dark windows. Whole building.

## 处理和检查

在游戏目录执行 `python -I tools/ow26/src/build_refs.py` 可从八张本机 PNG 重建 WebP 和对照图。首次处理时按上表顺序追加八个生图原稿路径。中文字体默认使用微软雅黑粗体，可通过环境变量 `REF_FONT` 指定字体文件。

`python -I tools/ow26/check_refs.py` 实测输出

```text
PNG 8/8 (512x512, single frame, opaque)
WEBP 8/8 (512x512, single frame, opaque)
WebP 205878 / 1000000 bytes
PASS
```

## 已知问题与适用范围

已目检对照图，八张画内无可读文字。宅邸和瓷面具偏正面，俯角比烛阵浅。48 px 下温室窗格、笼上雕花和花店枯藤容易混在一起，建议 C 线合并暗部、突出花环与断口，并给门灯留出亮像素。缩略图仅用于判断轮廓，未在游戏内测试。单张暗底概念图无动作格或角色脚底基线。检查需要本机 PNG，仅有文档压缩图时会报缺文件。

## P 线收尾（转派会话补记）
- 独立格式复核：8 张 webp 512×512，合计约 206 KB（≤1 MB）：PASS。
- 512 PNG 原图只留本机 `tools/ow26/src/ref/`；对照图 `docs/2.6/art/P-003_sheet.png` 待主人过目。
