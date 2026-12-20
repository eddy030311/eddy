# P-031 · 五位人偶精修结果

五张 RGBA 精灵表共 188 个有效帧、52 个透明空格。全部通过下述逐格数值检查。没有替换原表、修改 index.html、提交 Git 或发布。游戏仍加载旧表。

[逐帧并排查看](../../tools/p264/compare.html) · [造型与官方资料](P-031-chars-hq.notes.md) · [检查脚本](../../tools/p264/qa.py)

![两倍待机对照，上排原图，下排精修，依次为 Doloris、Mortis、Timoris、Amoris、Oblivionis](P-031-chars-hq.preview.png)

上排是原表第一帧，下排是精修第一帧。对比页可离线打开，支持左右切帧、上下切动作、空格播放、选择底色、脚底线和头部标注。

| 图集 | 有效帧 | 单帧最低色数保留率 | 同色块峰值 | 全动作头高 | 站姿高度 | 站姿极差 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Doloris](../../assets/doloris_hq.png) | 36 | 99.09% | 0.00% | 27 | 63–64 | 1.59% |
| [Mortis](../../assets/mortis_hq.png) | 37 | 92.31% | 0.00% | 28 | 60–61 | 1.67% |
| [Timoris](../../assets/timoris_hq.png) | 37 | 96.69% | 0.00% | 28 | 61–62 | 1.64% |
| [Amoris](../../assets/amoris_hq.png) | 39 | 92.09% | 0.00% | 27 | 61–62 | 1.64% |
| [Oblivionis](../../assets/oblivionis_hq.png) | 39 | 95.49% | 0.11% | 27 | 63–64 | 1.59% |

## 自评与取舍

身体、舞台服、动作和乐器取自原尺寸精灵。用内置 imagegen 生成独立透明头部素材，按角度等比重采样到游戏尺寸，保留头发明暗和面具细节，并在原尺寸调整瞳色、遮挡和接缝。没有对整张表缩小再放大，也没有套用固定色板。头部比原图明亮，服装沿用原图偏暗的舞台色。细金纹在 2 倍预览中只能看作金色亮点。

- **Doloris** 保留黑吉他和齐肩金发，加入粉色发梢、垂眼、开口唱歌和回身视角。调整近战抬臂的前后关系。
- **Mortis** 让贝雷帽压住刘海，保留低垂视线，修补桃红琴身的透明孔与移动时的琴颈。远攻第 4 帧改为向前挥琴，技能第 6 帧改为闭眼垂臂收势，取代原来的深蹲，以免站姿高度突变。两处收招与原表有明显区别。
- **Timoris** 保持肩线稳定和青色视线。举琴时让贝斯和双手越过头部前景，保留后续下砸的低姿态。
- **Amoris** 用转棒、歪头、单眼眨眼和转身后脑区分节拍。发色较原表更偏粉，参照所附 base 图。
- **Oblivionis** 保留双马尾、黑色发带和层裙，抬颏平视，施法时闭眼张臂。移动中仍用手势表现键盘手的身份。
- **跑步** 以三帧为半周期，后半周期复用相同的下肢落点与轮廓，改变近远腿明暗，保留上身摆动。两次跨步等长，腿部节奏会比原表规整。未在游戏实际帧率下验证观感。

## 检查范围与限制

在游戏目录运行 `python tools/p264/qa.py`，需要 Python 3.10+ 和 Pillow。以下数据来自资产目录，坐标为格内零基整数，动作帧号从 1 开始。每张表 648 × 576，6 列 × 8 行，单格 108 × 72。动作行顺序、有效格和空格均与各自原表对照。

