"""Write mujica_prompts.html: frame-by-frame sprite prompts for the redesigned Mujica (假面之王), three phases.
Usage: python3 tools/mujica_prompts.py   (writes ../mujica_prompts.html next to art_prompts.html)
"""
import html, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(os.path.dirname(HERE), 'mujica_prompts.html')
CSS = re.search(r'STYLE = """(.*?)"""', open(os.path.join(HERE, 'music_prompts.py'), encoding='utf-8').read(), re.S).group(1)
e = html.escape

STYLE = ("Pixel art game boss sprite sheet in crisp, highly detailed 16-bit style: hard pixel edges, no anti-aliasing, no blur, no smooth gradients, "
         "limited palette of about 40 colors, clean 1-pixel dark outline (#120c10), cel shading with 2 to 4 tones per material. Theme: gothic Victorian "
         "masquerade theatre; palette anchored on black #0b080d, deep wine red #9b1b30, antique gold #c9a45c, bone white #ece2d2 and tarnished silver #9aa0a8. "
         "Background: flat solid pure magenta #FF00FF everywhere outside the subject, no floor, no cast shadow, no gradient. "
         "No text, no letters, no numbers, no watermark, no signature, no grid lines, no border.")
NEG = ("blurry, anti-aliasing, smooth shading, painterly, 3d render, photo, realistic, gradient background, white background, transparent checkerboard, "
       "floor, scenery, text, letters, watermark, signature, grid lines, labels, frame numbers, cropped, cut off, cell overflow, inconsistent character, "
       "costume changes between frames, different scale between frames, cute, chibi, isometric, top-down view, extra heads, human hands, flesh hands, "
       "glowing particles, magic effects, projectiles, motion blur, speed lines")
GRID = lambda c, r, px: (f"Exact grid of {c} columns by {r} rows of equal square cells, {px}x{px} pixels each (whole sheet {c*px}x{r*px} pixels, "
                         f"or an exact integer upscale). Side view in three-quarter profile: the boss faces RIGHT in every frame. Same character, scale and "
                         f"lighting in every frame; centered horizontally in each cell; the lowest point of the body rests on the same baseline 10 pixels above "
                         f"the cell bottom. Nothing crosses a cell edge. Each row is one animation read left to right; unused cells stay empty magenta. "
                         f"Draw only the character and what it holds: no visual effects, no projectiles, no glow, no motion lines (the game adds those).")

# the five masks of the band (the same five the old Mujica was made of)
MASK5 = ("five black-and-silver lace masks: a sequined cat-eye mask with pointed upswept corners, a tall crescent mask with a single eye hole, "
         "a lace mouth half-mask with silver floral patterns, a small cat-ear mask, and a fine filigree eye mask")
HAND = ("huge skeletal demon hands, much larger than a human hand: long bones stained black with bone-white highlights at the knuckles, "
        "long curved blood-red claws, heavy gold rings on the bony fingers, silver chains wrapped around the wrists, the sleeves ending in torn black lace")
P1 = ("THE MASK KING, phase 1, \"the Crowned King\": a tall, thin, regal figure (elongated, about 3.5 heads tall, imposing, NOT chibi), floating a little "
      "above the ground with no visible legs. A long black velvet royal robe with deep crimson lining and gold embroidery flows down into a tattered hem; "
      "a crimson mantle with an ermine trim on the shoulders; a high stiff black lace ruff collar. The face is a smooth bone-white porcelain full-face "
      "mask with a thin painted smile and fine gold kintsugi crack lines; behind it there is only darkness. A golden crown whose five points are "
      f"{MASK5}. The hands are {HAND}. Its right hand holds a tall golden scepter topped with a ruby and a tiny mask, used like a conductor's baton.")
P2 = ("THE MASK KING, phase 2, \"the King of a Thousand Faces\": the same tall figure, now hunched and predatory. The crown is broken into a cracked "
      "half-ring of gold with two of its masks missing. The porcelain face mask is split from brow to chin and dozens of small masks churn inside the "
      "head and body like a whirlpool. The royal robe is torn into long ribbon-like strips; the chest is an open cage of black ribs with masks swirling "
      f"inside. Two extra skeletal arms have burst out of its back, so it has FOUR {HAND}; broken chains dangle from the wrists. No scepter.")
