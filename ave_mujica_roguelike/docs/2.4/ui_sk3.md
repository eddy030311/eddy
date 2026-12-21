# 2.4 三技能按键版面与图标（C-002 设计稿）

> 对应 X-007：第一世界拿掉技能谱面（skMenu / skChart），每局带 3 个技能进场——**专属 1 个 + 传承 2 个**，各有一个按键、各自冷却；闪避独立。
> 本稿只定 **画面、尺寸、状态和音效**；按键事件、冷却计时、`skCast` 由 X 线接。开关沿用 `F24.sk3`，只在第一世界生效，第二、三、四世界保持旧版面。
> 小样图在 `docs/2.4/sk3/`，是把下面的 CSS 临时注入真游戏（v65，初华，844×390 / 1180×820 / 1280×720）截的，不是手绘。

---

## 0. 总原则

| 项 | 规定 |
|---|---|
| 主次 | 攻击 > 专属 > 传承 1 = 传承 2 > 闪避（闪避靠肌肉记忆，不需要大） |
| 认得出 | 专属用金色外圈（`--oc:#f6dc8a`，tone 2 徽章）；传承攻击类红铜圈（`#ff8f7c`，tone 3），传承辅助类青圈（`#86e2d2`，tone 4）——与传承页、技能总表的颜色一致 |
| 图标 | 一律用现有 `SKEMB` 纹章经 `embURL(key,tone)` 出图，走 2.4 图标标准（`icon_std_24.md`），**不新画图** |
| 冷却 | 外圈进度条 + 中间剩余秒数；图标本身变暗，不盖黑色扇形（旧 `#bSkill::after` 那种扇形遮罩看不清图标，不再用） |
| 不挡左手 | 左侧摇杆区 `#stickZone` 不动；所有新按钮都在 `#pad`（右下）里面 |

---

## 1. 手机横屏版面（844×390 起，到平板）

### 1.1 位置

以攻击键中心为圆心、半径 120 的一段弧，从正上方顺时针往左下排：**专属 90° → 传承 1 124° → 传承 2 158° → 闪避 192°**。四个键离攻击键一样远，拇指从攻击键往外一推就到。

![手机：专属就绪闪光、传承 1 冷却中、传承 2 就绪](sk3/phone_ready.jpg)

844×390 实测（CSS px，已含 2.3 在高度 < 400 时 `#pad` 的 0.9 缩放；中心坐标，原点左上）：

| 按钮 | id | 直径 | 中心 | 离攻击键中心 |
|---|---|---|---|---|
| 攻击（主键） | `#bRanged` | 77（设计值 86） | 777, 321 | — |
| 专属技能 | `#sk3a`（新） | 59（66） | 777, 213 | 108 |
| 传承 1 | `#sk3b`（新） | 49（54） | 717, 232 | 107 |
| 传承 2 | `#sk3c`（新） | 49（54） | 677, 281 | 108 |
| 闪避 | `#bDash` | 52（58） | 672, 344 | 107 |
| 骑车 / 互动等上下文键 | `.ridebtn` | 52（58） | 609, 339 | 168 |
| 旧技能键 | `#bSkill` | 隐藏 | — | — |

- **拇指可达**：右手拇指根部大约在屏幕右下角往里 20 px。最远的专属键离那里约 160 CSS px，在 6.1 吋机上约 26 mm，在舒适范围（< 45 mm）内；传承键更近。
- **左手不受影响**：最左的按钮（上下文键）左缘在 x≈583，`#stickZone` 宽 422，中间留出 160 px 空隙。
- **上下文键（骑上机车 / 下车 / 交谈 / 互动）**：原本在弧的正中间，会和传承 1 重叠，移到闪避左边，放在弧外面。它不是战斗键，放远一点也不会误触；有事可做时它照样发光。
- **平板 / 高屏**（高度 ≥ 600 且是触屏）：整组乘 `--k:1.15`，相对位置不变。

![平板 1180×820](sk3/tablet.jpg)

### 1.2 CSS（整段放进 index.html，全部挂在 `#game.sk3` 下，关掉开关就回到 2.3 版面）

`#game.sk3` 只在 `F24.sk3 && WORLD===1` 时加上。

