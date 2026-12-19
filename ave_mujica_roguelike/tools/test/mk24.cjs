'use strict';
// Run with node tools/test/mk24.cjs. Extract the live scheduler and phase transitions.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const html = fs.readFileSync(path.join(__dirname, '../../index.html'), 'utf8');
function section(start, end) {
  const i = html.indexOf(start), j = html.indexOf(end, i + 1);
  assert(i >= 0 && j > i, start);
  return html.slice(i, j);
}
const src = ['const pick=', 'const MKFACE=', 'const MKPATS='].map(s => section(s, '\n')).join('\n')
  + section('function spawnMK(', '/* animations:')
  + section('function mkNext(', '/* phase III hands')
  + section('function mkDown(', 'function drawMK(');
const expected = [
  ['scepter','throw','conduct','claw','tears','bow','mask1','masq','decree'],
  ['mimic','claw4','barrage','grab','charge'],
  ['lash','sweepC','chain','fall','strings','solo','faceless']
];
function run(a1, near = false) {
  const noop = () => {};
  const G = {world:1, ow:{}, en:[], eb:[], fx:[]};
  let seed = 24;
  const math = Object.create(Math);
  math.random = () => (seed = (Math.imul(seed,1664525)+1013904223) >>> 0) / 2**32;
  const ctx = vm.createContext({
    F24:{a1}, G, Math:math, P:{x:near?256:0,y:120}, RW:512, TOP:0, BOSSES:[], MKP:[{},{},{},{}],
    MKLINE:{}, S:{p:noop}, $:()=>({}), mkLoad:noop, mkHp:()=>1, EDM:()=>1, mkBar:noop,
    setTrack:noop, playCut:noop, cutMjIntro:noop, setDeb:noop, shake:noop, mkPlay:noop,
    toast:noop, laterE:noop, mkHandsInit:noop, setField:noop
  });
  vm.runInContext(src+'\nspawnMK(1)',ctx);
  const e = G.boss;
  return expected.map((_,i) => {
    if(i){ctx.mkDown(e);e.transFn()}
    assert.equal(e.ph,i+1);
    return Array.from({length:120},()=>{
      const k = ctx.mkNext(e);
      if(k==='mask1')e.face1=(e.face1+1)%3;
      return k;
    });
  });
}
const old = run(0), now = run(1);
assert.deepEqual(now[1],old[1]);
assert.deepEqual(run(1,true)[1],run(0,true)[1]);
const specials = [['mask1','masq','decree'],['mimic'],['fall','strings','solo','faceless']];
now.forEach((keys,i)=>{
  assert.deepEqual(new Set(keys),new Set(expected[i]));
  const slots = list => list.map(k=>specials[i].includes(k)?k:null);
  assert.deepEqual(slots(keys),slots(old[i]));
  console.log('P'+(i+1),Object.fromEntries(expected[i].map(k=>[k,keys.filter(x=>x===k).length])));
});
assert.equal(new Set(now.flat()).size,21);
console.log('120/phase, keys '+new Set(old.flat()).size+' -> 21, special slots identical');
