# 《Ave Mujica · 假面回廊》舞台面具与气质重绘参考（Doloris / Mortis / Oblivionis）

> **用途**：供画手重画三角初华（Doloris）、若叶睦（Mortis）、丰川祥子（Oblivionis）三人舞台装像素小人（108×72 单格，648×576 图集，6 列 8 行，第 1 行为待机）时核对**舞台面具**与**角色气质**。
>
> **核查原则**：
> - 先查公开官方/Wiki 资料，再对照本机官方立绘与现有小人图集逐项核对；**未查证或存在来源冲突的细节一律如实标注**，绝不编造。
> - **重要前提说明**：本机 `tools/anim24/ref/img_uika_2.png`、`img_mutsumi_2.png`、`img_sakiko_2.png` 均为**无面具的舞台装官方立绘**（`img_*_1.png` 为便服立绘）；因此**面具本体**依据公开 Wiki、官方周边信息与考据资料整理，而**发型、瞳色、服装、立绘姿态与神情气质**直接对照本机官方立绘核实。
> - 本次整理不下载、不保存任何新图片，仅记录来源网址。

---

## 0. 全局速览与像素朝向防错表

| 角色（本名 / 代号） | 代表花朵（面具纹样） | 概念词 | 面具类型与开孔 | 左右不对称规则（**极易画反**） | 现有小人版本与状态 |
| --- | --- | --- | --- | --- | --- |
| 三角初华 / **Doloris** | 万寿菊 / 金盏花（Marigold） | 悲伤（Sorrow） | 上半脸不对称黑色蕾丝面具；**双眼露出、口鼻露出** | **偏遮角色自身左脸**（正面看为**画面右侧**） | `assets/doloris.png`（近期重画版，仍画错） |
| 若叶睦 / **Mortis** | 菊花（Chrysanthemum） | 死亡（Death） | 几乎遮盖整张脸的蕾丝面具；**遮右眼、鼻、嘴，仅露左眼**（注：存在英文 Wiki 简写分歧，见下文） | **仅露角色自身左眼**（正面看为**画面右侧那只眼**） | `assets/mortis.png`（近期重画版，**严重画反**） |
| 丰川祥子 / **Oblivionis** | 唐菖蒲 / 剑兰（Gladiolus） | 忘却（Oblivion） | 上半脸不对称黑色蕾丝面具；**双眼露出、口鼻露出** | **偏遮角色自身右脸**（正面看为**画面左侧**） | `assets/oblivionis.png`（旧图，面具与气质均需重画） |

> **像素小人朝向提醒**（本仓库精灵默认多为**朝右站立**）：
> - 角色**面朝右**时，靠近镜头的是她的**自身右侧脸**：
>   - **Oblivionis**：偏遮**自身右脸** → 朝右站立时，靠近镜头的这半边脸正是覆盖面积更大、蕾丝延伸更重的一侧。
>   - **Doloris**：偏遮**自身左脸** → 朝右站立时，靠近镜头的是较轻/较窄的一侧；若希望玩家一眼看清不对称设计，待机/动作帧建议略转成 **3/4 正面朝向**。
>   - **Mortis**：**仅露自身左眼** → 纯朝右侧面会完全挡住左眼，变成「无眼黑布人」；**强烈建议待机与招牌帧采用正面微偏或微微转头看向镜头**，才能同时展现「几乎全脸黑蕾丝遮盖 + 仅一只金色左眼透出」的核心剪影。

**对标参考（主人认可的气质标准）**：`assets/amoris.png`（GPT 版喵梦）的亮点在于**性格外化**——待机微侧身、肢体松弛张扬、嘴角有得意弧度、第 5–7 行动作有抱臂/甩棒/回身/高举等丰富表演欲，下摆飞扬带风。重画这三人时同样要把**各自的气质写进姿态、眼神和手势里**，而不是木讷地套同一个「Q 版站桩模板」。

---

## 1. 三角初华 / Doloris（Misumi Uika）

### ① 官方面具特征（带来源）

