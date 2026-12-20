# P-002 手札插画交付记录

已完成八个题材，待主人审图。未改游戏代码，未操作 Git。

## 交付文件

- [对照图](../2.6/art/P-002_sheet.png) 为 2720×1096。先按原尺寸排成四列两行，左上放 Uika（108×72）和引座影（40×64）的第 0 格，再用最近邻放大两倍。
- `assets/ow26/` 下每个文件名各有一份 RGB PNG 和一份质量 80 的 WebP。

| 题材 | 文件名（不含扩展名） |
| --- | --- |
| 空白节目单 | note_program |
| 褪色海报 | note_poster |
| 石圈证词 | note_testimony |
| 裂面人偶 | note_doll |
| 四封退信 | note_letters |
| 落地停钟 | note_clock |
| 终幕空椅 | note_chair |
| 营地重亮的灯笼 | note_lantern |

## 制作与检查

内置 image_gen 生成一张 1182×1330 原画，保存在本地 `tools/ow26/src/P-002.png`。在游戏目录运行 `python -I tools/ow26/src/build_notes.py` 可用 Pillow 裁切、最近邻缩放、量化为 128 色后转回 RGB 并生成对照图。默认字体为微软雅黑粗体，可用 NOTE_FONT 指定中文字体路径。

运行 `python -I tools/ow26/check_notes.py`，16/16 PASS。全部为 320×180、单帧、可解码、无透明像素，总计 884331 / 1200000 字节。静态满幅插画无脚底基线。目检对照图未见白边或可读文字，四封退信均有独立封蜡。

## 已知问题与待办

原画的钟顶装饰跨入上方人偶格，裁切时已将两格分开，落地钟最上方的部分装饰在画外。手札 ID 待 G-014 交付后匹配。暂未接入游戏，待主人确认后由主线整合。

## 生图提示词原文

```text
Create ONE original pixel art atlas, portrait aspect 8:9, exactly TWO columns and FOUR rows of equal landscape 16:9 illustrations, touching edge-to-edge. Cut lines at exact 50% width and 25%, 50%, 75% height. ZERO gutters, margins, frames, panel outlines, labels or typography. Each tile is a separate full bleed cinematic game journal still. Keep subjects inside central 80% of each tile. 
Art direction: haunted gothic theater after midnight. Hand-placed chunky 16-bit pixel art, deliberate stepped contours, flat clustered pixels and sparse ordered dithering, extremely legible graphic silhouettes, layered parallax depth, dramatic pools of light. Consistent near-black aubergine shadows, muted purple, lilac moonlight, pale ivory highlights, tiny wine-red petals. No blur or painterly gradients, no photorealism. No people, no readable letters, words, numerals, symbols of language, logos or watermarks. 
Row 1 left: close overhead diagonal view, a single BLANK open ivory theatre programme booklet with completely empty pages, fine decorative corner flourishes and a burgundy tassel on plum velvet, one dark rose beside it.
Row 1 right: weathered faded torn paper poster pasted on damp violet brick wall, graphic faded print of two theater masks under a striped canopy and only broken ink smudges below, curled paper corner, creeping ivy.
Row 2 left: wide high-angle moonlit clearing in black cypress forest, a conspicuous CIRCLE of upright ancient rough stone monoliths surrounding one small pale witness parchment laid on a low flat central stone, low lavender mist.
Row 2 right: intimate closeup of a broken porcelain marionette lying sideways on a wooden floor, ivory ceramic doll head with closed painted eyes turned in profile and a dramatic branching dark crack across its cheek, black ringlets, ruffled collar, loose puppet strings.
Row 3 left: overhead still life of EXACTLY FOUR distinct sealed envelopes laid flat in two rows of two, each a separate cream paper envelope with triangular flap, red wax seal and a faded crossed-out postal mark, dark walnut desk, no other papers. All four seals visible.
Row 3 right: full tall wooden grandfather clock standing on floor in abandoned mansion hallway, prominent luminous circular clock face with plain tick marks and stopped hands, brass pendulum behind cracked glass, shaft of moonlight through a pointed window.
Row 4 left: a single EMPTY ornate burgundy upholstered chair alone in a cone of pale theatrical spotlight on a wide wooden stage, framed by parted dark purple velvet curtains, scattered red petals, seen from audience.
Row 4 right: a newly relit antique black metal camping lantern large in foreground on tree stump, intense golden flame and amber light catching floating sparks and grass, dark triangular canvas tents and violet pine forest behind at night.
```

## P 线收尾（转派会话补记）
- 独立格式复核：16 个文件尺寸 320×180、PNG 无透明、总体积 884 KB（≤1.2 MB）：PASS。
- 生图原图只留本机；对照图 `docs/2.6/art/P-002_sheet.png` 待主人过目，未合并。
