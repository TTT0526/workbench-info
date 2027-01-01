/* ---------- 互坑大闯关：世界的规则。不碰画面，node 里自己就能跑很多局来调 ----------
   坐标和画面一样：x 左右，y 高，z 越小越远，单位是米。每种玩法写在 modes.js，这里只管走路、跳、推、抱、掉下去。
   W.auth=1 的那台手机说了算（自己玩的时候就是自己）：谁出局、谁过关、机关什么时候动，都由它定。 */
export const G=23,RUN=6.8,JV=8.8,PI=Math.PI,H=Math.hypot,cl=(v,a,b)=>v<a?a:v>b?b:v,wr=a=>Math.atan2(Math.sin(a),Math.cos(a)),lerp=(a,b,k)=>a+(b-a)*k;
export const rng=s=>{s=s>>>0||1;return()=>{s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}};
export const MODES={};
/* 一轮：mode 玩法，vr 场地，ps 上场的人，need 几队晋级，k 一队几个人，lv 电脑多厉害 0~1 */
export function mkW(o){const M=MODES[o.mode],W={mode:o.mode,M,me:o.me,vr:o.vr|0,V:M.V[o.vr|0],seed:o.seed>>>0,R:rng(o.seed),B:rng(o.seed^0x5bd1e995),t:0,P:[],by:{},ev:[],fl:[],sol:[],it:[],bd:null,wy:-3,need:o.need,k:o.k||1,lv:o.lv||0,rd:o.rd|0,demo:!!o.demo,auth:1,outs:[],oks:[],res:null,net:null,h_:0,max:M.max||170,id:0,lf:M.lf||1};
 const n=o.ps.length;W.n0=n;W.sc=cl(Math.sqrt(n/50),.5,1.02);
 for(const q of o.ps){const p={i:q.i,k:q.k,hu:q.hu?1:0,bot:q.hu?0:1,me:q.i===o.me,tm:q.tm,nm:q.nm,sk:q.sk??.5,x:0,y:0,z:0,vx:0,vy:0,vz:0,a:0,ix:0,iz:0,jp:0,act:0,st:0,inv:0,cd:0,lun:0,dv:0,gr:1,on:null,hold:null,held:null,hT:0,out:0,ok:0,n:0,kos:0,rm:0,last:null,lT:-9,sp:1,bb:0,rs:0,lf:W.lf,dead:0,air:0,th:0,bl:0,fun:0,lx:0,lz:0,spin:0};W.P.push(p);W.by[q.i]=p}
 M.init(W);/* 新手的头两轮，真人多一条命 */for(const p of W.P)p.lf=W.lf+(p.hu&&W.lv<.12&&W.rd<2&&M.lf?1:0);const od=W.P.slice(),R=rng(o.seed+99);for(let i=od.length-1;i>0;i--){const j=Math.floor(R()*(i+1));[od[i],od[j]]=[od[j],od[i]]}if(W.k>1)od.sort((a,b)=>a.tm-b.tm);
 od.forEach((p,j)=>{const s=M.spawn(W,j,n,p);p.x=p.lx=s[0];p.z=p.lz=s[1];p.a=s[2]??PI;p.y=Math.max(-20,hAt(W,p.x,p.z));p.b0=.8+W.B()*.4});if(M.ready)M.ready(W);return W}
export const same=(W,p,q)=>W.k>1&&p.tm===q.tm;
/* ---------- 地板 ----------
   f：圆 r（ri 中间有洞）、方 w d、六角 hx；gx gz 是斜度；bx bz 是地板自己在动的速度；ice 滑；sl 斜坡多滑 */
