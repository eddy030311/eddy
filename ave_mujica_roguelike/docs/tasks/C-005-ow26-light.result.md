# C-005 一夜四时调色与提灯光照 · 结果

线：C 线，分支 `ai-claude-2.6-c`。

## 交付

- `index.html` C 线区块：`OW26PH`（四时段参数）、`OW26TH`（六种地图主题的修正）、`ow26Grade`、`ow26GradeOver`、`ow26LightOver`。
- 截图 `docs/2.6/art/C-005.png`：同一位置四个时段 2×2 并排（深夜那格右上路灯正在「熄灯潮汐」中闪灭，黎明前那格是熄灯潜行）。预览 `tools/ow26/preview.html?shot=c005`。

## 接口

| 函数 | 说明 |
|---|---|
| `ow26Grade(phase[,thId])` | `phase` 0 黄昏 / 1 入夜 / 2 深夜 / 3 黎明前；返回 `{name,tint,mul,sky,skyA,fog,fogC,lamp,lamps,vign,dark,warm,phase}`。`lamp` 路灯亮度、`lamps` 路灯还亮着的比例（深夜 0.6、黎明前 0.4）、`dark` 远离光源处的黑度（给 `ow26LightOver`）、`fog` 雾浓度。`thId`（forest coast vale city blood night）微调色相与浓度：蓝夜之城、血月废都本来就暗，叠加时减弱，免得糊成一片。 |
| `ow26GradeOver(ctx,phase,x0,y0,w,h,t[,thId])` | 在视野矩形上画：multiply 色调 → 顶部天色 → 两层漂移的雾 → 暗角（黎明前多一层底部微光）。雾图、暗角都是第一次用时生成的缓存图。 |
| `ow26LightOver(ctx,cx,cy,dir,r,on[,o])` | 黑暗遮罩挖出提灯：沿 `dir`（弧度）的柔边扇形 + 身边小圆，暖色淡淡叠一层。`on=0` 熄灯潜行：只剩约 0.38 倍、较暗的小圆。`o={x0,y0,w,h,dark,phase,t,lamps:[{x,y,r,k}]}`：视野不给就用 `G.cam/VW/VH`；`dark` 不给就按 `phase` 取；`lamps` 每盏路灯挖一个圆，`k` 0..1，`k<1` 时会闪（熄灯潮汐逐盏把 k 降到 0 即可）。 |

建议顺序：地面与物件 → `ow26GradeOver` → `ow26LightOver` → UI。

## 手机性能

- 遮罩是一张半分辨率、重复使用的画布（尺寸变了才重建）；扇形、圆盘、雾、暗角都是一次性烘焙的图，每帧只有 drawImage。
- 低画质时可以只调 `ow26LightOver`、把 `ow26GradeOver` 换成单次 `fillRect(tint)`，参数都从 `ow26Grade` 取。

## 检查

- 两段 `node --check` 通过；预览页无头 Chrome 跑四时段，无报错。

## 已知

- 颜色要主人看图定。截图用的是预览页里的假地图（森林配色），六种主题只在参数上做了修正，真实地图上的效果要 X-017 接上后再看一眼。
