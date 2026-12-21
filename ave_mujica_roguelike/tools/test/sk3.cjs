// node ave_mujica_roguelike/tools/test/sk3.cjs
const path=require('node:path'),fs=require('node:fs'),assert=require('node:assert/strict');
const {pathToFileURL}=require('node:url'),{execFileSync}=require('node:child_process');
let pw;
try{pw=require('playwright')}catch{
  const dir=execFileSync('python',['-I','-c','import playwright;print(playwright.__path__[0])'],{encoding:'utf8'}).trim();
  pw=require(path.join(dir,'driver/package'));
}
const root=path.resolve(__dirname,'../..'),out=path.join(root,'docs/2.4/sk3');
const html=path.join(root,'index.html'),url=pathToFileURL(html).href+'#skip';
const scripts=[...fs.readFileSync(html,'utf8').matchAll(/<script\b(?![^>]*\bsrc=)[^>]*>([\s\S]*?)<\/script>/gi)].map(m=>m[1]);
assert.equal(scripts.length,2);
for(const input of [...scripts,scripts.join('\n')])execFileSync(process.execPath,['--check'],{input});
console.log('syntax OK (both scripts and combined)');
(async()=>{
  fs.mkdirSync(out,{recursive:true});
  const browser=await pw.chromium.launch({channel:'chrome',args:['--disable-accelerated-2d-canvas','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']});
  const errors=[];
  try{
    const cases=[[1,false],[1,true],[3,false],[4,false]];
    for(const [world,touch] of process.argv.includes('--hud')?cases.slice(0,2):cases){
      const viewport=touch?{width:844,height:390}:{width:1280,height:720};
      const page=await browser.newPage({viewport,hasTouch:touch});
      page.on('pageerror',e=>{errors.push(e.message);console.error(e)});
      console.log('loading',world,touch);await page.goto(url,{waitUntil:'domcontentloaded',timeout:480000});
      await page.waitForFunction(()=>typeof startRun==='function',null,{timeout:480000});
      await page.waitForTimeout(3000);
      console.log('startRun');await page.evaluate(w=>{
        MODAL_T=-1e9;auInit();OWLAST=w===1?1:0;WORLD=w;
        if(w===1)startRun(0,{ow:1});
        else startRun(CHARS.findIndex(c=>c.id===(w===3?'sakiko':'mutsumi')));
      },world);
      console.log('started');await page.waitForTimeout(1800);
      await page.evaluate(()=>{if(CUT.on)endCut();MODAL_T=-1e9;const card=$('actCard');if(card&&!card.hidden)card.click()});
      await page.waitForTimeout(1200);
      if(world===1){
        console.log(await page.evaluate(()=>{
          if(CUT.on)endCut();G.paused=false;MODAL_T=-1e9;
          if(!modal.hidden)closeModal();
          const check=(v,msg)=>{if(!v)throw Error(msg)};
          check(sk3On()&&skSet().length===3,'world 1 loadout');
          const key=k=>{for(const type of ['keydown','keyup'])window.dispatchEvent(new KeyboardEvent(type,{key:k}))};
          P.hp=P.maxHp*.5;key('e');key('3');check(!G.feverT&&G.sk3cd[1]===30&&G.sk3cd[2]===40,'legacy cooldown/Fever');
          check(G.sk3fx.meteor&&!G.sk3buff.requiem&&P.hp>=P.maxHp*.75,'concurrent effects');
          key('q');check(G.feverT>0&&G.sk3cd[0]===40&&G.skLast.mul===1.3,'signature');
          key('1');key('2');key('r');check(G.sk3casts===3,'cooldown bypass');
          const before=G.sk3cd.slice();skHit();check(before.every((v,i)=>Math.abs(v-G.sk3cd[i]-(i===0?0:.15))<1e-6),'hit refund');
          const cds=G.sk3cd.join();P.dch=1;key(' ');updPlayer(.016);
          check(P.dashT>0&&cds===G.sk3cd.join()&&G.sk3casts===3,'dash');
          feverEnd();check(G.sk3fx.meteor&&!G.sk3buff.requiem&&P.hp>=P.maxHp*.75,'Fever must not cancel legacy');
          MS.got[ch().id]=6;G.legacy.push('aria');sk3Reduce(0,1);key('1');
          check(skSet().length===3&&G.sk3cd[0]===32&&Math.abs(G.skLast.mul-1.495)<1e-6,'memories');
          feverEnd();G.legacy.pop();
          MS.com=[{t:'perf',v:20},{t:'pd',v:2},{t:'combo',v:40}];
          let rewards=0;const orig=memGive;memGive=(...args)=>{rewards++;return orig(...args)};
          UNL.mortis=1;comFill();comFill();memGive=orig;
          check(rewards===2&&MS.com.filter(q=>q.sk3).length===2,'migration');
          check(sk3Grade({hits:0,seconds:110,mx:50}).g[0]==='SS'&&sk3Grade({hits:10,seconds:400,mx:1}).g[0]==='C','grade');
          return {casts:G.sk3casts,cooldowns:G.sk3cd,enhanced:G.skLast.mul,rewards};
        }));
        await page.waitForTimeout(2300);
        await page.evaluate(()=>{
          owSpawnNear(P,'crow',4);
          if(!owEngaged())throw Error('no nearby enemies');
          sk3Reduce(0,1);sk3Use(1);
          for(let i=0;i<32;i++)update(1/60);
          owStage();updHud();render()
        });
        const selector=touch?'#sk3b0':'#sk3g0';
        assert(await page.isVisible(selector),selector);
        await page.locator(selector+' img').evaluate(img=>img.decode());
        assert(await page.locator(selector+' img').evaluate(img=>img.clientWidth>=24&&img.naturalWidth>0),'emblem');
        await page.screenshot({timeout:480000,path:path.join(out,touch?'mobile.png':'desktop.png')});
        await page.evaluate(()=>{F24.sk3=0;sk3Layout()});
      }
      console.log('legacy',world,await page.evaluate(()=>{
        if(CUT.on)endCut();MODAL_T=-1e9;if(!modal.hidden)closeModal();
        G.paused=false;G.fever=fCap();UIB.closeT=-1e9;settings.skSkip=false;
        skMenu();if(G.modalKind!=='skill')throw Error('menu '+JSON.stringify([G.state,G.world,G.modalKind,G.ots,CUT.on]));
        skChoose(skSet()[0]);if(!CHT.on||G.modalKind!=='chart')throw Error('chart');
        return G.modalKind
      }));
      await page.close();
    }
    assert.deepEqual(errors,[]);console.log('sk3 OK, errors 0')
  }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