P3 = ("THE MASK KING, phase 3, \"the Faceless King\": every mask is gone. Where the face was there is a smooth hollow oval of pure black void with a thin "
      "jagged bone-white rim, like the broken edge of a mask. The body is now a giant marionette: a gaunt black silhouette with cracked porcelain ball "
      "joints at the shoulders, elbows and waist, hanging from taut silver puppet strings that run up to a floating golden cross-shaped marionette control "
      "bar just above its head (the bar is part of the sprite and stays inside the cell). Its cloak has become a heavy torn crimson theatre curtain with "
      "gold fringe and tassels, draped over the shoulders and trailing like a train. Its forearms end in stumps of snapped chain: its two giant skeletal "
      "hands have come off and fight on their own (they are drawn on a separate sheet; do NOT draw them here).")
P3H = ("ONE of the two giant detached skeletal demon hands of THE MASK KING, phase 3: larger than a man, cracked black bone with bone-white knuckles, "
       "long curved blood-red claws, two heavy gold rings, a snapped silver chain and a strip of torn crimson curtain cloth hanging from the wrist; "
       "it floats on its own with no arm attached.")

# id, title, grid (cols, rows, px), --ar, priority, what (zh), rows [(label, zh)], subject, rows (en)
SHEETS = [
 ('D0', '设计稿 · 三阶段立绘', (3, 2, 320), '3:2', '先做', '先生成这一张，定下三个阶段的样子。之后每一张都上传它作参考，保证每帧是同一个角色。上排三个阶段全身，下排是对应阶段的骨手特写。',
  [('第1行', '一阶段全身 · 二阶段全身 · 三阶段全身（都面朝右，四分之三侧面）'), ('第2行', '一阶段骨手握权杖 · 二阶段四只骨手 · 三阶段脱离的巨大骨手')],
  "Character design reference sheet of one boss in three phases.",
  [f"Row 1, cell 1 — full body of {P1}", f"Row 1, cell 2 — full body of {P2}", f"Row 1, cell 3 — full body of {P3}",
   "Row 2, cell 1 — close-up of the phase 1 skeletal demon hand gripping the golden scepter.",
   "Row 2, cell 2 — close-up of the phase 2 four skeletal hands, claws spread.",
   "Row 2, cell 3 — close-up of one detached giant phase 3 skeletal hand, palm open, snapped chain hanging from the wrist."],
  "In the design sheet the cells may be posed freely, but each figure must face right and fit inside its cell."),

 ('P1-A', '一阶段 · 基础动作', (4, 4, 256), '1:1', '必需', '一阶段「戴冠之王」。身高约占格子 70%。面具换脸只画这一行；其余帧一律画默认的笑面，笑面 / 泣面 / 空白面在游戏里叠加（见 PX 张）。',
  [('第1行', '漂浮待机 4 帧：长袍下摆和披风飘动，整体上下轻浮，骨手手指缓慢屈伸'), ('第2行', '滑行 4 帧：身体前倾、下摆向后拖，像在舞台上无声地滑过去'),
   ('第3行', '受击 2 帧（向后一仰、王冠一歪）+ 暴怒 2 帧（披风张开、双手举起）'), ('第4行', '换脸 4 帧：骨手抬起遮住脸 → 手掌移开时面具已换成另一张 → 手放下')],
  P1, ["Row 1 — IDLE FLOAT, 4 frames: the robe hem and mantle sway, the whole figure bobs gently, the skeletal fingers slowly curl and uncurl around the scepter.",
       "Row 2 — GLIDE, 4 frames: leaning forward, the robe trailing back, gliding silently across a stage.",
       "Row 3 — HURT, 2 frames: recoils backward, the crown knocked askew; then ENRAGED, 2 frames: the mantle flares open and both claws rise high.",
       "Row 4 — MASK CHANGE, 4 frames: the free skeletal hand rises and covers the face; the hand slides away revealing the same face mask now painted with black tears; the hand lowers; back to the idle pose."], ''),

 ('P1-B', '一阶段 · 战斗', (4, 4, 256), '1:1', '必需', '一阶段的普通攻击：优雅、慢、带指挥感。掷出的面具本身画在 PX 张，这里只画投掷动作。',
  [('第1行', '权杖连击 4 帧：权杖后举 → 向前直刺 → 回旋横挥 → 收回'), ('第2行', '骨爪横扫 4 帧：空手骨爪后拉 → 大弧线横扫 → 爪尖拖过 → 收回'),
   ('第3行', '掷面具 4 帧：从王冠上摘下一张面具 → 手腕一翻 → 甩出 → 收回'), ('第4行', '指挥召唤 4 帧：举起权杖像指挥家起拍 → 停在高处 → 猛地落下 → 定格')],
  P1, ["Row 1 — SCEPTER COMBO, 4 frames: scepter drawn back, a straight thrust forward, a spinning horizontal sweep, recovery.",
       "Row 2 — CLAW SWIPE, 4 frames: the free skeletal hand pulls back, a wide horizontal arc, the red claws trailing through, recovery.",
       "Row 3 — MASK THROW, 4 frames: plucks one small mask off the crown, flicks the wrist back, hurls it forward with the arm fully extended (the mask leaves the hand: draw the hand empty in the last frames), recovery.",
       "Row 4 — CONDUCT, 4 frames: raises the scepter like a conductor's upbeat, holds it high, brings it down sharply, freezes in a dramatic pose."], ''),

 ('P1-C', '一阶段 · 技能', (4, 3, 256), '4:3', '必需', '一阶段的三个技能。',
  [('第1行', '「假面舞会」4 帧：双臂张开、王冠上的五张面具浮起离开王冠（面具画出来）、在身旁排成一圈、双手合拢'),
   ('第2行', '「王之谕令」4 帧：权杖高举 → 杖尖重重点地 → 骨手按在地面 → 起身'),
   ('第3行', '「谢幕礼」4 帧：一手按胸、一手外展深深鞠躬（反击架势）→ 保持 → 猛然抬头 → 骨爪前抓')],
  P1, ["Row 1 — SKILL \"MASQUERADE\", 4 frames: spreads both arms wide; the five lace masks lift off the crown and float out; they hang in a ring around the figure; the claws close together in front of the chest (draw the five floating masks, nothing else).",
       "Row 2 — SKILL \"ROYAL DECREE\", 4 frames: scepter raised overhead, its tip struck down hard on the ground, the free skeletal hand pressed flat on the ground beside it, rising again.",
       "Row 3 — SKILL \"CURTAIN CALL\", 4 frames: a deep theatrical bow with one claw on the chest and the other arm swept out (a counter stance), holding the bow, snapping upright, lunging forward with the claws."], ''),

 ('T1', '一 → 二阶段 · 变身', (4, 2, 256), '2:1', '必需', '血量降到 66% 时播放。第一帧是一阶段，最后一帧是二阶段；中间逐步变化，身高从格子的 70% 长到 85%。',
  [('第1行', '王冠裂开 → 笑面从中间裂成两半 → 小面具从裂缝里涌出 → 长袍撕裂成条'), ('第2行', '背后撑破、第二对骨臂伸出 → 四只手张开 → 弓身 → 二阶段待机姿势')],
  f"A transformation sequence of one boss, from phase 1 to phase 2. Phase 1: {P1} Phase 2: {P2}",
  ["Row 1 — 4 frames: the phase 1 king clutches its head; the crown cracks and two of its masks fall off; the porcelain face splits from brow to chin and small masks spill out of the crack; the royal robe tears into long strips.",
   "Row 2 — 4 frames: the back bursts open and a second pair of skeletal demon arms unfolds; all four claws spread wide; it hunches forward, growing taller; it settles into the phase 2 idle pose.",
   "The figure grows from about 70% to about 85% of the cell height over the sequence."], ''),

 ('P2-A', '二阶段 · 基础动作', (4, 4, 256), '1:1', '必需', '二阶段「千面之王」。身高约占格子 85%，四只骨手。动作比一阶段快、更像野兽。',
  [('第1行', '待机 4 帧：弓身、四只手交替抽动，胸腔里的面具在旋转'), ('第2行', '疾行 4 帧：四只手撑地像蜘蛛一样爬行'),
   ('第3行', '受击 2 帧 + 暴怒 2 帧（四只手同时张开、身体后仰）'), ('第4行', '换形 4 帧：脸上的裂缝张开 → 一张新面具从里面浮上来盖住脸 → 定型（用 Doloris 的猫眼面具演示）')],
  P2, ["Row 1 — IDLE, 4 frames: hunched, the four claws twitching in turn, the masks churning inside the rib cage.",
       "Row 2 — SCUTTLE, 4 frames: running fast on all four skeletal hands like a giant spider, the torn robe strips flying back.",
       "Row 3 — HURT, 2 frames: jolts back; then ENRAGED, 2 frames: rears up with all four claws thrown wide.",
       "Row 4 — FACE SHIFT, 4 frames: the crack in the face gapes open, a sequined cat-eye lace mask rises out of the churning masks, covers the split face, and locks into place."], ''),

 ('P2-B', '二阶段 · 战斗', (4, 4, 256), '1:1', '必需', '二阶段的普通攻击：快速连打、抓取、冲撞。',
  [('第1行', '四爪连击 4 帧：四只手轮流前抓'), ('第2行', '抓投 4 帧：两只手前伸抓住 → 举起 → 回身 → 甩出（手里不画人，空抓）'),
   ('第3行', '冲撞 4 帧：压低身体蓄力 → 四手推地冲出 → 撞击姿势 → 刹停'), ('第4行', '面具乱射 4 帧：胸腔张开 → 前倾 → 面具从胸口喷出的姿势 → 合拢')],
  P2, ["Row 1 — FOUR-CLAW COMBO, 4 frames: the four skeletal hands strike forward one after another.",
       "Row 2 — GRAB AND THROW, 4 frames: two hands lunge forward and close on empty air, lift high, it twists around, flings forward (the hands are empty).",
       "Row 3 — CHARGE, 4 frames: crouches low, shoves off with all four hands, a full-body ramming pose, skids to a stop.",
       "Row 4 — MASK BARRAGE, 4 frames: the rib cage opens wide, it leans forward, a pose of masks bursting out of the chest (draw only the open chest), the ribs close."], ''),

 ('P2-C', '二阶段 · 拟态（换形战斗）', (4, 5, 256), '4:5', '必需', '二阶段的核心：每隔几秒换一张乐队成员的面具，同时用骨头变出对应的乐器，模仿她的战斗方式。每一行是一种形态，第一帧是换上面具的样子。',
  [('第1行', '悲伤之面（Doloris）：骨头吉他抡砸 4 帧'), ('第2行', '死之面（Mortis）：十指拉出提线、像操纵木偶一样拉扯 4 帧'),
   ('第3行', '恐惧之面（Timoris）：骨头贝斯竖在身前当盾、格挡后反推 4 帧'), ('第4行', '爱之面（Amoris）：四只手当鼓槌连敲地面 4 帧'),
   ('第5行', '忘却之面（Oblivionis）：在骨头琴键上弹下重和弦、荆棘玫瑰从指间长出 4 帧')],
  P2, ["Row 1 — MIMIC SORROW, 4 frames: wearing the sequined cat-eye lace mask; two hands grow a guitar made of black bone and gold strings; wind-up; swings the bone guitar down like an axe; recovery.",
       "Row 2 — MIMIC DEATH, 4 frames: wearing the tall crescent lace mask; the fingers of all four hands sprout taut silver puppet strings; it pulls them back like a puppeteer; yanks hard; recovery.",
       "Row 3 — MIMIC FEAR, 4 frames: wearing the lace mouth half-mask; it raises a tall bass guitar made of bone in front of itself like a tower shield; braces behind it; shoves it forward.",
       "Row 4 — MIMIC LOVE, 4 frames: wearing the small cat-ear lace mask; the four hands hammer the ground in turn like drumsticks on a drum, fast alternating beats.",
       "Row 5 — MIMIC OBLIVION, 4 frames: wearing the fine filigree eye mask; a row of bone piano keys forms in front of it; all four hands strike a heavy chord; thorny black roses sprout between the fingers.",
       "The rest of the body stays exactly as in phase 2 in every row; only the face mask and the bone instrument change."], ''),

 ('T2', '二 → 三阶段 · 变身', (4, 2, 256), '2:1', '必需', '血量降到 33% 时播放。所有面具被撕掉，身体垮成提线木偶再被吊起来。身高从格子的 85% 长到约 95%。',
  [('第1行', '四只手抓脸 → 把面具一张张扯下 → 面具散落 → 只剩空洞的脸'), ('第2行', '身体垮塌、手臂断开 → 上方出现提线和控制杆 → 被拉起 → 三阶段待机（两只巨手脱离，不画）')],
  f"A transformation sequence of one boss, from phase 2 to phase 3. Phase 2: {P2} Phase 3: {P3}",
  ["Row 1 — 4 frames: the four claws clutch the face; they tear the masks away one by one; masks scatter and fall; only a hollow black void with a jagged bone-white rim is left where the face was.",
   "Row 2 — 4 frames: the body collapses, the four arms break off at the forearm (the hands vanish out of the frame — do not draw them); silver strings and a golden marionette control bar descend from above; the strings go taut and haul the body upright; it hangs in the phase 3 idle pose with the torn crimson curtain over its shoulders.",
   "The figure grows from about 85% to about 95% of the cell height over the sequence."], ''),

 ('P3-A', '三阶段 · 基础动作（本体）', (4, 4, 256), '1:1', '必需', '三阶段「无面之王」。身体是被提线吊着的木偶，几乎占满整格。两只巨手已经脱离，画在 P3-H，这里不画。',
  [('第1行', '悬吊待机 4 帧：提线绷紧、身体轻轻摆荡、幕布披风晃动'), ('第2行', '被拖行 4 帧：提线猛地一拽，身体一顿一顿地向前移动'),
   ('第3行', '受击 2 帧 + 暴怒 2 帧（全身绷直、幕布翻起）'), ('第4行', '空洞的脸 4 帧：面具碎片想在脸上拼回去 → 拼到一半 → 碎掉 → 又是空洞')],
  P3, ["Row 1 — HANGING IDLE, 4 frames: the strings taut, the body swaying slightly like a hanged puppet, the curtain cloak swinging.",
       "Row 2 — DRAGGED FORWARD, 4 frames: the strings jerk and the body lurches forward in jolts, limbs dangling loosely.",
       "Row 3 — HURT, 2 frames: the body jerks back on its strings; then ENRAGED, 2 frames: every limb snaps rigid and the curtain cloak flares up.",
       "Row 4 — HOLLOW FACE, 4 frames: shards of porcelain try to reassemble into a mask over the void; half-formed; they crumble away; the void again."], ''),

 ('P3-B', '三阶段 · 战斗（本体）', (4, 3, 256), '4:3', '必需', '三阶段本体的攻击。巨手的攻击在 P3-H。',
  [('第1行', '提线鞭打 4 帧：断臂一甩，提线像鞭子抽出去'), ('第2行', '幕布横扫 4 帧：转身，幕布披风大范围扫过'),
   ('第3行', '锁链拉扯 4 帧：断臂上的锁链甩出 → 绷直 → 往回拽')],
  P3, ["Row 1 — STRING LASH, 4 frames: a stump arm whips forward and the silver strings lash out like a whip, then recoil.",
       "Row 2 — CURTAIN SWEEP, 4 frames: it spins and the heavy crimson curtain cloak sweeps in a huge arc at ground level.",
       "Row 3 — CHAIN HAUL, 4 frames: the snapped chain on a stump arm is flung forward, pulled taut, then hauled back hard."], ''),

 ('P3-C', '三阶段 · 技能（本体）', (4, 4, 256), '1:1', '必需', '三阶段的四个技能。',
  [('第1行', '「落幕」4 帧：控制杆升高 → 幕布披风向上张开盖过头顶 → 猛地落下 → 伏地'), ('第2行', '「提线」4 帧：自己举起控制杆，像在操纵别人一样拉动提线'),
   ('第3行', '「最后的独白」4 帧：跪下 → 仰头 → 空洞的脸对着上方 → 张开双臂（蓄力）'), ('第4行', '「无面」4 帧：头向后仰到极限 → 猛地前冲 → 空洞的脸贴近前方 → 定格（尖啸姿势）')],
  P3, ["Row 1 — SKILL \"FINAL CURTAIN\", 4 frames: the control bar rises, the curtain cloak spreads upward over its head like a closing stage curtain, it slams down, it lies crumpled on the ground.",
       "Row 2 — SKILL \"STRINGS\", 4 frames: it grips its own control bar with the stump arms and works the strings as if puppeteering someone in front of it: tilt, pull, twist, release.",
       "Row 3 — SKILL \"LAST SOLILOQUY\", 4 frames: drops to its knees, lifts its head, the hollow face turned upward, arms spread wide (a charging pose).",
       "Row 4 — SKILL \"FACELESS\", 4 frames: the head bends all the way back, lunges forward, the hollow void face thrust toward the viewer's right, frozen in a silent scream."], ''),

 ('P3-H', '三阶段 · 巨手', (4, 4, 256), '1:1', '必需', '只画一只巨手，游戏里会镜像成左右两只。手腕在上、爪尖朝下，几乎占满格子。',
  [('第1行', '悬浮 4 帧：手指缓慢屈伸，锁链摆动'), ('第2行', '拍击 4 帧：高举五指张开 → 下落 → 掌心拍地 → 收回'),
   ('第3行', '握碎 4 帧：张开 → 前抓 → 握拳 → 拧碎'), ('第4行', '横扫 4 帧：侧过来，掌缘在前横向扫过 → 收回')],
  P3H, ["Row 1 — HOVER, 4 frames: the fingers slowly curl and uncurl, the broken chain swinging. The wrist is at the top and the claws point down.",
        "Row 2 — SLAM, 4 frames: raised with the claws spread, falling, the palm slammed flat down with the claws digging in, lifting back up.",
        "Row 3 — CRUSH, 4 frames: open palm, reaching forward, closing into a fist, twisting the fist as if crushing something.",
        "Row 4 — SWEEP, 4 frames: turned on its side, sweeping horizontally with the edge of the palm leading, then recovering.",
        "The hand is the same size in every frame and nearly fills the cell."], ''),

 ('X', '击败 · 退场', (4, 2, 256), '2:1', '必需', '最后一击后播放：提线一根根断开，木偶垮塌，五张面具从空中落下，最后只剩幕布。',
  [('第1行', '提线逐根断开 → 身体失去支撑 → 垮塌 → 跪倒'), ('第2行', '扑倒、身体碎成瓷片 → 五张面具从上方落下 → 面具落在幕布上 → 只剩一块幕布和五张面具')],
  P3, ["Row 1 — 4 frames: the strings snap one by one, the body loses its support and sags, collapses, falls to its knees.",
       "Row 2 — 4 frames: it falls forward and the porcelain body breaks into pieces; " + MASK5 + " drift down from above; the masks land on the crumpled crimson curtain; only the curtain and the five masks remain."], ''),

 ('PX', '道具与叠加图', (4, 3, 128), '4:3', '必需', '每格 128×128。投掷出去的面具、骨头乐器单独的样子、一阶段叠加在脸上的三张脸。不需要面朝右，正面即可。',
  [('第1行', '旋转的面具 4 帧（一张小蕾丝面具旋转一圈：正面 → 斜 → 侧边 → 斜背面）'), ('第2行', '骨头吉他 · 骨头贝斯 · 骨头鼓槌一对 · 荆棘黑玫瑰（各 1 帧）'),
   ('第3行', '一阶段的脸：笑面 · 泣面（画着黑色泪痕）· 空白面（没有五官）· 碎裂的面具碎片一组（各 1 帧）')],
  "Separate props for the boss THE MASK KING. Each cell holds one object, centered, the same scale per row, front view.",
  ["Row 1 — SPINNING MASK, 4 frames: one small black-and-silver lace cat-eye mask spinning through a full turn: front, three-quarter, edge-on, three-quarter back.",
   "Row 2 — four single objects: a guitar made of black bone with gold strings; a tall bass guitar made of bone; a pair of bone drumsticks; a thorny black rose.",
   "Row 3 — four single objects: a bone-white porcelain full-face mask with a thin painted smile and gold kintsugi cracks; the same mask painted with black tears; the same mask completely blank and featureless; a small cluster of jagged porcelain mask shards.",
   "Exact grid of 4 columns by 3 rows of equal cells, 128x128 pixels each (whole sheet 512x384, or an exact integer upscale). Nothing crosses a cell edge. No effects, no glow."], 'props'),
]

