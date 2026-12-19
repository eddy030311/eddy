"""X-002 試玩關（喵梦的线）end-to-end check.
Run: python -I tools/test/w5proto.py [index.html] [outdir] [--no-time]
Enters from the 「假面之下」 fork page, walks the corridor, fights, clears the room, climbs the stage, passes the door,
returns to the fork page; then times low / mid / high frames (software GL) against the world-1 open world, and takes
the phone-size shot. Screenshots go to docs/2.4/w5/ unless outdir is given. Prints errors N at the end."""
import sys, json, time
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
NOTIME = '--no-time' in sys.argv
ARGV = [a for a in sys.argv[1:] if a != '--no-time']
HTML = Path(ARGV[0]).resolve() if len(ARGV) > 0 else HERE.parents[1] / 'index.html'
OUT = Path(ARGV[1]).resolve() if len(ARGV) > 1 else HERE.parents[1] / 'docs' / '2.4' / 'w5'
OUT.mkdir(parents=True, exist_ok=True)
URL = HTML.as_uri() + '#skip'
SOFT = ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--autoplay-policy=no-user-gesture-required']
PLAIN = ['--autoplay-policy=no-user-gesture-required']
errs = []

def page(b, **kw):
    pg = b.new_page(**kw)
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    pg.on('console', lambda m: errs.append('console.error: ' + m.text) if m.type == 'error' else None)
    pg.goto(URL, wait_until='domcontentloaded', timeout=150000)
    pg.wait_for_function("()=>typeof startRun==='function'&&typeof W5==='object'", timeout=150000)
    pg.wait_for_timeout(2500)
    return pg

def enter(pg, real=True):
    """fork page -> 喵梦的线 -> title card -> play"""
    pg.evaluate("()=>{MODAL_T=-1e9;auInit();w3Branch()}")
    pg.wait_for_timeout(400)
    pg.evaluate("()=>MODAL_T=-1e9")
    if real: pg.click('#w5b')
    else: pg.evaluate("()=>$('w5b').click()")
    pg.wait_for_selector('#w5go', timeout=20000)
    pg.wait_for_timeout(300)
    pg.evaluate("()=>MODAL_T=-1e9")
    if real: pg.click('#w5go')
    else: pg.evaluate("()=>$('w5go').click()")
    pg.wait_for_timeout(500)
    return pg.evaluate("()=>({on:W5.on,world:G.world,state:G.state,modal:!modal.hidden,en:W5.en.length})")

# one bot tick: face a target, walk to it, melee when close, throw at range; keeps her alive (test only)
BOT = """([mode,tx,tz])=>{const p=W5.P;p.hp=Math.max(p.hp,40);for(const k of['w','a','s','d','j'])IN.keys[k]=false;IN.kMelee=IN.kRanged=false;
  let best=null,bd=1e9;if(mode==='fight')for(const e of W5.en){if(e.dead)continue;const d=Math.hypot(e.x-p.x,e.z-p.z);if(d<bd){bd=d;best=e}}
  let x=tx,z=tz;if(best&&(bd<11||mode==='fight')){x=best.x;z=best.z}
  const dx=x-p.x,dz=z-p.z,dl=Math.hypot(dx,dz);W5.yaw=Math.atan2(-dx,-dz);W5.pitch=best&&bd<11?.05:.12;
  if(best&&bd<11){if(bd>1.5){IN.keys.w=true;if(bd>4)IN.kRanged=true}else IN.kMelee=true}else if(dl>.35)IN.keys.w=true;
  return{x:+p.x.toFixed(2),z:+p.z.toFixed(2),y:+p.y.toFixed(2),hp:Math.round(p.hp),left:W5.left,room:W5.room,door:W5.doorOpen,done:W5.done,kills:W5.kills,dl:+dl.toFixed(2),hurt:p.hurtF>0||W5.eb.some(b=>Math.hypot(b.x-W5.cam.position.x,b.z-W5.cam.position.z)<2.5),near:best?+bd.toFixed(2):99}}"""

def bot(pg, mode, tx, tz, until, secs):
    t0 = time.time(); st = None
    while time.time() - t0 < secs:
        st = pg.evaluate(BOT, [mode, tx, tz])
        if until(st): return st, True
        pg.wait_for_timeout(90)
    return st, False

MEASURE = """secs=>new Promise((res,rej)=>{let start=0,last=0,n=0,work=0;frame=()=>{};
  function run(){try{const now=performance.now();if(!last)last=now;if(start&&now-start>=secs*1000)return res({ms:+((now-start)/n).toFixed(2),work:+(work/n).toFixed(2),n,res:GFX.res,cv:[cv.width,cv.height]});
    const dt=Math.min(.05,(now-last)/1000),t=performance.now();if(W5.on){W5.P.hp=W5.P.maxHp;w5Frame(dt)}else{P.inv=999;update(dt);render()}work+=performance.now()-t;
    if(start)n++;last=now;if(!start)start=performance.now();requestAnimationFrame(run)}catch(e){rej(e)}}requestAnimationFrame(run)})"""