export function fAt(W,x,z,y=99){if(W.M.floor)return W.M.floor(W,x,z,y);let b=null,bh=-1e9;for(const f of W.fl){if(f.off)continue;const dx=x-f.x,dz=z-f.z;if(f.r){const q=dx*dx+dz*dz;if(q>f.r*f.r||f.ri&&q<f.ri*f.ri)continue}else if(f.w){if(dx>f.w/2||dx<-f.w/2||dz>f.d/2||dz<-f.d/2)continue}else continue;const h=f.y+(f.gx||0)*dx+(f.gz||0)*dz;if(h<=y+.62&&h>bh){bh=h;b=f}}W.h_=bh;return b}
export const hAt=(W,x,z,y=99)=>{fAt(W,x,z,y);return W.h_};
export const E=(W,k,o)=>{W.ev.push({k,...o});if(W.net)W.net.note(k,o)};
/* 玩法自己的事：这边做一遍，也告诉别的手机 */
export const act=(W,k,...a)=>{W.M.on(W,k,a,1);if(W.net)W.net.ev('m',k,...a)};
export const live=p=>!p.out&&!p.ok&&!(p.bb>0)&&!(p.dead>0);
export const inG=p=>!p.out&&!p.ok;
const drop=p=>{if(p.held){p.held.hold=null;p.held=null}if(p.hold){const h=p.hold;p.hold=null;h.held=null;h.st=.4;h.vy=3}};
/* 打飞 */
export function launch(W,q,vx,vy,vz,by,st=.9){if(!live(q)||q.inv>0)return 0;if(by&&by!==q&&same(W,by,q))return 0;if(q.rm){if(W.net)W.net.ev('L',q.i,vx,vy,vz,by?by.i:-1,st);if(q.held){q.held.hold=null;q.held=null}q.pr=.4}else drop(q);q.dv=0;q.lun=0;q.vx=vx;q.vy=vy;q.vz=vz;q.st=st;q.gr=0;q.on=null;q.spin=(q.i%2?-1:1)*(6+H(vx,vz)*.6);if(by&&by!==q){q.last=by;q.lT=W.t}if(!q.rm&&W.M.hit)W.M.hit(W,q,by);return 1}
export const near=(W,p,d0=1.95)=>{let b=null;for(const q of W.P){if(q===p||!live(q)||q.held)continue;const d=H(q.x-p.x,q.z-p.z);if(d<d0&&Math.abs(q.y-p.y)<1.2){d0=d;b=q}}return b};
/* 现在按「推」会变成什么：丢、抱、扶、推 */
export function can(W,p){if(p.hold)return'throw';const q=near(W,p);if(q&&q.gr&&q.st>.12&&H(q.x-p.x,q.z-p.z)<1.8)return same(W,p,q)?'help':'lift';return'push'}
function use(W,p){if(p.held){p.held.hT-=.5;E(W,'wig',{p});return}if(p.st>0)return;
 if(p.hold){const q=p.hold;p.hold=null;q.held=null;q.y=p.y+1.6;q.inv=0;q.st=0;const v=11.5;launch(W,q,Math.sin(p.a)*v,6.2,Math.cos(p.a)*v,p,1.1);p.cd=.5;E(W,'throw',{p,q});return}
 if(p.cd>0)return;const c=can(W,p),q=c==='push'?null:near(W,p);
 if(c==='help'){q.st=Math.min(q.st,.05);if(q.rm&&W.net)W.net.ev('H',q.i);p.cd=.4;E(W,'help',{p,q});return}
 if(c==='lift'&&!W.M.nolift){p.hold=q;q.held=p;q.st=0;p.hT=2.4;q.last=p;q.lT=W.t;E(W,'lift',{p,q});return}
 p.lun=.2;p.cd=.75;p.hS=0;p.vx=Math.sin(p.a)*10.5;p.vz=Math.cos(p.a)*10.5;E(W,'swing',{p})}
/* 掉下去：生存的玩法就是出局（有队友的话先变成泡泡，队友碰一下就回来）；别的玩法回到场上 */
export function fall(W,p){const by=p.last&&W.t-p.lT<5?p.last:null;drop(p);p.st=0;p.lun=0;p.dv=0;if(by&&by!==p)by.kos++;p.last=null;
 if(W.M.ty==='live'){if(--p.lf>0){/* 还有命：等一下从天上回来 */p.dead=1.7;E(W,'splash',{p,by,l:1});return}p.lf=0;const mate=W.k>1&&p.rs<2&&W.P.some(q=>q!==p&&q.tm===p.tm&&live(q));if(mate){p.rs++;p.bb=13;p.vx=p.vy=p.vz=0;const s=safe(W,p.lx,p.lz);p.x=s[0];p.z=s[1];p.y=1.4;E(W,'splash',{p,by,b:1});return}
  E(W,'splash',{p,by});out(W,p);return}
 p.dead=1.5;p.fl_=(p.fl_||0)+1;if(W.M.lost)W.M.lost(W,p);E(W,'splash',{p,by})}
