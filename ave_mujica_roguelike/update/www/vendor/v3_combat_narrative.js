/* ==========================================================================
   Ave Mujica 假面回廊 v3.0 — 完整重制版
   模块 B：五角色双模特质与后台协战光环 + 60 项四阶假面强化 (E01~E60) +
          《碎镜重奏》全剧本字幕 + 第三结局（真结局）「幕布之外的执笔者」三阶段 Boss 战
   通过 window.__AM 实时桥接主脚本词法全局；严格不触碰「假面之下」(G.world >= 2)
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
     一、 六十项四阶假面强化配置表 (E01 ~ E60) & EnhancementPoolManager
          (ave_mujica.txt: 素颜的日常22 / 共犯的谎言18 / 提线的狂宴14 / 终焉的假面神明6)
     ======================================================================== */
  const TIER_NAMES = {
    1: '素颜的日常',
    2: '共犯的谎言',
    3: '提线的狂宴',
    4: '终焉的假面神明'
  };

  const TAG_NAMES = {
    melee: '近战',
    ranged: '远程',
    evade: '闪避续航',
    stage: '舞台共鸣'
  };

  const RAW_E60 = [
    // 第一阶：【素颜的日常】(22个)
    ['E01', 1, 'ranged', '淋湿的乐谱', '远程攻击飞行速度提升，命中时附带微弱减速。', m => { m.pspd += 0.22; m.slow = 1; }],
    ['E02', 1, 'melee', '退团通知书', '近战第一段斩击伤害提升，起手压制力更强。', m => { m.melee += 0.18; m.first = (m.first || 0) + 0.35; }],
    ['E03', 1, 'evade', '无声的便当盒', '脱离战斗短暂时间后，缓慢回复微量生命值。', m => { m.roomHeal += 0.6; m.v3OocHeal = (m.v3OocHeal || 0) + 2; }],
    ['E04', 1, 'melee', '练习室的节拍器', '维持连续攻击节奏时，近战攻速逐步加快。', m => { m.metro = (m.metro || 0) + 1; m.aspd += 0.12; }],
    ['E05', 1, 'evade', '雨夜的伞沿', '闪避瞬间获得短暂减伤，抵挡流弹伤害。', m => { m.dr += 0.08; m.dashDR = 1; }],
    ['E06', 1, 'ranged', '仰望星空的窗台', '与目标保持较远距离时，远程暴击率提升。', m => { m.crit += 0.14; m.ranged += 0.10; }],
    ['E07', 1, 'stage', '被遗忘的钥匙圈', '大世界移动速度提升，跑图与拉扯更灵活。', m => { m.move += 0.14; }],
    ['E08', 1, 'melee', '紧握的吉他拨片', '近战连段最后一击的击退与削韧提升。', m => { m.knock += 0.45; m.melee += 0.10; }],
    ['E09', 1, 'stage', '手机屏幕的微光', '靠近大世界互动地标时显示提示，并回复微量生命。', m => { m.owSight = (m.owSight || 0) + 1; m.petalHeal = (m.petalHeal || 0) + 1; }],
    ['E10', 1, 'stage', '生锈的发条', '角色主动技能冷却时间缩短。', m => { m.skillCd *= 0.86; }],
    ['E11', 1, 'evade', '强颜欢笑的嘴角', '生命值低于 50% 时，近战回复效率提升。', m => { m.low = (m.low || 0) + 0.5; m.lifesteal += 1; }],
    ['E12', 1, 'evade', '便利商店的冷饮', '每次进入新区域或推开剧场大门时，立即回复生命值。', m => { m.roomHeal += 0.8; }],
    ['E13', 1, 'ranged', '深夜的电车广播', '远程攻击命中时，有低几率额外射出一道小型音符。', m => { m.split += 0.5; m.pspd += 0.1; }],
    ['E14', 1, 'stage', '独自一人的排练', '尚未解救同伴或单人作战时，基础输出提升。', m => { m.v3SoloDmg = (m.v3SoloDmg || 0) + 0.18; m.melee += 0.08; m.ranged += 0.08; }],
    ['E15', 1, 'evade', '碎裂的茶杯', '击破可破坏物件或敌人护盾时，掉落微量回血光球。', m => { m.petalHeal = (m.petalHeal || 0) + 1; m.shKill = (m.shKill || 0) + 1; }],
    ['E16', 1, 'ranged', '未发送的简讯', '远程蓄力准备时间缩短。', m => { m.raspd += 0.14; m.ranged += 0.1; }],
    ['E17', 1, 'melee', '沾满灰尘的琴盖', '近战命中时，有机率降低目标短暂移动速度。', m => { m.slow = 1; m.melee += 0.12; }],
    ['E18', 1, 'evade', '深夜归家的阶梯', '闪避距离微幅增加，更容易脱离危险区域。', m => { m.dashCd *= 0.84; m.move += 0.06; }],
    ['E19', 1, 'ranged', '耳机里的杂讯', '远程命中处于减速状态的敌人时，附加额外伤害。', m => { m.ranged += 0.16; }],
    ['E20', 1, 'stage', '褪色的排练日程表', '每次完成区域探索或互动后，获得短暂移速加成。', m => { m.move += 0.10; m.petal += 0.2; }],
    ['E21', 1, 'melee', '练习后酸痛的手腕', '近战连续命中同一目标时，后续斩击伤害微幅递增。', m => { m.melee += 0.15; m.cresc = (m.cresc || 0) + 0.5; }],
    ['E22', 1, 'evade', '窗边冷掉的咖啡', '每经过一段时间，自动获得一层可吸收微量伤害的短暂护盾。', m => { m.shMax += 18; m.shRegen += 0.3; }],

    // 第二阶：【共犯的谎言】(18个)
    ['E23', 2, 'ranged', '「不要忘记我」的执念', '远程命中附加印记，近战击中印记目标时引爆额外音爆。', m => { m.wave += 1; m.ranged += 0.14; m.v3MarkBlast = 1; }],
    ['E24', 2, 'evade', '雇佣兵的守则', '完美闪避成功后的短时间内，下一发近战重击或远程射击必定暴击。', m => { m.crit += 0.15; m.pfCrit = 1; }],
    ['E25', 2, 'melee', '空洞的木偶眼神', '近战攻击期间获得轻微霸体，不易被普通攻击打断。', m => { m.melee += 0.2; m.dr += 0.08; }],
    ['E26', 2, 'ranged', '面具下的低语', '远程射击变为双发并行，覆盖更宽的扇形弹道。', m => { m.proj += 1; }],
    ['E27', 2, 'stage', '伪装的完美小姐', '保持较高生命值或无伤状态时，近战与远程攻击范围扩大。', m => { m.mrange += 0.24; m.psize += 0.28; }],
    ['E28', 2, 'stage', '秘密结社的邀请函', '在互动祭坛献祭生命值时，生命消耗减半并附加护盾。', m => { m.shMax += 24; m.shop *= 0.88; }],
    ['E29', 2, 'melee', '聚光灯下的野心', '连击数每达一定门槛，释放一圈震退周围敌人的鼓点气浪。', m => { m.nova += 1; }],
    ['E30', 2, 'evade', '镜中分裂的倒影', '闪避时在原地留下短暂残影分身，吸引周围敌人注意并齐射音符。', m => { m.dashShot += 1; m.evade = (m.evade || 0) + 0.5; }],
    ['E31', 2, 'ranged', '台本上的红笔批注', '对处于控制或减速状态的敌人，近战与远程伤害显著提升。', m => { m.melee += 0.18; m.ranged += 0.18; }],
    ['E32', 2, 'stage', '弦断之音', '施放主动技能时，向四周射出数枚自动追踪音刃。', m => { m.skillDmg += 0.35; m.star += 1; }],
    ['E33', 2, 'stage', '假面舞会的请柬', '所有已解救同伴的「后台协战光环」冷却时间缩短。', m => { m.v3AuraCd = (m.v3AuraCd || 1) * 0.72; }],
    ['E34', 2, 'melee', '高高在上的俯视', '对生命值高于 70% 的敌人造成额外破甲重创。', m => { m.first += 1; m.boss += 0.5; }],
    ['E35', 2, 'ranged', '被操控的台词', '远程音浪命中敌人时，有机率将目标向弹道中心牵引并穿透。', m => { m.pierce += 1; m.ranged += 0.12; }],
    ['E36', 2, 'stage', '暗巷里的交易', '击杀精英目标时，额外回复乐章值与花瓣。', m => { m.eliteReset = 1; m.luck += 1; }],
    ['E37', 2, 'melee', '共犯的默契', '切换角色或触发呼应后的短时间内，近战攻击附带额外共鸣伤害。', m => { m.melee += 0.22; m.marc += 0.2; }],
    ['E38', 2, 'ranged', '伪善的微笑', '远程暴击时，回复少量生命值并提升暴击伤害。', m => { m.critMul += 0.35; m.lifesteal += 1.5; }],
    ['E39', 2, 'evade', '替换的假面', '每次通过门扉或闪避时，清除负面状态并延长无敌帧。', m => { m.inv += 0.38; m.cloak = 1; }],
    ['E40', 2, 'stage', '未曾说破的真相', '场上已解救同伴数量越多，全队基础输出越高。', m => { m.v3BondDmg = (m.v3BondDmg || 0) + 0.1; }],

    // 第三阶：【提线的狂宴】(14个)
    ['E41', 3, 'evade', '猩红天鹅绒的拥抱', '完美闪避时直接回复一定比例生命值，并对路径敌人造成猩红斩击。', m => { m.dashBlast += 1; m.pfHeal = (m.pfHeal || 0) + 3; }],
    ['E42', 3, 'melee', '银白提线的绞杀', '近战连段尾击从天垂下白色提线，定身周围敌人并持续切割。', m => { m.melee += 0.30; m.slow = 1; m.v3StringSnare = 1; }],
    ['E43', 3, 'ranged', '凋零白蔷薇的葬礼', '远程射击化为旋转的「哥德蔷薇音律法阵」，持续绞杀目标。', m => { m.ranged += 0.28; m.psize += 0.4; m.burn += 1; }],
    ['E44', 3, 'stage', '失控的黄铜钟摆', '每隔数秒扫过巨大的金色钟摆虚影，弹开敌方弹幕并击飞近身敌人。', m => { m.shDeflect = 1; m.v3Pendulum = 1; }],
    ['E45', 3, 'ranged', '裂纹古镜的折射', '远程音浪击中目标或墙壁后，分裂成多道折射光束继续弹射。', m => { m.bounce += 1; m.split += 1; }],
    ['E46', 3, 'stage', '禁忌的管风琴和鸣', '施放主动技能时，所有已解救同伴在后场同步触发一次协战支援技。', m => { m.v3OrganSync = 1; m.skillDmg += 0.3; }],
    ['E47', 3, 'melee', '黑曜石镜面共鸣', '脚下展开常驻暗影镜面，近战攻击伴随镜像幻影同步重复一次斩击。', m => { m.melee += 0.36; m.wave += 1; }],
    ['E48', 3, 'stage', '苍白满月的凝视', '在聚光灯或月光区域内战斗时，攻击附带无视护盾的穿透伤害。', m => { m.pierce += 2; m.boss += 1; }],
    ['E49', 3, 'evade', '破碎瓷娃娃的狂笑', '生命值越低，攻速、移速与暴击伤害越狂暴，并附带吸血效果。', m => { m.low += 1; m.lifesteal += 2.5; m.critMul += 0.3; }],
    ['E50', 3, 'evade', '命运齿轮的逆转', '受到致命伤害时触发时光倒流回血并震飞周围敌人（单局限一次）。', m => { m.revive += 1; }],
    ['E51', 3, 'melee', '提线木偶的谢幕', '近战击杀或破盾时，牵引周围敌人聚集并引发暗红冲击波。', m => { m.shBreak += 1; m.melee += 0.24; }],
    ['E52', 3, 'ranged', '血月下的华尔兹', '远程射击改為优雅旋转轨迹，命中多个目标时连锁造成共鸣爆炸。', m => { m.chain += 2; m.echo = 1; }],
    ['E53', 3, 'stage', '鎏金笼子的囚徒', '在限定区域内战斗时，所有敌人受到的伤害加深且移动受限。', m => { m.vortex = 1; m.ebSlow *= 0.85; }],
    ['E54', 3, 'evade', '狂气交响的序曲', '连续触发闪避或暴击后，进入短暂「狂宴状态」，全能力大幅提升。', m => { m.crit += 0.16; m.move += 0.15; m.aspd += 0.15; }],

    // 第四阶：【终焉的假面神明】(6个 — 唯一神格)
    ['E55', 4, 'ranged', '【悲伤之神・Doloris 的永恒独白】', '所有远程音浪化为贯穿全屏的猩红交响光束，伤害按比例转化为护盾与生命。', m => { m.ranged += 0.55; m.pierce += 5; m.lifesteal += 3.5; m.shKill += 2; }],
    ['E56', 4, 'stage', '【遗忘之神・Oblivionis 的绝对脚本】', '天空中垂下无数金色主宰提线自动锁定并定身视野内敌人，降下巨型琴键雨轰炸。', m => { m.skillDmg += 0.9; m.storm += 2; m.v3DeityScript = 1; }],
    ['E57', 4, 'melee', '【死亡之神・Mortis 的双生狂宴】', '常驻进入「狂气人偶」觉醒姿态，近战攻速大幅提升、闪避化为高频瞬移残影斩。', m => { m.melee += 0.6; m.aspd += 0.35; m.dashCh = 2; m.dashCd *= 0.5; }],
    ['E58', 4, 'evade', '【恐惧之神・Timoris 的绝对零度音壁】', '周身环绕多层循环再生的贝斯低频音壁，每次抵挡攻击或完美闪避皆释放全屏震荡。', m => { m.shMax += 70; m.aegis = 1; m.shDeflect = 1; m.shBreak += 2; }],
    ['E59', 4, 'stage', '【爱之神・Amoris 的狂热终幕】', '连击永不中断，每累积连击引爆全屏猩红玫瑰风暴，后台同伴协战频率翻倍。', m => { m.cresc += 2; m.nova += 2; m.v3AuraCd = (m.v3AuraCd || 1) * 0.5; }],
    ['E60', 4, 'stage', '【假面剧团的命运终章・Ave Mujica】', '融合五位人偶神明的终极共鸣，全面强化近战、远程与后台协战光环。', m => { m.melee += 0.45; m.ranged += 0.45; m.crit += 0.22; m.shMax += 45; m.orbit += 2; }]
  ];

  const MASK_ENHANCEMENTS = RAW_E60.map(([id, tier, tag, name, desc, apply]) => ({
    id,
    tier,
    tierName: TIER_NAMES[tier],
    tag,
    tagName: TAG_NAMES[tag] || '共鸣',
    n: name,
    d: desc,
    r: tier >= 3 ? 2 : tier === 2 ? 1 : 0,
    ic: tier === 4 ? '♛' : tier === 3 ? '✦' : tier === 2 ? '◈' : '♪',
    max: tier === 4 ? 1 : tier === 3 ? 2 : 3,
    v3: 1,
    a: apply
  }));

  const EnhancementPoolManager = {
    list: MASK_ENHANCEMENTS,
    weights: { 1: 52, 2: 28, 3: 15, 4: 5 },

    injectIntoUPS() {
      const a = AM();
      if (!a.UPS || a.UPS._v3Injected) return;
      a.UPS._v3Injected = true;
      for (const e of MASK_ENHANCEMENTS) {
        if (!a.UPS.some(u => u.id === e.id)) {
          a.UPS.push(e);
        }
      }
    },

    rollChoices(count = 3, ownedMap = {}, minTier = 1) {
      const pool = MASK_ENHANCEMENTS.filter(e =>
        e.tier >= minTier && (ownedMap[e.id] || 0) < e.max
      );
      const picked = [];
      for (let i = 0; i < count && pool.length; i++) {
        let total = 0;
        for (const it of pool) total += (this.weights[it.tier] || 10);
        let r = Math.random() * total, idx = 0;
        for (let j = 0; j < pool.length; j++) {
          r -= (this.weights[pool[j].tier] || 10);
          if (r <= 0) { idx = j; break; }
        }
        picked.push(pool.splice(idx, 1)[0]);
      }
      return picked;
    }
  };

  /* ========================================================================
     二、 五角色双模战斗特质 & 后台协战光环系统 BackstageAuraSystem
          (ave_mujica.txt: 炽热和声 / 替身人偶 / 低音壁垒 / 鼓点狂热 / 提线主宰)
     ======================================================================== */
  const BackstageAuraSystem = {
    timers: { timoris: 0, oblivionis: 0, pendulum: 0, deity: 0, ooc: 0 },
    mortisUsedInTheater: false,
    lastComboBurst: 0,

    resetTheater() {
      this.mortisUsedInTheater = false;
      this.lastComboBurst = 0;
    },

    update(dt) {
      const a = AM();
      if (!isW1() || !a.G || !a.P || a.G.state !== 'play' || a.G.paused) return;
      const G = a.G, P = a.P, m = G.mods || {};
      const allies = (G.allies || []).map(al => a.bid ? a.bid(al.id) : al.id);
      const cdMul = m.v3AuraCd || 1;
      const liveEn = (G.en || []).filter(e => !e.dead);

      // E03 无声的便当盒：脱战微量回血
      if (m.v3OocHeal && !liveEn.length && P.hp < P.maxHp) {
        this.timers.ooc += dt;
        if (this.timers.ooc >= 4) {
          this.timers.ooc = 0;
          P.hp = Math.min(P.maxHp, P.hp + m.v3OocHeal);
        }
      }

      // 1. Timoris 后台光环【低音壁垒】：定期为场上角色生成低频音墙护盾
      if (allies.includes('timoris')) {
        this.timers.timoris += dt;
        if (this.timers.timoris >= 11 * cdMul) {
          this.timers.timoris = 0;
          if (P.sh < P.shMax) {
            P.sh = Math.min(P.shMax, P.sh + 12);
            if (typeof a.burst === 'function') a.burst(P.x, P.y - 10, 10, ['#4ccac2', '#fff'], 50, 0.45);
            if (typeof a.toast === 'function') a.toast('Timoris · 低音壁垒：护盾 +12');
          }
        }
      }

      // 2. Oblivionis 后台光环【提线主宰】：定期射出金色提线定身敌人并降低防御
      if (allies.includes('oblivionis') && liveEn.length) {
        this.timers.oblivionis += dt;
        if (this.timers.oblivionis >= 8.5 * cdMul) {
          this.timers.oblivionis = 0;
          const tgt = liveEn[Math.floor(Math.random() * liveEn.length)];
          tgt.stun = Math.max(tgt.stun || 0, 1.3);
          tgt.v3Vuln = 4.0;
          if (typeof a.burst === 'function') a.burst(tgt.x, tgt.y - 12, 12, ['#d4af37', '#8d93dd', '#fff'], 55, 0.5);
        }
      }

      // 3. Amoris 后台光环【鼓点狂热】：每达成 12 连击触发全队加速与震荡波
      if (allies.includes('amoris')) {
        const rc = G.rc || 0;
        if (rc >= this.lastComboBurst + 12) {
          this.lastComboBurst = rc;
          if (typeof a.burst === 'function') a.burst(P.x, P.y - 8, 16, ['#c08aff', '#ff8ac0', '#ffd27a'], 80, 0.55);
          for (const e of liveEn) {
            if (Math.hypot(e.x - P.x, e.y - P.y) < 95 && typeof a.hurtEnemy === 'function') {
              a.hurtEnemy(e, 18 * (m.melee || 1), { kb: 120, ang: Math.atan2(e.y - P.y, e.x - P.x) });
            }
          }
          if (typeof a.toast === 'function') a.toast('Amoris · 鼓点狂热！');
        } else if (rc < this.lastComboBurst) {
          this.lastComboBurst = Math.floor(rc / 12) * 12;
        }
      }

      // 4. E44 失控的黄铜钟摆：每隔 7 秒扫过金色钟摆弹开敌弹
      if (m.v3Pendulum && liveEn.length) {
        this.timers.pendulum += dt;
        if (this.timers.pendulum >= 7) {
          this.timers.pendulum = 0;
          for (const b of (G.eb || [])) {
            if (!b.dead && Math.hypot(b.x - P.x, b.y - P.y) < 95) b.dead = 1;
          }
          if (typeof a.burst === 'function') a.burst(P.x, P.y - 8, 18, ['#d4af37', '#fff4cc'], 90, 0.5);
        }
      }

      // 5. E56 遗忘之神・绝对脚本：周期性降下金色定身提线与琴键雨
      if (m.v3DeityScript && liveEn.length) {
        this.timers.deity += dt;
        if (this.timers.deity >= 6.5) {
          this.timers.deity = 0;
          for (const e of liveEn.slice(0, 3)) {
            e.stun = Math.max(e.stun || 0, 1.0);
            if (typeof a.hurtEnemy === 'function') a.hurtEnemy(e, 26 * (m.ranged || 1), { kb: 30, ang: 0 });
            if (typeof a.burst === 'function') a.burst(e.x, e.y - 12, 10, ['#d4af37', '#fff'], 60, 0.45);
          }
        }
      }
    },

    onPerfectDodge() {
      const a = AM();
      if (!isW1() || !a.G || !a.P) return;
      const G = a.G, P = a.P;
      const allies = (G.allies || []).map(al => a.bid ? a.bid(al.id) : al.id);
      // Doloris 后台光环【炽热和声】：完美闪避释放猩红共鸣音爆波
      if (allies.includes('doloris')) {
        if (typeof a.burst === 'function') a.burst(P.x, P.y - 10, 20, ['#9e0b1a', '#f6dc8a', '#fff'], 90, 0.6);
        for (const e of (G.en || [])) {
          if (!e.dead && Math.hypot(e.x - P.x, e.y - P.y) < 115 && typeof a.hurtEnemy === 'function') {
            a.hurtEnemy(e, 24 * (G.mods.ranged || 1), { kb: 90, ang: Math.atan2(e.y - P.y, e.x - P.x) });
          }
        }
        if (typeof a.toast === 'function') a.toast('Doloris · 炽热和声！');
      }
    },

    tryMortisSubstituteBlock() {
      const a = AM();
      if (!isW1() || !a.G || !a.P || this.mortisUsedInTheater) return false;
      const allies = (a.G.allies || []).map(al => a.bid ? a.bid(al.id) : al.id);
      // Mortis 后台光环【替身人偶】：每座剧场替场上角色挡下一次致命伤害
      if (allies.includes('mortis')) {
        this.mortisUsedInTheater = true;
        a.P.hp = Math.max(15, Math.round(a.P.maxHp * 0.25));
        a.P.inv = 1.8;
        if (typeof a.burst === 'function') a.burst(a.P.x, a.P.y - 10, 24, ['#cdd3c3', '#ff6fae', '#fff'], 85, 0.65);
        if (typeof a.toast === 'function') a.toast('Mortis · 替身人偶替你挡下了致命一击！');
        return true;
      }
      return false;
    }
  };

  /* ========================================================================
     三、 《Ave Mujica：碎镜重奏》完整剧情脚本与轻量电影字幕条 NarrativeScriptManager
          (ave_mujica_1.txt)
     ======================================================================== */
  const NarrativeScriptManager = {
    PROLOGUE_MONOLOGUE: {
      doloris: '「如果只靠戴上面具就能忘记痛苦，为什么这场雨一直停不下来？……祥子，还有大家，就算镜子已经碎了，我也要亲手把你们一个不漏地找回来。」',
      oblivionis: '「这一次，不再有高高在上的剧本。如果必须由某个人来斩断这些提线，那就由我亲自去把她们拉回现实。」',
      mortis: '「大家的声音都消失在迷雾里了……没关系，就算笨拙，这一次我也想亲手守护大家。」',
      timoris: '「没有雇佣契约，也没有报酬。只是这一次，我不想再独自留在停摆的站台上了。」',
      amoris: '「聚光灯熄灭了又怎样？五个人一起站上去，我们的光就够亮了！」'
    },

    RESCUE_DIALOGUE: {
      doloris: {
        mortis: [
          ['Mortis', '「别过来……只要我继续当一个不会出错的木偶，大家就不会再吵架了。」'],
          ['Doloris', '「睦，我们需要的从来不是完美的木偶。不想笑的时候，不笑也没关系；说不出话的时候，我们听你的琴声就够了。」']
        ],
        timoris: [
          ['Timoris', '「我的任务已经结束了。临时组成的乐队本就随时会解散，没必要为我浪费时间。」'],
          ['Doloris', '「这里没有雇佣契约，也不是用完即散的舞台——海铃，你的位置从一开始就只留给你一个人，这次换我们来当你的后盾。」']
        ],
        amoris: [
          ['Amoris', '「哈，少在那边假惺惺了！我本来就是为了红才加入的，跟你们这种大小姐根本不是一路人！」'],
          ['Doloris', '「想站在聚光灯下并没有错——我看见你一个人在练习室练到深夜的样子了。五个人一起站上去，光就够亮了！」']
        ],
        oblivionis: [
          ['Oblivionis', '「别再靠近了，初华！这场噩梦全都是我一手造成的……只要我一个人留在这里承担一切，你们就能回到原本的生活了！」'],
          ['Doloris', '「祥子，你不是神明，不需要一个人背负所有人的命运！就让我作为『初华』，而不是你的傀儡，陪你一起站在废墟上重新开始！」']
        ]
      },
      // 多周目「再演」双向奔赴：其他四人反过来拯救 Doloris
      oblivionis: {
        doloris: [
          ['Doloris', '「祥子……你终于来了。可我已经分不清，现在的自己究竟是初华，还是你剧本里的人偶……」'],
          ['Oblivionis', '「这次换我来抓住你的手了，初华——永远不要再一个人背负所有悲伤。」']
        ]
      },
      mortis: {
        doloris: [
          ['Doloris', '「睦……我明明答应过大家，要把每个人都带回去的……」'],
          ['Mortis', '「这次由我替你挡在前面。初华，我们一起回家。」']
        ]
      },
      timoris: {
        doloris: [
          ['Doloris', '「海铃……你真的来找我了？」'],
          ['Timoris', '「毕竟，这次的委托内容是——把主唱一个不漏地带回舞台。」']
        ]
      },
      amoris: {
        doloris: [
          ['Doloris', '「若麦……聚光灯太刺眼了，我快看不清路了。」'],
          ['Amoris', '「那就跟着我的鼓点走！五个人少一个都不算演出！」']
        ]
      }
    },

    FINAL_BOSS_INTRO: [
      ['Mujica', '「脱下假面，你们只是一群脆弱、自私、注定分崩离析的凡人……回到提线之下，成为永恒的人偶吧。」'],
      ['Ave Mujica 全员', '「这一次，提线握在我们自己手里——这首曲子，由我们亲手为它画下休止符！」']
    ],

    FINAL_BOSS_PHASE2_FALL: [
      ['Ave Mujica 全员', '「破碎的镜片里，依然映着我们五个人——奏响无面具的交响曲吧！」']
    ],

    ENDING_SCRIPT: {
      TRUE_ENDING_UNISON: '祥子拾起那面带着裂痕、却映出五人真实笑脸的镜子：「镜子已经碎了……但这样也好，因为每一片碎片里，都映着我们五个人。」',
      SOLO_ENDING_MARTYR: '在漫天飘落的白色提线中，她独自完成了这场无人鼓掌的凄美独唱，解锁专属称号【孤高的共犯者】。',
      META_ENDING_WRITER: '手稿化作漫天灰烬，黑曜石笔尖折断在创作虚空之中。从今往后，不再有任何幕布之外的执笔者能够书写她们的命运。'
    },

    queue: [],
    showing: false,
    timer: null,

    showSubtitle(speaker, text, ms = 2800) {
      this.queue.push({ speaker, text, ms });
      if (!this.showing) this._pump();
    },

    playSequence(pairs, ms = 2700) {
      if (!Array.isArray(pairs)) return;
      for (const [sp, tx] of pairs) this.showSubtitle(sp, tx, ms);
    },

    _ensureEl() {
      let el = document.getElementById('v3SubBar');
      if (el) return el;
      el = document.createElement('div');
      el.id = 'v3SubBar';
      el.style.cssText = 'position:fixed;left:50%;bottom:20%;transform:translateX(-50%);max-width:78vw;padding:9px 18px;background:rgba(9,6,14,0.86);border:1px solid rgba(212,175,55,0.52);border-radius:8px;color:#f5f0ea;font:13px/1.55 "Noto Serif SC",serif;text-align:center;pointer-events:none;z-index:48;opacity:0;transition:opacity .28s;box-shadow:0 6px 22px rgba(0,0,0,0.72)';
      document.body.appendChild(el);
      return el;
    },

    _pump() {
      if (!this.queue.length) {
        this.showing = false;
        const el = document.getElementById('v3SubBar');
        if (el) el.style.opacity = '0';
        return;
      }
      this.showing = true;
      const item = this.queue.shift();
      const el = this._ensureEl();
      el.innerHTML = item.speaker
        ? `<b style="color:#d4af37;margin-right:7px">${item.speaker}</b><span>${item.text}</span>`
        : `<span>${item.text}</span>`;
      el.style.opacity = '1';
      clearTimeout(this.timer);
      this.timer = setTimeout(() => this._pump(), item.ms);
    }
  };

  /* ========================================================================
     四、 第三结局（真结局）：幕布之外的执笔者 MetaEndingManager + 三阶段 Boss 战
          (code_artifact_3.txt: 三残页逆反剧本 + 无名提词人《违禁定稿》+
           终幕叛变撕裂幕布 + 三阶段 Boss「执笔者」完整可玩战斗与渲染)
     ======================================================================== */
  const MetaEndingManager = {
    state: {
      pages: { 1: false, 2: false, 3: false },
      hasFinalDraft: false,
      readingPage1: false,
      stillTimer: 0,
      readingPage2Room: null,
      writerActive: false,
      writerPhase: 1,
      disabledHud: null, // 'dash' | 'skill'
      mujicaShieldUsed: false,
      redZones: [],      // 阶段一/二红笔批注结界
      inkTargets: [],    // 阶段二可击碎的「红墨水瓶」「黑曜石笔尖」
      eraserWave: null   // 阶段三巨型橡皮擦抹除波
    },

    reset() {
      this.state = {
        pages: { 1: false, 2: false, 3: false },
        hasFinalDraft: false,
        readingPage1: false,
        stillTimer: 0,
        readingPage2Room: null,
        writerActive: false,
        writerPhase: 1,
        disabledHud: null,
        mujicaShieldUsed: false,
        redZones: [],
        inkTargets: [],
        eraserWave: null
      };
      this._restoreHud();
    },

    startReadingPage1() {
      if (this.state.pages[1]) return;
      this.state.readingPage1 = true;
      this.state.stillTimer = 0;
      NarrativeScriptManager.showSubtitle(
        '残页 I《被划掉的悲叹》',
        '红墨批注：「主角会冷漠地转身离开。」——请原地静止不动 10 秒，违背预言即可将残页从剧本中剥离！',
        4600
      );
    },

    startReadingPage2(roomIdx) {
      if (this.state.pages[2]) return;
      this.state.readingPage2Room = roomIdx;
      NarrativeScriptManager.showSubtitle(
        '残页 II《被重写的热爱》',
        '红墨批注：「主角将击碎面前的镜子。」——请刻意绕开镜子、不予破坏直接离开这个房间！',
        4200
      );
    },

    collectPage(n) {
      if (this.state.pages[n]) return;
      this.state.pages[n] = true;
      const a = AM();
      const names = {
        1: '残页 I《被划掉的悲叹》（红墨渗出纸面，预言已失效）',
        2: '残页 II《被重写的热爱》（你绕过了镜子，预言已失效）',
        3: '残页 III《空白的谢幕词》（低语指向舞台乐池阴影中的「无名提词人」）'
      };
      NarrativeScriptManager.showSubtitle('逆反剧本 · 残页收录', names[n] || '', 3600);
      if (typeof a.toast === 'function') a.toast(`收录残页 (${[1, 2, 3].filter(k => this.state.pages[k]).length}/3)`);
    },

    talkToPrompter() {
      const a = AM();
      const p = this.state.pages;
      const got = [1, 2, 3].filter(k => p[k]).length;
      if (this.state.hasFinalDraft) {
        NarrativeScriptManager.showSubtitle('无名提词人', '「拿着《违禁定稿》走上终幕舞台吧……今晚大幕拉开时，我停止为 Mujica 提词。」', 3400);
        return;
      }
      if (got >= 3) {
        this.state.hasFinalDraft = true;
        if (typeof a.openModal === 'function') {
          a.openModal('story', `<h3>无名提词人 · 共谋</h3><p class="story">提词人颤抖着翻开三张残页，脸色瞬间惨白：<br><br>「这猩红的批注字迹……和我脑海里每天自动浮现的『提词内容』一模一样！原来连我躲在乐池里小声提醒演员这件事本身，都是被写死在剧本里的龙套戏份！」<br><br>他没有收走残页，而是抓起红墨水笔，将三张纸死死装订成一本渗血的册子塞回你手中：<br><b>「拿去——这是《违禁定稿》！今晚大幕拉开时，我不会再为 Mujica 提词了。用里面被划掉的废案台词，当面打断他！」</b></p><div class="row"><button class="cta" id="stOk">收下《违禁定稿》</button></div>`);
          const btn = document.getElementById('stOk');
          if (btn) btn.onclick = () => { a.closeModal(); if (typeof a.toast === 'function') a.toast('获得关键道具：《违禁定稿》'); };
        }
        return;
      }
      if (typeof a.openModal === 'function') {
        a.openModal('story', `<h3>乐池阴影 · 无名提词人</h3><p class="story">阴影里抱着旧台本的提词人压低声音：<br><br>「嘘……我在舞台下负责提醒忘词的演员。但我最近听见了纸页翻动的声音——有人在幕布之外修改着一切。<br>如果你在各座剧场里找齐三张《被涂改的终幕残页》并违背上面的红墨预言（当前已收录 <b>${got}/3</b>），把它们带来给我。」</p><div class="row"><button class="cta" id="stOk">记住他说的话</button></div>`);
        const btn = document.getElementById('stOk');
        if (btn) btn.onclick = () => a.closeModal();
      }
    },

    canTriggerWriterBoss() {
      return !!(isW1() && this.state.hasFinalDraft && !this.state.writerActive);
    },

    // 终幕舞台：弹出《违禁定稿》红墨打断选项，选择后 Mujica 撕碎幕布，召唤三阶段 Boss「执笔者」
    offerRebellionChoice(onDecline) {
      const a = AM();
      if (!this.canTriggerWriterBoss() || typeof a.openModal !== 'function') {
        onDecline && onDecline();
        return;
      }
      a.openModal('choice', `<h3 style="color:#e0283c">《违禁定稿》· 红墨打断</h3>
        <p class="sub">Mujica 优雅登场，正要按剧本念出开场白并抬手戴上假面——<br>屏幕边缘浮现泛黄手稿边框，你怀里的《违禁定稿》正在滚烫地发红！</p>
        <div class="cards">
          <button class="card r2" data-a="rebel"><span class="ic">✒</span><b>念出被作者划掉的废案台词</b><span class="d">当面撕破剧本，与 Mujica 联手迎战幕布之外的「执笔者」（第三结局 · 真结局）</span></button>
          <button class="card r0" data-a="normal"><span class="ic">◈</span><b>保持沉默，照常演出</b><span class="d">按原本的剧本与假面之王 Mujica 对决</span></button>
        </div>`);
      a.panel.querySelectorAll('.card').forEach(btn => btn.onclick = () => {
        a.closeModal();
        if (btn.dataset.a === 'rebel') {
          this.triggerRebellionAndSpawnWriter();
        } else {
          onDecline && onDecline();
        }
      });
    },

    triggerRebellionAndSpawnWriter() {
      const a = AM();
      this.state.writerActive = true;
      this.state.writerPhase = 1;
      this.state.mujicaShieldUsed = false;
      this.state.redZones = [];
      this.state.inkTargets = [];
      this.state.eraserWave = null;

      NarrativeScriptManager.playSequence([
        ['你（翻开《违禁定稿》）', '「『没有人需要戴上面具谢幕』——这一行被红笔划掉的台词，现在由我来念出！」'],
        ['Mujica（动作卡顿、悲凉狂笑）', '「……剧本里没有这一句！哈哈哈哈！原来连我的悲伤与狂傲，都只是某人笔下的消遣吗！」'],
        ['Mujica（亲手摘下假面砸向天鹅绒幕布）', '「去他的全剧终！给我撕碎这面幕布——！！！」'],
        ['创作虚空降临', '天鹅绒布景轰然坍塌，露出横亘天际的巨大书桌——真正的最终 Boss「幕布之外的执笔者」降临！']
      ], 2700);

      if (typeof a.shake === 'function') a.shake(12);
      if (a.S) a.S.p('boss');
      const rw = a.RW || 880, rh = a.RH || 520;
      const boss = {
        id: 'writer',
        t: 'boss',
        x: rw * 0.5,
        y: rh * 0.30,
        vx: 0,
        vy: 0,
        r: 28,
        hp: 3400,
        mhp: 3400,
        face: 1,
        fl: 0,
        kx: 0,
        ky: 0,
        stun: 0,
        an: 0,
        hitCd: new Map(),
        boss: { name: '幕布之外的执笔者', sub: 'L’Auteur · 创作虚空', spr: 'mujica', h: 64, spd: 28 },
        d: { spr: 'mujica', h: 64 },
        sc: 1.4,
        writer: 1,
        phase: 1,
        dmg: 14,
        atkCd: 1.8,
        zoneCd: 3.6,
        summonCd: 5.5,
        eraserCd: 7.5
      };
      if (a.G && Array.isArray(a.G.en)) {
        a.G.en = a.G.en.filter(e => !e.boss);
        a.G.en.push(boss);
        a.G.boss = boss;
        const bb = document.getElementById('bossBar');
        if (bb) bb.hidden = false;
        const bn = document.getElementById('bossName');
        if (bn) bn.innerHTML = '幕布之外的执笔者<small>阶段一 · 红笔批注</small>';
      }
      return boss;
    },

    isHudDisabled(kind) {
      return !!(this.state.writerActive && this.state.disabledHud === kind);
    },

    update(dt) {
      const a = AM();
      if (!isW1() || !a.G || !a.P) return;

      // 1. 残页 I「原地静止 10 秒」实时判定
      if (this.state.readingPage1 && !this.state.pages[1]) {
        const moving = Math.hypot(a.P.vx || 0, a.P.vy || 0) > 5;
        if (moving) {
          this.state.stillTimer = 0;
        } else {
          this.state.stillTimer += dt;
          if (this.state.stillTimer >= 10) {
            this.state.readingPage1 = false;
            this.collectPage(1);
          }
        }
      }
    },

    // 由 updBoss 直接驱动的三阶段「执笔者」Boss AI
    updWriterBoss(e, dt) {
      const a = AM();
      if (!a.G || !a.P) return;
      const P = a.P, rw = a.RW || 880, rh = a.RH || 520;
      e.fl = Math.max(0, (e.fl || 0) - dt);
      e.an = (e.an || 0) + dt;

      // 缓慢悬浮游走
      const tx = rw * 0.5 + Math.sin(e.an * 0.65) * (rw * 0.22);
      const ty = rh * 0.28 + Math.cos(e.an * 0.9) * 32;
      e.x += (tx - e.x) * Math.min(1, dt * 1.6);
      e.y += (ty - e.y) * Math.min(1, dt * 1.6);

      // 阶段转换
      const ratio = e.hp / e.mhp;
      const bn = document.getElementById('bossName');
      if (ratio <= 0.34 && this.state.writerPhase < 3) {
        this.state.writerPhase = 3;
        e.phase = 3;
        if (bn) bn.innerHTML = '幕布之外的执笔者<small>阶段三 · 终稿落笔</small>';
        if (typeof a.shake === 'function') a.shake(10);
        NarrativeScriptManager.showSubtitle('执笔者', '「够了！既然你们拒绝配合演出，那就用橡皮擦连同整个舞台一起抹除吧！」', 3400);
      } else if (ratio <= 0.67 && this.state.writerPhase < 2) {
        this.state.writerPhase = 2;
        e.phase = 2;
        if (bn) bn.innerHTML = '幕布之外的执笔者<small>阶段二 · 删改设定</small>';
        if (typeof a.shake === 'function') a.shake(8);
        this._crossOutPlayerHud('dash');
        this._spawnInkTargets(rw, rh);
        NarrativeScriptManager.showSubtitle('执笔者', '「设定删改：用红笔划掉你的『闪避』！快击碎场上的红墨水瓶与钢笔尖夺回能力！」', 3600);
      }

      // 1. 阶段一/二/三：左手裁纸刀红墨弹幕横扫
      e.atkCd -= dt;
      if (e.atkCd <= 0) {
        e.atkCd = e.phase === 3 ? 1.25 : e.phase === 2 ? 1.55 : 1.9;
        const aim = Math.atan2(P.y - e.y, P.x - e.x);
        const count = e.phase === 3 ? 9 : e.phase === 2 ? 7 : 5;
        for (let i = 0; i < count; i++) {
          const ang = aim + (i - (count - 1) / 2) * 0.16;
          if (typeof a.eshoot === 'function') {
            a.eshoot(e.x - 42, e.y - 12, ang, 82 + e.phase * 10, { dmg: 10, col: '#e0283c', r: 3.5 });
          }
        }
      }

      // 2. 阶段一+：地面红墨水批注结界（限制走位）
      e.zoneCd -= dt;
      if (e.zoneCd <= 0) {
        e.zoneCd = e.phase === 3 ? 3.2 : 4.2;
        this.state.redZones.push({
          x: clamp(P.x + (Math.random() - 0.5) * 80, 60, rw - 60),
          y: clamp(P.y + (Math.random() - 0.5) * 60, 80, rh - 60),
          r: 42,
          t: 0,
          max: 5.0
        });
      }
      for (const z of this.state.redZones) {
        z.t += dt;
        if (z.t > 0.8 && Math.hypot(P.x - z.x, P.y - z.y) < z.r && typeof a.hurtPlayer === 'function') {
          a.hurtPlayer(8 * dt * 3);
        }
      }
      this.state.redZones = this.state.redZones.filter(z => z.t < z.max);

      // 3. 阶段二：黑钢笔召唤「黑白铅笔线稿版」敌人 + 检测玩家击碎墨水瓶/笔尖恢复 UI
      if (e.phase >= 2) {
        e.summonCd -= dt;
        if (e.summonCd <= 0) {
          e.summonCd = 8.0;
          const sketches = (a.G.en || []).filter(o => o.sketch && !o.dead).length;
          if (sketches < 2 && typeof a.makeEnemy === 'function') {
            const sk = a.makeEnemy('mask', clamp(e.x + (Math.random() < 0.5 ? -80 : 80), 60, rw - 60), e.y + 70, false);
            if (sk) { sk.sketch = 1; sk.hp *= 0.85; sk.mhp = sk.hp; }
          }
        }
        // 墨水瓶与笔尖受击检测
        for (const it of this.state.inkTargets) {
          if (it.broken) continue;
          for (const b of (a.G.pb || [])) {
            if (!b.dead && Math.hypot(b.x - it.x, b.y - it.y) < 18) { it.hp -= (b.dmg || 16); b.dead = 1; }
          }
          if (P.act && P.act.n === 'melee' && Math.hypot(P.x - it.x, P.y - it.y) < 36) {
            it.hp -= 24 * dt * 8;
          }
          if (it.hp <= 0) {
            it.broken = true;
            if (typeof a.burst === 'function') a.burst(it.x, it.y, 18, ['#e0283c', '#d4af37', '#fff'], 80, 0.6);
            if (this.state.inkTargets.every(x => x.broken)) {
              this._restoreHud();
              if (typeof a.toast === 'function') a.toast('击碎了墨水瓶与钢笔尖！被删改的 UI 能力已夺回！');
            }
          }
        }
      }

      // 4. 阶段三：巨型黑橡皮擦横扫抹除地板
      if (e.phase === 3) {
        e.eraserCd -= dt;
        if (e.eraserCd <= 0 && !this.state.eraserWave) {
          e.eraserCd = 8.5;
          this.state.eraserWave = { x: 20, w: 64, spd: 115 };
          NarrativeScriptManager.showSubtitle('执笔者', '「橡皮擦落笔——抹除整张舞台！」', 2200);
        }
        if (this.state.eraserWave) {
          const ew = this.state.eraserWave;
          ew.x += ew.spd * dt;
          if (Math.abs(P.x - ew.x) < ew.w * 0.5 && P.dashT <= 0 && typeof a.hurtPlayer === 'function') {
            a.hurtPlayer(28);
          }
          if (ew.x > rw + 80) this.state.eraserWave = null;
        }
      }
    },

    _spawnInkTargets(rw, rh) {
      this.state.inkTargets = [
        { k: 'bottle', label: '红墨水瓶', x: rw * 0.26, y: rh * 0.58, hp: 55, broken: false },
        { k: 'nib',    label: '黑曜石笔尖', x: rw * 0.74, y: rh * 0.58, hp: 55, broken: false }
      ];
    },

    onPlayerFatalHit() {
      const a = AM();
      if (this.state.writerActive && this.state.writerPhase === 3 && !this.state.mujicaShieldUsed) {
        this.state.mujicaShieldUsed = true;
        a.P.hp = Math.max(30, Math.round(a.P.maxHp * 0.4));
        a.P.inv = 2.4;
        this.state.eraserWave = null;
        if (typeof a.burst === 'function') a.burst(a.P.x, a.P.y - 12, 36, ['#d4af37', '#fff', '#e0283c'], 110, 0.9);
        NarrativeScriptManager.showSubtitle(
          'Mujica（化作假面流光替你挡下必杀抹除）',
          '「这一次，不会被你的橡皮擦抹掉！快用《违禁定稿》刺穿那支黑曜石钢笔！」',
          3600
        );
        return true;
      }
      return false;
    },

    onWriterDefeated() {
      if (!this.state.writerActive) return false;
      const a = AM();
      this.state.writerActive = false;
      this.state.redZones = [];
      this.state.inkTargets = [];
      this.state.eraserWave = null;
      this._restoreHud();
      NarrativeScriptManager.showSubtitle('幕布之外', NarrativeScriptManager.ENDING_SCRIPT.META_ENDING_WRITER, 4200);
      if (typeof a.winGame === 'function') {
        setTimeout(() => a.winGame('e'), 1000);
      }
      return true;
    },

    _crossOutPlayerHud(kind) {
      this.state.disabledHud = kind;
      const el = document.getElementById(kind === 'dash' ? 'bDash' : 'bSkill');
      if (el) {
        el.style.outline = '2.5px solid #e0283c';
        el.style.opacity = '0.35';
        el.style.filter = 'grayscale(1)';
      }
    },

    _restoreHud() {
      this.state.disabledHud = null;
      ['bDash', 'bSkill'].forEach(id => {
        const el = document.getElementById(id);
        if (el) {
          el.style.outline = '';
          el.style.opacity = '';
          el.style.filter = '';
        }
      });
    },

    // 高精度暗黑哥特超现实 Boss「执笔者」绘制（由 drawEnemy 调用）
    drawWriterBoss(ctx, e, t) {
      ctx.save();
      const bx = e.x, by = e.y;
      const bob = Math.sin(t * 2.2) * 4;

      // 背后由手稿、碎假面与打字机连杆组成的荆棘光环
      ctx.save();
      ctx.translate(bx, by - 26 + bob);
      ctx.rotate(t * 0.35);
      ctx.strokeStyle = 'rgba(212,175,55,0.68)';
      ctx.lineWidth = 1.4;
      for (let i = 0; i < 12; i++) {
        const a = (i / 12) * TAU;
        ctx.beginPath();
        ctx.moveTo(Math.cos(a) * 18, Math.sin(a) * 18);
        ctx.bezierCurveTo(Math.cos(a + 0.2) * 34, Math.sin(a + 0.2) * 34, Math.cos(a - 0.1) * 44, Math.sin(a - 0.1) * 44, Math.cos(a) * 48, Math.sin(a) * 48);
        ctx.stroke();
      }
      ctx.restore();

      // 重型巴洛克手稿层叠大衣
      const coat = ctx.createLinearGradient(bx - 24, by - 46 + bob, bx + 24, by + 8 + bob);
      coat.addColorStop(0, '#f0e2c0');
      coat.addColorStop(0.5, '#5a1220');
      coat.addColorStop(1, '#12080d');
      ctx.fillStyle = e.fl > 0 ? '#ffffff' : coat;
      ctx.beginPath();
      ctx.moveTo(bx, by - 48 + bob);
      ctx.bezierCurveTo(bx + 26, by - 36 + bob, bx + 30, by - 4 + bob, bx + 20, by + 8 + bob);
      ctx.bezierCurveTo(bx + 8, by + 12 + bob, bx - 8, by + 12 + bob, bx - 20, by + 8 + bob);
      ctx.bezierCurveTo(bx - 30, by - 4 + bob, bx - 26, by - 36 + bob, bx, by - 48 + bob);
      ctx.fill();
      ctx.strokeStyle = '#d4af37'; ctx.lineWidth = 1.2; ctx.stroke();

      // 兜帽下旋转的镀金发条漩涡与裂纹黄铜单片眼镜
      ctx.fillStyle = '#07050a';
      ctx.beginPath(); ctx.ellipse(bx, by - 38 + bob, 11, 13, 0, 0, TAU); ctx.fill();
      ctx.strokeStyle = '#d4af37'; ctx.lineWidth = 1.2;
      ctx.beginPath(); ctx.arc(bx + 4, by - 38 + bob, 4.5, 0, TAU); ctx.stroke();
      ctx.fillStyle = '#e0283c';
      ctx.beginPath(); ctx.arc(bx - 3, by - 38 + bob, 2.2, 0, TAU); ctx.fill();

      // 左手（删改之手）：滴落红墨、握巨大黄铜裁纸刀
      const lx = bx - 48 + Math.sin(t * 2.5) * 8, ly = by - 14 + Math.cos(t * 2.0) * 6;
      ctx.fillStyle = '#9e0b1a';
      ctx.beginPath(); ctx.ellipse(lx, ly, 11, 8, -0.3, 0, TAU); ctx.fill();
      ctx.strokeStyle = '#d4af37'; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(lx - 4, ly + 4); ctx.bezierCurveTo(lx - 18, ly + 18, lx - 10, ly + 30, lx + 4, ly + 22); ctx.stroke();

      // 右手（创生之手）：裂纹白瓷、握长矛般黑曜石蘸水钢笔
      const rx = bx + 48 - Math.sin(t * 2.5) * 8, ry = by - 14 - Math.cos(t * 2.0) * 6;
      ctx.fillStyle = '#f5f2f7';
      ctx.beginPath(); ctx.ellipse(rx, ry, 11, 8, 0.3, 0, TAU); ctx.fill();
      ctx.strokeStyle = '#181422'; ctx.lineWidth = 2.4;
      ctx.beginPath(); ctx.moveTo(rx + 2, ry - 20); ctx.lineTo(rx - 4, ry + 26); ctx.stroke();
      ctx.fillStyle = '#d4af37';
      ctx.beginPath(); ctx.moveTo(rx - 4, ry + 26); ctx.lineTo(rx - 8, ry + 18); ctx.lineTo(rx, ry + 18); ctx.closePath(); ctx.fill();

      ctx.restore();
    },

    renderOverlay(ctx, cam, t) {
      const a = AM();
      if (!isW1() || !a.G) return;
      const vw = a.VW || 512, vh = a.VH || 288;

      // 残页 I 原地静止 10 秒倒计时条
      if (this.state.readingPage1 && !this.state.pages[1]) {
        const pct = clamp(this.state.stillTimer / 10, 0, 1);
        ctx.save();
        ctx.fillStyle = 'rgba(10,6,14,0.82)';
        ctx.fillRect(cam.x + vw * 0.5 - 64, cam.y + 18, 128, 18);
        ctx.fillStyle = '#e0283c';
        ctx.fillRect(cam.x + vw * 0.5 - 62, cam.y + 20, 124 * pct, 14);
        ctx.fillStyle = '#fff4e0';
        ctx.font = 'bold 7px "Noto Serif SC",serif';
        ctx.textAlign = 'center';
        ctx.fillText(`违背预言 · 保持静止 ${Math.ceil(10 - this.state.stillTimer)}s`, cam.x + vw * 0.5, cam.y + 29.5);
        ctx.restore();
      }

      if (!this.state.writerActive) return;

      ctx.save();
      // 1. 巨型稿纸网格背景叠加
      ctx.strokeStyle = 'rgba(212,175,55,0.16)';
      ctx.lineWidth = 0.6;
      const step = 28;
      for (let x = Math.floor(cam.x / step) * step; x < cam.x + vw; x += step) {
        ctx.beginPath(); ctx.moveTo(x, cam.y); ctx.lineTo(x, cam.y + vh); ctx.stroke();
      }
      for (let y = Math.floor(cam.y / step) * step; y < cam.y + vh; y += step) {
        ctx.beginPath(); ctx.moveTo(cam.x, y); ctx.lineTo(cam.x + vw, y); ctx.stroke();
      }

      // 2. 地面猩红批注结界
      for (const z of this.state.redZones) {
        const active = z.t > 0.8;
        ctx.fillStyle = active ? 'rgba(158,11,26,0.38)' : 'rgba(224,40,60,0.16)';
        ctx.beginPath(); ctx.ellipse(z.x, z.y, z.r, z.r * 0.72, 0, 0, TAU); ctx.fill();
        ctx.strokeStyle = '#e0283c'; ctx.lineWidth = 1.4; ctx.stroke();
        // 红笔批注圆圈与斜线
        ctx.beginPath(); ctx.moveTo(z.x - 14, z.y - 10); ctx.lineTo(z.x + 14, z.y + 10); ctx.stroke();
      }

      // 3. 阶段二可击碎的红墨水瓶与黑曜石笔尖
      for (const it of this.state.inkTargets) {
        if (it.broken) continue;
        ctx.fillStyle = it.k === 'bottle' ? '#9e0b1a' : '#242030';
        ctx.beginPath(); ctx.ellipse(it.x, it.y, 10, 12, 0, 0, TAU); ctx.fill();
        ctx.strokeStyle = '#d4af37'; ctx.lineWidth = 1.5; ctx.stroke();
        ctx.fillStyle = '#fff'; ctx.font = 'bold 6.5px "Noto Serif SC",serif'; ctx.textAlign = 'center';
        ctx.fillText(it.label, it.x, it.y - 16);
      }

      // 4. 阶段三巨型黑橡皮擦抹除波
      if (this.state.eraserWave) {
        const ew = this.state.eraserWave;
        ctx.fillStyle = 'rgba(245,242,248,0.88)';
        ctx.fillRect(ew.x - ew.w * 0.5, cam.y, ew.w, vh);
        ctx.strokeStyle = '#9e0b1a'; ctx.lineWidth = 2.5;
        ctx.strokeRect(ew.x - ew.w * 0.5, cam.y, ew.w, vh);
      }
      ctx.restore();
    }
  };

  /* ========================================================================
     挂载导出
     ======================================================================== */
  global.V3CombatNarrative = {
    TIER_NAMES,
    MASK_ENHANCEMENTS,
    EnhancementPoolManager,
    BackstageAuraSystem,
    NarrativeScriptManager,
    MetaEndingManager
  };
})(window);