```css
/* ===== 2.4 sk3：触屏的攻击、闪避与三个技能键 ===== */
#game.sk3{--k:1}
@media (min-height:600px) and (pointer:coarse){#game.sk3{--k:1.15}}
#game.sk3 #bSkill{display:none!important}
#game.sk3 #pad{width:calc(var(--k)*230px)!important;height:calc(var(--k)*230px)!important}
#game.sk3 #bRanged{width:calc(var(--k)*86px)!important;height:calc(var(--k)*86px)!important;right:calc(var(--k)*18px)!important;bottom:calc(var(--k)*20px)!important}
#game.sk3 #bDash{width:calc(var(--k)*58px)!important;height:calc(var(--k)*58px)!important;right:calc(var(--k)*149px)!important;bottom:calc(var(--k)*9px)!important}
#game.sk3 #pad::before{width:calc(var(--k)*240px)!important;height:calc(var(--k)*240px)!important;margin:0 calc(var(--k)*-120px) calc(var(--k)*-120px) 0!important;right:calc(var(--k)*61px)!important;bottom:calc(var(--k)*63px)!important}
.sk3{position:absolute;--p:1;--oc:#c9a45c;width:calc(var(--k)*54px);height:calc(var(--k)*54px);border-radius:50%;pointer-events:auto;touch-action:none;display:grid;place-items:center;
  background:radial-gradient(circle at 50% 30%,rgba(76,24,38,.86),rgba(12,6,10,.92) 72%);box-shadow:0 0 0 1px rgba(0,0,0,.7),inset 0 0 10px rgba(0,0,0,.8),0 5px 14px rgba(0,0,0,.5)}
#game:not(.sk3) .sk3{display:none}
#sk3a{width:calc(var(--k)*66px);height:calc(var(--k)*66px);right:calc(var(--k)*28px);bottom:calc(var(--k)*150px);--oc:#f6dc8a}
#sk3b{right:calc(var(--k)*101px);bottom:calc(var(--k)*135px)}
#sk3c{right:calc(var(--k)*145px);bottom:calc(var(--k)*81px)}
.sk3 .em{width:78%;height:78%;border-radius:50%;background-size:100% 100%;transition:filter .15s}
/* 冷却外圈：边上一条 3.5 px 的环，从 12 点钟方向顺时针填满 */
.sk3::before{content:"";position:absolute;inset:-3px;border-radius:50%;pointer-events:none;
  background:conic-gradient(var(--oc) calc(var(--p)*360deg),rgba(0,0,0,.62) 0);
  -webkit-mask:radial-gradient(farthest-side,transparent calc(100% - 4px),#000 calc(100% - 3.5px));mask:radial-gradient(farthest-side,transparent calc(100% - 4px),#000 calc(100% - 3.5px))}
#sk3a::before{inset:-4px;-webkit-mask:radial-gradient(farthest-side,transparent calc(100% - 5px),#000 calc(100% - 4.5px));mask:radial-gradient(farthest-side,transparent calc(100% - 5px),#000 calc(100% - 4.5px))}
.sk3 b{position:absolute;inset:0;display:grid;place-items:center;font:700 calc(var(--k)*15px)/1 "Cinzel",serif;color:#fff4e0;text-shadow:0 1px 0 #000,0 0 5px #000,0 0 2px #000;pointer-events:none}
.sk3:not(.cd) b{display:none}
.sk3.cd .em{filter:grayscale(.75) brightness(.45)}
.sk3.rdy{box-shadow:0 0 0 1px rgba(0,0,0,.7),inset 0 0 10px rgba(0,0,0,.8),0 0 14px color-mix(in srgb,var(--oc) 55%,transparent)}
.sk3.flash::after{content:"";position:absolute;inset:-4px;border-radius:50%;pointer-events:none;animation:sk3f .5s ease-out forwards}
@keyframes sk3f{0%{box-shadow:0 0 0 0 rgba(255,244,214,.95),inset 0 0 18px rgba(255,244,214,.8)}100%{box-shadow:0 0 0 14px rgba(255,244,214,0),inset 0 0 0 rgba(255,244,214,0)}}
.sk3.fv::before{background:conic-gradient(#ff4fa8,#f6dc8a,#4ccac2,#c08aff,#ff4fa8);animation:sk3spin 1.4s linear infinite}
.sk3.fv .em{filter:brightness(1.15) drop-shadow(0 0 6px #ff4fa8)}
.sk3.fv i.fvt{position:absolute;bottom:-14px;left:50%;transform:translateX(-50%);font:9px/1 var(--f-display);letter-spacing:.18em;color:#ffb0d8;text-shadow:0 1px 0 #000}
@keyframes sk3spin{to{transform:rotate(360deg)}}
.sk3.off{opacity:.45}.sk3.off .em{filter:grayscale(1) brightness(.5)}
.sk3.off::after{content:"";position:absolute;left:18%;right:18%;top:50%;height:2px;background:#c8b8bc;transform:rotate(-40deg);box-shadow:0 0 0 1px rgba(0,0,0,.6)}
.sk3.up .em{box-shadow:0 0 0 1.5px #ffe6a8}
.sk3.up::after{content:"";position:absolute;top:-6px;left:50%;width:9px;height:9px;margin-left:-4.5px;transform:rotate(45deg);background:#ffe6a8;box-shadow:0 0 0 1px #000,0 0 6px rgba(255,230,168,.9)}
.sk3.down{transform:scale(.92)}
.sk3.nope{animation:sk3no .24s}
@keyframes sk3no{25%{transform:translateX(-3px)}75%{transform:translateX(3px)}}
/* 上下文键移到闪避左边、弧的外面 */
body:not(.pc):not(.gp) #game.sk3 .ridebtn{right:calc(env(safe-area-inset-right,0px) + 12px + var(--k)*212px)!important;bottom:calc(env(safe-area-inset-bottom,0px) + 12px + var(--k)*12px)!important}
@media (max-height:400px){body:not(.pc):not(.gp) #game.sk3 .ridebtn{right:calc(env(safe-area-inset-right,0px) + 12px + var(--k)*194px)!important;bottom:calc(env(safe-area-inset-bottom,0px) + 12px + var(--k)*10px)!important}}
@media (prefers-reduced-motion:reduce){.sk3::before,.sk3::after{animation:none!important}}
```

