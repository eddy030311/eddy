"""X-009 喵梦的线（镜头之外）five-chapter check.
Run: python -I tools/test/w5full.py [index.html] [outdir] [--chapters 12345] [--no-time] [--no-fx] [--base old.html]
     [--only-time] [--soft] [--rounds 3] [--secs 6]
1. Enters from the 「假面之下」 fork page by real clicks, then a bot plays every chapter in order: follows the in-game guide
   points, fights each encounter and boss (aims with the camera, throws, swings, dashes out of telegraphs), clicks through
   the chapter / outro / ending cards and ends back on the fork page. Its HP is kept at 40 or more (test only).
   Once in chapter 1 it dies on purpose after the first checkpoint and checks that the retry resumes there.
   Counts every time it had to be moved because it got stuck or a fight dragged on (should stay 0).
2. Effect on / off pairs (SSAO, volumetric fog + shafts, volumetric clouds, depth of field, motion blur).
3. Frame cost (software GL, 1280x720): low / mid / high presets and each effect alone, plus the X-002 trial room from
   --base (an older index.html in the same folder) for the same tiers. Prints errors N at the end."""
import sys, json, time
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding='utf-8')

HERE = Path(__file__).resolve().parent
ARGV = sys.argv[1:]
def opt(name, default=None):
    if name in ARGV:
        i = ARGV.index(name); v = ARGV[i + 1]; del ARGV[i:i + 2]; return v
    return default
CHAPTERS = [int(c) for c in opt('--chapters', '12345')]
ROUNDS = int(opt('--rounds', '3')); MEAS_S = float(opt('--secs', '6'))
BASE = opt('--base')
NOTIME = '--no-time' in ARGV; NOFX = '--no-fx' in ARGV; SOFTGL = '--soft' in ARGV; ONLYTIME = '--only-time' in ARGV
if ONLYTIME: NOFX = True
ARGV = [a for a in ARGV if not a.startswith('--')]
HTML = Path(ARGV[0]).resolve() if len(ARGV) > 0 else HERE.parents[1] / 'index.html'
OUT = Path(ARGV[1]).resolve() if len(ARGV) > 1 else HERE.parents[1] / 'docs' / '2.4' / 'w5'
OUT.mkdir(parents=True, exist_ok=True)
SOFT = ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--autoplay-policy=no-user-gesture-required']
PLAIN = ['--autoplay-policy=no-user-gesture-required']
errs = []

def page(b, url=None, **kw):
    pg = b.new_page(**kw)
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    pg.on('console', lambda m: errs.append('console.error: ' + m.text) if m.type == 'error' else None)
    pg.goto((url or HTML.as_uri()) + '#skip', wait_until='domcontentloaded', timeout=180000)
    pg.wait_for_function("()=>typeof startRun==='function'&&typeof W5==='object'", timeout=180000)
    pg.wait_for_timeout(2500)
    return pg

def click(pg, sel):
    pg.evaluate("()=>MODAL_T=-1e9")
    pg.click(sel)
    pg.wait_for_timeout(250)

