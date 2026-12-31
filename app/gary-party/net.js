/* ---------- 互坑大闯关：真人一起跑 ----------
   每个人算自己的角色（按下去马上有反应），房主多算电脑人、放滚球和石头。
   会动的机关照同一个时钟走，所以每个人看到的一样。推人由推的那边说了算，掉下去由掉的那边说了算。 */
import {RV,IK,emit,launch,goal,last1,hAt,fAt,addBall,cl,H,DEAD,WHO} from './rules.js';
const r2=x=>typeof x==='number'?Math.round(x*100)/100:x,wr=a=>Math.atan2(Math.sin(a),Math.cos(a)),G=23,FL=['gr','big','fast','bub','inv','lun','dv','psh','fly','held','pb','md'];
export function attach(W,me,hu,boss){for(const p of W.P){p.hu=p.i<hu;p.bot=p.hu?0:1;p.tt=0;p.lt=-9}
 const N=W.net={me,n:0,ei:0,L:[],es:{},qs:{},boss,id:()=>(me+1)*1000+ ++N.n,
  ev(...a){N.L.push({t:W.t,a:[++N.ei,...a.map(r2)]});N.hot=1},
  own(){const b=boss();for(const p of W.P){const r=p.i!==me&&!(p.bot&&b)?1:0;if(p.rm&&!r){/* 接手：从最后知道的样子接着跑 */p.vx=p.tvx||0;p.vs=p.tvs||0;p.on=null;p.gr=0;p.ix=p.is=0;p.fly=0;p.pr=0;if(p.held){p.held.hold=null;p.held=null}}p.rm=r}},
  pack(){N.L=N.L.filter(e=>W.t-e.t<2.4).slice(-30);N.hot=0;return[W.P.filter(p=>!p.rm).map(p=>[p.i,Math.round(p.x*50),Math.round(p.s*50),Math.round(Math.max(p.y,-60)*50),Math.round((p.wx||0)*20),Math.round((p.ws||0)*20),Math.round(cl(p.vy,-40,40)*20),Math.round(wr(p.a)*50),Math.round(Math.max(0,p.st)*20),FL.reduce((a,k,i)=>a|(k==='held'?!!p.held:k==='pb'?p.pb>0&&!p.gr:k==='gr'||k==='dv'||k==='md'?!!p[k]:p[k]>0)<<i,0),p.hold?p.hold.i+1:0,p.cp,Math.round(p.best*10),Math.round(Math.max(0,p.dead)*20)]),N.L.map(e=>e.a)]},
  recv(seat,sq,t,A,ev){if(!(sq>(N.qs[seat]||0)))return;N.qs[seat]=sq;for(const e of ev){if(!(e[0]>(N.es[seat]||0)))continue;N.es[seat]=e[0];W.nap=1;try{apply(W,e,seat,t)}finally{W.nap=0}}
   for(const a of A){const p=W.P[a[0]];if(!p||!p.rm||p.hush>t||p.hu&&!p.bot&&p.i!==seat)continue;const f=a[9],g0=p.gr;p.tx=a[1]/50;p.ts=a[2]/50;p.ty=a[3]/50;p.tvx=a[4]/20;p.tvs=a[5]/20;p.tvy=a[6]/20;p.ta=a[7]/50;p.tt=t;p.lt=W.t;const on=i=>f>>i&1;
    if(!(p.pr>0)){p.st=a[8]/20;p.tum=p.st;p.gr=on(0);p.dv=on(6)}p.big=on(1)?Math.max(p.big,1.2):Math.min(p.big,0);for(const[k,i]of[['fast',2],['bub',3],['inv',4],['fly',8]])p[k]=on(i)?.5:0;if(on(5))p.lun=Math.max(p.lun,.1);p.psh=on(7)?.2:0;p.pb=on(10)?.3:0;p.md=on(11);
    p.cp=a[11];p.best=Math.max(p.best,a[12]/10);const dd=a[13]/20;if(dd>0)p.dead=dd;else if(p.dead>0&&W.t-(p.dt||-9)>.4){p.dead=0;p.x=p.tx;p.s=p.ts;p.y=p.ty}
    if(g0&&!p.gr&&p.tvy>4)emit(W,'jump',{p});else if(!g0&&p.gr&&p.st<=0)emit(W,'land',{p,v:6});
    /* 谁举着谁：两边说法对不上，过一下就放开 */const h=a[10]?W.P[a[10]-1]:null;if(p.hold&&p.hold!==h&&W.t-(p.ht||0)>.6){p.hold.held=null;p.hold=null}if(p.held&&!on(9)&&W.t-(p.held.ht||0)>.7){p.held.hold=null;p.held=null}}},
  move(W,p,dt){for(const k of['st','big','fast','bub','inv','lun','psh','pb','pr','cd'])p[k]=(p[k]||0)-dt;p.tum=Math.max(0,p.st);if(p.dead>0){p.dead=Math.max(.01,p.dead-dt);return}
   if(p.held){const o=p.held;p.x=o.x;p.s=o.s;p.y=o.y+1.62;p.a=o.a+1.57;return}
   if(p.hold)p.hT-=dt;
   if(p.pr>0){p.vy-=G*dt;p.x+=p.vx*dt;p.s+=p.vs*dt;p.y+=p.vy*dt;const h=hAt(W,p.x,p.s,p.y+.3);if(p.y<=h){p.y=h;p.vy=Math.max(0,-p.vy*.3);p.gr=1;p.vx*=.9;p.vs*=.9}return}
   if(p.tx==null)return;const g=cl(W.t-p.tt,0,.42),le=g+.07,x=p.tx+p.tvx*le,s=p.ts+p.tvs*le,k=1-Math.exp(-dt*13);let y=p.ty;if(p.gr){const h=hAt(W,x,s,p.ty+.9);if(h>-50&&Math.abs(h-p.ty)<2.4)y=h}else{y=p.ty+p.tvy*g-(p.fly>0||p.tvy?G*g*g/2:0);const h=hAt(W,x,s,p.ty+.5);if(h>-50&&y<h)y=h}
   if(H(x-p.x,s-p.s)>7||Math.abs(y-p.y)>9){p.x=x;p.s=s;p.y=y}else{p.x+=(x-p.x)*k;p.s+=(s-p.s)*k;p.y+=(y-p.y)*(1-Math.exp(-dt*(p.gr?22:16)))}p.vx=p.tvx;p.vs=p.tvs;p.vy=p.tvy;p.a+=wr((p.ta||0)-p.a)*Math.min(1,dt*14);p.on=p.gr?fAt(W,p.x,p.s,p.y+.4):null}};
 N.own();return N}