> `.ridebtn` 如果不在 `#game` 里面，就把选择器里的 `#game.sk3` 改成 `body.sk3`，由同一个开关一起加上。

### 1.3 DOM（放进 `#pad`）

```html
<button class="sk3" id="sk3a"><i class="em"></i><b></b></button>   <!-- 专属 -->
<button class="sk3" id="sk3b"><i class="em"></i><b></b></button>   <!-- 传承 1 -->
<button class="sk3" id="sk3c"><i class="em"></i><b></b></button>   <!-- 传承 2 -->
```

开局时设置一次：

```js
// i: 0 专属 / 1 / 2 传承；key = SKEMB[id]；tone 专属 2，传承攻击 3，传承辅助 4
el.querySelector('.em').style.backgroundImage=`url(${embURL(key,tone)})`;
el.style.setProperty('--oc',i?(tone===3?'#ff8f7c':'#86e2d2'):'#f6dc8a');
el.classList.toggle('up',i===0&&专属已强化);
```

---

## 2. 冷却与状态

![Fever 中（专属彩环在转）· 传承 1 冷却 7 秒 · 传承 2 骑车中不可用](sk3/phone_fever_ride.jpg)

| 状态 | class | 看起来 | 何时 |
|---|---|---|---|
| 就绪 | `rdy` | 外圈满、颜色亮，外面一圈同色柔光 | 冷却结束后一直保持 |
| 刚就绪 | `rdy flash` | 白光一圈往外扩散 0.5 秒，同时播 `S.p('skRdy24',i)` | 冷却归零那一帧加上，0.5 秒后拿掉 `flash` |
| 冷却中 | `cd` | 图标灰暗（灰度 .75、亮度 .45）；外圈按 `--p`（0→1）顺时针填满；中间白字是剩余整秒（`Math.ceil`） | 放完技能直到就绪 |
| Fever 中 | `fv` | 专属键外圈换成粉金青紫的彩环，转动；图标提亮加粉光；下方小字 `FEVER` | Fever 期间；**只给专属**（只有专属能触发 Fever） |
| 不可用 | `off` | 整体 45% 透明，图标全灰，一道斜杠 | 骑车 / 游泳 / 倒地 / 剧场过场；冷却照走，`b` 里的秒数照显示 |
| 按下 | `down` | 缩到 92% | 手指按着 |
| 按了没用 | `nope` | 左右抖 0.24 秒，不出声 | 冷却中或不可用时按下 |
| 专属已强化 | `up`（只有 `#sk3a`） | 图标多一道浅金细圈，按钮顶上一颗金菱形 | 集齐回忆，整局常驻 |

![专属已强化（顶上金菱形）· 传承 1 就绪 · 传承 2 冷却 14 秒](sk3/phone_enhanced.jpg)

每帧（或每 100 ms）更新，只写有变化的值：

```js
// cd = 剩余秒数，max = 这次冷却的总秒数（专属强化后是 ×0.8 的那个）
el.style.setProperty('--p',cd>0?1-cd/max:1);
el.querySelector('b').textContent=cd>0?Math.ceil(cd):'';
el.classList.toggle('cd',cd>0); el.classList.toggle('rdy',cd<=0);
```

