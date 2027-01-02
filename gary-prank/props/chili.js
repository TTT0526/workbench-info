import {PI,H2,cl,mix,sm,E,kf,ap,rnd,sg,mat,noise,fuse,M4,rbox,sph,worm} from '../kit.js';
import * as T from 'three';
import {BASE} from '../gary.js';
import * as A from '../anim.js';
import {FH,L,R,PZ,LX,HOLE,SP} from '../house.js';
import {sweep,sweep2,pluck,lpn,bpn,whistle2,M,X} from '../snd.js';
const P_=o=>({...BASE,...o});
/* ---------- 道具：辣椒汤 ----------
   先没事，再从脖子红到头顶，喷火狂奔去开冰箱。冰箱也动过手脚就会接着连环。 */
const RD=new T.Color(0xe0301a);
export default {id:'chili',name:'辣椒汤',W:{rigPot:0},
 icon:'<svg viewBox="0 0 24 24"><path d="M6 8c5-3 11 0 12 5 .4 3-1 6-3 8 0-4-2-5-5-6-3-1-5-4-4-7z" fill="#dd2a18" stroke="#3b2316" stroke-width="1.800" stroke-linejoin="round"/><path d="M7.500 7.500C7 5 8 3.500 10 3" fill="none" stroke="#3f8a3a" stroke-width="2.400" stroke-linecap="round"/></svg>',
 spot:{up:false,x:SP.stove,d:1,hi:1},dot:[SP.stove,2.0],use:'pot',
 armed:S=>S.W.rigPot>0,free:S=>!S.W.rigPot&&S.h.busy!=='pot',
 place(S){S.W.rigPot=1;return[SP.stove,1.6]},
 build(H,me){const p=H.pot;H.chili=me(fuse([0,1,2].map(i=>({g:worm([[0,0,0],[.06,.01,0],[.12,.04,0],[.16,.09,0]],u=>.026*(1-u*.9)+.003,{n:10,k:8}),m:M4(-.14+i*.1,.3,(i-1)*.09,1,1,1,0,i*1.7,0)}))),mat(0xd81e12,{r:.25,env:1}),0,0,0,p,0);},
 apply(H,w,t){H.chili.visible=w.rigPot>.5;H.soup.material.color.setHex(0xe0a040).lerp(RD,w.rigPot);H.pot.rotation.z=w.rigPot*Math.sin(t*17)*.016},
 /* 什么时候中招：喝汤 */on:'taste',
 play:function*(){/* 辣椒汤：先没事，再从脖子红到头顶，喷火狂奔 */const h=this.h,P=h.P,W=this.W;h.st='gag';h.calm=0;h.busy=null;yield*this.hold(.35,()=>P_({yaw:.3,ax:.34,ay:.75,az:.32,ao:0,bx:.16,by:1.02,bz:.46,bo:0,lid:.3,ps:.7,ms:0}),22);this.sound('heat',{v:.8});
  yield*this.hold(.85,(t,u)=>{if(u>.45&&Math.random()<.5){const s=Math.random()<.5?1:-1;this.fx.add('puff',P.x+s*.42,P.y+1.25,.1,{vx:s*rnd(1,2),vy:rnd(.5,1),s0:.04,s1:.13,L:.5,c:0xffffff})}return P_({yaw:.15,ax:.42,bx:.42,ay:.5,by:.5,ao:0,bo:0,red:sm(u*1.4),puff:u*1.5,eye:1+u*.35,lid:.3-.5*u,ps:1-u*.55,ba:-.3-.3*u,bh:u,mu:u*.5+Math.sin(t*70)*.15*u,hr:Math.sin(t*60)*.03*u,hip:-.04*u+Math.sin(t*55)*.008*u,hat:.05*u})},20);
  W.rigPot=0;W.ladle=0;this.sound('fire',{v:1});this.hit('辣！',P.x+.55,P.y+2.1,{c:'#ff5a2a',h:1.4,shk:.5});
  const fl=()=>{for(let i=0;i<5;i++){const q=Math.random();this.fx.add('fire',P.x+h.dir*(.36+q*.1),P.y+.98+rnd(-.04,.04),.34+rnd(-.05,.1),{vx:h.dir*rnd(1.6,4.6),vy:rnd(.1,1.3)+q*.5,d:2.4,g:0,s0:.045,s1:rnd(.07,.15),s2:.015,L:rnd(.16,.42),c:0xffd84a,c1:q<.5?0xff6a10:0xe8200a})}};
  for(const x of[1.95,SP.fridge]){h.dir=sg(x-P.x);let sp=0;while(Math.abs(x-P.x)>.06){const dt=yield;h.dir=sg(x-P.x);sp=ap(sp,4.3,8,dt);P.x+=h.dir*Math.min(Math.abs(x-P.x),sp*dt);h.ph+=A.rate('panic',sp)*dt;h.o=A.loco('panic',h.ph,sp,h.dir);if(this.foot(h,.7,2))this.fx.puff(P.x,.04,2);fl();if(this.trod()){yield*this.pratfall(1)}}}
  yield*this.fridge(true)},
 sounds:{heat:[.9,(a,n,r)=>{let p=0;for(let i=0;i<n;i++){const t=i/r,f=220+900*Math.pow(t/.9,2)+14*Math.sin(t*120);p+=f/r*PI*2;a[i]+=(Math.sin(p)+.35*Math.sin(p*2))*.26*Math.min(1,t*6)*Math.min(1,(.9-t)*20)}bpn(a,r,.9,t=>2500+2600*t,.4,t=>.26*t)}],
  fire:[1.7,(a,n,r)=>{lpn(a,r,1.7,t=>700+500*Math.sin(t*23)+900*X(t,6),t=>3.6*Math.min(1,t*14)*Math.min(1,(1.7-t)*2)*(.75+.25*Math.sin(t*47)))}]}};