- RGB 统计 alpha = 255 的不同 RGB 数量。kept 为新色数除以原色数。2x2 遍历所有四点完全不透明的滑动窗口，计入四个 RGB 完全相同的窗口，未四舍五入前判定是否低于 5%。
- top、head 来自合成时导出的 [头部轮廓](../../tools/p264/heads/)，包括发顶和帽饰，长发尾归身体后层。白色代表可见头部，灰色代表被前景遮住的部分。脚本验证轮廓与成品的覆盖关系和像素摘要。换图要同步更新轮廓。inkY 是整格最上方可见像素，举琴时可能高于头顶。
- base 是最低不透明像素，与原表逐格核对，全部为 y = 68。倒地时该值表示接地位置。H = base − top + 1。头高在八行全部检查。按任务书列出的动作例外，站姿高度极差检查覆盖 idle、hurt、ranged、skill，分母取最小值。run 另查六帧头顶固定、底部九行轮廓和接地 x 的两次周期一致。dash、melee、death 的前倾、下砸、倒地会改变投影高度，逐格列出，不要求与站立等高。若把倒地也按站姿等高计算，五人都会超过 3%。
- 已检查有效帧的八邻域连通性，并放大审看五张表的动作、脸部、手和乐器。连通性只能发现分离区域，无法判定表演气质、手型或所有穿模问题。
- 临时副本负向测试覆盖大色块、脚底错位、空格污染、跑步错帧、非 RGBA，五项都触发失败。游戏两段内联脚本及对比页脚本通过 node --check。Node 模拟页面控件验证了全部 188 对取帧坐标、首尾切换、播放、标注与快速换人。
- **浏览器实测未完成。** Python Playwright 创建管道报 WinError 5，Node Playwright 启动 Chrome 报 EPERM，独立 Chrome 和 Edge 均在 Windows 通信管道初始化时失败，桌面浏览器连接也不可用。未能运行第一世界开局或在真实浏览器里检查对比页。页面逻辑测试和静态审图无法代替实机播放。

## 逐格输出

