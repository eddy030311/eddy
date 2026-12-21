# P-020 街区与移除强化

本次只改游戏的 `index.html` 并写本结果。未提交、未发布。未在 `owGen` 里选址或调用，未改 `owPaint`、提灯与夜色、地形高度、剧场解锁区或操作按钮。

## 街区接入

在 `owGen` 已清空的草地上调用，建议放在常规房屋生成以后、可达性检查和物件过滤以前。以下示例只盖一个公园，四个函数应使用各自不重叠的矩形。

```js
const W = {g, bld, props, houses, res, trs, I};
const {doors, spots} = owDistPark(W, x0, y0, w, h, R);
```

坐标、宽高均为整数格，左上角包含在内，最小 24×18。调用方保证矩形在地图内，外围道路接到四边中点。偶数边取从零开始的 `w >> 1`、`h >> 1`。传入返回 0 到 1 之间随机数的函数 `R`。不传索引函数时使用 `owI`。有 `res` 时整块预留为 2。新房屋编号沿用已有最大编号往后排，若之后还用局部 `hid++` 盖房，调用方需同步编号。

返回值为世界格坐标数组。可把 `spots` 用于事件或拾取。`doors` 是登记到 `bld[].door` 和 `houses` 的门前可走格。室内沿用原系统，2.6 开启剧情屋筛选时，只有被 `ow26HousePick` 选中的普通房屋才会开放，门位不代表全部同时开放。卷门店没有入口。新商店外观不标记成面具店。

| 调用 | 布局及新增种类 |
| --- | --- |
| `owDistPark(W,x0,y0,w,h,R)` | 环形步道、草坪树丛、喷水池、厕所小屋 `wc`。长椅 `d26Bench`、秋千 `d26Swing`、滑梯 `d26Slide`、沙坑 `d26Sand`。复用 `lamp`、`fountain`、`TL.TR`。 |
| `owDistSchool(W,x0,y0,w,h,R)` | 三层钟楼校舍 `school`，跑道 `d26Track`、篮球架 `d26Hoop`、单杠 `d26Bars`、围墙 `d26Wall` 和 `d26Side`、校门柱 `d26Gate`。 |
| `owDistTown(W,x0,y0,w,h,R)` | 四栋双层住宅 `home`，带阳台、空调外机。电线杆 `d26Pole` 的 `span` 指定接线格数。贩卖机 `d26Vend`、斑马线 `d26Zebra`、垃圾集中处 `d26Bins`。 |
| `owDistShops(W,x0,y0,w,h,R)` | 两排带招牌和雨棚的店面。便利店 `mart`、书店 `books`、面包店 `bread`、卷门店 `d26Shutter`、自行车 `d26Bike`、邮筒 `d26Post`。 |

绘制接点为 `owHouseSpr`、`owPropSpr`、`owSprInit`、`owDrawSpr`。房屋用 `b.dist` 区分外观。跑道和斑马线烘焙在地面，可通行。建筑占地为 `TL.HS`，实体物件覆盖的全部格子为 `TL.PR`。便利店招牌、贩卖机和路灯接入 `o.lamps`，在精灵绘制时补局部光晕。

## NOUP26 闸门

默认开启，`#up` 或 `#skip#up` 恢复原规则。所有闸门共用 `noUp26()`，`G.world` 或 `WORLD` 任一为 2 即放行。搜索 `/* P-020 */` 可定位原函数里的钩子。

| 位置 | 开启后的行为 |
| --- | --- |
| `rollUps`、`rollFrom`、`applyUp` | 不抽卡、不入账、不应用效果或代价。 |
| `showReward`、`offerUps`、`noUp26Skip`、`noUp26Notice` | 直接走开门流程，大世界沿用原有开门条件。每局首次跳过时提示「今夜没有馈赠。」覆盖宝箱、战斗、剧场清场、委托、护送及旧互动发卡。 |
| `showJRes`、`qReward` | 保留评价、回忆、花瓣和后续回调，去掉选卡、支线复活回血和安可。 |
| `dropRelic`、`getRelic`、`owRestore` | 不掉落、不获得，过滤旧档地上的遗物。依赖集齐三件遗物的路线无法靠新收集触发。 |
| `openTalk`、`EVX.wheel/fountain/altar/musicbox`、`OWEV.tearfount/bloodalt` | 契约和音乐盒跳过选卡，轮盘排除卡奖，泉和祭坛不再消耗资源换卡。 |
| `showRest`、`showShop`、`owShopList`、`owShop` | 去掉排练、旋律和永久加盾。保留休息、红茶、委托板、出售及符合条件时的第五乐章。 |
| `owTalk`、`owUpdate0` | 商人不展示库存卡、讲价和补货。神秘人不交易，乐手不提供判定或冷却加成。 |
| `memberThanks`、`updEnsemble`、`ensRespond`、`doSkill` | 保留羁绊记录、救援和花瓣，取消暴击、冷却、回盾、合奏权重、判定及清弹加成。 |
| `sk3Use`、`sk3Hud`、`lgOpen`、`selAbil`、`memGive`、`showMem` | 保留技能、传承和回忆收集，不套用回忆专属倍率与冷却折扣，同步相关提示。 |
| `noUp26Act`、`allyMhp`、`allyShMax`、`ensScale`、`updAllies`、`updMirrors`、`perfPassive`、`feverPassive`、`feverBeat`、`skFx`、`hurtEnemy` | 玩家侧章节倍率按第一章计算，含同伴、镜像、指挥、合奏、强音、技能与灼烧。敌人章节成长不变。 |
| `lvGain`、`potAdd`、`runRestoreG`、`noUp26Restore` | 不给升级回血或药水叠层。续局清掉旧卡、遗物、属性加成、药水和安可，限制生命、护盾及闪避次数。继续保存会写入过滤后的状态。 |

## 验证

- 两段内联脚本分别及合并后均通过 `node --check`，`git diff --check` 通过。
- Node 内存测试在带边界检查的假世界上遍历宽 24～45、高 18～33，四种街区共 1,408 组。检查写入范围、物件与建筑完整占地、互不重叠、碰撞、四边中点路面、从中心到四入口及所有门位和事件点的连通性，通过。
- 5 种网址片段与两个世界字段的 125 种组合通过。Node VM 加载两个完整脚本，模拟 DOM、画布和音频接口，执行 `auInit();OWLAST=1;WORLD=1;startRun(0,{ow:1})` 到达 `play`。另在内存地图盖四块并跑精灵初始化与绘制调用，验证跳卡开门、单次提示、商店、支线回调、第二世界原有发卡、续局过滤及 sk3 专属倍率和冷却对照。
- Playwright 启动 Chrome 报 `spawn EPERM`，直接启动无头 Chrome 也因 Windows 通信管道访问被拒退出。未完成真实浏览器实机与夜景目视验收。测试脚本仅在内存执行。