- **形状**：**不对称的上半脸假面舞会眼罩式（Colombina 系）面具**，主要覆盖眉眼周围及上部面颊；与 Oblivionis 形成镜像呼应。
  - 来源：`https://bandori.miraheze.org/wiki/Misumi_Uika`（“*asymmetrical black lace mask ... covers most of the upper area of her face minus her eyes*”）；`https://bandori.fandom.com/wiki/Misumi_Uika`；`https://bandori.miraheze.org/wiki/Togawa_Sakiko`（镜像对比说明）。
- **开孔（露出部位）**：**双眼完整露出**，**鼻子下部与嘴巴完整露出**（不会盖住眼珠，也不是口鼻口罩）。
  - 来源：`https://bandori.miraheze.org/wiki/Misumi_Uika`；`https://bandori.fandom.com/wiki/Misumi_Uika`。
- **颜色**：**黑色蕾丝基底**（`black lace mask`）。至于花朵纹样本身是否纯黑同色浮雕还是另有金/银/彩色刺绣线：**未查证**（部分非官方中文文章声称其为「白色/银色面具」，与 BanG Dream! Miraheze / Fandom 明确记载的 `black lace mask` 冲突，不予采信，请以官方动画/商品图核验）。
  - 来源：`https://bandori.miraheze.org/wiki/Misumi_Uika`；`https://bandori.fandom.com/wiki/Misumi_Uika`。
- **装饰（花纹、蕾丝、花朵纹样）**：蕾丝质感，面具纹样为**万寿菊 / 金盏花（marigolds）**，花语对应「悲伤（Sorrow）」。蕾丝具体边缘走向（羽毛状尖角/花瓣/卷草）及是否有水钻珠链：**未查证**。
  - 来源：`https://bandori.miraheze.org/wiki/Misumi_Uika`；`https://moegirl.org.cn/`（三角初华条目检索摘要确认花纹为万寿菊、花语「悲伤」）；`https://anime.bang-dream.com/avemujica/character/uika/`（角色官方页网址）。
- **戴的位置与不对称性**：**不对称，偏遮角色自身左侧脸部**（正面面对她时为**画面右侧**），与祥子 Oblivionis 偏遮右侧形成左右镜像。
  - 来源：`https://bandori.miraheze.org/wiki/Togawa_Sakiko`（原文：“*her mask covers the right side of her face compared to Uika's mask covering her left side*”）。
- **本机官图补充核实（非面具部分，供画手避免老文档误差）**：
  - `本机官方立绘 img_uika_2.png`（无面具舞台装）：**白金色齐肩碎发**（发尾带极淡暖粉光影，整体绝非桃粉）、**淡紫色瞳孔**、左耳可见暗色红黑菱形垂坠耳环；**露肩黑色微泡长袖**、黑色 choker（配金扣）+ 米白镂空花边领（带红点缀与黑珠边）+ 胸前椭圆金宝石与竖排金扣、棕色系带束腰封（两侧垂棕色皮带扣）、**黑色及膝短裤**（裤脚金色花纹滚边）+ 后侧黑面红里燕尾裙片与半透明浅灰米纱内衬、浅灰过膝袜（侧排小黑点、袜口吊带金扣）+ 黑踝带高跟单鞋。

### ② 现有小人错在哪（`assets/doloris.png`，近期重画版）

`assets/doloris.png`（648×576，6 列 8 行，第 1 行为待机）**面具之外的进步明显**（白金发色已改对，第 5 行挥吉他、第 6–7 行伸手歌唱已有舞台感），但**面具本身仍然画错**：

