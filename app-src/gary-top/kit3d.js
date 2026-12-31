/* ---------- 爆开看的陀螺：五层分开、合起来、换零件 ---------- */
import * as T from 'three';
import {partMesh,halo,flame,FLC,decal} from './tops.js';
import {SET,PARTS} from './rules.js';
import {cl,ease,lerp,SX,AN,buzz} from './ctx.js';
const OFF=[1.02,.5,.02,-.36,-.72],CY=[1.02,.72,.48,.36,.14];
export class Kit{constructor(p,o={}){this.o=o;this.g=new T.Group();this.s=new T.Group();this.g.add(this.s);this.p=[-1,-1,-1,-1,-1];this.L=[];for(let i=0;i<5;i++){const g=new T.Group();this.s.add(g);this.L.push({g,m:null,y:0,in:0})}this.ex=o.ex||0;this.exTo=this.ex;this.spin=o.spin??.5;this.ang=.4;this.wob=0;this.stk=null;this.fl=[];this.h=halo(0xffffff,2.6,0);this.g.add(this.h);p&&p.forEach((i,s)=>i>=0&&this.set(s,i,0))}
 /* 换上一个零件：旧的往旁边飞走，新的从前面飞进来，咔哒一声扣上 */
 set(s,i,anim=1,done){const l=this.L[s];if(this.p[s]===i&&l.m)return;if(l.m){const m=l.m;l.g.remove(m);if(anim){const w=new T.Vector3();l.g.getWorldPosition(w);const q=this.g.scale.x,h=new T.Group();h.add(m);h.position.copy(w);h.scale.setScalar(q);const a=Math.random()*6.28;AN.drop(h,.55,k=>{h.position.set(w.x+Math.cos(a)*k*3,w.y+k*1.6-k*k*2.4,w.z+Math.sin(a)*k*2);h.rotation.set(k*5,k*7,0);h.scale.setScalar(q*(1-k*k))});SX.pull()}}this.p[s]=i;if(i<0){l.m=null;return}l.m=partMesh(s,i);l.g.add(l.m);l.in=anim?1:0;l.t=anim?.42:0;l.done=done;l.mat=SET[i].m;if(s===1&&this.st)this.sticker(this.st)}
 sticker(n){this.st=n;if(this.stk)this.L[1].g.remove(this.stk);this.stk=decal(n);this.L[1].g.add(this.stk)}
 /* 一层一层扣起来 */
 snapAll(on){this.seq={i:4,t:0,on};this.exTo=1}
 top(){return this.g.position.y+(1.25+this.ex*1.02)*this.g.scale.y}
 tick(dt,t){this.ex+=(this.exTo-this.ex)*Math.min(1,dt*7);const q=this.seq;if(q){q.t-=dt;if(q.t<=0){if(q.i<0){this.seq=null;this.exTo=this.ex=0;for(const l of this.L)l.sn=0;q.on&&q.on()}else{this.L[q.i].sn=1;SX.clack(SET[Math.max(0,this.p[q.i])].m,.8);buzz(8);const y=this.wy(q.i);AN.spark(this.g.position.x,y,this.g.position.z,10,0xffe0a0,2.4,{up:2,s:.1,l:.35});q.i--;q.t=q.i<0?.1:.13}}}
  this.ang+=dt*this.spin;this.s.rotation.y=this.ang;this.L.forEach((l,s)=>{let y=OFF[s]*(l.sn?0:this.ex);l.k=(l.k??(l.sn?0:1));if(q||l.sn){l.ky=(l.ky??y);l.ky+=(y-l.ky)*Math.min(1,dt*26);y=l.ky}else l.ky=y;if(l.in>0){l.t-=dt;const k=cl(1-l.t/.42,0,1),e=k*k*(3-2*k);l.g.position.set(0,y+(1-e)*(s<2?1.3:s===2?.0:-.9),(1-e)*(s===2?2.6:1.5));l.g.rotation.y=(1-e)*4;l.g.scale.setScalar(.5+.5*e+(k>.86?(1-k)*1.2:0));if(k>=1){l.in=0;l.g.rotation.y=0;l.g.scale.setScalar(1);SX.clack(l.mat);buzz(14);const c=SET[this.p[s]].c;AN.spark(this.g.position.x,this.wy(s),this.g.position.z,24,c[1],3.2,{up:2.6,s:.12,l:.5});AN.flash(this.g.position.x,this.wy(s),this.g.position.z+.3,0xfff0c8,1.6*this.g.scale.x,.16);l.done&&l.done()}}else l.g.position.set(0,y,0);if(this.hl===s&&!q){l.g.scale.setScalar(1.05+.02*Math.sin(t*6))}else if(!(l.in>0))l.g.scale.setScalar(1)})}
 wy(s){return this.g.position.y+(CY[s]+OFF[s]*(this.L[s].sn?0:this.ex))*this.g.scale.y}
 /* 手指点到哪一层 */
 pick(ray){let b=-1,d=1e9;this.L.forEach((l,s)=>{if(!l.m)return;const h=ray.intersectObject(l.m,true)[0];if(h&&h.distance<d){d=h.distance;b=s}});return b}
 free(){this.g.parent&&this.g.parent.remove(this.g)}}
export {OFF,CY,FLC,flame,PARTS,lerp,ease};
