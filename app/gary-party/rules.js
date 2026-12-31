/* ---------- 互坑大闯关：规则和物理。不碰画面，电脑自己就能跑很多局来调 ----------
   往前是 s（画面里的 -z），x 是左右，y 是高，单位是米。赛道由一段段机关拼成，见 maps.js */
import {buildMap,MAPS} from './maps.js';
export {MAPS};
export const cl=(v,a,b)=>Math.max(a,Math.min(b,v)),H=Math.hypot,G=23,RUN=6.8,JV=8.8,BR=1.15,PIV=8.4,PL=7.1;
const PI=Math.PI,wr=a=>Math.atan2(Math.sin(a),Math.cos(a));
/* 每个角色：速度 sp、力气 pw、跳 jp，和一个小特长 */
export const WHO={gary:{n:'Gary',sp:1,pw:1,jp:1,d:'样样都行，推大橘子最有力'},dave:{n:'Dave',sp:.985,pw:1.18,jp:.99,d:'力气最大，把人推得最远'},granny:{n:'老奶奶',sp:.97,pw:1.05,jp:1,d:'站得最稳，跌倒很快爬起来'},cat:{n:'小猫',sp:1.035,pw:.85,jp:1.03,d:'跑得最快，但是一推就飞'},penguin:{n:'企鹅',sp:.99,pw:.95,jp:1,d:'冰上不打滑，滑梯最快'},ballball:{n:'球球',sp:1,pw:.88,jp:1.09,d:'跳得最高，容易跳上捷径'},xiaoliu:{n:'小六',sp:1.01,pw:.95,jp:1.02,d:'捡道具的运气最好'}};
/* 地板现在在哪：会动的石头、浮冰、吐司 */
export const off=(W,f)=>{const m=f.mv;if(!m)return Z0;const v=m.a*Math.sin(W.t*m.w+m.p);return m.ax==='x'?[v,0,0]:m.ax==='s'?[0,v,0]:[0,0,v]};const Z0=[0,0,0];
export function fAt(W,x,s,y=99){let b=null,bh=-1e9;const L=W.M.bin[Math.floor((s+20)/8)];if(L)for(const f of L){if(f.gone>0||f.br&&W.drop>0)continue;const o=f.mv?off(W,f):Z0,fx=f.x+o[0];let h;if(f.r){if(H(x-fx,s-f.s-o[1])>f.r)continue;h=f.y0+o[2]}else{const a=f.s0+o[1],e=f.s1+o[1];if(s<a||s>e||Math.abs(x-fx)>f.w/2)continue;h=f.y0+(f.y1-f.y0)*(s-a)/(e-a)+o[2]}if(h<=y+.65&&h>bh){bh=h;b=f}}W.h_=bh;return b}
export const hAt=(W,x,s,y=99)=>{fAt(W,x,s,y);return W.h_};
export const panX=(W,p)=>{const a=1.1*Math.sin(W.t*(p.w||1.6)+p.p);return[p.x+Math.sin(a)*PL,p.y+PIV-Math.cos(a)*PL,Math.cos(W.t*(p.w||1.6)+p.p)]};
export const barA=(W,b)=>W.t*b.v+(b.p||0);
/* 拳套：0 收着，0.75 秒前会抖，打出去到 1 */
export const punK=(W,q)=>{const u=((W.t+q.p)%q.T)/q.T,k=u<.62?0:u<.7?(u-.62)/.08:u<.8?1:1-(u-.8)/.2;return[k,u>.42&&u<.62]};
export const geyK=(W,q)=>{const u=((W.t+q.p)%q.T)/q.T;return[u>.86?1:0,u>.6&&u<=.86]};
export const windK=(W,q)=>{const u=Math.sin(W.t*.9+q.p);return u>.15?q.d*Math.min(1,(u-.15)*2.2):0};
export function mkW(map,ks,me=0,o={}){const M=buildMap(map);return{M,t:0,ev:[],drop:0,bcd:0,balls:[],bt:M.rolls.map(r=>r.T*.4),gold:M.gold?{x:M.fin.x,s:M.fin.s,y:M.fin.y0+.9,vx:0,vs:0,vy:0,by:null,cd:0}:null,win:null,end:0,rank:[],lvl:o.lvl||0,bn:[],gs:[],or:M.or.map(()=>1),bx:M.box.map(()=>0),P:ks.map((k,i)=>({k,i,me:i===me,x:[-3.3,-1.1,1.1,3.3][i],s:1+(i%2)*.4,y:0,vx:0,vs:0,vy:0,a:0,ix:0,is:0,jp:0,act:0,use:0,st:0,inv:0,cd:0,lun:0,hold:null,held:null,hT:0,dead:0,cp:0,tum:0,spin:0,best:0,hits:0,kos:0,falls:0,last:null,lT:0,or:0,it:'',big:0,fast:0,bub:0,gr:1,on:null,done:0,th:0,sk:.55+Math.random()*.4,db:{},co:0}))}}
const E=(W,k,o)=>W.ev.push({k,...o});
const drop=p=>{if(p.held){p.held.hold=null;p.held=null}if(p.hold){const h=p.hold;p.hold=null;h.held=null;h.st=.4;h.vy=3}};
/* 被打飞。泡泡会挡一次；变巨人时谁都推不动 */
export function launch(W,q,vx,vs,vy,by,st=.9){if(q.dead>0||q.inv>0||q.done||q.fly>0)return 0;if(q.big>0){return 0}if(q.bub>0){q.bub=0;q.inv=.8;E(W,'pop',{q});return 0}drop(q);const w=WHO[q.k];q.vx=vx/Math.sqrt(w.pw);q.vs=vs/Math.sqrt(w.pw);q.vy=vy;q.st=st*(q.k==='granny'?.6:1);q.tum=q.st;q.gr=0;q.on=null;q.spin=(Math.random()<.5?-1:1)*(6+H(vx,vs)*.7);if(by&&by!==q){q.last=by;q.lT=W.t;by.hits++}const g=W.gold;if(g&&g.by===q){g.by=null;g.cd=.55;g.vx=vx*.4+(Math.random()-.5)*4;g.vs=vs*.4;g.vy=7;E(W,'dropG',{q,by})}return 1}
const near=(W,p)=>{let b=null,d0=1.95;for(const q of W.P){if(q===p||q.dead>0||q.held||q.done)continue;const d=H(q.x-p.x,q.s-p.s);if(d<d0&&Math.abs(q.y-p.y)<1.2){d0=d;b=q}}return b};
export function can(W,p){if(p.hold)return'throw';const q=near(W,p);return q&&q.st>.12&&q.gr&&H(q.x-p.x,q.s-p.s)<1.75?'lift':'push'}
function act(W,p){if(p.held){p.held.hT-=.5;E(W,'wig',{p});return}if(p.st>0||p.dead>0)return;
 if(p.hold){const q=p.hold;p.hold=null;q.held=null;q.y=p.y+1.6;const v=11*WHO[p.k].pw;q.inv=0;launch(W,q,Math.sin(p.a)*v,Math.cos(p.a)*v,6.2,p,1.1);p.cd=.5;E(W,'throw',{p,q});return}
 if(p.cd>0||W.gold&&W.gold.by===p)return;
 if(can(W,p)==='lift'){const q=near(W,p);p.hold=q;q.held=p;q.st=0;q.tum=0;p.hT=2.2;if(W.gold&&W.gold.by===q){W.gold.by=null;W.gold.cd=.4;W.gold.vy=6}E(W,'lift',{p,q});return}
 p.lun=.2;p.cd=.75;p.hitS=0;p.vx=Math.sin(p.a)*10.5;p.vs=Math.cos(p.a)*10.5;E(W,'swing',{p})}