1. **形状画成了对称硬壳眼罩**：第 1 行待机与第 6–8 行正面偏转帧里，面具画成一只**横跨双眼、几乎完全左右对称的规整椭圆/蝙蝠形眼罩**（像佐罗式多米诺硬面罩），额头和鼻梁边缘圆钝死板，完全没有**轻盈镂空的蕾丝轮廓**和**不对称延伸感**。
2. **左右遮盖范围错误**：没有体现「**角色自身左侧脸部覆盖更多、向下延伸至面颊**」的不对称结构，两眼外侧基本是对称包边。
3. **颜色泛紫、不像纯黑蕾丝**：眼罩边缘和阴影明显偏**深紫色 / 灰紫色**（在待机帧尤其显眼），缺乏**纯黑色蕾丝**与白金发色之间锐利、脆弱又诡美的反差。
4. **花纹与装饰全无**：受像素简化与硬壳轮廓影响，看不出任何蕾丝花边透肤感或**万寿菊/金盏花**的花型暗示。
5. **（顺带问题，影响气质与还原）**：第 5 行挥吉他时吉他剪影偏粗钝厚重；第 7 行高举手臂歌唱时部分帧嘴型张得略显夸张僵硬；裙摆偏泛紫粉白，官方的**红内衬 + 米白镂空领 + 黑色及膝短裤与金滚边**辨识度偏弱。

### ③ 气质画法要点

- **核心性格依据**：日常温柔体贴、清纯随和，同时对丰川祥子抱有极深依恋与执念；舞台上化身 Doloris（「悲伤」）时爆发力极强，以如梦似幻又带痛楚的歌声承载暗黑美学（来源：`https://moegirl.org.cn/`、`https://bandori.fandom.com/wiki/Misumi_Uika`）。
- **姿态与站姿**：**微仰头、重心轻盈但略带倾斜的「献祭/歌唱者」站姿**——双肩放松微微打开，一脚微前点地，不要像战士一样站军姿，也不要过度挺胸耍酷。参考 `本机官方立绘 img_uika_2.png` 的纤细柔和比例。
- **神情（眼神、嘴角）**：**温柔表面下藏着偏执与忧伤的视线**——淡紫色双眸半垂或略抬凝视（带着「目光追随某个人」的专注与脆弱），**嘴角轻抿或微启如吟唱**，千万不要画成呆滞瞪眼或粗豪吼叫；即使在受击/歌唱动作里也要保留**美而易碎的悲剧感**。
- **气场（第一印象）**：**月光下的悲歌圣女 / 带着痛楚的华丽共犯**——第一眼觉得她柔软、发光、令人怜惜，第二眼感到她眸色与微笑背后有沉甸甸的执念。
- **手势小动作**：强烈建议化用 `本机官方立绘 img_uika_2.png` 的招牌动作——**一只手轻轻虚掩半边脸/眼侧（似遮掩又似抚摸假面）**，或歌唱时一手轻抚胸口金宝石、一手向斜上方优雅伸展（似抓星光又似追逐祥子）。
- **乐器拿法**：**黑色偏移双缺角 7 弦电吉他（Schecter AR 型，配黑色琴头）**。斜背在身前时贴合腰身、琴颈略斜向上；弹唱动作优雅利落，**避免第 5 行那种「把吉他当大铁锤抡起来」的粗暴感**（若保留战斗攻击帧，可改为挥扫声波/星光弧线或大幅度潇洒扫弦）。
- **色彩与光感要点**：以**白金发 + 纯黑蕾丝面具 + 淡紫眼瞳**形成高对比核心视觉；衣服黑面红里配米白蕾丝和少量冷金高光，整体光感像**冷月光/聚光灯打在白金发梢**，阴影克制干净，**不要整体泛成廉价粉紫色**。

### ④ 英文提示词短句

1. `wearing an asymmetrical black lace masquerade half-mask with marigold flower lace patterns covering the upper face and extending lower on her left cheek (viewer's right), both lavender eyes and mouth clearly visible, delicate pierced lace edges instead of a solid hard mask`
2. `gentle yet melancholic stage vocalist aura, platinum blonde hair glowing under cool spotlight, softly poised posture with one hand delicately hovering near her masked cheek, yearning gaze and slightly parted singing lips, holding a sleek black 7-string electric guitar gracefully`

---

## 2. 若叶睦 / Mortis（Wakaba Mutsumi）

### ① 官方面具特征（带来源）

- **形状**：**全团遮盖面积最大的蕾丝面具**，几乎覆盖整张脸（额、颊、鼻、口均在蕾丝之下），塑造出强烈的「被彻底藏起来的人偶」感。
  - 来源：`https://namu.wiki/`（若叶睦/Mortis 条目，引述监督访谈：“*얼굴 전체 중 왼쪽 눈을 제외하고 전부 가린 형태*”，并说明此乃祥子最想隐藏睦的意图）；`https://bandori.miraheze.org/wiki/Wakaba_Mutsumi`（“*a lace mask that covers the entirety of her face*”）。