# one bot tick: fight whatever is awake, else walk to the guide point; dash out of a mark that is about to land
BOT = """()=>{const p=W5.P,L=W5.L;if(!L)return null;p.hp=Math.max(p.hp,40);for(const k of['w','a','s','d'])IN.keys[k]=false;IN.kMelee=IN.kRanged=false;
  const cam=W5.cam.position,B=W5.B&&!W5.B.dead?W5.B:null;let tgt=null,bd=1e9;
  for(const e of W5.en){if(e.dead||e.sp>0||(e.m&&!e.m.visible))continue;const d=Math.hypot(e.x-p.x,e.z-p.z)+(e.boss?3:0);if(d<bd){bd=d;tgt=e}}
  const fight=!!tgt&&(W5.left>0||!!B);let tx,tz,ty;
  if(fight){tx=tgt.x;tz=tgt.z;ty=tgt.y+Math.min(tgt.d.h,2.6)*(tgt.boss?.8:.55)}else{const r=L.route[W5.rt];tx=r[0];tz=r[1];ty=w5ground(tx,tz)+1}
  const dx=tx-p.x,dz=tz-p.z,dl=Math.hypot(dx,dz),ax=tx-cam.x,az=tz-cam.z,ay=ty-cam.y;
  W5.yaw=Math.atan2(-ax,-az);W5.pitch=fight?clamp(Math.atan2(-ay,Math.hypot(ax,az)),-.45,.65):.06;
  const danger=W5.tg.some(o=>o.dmg&&o.k!=='r'&&o.t<.45&&w5tgHit(o))||W5.tg.some(o=>o.k==='r'&&o.dmg&&!o.hit&&Math.hypot(p.x-o.x,p.z-o.z)-o.R<1.3&&Math.hypot(p.x-o.x,p.z-o.z)>o.R);
  if(fight){const bdd=bd-(tgt.boss?3:0);if(bdd>8)IN.keys.w=true;else if(bdd<2.2)IN.kMelee=true;if(bdd>=2.2)IN.kRanged=true;IN.keys[Math.floor(G.time/1.4)%2?'a':'d']=true}
  else if(dl>.3)IN.keys.w=true;
  if(danger&&p.dashCd<=0){IN.keys.w=false;IN.keys.a=true;IN.dashQ=true}
  const c=w5at(p.x,p.z);
  return{ch:W5.ch,x:+p.x.toFixed(2),z:+p.z.toFixed(2),y:+p.y.toFixed(2),hp:Math.round(p.hp),rt:W5.rt,nrt:L.route.length,dl:+dl.toFixed(2),fight,left:W5.left,boss:!!B,bossHp:B?B.ents.reduce((s,e)=>s+Math.max(0,e.hp),0):0,
    done:W5.done,ck:W5.ckIdx,out:!!c&&!isFinite(c.ceil),sec:L.secs[c?c.sec:0],kills:W5.kills,tg:W5.tg.length,modal:modal.hidden?'':G.modalKind,danger}}"""