```text

doloris
frame      RGB new/orig    kept    2x2   top  base   H  head  inkY
idle.1      1321/1276  103.53%  0.00%    6   68  63   27     6
idle.2      1329/1296  102.55%  0.00%    6   68  63   27     6
idle.3      1329/1284  103.50%  0.00%    6   68  63   27     6
idle.4      1334/1305  102.22%  0.00%    6   68  63   27     6
run.1       1254/1082  115.90%  0.00%    7   68  62   27     7
run.2       1203/1022  117.71%  0.00%    7   68  62   27     7
run.3       1225/1041  117.68%  0.00%    7   68  62   27     7
run.4       1282/1080  118.70%  0.00%    7   68  62   27     7
run.5       1158/970   119.38%  0.00%    7   68  62   27     7
run.6       1239/982   126.17%  0.00%    7   68  62   27     7
dash.1      1312/1250  104.96%  0.00%   13   68  56   27    13
dash.2      1317/1268  103.86%  0.00%   16   68  53   27    16
dash.3      1319/1311  100.61%  0.00%   17   68  52   27    17
hurt.1      1331/1338   99.48%  0.00%    6   68  63   27     6
hurt.2      1383/1273  108.64%  0.00%    6   68  63   27     6
melee.1     1468/1401  104.78%  0.00%    4   68  65   27     4
melee.2     1506/1432  105.17%  0.00%    5   68  64   27     5
melee.3     1618/1582  102.28%  0.00%    6   68  63   27     6
melee.4     1615/1580  102.22%  0.00%    6   68  63   27     6
melee.5     1473/1417  103.95%  0.00%    4   68  65   27     4
ranged.1    1437/1383  103.90%  0.00%    5   68  64   27     5
ranged.2    1436/1410  101.84%  0.00%    5   68  64   27     5
ranged.3    1530/1512  101.19%  0.00%    5   68  64   27     5
ranged.4    1491/1449  102.90%  0.00%    5   68  64   27     5
skill.1     1422/1379  103.12%  0.00%    5   68  64   27     5
skill.2     1526/1502  101.60%  0.00%    5   68  64   27     5
skill.3     1516/1510  100.40%  0.00%    5   68  64   27     5
skill.4     1610/1620   99.38%  0.00%    5   68  64   27     5
skill.5     1461/1429  102.24%  0.00%    5   68  64   27     5
skill.6     1458/1409  103.48%  0.00%    5   68  64   27     5
death.1     1435/1416  101.34%  0.00%    5   68  64   27     5
death.2     1376/1311  104.96%  0.00%   11   68  58   27    11
death.3     1239/1180  105.00%  0.00%   22   68  47   27    22
death.4     1165/1174   99.23%  0.00%   26   68  43   27    26
death.5      970/950   102.11%  0.00%   42   68  27   27    42
death.6     1084/1094   99.09%  0.00%   40   68  29   27    40
blank  idle.5 idle.6 dash.4 dash.5 dash.6 hurt.3 hurt.4 hurt.5 hurt.6 melee.6 ranged.5 ranged.6
run x  65-66 56-59 42-45 65-66 56-59 42-45
doloris  PASS  frames=36  minRGB=99.09%  max2x2=0.00%  head=27-27 (0.00%)  standing=63-64 (1.59%)

mortis
frame      RGB new/orig    kept    2x2   top  base   H  head  inkY
idle.1      1526/1499  101.80%  0.00%    8   68  61   28     8
idle.2      1533/1525  100.52%  0.00%    8   68  61   28     8
idle.3      1538/1522  101.05%  0.00%    8   68  61   28     8
idle.4      1525/1504  101.40%  0.00%    8   68  61   28     8
run.1       1515/1377  110.02%  0.00%    8   68  61   28     8
run.2       1390/1236  112.46%  0.00%    8   68  61   28     8
run.3       1480/1335  110.86%  0.00%    8   68  61   28     8
run.4       1498/1223  122.49%  0.00%    8   68  61   28     8
run.5       1369/1250  109.52%  0.00%    8   68  61   28     8
run.6       1457/1277  114.10%  0.00%    8   68  61   28     8
dash.1      1596/1634   97.67%  0.00%   14   68  55   28    14
dash.2      1634/1620  100.86%  0.00%   14   68  55   28    14
dash.3      1588/1606   98.88%  0.00%   14   68  55   28    14
hurt.1      1663/1667   99.76%  0.00%    9   68  60   28     9
hurt.2      1575/1545  101.94%  0.00%    9   68  60   28     9
melee.1     1491/1416  105.30%  0.00%    9   68  60   28     9
melee.2     1494/1457  102.54%  0.00%    9   68  60   28     9
melee.3     1604/1490  107.65%  0.00%   12   68  57   28     9
melee.4     1616/1531  105.55%  0.00%   13   68  56   28    13
melee.5     1596/1587  100.57%  0.00%   14   68  55   28    14
melee.6     1495/1397  107.02%  0.00%    9   68  60   28     9
ranged.1    1496/1410  106.10%  0.00%    9   68  60   28     9
ranged.2    1488/1462  101.78%  0.00%    9   68  60   28     9
ranged.3    1724/1594  108.16%  0.00%    9   68  60   28     5
ranged.4    1759/1509  116.57%  0.00%    9   68  60   28     9
skill.1     1435/1371  104.67%  0.00%    9   68  60   28     9
skill.2     1488/1421  104.71%  0.00%    9   68  60   28     9
skill.3     1442/1423  101.34%  0.00%    9   68  60   28     9
skill.4     1622/1603  101.19%  0.00%    8   68  61   28     8
skill.5     1588/1392  114.08%  0.00%    9   68  60   28     9
skill.6     1439/1236  116.42%  0.00%    9   68  60   28     9
death.1     1503/1545   97.28%  0.00%   12   68  57   28    12
death.2     1471/1430  102.87%  0.00%   12   68  57   28    12
death.3     1315/1337   98.35%  0.00%   23   68  46   28    23
death.4     1154/1218   94.75%  0.00%   29   68  40   28    29
death.5     1184/1173  100.94%  0.00%   38   68  31   28    38
death.6     1080/1170   92.31%  0.00%   41   68  28   28    41
blank  idle.5 idle.6 dash.4 dash.5 dash.6 hurt.3 hurt.4 hurt.5 hurt.6 ranged.5 ranged.6
run x  64-68 55-62 39-41 64-68 55-62 39-41
mortis  PASS  frames=37  minRGB=92.31%  max2x2=0.00%  head=28-28 (0.00%)  standing=60-61 (1.67%)

timoris
frame      RGB new/orig    kept    2x2   top  base   H  head  inkY
idle.1      1253/1254   99.92%  0.00%    7   68  62   28     7
idle.2      1260/1264   99.68%  0.00%    7   68  62   28     7
idle.3      1252/1269   98.66%  0.00%    7   68  62   28     7
idle.4      1247/1250   99.76%  0.00%    7   68  62   28     7
run.1       1322/1239  106.70%  0.00%    7   68  62   28     7
run.2       1296/1183  109.55%  0.00%    7   68  62   28     7
run.3       1314/1201  109.41%  0.00%    7   68  62   28     7
run.4       1282/1187  108.00%  0.00%    7   68  62   28     7
run.5       1259/1144  110.05%  0.00%    7   68  62   28     7
run.6       1310/1159  113.03%  0.00%    7   68  62   28     7
dash.1      1404/1362  103.08%  0.00%   11   68  58   28    11
dash.2      1315/1360   96.69%  0.00%   24   68  45   28    24
dash.3      1282/1300   98.62%  0.00%   27   68  42   28    27
hurt.1      1379/1359  101.47%  0.00%    8   68  61   28     8
hurt.2      1373/1316  104.33%  0.00%    8   68  61   28     8
melee.1     1383/1371  100.88%  0.00%    8   68  61   28     8
melee.2     1294/1297   99.77%  0.00%    8   68  61   28     8
melee.3     1480/1469  100.75%  0.00%    9   68  60   28     2
melee.4     1331/1299  102.46%  0.00%   21   68  48   28    21
melee.5     1337/1324  100.98%  0.00%   16   68  53   28    16
melee.6     1375/1365  100.73%  0.00%    8   68  61   28     8
ranged.1    1354/1334  101.50%  0.00%    8   68  61   28     8
ranged.2    1395/1398   99.79%  0.00%    8   68  61   28     8
ranged.3    1372/1363  100.66%  0.00%    8   68  61   28     8
ranged.4    1387/1403   98.86%  0.00%    8   68  61   28     8
skill.1     1426/1401  101.78%  0.00%    8   68  61   28     8
skill.2     1401/1412   99.22%  0.00%    8   68  61   28     8
skill.3     1365/1369   99.71%  0.00%    7   68  62   28     7
skill.4     1583/1616   97.96%  0.00%    8   68  61   28     8
skill.5     1538/1550   99.23%  0.00%    8   68  61   28     8
skill.6     1395/1375  101.45%  0.00%    8   68  61   28     8
death.1     1396/1406   99.29%  0.00%    8   68  61   28     8
death.2     1415/1449   97.65%  0.00%   13   68  56   28    13
death.3     1371/1358  100.96%  0.00%   17   68  52   28    17
death.4     1220/1197  101.92%  0.00%   25   68  44   28    25
death.5     1188/1199   99.08%  0.00%   32   68  37   28    32
death.6     1070/1093   97.90%  0.00%   39   68  30   28    39
blank  idle.5 idle.6 dash.4 dash.5 dash.6 hurt.3 hurt.4 hurt.5 hurt.6 ranged.5 ranged.6
run x  63-64 53-59 41-43 63-64 53-59 41-43
timoris  PASS  frames=37  minRGB=96.69%  max2x2=0.00%  head=28-28 (0.00%)  standing=61-62 (1.64%)

amoris
frame      RGB new/orig    kept    2x2   top  base   H  head  inkY
idle.1      1152/1172   98.29%  0.00%    7   68  62   27     7
idle.2      1182/1196   98.83%  0.00%    7   68  62   27     7
idle.3      1221/1237   98.71%  0.00%    7   68  62   27     7
idle.4      1172/1196   97.99%  0.00%    7   68  62   27     7
run.1       1145/1187   96.46%  0.00%    7   68  62   27     7
run.2       1080/1126   95.91%  0.00%    7   68  62   27     7
run.3       1083/1127   96.10%  0.00%    7   68  62   27     7
run.4       1130/1203   93.93%  0.00%    7   68  62   27     7
run.5       1025/1096   93.52%  0.00%    7   68  62   27     7
run.6       1083/1130   95.84%  0.00%    7   68  62   27     7
dash.1      1254/1317   95.22%  0.00%   11   68  58   27    11
dash.2      1266/1347   93.99%  0.00%   20   68  49   27    20
dash.3      1296/1400   92.57%  0.00%   23   68  46   27    23
hurt.1      1280/1390   92.09%  0.00%    7   68  62   27     7
hurt.2      1221/1260   96.90%  0.00%    8   68  61   27     8
melee.1     1171/1179   99.32%  0.00%    6   68  63   27     6
melee.2     1225/1235   99.19%  0.00%    6   68  63   27     6
melee.3     1195/1212   98.60%  0.00%    6   68  63   27     6
melee.4     1132/1158   97.75%  0.00%    6   68  63   27     6
melee.5     1218/1215  100.25%  0.00%    6   68  63   27     6
melee.6     1170/1181   99.07%  0.00%    6   68  63   27     6
ranged.1    1167/1176   99.23%  0.00%    7   68  62   27     7
ranged.2    1176/1199   98.08%  0.00%    7   68  62   27     7
ranged.3    1158/1163   99.57%  0.00%    7   68  62   27     7
ranged.4    1161/1148  101.13%  0.00%    8   68  61   27     8
ranged.5    1112/1111  100.09%  0.00%    7   68  62   27     7
ranged.6    1170/1182   98.98%  0.00%    7   68  62   27     7
skill.1     1240/1244   99.68%  0.00%    7   68  62   27     7
skill.2     1215/1226   99.10%  0.00%    8   68  61   27     8
skill.3     1183/1204   98.26%  0.00%    8   68  61   27     8
skill.4     1264/1238  102.10%  0.00%    8   68  61   27     8
skill.5     1282/1251  102.48%  0.00%    8   68  61   27     8
skill.6     1156/1162   99.48%  0.00%    8   68  61   27     8
death.1     1220/1296   94.14%  0.00%    7   68  62   27     7
death.2     1206/1271   94.89%  0.00%   11   68  58   27    11
death.3     1190/1243   95.74%  0.00%   15   68  54   27    15
death.4     1100/1101   99.91%  0.00%   24   68  45   27    24
death.5     1117/1104  101.18%  0.00%   28   68  41   27    28
death.6      998/1080   92.41%  0.00%   40   68  29   27    40
blank  idle.5 idle.6 dash.4 dash.5 dash.6 hurt.3 hurt.4 hurt.5 hurt.6
run x  63-64 52-58 41-45 63-64 52-58 41-45
amoris  PASS  frames=39  minRGB=92.09%  max2x2=0.00%  head=27-27 (0.00%)  standing=61-62 (1.64%)

oblivionis
frame      RGB new/orig    kept    2x2   top  base   H  head  inkY
idle.1      1302/1298  100.31%  0.00%    6   68  63   27     6
idle.2      1285/1285  100.00%  0.00%    6   68  63   27     6
idle.3      1375/1370  100.36%  0.00%    6   68  63   27     6
idle.4      1297/1294  100.23%  0.00%    6   68  63   27     6
run.1       1093/894   122.26%  0.00%    6   68  63   27     6
run.2       1062/861   123.34%  0.00%    6   68  63   27     6
run.3       1068/882   121.09%  0.00%    6   68  63   27     6
run.4       1092/921   118.57%  0.00%    6   68  63   27     6
run.5       1050/852   123.24%  0.00%    6   68  63   27     6
run.6       1087/890   122.13%  0.11%    6   68  63   27     6
dash.1      1203/1163  103.44%  0.00%   12   68  57   27    12
dash.2      1139/1157   98.44%  0.00%   20   68  49   27    20
dash.3      1108/1102  100.54%  0.00%   24   68  45   27    24
hurt.1      1415/1388  101.95%  0.00%    6   68  63   27     6
hurt.2      1422/1395  101.94%  0.00%    6   68  63   27     6
melee.1     1356/1345  100.82%  0.00%    5   68  64   27     5
melee.2     1334/1313  101.60%  0.00%    5   68  64   27     5
melee.3     1416/1401  101.07%  0.00%    5   68  64   27     5
melee.4     1397/1395  100.14%  0.00%    6   68  63   27     6
melee.5     1361/1340  101.57%  0.00%    5   68  64   27     5
melee.6     1336/1328  100.60%  0.00%    5   68  64   27     5
ranged.1    1350/1337  100.97%  0.00%    5   68  64   27     5
ranged.2    1361/1344  101.26%  0.00%    5   68  64   27     5
ranged.3    1390/1375  101.09%  0.00%    5   68  64   27     5
ranged.4    1363/1350  100.96%  0.00%    5   68  64   27     5
ranged.5    1386/1372  101.02%  0.00%    5   68  64   27     5
ranged.6    1348/1335  100.97%  0.00%    5   68  64   27     5
skill.1     1280/1236  103.56%  0.00%    6   68  63   27     6
skill.2     1357/1342  101.12%  0.00%    5   68  64   27     5
skill.3     1434/1498   95.73%  0.00%    5   68  64   27     5
skill.4     1464/1521   96.25%  0.00%    5   68  64   27     5
skill.5     1353/1338  101.12%  0.00%    5   68  64   27     5
skill.6     1308/1290  101.40%  0.00%    5   68  64   27     5
death.1     1433/1410  101.63%  0.00%    7   68  62   27     7
death.2     1294/1274  101.57%  0.00%   15   68  54   27    15
death.3     1215/1202  101.08%  0.00%   21   68  48   27    21
death.4     1123/1133   99.12%  0.00%   26   68  43   27    26
death.5     1195/1215   98.35%  0.00%   29   68  40   27    29
death.6     1017/1065   95.49%  0.00%   41   68  28   27    41
blank  idle.5 idle.6 dash.4 dash.5 dash.6 hurt.3 hurt.4 hurt.5 hurt.6
run x  63-63 55-58 43-46 63-63 55-58 43-46
oblivionis  PASS  frames=39  minRGB=95.49%  max2x2=0.11%  head=27-27 (0.00%)  standing=63-64 (1.59%)

Numeric QA 5/5
```