命中 −0.15 秒、击倒 −0.6 秒时，外圈会跟着往前跳一点，不另加特效；精英击倒 −2 秒时，可以顺便让外圈闪一下（`flash`，不出声）。

---

## 3. 电脑与手柄

`#gpBar` 一排由「近战 · 远程 · 闪避 · 技能」改成「**攻击 · 闪避 ｜ 专属 · 传承 1 · 传承 2**」，中间一道细金线隔开。专属 54 px，传承照旧 46 px。

![上：键盘　中：Xbox 手柄　下：PlayStation 手柄](sk3/pc_bar_kb_gp_ps.jpg)

| 槽位 | 键盘 | 键盘同义 | Xbox | PlayStation | 角标 class |
|---|---|---|---|---|---|
| 攻击 | 左键 | — | RT | R2 | `.gk.tr` |
| 闪避 | 空格 | Shift | A | ✕ | `.gk.fa` |
| 专属 | 1 | Q | Y | △ | `.gk.fy` |
| 传承 1 | 2 | E | X | □ | `.gk.fx` |
| 传承 2 | 3 | R | B | ○ | `.gk.fb` |
| 原 X / B 的备用功能 | — | — | LB / RB | L1 / R1 | `.gk.tr`，写在暂停页按键说明里，HUD 不显示 |

- 键盘角标只写主键（1 / 2 / 3），同义键 Q / E / R 写在设置页按键说明里，HUD 上不重复，免得太挤。如果要同时显示，用 `.gk.alt`（左上角缩到 72%、75% 透明）。
- PlayStation：现有 `body.ps .gk.fa/fb/fx/fy` 已经有 ✕ ○ □ △ 的配色，三个技能键沿用，只需把字换成 △ □ ○（与 Xbox 的 Y / X / B 位置一一对应）。
- 冷却、就绪、Fever、不可用四种状态的写法和手机一样（`cd` / `rdy` / `fv` / `off`，同一个 `--p`），这样两边只维护一套逻辑。

```css
/* ===== 2.4 sk3：电脑 / 手柄技能条 ===== */
.gpSlots .gsep{width:1px;align-self:stretch;margin:6px 2px;background:linear-gradient(180deg,transparent,rgba(201,164,92,.55),transparent)}
.gs.sk3g{--p:1;--oc:#c9a45c;position:relative;clip-path:none!important}   /* 2.3 的 .gs 是八角形 clip-path，会把外圈切成方角 */
.gs.sk3g.sig{width:54px!important;height:54px!important;--oc:#f6dc8a}
.gs.sk3g .em{width:80%;height:80%;border-radius:50%;background-size:100% 100%}
.gs.sk3g::after{display:none!important}   /* 旧的整块冷却扇形遮罩不用 */
.gs.sk3g .rg{position:absolute;inset:-4px;border-radius:50%;pointer-events:none;background:conic-gradient(var(--oc) calc(var(--p)*360deg),rgba(0,0,0,.62) 0);
  -webkit-mask:radial-gradient(farthest-side,transparent calc(100% - 4px),#000 calc(100% - 3.5px));mask:radial-gradient(farthest-side,transparent calc(100% - 4px),#000 calc(100% - 3.5px))}
.gs.sk3g.cd .em{filter:grayscale(.75) brightness(.45)}
.gs.sk3g b.s{position:absolute;inset:0;display:grid;place-items:center;font:700 14px/1 "Cinzel",serif;color:#fff4e0;text-shadow:0 1px 0 #000,0 0 5px #000}
.gs.sk3g:not(.cd) b.s{display:none}
.gk.alt{position:absolute;left:-6px;top:-6px;transform:scale(.72);opacity:.75}
```

槽的 DOM：`<div class="gw"><div class="gs sk3g sig" id="gsSk0"><i class="em"></i><i class="rg"></i><b class="s"></b></div><b class="gk fy" data-g="Y" data-k="1">Y</b></div>`（传承用 `gsSk1` / `gsSk2`、`fx` / `fb`）。`.gs::after` 原本是整块的冷却扇形遮罩，技能槽把它关掉，改用 `.rg` 外圈；旧的 `#gsSkill` 在 sk3 模式下隐藏。

![电脑 1280×720 全画面](sk3/pc_full.jpg)

---

## 4. 选人页 / 传承页：只剩 2 个传承槽

- `lgSlots(id)` 固定回 2：版面是「专属（不可替换）＋ 传承 2 槽」，正好一排，手机横屏也放得下，不用滚动。
- 专属槽的小字分两行：
  - 未集齐：`专属 · 不可替换` ／ 灰字 `集齐回忆后强化`
  - 已集齐：`专属 · 不可替换` ／ 金字 `效果 ×1.15 · 冷却 −20%`，槽外加浅金描边，右上角一块 `◆ 已强化` 金牌