- **开孔（露出部位）**：**遮盖右眼、鼻子、嘴巴与双颊，仅露出角色自身的左眼**（正面看为**画面右侧的那只眼**）。
  - **【来源表述分歧说明】**：`bandori.miraheze.org` 早期词条简写为 “*minus her eyes*”（复数，笼统写「除双眼外」），但韩文维基（`namu.wiki`）引述监督访谈及中文考据社区均确认动画实际为**仅露左眼、遮右眼与口鼻**。**本参考以「仅露左眼」为准**，并同步列入文末「未查证项」建议画手用动画截图二次确认。
- **颜色**：蕾丝基底（通常表现为**黑色蕾丝**）；花纹是否有其他着色：**未查证**（Miraheze 词条仅写 `lace mask`，未显式注明色名，但官方周边及动画画面视觉均为黑色蕾丝基底）。
  - 来源：`https://bandori.miraheze.org/wiki/Wakaba_Mutsumi`；`https://anime.bang-dream.com/avemujica/character/mutsumi/`（角色官方页网址）。
- **装饰（花纹、蕾丝、花朵纹样）**：蕾丝质感，花朵纹样为**菊花（chrysanthemums）**，呼应「死亡（Death）」意象。菊花具体排布位置、是否立体刺绣/透肤镂空：**未查证**。
  - 来源：`https://bandori.miraheze.org/wiki/Wakaba_Mutsumi`（“*The flowers depicted on her mask are chrysanthemums*”）。注：萌娘百科检索摘要曾出现「雏菊」一词，与英文 Wiki 的 `chrysanthemums`（菊花）存在译名差异（详见未查证项）。
- **戴的位置与不对称性**：**极度不对称（单眼开孔）**——整张脸几乎紧贴式被蕾丝包裹，**只为角色自身左眼留出开孔**。
- **本机官图补充核实（非面具部分）**：
  - `本机官方立绘 img_mutsumi_2.png`（无面具舞台装）：**灰浅绿色（鼠尾草浅绿）及肩直发 + 齐刘海**，**金瞳**（下垂睡意眼型，Mortis 人格时官方 Wiki 记载瞳孔通常画得更小），双耳有暗红黑菱形垂坠耳环；**深红色贝雷帽**；**黑色短披肩配红色宽翻领**（前襟金扣绊带、下摆金纹）+ 黑色褶边拉夫领 + 米白褶边领巾（中央**暗绿宝石**）；**半透明奶油米色灯笼长袖 + 黑色长袖口**；**开口黑色外裙（两侧整排金圆扣）+ 深酒红丝绒短裤（两侧金扣、米白裤脚边）**；炭黑连裤袜 + **脚踝黑色褶边短袜口**（并非明显蝴蝶结丝带）+ **暗红色玛丽珍鞋**。

### ② 现有小人错在哪（`assets/mortis.png`，近期重画版）

`assets/mortis.png`（648×576，6 列 8 行，第 1 行为待机）是三人中**面具错误最致命的一张**：

1. **面具类型完全画反（灾难级错误）**：小人画成了一只**黑色/暗紫褐色的口鼻口罩**，**遮住了鼻子和下半张脸，却把双眼完整裸露出来**！这实际上画成了队友 **Timoris（八幡海铃）** 的口罩款式，与 Mortis 恰好颠倒。
2. **开孔与遮盖范围彻底错误**：官方 Mortis 是**几乎全脸覆盖、仅露左眼**（右眼、鼻、嘴全部遮住）；小人不仅露出了两只眼睛，还把口鼻遮成一块死板的布罩，**完全丧失「仅露一只眼」的恐怖人偶辨识度**。
3. **颜色偏暗紫褐、与服饰糊成一团**：口罩颜色呈深紫褐/酒红黑，与贝雷帽、大衣暗影混在一起，看不出**黑色蕾丝**质地，更没有任何**菊花纹样**和蕾丝透肤层次。
4. **（顺带问题，主人已决定改方向）**：现小人第 1–6 行全程抱着/挥舞紫粉色小吉他，第 5–6 行甚至像抡锤一样砸吉他；**主人已决定重画方向：Mortis 不弹吉他，改为「站台撑场」**（详见 ③）。此外第 7 行第 5 格贝雷帽直接飞离头顶显得滑稽，整体站姿偏敦实，不够纤细诡谲。