## 生成提示记录

使用内置 imagegen，三次都请求透明背景。第一组使用 Amoris 原表、base 和 ref_sheet，第二组使用第一组结果及其余四张原表，第三组使用前两组结果。提示中的大图尺寸指生成素材，最终采用上表所列游戏尺寸。

### Amoris 表情基准

```text
Use case: identity-preserve. Edit the supplied Amoris game sprite, first image, using second image ONLY for face details and accents, third image bottom row fourth figure for costume. Create one single high resolution isolated chibi head on real transparent background, for the idle pose in the TOP LEFT cell of the first image. Match exactly its proportions and angle: face turned three quarters toward screen RIGHT, far eye foreshortened, both eyes visible, relaxed playful confident closed smile. ROUND almost square 1.06:1 chibi head including hair, domed crown, short tousled rounded icy lilac bob with rose-violet shadow tips just at the jaw, swept fringe, a few clearly separated flyaways, glossy painted light. Black masquerade eye mask with very fine antique gold edging and tiny central gold filigree, expressive rose eyes with a crisp sparkle. Production quality painted Japanese SD game sprite with crisp dark plum outline, clean cel shade, fine rich gradients. Needs to read at 27 pixels. Just the head, ends at chin, no neck, body, props, sticks, words, border, checkerboard or shadows. Leave transparent padding on all sides.
```