/* ---------- 道具：两样帮自己，三样坑别人 ---------- */
export const ITEM={fast:['加速鞋','zw_shoe'],bub:['泡泡盾','shield'],big:['变巨人','up'],peel:['香蕉皮','fr_banana'],goose:['大鹅','zw_gse']};
function useIt(W,p){const k=p.it;if(!k||p.dead>0||p.st>0||p.held)return;p.it='';E(W,'use',{p,i:k});if(k==='fast')p.fast=3.2;else if(k==='bub')p.bub=14;else if(k==='big'){p.big=5.5;drop(p)}else if(k==='peel')W.bn.push({x:p.x-Math.sin(p.a)*1.3,s:p.s-Math.cos(p.a)*1.3,y:hAt(W,p.x,p.s,p.y+1),by:p,t:0});else{let t=null;for(const q of W.P)if(q!==p&&!q.done&&q.s>p.s-2&&(!t||q.s<t.s))t=q;t=t||W.P.find(q=>q!==p&&!q.done);if(t)W.gs.push({x:p.x,s:p.s,y:p.y+1.2,by:p,q:t,t:0,a:p.a})}}
function die(W,p){p.dead=1.15;p.falls++;p.best=Math.max(p.best,p.s);const by=p.last&&W.t-p.lT<4.5?p.last:null;if(by)by.kos++;if(W.gold&&W.gold.by===p)gReset(W);drop(p);p.last=null;p.big=p.fast=0;p.fly=0;E(W,'splash',{p,by})}
function stepP(W,p,dt){const w=WHO[p.k],M=W.M;p.cd-=dt;p.inv-=dt;p.big-=dt;p.fast-=dt;p.bub-=dt;p.co-=dt;
 if(p.done){p.vx*=.86;p.vs*=.86;p.vy-=G*dt;p.y=Math.max(hAt(W,p.x,p.s,p.y+1),p.y+p.vy*dt);if(p.y<=W.h_)p.vy=0;return}
 if(p.dead>0){p.dead-=dt;if(p.dead<=0){const c=M.cps[p.cp];p.x=c.x+(p.i-1.5)*1.1*(c.w||1);p.s=c.s;p.y=hAt(W,p.x,c.s)+6;if(W.h_<-50){p.x=c.x;p.y=c.y+6}p.vx=p.vs=0;p.vy=-2;p.st=0;p.tum=0;p.inv=2;p.gr=0;p.a=0;E(W,'back',{p})}return}
 if(p.held){const o=p.held;p.x=o.x;p.s=o.s;p.y=o.y+1.62;p.a=o.a+1.57;p.vx=p.vs=p.vy=0;o.hT-=dt;if(p.jp||p.act){p.jp=p.act=0;o.hT-=.45;E(W,'wig',{p})}if(o.hT<=0){o.hold=null;p.held=null;launch(W,o,-Math.sin(o.a)*4,-Math.cos(o.a)*4,3,null,.4);p.vy=5;p.s+=.6;p.inv=1;E(W,'free',{p,o})}return}
 if(p.act){p.act=0;act(W,p)}if(p.use){p.use=0;useIt(W,p)}
 /* 大炮：钻进去，飞到下一座岛 */if(p.fly>0){p.fly-=dt;p.vy-=G*dt;p.x+=p.vx*dt;p.s+=p.vs*dt;p.y+=p.vy*dt;p.gr=0;if(p.fly<=0)p.inv=.5;return}
 const on=p.gr?p.on:null,ice=on&&on.ice&&p.k!=='penguin',sl=on&&on.sl;let m=Math.min(1,H(p.ix,p.is));
 const gs=on&&!on.r&&on.y0!==on.y1?(on.y1-on.y0)/(on.s1-on.s0):0;
 if(p.st>0){p.st-=dt;p.tum=p.st;if(p.gr){const f=Math.exp(-dt*(sl?.4:Math.abs(gs)>.1?.7:ice?1:3));p.vx*=f;p.vs*=f;p.vs-=gs*G*.62*dt}if(p.st<=0){if(!p.gr)p.st=.05;else p.inv=Math.max(p.inv,p.me?1.7:1)}}
 else if(p.lun>0)p.lun-=dt;
 else if(sl){/* 滑梯：一直往前冲，只管左右闪 */const top=(p.k==='penguin'?14.2:12.8)*(p.fast>0?1.15:1)*(p.rb||1);p.vs+=(top-p.vs)*(1-Math.exp(-dt*1.7));p.vx+=(p.ix*7.6-p.vx)*(1-Math.exp(-dt*5));p.a+=wr(Math.atan2(p.vx,p.vs)-p.a)*Math.min(1,dt*10);if(p.jp){p.vy=JV*.82*w.jp;p.gr=0;p.on=null;E(W,'jump',{p})}p.jp=0}
 else{const sp=RUN*w.sp*(p.rb||1)*(p.big>0?1.05:1)*(p.fast>0?1.42:1)*(W.gold&&W.gold.by===p?.76:p.hold?.66:1)*(gs>.1?.9:1),k=1-Math.exp(-dt*(p.gr?ice?2.1:m>.1?11:15:3.4)),l=m>.05?m/H(p.ix,p.is):0;p.vx+=(p.ix*l*sp-p.vx)*k;p.vs+=(p.is*l*sp-p.vs)*k;/* 弹床会把人好好送过去，除非自己往回拉 */p.pb=(p.pb||0)-dt;if(p.pb>0&&!p.gr&&p.is>-.3)p.vs=Math.max(p.vs,p.pv);if(m>.12)p.a+=wr(Math.atan2(p.ix,p.is)-p.a)*Math.min(1,dt*13);
  if(p.gr)p.coy=.1;else p.coy-=dt;p.jb=p.jp?.13:(p.jb||0)-dt;/* 晚一点点按、早一点点按，都算跳到 */if(p.jb>0&&(p.gr||p.coy>0)){p.vy=JV*w.jp;p.gr=0;p.on=null;p.coy=p.jb=0;E(W,'jump',{p})}p.jp=0}
 for(const q of M.wind)if(p.s>q.s0&&p.s<q.s1&&p.big<=0){const k=windK(W,q);p.vx+=k*(p.gr?17:9)*dt}
 let cx=0,cs=0;if(on){if(on.belt){cx+=on.belt[0];cs+=on.belt[1]}if(on.mv&&on.mv.ax!=='y'){const v=on.mv.a*on.mv.w*Math.cos(W.t*on.mv.w+on.mv.p);on.mv.ax==='x'?cx+=v:cs+=v}}
 p.vy-=G*dt;let nx=p.x+(p.vx+cx)*dt,ns=p.s+(p.vs+cs)*dt;const n=hAt(W,nx,ns);/* 前面是比自己高的墙 */if(n>p.y+.65){let a=hAt(W,nx,ns,p.y);if(!(a>-99&&n>p.y+1.9)){const a=hAt(W,nx,p.s),b=hAt(W,p.x,ns);if(!(a>p.y+.65))ns=p.s;else if(!(b>p.y+.65))nx=p.x;else{nx=p.x;ns=p.s}p.vs*=.5}}
 /* 猜门 */for(const D of M.doors)if(p.s<D.s-.3&&ns>=D.s-.3&&p.y<D.y+3){const i=cl(Math.floor((nx-D.x+D.w/2)/D.w*D.n),0,D.n-1);if(!D.open[i]){if(D.real[i]){D.open[i]=1;p.vs*=.55;E(W,'door',{p,D,i})}else{ns=p.s-.1;if(!D.bad[i]){D.bad[i]=1}E(W,'bonk',{p,D,i});p.vs=-6.5;p.vy=4.5;p.gr=0;p.on=null;if(p.big<=0){p.st=.35;p.spin=-7}p.db[D.s+'.'+i]=1}}}
 /* 柱子 */for(const o of M.posts){const dx=nx-o.x,ds=ns-o.s,d=H(dx,ds)||.01,R=o.r+.38;if(d<R&&p.y<o.y+o.h&&p.y>o.y-1){nx=o.x+dx/d*R;ns=o.s+ds/d*R;if(p.vs>9&&p.st<=0&&p.big<=0&&p.inv<=0&&-ds/d>.5){p.vs*=-.25;p.vx+=dx/d*4;p.vy=4;p.st=.45;p.spin=9;p.gr=0;p.on=null;E(W,'post',{p,o})}}}
 p.x=nx;p.s=ns;const y0=p.y;p.y+=p.vy*dt;const f=fAt(W,p.x,p.s,y0+.05+(p.gr?.25:0)),h=W.h_,climb=Math.max(0,gs*p.vs);
 if(f&&(p.y<=h&&p.vy<=climb+.6||p.gr&&p.y-h<(f.sl||gs<0?.6:.38)&&p.vy<=0)){if(!p.gr){const v=-p.vy;E(W,'land',{p,v});if(p.st>0&&v>5){p.vy=v*.34;p.y=h;p.gr=0}else{p.y=h;p.vy=0;p.gr=1}}else{p.y=h;p.vy=0}p.on=f;if(f.cr&&!f.ct){f.ct=f.cr;E(W,'crk',{f})}}else{p.gr=0;p.on=null}
 if(p.gr){for(const q of M.pads)if(H(p.x-q.x,p.s-q.s)<q.r||q.w&&Math.abs(p.x-q.x)<q.w/2&&Math.abs(p.s-q.s)<q.d/2){p.vy=q.vy;if(q.ls){/* 算好多久会落到对面，刚好送到 */const T=(q.vy+Math.sqrt(Math.max(1,q.vy**2-2*G*(q.ly-p.y))))/G;p.pv=(q.ls-p.s)/T;p.vs=p.pv;p.pb=T}p.gr=0;p.on=null;E(W,'boing',{p,q});break}
  for(const q of M.geys)if(H(p.x-q.x,p.s-q.s)<q.r+.2&&geyK(W,q)[0]){p.vy=q.vy;p.gr=0;p.on=null;p.vs=Math.max(p.vs,3);p.co=.3;E(W,'gey',{p,q})}
  for(const q of M.cans)if(H(p.x-q.x,p.s-q.s)<1.15&&p.st<=0){const T=q.T;drop(p);p.fly=T;p.x=q.x;p.s=q.s;p.vx=(q.tx+(p.i-1.5)*.9-q.x)/T;p.vs=(q.ts-q.s)/T;p.vy=(q.ty+.4-p.y)/T+G*T/2;p.gr=0;p.on=null;p.a=0;E(W,'cannon',{p,q});break}}
 if(p.y<M.water){die(W,p);return}
 if(p.gr)for(let i=M.cps.length-1;i>p.cp;i--)if(p.s>=M.cps[i].s){p.cp=W.fin?Math.min(i,M.cps.length-1):i;break}p.best=Math.max(p.best,p.s);
 /* 路上的橘子、道具箱、香蕉皮 */for(let i=p.oi||0;i<M.or.length;i++){const o=M.or[i];if(o[1]<p.s-4){if(i===(p.oi||0)&&p.me)p.oi=i+1;continue}if(o[1]>p.s+2)break;if(p.me&&W.or[i]&&H(o[0]-p.x,o[1]-p.s)<1.05&&Math.abs(o[2]-p.y-.7)<1.35){W.or[i]=0;p.or++;E(W,'or',{p,o})}}
 M.box.forEach((b,i)=>{if(W.bx[i]<=0&&!p.it&&H(b.x-p.x,b.s-p.s)<1.15&&Math.abs(b.y+.8-p.y-.8)<1.5){W.bx[i]=5;const L=p.k==='xiaoliu'?['big','fast','goose','bub','big']:['fast','bub','peel','big','goose','fast'];p.it=L[Math.floor(Math.random()*L.length)];p.itT=1.2+Math.random()*3;E(W,'box',{p,b,i})}});
 for(const b of W.bn)if(!b.off&&b.t>.5&&p.gr&&p.st<=0&&p.inv<=0&&p.big<=0&&H(b.x-p.x,b.s-p.s)<.8){b.off=1;if(launch(W,p,p.vx*.7,p.vs*.7+2,4.4,b.by,.8))E(W,'slip',{p,b})}
 /* 踩机关：后面的桥掉下去 */const B=M.btn;if(B&&p.gr&&W.bcd<=0&&H(p.x-B.x,p.s-B.s)<B.r){W.drop=2.2;W.bcd=10;const v=W.P.filter(q=>q!==p&&q.dead<=0&&q.gr&&q.on&&q.on.br);for(const q of v){q.last=p;q.lT=W.t;q.gr=0;q.on=null}E(W,'btn',{p,n:v.length})}
 /* 终点线 */if(!M.gold&&p.s>=M.end&&p.gr){p.done=W.rank.length+1;W.rank.push(p);drop(p);if(!W.win){W.win=p;W.end=11}E(W,'goal',{p})}}