export function out(W,p){if(p.out)return;drop(p);p.out=Math.max(.01,W.t);p.bb=0;if(W.auth)reg(W,p.i,p.out)}
export function pass(W,p){if(p.ok||p.out)return;drop(p);p.ok=Math.max(.01,W.t);p.vx=p.vz=0;E(W,'pass',{p});if(W.auth)rok(W,p.i,p.ok)}
/* 整组一起过关：别人手机上的角色，由说了算的那台直接记下来 */export const passA=(W,q)=>{if(!q.rm)pass(W,q);else if(W.auth&&!q.ok&&!q.out){q.ok=Math.max(.01,W.t);rok(W,q.i,q.ok)}};
export const reg=(W,i,t)=>{if(W.res||W.outs.some(o=>o[0]===i))return;W.outs.push([i,t]);const p=W.by[i];if(p&&!p.out){p.out=t;p.bb=0}};
export const rok=(W,i,t)=>{if(W.res||W.oks.some(o=>o[0]===i))return;W.oks.push([i,t]);const p=W.by[i];if(p&&!p.ok)p.ok=t};
/* 离这里最近、还在的地板 */
export function safe(W,x,z){if(W.M.safe)return W.M.safe(W,x,z);let b=[0,0],d0=1e9;for(const f of W.fl){if(f.off||f.sink)continue;const m=f.r?Math.max(.1,f.r-1.2):0;let q;if(f.r){const d=H(x-f.x,z-f.z),k=d>m?m/d:1;q=[f.x+(x-f.x)*k,f.z+(z-f.z)*k];if(f.ri&&H(q[0]-f.x,q[1]-f.z)<f.ri+1){const a=Math.atan2(x-f.x,z-f.z);q=[f.x+Math.sin(a)*(f.ri+1.2),f.z+Math.cos(a)*(f.ri+1.2)]}}else q=[cl(x,f.x-f.w/2+1,f.x+f.w/2-1),cl(z,f.z-f.d/2+1,f.z+f.d/2-1)];const d=H(q[0]-x,q[1]-z);if(d<d0){d0=d;b=q}}return b}
/* ---------- 一个人走一步 ---------- */
function stepP(W,p,dt){p.cd-=dt;p.inv-=dt;
 if(p.dead>0){p.dead-=dt;p.y-=dt*3;if(p.dead<=0){const s=W.M.back?W.M.back(W,p):safe(W,p.lx,p.lz);p.x=s[0];p.z=s[1];p.y=hAt(W,p.x,p.z)+5;if(p.y<-40)p.y=5;p.vx=p.vz=0;p.vy=-2;p.inv=2;p.gr=0;p.on=null;p.st=0;E(W,'back',{p})}p.jp=p.act=0;return}
 if(p.bb>0){/* 泡泡：慢慢飘向最近的队友 */p.bb-=dt;p.jp=p.act=0;let m=null,d0=1e9;for(const q of W.P)if(q!==p&&q.tm===p.tm&&live(q)){const d=H(q.x-p.x,q.z-p.z);if(d<d0){d0=d;m=q}}if(!m||p.bb<=0){p.bb=0;out(W,p);E(W,'pop',{p});return}const v=1.7;p.x+=(m.x-p.x)/(d0||1)*v*dt;p.z+=(m.z-p.z)/(d0||1)*v*dt;p.y+=(m.y+1.5-p.y)*Math.min(1,dt*2);if(d0<1.7&&Math.abs(m.y-p.y)<3){p.bb=0;p.inv=2.2;p.vy=2;p.gr=0;p.st=0;E(W,'saved',{p,q:m})}return}
 if(p.held){const o=p.held;p.x=o.x;p.z=o.z;p.y=o.y+1.62;p.a=o.a+1.57;p.vx=p.vz=p.vy=0;o.hT-=dt;if(p.jp||p.act){p.jp=p.act=0;o.hT-=.45;E(W,'wig',{p})}if(o.hT<=0||!live(o)){o.hold=null;p.held=null;p.inv=.8;p.vy=5;p.gr=0;p.x-=Math.sin(o.a)*.7;p.z-=Math.cos(o.a)*.7;o.st=.35;o.vy=3;o.gr=0;E(W,'free',{p,o})}return}
 if(p.act){p.act=0;use(W,p)}
 const on=p.gr?p.on:null,ice=on&&on.ice,gx=on&&on.gx||0,gz=on&&on.gz||0;let m=Math.min(1,H(p.ix,p.iz));p.air=p.gr?0:p.air+dt;
 if(p.st>0){p.st-=dt;if(p.gr){const f=Math.exp(-dt*(ice?1:2.8));p.vx*=f;p.vz*=f;p.vx-=gx*9*dt;p.vz-=gz*9*dt}if(p.st<=0){if(!p.gr)p.st=.05;else p.inv=Math.max(p.inv,p.hu?1.3:.8)}}
 else if(p.lun>0)p.lun-=dt;
 else{const sp=RUN*p.sp*(p.hold?.66:1),k=p.dv?0:1-Math.exp(-dt*(p.gr?ice?2.3:m>.1?11:15:3.4)),l=m>.05?m/H(p.ix,p.iz):0;p.vx+=(p.ix*l*sp-p.vx)*k;p.vz+=(p.iz*l*sp-p.vz)*k;if(m>.12)p.a+=wr(Math.atan2(p.ix,p.iz)-p.a)*Math.min(1,dt*13);
  if(p.gr)p.coy=.1;else p.coy=(p.coy||0)-dt;p.jb=p.jp?.13:(p.jb||0)-dt;
  if(p.jb>0&&(p.gr||p.coy>0)){p.vy=JV*(p.sp<.8?.9:1);p.gr=0;p.on=null;p.coy=p.jb=0;if(on&&on.bx){p.vx+=on.bx*.6}E(W,'jump',{p})}
  else if(p.jp&&!p.gr&&!p.dv&&p.air>.14&&!p.hold){const v=Math.max(H(p.vx,p.vz)+1.3,8.5);p.dv=1;p.lun=.3;p.hS=0;p.vx=Math.sin(p.a)*v;p.vz=Math.cos(p.a)*v;p.vy=Math.max(p.vy,1.6);p.jb=0;E(W,'dive',{p})}p.jp=0}
 let cx=0,cz=0;if(on){cx=(on.bx||0);cz=(on.bz||0);const g=H(gx,gz);if(g>.06){const k=(on.sl??9)*(1-.06/g);cx-=gx*k;cz-=gz*k}}
 p.vy-=G*dt;let nx=p.x+(p.vx+cx)*dt,nz=p.z+(p.vz+cz)*dt;
 /* 前面是比自己高的台阶：挡住 */if(p.gr||p.y>-1){const n=hAt(W,nx,nz);if(n>p.y+.62&&n<p.y+2.2&&hAt(W,nx,nz,p.y)<-90){const a=hAt(W,nx,p.z)>p.y+.62,b=hAt(W,p.x,nz)>p.y+.62;if(!a)nz=p.z;else if(!b)nx=p.x;else{nx=p.x;nz=p.z}}}
 /* 柱子、箱子 */for(const o of W.sol){if(o.off||p.y>o.y+o.h-.05||p.y<o.y-1.6)continue;if(o.r){const dx=nx-o.x,dz=nz-o.z,R=o.r+.4,q=dx*dx+dz*dz;if(q<R*R){const d=Math.sqrt(q)||.01;nx=o.x+dx/d*R;nz=o.z+dz/d*R;if(o.boing){p.vx=dx/d*9;p.vz=dz/d*9;p.vy=4;p.gr=0;p.on=null;E(W,'boing',{p,o})}else if(p.st>0){const v=p.vx*dx/d+p.vz*dz/d;if(v<0){p.vx-=v*1.5*dx/d;p.vz-=v*1.5*dz/d}}}}else{const dx=nx-o.x,dz=nz-o.z,a=o.w/2+.4-Math.abs(dx),b=o.d/2+.4-Math.abs(dz);if(a>0&&b>0){if(a<b){nx=o.x+Math.sign(dx||1)*(o.w/2+.4);if(p.st>0)p.vx*=-.5}else{nz=o.z+Math.sign(dz||1)*(o.d/2+.4);if(p.st>0)p.vz*=-.5}}}}
 /* 场地四周的围栏 */const B=W.bd;if(B){if(B.r){const d=H(nx,nz);if(d>B.r){nx*=B.r/d;nz*=B.r/d;if(p.st>0){p.vx*=-.5;p.vz*=-.5}}}else{if(nx<B.x0||nx>B.x1){nx=cl(nx,B.x0,B.x1);if(p.st>0)p.vx*=-.5}if(nz<B.z0||nz>B.z1){nz=cl(nz,B.z0,B.z1);if(p.st>0)p.vz*=-.5}}}
 p.x=nx;p.z=nz;const y0=p.y;p.y+=p.vy*dt;const f=fAt(W,nx,nz,y0+.05+(p.gr?.3:0)),h=W.h_;
 if(f&&(p.y<=h&&p.vy<=4||p.gr&&p.y-h<.5&&p.vy<=0)){if(!p.gr){const v=-p.vy;E(W,'land',{p,v});if(p.dv){p.dv=0;p.vx*=.62;p.vz*=.62}if(p.st>0&&v>5){p.vy=v*.32;p.y=h;p.gr=0}else{p.y=h;p.vy=0;p.gr=1}}else{p.y=h;p.vy=0}p.on=f;if(p.gr&&!f.sink){p.lx=p.x;p.lz=p.z}}else{p.gr=0;p.on=null}
 if(p.y<W.wy)fall(W,p)}
