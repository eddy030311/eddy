# G-009 Gemini 重画 Doloris / Mortis / Oblivionis（结果）

**部分完成**：Oblivionis 全套完成；Doloris 缺骑行图；Mortis 未完成。原因：Gemini 生图额度用尽（429 RESOURCE_EXHAUSTED；Doloris 日志写约 5 小时后重置，Mortis 日志写约 64 小时后重置）。没有拼凑凑数。

| 角色 | 小人图集 | 骑行图 | 对照图 | 其他 |
|---|---|---|---|---|
| Oblivionis | 已换 `assets/oblivionis.png` | 已换 `assets/ride_oblivionis.png` | `docs/2.4/masks/compare_g_oblivionis.png` | — |
| Doloris | 已换 `assets/doloris.png` | **未换**（`ride_doloris.png` 保持原样） | `docs/2.4/masks/compare_g_doloris.png` | — |
| Mortis | **未换**（只出了新的 A 张，B 张、切图未做；`assets/mortis.png` 保持原样） | **未换** | 无 | `mortis_icons.png` 第四格**未换** |

## 检查（轻度，按主线新规）
- 程序检查：`doloris.png`、`oblivionis.png` 均 648×576 RGBA，各动作行帧数与 `sprite24.COUNTS` 一致，所有帧脚底基线 y=68，无洋红残边；`ride_oblivionis.png` 1664×150、8 格均有内容。
- 没跑 `smoke24`、没拍选角页 / 战斗截图（主线轻度测试标准允许省略）。我排过 smoke24 但浏览器排队锁一直被 X 线占用，按主线「可省」的指示取消了。
- 对照图我看过：108×72 的像素尺度下，新版相对旧版不是明显更好（Doloris 的吉他变成深色细条、面具像一块紫斑；Oblivionis 的脸被压成一条深色带），主线已转述主人看过并说可直接用，由主线决定是否采用。内容未逐帧对照参考图。

## 没做到、留给以后
- Doloris 骑行图；Mortis 全套（A 张已在 `tools/art24/sprites_src/mortis_A.png`，gitignored，额度恢复后可接着出 B 张再切图）；`mortis_icons.png` 第四格；选角页 / 战斗截图。
- 主人说的「这 3 张可以直接上」中，Mortis 其实没有新图，游戏里仍是旧版（上一轮 G-001 的重画）。

## 文件
改动：`assets/doloris.png`、`assets/oblivionis.png`、`assets/ride_oblivionis.png`；新增对照图 `docs/2.4/masks/compare_g_doloris.png`、`compare_g_oblivionis.png`。未改 `index.html`。