### ③ 气质画法要点

- **核心性格依据**：本体若叶睦沉默寡言、表情极少（三无）、内向却笨拙地关心他人，长期被迫「扮演角色」；而 **Mortis** 是她在重压下解离出的防御性人格，**与本体相反——更外向、健谈、情绪张扬且极具舞台表现力**，以「拯救者」自居支撑着整个舞台（来源：`https://bandori.miraheze.org/wiki/Wakaba_Mutsumi`、`https://moegirl.org.cn/`、`https://bang-dream.com/`）。
- **方向（主人已定）**：**Mortis 不弹吉他，改为「站台撑场」**——把她画成舞台上如「人偶剧场主持/诡丽人偶」般气场拉满的视觉焦点！
- **姿态与站姿**：**可融入「静止人偶感」与「骤然活化的剧场感」反差**——
  - 待机：双腿微并或轻微错步（参考 `本机官方立绘 img_mutsumi_2.png` 的纤细拘谨比例），但头部微歪约 5°–10°、肩线舒展从容，自带「提线木偶突然抬眼盯住你」的不寒而栗感。
  - **关键朝向**：待机与招牌帧采用**正面或 3/4 微偏角度**，让**仅露的那只金色左眼**正对玩家！
  - 演出/动作帧：可做提裙屈膝礼、单手虚抓空气如操纵看不见的丝线、双臂张开迎接掌声、突然偏头微笑等极具戏剧张力的**撑场动作**。
- **神情（眼神、嘴角）**：由于嘴部被全脸蕾丝面具遮盖，**所有神情都压在「仅露的那一只金色左眼」和头部倾斜角度里！** 瞳孔画得略小、高光冰冷锐利（保留 Mortis 的微疯狂/玩味感与睦的睡意感交界）；绝不能画成普通萌系圆大眼。
- **气场（第一印象）**：**精致而令人毛骨悚然的活体瓷偶 / 笑着撑起整座剧场的幽灵**——身材是全团最娇小（153 cm），存在感却诡异地压得住台面。
- **手势小动作**：一只手**轻按胸口暗绿宝石/米白领巾**（化用 `img_mutsumi_2.png` 的安静起手），另一手垂落轻勾手指；或双指轻捏面具边缘、提裙角行优雅的哥特人偶屈膝礼、轻拍双手鼓掌、手指微张仿佛在操控丝线。
- **乐器拿法**：**不持吉他**（主人已决定 Mortis 站台撑场，省去原吉他挥击动作；可将原攻击/技能动作全部转为剧场式施法/木偶丝线/优雅挥袖等表演动作）。
- **色彩与光感要点**：**灰浅绿发色 + 暗红贝雷帽 + 黑红白金轻盈层叠衣装**，面部突出**「全脸黑蕾丝阴影里唯一一颗发微光的冷金左瞳」**！袖子务必画成**半透明奶油米色纱感**，裙下是**深红短裤 + 炭黑袜 + 红玛丽珍鞋**，不要像旧小人那样糊成一身厚重紫褐大衣。

### ④ 英文提示词短句

1. `wearing an extensive asymmetrical black lace masquerade mask decorated with chrysanthemum motifs that covers almost her entire face including her right eye, nose, cheeks, and mouth, leaving ONLY her left gold eye visible, slightly smaller eerie gold pupil gleaming through the single cutout`
2. `petite 153cm gothic living-doll stage presence, tilted head, theatrical commanding poise without a guitar, performing dramatic stage gestures (curtsy / imaginary puppet strings / hand lightly touching her chest jabot), translucent beige puff sleeves and red beret, uncanny captivating aura under moody spotlight`

