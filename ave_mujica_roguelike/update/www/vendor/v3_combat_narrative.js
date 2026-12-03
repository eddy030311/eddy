/* ==========================================================================
   Ave Mujica 假面回廊 v3.0 — 双模战斗、60 项四阶假面强化、碎镜重奏剧情与第三结局「执笔者」
   严格遵守：不触碰「假面之下」(WORLD >= 2)
   ========================================================================== */
(function (global) {
  'use strict';

  /* ------------------------------------------------------------------------
     1. 六十项四阶假面强化配置表 (E01 ~ E60) & EnhancementPoolManager
     ------------------------------------------------------------------------ */
  const TIER_NAMES = {
    1: '素颜的日常',
    2: '共犯的谎言',
    3: '提线的狂宴',
    4: '终焉的假面神明'
  };

  const RAW_ENHANCEMENTS = [
    // 第一阶：【素颜的日常】(22个)
    ['E01', 1, 'ranged', '淋湿的乐谱', '远程攻击飞行速度提升，命中时附带微弱减速。', m => { m.pspd += 0.2; m.slow = 1; }],
    ['E02', 1, 'melee', '退团通知书', '近战第一段斩击伤害提升，起手压制力更强。', m => { m.melee += 0.18; }],
    ['E03', 1, 'evade', '无声的便当盒', '脱离战斗短暂时间后，缓慢回复微量生命值。', m => { m.roomHeal += 0.5; }],
    ['E04', 1, 'melee', '练习室的节拍器', '维持连续攻击节奏时，近战攻速逐步加快。', m => { m.metro = (m.metro || 0) + 1; m.melee += 0.1; }],
    ['E05', 1, 'evade', '雨夜的伞沿', '闪避瞬间获得短暂减伤，抵挡流弹伤害。', m => { m.dr += 0.08; }],
    ['E06', 1, 'ranged', '仰望星空的窗台', '与目标保持较远距离时，远程暴击率提升。', m => { m.crit += 0.12; }],
    ['E07', 1, 'stage', '被遗忘的钥匙圈', '大世界移动速度提升，跑图与拉扯更灵活。', m => { m.move += 0.12; }],
    ['E08', 1, 'melee', '紧握的吉他拨片', '近战连段最后一击的击退与削韧提升。', m => { m.knock += 0.4; }],
    ['E09', 1, 'stage', '手机屏幕的微光', '靠近大世界互动地标时显示提示，并回复微量生命。', m => { m.owSight = (m.owSight || 0) + 1; }],
    ['E10', 1, 'stage', '生锈的发条', '角色主动技能冷却时间缩短。', m => { m.skillCd *= 0.88; }],
    ['E11', 1, 'evade', '强颜欢笑的嘴角', '生命值低于 50% 时，近战回复效率提升。', m => { m.low = (m.low || 0) + 0.5; }],
    ['E12', 1, 'evade', '便利商店的冷饮', '每次进入新区域或推开剧场大门时，立即回复生命值。', m => { m.roomHeal += 0.6; }],
    ['E13', 1, 'ranged', '深夜的电车广播', '远程攻击命中时，有低几率额外射出一道小型音符。', m => { m.split += 0.5; }],
    ['E14', 1, 'stage', '独自一人的排练', '尚未解救同伴或单人作战时，基础输出提升。', m => { m.melee += 0.12; m.ranged += 0.12; }],
    ['E15', 1, 'evade', '碎裂的茶杯', '击破可破坏物件或敌人护盾时，掉落微量回血光球。', m => { m.petalHeal = (m.petalHeal || 0) + 1; }],
    ['E16', 1, 'ranged', '未发送的简讯', '远程蓄力准备时间缩短。', m => { m.pspd += 0.15; m.ranged += 0.1; }],
    ['E17', 1, 'melee', '沾满灰尘的琴盖', '近战命中时，有机率降低目标短暂移动速度。', m => { m.slow = 1; m.melee += 0.08; }],
    ['E18', 1, 'evade', '深夜归家的阶梯', '闪避距离微幅增加，更容易脱离危险区域。', m => { m.dashCd *= 0.85; }],
    ['E19', 1, 'ranged', '耳机里的杂讯', '远程命中处于减速状态的敌人时，附加额外伤害。', m => { m.ranged += 0.15; }],
    ['E20', 1, 'stage', '褪色的排练日程表', '每次完成区域探索或互动后，获得短暂移速加成。', m => { m.move += 0.08; }],
    ['E21', 1, 'melee', '练习后酸痛的手腕', '近战连续命中同一目标时，后续斩击伤害微幅递增。', m => { m.melee += 0.14; }],
    ['E22', 1, 'evade', '窗边冷掉的咖啡', '每经过一段时间，自动获得一层可吸收微量伤害的短暂护盾。', m => { m.shMax += 15; }],

    // 第二阶：【共犯的谎言】(18个)
    ['E23', 2, 'ranged', '「不要忘记我」的执念', '远程命中附加印记，近战击中印记目标时引爆额外音爆。', m => { m.wave += 1; m.ranged += 0.12; }],
    ['E24', 2, 'evade', '雇佣兵的守则', '完美闪避成功后的短时间内，下一发攻击必定暴击。', m => { m.crit += 0.15; m.pfCrit = 1; }],
    ['E25', 2, 'melee', '空洞的木偶眼神', '近战攻击期间获得轻微霸体，不易被普通攻击打断。', m => { m.melee += 0.18; m.dr += 0.06; }],
    ['E26', 2, 'ranged', '面具下的低语', '远程射击变为双发并行，覆盖更宽的扇形弹道。', m => { m.proj += 1; }],
    ['E27', 2, 'stage', '伪装的完美小姐', '保持较高生命值或无伤状态时，近战与远程攻击范围扩大。', m => { m.mrange += 0.2; m.psize += 0.25; }],
    ['E28', 2, 'stage', '秘密结社的邀请函', '在互动祭坛献祭生命值时，生命消耗减半并附加护盾。', m => { m.shMax += 20; }],
    ['E29', 2, 'melee', '聚光灯下的野心', '连击数每达一定门槛，释放一圈震退周围敌人的鼓点气浪。', m => { m.nova += 1; }],
    ['E30', 2, 'evade', '镜中分裂的倒影', '闪避时在原地留下短暂残影分身，吸引周围敌人注意。', m => { m.dashShot += 1; }],
    ['E31', 2, 'ranged', '台本上的红笔批注', '对处于控制或减速状态的敌人，近战与远程伤害显著提升。', m => { m.melee += 0.18; m.ranged += 0.18; }],
    ['E32', 2, 'stage', '弦断之音', '施放主动技能时，向四周射出数枚自动追踪音刃。', m => { m.skillDmg += 0.35; }],
    ['E33', 2, 'stage', '假面舞会的请柬', '所有已解救同伴的「后台协战光环」冷却时间缩短。', m => { m.v3AuraCd = (m.v3AuraCd || 1) * 0.75; }],
    ['E34', 2, 'melee', '高高在上的俯视', '对生命值高于 70% 的敌人造成额外破甲重创。', m => { m.first += 1; }],
    ['E35', 2, 'ranged', '被操控的台词', '远程音浪命中敌人时，有机率将目标向弹道中心牵引。', m => { m.pierce += 1; }],
    ['E36', 2, 'stage', '暗巷里的交易', '击杀精英目标时，额外获得一次免费刷新强化选项的机会。', m => { m.eliteReset = 1; }],
    ['E37', 2, 'melee', '共犯的默契', '切换操控角色后的短时间内，近战攻击附带额外共鸣伤害。', m => { m.melee += 0.2; }],
    ['E38', 2, 'ranged', '伪善的微笑', '远程暴击时，回复少量生命值或主动技冷却进度。', m => { m.critMul += 0.3; m.lifesteal += 1; }],
    ['E39', 2, 'evade', '替换的假面', '每次切换角色或通过门扉时，清除负面状态并延长无敌帧。', m => { m.inv += 0.35; }],
    ['E40', 2, 'stage', '未曾说破的真相', '场上已解救同伴数量越多，全队基础输出越高。', m => { m.v3BondDmg = (m.v3BondDmg || 0) + 0.08; }],

    // 第三阶：【提线的狂宴】(14个)
    ['E41', 3, 'evade', '猩红天鹅绒的拥抱', '完美闪避时直接回复生命值，并对路径敌人造成猩红斩击。', m => { m.dashBlast += 1; m.pfHeal = (m.pfHeal || 0) + 2; }],
    ['E42', 3, 'melee', '银白提线的绞杀', '近战连段尾击从天垂下白色提线，定身周围敌人并持续切割。', m => { m.melee += 0.28; m.slow = 1; }],
    ['E43', 3, 'ranged', '凋零白蔷薇的葬礼', '远程蓄力射击化为旋转的「哥德蔷薇音律法阵」。', m => { m.ranged += 0.25; m.psize += 0.35; }],
    ['E44', 3, 'stage', '失控的黄铜钟摆', '每隔数秒扫过金色钟摆虚影，弹开敌方弹幕并击飞近身敌人。', m => { m.shDeflect = 1; m.knock += 0.5; }],
    ['E45', 3, 'ranged', '裂纹古镜的折射', '远程音浪击中目标或墙壁后，分裂成多道折射光束继续弹射。', m => { m.bounce += 1; m.split += 1; }],
    ['E46', 3, 'stage', '禁忌的管风琴和鸣', '施放主动技能时，所有已解救同伴在后场同步触发一次协战支援技。', m => { m.v3OrganSync = 1; }],
    ['E47', 3, 'melee', '黑曜石镜面共鸣', '脚下展开暗影镜面，近战攻击伴随镜像幻影同步重复一次斩击。', m => { m.melee += 0.32; }],
    ['E48', 3, 'stage', '苍白满月的凝视', '在聚光灯或月光区域内战斗时，攻击附带无视护盾的穿透伤害。', m => { m.pierce += 2; m.boss += 1; }],
    ['E49', 3, 'evade', '破碎瓷娃娃的狂笑', '生命值越低，攻速、移速与暴击伤害越狂暴，并附带吸血效果。', m => { m.low += 1; m.lifesteal += 2; }],
    ['E50', 3, 'evade', '命运齿轮的逆转', '受到致命伤害时触发时光倒流并震飞周围敌人（单局限一次）。', m => { m.revive += 1; }],
    ['E51', 3, 'melee', '提线木偶的谢幕', '近战击杀或破盾时，牵引周围敌人聚集并引发暗红冲击波。', m => { m.shBreak += 1; m.melee += 0.2; }],
    ['E52', 3, 'ranged', '血月下的华尔兹', '远程射击改为优雅的旋转轨迹，命中多个目标时连锁共鸣爆炸。', m => { m.chain += 2; }],
    ['E53', 3, 'stage', '鎏金笼子的囚徒', '在限定区域内战斗时，所有敌人受到的伤害加深且移动受限。', m => { m.vortex = 1; }],
    ['E54', 3, 'evade', '狂气交响的序曲', '连续触发闪避或暴击后，进入短暂「狂宴状态」，全能力大幅提升。', m => { m.crit += 0.15; m.move += 0.15; }],

    // 第四阶：【终焉的假面神明】(6个)
    ['E55', 4, 'ranged', '【悲伤之神・Doloris 的永恒独白】', '所有远程音浪化为贯穿全屏的猩红交响光束，伤害按比例转化为护盾与生命。', m => { m.ranged += 0.5; m.pierce += 4; m.lifesteal += 3; }],
    ['E56', 4, 'stage', '【遗忘之神・Oblivionis 的绝对脚本】', '垂下无数金色主宰提线锁定并定身视野内敌人，降下巨型琴键雨轰炸。', m => { m.skillDmg += 0.8; m.storm += 1; }],
    ['E57', 4, 'melee', '【死亡之神・Mortis 的双生狂宴】', '常驻「狂气人偶」觉醒姿态，近战攻速大幅提升、闪避化为无冷却瞬移斩。', m => { m.melee += 0.55; m.dashCh = 2; m.dashCd *= 0.5; }],
    ['E58', 4, 'evade', '【恐惧之神・Timoris 的绝对零度音壁】', '周身环绕多层贝斯低频音壁，每次抵挡或完美闪避皆释放全屏震荡。', m => { m.shMax += 60; m.aegis = 1; m.shDeflect = 1; }],
    ['E59', 4, 'stage', '【爱之神・Amoris 的狂热终幕】', '连击永不中断，每累积连击引爆猩红玫瑰风暴，后台同伴协战频率大幅提升。', m => { m.cresc += 1; m.v3AuraCd = (m.v3AuraCd || 1) * 0.5; }],
    ['E60', 4, 'stage', '【假面剧团的命运终章・Ave Mujica】', '融合五位人偶神明的终极共鸣，全面强化近战、远程与后台协战光环。', m => { m.melee += 0.4; m.ranged += 0.4; m.crit += 0.2; m.shMax += 40; }]
  ];

  const MASK_ENHANCEMENTS = RAW_ENHANCEMENTS.map(([id, tier, tag, name, effectDesc, apply]) => ({
    id,
    tier,
    tierName: TIER_NAMES[tier],
    tag,
    n: `${name}`,
    d: `【${TIER_NAMES[tier]}】${effectDesc}`,
    r: tier >= 4 ? 2 : tier >= 3 ? 2 : tier === 2 ? 1 : 0,
    ic: tier === 4 ? '♛' : tier === 3 ? '✦' : tier === 2 ? '◈' : '♪',
    max: tier === 4 ? 1 : tier === 3 ? 2 : 3,
    v3: 1,
    a: apply
  }));

  const EnhancementPoolManager = {
    list: MASK_ENHANCEMENTS,
    weights: { 1: 54, 2: 28, 3: 14, 4: 4 },

    injectIntoUPS() {
      if (!global.UPS || global.UPS._v3Injected) return;
      global.UPS._v3Injected = true;
      for (const e of MASK_ENHANCEMENTS) {
        if (!global.UPS.some(u => u.id === e.id)) {
          global.UPS.push(e);
        }
      }
    },

    rollChoices(count = 3, ownedMap = {}) {
      const pool = MASK_ENHANCEMENTS.filter(e => (ownedMap[e.id] || 0) < e.max);
      const picked = [];
      for (let i = 0; i < count && pool.length; i++) {
        let totalW = 0;
        for (const item of pool) totalW += (this.weights[item.tier] || 10);
        let r = Math.random() * totalW;
        let idx = 0;
        for (let j = 0; j < pool.length; j++) {
          r -= (this.weights[pool[j].tier] || 10);
          if (r <= 0) { idx = j; break; }
        }
        picked.push(pool.splice(idx, 1)[0]);
      }
      return picked;
    }
  };

  /* ------------------------------------------------------------------------
     2. 后台协战光环系统 BackstageAuraSystem
     ------------------------------------------------------------------------ */
  const BackstageAuraSystem = {
    timers: { timoris: 0, oblivionis: 0, amoris: 0 },
    mortisUsedInTheater: false,

    resetTheater() {
      this.mortisUsedInTheater = false;
    },

    update(dt) {
      if (!global.G || !global.P || (global.G.world || 1) >= 2) return;
      if (global.G.state !== 'play' || global.G.paused) return;
      const allies = (global.G.allies || []).map(a => a.id);
      const cdMul = (global.G.mods && global.G.mods.v3AuraCd) || 1;

      // Timoris【低音壁垒】：定期生成一层护盾
      if (allies.includes('timoris')) {
        this.timers.timoris += dt;
        if (this.timers.timoris >= 12 * cdMul) {
          this.timers.timoris = 0;
          if (global.P.sh < global.P.shMax) {
            global.P.sh = Math.min(global.P.shMax, global.P.sh + 10);
            if (typeof global.toast === 'function') global.toast('海铃 · 低音壁垒：护盾 +10');
          }
        }
      }

      // Oblivionis【提线主宰】：定期向最近敌人射出金色定身提线
      if (allies.includes('oblivionis') && (global.G.en || []).length) {
        this.timers.oblivionis += dt;
        if (this.timers.oblivionis >= 9 * cdMul) {
          this.timers.oblivionis = 0;
          const live = global.G.en.filter(e => !e.dead);
          if (live.length) {
            const tgt = live[Math.floor(Math.random() * live.length)];
            tgt.stun = Math.max(tgt.stun || 0, 1.1);
            if (typeof global.burst === 'function') global.burst(tgt.x, tgt.y - 10, 8, ['#d4af37', '#fff'], 40, 0.4);
          }
        }
      }
    },

    onPerfectDodge() {
      if (!global.G || !global.P || (global.G.world || 1) >= 2) return;
      const allies = (global.G.allies || []).map(a => a.id);
      // Doloris【炽热和声】：完美闪避释放猩红音爆波
      if (allies.includes('doloris') && typeof global.burst === 'function') {
        global.burst(global.P.x, global.P.y - 10, 16, ['#9e0b1a', '#f6dc8a'], 70, 0.6);
        for (const e of (global.G.en || [])) {
          if (!e.dead && Math.hypot(e.x - global.P.x, e.y - global.P.y) < 95) {
            e.hp -= 18;
          }
        }
      }
    }
  };

  /* ------------------------------------------------------------------------
     3. 《Ave Mujica：碎镜重奏》剧情脚本文案与轻量字幕条 NarrativeScriptManager
     ------------------------------------------------------------------------ */
  const NarrativeScriptManager = {
    PROLOGUE_MONOLOGUE: {
      doloris: '「如果只靠戴上面具就能忘掉痛苦，为什么这场雨一直停不下来？……祥子，还有大家，就算镜子已经碎了，我也要亲手把你们一个不漏地找回来。」',
      oblivionis: '「这一次，不再有高高在上的剧本。如果必须由某个人来斩断这些提线，那就由我亲自去把她们拉回现实。」',
      mortis: '「大家的声音都消失在迷雾里了……没关系，就算笨拙，这一次我也想亲手守护大家。」',
      timoris: '「没有契约，也没有报酬。只是这一次，我不想再独自留在停摆的站台上了。」',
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
      // 多周目「再演」：其他四人反过来拯救 Doloris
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
      TRUE_ENDING_UNISON: '「镜子已经碎了……但这样也好，因为每一片碎片里，都映着我们五个人。」',
      SOLO_ENDING_MARTYR: '在漫天飘落的白色提线中，她独自完成了这场无人鼓掌的孤高独唱。【孤高的共犯者】',
      META_ENDING_WRITER: '手稿化为漫天灰烬，笔尖折断在创作虚空之中。从今往后，不再有任何幕布外的执笔者能够书写她们的宿命。'
    },

    queue: [],
    showing: false,

    showSubtitle(speaker, text, durationMs = 2800) {
      this.queue.push({ speaker, text, durationMs });
      if (!this.showing) this._pump();
    },

    playSequence(pairs, gapMs = 2600) {
      if (!Array.isArray(pairs)) return;
      for (const [sp, tx] of pairs) this.showSubtitle(sp, tx, gapMs);
    },

    _ensureEl() {
      let el = document.getElementById('v3SubBar');
      if (el) return el;
      el = document.createElement('div');
      el.id = 'v3SubBar';
      el.style.cssText = 'position:fixed;left:50%;bottom:21%;transform:translateX(-50%);max-width:78vw;padding:8px 16px;background:rgba(10,7,14,0.82);border:1px solid rgba(212,175,55,0.45);border-radius:8px;color:#f5f0ea;font:13px/1.5 "Noto Serif SC",serif;text-align:center;pointer-events:none;z-index:45;opacity:0;transition:opacity .28s;box-shadow:0 4px 18px rgba(0,0,0,0.6)';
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
        ? `<b style="color:#d4af37;margin-right:6px">${item.speaker}</b><span>${item.text}</span>`
        : `<span>${item.text}</span>`;
      el.style.opacity = '1';
      setTimeout(() => this._pump(), item.durationMs);
    }
  };

  /* ------------------------------------------------------------------------
     4. 第三结局（真结局）：幕布之外的执笔者 MetaEndingManager
     ------------------------------------------------------------------------ */
  const MetaEndingManager = {
    state: {
      pages: { 1: false, 2: false, 3: false },
      hasFinalDraft: false, // 《违禁定稿》
      stillTimer: 0,
      readingPage1: false,
      mirrorIntactInCorridor: true,
      writerActive: false,
      writerPhase: 1,
      disabledHud: null, // 'dash' | 'heal'
      mujicaShieldUsed: false
    },

    PAGES: {
      1: {
        title: '残页 I《被划掉的悲叹》',
        location: '废弃化妆间',
        prophecy: '红墨批注：「主角会冷漠地转身离开。」',
        body: '剧本写着：她站在碎裂的化妆镜前，连一眼都不曾停留。',
        hint: '在原地静止停留 10 秒不动，违背预言即可剥离残页。'
      },
      2: {
        title: '残页 II《被重写的热爱》',
        location: '静谧回廊',
        prophecy: '红墨批注：「主角将击碎面前的镜子。」',
        body: '剧本写着：她厌恶镜中虚假的倒影，抬手将其彻底粉碎。',
        hint: '刻意绕开可破坏的镜子、不予破坏直接离开房间即可生效。'
      },
      3: {
        title: '残页 III《空白的谢幕词》',
        location: '终幕长廊尽头',
        prophecy: '红墨批注：「假面之主 Mujica 在此地献出生命，全剧终。」',
        body: '纸边已被反复擦破，只留下一行冰冷的判决。',
        hint: '去舞台下方乐池阴影处寻找「无名提词人」。'
      }
    },

    reset() {
      this.state = {
        pages: { 1: false, 2: false, 3: false },
        hasFinalDraft: false,
        stillTimer: 0,
        readingPage1: false,
        mirrorIntactInCorridor: true,
        writerActive: false,
        writerPhase: 1,
        disabledHud: null,
        mujicaShieldUsed: false
      };
      this._restoreHud();
    },

    collectPage(n) {
      if (this.state.pages[n]) return;
      this.state.pages[n] = true;
      const p = this.PAGES[n];
      NarrativeScriptManager.showSubtitle('被涂改的终幕残页', `获得 ${p.title}！${p.prophecy}`, 3400);
      if (typeof global.toast === 'function') global.toast(`收录 ${p.title}`);
    },

    talkToPrompter() {
      const p = this.state.pages;
      if (this.state.hasFinalDraft) {
        NarrativeScriptManager.showSubtitle('无名提词人', '「拿着《违禁定稿》上台吧……今晚大幕拉开时，我不会再为 Mujica 提词了。」', 3200);
        return true;
      }
      if (p[1] && p[2] && p[3]) {
        this.state.hasFinalDraft = true;
        NarrativeScriptManager.playSequence([
          ['无名提词人', '「这红墨字迹……和我脑海里每天自动浮现的提词内容一模一样！原来连我『小声提醒演员』这件事，都是被写死的龙套戏份……」'],
          ['无名提词人', '「拿去！我用红墨水笔把三页纸装订成了《违禁定稿》。今晚大幕拉开时，我停止提词——用它去打断那场假戏！」']
        ], 3000);
        if (typeof global.toast === 'function') global.toast('获得关键道具：《违禁定稿》');
        return true;
      }
      const got = [1, 2, 3].filter(k => p[k]).length;
      NarrativeScriptManager.showSubtitle('无名提词人', `「乐池的阴影里没人会注意我……若你能找齐三张《被涂改的终幕残页》（目前 ${got}/3），也许我们能改写今晚的剧本。」`, 3000);
      return false;
    },

    canTriggerWriterBoss() {
      return !!(this.state.hasFinalDraft && !this.state.writerActive && (global.G.world || 1) === 1);
    },

    triggerRebellionAndSpawnWriter() {
      if (!this.canTriggerWriterBoss()) return false;
      this.state.writerActive = true;
      this.state.writerPhase = 1;
      this.state.mujicaShieldUsed = false;

      NarrativeScriptManager.playSequence([
        ['你（念出《违禁定稿》废案台词）', '「『没有人需要戴上面具谢幕』——这一行被红笔划掉的台词，现在由我来念出！」'],
        ['Mujica', '「……什么？剧本里没有这一句！哈哈……哈哈哈！原来连我的悲伤与狂傲，都只是某人笔下的消遣吗！」'],
        ['Mujica（摘下假面砸向天鹅绒幕布）', '「去他的全剧终！给我撕碎这面幕布——！！！」'],
        ['系统警告', '幕布坍塌！创作虚空降临——真正的最终 Boss「幕布之外的执笔者」现身！']
      ], 2800);

      // 生成三阶段 Meta Boss「执笔者」
      const rw = global.RW || 880, rh = global.RH || 520;
      const boss = {
        id: 'writer',
        t: 'boss',
        x: rw * 0.5,
        y: rh * 0.34,
        vx: 0,
        vy: 0,
        r: 24,
        hp: 3600,
        mhp: 3600,
        face: 1,
        boss: { name: '幕布之外的执笔者', sub: 'L’Auteur · 创作虚空', spr: 'mujica', h: 56 },
        d: { spr: 'mujica', h: 56 },
        sc: 1.35,
        writer: 1,
        phase: 1,
        actT: 0,
        inkCD: 2.2,
        summonCD: 6,
        eraserCD: 9
      };
      if (global.G && Array.isArray(global.G.en)) {
        global.G.en = global.G.en.filter(e => !e.boss);
        global.G.en.push(boss);
        global.G.boss = boss;
        const bb = document.getElementById('bossBar');
        if (bb) bb.hidden = false;
        const bn = document.getElementById('bossName');
        if (bn) bn.textContent = '幕布之外的执笔者 · 阶段一【红笔批注】';
      }
      return true;
    },

    update(dt) {
      if (!global.G || !global.P || (global.G.world || 1) >= 2) return;
      // 残页 I 静止 10 秒检测
      if (this.state.readingPage1 && !this.state.pages[1]) {
        const moving = Math.hypot(global.P.vx || 0, global.P.vy || 0) > 4;
        if (moving) this.state.stillTimer = 0;
        else {
          this.state.stillTimer += dt;
          if (this.state.stillTimer >= 10) {
            this.state.readingPage1 = false;
            this.collectPage(1);
          }
        }
      }

      if (!this.state.writerActive) return;
      const boss = (global.G.en || []).find(e => e.writer && !e.dead);
      if (!boss) return;

      const ratio = boss.hp / boss.mhp;
      const bn = document.getElementById('bossName');
      if (ratio <= 0.33 && this.state.writerPhase < 3) {
        this.state.writerPhase = 3;
        boss.phase = 3;
        if (bn) bn.textContent = '幕布之外的执笔者 · 阶段三【终稿落笔】';
        NarrativeScriptManager.showSubtitle('执笔者', '「够了！既然你们拒绝配合演出，那就连同整张舞台一起抹除吧！」', 3000);
      } else if (ratio <= 0.66 && this.state.writerPhase < 2) {
        this.state.writerPhase = 2;
        boss.phase = 2;
        if (bn) bn.textContent = '幕布之外的执笔者 · 阶段二【删改设定】';
        this._crossOutPlayerHud('dash');
        NarrativeScriptManager.showSubtitle('执笔者', '「设定删改：『闪避』已用红笔划掉！击碎场上的墨水瓶夺回能力吧！」', 3200);
      }

      // 阶段二定期在场内生成红笔删改与线稿敌人
      boss.inkCD -= dt;
      if (boss.inkCD <= 0) {
        boss.inkCD = this.state.writerPhase === 1 ? 2.4 : 1.7;
        if (typeof global.burst === 'function') {
          global.burst(boss.x, boss.y, 10, ['#9e0b1a', '#fff'], 65, 0.5);
        }
      }
    },

    onPlayerFatalHit() {
      if (this.state.writerActive && this.state.writerPhase === 3 && !this.state.mujicaShieldUsed) {
        this.state.mujicaShieldUsed = true;
        global.P.hp = Math.max(25, Math.round(global.P.maxHp * 0.35));
        global.P.inv = 2.0;
        NarrativeScriptManager.showSubtitle('Mujica（化作假面流光）', '「这一次，不会被你的橡皮擦抹掉！快用《违禁定稿》刺穿那支黑曜石钢笔！」', 3200);
        return true;
      }
      return false;
    },

    onWriterDefeated() {
      if (!this.state.writerActive) return false;
      this.state.writerActive = false;
      this._restoreHud();
      NarrativeScriptManager.showSubtitle('幕布之外', NarrativeScriptManager.ENDING_SCRIPT.META_ENDING_WRITER, 4000);
      if (typeof global.winGame === 'function') {
        setTimeout(() => global.winGame('e'), 900);
      }
      return true;
    },

    _crossOutPlayerHud(kind) {
      this.state.disabledHud = kind;
      const el = document.getElementById(kind === 'dash' ? 'bDash' : 'bSkill');
      if (el) {
        el.style.outline = '2px solid #e0283c';
        el.style.opacity = '0.45';
      }
    },

    _restoreHud() {
      this.state.disabledHud = null;
      ['bDash', 'bSkill'].forEach(id => {
        const el = document.getElementById(id);
        if (el) {
          el.style.outline = '';
          el.style.opacity = '';
        }
      });
    },

    renderOverlay(ctx, cam, t) {
      if (!this.state.writerActive) return;
      const vw = global.VW || 512, vh = global.VH || 288;
      ctx.save();
      // 稿纸网格与泛黄手稿边框
      ctx.strokeStyle = 'rgba(212,175,55,0.14)';
      ctx.lineWidth = 0.6;
      const step = 32;
      for (let x = Math.floor(cam.x / step) * step; x < cam.x + vw; x += step) {
        ctx.beginPath(); ctx.moveTo(x, cam.y); ctx.lineTo(x, cam.y + vh); ctx.stroke();
      }
      for (let y = Math.floor(cam.y / step) * step; y < cam.y + vh; y += step) {
        ctx.beginPath(); ctx.moveTo(cam.x, y); ctx.lineTo(cam.x + vw, y); ctx.stroke();
      }
      // 执笔者左右巨型机械手与猩红批注光环
      const boss = (global.G && global.G.en || []).find(e => e.writer && !e.dead);
      if (boss) {
        const lx = boss.x - 46 + Math.sin(t * 2.2) * 8, ly = boss.y - 16 + Math.cos(t * 1.8) * 6;
        const rx = boss.x + 46 - Math.sin(t * 2.2) * 8, ry = boss.y - 16 - Math.cos(t * 1.8) * 6;
        // 删改之手（红墨）
        ctx.fillStyle = '#9e0b1a';
        ctx.beginPath(); ctx.ellipse(lx, ly, 10, 7, -0.3, 0, Math.PI * 2); ctx.fill();
        // 创生之手（白瓷钢笔）
        ctx.fillStyle = '#f5f2f7';
        ctx.beginPath(); ctx.ellipse(rx, ry, 10, 7, 0.3, 0, Math.PI * 2); ctx.fill();
      }
      ctx.restore();
    }
  };

  /* ------------------------------------------------------------------------
     挂载导出
     ------------------------------------------------------------------------ */
  global.V3CombatNarrative = {
    MASK_ENHANCEMENTS,
    EnhancementPoolManager,
    BackstageAuraSystem,
    NarrativeScriptManager,
    MetaEndingManager
  };

  // 自动将 E01~E60 注入强化池
  if (global.UPS) EnhancementPoolManager.injectIntoUPS();
})(window);
