/* ---------- 声音 ----------
   音乐是真的录音（music.js）。音效现场算出来。Gary 的人声暂时也是算的（voice.js），以后换成录音。 */
import {PI,cl,mix,rnd} from './kit.js';
import {Player} from './player.js';
import {SLOT} from './music.js';
import {LINES,VOICE_FILES,renderVoice} from './voice.js';
let C=null,out,mus,sfx,rev,B={},muted=false;const SR=()=>C.sampleRate;
const buf=(d,f)=>{const n=Math.ceil(d*SR()),b=C.createBuffer(1,n,SR()),a=b.getChannelData(0);f(a,n,SR());return b};
/* 拨一下弦 */
export function pluck(a,at,f,dur,vol,{bright=.5,damp=.996,pos=.28,body=0}={}){const sr=SR(),per=sr/f+.5,N=Math.max(2,Math.floor(per-.3)),fr=per-N,ac=(1-fr)/(1+fr),L=Math.min(a.length-at,Math.floor(dur*sr)),r=new Float32Array(N);let y=0;for(let i=0;i<N;i++){y+=(rnd(-1,1)-y)*bright;r[i]=y}const q=r.slice(),k=Math.max(1,N*pos|0);for(let i=0;i<N;i++)r[i]=q[i]-q[(i+k)%N]*.9;let p=0,lp=0,x1=0,y1=0;for(let i=0;i<L;i++){const v=r[p],n=(p+1)%N,x=(v+r[n])*.5*damp;/* 补上小数部分，高音才不会走音 */y1=ac*(x-y1)+x1;x1=x;r[p]=y1;p=n;lp+=(v-lp)*(body||1);const e=i>L-800?(L-i)/800:1;a[at+i]+=(body?lp*1.5:v)*vol*e*Math.min(1,i/24)}}
export const noiseHit=(a,at,d,vol,hp=.5,dec=9)=>{const sr=SR(),n=Math.min(a.length-at,d*sr|0);let l=0;for(let i=0;i<n;i++){const w=rnd(-1,1);l+=(w-l)*hp;a[at+i]+=(w-l)*vol*Math.exp(-i/sr*dec)}};
export const M=n=>440*Math.pow(2,(n-69)/12);
/* 音效：名字 → [长度, 画波形] */
export const sweep=(a,sr,d,f,v,w=Math.sin)=>{let p=0;const n=Math.min(a.length,d*sr|0);for(let i=0;i<n;i++){const t=i/sr;p+=f(t)/sr*PI*2;a[i]+=w(p)*v(t)}},tri=p=>Math.asin(Math.sin(p))*.64,lpn=(a,sr,d,c,v)=>{let l=0,m=0;const n=Math.min(a.length,d*sr|0);for(let i=0;i<n;i++){const t=i/sr,k=1-Math.exp(-2*PI*c(t)/sr);l+=(rnd(-1,1)-l)*k;m+=(l-m)*k;a[i]+=m*v(t)}},bpn=(a,sr,d,c,q,v)=>{let l=0,b=0;const n=Math.min(a.length,d*sr|0);for(let i=0;i<n;i++){const t=i/sr,f=2*Math.sin(PI*Math.min(c(t),sr/7)/sr),x=rnd(-1,1);l+=f*b;const h=x-l-q*b;b+=f*h;a[i]+=b*v(t)}};
export const X=(t,k)=>Math.exp(-t*k);
/* 道具自己的声音写在 props/ 里，用 Snd.add 加进来 */
const D={step:[.12,(a,n,r)=>{lpn(a,r,.12,t=>900*X(t,20)+160,t=>5*X(t,42));sweep(a,r,.1,t=>150*X(t,18)+60,t=>.5*X(t,38))}],
 rung:[.16,(a,n,r)=>{pluck(a,0,210,.15,.9,{bright:.5,damp:.93});lpn(a,r,.1,t=>1500,t=>1.5*X(t,50))}],
 pop:[.2,(a,n,r)=>{sweep(a,r,.18,t=>430+520*Math.min(1,t/.045),t=>.75*Math.min(1,t*500)*X(t,26));bpn(a,r,.05,t=>2600,.5,t=>.35*X(t,80))}],
 plop:[.24,(a,n,r)=>{sweep(a,r,.22,t=>240+300*Math.min(1,t/.06),t=>.9*Math.min(1,t*300)*X(t,18));lpn(a,r,.1,t=>700,t=>1.6*X(t,40))}],
 bounce:[.18,(a,n,r)=>{sweep(a,r,.17,t=>190*X(t,7)+90,t=>.9*Math.min(1,t*600)*X(t,26));lpn(a,r,.07,t=>1200,t=>1.4*X(t,60))}],
 fall:[.5,(a,n,r)=>{for(let i=0;i<5;i++)sweep2(a,r,i*.07,.16,f=>420-i*45,.38)}],
 tok:[.14,(a,n,r)=>{pluck(a,0,430,.13,1.2,{bright:.9,damp:.9});bpn(a,r,.05,t=>1900,.4,t=>.5*X(t,70))}],
 rig:[.07,(a,n,r)=>{bpn(a,r,.07,t=>1500+900*Math.sin(t*80),.35,t=>.55*X(t,40))}],
 set:[.16,(a,n,r)=>{pluck(a,0,300,.15,1,{bright:.8,damp:.9});bpn(a,r,.06,t=>1500,.4,t=>.5*X(t,60))}],
 
 
 boing2:[.6,(a,n,r)=>{let p=0;for(let i=0;i<n;i++){const t=i/r,f=150+230*Math.min(1,t/.1)+Math.sin(t*2*PI*19)*60*X(t,4);p+=f/r*PI*2;a[i]+=(Math.sin(p)+.3*Math.sin(p*2))*.5*Math.min(1,t*300)*X(t,6)}}],
 crash:[1,(a,n,r)=>{lpn(a,r,1,t=>3800*X(t,5)+200,t=>6*X(t,5));sweep(a,r,.3,t=>120*X(t,7)+36,t=>.9*X(t,9));for(let i=0;i<12;i++)pluck(a,rnd(.04,.6)*r|0,rnd(160,620),.12,rnd(.15,.4),{bright:.9,damp:.9})}],
 
 whoop:[.55,(a,n,r)=>whistle2(a,r,.52,t=>1750*Math.pow(.36,t/.5))],thud:[.4,(a,n,r)=>{sweep(a,r,.35,t=>110*X(t,10)+42,t=>1.1*Math.min(1,t*400)*X(t,11));lpn(a,r,.2,t=>800*X(t,12)+100,t=>5*X(t,20))}],
 
 slide:[.7,(a,n,r)=>bpn(a,r,.7,t=>800+1900*t,.5,t=>.3*Math.sin(Math.min(1,t/.7)*PI))],skid:[.2,(a,n,r)=>bpn(a,r,.2,t=>1900-3000*t,.25,t=>.3*X(t,10))],
 
 splat:[.6,(a,n,r)=>{lpn(a,r,.5,t=>2200*X(t,11)+220,t=>7*X(t,9));sweep(a,r,.3,t=>150*X(t,9)+45,t=>1*X(t,10));bpn(a,r,.35,t=>500+500*Math.sin(t*60),.25,t=>.5*X(t,11))}],
 
 dizzy:[1.1,(a,n,r)=>{for(let i=0;i<9;i++)pluck(a,i*.12*r|0,M([86,89,93,89][i%4]),.3,.22,{bright:.9,damp:.982})}],
 
 
 
 sip:[.5,(a,n,r)=>bpn(a,r,.5,t=>900+1700*t+300*Math.sin(t*90),.12,t=>.24*Math.sin(Math.min(1,t/.5)*PI))],gulp:[1,(a,n,r)=>{for(let i=0;i<4;i++)sweep2(a,r,i*.23,.17,t=>170+t*1100,.5)}],
 door:[.3,(a,n,r)=>{pluck(a,0,130,.25,.9,{bright:.4,damp:.95});bpn(a,r,.25,t=>420+600*t,.15,t=>.22*Math.sin(t/.25*PI))}],shut:[.25,(a,n,r)=>{sweep(a,r,.2,t=>130*X(t,8)+60,t=>.9*X(t,17));lpn(a,r,.1,t=>900,t=>3*X(t,36))}],
 sit:[.4,(a,n,r)=>{lpn(a,r,.4,t=>700*X(t,7)+120,t=>3.4*Math.min(1,t*60)*X(t,9));let p=0;for(let i=0;i<n;i++){const t=i/r;p+=(300-230*t)/r*PI*2;a[i]+=Math.sin(p)*.12*X(t,8)}}],
 whip:[.2,(a,n,r)=>bpn(a,r,.2,t=>700+5200*t,.3,t=>.42*Math.sin(t/.2*PI))],proud:[.7,(a,n,r)=>{for(const[t,m]of[[0,72],[.1,76],[.2,79],[.34,84]])pluck(a,t*r|0,M(m),.4,.4,{bright:.7,damp:.986})}],
 huh:[.3,(a,n,r)=>{for(const[t,m]of[[0,67],[.12,73]])pluck(a,t*r|0,M(m),.25,.5,{bright:.6,damp:.98})}],
 alert:[.5,(a,n,r)=>{for(const m of[62,68,74,80])pluck(a,rnd(.012)*r|0,M(m),.5,.42,{bright:.95,damp:.988,pos:.1});noiseHit(a,0,.3,.3,.5,16)}],
 grr:[.7,(a,n,r)=>{let p=0;for(let i=0;i<n;i++){const t=i/r;p+=(85+22*Math.sin(t*23)+20*t)/r;const q=p%1;a[i]+=(q*2-1)*.24*Math.sin(t/.7*PI)*(.6+.4*Math.sin(t*150))}let l=0;for(let i=0;i<n;i++){l+=(a[i]-l)*.14;a[i]=l*1.7}}],
 grab:[.3,(a,n,r)=>{bpn(a,r,.14,t=>900+3800*t,.3,t=>.5*Math.sin(t/.14*PI));for(let i=0;i<1;i++)sweep2(a,r,.12,.16,t=>180-t*500,.9)}],shake:[.16,(a,n,r)=>{for(let i=0;i<4;i++)pluck(a,i*.03*r|0,rnd(240,420),.08,.4,{bright:.6,damp:.9})}],
 kick:[.45,(a,n,r)=>{sweep(a,r,.4,t=>170*X(t,12)+46,t=>1.2*X(t,11));lpn(a,r,.16,t=>3000*X(t,16)+200,t=>6*X(t,24));whistle2(a,r,.42,t=>500+1500*t/.42,.12)}],
 clang:[1.4,(a,n,r)=>{for(const[f,v]of[[311,1],[523,.7],[787,.55],[1183,.4],[1637,.25]])sweep(a,r,1.4,t=>f,t=>.26*v*X(t,3.4+f/500));lpn(a,r,.2,t=>1800,t=>4*X(t,24))}],
 sigh:[.8,(a,n,r)=>{lpn(a,r,.8,t=>1500-1100*t,t=>1.6*Math.sin(Math.min(1,t/.8)*PI));let p=0;for(let i=0;i<n;i++){const t=i/r;p+=(165-60*t)/r*PI*2;a[i]+=(Math.sin(p)+.3*Math.sin(p*2))*.16*Math.sin(t/.8*PI)}}],scratch:[.16,(a,n,r)=>bpn(a,r,.16,t=>2600+1500*Math.sin(t*40),.3,t=>.4*Math.sin(t/.16*PI))],yawn:[1,(a,n,r)=>{let p=0,l=0;for(let i=0;i<n;i++){const t=i/r,f=mix(150,250,Math.sin(Math.min(1,t/.9)*PI));p+=f/r;const q=(p%1)*2-1;l+=(q-l)*.06;a[i]+=l*1.5*Math.sin(t*PI)}}],rumble:[.8,(a,n,r)=>{let p=0;for(let i=0;i<n;i++){const t=i/r;p+=(62+26*Math.sin(t*17)+18*Math.sin(t*41))/r*PI*2;a[i]+=Math.sin(p+2*Math.sin(p*.5))*.7*Math.sin(t/.8*PI)*(.6+.4*Math.sin(t*29))}}],burp:[.45,(a,n,r)=>{let p=0,l=0;for(let i=0;i<n;i++){const t=i/r;p+=(92-50*t+14*Math.sin(t*55))/r;const q=p%1;l+=((q<.5?1:-1)-l)*.12;a[i]+=l*.6*Math.sin(t/.45*PI)}}],gasp:[.6,(a,n,r)=>{bpn(a,r,.35,t=>700+4200*t,.25,t=>.5*Math.sin(t/.35*PI));for(const m of[63,69,75])pluck(a,.33*r|0,M(m),.27,.4,{bright:.9,damp:.985})}],
 win:[2.6,(a,n,r)=>{const b=.13;for(const[t,m,d]of[[0,74],[1,77],[2,81],[3,86],[5,84],[6,86],[8,89]])for(const k of[0,-12])pluck(a,t*b*r|0,M(m+k),.8,.3,{bright:.8,damp:.991});for(const[t,m]of[[0,38],[2,45],[4,38],[6,45],[8,38]])pluck(a,t*b*r|0,M(m),.9,.5,{bright:.3,damp:.994,body:.4});for(let i=0;i<8;i++)noiseHit(a,(i+.5)*b*r|0,.06,.1,.3,50)}],
 lose:[2.2,(a,n,r)=>{for(const[t,m,d]of[[0,69,.34],[.38,68,.34],[.76,67,.34],[1.14,65.6,.95]]){const s=t*r|0;let p=0;for(let i=0;i<d*r;i++){const u=i/r,f=M(m)*.5*(1+.018*Math.sin(u*34)*Math.min(1,u*5));p+=f/r;const q=p%1,e=Math.min(1,u*24)*Math.min(1,(d-u)*9);a[s+i]+=(q*2-1)*.24*e}}let l=0,k=0;for(let i=0;i<n;i++){const c=.1+.05*Math.sin(i/r*5);l+=(a[i]-l)*c;k+=(l-k)*c;a[i]=k*2.2}}],
 combo:[.3,(a,n,r)=>{for(let i=0;i<3;i++)sweep2(a,r,i*.06,.14,t=>420+i*170+t*900,.6)}],btn:[.15,(a,n,r)=>pluck(a,0,M(79),.14,.7,{bright:.7,damp:.96})],rage:[1,(a,n,r)=>{for(const m of[38,44,50])pluck(a,0,M(m),1,.55,{bright:.6,damp:.995});noiseHit(a,0,.8,.25,.6,5)}]};