DESIGN = [
 ('一阶段 · 戴冠之王', '血量 100% → 66% · 身高约格子的 70%',
  '高瘦的王，穿黑丝绒王袍、红色披风、蕾丝高领。脸是白瓷笑面，王冠的五个尖是乐队五人的五张蕾丝面具。手是戴金戒指、缠银链的黑骨恶魔手，右手拿红宝石权杖当指挥棒。',
  ['战斗方式：优雅、慢、控场，保持中距离。每隔一段时间用骨手遮一下脸，换成另一张脸，换一套打法。',
   '笑面：权杖三连击、掷面具。泣面：骨爪横扫，召唤小面具追踪。空白面：摆出「谢幕礼」反击架势，这时打它会被反弹。',
   '技能：「假面舞会」王冠上的五张面具浮起绕身，再四散成弹幕；「王之谕令」权杖点地，骨手从地面伸出拍向标记区域；「谢幕礼」鞠躬反击。']),
 ('二阶段 · 千面之王', '血量 66% → 33% · 身高约格子的 85%',
  '王冠碎了一半，瓷面从中间裂开，裂缝里翻涌着几十张小面具；王袍撕成布条，胸口是装满面具的肋骨笼；背后再撑出一对骨臂，一共四只骨手。弓着身，像野兽。',
  ['战斗方式：快、贴身、压迫。四爪连击、抓投、冲撞、胸口喷射面具。',
   '不断变换形象：每隔几秒换上一名成员的面具，用骨头变出她的乐器，模仿她的打法。',
   '悲伤之面骨吉他抡砸；死之面十指提线拉扯；恐惧之面骨贝斯盾格挡反推；爱之面四手连敲地面形成冲击波；忘却之面弹骨琴键，长出荆棘玫瑰。']),
 ('三阶段 · 无面之王', '血量 33% → 0 · 身高约格子的 95%',
  '所有面具都被撕掉，脸只剩一个空洞。身体成了被银线吊着的巨大木偶，头顶浮着金色十字控制杆；披风变成撕破的红色剧场幕布。两只骨手变得比身体还大，脱离身体单独行动。',
  ['战斗方式：大范围、绝望、三方夹击。本体和两只巨手分开行动，巨手负责拍击、握碎和横扫。',
   '本体用提线鞭打、幕布横扫、锁链拉扯。',
   '技能：「落幕」幕布从天而降，全屏大招；「提线」用提线操纵玩家的移动方向；「最后的独白」跪地蓄力后爆发；「无面」空洞的脸前冲尖啸，范围恐惧。']),
]

