/* 故事的配乐和音效：每一幕一种气氛，全部现场合成，没有用别人的音乐 */
export function makeScore(A,out){
const cmp=A.createDynamicsCompressor();cmp.threshold.value=-16;cmp.ratio.value=4;const trim=A.createGain();cmp.connect(trim).connect(out);/* 每种气氛调到一样响 */const VOL={stroll:0.537,comic:0.432,shock:0.394,chase:0.292,warm:0.479,party:0.49,panic:0.339,spooky:0.32,zombie:0.417,fight:0.347,wonder:0.316,grow:0.385,giant:0.398,tower:0.292,march:0.495,magic:0.468,fanfare:0.452,drop:0.479,legend:0.285,war:0.299};
const rv=A.createConvolver(),n=Math.floor(A.sampleRate*1.9),ib=A.createBuffer(2,n,A.sampleRate);for(let c=0;c<2;c++){const d=ib.getChannelData(c);for(let i=0;i<n;i++)d[i]=(Math.random()*2-1)*(1-i/n)**2.6}rv.buffer=ib;const rg=A.createGain();rg.gain.value=.5;rv.connect(rg).connect(cmp);
const nb=A.createBuffer(1,A.sampleRate*2,A.sampleRate);{const d=nb.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1}
let bus=null;const hz=m=>440*2**((m-69)/12);
const newBus=()=>{const g=A.createGain();g.connect(cmp);const s=A.createGain();s.gain.value=.35;g.connect(s).connect(rv);return g};
const env=(t,v,a,h,r)=>{const g=A.createGain();g.gain.setValueAtTime(.0001,t);g.gain.linearRampToValueAtTime(v,t+a);g.gain.setValueAtTime(v,t+a+h);g.gain.exponentialRampToValueAtTime(.0001,t+a+h+r);return g};
const osc=(ty,f,t,e,to,det=0)=>{const o=A.createOscillator();o.type=ty;o.frequency.setValueAtTime(f,t);o.detune.value=det;o.connect(to);o.start(t);o.stop(e);return o};
const lp=(f,q=.7,ty='lowpass')=>{const b=A.createBiquadFilter();b.type=ty;b.frequency.value=f;b.Q.value=q;return b};
const noise=(t,l,f,v,ty='bandpass',q=1,b=bus,a=.004)=>{const s=A.createBufferSource();s.buffer=nb;s.loop=true;const F=lp(f,q,ty),g=env(t,v,a,0,l);s.connect(F).connect(g).connect(b);s.start(t,Math.random());s.stop(t+l+a+.05);return F};
const I={
 pizz(m,t,l,v){const g=env(t,v*.5,.003,0,.22),f=lp(1900);osc('triangle',hz(m),t,t+.3,f);osc('sine',hz(m+12),t,t+.3,f);f.connect(g).connect(bus)},
 pluck(m,t,l,v){const g=env(t,v*.34,.004,0,.5),f=lp(2600);f.frequency.setValueAtTime(3200,t);f.frequency.exponentialRampToValueAtTime(600,t+.4);osc('sawtooth',hz(m),t,t+.6,f);osc('triangle',hz(m),t,t+.6,f);f.connect(g).connect(bus)},
 bell(m,t,l,v){for(const[r,a,d]of[[1,.3,1.5],[2.76,.12,.7],[5.4,.05,.35]]){const g=env(t,v*a,.002,0,d);osc('sine',hz(m)*r,t,t+d+.1,g);g.connect(bus)}},
 pad(m,t,l,v){const f=lp(900),g=env(t,v*.11,Math.min(.35,l*.3),l*.6,.5);for(const d of[-7,7])osc('sawtooth',hz(m),t,t+l+.7,f,d);f.connect(g).connect(bus)},
 brass(m,t,l,v){const f=lp(500,1),g=env(t,v*.2,.03,Math.max(0,l-.06),.14);f.frequency.setValueAtTime(400,t);f.frequency.linearRampToValueAtTime(2300,t+.07);f.frequency.linearRampToValueAtTime(1300,t+l);for(const d of[-6,6])osc('sawtooth',hz(m),t,t+l+.25,f,d);f.connect(g).connect(bus)},
 choir(m,t,l,v){const g=env(t,v*.5,.3,l*.6,.6);for(const[fq,q,a]of[[650,6,1],[1080,8,.6],[2600,9,.25]]){const f=lp(fq,q,'bandpass'),k=A.createGain();k.gain.value=a;for(const d of[-9,0,9])osc('sawtooth',hz(m),t,t+l+1,f,d);f.connect(k).connect(g)}g.connect(bus)},
 ghost(m,t,l,v){const g=env(t,v*.24,.12,l*.7,.3),o=osc('sine',hz(m-1),t,t+l+.5,g),L=A.createOscillator(),k=A.createGain();o.frequency.linearRampToValueAtTime(hz(m),t+.18);L.frequency.value=5.6;k.gain.value=hz(m)*.018;L.connect(k).connect(o.frequency);L.start(t);L.stop(t+l+.5);g.connect(bus)},
 bass(m,t,l,v){const g=env(t,v*.5,.006,l*.5,.14),f=lp(700);osc('triangle',hz(m),t,t+l+.3,f);osc('square',hz(m),t,t+l+.3,f).detune.value=3;f.connect(g).connect(bus)},
 str(m,t,l,v){const f=lp(2300),g=env(t,v*.14,.02,l*.5,.1);for(const d of[-8,8])osc('sawtooth',hz(m),t,t+l+.2,f,d);f.connect(g).connect(bus)}};
const D={K(t,v){const g=env(t,v*.9,.002,0,.26),o=osc('sine',130,t,t+.35,g);o.frequency.exponentialRampToValueAtTime(42,t+.12);g.connect(bus)},
 T(t,v){const g=env(t,v,.002,.03,.6),o=osc('sine',98,t,t+.8,g);o.frequency.exponentialRampToValueAtTime(48,t+.25);g.connect(bus);noise(t,.09,260,v*.5)},
 S(t,v){noise(t,.15,1900,v*.5,'bandpass',.6);const g=env(t,v*.2,.002,0,.09);osc('triangle',190,t,t+.2,g);g.connect(bus)},
 h(t,v){noise(t,.035,8200,v*.18,'highpass')},w(t,v){const g=env(t,v*.25,.001,0,.05);osc('sine',880,t,t+.1,g);g.connect(bus)},
 C(t,v){noise(t,1.3,5200,v*.3,'highpass',.4)},b(t,v){noise(t,.05,520,v*.4,'bandpass',3)}};
/* 气氛：拍速、和弦(根音,三和弦)、旋律[第几格,音,长度]、低音和鼓的节奏。一小节 16 格 */
const MJ=[0,4,7],MN=[0,3,7],DM=[0,3,6],S4=[0,5,7];
const MO={
 stroll:{b:108,c:[[60,MJ],[65,MJ]],l:'pizz',m:[[0,67,2],[3,72,1],[4,76,2],[8,74,2],[11,71,1],[12,72,3],[16,69,2],[19,72,1],[20,77,2],[24,76,2],[27,74,1],[28,72,3]],h:'pizz',hp:'..x...x...x...x.',bp:'x.......x.......',dr:{w:'....x.......x...',h:'x.x.x.x.x.x.x.x.'}},
 comic:{b:152,c:[[57,MN],[64,MJ],[57,MN],[62,MN]],l:'pluck',m:[[0,69,1],[2,71,1],[3,72,1],[4,76,2],[6,75,1],[8,76,1],[10,72,1],[12,69,3],[16,68,1],[18,71,1],[20,76,2],[22,74,1],[24,71,2],[28,68,3],[32,69,1],[34,72,1],[36,76,2],[40,81,2],[44,76,3],[48,77,1],[50,74,1],[52,69,2],[56,74,2],[60,77,3]],h:'pizz',hp:'..x...x...x...x.',bp:'x...x...x...x...',dr:{K:'x.......x.......',S:'....x.......x...',h:'..x...x...x...x.'}},
 shock:{b:126,c:[[53,DM],[52,DM]],l:'str',m:[[0,77,1],[1,76,1],[2,77,1],[3,76,1],[4,77,1],[5,76,1],[6,77,1],[7,76,1],[8,80,3],[12,77,3],[16,76,1],[17,75,1],[18,76,1],[19,75,1],[20,76,1],[21,75,1],[22,76,1],[23,75,1],[24,79,3],[28,76,3]],h:'pad',hp:'x...............',bp:'x.x...x.x.x...x.',hit:1,dr:{T:'x.......x...x...'}},
 chase:{b:168,c:[[57,MN],[57,MN],[53,MJ],[55,MJ]],l:'brass',m:[[0,69,2],[3,69,1],[4,72,2],[8,76,4],[14,74,2],[16,72,2],[19,72,1],[20,71,2],[24,69,6],[32,72,2],[35,72,1],[36,77,2],[40,81,4],[46,79,2],[48,74,2],[51,74,1],[52,79,2],[56,83,6]],h:'str',hp:'xxxxxxxxxxxxxxxx',bp:'x.xxx.xxx.xxx.xx',hit:1,dr:{K:'x...x...x...x...',S:'....x..x....x.x.',h:'x.x.x.x.x.x.x.x.'}},
 warm:{b:96,c:[[65,MJ],[62,MN],[67,MN],[60,MJ]],l:'bell',m:[[0,72,3],[4,77,3],[8,81,4],[14,79,2],[16,77,4],[22,74,2],[24,69,5],[32,70,3],[36,74,3],[40,79,4],[48,76,3],[52,72,3],[56,77,6]],h:'pluck',hp:'..x...x...x...x.',bp:'x.....x.x.......',dr:{h:'x.x.x.x.x.x.x.x.',w:'....x..x....x...'}},
 party:{b:132,c:[[60,MJ],[65,MJ],[67,MJ],[60,MJ]],l:'brass',m:[[0,72,1],[2,72,1],[4,76,2],[8,79,3],[12,76,2],[16,77,1],[18,77,1],[20,81,2],[24,84,4],[32,83,1],[34,83,1],[36,79,2],[40,74,3],[44,79,2],[48,84,2],[52,79,2],[56,84,5]],h:'pizz',hp:'..x...x...x...x.',bp:'x...x...x...x...',dr:{K:'x...x...x...x...',S:'....x.......x...',h:'..x...x...x...x.'}},
 panic:{b:176,c:[[60,MN],[61,DM],[62,DM],[63,DM]],l:'pizz',m:Array.from({length:64},(_,i)=>[i,72+[0,3,7,3,6,3,7,3][i%8]+(i>>4),1]),h:'str',hp:'x...x...x...x...',bp:'x.x.x.x.x.x.x.x.',dr:{K:'x...x...x...x...',w:'x.x.x.x.x.x.x.x.',S:'....x.......x..x'}},
 spooky:{b:72,c:[[45,DM],[44,DM]],l:'ghost',m:[[2,69,5],[8,72,3],[12,75,4],[18,74,5],[24,68,7]],h:'pad',hp:'x...............',bp:'x...............',dr:{b:'x...x...x...x...'}},
 zombie:{b:92,c:[[45,MN],[46,DM]],l:'ghost',m:[[0,69,3],[4,68,3],[8,69,2],[10,72,2],[12,71,3],[16,70,3],[20,69,3],[24,76,6]],h:'brass',hp:'x.......x.......',bp:'x.....x.x.....x.',hit:1,dr:{T:'x.......x.......',b:'....x.x.....x.x.',S:'............x...'}},
 fight:{b:150,c:[[52,MN],[48,MJ],[55,MJ],[50,MJ]],l:'brass',m:[[0,76,3],[4,79,1],[6,83,5],[12,81,3],[16,79,3],[20,76,1],[22,79,6],[32,83,3],[36,86,1],[38,91,5],[44,88,3],[48,86,3],[52,81,1],[54,86,8]],h:'str',hp:'x.xxx.xxx.xxx.xx',bp:'x.xxx.x.x.xxx.x.',hit:1,dr:{K:'x..x..x.x..x..x.',S:'....x.......x...',h:'x.x.x.x.x.x.x.x.'}},
 wonder:{b:88,c:[[65,[0,4,7,11]],[67,MJ],[64,MN]],l:'bell',m:[[0,77,1],[2,81,1],[4,84,1],[6,88,3],[12,86,2],[16,79,1],[18,83,1],[20,86,1],[22,91,4],[32,76,1],[34,79,1],[36,83,1],[38,88,5]],h:'pad',hp:'x...............',bp:'x...............',dr:{}},
 grow:{b:138,c:[[60,MJ],[62,MJ],[64,MJ],[66,MJ]],l:'pluck',m:[0,1,2,3].flatMap(b=>[[0,72],[2,76],[4,79],[6,84],[8,79],[10,84],[12,88],[14,91]].map(([s,n])=>[s+b*16,n+b*2-0,1])),h:'brass',hp:'x.......x.......',bp:'x.x.x.x.x.x.x.x.',dr:{K:'x...x...x...x...',S:'....x.......x.xx',h:'x.x.x.x.x.x.x.x.'}},
 giant:{b:104,c:[[48,MN],[44,MJ],[46,MJ]],l:'brass',m:[[0,72,3],[4,75,3],[8,79,7],[16,80,3],[20,75,3],[24,72,7],[32,74,3],[36,77,3],[40,82,7]],h:'choir',hp:'x...............',bp:'x...x...x...x...',hit:1,dr:{T:'x.....x.x...x...',C:'x...............',h:'x.x.x.x.x.x.x.x.'}},
 tower:{b:84,c:[[50,MN],[53,MJ],[57,MJ]],l:'pluck',m:[0,1,2].flatMap(b=>[62,65,69,74,77,74,69,65].map((n,i)=>[b*16+i*2,n+[0,3,7][b],2])),h:'choir',hp:'x...............',bp:'x.......x.......',dr:{T:'x...............'}},
 march:{b:120,c:[[55,MJ],[60,MJ],[62,MJ]],l:'brass',m:[[0,67,2],[3,67,1],[4,71,2],[8,74,4],[14,71,2],[16,72,2],[19,72,1],[20,76,2],[24,79,5],[32,78,2],[36,74,2],[40,81,5]],h:'pizz',hp:'..x...x...x...x.',bp:'x...x...x...x...',dr:{S:'x..xx.x.x..xx.xx',K:'x.......x.......'}},
 magic:{b:120,c:[[57,S4],[59,MJ],[64,MJ],[64,MJ]],l:'bell',m:[[0,69,1],[1,71,1],[2,74,1],[3,76,1],[4,78,1],[5,81,1],[6,83,1],[7,86,1],[8,88,1],[9,90,1],[10,93,1],[11,95,1],[13,88,2],[16,92,2],[20,95,2],[24,88,6],[32,92,2],[36,95,3],[40,100,6]],h:'pad',hp:'x.......x.......',bp:'x.......x.......',dr:{h:'xxxxxxxxxxxxxxxx'}},
 fanfare:{b:116,c:[[58,MJ],[63,MJ],[65,MJ]],l:'brass',m:[[0,70,1],[1,70,1],[2,70,1],[3,74,2],[6,77,2],[8,82,6],[16,79,2],[19,79,1],[20,82,2],[24,87,6],[32,86,3],[36,84,2],[40,89,7]],h:'brass',hp:'x.......x...x...',bp:'x...x...x...x...',dr:{S:'x.xxx.x.x.xxxxxx',C:'x...............'}},
 drop:{b:140,c:[[57,MN],[57,MN],[53,MJ],[52,MJ]],l:'str',m:Array.from({length:32},(_,i)=>[i*2,69+[0,3,7,12][i%4]+(i>>3)*1,1]),h:'str',hp:'x.x.x.x.x.x.x.x.',bp:'x...x...x...x...',dr:{S:'xxxxxxxxxxxxxxxx',K:'x...x...x...x...'}},
 legend:{b:76,c:[[50,MN],[46,MJ],[48,MJ]],l:'brass',m:[[0,62,5],[6,65,2],[8,69,7],[16,70,5],[22,69,2],[24,65,7],[32,67,5],[38,69,2],[40,64,7]],h:'choir',hp:'x...............',bp:'x.......x.......',dr:{T:'x.........x.....'}},
 war:{b:112,c:[[50,MN],[50,MN],[46,MJ],[45,MJ]],l:'brass',m:[[0,62,2],[3,62,1],[4,65,3],[8,69,6],[16,70,2],[19,70,1],[20,69,3],[24,65,6],[32,70,2],[35,70,1],[36,74,3],[40,77,6],[48,76,3],[52,73,3],[56,69,7]],h:'choir',hp:'x...............',bp:'x..xx..xx..xx.xx',hit:1,dr:{T:'x..x..x.x..x..xx',S:'....x.......x.xx'}}};
/* 音效 */
const FX={
 step(t){noise(t,.05,300,.5,'lowpass')},steps(t){for(let i=0;i<7;i++)FX.step(t+i*.31)},run(t){for(let i=0;i<20;i++)FX.step(t+i*.17)},
 pop(t){const g=env(t,.3,.002,0,.12),o=osc('sine',380,t,t+.2,g);o.frequency.exponentialRampToValueAtTime(1300,t+.08);g.connect(bus)},pops(t){for(let i=0;i<9;i++)FX.pop(t+.25+i*.27)},
 whoosh(t){const f=noise(t,.5,400,.5,'bandpass',1.2,bus,.18);f.frequency.exponentialRampToValueAtTime(2600,t+.4)},
 fall(t){const g=env(t,.16,.02,.5,.2),o=osc('sine',1500,t,t+.9,g);o.frequency.exponentialRampToValueAtTime(260,t+.7);g.connect(bus)},
 rumble(t){const f=noise(t,3.6,90,1.1,'lowpass',.8,bus,.5);f.frequency.linearRampToValueAtTime(170,t+3)},
 wind(t){const f=noise(t,3.6,420,.24,'bandpass',4,bus,.9);f.frequency.linearRampToValueAtTime(900,t+1.8);f.frequency.linearRampToValueAtTime(380,t+3.8)},
 owl(t){for(const[d,l]of[[0,.18],[.32,.5]]){const g=env(t+d,.2,.05,l*.5,.15),o=osc('sine',410,t+d,t+d+l+.3,g);o.frequency.linearRampToValueAtTime(370,t+d+l);g.connect(bus)}},
 creak(t){const g=env(t,.1,.05,.6,.2),f=lp(900,8,'bandpass'),o=osc('sawtooth',70,t,t+1,f);o.frequency.linearRampToValueAtTime(130,t+.5);o.frequency.linearRampToValueAtTime(85,t+.9);f.connect(g).connect(bus)},
 groan(t){for(const[d,p]of[[0,92],[.9,74],[1.9,104]]){const g=env(t+d,.4,.15,.4,.35);for(const[q,a]of[[480,1],[900,.5]]){const f=lp(q,5,'bandpass'),k=A.createGain();k.gain.value=a;const o=osc('sawtooth',p,t+d,t+d+1.1,f);o.frequency.linearRampToValueAtTime(p*1.25,t+d+.35);o.frequency.linearRampToValueAtTime(p*.8,t+d+1);f.connect(k).connect(g)}g.connect(bus)}},
 crowd(t){for(let i=0;i<26;i++){const d=Math.random()*3,p=150+Math.random()*240,g=env(t+d,.05,.03,.08,.09),f=lp(600+Math.random()*900,4,'bandpass'),o=osc('sawtooth',p,t+d,t+d+.3,f);o.frequency.linearRampToValueAtTime(p*(.8+Math.random()*.5),t+d+.2);f.connect(g).connect(bus)}},
 sizzle(t){noise(t,3.2,5200,.09,'highpass',.5,bus,.3)},ding(t){I.bell(88,t,1,.8);I.bell(93,t+.13,1,.6)},
 throws(t){for(let i=0;i<11;i++){const f=noise(t+.3+i*.31,.16,900,.22,'bandpass',1.4,bus,.04);f.frequency.exponentialRampToValueAtTime(2400,t+.3+i*.31+.15)}},
 marchers(t){for(let i=0;i<8;i++){noise(t+i*.53,.13,190,1.1,'lowpass');noise(t+i*.53+.02,.07,3400,.08,'bandpass',4)}},
 horn(t){for(const[m,d,l]of[[50,0,.5],[57,.5,1.5]])I.brass(m,t+d,l,1.5)},bells(t){for(let i=0;i<8;i++)I.bell(84+[0,4,7,11,12,16,19,24][i],t+.2+i*.12,1,.4)},
 boo(t){const g=env(t,.22,.01,.3,.3),o=osc('triangle',300,t,t+.8,g);o.frequency.linearRampToValueAtTime(150,t+.6);g.connect(bus)},flame(t){noise(t,3.8,320,.3,'lowpass',.7,bus,.4)}};
const stop=(f=.12)=>{if(bus){const b=bus,t=A.currentTime;b.gain.cancelScheduledValues(t);b.gain.setValueAtTime(1,t);b.gain.linearRampToValueAtTime(.0001,t+f);setTimeout(()=>b.disconnect(),f*1000+2600);bus=null}};
/* 一幕开始时把整段排好；d 是这一幕的秒数，多排一点，手机慢也不会断 */
function play(name,d,fx=[],t0){stop();const q=MO[name];if(!q)return;bus=newBus();bus.gain.value=1;trim.gain.value=VOL[name]||.4;const t=t0??A.currentTime+.05,sp=60/q.b/4,N=Math.ceil((d*1.35+.4)/sp),L=q.c.length*16;
 if(q.hit){D.T(t,.8);D.C(t,.8);for(const x of q.c[0][1])I.brass(q.c[0][0]+x,t,.28,1)}
 for(let i=0;i<N;i++){const T=t+i*sp,c=q.c[Math.floor(i/16)%q.c.length],s=i%16;for(const[a,m,l]of q.m)if(a===i%L)I[q.l](m,T,l*sp,.95);if(q.hp[s]==='x'){const l=(q.h==='pad'||q.h==='choir')?16*sp:q.h==='brass'?3*sp:sp;let r=c[0];while(r<52)r+=12;while(r>66)r-=12;for(const x of c[1])I[q.h](r+x,T,l,q.h==='str'?.4:.55)}
  if(q.bp[s]==='x'){let r=c[0];while(r>47)r-=12;while(r<33)r+=12;I.bass(r,T,q.b<90?8*sp:sp*1.3,.72)}for(const k in q.dr)if(q.dr[k][s]==='x')D[k](T,k==='S'&&/xxxx/.test(q.dr[k])?.28+.3*(i/N):s%8?.55:.8)}
 for(const[d_,n_]of fx)FX[n_](t+d_)}
return{play,stop,moods:Object.keys(MO),fx:Object.keys(FX)}}