/* ---------- 人和人 ---------- */
function pairs(W){const P=W.P,n=P.length;for(let i=0;i<n;i++){const a=P[i];if(!live(a)||a.held)continue;for(let j=i+1;j<n;j++){const b=P[j],dx=b.x-a.x;if(dx>1.6||dx<-1.6)continue;const dz=b.z-a.z;if(dz>1.6||dz<-1.6)continue;if(!live(b)||b.held||a.rm&&b.rm)continue;const d=H(dx,dz)||.01,dy=Math.abs(a.y-b.y);if(dy>1.4)continue;
  for(let s=0;s<2;s++){const p=s?b:a,q=s?a:b,g=s?-1:1;if(p.rm||!(p.lun>0)||p.hS||d>1.55)continue;if((dx*g*Math.sin(p.a)+dz*g*Math.cos(p.a))/d<.35)continue;/* 电脑出手碰不到真人 */if(p.bot&&q.hu)continue;p.hS=1;if(same(W,p,q))continue;const v=W.M.pv||8.8;if(launch(W,q,Math.sin(p.a)*v,4.4,Math.cos(p.a)*v,p,.85)){p.lun=0;p.vx*=.2;p.vz*=.2;E(W,'hit',{p,q})}}
  if(d<.9){const u=dx/d,v=dz/d,o=(.9-d)*.5,oa=a.rm?0:b.rm?o*1.5:o,ob=b.rm?0:a.rm?o*1.5:o;a.x-=u*oa;a.z-=v*oa;b.x+=u*ob;b.z+=v*ob;
   /* 滚过去的人会把别人也带倒（被电脑推飞的不会撞倒真人） */for(let s=0;s<2;s++){const p=s?b:a,q=s?a:b;if(!p.rm&&p.st>.1&&!p.chn&&H(p.vx,p.vz)>5.8&&q.st<=0&&q.inv<=0){const by=p.last&&W.t-p.lT<3?p.last:null;if(by!==q&&!(by&&by.bot&&q.hu)&&launch(W,q,p.vx*.65,3.4,p.vz*.65,by,.6)){q.chn=1;p.chn=1;p.vx*=.6;p.vz*=.6;E(W,'chain',{p,q})}}}}}}
 for(const p of P)if(p.st<=0)p.chn=0}
