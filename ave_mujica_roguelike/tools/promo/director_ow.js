// Runs inside the game page. A ~60s promo of the 2.x open world (first world), all real gameplay with caption overlays.
// Record:  DIRECTOR=director_ow.js DIRFN=__directOW node tools/promo/rec.js <take dir> 1280 720 nowarm
//          (no warm-up pass: a second open-world run in the same page can leave the map canvas blank under swiftshader)
// Build:   python3 tools/promo/build.py <take dir> dist/AveMujica_promo.mp4
window.__directOW = async function () {
  const W = ms => new Promise(r => setTimeout(r, ms));
  const until = async (fn, ms = 20000, step = 100) => { const t = performance.now(); while (performance.now() - t < ms) { try { if (fn()) return true } catch (e) { } await W(step) } return false };
  const log = window.__plog = [];
  const T0 = performance.now(), mark = n => log.push([n, Math.round(performance.now() - T0)]);
  const cuts = window.__cuts = [], cutA = () => cuts.push([Date.now() / 1000]), cutB = () => cuts[cuts.length - 1].push(Date.now() / 1000);
  /* ---------- overlay (same look as the earlier promos) ---------- */
  let ov = document.getElementById('pv');
  if (!ov) {
    const st = document.createElement('style');
    st.textContent = `
#pv{position:fixed;inset:0;pointer-events:none;z-index:99999;font-family:"Noto Serif SC",serif}
#pv .blk{position:absolute;inset:0;background:#000;opacity:0;transition:opacity .7s ease}
#pv .blk.on{opacity:1}
#pv .lt{position:absolute;left:5.5%;bottom:15%;opacity:0;transform:translateX(-24px);transition:opacity .55s ease,transform .7s cubic-bezier(.2,.8,.2,1)}
#pv .lt.top{bottom:auto;top:9%;left:50%;transform:translate(-50%,-14px);text-align:center}
#pv .lt.on{opacity:1;transform:none}#pv .lt.top.on{transform:translate(-50%,0)}
#pv .lt i{display:block;font:italic 15px "UnifrakturMaguntia",serif;letter-spacing:.14em;color:#c9a45c;margin-bottom:6px;text-shadow:0 2px 6px #000}
#pv .lt b{display:block;font-weight:900;font-size:44px;letter-spacing:.2em;color:#f4ece0;text-shadow:0 3px 0 #000,0 0 24px rgba(0,0,0,.9)}
#pv .lt s{display:block;text-decoration:none;font-size:17px;letter-spacing:.16em;color:#e8c8d0;margin-top:8px;text-shadow:0 2px 4px #000,0 0 12px #000}
#pv .lt:before{content:"";position:absolute;left:-18px;top:6px;bottom:6px;width:3px;background:linear-gradient(#ff4fa8,#c9a45c)}
#pv .lt.top:before{display:none}
#pv .cc{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;opacity:0;transition:opacity .8s ease}
#pv .cc.on{opacity:1}
#pv .cc b{font-weight:900;font-size:48px;letter-spacing:.3em;color:#f4ece0}
#pv .cc s{text-decoration:none;font-size:22px;letter-spacing:.5em;color:#c9a45c;margin-top:22px}
#pv .cc i{font:italic 17px "UnifrakturMaguntia",serif;letter-spacing:.16em;color:#9a8aa0;margin-top:18px}
#pv .cc .logo{font:96px "UnifrakturMaguntia",serif;letter-spacing:.02em;color:#f4ece0;text-shadow:0 0 40px rgba(201,164,92,.35)}
#pv .cc .eb{font:italic 18px "UnifrakturMaguntia",serif;letter-spacing:.2em;color:#c9a45c;margin-bottom:6px}
#pv .cc small{font-size:14px;letter-spacing:.3em;color:#8d8497;margin-top:26px}
#pv .bars:before,#pv .bars:after{content:"";position:absolute;left:0;right:0;height:0;background:#000;transition:height .8s ease}
#pv .bars:before{top:0}#pv .bars:after{bottom:0}#pv .bars.on:before,#pv .bars.on:after{height:6%}`;
    document.head.appendChild(st);
    ov = document.createElement('div'); ov.id = 'pv';
    ov.innerHTML = '<div class="bars"></div><div class="blk on"></div><div class="lt"><i></i><b></b><s></s></div><div class="cc"></div>';
    ov.setAttribute('data-noi18n', ''); document.body.appendChild(ov);
  }
  const blk = ov.querySelector('.blk'), lt = ov.querySelector('.lt'), cc = ov.querySelector('.cc'), bars = ov.querySelector('.bars');
  const black = on => blk.classList.toggle('on', on);
  const cap = async (fr, zh, sub, top) => { lt.classList.remove('on'); await W(250); lt.classList.toggle('top', !!top); lt.querySelector('i').textContent = fr; lt.querySelector('b').textContent = zh; lt.querySelector('s').textContent = sub || ''; lt.classList.add('on') };
  const capOff = () => lt.classList.remove('on');
  const card = html => { cc.innerHTML = html; cc.classList.add('on') };
  const cardOff = () => cc.classList.remove('on');
  /* clear whatever pops up between shots (cutscenes, act cards, dialogs) */
  const clean = () => { try { if (CUT.on) endCut() } catch (e) { } const ac = $('actCard'); if (ac && !ac.hidden) ac.click(); if (!pilot.modal && !$('modal').hidden) closeModal() };
  /* ---------- the open-world map: pick a direction that stays clear of water and walls ---------- */
  const STOP = new Set([TL.WA, TL.HS, TL.WL, TL.SC, TL.PR]);
  const route = (maxPx, trees, from, spread, ox = P.x, oy = P.y) => {
    let best = 0, bs = -1, bd = 0;
    for (let i = 0; i < 24; i++) {
      const a = i / 24 * TAU; if (from != null && Math.abs(Math.atan2(Math.sin(a - from), Math.cos(a - from))) > spread) continue;
      let d = 0, tr = 0, rd = 0;
      for (; d < maxPx; d += 8) { const t = owTile(Math.floor((ox + Math.cos(a) * d) / OWT), Math.floor((oy + Math.sin(a) * d) / OWT)); if (STOP.has(t) || (!trees && (t === TL.TR || t === TL.RK || t === TL.FN))) break;
        if (G.ow && !G.owW && d % 64 === 0) { const px = ox + Math.cos(a) * d, py = oy + Math.sin(a) * d; if (G.ow.I.some(q => q.kind === 'theatre' && Math.hypot(q.x - px, q.y - py) < 300)) break } if (t === TL.TR) tr++; if (t === TL.RD) rd++ }
      const s = d + tr * (trees ? 10 : 0) + rd * 4; if (s > bs) { bs = s; best = a; bd = d }
    }
    route.score = bs; route.dist = bd; return best;
  };
  /* an open stretch of country for the bike: long and straight, with trees and fences to smash on the way */
  const rideSpot = () => {
    let bp = null, bs = -1;
    for (let i = 0; i < 400; i++) {
      const tx = 8 + Math.floor(Math.random() * (OWW - 16)), ty = 8 + Math.floor(Math.random() * (OWH - 16)), t = owTile(tx, ty);
      if (t !== TL.RD) continue; const x = tx * OWT + 8, y = ty * OWT + 8;
      /* roads only, well away from theatres, towns' props and the finale's chequered ground */
      if (G.ow.I.some(q => q.kind === 'theatre' && Math.hypot(q.x - x, q.y - y) < 360)) continue;
      if (G.ow.bld.some(b => Math.hypot((b.x + b.w / 2) * OWT - x, (b.y + b.h / 2) * OWT - y) < 200)) continue;
      const a = route(1300, false, null, 0, x, y); if (route.score > bs) { bs = route.score; bp = { x, y, a } }
    }
    return bp;
  };
  /* ---------- autopilot: walks, fights with the one attack key, keeps everyone alive ---------- */
  const pilot = { on: false, modal: false, fill: false, dir: null, goal: null };
  let aT = 0;
  const tick = setInterval(() => {
    if (G.state !== 'play') return;
    P.hp = P.maxHp; P.inv = Math.max(P.inv || 0, .05); for (const a of G.allies) { if (a.down) { a.down = 0; a.hp = a.mhp * .6 } }
    if (!pilot.on || G.paused || P.ride) return;
    const live = G.en.filter(e => !e.dead && !(e.intro > 0) && (e.x - P.x) ** 2 + (e.y - P.y) ** 2 < 240 * 240);
    if (pilot.fill && live.length < 3) { for (let i = 0; i < 2; i++) { const a = Math.random() * TAU, e = G.ow && !G.owArena ? owMake(pick(['mari', 'mask', 'crow', 'knight']), P.x + Math.cos(a) * 110, P.y + Math.sin(a) * 80, false) : makeEnemy(pick(['mari', 'mask', 'crow']), clamp(P.x + Math.cos(a) * 110, 40, RW - 40), clamp(P.y + Math.sin(a) * 70, TOP + 30, RH - 40)); if (e) e.intro = 0 } }
    let e = null, bd = 1e9; for (const o of live) { const d = (o.x - P.x) ** 2 + (o.y - P.y) ** 2; if (d < bd) { bd = d; e = o } }
    if (e) {
      const dx = e.x - P.x, dy = e.y - P.y, d = Math.hypot(dx, dy) || 1, want = e.boss ? 80 : 46, s = d > want + 12 ? 1 : d < want - 12 ? -.7 : 0;
      IN.sx = dx / d * s + (-dy / d) * .5; IN.sy = dy / d * s + (dx / d) * .5;
      if (performance.now() - aT > 170) { aT = performance.now(); IN.ranged = true; setTimeout(() => IN.ranged = false, 60) }
    } else if (pilot.goal) { const dx = pilot.goal.x - P.x, dy = pilot.goal.y - P.y, d = Math.hypot(dx, dy) || 1; IN.sx = d > 8 ? dx / d * .8 : 0; IN.sy = d > 8 ? dy / d * .8 : 0 }
    else if (pilot.dir != null) { IN.sx = Math.cos(pilot.dir) * .8; IN.sy = Math.sin(pilot.dir) * .8 }
    else IN.sx = IN.sy = 0;
    /* never step into water (swimming would cloud the picture): try the strafe alone, else stand still */
    if (G.ow && !G.owW && !G.owArena && !G.owIn && (IN.sx || IN.sy)) {
      const wet = (dx, dy) => owTile(Math.floor((P.x + dx * 14) / OWT), Math.floor((P.y + dy * 14) / OWT)) === TL.WA;
      if (wet(IN.sx, IN.sy)) { if (!wet(IN.sx, 0)) IN.sy = 0; else if (!wet(0, IN.sy)) IN.sx = 0; else IN.sx = IN.sy = 0 }
    }
  }, 16);
  const stop = () => { pilot.on = false; pilot.dir = null; pilot.goal = null; IN.sx = IN.sy = 0; IN.ranged = IN.melee = false };
  /* ---------- skill charts: hit every note right on time ---------- */
  const autoChart = setInterval(() => {
    if (!CHT.on || CHT.end) return; const c = chClock();
    for (const n of CHT.notes) { if (n.k || n.__d) continue; if (c.b >= n.b - .01) { n.__d = 1; chDown(n.l, n.type === 'trace'); const hold = n.type === 'hold' ? n.len / c.bps * 1000 + 40 : 60; setTimeout(() => chUp(n.l), hold) } }
  }, 4);
  try {
    /* ============ 1. title ============ */
    /* the menu song and the Fever song are recorded files: load them first, and only fade in once the menu song plays */
    mark('title'); cutA(); try { runClear() } catch (e) { } auInit(); try { mfPreload(['title', FVT[ch().id] || 'fv_doloris']) } catch (e) { }
    toTitle(); await until(() => mfLive(), 8000, 50); await W(300); cutB(); black(false); bars.classList.add('on'); await W(3600);
    /* ============ 2. card · a new world every run ============ */
    mark('card'); black(true); await W(700);
    card('<b>一整片大地，五座剧场。</b><s>开 放 世 界 · 每 局 重 新 生 成</s><i>Le monde entier est une scène.</i>');
    await W(900); cutA();
    /* the blue-night city: lit windows, a town full of people, and open country around it */
    auInit(); OWLAST = 1; G.owTheme = window.__owTheme || 'night'; WORLD = 1; startRun(0, { ow: 1 });
    await until(() => { clean(); return G.ow && G.state === 'play' && !CUT.on && $('modal').hidden }, 90000, 200);
    await W(600); clean();
    /* start in front of a mask shop, in town, at midday */
    { const o = G.ow, b = o.bld.find(q => q.shop); if (b) { P.x = (b.x + b.w / 2) * OWT; P.y = (b.y + b.h) * OWT + 12 } if (o.clock != null) o.clock = OWDAY * .18 }
    const th = G.ow.I.find(q => q.kind === 'theatre' && q.k !== 5 && !q.done) || G.ow.I.find(q => q.kind === 'theatre');
    for (const id of G.caps.filter((c, i) => i !== th.k - 1).slice(0, 2)) addAlly(id); placeAllies();
    /* the theatre's calm music and the battle music are synthesised: render them now, off camera */
    try { preloadTracks(['calm', 'battle', BOSSES[th.k - 1].mus || 'boss']); mfPreload([FVT[ch().id] || 'fv_doloris']) } catch (e) { }
    await until(() => !CUT.on, 3000, 100); await W(1500);
    await W(1500); cutB(); await W(1300);
    /* ============ 3. walking through town ============ */
    mark('walk'); cardOff(); await W(200); black(false);
    for (const e of G.en) if (!e.dead && (e.x - P.x) ** 2 + (e.y - P.y) ** 2 < 420 * 420) { e.dead = 1; e.hp = 0 }
    pilot.on = true; pilot.dir = route(420, false);
    await cap('Un monde ouvert', '开放世界', '四个地区 · 三座城镇 · 五座剧场散落在地图上'); await W(4300);
    /* ============ 4. the night rider ============ */
    mark('bike'); stop(); capOff(); black(true); await W(600); cutA();
    const rs = rideSpot(); if (rs) { P.x = rs.x; P.y = rs.y } P.vx = P.vy = 0; placeAllies();
    { const v = G.ow.veh; v.x = P.x + 16; v.y = P.y + 2 } await W(400); vehToggle(); await W(300); cutB(); black(false);
    let dir = rs ? rs.a : route(700, false); const steer = setInterval(() => { dir = route(600, false, dir, 1.1); IN.sx = Math.cos(dir); IN.sy = Math.sin(dir) }, 700);
    IN.sx = Math.cos(dir); IN.sy = Math.sin(dir);
    await cap('La moto de minuit', '夜行机车', '越骑越快 · 撞开挡路的树、栅栏和石头'); await W(5200);
    clearInterval(steer); log.push(['ride', rs ? Math.round(Math.hypot(P.x - rs.x, P.y - rs.y)) : -1]); IN.sx = IN.sy = 0; await W(700); vehOff(); await W(300);
    /* ============ 5. combat with the band ============ */
    mark('fight'); placeAllies();
    for (let i = 0; i < 6; i++) { const a = -0.8 + i * .32, e = owMake(pick(['mari', 'mask', 'crow', 'knight']), P.x + Math.cos(a) * 120, P.y + Math.sin(a) * 70, i === 0); if (e) e.intro = 0 }
    pilot.on = true; pilot.fill = true;
    /* once the fight has started (it switches to the battle song), bring in the Fever song so the skill shot has no gap */
    setTimeout(() => { G.feverPrev = MUS.name; G.fvPre = 1; setTrack('fever', 1) }, 2600);
    await cap('Une seule touche', '一个攻击键', '离得近就挥砍，离得远就射击 · 救出的同伴并肩作战'); await W(4800);
    /* ============ 6. skill menu, chart, Fever ============ */
    mark('skill');
    if (MUS.name !== (FVT[ch().id] || 'fever')) { G.feverPrev = MUS.name; G.fvPre = 1; setTrack('fever', 1) }
    await until(() => mfLive(), 4000, 50);
    pilot.modal = true; stop(); G.fever = fCap(); UIB.closeT = 0; skMenu();
    await cap('Mouvement', '选择技能', '乐章值攒满就能放 · 每名人偶三个技能'); await W(2200);
    capOff(); skChoose(skSet()[1]); await W(400);
    await cap('Partition', '四键谱面', 'PERFECT 越多，倍率越接近 ×3.25');
    await until(() => CHT.res, 20000, 50); await W(700); capOff();
    await until(() => G.feverT > 0, 4000, 50); pilot.modal = false; pilot.on = true;
    for (let i = 0; i < 8; i++) { const a = i / 8 * TAU, e = owMake(pick(['mari', 'mask', 'crow', 'knight']), P.x + Math.cos(a) * 95, P.y + Math.sin(a) * 65, false); if (e) e.intro = 0 }
    await cap('Fever', '释放技能 · 进入 Fever', '流星雨落满整片战场'); await W(4200);
    /* ============ 7. items ============ */
    mark('items'); pilot.fill = false; stop(); for (const e of G.en) if (!e.dead && (e.x - P.x) ** 2 + (e.y - P.y) ** 2 < 260 * 260) { e.dead = 1; e.hp = 0 }
    for (const a of G.allies) a.hp = a.mhp * .45;
    await W(300); itSel(0);
    await cap('Potions', '药水与点心', '喝下去，或者扔给身边的同伴'); await W(1100);
    { const a = G.allies[0]; if (a) IN.aimA = Math.atan2(a.y - P.y, a.x - P.x) } itThrow(); IN.aimA = null; await W(1300);
    itSel(1); await W(400); itUse(); await W(1600);
    /* ============ 8. the big map ============ */
    mark('map'); capOff(); IT.sel = -1; hbRender();
    for (const it of G.ow.I) if (it.kind === 'theatre') it.seen = 1; if (G.ow.exp) G.ow.exp.fill(1);
    owMapBig(1); await cap('Carte', '展开地图', '看过的剧场都会标在上面'); await W(2800); owMapBig(0); capOff();
    /* ============ 9. the mask shop ============ */
    mark('shop'); black(true); await W(700); cutA();
    { const b = G.ow.bld.find(q => q.shop); if (b) { P.x = (b.x + b.w / 2) * OWT; P.y = (b.y + b.h) * OWT + 6; owEnterHouse(b) } }
    await until(() => G.owIn && !G.ow.entering && $('fade') && !$('fade').classList.contains('on'), 15000, 100); await W(900); cutB(); black(false);
    await W(1000); pilot.modal = true; G.petals = 1680; owShop({ name: '面具店' });
    await cap('Le masque d\'or', '城镇里的面具店', '旋律 · 药水 · 点心，用花瓣买'); await W(3200); capOff();
    /* ============ 10. inside a theatre ============ */
    mark('theatre'); black(true); await W(700); cutA(); closeModal(); pilot.modal = false; owLeaveHouse();
    await until(() => !G.owIn && G.state === 'play', 15000, 100); await W(600);
    P.x = th.x; P.y = th.y + 30; thEnter(th.k);
    await until(() => { clean(); return G.owW && !CUT.on && $('modal').hidden && G.state === 'play' }, 30000, 150);
    /* coming in from the shop the theatre asks for the song that is already 'current' and so stays silent: start it again */
    { const n = MUS.name || 'calm'; log.push(['thMusic', n, !!MUS.src, mfLive()]); if (!MUS.src && !mfLive()) { MUS.name = null; setTrack(n) } }
    await until(() => MUS.src || mfLive(), 5000, 100); await W(1200); cutB(); black(false);
    pilot.on = true; pilot.dir = route(200, false);
    await cap(ACTS[th.k - 1].name, '五座剧场，任意顺序演出', '每一座都是一栋宅邸：战场、手稿、会动的机关'); await W(4300);
    /* ============ 11. the stage ============ */
    mark('stage'); stop(); capOff(); black(true); await W(700); cutA();
    thStageGo(th.k);
    /* the boss walks on in silence (the game holds its song until she appears): start her song with the walk-on instead */
    await until(() => { clean(); return G.owArena && G.state === 'play' && (G.ots || G.boss) }, 30000, 50);
    try { const bm = curBoss().mus; if (bm) setTrack(bm); log.push(['bossMus', bm]) } catch (e) { } cutB(); black(false);
    await until(() => { clean(); return G.boss && !G.ots }, 9000, 100);
    pilot.on = true;
    await cap('La scène', '最深处的舞台', '打倒 Boss，救出关在金色鸟笼里的同伴'); await W(5200);
    /* ============ 12. end card ============ */
    mark('end'); capOff(); stop(); black(true); await W(800);
    card('<div class="eb">Welcome to the world of</div><div class="logo">Ave Mujica</div><s>假 面 回 廊</s><small>v2.3 · 开放世界 · Android / Windows / 网页</small>');
    await W(4400); cardOff(); await W(900);
    mark('done');
  } finally { clearInterval(tick); clearInterval(autoChart); stop(); pilot.modal = false }
  return log;
};
