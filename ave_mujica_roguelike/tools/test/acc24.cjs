// 2.4 A6 强音槽验证。用法（仓库根目录）：node ave_mujica_roguelike/tools/test/acc24.cjs
// 借 smoke24.py 打开游戏、开一局第一世界，再在页面里同步执行下面的检查：
//   1) 计数：命中 +1（0.06 s 内只算一次）、终结击 +2、擦弹 +2、受伤 −2、3 秒后每秒流失 1 格、满 8 格触发 1 次并清零；
//   2) F24.a6=0 时回到旧规则（连击每第 8 下）；
//   3) 5 名本体的强音被动生效，Mortis 填满强音槽的那一下本身也能送葬；
//   4) 60 秒持续战斗（自动攻击、怪物不断补充）里，新旧规则各自的强音次数。
const assert = require('node:assert/strict');
const { execFileSync } = require('node:child_process');
const path = require('node:path');

const page = String.raw`()=>{
const R={},log=[];endCut&&endCut();G.paused=false;MODAL_T=-1e9;
let acN=0,acChart=0;const acc0=accent;accent=function(c){if(c)acChart++;else acN++;return acc0.apply(this,arguments)};
const step=t=>{G.time+=t};
const hit=fin=>{step(.07);skHit(!!fin)};
const reset=()=>{G.acc24=0;G.acc24T=G.time;G.acc24D=0;acN=0;G.rc=0};
// 1) counting
reset();for(let i=0;i<7;i++)hit();R.seven={acc:G.acc24,n:acN};
hit();R.eight={acc:G.acc24,n:acN};
reset();G.skHT=G.time;skHit();R.throttle={acc:G.acc24};
reset();for(let i=0;i<4;i++)hit(1);R.fin4={acc:G.acc24,n:acN};
reset();P.grazed=0;G.eb.push({x:P.x+10,y:P.y-8,vx:-200,vy:0,r:3});graze24();R.graze={acc:G.acc24};G.eb.length=0;
reset();G.acc24=5;P.inv=0;P.dashT=0;P.down=0;const hp0=P.hp;hurtPlayer(1,null);R.hurt={acc:G.acc24,hurt:P.hp<hp0||P.sh>=0};P.hp=P.maxHp;P.inv=0;
reset();G.acc24=5;G.acc24T=G.time;for(let i=0;i<180;i++){step(1/60);accTick24(1/60)}R.drain3={acc:G.acc24};
for(let i=0;i<61;i++){step(1/60);accTick24(1/60)}R.drain4={acc:G.acc24};
for(let i=0;i<120;i++){step(1/60);accTick24(1/60)}R.drain6={acc:G.acc24};
// 2) flag off -> old rule
F24.a6=0;reset();for(let i=0;i<8;i++)hit();R.off={acc:G.acc24,n:acN};
for(let i=0;i<8;i++)hit();R.off16={n:acN};F24.a6=1;
// 3) passives (switch G.charIdx in place; ch() reads CHARS[G.charIdx])
const ci0=G.charIdx,idx=id=>CHARS.findIndex(c=>c.id===id),fill=()=>{G.acc24=7;hit()};
G.charIdx=idx('doloris');reset();P.hp=50;fill();R.doloris={hp:P.hp,n:acN};P.hp=P.maxHp;
G.charIdx=idx('timoris');reset();const sm0=P.shMax;P.shMax=50;P.sh=0;fill();R.timoris={sh:P.sh,n:acN};P.shMax=sm0;
G.charIdx=idx('amoris');reset();G.pStreak=0;const pb0=G.pb.length;fill();fill();R.amoris={hearts:G.pb.filter(b=>b.k==='heart').length,pb:G.pb.length-pb0,n:acN};G.pb.length=0;
G.charIdx=idx('oblivionis');reset();G.eb.length=0;const b={x:P.x+5,y:P.y-8,vx:0,vy:0,r:3};G.eb.push(b);fill();R.oblivionis={dead:!!b.dead,n:acN};G.eb.length=0;
G.charIdx=idx('mortis');reset();{const cr0=G.mods.crit;G.mods.crit=0;P.mPfT=-99;G.feverT=0;
  const e=makeEnemy0('mari',P.x+12,P.y);e.intro=0;e.hp=e.mhp*.3;G.acc24=7;step(.07);hurtEnemy(e,e.mhp*.05,{melee:1});
  R.mortis={dead:!!e.dead,n:acN,said:G.nums.some(q=>q.v==='送葬')};
  F24.a6=0;reset();G.rc=7;P.mPfT=-99;const e2=makeEnemy0('mari',P.x+12,P.y);e2.intro=0;e2.hp=e2.mhp*.3;step(.07);hurtEnemy(e2,e2.mhp*.05,{melee:1});
  R.mortisOld={dead:!!e2.dead,n:acN};F24.a6=1;G.mods.crit=cr0;G.en=G.en.filter(q=>q!==e&&q!==e2)}
G.charIdx=ci0;
// 4) 60 s of sustained combat with auto attack: standing in the crowd (gets hit), and invulnerable (pure output)
const sim=(on,sec,safe)=>{F24.a6=on;reset();acChart=0;G.en.length=0;G.eb.length=0;G.pb.length=0;let kills=0,hurt=0,hits=0,lh=G.skHT;const hp=P.hp;
  IN.mRanged=true;G.charIdx=ci0;
  const spawn=()=>{const a=Math.random()*6.283,r=26+Math.random()*30;const e=makeEnemy0(Math.random()<.5?'mari':'mask',P.x+Math.cos(a)*r,P.y+Math.sin(a)*r);e.intro=0;e.st='chase';return e};
  for(let f=0;f<sec*60;f++){
    if(G.en.filter(e=>!e.dead).length<5)spawn();
    if(safe)P.inv=1;const h0=P.hp+P.sh;update(1/60);if(P.hp+P.sh<h0)hurt++;if(G.skHT!==lh){hits++;lh=G.skHT}
    P.hp=P.maxHp;P.down=0;G.paused=false;if(CUT.on)endCut();
    for(const e of G.en)if(!e.dead&&(e.x-P.x)**2+(e.y-P.y)**2>160*160){e.x=P.x+20;e.y=P.y}
    kills=G.kills}
  IN.mRanged=false;return{acc:acN,chart:acChart,hurtFrames:hurt,hits,rcMax:G.rcMax}};
const k0=G.kills;R.sim60new=sim(1,60);R.sim60old=sim(0,60);R.safe60new=sim(1,60,1);R.safe60old=sim(0,60,1);P.inv=0;F24.a6=1;R.kills=G.kills-k0;
accent=acc0;G.en.length=0;
return JSON.stringify(R)}`;

