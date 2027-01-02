import {PI,H2,cl,mix,sm,E,kf,ap,rnd,sg,mat,noise,fuse,M4,rbox,sph,worm} from '../kit.js';
import * as T from 'three';
import {BASE} from '../gary.js';
import * as A from '../anim.js';
import {FH,L,R,PZ,LX,HOLE,SP} from '../house.js';
import {sweep,sweep2,pluck,lpn,bpn,whistle2,M,X} from '../snd.js';
const P_=o=>({...BASE,...o});
/* ---------- 道具：摇过的汽水 ----------
   一开冰箱就喷，一路把他喷到对面墙上贴住。 */
export default {id:'soda',name:'摇过的汽水',W:{rigFridge:0},
 icon:'<svg viewBox="0 0 24 24"><path d="M9.7 2.8h4.6v3.4c0 2 2.5 2.6 2.5 5.6v7.4c0 1.3-.8 2-2 2H9.200c-1.200 0-2-.7-2-2v-7.400c0-3 2.500-3.600 2.500-5.600z" fill="#a33420" stroke="#3b2316" stroke-width="1.8" stroke-linejoin="round"/><path d="M7.200 13h9.600v4H7.200z" fill="#fff3da"/></svg>',
 spot:{up:false,x:SP.fridge,d:-1,hi:.6},dot:[-2.28,2.55],use:'fridge',
 armed:S=>S.W.rigFridge>0,free:S=>!S.W.rigFridge&&S.W.bottle<.5&&S.h.busy!=='fridge',
 place(S){S.W.rigFridge=1;return[-2.3,1.2]},
 apply(H,w,t){H.bot.rotation.z=w.rigFridge*Math.sin(t*38)*.14*(w.bottle<.5?1:0)},
 tick(S){S.W.shake=S.W.rigFridge?.35+.3*Math.max(0,Math.sin(S.t*2.3)):0},
 /* 什么时候中招：开冰箱 */on:'open',
 play:function*(hot){/* 摇过的汽水：喷到他一路倒退，贴到墙上 */const h=this.h,P=h.P,W=this.W;h.st='gag';h.calm=0;h.busy=null;const red=hot?1:0;h.dir=-1;yield*this.hold(.5,(t,u)=>{W.bottle=0;return P_({yaw:-1.5,hu:.06,lean:.22,lid:0,eye:1.1,bh:.5,ax:.25,bx:.25,ay:.55,by:.55,az:-.1,bz:-.1,ba:.2,bs:.5,red:red*(1-u*.2),mo:.15})});
  W.rigFridge=0;W.bottle=1;this.sound('geyser',{v:1});this.hit('滋——',P.x+.7,P.y+2.15,{c:'#8fe3ff',h:1.15,stop:.05,slow:.1,shk:.5});const foam=(n,X)=>{for(let i=0;i<n;i++)this.fx.add('foam',-2.25,1.25+rnd(-.1,.1),.05+rnd(.2),{vx:rnd(5.5,8.5),vy:rnd(-.5,1),vz:rnd(0,.8),d:1.4,g:-2.5,s0:.06,s1:rnd(.1,.2),s2:.05,L:rnd(.3,.6)*X,c:Math.random()<.3?0xffe9c8:0xffffff})};
  yield*this.hold(.45,(t,u)=>{foam(3,.6);P.x+=.0025;return P_({yaw:-.75,lean:-.18-.25*u,hp:-.3,lid:1,puff:.8+.5*Math.sin(t*50),mo:.5+.3*Math.sin(t*44),tooth:1,mw:1.3,mu:.9+.2*Math.sin(t*60),ax:.5,bx:.5,ay:1.1+Math.sin(t*40)*.1,by:1.1-Math.sin(t*40)*.1,hatR:.5*u,red:red*(1-u),hr:Math.sin(t*50)*.05})},24);
  const x0=P.x,x1=R-.3,D=.62;this.sound('slide',{v:.9});yield*this.hold(D,(t,u)=>{foam(3,1+u*1.4);P.x=mix(x0,x1,E.in(u)*.55+u*.45);P.y=sm((u-.3)/.7)*.55;return P_({yaw:-.7,roll:-.5*u,lean:-.35,lid:.9,puff:1,mo:.7,tooth:1,mu:1,ax:.5,bx:.5,ay:1.25,by:1.1,az:.3,bz:.35,fz:.3,gz:.36,fy:.1,gy:.18,fp:.8,gp:.8,hatR:.4})},24);
  this.sound('splat',{v:1});this.hit('啪！',P.x-.95,2.35,{h:1.35,shk:1,slow:.3,ovx:-1.6});this.fx.puff(R-.2,1.2,12,{wy:1.4,wx:.7});P.sx=.3;P.sy=1.2;
  yield*this.hold(.72,(t)=>{P.x=R-.17;P.y=.55;return P_({yaw:-.25,sx:.34+Math.sin(t*34)*.02*Math.exp(-t*4),sy:1.18,sz:1.1,ax:.56,bx:.56,ay:1.2,by:1.15,lid:0,eye:1.2,ps:.5,px:Math.sin(t*8)*.5,mo:.2,fx:.24,gx:.24,roll:0})},40);this.sound('peel',{v:.6});
  yield*this.hold(.6,(t,u)=>{P.y=.55*(1-E.in(u));P.x=mix(R-.17,R-.42,u);return P_({yaw:-.3,sx:mix(.34,.7,u),sy:mix(1.18,1.02,u),roll:.14*u,ax:.54,bx:.54,ay:1.2-.4*u,by:1.1-.4*u,lid:.3,ps:.6,fx:.22,gx:.22})},24);P.y=0;this.land(.4);this.sound('thud',{v:.7});W.door=Math.max(W.door,.99);yield*this.hold(.3,(t,u)=>{W.door=1-u;return this.flat(.7)},24);W.door=0;this.sound('shut',{v:.5});P.x=Math.min(P.x,2.7);this.sound('dizzy',{v:.5});yield*this.hold(1,t=>{this.orbit(t);return A.dizzy(t)});W.bottle=0;yield*this.after()},
 sounds:{geyser:[1.35,(a,n,r)=>{bpn(a,r,1.35,t=>2300+900*Math.sin(t*31)+1500*X(t,8),.55,t=>.55*Math.min(1,t*30)*Math.min(1,(1.35-t)*3));lpn(a,r,1.35,t=>500,t=>2.4*Math.min(1,t*20)*Math.min(1,(1.35-t)*3));sweep(a,r,.14,t=>240+900*t/.14,t=>.9*X(t,16))}],
  peel:[.5,(a,n,r)=>{let p=0;for(let i=0;i<n;i++){const t=i/r;p+=(60+190*t)/r;const q=p%1;a[i]+=(q<.3?rnd(-1,1)*(1-q/.3):0)*.4*Math.sin(t/.5*PI)}}]}};
