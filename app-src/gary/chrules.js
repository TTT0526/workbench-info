/* 「高尔夫球追车」的规则：路怎么弯、招牌段落怎么排、车和球怎么动、撞没撞到。不碰画面，node 里能直接跑模拟。
   路用一格一格的「骨架」记：每 2 米一格，有位置、朝向、坡度、倾斜、半宽。s = 沿着路走了几米，x = 离路中间几米（右边是正） */
export const DS=2,CARW=.82,CARL=1.35,BALLR=4.4,GAPM=30;
const cl=(v,a,b)=>v<a?a:v>b?b:v,PI=Math.PI,sm=u=>u*u*(3-2*u);
export const mul32=s=>()=>{s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};

/* ---------- 招牌段落 ----------
   每一段的排法都是固定的：路怎么弯、东西放哪里永远一样，玩几次就认得。跑得越快，前后的距离只拉长一点点，所以越来越考反应。
   L 是这一段的「笔」：go 往前铺路，put 在现在的位置放东西，at 往前几米放。n 名字，t 一句提示，lv 第几级开始出现，w 出现的机会 */
export const SEC={
 go:{n:'直直冲',t:'手指左右拖，车就跟着走',lv:0,w:.7,f(L,k){L.go(20*k);L.put('or',0,0,5);L.go(26*k);L.put('berry',-2.9);L.put('or',2.6,-3,4);L.go(26*k);L.put('berry',2.9);L.put('or',-2.6,-3,4);L.go(24*k);L.put('berry',0);L.go(20*k);L.put('flag',3);L.go(10)}},
 hookL:{n:'左勾拳',t:'贴着里面的光带转弯，甩开大球',lv:0,w:1.5,f(L,k){L.go(14*k);L.curve(80*k,1.75,1);L.go(12*k);L.put('or',0,-6,5)}},
 hookR:{n:'右勾拳',t:'贴着里面的光带转弯，甩开大球',lv:0,w:1.5,f(L,k){L.go(14*k);L.curve(80*k,-1.75,1);L.go(12*k);L.put('or',0,-6,5)}},
 ess:{n:'扭扭蛇',t:'左、右、左，贴着里面走',lv:1,w:1.2,f(L,k){L.go(8);L.curve(46*k,.95,1);L.curve(54*k,-1.2,1);L.curve(50*k,1.0,1);L.go(8)}},
 fly:{n:'断崖飞跃',t:'冲上去，飞过去！',lv:0,w:1.3,f(L,k){L.go(14*k);L.put('boost',0,2);L.go(12*k);L.jump(34*k,4.2,-7);L.put('or',0,-12*k,6,'air');L.go(14);L.put('star',0,-2);L.go(34*k);L.put('wall',-2.6,0,2.1);L.go(26*k)}},
 twin:{n:'连环三跳',t:'一跳、两跳、三跳',lv:2,w:.9,f(L,k){L.go(16*k);for(let i=0;i<3;i++){L.jump(17*k,2.2,i<2?1.5:-6);L.put('or',[0,-2.4,2.4][i],-6*k,4,'air');L.go(20*k)}L.go(10)}},
 zig:{n:'闪电墙',t:'左边、右边、左边、右边',lv:0,w:1.2,f(L,k){L.go(20*k);for(let i=0;i<4;i++){const d=i%2?1:-1;L.put('wall',d*2.05,0,2.6);L.put('or',-d*2.9,-2,3);L.go(31*k)}L.go(4)}},
 beam:{n:'独木桥',t:'路变窄了，稳住',lv:1,w:1,f(L,k){L.go(8);L.wide(16,1.75);const s0=L.s;L.go(26*k,{turn:.35});L.put('or',0,-20,6);L.go(26*k,{turn:-.35});L.put('flag',0,-6);L.go(14*k);L.mark('beam',s0,L.s);L.wide(16,4.6);L.put('boost',0,-2);L.go(8)}},
 cave:{n:'山洞三选一',t:'看灯：绿色的洞才走得通',lv:1,w:1,f(L,k){L.go(26*k);L.put('door',[-3.05,0,3.05][1],0,1);L.tun(42*k);L.put('or',0,-34*k,5);L.go(10*k);L.put('door',-3.05,0,1);L.tun(42*k);L.put('or',-3,-34*k,5);L.go(10*k);L.put('door',3.05,0,1);L.tun(30*k);L.put('or',3,-24*k,4);L.go(12)}},
 spin:{n:'螺旋滑梯',t:'一直往里面贴，越转越快',lv:1,w:.9,f(L,k){L.go(10);L.curve(270,2.5*PI,1,-26);L.put('or',-2.8,-225,8,'in');L.put('or',-2.8,-140,8,'in');L.put('or',-2.8,-60,6,'in');L.go(16)}},
 mill:{n:'风车门',t:'从门洞钻过去',lv:1,w:1.1,f(L,k){L.go(26*k);for(const x of[-2.8,2.8,0]){L.put('mill',x);L.put('or',x,-5,4);L.go(36*k)}L.go(2)}},
 roll:{n:'过山车',t:'翻过坡顶，马上往左',lv:1,w:1.1,f(L,k){L.go(8);L.hill(34*k,6);L.put('or',0,-20*k,5);L.put('berry',2.4,-3);L.put('berry',0,-3);L.go(5*k);L.hill(34*k,6);L.put('berry',-2.4,-3);L.put('berry',0,-3);L.put('or',2.8,-9,4);L.go(5*k);L.hill(34*k,6);L.put('berry',2.4,-3);L.put('berry',0,-3);L.go(14*k)}},
 cars:{n:'逆向车流',t:'红车冲过来了，闪开',lv:1,w:1.1,f(L,k){L.go(34*k);for(const x of[-3,3,0,-3,3]){L.put('car',x);L.put('or',x>0?-2.6:x<0?2.6:-3,0,3);L.go(27*k)}L.go(6)}},
 sand:{n:'沙坑阵',t:'沙子会拖慢车，球就追上来了',lv:0,w:1,f(L,k){L.go(14*k);for(let i=0;i<4;i++){const d=i%2?1:-1;L.put('sand',d*2.2,0,2.4,5);L.put('or',-d*3,4,4);L.go(23*k)}L.put('boost',0,-4);L.go(8)}},
 half:{n:'半边桥',t:'一半的路塌了，跟着箭头走',lv:2,w:1,f(L,k){L.go(24*k);L.pit(1,34*k);L.go(20*k);L.pit(-1,34*k);L.put('flag',3,-10);L.go(14*k)}},
 hole:{n:'一杆进洞',t:'别掉进洞里！让球掉进去',lv:0,w:1.1,f(L,k){L.go(24*k);L.put('hole',0);L.put('or',-3,-2,3);L.go(28*k);L.put('hole',-2.6);L.put('hole',2.6);L.go(28*k);L.put('hole',0);L.put('or',3,-2,3);L.go(12*k)}},
 nitro:{n:'风火轮大道',t:'踩满光带，一路狂飙',lv:2,w:.9,f(L,k){L.go(10);for(const x of[-3,0,3,0]){L.put('boost',x);L.put('or',x,4,3);L.go(20*k);}L.go(20*k);L.put('berry',-2.9);L.put('berry',2.9);L.go(22*k)}},
 snail:{n:'大回转',t:'转个大圈回来，贴紧里面',lv:3,w:.8,f(L,k){L.go(10);L.curve(110*k,2.5,1);L.go(16*k);L.put('wall',2.4,0,2.3);L.go(14*k);L.curve(110*k,-2.5,1);L.go(10)}}
};
/* 开场固定顺序：先认识拖动、转弯、飞跃、沙坑，之后才随机 */
const OPEN=['go','hookL','zig','fly','sand','hookR','hole'];
/* ---------- 场景：每大约一千三百米换一个 ---------- */
export const TH=['green','canyon','snow','neon'];const THL=1300;

