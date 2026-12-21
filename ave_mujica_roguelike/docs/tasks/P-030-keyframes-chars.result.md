# P-030｜人偶關鍵幀與場景物件

共 188 個戰鬥幀、80 個互動幀、21 個物件圖塊。保留原圖和遊戲程式，未提交、未發布。人物造型採用附圖與 tools/anim24/prompts.py 的 LOOK，動作格數取自各自原表。

## 人物圖檔

以下檔案都在 assets/。每格 108 × 72，朝右，底部留 2 px。兩組皆為 RGBA，空格全透明。

| 戰鬥表 648 × 576 | 互動表 648 × 288 | 角色細節 |
| --- | --- | --- |
| doloris_v2.png | doloris_pose.png | 金髮粉梢、紫瞳、黑眼罩、紅披肩，戰鬥時持黑吉他 |
| mortis_v2.png | mortis_pose.png | 銀灰長髮、紅貝雷帽、琥珀瞳、黑口罩、酒紅裙，待機加亮桃紅吉他 |
| timoris_v2.png | timoris_pose.png | 深紫髮、青瞳、黑口罩與短褲，戰鬥時持淡紫貝斯 |
| amoris_v2.png | amoris_pose.png | 粉紫短髮、金邊眼罩、粉袖紅裙，戰鬥時持鼓棒 |
| oblivionis_v2.png | oblivionis_pose.png | 藍紫雙馬尾、黑蝴蝶結、金瞳、紫裙和手套，保留原施法手勢 |

戰鬥表依序為待機、跑步、衝刺、受擊、近戰、遠攻、技能、倒地。Doloris 各列為 4/6/3/2/5/4/6/6，Mortis 與 Timoris 為 4/6/3/2/6/4/6/6，Amoris 與 Oblivionis 為 4/6/3/2/6/6/6/6。沿用原表輪廓與主要動作，重整色階、外框、呼吸、跑步換腳及近戰重心。

互動表每列 4 幀。坐下後循環第 3、4 幀，椅面對準格內 y 約 60。進食方塊中心採用 assets/pose.json 的 hand，原點為各格左上角。演奏列只畫身體和雙手。進門第 3 幀將 x ≥ 60 的部分留透明，應對齊右側門框，第 4 幀為完整背影。

## 場景與工具

- assets/p264.png 為 256 × 144 圖集。木門及玻璃門向左收窄，自動門向兩側開啟，每種 4 幀，每幀 32 × 48。麵包、熱湯、咖啡、茶、蛋糕、蘋果、巧克力及空盤各 32 × 32，木桌 64 × 40。
- assets/p264.json 使用 door_wood、door_glass、door_auto、food_bread、food_soup、food_coffee、food_tea、food_cake、food_apple、food_chocolate、plate、table。座標順序為 [x,y,w,h]。
- tools/p264/build.py 以 Python 3 和 Pillow 重建以上資源。在遊戲目錄執行 `python tools/p264/build.py`。
- tools/p264/preview.html 可直接開啟。選角色後點選動作列，可暫停、逐幀、切換底色，並比較半尺寸效果。

## 驗證與自評

已用 Pillow 放大檢視、核對 268 個有效人物幀與所有空格、腳底、手部錨點及 21 個圖集矩形的邊界和重疊。遊戲兩段內聯腳本與預覽頁腳本均通過 node --check。Python Playwright 啟動驅動時遇到 WinError 5，Node Playwright 啟動 Chrome、Edge 時遇到 spawn EPERM，無法實測瀏覽器預覽或第一世界開局。

小尺寸下，Mortis 部分揮擊幀的琴身和裙色仍接近。五人的演奏手勢共用節奏，配合實際樂器時可能需要微調手距。進門遮擋與坐姿高度也需在遊戲接入後對照實景。