res = {'chapters': {}, 'moved': 0, 'forced': 0}
with sync_playwright() as p:
    if not ONLYTIME:
        b = p.chromium.launch(channel='chrome', headless=True, args=PLAIN)
        pg = page(b, viewport={'width': 1280, 'height': 720})
        pg.evaluate("()=>{MODAL_T=-1e9;auInit();best.w5ch=Math.max(best.w5ch||1,%d);w3Branch()}" % min(CHAPTERS))
        pg.wait_for_timeout(400)
        click(pg, '#w5b'); pg.wait_for_selector('#w5c1', timeout=30000)
        res['title'] = pg.evaluate("()=>({on:W5.on,world:G.world,kind:G.modalKind,btns:[...panel.querySelectorAll('button')].map(b=>b.textContent)})")
        click(pg, '#w5c%d' % CHAPTERS[0])
        died_once = False
        for ch in CHAPTERS:
            pg.wait_for_selector('#w5go', timeout=60000)
            info = pg.evaluate("()=>({kind:G.modalKind,h:panel.querySelector('h3').textContent})")
            click(pg, '#w5go')
            t0 = time.time(); shots = set(); best_d = 1e9; last_rt = -1; stall = time.time(); fight_t = None; st = None; boss_seen = False
            log = {'card': info, 'secs': set(), 'moved': 0, 'forced': 0, 'min_hp': 999}
            while time.time() - t0 < 600:
                st = pg.evaluate(BOT)
                if st is None or st['modal'] in ('w5outro', 'w5end'):
                    break
                if st['modal'] == 'w5dead':
                    click(pg, '#w5go'); continue
                log['secs'].add(st['sec']); log['min_hp'] = min(log['min_hp'], st['hp'])
                boss_seen = boss_seen or st['boss']
                # one shot per chapter outdoors, one in the boss fight
                if st['out'] and 'out' not in shots and not st['fight']:
                    shots.add('out'); pg.wait_for_timeout(300); pg.screenshot(path=str(OUT / f'w5c{ch}_outdoor.png'))
                if st['boss'] and 'boss' not in shots and st['tg'] > 0 and time.time() - (fight_t or time.time()) > 6:
                    shots.add('boss'); pg.screenshot(path=str(OUT / f'w5c{ch}_boss.png'))
                # checkpoint retry, once: die after the first checkpoint of chapter 1, resume there
                if ch == CHAPTERS[0] and not died_once and st['ck'] >= 1 and not st['fight']:
                    died_once = True
                    before = pg.evaluate("()=>({ck:W5.ckRec.idx,x:W5.ckRec.x,z:W5.ckRec.z,clr:W5.ckRec.clr})")
                    pg.evaluate("()=>{for(const k in IN.keys)IN.keys[k]=false;IN.kMelee=IN.kRanged=false;W5.P.inv=0;W5.P.dashT=0;W5.P.hp=1;W5.P.sh=0;w5hurt(50)}")
                    pg.wait_for_selector('#w5go', timeout=10000); click(pg, '#w5go'); pg.wait_for_timeout(500)
                    after = pg.evaluate("()=>({ck:W5.ckIdx,x:+W5.P.x.toFixed(2),z:+W5.P.z.toFixed(2),hp:W5.P.hp,clr:W5.L.enc.filter(e=>W5.enc[e.id].st===2).map(e=>e.id),dead:!!W5.P.dead})")
                    res['retry'] = {'before': before, 'after': after, 'ok': after['ck'] == before['ck'] and abs(after['x'] - before['x']) < .1 and abs(after['z'] - before['z']) < .1 and after['clr'] == before['clr'] and not after['dead']}
                    print('retry', res['retry'], flush=True)
                    continue
                # stuck walking: no progress toward the guide point for 7 s -> move her there (counted)
                if st['fight']:
                    fight_t = fight_t or time.time()
                    if time.time() - fight_t > (150 if st['boss'] else 100):
                        print('  forced', st, pg.evaluate("()=>W5.en.filter(e=>!e.dead).map(e=>[e.k,+e.x.toFixed(1),+e.z.toFixed(1),+e.y.toFixed(1),e.hp|0,e.ph||''])"), flush=True)
                        pg.evaluate("()=>{for(const e of W5.en)if(!e.dead){e.inv=0;w5dmg(e,1e5,0,1)}}"); log['forced'] += 1; fight_t = None
                    stall = time.time(); best_d = 1e9
                else:
                    fight_t = None
                    if st['rt'] != last_rt: last_rt = st['rt']; best_d = st['dl']; stall = time.time()
                    elif st['dl'] < best_d - .3: best_d = st['dl']; stall = time.time()
                    elif time.time() - stall > 7 and not st['done']:
                        pg.evaluate("()=>{const r=W5.L.route[W5.rt],p=W5.P;p.x=r[0];p.z=r[1];p.y=w5ground(r[0],r[1])}"); log['moved'] += 1; stall = time.time()
                        print('  moved to guide point', st['rt'], st, flush=True)
                pg.wait_for_timeout(70)
            log['secs'] = sorted(x for x in log['secs'] if x)
            log['end'] = st; log['secs_t'] = round(time.time() - t0); log['boss_seen'] = boss_seen
            if 'boss' not in shots: pg.screenshot(path=str(OUT / f'w5c{ch}_boss.png'))
            res['chapters'][ch] = log; res['moved'] += log['moved']; res['forced'] += log['forced']
            print('chapter', ch, json.dumps(log, ensure_ascii=False), flush=True)
            if st and st['modal'] == 'w5end':
                pg.wait_for_timeout(400); pg.screenshot(path=str(OUT / 'w5_ending.png'))
                click(pg, '#w5go'); pg.wait_for_timeout(600)
                res['back'] = pg.evaluate("()=>({fork:G.modalKind,w5:W5.on,world:G.world,cls:$('game').classList.contains('w5'),clears:best.w5,ch:best.w5ch})")
                print('back', res['back'], flush=True)
            elif st and st['modal'] == 'w5outro':
                if ch != CHAPTERS[-1]:
                    click(pg, '#w5go')
        pg.close(); b.close()

    # effect on / off pairs at fixed viewpoints (hardware path if any; the look is the same)
    if not NOFX:
        b = p.chromium.launch(channel='chrome', headless=True, args=PLAIN)
        pg = page(b, viewport={'width': 1280, 'height': 720})
        pg.evaluate("()=>{MODAL_T=-1e9;auInit();w5start();closeModal();W5.done=0}")
        views = {  # effect key, value, chapter, grid x, grid j, yaw, pitch
            'ao': ('w5ao', 2, 1, 23.5, 44.5, .5, .25), 'fog': ('w5fog', 2, 5, 19.5, 60, 0, .05), 'cloud': ('w5cloud', 2, 3, 19.5, 33, .15, -.42),
            'dof': ('w5dof', 1, 2, 19.5, 36, 0, .04), 'mb': ('w5mb', 1, 2, 16, 40, 0, .05)}
        for name, (k, v, ch, x, j, yaw, pitch) in views.items():
            for on in (0, 1):
                pg.evaluate(f"""()=>{{setGfx24('low');setGfx24('custom','res',1);setGfx24('custom','{k}',{v if on else 0});if('{k}'!=='w5cloud')setGfx24('custom','w5cloud',0);
                  closeModal();w5go({ch},{{idx:0,x:{x},z:-{j},yaw:{yaw},clr:[],ev:[0,1,2,3,4]}});W5.done=0;W5.L.enc.forEach(e=>W5.enc[e.id].st=2);for(const id in W5.shut)W5.shut[id]=false;w5gates();W5.pitch={pitch};W5.sub=[]}}""")
                pg.wait_for_timeout(1200)
                if name == 'mb':  # turn the camera fast for a few frames, then grab one mid-turn
                    pg.evaluate("()=>new Promise(r=>{let n=0;const f=()=>{W5.yaw+=.09;if(++n<8)requestAnimationFrame(f);else r()};requestAnimationFrame(f)})")
                    pg.evaluate("()=>{const y=W5.yaw;frame=()=>{};W5.yaw=y+.09;w5Frame(.016)}")
                pg.screenshot(path=str(OUT / f'w5fx_{name}_{"on" if on else "off"}.png'))
                if name == 'mb': pg.reload(); pg.wait_for_function("()=>typeof W5==='object'&&typeof startRun==='function'", timeout=180000); pg.wait_for_timeout(2000); pg.evaluate("()=>{MODAL_T=-1e9;auInit();w5start();closeModal();W5.done=0}")
        res['fx'] = list(views)
        pg.close(); b.close()

    # frame cost. work = w5Frame plus gl.finish(), i.e. the whole frame on the CPU and the GPU. Old and new pages take
    # turns, ROUNDS rounds of MEASURE seconds each, and the median is kept, so a busy machine skews both the same way.
    # Hardware GL by default; --soft uses SwiftShader (slow and noisy on a loaded machine).
    MEASURE = """secs=>new Promise((res,rej)=>{let start=0,last=0,n=0,work=[];frame=()=>{};const gl=R3.r.getContext();
      function run(){try{const now=performance.now();if(!last)last=now;if(start&&now-start>=secs*1000&&work.length){work.sort((a,b)=>a-b);return res({ms:+((now-start)/n).toFixed(1),work:+work[work.length>>1].toFixed(2),p90:+work[Math.floor(work.length*.9)].toFixed(2),n})}
        const dt=Math.min(.05,(now-last)/1000),t=performance.now();W5.P.hp=W5.P.maxHp;W5.yaw+=dt*.25;w5Frame(dt);gl.finish();if(start)work.push(performance.now()-t);
        if(start)n++;last=now;if(!start)start=performance.now();requestAnimationFrame(run)}catch(e){rej(String(e))}}requestAnimationFrame(run)})"""
    ft = {}
    if not NOTIME:
        b = p.chromium.launch(channel='chrome', headless=True, args=SOFT if SOFTGL else PLAIN)
        cases = [('low', None), ('mid', None), ('high', None), ('low+ao', ('w5ao', 2)), ('low+fog', ('w5fog', 2)), ('low+cloud', ('w5cloud', 2)), ('low+dof', ('w5dof', 1)), ('low+mb', ('w5mb', 1))]
        if BASE: cases += [('x002 low', 'low'), ('x002 mid', 'mid'), ('x002 high', 'high')]
        runs = {}
        for rnd in range(ROUNDS):
            for name, extra in cases:
                if name.startswith('x002'):  # the X-002 trial room, same machine and tiers
                    pg = page(b, url=Path(BASE).resolve().as_uri(), viewport={'width': 1280, 'height': 720})
                    pg.evaluate(f"()=>{{setGfx24('{extra}');MODAL_T=-1e9;auInit();w5start();closeModal();const p=W5.P;p.x=0;p.z=-19.5;W5.yaw=0;W5.room=1;for(const e of W5.en)if(e.home)e.st='chase'}}")
                else:
                    pre = name.split('+')[0]
                    pg = page(b, viewport={'width': 1280, 'height': 720})
                    pg.evaluate(f"()=>{{setGfx24('{pre}');" + (f"setGfx24('custom','{extra[0]}',{extra[1]});" if extra else "") + "MODAL_T=-1e9;auInit();w5start();closeModal();" +
                                "w5go(3,{idx:1,x:19.5,z:-34,yaw:.1,clr:[1],ev:[0,1,2,3]});W5.done=0}")
                pg.wait_for_timeout(800)
                r = pg.evaluate(MEASURE, MEAS_S)
                if not name.startswith('x002'): r['q'] = pg.evaluate("()=>w5q()")
                runs.setdefault(name, []).append(r)
                print('frame', rnd, name, r, flush=True)
                pg.close()
        for name, rs in runs.items():
            rs = sorted(rs, key=lambda r: r['work']); ft[name] = dict(rs[len(rs) >> 1], rounds=[r['work'] for r in runs[name]])
            print('frame median', name, ft[name], flush=True)
        b.close()
    res['frame'] = ft

    # phone, landscape 844x390, touch
    if not ONLYTIME:
        b = p.chromium.launch(channel='chrome', headless=True, args=PLAIN)
        pg = page(b, viewport={'width': 844, 'height': 390}, device_scale_factor=2, has_touch=True, is_mobile=True)
        pg.evaluate("()=>{MODAL_T=-1e9;auInit();w3Branch()}"); pg.wait_for_timeout(400)
        pg.evaluate("()=>{MODAL_T=-1e9;$('w5b').click()}"); pg.wait_for_selector('#w5c1')
        pg.evaluate("()=>{MODAL_T=-1e9;$('w5c1').click()}"); pg.wait_for_selector('#w5go'); pg.evaluate("()=>{MODAL_T=-1e9;$('w5go').click()}")
        pg.wait_for_timeout(1500)
        res['phone'] = pg.evaluate("()=>({pad:!$('pad').hidden,stick:!$('stickZone').hidden,touch:isTouch,q:w5q(),w5:W5.on})")
        pg.screenshot(path=str(OUT / 'w5_phone_844x390.png'))
        pg.close(); b.close()

print(json.dumps(res, ensure_ascii=False, indent=1, default=list))
print('errors', len(errs))
for e in errs[:30]:
    print(' ', e[:300])
