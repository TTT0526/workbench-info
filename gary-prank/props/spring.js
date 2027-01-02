import {PI,H2,cl,mix,sm,E,kf,ap,rnd,sg,mat,noise,fuse,M4,rbox,sph,worm} from '../kit.js';
import * as T from 'three';
import {BASE} from '../gary.js';
import * as A from '../anim.js';
import {FH,L,R,PZ,LX,HOLE,SP} from '../house.js';
import {sweep,sweep2,pluck,lpn,bpn,whistle2,M,X} from '../snd.js';
const P_=o=>({...BASE,...o});
/* ---------- 道具：沙发弹簧 ----------
   他一坐下去就被弹穿天花板，头从屋顶的红帽钻出来。 */
export default {id:'spring',name:'沙发弹簧',W:{rigChair:0},
 icon:'<svg viewBox="0 0 24 24"><path d="M7 20h10M8 17.5l8-2.5-8-2.5 8-2.5-8-2.5 8-2.5" fill="none" stroke="#3b2316" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 spot:{up:true,x:SP.chair+.5,d:-1},dot:[SP.chair+.1,FH+1.75],use:'chair',
 armed:S=>S.W.rigChair>0,free:S=>!S.W.rigChair&&S.h.st!=='tv'&&S.h.busy!=='chair',
 place(S){S.W.rigChair=1;return[SP.chair,FH+.75]},
 build(H,me){const q=H.chair;H.spring=me(worm(Array.from({length:49},(_,i)=>{const a=i/48*PI*10;return[Math.cos(a)*.17,i/48,Math.sin(a)*.17]}),u=>.02,{n:120,k:6}),mat(0xc9ced2,{r:.25,m:.8,env:1.2}),0,.38,.04,q)},
 apply(H,w){H.spring.visible=w.cush>.03;H.spring.scale.y=Math.max(.02,w.cush*.95)},
 tick(S){if(S.W.rigChair&&!S.cushLock)S.W.cush=.1+Math.abs(Math.sin(S.t*5))*.035},
 /* 什么时候中招：坐下 */on:'sit',
 play:function*(){/* 沙发弹簧：冲破天花板，头从屋顶的帽子钻出来 */const h=this.h,P=h.P,W=this.W;h.st='gag';h.calm=0;h.busy=null;this.sound('creak',{v:.7});yield*this.hold(.62,(t,u)=>{W.chairSq=1.2+Math.sin(t*40)*.06;const o=A.sit(this.t);return{...o,lid:0,eye:1.15,ps:.6,bh:.8*u,ba:-.3,hp:.3*u,py:-1,px:0,mo:.15,hip:-.05*u+Math.sin(t*60)*.01}});
  W.rigChair=0;this.sound('boing',{v:1});this.hit('嘣！',P.x+.7,P.y+1.5,{h:1.4,shk:.6});this.fx.puff(P.x,FH+.7,8);const x0=P.x,y0=P.y,y1=2*FH+1.0,hx=-.15;let br=0;this.look={x:0,y:7.4,w:7.0};
  yield*this.hold(.4,(t,u)=>{W.cush=E.el(cl(t/.5))*1;W.chairSq=0;P.y=mix(y0,y1,E.out(u)*.4+u*.6);P.x=mix(x0,hx,u);P.z=mix(-.2,PZ,u);if(!br&&P.y>2*FH-1.95){br=1;W.holeC=mix(x0,hx,.8);this.sound('crash',{v:1});this.shk=1;this.fx.chips(W.holeC,2*FH-.35,16,0xf3e3c8);this.fx.chips(W.holeC,2*FH-.35,6,0x8c3b2a);this.fx.puff(W.holeC,2*FH-.5,8)}return P_({yaw:.1,sy:1.28,sx:.84,sz:.84,ax:.36,bx:.36,ay:.3,by:.3,lid:-.1,eye:1.3,ps:.45,bh:1,ba:-.5,mo:1,fy:-.12,gy:-.12,fp:-.9,gp:-.9,hp:-.2})},30);
  /* 在屋顶里面停一拍，然后「啵」 */P.x=hx;P.y=2*FH+.6;yield*this.hold(.28,()=>P_({yaw:0}),40);W.holeR=hx||.001;const ry=this.roofTop(hx)-1.02;this.sound('pop2',{v:1});this.fx.puff(hx,ry+1.1,9);this.fx.chips(hx,ry+1.1,9,0xc4231b);this.shk=.5;P.z=-.05;
  yield*this.hold(1.5,(t,u)=>{P.y=ry-.9*Math.pow(1-cl(t/.16),2)+Math.sin(cl(t/.3)*PI)*.12;const a=kf(t,[[0,0],[.35,0],[.5,-.85],[.8,-.85],[.95,.85],[1.2,.85],[1.33,0],[1.5,0]]);return P_({yaw:a*.6,hy:a*.6,px:a*.8,lid:t<.3?0:t>1.28&&t<1.38?1:.28,eye:t<.3?1.2:1,bh:.2,ba:t>1.2?-.5:.1,ax:.44,bx:.44,ay:1.0,by:1.0,az:.12,bz:.12,mu:.1,hatR:.25})},20);
  this.sound('whoop',{v:.8});const y2=P.y;P.z=PZ;yield*this.hold(.5,(t,u)=>{P.y=mix(y2,FH,E.in(u));return P_({yaw:.2,ax:.45,bx:.45,ay:1.35,by:1.35,sy:1.12,sx:.92,lid:0,eye:1.25,ps:.5,mo:.9,ba:-.6,bh:.8,fy:.1,gy:.16,fz:.1,gz:.1,hat:.2*u})},24);this.look=null;
  this.land(.8);this.sound('thud',{v:.9});yield*this.hold(.13,()=>this.flat(.5),40);/* 屁股弹一下，往右跳 */const X0=P.x,X1=this.W.soapV?this.W.soapX:.95;h.dir=1;yield*this.hold(.52,(t,u)=>{P.x=mix(X0,X1,u);P.y=FH+Math.sin(u*PI)*.75;return P_({yaw:.7,roll:-u*.3,ax:.48,bx:.48,ay:.9,by:.9,lid:.05,eye:1.15,ps:.6,mo:.6,ba:-.5,bh:.6,fy:.2,gy:.2,fz:.3,gz:.3,fp:.6,gp:.6})},22);P.y=FH;
  {const q=this.trap('step');if(q){this.seen(q.id);yield*q.play.call(this,1);return}}this.land(.5);this.sound('thud',{v:.7});yield*this.sitDown(.9);yield*this.after()},
 sounds:{creak:[.6,(a,n,r)=>{let p=0;for(let i=0;i<n;i++){const t=i/r,f=38+26*t+10*Math.sin(t*16);p+=f/r;const q=p%1;a[i]+=Math.exp(-q*9)*Math.sin(q*PI*2*(7+3*t))*.55*Math.sin(Math.min(1,t/.6)*PI)}}],
  boing:[1.1,(a,n,r)=>{let p=0;for(let i=0;i<n;i++){const t=i/r,w=Math.sin(t*2*PI*(15-5*t)),f=185+260*Math.min(1,t/.13)+w*80*X(t,2.4);p+=f/r*PI*2;a[i]+=(Math.sin(p)+.45*Math.sin(p*2.01)+.25*Math.sin(p*3.02))*.5*Math.min(1,t*300)*X(t,3.2)}}],
  pop2:[.35,(a,n,r)=>{sweep(a,r,.3,t=>170+620*Math.min(1,t/.07),t=>1*Math.min(1,t*400)*X(t,12));bpn(a,r,.08,t=>1700,.4,t=>.6*X(t,40))}]}};