export class Track{
 constructor(seed=1){this.rn=mul32(seed);this.P=[];this.O=[];this.S=[];this.s=0;this.h=0;this.y=0;this.X=0;this.Z=0;this.w=4.6;this.ref=0;this.i=0;this.bag=[];this.last='';this.k=1;this.oid=0;this.vg=7;this.th=0;this.thAt=THL;this.push(0,0,0);this.go(46)}
 push(kp,sl,gp){const f=this;f.P.push({x:f.X,y:f.y,z:f.Z,h:f.h,sl,k:kp,b:cl(kp*9.5,-.34,.34),w:f.w,vg:f.vg,g:gp?1:0,tn:f.tn?1:0,pit:f.pi||0,th:f.th})}
 /* 往前铺 len 米：turn 一共转多少（左为正），dy 一共升多少。头尾都是平顺的 */
 go(len,{turn=0,dy=0,gap=0,end=null,flat=0}={}){const n=Math.max(1,Math.round(len/DS)),s0=this.s;for(let i=0;i<n;i++){const u=(i+.5)/n,b=2*Math.sin(PI*u)**2,E=.2,kp=turn/(n*DS)*(flat?sm(Math.min(1,Math.min(u,1-u)/E))/(1-E):b),sl=end!=null?end*sm(u):dy/(n*DS)*b;this.h+=kp*DS;const c=Math.cos(Math.atan(sl));this.X+=-Math.sin(this.h)*DS*c;this.Z+=-Math.cos(this.h)*DS*c;this.y+=sl*DS;this.s+=DS;this.push(kp,Math.atan(sl),gap)}return s0}
 wide(len,w){const n=Math.max(2,Math.round(len/DS)),w0=this.w,v0=this.vg,v1=w<3?0:7;for(let i=0;i<n;i++){this.w=w0+(w-w0)*sm((i+1)/n);this.vg=v0+(v1-v0)*sm((i+1)/n);this.go(DS)}}
 vgTo(v,len=10){const n=Math.round(len/DS),v0=this.vg;for(let i=0;i<n;i++){this.vg=v0+(v-v0)*(i+1)/n;this.go(DS)}}
 /* 弯道：里面有一条光带，贴着走就是完美转弯 */
 curve(len,a,line,dy=0){if(dy)this.vgTo(0,8);const s0=this.go(len,{turn:a,dy,flat:1});if(line)this.O.push({id:++this.oid,t:'line',s:s0+len*.16,e:s0+len*.86,d:a>0?-1:1,x:(a>0?-1:1)*2.9});if(dy)this.vgTo(7,10)}
 hill(len,h){const n=Math.round(len/DS/2);const s0=this.s;for(let i=0;i<n*2;i++){const u=(i+.5)/(n*2),sl=h*PI/(n*2*DS)*Math.sin(PI*2*u);const c=Math.cos(Math.atan(sl));this.X+=-Math.sin(this.h)*DS*c;this.Z+=-Math.cos(this.h)*DS*c;this.y+=sl*DS;this.s+=DS;this.push(0,Math.atan(sl),0)}return s0}
 /* 断崖：上坡起跳，飞 g 米，落在比起跳点低（或高）的地方 */
 jump(g,up,dy){const s0=this.go(14,{end:up/9});this.vg=0;const a=this.s;this.go(g,{gap:1});const n=Math.round(g/DS),i1=this.P.length-1,y0=this.P[i1-n].y;for(let i=1;i<=n;i++){this.P[i1-n+i].y=y0+dy*sm(i/n);this.P[i1-n+i].sl=0}this.y=y0+dy;this.O.push({id:++this.oid,t:'jump',s:a,e:this.s,h:g*.11+1.2});this.vg=4;this.go(6);this.vg=7;return s0}
 tun(len){this.tn=1;this.go(len);this.tn=0}
 /* 半边塌掉：sd=1 右边没路，-1 左边没路 */
 pit(sd,len){this.O.push({id:++this.oid,t:'pit',s:this.s+2,e:this.s+len-2,d:sd});this.pi=sd;this.go(len);this.pi=0}
 mark(t,s,e){this.O.push({id:++this.oid,t,s,e})}
 /* 放东西：x 左右，dz 往回几米。橘子可以一次放一串 */
 put(t,x,dz=0,a,b){const s=this.s+dz;if(t==='or'){for(let i=0;i<(a||1);i++)this.O.push({id:++this.oid,t:'or',s:s+i*2.6,x,air:b==='air',inn:b==='in'})}else if(t==='wall')this.O.push({id:++this.oid,t,s,x,w:a||2,l:.45,kill:1});else if(t==='sand')this.O.push({id:++this.oid,t,s,x,w:a,l:b});else if(t==='door'||t==='mill')this.O.push({id:++this.oid,t,s,x,w:1.55,l:t==='mill'?1.5:.6});else this.O.push({id:++this.oid,t,s,x,...({berry:{w:.95,l:.85,kill:1},car:{w:1,l:1.6,kill:1,v:9+this.k*3},boost:{w:1.45,l:2.6},hole:{w:1.45,l:1.45},flag:{w:1.1,l:1},star:{w:1.2,l:1.1}}[t])})}
 pick(lv){if(this.only)return this.only[this.i%this.only.length];if(this.i<OPEN.length)return OPEN[this.i];if(!this.bag.length){for(const k in SEC){const q=SEC[k];if(q.lv<=lv&&this.rn()<q.w)this.bag.push(k)}for(let i=this.bag.length-1;i>0;i--){const j=Math.floor(this.rn()*(i+1));[this.bag[i],this.bag[j]]=[this.bag[j],this.bag[i]]}}
  /* 朝同一边转太多会绕回来撞到自己的路，这时候换另一边 */
  let k=this.bag.pop();if(k===this.last)k=this.bag.pop()||'go';const d=this.h-this.ref;if(k==='hookL'&&d>1.2)k='hookR';else if(k==='hookR'&&d<-1.2)k='hookL';return k}
 /* v 是大概的车速，lv 是难度级 */
 add(v,lv){const k=1+cl((v-21)/24,0,1.5)*.42;this.k=k;const id=this.pick(lv),s0=this.s;if(s0>=this.thAt){this.th=(this.th+1)%TH.length;this.thAt=s0+THL;this.go(20)}this.S.push({id,s:this.s,n:this.i});this.i++;SEC[id].f(this,k);this.last=id;if(id==='spin'||id==='snail')this.ref=this.h;
  /* 路一直往下，偶尔爬回来，才有上下坡的感觉 */
  this.go(26*k,{dy:this.y<-30?7:this.y>8?-5:(this.rn()-.4)*7,turn:(this.rn()-.5)*.5});if(this.i%2===0)this.put('flag',[-3,0,3][this.i/2%3],-10);return id}
 /* s 这里的骨架（中间用插值） */
 at(s,o={}){const f=cl(s/DS,0,this.P.length-1.001),i=Math.floor(f),u=f-i,a=this.P[i],b=this.P[i+1];o.x=a.x+(b.x-a.x)*u;o.y=a.y+(b.y-a.y)*u;o.z=a.z+(b.z-a.z)*u;o.h=a.h+(b.h-a.h)*u;o.sl=a.sl+(b.sl-a.sl)*u;o.b=a.b+(b.b-a.b)*u;o.w=a.w+(b.w-a.w)*u;o.k=a.k+(b.k-a.k)*u;o.g=a.g||b.g;o.tn=a.tn;o.pit=a.pit;o.th=a.th;return o}
}
/* ---------- 一局 ----------
   gap：球离车尾几米（0 就被压到，最多 30）。ph：run 平常逃 / swing 挥杆 / hunt 反过来追球 / back 球跳回来 / dead */