export function sweep2(a,r,at,d,f,v){let p=0;const s=at*r|0;for(let i=0;i<d*r&&s+i<a.length;i++){const t=i/r;p+=f(t)/r*PI*2;a[s+i]+=Math.sin(p)*v*Math.min(1,t*300)*X(t,20)}}
export function whistle2(a,r,d,f,v=.3){let p=0;for(let i=0;i<d*r&&i<a.length;i++){const t=i/r;p+=f(t)*(1+.01*Math.sin(t*50))/r*PI*2;a[i]+=(Math.sin(p)+.1*Math.sin(p*2))*v*Math.min(1,t*40)*Math.min(1,(d-t)*14)}}
/* 这些声音改由 Gary 自己发出来 */
const SAY={proud:'smug',huh:'hum',alert:'what',grr:'mumble',gasp:'yelp',sigh:'sigh',yawn:'sigh',rage:'hmph',lose:'aiyo',win:'smug'};
const MU=new Player(SLOT);let mode='';const last={};
export const Snd={B:()=>B,raw:()=>[],MU,ctx:()=>C,D,add(o){Object.assign(D,o)},
 init(){if(C)return;const K=window.AudioContext||window.webkitAudioContext;if(!K)return;C=new K();out=C.createDynamicsCompressor();out.threshold.value=-14;out.ratio.value=5;out.release.value=.18;const g=this.g=C.createGain();g.gain.value=muted?0:.9;out.connect(g).connect(C.destination);mus=C.createGain();mus.gain.value=.5;const hp=C.createBiquadFilter();hp.type='highpass';hp.frequency.value=48;mus.connect(hp).connect(out);sfx=C.createGain();sfx.gain.value=.85;sfx.connect(out);
  /* 房间的回声 */rev=C.createConvolver();rev.buffer=(()=>{const n=.5*SR()|0,b=C.createBuffer(2,n,SR());for(let c=0;c<2;c++){const a=b.getChannelData(c);let l=0;for(let i=0;i<n;i++){l+=(rnd(-1,1)-l)*.4;a[i]=l*Math.exp(-i/SR()*13)}}return b})();const rg=C.createGain();rg.gain.value=.22;sfx.connect(rg).connect(rev).connect(out);const mr=C.createGain();mr.gain.value=.12;mus.connect(mr).connect(rev);
  const q=Object.keys(D);const go=()=>{const k=q.shift();if(k){this.mk(k);setTimeout(go,4)}};setTimeout(go,30);MU.open(C,mus)},
 say(n,o={}){return this.play('@'+n,o)},
 mk(k){const w=k[0]==='@'?k.slice(1):SAY[k];if(w&&!B[k]){if(!LINES[w])return;const a=renderVoice(w,SR()),b=C.createBuffer(1,a.length,SR());b.copyToChannel(a,0);B[k]=b;const f=VOICE_FILES[w];if(f)fetch(f).then(r=>r.arrayBuffer()).then(r=>C.decodeAudioData(r)).then(r=>B[k]=r).catch(()=>{})}if(!B[k]&&D[k])B[k]=buf(D[k][0],(a,n,r)=>{D[k][1](a,n,r);/* 每个音效调到差不多响 */let p=1e-4,s=0;for(const v of a){p=Math.max(p,Math.abs(v));s+=v*v}const g=Math.min(.92/p,.26/Math.sqrt(s/n+1e-9),3);for(let i=0;i<n;i++)a[i]*=g*Math.min(1,(n-i)/300)});return B[k]},
 resume(){if(C&&C.state!=='running')C.resume()},suspend(){C&&C.suspend()},
 mute(v){muted=v;if(this.g)this.g.gain.setTargetAtTime(v?0:.9,C.currentTime,.03)},
 music(m){mode=m;MU.play(m)},cut(){MU.cut()},
 play(n,o={}){if(!C||C.state!=='running')return;if(n==='step'&&o.w===1)n='rung';const now=C.currentTime;if(last[n]&&now-last[n]<.03)return;last[n]=now;const b=this.mk(n);if(!b)return;const s=C.createBufferSource();s.buffer=b;let r=rnd(.95,1.05);if(n==='pop'||n==='plop')r=Math.pow(2,Math.min(14,[0,2,4,5,7,9,11,12,14,16,17,19][Math.min(11,(o.n||1)-1)])/12);if(n==='combo')r=1+.12*(o.n||0);s.playbackRate.value=r*(o.r||1);const g=C.createGain();g.gain.value=(o.v??.7)*(o.k??1);let d=g;if(C.createStereoPanner&&o.x!=null){const p=C.createStereoPanner();p.pan.value=cl(o.x/5,-.6,.6);g.connect(p);d=p}s.connect(g);d.connect(sfx);s.start()}};