### 四人基础表情

```text
Use case: identity-preserve. Create a transparent game sprite parts atlas. First image is STYLE and size guide only. Remaining images are the exact four characters to adapt, one per row. EXACTLY 4 rows × 3 columns of isolated chibi HEADS only, TWELVE heads. Large portrait format grid with uniform spacing, center in each cell, no clipping. True transparent blank space between. No text, no grid lines, no bodies, no shoulders, absolutely no necks, no instruments. Crisp high-end hand painted anime SD RPG style as in image one, dark fine aubergine outlines, big distinct luminous eyes and lively highlights, smooth cel gradients, clearly separated hair. These must read at 26px. Round chibi proportions, hair ending level with the chin or just below, no long hair behind heads as back hair will be layered separately. Same scale and same costume within each row. ALL HEADS FACE TOWARD SCREEN RIGHT. Column 1 calm expressive eyes open both eyes visible three-quarter view facing slightly right. Column 2 running full side profile looking right eyes open, fringe and earlocks windblown back. Column 3 same three-quarter as column 1 but exhausted, eyelids CLOSED, serene. No tilts. 
Row 1 Doloris: creamy pale blonde straight bob, pastel peach-pink ends, fanned straight bangs, violet eyes, small fine BLACK masquerade eye mask, wistful gentle melancholic subtle frown, tiny lips.
Row 2 Mortis: silver hair slight pale sage tint, straight blunt bangs, wine-red beret tilted to viewer left with tiny gold accent, amber eyes half-lidded and distant, lower half of face covered with BLACK lace mask from nose to chin, eyes exposed. 
Row 3 Timoris: charcoal near-black wavy hair with muted plum sheen, side-swept parted bangs, turquoise eyes, cool and focused, dark BLACK fabric mask covering nose and mouth to chin, eyes exposed. No hat.
Row 4 Oblivionis: pale periwinkle BLUE bangs with part, gold eyes, black masquerade EYE mask with delicate gold lace edge, proud regal icy expression, black ribbon bows on both sides at ears where low twin tails would attach, OMIT the lengths of twin tails. No hat. All rows identical head scale.
```

