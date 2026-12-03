/* ==========================================================================
   Ave Mujica 假面回廊 v3.0 — 完整重制版
   模块 A：空间多轨音讯 + 高精程序化素材烘焙 + 7200向心无缝大世界 +
          中心镜面剧场特效 + 五座无缝室内箱庭与巡逻警戒 + 多角色开局轮换
   通过 window.__AM 实时桥接主脚本词法全局（绝不因 const/let 作用域失效）
   严格遵守：绝不触碰「假面之下」(G.world >= 2)；零低模色块占位
   ========================================================================== */
(function (global) {
  'use strict';

  const AM = () => global.__AM || {};
  const isW1 = () => {
    const a = AM();
    return !!(a.G && (a.G.world || 1) < 2);
  };
  const TAU = Math.PI * 2;
  const clamp = (v, lo, hi) => (v < lo ? lo : v > hi ? hi : v);

  /* ========================================================================
     一、 空间坐标多轨无缝交叉淡入音讯控制器 OverworldAudioManager
          (code_artifact.txt: 76 BPM D小调 · 同拍相位对齐 · 双层空间混合)
     ======================================================================== */
  const OVERWORLD_AUDIO_TRACKS = {
    // 清晰路径配置表：将 7 首 76 BPM D小调无缝循环纯器乐放入 assets/music/ 即可自动加载；
    // 若文件尚未放入，自动无缝降级为 76 BPM D小调相位对齐合成循环，确保随时可用。
    zone1_city:   'assets/music/ow_zone1_city.mp3',   // 外环・暮色现代都市 (2700~3600 px)
    zone2_border: 'assets/music/ow_zone2_border.mp3', // 中环・现实扭曲边界 (1500~2700 px)
    zone3_gothic: 'assets/music/ow_zone3_gothic.mp3', // 内环・人偶箱庭与四重锁链 (850~1500 px)
    theater_nw:   'assets/music/ow_theater_nw.mp3',   // 西北・枯萎温室与鸟笼 (1900, 1900)
    theater_ne:   'assets/music/ow_theater_ne.mp3',   // 東北・停摆站台与钟楼 (5300, 1900)
    theater_sw:   'assets/music/ow_theater_sw.mp3',   // 西南・破碎中庭与镜廊 (1900, 5300)
    theater_se:   'assets/music/ow_theater_se.mp3'    // 东南・暮色天台与管风琴 (5300, 5300)
  };

  const OW_AUDIO_SPACE = {
    size: 7200,
    center: { x: 3600, y: 3600 },
    theaters: [
      { key: 'theater_nw', k: 1, x: 1900, y: 1900 },
      { key: 'theater_ne', k: 2, x: 5300, y: 1900 },
      { key: 'theater_sw', k: 3, x: 1900, y: 5300 },
      { key: 'theater_se', k: 4, x: 5300, y: 5300 }
    ],
    influenceR: 1150,
    coreR: 550
  };

  class OverworldAudioManager {
    constructor(config = OVERWORLD_AUDIO_TRACKS) {
      this.config = { ...config };
      this.ctx = null;
      this.masterGain = null;
      this.nodes = {};
      this.masterVolume = 0.42;
      this.initialized = false;
      this.loading = false;
      this.active = false;
      this.lastWeights = {};
      this._boundLifecycle = false;
    }

    async init() {
      if (this.initialized || this.loading) return;
      this.loading = true;
      try {
        const AC = global.AudioContext || global.webkitAudioContext;
        if (!AC) { this.loading = false; return; }
        const a = AM();
        // 优先复用游戏主 AudioContext（确保共享用户手势解锁状态）
        this.ctx = (a.A && a.A.ctx) ? a.A.ctx : new AC();
        this.masterGain = this.ctx.createGain();
        this.masterGain.gain.setValueAtTime(this.masterVolume, this.ctx.currentTime);
        this.masterGain.connect(this.ctx.destination);

        this._bindLifecycle();

        const keys = Object.keys(this.config);
        const buffers = {};
        await Promise.all(keys.map(async (k) => {
          buffers[k] = await this._loadOrSynth(k, this.config[k]);
        }));

        // 同拍相位对齐（Phase-Locked Loop）：所有 7 条音轨在完全相同的 audioCtx.currentTime 启动
        const startAt = this.ctx.currentTime + 0.06;
        for (const k of keys) {
          const src = this.ctx.createBufferSource();
          src.buffer = buffers[k];
          src.loop = true;
          const gain = this.ctx.createGain();
          gain.gain.setValueAtTime(0, startAt);
          src.connect(gain);
          gain.connect(this.masterGain);
          src.start(startAt);
          this.nodes[k] = { src, gain };
        }
        this.initialized = true;
      } catch (err) {
        console.warn('[OverworldAudioManager] init error:', err);
      } finally {
        this.loading = false;
      }
    }

    _bindLifecycle() {
      if (this._boundLifecycle) return;
      this._boundLifecycle = true;
      const unlock = () => {
        if (this.ctx && this.ctx.state === 'suspended') {
          this.ctx.resume().catch(() => {});
        }
      };
      ['touchstart', 'pointerdown', 'keydown'].forEach(ev =>
        document.addEventListener(ev, unlock, { passive: true })
      );
      document.addEventListener('visibilitychange', () => {
        if (!this.ctx) return;
        if (document.hidden) {
          if (this.ctx.state === 'running') this.ctx.suspend().catch(() => {});
        } else {
          if (this.ctx.state === 'suspended') this.ctx.resume().catch(() => {});
        }
      });
    }

    async _loadOrSynth(key, url) {
      try {
        const resp = await fetch(url);
        if (resp.ok) {
          const raw = await resp.arrayBuffer();
          return await this.ctx.decodeAudioData(raw);
        }
      } catch (_) {}
      return this._synth76DMinor(key);
    }

    _synth76DMinor(key) {
      // 76 BPM -> 1 拍 = 60/76 s，16 拍（4 小节）精确对齐，零接缝循环
      const sr = 22050;
      const beat = 60 / 76;
      const dur = beat * 16;
      const len = Math.round(sr * dur);
      const buf = this.ctx.createBuffer(1, len, sr);
      const out = buf.getChannelData(0);

      // D 小调进行：Dm - Bb - Gm - A7 (赫兹)
      const prog = [146.83, 116.54, 196.00, 110.00];
      const leadScale = [293.66, 329.63, 349.23, 440.00, 466.16, 554.37, 587.33]; // D4 E4 F4 A4 Bb4 C#5 D5
      const motifs = {
        zone1_city:   [0, 2, 3, 2, 0, 4, 3, 1],
        zone2_border: [0, 5, 4, 3, 2, 5, 3, 0],
        zone3_gothic: [0, 3, 5, 6, 5, 3, 2, 0],
        theater_nw:   [6, 4, 3, 2, 4, 3, 1, 0],
        theater_ne:   [3, 3, 5, 3, 4, 2, 5, 6],
        theater_sw:   [2, 4, 6, 4, 3, 5, 6, 3],
        theater_se:   [0, 0, 3, 5, 6, 5, 4, 3]
      };
      const motif = motifs[key] || motifs.zone1_city;

      for (let i = 0; i < len; i++) {
        const t = i / sr;
        const bar = Math.floor(t / (beat * 4)) % 4;
        const step = Math.floor(t / (beat * 0.5)) % 8;
        const stepPh = (t % (beat * 0.5)) / (beat * 0.5);
        const beatPh = (t % beat) / beat;
        const root = prog[bar];
        const mel = leadScale[motif[step]];

        let sig = 0;
        if (key === 'zone1_city') {
          // 外环暮色现代都市：温暖电钢铺底 + 柔和城市雨夜脉动
          const pad = Math.sin(TAU * root * t) * 0.14 + Math.sin(TAU * root * 1.5 * t) * 0.05;
          const rhodes = Math.sin(TAU * mel * t) * Math.exp(-stepPh * 3.2) * 0.07;
          sig = pad + rhodes;
        } else if (key === 'zone2_border') {
          // 中环扭曲边界：微失谐八音盒 + 弦乐滑音
          const pad = Math.sin(TAU * root * t) * 0.11 + Math.sin(TAU * (root * 1.498) * t) * 0.06;
          const box = (Math.sin(TAU * mel * 2 * t) + 0.3 * Math.sin(TAU * mel * 4.01 * t)) * Math.exp(-stepPh * 6.5) * 0.08;
          sig = pad + box;
        } else if (key === 'zone3_gothic') {
          // 内环哥德箱庭：管风琴五度叠置 + 低音踏板
          const org = Math.sin(TAU * root * 0.5 * t) * 0.12 + Math.sin(TAU * root * t) * 0.10 +
                      Math.sin(TAU * root * 1.5 * t) * 0.06 + Math.sin(TAU * root * 2 * t) * 0.04;
          const chime = Math.sin(TAU * mel * t) * Math.exp(-beatPh * 5) * 0.055;
          sig = org + chime;
        } else if (key === 'theater_nw') {
          // 西北枯萎温室：玻璃琴清冷泛音
          sig = Math.sin(TAU * root * t) * 0.09 +
                (Math.sin(TAU * mel * 2 * t) * 0.08 + Math.sin(TAU * mel * 3 * t) * 0.03) * Math.exp(-stepPh * 4.5);
        } else if (key === 'theater_ne') {
          // 东北停摆站台：钟楼黄铜摆锤钟鸣
          const tick = Math.exp(-beatPh * 18) * Math.sin(TAU * 1174.66 * t) * 0.07;
          const bell = (Math.sin(TAU * mel * t) + 0.45 * Math.sin(TAU * mel * 2.756 * t)) * Math.exp(-stepPh * 6) * 0.09;
          sig = Math.sin(TAU * root * t) * 0.08 + tick + bell;
        } else if (key === 'theater_sw') {
          // 西南破碎镜廊：三拍华尔兹弦乐颤音
          const vib = 1 + 0.004 * Math.sin(TAU * 5.2 * t);
          sig = Math.sin(TAU * root * t) * 0.09 + Math.sin(TAU * mel * vib * t) * (0.06 + 0.04 * Math.sin(TAU * beatPh));
        } else {
          // 东南暮色天台：哥德大圣堂管风琴轰鸣
          sig = Math.sin(TAU * root * 0.5 * t) * 0.14 + Math.sin(TAU * root * t) * 0.10 +
                Math.sin(TAU * mel * t) * 0.07 * (0.6 + 0.4 * Math.sin(TAU * 0.5 * t));
        }
        // 首尾 320 采样淡入淡出确保绝对无爆音
        const env = Math.min(1, i / 320, (len - 1 - i) / 320);
        out[i] = clamp(sig * env, -0.85, 0.85);
      }
      return buf;
    }

    update(playerX, playerY) {
      if (!this.initialized || !this.active || !this.ctx) return;
      const a = AM();
      if (a.settings && !a.settings.music) {
        this.fadeOutAll(0.25);
        return;
      }
      // 映射到 7200 × 7200 空间坐标
      const rw = Math.max(1, a.RW || 3072);
      const rh = Math.max(1, a.RH || 2304);
      const sx = (playerX / rw) * OW_AUDIO_SPACE.size;
      const sy = (playerY / rh) * OW_AUDIO_SPACE.size;

      const r = Math.hypot(sx - OW_AUDIO_SPACE.center.x, sy - OW_AUDIO_SPACE.center.y);

      // 第一层：同心圆三环平滑权重插值 (外环 2700~3600 | 中环 1500~2700 | 内环 850~1500)
      let w1 = 0, w2 = 0, w3 = 0;
      if (r >= 2700) {
        w1 = 1;
      } else if (r >= 1500) {
        const k = (r - 1500) / 1200;
        w1 = k;
        w2 = 1 - k;
      } else if (r >= 850) {
        const k = (r - 850) / 650;
        w2 = k;
        w3 = 1 - k;
      } else {
        w3 = 1;
      }

      // 第二层：四大卫星剧场靠近聚焦，进入核心 <550 最大，同时压低第一层至 15%
      let maxTh = 0;
      const thW = {};
      for (const th of OW_AUDIO_SPACE.theaters) {
        const d = Math.hypot(sx - th.x, sy - th.y);
        let tw = 0;
        if (d < OW_AUDIO_SPACE.influenceR) {
          tw = d <= OW_AUDIO_SPACE.coreR
            ? 1
            : 1 - (d - OW_AUDIO_SPACE.coreR) / (OW_AUDIO_SPACE.influenceR - OW_AUDIO_SPACE.coreR);
        }
        thW[th.key] = tw;
        if (tw > maxTh) maxTh = tw;
      }

      const l1Scale = 1 - maxTh * 0.85;
      const now = this.ctx.currentTime;
      const targets = {
        zone1_city:   w1 * l1Scale,
        zone2_border: w2 * l1Scale,
        zone3_gothic: w3 * l1Scale,
        theater_nw:   thW.theater_nw || 0,
        theater_ne:   thW.theater_ne || 0,
        theater_sw:   thW.theater_sw || 0,
        theater_se:   thW.theater_se || 0
      };
      this.lastWeights = targets;

      for (const k in targets) {
        const n = this.nodes[k];
        if (n) n.gain.gain.setTargetAtTime(targets[k], now, 0.25);
      }
    }

    setMasterVolume(vol) {
      this.masterVolume = clamp(vol, 0, 1);
      if (this.ctx && this.masterGain) {
        this.masterGain.gain.setTargetAtTime(this.masterVolume, this.ctx.currentTime, 0.25);
      }
    }

    fadeOutAll(duration = 0.8) {
      if (!this.ctx || !this.initialized) return;
      const now = this.ctx.currentTime;
      const tc = Math.max(0.05, duration / 3);
      for (const k in this.nodes) {
        this.nodes[k].gain.gain.setTargetAtTime(0, now, tc);
      }
    }
  }

  /* ========================================================================
     二、 离屏高精度程序化素材烘焙器 ProceduralAssetBaker & TheaterHighResModelBaker
          (claude_ave_mujica.txt & code_artifact_1.txt：严禁低模/简陋色块)
     ======================================================================== */
  function makeCanvas(w, h) {
    const c = document.createElement('canvas');
    c.width = w;
    c.height = h;
    return c;
  }

  const ProceduralAssetBaker = {
    atlas: {},
    baked: false,

    bakeAll() {
      if (this.baked) return this.atlas;
      this.baked = true;
      this.atlas.gothicLamp = this._bakeGothicLamp();
      this.atlas.modernLamp = this._bakeModernLamp();
      this.atlas.vending = this._bakeVendingMachine();
      this.atlas.roseThorns = this._bakeFractalThorns();
      this.atlas.brokenMask = this._bakeBrokenMask();
      this.atlas.brassGear = this._bakeBrassGear(112);
      this.atlas.baroqueMirror = this._bakeBaroqueMirror();
      this.atlas.velvetCurtain = this._bakeVelvetCurtain();
      this.atlas.birdcage = this._bakeGiantBirdcage();
      this.atlas.clockface = this._bakeRomanClockface(108);
      this.atlas.pipeOrgan = this._bakePipeOrgan();
      this.atlas.relayCore = this._bakeRelayCore();
      return this.atlas;
    },

    _bakeModernLamp() {
      const c = makeCanvas(44, 88), x = c.getContext('2d');
      const ao = x.createRadialGradient(22, 82, 2, 22, 82, 16);
      ao.addColorStop(0, 'rgba(0,0,0,0.6)'); ao.addColorStop(1, 'rgba(0,0,0,0)');
      x.fillStyle = ao; x.beginPath(); x.ellipse(22, 82, 14, 5, 0, 0, TAU); x.fill();
      const pole = x.createLinearGradient(19, 10, 25, 82);
      pole.addColorStop(0, '#5a6678'); pole.addColorStop(0.5, '#2b3342'); pole.addColorStop(1, '#141923');
      x.strokeStyle = pole; x.lineWidth = 3;
      x.beginPath(); x.moveTo(22, 82); x.bezierCurveTo(22, 54, 22, 32, 22, 16); x.bezierCurveTo(22, 11, 28, 10, 32, 12); x.stroke();
      const lg = x.createRadialGradient(32, 16, 1, 32, 16, 16);
      lg.addColorStop(0, '#fff7dc'); lg.addColorStop(0.35, 'rgba(243,156,18,0.75)'); lg.addColorStop(1, 'rgba(243,156,18,0)');
      x.fillStyle = lg; x.beginPath(); x.ellipse(32, 16, 15, 15, 0, 0, TAU); x.fill();
      return c;
    },

    _bakeVendingMachine() {
      const c = makeCanvas(40, 56), x = c.getContext('2d');
      const ao = x.createRadialGradient(20, 51, 2, 20, 51, 18);
      ao.addColorStop(0, 'rgba(0,0,0,0.65)'); ao.addColorStop(1, 'rgba(0,0,0,0)');
      x.fillStyle = ao; x.beginPath(); x.ellipse(20, 51, 16, 5, 0, 0, TAU); x.fill();
      const body = x.createLinearGradient(6, 6, 34, 50);
      body.addColorStop(0, '#cfd8e6'); body.addColorStop(0.6, '#7a889e'); body.addColorStop(1, '#394354');
      x.fillStyle = body;
      x.beginPath();
      x.moveTo(8, 8); x.bezierCurveTo(18, 7, 24, 7, 32, 8);
      x.bezierCurveTo(34, 24, 34, 36, 32, 50);
      x.bezierCurveTo(22, 51, 16, 51, 8, 50);
      x.bezierCurveTo(6, 36, 6, 24, 8, 8);
      x.fill();
      // 暖白荧光玻璃陈列窗
      const win = x.createLinearGradient(10, 12, 30, 32);
      win.addColorStop(0, '#fff9eb'); win.addColorStop(0.6, '#d9ecff'); win.addColorStop(1, '#8fb8e6');
      x.fillStyle = win;
      x.beginPath(); x.moveTo(10, 12); x.lineTo(30, 12); x.lineTo(30, 32); x.lineTo(10, 32); x.closePath(); x.fill();
      // 饮料罐微光细节
      for (let r = 0; r < 3; r++) {
        for (let cl = 0; cl < 4; cl++) {
          x.fillStyle = ['#c8304a', '#2b82c9', '#f0c040', '#58b878'][(r + cl) % 4];
          x.beginPath(); x.ellipse(13 + cl * 4.5, 16 + r * 5.5, 1.4, 2, 0, 0, TAU); x.fill();
        }
      }
      return c;
    },

    _bakeGothicLamp() {
      const c = makeCanvas(52, 96), x = c.getContext('2d');
      const ao = x.createRadialGradient(26, 88, 2, 26, 88, 18);
      ao.addColorStop(0, 'rgba(0,0,0,0.7)'); ao.addColorStop(1, 'rgba(0,0,0,0)');
      x.fillStyle = ao; x.beginPath(); x.ellipse(26, 88, 16, 6, 0, 0, TAU); x.fill();
      const mg = x.createLinearGradient(20, 18, 32, 88);
      mg.addColorStop(0, '#5a506a'); mg.addColorStop(0.5, '#25202e'); mg.addColorStop(1, '#0e0c14');
      x.strokeStyle = mg; x.lineWidth = 3.2;
      x.beginPath(); x.moveTo(26, 88); x.bezierCurveTo(23, 66, 29, 44, 26, 22); x.stroke();
      // 巴洛克对称铁艺卷草
      x.lineWidth = 1.6;
      for (const s of [-1, 1]) {
        x.beginPath();
        x.moveTo(26, 36);
        x.bezierCurveTo(26 + s * 14, 34, 26 + s * 18, 18, 26 + s * 9, 14);
        x.bezierCurveTo(26 + s * 3, 12, 26 + s * 5, 22, 26, 22);
        x.stroke();
      }
      const lg = x.createRadialGradient(26, 18, 1, 26, 18, 18);
      lg.addColorStop(0, '#fff7de'); lg.addColorStop(0.35, 'rgba(212,175,55,0.7)'); lg.addColorStop(1, 'rgba(158,11,26,0)');
      x.fillStyle = lg; x.beginPath(); x.ellipse(26, 18, 17, 17, 0, 0, TAU); x.fill();
      return c;
    },

    _bakeFractalThorns() {
      const c = makeCanvas(72, 52), x = c.getContext('2d');
      const branch = (x0, y0, x1, y1, depth) => {
        if (depth <= 0) return;
        x.strokeStyle = depth === 3 ? '#2c0d16' : depth === 2 ? '#541424' : '#7a1c2e';
        x.lineWidth = depth * 1.1;
        const cx = (x0 + x1) * 0.5 + (depth % 2 ? 10 : -10);
        const cy = (y0 + y1) * 0.5 - 7;
        x.beginPath(); x.moveTo(x0, y0); x.bezierCurveTo(cx, cy, cx + 2, cy - 2, x1, y1); x.stroke();
        // 蔷薇尖刺与花苞
        x.fillStyle = '#9e0b1a';
        x.beginPath(); x.moveTo(cx, cy); x.bezierCurveTo(cx - 2.5, cy - 5, cx + 2.5, cy - 5, cx + 3.5, cy + 1); x.fill();
        if (depth === 1) {
          x.fillStyle = '#c81d38';
          x.beginPath(); x.ellipse(x1, y1, 3.2, 2.4, 0.3, 0, TAU); x.fill();
        }
        branch(x1, y1, x1 + (depth % 2 ? 13 : -11), y1 - 8, depth - 1);
      };
      branch(6, 46, 36, 26, 3);
      branch(66, 44, 34, 22, 3);
      return c;
    },

    _bakeBrokenMask() {
      const c = makeCanvas(36, 36), x = c.getContext('2d');
      const g = x.createLinearGradient(6, 6, 30, 30);
      g.addColorStop(0, '#fcfaff'); g.addColorStop(0.65, '#d8d0e0'); g.addColorStop(1, '#7a7088');
      x.fillStyle = g;
      x.beginPath();
      x.moveTo(9, 10); x.bezierCurveTo(18, 5, 27, 10, 28, 19);
      x.bezierCurveTo(25, 29, 12, 30, 7, 20); x.bezierCurveTo(6, 15, 7, 12, 9, 10);
      x.fill();
      // 陶瓷裂纹与眼眶
      x.strokeStyle = '#1c1020'; x.lineWidth = 1.2;
      x.beginPath(); x.moveTo(18, 8); x.bezierCurveTo(15, 16, 20, 20, 16, 28); x.stroke();
      x.fillStyle = '#07050a';
      x.beginPath(); x.ellipse(13, 17, 2.8, 1.6, -0.22, 0, TAU); x.ellipse(23, 17, 2.8, 1.6, 0.22, 0, TAU); x.fill();
      return c;
    },

    _bakeBrassGear(sz) {
      const c = makeCanvas(sz, sz), x = c.getContext('2d');
      const cx = sz / 2, cy = sz / 2, rOut = sz * 0.45, rIn = sz * 0.35, teeth = 14;
      const g = x.createRadialGradient(cx - 8, cy - 8, 5, cx, cy, rOut);
      g.addColorStop(0, '#f8de88'); g.addColorStop(0.55, '#bd8e34'); g.addColorStop(1, '#543b10');
      x.fillStyle = g;
      x.beginPath();
      for (let i = 0; i < teeth; i++) {
        const a0 = (i / teeth) * TAU, a1 = ((i + 0.34) / teeth) * TAU;
        const a2 = ((i + 0.56) / teeth) * TAU, a3 = ((i + 0.86) / teeth) * TAU;
        if (i === 0) x.moveTo(cx + Math.cos(a0) * rIn, cy + Math.sin(a0) * rIn);
        x.lineTo(cx + Math.cos(a1) * rOut, cy + Math.sin(a1) * rOut);
        x.lineTo(cx + Math.cos(a2) * rOut, cy + Math.sin(a2) * rOut);
        x.lineTo(cx + Math.cos(a3) * rIn, cy + Math.sin(a3) * rIn);
      }
      x.closePath(); x.fill();
      x.strokeStyle = '#332208'; x.lineWidth = 1.6; x.stroke();
      // 镂空内环 + 辐条
      x.globalCompositeOperation = 'destination-out';
      for (let i = 0; i < 6; i++) {
        const a = (i / 6) * TAU;
        x.beginPath(); x.ellipse(cx + Math.cos(a) * rIn * 0.56, cy + Math.sin(a) * rIn * 0.56, rIn * 0.2, rIn * 0.14, a, 0, TAU); x.fill();
      }
      x.globalCompositeOperation = 'source-over';
      return c;
    },

    _bakeBaroqueMirror() {
      const c = makeCanvas(52, 82), x = c.getContext('2d');
      const fg = x.createLinearGradient(4, 4, 48, 78);
      fg.addColorStop(0, '#f5da82'); fg.addColorStop(0.5, '#b8862d'); fg.addColorStop(1, '#583c0e');
      x.strokeStyle = fg; x.lineWidth = 3.5;
      x.beginPath();
      x.moveTo(26, 7);
      x.bezierCurveTo(45, 7, 45, 26, 42, 72);
      x.bezierCurveTo(32, 77, 20, 77, 10, 72);
      x.bezierCurveTo(7, 26, 7, 7, 26, 7);
      x.stroke();
      const mg = x.createLinearGradient(10, 12, 42, 70);
      mg.addColorStop(0, 'rgba(150,130,190,0.48)'); mg.addColorStop(0.5, 'rgba(22,16,34,0.85)'); mg.addColorStop(1, 'rgba(158,11,26,0.42)');
      x.fillStyle = mg; x.fill();
      x.strokeStyle = 'rgba(255,255,255,0.55)'; x.lineWidth = 0.9;
      x.beginPath(); x.moveTo(34, 20); x.bezierCurveTo(25, 32, 23, 40, 14, 54); x.stroke();
      return c;
    },

    _bakeVelvetCurtain() {
      const c = makeCanvas(128, 192), x = c.getContext('2d');
      for (let i = 0; i < 5; i++) {
        const x0 = i * 25.6;
        const g = x.createLinearGradient(x0, 0, x0 + 25.6, 0);
        g.addColorStop(0, '#280206'); g.addColorStop(0.45, '#7a1c24');
        g.addColorStop(0.75, '#9e0b1a'); g.addColorStop(1, '#200104');
        x.fillStyle = g;
        x.beginPath();
        x.moveTo(x0, 0); x.lineTo(x0 + 25.6, 0);
        x.bezierCurveTo(x0 + 27, 64, x0 + 21, 128, x0 + 24, 182);
        x.bezierCurveTo(x0 + 13, 188, x0 + 6, 186, x0, 182);
        x.closePath(); x.fill();
      }
      x.strokeStyle = '#d4af37'; x.lineWidth = 1.5;
      for (let gx = 4; gx < 128; gx += 8) {
        x.beginPath(); x.moveTo(gx, 182); x.bezierCurveTo(gx - 1.5, 187, gx + 1.5, 189, gx, 192); x.stroke();
      }
      return c;
    },

    _bakeGiantBirdcage() {
      const c = makeCanvas(76, 96), x = c.getContext('2d');
      const g = x.createLinearGradient(12, 8, 64, 88);
      g.addColorStop(0, '#f6dc8a'); g.addColorStop(0.5, '#c99b3c'); g.addColorStop(1, '#684a16');
      x.strokeStyle = g; x.lineWidth = 1.8;
      // 穹顶贝塞尔铁艺栏杆
      for (let i = -3; i <= 3; i++) {
        x.beginPath();
        x.moveTo(38 + i * 9, 86);
        x.bezierCurveTo(38 + i * 10, 48, 38 + i * 7, 22, 38, 12);
        x.stroke();
      }
      x.beginPath(); x.ellipse(38, 86, 28, 7, 0, 0, TAU); x.stroke();
      x.beginPath(); x.ellipse(38, 48, 27, 6, 0, 0, TAU); x.stroke();
      // 底部枯萎白玫瑰
      x.fillStyle = '#e8e4f0';
      for (const [rx, ry] of [[24, 84], [48, 86], [36, 89]]) {
        x.beginPath(); x.ellipse(rx, ry, 4, 2.5, 0.2, 0, TAU); x.fill();
      }
      return c;
    },

    _bakeRomanClockface(sz) {
      const c = makeCanvas(sz, sz), x = c.getContext('2d');
      const cx = sz / 2, cy = sz / 2, r = sz * 0.44;
      const bg = x.createRadialGradient(cx, cy, 4, cx, cy, r);
      bg.addColorStop(0, '#1e1924'); bg.addColorStop(0.82, '#100c14'); bg.addColorStop(1, '#583e12');
      x.fillStyle = bg; x.beginPath(); x.ellipse(cx, cy, r, r, 0, 0, TAU); x.fill();
      x.strokeStyle = '#d4af37'; x.lineWidth = 2.5; x.stroke();
      const romans = ['XII', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI'];
      x.fillStyle = '#f2d98a'; x.font = 'bold 8px Cinzel,serif'; x.textAlign = 'center'; x.textBaseline = 'middle';
      for (let i = 0; i < 12; i++) {
        const a = (i / 12) * TAU - Math.PI / 2;
        x.fillText(romans[i], cx + Math.cos(a) * r * 0.78, cy + Math.sin(a) * r * 0.78);
      }
      return c;
    },

    _bakePipeOrgan() {
      const c = makeCanvas(96, 108), x = c.getContext('2d');
      for (let i = 0; i < 13; i++) {
        const px = 8 + i * 6.2;
        const ph = 42 + Math.sin((i / 12) * Math.PI) * 52;
        const g = x.createLinearGradient(px, 0, px + 5, 0);
        g.addColorStop(0, '#5a0e1a'); g.addColorStop(0.5, '#d4af37'); g.addColorStop(1, '#3c0810');
        x.fillStyle = g;
        x.beginPath();
        x.moveTo(px, 98); x.lineTo(px, 98 - ph);
        x.bezierCurveTo(px + 2.5, 94 - ph, px + 3.5, 94 - ph, px + 5, 98 - ph);
        x.lineTo(px + 5, 98); x.closePath(); x.fill();
      }
      x.strokeStyle = '#d4af37'; x.lineWidth = 2;
      x.beginPath(); x.moveTo(4, 98); x.bezierCurveTo(32, 95, 64, 95, 92, 98); x.stroke();
      return c;
    },

    _bakeRelayCore() {
      const c = makeCanvas(32, 44), x = c.getContext('2d');
      const g = x.createRadialGradient(16, 20, 2, 16, 20, 14);
      g.addColorStop(0, '#fff4dc'); g.addColorStop(0.45, '#e0283c'); g.addColorStop(1, 'rgba(158,11,26,0)');
      x.fillStyle = g; x.beginPath(); x.ellipse(16, 20, 14, 14, 0, 0, TAU); x.fill();
      x.strokeStyle = '#d4af37'; x.lineWidth = 1.6;
      x.beginPath(); x.moveTo(16, 6); x.bezierCurveTo(24, 16, 24, 26, 16, 36); x.bezierCurveTo(8, 26, 8, 16, 16, 6); x.stroke();
      return c;
    }
  };

  /* ========================================================================
     三、 无缝渐进大世界渲染器 SeamlessWorldRenderer
          (claude_ave_mujica.txt: 三层向心异变 + 4条巨型封印锁链 + 4卫星剧场外观)
     ======================================================================== */
  const SeamlessWorldRenderer = {
    brokenChains: {},

    getDistortionProgress(px, py) {
      const a = AM();
      const rw = Math.max(1, a.RW || 3072), rh = Math.max(1, a.RH || 2304);
      const sx = (px / rw) * 7200, sy = (py / rh) * 7200;
      const r = Math.hypot(sx - 3600, sy - 3600);
      // r=3600 -> 0.0 (外环现代都市), r=850 -> 1.0 (内环终幕剧场门口)
      return clamp((3600 - r) / (3600 - 850), 0, 1);
    },

    renderWorldOverlay(ctx, cam, t) {
      const a = AM();
      if (!isW1() || !a.G.ow || a.G.owArena || a.G.ow.indoor) return;
      const P = a.P;
      if (!P) return;
      const atlas = ProceduralAssetBaker.bakeAll();
      const prog = this.getDistortionProgress(P.x, P.y);
      const vw = a.VW || 512, vh = a.VH || 288;
      const o = a.G.ow;
      const ths = (o.I || []).filter(it => it.kind === 'theatre');
      const fin = ths.find(it => it.k === 5);

      ctx.save();

      // 1. 外环暮色现代都市暖黄路灯/贩卖机氛围点缀 (Distortion < 0.45)
      if (prog < 0.5) {
        const cityK = clamp(1 - prog / 0.5, 0, 1);
        const step = 148;
        const x0 = Math.floor(cam.x / step) * step;
        const y0 = Math.floor(cam.y / step) * step;
        for (let py = y0; py < cam.y + vh + step; py += step) {
          for (let px = x0; px < cam.x + vw + step; px += step) {
            const h = Math.abs(Math.sin(px * 0.017 + py * 0.031));
            if (h > 0.78) {
              ctx.globalAlpha = cityK * 0.85;
              ctx.drawImage(atlas.modernLamp, px - 22, py - 80, 32, 64);
            } else if (h < 0.14) {
              ctx.globalAlpha = cityK * 0.85;
              ctx.drawImage(atlas.vending, px - 16, py - 42, 28, 39);
            }
          }
        }
        // 外环偶尔飘过的暗红蔷薇花瓣
        ctx.globalAlpha = 0.75;
        for (let i = 0; i < 6; i++) {
          const rx = cam.x + ((i * 173 + t * 18) % vw + vw) % vw;
          const ry = cam.y + ((i * 97 + t * 11) % vh + vh) % vh;
          ctx.fillStyle = '#9e0b1a';
          ctx.beginPath(); ctx.ellipse(rx, ry, 2.2, 1.1, t * 2 + i, 0, TAU); ctx.fill();
        }
      }

      // 2. 中环现实剥落：哥德雕花路灯、发光白色提线、蔷薇荆棘与碎白瓷面具 (0.28 ~ 1.0)
      if (prog > 0.25) {
        const midK = clamp((prog - 0.25) / 0.45, 0, 1);
        // 紫黑色「忘却之雾」(#3B2D54)
        const fog = ctx.createRadialGradient(
          cam.x + vw * 0.5, cam.y + vh * 0.5, vw * 0.15,
          cam.x + vw * 0.5, cam.y + vh * 0.5, vw * 0.72
        );
        fog.addColorStop(0, 'rgba(59,45,84,0)');
        fog.addColorStop(1, `rgba(59,45,84,${(midK * 0.34).toFixed(3)})`);
        ctx.fillStyle = fog;
        ctx.fillRect(cam.x, cam.y, vw, vh);

        // 垂向夜空的发光白色人偶提线（正弦波随风摆动）
        ctx.strokeStyle = `rgba(245,245,247,${(midK * 0.36).toFixed(3)})`;
        ctx.lineWidth = 0.75;
        const sStep = 64;
        const sx0 = Math.floor(cam.x / sStep) * sStep;
        for (let sx = sx0; sx < cam.x + vw + sStep; sx += sStep) {
          const sway = Math.sin(t * 1.5 + sx * 0.03) * 6;
          ctx.beginPath();
          ctx.moveTo(sx, cam.y);
          ctx.bezierCurveTo(sx + sway, cam.y + vh * 0.35, sx - sway, cam.y + vh * 0.7, sx + sway * 0.4, cam.y + vh);
          ctx.stroke();
        }

        // 中环破碎白瓷面具与雕花路灯
        const mStep = 176;
        const mx0 = Math.floor(cam.x / mStep) * mStep;
        const my0 = Math.floor(cam.y / mStep) * mStep;
        for (let py = my0; py < cam.y + vh + mStep; py += mStep) {
          for (let px = mx0; px < cam.x + vw + mStep; px += mStep) {
            const h = Math.abs(Math.cos(px * 0.023 - py * 0.019));
            ctx.globalAlpha = midK * 0.82;
            if (h > 0.82) ctx.drawImage(atlas.gothicLamp, px - 18, py - 68, 36, 68);
            else if (h < 0.22) ctx.drawImage(atlas.brokenMask, px - 10, py - 10, 18, 18);
          }
        }
      }

      // 3. 四座卫星剧场专属巴洛克外观装饰 (NW鸟笼 / NE钟楼齿轮 / SW镜廊 / SE管风琴)
      ctx.globalAlpha = 0.92;
      for (const sat of ths) {
        if (Math.abs(sat.x - P.x) > vw * 0.95 || Math.abs(sat.y - P.y) > vh * 0.95) continue;
        if (sat.k === 1) {
          ctx.drawImage(atlas.birdcage, sat.x - 42, sat.y - 54, 34, 42);
          ctx.drawImage(atlas.roseThorns, sat.x + 12, sat.y - 8, 36, 26);
        } else if (sat.k === 2) {
          ctx.save(); ctx.translate(sat.x + 30, sat.y - 34); ctx.rotate(t * 0.35);
          ctx.drawImage(atlas.brassGear, -20, -20, 40, 40); ctx.restore();
          ctx.drawImage(atlas.clockface, sat.x - 44, sat.y - 52, 34, 34);
        } else if (sat.k === 3) {
          ctx.drawImage(atlas.baroqueMirror, sat.x - 44, sat.y - 46, 26, 42);
          ctx.drawImage(atlas.baroqueMirror, sat.x + 22, sat.y - 46, 26, 42);
        } else if (sat.k === 4) {
          ctx.drawImage(atlas.pipeOrgan, sat.x - 48, sat.y - 60, 42, 48);
          ctx.drawImage(atlas.roseThorns, sat.x + 14, sat.y - 8, 34, 24);
        } else if (sat.k === 5) {
          // 中心终幕剧场旋转巨型齿轮与猩红脉动光环
          ctx.save(); ctx.translate(sat.x, sat.y - 46); ctx.rotate(-t * 0.22);
          ctx.globalAlpha = 0.5;
          ctx.drawImage(atlas.brassGear, -34, -34, 68, 68);
          ctx.restore();
        }
      }

      // 4. 四条巨型宿命封印锁链（从 4 座卫星剧场连向正中心终幕剧场；通关后崩断化为金色光尘）
      if (fin) {
        for (const sat of ths) {
          if (sat.k === 5) continue;
          const done = typeof a.owIsDone === 'function' ? a.owIsDone(sat.k) : !!sat.done;
          if (done) {
            if (!this.brokenChains[sat.k] && typeof a.burst === 'function') {
              this.brokenChains[sat.k] = 1;
              a.burst(fin.x, fin.y - 20, 28, ['#d4af37', '#fff4cc', '#9e0b1a'], 90, 1.2);
            }
            continue;
          }
          this._drawGiantChain(ctx, sat.x, sat.y - 14, fin.x, fin.y - 24, cam, vw, vh, t);
        }
      }

      // 5. 随 distortionProgress 平滑收紧的电影级暗角
      const vig = ctx.createRadialGradient(
        cam.x + vw * 0.5, cam.y + vh * 0.5, vw * (0.46 - prog * 0.16),
        cam.x + vw * 0.5, cam.y + vh * 0.5, vw * 0.74
      );
      vig.addColorStop(0, 'rgba(6,6,9,0)');
      vig.addColorStop(1, `rgba(6,6,9,${(0.16 + prog * 0.42).toFixed(3)})`);
      ctx.fillStyle = vig;
      ctx.fillRect(cam.x, cam.y, vw, vh);

      ctx.restore();
    },

    _drawGiantChain(ctx, x0, y0, x1, y1, cam, vw, vh, t) {
      if (Math.max(x0, x1) < cam.x - 40 || Math.min(x0, x1) > cam.x + vw + 40 ||
          Math.max(y0, y1) < cam.y - 40 || Math.min(y0, y1) > cam.y + vh + 40) return;
      const dx = x1 - x0, dy = y1 - y0, len = Math.hypot(dx, dy);
      if (len < 16) return;
      const ux = dx / len, uy = dy / len, ang = Math.atan2(dy, dx);
      const step = 15;
      ctx.save();
      for (let d = 24; d < len - 24; d += step) {
        const px = x0 + ux * d, py = y0 + uy * d;
        if (px < cam.x - 24 || px > cam.x + vw + 24 || py < cam.y - 24 || py > cam.y + vh + 24) continue;
        const odd = Math.floor(d / step) % 2;
        const glowK = 0.55 + 0.35 * Math.sin(t * 2.8 - d * 0.035);
        // 暗部投影
        ctx.strokeStyle = 'rgba(0,0,0,0.55)';
        ctx.lineWidth = 3.6;
        ctx.beginPath(); ctx.ellipse(px + 1, py + 3, 7.5, odd ? 3.8 : 2.6, ang, 0, TAU); ctx.stroke();
        // 金属高光锁环
        ctx.strokeStyle = odd ? `rgba(212,175,55,${(0.7 * glowK).toFixed(3)})` : `rgba(165,128,48,${(0.65 * glowK).toFixed(3)})`;
        ctx.lineWidth = 2.0;
        ctx.beginPath(); ctx.ellipse(px, py, 7.5, odd ? 3.8 : 2.6, ang, 0, TAU); ctx.stroke();
      }
      ctx.restore();
    }
  };

  /* ========================================================================
     四、 正中心最终镜面剧场渲染器 GrandTheaterStageRenderer
          (claude_ave_mujica.txt: 实时镜面地板倒影 + 体积聚光灯 + 齿轮 + 前景天鹅绒帷幕)
     ======================================================================== */
  const GrandTheaterStageRenderer = {
    petals: Array.from({ length: 34 }, (_, i) => ({
      x: (i * 61) % 880,
      y: (i * 107) % 520,
      vx: -9 + (i % 5) * 4.5,
      vy: 14 + (i % 4) * 6,
      ph: i * 0.73,
      gold: i % 4 === 0
    })),

    _isGrandStage() {
      const a = AM();
      if (!isW1() || !a.G || a.G.state !== 'play') return false;
      return typeof a.inMasque === 'function' ? a.inMasque() : a.G.act === 5;
    },

    renderStageUnder(ctx, t) {
      if (!this._isGrandStage()) return;
      const a = AM();
      const atlas = ProceduralAssetBaker.bakeAll();
      const rw = a.RW || 512, rh = a.RH || 288;
      ctx.save();

      // 1. 舞台深处互相啮合旋转的巨型鎏金齿轮阵列
      ctx.globalAlpha = 0.24;
      for (const [gx, gy, sz, spd] of [
        [rw * 0.20, rh * 0.24, 96, 0.26],
        [rw * 0.80, rh * 0.24, 96, -0.26],
        [rw * 0.50, rh * 0.17, 126, 0.16]
      ]) {
        ctx.save(); ctx.translate(gx, gy); ctx.rotate(t * spd);
        ctx.drawImage(atlas.brassGear, -sz / 2, -sz / 2, sz, sz);
        ctx.restore();
      }

      // 2. 地面旋转鎏金巴洛克星象法阵
      ctx.save();
      ctx.translate(rw * 0.5, rh * 0.56);
      ctx.rotate(t * 0.18);
      ctx.strokeStyle = 'rgba(212,175,55,0.22)';
      ctx.lineWidth = 1.2;
      ctx.beginPath(); ctx.ellipse(0, 0, 96, 56, 0, 0, TAU); ctx.stroke();
      for (let i = 0; i < 6; i++) {
        const a0 = (i / 6) * TAU, a1 = ((i + 2) / 6) * TAU;
        ctx.beginPath(); ctx.moveTo(Math.cos(a0) * 92, Math.sin(a0) * 54); ctx.lineTo(Math.cos(a1) * 92, Math.sin(a1) * 54); ctx.stroke();
      }
      ctx.restore();

      // 3. 实时黑曜石镜面垂直翻转倒影（玩家 + 同伴）
      const P = a.P, ART = a.ART, ch = a.ch;
      if (P && ART && ART.fr && ch) {
        const drawMirrorChar = (id, x, y, face) => {
          const fr = ART.fr[id];
          if (!fr || !fr.idle || !fr.idle[0]) return;
          ctx.save();
          ctx.globalAlpha = 0.24;
          ctx.translate(x, y + 3);
          ctx.scale((face || 1) * 0.5, -0.42);
          ctx.drawImage(fr.idle[0], -54, -72, 108, 72);
          ctx.restore();
        };
        drawMirrorChar(ch().id, P.x, P.y, P.face);
        for (const al of (a.G.allies || [])) {
          if (!al.down) drawMirrorChar(al.id, al.x, al.y, al.face);
        }
      }
      ctx.restore();
    },

    renderStageOver(ctx, cam, t) {
      if (!this._isGrandStage()) return;
      const a = AM();
      const atlas = ProceduralAssetBaker.bakeAll();
      const vw = a.VW || 512, vh = a.VH || 288, P = a.P;
      ctx.save();

      // 1. 体积圆锥聚光灯光柱（lighter）+ 漂浮金色微尘
      ctx.globalCompositeOperation = 'lighter';
      const beams = [
        { x: P ? P.x : cam.x + vw * 0.5, col: 'rgba(245,245,247,0.13)' },
        { x: cam.x + vw * 0.5 + Math.sin(t * 0.75) * 110, col: 'rgba(158,11,26,0.18)' },
        { x: cam.x + vw * 0.5 - Math.sin(t * 0.62) * 110, col: 'rgba(212,175,55,0.11)' }
      ];
      for (const b of beams) {
        const sg = ctx.createLinearGradient(b.x, cam.y, b.x, cam.y + vh);
        sg.addColorStop(0, b.col); sg.addColorStop(1, 'rgba(0,0,0,0)');
        ctx.fillStyle = sg;
        ctx.beginPath();
        ctx.moveTo(b.x - 14, cam.y); ctx.lineTo(b.x + 14, cam.y);
        ctx.lineTo(b.x + 88, cam.y + vh); ctx.lineTo(b.x - 88, cam.y + vh);
        ctx.closePath(); ctx.fill();
      }
      ctx.globalCompositeOperation = 'source-over';

      // 2. 前景多褶皱猩红天鹅绒帷幕（呼吸摆动）
      const sway = Math.sin(t * 1.15) * 3.5;
      ctx.globalAlpha = 0.78;
      ctx.drawImage(atlas.velvetCurtain, cam.x - 12 + sway, cam.y, 46, vh * 0.92);
      ctx.drawImage(atlas.velvetCurtain, cam.x + vw - 34 - sway, cam.y, 46, vh * 0.92);

      // 3. 3D 翻转暗红蔷薇花瓣与金色箔片风暴
      ctx.globalAlpha = 0.88;
      for (const p of this.petals) {
        const px = cam.x + ((p.x + t * p.vx * 2.2) % vw + vw) % vw;
        const py = cam.y + ((p.y + t * p.vy * 2.2) % vh + vh) % vh;
        const flip = Math.cos(t * 3.2 + p.ph);
        ctx.fillStyle = p.gold ? '#d4af37' : '#9e0b1a';
        ctx.beginPath();
        ctx.ellipse(px, py, 2.6, Math.max(0.55, Math.abs(flip) * 2.3), t + p.ph, 0, TAU);
        ctx.fill();
      }
      ctx.restore();
    }
  };

  /* ========================================================================
     五、 多角色开局重玩轮换 & 五座无缝室内箱庭管理器
          (code_artifact_1.txt / code_artifact_2.txt)
     ======================================================================== */
  const TheaterAssignmentManager = {
    baseMapping: { 1: 'mortis', 2: 'timoris', 3: 'amoris', 4: 'oblivionis' },
    starterImprints: {
      doloris: 'E06',    // 仰望星空的窗台
      oblivionis: 'E02', // 退团通知书
      mortis: 'E03',     // 无声的便当盒
      timoris: 'E04',    // 练习室的节拍器
      amoris: 'E09'      // 手机屏幕的微光
    },
    quadrants: {
      doloris:    { name: 'south', fx: 0.50, fy: 0.89 },
      mortis:     { name: 'nw',    fx: 0.14, fy: 0.16 },
      timoris:    { name: 'ne',    fx: 0.86, fy: 0.16 },
      amoris:     { name: 'sw',    fx: 0.14, fy: 0.84 },
      oblivionis: { name: 'se',    fx: 0.86, fy: 0.84 }
    },

    assignForStarter(starterCharacterId) {
      const a = AM();
      const id = (a.BASEOF && a.BASEOF[starterCharacterId]) || starterCharacterId || 'doloris';
      const assignment = { ...this.baseMapping };
      let dolorisReplacedAct = 0;

      if (id !== 'doloris') {
        for (const k of [1, 2, 3, 4]) {
          if (assignment[k] === id) {
            assignment[k] = 'doloris';
            dolorisReplacedAct = k;
            break;
          }
        }
      }

      const seed = (Date.now() ^ Math.floor(Math.random() * 999999)) >>> 0;
      const secretSeeds = {};
      for (let k = 1; k <= 5; k++) {
        const s0 = (seed + k * 7919) % 3;
        secretSeeds[k] = [s0, (s0 + 1) % 3]; // 每座剧场 3 处密室接口激活 2 处
      }

      return {
        starterId: id,
        assignment,
        dolorisReplacedAct,
        dolorisAffix: dolorisReplacedAct ? '【Doloris 替代异化】猩红蔷薇藤蔓 · 追踪聚光灯 · 共鸣音波陷阱' : null,
        spawnQuadrant: this.quadrants[id] || this.quadrants.doloris,
        starterImprintId: this.starterImprints[id] || 'E06',
        encoreSeed: seed,
        secretSeeds
      };
    }
  };

  const TheaterInteriorGenerator = {
    specs: {
      1: {
        name: '枯萎温室与鸟笼',
        mainHall: '碎裂玻璃穹顶 · 巨型鎏金铁艺鸟笼',
        secretName: '双生人偶镜室',
        secretHint: '击碎白蔷薇荆棘封死的拱门，进入【双生人偶镜室】'
      },
      2: {
        name: '停摆站台与钟楼',
        mainHall: '悬浮罗马数字表盘与黄铜巨钟摆',
        secretName: '雇佣兵暗库',
        secretHint: '拉动发条拉杆使表盘停在 12:00，开启【雇佣兵暗库】'
      },
      3: {
        name: '破碎中庭与镜廊',
        mainHall: '凝固自动扶梯阶梯舞台与巴洛克落地镜',
        secretName: '虚荣聚光密室',
        secretHint: '击碎倒影中没有玩家的伪装镜，穿入【虚荣聚光密室】'
      },
      4: {
        name: '暮色天台与管风琴',
        mainHall: '高耸猩红鎏金管风琴与夜空提线',
        secretName: '造物主暗室',
        secretHint: '推动倒置书架后的凸出琴键，打开【造物主暗室】'
      },
      5: {
        name: '猩红畸变·万面假面神殿',
        mainHall: '万面猩红圣殿',
        secretName: '终焉镜渊密室',
        secretHint: '向黑曜石倒影中敞开大门的死墙冲刺，获取【终焉的假面神明】'
      }
    },

    // 在 thBuild 生成室内箱庭后，注入：动态揭幕遮罩状态、提线中继核心、隐藏密室接口、巡逻守卫与三残页/提词人交互点
    decorateTheater(T, k) {
      const a = AM();
      if (!T || !T.rooms || !T.rooms.length) return;
      const spec = this.specs[k] || this.specs[1];
      T.v3Spec = spec;
      T.v3RoomAlpha = {}; // room.i -> 0..1 (1=遮罩覆盖, 0=已揭幕)
      for (const r of T.rooms) {
        T.v3RoomAlpha[r.i] = r.type === 'foyer' ? 0 : 1;
      }

      // 1. 在 2 个侧室放置可破坏的「提线中继核心」：破坏后削弱主厅敌人 20% 生命
      const sides = T.rooms.filter(r => r.type !== 'foyer' && r.type !== 'stage' && r.type !== 'hall');
      T.v3Relays = [];
      for (let i = 0; i < Math.min(2, sides.length); i++) {
        const r = sides[i];
        T.v3Relays.push({
          id: i, x: r.cx * 16, y: r.cy * 16, hp: 60, maxHp: 60, broken: false, room: r.i
        });
      }

      // 2. 放置「再演 Encore」隐藏密室触发机关（交互解锁，赠送 3~4 阶假面强化）
      const secRoom = sides[sides.length - 1] || T.rooms[0];
      T.v3Secret = {
        x: (secRoom.x0 + 1.5) * 16,
        y: (secRoom.y0 + 1.5) * 16,
        room: secRoom.i,
        opened: false,
        name: spec.secretName,
        hint: spec.secretHint,
        isFinal: k === 5
      };

      // 3. 在侧室放置巡逻提灯守卫（PatrolGuardAI）
      T.v3Patrols = [];
      for (let i = 0; i < Math.min(3, sides.length); i++) {
        const r = sides[i];
        T.v3Patrols.push({
          x: (r.x0 + 2) * 16,
          y: r.cy * 16,
          x0: (r.x0 + 1.5) * 16,
          x1: (r.x1 - 1.5) * 16,
          dir: 1,
          ang: 0,
          alert: 0,
          room: r.i
        });
      }

      // 4. 在对应剧场放置《被涂改的终幕残页》与「无名提词人」(code_artifact_3.txt)
      T.v3MetaSpots = [];
      const metaRoom = sides[0] || T.rooms[0];
      if (k === 1 || k === 3) {
        // 残页 I《被划掉的悲叹》（废弃化妆间）
        T.v3MetaSpots.push({
          kind: 'page1', x: (metaRoom.cx + 1) * 16, y: (metaRoom.cy + 1) * 16,
          label: '残页 I《被划掉的悲叹》'
        });
      }
      if (k === 2 || k === 4) {
        // 残页 II《被重写的热爱》（静谧镜廊：不碎镜离开房间生效）
        T.v3MetaSpots.push({
          kind: 'page2', x: (metaRoom.cx - 1) * 16, y: (metaRoom.cy + 1) * 16,
          room: metaRoom.i,
          label: '残页 II《被重写的热爱》'
        });
      }
      if (k === 5) {
        // 残页 III《空白的谢幕词》在终幕长廊 + 无名提词人在舞台乐池阴影处
        const hall = T.rooms.find(r => r.type === 'hall') || metaRoom;
        const stg = T.rooms.find(r => r.type === 'stage') || T.rooms[T.rooms.length - 1];
        T.v3MetaSpots.push({
          kind: 'page3', x: hall.cx * 16, y: (hall.y0 + 2) * 16,
          label: '残页 III《空白的谢幕词》'
        });
        T.v3MetaSpots.push({
          kind: 'prompter', x: (stg.x0 + 2.5) * 16, y: (stg.y1 - 2) * 16,
          label: '无名提词人（乐池阴影）'
        });
      }
    }
  };

  /* ========================================================================
     六、 零加载动态屋顶揭幕、中继核心与巡逻警戒渲染/更新系统 SeamlessInteriorRenderer
     ======================================================================== */
  const SeamlessInteriorRenderer = {
    updateIndoor(dt) {
      const a = AM();
      if (!isW1() || !a.G || !a.G.ow || !a.G.ow.indoor) return;
      const T = a.G.ow, P = a.P;
      if (!T.rooms || !T.v3RoomAlpha) return;

      // 1. 动态屋顶揭幕遮罩 (0.35s 平滑淡出)
      const ptx = clamp(Math.floor(P.x / 16), 0, (a.OWW || 80) - 1);
      const pty = clamp(Math.floor(P.y / 16), 0, (a.OWH || 60) - 1);
      const curRoom = T.roomAt ? T.roomAt[pty * (a.OWW || 80) + ptx] : -1;

      for (const r of T.rooms) {
        if (r.i === curRoom) {
          T.v3RoomAlpha[r.i] = Math.max(0, (T.v3RoomAlpha[r.i] ?? 1) - dt / 0.35);
        }
      }

      // 检查残页 II「不碎镜离开房间」条件
      if (global.V3CombatNarrative) {
        const meta = global.V3CombatNarrative.MetaEndingManager;
        if (meta.state.readingPage2Room != null && curRoom !== meta.state.readingPage2Room && !meta.state.pages[2]) {
          meta.collectPage(2);
          meta.state.readingPage2Room = null;
        }
      }

      // 2. 巡逻提灯守卫更新（扇形光锥检测）
      for (const g of (T.v3Patrols || [])) {
        g.x += g.dir * 24 * dt;
        if (g.x >= g.x1) { g.x = g.x1; g.dir = -1; }
        if (g.x <= g.x0) { g.x = g.x0; g.dir = 1; }
        g.ang = g.dir > 0 ? 0 : Math.PI;
        const dx = P.x - g.x, dy = P.y - g.y, dist = Math.hypot(dx, dy);
        const da = Math.abs(Math.atan2(Math.sin(Math.atan2(dy, dx) - g.ang), Math.cos(Math.atan2(dy, dx) - g.ang)));
        if (dist < 64 && da < 0.45 && !P.down) {
          if (g.alert <= 0 && typeof a.toast === 'function') {
            a.toast('被提灯巡逻守卫发现了！猩红聚光灯锁定！');
          }
          g.alert = 3.5;
        } else {
          g.alert = Math.max(0, g.alert - dt);
        }
      }

      // 3. 提线中继核心受玩家近战/弹幕破坏判定
      for (const rc of (T.v3Relays || [])) {
        if (rc.broken) continue;
        // 玩家靠近攻击或子弹命中均可摧毁
        for (const b of (a.G.pb || [])) {
          if (!b.dead && Math.hypot(b.x - rc.x, b.y - rc.y) < 18) {
            rc.hp -= (b.dmg || 15);
            b.dead = 1;
          }
        }
        if (P.act && P.act.n === 'melee' && Math.hypot(P.x - rc.x, P.y - rc.y) < 34) {
          rc.hp -= 25 * dt * 8;
        }
        if (rc.hp <= 0) {
          rc.broken = true;
          if (typeof a.burst === 'function') a.burst(rc.x, rc.y - 8, 22, ['#d4af37', '#e0283c', '#fff'], 80, 0.7);
          if (typeof a.toast === 'function') a.toast('摧毁了「提线中继核心」！主大厅守卫被削弱！');
          // 削弱当前剧场内所有活着的敌人
          for (const e of (a.G.en || [])) {
            if (!e.dead && !e.boss) e.hp = Math.max(1, e.hp * 0.8);
          }
        }
      }
    },

    offerIndoorInteractions(iaOffer) {
      const a = AM();
      if (!isW1() || !a.G || !a.G.ow || !a.G.ow.indoor || !iaOffer) return;
      const T = a.G.ow, P = a.P;

      // 1. 隐藏密室机关交互
      if (T.v3Secret && !T.v3Secret.opened) {
        const s = T.v3Secret;
        const d2 = (P.x - s.x) ** 2 + (P.y - s.y) ** 2;
        if (d2 < 34 * 34) {
          iaOffer(d2, `开启密室 · ${s.name}`, () => {
            s.opened = true;
            if (typeof a.burst === 'function') a.burst(s.x, s.y - 10, 32, ['#d4af37', '#fff', '#9e0b1a'], 95, 0.9);
            if (typeof a.toast === 'function') a.toast(`发现隐藏密室【${s.name}】！`);
            if (global.V3CombatNarrative) {
              const pool = global.V3CombatNarrative.EnhancementPoolManager;
              const minTier = s.isFinal ? 4 : 3;
              const choices = pool.rollChoices(3, a.G.ups || {}, minTier);
              if (choices.length && typeof a.openModal === 'function') {
                a.openModal('reward', `<h3>密室 · ${s.name}</h3><p class="sub">${s.hint}</p><div class="cards">${choices.map((u, i) => `<button class="card r${u.r}" data-i="${i}"><span class="ic">${u.ic}</span><b>${u.n}<span class="rt">${u.tierName}</span></b><span class="d">${u.d}</span></button>`).join('')}</div>`);
                a.panel.querySelectorAll('.card').forEach(btn => btn.onclick = () => {
                  a.applyUp(choices[+btn.dataset.i]);
                  a.closeModal();
                });
              }
            }
          }, s.x, s.y - 20);
        }
      }

      // 2. 第三结局三残页 & 无名提词人交互
      if (global.V3CombatNarrative && T.v3MetaSpots) {
        const meta = global.V3CombatNarrative.MetaEndingManager;
        for (const sp of T.v3MetaSpots) {
          const d2 = (P.x - sp.x) ** 2 + (P.y - sp.y) ** 2;
          if (d2 > 34 * 34) continue;
          if (sp.kind === 'page1' && !meta.state.pages[1]) {
            iaOffer(d2, `阅读 ${sp.label}`, () => meta.startReadingPage1(), sp.x, sp.y - 18);
          } else if (sp.kind === 'page2' && !meta.state.pages[2]) {
            iaOffer(d2, `阅读 ${sp.label}`, () => meta.startReadingPage2(sp.room), sp.x, sp.y - 18);
          } else if (sp.kind === 'page3' && !meta.state.pages[3]) {
            iaOffer(d2, `拾取 ${sp.label}`, () => meta.collectPage(3), sp.x, sp.y - 18);
          } else if (sp.kind === 'prompter') {
            iaOffer(d2, '与「无名提词人」低语', () => meta.talkToPrompter(), sp.x, sp.y - 22);
          }
        }
      }
    },

    renderRevealAndPatrol(ctx, cam, t) {
      const a = AM();
      if (!isW1() || !a.G || !a.G.ow || !a.G.ow.indoor) return;
      const T = a.G.ow, P = a.P;
      const atlas = ProceduralAssetBaker.bakeAll();
      ctx.save();

      // 1. 中心终幕剧场【猩红畸变·万面假面神殿】活体猩红呼吸脉动 & 追踪视线的百面瓷墙
      if (T.isTh === 5) {
        const pulse = 0.08 + 0.06 * Math.sin(t * 1.8);
        ctx.fillStyle = `rgba(158,11,26,${pulse.toFixed(3)})`;
        ctx.fillRect(cam.x, cam.y, a.VW || 512, a.VH || 288);
        // 墙壁四周镶嵌的追踪视线白色瓷娃娃假面
        for (const r of (T.rooms || [])) {
          if (T.v3RoomAlpha && T.v3RoomAlpha[r.i] > 0.7) continue;
          const wy = r.y0 * 16 - 10;
          for (let wx = r.x0 * 16 + 20; wx < r.x1 * 16 - 20; wx += 44) {
            if (wx < cam.x - 20 || wx > cam.x + (a.VW || 512) + 20 || wy < cam.y - 20 || wy > cam.y + (a.VH || 288) + 20) continue;
            ctx.fillStyle = '#ece6f0';
            ctx.beginPath(); ctx.ellipse(wx, wy, 5, 6.5, 0, 0, TAU); ctx.fill();
            // 眼眶红点微幅追踪玩家坐标
            const ang = Math.atan2(P.y - wy, P.x - wx);
            const ex = Math.cos(ang) * 1.1, ey = Math.sin(ang) * 0.9;
            ctx.fillStyle = '#9e0b1a';
            ctx.beginPath(); ctx.arc(wx - 2 + ex, wy - 1 + ey, 0.9, 0, TAU); ctx.arc(wx + 2 + ex, wy - 1 + ey, 0.9, 0, TAU); ctx.fill();
          }
        }
      }

      // 2. 渲染提线中继核心
      for (const rc of (T.v3Relays || [])) {
        if (rc.broken) continue;
        ctx.drawImage(atlas.relayCore, rc.x - 12, rc.y - 28 + Math.sin(t * 4) * 2, 24, 32);
      }

      // 3. 渲染隐藏密室微光裂纹接口
      if (T.v3Secret && !T.v3Secret.opened) {
        const s = T.v3Secret;
        ctx.globalCompositeOperation = 'lighter';
        ctx.strokeStyle = `rgba(212,175,55,${(0.45 + 0.35 * Math.sin(t * 3)).toFixed(3)})`;
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        ctx.moveTo(s.x - 6, s.y - 14); ctx.bezierCurveTo(s.x, s.y - 4, s.x - 3, s.y + 4, s.x + 5, s.y + 10);
        ctx.stroke();
        ctx.globalCompositeOperation = 'source-over';
      }

      // 4. 渲染第三结局残页 & 无名提词人标记
      if (T.v3MetaSpots) {
        for (const sp of T.v3MetaSpots) {
          const isPrompter = sp.kind === 'prompter';
          ctx.fillStyle = isPrompter ? '#2a1834' : '#f4e8c8';
          ctx.beginPath();
          if (isPrompter) {
            ctx.ellipse(sp.x, sp.y - 10, 7, 11, 0, 0, TAU);
          } else {
            ctx.rect(sp.x - 5, sp.y - 6 + Math.sin(t * 3) * 1.5, 10, 12);
          }
          ctx.fill();
          ctx.strokeStyle = '#e0283c';
          ctx.lineWidth = 1;
          ctx.stroke();
        }
      }

      // 5. 渲染巡逻提灯守卫 + 柔和扇形视野光锥 / 猩红警戒聚光灯
      for (const g of (T.v3Patrols || [])) {
        if (T.v3RoomAlpha && T.v3RoomAlpha[g.room] > 0.7) continue;
        const cone = ctx.createRadialGradient(g.x, g.y - 6, 2, g.x, g.y - 6, 62);
        cone.addColorStop(0, g.alert > 0 ? 'rgba(224,40,60,0.42)' : 'rgba(246,220,138,0.28)');
        cone.addColorStop(1, 'rgba(0,0,0,0)');
        ctx.fillStyle = cone;
        ctx.beginPath();
        ctx.moveTo(g.x, g.y - 6);
        ctx.arc(g.x, g.y - 6, 62, g.ang - 0.45, g.ang + 0.45);
        ctx.closePath(); ctx.fill();
        // 提灯人偶轮廓
        ctx.fillStyle = '#1a101e';
        ctx.beginPath(); ctx.ellipse(g.x, g.y - 8, 4.5, 7.5, 0, 0, TAU); ctx.fill();
        ctx.fillStyle = g.alert > 0 ? '#ff3a50' : '#ffd27a';
        ctx.beginPath(); ctx.arc(g.x + g.dir * 5, g.y - 9, 2.2, 0, TAU); ctx.fill();
      }

      // 6. 动态屋顶/帷幕揭幕遮罩 (DynamicRoomReveal)
      if (T.v3RoomAlpha) {
        for (const r of (T.rooms || [])) {
          const al = T.v3RoomAlpha[r.i];
          if (!al || al <= 0.01) continue;
          ctx.fillStyle = `rgba(9,6,14,${(al * 0.88).toFixed(3)})`;
          ctx.fillRect(r.x0 * 16, r.y0 * 16, r.w * 16, r.h * 16);
          ctx.strokeStyle = `rgba(212,175,55,${(al * 0.25).toFixed(3)})`;
          ctx.lineWidth = 1;
          ctx.strokeRect(r.x0 * 16 + 2, r.y0 * 16 + 2, r.w * 16 - 4, r.h * 16 - 4);
        }
      }

      ctx.restore();
    }
  };

  /* ========================================================================
     挂载导出
     ======================================================================== */
  global.V3WorldAudio = {
    OVERWORLD_AUDIO_TRACKS,
    OverworldAudioManager: new OverworldAudioManager(),
    ProceduralAssetBaker,
    SeamlessWorldRenderer,
    GrandTheaterStageRenderer,
    TheaterAssignmentManager,
    TheaterInteriorGenerator,
    SeamlessInteriorRenderer
  };
})(window);
