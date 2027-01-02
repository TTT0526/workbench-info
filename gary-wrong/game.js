/* ---------- 规则和导演 ----------
   平常：自由走动，捡东西。开始做事：特写，照排好的戏演；戏怎么走由身上带什么决定（看 tasks/）。
   所有会动的东西都是数字（P 姿势、W 世界、I 东西、C 镜头），录下来就能倒带。 */
import * as T from 'three';
import {PI,H2,cl,mix,sm,E,ap,rnd,sg,kf} from './kit.js';
import {BASE,KEYS} from './gary.js';
import * as A from './anim.js';
import {F,W0} from './world.js';
export const DEAD={lid:.5,ba:.14,bh:-.1,mu:-.12,ms:-.25},SHOCK={lid:-.1,eye:1.42,ps:.42,mo:1,mw:1.12,tooth:1,bh:1.3,ba:-.5,mu:.8};
export const P_=o=>({...BASE,...DEAD,...o});
const L0=.64,DU=.6;
export const wrap=a=>{while(a>PI)a-=2*PI;while(a<-PI)a+=2*PI;return a};
/* 走路：肚子在前面，肩膀垂着，一步一步拖 */
export function walk(ph,v,h={}){const L=L0*mix(.7,1.18,cl(v/2.6)),mv=cl(v/.3),run=sm((v-1.7)/1),a=A.foot(ph,L*mv,mix(DU,.5,run),mix(.07,.15,run)*mv),b=A.foot(ph+.5,L*mv,mix(DU,.5,run),mix(.07,.15,run)*mv),s=Math.sin(ph*PI*2),c2=Math.cos(ph*PI*4),q=P_({});q.fy=a[0];q.fz=a[1]+.02;q.fp=a[2]*mv;q.gy=b[0];q.gz=b[1]+.02;q.gp=b[2]*mv;q.fx=q.gx=.12;q.ft=.2;q.side=-s*.02*mv;q.hip=-.012+c2*-.016*mv;q.lean=mix(-.05,.12,run);q.hp=.06+c2*.025*mv-run*.08;q.hr=-s*.045*mv;q.twist=s*.07*mv;q.bz2=0;
 q.ax=.37;q.bx=.37;q.ay=.50+Math.abs(s)*.02+run*.16;q.by=.50+Math.abs(s)*.02+run*.16;q.az=.05-s*mix(.2,.3,run)*mv;q.bz=.05+s*mix(.2,.3,run)*mv;q.ao=q.bo=mix(1,.2,run);if(h.r){q.bx=.38;q.by=.53+c2*.012*mv;q.bz=.1+s*.05*mv;q.bo=.12}if(h.l){q.ax=.3;q.ay=.98+c2*.01*mv;q.az=.47;q.ao=.05;q.aw=0}return q}