/* ---------- 电脑：只是来凑热闹的，会失误、会发呆，绝不去推真人 ---------- */
export function seek(p,x,z,go=1,stop=.4){const dx=x-p.x,dz=z-p.z,d=H(dx,dz);if(d<stop){p.ix=p.iz=0;return d}const q=go*Math.min(1,d*.9+.25);p.ix=dx/d*q;p.iz=dz/d*q;return d}
const ground=(W,p,x,z)=>{const h=hAt(W,x,z,p.y+.3);return h>p.y-2.4};
/* 看着脚下走：前面没地就跳过去（want）或者转开。笨的偶尔会没看 */
export function guard(W,p,want){const m=H(p.ix,p.iz);if(!p.gr||m<.1||p.bl>0)return;const u=p.ix/m,v=p.iz/m,L=.55+H(p.vx,p.vz)*.13;if(ground(W,p,p.x+u*L,p.z+v*L))return;if(want){let far=0;for(const q of[1.8,2.6,3.4,4.2])if(ground(W,p,p.x+u*q,p.z+v*q)){far=q;break}if(far){if(!ground(W,p,p.x+u*.5,p.z+v*.5))p.jp=1;return}}
 for(const a of[.7,-.7,1.3,-1.3,2,-2]){const c=Math.cos(a),s=Math.sin(a),x=u*c-v*s,z=u*s+v*c;if(ground(W,p,p.x+x*L*1.2,p.z+z*L*1.2)){p.ix=x*m;p.iz=z*m;return}}p.ix=p.iz=0}
