# 2.4 音乐提示词（直接复制到音乐生成工具）

和 `tools/music_prompts.py` 的写法一致：纯器乐、无人声、无歌词。生成好的文件按「文件名」放到 `ave_mujica_roguelike/assets/music/`，告诉我，我来剪辑首尾、测 BPM 与首拍、接进游戏。**文件到之前游戏沿用原曲，不影响发布。**

---

## 1. 营地主题（文件名：`camp24.mp3`）

**用途**：回到营地、读后台来信时播放。玩家会反复听到，所以要安静、温暖、耐听，不能有抢耳的旋律高潮。
**规格**：约 70 BPM · D 大调（中段可短暂转关系小调 B 小调）· 4/4 · 1 分 30 秒–2 分钟 · 可无缝循环。

> 2.4 实际做法：三段都改由游戏自带合成器写成（`docs/2.4/music24.js`），不需要下载音频文件。以下提示词保留，日后若要换成录制版本可直接使用。

```
Instrumental only, no vocals, no lyrics, no spoken words. Seamless loop: the last bar leads straight back into the first, same tempo and key, no fade-out, no ending cadence.
Warm gothic chamber music for a quiet backstage camp at night, the place a touring band rests between shows. Felt piano playing a gentle, simple melody in D major, a solo cello answering softly, a distant music box doubling a few notes, light harp arpeggios, a very soft string pad underneath, faint crackle of a campfire as texture. Calm, tender, a little bittersweet, never sad and never scary; it should feel like coming home after a hard night. A short middle section drifts to B minor and returns. 70 BPM, 4/4, sparse arrangement with room to breathe, light room reverb, no drums, no build-up, no big climax, so it can be heard many times without tiring.
```

---

## 2. 胜利短乐句（文件名：`win24.mp3`）

**用途**：一局胜利、结算页出现时播放一次。
**规格**：4–6 秒 · D 大调 · 不循环 · 结尾自然收住。

```
Instrumental only, no vocals. A short 5-second victory sting, not a loop: a bright pipe organ chord and a full string section swell in D major, a quick ascending harp glissando, one bell strike on the final chord, then a clean natural ring-out. Gothic, triumphant but elegant, theatrical, like a curtain call. No drums after the first hit, no fade-in.
```

---

## 3. 失败短乐句（文件名：`lose24.mp3`）

**用途**：倒下、演出失败时播放一次。要有「还想再来」的感觉，不能太绝望。
**规格**：4–6 秒 · D 小调 · 不循环。

```
Instrumental only, no vocals. A short 5-second defeat sting, not a loop: a low solo cello phrase falling in D minor over a soft held organ chord, a music box plays the last two notes slightly out of time, then a quiet unresolved ring-out that leaves a feeling of "try again" rather than despair. Gothic, melancholic, intimate. No drums, no fade-in.
```

---

## 交付后

我会用 ffmpeg 修剪首尾静音、把营地主题的循环点对齐、量出准确 BPM 与首拍偏移，写进游戏的音乐表（`assets/music/` 的注册处）。
