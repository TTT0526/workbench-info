/* ---------- 真人一起玩 ----------
   每台手机只算自己的角色（按下去马上有反应）；说了算的那台（座位最前面、还在的人）多算全部电脑人，也定谁出局、谁过关。
   机关照同一个时钟和种子走。说了算的人离开或切出去，下一个座位接手，编号 ep 加一；大家只听编号最大的。
   一轮的结果由编号最小的那份为准，每个人都会帮忙转告，所以每台手机的名次一定一样。 */
import {cl,wr,H,G,live,launch,hAt,fAt,reg,rok,finish} from './rules.js';
const C=[...Array(93)].map((_,i)=>String.fromCharCode(i+33)).filter(c=>c!=='"'&&c!=='\\'&&c!=='<').join(''),B=90,D={};[...C].forEach((c,i)=>D[c]=i);
const e1=v=>C[cl(Math.round(v),0,B-1)],e2=v=>{v=cl(Math.round(v),0,B*B-1);return C[Math.floor(v/B)]+C[v%B]},d1=(s,i)=>D[s[i]]||0,d2=(s,i)=>(D[s[i]]||0)*B+(D[s[i+1]]||0),r2=x=>typeof x==='number'?Math.round(x*100)/100:x;
/* 要让别人也看到的事 */
export const RV=['hit','chain','throw','lift','free','help','splash','bar','goose','roll','wave','pan','saved','pop','stink','wig','dive','boing','kick','pass'],STATE=new Set(['throw','lift','free','splash','saved']);
/* 前后的位置：闯门那种很长的路要到 -276，另外算一把尺 */const ZR=W=>W.M.race?[285,27]:[225,32];
const encP=(p,W)=>C[p.i]+e2((p.x+60)*65)+e2((p.z+ZR(W)[0])*ZR(W)[1])+e2((cl(p.y,-24,15)+25)*200)+e1((p.wx||0)*3+45)+e1((p.wz||0)*3+45)+e1(cl(p.vy,-28,14)*2+58)+e1((wr(p.a)+3.1416)*14.3)+e1((p.st>0?1:0)|(p.gr?2:0)|(p.lun>0||p.dv?4:0)|(p.bb>0?8:0)|(p.hold?16:0)|(p.held?32:0))+e1(Math.min(9,p.n)+10*cl(p.lf,0,3)+(p.dead>0?40:0))+(p.hold?C[p.hold.i]:C[89]),EL=14;
/* o={me 我的座位, hu 真人几个, live(s), gap(s) 多久没收到他的消息(毫秒), now() 共用时钟(毫秒)} */
export function mkLink(o){const L={me:o.me,hu:o.hu,ep:0,mine:0,act:{s:-1,ep:0,at:-1e9},sq:0,qs:{},W:null,res:{},ls:{},rd:-1,
 /* 换到新的一轮 */bind(W,at){L.W=W;L.at=at;L.rd=W.rd;L.cr=[];L.vi=[];L.ei=L.ei||0;L.es=L.es||{};W.net=L;L.t0=o.now();for(const p of W.P){p.bot=p.hu&&!L.gone[p.i]?0:1;p.tt=0;p.dt_=-9}L.own();const r=L.res[W.rd];if(r)L.adopt(r)},gone:{},
 /* 现在是谁说了算 */boss(){const n=o.now();if(L.mine){if(L.act.ep>L.ep||L.act.ep===L.ep&&L.act.s<L.me&&L.act.s>=0&&n-L.act.at<3500){L.mine=0;return false}return true}if(n-L.act.at<3600)return false;for(let s=0;s<o.hu;s++){if(s===L.me){if(L.act.ep===0&&s>0&&n-(L.t0||n)<3200)return false;L.mine=1;L.ep=L.act.ep+1;return true}if(o.live(s)&&!L.gone[s]&&o.gap(s)<4500)return false}return false},
 own(){/* 刚从别的画面回来：先听听现在谁说了算，不要急着接手 */const n0=o.now();if(L.lt&&n0-L.lt>1500){L.act.at=Math.max(L.act.at,n0-1200);if(L.mine&&n0-L.lt>3000&&o.hu>1){L.mine=0;L.act={s:L.me,ep:L.ep,at:n0-1200}}}L.lt=n0;const W=L.W,b=L.boss();W.auth=b?1:0;for(const p of W.P){const r=p.i!==L.me&&!(p.bot&&b)?1:0;if(p.rm&&!r){p.vx=p.tvx||0;p.vz=p.tvz||0;p.vy=0;p.on=null;p.gr=0;p.pr=0;if(p.held){p.held.hold=null;p.held=null}if(p.hold){p.hold.held=null;p.hold=null}if(p.y<W.wy)p.y=0}p.rm=r}},
 ev(...a){const c=a[0]==='m'||a[0]==='L'||a[0]==='H'||a[0]==='e';L.cr.push([L.W.t,[++L.ei,...a.map(r2)]]);if(c)L.hot=1},
 note(k,q){const z=RV.indexOf(k);if(z<0||L.nap)return;const p=q.p;if(p&&p.rm)return;const w=q.q||q.by||q.o,e=[++L.ei,'v',z,p?p.i:-1,w&&w.i!=null&&w.nm!==undefined?w.i:-1,q.l?1:q.b?2:0];(STATE.has(k)?L.cr:L.vi).push([L.W.t,e]);if(STATE.has(k))L.hot=1},
 pack(){const W=L.W,t=W.t,me=W.by[L.me],now=o.now();L.hot=0;L.cr=L.cr.filter(e=>t-e[0]<2.8);if(L.cr.length>40)L.cr=L.cr.slice(-40);L.vi=L.vi.filter(e=>t-e[0]<.7).slice(-9);const E=[...L.cr,...L.vi].sort((a,b)=>a[1][0]-b[1][0]).map(e=>e[1]);
  const own=me?[encP(me,W),me.out?Math.round(me.out*100):0,me.ok?Math.round(me.ok*100):0,me.got||0,me.kos]:0;let bs=0;if(W.auth&&L.mine){let s='';for(const p of W.P)if(p.bot&&!p.rm&&!p.out&&!p.ok)s+=encP(p,W);bs=[s,W.M.pack?W.M.pack(W):0,W.outs.map(q=>[q[0],Math.round(q[1]*100)]),W.oks.map(q=>[q[0],Math.round(q[1]*100)])]}
  const pk=[++L.sq,W.rd,Math.round(t*1000)/1000,own,E,L.mine?L.ep:0,bs,L.res[W.rd]||L.res[W.rd-1]||0];/* 一包不能太大：先丢看热闹的 */let j=JSON.stringify(pk);while(j.length>2700&&pk[4].length>4){pk[4]=pk[4].slice(Math.ceil(pk[4].length/4));j=JSON.stringify(pk)}return pk},
 recv(s,m){if(!Array.isArray(m)||!(m[0]>(L.qs[s]||0)))return;L.qs[s]=m[0];const W=L.W,now=o.now();if(m[7]&&Array.isArray(m[7]))L.adopt(m[7]);if(m[5]>0&&(m[5]>L.act.ep||m[5]===L.act.ep&&(s<=L.act.s||now-L.act.at>3000))){L.act={s,ep:m[5],at:now}}if(!W||m[1]!==W.rd)return;const t=m[2];
  for(const e of m[4]||[]){if(!(e[0]>(L.es[s]||0)))continue;L.es[s]=e[0];L.nap=1;try{L.apply(W,e.slice(1),s,t)}catch(x){}finally{L.nap=0}}
  if(m[3]&&W.by[s]&&!L.gone[s]){const p=W.by[s],a=m[3];if(p.rm)dec(W,a[0],t);if(a[1]&&!p.out){if(W.auth)reg(W,s,a[1]/100)}if(a[2]&&!p.ok){if(W.auth)rok(W,s,a[2]/100);else if(!p.out)p.ok=a[2]/100}if(p.rm){p.got=Math.max(p.got||0,a[3]||0);p.kos=Math.max(p.kos,a[4]||0)}}
  if(m[6]&&!L.mine&&s===L.act.s&&m[5]===L.act.ep){const b=m[6];dec(W,b[0],t);if(b[1]&&W.M.sync&&!W.res)W.M.sync(W,b[1],t);if(!W.res){W.outs=b[2].map(q=>[q[0],q[1]/100]);W.oks=b[3].map(q=>[q[0],q[1]/100]);for(const[i,u]of W.outs){const p=W.by[i];if(p&&!p.out){if(i===L.me)continue;p.out=u;p.bb=0}}for(const[i,u]of W.oks){const p=W.by[i];if(p&&!p.ok&&!p.out&&i!==L.me)p.ok=u}}}},
 /* 一轮的结果：[第几轮, 编号, 过关的队, 名次, 下一轮几点开始] */
 adopt(r){const o_=L.res[r[0]];if(!o_||r[1]<o_[1])L.res[r[0]]=r;const W=L.W;if(W&&W.rd===r[0]){const x=L.res[r[0]];if(!W.res||W.res.ep!==x[1])W.res={pass:x[2],rank:x[3],ep:x[1],at:x[4]}}},
 /* 说了算的那台：这一轮结束了，定案 */
 seal(gap){const W=L.W;if(!W||!W.res||L.res[W.rd])return;L.res[W.rd]=[W.rd,L.ep||99,W.res.pass,W.res.rank,Math.round(o.now()+gap)];W.res.ep=L.ep||99;W.res.at=L.res[W.rd][4];L.hot=1},
 left(s){if(L.gone[s])return;L.gone[s]=1;const p=L.W&&L.W.by[s];if(p){p.bot=1;p.hu=0;p.gone=1;p.sk=.55;p.b0=p.b0||1;p.bk=undefined}},
 /* 别人的角色照送来的位置走 */
 move(W,p,dt){if(p.out||p.ok)return;p.cd-=dt;p.inv-=dt;p.st-=dt;p.lun-=dt;p.pr=(p.pr||0)-dt;if(p.dead>0){p.dead=Math.max(.01,p.dead-dt);p.y-=dt*3;return}if(p.held){const q=p.held;p.x=q.x;p.z=q.z;p.y=q.y+1.62;p.a=q.a+1.57;return}if(p.hold)p.hT-=dt;
  if(p.pr>0){p.vy-=G*dt;p.x+=p.vx*dt;p.z+=p.vz*dt;p.y+=p.vy*dt;const h=hAt(W,p.x,p.z,p.y+.3);if(p.y<=h){p.y=h;p.vy=Math.max(0,-p.vy*.3);p.gr=1;p.vx*=.9;p.vz*=.9}return}
  if(p.tx==null)return;const g=cl(W.t-p.tt,0,.45),le=g+.05,x=p.tx+p.tvx*le,z=p.tz+p.tvz*le,k=1-Math.exp(-dt*13);let y=p.ty;if(p.gr){const h=hAt(W,x,z,p.ty+.9);if(h>-50&&Math.abs(h-p.ty)<2.4)y=h}else{y=p.ty+p.tvy*g-G*g*g/2;const h=hAt(W,x,z,p.ty+.5);if(h>-50&&y<h)y=h}
  const ox=p.x,oz=p.z;if(H(x-p.x,z-p.z)>7||Math.abs(y-p.y)>9){p.x=x;p.z=z;p.y=y}else{p.x+=(x-p.x)*k;p.z+=(z-p.z)*k;p.y+=(y-p.y)*(1-Math.exp(-dt*(p.gr?22:16)))}p.vx=p.tvx;p.vz=p.tvz;p.vy=p.tvy;p.wx=(p.x-ox)/dt;p.wz=(p.z-oz)/dt;p.a+=wr((p.ta||0)-p.a)*Math.min(1,dt*14);p.on=p.gr?fAt(W,p.x,p.z,p.y+.5):null},
 apply(W,e,s,t){const P=W.by,T=e[0];if(T==='m'){W.M.on(W,e[1],e.slice(2),0);return}if(T==='L'){const q=P[e[1]];if(!q)return;if(q.rm){if(!(q.pr>0)){q.st=e[6];q.spin=7}return}L.nap=0;launch(W,q,e[2],e[3],e[4],P[e[5]]||null,e[6]);return}if(T==='H'){const q=P[e[1]];if(q&&!q.rm)q.st=Math.min(q.st,.05);return}if(T==='e'){if(L.emo)L.emo(P[s],e[1]);return}
  if(T==='v'){const k=RV[e[1]],p=P[e[2]],q=P[e[3]];if(!p||!p.rm&&k!=='lift'&&k!=='free')return;if(k==='lift'){if(!q||!live(q))return;if(q.hold){q.hold.held=null;q.hold=null}p.hold=q;q.held=p;q.st=0;p.hT=2.4;p.ht=W.t;q.last=p;q.lT=W.t}else if(k==='throw'){if(p.hold)p.hold.held=null;p.hold=null;if(q)q.held=null}else if(k==='free'){if(q&&q.hold===p)q.hold=null;p.held=null}else if(k==='splash'){p.dt_=W.t;if(q&&q!==p&&!q.bot)q.kos++;if(p.hold){p.hold.held=null;p.hold=null}if(p.held){p.held.hold=null;p.held=null}if(e[4]===1)p.dead=1.6}else if(k==='saved')p.bb=0;
   const O={k,p};if(k==='splash'){O.by=q||null;O.l=e[4]===1;O.b=e[4]===2}else if(k==='free')O.o=q;else O.q=q;if(k==='boing')O.o={x:p.x,z:p.z};W.ev.push(O)}}};
 return L}