def ticket(sid, title, grid, ar, pri, what, rows, subject, en_rows, kind):
    c, r, px = grid
    if kind == 'props': body = f"{STYLE}\n\n{subject}\n\n" + "\n".join(en_rows)
    elif sid == 'D0': body = (f"{STYLE}\n\n{subject} Exact grid of 3 columns by 2 rows of equal square cells, {px}x{px} pixels each (whole sheet {c*px}x{r*px}, "
                              f"or an exact integer upscale). Every figure faces RIGHT in three-quarter profile and fits inside its cell.\n\n" + "\n".join(en_rows) + "\n\n" + kind_note(sid))
    else: body = f"{STYLE}\n\nSprite sheet of {subject}\n\n{GRID(c, r, px)}\n\n" + "\n".join(en_rows) + "\n\nUse the attached design sheet (D0) as the reference for the character."
    chips = [pri, f'{c}×{r} 格', f'每格 {px}×{px}', f'{c*px}×{r*px}', f'--ar {ar}']
    return (f'<div class="ticket"><div class="stub"><b>{e(sid)}</b><span>Mujica</span></div><div class="tbody"><h4>{e(title)}</h4><p class="what">{e(what)}</p>'
            '<div class="chips">' + ''.join(f'<span class="chip{" must" if x in ("必需", "先做") else ""}">{e(x)}</span>' for x in chips) + '</div>'
            '<table class="rows">' + ''.join(f'<tr><td>{e(a)}</td><td>{e(b)}</td></tr>' for a, b in rows) + '</table>'
            f'<pre id="p_{e(sid)}">{e(body)}</pre><div class="cp"><button data-copy="p_{e(sid)}">复制提示词</button><span class="done" hidden>已复制</span></div></div></div>')