- 原来「回忆技能」（SK4）作为第 4 个技能的卡片，在 sk3 模式下改成显示「集齐回忆 → 专属强化」，不再能带进场（X 线决定是否把这张卡从清单里拿掉）。
- 选人页 `.sk-leg` 上的回忆槽 `.sk-chip.mem`：已集齐时改为金菱形 + 「已强化」，未集齐保持锁。

![传承页（手机）：专属已强化](sk3/legacy_ph_up.jpg)
![传承页（手机）：未集齐](sk3/legacy_ph_base.jpg)
![传承页（电脑）：专属已强化](sk3/legacy_pc_up.jpg)

改法：`lgOpen()` 里 `.lg-slot.sig` 那一行改成

```js
const up=memDone(id);   // 集齐回忆
`<div class="lg-slot sig${up?' up24':''}" style="--oc:${c.col}">${embIc(SKEMB[id]||'star8',2)}<span><small>专属 · 不可替换${up?'<em>效果 ×1.15 · 冷却 −20%</em>':'<em class="no">集齐回忆后强化</em>'}</small><b>${SKN[id]}</b></span>${up?'<i class="up24b">已强化</i>':''}</div>`
```

```css
/* ===== 2.4 sk3：传承页的专属强化标示 ===== */
.lg-slot.sig small em{display:block;font-style:normal;color:#ffe6a8;letter-spacing:.04em;margin-top:1px}
.lg-slot.sig small em.no{color:#8e8088}
.lg-slot.sig.up24{box-shadow:inset 0 0 0 1.5px #ffe6a8,inset 0 0 14px rgba(255,214,140,.25),0 0 14px rgba(255,214,140,.3)!important}
.lg-slot.sig.up24 .ic.emb{box-shadow:0 0 0 1.5px #ffe6a8,0 0 10px rgba(255,230,168,.6)}
.up24b{position:absolute;top:-8px;right:8px;padding:0 7px;font:700 9.5px/16px var(--f-body);letter-spacing:.22em;color:#2a1408;background:linear-gradient(#fff0c4,#d6b066);box-shadow:0 0 0 1px #000,0 2px 6px rgba(0,0,0,.5)}
.up24b:before{content:'◆';font-size:7px;margin-right:4px;vertical-align:1px}
```

---

## 5. 就绪提示音 `S.skRdy24`（已写进 index.html）

只改了音效表 `S`，没有动玩法逻辑。调用：冷却归零那一帧 `S.p('skRdy24',i)`，`i` = 0 专属 / 1 传承 1 / 2 传承 2。

| | 专属（i=0） | 传承 1（i=1） | 传承 2（i=2） |
|---|---|---|---|
| 音 | A5 → E6（81→88） | E5 → B5（76→83） | G5 → D6（79→86） |
| 写法 | 一下钟声 + 70 ms 后一声正弦五度 + 高八度微光 + 一点高通噪声的「沙」 | 一下钟声 + 正弦五度 | 同左，音高不同 |
| 音量 | 钟 .055，第二声 .033 | 钟 .035，第二声 .021 | 同左 |
| 总长 | 约 0.5 秒 | 约 0.5 秒 | 约 0.5 秒 |

- 走 `A.sfxWet`（带一点殿堂残响），比攻击音小很多：每 18–30 秒才响一次，不能吵。
- 三个技能音高不同，不看屏幕也分得出是哪个好了；专属多一层亮光，最好认。
- 同一个名字最快 0.2 秒一次（`_min.skRdy24`）；加进 `_imp`，不会被「0.1 秒内最多 5 个音效」的限流吃掉。
- 设置里关掉音效就不响（`S.p` 本来就检查 `settings.sfx`）。

---

## 6. 交给 X 线的接线清单

1. `F24.sk3 && WORLD===1` 时给 `#game`（必要时也给 `body`）加 `sk3`，其余世界不加。
2. `#pad` 里加三个 `.sk3` 按钮，`#gpBar` 里加分隔线和三个 `.gs.sk3g` 槽；隐藏 `#bSkill`、`#gsSkill`。
3. 每帧更新 `--p`、秒数和 `cd` / `rdy` / `fv` / `off`；冷却归零时加 `flash` 并 `S.p('skRdy24',i)`。
4. 传承页 `lgSlots` 回 2，专属槽按第 4 节改。
5. 键位：1/2/3（Q/E/R），Y/X/B（△□○）；原 X/B 的功能挪到 LB/RB；闪避空格 / Shift / A。
