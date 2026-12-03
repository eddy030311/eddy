/* ==========================================================================
   Ave Mujica 假面回廊 v3.0 — 空间音讯、无缝大世界高精渲染与箱庭剧场系统
   严格遵守：不触碰「假面之下」(WORLD >= 2)；零低模色块占位；移动端性能优化
   ========================================================================== */
(function (global) {
  'use strict';

  /* ------------------------------------------------------------------------
     1. 空间坐标多轨无缝交叉淡入音讯控制器 OverworldAudioManager
     ------------------------------------------------------------------------ */
  const OVERWORLD_AUDIO_TRACKS = {
    // 请将您准备好的 7 首 76 BPM D小调无缝循环纯器乐音频放入 assets/music/ 并在此替换文件名
    zone1_city:   'assets/music/ow_zone1_city.mp3',
    zone2_border: 'assets/music/ow_zone2_border.mp3',
    zone3_gothic: 'assets/music/ow_zone3_gothic.mp3',
    theater_nw:   'assets/music/ow_theater_nw.mp3',
    theater_ne:   'assets/music/ow_theater_ne.mp3',
    theater_sw:   'assets/music/ow_theater_sw.mp3',
    theater_se:   'assets/music/ow_theater_se.mp3'
  };

  const OW_AUDIO_LAYOUT = {
    worldSize: 7200,
    center: { x: 3600, y: 3600 },
    theaters: [
      { key: 'theater_nw', x: 1900, y: 1900 },
      { key: 'theater_ne', x: 5300, y: 1900 },
      { key: 'theater_sw', x: 1900, y: 5300 },
      { key: 'theater_se', x: 5300, y: 5300 }
    ],
    influenceRadius: 1150,
    coreRadius: 550
  };

  class OverworldAudioManager {
    constructor(tracks = OVERWORLD_AUDIO_TRACKS) {
      this.tracks = tracks;
      this.ctx = null;
      this.masterGain = null;
      this.nodes = {};
      this.masterVolume = 0.45;
      this.initialized = false;
      this.loading = false;
      this.active = false;
      this._boundUnlock = null;
      this._boundVis = null;
    }

    async init() {
      if (this.initialized || this.loading) return;
      this.loading = true;
      try {
        const AC = global.AudioContext || global.webkitAudioContext;
        if (!AC) { this.loading = false; return; }
        this.ctx = (global.A && global.A.ctx) ? global.A.ctx : new AC();
        this.masterGain = this.ctx.createGain();
        this.masterGain.gain.setValueAtTime(this.masterVolume, this.ctx.currentTime);
        this.masterGain.connect(this.ctx.destination);

        this._bindMobileLifecycle();

        const keys = Object.keys(this.tracks);
        const buffers = {};
        await Promise.all(keys.map(async (k) => {
          buffers[k] = await this._loadOrSynthesizeTrack(k, this.tracks[k]);
        }));

        // 同拍相位对齐：使用同一 timestamp 同步启动全部 7 条循环音轨
        const t0 = this.ctx.currentTime + 0.05;
        for (const k of keys) {
          const src = this.ctx.createBufferSource();
          src.buffer = buffers[k];
          src.loop = true;
          const gain = this.ctx.createGain();
          gain.gain.setValueAtTime(0, t0);
          src.connect(gain);
          gain.connect(this.masterGain);
          src.start(t0);
          this.nodes[k] = { src, gain };
        }
        this.initialized = true;
        this.active = true;
      } catch (e) {
        console.warn('[OverworldAudioManager] init fallback:', e);
      } finally {
        this.loading = false;
      }
    }

    _bindMobileLifecycle() {
      if (!this._boundUnlock) {
        this._boundUnlock = () => {
          if (this.ctx && this.ctx.state === 'suspended') {
            this.ctx.resume().catch(() => {});
          }
        };
        ['touchstart', 'pointerdown', 'keydown'].forEach(ev =>
          document.addEventListener(ev, this._boundUnlock, { passive: true })
        );
      }
      if (!this._boundVis) {
        this._boundVis = () => {
          if (!this.ctx) return;
          if (document.hidden) {
            if (this.ctx.state === 'running') this.ctx.suspend().catch(() => {});
          } else {
            if (this.ctx.state === 'suspended') this.ctx.resume().catch(() => {});
          }
        };
        document.addEventListener('visibilitychange', this._boundVis);
      }
    }

    async _loadOrSynthesizeTrack(key, url) {
      try {
        const res = await fetch(url);
        if (res.ok) {
          const arr = await res.arrayBuffer();
          return await this.ctx.decodeAudioData(arr);
        }
      } catch (_) {}
      return this._synthesizeDMinor76Loop(key);
    }

    _synthesizeDMinor76Loop(key) {
      // 76 BPM -> 1 拍 = 60/76 ≈ 0.78947s, 4 小节 (16 拍) ≈ 12.63158s，首尾无缝循环
      const sr = 22050;
      const beatSec = 60 / 76;
      const dur = beatSec * 16;
      const len = Math.round(sr * dur);
      const buf = this.ctx.createBuffer(1, len, sr);
      const ch = buf.getChannelData(0);

      // D 小调音阶频率映射 (D3, F3, A3, Bb3, C#4, D4, E4, F4, A4)
      const roots = {
        zone1_city:   [146.83, 174.61, 220.00, 196.00],
        zone2_border: [146.83, 155.56, 220.00, 138.59],
        zone3_gothic: [110.00, 146.83, 174.61, 138.59],
        theater_nw:   [146.83, 220.00, 261.63, 174.61],
        theater_ne:   [146.83, 164.81, 220.00, 277.18],
        theater_sw:   [174.61, 220.00, 293.66, 233.08],
        theater_se:   [110.00, 138.59, 146.83, 220.00]
      };
      const chord = roots[key] || roots.zone1_city;
      const isGothic = key !== 'zone1_city';

      for (let i = 0; i < len; i++) {
        const t = i / sr;
        const bar = Math.floor(t / (beatSec * 4)) % 4;
        const beatIdx = Math.floor(t / beatSec) % 16;
        const beatPhase = (t % beatSec) / beatSec;
        const f = chord[bar];
        let sig = 0;
        if (key === 'zone1_city') {
          // 暮色现代都市：温暖电钢与低音脉冲
          sig = Math.sin(2 * Math.PI * f * t) * 0.14 +
                Math.sin(2 * Math.PI * (f * 2) * t) * Math.exp(-beatPhase * 4) * 0.08;
        } else if (key === 'zone2_border') {
          // 现实剥落边界：微失谐八音盒与弦乐
          const arp = f * (beatIdx % 2 === 0 ? 2 : 3);
          sig = Math.sin(2 * Math.PI * f * t) * 0.10 +
                Math.sin(2 * Math.PI * arp * t) * Math.exp(-beatPhase * 6) * 0.09;
        } else if (key === 'zone3_gothic') {
          // 内环哥德箱庭：管风琴五度叠置
          sig = (Math.sin(2 * Math.PI * f * t) + 0.5 * Math.sin(2 * Math.PI * f * 1.5 * t) + 0.35 * Math.sin(2 * Math.PI * f * 2 * t)) * 0.09;
        } else if (key === 'theater_nw') {
          // 枯萎温室：玻璃琴清冷泛音
          sig = Math.sin(2 * Math.PI * f * 3 * t) * Math.exp(-beatPhase * 5) * 0.11 + Math.sin(2 * Math.PI * f * t) * 0.08;
        } else if (key === 'theater_ne') {
          // 停摆站台：钟楼机械报时铃
          sig = (Math.sin(2 * Math.PI * f * 2 * t) + Math.sin(2 * Math.PI * f * 4.02 * t) * 0.4) * Math.exp(-beatPhase * 7) * 0.11;
        } else if (key === 'theater_sw') {
          // 破碎镜廊：华尔兹弦乐共鸣
          sig = Math.sin(2 * Math.PI * f * 1.5 * t) * (0.08 + 0.05 * Math.sin(t * 4)) + Math.sin(2 * Math.PI * f * t) * 0.09;
        } else {
          // 暮色天台：宏伟管风琴低鸣
          sig = (Math.sin(2 * Math.PI * f * 0.5 * t) + 0.6 * Math.sin(2 * Math.PI * f * t) + 0.4 * Math.sin(2 * Math.PI * f * 2 * t)) * 0.10;
        }
        const edge = Math.min(1, i / 400, (len - 1 - i) / 400);
        ch[i] = Math.max(-0.9, Math.min(0.9, sig * edge));
      }
      return buf;
    }

    update(playerX, playerY) {
      if (!this.initialized || !this.active || !this.ctx) return;
      if (global.settings && !global.settings.music) {
        this.fadeOutAll(0.25);
        return;
      }
      // 将游戏内大世界坐标映射到 7200 × 7200 空间坐标
      const rw = global.RW || 3072;
      const rh = global.RH || 2304;
      const sx = (playerX / Math.max(1, rw)) * OW_AUDIO_LAYOUT.worldSize;
      const sy = (playerY / Math.max(1, rh)) * OW_AUDIO_LAYOUT.worldSize;

      const dx = sx - OW_AUDIO_LAYOUT.center.x;
      const dy = sy - OW_AUDIO_LAYOUT.center.y;
      const r = Math.hypot(dx, dy);

      // 第一层：同心圆主环境音平滑插值
      let w1 = 0, w2 = 0, w3 = 0;
      if (r >= 2700) {
        w1 = 1;
      } else if (r >= 1500) {
        const k = (r - 1500) / (2700 - 1500);
        w1 = k;
        w2 = 1 - k;
      } else if (r >= 850) {
        const k = (r - 850) / (1500 - 850);
        w2 = k;
        w3 = 1 - k;
      } else {
        w3 = 1;
      }

      // 第二层：四大卫星剧场靠近聚焦
      let maxThWeight = 0;
      const thWeights = {};
      for (const th of OW_AUDIO_LAYOUT.theaters) {
        const d = Math.hypot(sx - th.x, sy - th.y);
        let tw = 0;
        if (d < OW_AUDIO_LAYOUT.influenceRadius) {
          if (d <= OW_AUDIO_LAYOUT.coreRadius) tw = 1;
          else tw = 1 - (d - OW_AUDIO_LAYOUT.coreRadius) / (OW_AUDIO_LAYOUT.influenceRadius - OW_AUDIO_LAYOUT.coreRadius);
        }
        thWeights[th.key] = tw;
        if (tw > maxThWeight) maxThWeight = tw;
      }

      // 靠近剧场时等比例压低第一层主环带音量至 15%
      const layer1Scale = 1 - maxThWeight * 0.85;
      const now = this.ctx.currentTime;
      const targets = {
        zone1_city:   w1 * layer1Scale,
        zone2_border: w2 * layer1Scale,
        zone3_gothic: w3 * layer1Scale,
        theater_nw:   thWeights.theater_nw || 0,
        theater_ne:   thWeights.theater_ne || 0,
        theater_sw:   thWeights.theater_sw || 0,
        theater_se:   thWeights.theater_se || 0
      };

      for (const k in targets) {
        const n = this.nodes[k];
        if (n) n.gain.gain.setTargetAtTime(targets[k], now, 0.25);
      }
    }

    setMasterVolume(vol) {
      this.masterVolume = Math.max(0, Math.min(1, vol));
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

  /* ------------------------------------------------------------------------
     2. 离屏高精度素材烘焙器 ProceduralAssetBaker（杜绝低模与色块）
     ------------------------------------------------------------------------ */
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
      this.atlas.asphalt = this._bakeAsphaltTile();
      this.atlas.cobble = this._bakeCrackedCobbleTile();
      this.atlas.obsidian = this._bakeObsidianMosaicTile();
      this.atlas.gothicLamp = this._bakeGothicLamp();
      this.atlas.roseThorns = this._bakeRoseThorns();
      this.atlas.brokenMask = this._bakeBrokenMask();
      this.atlas.brassGear = this._bakeBrassGear(96);
      this.atlas.baroqueMirror = this._bakeBaroqueMirror();
      this.atlas.velvetCurtain = this._bakeVelvetCurtain();
      return this.atlas;
    },

    _bakeAsphaltTile() {
      const c = makeCanvas(128, 128), x = c.getContext('2d');
      const g = x.createLinearGradient(0, 0, 128, 128);
      g.addColorStop(0, '#1e2430');
      g.addColorStop(1, '#171b24');
      x.fillStyle = g;
      x.fillRect(0, 0, 128, 128);
      // 程序化噪点颗
      for (let i = 0; i < 650; i++) {
        const px = (i * 73) % 128, py = (i * 137) % 128;
        x.fillStyle = i % 3 === 0 ? 'rgba(255,255,255,0.035)' : 'rgba(0,0,0,0.09)';
        x.fillRect(px, py, 1.5, 1.5);
      }
      // 磨损斑马线/路缘细节
      x.strokeStyle = 'rgba(200,210,225,0.06)';
      x.lineWidth = 1;
      x.beginPath();
      x.moveTo(0, 126.5);
      x.bezierCurveTo(42, 125.8, 86, 127.2, 128, 126.5);
      x.stroke();
      return c;
    },

    _bakeCrackedCobbleTile() {
      const c = makeCanvas(128, 128), x = c.getContext('2d');
      x.fillStyle = '#181520';
      x.fillRect(0, 0, 128, 128);
      // 维多利亚欧式青石板斜角高光与环境遮蔽
      const rows = 4, cols = 4, sw = 32, sh = 32;
      for (let r = 0; r < rows; r++) {
        for (let cl = 0; cl < cols; cl++) {
          const ox = (r % 2) * 16;
          const bx = (cl * sw + ox) % 128, by = r * sh;
          const g = x.createLinearGradient(bx, by, bx + sw, by + sh);
          g.addColorStop(0, '#2c2938');
          g.addColorStop(0.5, '#23202e');
          g.addColorStop(1, '#14121b');
          x.fillStyle = g;
          x.beginPath();
          x.moveTo(bx + 2, by + 2);
          x.bezierCurveTo(bx + sw * 0.5, by + 1, bx + sw - 2, by + 2, bx + sw - 2, by + sh - 2);
          x.bezierCurveTo(bx + sw * 0.5, by + sh - 1, bx + 2, by + sh - 2, bx + 2, by + 2);
          x.fill();
          x.strokeStyle = 'rgba(212,175,55,0.08)';
          x.lineWidth = 0.8;
          x.stroke();
        }
      }
      return c;
    },

    _bakeObsidianMosaicTile() {
      const c = makeCanvas(128, 128), x = c.getContext('2d');
      const g = x.createRadialGradient(64, 64, 8, 64, 64, 90);
      g.addColorStop(0, '#14111b');
      g.addColorStop(1, '#08080c');
      x.fillStyle = g;
      x.fillRect(0, 0, 128, 128);
      // 鎏金巴洛克贝塞尔菱形拼花
      x.strokeStyle = 'rgba(212,175,55,0.22)';
      x.lineWidth = 1.2;
      x.beginPath();
      x.moveTo(64, 6);
      x.bezierCurveTo(88, 36, 92, 40, 122, 64);
      x.bezierCurveTo(92, 88, 88, 92, 64, 122);
      x.bezierCurveTo(40, 92, 36, 88, 6, 64);
      x.bezierCurveTo(36, 40, 40, 36, 64, 6);
      x.stroke();
      // 中心微弱星芒
      x.strokeStyle = 'rgba(158,11,26,0.18)';
      x.beginPath();
      x.moveTo(64, 24); x.bezierCurveTo(68, 56, 72, 60, 104, 64);
      x.bezierCurveTo(72, 68, 68, 72, 64, 104);
      x.bezierCurveTo(60, 72, 56, 68, 24, 64);
      x.bezierCurveTo(56, 60, 60, 56, 64, 24);
      x.stroke();
      return c;
    },

    _bakeGothicLamp() {
      const c = makeCanvas(48, 96), x = c.getContext('2d');
      // 地面 AO 阴影
      const ao = x.createRadialGradient(24, 88, 2, 24, 88, 18);
      ao.addColorStop(0, 'rgba(0,0,0,0.65)');
      ao.addColorStop(1, 'rgba(0,0,0,0)');
      x.fillStyle = ao;
      x.beginPath();
      x.ellipse(24, 88, 16, 6, 0, 0, Math.PI * 2);
      x.fill();
      // 铸铁柱身与贝塞尔卷草灯架
      const mg = x.createLinearGradient(20, 20, 28, 88);
      mg.addColorStop(0, '#4d465a');
      mg.addColorStop(0.5, '#25212c');
      mg.addColorStop(1, '#100e14');
      x.strokeStyle = mg;
      x.lineWidth = 3;
      x.beginPath();
      x.moveTo(24, 88);
      x.bezierCurveTo(22, 66, 26, 44, 24, 24);
      x.stroke();
      // 对称铁艺卷草
      x.lineWidth = 1.6;
      for (const s of [-1, 1]) {
        x.beginPath();
        x.moveTo(24, 34);
        x.bezierCurveTo(24 + s * 12, 32, 24 + s * 16, 18, 24 + s * 8, 16);
        x.bezierCurveTo(24 + s * 3, 15, 24 + s * 5, 24, 24, 24);
        x.stroke();
      }
      // 暖光灯笼
      const lg = x.createRadialGradient(24, 20, 1, 24, 20, 16);
      lg.addColorStop(0, '#fff4cc');
      lg.addColorStop(0.35, 'rgba(243,156,18,0.65)');
      lg.addColorStop(1, 'rgba(243,156,18,0)');
      x.fillStyle = lg;
      x.beginPath();
      x.ellipse(24, 20, 16, 16, 0, 0, Math.PI * 2);
      x.fill();
      return c;
    },

    _bakeRoseThorns() {
      const c = makeCanvas(64, 48), x = c.getContext('2d');
      const drawBranch = (x0, y0, x1, y1, depth) => {
        if (depth <= 0) return;
        x.strokeStyle = depth === 2 ? '#3d1520' : '#5e1a28';
        x.lineWidth = depth * 1.2;
        x.beginPath();
        x.moveTo(x0, y0);
        const cx = (x0 + x1) * 0.5 + (depth % 2 ? 8 : -8);
        const cy = (y0 + y1) * 0.5 - 6;
        x.bezierCurveTo(cx, cy, cx, cy, x1, y1);
        x.stroke();
        // 尖刺
        x.fillStyle = '#9e0b1a';
        x.beginPath();
        x.moveTo(cx, cy);
        x.bezierCurveTo(cx - 2, cy - 4, cx + 2, cy - 4, cx + 3, cy + 1);
        x.fill();
        drawBranch(x1, y1, x1 + (depth % 2 ? 12 : -10), y1 - 8, depth - 1);
      };
      drawBranch(8, 42, 34, 22, 2);
      drawBranch(56, 40, 30, 18, 2);
      return c;
    },

    _bakeBrokenMask() {
      const c = makeCanvas(32, 32), x = c.getContext('2d');
      const g = x.createLinearGradient(6, 6, 26, 26);
      g.addColorStop(0, '#f5f2f7');
      g.addColorStop(0.7, '#d0c8d8');
      g.addColorStop(1, '#7a7086');
      x.fillStyle = g;
      x.beginPath();
      x.moveTo(8, 10);
      x.bezierCurveTo(16, 6, 24, 10, 25, 18);
      x.bezierCurveTo(22, 26, 12, 27, 7, 19);
      x.bezierCurveTo(6, 15, 7, 12, 8, 10);
      x.fill();
      // 裂纹与眼眶
      x.strokeStyle = '#231624';
      x.lineWidth = 1.2;
      x.beginPath();
      x.moveTo(16, 9);
      x.bezierCurveTo(14, 15, 18, 18, 15, 24);
      x.stroke();
      x.fillStyle = '#09060b';
      x.beginPath();
      x.ellipse(12, 16, 2.5, 1.6, -0.2, 0, Math.PI * 2);
      x.ellipse(20, 16, 2.5, 1.6, 0.2, 0, Math.PI * 2);
      x.fill();
      return c;
    },

    _bakeBrassGear(sz) {
      const c = makeCanvas(sz, sz), x = c.getContext('2d');
      const cx = sz / 2, cy = sz / 2, rOut = sz * 0.44, rIn = sz * 0.34, teeth = 12;
      const g = x.createRadialGradient(cx - 6, cy - 6, 4, cx, cy, rOut);
      g.addColorStop(0, '#f2d379');
      g.addColorStop(0.55, '#b68934');
      g.addColorStop(1, '#583f14');
      x.fillStyle = g;
      x.beginPath();
      for (let i = 0; i < teeth; i++) {
        const a0 = (i / teeth) * Math.PI * 2;
        const a1 = ((i + 0.35) / teeth) * Math.PI * 2;
        const a2 = ((i + 0.55) / teeth) * Math.PI * 2;
        const a3 = ((i + 0.85) / teeth) * Math.PI * 2;
        if (i === 0) x.moveTo(cx + Math.cos(a0) * rIn, cy + Math.sin(a0) * rIn);
        x.lineTo(cx + Math.cos(a1) * rOut, cy + Math.sin(a1) * rOut);
        x.lineTo(cx + Math.cos(a2) * rOut, cy + Math.sin(a2) * rOut);
        x.lineTo(cx + Math.cos(a3) * rIn, cy + Math.sin(a3) * rIn);
      }
      x.closePath();
      x.fill();
      x.strokeStyle = '#332208';
      x.lineWidth = 1.5;
      x.stroke();
      // 镂空内环
      x.globalCompositeOperation = 'destination-out';
      x.beginPath();
      x.ellipse(cx, cy, rIn * 0.5, rIn * 0.5, 0, 0, Math.PI * 2);
      x.fill();
      x.globalCompositeOperation = 'source-over';
      return c;
    },

    _bakeBaroqueMirror() {
      const c = makeCanvas(44, 72), x = c.getContext('2d');
      const fg = x.createLinearGradient(4, 4, 40, 68);
      fg.addColorStop(0, '#f0d27a');
      fg.addColorStop(0.5, '#b8862d');
      fg.addColorStop(1, '#5a3f10');
      x.strokeStyle = fg;
      x.lineWidth = 3;
      x.beginPath();
      x.moveTo(22, 6);
      x.bezierCurveTo(38, 6, 38, 22, 36, 62);
      x.bezierCurveTo(28, 66, 16, 66, 8, 62);
      x.bezierCurveTo(6, 22, 6, 6, 22, 6);
      x.stroke();
      const mg = x.createLinearGradient(8, 10, 36, 60);
      mg.addColorStop(0, 'rgba(130,110,165,0.45)');
      mg.addColorStop(0.5, 'rgba(30,22,42,0.8)');
      mg.addColorStop(1, 'rgba(158,11,26,0.35)');
      x.fillStyle = mg;
      x.fill();
      // 镜面裂纹
      x.strokeStyle = 'rgba(255,255,255,0.45)';
      x.lineWidth = 0.8;
      x.beginPath();
      x.moveTo(28, 18);
      x.bezierCurveTo(22, 28, 20, 34, 13, 46);
      x.stroke();
      return c;
    },

    _bakeVelvetCurtain() {
      const c = makeCanvas(120, 180), x = c.getContext('2d');
      for (let i = 0; i < 5; i++) {
        const x0 = i * 24;
        const g = x.createLinearGradient(x0, 0, x0 + 24, 0);
        g.addColorStop(0, '#2a0206');
        g.addColorStop(0.45, '#7a1c24');
        g.addColorStop(0.75, '#9e0b1a');
        g.addColorStop(1, '#240205');
        x.fillStyle = g;
        x.beginPath();
        x.moveTo(x0, 0);
        x.lineTo(x0 + 24, 0);
        x.bezierCurveTo(x0 + 26, 60, x0 + 20, 120, x0 + 22, 172);
        x.bezierCurveTo(x0 + 12, 178, x0 + 6, 176, x0, 172);
        x.closePath();
        x.fill();
      }
      // 金色流苏穗
      x.strokeStyle = '#d4af37';
      x.lineWidth = 1.4;
      for (let gx = 4; gx < 120; gx += 8) {
        x.beginPath();
        x.moveTo(gx, 172);
        x.bezierCurveTo(gx - 1, 176, gx + 1, 178, gx, 180);
        x.stroke();
      }
      return c;
    }
  };

  /* ------------------------------------------------------------------------
     3. 无缝渐进大世界渲染器 SeamlessWorldRenderer（三层渐进 + 四重封印锁链）
     ------------------------------------------------------------------------ */
  const SeamlessWorldRenderer = {
    getDistortionProgress(px, py) {
      const rw = global.RW || 3072;
      const rh = global.RH || 2304;
      const cx = rw * 0.5, cy = rh * 0.5;
      const r = Math.hypot(px - cx, py - cy);
      const maxR = Math.hypot(cx, cy) * 0.85;
      return Math.max(0, Math.min(1, 1 - r / Math.max(1, maxR)));
    },

    renderWorldOverlay(ctx, cam, t) {
      if (!global.G || !global.G.ow || global.G.owArena || global.G.ow.indoor) return;
      if ((global.G.world || 1) >= 2) return; // 严禁影响「假面之下」
      const atlas = ProceduralAssetBaker.bakeAll();
      const P = global.P;
      if (!P) return;
      const prog = this.getDistortionProgress(P.x, P.y);
      const vw = global.VW || 512, vh = global.VH || 288;

      ctx.save();
      // 1. 中环忘却之雾 (#3B2D54) 与提线侵蚀（Distortion 0.35 ~ 0.95）
      if (prog > 0.28) {
        const fogAlpha = Math.min(0.26, (prog - 0.28) * 0.42);
        const fg = ctx.createRadialGradient(
          cam.x + vw * 0.5, cam.y + vh * 0.5, vw * 0.18,
          cam.x + vw * 0.5, cam.y + vh * 0.5, vw * 0.75
        );
        fg.addColorStop(0, 'rgba(59,45,84,0)');
        fg.addColorStop(1, `rgba(59,45,84,${fogAlpha.toFixed(3)})`);
        ctx.fillStyle = fg;
        ctx.fillRect(cam.x, cam.y, vw, vh);

        // 垂向夜空的发光白色人偶提线（正弦波摆动）
        ctx.strokeStyle = `rgba(245,245,247,${(Math.min(0.32, (prog - 0.3) * 0.45)).toFixed(3)})`;
        ctx.lineWidth = 0.7;
        const step = 72;
        const sx0 = Math.floor(cam.x / step) * step;
        for (let sx = sx0; sx < cam.x + vw + step; sx += step) {
          const sway = Math.sin(t * 1.4 + sx * 0.03) * 5;
          ctx.beginPath();
          ctx.moveTo(sx, cam.y);
          ctx.bezierCurveTo(sx + sway, cam.y + vh * 0.35, sx - sway, cam.y + vh * 0.7, sx + sway * 0.5, cam.y + vh);
          ctx.stroke();
        }
      }

      // 2. 四条巨型宿命封印锁链（从 4 座卫星剧场连向中心终幕剧场）
      const o = global.G.ow;
      const ths = (o.I || []).filter(it => it.kind === 'theatre');
      const fin = ths.find(it => it.k === 5);
      if (fin) {
        for (const sat of ths) {
          if (sat.k === 5) continue;
          const done = typeof global.owIsDone === 'function' ? global.owIsDone(sat.k) : !!sat.done;
          if (done) continue; // 卫星剧场通后对应锁链崩断消散
          this._drawChainSegment(ctx, sat.x, sat.y, fin.x, fin.y, cam, vw, vh, t);
        }
      }

      // 3. 随 distortionProgress 平滑收紧的暗角 Vignette
      if (prog > 0.15) {
        const vig = ctx.createRadialGradient(
          cam.x + vw * 0.5, cam.y + vh * 0.5, vw * (0.45 - prog * 0.15),
          cam.x + vw * 0.5, cam.y + vh * 0.5, vw * 0.72
        );
        vig.addColorStop(0, 'rgba(6,6,9,0)');
        vig.addColorStop(1, `rgba(6,6,9,${(0.18 + prog * 0.34).toFixed(3)})`);
        ctx.fillStyle = vig;
        ctx.fillRect(cam.x, cam.y, vw, vh);
      }

      // 4. 在卫星剧场周围叠加高精巴洛克镜面/蔷薇贴片点缀
      for (const sat of ths) {
        if (Math.abs(sat.x - P.x) > vw || Math.abs(sat.y - P.y) > vh) continue;
        if (sat.k === 1 || sat.k === 4) {
          ctx.globalAlpha = 0.75;
          ctx.drawImage(atlas.roseThorns, sat.x - 36, sat.y + 12, 32, 24);
        } else if (sat.k === 3) {
          ctx.globalAlpha = 0.8;
          ctx.drawImage(atlas.baroqueMirror, sat.x + 22, sat.y - 16, 22, 36);
        }
      }
      ctx.restore();
    },

    _drawChainSegment(ctx, x0, y0, x1, y1, cam, vw, vh, t) {
      // 粗略视口裁剪
      const minX = Math.min(x0, x1), maxX = Math.max(x0, x1);
      const minY = Math.min(y0, y1), maxY = Math.max(y0, y1);
      if (maxX < cam.x - 40 || minX > cam.x + vw + 40 || maxY < cam.y - 40 || minY > cam.y + vh + 40) return;

      const dx = x1 - x0, dy = y1 - y0, len = Math.hypot(dx, dy);
      if (len < 10) return;
      const ux = dx / len, uy = dy / len;
      const step = 18;
      ctx.save();
      ctx.lineWidth = 2.2;
      for (let d = 24; d < len - 24; d += step) {
        const px = x0 + ux * d, py = y0 + uy * d;
        if (px < cam.x - 20 || px > cam.x + vw + 20 || py < cam.y - 20 || py > cam.y + vh + 20) continue;
        const pulse = 0.55 + 0.25 * Math.sin(t * 2.4 - d * 0.04);
        ctx.strokeStyle = `rgba(212,175,55,${(pulse * 0.45).toFixed(3)})`;
        ctx.beginPath();
        ctx.ellipse(px, py, 7, 3.5, Math.atan2(dy, dx) + (Math.floor(d / step) % 2 ? 0.3 : -0.3), 0, Math.PI * 2);
        ctx.stroke();
      }
      ctx.restore();
    }
  };

  /* ------------------------------------------------------------------------
     4. 中心最终剧场炫目舞台渲染器 GrandTheaterStageRenderer
     ------------------------------------------------------------------------ */
  const GrandTheaterStageRenderer = {
    petals: Array.from({ length: 28 }, (_, i) => ({
      x: (i * 53) % 880,
      y: (i * 97) % 520,
      vx: -8 + (i % 5) * 4,
      vy: 14 + (i % 4) * 6,
      ph: i * 0.7,
      gold: i % 4 === 0
    })),

    renderStageUnder(ctx, t) {
      if (!this._isGrandStage()) return;
      const atlas = ProceduralAssetBaker.bakeAll();
      const rw = global.RW || 512, rh = global.RH || 288;
      ctx.save();
      // 舞台深处缓慢旋转的鎏金齿轮阵列
      ctx.globalAlpha = 0.22;
      for (const [gx, gy, sz, spd] of [[rw * 0.22, rh * 0.24, 84, 0.25], [rw * 0.78, rh * 0.24, 84, -0.25], [rw * 0.5, rh * 0.16, 110, 0.16]]) {
        ctx.save();
        ctx.translate(gx, gy);
        ctx.rotate(t * spd);
        ctx.drawImage(atlas.brassGear, -sz / 2, -sz / 2, sz, sz);
        ctx.restore();
      }
      // 角色与 Boss 的黑曜石实时垂直镜像倒影
      ctx.globalAlpha = 0.22;
      const P = global.P;
      if (P && global.ART && global.ART.fr && global.ch) {
        const fr = global.ART.fr[global.ch().id];
        if (fr && fr.idle && fr.idle[0]) {
          ctx.save();
          ctx.translate(P.x, P.y + 2);
          ctx.scale(P.face || 1, -0.75);
          ctx.drawImage(fr.idle[0], -27, -72, 54, 72);
          ctx.restore();
        }
      }
      ctx.restore();
    },

    renderStageOver(ctx, cam, t) {
      if (!this._isGrandStage()) return;
      const atlas = ProceduralAssetBaker.bakeAll();
      const vw = global.VW || 512, vh = global.VH || 288;
      const P = global.P;
      ctx.save();
      // 体积圆锥聚光灯光柱 (lighter 混合模式)
      ctx.globalCompositeOperation = 'lighter';
      const spots = [
        { x: (P ? P.x : cam.x + vw * 0.5), col: 'rgba(245,245,247,0.12)' },
        { x: cam.x + vw * 0.5 + Math.sin(t * 0.8) * 90, col: 'rgba(158,11,26,0.16)' }
      ];
      for (const sp of spots) {
        const sg = ctx.createLinearGradient(sp.x, cam.y, sp.x, cam.y + vh);
        sg.addColorStop(0, sp.col);
        sg.addColorStop(1, 'rgba(0,0,0,0)');
        ctx.fillStyle = sg;
        ctx.beginPath();
        ctx.moveTo(sp.x - 16, cam.y);
        ctx.lineTo(sp.x + 16, cam.y);
        ctx.lineTo(sp.x + 90, cam.y + vh);
        ctx.lineTo(sp.x - 90, cam.y + vh);
        ctx.closePath();
        ctx.fill();
      }
      ctx.globalCompositeOperation = 'source-over';

      // 前景深红天鹅绒帷幕左右摆动边框
      const sway = Math.sin(t * 1.1) * 3;
      ctx.globalAlpha = 0.72;
      ctx.drawImage(atlas.velvetCurtain, cam.x - 10 + sway, cam.y, 44, vh * 0.9);
      ctx.drawImage(atlas.velvetCurtain, cam.x + vw - 34 - sway, cam.y, 44, vh * 0.9);

      // 3D 翻转蔷薇花瓣与金色箔片
      ctx.globalAlpha = 0.85;
      for (const p of this.petals) {
        const px = cam.x + ((p.x + t * p.vx * 2) % vw + vw) % vw;
        const py = cam.y + ((p.y + t * p.vy * 2) % vh + vh) % vh;
        const flip = Math.cos(t * 3 + p.ph);
        ctx.fillStyle = p.gold ? '#d4af37' : '#9e0b1a';
        ctx.beginPath();
        ctx.ellipse(px, py, 2.5, Math.max(0.6, Math.abs(flip) * 2.2), t + p.ph, 0, Math.PI * 2);
        ctx.fill();
      }
      ctx.restore();
    },

    _isGrandStage() {
      if (!global.G || (global.G.world || 1) >= 2) return false;
      return typeof global.inMasque === 'function' ? global.inMasque() : (global.G.act === 5 && global.G.state === 'play');
    }
  };

  /* ------------------------------------------------------------------------
     5. 多角色开局轮换 & 五座剧场零加载箱庭管理器
     ------------------------------------------------------------------------ */
  const TheaterAssignmentManager = {
    baseMapping: { 1: 'mortis', 2: 'timoris', 3: 'amoris', 4: 'oblivionis' },
    starterImprints: {
      doloris: 'E06',
      oblivionis: 'E02',
      mortis: 'E03',
      timoris: 'E04',
      amoris: 'E09'
    },
    quadrants: {
      doloris: 'south',
      mortis: 'nw',
      timoris: 'ne',
      amoris: 'sw',
      oblivionis: 'se'
    },

    assignForStarter(starterCharacterId) {
      const id = (global.BASEOF && global.BASEOF[starterCharacterId]) || starterCharacterId || 'doloris';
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

      const seed = (Date.now() ^ Math.floor(Math.random() * 99999)) >>> 0;
      const secretSeeds = {};
      for (let k = 1; k <= 5; k++) {
        const s = (seed + k * 7919) % 3;
        secretSeeds[k] = [s, (s + 1) % 3]; // 每局激活 2 处潜在密室接口
      }

      return {
        starterId: id,
        assignment,
        dolorisReplacedAct,
        dolorisAffix: dolorisReplacedAct ? '【Doloris 替代异化：猩红蔷薇藤蔓 · 追踪聚光灯 · 共鸣音波陷阱】' : null,
        spawnQuadrant: this.quadrants[id] || 'south',
        starterImprintId: this.starterImprints[id] || 'E06',
        encoreSeed: seed,
        secretSeeds
      };
    }
  };

  const TheaterInteriorGenerator = {
    specs: {
      1: { name: '枯萎温室与鸟笼', size: [1200, 1100], mainHall: '碎裂玻璃穹顶 · 鎏金巨型鸟笼', wingRooms: 6, secretName: '双生人偶镜室', trigger: '击碎白蔷薇荆棘拱门' },
      2: { name: '停摆站台与钟楼', size: [1200, 1100], mainHall: '悬浮罗马数字表盘与黄铜巨钟摆', wingRooms: 6, secretName: '雇佣兵暗库', trigger: '拉动发条拉杆使表盘停在 12:00' },
      3: { name: '破碎中庭与镜廊', size: [1200, 1100], mainHall: '凝固的自动扶梯阶梯舞台与巴洛克落地镜', wingRooms: 6, secretName: '虚荣聚光密室', trigger: '击碎倒影中没有玩家的伪装镜' },
      4: { name: '暮色天台与管风琴', size: [1200, 1100], mainHall: '高耸猩红鎏金管风琴与夜空提线', wingRooms: 6, secretName: '造物主暗室', trigger: '推动倒置书架后的凸出琴键' },
      5: { name: '猩红畸变·万面假面神殿', size: [2000, 1800], mainHall: '万面猩红圣殿', wingRooms: 8, secretName: '终焉镜渊密室', trigger: '向黑曜石倒影中敞开的死墙冲刺' }
    },

    generateTopology(k, encoreSeeds) {
      const sp = this.specs[k] || this.specs[1];
      return {
        theaterId: k,
        ...sp,
        activeSecrets: (encoreSeeds && encoreSeeds[k]) || [0],
        revealedRooms: new Set([0])
      };
    }
  };

  const SeamlessInteriorRenderer = {
    roomAlpha: {},

    renderRevealAndPatrol(ctx, cam, t) {
      if (!global.G || !global.G.ow || !global.G.ow.indoor || (global.G.world || 1) >= 2) return;
      const P = global.P;
      if (!P) return;
      // 渲染巡逻守卫扇形视野光锥
      ctx.save();
      for (const e of (global.G.en || [])) {
        if (e.dead || !e.ow) continue;
        if (e.ow.s === 'patrol' || e.ow.s === 'idle' || e.ow.s === 'wander') {
          const ang = e.face < 0 ? Math.PI : 0;
          const cone = ctx.createRadialGradient(e.x, e.y - 6, 2, e.x, e.y - 6, 56);
          cone.addColorStop(0, 'rgba(246,220,138,0.22)');
          cone.addColorStop(1, 'rgba(246,220,138,0)');
          ctx.fillStyle = cone;
          ctx.beginPath();
          ctx.moveTo(e.x, e.y - 6);
          ctx.arc(e.x, e.y - 6, 56, ang - 0.42, ang + 0.42);
          ctx.closePath();
          ctx.fill();
        } else if (e.ow.s === 'chase' || e.ow.s === 'alert') {
          // 警戒时猩红聚光灯锁定
          ctx.strokeStyle = 'rgba(224,40,60,0.45)';
          ctx.lineWidth = 1;
          ctx.beginPath();
          ctx.ellipse(e.x, e.y, 12 + Math.sin(t * 8) * 2, 5, 0, 0, Math.PI * 2);
          ctx.stroke();
        }
      }
      ctx.restore();
    }
  };

  /* ------------------------------------------------------------------------
     挂载导出至全局，供 index.html 主循环调用
     ------------------------------------------------------------------------ */
  global.V3WorldAudio = {
    OverworldAudioManager: new OverworldAudioManager(),
    ProceduralAssetBaker,
    SeamlessWorldRenderer,
    GrandTheaterStageRenderer,
    TheaterAssignmentManager,
    TheaterInteriorGenerator,
    SeamlessInteriorRenderer
  };
})(window);