function brains(W,p,dt){p.ix=p.iz=0;if(!live(p))return;if(p.held){if(W.B()<dt*3)p.act=1;return}if(p.st>0)return;p.th-=dt;p.bl-=dt;p.fun-=dt;
 if(p.bk===undefined){p.bk=W.t+3+W.B()*7}if(W.t>p.bk){p.bk=W.t+4+W.B()*7;const r=W.B();if(r<(1-p.sk)*.17)p.bl=.35+W.B()*.3;else if(r>.86&&!W.M.busy)p.fun=.5+W.B()*.9}
 W.M.brain(W,p,dt);
 /* 卡在柱子旁边了：换个方向绕一下 */if(p.gr&&H(p.ix,p.iz)>.4&&H(p.wx||0,p.wz||0)<.7&&!W.M.nostk){p.stk=(p.stk||0)+dt;if(p.stk>.9){p.stk=0;p.dto=.7;p.dtu=W.B()<.5?1.4:-1.4}}else p.stk=0;if(p.dto>0){p.dto-=dt;const c=Math.cos(p.dtu),s=Math.sin(p.dtu),x=p.ix*c-p.iz*s;p.iz=p.ix*s+p.iz*c;p.ix=x}
 /* 队友变成泡泡了：过去救 */if(W.k>1&&W.M.ty==='live'&&p.sk>.3)for(const q of W.P)if(q!==p&&q.tm===p.tm&&q.bb>0&&H(q.x-p.x,q.z-p.z)<9)seek(p,q.x,q.z);
 if(p.fun>0&&p.gr){p.ix*=.15;p.iz*=.15}/* 新手那几场，电脑也跑慢一点 */p.sp=(p.sp0||1)*(.9+.1*p.sk)*(1-.06*(1-cl(W.lv,0,1)));
 /* 电脑之间偶尔推一下，永远不推真人 */if(p.cd<=0&&!p.hold&&W.t>5&&W.B()<dt*.009){const q=near(W,p,1.6);if(q&&!q.hu&&!same(W,p,q)&&q.inv<=0){p.a=Math.atan2(q.x-p.x,q.z-p.z);p.act=1}}
 if(p.hold&&p.hT<1.4)p.act=1}
