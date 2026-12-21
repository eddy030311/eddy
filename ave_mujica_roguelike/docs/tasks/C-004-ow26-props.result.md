# C-004 地图物件绘制 · 结果

线：C 线，分支 `ai-claude-2.6-c`。

## 交付

- `index.html` C 线 JS 区块里新增 `ow26DrawProp` / `ow26PropBox` / `OW26PROP` / `OW26LANT`。
- 预览：`tools/ow26/preview.html?shot=c004`；截图 `docs/2.6/art/C-004.png`。

## 接口

`ow26DrawProp(x,k,px,py,st[,t])`
- `x` 世界坐标下的画布（16 px/格），`(px,py)` 物件脚底中点。每种物件第一次画时按 2×（`OWBS`）预绘并缓存，之后每帧只是一次 `drawImage`（亮灯的光晕另用现成的 `glow()` 贴两张）。
- `st` 位：`1` 另一状态（路障→残骸；灯柱/灯笼/门→亮；躲藏点→有人在里面，偶尔轻轻一抖）；`2` 只画前景盖板（躲藏点，在画完玩家之后再调用一次，盖住玩家）；`4` 可互动时的金色微光。
- 不认识的 `k` 返回 `false`（C-008 的地标会接在这里）。
- `ow26PropBox(k)` 返回 `{w,h}`（像素），给逻辑那边算碰撞 / 躲藏范围参考。

| 类 | k |
|---|---|
| 路障（完整 / 残骸） | `bar_log` 朽木、`bar_char` 焦枯枝（余烬）、`bar_drift` 腐浮木（带水渍）、`bar_thorn` 新生荆棘（红果）、`bar_veil` 缠绕帷带（三色幕布） |
| 躲藏点（含前景盖板） | `hide_trunk` 戏服箱、`hide_wall` 断墙暗角、`hide_curtain` 蓝帷帘、`hide_reed` 芦苇、`hide_hedge` 树篱、`hide_shed` 帆布货棚、`hide_seats` 空排椅 |
| 灯 | `safe` 安全点灯柱（灭/亮）、`lantern0`–`lantern4` 营地灯笼五盏（Doloris 金、Mortis 红、Timoris 青、Amoris 粉、Oblivionis 紫）、`door` 宅邸亮灯门 |

建议画法：躲藏点在地物层画 `st=0/1`，玩家躲进去时玩家之后再画一次 `st=3`。

## 检查

- 两段 `node --check` 通过；预览页无头 Chrome 调用全部 15 种 × 各状态，无报错。

## 已知

- 外观等主人看截图。路障残骸的尺寸和完整的一样大（方便原地替换），碰撞是否保留由 X 线决定。