### 补充动作表情

```text
Edit the supplied chibi sprite heads to draw supplemental animation parts, maintaining exact identities and style and outline. One square transparent atlas of NINE separated heads only. Use regular 3 by 3 grid, plenty of transparent padding between. First image reference is Amoris, second image reference is the other four characters. All are isolated round heads cut off just at chin, NO necks or bodies or shoulders or long hair below chin. Same size. No lettering, no tiles. 
TOP row: three variants of pink-lilac short tousled bob girl Amoris in reference 1, same black and gold eye mask. LEFT: full side profile looking screen RIGHT, one rose eye open, smile and windblown short hair. MIDDLE: three-quarter facing right, BOTH eyes shut in pain, mouth slightly open. RIGHT: back of her head facing away, only the back of her pink bob with cowlick, no face.
MIDDLE row: three variants of creamy BLONDE Doloris, top row of second reference with black golden eye mask. LEFT: three quarter view facing right singing, eyes shut and mouth open singing a note. MIDDLE: three quarter right gazing up singing with purple eyes OPEN and open mouth. RIGHT: turned far away to screen right showing back of blonde bob and glimpse of mask right side. 
BOTTOM row: LEFT: Oblivionis from bottom of second reference, sky-blue hair and black ribbon bows, black gold eye mask eyes closed mouth open in pain, 3/4 facing right. MIDDLE: Mortis from second row second reference, silver hair red beret, black lace covering lower face, eyes open staring blankly ahead 3/4 right, slightly wider amber eyes. RIGHT: Amoris from first reference playful cheerful winking one eye, grinning, 3/4 right. Keep exact identity. Render all nine with clean dark plum outlines, rich gradients and luminous hair highlights.
```
