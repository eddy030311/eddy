# X-011 重画 Doloris、Mortis、Oblivionis 三人的小人（面具与气质）

线：X2（GPT 出图）。来源：主人说初华（Doloris）、睦（Mortis）、祥子（Oblivionis）小人上的面具都画错了；GPT 画的喵梦（Amoris）把气质画出来了，主人很喜欢，这三人也要这样。

## 依据
- `docs/2.4/masks/mask_ref.md`（G 线整理）：每人官方面具特征、现有小人错在哪、气质画法要点、可直接放进提示词的英文短句。
  - Doloris：不对称上半脸黑蕾丝面具，偏遮自身左侧，饰万寿菊（现图错成对称的泛紫硬壳眼罩）
  - Mortis：几乎全脸遮盖、只露左眼，饰菊花（现图错成只遮口鼻的口罩，错得最严重）
  - Oblivionis：不对称上半脸黑蕾丝面具，偏遮自身右侧，饰唐菖蒲（现图错成棕褐硬壳半面罩）
- 文件里标「未查证」的面具精确形状：以 `tools/art24/sprites_src/` 里的官方舞台装立绘与 `mask_ref.md` 的描述为准，画出可信、统一的版本；不要从网上下载图片。
- 画风、尺寸、流程照 X-005 / X-006（参考 `X-005-nyamu-sprites.result.md` 的做法和喵梦成品）。

## 交付
- 重画 `assets/doloris.png`、`assets/mortis.png`、`assets/oblivionis.png`（648×576、8 行动作、108×72 格，格式与现有一致），以及对应的 `*_icons.png` 和 `ride_*.png` 里的面具（若有）。
- 每人：面具要和 mask_ref 一致（遮哪一侧、遮多少、花饰），并把气质画出来（姿态、神情、气场，见 mask_ref 的要点）。
- 前后对照图存 `docs/2.4/masks/compare_*.png`。

## 自查（交付前跑完，主线不重跑）
图集尺寸与格数正确、透明背景、游戏内选角页与战斗中各截一张；smoke24 0 报错。**浏览器测试遵守全机排队锁**（WORKFLOW）。

## 完成后
写 `X-011-masks-redraw.result.md`，提交，不推送，回报一两句话。
