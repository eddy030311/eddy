"""Run with python -I tools/test/gfx24.py. Saves ignored gfx_*.png beside this file."""
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
URL = (HERE.parents[1] / 'index.html').as_uri() + '#skip'

# Pin quality and bypass the game's 60/120 FPS limiter. Use the real update
# and render passes, one per RAF, so the interval includes canvas presentation.
START = """level => {
    setGfx24(level);
    auInit();
    WORLD = OWLAST = 1;
    Math.random = thRng(842);
    G.owTheme = 'forest';
    startRun(0, {ow:1});
    endCut();
    frame = () => {};
    P.inv = 999;
    return [cv.width, G.bg.bgS, G.state, G.paused]
}"""

THEATRE = """() => {
    Math.random = thRng(442);
    thSt(1).seen = 1;
    thBuild(1, thSt(1));
    const it = G.ow.I.find(i => i.kind === 'thzone');
    P.x = it.x;
    P.y = it.y;
    P.inv = 999;
    thTick(.016);
    owFogTick(true);
    G.time = 2;
    // Use the same five incoming shots in each comparison screenshot.
    for (let j = -2; j <= 2; j++) eshoot(P.x+54, P.y-7, Math.PI+j*.32, 70, {});
    for (const b of G.eb) {
        b.x += b.vx*.36;
        b.y += b.vy*.36
    }
    update(.016);
    render();
    return [it.wave, it.ids.length, G.paused]
}"""

MEASURE = """() => new Promise((resolve, reject) => {
    let start, last, frames = 0;
    function run() {
        try {
            const now = performance.now();
            if (G.paused || G.state !== 'play' || CUT.on || QUAL !== GFX.res)
                throw Error('Scene or resolution changed during measurement');
            if (!last) last = now;
            if (start && now-start >= 10000)
                return resolve([(now-start)/frames, frames, G.en.length, QUAL]);
            if (start) frames++;
            update(Math.min(.05, (now-last)/1000));
            render();
            last = now;
            if (!start) start = performance.now();
            requestAnimationFrame(run)
        } catch (err) { reject(err) }
    }
    requestAnimationFrame(run)
})"""

with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome', headless=True, args=[
        '--disable-accelerated-2d-canvas', '--disable-frame-rate-limit',
        '--autoplay-policy=no-user-gesture-required'])
    results = {}
    for level in ('high', 'mid', 'low'):
        page = browser.new_page(viewport=dict(width=960, height=540), device_scale_factor=2)
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.goto(URL, wait_until='domcontentloaded', timeout=150000)
        page.wait_for_timeout(2600)
        print(level, page.evaluate(START, level), flush=True)
        page.wait_for_timeout(600)
        page.evaluate('()=>{update(.016);render()}')
        for scene in ('ow', 'theatre'):
            if scene == 'theatre':
                print('wave, enemies, paused', page.evaluate(THEATRE), flush=True)
                page.screenshot(path=str(HERE / f'gfx_{level}.png'), scale='css', animations='disabled')
            ms, frames, enemies, quality = page.evaluate(MEASURE)
            results[level, scene] = ms
            print(f'{scene}: {ms:.3f} ms, {frames} frames, {enemies} enemies, QUAL={quality}', flush=True)
        page.close()
        assert not errors, errors
    browser.close()
    for scene in ('ow', 'theatre'):
        reduction = 1 - results['low', scene] / results['high', scene]
        print(f'{scene}: {reduction:.1%} lower frame time')
        assert reduction >= .35
