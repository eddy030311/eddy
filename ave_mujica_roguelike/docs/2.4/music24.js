/* =================================================================== 2.4 music (Claude): the camp theme and the two curtain stings.
   Written for the game's own synth (TRACKS / I / tone / noise), so they cost no download. Paste into the first script
   right after the per-boss themes. camp24 is an ordinary looping track (setTrack('camp24')); sting24(true|false) plays
   a one-shot over silence (call it after stopMus()).
   camp24: 70 BPM, D major with a turn to B minor in bars 5-6, 8 bars. Felt piano melody, cello answers, harp, music box,
   a soft pad and a little campfire crackle. Quiet on purpose: it is heard every time you come back to camp. */
const C24={
  pno(m,t,v,d,dest){const f=mtof(m);dest=dest||A.musWet;tone('triangle',f,t,.003,0,d||1.4,dest,v);tone('sine',f*2,t,.003,0,(d||1.4)*.5,dest,v*.28);tone('sine',f*3,t,.003,0,(d||1.4)*.22,dest,v*.08)},
  cello(m,t,d,v,dest){const c=A.ctx,f=c.createBiquadFilter();f.type='lowpass';f.frequency.value=820;f.Q.value=.7;f.connect(dest||A.musWet);
    tone('sawtooth',mtof(m),t,.22,d*.55,d*.6,f,v,3);tone('sawtooth',mtof(m),t,.25,d*.5,d*.6,f,v*.6,-5)},
  sub(m,t,d,v){tone('sine',mtof(m),t,.05,d*.5,d*.6,A.mus,v)},
  fire(t,v){noise(t,.012+Math.random()*.02,A.mus,v,'highpass',2600+Math.random()*2400,.8)}
};
/* bars: D  Bm  G  A | Bm  Em  G  A(sus4 -> A) */
const CAMP24={
  ch:[{r:38,c:[50,54,57]},{r:35,c:[47,50,54]},{r:31,c:[43,47,50]},{r:33,c:[45,49,52]},
      {r:35,c:[47,50,54]},{r:40,c:[52,55,59]},{r:31,c:[43,47,50]},{r:33,c:[45,50,52],res:[45,49,52]}],
  mel:[[78,-1,76,74,-1,76,78,-1],[81,-1,78,-1,76,-1,74,-1],[79,-1,78,76,-1,74,76,-1],[76,-1,-1,-1,73,-1,-1,-1],
       [74,-1,78,-1,81,-1,78,-1],[79,-1,78,-1,76,-1,-1,-1],[74,-1,76,78,-1,79,78,-1],[76,-1,-1,-1,-1,-1,-1,-1]],
  /* the cello answers in the second half of every other bar */
  cel:{1:[[62,8,6]],3:[[57,8,3],[61,11,5]],5:[[59,8,6]],7:[[57,8,4],[54,12,4]]},
  box:{2:[[86,12],[83,14]],6:[[83,12],[81,14]]}
};
TRACKS.camp24={bpm:70,steps:128,norm:.2,play(s,t,sd){const bar=Math.floor(s/16)%8,st=s%16,K=CAMP24,ch=K.ch[bar];
  if(st===0){C24.sub(ch.r+12,t,sd*15,.07);I.organ(ch.c.map(m=>m+12),t,sd*14,.006)}
  if(ch.res&&st===8)I.organ(ch.res.map(m=>m+12),t,sd*7,.006);
  if(st%4===0){const arp=ch.res&&st>=8?ch.res:ch.c;I.harp(arp[(st/4)%3]+12,t,.9,.028)}
  if(st%2===0){const n=K.mel[bar][st/2];if(n>0)C24.pno(n,t,.075+(st===0?.015:0))}
  if(st===0)C24.pno(ch.c[0],t,.03,2.4);
  for(const [m,at,len] of K.cel[bar]||[])if(st===at)C24.cello(m-12,t,sd*len,.05);
  for(const [m,at] of K.box[bar]||[])if(st===at)I.box(m,t,.035);
  if(Math.random()<.18)C24.fire(t+Math.random()*sd,.012+Math.random()*.01)}};
/* one-shot stings over silence; win = curtain call in D major, lose = a falling cello in D minor that leaves room to try again */
function sting24(win){if(!A.ctx||!settings.music)return;const c=A.ctx,t=c.currentTime+.05,g=c.createGain();g.gain.value=win?.9:2.2;g.connect(A.mus);
  const save={mus:A.mus,musWet:A.musWet,harpBus:A.harpBus};
  const wet=c.createGain();wet.connect(g);const sw=c.createGain();sw.gain.value=.5;wet.connect(sw);sw.connect(A.rev);
  Object.assign(A,{mus:g,musWet:wet,harpBus:wet});
  try{if(win){I.organ([62,66,69,74],t,2.6,.03);I.choir([62,66,69],t+.1,2.2,.03);I.kick(t,.45);noise(t,1.4,wet,.08,'highpass',4800);
      [62,64,66,67,69,71,73,74,76,78,79,81,83,85,86].forEach((m,i)=>I.harp(m,t+.05+i*.04,.7,.05));
      I.bell(74,t+.72,.13);I.bell(86,t+.72,.05);C24.pno(74,t+.72,.08,3)}
    else{I.organ([50,53,57],t,3.4,.022);[[62,0],[60,.55],[58,1.1],[57,1.65]].forEach(([m,at],i)=>C24.cello(m-12,t+at,i===3?1.8:.6,.06));
      I.box(69,t+2.5,.05);I.box(62,t+3.18,.045);C24.pno(50,t+1.65,.035,3)}}
  finally{Object.assign(A,save)}
  setTimeout(()=>{try{g.disconnect()}catch(e){}},7000)}