function pairs(W){const P=W.P;for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){const a=P[i],b=P[j];if(a.dead>0||b.dead>0||a.held||b.held||a.done||b.done||a.fly>0||b.fly>0)continue;const dx=b.x-a.x,ds=b.s-a.s,d=H(dx,ds)||.01,dy=Math.abs(a.y-b.y);
  for(const[p,q,g]of[[a,b,1],[b,a,-1]]){if(p.lun>0&&!p.hitS&&d<1.55&&dy<1.3&&(dx*g*Math.sin(p.a)+ds*g*Math.cos(p.a))/d>.35){const v=8.8*WHO[p.k].pw;p.hitS=1;if(launch(W,q,Math.sin(p.a)*v,Math.cos(p.a)*v,4.4,p,.85)){p.lun=0;p.vx*=.2;p.vs*=.2;E(W,'hit',{p,q})}else if(q.big>0){p.lun=0;p.vx*=-.6;p.vs*=-.6;E(W,'dull',{p,q})}}
   /* 巨人走过去就把人撞飞 */if(p.big>0&&q.big<=0&&d<1.9&&dy<2.2&&H(p.vx,p.vs)>2){const u=dx*g/d,v=ds*g/d;if(launch(W,q,u*9+p.vx*.5,v*9+p.vs*.5,6.5,p,1))E(W,'stomp',{p,q})}}
  const R=.92+(a.big>0||b.big>0?.5:0);if(d<R&&dy<1.4){const u=dx/d,v=ds/d,o=(R-d)/2;a.x-=u*o;a.s-=v*o;b.x+=u*o;b.s+=v*o;/* 滚过去的人会把别人也带倒，只传一次 */for(const[p,q]of[[a,b],[b,a]])if(p.st>.1&&!p.chn&&H(p.vx,p.vs)>5.6&&q.st<=0&&q.inv<=0){const by=p.last&&W.t-p.lT<3?p.last:null;if(by!==q&&launch(W,q,p.vx*.7,p.vs*.7,3.6,by,.6)){q.chn=1;p.chn=1;p.vx*=.6;p.vs*=.6;E(W,'chain',{p,q})}}}}
 for(const p of P)if(p.st<=0)p.chn=0}
