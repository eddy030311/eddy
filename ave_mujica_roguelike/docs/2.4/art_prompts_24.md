# 2.4 美术提示词（GPT 生图，直接复制）

每一段都是一条完整的提示词，整段复制贴进 GPT 即可。生成好的图请按「文件名」保存，放到 `ave_mujica_roguelike/tools/art24/src/`，之后由 Claude 用 `tools/art24/slice_grid.py` 切成游戏图集。

**统一要求**（已经写进每条提示词里）：
- 纯绿色背景 `#00FF00`，不要阴影、不要文字、不要边框。
- 图标按网格排列，每格一样大，图标居中，四周留白约一成。
- 风格：哥特剧场、白瓷与鎏金、深红点缀，正面视角，干净的深色描边；和游戏里现有的金边徽章一致。
- 这三张都是**图标，不画人物**。

> 如果某一格画坏了（例如两格粘在一起、背景不是纯绿），整张重生成即可；也可以只把那一格单独生成一张，文件名后加 `_格号`（例如 `pact24_3.png`）。

---

## 1. 契约面具图集（文件名：`pact24.png`）

8 格，4 列 × 2 行。本版用前 4 格，后 4 格预留给 2.5。

| 格 | 规则 | 画什么 |
|---|---|---|
| 1 | 异面之蚀 | 白瓷面具，右半边被黑色裂纹和紫黑色侵蚀爬满 |
| 2 | 加演失控 | 笑脸面具，嘴角裂到耳边，背后半掀的红色幕布 |
| 3 | 薄面易碎 | 极薄的白瓷面具，眼下一道红色泪痕，中间细裂 |
| 4 | 重价求谱 | 金色面具，眼孔里是两枚金币，额上压着一角乐谱 |
| 5 | 群影溢幕（预留） | 一张面具身后叠着许多重影 |
| 6 | 苛刻节拍（预留） | 面具额心嵌着一个节拍器 |
| 7 | 独幕孤行（预留） | 一张面具立在空椅上，旁边一根蜡烛 |
| 8 | 终幕返场（预留） | 碎成几块又用金线缝回去的面具 |

```
game UI icon sheet, 8 icons arranged in a strict grid of 4 columns and 2 rows, every cell exactly the same size, one icon centered in each cell with about 10% empty margin, icons never touch or overlap, plain solid pure green background (#00FF00) everywhere around the icons, no shadow, no text, no numbers, no frame, no border lines between cells. Gothic theatre style, front view, white porcelain and gilded gold with deep crimson accents, clean dark outline, soft painterly shading with crisp edges, readable at small size. Each icon is a single theatrical mask:
1) a white porcelain mask whose right half is overrun by black cracks and creeping violet-black corrosion;
2) a smiling mask whose grin is torn wide to the ears, a half-raised red velvet curtain behind it;
3) a paper-thin white porcelain mask with one red tear streak under the eye and a fine crack down the middle;
4) a gold mask with two gold coins in the eye holes and a torn corner of sheet music pressed on its forehead;
5) one mask with many faint overlapping ghost copies of itself fanning out behind it;
6) a mask with a small brass metronome set into its forehead;
7) a lone mask resting on an empty wooden chair, one lit candle beside it;
8) a mask broken into several pieces and sewn back together with gold thread.
Consistent palette and line weight across all 8 icons.
```

---

## 2. 契约印章（文件名：`seal24.png`）

2 格，2 列 × 1 行。选人页人偶卡片角上的印记。

```
game UI icon sheet, 2 icons side by side in a strict grid of 2 columns and 1 row, both cells exactly the same size, one icon centered in each cell with about 12% empty margin, plain solid pure green background (#00FF00), no shadow, no text, no numbers, no frame. Gothic theatre style, front view, clean dark outline, crisp edges, readable at small size.
1) a round wax seal in dark crimson wax, stamped with a simple theatre mask, a thin gold rim, one hairline crack running across the wax;
2) a larger ornate seal: deep crimson wax with a raised gold mask and a small five-point crown above it, gold filigree rim, two thin gold cracks glowing faintly.
Same lighting and palette for both.
```

---

## 3. 羁绊徽记（文件名：`bond24.png`）

10 格，5 列 × 2 行。每枚是两名成员的象征合在一起（不画人物）。顺序固定，切图时按这个顺序对应：

| 格 | 组合 | 两个象征 |
|---|---|---|
| 1 | 初华 × 睦 | 金色星星 + 一根提线 |
| 2 | 初华 × 海铃 | 金色星星 + 低音谱号 |
| 3 | 初华 × 若麦 | 金色星星 + 交叉的鼓槌 |
| 4 | 初华 × 祥子 | 金色星星 + 一朵玫瑰 |
| 5 | 睦 × 海铃 | 提线 + 低音谱号 |
| 6 | 睦 × 若麦 | 提线 + 交叉的鼓槌 |
| 7 | 睦 × 祥子 | 提线 + 一朵玫瑰 |
| 8 | 海铃 × 若麦 | 低音谱号 + 交叉的鼓槌 |
| 9 | 海铃 × 祥子 | 低音谱号 + 一朵玫瑰 |
| 10 | 若麦 × 祥子 | 交叉的鼓槌 + 一朵玫瑰 |

象征的颜色：星星金黄 `#e9c46a`、提线银灰带淡粉 `#cdd3c3`、低音谱号青绿 `#4ccac2`、鼓槌紫 `#c08aff`、玫瑰靛蓝紫 `#8d93dd`。

```
game UI emblem sheet, 10 round emblems arranged in a strict grid of 5 columns and 2 rows, every cell exactly the same size, one emblem centered in each cell with about 10% empty margin, emblems never touch, plain solid pure green background (#00FF00) everywhere around them, no shadow, no text, no letters, no numbers, no border lines between cells. Each emblem is a small round gilded medallion with a thin gold rim and a dark velvet center, gothic theatre style, front view, clean dark outline, crisp edges, readable at small size. Inside each medallion two symbols are intertwined:
1) a golden yellow star (#e9c46a) and a single silver puppet string (#cdd3c3);
2) a golden yellow star and a teal bass clef (#4ccac2);
3) a golden yellow star and two crossed violet drumsticks (#c08aff);
4) a golden yellow star and an indigo-violet rose (#8d93dd);
5) a silver puppet string and a teal bass clef;
6) a silver puppet string and two crossed violet drumsticks;
7) a silver puppet string and an indigo-violet rose;
8) a teal bass clef and two crossed violet drumsticks;
9) a teal bass clef and an indigo-violet rose;
10) two crossed violet drumsticks and an indigo-violet rose.
Identical medallion shape, rim, lighting and line weight in all 10.
```

---

## 交付后

把三张图放进 `tools/art24/src/` 告诉我，我来切图、接进游戏、在手机尺寸下检查清晰度。**图到之前，游戏里用文字和符号顶替，不会影响 2.4 发布。**
