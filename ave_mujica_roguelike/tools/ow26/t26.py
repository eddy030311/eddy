"""2.6 OWEX26 light test: one headless Chrome, one tab. Runs a world-1 open-world start with the switch off, then on,
wanders a little, runs a JS check file and reports page errors. Holds AveMujica/.chrome.lock while the browser is open.
Usage (from ave_mujica_roguelike/):  python -I tools/ow26/t26.py <check.js> [seconds] [shot.png WxH]
check.js: an expression `async ()=>{...}` evaluated after the switch-on start; its result is printed as JSON."""
import sys, time, json, pathlib, os
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[2]
LOCK = ROOT.parents[1] / '.chrome.lock'
html = (ROOT / 'index.html').as_uri() + '#skip'
chk = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8') if len(sys.argv) > 1 else '()=>0'
secs = float(sys.argv[2]) if len(sys.argv) > 2 else 4
shot = sys.argv[3] if len(sys.argv) > 3 else None
vp = [int(v) for v in sys.argv[4].split('x')] if len(sys.argv) > 4 else [844, 390]

t0 = time.time()
while LOCK.exists():
    if time.time() - t0 > 1800: print('lock still held after 30 min'); sys.exit(2)
    time.sleep(10)
LOCK.write_text('X 线 (ai-claude-2.6-x) t26.py', encoding='utf-8')
errs = []
try:
    with sync_playwright() as p:
        b = p.chromium.launch(channel='chrome', headless=True, args=['--autoplay-policy=no-user-gesture-required', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
        try:
            pg = b.new_page(viewport={'width': 1280, 'height': 720})
            pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
            pg.on('console', lambda m: errs.append('console.error: ' + m.text) if m.type == 'error' else None)
            pg.goto(html, wait_until='domcontentloaded', timeout=90000)
            pg.wait_for_function("()=>typeof startRun==='function'", timeout=90000)
            pg.wait_for_timeout(2500)
            def walk(s):
                t = time.time(); i = 0
                while time.time() - t < s:
                    k = 'wdsa'[i % 4]; i += 1
                    pg.keyboard.down(k); pg.keyboard.press('j'); pg.wait_for_timeout(500); pg.keyboard.up(k)
            # 1) switch off: the old game
            pg.evaluate("()=>{localStorage.removeItem('amj_run');OWEX26.on=0;MODAL_T=-1e9;auInit();OWLAST=1;WORLD=1;startRun(0,{ow:1})}")
            pg.wait_for_timeout(1500); pg.evaluate("()=>{if(typeof endCut==='function'&&CUT.on)endCut();MODAL_T=-1e9}")
            walk(secs)
            off = pg.evaluate("()=>({en:G.en.length,ex:!!G.ow.ex,snapEx:'ex' in JSON.parse(JSON.stringify(owSnap()))})")
            print('OFF', json.dumps(off, ensure_ascii=False), flush=True)
            # 2) switch on
            # reload the same tab so the two worlds are never in memory together
            pg.goto(html, wait_until='domcontentloaded', timeout=90000)
            pg.wait_for_function("()=>typeof startRun==='function'", timeout=90000)
            pg.wait_for_timeout(2500)
            pg.evaluate("()=>{localStorage.removeItem('amj_run');OWEX26.on=1;MODAL_T=-1e9;auInit();OWLAST=1;WORLD=1;startRun(0,{ow:1})}")
            pg.wait_for_timeout(1500); pg.evaluate("()=>{if(typeof endCut==='function'&&CUT.on)endCut();MODAL_T=-1e9}")
            walk(secs)
            if shot: pg.set_viewport_size({'width': vp[0], 'height': vp[1]}); pg.wait_for_timeout(800)
            r = pg.evaluate(chk)
            if shot: pg.wait_for_timeout(300); pg.screenshot(path=shot)
            print('ON', json.dumps(r, ensure_ascii=False)[:3000])
        finally:
            b.close()
finally:
    try: LOCK.unlink()
    except FileNotFoundError: pass
print('errors', len(errs))
for e in errs[:20]:
    print(' ', e[:300])