export function addBall(W,x,s,vx=0,vs=0,y){const b={x,s,y:(y??hAt(W,x,s))+BR,vx,vs,vy:0,r:BR,t:0,id:W.bi=(W.bi||0)+1,rx:0,rs:0,by:null};W.balls.push(b);return b}
function stepB(W,dt){W.M.rolls.forEach((r,i)=>{W.bt[i]-=dt;if(W.bt[i]<=0){W.bt[i]=r.T*(.75+Math.random()*.6);if(W.balls.length<9&&W.P.some(p=>p.dead<=0&&p.s>r.a&&p.s<r.b))addBall(W,r.x+(Math.random()-.5)*r.w,r.s,(Math.random()-.5)*1.6,r.v)}});
 for(const b of W.balls){b.t+=dt;const f=fAt(W,b.x,b.s,b.y-b.r+.7),h=W.h_;b.vy-=G*dt;b.x+=b.vx*dt;b.s+=b.vs*dt;b.y+=b.vy*dt;b.rx+=b.vs/b.r*dt;b.rs+=b.vx/b.r*dt;if(f&&b.y-b.r<=h+.02){b.y=h+b.r;if(b.vy<-4){b.vy*=-.32}else b.vy=0;const g=!f.r&&f.y0!==f.y1?(f.y1-f.y0)/(f.s1-f.s0):0;b.vs-=g*G*.62*dt;const q=Math.exp(-dt*.3);b.vx*=q;b.vs*=q;b.vs=cl(b.vs,-10.5,14)}
  for(const p of W.P){if(p.dead>0||p.held||p.done||p.fly>0||p.y>b.y+b.r*.9||p.y+1.5<b.y-b.r)continue;const dx=p.x-b.x,ds=p.s-b.s,d=H(dx,ds)||.01,R=b.r+.36;if(d>R)continue;const u=dx/d,v=ds/d,rel=(b.vx-p.vx)*u+(b.vs-p.vs)*v,bs=b.vx*u+b.vs*v;if(p.big>0){b.vx-=u*9;b.vs-=v*9;b.vy=6;continue}
   if(bs>3.3&&rel>3.3&&p.inv<=0&&p.st<=0){if(launch(W,p,b.vx*.8+u*2.4,b.vs*.8+v*1.4,5,b.by,1)){b.vx*=.82;b.vs*=.82;E(W,'roll',{p,b})}}else{const o=R-d;p.x+=u*o*.35;p.s+=v*o*.35;b.x-=u*o*.65;b.s-=v*o*.65;const push=Math.max(0,-(p.vx*u+p.vs*v)),k=(p.lun>0?8.2:push*1.02)*(p.k==='gary'?1.2:1);if(k>-(b.vx*u+b.vs*v)&&p.st<=0){const c=-(b.vx*u+b.vs*v),z=p.lun>0?1:.3;b.vx-=u*(k-c)*z;b.vs-=v*(k-c)*z;b.by=p;p.psh=.12;if(p.lun>0){p.lun=0;p.vx*=.3;p.vs*=.3;E(W,'kickB',{p,b})}}}}
  for(const c of W.balls)if(c.id>b.id){const dx=c.x-b.x,ds=c.s-b.s,d=H(dx,ds)||.01,o=b.r+c.r-d;if(o>0&&Math.abs(b.y-c.y)<2){const u=dx/d,v=ds/d;b.x-=u*o/2;b.s-=v*o/2;c.x+=u*o/2;c.s+=v*o/2;const k=(b.vx-c.vx)*u+(b.vs-c.vs)*v;if(k>0){b.vx-=u*k*.9;b.vs-=v*k*.9;c.vx+=u*k*.9;c.vs+=v*k*.9;c.by=c.by||b.by}}}
  if(b.y<W.M.water-.6){b.off=1;E(W,'bsplash',{b})}if(b.t>22)b.off=1}W.balls=W.balls.filter(b=>!b.off)}