/* ---------- 每一步 ---------- */
export const alive=W=>{const s=new Set();for(const p of W.P)if(!p.out&&!(p.bb>0))s.add(p.tm);return s};
export function step(W,dt){if(W.res)return;W.t+=dt;const M=W.M;M.step(W,dt);
 for(const p of W.P){if(p.out||p.ok){if(p.ok&&!p.rm&&M.okstep)M.okstep(W,p,dt);continue}if(p.rm){W.net.move(W,p,dt);continue}if(p.bot)brains(W,p,dt);else{p.sp=p.sp0||1;if(p.auto&&live(p))p.auto(W,p,dt)}stepP(W,p,dt)}
 pairs(W);if(M.after)M.after(W,dt);
 /* 真的走了多快（被人挤、被球顶住都算进去）：送给别的手机看 */for(const p of W.P){if(!p.rm&&p.px!==undefined){const u=(p.x-p.px)/dt,v=(p.z-p.pz)/dt,k=u*u+v*v>400?0:p.st>0?1:Math.min(1,dt*20);p.wx=(p.wx||0)+(u-(p.wx||0))*k;p.wz=(p.wz||0)+(v-(p.wz||0))*k}p.px=p.x;p.pz=p.z}
 if(W.auth)judge(W)}
/* 够了没：生存的看剩几队，抢东西的看几队过关。超过保底时间也收 */
export function judge(W){if(W.res||W.demo)return;const M=W.M;let e;if(M.ty==='live')e=alive(W).size<=W.need;else{const n=tOk(W).length,left=new Set(W.P.filter(p=>!p.out).map(p=>p.tm)).size;e=n>=W.need||left<=W.need&&n>=left}if(!e&&W.t<=W.max){W.jt=0;return}/* 真人一起玩：等半秒多，让别的手机刚刚发生的事也送到，再照时间排 */if(W.net&&W.net.hu>1){W.jt=W.jt||W.t;if(W.t-W.jt<.7)return}finish(W)}
/* 过关的队：全队的份都到了才算 */
export function tOk(W){const m=new Map();for(const[i,t]of W.oks){const p=W.by[i];if(!p)continue;const q=m.get(p.tm)||m.set(p.tm,{n:0,t:0}).get(p.tm);q.n++;q.t=Math.max(q.t,t)}const L=[];for(const[tm,q]of m)if(W.M.solo1||q.n>=Math.min(W.P.filter(p=>p.tm===tm&&!p.out).length,W.M.race&&W.k>2?W.k-1:9))L.push([tm,q.t]);return L.sort((a,b)=>a[1]-b[1]).map(a=>a[0])}
/* 名次：res={pass:[过关的队], rank:[这一轮从好到坏的每个人]}。时间到了还分不出来：剩的人多、命多的先过，再一样就抽签 */
export function finish(W){const T={},R=rng(W.seed+7);for(const p of W.P){const t=T[p.tm]=T[p.tm]||{tm:p.tm,a:0,o:0,s:0,k:0,l:0,r:R(),P:[]};t.P.push(p);if(!p.out&&!(p.bb>0)){t.a++;t.l+=p.lf}t.o=Math.max(t.o,p.out||0);t.s+=W.M.score?W.M.score(W,p):0;t.k=Math.max(t.k,p.ok||0)}const ok=tOk(W),L=Object.values(T);L.sort((a,b)=>{const x=ok.indexOf(a.tm),y=ok.indexOf(b.tm);if(x>=0||y>=0)return(x<0?99:x)-(y<0?99:y);return(b.a>0)-(a.a>0)||(a.a>0?b.s-a.s:b.o-a.o)||b.s-a.s||b.a-a.a||b.l-a.l||a.r-b.r});
 const rank=[];for(const t of L){t.P.sort((a,b)=>(!a.out?0:1)-(!b.out?0:1)||(a.ok||1e9)-(b.ok||1e9)||(b.out||0)-(a.out||0)||(W.M.score?W.M.score(W,b)-W.M.score(W,a):0)||a.i-b.i);for(const p of t.P)rank.push(p.i)}
 W.res={pass:L.slice(0,W.need).map(t=>t.tm),rank};E0(W,'end',{})}
const E0=(W,k,o)=>W.ev.push({k,...o});
