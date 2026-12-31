/* ---------- 六张地图 ----------
   每张图两三样主机关：先单独遇见一次，再熟一点，最后混在一起。每张一分半到两分钟。 */
class Mk{constructor(o){Object.assign(this,{s:0,y:0,M:{fl:[],pans:[],bars:[],puns:[],geys:[],pads:[],cans:[],doors:[],posts:[],wind:[],rolls:[],cps:[],or:[],box:[],deco:[],bst:[],bmp:[],mud:[],rain:[],btn:null,water:-3,...o}})}
 f(o){const f={x:0,...o};this.M.fl.push(f);return f}
 cp(s,x=0,w=1){this.M.cps.push({s,x,y:this.y,w})}
 /* 一排橘子 */line(x0,s0,x1,s1,n,h=.7,y){for(let i=0;i<n;i++){const k=n>1?i/(n-1):0,s=s0+(s1-s0)*k;this.M.or.push([x0+(x1-x0)*k,s,(y??this.y)+h])}return this}
 arc(x,s0,s1,h,n=5,y){for(let i=0;i<n;i++){const k=i/(n-1);this.M.or.push([x,s0+(s1-s0)*k,(y??this.y)+.7+Math.sin(k*Math.PI)*h])}return this}
 boxes(s,xs=[-2.6,0,2.6]){for(const x of xs)this.M.box.push({x,s,y:this.y});return this}
 /* 平地 */flat(L,w=11,o={}){const s=this.s;this.f({s0:s,s1:s+L,w,y0:this.y,y1:this.y,...o});if(!o.nocp)this.cp(s+1.4,o.x||0);this.s+=L;return this}
 /* 坡 */hill(L,dy,w=10,o={}){const s=this.s;this.f({s0:s,s1:s+L,w,y0:this.y,y1:this.y+dy,...o});this.s+=L;this.y+=dy;return this}
 /* 山上滚东西下来 */roll(s,a,b,T,w=7,v=-4){this.M.rolls.push({s,a,b,T,x:0,w,v});return this}
 /* 三座桥，上面有大锅 */bridges(L,pans=[],o={}){for(const x of[-3.7,0,3.7])this.f({x,w:2.4,s0:this.s,s1:this.s+L,y0:this.y,y1:this.y,br:o.br?1:0,t:'br'});pans.forEach(([k,p,w])=>this.M.pans.push({s:this.s+L*k,p,x:0,y:this.y,w}));this.line(rnd3(this.s),this.s+2,rnd3(this.s),this.s+L-2,8);this.s+=L;return this}
 /* 一块块石头：n 排，gap 是空隙，mv 会动，cr 踩了会塌 */hops(n,o={}){const g=(o.gap||2.7)+.45,d=(o.d||3)+.9,w=(o.w||3)+.3;for(let i=0;i<n;i++){this.s+=g;const xs=o.xs?o.xs[i%o.xs.length]:[0];for(const x of xs){const f=this.f({x,w,s0:this.s,s1:this.s+d,y0:this.y+(o.dy||0)*(i+1),y1:this.y+(o.dy||0)*(i+1),t:'hop'});if(o.mv)f.mv={ax:o.mv[0],a:o.mv[1]*(o.alt&&i%2?-1:1),w:o.mv[2],p:i*(o.ph||1.1)};if(o.cr)f.cr=o.cr;if(o.ice)f.ice=1;if(!o.mv||o.mv[0]!=='x')this.M.or.push([x,this.s+d/2,f.y0+.7])}if(o.mid===i)this.cp(this.s+d/2,xs[0],.25);this.s+=d}this.y+=(o.dy||0)*n;this.s+=g;return this}
 /* 传送带 */belts(L,v=[-2.6,3,-2.6]){v.forEach((q,i)=>this.f({x:(i-1)*3.5,w:3.5,s0:this.s,s1:this.s+L,y0:this.y,y1:this.y,belt:[0,q],t:'belt'}));this.s+=L;return this}
 bar(ds,o={}){this.M.bars.push({x:o.x||0,s:this.s+ds,y:this.y,L:o.L||4.6,h:o.h||.72,v:o.v||1.25,p:o.p||0});return this}
 punch(ds,d,T=2.8,p=0,w=9){this.M.puns.push({s:this.s+ds,x:0,y:this.y,d,T,p,w});return this}
 geyser(ds,x,p=0,o={}){this.M.geys.push({s:this.s+ds,x,y:this.y,r:1.15,T:o.T||3,p,vy:o.vy||11.5,hop:o.hop});return this}
 /* 弹床：弹过一个大空隙 */pad(gap,dy=0,o={}){const s=this.s-1.1;this.M.pads.push({x:o.x||0,s,w:o.w||9,d:1.9,vy:o.vy||13,ls:this.s+gap+2.2,ly:this.y+dy,r:0,y:this.y});this.arc(0,s+1,s+gap,3.2,5);this.s+=gap;this.y+=dy;return this}
 /* 猜门：真的一撞就开，假的会把你弹回来 */doors(ds,n=4,real=2){const s=this.s+ds;this.M.doors.push({s,x:0,y:this.y,w:12,n,rl:real});return this}
 /* 滑梯 */slide(L,dy,o={}){const s=this.s,y=this.y;this.f({s0:s,s1:s+L,w:o.w||9,y0:y,y1:y+dy,sl:1,t:'sl'});const hy=q=>y+dy*(q-s)/L;for(const[k,x,r]of o.posts||[]){const q=s+L*k;this.M.posts.push({x,s:q,r:r||.75,y:hy(q),h:1.5})}for(let i=0;i<Math.floor(L/4.2);i++){const q=s+3+i*4.2;this.M.or.push([Math.sin(q*.17+(o.ph||0))*2.9,q,hy(q)+.7])}this.s+=L;this.y+=dy;return this}
 /* 小弹床：跳上旁边的捷径 */pads_(ds,x,vy=11.4){this.M.pads.push({x,s:this.s+ds,r:.95,vy,y:this.y,sm:1});return this}
 windy(L,d,w=4.4,o={}){const s=this.s;this.f({s0:s,s1:s+L,w,y0:this.y,y1:this.y,t:'nar',...o});this.M.wind.push({s0:s,s1:s+L,d,p:o.p||0,y:this.y});this.line(0,s+2,0,s+L-2,Math.floor(L/2.6));this.s+=L;return this}
 cannon(gap,dy=0,o={}){for(const x of o.xs||[-3,3])this.M.cans.push({x,s:this.s-2.4,y:this.y,tx:x*.4,ts:this.s+gap+2.2,ty:this.y+dy,T:o.T||1.5});this.s+=gap;this.y+=dy;return this}
 /* 高处的捷径：难跳，橘子多 */high(s0,L,x,h,w=1.9){this.f({x,w,s0,s1:s0+L,y0:this.y+h,y1:this.y+h,hi:1,t:'hi'});this.line(x,s0+.8,x,s0+L-.8,Math.floor(L/1.5),.7,this.y+h);return this}
 /* 结尾：抢金橘子放进篮子 */gold(o={}){const r=o.r||8.4;this.s+=r-.2;const s=this.s,y=this.y;this.M.fin=this.f({s,r,y0:y,y1:y,t:'fin',ice:o.ice});this.cp(s-r+2.2);this.s+=r-.3;this.f({w:4.6,s0:this.s,s1:this.s+9,y0:y,y1:y,t:'last',ice:0});this.s+=9;this.cp(this.s-9+1,0,.4);this.M.cps.pop();this.f({w:11,s0:this.s,s1:this.s+9,y0:y,y1:y,t:'end'});this.M.bsk={x:0,s:this.s+5.2,y};this.M.gold=1;this.M.end=this.s+5;this.M.len=this.s+5;return this}
 /* 结尾：冲线 */goal(){this.flat(6,11);this.M.end=this.s;this.M.ey=this.y;this.f({w:11,s0:this.s,s1:this.s+9,y0:this.y,y1:this.y,t:'end'});this.M.len=this.s;return this}
 done(){const M=this.M,X=1.3;/* 整条路放宽三成：人一样大，路变宽，不容易不小心掉下去 */for(const f of M.fl){f.x*=X;if(!f.r)f.w*=X}for(const o of M.or)o[0]*=X;for(const k of['box','bars','geys','pads','cans','posts','cps','bst','bmp','mud'])for(const o of M[k])o.x*=X;for(const o of M.bars)o.L*=X;for(const o of[...M.puns,...M.doors,...M.rolls,...M.rain,...M.bst,...M.mud])o.w*=X;for(const o of M.pads)if(o.w)o.w*=X;for(const o of M.cans)o.tx*=X;if(M.btn)M.btn.x*=X;M.walls=[];{const bl={};for(const f of M.fl){if(f.r||f.hi)continue;if(f.belt){const b=bl[f.s0]=bl[f.s0]||{s0:f.s0,s1:f.s1,y0:f.y0,y1:f.y1,a:1e9,b:-1e9};b.a=Math.min(b.a,f.x-f.w/2);b.b=Math.max(b.b,f.x+f.w/2)}else if(f.w>=10.4&&f.t!=='end')M.walls.push({x:f.x-f.w/2,d:1,s0:f.s0,s1:f.s1,y0:f.y0,y1:f.y1},{x:f.x+f.w/2,d:-1,s0:f.s0,s1:f.s1,y0:f.y0,y1:f.y1})}for(const k in bl){const b=bl[k];M.walls.push({x:b.a,d:1,s0:b.s0,s1:b.s1,y0:b.y0,y1:b.y1},{x:b.b,d:-1,s0:b.s0,s1:b.s1,y0:b.y0,y1:b.y1})}}let n=0;for(const f of M.fl)f.i=n++;M.crs=M.fl.filter(f=>f.cr);M.or.sort((a,b)=>a[1]-b[1]);M.bin=[];for(const f of M.fl){const a=(f.r?f.s-f.r:f.s0)-(f.mv&&f.mv.ax==='s'?Math.abs(f.mv.a):0),b=(f.r?f.s+f.r:f.s1)+(f.mv&&f.mv.ax==='s'?Math.abs(f.mv.a):0);for(let i=Math.floor((a+20)/8);i<=Math.floor((b+20)/8);i++)(M.bin[i]=M.bin[i]||[]).push(f)}M.minY=Math.min(...M.fl.map(f=>Math.min(f.y0,f.y1)));M.water=M.minY-3.2;return M}}