const root = path.join(__dirname, '../..');
const out = execFileSync('python', ['-I', path.join(__dirname, 'smoke24.py'), path.join(root, 'index.html'), '1', page],
  { encoding: 'utf8', maxBuffer: 1 << 24, timeout: 600000 });
const line = out.split(/\r?\n/).find(l => l.startsWith('extra -> '));
if (!line) { console.log(out); throw new Error('no result'); }
const R = JSON.parse(line.slice(9));
const errs = +(out.match(/^errors (\d+)/m) || [0, -1])[1];
console.log(JSON.stringify(R, null, 1));
assert.deepEqual(R.seven, { acc: 7, n: 0 }, '7 次命中不触发');
assert.deepEqual(R.eight, { acc: 0, n: 1 }, '第 8 次命中触发 1 次并清零');
assert.equal(R.throttle.acc, 0, '0.06 s 内的第二次命中不计');
assert.deepEqual(R.fin4, { acc: 0, n: 1 }, '4 次终结击 = 8 格');
assert.equal(R.graze.acc, 2, '擦弹 +2');
assert.equal(R.hurt.acc, 3, '受伤 −2');
assert.equal(R.drain3.acc, 5, '3 秒内不流失');
assert.equal(R.drain4.acc, 4, '第 4 秒流失 1 格');
assert.equal(R.drain6.acc, 2, '之后每秒 1 格');
assert.deepEqual(R.off, { acc: 0, n: 1 }, 'F24.a6=0 回到连击每第 8 下');
assert.equal(R.off16.n, 2);
assert(R.doloris.n === 1 && R.doloris.hp > 50, 'Doloris 强音治疗');
assert(R.timoris.n === 1 && R.timoris.sh >= 3, 'Timoris 强音护盾');
assert(R.amoris.n === 2 && R.amoris.hearts >= 10, 'Amoris 每 2 次强音一圈爱心');
assert(R.oblivionis.n === 1 && R.oblivionis.dead, 'Oblivionis 强音抹弹');
assert(R.mortis.n === 1 && R.mortis.dead && R.mortis.said, 'Mortis 填满那一下送葬');
assert(R.sim60new.acc > 0 && R.safe60new.acc > 0 && R.safe60old.acc > 0, '60 秒战斗里有强音');
assert.equal(errs, 0, '页面无报错');
console.log(`60 s 站桩挨打：新规则强音 ${R.sim60new.acc} 次，旧规则 ${R.sim60old.acc} 次（受击帧 ${R.sim60new.hurtFrames} / ${R.sim60old.hurtFrames}，计数命中 ${R.sim60new.hits} / ${R.sim60old.hits}）`);
console.log(`60 s 不受伤：新规则强音 ${R.safe60new.acc} 次，旧规则 ${R.safe60old.acc} 次（计数命中 ${R.safe60new.hits} / ${R.safe60old.hits}）；页面报错 ${errs}`);