export const vAt=t=>21+24*(1-Math.exp(-t/100))+Math.max(0,t-160)*.03;
export class Game{
 constructor(seed,o={}){this.T=new Track(seed);this.T.only=o.only;if(o.th){this.T.th=o.th;for(const q of this.T.P)q.th=o.th}this.o=o;this.s=16;this.x=0;this.tx=0;this.vx=0;this.v=0;this.t=0;this.gap=o.gap||24;this.ph='run';this.pt=0;this.sc=0;this.mul=1;this.mt=0;this.or=0;this.fl=0;this.ang=0;this.bo=0;this.air=0;this.y=0;this.ev=[];this.hits=0;this.near=0;this.perf=0;this.jm=0;this.sh=o.sh||0;this.lv=0;this.oi=0;this.iv=0;this.rv=0;this.bx=0;this.bd=0;this.whk=0;this.sl=0;this.seen={};this.fill()}
 fill(){while(this.T.s<this.s+330)this.T.add(vAt(this.t+6),this.lv)}
 e(k,a){this.ev.push([k,a])}
 add(n){this.sc+=n*this.mul*(this.o.x2>0?2:1)}
 combo(){this.mt=5;this.cb=(this.cb||0)+1;if(this.cb>=3&&this.mul<3){this.cb=0;this.mul++;this.e('mul',this.mul)}}
 far(n){if(this.ph==='run')this.gap=Math.min(GAPM,this.gap+n)}
 steer(dx){this.tx=cl(this.tx+dx,-5,5)}
 /* 用旗子换来的反击：三面旗满了才行 */
 club(){if(this.fl<3||this.ph!=='run'||this.air)return false;this.fl=0;this.ph='swing';this.pt=0;this.e('swing');return true}
 whack(q){/* 挥杆的那一下。q 0~1 打得多准 */if(this.ph!=='swing'||this.hit)return;this.hit=1;this.q=q;this.ph='hunt';this.pt=0;this.hunt=8+q*3;this.bd=26;this.bx=0;this.whk=0;this.hit=0;this.add(300+Math.round(q*300));this.combo();this.e('whack',q)}
 die(k,o){if(this.ph==='dead')return;if(this.iv>0)return;if(this.sh>0&&k!=='ball'&&k!=='fall'){this.sh--;this.iv=1.6;if(o)o.dead=1;this.e('shield',o);return}if(this.ph!=='run'){return}this.ph='dead';this.why=k;this.e('dead',k)}
 revive(){this.ph='run';this.rv++;this.iv=2.4;this.gap=GAPM*.8;this.bo=.8;this.v*=.7;this.x=cl(this.x,-3,3);this.tx=this.x;for(const o of this.T.O)if((o.kill||o.t==='hole'||o.t==='door'||o.t==='mill')&&o.s>this.s-4&&o.s<this.s+42)o.dead=1;for(const o of this.T.O)if(o.t==='pit'&&o.s<this.s+30&&o.e>this.s-2){this.x=this.tx=-o.d*2.4}}
 step(dt){const G=this,T=G.T;if(G.ph==='dead')return 0;G.t+=dt;G.pt+=dt;G.lv=G.t<22?0:G.t<50?1:G.t<85?2:3;if(G.iv>0)G.iv-=dt;if(G.o.x2>0)G.o.x2-=dt;if(G.mt>0&&(G.mt-=dt)<=0){G.cb=0;if(G.mul>1){G.mul--;G.mt=G.mul>1?2.5:0;G.e('mul',G.mul)}}
  const f=T.at(G.s,G.f=G.f||{}),big=G.ph!=='run';
  /* 速度：越来越快；加速带、完美转弯会再冲一下；沙子拖慢 */
  let tv=vAt(G.t)*(G.bo>0?1.32:1)*(G.sl>0?.62:1)*(G.ph==='swing'?.45:G.ph==='hunt'?1.12:1);if(G.bo>0)G.bo-=dt;if(G.sl>0)G.sl-=dt;G.v+=(tv-G.v)*Math.min(1,dt*(tv<G.v?6:2.6));
  const ds=G.v*dt/(1+f.k*G.x);G.s+=ds;G.add(ds*4);
  /* 左右：车追着手指走，弯道会把车往外甩一点 */
  const lim=f.w-CARW*(big?.4:1);if(!G.air)G.tx+=f.k*G.v*dt*1.15;G.tx=cl(G.tx,-lim-.25,lim+.25);const ax=(G.tx-G.x)*13;G.vx+=(cl(ax,-17,17)-G.vx)*Math.min(1,dt*18);G.x+=G.vx*dt;G.ed=0;if(Math.abs(G.x)>lim){G.x=cl(G.x,-lim,lim);G.ed=Math.sign(G.x);if(G.vx*G.x>0)G.vx*=.3;/* 擦到边：冒火花，球靠近 */if(!G.air&&!big)G.gap-=dt*(G.o.easy?2:3.6)}
  /* 飞起来 */
  if(G.air){const j=G.jp,u=cl((G.s-j.s)/(j.e-j.s),0,1),a=T.at(j.s-.5).y,b=T.at(j.e+.5).y;G.y=a+(b-a)*u+4*j.h*u*(1-u);G.ay=(b-a)+4*j.h*(1-2*u);if(G.s>=j.e){G.air=0;G.jm++;G.y=0;const st=Math.abs(G.x)<1.5;G.far(st?9:6);G.add(st?150:80);if(st)G.combo();G.e('land',st)}}
  /* 大球：一点一点追上来，越后面越凶 */
  if(G.ph==='run'){const c=.6+Math.min(.85,G.t*.0036)+Math.min(.4,G.ang*.08);if(!G.air)G.gap-=c*dt*(G.gap>18?1.35:G.gap<7?.72:1);if(G.gap<=0){G.gap=0;if(G.iv<=0){if(G.fl>=3)G.club();else G.die('ball')}else G.gap=.5}}
  else if(G.ph==='swing'){if(G.pt>2.3)G.whack(.35)}
  else if(G.ph==='hunt'){/* 反过来：球在前面哭着逃，左躲右躲；撞上去再敲一下 */const w=T.at(G.s+G.bd).w-1.6;G.bx+=(Math.sin(G.pt*1.9)*w*.95-G.bx)*Math.min(1,dt*3.2);G.bd+=(1.6-9.5)*dt*.95;if(G.bd<3.6){if(Math.abs(G.x-G.bx)<3.1){G.whk++;G.bd=17+G.whk*1.5;G.add(150+G.whk*50);G.combo();G.e('bonk',G.whk)}else G.bd=3.6}if(G.pt>G.hunt){G.ph='back';G.pt=0;G.ang++;G.e('back',G.ang)}}
  else if(G.ph==='back'&&G.pt>1.5){G.ph='run';G.pt=0;G.gap=GAPM*.86;G.iv=.9;G.e('rage',G.ang)}
  /* 路上的东西 */
  const L=T.O;while(G.oi<L.length&&(L[G.oi].e||L[G.oi].s)<G.s-30)G.oi++;for(let i=G.oi;i<L.length;i++){const o=L[i];if(o.dead)continue;if(o.v&&o.s-G.s<95&&o.s>G.s-20)o.s-=o.v*dt;if(o.s>G.s+60)break;const d=o.s-G.s,dx=G.x-(o.x||0);
   switch(o.t){
   case'line':if(G.s>o.s&&G.s<o.e){o.on=(o.on||0)+(dx*o.d>-1.35?dt:0);o.al=(o.al||0)+dt;G.ln=dx*o.d>-1.35?1:-1}else if(!o.fin&&G.s>=o.e){o.fin=1;G.ln=0;const q=(o.on||0)/(o.al||1);if(q>.74){G.perf++;G.far(9);G.bo=1.15;G.add(120);G.combo();G.e('perfect',o)}else G.e('turn',q)}break;
   case'jump':if(!G.air&&!o.fin&&G.s>=o.s){o.fin=1;G.air=1;G.jp=o;G.e('jump',o)}break;
   case'pit':if(!G.air&&!big&&G.s>o.s&&G.s<o.e&&dx*o.d>.55){G.die('fall',o)}break;
   case'or':case'flag':case'star':{const mg=G.o.mag>0?3:0;if(Math.abs(d)<1.5&&Math.abs(dx)<(o.t==='or'?1.35:1.6)+mg&&(o.air?G.air:1)){o.dead=1;if(o.t==='or'){G.or++;G.add(10);G.e('or',o)}else if(o.t==='flag'){G.fl=Math.min(3,G.fl+1);G.add(50);G.e('flag',G.fl)}else{G.add(200);G.combo();G.e('star',o)}}break}
   case'boost':if(!G.air&&Math.abs(d)<o.l&&Math.abs(dx)<o.w&&!o.fin){o.fin=1;G.bo=1.2;G.far(5);G.add(30);G.e('boost',o)}break;
   case'sand':if(!G.air&&!big&&Math.abs(d)<o.l&&Math.abs(dx)<o.w-.1){G.sl=.12;G.gap-=dt*8;if(!o.fin){o.fin=1;G.e('sand',o)}}break;
   case'hole':if(!big&&!G.air&&Math.abs(d)<o.l*.72&&Math.abs(dx)<o.w*.78)G.die('fall',o);else if(!o.fin&&d<-(6+G.gap*.3)&&G.ph==='run'){o.fin=1;/* 球自己掉进去，卡一下 */G.far(6);G.e('plug',o)}break;
   case'door':case'mill':{if(Math.abs(d)<o.l+CARL){const ok=Math.abs(dx)<o.w-CARW+.25;if(!ok&&!o.fin){if(big){o.fin=1;o.dead=1;G.add(80);G.e('smash',o)}else{G.die('hit',o)}}}else if(!o.fin&&d<-o.l-CARL){o.fin=1;G.add(50);G.e('gate',o)}break}
   default:if(o.kill){const hx=o.w+CARW*(big?2.3:.86),hl=o.l+CARL*.9;if(Math.abs(d)<hl&&Math.abs(dx)<hx&&!(G.air&&G.y>0&&G.airOver)){if(big){o.dead=1;G.add(60);G.hits++;G.e('smash',o)}else if(!G.air)G.die('hit',o)}else if(!o.fin&&d<-hl){o.fin=1;if(!big&&Math.abs(dx)<hx+.75){G.near++;G.far(1.6);G.add(30);G.combo();G.e('near',o)}}}}}
  if(G.iv>0&&G.gap<6)G.gap=6;G.fill();return ds}
}