export class Game{
 constructor(o){Object.assign(this,o);this.P={...BASE};this.W=this.H.W;this.C={x:0,y:2.3,z:0,w:6,yaw:0,pit:.1,sh:0,k:4};this.cam={...this.C};this.o=P_({});this.k=14;this.t=0;this.ph=0;this.v=0;this.inp={x:0,y:0,on:0};this.tw=[];this.gen=null;this.mode='title';this.hand=null;this.left=null;this.spoon=1;this.tries=0;this.seen=new Set();this.xr=0;this.stop=0;this.slow=1;this.rec=null;this.fl=0;this.its={};for(const[id,q]of Object.entries(this.task.items))this.its[id]={id,...q.home,rx:q.home.rx||0,ry:q.home.ry||0,rz:q.home.rz||0,st:'home',tilt:0,vis:1,vx:0,vy:0,vz:0,wr:0,burn:0,op:0,up:0,sw:0};this.its.spoon={id:'spoon',x:0,y:0,z:0,rx:0,ry:0,rz:0,st:'pocket',tilt:0,vis:1,vx:0,vy:0,vz:0,wr:0};this.home();}
 home(){Object.assign(this.P,{x:.15,y:0,z:1.5,yaw:.15})}
 /* ===== 工具 ===== */
 to(o,k,v,d,e='io'){this.tw=this.tw.filter(q=>!(q.o===o&&q.k===k));this.tw.push({o,k,a:o[k],b:v,t:0,d,e})}
 tos(o,m,d,e){for(const k in m)this.to(o,k,m[k],d,e)}
 snd(n,o={}){this.sound&&this.sound(n,{x:(this.P.x-this.C.x)*1.6,...o})}
 say(n,o={}){this.snd('@'+n,{v:.9,...o})}
 shot(o,k=5){Object.assign(this.C,o);this.C.k=k}
 cut(o){Object.assign(this.C,o);Object.assign(this.cam,o)}
 shake(v){this.cam.sh=Math.max(this.cam.sh||0,v)}
 word(s,x,y,z,o){/* 字不要跑出画面 */const C=this.C,n=[...s].length,m=Math.max(0,C.w*.42-(o&&o.h||.5)*(.305*n+.22));x=cl(x,C.x-m,C.x+m);this.fx.word(s,x,y,{z,...o})}
 *hold(d,f,k=14){let t=0;while(t<d){t+=yield;this.o=f(t,cl(t/d),this.dt);this.k=k}}
 *wait(d){let t=0;while(t<d)t+=yield}
 *walkTo(x,z,{v=1.5,yaw=null,o={},near=.03}={}){let T=0;for(;;){const dt=yield,P=this.P,dx=x-P.x,dz=z-P.z,d=Math.hypot(dx,dz);T+=dt;if(d<near||T>7)break;const sp=Math.min(v,Math.max(.35,d*4));this.v=ap(this.v,sp,10,dt);const m=Math.min(d,this.v*dt);P.x+=dx/d*m;P.z+=dz/d*m;P.yaw+=wrap(Math.atan2(dx,dz)-P.yaw)*(1-Math.exp(-9*dt));this.stepPh(dt);this.ground(dt);this.o={...walk(this.ph,this.v,this.holds()),...o};this.k=20}this.v=0;if(yaw!=null){let t=0;while(t<.28){const dt=yield;t+=dt;this.P.yaw+=wrap(yaw-this.P.yaw)*(1-Math.exp(-13*dt));this.ph+=dt*.9;this.o={...walk(this.ph,.4,this.holds()),...o}}}}
 stepPh(dt){const L=L0*mix(.7,1.18,cl(this.v/2.6)),r=this.v*mix(DU,.5,sm((this.v-1.7)/1))/L,a=Math.floor(this.ph*2);this.ph+=r*dt;if(Math.floor(this.ph*2)!==a&&this.v>.3){this.snd('step',{v:.16+this.v*.06});if(this.v>2.1)this.fx.puff(this.P.x,.03,2,{z:this.P.z,v:.5,s:.55,c:0xd9e8b0})}}
 holds(){return{r:this.hand,l:this.left}}
 gy(x,z){const ax=Math.abs(x);return ax<.95&&z<-.63?.28:ax<1.15&&z<-.25?.13:0}
 ground(dt){const g=this.gy(this.P.x,this.P.z);this.P.y=ap(this.P.y,g,18,dt)}
 fall(it,o={}){Object.assign(it,{st:'free',vx:0,vy:0,vz:0,wr:rnd(-6,6)},o)}
 /* ===== 每一步 ===== */
 step(dt){if(this.stop>0){this.stop-=dt;dt*=.02}dt*=this.slow;this.dt=dt;this.t+=dt;for(const q of this.tw){q.t+=dt;const u=cl(q.t/q.d);q.o[q.k]=mix(q.a,q.b,(E[q.e]||sm)(u))}this.tw=this.tw.filter(q=>q.t<q.d);
  if(this.mode==='rewind')return this.rewinding(dt);
  if(this.gen){const r=this.gen.next(dt);if(r.done)this.gen=null}else if(this.mode==='walk')this.free(dt);
  {const P=this.P,o=this.o;this.o={...o,yaw:P.yaw,pit:P.pit,roll:P.roll,sx:P.sx,sy:P.sy,sz:P.sz,vis:P.vis}}A.blend(this.P,this.o,dt,this.k);for(const it of Object.values(this.its))this.item(it,dt);this.ambient(dt);this.fx.step(dt);
  const c=this.cam,C=this.C,e=1-Math.exp(-C.k*dt);for(const k of['x','y','z','w','yaw','pit'])c[k]+=(C[k]-c[k])*e;c.sh*=Math.exp(-7*dt);this.fl*=Math.exp(-9*dt);
  if(this.rec){this.rt=(this.rt||0)+dt;if(this.rt>1/30){this.rt=0;this.snap()}}}
 item(it,dt){if(it.st!=='free')return;it.vy-=13*dt;it.x+=it.vx*dt;it.y+=it.vy*dt;it.z+=it.vz*dt;it.rx+=it.wr*dt;it.rz+=it.wr*.35*dt;const b=it.fl??.13;if(it.y<b){it.y=b;if(Math.abs(it.vy)>1){this.snd(it.hit||'tok',{v:Math.min(.7,Math.abs(it.vy)*.12)});it.vy*=-.38;it.vx*=.6;it.vz*=.6;it.wr*=-.5}else{it.vy=0;it.vx*=.8;it.vz*=.8;const t=it.rest??H2;it.rx=ap(it.rx,Math.round((it.rx-t)/PI)*PI+t,14,dt);it.rz=ap(it.rz,0,10,dt);it.wr=0}}}
 ambient(dt){const W=this.W,P=this.P,t=this.t;/* 房子的眼睛会跟着他；乌云老是跟在后面 */const kx=cl((P.x)/3.2,-1,1),ky=-cl((P.z+1)/6,.1,.9);W.eyeX=ap(W.eyeX,kx,5,dt);W.eyeY=ap(W.eyeY,ky,5,dt);const bl=t%4.7<.13;W.lidH=ap(W.lidH,bl?1:this.hl??.46,bl?40:14,dt);if(this.mode==='walk'){W.cloudX=ap(W.cloudX,P.x*.8-1.15,.9,dt);W.cloudZ=ap(W.cloudZ,P.z-1.3,.9,dt);W.cloudY=ap(W.cloudY,3.5,2,dt);W.cloudS=ap(W.cloudS,.85,2,dt)}
  if(this.spoon&&this.mode==='walk'&&t-(this.gt||0)>2.6&&this.its.spoon.st==='pocket'){this.gt=t;this.glint=.5}this.glint=Math.max(0,(this.glint||0)-dt)}
 /* ===== 自由走动 ===== */
 free(dt){const I=this.inp,P=this.P,m=Math.hypot(I.x,I.y),go=I.on&&m>.14,tv=go?mix(.8,2.75,sm((m-.14)/.86)):0;this.v=ap(this.v,tv,tv>this.v?7:13,dt);if(go)this.dir=Math.atan2(I.x,I.y);if(this.v>.06){const y=this.dir??P.yaw;P.yaw+=wrap(y-P.yaw)*(1-Math.exp(-10*dt));const nx=P.x+Math.sin(P.yaw)*this.v*dt,nz=P.z+Math.cos(P.yaw)*this.v*dt;const ox=P.x,oz=P.z;[P.x,P.z]=this.solid(nx,nz);this.v=Math.min(this.v,Math.hypot(P.x-ox,P.z-oz)/Math.max(dt,.001)+.35)}this.stepPh(dt);this.ground(dt);this.idle=this.v<.1?(this.idle||0)+dt:0;
  const w=walk(this.ph,this.v,this.holds());if(this.idle>.05){const q=this.stand(this.idle);this.o=q;this.k=9}else{this.o=w;this.k=18}
  const rk=this.its.rake;if(rk&&rk.st==='home'&&Math.hypot(P.x-rk.x-.0,P.z-rk.z)<.34&&this.v>.5)this.gen=this.task.rake.play(this);
  /* 镜头跟着走 */this.shot({x:P.x*.72,y:1.45,z:P.z*.9-.1,w:this.fw(3.7),yaw:P.x*.03,pit:.2},3.2);this.near=this.actions()[0]||null}
 fw(w){return Math.max(w,w*1.15*this.asp/.46*.5)}
 stand(t){const b=Math.sin(t*1.9),q=P_({hip:-.012+b*.006,hr:Math.sin(t*.7)*.03,hp:.05+b*.01,ax:.37,ay:.49+b*.005,az:.03,bx:.37,by:.49+b*.005,bz:.03,lid:t%3.9<.12?1:.5});if(this.hand){q.by=.53;q.bz=.1;q.bo=.12}if(this.left){q.ax=.3;q.ay=.98;q.az=.47;q.ao=.05}/* 站久了：叹气、看手表的样子都没有，就是没盼头 */const u=t%9;if(u>5&&u<7.4){const s=sm((u-5)/.5)*(1-sm((u-6.9)/.5));q.hip-=.035*s;q.hp+=.2*s;q.lid=mix(q.lid,.8,s);q.lean=.06*s;if(!this._s&&u>5.3){this._s=1;this.say('sigh',{v:.5})}}else this._s=0;const near=this.near;if(near){const d=wrap(Math.atan2(near.x-this.P.x,near.z-this.P.z)-this.P.yaw);q.hy=cl(d,-.8,.8)*.7;q.px=cl(d*1.2,-1,1)}return q}
 solid(x,z){const O=this.task.solid;for(const[a,b,r]of O){const d=Math.hypot(x-a,z-b),R=r+.24;if(d<R){const k=R/(d||1);x=a+(x-a)*k;z=b+(z-b)*k}}x=cl(x,-4.1,4.1);z=cl(z,-.02,8.6);return[x,z]}
 /* 现在能做什么：离得最近的排前面 */
 actions(){if(this.mode!=='walk'||this.gen)return[];const P=this.P,L=[];for(const[id,q]of Object.entries(this.task.items)){const it=this.its[id];if(it.st==='home'&&q.name)L.push({id,x:it.x,y:q.py??.9,z:it.z,t:q.take||'拿'+q.name,r:q.r||1.05,f:()=>this.take(id)})}L.push({id:'do',x:F.x,y:1.05,z:F.z,t:this.task.verb,big:1,r:1.35,f:()=>this.start()});for(const a of L)a.d=Math.hypot(P.x-a.x,P.z-a.z);return L.filter(a=>a.d<a.r).sort((a,b)=>a.d/a.r-b.d/b.r)}
 take(id){const q=this.task.items[id],it=this.its[id],s=this;if(this.gen)return;this.gen=(function*(){const P=s.P,y=Math.atan2(it.x-P.x,it.z-P.z);yield*s.hold(.16,()=>{P.yaw+=wrap(y-P.yaw)*.3;return s.stand(0)});const L=q.left,h=cl((it.y-.55)*.8,0,.4);yield*s.hold(.3,(t,u)=>{P.yaw+=wrap(y-P.yaw)*.3;return P_({lean:.55-h,hip:-.17+h*.3,hp:-.2,[L?'ax':'bx']:.16,[L?'ay':'by']:.36+h,[L?'az':'bz']:.52,[L?'ao':'bo']:1,lid:.55})},15);const old=L?s.left:s.hand;if(old)s.put(old);it.st=L?'left':'hand';it.tilt=0;if(L)s.left=id;else s.hand=id;s.snd(q.snd||'rig',{v:.7});if(q.op)s.to(it,'op',1,.25,'back');if(id==='duck')s.say('hmph',{v:.7});yield*s.hold(.26,(t,u)=>({...s.stand(0),hp:.2,lid:.55}),12);s.emit('take',id)})()}
 put(id){const it=this.its[id],q=this.task.items[id];Object.assign(it,{...q.home,rx:q.home.rx||0,ry:q.home.ry||0,rz:q.home.rz||0,st:'home',tilt:0,burn:0,up:0,sw:0,open:0,loose:null});if(q.op)it.op=0;if(this.hand===id)this.hand=null;if(this.left===id)this.left=null}
 dropLeft(){if(this.left&&!this.gen)this.put(this.left)}
 toss(){/* 把口袋里的汤匙拿出来丢掉 */if(!this.spoon||this.gen||this.mode!=='walk')return;const s=this,it=this.its.spoon;this.gen=(function*(){yield*s.hold(.3,(t,u)=>({...s.stand(0),ax:.2,ay:.52,az:-.34,ao:.1,hy:.5,px:.8}),13);it.st='fist';s.snd('rig');yield*s.hold(.55,(t,u)=>({...s.stand(0),ax:.14,ay:1.02,az:.42,ao:.05,hp:.1,py:-.1,bs:.6}),12);s.say('hum',{v:.7});yield*s.hold(.14,()=>({...s.stand(0),ax:.3,ay:1.5,az:-.1,ao:.3}),24);it.st='free';it.fl=-9;const b=s.P.yaw;Object.assign(it,{vx:-Math.sin(b)*3.4-1.5,vy:5.6,vz:-Math.cos(b)*3.4-4,wr:16});s.spoon=0;s.snd('whip');yield*s.hold(.75,t=>s.stand(0),12);s.snd('tok',{v:.6});it.vis=0;s.fx.word&&0;yield*s.hold(.5,t=>({...s.stand(0),hy:-.3,px:-.6,bs:.5}),12);s.emit('toss')})()}
 /* ===== 开始做事 ===== */
 start(){if(this.gen||this.mode!=='walk')return;const s=this,T=this.task;if(!this.hand){this.gen=(function*(){const y=Math.atan2(F.x-s.P.x,F.z-s.P.z);s.say('hum');yield*s.hold(1.1,(t)=>{s.P.yaw+=wrap(y-s.P.yaw)*.15;return{...s.stand(0),ax:.5,bx:.5,ay:.72,by:.72,az:.22,bz:.22,ao:1.3,bo:1.3,ar:-1.1,br:-1.1,hr:Math.sin(t*9)*.1,bs:.4}},12);s.emit('empty')})();return}
  this.mode='task';this.tries++;this.rec=[];this.rt=1;this.keep={spoon:this.spoon,hand:this.hand,left:this.left,P:{...this.P}};const id=T.rule(this);this.out=id;this.emit('start',id);this.gen=(function*(){yield*T.approach(s);yield*T.outcomes[id].play(s,T.outcomes[id]);s.done(id)})()}
 done(id){const win=id===this.task.answer;if(!win)this.seen.add(id);this.mode='card';this.emit('done',id)}
 /* ===== 倒带 ===== */
 snap(){const s=this,its={};for(const k in s.its)its[k]={...s.its[k]};s.rec.push({P:{...s.P},W:{...s.W},C:{...s.cam},its,xr:s.xr});if(s.rec.length>900)s.rec.shift()}
 rewind(){if(this.mode!=='card')return;this.mode='rewind';this.rT=0;this.tw.length=0;this.fx.clear();this.gen=null;this.emit('rewind')}
 rewinding(dt){const R=this.rec,D=.95;this.rT+=dt;const u=cl(this.rT/D),i=Math.round((1-sm(u))*(R.length-1)),f=R[i];Object.assign(this.P,f.P);Object.assign(this.W,f.W);Object.assign(this.cam,f.C);this.xr=f.xr;for(const k in f.its)Object.assign(this.its[k],f.its[k]);this.fl=0;if(u>=1)this.reset()}
 reset(){const K=this.keep;this.rec=null;this.mode='walk';this.xr=0;this.slow=1;this.hl=.46;const sp=this.its.spoon;Object.assign(this.W,W0,{cloudX:this.W.cloudX,cloudY:3.5,cloudZ:this.W.cloudZ,cloudS:.85});for(const id in this.task.items)this.put(id);this.hand=this.left=null;if(K){this.spoon=K.spoon;if(this.spoon)Object.assign(sp,{st:'pocket',vis:1});for(const k of['hand','left'])if(K[k]){this[k]=K[k];this.its[K[k]].st=k;if(this.task.items[K[k]].op)this.its[K[k]].op=1}Object.assign(this.P,{...BASE,...DEAD},{x:.25,y:0,z:F.z+1.1,yaw:.3})}else Object.assign(this.P,{...BASE,...DEAD},{x:.25,y:0,z:1.5,yaw:.2});this.v=0;this.C.k=6;this.emit('ready')}
}