function dec(W,s,t){if(typeof s!=='string')return;const Z=ZR(W);for(let k=0;k+EL<=s.length;k+=EL){const p=W.by[D[s[k]]];if(!p||!p.rm)continue;const f=d1(s,k+11),q=d1(s,k+12),g0=p.gr;p.tx=d2(s,k+1)/65-60;p.tz=d2(s,k+3)/Z[1]-Z[0];p.ty=d2(s,k+5)/200-25;p.tvx=(d1(s,k+7)-45)/3;p.tvz=(d1(s,k+8)-45)/3;p.tvy=(d1(s,k+9)-58)/2;p.ta=d1(s,k+10)/14.3-3.1416;p.tt=t;if(p.tvx*p.tvx+p.tvz*p.tvz<.12)p.tvx=p.tvz=0;
  if(!(p.pr>0)){p.st=f&1?Math.max(p.st,.25):0;p.gr=f&2?1:0;p.dv=0}if(f&4)p.lun=Math.max(p.lun,.12);if(f&8){p.bb=Math.max(p.bb,1)}else p.bb=0;p.n=q%10;p.lf=Math.floor(q%40/10);const dd=q>=40;if(dd)p.dead=Math.max(p.dead,.6);else if(p.dead>0&&W.t-p.dt_>.5){p.dead=0;p.x=p.tx;p.z=p.tz;p.y=p.ty}
  if(g0&&!p.gr&&p.tvy>4)W.ev.push({k:'jump',p});else if(!g0&&p.gr&&p.st<=0)W.ev.push({k:'land',p,v:5});
  /* 谁抱着谁 */const h=f&16?W.by[D[s[k+13]]]:null;if(p.hold&&p.hold!==h&&W.t-(p.ht||0)>.6){p.hold.held=null;p.hold=null}if(h&&!p.hold&&live(h)&&!h.held){p.hold=h;h.held=p;p.ht=W.t}if(p.held&&!(f&32)&&W.t-(p.held.ht||0)>.7){p.held.hold=null;p.held=null}}}
