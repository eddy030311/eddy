"""Serial Chrome benchmark. Run python -I tools/test/perf24.py OUTPUT_DIR.
Use --ab for isolated PERF24 comparisons (high texture quality, all display
presets for W1 screenshot pairs). Each timing array is [mean, median, p95]
in ms, with the disabled group first. "scope" times selected functions,
"cpu" the complete synchronous draw, "dt" the interval to the next RAF.
Keep index.html beside assets. Stop other headless browsers before running.
"""
import argparse
import base64
import json
import math
from pathlib import Path
from statistics import mean
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
INIT = """()=>{
    window.realNow=performance.now.bind(performance);
    window.clock24=0;
    performance.now=()=>clock24;
    Date.now=()=>1700000000000+Math.floor(clock24);
    frame=()=>{};
    renderTrack=pumpRender=()=>{};
    renderNow=()=>{MUS.rendering=null};
    MODAL_T=-1e9;
}"""
START = """([level,w2])=>{
    setGfx24(level); auInit(); Math.random=thRng(842);
    if(w2){
        WORLD=2;OWLAST=0;
        const enter=enterRoom;
        enterRoom=function(){Math.random=thRng(77);return enter.apply(this,arguments)};
        startRun(CHARS.findIndex(c=>c.id==='oblivionis'));
    }else{
        WORLD=OWLAST=1; G.owTheme='forest';startRun(0,{ow:1});endCut();mkLoad()
    }
}"""
SCENES = {
    'ow': '()=>owFogTick(true)',
    'theatre': """()=>{
        Math.random=thRng(442);thSt(1).seen=1;thBuild(1,thSt(1));
        const zone=G.ow.I.find(i=>i.kind==='thzone');
        P.x=zone.x; P.y=zone.y; thTick(.016);owFogTick(true);
        for(let j=-2;j<=2;j++)eshoot(P.x+54,P.y-7,Math.PI+j*.32,70,{});
    }""",
    'mk': """()=>{
        Math.random=thRng(543);G.owArena=1;G.act=G.owTh=5;G.room=3;
        $('owMap').hidden=true;$('game').classList.remove('ow');
        enterRoom('boss');P.y=G.ots.stop;otsEnd();spawnBoss();endCut();
        if(!G.boss.mk||!G.mkSt)throw Error('MK missing');
    }""",
    'w2': """()=>{
        if(G.world!==2||!['combat','elite'].includes(G.type))throw Error('wrong room')
    }"""
}
# Real RAF intervals include deferred canvas work. A fixed step and seeded
# game clock keep gameplay identical even when rendering throughput changes.
RUN = """n=>new Promise((resolve,reject)=>{
    const dt=[],js=[];let last;
    function tick(){
        try{
            const now=realNow();
            if(last!==undefined)dt.push(now-last);
            else performance.mark('perf24-begin');
            if(dt.length===n){
                performance.mark('perf24-end');
                resolve({dt,js,size:[cv.width,cv.height],en:G.en.length});return
            }
            if(G.state!=='play'||G.paused||CUT.on||G.ots)throw Error('scene interrupted');
            last=now;clock24+=1000/60;update(1/60);render();
            if(!isTouch)drawReticle();
            js.push(realNow()-now);requestAnimationFrame(tick)
        }catch(e){reject(e)}
    }
    requestAnimationFrame(tick)
})"""
PROFILE = """()=>{
    const totals={},old={};
    for(const k of 'update render updHud owUpdate owDrawUnder owList owOverlay owEpic thEpic lightsDraw postDraw drawAmb owDrawRocks owLightPuts owAtmosUnder owAtmosOver owShadows thGlints thDoorFx thChand owDrawCaches owFogTick drawPlayer drawMK cineReflect cineShadows'.split(' ')){
        old[k]=window[k];totals[k]=0;
        window[k]=function(...args){const t=realNow();const v=old[k](...args);totals[k]+=realNow()-t;return v}
    }
    try{for(let i=0;i<40;i++){clock24+=1000/60;update(1/60);render()}}
    finally{Object.assign(window,old)}
    return Object.fromEntries(Object.entries(totals).map(([k,v])=>[k,+(v/40).toFixed(3)]))
}"""