res = {}
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome', headless=True, args=PLAIN)
    pg = page(b, viewport={'width': 1280, 'height': 720})
    res['entry'] = enter(pg)
    print('entry', res['entry'], flush=True)
    # corridor
    st, ok = bot(pg, 'walk', 0, -6, lambda s: s['z'] < -5.5, 12)
    pg.evaluate("()=>{IN.keys.w=false;W5.yaw=0;W5.pitch=.1}"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / 'w5_corridor.png'))
    res['corridor'] = st
    # corridor enemies and on into the room
    st, ok = bot(pg, 'walk', 0, -19, lambda s: s['room'] == 1, 60)
    res['room_entered'] = ok
    # room fight: grab a shot mid fight
    # a clean fight frame: inside the room, an enemy close in front, no hurt flash or orb in the lens
    st, ok = bot(pg, 'fight', 0, 0, lambda s: s['kills'] >= 2 and s['z'] < -19 and not s['hurt'] and s['near'] < 4, 60)
    pg.screenshot(path=str(OUT / 'w5_room_fight.png'))
    res['fight_shot'] = st
    st, ok = bot(pg, 'fight', 0, 0, lambda s: s['door'] == 1, 120)
    res['room_cleared'] = ok; res['after_fight'] = st
    # climb the steps onto the stage
    legs = []
    for tx, tz in ((-2.4, -26.8), (0.4, -26.8)):
        st, ok = bot(pg, 'walk', tx, tz, lambda s: s['dl'] < .4, 20); legs.append(ok)
    # on the first steps, looking up the stairs at the stage
    pg.evaluate("()=>{for(const k in IN.keys)IN.keys[k]=false;W5.yaw=-Math.PI*.5+.12;W5.pitch=.02}"); pg.wait_for_timeout(700)
    pg.screenshot(path=str(OUT / 'w5_height.png'))
    res['height_shot'] = pg.evaluate("()=>({x:+W5.P.x.toFixed(2),y:W5.P.y})")
    st, ok = bot(pg, 'walk', 5.5, -27.5, lambda s: s['dl'] < .4, 20); legs.append(ok)
    res['on_stage'] = st; res['stage_legs'] = legs; res['climbed'] = st['y'] > .95
    # through the door
    st, ok = bot(pg, 'walk', 0, -30.3, lambda s: s['dl'] < .5, 25)
    st, ok = bot(pg, 'walk', 0, -33, lambda s: s['done'] == 1, 25)
    res['passed_door'] = ok
    pg.evaluate("()=>{for(const k in IN.keys)IN.keys[k]=false}")
    pg.wait_for_selector('#w5go', timeout=10000)
    pg.evaluate("()=>MODAL_T=-1e9"); pg.click('#w5go'); pg.wait_for_timeout(600)
    print('flow', json.dumps({k: res[k] for k in res}, ensure_ascii=False), flush=True)
    res['back'] = pg.evaluate("()=>({fork:G.modalKind,w5:W5.on,world:G.world,state:G.state,hasClass:$('game').classList.contains('w5')})")
    print('back', res['back'], 'errors so far', len(errs), flush=True)
    pg.close()
    b.close()
    # frame times: W5 room fight vs world-1 open world, each tier, software GL
    b = p.chromium.launch(channel='chrome', headless=True, args=SOFT)
    ft = {}
    for lv in (() if NOTIME else ('low', 'mid', 'high')):
        pg = page(b, viewport={'width': 1280, 'height': 720})
        pg.evaluate(f"()=>setGfx24('{lv}')")
        pg.evaluate("()=>{MODAL_T=-1e9;auInit();w5start();closeModal()}")
        pg.evaluate("()=>{const p=W5.P;p.x=0;p.z=-19.5;W5.yaw=0;W5.room=1;for(const e of W5.en)if(e.home)e.st='chase'}")
        w5 = pg.evaluate(MEASURE, 15)
        pg.close()
        pg = page(b, viewport={'width': 1280, 'height': 720})
        pg.evaluate(f"()=>{{setGfx24('{lv}');auInit();WORLD=OWLAST=1;startRun(0,{{ow:1}});endCut()}}")
        pg.wait_for_timeout(1500)
        ow = pg.evaluate(MEASURE, 15)
        pg.close()
        ft[lv] = {'w5': w5, 'ow': ow}
        print(lv, json.dumps(ft[lv]), flush=True)
    res['frame'] = ft
    b.close()
    b = p.chromium.launch(channel='chrome', headless=True, args=PLAIN)
    # phone, landscape 844x390, touch
    pg = page(b, viewport={'width': 844, 'height': 390}, device_scale_factor=2, has_touch=True, is_mobile=True)
    res['phone_entry'] = enter(pg)
    bot(pg, 'walk', 0, -9, lambda s: s['z'] < -6.5, 12)
    pg.evaluate("()=>{for(const k in IN.keys)IN.keys[k]=false;W5.yaw=.15}"); pg.wait_for_timeout(600)
    res['phone_pad'] = pg.evaluate("()=>({pad:!$('pad').hidden,stick:!$('stickZone').hidden,touch:isTouch})")
    pg.screenshot(path=str(OUT / 'w5_phone_844x390.png'))
    pg.close()
    b.close()
print(json.dumps(res, ensure_ascii=False, indent=1))
print('errors', len(errs))
for e in errs[:30]:
    print(' ', e[:300])