const rnd3=s=>[-3.7,0,3.7][Math.floor(s*7.3)%3];
const rng=s=>()=>{s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
/* ---------- 一段一段的机关。d 是难度 0 到 1，r 是固定的随机数：同一关每次都一样，可以背下来 ----------
   每段都接在一块平地后面，自己也用一块平地收尾（平地就是存档点）。 */
const posts=(r,n)=>{const L=[];for(let i=0;i<n;i++){const k=.14+.74*i/(n-1||1),x=(r()-.5)*5.6;L.push([k,x]);if(r()<.45)L.push([k,x>0?x-3-r()*1.2:x+3+r()*1.2])}return L};
const SEG={
 roll(m,d){const a=m.s;m.hill(24,6.5).roll(m.s+3,a-5,m.s+1,2.7-d*.7);m.flat(11,12)},
 bridges(m,d,r){m.boxes(m.s-5);d<.7?m.bridges(22,[[.35,r()*2,1.6+d*.3],[.78,1.9+r(),1.6+d*.3]]):m.bridges(28,[[.22,r()*2,1.8],[.52,2,1.8],[.82,3.4,1.8]]);m.flat(9,12)},
 btn(m,d,r){m.boxes(m.s-5).bridges(22,[[.35,r()*2],[.75,1.9]],{br:1}).flat(9,12);m.M.btn={x:4.2,s:m.s-4.5,r:1.05,y:m.y}},
 pad(m,d,r){m.flat(3,12,{nocp:1}).pad(8.5,r()<.5?2.5:-3).flat(9)},
 hopS(m,d){m.hops(4+(d>.5),{w:3.6-d*.4,d:3.2,gap:2.6,mid:1}).flat(9)},
 hopX(m,d){m.hops(4,{w:3.6-d*.3,d:3.2,gap:2.5,mv:['x',1.3+d*.4,1+d*.2],alt:1,mid:1}).flat(9)},
 hopY(m,d){m.hops(5,{w:3.8,d:3.4,gap:2.4,mv:['y',.7+d*.1,1.5+d*.2],mid:2}).flat(9)},
 hopZ(m,d){m.hops(3+(d>.4)*2,{w:2.9,d:2.7,gap:2.7,xs:[[-2.1,2.1],[0],[-2.1,2.1]],mid:2}).flat(8)},
 hopC(m,d){d<.5?m.hops(5,{w:4,d:3.2,gap:2.2,cr:1,mid:2}):m.hops(6,{w:3.2,d:2.8,gap:2.4,cr:1.1-d*.2,xs:[[-1.9,1.9],[0]],mid:3});m.flat(9)},
 hopI(m,d){m.hops(5,{w:3.6,d:3.6,gap:2.3,mv:['x',1.2+d*.3,.9],ice:1,ph:.9,mid:2}).flat(9)},
 hopQ(m,d){m.hops(3+(d>.5),{w:3.1,d:3,gap:2.7,ice:m.M.th===2?1:0,mv:['s',.9,1.2],mid:1}).flat(8)},
 belts(m,d,r){m.belts(20+d*6,r()<.5?[-2.6,3,-2.6]:[3,-3.2-d*.4,3]).flat(9,12)},
 bars(m,d,r){const v=1.15+d*.4;if(d<.35&&r()<.6)m.bar(8,{v}).flat(17,10);else if(d<.75)m.bar(6,{v}).bar(17,{v:-v-.15}).flat(23,10.5);else m.bar(6,{v}).bar(16,{v:-v-.1}).bar(26,{v:v+.1}).flat(32,10.5)},
 punch(m,d,r){const T=2.9-d*.3;if(d<.5)m.punch(6,1,T).punch(13,-1,T,1.3).flat(19,9.5);else m.punch(6,1,T).punch(13,-1,T,1.4).punch(20,1,T,.7).flat(26,9.5)},
 icepun(m,d){m.punch(6,1,2.9,0).punch(13,-1,2.9,1.4).punch(20,1,2.9,.7).flat(26,9,{ice:1}).flat(6)},
 icerun(m,d){m.flat(16,9,{ice:1}).bar(5,{v:1.2+d*.3}).flat(11,10,{ice:1}).flat(6)},
 geys(m,d,r){m.geyser(5,-2.6).geyser(10,2.4,1.2).geyser(15,-.6,2.2);if(d>.4)m.geyser(20,2.8,.5).geyser(20,-2.8,2);m.flat(d>.4?25:20,10)},
 geyhi(m,d){m.high(m.s+7,11,0,3.1);m.geyser(4,0,0,{hop:1,vy:12.8}).geyser(9,-3,.8).geyser(9,3,1.8).geyser(16,-2.6,2.4).geyser(16,2.6,.2).flat(22,10.5)},
 doors(m,d,r){m.doors(5,d>.5?5:4,2).flat(12,12)},
 slide(m,d,r){const L=46+Math.floor(r()*4)*4+d*8;m.slide(L,-(L*.19),{ph:r()*6,w:9.5,posts:posts(r,5+Math.round(d*2))}).flat(9)},
 windy(m,d,r){m.windy(18+d*4,r()<.5?1:-1,4.6-d*.3,{p:r()*3}).flat(8)},
 cannon(m,d,r){m.flat(4,12,{nocp:1}).cannon(24+d*2,r()<.5?3:-1,{T:1.5}).flat(12,12)},
 high(m,d,r){const x=r()<.5?-3.6:3.6;m.high(m.s+5,12,x,2.9);m.pads_(1.5,x).flat(20,11)},
 /* 新机关 */
 boost(m,d,r){const s=m.s;m.flat(30,11);for(const[q,x]of[[4,-2.6],[4,2.6],[15,0],[24,r()<.5?-2.8:2.8]])m.M.bst.push({x,s:s+q,w:2.6,d:3.4,y:m.y});for(const[q,x]of[[10,-3],[10,3],[20,-1.2-r()],[20,2.2+r()]])m.M.bmp.push({x,s:s+q,r:.85,y:m.y});m.line(0,s+5,0,s+27,7)},
 bump(m,d,r){const s=m.s,n=5+Math.round(d*3);m.flat(8+n*3.2,11.5);for(let i=0;i<n;i++)for(const k of[0,1])m.M.bmp.push({x:(i%2?-1:1)*(k?3.2:.4)+(r()-.5)*1.3+(k?(i%2?2.2:-2.2):0),s:s+5+i*3.2+k*1.6,r:.85,y:m.y})},
 discs(m,d,r){const n=3+Math.round(d*1.6),R=3.5-d*.4;for(let i=0;i<n;i++){m.s+=1.25;const s=m.s+R;m.f({x:(i%2?1:-1)*(n>3?1.2:0),s,r:R,y0:m.y,y1:m.y,spin:(i%2?-1:1)*(.75+d*.4),t:'disc'});m.M.or.push([0,s,m.y+.7]);if(i===Math.floor(n/2))m.cp(s,0,.2);m.s+=R*2}m.s+=1.25;m.flat(9)},
 mud(m,d,r){const s=m.s,L=22+d*6;m.bar(L*.5,{v:1.1+d*.3}).flat(L,11);for(let i=0;i<3+Math.round(d);i++)m.M.mud.push({x:(i%2?-1:1)*(1.6+r()*1.3),s:s+5+i*5.4,w:5.4,d:3.8,y:m.y});m.line(-3.6,s+4,3.6,s+L-4,6)},
 rain(m,d,r){const s=m.s,L=26+d*8;m.flat(L,12);m.M.rain.push({s0:s+3,s1:s+L-2,T:1.15-d*.4,w:10.5,y:m.y});m.line(0,s+4,0,s+L-4,6)}};
/* ---------- 六个世界：每个世界五段路，一段约两分钟，机关一段比一段多 ---------- */
const W_=(k,n,d,th,sig,pool)=>({k,n,d,th,sig,pool});
export const MAPS=[
W_('bay','橘子海湾','大橘子滚下坡，看准大锅再过桥',0,['roll','bridges','boost'],'roll bridges btn pad hopS hopX hopZ bars slide doors high boost bump discs'),
W_('kit','巨人厨房','踩上吐司，别被打蛋器扫到',1,['belts','hopY','mud'],'belts hopY bars pad doors slide hopX bridges punch mud discs boost hopS'),
W_('ice','滑溜冰山','冰面刹不住，雪球追着你跑',2,['icerun','roll','hopI'],'icerun icepun roll hopI hopQ slide windy doors bars boost bump pad'),
W_('sky','云上小镇','云踩了会散，钻进大炮飞过去',3,['hopC','cannon','discs'],'hopC cannon windy bars pad slide hopX punch discs boost high hopZ'),
W_('vol','爆炒火山','冒泡的地方喷你上天，小心天上掉石头',4,['geys','rain','roll'],'geys geyhi roll hopC bridges slide bars doors rain bump hopY mud'),
W_('fair','夜市总决赛','学过的全部来一遍',5,['discs','rain','belts'],'belts hopX roll btn doors cannon punch bars slide windy hopC discs rain boost bump mud geys high hopQ')];
MAPS.forEach((m,i)=>{m.i=i;m.pool=m.pool.split(' ')});
export const STG=5;
function gen(m,w,st){const r=rng(w.i*977+st*131+7),d=st/(STG-1),goal=540+st*30,up={roll:1,cannon:0,pad:0},seq=[];let last='',n=0,btn=0;m.flat(12,13);
 const sig=w.sig.map((_,i)=>w.sig[(i+st)%w.sig.length]);
 while(m.s<goal){let k;/* 太高了就滑下去，太低了就爬上来 */if(m.y>5.5)k='slide';else if(m.y<-9&&w.pool.includes('roll'))k='roll';else if(sig.length&&n%3===(st+1)%3&&sig[0]!==last)k=sig.shift();else{for(let t=0;t<30;t++){k=w.pool[Math.floor(r()*w.pool.length)];if(k===last||seq.slice(-3).includes(k)||k==='btn'&&btn||k==='roll'&&m.y>1||k==='slide'&&m.y<-4)continue;break}}
  if(k==='btn')btn=1;SEG[k](m,Math.min(1,d+(r()-.5)*.2+n*.012),r);seq.push(k);last=k;n++;if(n%3===0)m.boxes(m.s-4)}
 m.seq=seq;if(st===STG-1){if(m.y>-2&&w.th!==3){m.hill(16,-3.5).flat(8)}m.gold(w.th===2?{ice:1,r:8.8}:{})}else m.goal()}
export function buildMap(i,st=0){const m=new Mk({}),D=MAPS[i];gen(m,D,st);const M=m.done();M.i=i;M.stg=st;M.seq=m.seq;M.k=D.k;M.th=D.th;for(const d of M.doors){d.real=Array(d.n).fill(0);let c=d.rl;while(c>0){const j=Math.floor(Math.random()*d.n);if(!d.real[j]){d.real[j]=1;c--}}d.open=Array(d.n).fill(0);d.bad=Array(d.n).fill(0)}return M}