---

## 3. 丰川祥子 / Oblivionis（Togawa Sakiko）

### ① 官方面具特征（带来源）

- **形状**：**不对称的上半脸假面舞会眼罩式（Colombina 系）面具**，覆盖眉眼周围及上部面颊；与 Doloris 形成左右镜像。
  - 来源：`https://bandori.miraheze.org/wiki/Togawa_Sakiko`（“*asymmetrical black lace mask that covers most of the upper area of her face minus her eyes*”）。
- **开孔（露出部位）**：**双眼完整露出**，**鼻子下部与嘴巴完整露出**。
  - 来源：`https://bandori.miraheze.org/wiki/Togawa_Sakiko`。
- **颜色**：**黑色蕾丝基底**（`black lace mask`）。花纹是否另有金/银/蓝/灰刺绣或局部挑色：**未查证**（非官方周边/涂装帖中曾出现右侧灰调阴影处理，但官方文字设定仅注明 `black lace mask`，请对照官方动画/商品图核实）。
  - 来源：`https://bandori.miraheze.org/wiki/Togawa_Sakiko`。
- **装饰（花纹、蕾丝、花朵纹样）**：蕾丝质感，花朵纹样为**唐菖蒲 / 剑兰（gladioli / gladiolus）**，花语对应「忘却（Oblivion）」。蕾丝具体尖角/花瓣走向及是否有水钻珠链：**未查证**。
  - 来源：`https://bandori.miraheze.org/wiki/Togawa_Sakiko`；`https://moegirl.org.cn/`（丰川祥子条目检索摘要确认花纹为唐菖蒲/剑兰、花语「忘却」）；`https://anime.bang-dream.com/avemujica/character/sakiko/`（角色官方页网址）。
- **戴的位置与不对称性**：**不对称，偏遮角色自身右侧脸部**（正面面对她时为**画面左侧**），与初华 Doloris 偏遮左侧形成镜像对比。
  - 来源：`https://bandori.miraheze.org/wiki/Togawa_Sakiko`（原文：“*her mask covers the right side of her face compared to Uika's mask covering her left side*”）。
- **本机官图补充核实（非面具部分，补正老文档多处漏记）**：
  - `本机官方立绘 img_sakiko_2.png`（无面具舞台装）：**冷调浅蓝长发**（背侧阴影偏冷蓝紫），两侧用**黑色丝带蝴蝶结**半扎双马尾（证实老文档未查证项：丝带为**黑色**！）；**金色瞳孔**微上挑、薄眉微蹙、嘴角略向下抿；**黑色波点/蕾丝半透明短手套（腕部黑色荷叶边褶皱）**（证实老文档未查证项：**有手套**！）；深酒红短泡泡袖立领上衣 + **黑色多层领巾（black jabot）镶嵌蔚蓝宝石**；**黑棕拼色系带束腰封**（腰侧棕色皮带、**背后有黑色大蝴蝶结**）；红/黑/米白前短后长多层哥特裙（外层黑裙摆带金色细枝花纹 + 黑半透明薄纱层 + 米白百褶内衬）；炭黑连裤袜 + **过脚踝黑色前系带高跟短靴（鞋头为明显的金色/香槟金拼色圆头！）**。

### ② 现有小人错在哪（`assets/oblivionis.png`，旧图）

`assets/oblivionis.png`（648×576，6 列 8 行，第 1 行为待机）是三人中最旧的精灵，**面具与气质都严重落后**：