# Use identical sprites, clock and random stream for both renders. Alternate
# groups in ABBA / BAAB order. No simulation steps during paired timings.
AB = r"""async scene=>{
 const metrics={}, rand=Math.random;
 const scopes={map:['owMapBase'],props:['owDrawUnder','owDrawItem'],theatre:['thLightPuts','thEpic'],light:['drawAmb','rayDraw','fogDraw','drawMkOb','lightsDraw']};
 const test=async (flag,fn)=>{
   const times=[[],[]],frame=[[],[]],scope=[[],[]],orig={};
   let cost=0;
   for(const key of scopes[flag]){
     orig[key]=window[key];window[key]=function(...args){
        const t=realNow(),v=orig[key](...args);cost+=realNow()-t;return v
     }
   }
   const raf=()=>new Promise(resolve=>requestAnimationFrame(()=>resolve(realNow())));
   for(const on of [0,1,1,0,1,0,0,1]){
     PERF24[flag]=on;
     Math.random=thRng(998);
     for(let j=-3;j<14;j++){
       const t=await raf();
       cost=0;const start=realNow(); fn(j);const cpu=realNow()-start;
       const dt=await raf()-t;
       if(j>=0){scope[on].push(cost);times[on].push(cpu);frame[on].push(dt)}
     }
   }
   const stat=xs=>xs.map(a=>{a.sort((a,b)=>a-b);return [a.reduce((s,x)=>s+x,0)/a.length,a[a.length>>1],a[Math.ceil(a.length*.95)-1]].map(v=>+v.toFixed(3))});
   Object.assign(window,orig);metrics[flag]={scope:stat(scope),cpu:stat(times),dt:stat(frame)};
   PERF24[flag]=1;
 };
 const o=G.ow,t=G.time;
 const snapRender=(on,level)=>{
   setGfx24(level);
   const saved=[G.lkx,G.lky];
   for(const k in PERF24)PERF24[k]=on;
   Math.random=thRng(1234);render();
   [G.lkx,G.lky]=saved;
   return cv.toDataURL()
 };
 metrics.pairs={};
 if(scene!=='w2'){
   for(const level of ['low','mid','high']){
     metrics.pairs[level]=[snapRender(0,level),snapRender(1,level)]
   }
 }
 const renderFixed=j=>{G.time=t+j/60;render()};
 if(scene==='ow'){
   const orig=o.g.slice(), exp=o.exp.slice(), snap=()=>o.mapBase.toDataURL();
   const check=()=>{
     PERF24.map=1;owMapBase(o);const v=snap();
     PERF24.map=0;owMapBase(o);if(snap()!==v)throw Error('map changed');
     PERF24.map=1;owMapBase(o)
   };
   check();o.exp.fill(1,0,600);check();o.g.fill(TL.WA,0,100);check();o.g.set(orig);o.exp.set(exp);check();
   await test('map',()=>{owMapBase(o);render()});
   await test('props',renderFixed)
 }
 if(scene==='theatre'){
   for(let x=0;x<RW;x+=59)for(let y=0;y<RH;y+=61){
     const cam={x,y},a=thLights24(o,cam);
     for(const l of o.lights){
       const m=Math.max(l.r,140);
       if(l.x>=x-m&&l.x<=x+VW+m&&l.y>=y-m&&l.y<=y+VH+m&&!a.includes(l))throw Error('missing light')
     }
   }
   await test('theatre',renderFixed)
 }
 if(scene==='mk'||scene==='w2')await test('light',renderFixed);
 Math.random=rand;G.time=t;
 return metrics
}"""


def compare_flags(page, scene, device, out):
    row = page.evaluate(AB, scene)
    for level, pair in row.pop('pairs').items():
        for i, img in enumerate(pair):
            (out / f'{device}-{level}-{scene}-{i}.png').write_bytes(
                base64.b64decode(img.split(',')[1]))
    return row