def kind_note(sid): return "Use the same colors, outline and level of detail in all six cells; this sheet is the reference for all later sheets."

EXTRA_CSS = (".chip.must{border-color:var(--rose);color:#ffb3c0}.what{color:#cfc4cd;font-size:13.5px;margin:4px 0 0}"
             "table.rows{border-collapse:collapse;font-size:12.5px;margin:8px 0;width:100%}table.rows td{border-top:1px solid var(--line);padding:4px 6px;vertical-align:top}"
             "table.rows td:first-child{white-space:nowrap;color:var(--gold);font-family:var(--f-mono);width:1%}"
             ".phase{border:1px solid var(--line);background:var(--panel);padding:12px 14px;margin-top:12px}.phase h3{margin:0;font:900 17px var(--f-head);letter-spacing:.06em;color:var(--fg)}"
             ".phase .hp{font:12px var(--f-mono);color:var(--gold)}.phase ul{margin:6px 0 0;padding-left:1.2em;color:#cfc4cd;font-size:13.5px}.neg{border-left:2px solid var(--rose)}")
P = ['<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>Mujica 重做提示词</title>',
     '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=UnifrakturMaguntia&family=Noto+Serif+SC:wght@500;900&family=JetBrains+Mono:wght@400;600&display=swap">',
     CSS.replace('</style>', EXTRA_CSS + '</style>'), '</head><body><div class="wrap"><header><div class="eb">Le Roi des Masques</div><h1>Mujica 重做 · 假面之王</h1>',
     f'<p class="lead">新的 Mujica 只有三个阶段，每个阶段的样子、打法和技能都不一样，并且在战斗中不断变换形象。下面一共 {len(SHEETS)} 张精灵图，每张都写好了逐帧动作，可以直接拿去生成。</p>',
     '<div class="box"><h3>生成顺序</h3><ul><li><b>先做 D0 设计稿</b>，满意了再做其它张；之后每一张都上传 D0 作参考图，保证每帧是同一个角色。</li>'
     '<li>然后按阶段做：P1 → T1 → P2 → T2 → P3 → X，最后做 PX。</li><li>每一帧只画角色本体。火光、冲击波、弹幕、发光这些效果由游戏代码画，图里不要画。</li></ul></div>',
     '<div class="box"><h3>交付规格</h3><ul><li>像素风、硬边、无抗锯齿，1 像素深色描边；背景纯品红 #FF00FF。</li><li>Boss 统一每格 256×256，一律面朝右（四分之三侧面），游戏里会镜像。PX 道具张每格 128×128。</li>'
     '<li>格子等大，不画格线、不写字。帧数不必完全一样，多一帧少一帧都行，发回时告诉我每一行是什么动作。</li><li>Midjourney：在提示词末尾加上卡片里的 <code>--ar</code> 比例和 <code>--style raw</code>。</li></ul></div>',
     f'<div class="box"><h3>负面提示词（Stable Diffusion / NovelAI 等支持时使用）</h3><pre id="neg" class="neg">{e(NEG)}</pre><div class="cp"><button data-copy="neg">复制</button><span class="done" hidden>已复制</span></div></div>',
     '<nav class="toc"><a href="#design">三阶段设定</a><a href="#d0">设计稿</a><a href="#p1">一阶段</a><a href="#p2">二阶段</a><a href="#p3">三阶段</a><a href="#px">退场与道具</a></nav></header>',
     '<section id="design"><h2>三阶段设定<small>给你看的，也是我之后改游戏用的设计。生成用的提示词在下面。</small></h2>']
