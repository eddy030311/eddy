// Run with node tools/test/hitstop24.cjs. Exercise the game's clock directly.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const html = fs.readFileSync(path.join(__dirname, '../../index.html'), 'utf8');
const source = html.match(/class HitClock24\{[\s\S]*?\n\}/)[0];
const Clock = vm.runInNewContext('(' + source + ')', {
  clamp: (x, min, max) => Math.max(min, Math.min(x, max))
});
for (const hz of [30, 60, 120]) {
  const clock = new Clock(), spans = [];
  for (let i = 0; i < hz * 12; i++) {
    const now = i * 1000 / hz;
    if (clock.until > now) continue;
    clock.ask(18);
    clock.ask([35, 55, 85, 45, 25, 90, 18][i % 7]);
    clock.commit(now);
    if (clock.until > now) {
      assert(clock.until - now >= 12 - 1e-8);
      spans.push([now, clock.until]);
    }
  }
  // Overlap is piecewise linear. Check all breakpoints of both window edges.
  const ends = spans.flat().flatMap(t => [t, t + 250]);
  const peak = Math.max(...ends.map(t => spans.reduce((total, [a,b]) =>
    total + Math.max(0, Math.min(t,b) - Math.max(t-250,a)), 0)));
  assert(peak <= 90 + 1e-8 && peak >= 85 && spans.length > 40);
  console.log(hz + ' Hz, ' + spans.length + ' intervals, peak ' + peak.toFixed(3) + ' ms');
}
const c = new Clock();
c.ask(35); c.ask(55); c.commit(0);
assert.equal(c.until, 55);
assert.equal(c.step(48, 64), .009);
c.ask(85); c.commit(64);
assert.equal(c.until, 99);
c.clear(84); c.ask(90); c.commit(90);
assert.equal(c.until, 105);
c.ask(90); c.commit(255);
assert.equal(c.until, 105); // Only 5 ms available.
c.boss = true; c.commit(300);
assert.equal(c.until, 650);
c.clear(400);
assert.equal(c.step(400, 420), .02);
