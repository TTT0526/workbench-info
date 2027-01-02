/* 各种倒霉共用的小段子：被电、摔下来、帽子掉回头上、灰头土脸 */
import {P_,DEAD,SHOCK} from '../game.js';
import {PI,H2,cl,mix,sm,E,rnd} from '../kit.js';
export {P_,DEAD,SHOCK,PI,H2,cl,mix,sm,E,rnd};
/* 乌云飘过来，天暗下去 */
export const gather=(g,x,y,z,d=1.3)=>{g.tos(g.W,{cloudX:x,cloudY:y,cloudZ:z,cloudS:.62},d);g.to(g.W,'cloudD',1,d);g.to(g.W,'sun',.42,d)};
export const clear=(g,d=.9)=>{g.to(g.W,'cloudD',.15,d);g.to(g.W,'sun',1,d)};
/* 被电：身体在空中抽，一下看见骨头一下看不见 */
export function*zap(g,d,bx,by,bz,o={}){const W=g.W;g.music.cut();g.stop=.05;g.fl=1;g.shake(1);g.snd('thunder',{v:1});g.snd('zap',{v:.9});g.say('zap',{v:.85});W.bolt=1;if(o.yaw!==0)g.to(g.P,'yaw',.42,.22,'out');g.word(o.w||'滋——！',o.wx??g.P.x-.35,o.wy??g.P.y+2.15,g.P.z+.7,{c:'#fff27a',h:.5,L:d*.95,rise:.1});let n=-1;yield*g.hold(d,(t,u)=>{const i=Math.floor(t*17),a=i%2;if(i!==n){n=i;g.xr=Math.floor(t*6.2)%2;W.boltS=i;/* 整个画面不闪，只有他自己闪：怕有人看了不舒服 */g.shake(.35);for(let k=0;k<2;k++)g.fx.add('spark',g.P.x+rnd(-.4,.4),g.P.y+rnd(.3,1.6),g.P.z+rnd(-.1,.4),{vx:rnd(-3,3),vy:rnd(-1,3),g:-6,c:0xfff6a0,s0:.03,s1:.022,L:.3})}g.fl=Math.max(g.fl,.34);W.boltX=typeof bx==='function'?bx():bx;W.boltY=typeof by==='function'?by():by;W.boltZ=typeof bz==='function'?bz():bz;const j=Math.sin(t*91)*.05;return P_({...SHOCK,ax:a?.66:.5,ay:a?1.0:1.42,az:.12,bx:a?.5:.66,by:a?1.42:1.0,bz:.12,ao:2,bo:2,fx:a?.36:.2,gx:a?.2:.36,fy:a?.02:.1,gy:a?.1:.02,fz:.06,gz:.06,fp:-.5,gp:-.5,hr:j*2,side:j*.5,mu:.9+j*3,hat:.34+Math.abs(Math.sin(t*19))*.16,hatR:Math.sin(t*23)*.35,px:a?.5:-.5,py:a?-.3:.3,...(o.f?o.f(t,u):{})})},60);W.bolt=0;g.xr=0;g.fl=.4}
/* 烧焦：冒烟 */
export const smoke=(g,n=3,o={})=>{for(let i=0;i<n;i++)g.fx.add('puff',g.P.x+rnd(-.22,.22),g.P.y+rnd(1.2,1.9),g.P.z+rnd(.05,.25),{vx:rnd(-.1,.1),vy:rnd(.4,.9),d:.6,s0:.03,s1:.11,s2:.02,c:o.c||0x8f8a88,L:rnd(.7,1.2)})};
/* 从空中掉到地上，压扁再弹回来 */
export function*drop(g,y0=0,f=()=>({}),o={}){const P=g.P;let v=o.v0||0;while(P.y>y0){const dt=yield;v+=(o.g||15)*dt;P.y=Math.max(y0,P.y-v*dt);g.o=P_({...SHOCK,mo:.5,eye:1.15,ax:.5,ay:1.3,bx:.5,by:1.3,ao:1.5,bo:1.5,hat:Math.min(.5,v*.06),...f()});g.k=18}g.snd('thud',{v:.9});g.shake(.55);g.fx.puff(P.x,y0+.04,9,{z:P.z+.15,v:2,wy:.3,c:0xdfe8b8});let t=0;while(t<.34){const dt=yield;t+=dt;const q=Math.exp(-t*9)*Math.cos(t*22);P.sy=1-.3*q;P.sx=P.sz=1+.2*q;g.o=P_({hip:-.16*Math.exp(-t*7),ax:.46,ay:.62,bx:.46,by:.62,ao:1.2,bo:1.2,fx:.2,gx:.2,...f()});g.k=20}P.sx=P.sy=P.sz=1}
/* 没表情地站着：眨一只眼，再眨另一只 */
export const numb=(t,o={})=>P_({lid:t>.55&&t<.7?.95:.5,bs:t>.5&&t<.95?(t<.72?.9:-.9):0,ax:.4,bx:.4,ay:.47,by:.47,hp:.04,...o});
export function*cough(g,o={}){g.say('cough',{v:.8});yield*g.hold(.5,(t)=>{if(t<.02||(t>.2&&t<.23)){for(let i=0;i<4;i++){const v=[0,0,0];g.face(0,-.2,.4,v);g.fx.add('puff',v[0],v[1],v[2],{vx:rnd(.2,.9)*Math.sin(g.P.yaw+g.P.hy)+rnd(-.2,.2),vy:rnd(0,.4),vz:rnd(.1,.6),d:2,s0:.03,s1:.1,s2:.02,c:0x77736f,L:.8})}}const k=Math.abs(Math.sin(t/.25*PI));return numb(0,{hp:.05+.2*k,puff:.35*(1-k),mo:.25*k,lid:.7,hip:-.03*k,...o})},24)}
