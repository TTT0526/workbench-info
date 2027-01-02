import {PI,H2,cl,mix,sm,E,kf,ap,rnd,sg,mat,noise,fuse,M4,rbox,sph,worm} from '../kit.js';
import * as T from 'three';
import {BASE} from '../gary.js';
import * as A from '../anim.js';
import {FH,L,R,PZ,LX,HOLE,SP} from '../house.js';
import {sweep,sweep2,pluck,lpn,bpn,whistle2,M,X} from '../snd.js';
const P_=o=>({...BASE,...o});
/* ---------- 道具：肥皂 ----------
   踩到就原地狂跑、躺平滑走，掉进梯子口；往左滑就撞到橘子箱。 */
export default {id:'soap',name:'肥皂',W:{soapV:0,soapX:SP.soap,soapY:FH,soapR:0},
 icon:'<svg viewBox="0 0 24 24"><rect x="3.5" y="11" width="17" height="9" rx="4.2" fill="#f27ba3" stroke="#3b2316" stroke-width="1.8"/><circle cx="8" cy="6.5" r="2.4" fill="#fff" stroke="#3b2316" stroke-width="1.5"/><circle cx="14.5" cy="5" r="1.7" fill="#fff" stroke="#3b2316" stroke-width="1.5"/></svg>',
 spot:{up:true,x:SP.soap-.12,d:1},dot:[SP.soap+.05,FH+.62],
 armed:S=>S.W.soapV>0&&!S.soapGo,free:S=>!S.W.soapV,
 place(S){const W=S.W;W.soapV=1;W.soapX=SP.soap+.15;W.soapY=FH+.5;W.soapR=.6;S.soapVy=0;return[SP.soap+.15,FH+.15]},
 build(H,me,gr){const M=H.M;H.soap=gr(SP.soap,FH,PZ);me(rbox(.34,.12,.22,.055),mat(0xf58fb0,{r:.18,env:1.2}),0,.06,0,H.soap);me(new T.CircleGeometry(.36,24),new T.MeshStandardMaterial({color:0xffe3ee,roughness:.05,transparent:true,opacity:.5}),0,.045,0,H.soap,0).rotation.x=-H2;for(const[x,z,r]of[[.2,.08,.045],[-.2,.1,.035],[.1,-.13,.03]])me(sph(r,10,8),M.white,x,.05,z,H.soap,0);},
 apply(H,w){H.soap.visible=w.soapV>.5;H.soap.position.set(w.soapX,w.soapY,PZ+.02);H.soap.rotation.z=w.soapR},
 tick(S,dt){const W=S.W;if(W.soapV&&W.soapY>FH&&!S.soapGo){S.soapVy-=14*dt;W.soapY+=S.soapVy*dt;W.soapR*=Math.exp(-6*dt);if(W.soapY<FH){W.soapY=FH;S.sound('tok',{v:.3})}}if(S.soapGo){W.soapX+=S.soapGo*dt;W.soapR+=dt*12;S.soapVy-=12*dt;W.soapY+=S.soapVy*dt;if(W.soapY<(W.soapX>HOLE?-1:FH)||W.soapX>R){W.soapV=0;S.soapGo=0}}},
 /* 什么时候中招：走路踩到 */on:'step',at:S=>S.h.P.y>FH-.1&&Math.abs(S.h.P.x-S.W.soapX)<.14,
 play:function*(d){/* 踩到肥皂：原地狂跑 → 躺平滑走 → 掉进梯子口，在半空停一下看镜头 */const h=this.h,P=h.P,W=this.W;h.st='gag';h.calm=0;h.dir=d;h.busy=null;P.y=FH;const x0=P.x;this.soapGo=-d*2.6+ (d>0?0:0);this.soapVy=2.4;this.sound('squeak',{v:.8});this.hit('滑——',P.x-.2*d,P.y+2.15,{c:'#ff9ecb',h:.9,stop:.03,slow:.05,shk:.15});
  yield*this.hold(.62,(t,u)=>{P.x=x0+d*(.28*u+Math.sin(t*21)*.05);const q=A.loco('panic',t*5.2,3.4,d);return{...q,red:0,yaw:d*.85,roll:Math.sin(t*15)*.24*(.5+u),lean:-.25*u,mo:.7,mu:.3}},26);
  this.sound('slide',{v:.8});const X=d>0?LX-.03:-.42,xa=P.x,T=Math.abs(X-xa)/4.1,Y=FH-.34;yield*this.hold(Math.max(.28,T),(t,u)=>{P.x=mix(xa,X,d>0?u:E.out(u));P.y=Y+Math.sin(cl(t/.22)*PI)*.3;if(Math.random()<.5)this.fx.add('foam',P.x-d*.5,FH+.07,.3+rnd(-.2,.2),{vx:-d*rnd(.3,1),vy:rnd(.3,1.2),s0:.03,s1:rnd(.05,.1),L:.5,c:0xffffff});return P_({yaw:d*.55,roll:d*H2*sm(t/.16),ax:.5,bx:.5,ay:1.2,by:1.2,lid:0,eye:1.2,ps:.5,mo:.8,ba:-.6,bh:.7,fz:.22,gz:.16,fy:.05,gy:.12,fp:.5,gp:.5,hat:.05})},24);
  if(d<0){/* 往左滑：撞到橘子箱 */this.sound('thud',{v:.9});this.shk=.6;this.fx.puff(P.x-.3,FH+.4,7);this.fx.word('咚！',P.x-.1,FH+1.9);for(let i=0;i<2;i++){const o=this.os.filter(o=>o.s==='crate').pop();if(o){o.s='loose';o.age=0;o.z=.3;o.vx=rnd(.5,2);o.vy=rnd(3,4.5)}}P.y=FH;yield*this.hold(.2,()=>this.flat(.75),30);yield*this.sitDown(.9);yield*this.after();return}
  /* 半空停住：不看下面，只看镜头 */this.sound('tick',{v:.5});yield*this.hold(.72,(t,u)=>{P.y=Y+.14+Math.sin(t*9)*.012;P.x=LX;return P_({yaw:.05,roll:H2*(1-sm(t/.28)),ax:.44,bx:.44,ay:mix(1,.58,sm(t/.3)),by:mix(1,.58,sm(t/.3)),lid:t>.4&&t<.5?1:.34,ba:t>.5?-.7:.1,bh:t>.5?.6:0,hp:0,fy:.02,gy:.02})},26);P.y=FH-.1;
  this.sound('whoop',{v:.9});const yb=P.y;yield*this.hold(.46,(t,u)=>{P.y=mix(yb,0,E.in(u));return P_({yaw:.1,sy:1.2,sx:.88,sz:.88,ax:.34,bx:.34,ay:1.5,by:1.5,lid:-.1,eye:1.3,ps:.45,mo:1,bh:1,ba:-.7,hat:.28*u,fy:.05,gy:.1,fp:-.6,gp:-.6})},30);P.y=0;yield*this.splat()},
 sounds:{squeak:[.42,(a,n,r)=>{let p=0;for(let i=0;i<n;i++){const t=i/r,f=1500+900*Math.sin(t*26)+600*t;p+=f/r*PI*2;a[i]+=Math.sin(p+1.5*Math.sin(p*.5))*.3*Math.sin(t/.42*PI)}}],
  tick:[.5,(a,n,r)=>{for(const t of[0,.24])pluck(a,t*r|0,M(t?84:88),.2,.6,{bright:.9,damp:.95})}]}};