1. **颜色严重画错，不像黑色蕾丝**：面具整体画成**棕褐色 / 深咖啡金色的厚重半面罩**（近乎皮革或脏褐硬壳），与她浅蓝发色和酒红黑裙子完全脱节，**完全看不出「黑色蕾丝」的冷峻华丽质感**。
2. **形状笨重浑浊，缺不对称蕾丝边缘**：因为角色几乎全程朝右站立，靠近镜头的是她的右侧脸，面具虽大体盖在右半脸/额眼区，却糊成**一整块圆厚贴额的棕黑弧形硬罩**，边缘粗糙无镂空；在部分动画帧（如第 4 行第 1 格受击闭眼、第 7 行第 3–5 格张臂闭眼）里，面具要么缩成模糊棕斑、要么变成横跨双眼上方的厚眼罩带，**完全没有优雅的不对称延伸与剑兰（唐菖蒲）纹样**。
3. **眼部开孔偏闷、金瞳辨识度低**：旧图眼眶周围棕黑描边太厚太脏，导致祥子极具侵略性的**金色眼眸**在阴影里发浑、不够通透锐利。
4. **（顺带问题，气质与细节）**：第 1 行待机双手叉腰/握拳站在原地，**完全没有官方立绘那种支配全场的大小姐压迫感**；头身比偏老式 Q 版短圆；**完全没有双键盘（Roland FANTOM-08 & V-Combo VR-730）**；胸前黑领巾与蔚蓝宝石太小不醒目；裙子偏脏卡其黄配褐黑，缺清冷的**红 / 黑 / 米白**贵族对比；靴子金色鞋头细节弱。

### ③ 气质画法要点

- **核心性格依据**：前期（「白祥」）优雅纯真、名门千金；经历家庭变故后（「黑祥」）变得冷硬紧绷、强装坚强并独自背负全团命运，以 Oblivionis（「忘却」）之姿统筹全局，支配欲强却暗藏脆弱与悲伤（来源：`https://moegirl.org.cn/`、`https://bandori.miraheze.org/wiki/Togawa_Sakiko`）。
- **姿态与站姿**：**「宣告者 / 舞台女帝」站姿**——脊背笔直如钢、下巴微抬俯视前方，双脚优雅前后交叉或一手后背一手向前（直接参考 `本机官方立绘 img_sakiko_2.png` 的剧场指挥感！）；绝不能画成老版那样普通的双脚平行叉腰站桩。
- **神情（眼神、嘴角）**：**锐利高傲却暗藏隐忍的悲剧感**——金色双眸微上挑、眼神笃定且具压迫感（直视前方或微微斜睨），**嘴角轻抿或略微下撇（自带不容置疑的冷艳大小姐气场）**；闭眼/高潮帧可露出「背负一切、沉醉于自己编织的箱庭剧场」的虔诚与凄美。
- **气场（第一印象）**：**落难却绝不低头的哥特女王 / 执掌命运丝线的年轻支配者**——全团最冷静锋利、最像贵族幕后主使的那一位。
- **手势小动作**：招牌动作参考 `本机官方立绘 img_sakiko_2.png`——**戴黑色蕾丝短手套的右手向前笔直伸出、五指微张作宣告/邀约/指挥状**，左手优雅向侧后方微微打开；第 5–7 行动作可做挥臂指挥、优雅按胸鞠躬宣告、展开双臂拥抱舞台（「欢迎来到 Ave Mujica 的世界」）。
- **乐器拿法**：**双键盘配置（Roland FANTOM-08 88 键 + V-Combo VR-730，黑色机身）**。若像素小人需要自由跑动不常驻搬键盘，建议保持**优雅指挥/宣告的徒手演出**（佩戴标志性**黑蕾丝荷叶边短手套**），并在**特定技能/待机/演出帧**召唤或浮现冷色调琴键光影/舞台键盘剪影，既符合游戏动作流畅度，又不失键盘手兼队长身份。
- **色彩与光感要点**：**冷调浅蓝发（配纯黑双马尾丝带）+ 纯黑蕾丝面具 + 通透冷金瞳孔 + 蔚蓝领巾宝石**作为上半身冷冽焦点；下半身用**深酒红泡泡袖、黑棕拼色束腰、米白百褶内衬、黑靴金鞋头**拉出宫廷层次。光感偏向**锐利的冷蓝白顶光 + 边缘暖金反光**，坚决洗掉旧图那种发闷的脏褐土黄色调。

### ④ 英文提示词短句