def measure(page, n):
    cdp = page.context.new_cdp_session(page)
    events, done = [], []
    cdp.on('Tracing.dataCollected', lambda x: events.extend(x['value']))
    cdp.on('Tracing.tracingComplete', done.append)
    cdp.send('Tracing.start', {'categories': '-*,devtools.timeline,blink.user_timing'})
    data = page.evaluate(RUN, n)
    heap = cdp.send('Runtime.getHeapUsage')
    cdp.send('Tracing.end')
    for _ in range(500):
        if done:
            break
        page.wait_for_timeout(20)
    assert done, 'incomplete trace'
    cdp.detach()
    marks = {e['name']: e for e in events if e['name'].startswith('perf24-')}
    a, b = marks['perf24-begin'], marks['perf24-end']
    gc = sum(e['name'] in ('MinorGC', 'MajorGC') and e['ph'] in ('B', 'X')
             and e['pid'] == a['pid'] and e['tid'] == a['tid']
             and a['ts'] <= e['ts'] <= b['ts'] for e in events)
    dt = data.pop('dt')
    data.update(avg=mean(dt), p95=sorted(dt)[math.ceil(.95*n)-1],
                cpu=mean(data.pop('js')), gc=gc, gc_s=gc*1000/sum(dt),
                heap=heap['usedSize']/2**20, external=heap['backingStorageSize']/2**20)
    return {k: round(v, 3) if isinstance(v, float) else v for k, v in data.items()}


def bench(browser, args):
    results = {}
    for device, w, h in [('phone', 844, 390), ('pc', 1280, 720)]:
        for level in args.levels:
            for w2 in (False, True):
                page = browser.new_page(viewport=dict(width=w, height=h), has_touch=device=='phone')
                errors = []
                page.on('pageerror', lambda e: errors.append(str(e)))
                page.add_init_script('Math.random=(()=>{let s=24;return ()=>((s=Math.imul(1664525,s)+1013904223)>>>0)/4294967296})()')
                page.goto(args.html.resolve().as_uri()+'#skip', wait_until='domcontentloaded', timeout=480000)
                page.wait_for_function("()=>typeof startRun==='function'", timeout=480000)
                page.evaluate(INIT)
                print(device, level, w2, 'loaded', flush=True)
                page.wait_for_timeout(500)
                page.evaluate(START, [level, w2])
                page.wait_for_function("""()=>{
                    if(CUT.on)endCut();
                    if(!$('actCard').hidden)$('actCard').click();
                    return G.state==='play'&&!G.paused&&!CUT.on&&!G.ots&&!!G.bg
                }""", polling=150, timeout=360000)
                page.evaluate('()=>document.fonts.ready.then(()=>true)')
                for scene, setup in SCENES.items():
                    if (scene=='w2') != w2:
                        continue
                    key = f'{device}-{level}-{scene}'
                    print(key, end=' ', flush=True)
                    page.evaluate(setup)
                    if scene=='mk':
                        page.wait_for_function('()=>Object.keys(MKI).length===Object.keys(MKM).length', timeout=180000)
                    page.wait_for_timeout(350)
                    page.evaluate("""()=>{Math.random=thRng(2424);P.inv=999;G.time=2;clock24=2000}""")
                    page.evaluate(RUN, 100 if args.ab and w2 else 30)
                    if not w2 and not args.ab:
                        png = page.evaluate("()=>cv.toDataURL().split(',')[1]")
                        (args.out / (key+'.png')).write_bytes(base64.b64decode(png))
                    row = results[key] = (compare_flags(page, scene, device, args.out)
                                          if args.ab else measure(page, args.frames))
                    if args.profile and not args.ab:
                        row['profile'] = page.evaluate(PROFILE)
                    print(row, flush=True)
                    assert not errors, errors
                    (args.out/'data.json').write_text(json.dumps(results, indent=2))
                page.close()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out', type=Path)
    parser.add_argument('--html', type=Path, default=ROOT/'index.html')
    parser.add_argument('--frames', type=int, default=120)
    parser.add_argument('--levels', nargs='+', default=['low','mid','high'])
    parser.add_argument('--profile', action='store_true')
    parser.add_argument('--ab', action='store_true', help='paired draw times and screenshots')
    args = parser.parse_args()
    if args.ab:
        args.levels = ['high']
    args.out.mkdir(exist_ok=True, parents=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel='chrome', args=[
            '--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader',
            '--allow-file-access-from-files','--disable-gpu-compositing','--disable-accelerated-2d-canvas','--disable-frame-rate-limit',
            '--autoplay-policy=no-user-gesture-required'])
        print(browser.version)
        try:
            bench(browser, args)
        finally:
            browser.close()