function gReset(W){const g=W.gold,f=W.M.fin;g.by=null;g.x=f.x;g.s=f.s;g.y=f.y0+6;g.vx=g.vs=0;g.vy=0;g.cd=.3;E(W,'greset',{})}
function stepG(W,dt){const g=W.gold,M=W.M;if(!g)return;g.cd-=dt;if(g.by){const p=g.by;g.x=p.x;g.s=p.s;g.y=p.y+2.05;if(p.gr&&H(p.x-M.bsk.x,p.s-M.bsk.s)<1.8){W.win=p;W.end=.01;E(W,'win',{p})}return}g.vy-=G*dt;g.x+=g.vx*dt;g.s+=g.vs*dt;g.y+=g.vy*dt;const h=hAt(W,g.x,g.s,g.y);if(g.y<h+.45){g.y=h+.45;g.vy=g.vy<-3?-g.vy*.45:0;g.vx*=.9;g.vs*=.9}if(g.y<M.water||g.s<M.fin.s-M.fin.r+.5)gReset(W);
 if(g.cd<=0)for(const p of W.P)if(p.dead<=0&&p.st<=0&&!p.held&&!p.hold&&!(p.fly>0)&&H(p.x-g.x,p.s-g.s)<1.15&&Math.abs(p.y+.6-g.y)<1.5){g.by=p;const first=!W.fin;E(W,'gget',{p,first});if(first){/* 没到的人从天而降，挡在前面：最后一段大家都有份 */W.fin=1;const f=M.fin;let i=0;for(const q of W.P)if(q!==p){drop(q);Object.assign(q,{dead:0,st:0,tum:0,fly:0,x:f.x+[-3.4,3.4,0][i%3],s:f.s+f.r*.72+(i===2?3:0),y:f.y0+7+i*1.5,vx:0,vs:0,vy:0,gr:0,on:null,inv:1,cp:M.cps.length-1,a:PI,cd:.8});q.best=Math.max(q.best,f.s);i++}}break}}
