# X-005 喵梦五方向像素图

已用内置 GPT 生图工具逐张生成并切图。按本次指示只交付素材，未接入试玩关、运行关卡或提交。未改动第二世界。

## 文件与读取方式

- 原图 `tools/art24/sprites_src/amoris_dir_<方向>.png`，1536×1024，洋红底，每格 256×256。五张原图均被 Git 忽略，外层如需纳入版本控制，须显式添加。
- 图集 `assets/w5/amoris_<方向>.png`，648×288，透明 RGBA，6 列 × 4 行。方向依次为 `back` 正背、`backdiag` 右后 45°、`side` 正右、`frontdiag` 右前 45°、`front` 正面。左侧可水平镜像对应单帧。
- 行列从 0 开始，源矩形为 `(108*列, 72*行, 108, 72)`。各行依次为待机 4 帧、跑步 6 帧、近战 6 帧、投掷 4 帧，均从最左格起。投掷第 3 帧松手，图集不含飞行中的弹体。
- 沿用原切图脚本的去底、下部 30% 重心对齐和硬透明处理，五张统一缩放 63/184，横向中心约 x=53，脚底基线 y=69（末个可见像素 y=68）。正面原图投掷收势换手，切图时水平翻转第 4 行第 4 格保持连续。正背面已重新生图修正松手。

## 自检

对照立绘、设定 1.4 和已有侧面图检查了灰紫短发、黑色眼罩、条纹背心、红色连身衣、黑燕尾、红高跟和木鼓棒。小尺寸下蕾丝简化为黑色轮廓，部分跑步帧只看得清一根鼓棒。逐张查看成品，程序复核 100 帧均在格内，脚底一致，20 个空格全透明，Alpha 仅为 0 或 255。

## 生图提示词

前两张参考图为 `assets/amoris.png` 与 `tools/anim24/ref/img_nyamu_2.png`。共用以下模板，将 @ 替换为对应视角。正背面初稿省略第三张参考图及其后的指令，其他方向引用正背面初稿，正面改用右前 45° 图并将 back view 换为 front three-quarter view。

Adapt the supplied game sprite and costume artwork into ONE new 1536x1024 landscape pixel art sprite sheet. First reference is the exact chibi game style, second the costume. VIEW for ALL frames: @. Lock this direction even during attacks. Short fluffy muted gray-lavender bob with tapered side locks, black lace eye mask with pink eyes when visible, charcoal pinstriped high neck vest, sheer gray sleeves with black cuffs, fitted black waist, short red stage romper, long split black swallowtail coat to knees, muted wine stockings and red high heels, one slim tan wooden drumstick in each hand. Tiny chunky clean SNES pixel clusters, near-black outlines, 2.6 heads tall. 
Strict invisible 6 columns x 4 rows of square cells on flat solid #ff00ff magenta. NO lines, labels, effects, shadows or floor. Each full body centered, generous clear gutters, same size throughout, 80% cell height. Exactly 20 separate figures arranged like this:
Row 1: four breathing idle poses holding sticks low, then two empty magenta cells.
Row 2: SIX distinct running strides, alternating extended and tucked legs, coat tails flying.
Row 3: SIX consecutive melee swings with sticks: ready, raise, wind up, strike, follow through, recover.
Row 4: four overhand drumstick throwing poses (aim, pull back, release, follow through), then two empty magenta cells.
Keep entire sticks inside each cell. Absolutely no extra rows. Third image is the approved back view. Keep its exact scale, palette, layout and proportions but rotate the character in every pose to the requested new angle. Throwing hand should open after release.

- back — STRICT DIRECT BACK VIEW, facing directly away from viewer towards top of screen. Only back of head and back of coat visible, absolutely no faces
- backdiag — REAR THREE QUARTER facing diagonally UP-RIGHT, 45 degrees away toward screen RIGHT. Show the back of the vest, back of hair and a slim sliver of masked cheek on screen right, right shoulder in foreground
- side — PURE RIGHT-FACING SIDE PROFILE. Nose points horizontally RIGHT, ONE visible pink eye surrounded by ornate black masquerade mask. Chest and toes point directly right, only one shoulder visible, tails trail left. Side-scrolling running cycle with wide strides
- frontdiag — FRONT THREE QUARTER facing diagonally toward viewer and screen RIGHT at 45 degrees. Both pink eyes visible through ornate BLACK masquerade mask, far eye narrower, nose off center to right, see front of pinstripe vest and red shorts, coat tails trail left. Every pose including run is turned toward camera halfway from profile
- front — STRICT STRAIGHT-ON FRONT VIEW, centered symmetrical face, both pink eyes equally visible through ornate black masquerade mask. Shoulders square to camera, feet point directly at viewer. Running straight towards viewer with alternating high knees. Strike and throw straight toward camera. NO sideways facing

正背面修订提示词

Edit this 1536x1024 pixel sprite sheet in place. Keep every pixel of the top three rows and first two characters of bottom row unchanged. ONLY change the bottom row third and fourth characters' screen-right hands: the wooden stick has been thrown, so REMOVE the stick from the raised screen-right hand and show an OPEN EMPTY pale hand reaching out in follow-through in BOTH bottom row frames 3 and 4. Keep the stick in their screen-left hands. Keep strict direct back view, no faces. Preserve exact spacing and flat magenta background, no effects.