for t, hp, look, ul in DESIGN:
    P.append(f'<div class="phase"><h3>{e(t)}</h3><div class="hp">{e(hp)}</div><p class="what">{e(look)}</p><ul>' + ''.join(f'<li>{e(x)}</li>' for x in ul) + '</ul></div>')
P.append('</section>')
groups = [('d0', '设计稿', '先做这一张', ['D0']), ('p1', '一阶段 · 戴冠之王', '基础动作、战斗、技能，以及变身到二阶段', ['P1-A', 'P1-B', 'P1-C', 'T1']),
          ('p2', '二阶段 · 千面之王', '基础动作、战斗、拟态五种形态，以及变身到三阶段', ['P2-A', 'P2-B', 'P2-C', 'T2']),
          ('p3', '三阶段 · 无面之王', '本体的基础动作、战斗、技能，以及脱离的巨手', ['P3-A', 'P3-B', 'P3-C', 'P3-H']), ('px', '退场与道具', '击败后的退场动画，以及投掷物、骨头乐器和叠加用的脸', ['X', 'PX'])]
by = {s[0]: s for s in SHEETS}
for gid, gt, gs, ids in groups:
    P.append(f'<section id="{gid}"><h2>{e(gt)}<small>{e(gs)}</small></h2>' + ''.join(ticket(*by[i]) for i in ids) + '</section>')
P.append('<footer>由 tools/mujica_prompts.py 生成。改提示词请改那个文件再重新生成。</footer></div>')
P.append("""<script>
document.addEventListener('click',e=>{const b=e.target.closest('button[data-copy]');if(!b)return;const pre=document.getElementById(b.dataset.copy),ok=b.nextElementSibling;
  const sel=()=>{const r=document.createRange();r.selectNodeContents(pre);const s=getSelection();s.removeAllRanges();s.addRange(r);ok.textContent='已选中，请长按复制';ok.hidden=false};
  const done=()=>{ok.textContent='已复制';ok.hidden=false;setTimeout(()=>ok.hidden=true,1600)};
  try{navigator.clipboard.writeText(pre.textContent).then(done,sel)}catch(_){sel()}});
</script></body></html>""")
open(OUT, 'w', encoding='utf-8').write(''.join(P)); print('wrote', OUT, len(SHEETS), 'sheets')