/* ---------- 电脑：会走每一种机关，也会犯错；坑人只是偶尔 ---------- */
function nextF(W,p){/* 前面最近的一块能踩的地 */const c=p.on,e=c?(c.r?c.s+c.r:c.s1+off(W,c)[1]):p.s;let b=null,bs=1e9;for(const f of W.M.fl){if(f===c||f.gone>0||f.hi)continue;const o=off(W,f),a=(f.r?f.s-f.r:f.s0)+o[1],z=(f.r?f.s+f.r:f.s1)+o[1];if(z<e+.6||a>e+8||f.r&&f.s<p.s)continue;const dx=Math.max(0,Math.abs(f.x+o[0]-p.x)-(f.r||f.w/2)),q=Math.max(0,a-e)+dx*.55+(f.br?0:0);if(q<bs){bs=q;b=f}}return b&&{f:b,a:(b.r?b.s-b.r*.7:b.s0)+off(W,b)[1],e}}
function brain(W,p,dt){const M=W.M,me=W.P.find(q=>q.me),g=W.gold,hard=W.lvl;p.ix=p.is=0;if(p.dead>0||p.done||p.fly>0)return;if(p.held){if(Math.random()<dt*4)p.act=1;return}if(p.st>0)return;
 const lead=p.best-(me&&!me.done?me.best:p.best),z=.03*hard;p.rb=(lead>26?.84:lead>12?.92:lead>4?.965:lead<-26?1.06:lead<-10?1.02:.99)+z*.5;
 const on0=p.gr&&p.on;p.th-=dt;if(p.th<=0){p.th=.5+Math.random()*.7;p.wob=(Math.random()-.5)*2.6;p.slow=on0&&on0.w>7&&Math.random()<.16-.04*hard?.6:0}p.slow-=dt;
 let tx=p.x,ts=p.s+6,go=1,j=0;const on=p.on;
 if(!on&&!(p.pb>0)&&p.vy<5){let f=null,d0=9;for(const q of M.fl){if(q.gone>0||q.w>5||q.r)continue;const o=off(W,q),a=q.s0+o[1],b=q.s1+o[1];if(b<p.s||a>p.s+6||Math.abs(q.x+o[0]-p.x)>q.w/2+1.6)continue;const y=q.y0+o[2];if(y>p.y+.4)continue;const d=Math.max(0,a-p.s);if(d<d0){d0=d;f=[a,b,y,q.x+o[0]]}}if(f){const T=(p.vy+Math.sqrt(Math.max(0,p.vy**2+2*G*(p.y-f[2]))))/G,l=p.s+p.vs*T;tx=f[3];if(l>f[1]-.7)go=-.5;p.ix=cl(tx-p.x,-1,1);p.is=go;return}}
 if(on){const o=off(W,on),cx=on.x+o[0],hw=(on.r?Math.sqrt(Math.max(1,on.r**2-(p.s-on.s)**2)):on.w/2)-.75;tx=cl(cx+(p.wob||0)*(hw>2?1:.2)+(hw>2?(p.i-1.5)*.7:0),cx-hw,cx+hw);
  /* 传送带：换到顺着走的那条 */if(on.belt&&on.belt[1]<0){const f=M.fl.find(f=>f.belt&&f.belt[1]>0&&f.s0===on.s0);if(f)tx=f.x}
  const N=nextF(W,p),end=on.r?on.s+Math.sqrt(Math.max(0,on.r**2-(p.x-on.x)**2)):on.s1+o[1];if(N){const f=N.f,q=off(W,f),fx=f.x+q[0],fw=(f.r||f.w/2)-.55,gap=N.a-end;const need=end-p.s;
   /* 有好几座桥、几块石头时，早一点选好 */if(need<7.5||on.w<3){const lx=fx+(f.mv&&f.mv.ax==='x'?f.mv.a*f.mv.w*Math.cos(W.t*f.mv.w+f.mv.p)*.35:0);if(Math.abs(p.x-lx)>fw*.6)tx=lx;else tx=p.x+(lx-p.x)*.3}
   if(gap>.25&&need<1.05){const y1=(f.y0||0)+q[2],ok=Math.abs(p.x-fx)<fw+.5&&gap<5.4&&y1-p.y<1.45;const pad=M.pads.some(q=>Math.abs(q.s-p.s)<3);if(ok||pad){if(!pad&&Math.random()<dt*22)j=1}else if(need<.7){go=0;tx=fx}}else if(gap<=.25&&f.y0!==undefined&&!f.r&&need<1.1&&Math.abs(p.x-fx)>f.w/2-.3){go=Math.abs(p.x-fx)<f.w/2-.25?1:0;tx=fx}}
  if(on.sl){for(const o of M.posts){const f=o.s-p.s;if(f>0&&f<9&&Math.abs(o.x-p.x)<o.r+.8){tx=p.x+(p.x>=o.x?1:-1)*3;if(Math.abs(tx-on.x)>on.w/2-.6)tx=p.x-(p.x>=o.x?1:-1)*4}}}}
 for(const b of W.balls){const f=b.s-p.s,c=b.vs-p.vs;if(f>-.5&&f<9&&c<-1&&Math.abs(b.x-p.x)<1.9){const d=p.x-b.x>=0?1:-1;tx=p.x+d*3;if(on&&Math.abs(tx-on.x)>on.w/2-.7)tx=p.x-d*4;if(f<2.5&&p.gr&&Math.random()<dt*2.5)j=1}}
 for(const D of M.doors)if(p.s<D.s&&p.s>D.s-9){let b=-1,bd=1e9;for(let i=0;i<D.n;i++){if(D.bad[i])continue;const x=D.x-D.w/2+(i+.5)*D.w/D.n,d=Math.abs(x-p.x)*(D.open[i]?.25:1)+((p.i*5+i*3+Math.floor(D.s))%4)*1.3;if(d<bd){bd=d;b=x}}tx=b;if(Math.abs(tx-p.x)>.9&&p.s>D.s-2.6)go=0}
 for(const q of M.pans){const f=q.s-p.s;if(f>.9&&f<3.7){const v=panX({t:W.t+f/RUN},q);if(Math.abs(v[0]-p.x)<2&&p.sk>.3)go=0}}
 for(const b of M.bars){const dx=p.x-b.x,ds=p.s-b.s;if(H(dx,ds)<b.L+1.6&&p.gr){for(let k=1;k<=3;k++){const T=.1+k*.07,x=dx+p.vx*T,z=ds+p.vs*T,a=barA({t:W.t+T},b),al=x*Math.sin(a)+z*Math.cos(a),pe=x*Math.cos(a)-z*Math.sin(a);if(Math.abs(al)<b.L+.4&&Math.abs(pe)<.55){if(p.bj===undefined||W.t-p.bj>.5){p.bj=W.t;p.bo=Math.random()<.62+p.sk*.28+hard*.03}if(p.bo)j=1;break}}}}
 for(const q of M.puns){const f=q.s-p.s;if(f>.6&&f<2.6){const k=punK({t:W.t+f/RUN},q)[0];if(k>0&&p.sk>.35)go=0}}
 for(const q of M.geys)if(!q.hop){const f=q.s-p.s;if(f>0&&f<3&&Math.abs(q.x-p.x)<q.r+.5&&(geyK(W,q)[1]||geyK(W,q)[0]))tx=p.x+(p.x>=q.x?1:-1)*3}
 for(const q of M.cans){const f=q.s-p.s;if(f>-.5&&f<5){tx=M.cans.filter(c=>Math.abs(c.s-q.s)<1).sort((a,b)=>Math.abs(a.x-p.x)-Math.abs(b.x-p.x))[0].x;if(f<1.4)ts=q.s;break}}
 /* 最后抢金橘子 */if(g&&(W.fin||p.s>M.fin.s-M.fin.r)){if(g.by===p){const B=M.bsk,f=M.fin,e=f.s+f.r-1.2;tx=p.s<e+2&&Math.abs(p.x-B.x)>1.2?B.x:B.x;ts=p.s<e&&Math.abs(p.x-B.x)>1.3?Math.min(e,p.s+4):B.s}else{const o=g.by||g;tx=o.x+(o.vx||0)*.3;ts=o.s+(o.vs||0)*.3;if(g.by&&p.s>o.s+3.5&&p.cd>0)ts=o.s+3;const e=M.fin.s+M.fin.r-1;if(ts>e&&p.s<e&&Math.abs(p.x-M.bsk.x)>1.4)tx=M.bsk.x}}
 /* 道具：想一下再用 */if(p.it){p.itT-=dt;if(p.itT<=0&&p.gr)p.use=1}
 /* 偶尔坑一下：越靠边、越快赢的人越容易被推；刚被坑过的先放过 */if(p.cd<=0&&!p.hold&&!(g&&g.by===p)){const q=near(W,p);if(q&&W.t>6){const d=H(q.x-p.x,q.s-p.s),c=g&&g.by===q,w=c?3.2:(q.me?.24:.3)+hard*.08;if(d<1.75&&q.inv<=0&&q.big<=0&&(c||W.t-(q.lT||-99)>7)&&Math.random()<dt*w){p.a=Math.atan2(q.x-p.x,q.s-p.s);p.act=1}}}
 if(p.hold){const e=p.x>=(on?on.x:0)?1:-1;tx=p.x+e*4;ts=p.s+1;if(p.hT<1.3)p.act=1}
 if(p.slow>0&&p.gr&&p.on&&p.on.w>7&&p.on.s1-p.s>3)go*=.45;if(go){let dx=tx-p.x,ds=ts-p.s;const l=H(dx,ds)||1;p.ix=dx/l*go;p.is=ds/l*go;if(Math.abs(dx)>1.6&&on&&on.w<4)p.is*=.4}else{const dx=tx-p.x;p.ix=cl(dx,-1,1)*.9;p.is=0}
 /* 走空了会缩回来 */if(p.gr&&!j&&!p.hold&&hAt(W,p.x+p.ix*.8,p.s+p.is*.3)<-50&&Math.abs(p.ix)>.2)p.ix=0;if(j)p.jp=1}