/* 别人那边发生的事，这边照做一遍 */
function apply(W,e,seat){const M=W.M,P=W.P,g=W.gold,T=e[1];switch(T){
 case'L':{const q=P[e[2]],by=P[e[6]]||null;if(!q||q.rm){if(q&&!(q.pr>0)&&q.rm){q.st=q.tum=e[7];q.spin=7}return}if(q.held){q.held.hold=null;q.held=null;q.inv=0}W.nap=0;launch(W,q,e[3],e[4],e[5],by,e[7]);return}
 case'v':{const k=RV[e[2]],p=P[e[3]],q=P[e[4]];if(!p&&k!=='pop')return;if(k==='splash'){if(p.rm){p.falls++;p.dead=DEAD;p.dt=W.t;if(q)q.kos++;if(p.hold){p.hold.held=null;p.hold=null}if(p.held){p.held.hold=null;p.held=null}}emit(W,k,{p,by:q||null});return}
  if(k==='lift'){if(!q||q.dead>0||q.done||!q.rm&&q.inv>0)return;if(q.hold){q.hold.held=null;q.hold=null}p.hold=q;q.held=p;q.st=0;q.tum=0;p.hT=2.2;p.ht=W.t}else if(k==='throw'){if(p.hold)p.hold.held=null;p.hold=null;if(q)q.held=null}else if(k==='free'&&q){if(q.hold===p)q.hold=null;p.held=null}
  if((k==='hit'||k==='chain'||k==='throw'||k==='stomp')&&q&&p&&q.hu)p.hits++;
  if(k==='pop'){if(q)emit(W,k,{q});return}if(k==='pan'){emit(W,k,{p,x:p.x,y:p.y+1.2,s:p.s});return}if(k==='roll'||k==='slip'){emit(W,k,{p,b:{by:q||p}});return}if(k==='use'){emit(W,k,{p,i:IK[e[5]]});return}if(k==='free'||k==='wig'||k==='back'){emit(W,k,{p,o:q});return}if(q||!['hit','chain','stomp','goose','lift','throw','dull'].includes(k))emit(W,k,{p,q});return}
 case'e':if(W.net.emo)W.net.emo(P[e[2]],e[3]);return;
 case'P':W.bn.push({id:e[2],x:e[3],s:e[4],y:e[5],by:P[e[6]]||P[0],t:0});return;
 case'O':{const b=W.bn.find(b=>b.id===e[2]);if(b)b.off=1;return}
 case'G':if(P[e[6]])W.gs.push({x:e[2],s:e[3],y:e[4],by:P[e[5]]||P[0],q:P[e[6]],t:0,a:e[7]});return;
 case'R':{const D=M.doors[e[2]],p=P[e[5]];if(!D)return;if(e[4]){if(!D.open[e[3]]){D.open[e[3]]=1;emit(W,'door',{p,D,i:e[3]})}}else{D.bad[e[3]]=1;emit(W,'bonk',{p,D,i:e[3]})}return}
 case'C':{const f=M.crs[e[2]];if(f&&!f.ct&&!(f.gone>0)){f.ct=f.cr;emit(W,'crk',{f})}return}
 case'X':W.bx[e[2]]=5;return;
 case'N':{const p=P[e[2]];W.drop=2.2;W.bcd=10;const v=P.filter(q=>q!==p&&q.dead<=0&&q.gr&&q.on&&q.on.br);for(const q of v)if(!q.rm){q.last=p;q.lT=W.t;q.gr=0;q.on=null}emit(W,'btn',{p,n:v.length});return}
 case'B':if(W.balls.length<12&&!W.balls.some(b=>b.id===e[2])){const b=addBall(W,e[3],e[4],e[5],e[6]);b.id=e[2]}return;
 case'Q':{const b=W.balls.find(b=>b.id===e[2]);if(b){b.x=e[3];b.s=e[4];b.y=e[5];b.vx=e[6];b.vs=e[7];b.vy=e[8];b.by=P[e[9]]||null}return}
 case'S':if(W.dr.length<=7)W.dr.push({x:e[2],s:e[3],y:e[4],t:0,T:1.25,r:1.75});return;
 case'Z':{const p=P[e[2]];if(p){if(p.hold){p.hold.held=null;p.hold=null}goal(W,p,e[3]/100)}return}
 case'y':{if(!g)return;const n=e[2],o=g.n||0;if(n<o||n===o&&seat>=(g.ow??9))return;g.n=n;g.ow=seat;const was=g.by,by=P[e[3]]||null;g.by=by;g.x=e[4];g.s=e[5];g.y=e[6];g.vx=e[7];g.vs=e[8];g.vy=e[9];g.cd=e[10];if(by){const f=e[11]&&!W.fin;emit(W,'gget',{p:by,first:!!f});if(f)last1(W,by)}else if(was)emit(W,'dropG',{q:was,by:null});return}
 case'W':{/* 两边差不多同时放进篮子：早的那个算赢 */const p=P[e[2]];if(!p||W.win&&(W.win===p||e[3]>W.wt||e[3]===W.wt&&p.i>W.win.i))return;W.win=p;W.wt=e[3];W.end=.01;if(g)g.by=p;emit(W,'win',{p});return}}}