1. `wearing an asymmetrical black lace masquerade half-mask with gladiolus flower lace patterns covering the upper face and extending lower on her right cheek (viewer's left), both sharp gold eyes and mouth clearly visible, crisp pure black lace with delicate filigree cutouts (NO brown leather mask)`
2. `regal tragic gothic mastermind aura, straight proud posture with chin slightly raised, right arm extended forward gracefully in a commanding theatrical gesture, wearing black sheer polka-dot lace wrist-ruffled gloves, long light pastel blue hair tied with black ribbons, azure gem on black jabot, sharp cold lighting highlighting her proud downturned lips and piercing gold eyes`

---

## 4. 未查证项清单

以下内容经联网检索与本机立绘核对后仍无法 100% 确认，画手在最终定稿前请自行打开官方动画截图、MV 或官方商品页目测确认（**本文档不编造**）：

1. **三张面具的官方直视细节**：本机 `img_uika_2.png`、`img_mutsumi_2.png`、`img_sakiko_2.png` 均为**无面具**立绘，无法从本机官图直接核验面具几何轮廓。建议在浏览器查看以下官方入口核对带面具画面：
   - TV 动画官网：`https://anime.bang-dream.com/avemujica/`（及角色页 `/character/uika/`、`/character/mutsumi/`、`/character/sakiko/`）
   - Bushiroad 官方商品「BanG Dream! マスカレードマスク Ave Mujica」系列页（`https://bushiroad-creative.com/` / `https://bushiroad-store.com/`，检索 `マスカレードマスク Ave Mujica`）
   - Good Smile Company 黏土人（`ねんどろいど オブリビオニス`、`ねんどろいど ドロリス` 等含面具零件，可参考官图：`https://www.goodsmile.com/`）
   - BanG Dream! Fandom 图库：`https://bandori.fandom.com/wiki/Misumi_Uika/Gallery`、`https://bandori.fandom.com/wiki/Wakaba_Mutsumi/Gallery`、`https://bandori.fandom.com/wiki/Togawa_Sakiko/Gallery`
2. **面具花朵纹样的具体颜色与工艺**：三人的万寿菊、菊花、唐菖蒲纹样在面具上是**纯黑同色蕾丝浮雕/镂空**，还是掺有**金/银/暗红/彩色刺绣线**，以及是否嵌有水钻、细链或金属包边——**未查证**。
3. **Doloris 与 Oblivionis 的精确几何边界**：已知前者偏遮自身左侧、后者偏遮自身右侧且双眼露出；但面具边缘具体是尖羽状/花瓣状/卷草状、向下延伸至颧骨的精确长度、鼻梁处是否断开或镂空、以及是否有额饰——**未查证**。
4. **Mortis 面具的「开孔表述冲突」与「花朵译名差异」**：
   - 开孔：`namu.wiki`（引述监督访谈）与中文考据明确写**仅露左眼、遮右眼与口鼻**，但 `bandori.miraheze.org` 词条简写为 `minus her eyes`（复数）；且面具下缘精确截止位置（包过下巴还是垂至唇下）与蕾丝底色纯文字记载（Miraheze 仅写 `lace mask` 未显式写 `black`）——需对照动画画面最终核验。
   - 花朵译名：`bandori.miraheze.org` 写作 `chrysanthemums`（菊花），萌娘百科检索摘要曾出现「雏菊」一词；因「菊花」更契合拉丁语 `Mortis`（死亡/悼念）意象且英文 Wiki 明确为 `chrysanthemums`，建议按菊花绘制，但仍注此差异以供核实。
5. **面具固定方式**：三人面具背后是黑色松紧带、系带丝带、耳挂还是直接贴合固定——**未查证**。
6. **不同时期版本差异**：动画 3DCG 舞台面具与现实乐队 0th～7th LIVE / 官方周边「マスカレードマスク」vol.1–vol.3 实体面具之间是否存在细微版型差异——**未查证**。
7. **乐器细节补充**：Doloris 黑色 7 弦吉他配用的舞台背带样式与颜色——**未查证**。
8. **参考页面说明**：萌娘百科（`zh.moegirl.org.cn`）与 `namu.wiki` 的具体段落本次通过搜索引擎摘要核验，未能逐段打开全文逐字比对（其中涉及特定动画集数表情帧号/时间戳亦未查证）。