export function step(W,dt){W.t+=dt;const M=W.M;if(W.win&&W.gold)return;if(W.end>0&&!W.gold){W.end-=dt;if(W.end<=0||W.rank.length>=W.P.length){W.end=-1;for(const p of W.P.filter(p=>!p.done).sort((a,b)=>b.best-a.best)){W.rank.push(p)}return}}else if(W.end<0)return;
 W.drop-=dt;W.bcd-=dt;for(const f of M.crs){if(f.ct>0){f.ct-=dt;if(f.ct<=0){f.ct=0;f.gone=2.8;E(W,'fallF',{f})}}else if(f.gone>0)f.gone-=dt}for(let i=0;i<W.bx.length;i++)W.bx[i]-=dt;
 for(const p of W.P){if(!p.me||p.bot)brain(W,p,dt);p.psh=(p.psh||0)-dt;stepP(W,p,dt)}pairs(W);
 for(const b of W.bn)b.t+=dt;W.bn=W.bn.filter(b=>!b.off&&b.t<25);for(const o of W.gs){o.t+=dt;const q=o.q,dx=q.x-o.x,ds=q.s-o.s,d=H(dx,ds)||1,v=15;o.a=Math.atan2(dx,ds);o.x+=dx/d*v*dt;o.s+=ds/d*v*dt;o.y+=(q.y+.9-o.y)*Math.min(1,dt*4);if(d<1.1&&q.dead<=0&&!(q.fly>0)){o.off=1;if(launch(W,q,dx/d*5,ds/d*5,5.5,o.by,.8))E(W,'goose',{p:o.by,q})}if(o.t>5||q.done)o.off=1}W.gs=W.gs.filter(o=>!o.off);
 for(const p of W.P){if(p.dead>0||p.held||p.inv>0||p.done||p.fly>0||p.big>0)continue;
  for(const q of M.pans)if(Math.abs(p.s-q.s)<.85&&p.st<.6){const[x,y,v]=panX(W,q);if(H(p.x-x,p.y+.8-y)<1.5&&launch(W,p,Math.sign(v)*9.5,2,5.5,null,1))E(W,'pan',{p,x,y,s:q.s})}
  if(p.st<=0){for(const b of M.bars){if(p.y>b.y+b.h+.1||p.y<b.y-1)continue;const a=barA(W,b),c=Math.cos(a),n=Math.sin(a),dx=p.x-b.x,ds=p.s-b.s,al=dx*n+ds*c,pe=dx*c-ds*n;if(Math.abs(al)<b.L&&Math.abs(pe)<.42){const e=(al>0?1:-1)*Math.sign(b.v);if(launch(W,p,c*e*6.2,-n*e*6.2,4.4,null,.75))E(W,'bar',{p})}}
   for(const q of M.puns)if(Math.abs(p.s-q.s)<.9&&p.y<q.y+2&&p.y>q.y-.5){const k=punK(W,q)[0];if(k>.05){const x=q.x+q.d*(-q.w/2+k*q.w*.86);if(q.d*(x-p.x)>-.7&&q.d*(p.x-(q.x-q.d*q.w/2))>-.3&&launch(W,p,q.d*10,1.5,5,null,.95))E(W,'pun',{p,q})}}}}
 stepB(W,dt);stepG(W,dt)}
export const ranking=W=>W.gold?W.P.slice().sort((a,b)=>(b===W.win)-(a===W.win)||b.kos*0+b.best-a.best||a.falls-b.falls):W.rank.slice();
