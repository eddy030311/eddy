"""2.4 smoke test: open index.html#skip, start an open-world run, wander and attack, report page errors.
Usage: python -I smoke.py <path to index.html> [seconds] [extra js to run after start]"""
import sys, time, pathlib
from playwright.sync_api import sync_playwright

html = pathlib.Path(sys.argv[1]).resolve().as_uri() + '#skip'
secs = float(sys.argv[2]) if len(sys.argv) > 2 else 12
extra = sys.argv[3] if len(sys.argv) > 3 else ''
errs = []
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome', headless=True, args=['--autoplay-policy=no-user-gesture-required'])
    pg = b.new_page(viewport={'width': 1280, 'height': 720})
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    pg.on('console', lambda m: errs.append('console.error: ' + m.text) if m.type == 'error' else None)
    pg.goto(html, wait_until='domcontentloaded', timeout=90000)
    pg.wait_for_function("()=>typeof startRun==='function'", timeout=90000)
    pg.wait_for_timeout(3000)
    pg.evaluate("()=>{MODAL_T=-1e9;auInit();OWLAST=1;WORLD=1;startRun(0,{ow:1})}")
    if extra:
        pg.wait_for_timeout(1500)
        print('extra ->', pg.evaluate(extra))
    t0 = time.time()
    # wander and attack so combat code runs
    keys = ['w', 'd', 's', 'a']
    i = 0
    while time.time() - t0 < secs:
        k = keys[i % 4]; i += 1
        pg.keyboard.down(k); pg.keyboard.press('j'); pg.wait_for_timeout(600); pg.keyboard.up(k)
    st = pg.evaluate("()=>({state:G.state,hp:P.hp,world:G.world,ow:!!G.ow,ver:(window.GAME_VER||{}).name})")
    pg.screenshot(path=str(pathlib.Path(__file__).with_name('smoke24.png')))
    b.close()
print('state', st)
print('errors', len(errs))
for e in errs[:30]:
    print(' ', e[:300])
