"""第二世界开局逐像素对比（沿用 M2 方法）。
用法（仓库根目录）：python -I ave_mujica_roguelike/tools/test/w2cmp24.py <基线.html> <新.html> [输出目录]
两个 html 都要放在 ave_mujica_roguelike/ 下（共用 assets）。固定随机种子与 performance.now，停掉 RAF，
停掉配乐渲染（它在异步计时器里取随机数），WORLD=2 以 Oblivionis 开局，跳过过场与章节卡，在第一战斗房间按住 D 走 100 帧（1/60 s），手动 render() 后截图，用 Pillow 逐像素比较 RGB。"""
import sys, pathlib
from playwright.sync_api import sync_playwright
from PIL import Image, ImageChops

INIT = r"""(()=>{let s=24>>>0;window.__seed=n=>{s=n>>>0};Math.random=()=>{s=(s+0x6D2B79F5)>>>0;let t=s;t=Math.imul(t^t>>>15,t|1);t^=t+Math.imul(t^t>>>7,t|61);return((t^t>>>14)>>>0)/4294967296};
let T=0;const pn=performance.now.bind(performance);window.__real=pn;performance.now=()=>window.__hold?T:pn();window.__adv=ms=>{T+=ms};
const raf=window.requestAnimationFrame.bind(window);window.requestAnimationFrame=cb=>window.__hold?0:raf(t=>cb(window.__hold?T:t));
const dn=Date.now;Date.now=()=>window.__hold?1700000000000+T:dn()})()"""

def shot(pg_html, out, p):
    errs = []
    b = p.chromium.launch(channel='chrome', headless=True, args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--disable-accelerated-2d-canvas', '--autoplay-policy=no-user-gesture-required'])
    pg = b.new_page(viewport={'width': 640, 'height': 360})
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.add_init_script(INIT)
    pg.goto(pathlib.Path(pg_html).resolve().as_uri() + '#skip', wait_until='domcontentloaded', timeout=180000)
    pg.wait_for_function("()=>typeof startRun==='function'", timeout=180000)
    pg.wait_for_timeout(3000)
    # freeze the loop and re-seed right before the run, so the title screen's real-time frames do not matter
    # the music renderer (renderTrack / pumpRender / renderNow -> noise) draws random numbers on async timers: stub it out; and re-seed whenever a room is entered
    pg.evaluate("()=>{MODAL_T=-1e9;renderTrack=function(){};renderNow=function(){MUS.rendering=null};pumpRender=function(){};{const er=enterRoom;enterRoom=function(){__seed(77);return er.apply(this,arguments)}}if(typeof setGfx24==='function')setGfx24('high');window.__hold=true}")
    pg.wait_for_timeout(500)
    pg.evaluate("()=>{__seed(24);WORLD=2;OWLAST=0;startRun(CHARS.findIndex(c=>c.id==='oblivionis'))}")
    # skip the prologue cut and the chapter card until the first combat room is live
    for _ in range(240):
        st = pg.evaluate("()=>{if(CUT.on)endCut();const c=document.getElementById('actCard');if(c&&!c.hidden)c.click();return {s:G.state,p:G.paused,t:G.type,cut:CUT.on,ots:!!G.ots,modal:!document.getElementById('modal').hidden}}")
        if st['s'] == 'play' and not st['p'] and not st['cut'] and not st['ots'] and st['t'] in ('combat', 'elite') and not st['modal']:
            break
        pg.wait_for_timeout(500)
    pg.wait_for_timeout(300)
    # a fixed 90 frames for the first wave to come in, then 100 frames walking right
    # async loading (IndexedDB, timers) can consume random numbers in a different order: re-seed once the room is live
    ready = pg.evaluate("()=>{__seed(2424);G.time=Math.round(G.time*1e3)/1e3;return {en:G.en.map(e=>[e.t,Math.round(e.x),Math.round(e.y)]),wv:(G.waves||[]).length,obs:(G.obs||[]).length,px:P.x,py:P.y,t:G.time,room:G.room,act:G.act}}")
    pg.evaluate("()=>{for(let i=0;i<90;i++){__adv(1000/60);update(1/60)}}")
    pg.keyboard.down('d')
    info = pg.evaluate("()=>{for(let i=0;i<100;i++){__adv(1000/60);update(1/60)}render();return {x:+P.x.toFixed(3),y:+P.y.toFixed(3),en:G.en.filter(e=>!e.dead).length,type:G.type,world:G.world}}")
    pg.keyboard.up('d')
    # the room banner is a DOM overlay that fades on a real-time CSS animation: let it finish
    pg.wait_for_timeout(8000)
    pg.screenshot(path=out)
    b.close()
    return info, ready, errs

base, new = sys.argv[1], sys.argv[2]
od = pathlib.Path(sys.argv[3] if len(sys.argv) > 3 else '.')
with sync_playwright() as p:
    r1 = shot(base, str(od / 'w2_base.png'), p)
    r2 = shot(new, str(od / 'w2_new.png'), p)
print('base', r1)
print('new ', r2)
a = Image.open(od / 'w2_base.png').convert('RGB'); c = Image.open(od / 'w2_new.png').convert('RGB')
d = ImageChops.difference(a, c)
diff = sum(1 for px in d.get_flattened_data() if px != (0, 0, 0)) if hasattr(d, 'get_flattened_data') else sum(1 for px in d.getdata() if px != (0, 0, 0))
print('pixels', a.size[0] * a.size[1], 'diff', diff)
