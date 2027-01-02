/* ---------- 任务：给花浇水 ----------
   一个任务就是这个档案：有哪些东西、放哪里、什么情况发生什么事、哪一个是对的。
   加新任务：照这个样子写一个新档案，再放进 tasks/index.js。 */
import {F} from '../world.js';
import {P_} from '../game.js';
import {H2,mix,sm,cl,rnd} from '../kit.js';
import zapCan from '../outcomes/zapCan.js';
import zapSpoon from '../outcomes/zapSpoon.js';
import hose from '../outcomes/hose.js';
import eater from '../outcomes/eater.js';
import fly from '../outcomes/fly.js';
import bloom from '../outcomes/bloom.js';
import rake from '../outcomes/rake.js';
export const SX=F.x-.74,SZ=F.z+.03,YAW=1.22;
export default{
 id:'water',title:'给花浇水',verb:'浇花',answer:'bloom',
 items:{
  iron:{name:'铁水壶',home:{x:1.28,y:.365,z:.28,ry:.5},py:.75,snd:'clink'},
  duck:{name:'鸭子水壶',home:{x:-2.55,y:.275,z:3.75,ry:.7},py:.7,snd:'squeak'},
  nozzle:{name:'水管',home:{x:2.72,y:.36,z:.42,ry:-.5,rx:-.3},py:.85,r:1.1},
  juice:{name:'长高水',home:{x:3.35,y:.18,z:2.15,ry:-.45},py:.7,snd:'clink'},
  umbrella:{name:'雨伞',left:1,op:1,home:{x:-1.32,y:.98,z:.12,rx:Math.PI,rz:.09},py:1.45,snd:'rig'},
  rake:{home:{x:-1.45,y:.03,z:2.35,ry:.55}},
 },
 solid:[[F.x,F.z,.34],[-3.35,.9,.25],[-4.05,5,.15],[3.85,1.2,.35],[-3.45,6.25,.6],[3.7,6.1,.6],[2.75,.1,.3],[-1.32,.12,.14]],
 /* 身上带什么，决定倒什么霉 */
 rule(g){const h=g.hand;if(h==='nozzle')return'hose';if(h==='juice')return'eater';if(g.left==='umbrella')return'fly';if(h==='iron')return'zapCan';return g.spoon?'zapSpoon':'bloom'},
 /* 走到花前面，镜头靠近 */
 *approach(g){g.W.wind=0;g.shot({x:F.x-.42,y:1.05,z:F.z,w:g.fw(1.98),yaw:.02,pit:.1},3.4);yield*g.walkTo(SX,SZ,{v:1.7,yaw:YAW})},
 /* 平静地浇：f 可以加别的动作 */
 *pour(g,d,f=()=>({}),o={}){const it=g.its[g.hand],tl=o.tilt??.62;g.to(it,'tilt',tl,.45);let w=0,on=0;yield*g.hold(d,(t,u,dt)=>{on=t>.42;if(on&&!o.dry){w+=dt;while(w>.022){w-=.022;g.water(it,o.c)}if(!g._ps||g.t-g._ps>.33){g._ps=g.t;g.snd('pour',{v:.3})}}return P_({bx:.2,by:.86+Math.sin(t*2.3)*.012,bz:.44,bo:.1,lean:.1,hp:.12,hy:.12,...(g.left?{ax:.3,ay:1.0,az:.47,ao:.05}:{}),...f(t,u)})},9)},
 outcomes:{zapCan,zapSpoon,hose,eater,fly,bloom},rake,
 order:['zapCan','zapSpoon','hose','eater','fly'],
};
