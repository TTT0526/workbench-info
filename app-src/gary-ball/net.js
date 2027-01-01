/* ---------- 一起滚：真人最多 8 个，其他电脑补满 16 个 ----------
   每个人算自己的球；电脑的球、大恐龙由「说了算的人」（还在的人里座位最前面的）算。
   谁被吃，由被吃的那边说了算；爆开、吐、捡东西由做的那个人说了算，别人照做一遍。
   地图、碰不得的东西、道具、箱子、淹水、机关全部照同一个种子和同一个时钟，不用传。 */
import {makeRoom} from '../room.js';
import {MAPS,CHK,rng,burst,shed,eat,spit,launchH,bugIn,unbug,skill,getPu,openBx,drip,takeR,crumb,popH,gone,alive} from './rules.js';
import {BALLS} from './look.js';
const A64='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_',B64={};[...A64].forEach((c,i)=>B64[c]=i);
const e4=n=>A64[n>>18&63]+A64[n>>12&63]+A64[n>>6&63]+A64[n&63],d4=(s,i)=>B64[s[i]]<<18|B64[s[i+1]]<<12|B64[s[i+2]]<<6|B64[s[i+3]];
const FL=['inv','mag','spB','x2','bub','dash','slide','guard'],r2=v=>typeof v==='number'?Math.round(v*100)/100:v,now=()=>performance.now(),H=Math.hypot,N_=16,VER=2;
export function makeNet(C){let cur=null;
 const map=o=>o&&MAPS[o.map]?o.map:-1;
 const RM=makeRoom({g:'ball',code:'d2',file:'gary-ball',title:'一起滚大球',color:'#e8762c',max:8,bots:1,wait:7000,rule:'最多 8 个朋友，其他电脑补满 16 个。被吃掉就出局，最后最大的赢！',ding:()=>APP.sfx('tap'),
  opts:{map:{n:'地图',v:()=>-1,l:()=>[[-1,'随机','../pic/rand.webp'],...MAPS.map((m,i)=>[i,m.n,C.pic(m)])]}},
  me:()=>{const l=C.look();return{c:l.ch,x:[l.ch,l.hat,l.bk,C.S.bl]}},pic:p=>C.av(p.c),desc:()=>'',
  start,fast:(s,m)=>cur&&cur.recv(s,m),slow:(s,z)=>cur&&cur.slow(s,z),left:(s,n)=>cur&&cur.left(s,n),home:()=>{if(cur){cur=null;C.NET=null}/* 首页没真的打开也要打开，不然一个按钮都没有 */if(C.st!=='title'||document.getElementById('title').hidden)C.title()}});
 const ok=(l,v,d)=>l.includes(v)?v:d,bk=BALLS.map(b=>b.k);
 async function start(m,me){if(cur)cur.dead=1;const pub=!!(RM.N&&RM.N.pub),R=rng(m.sd^0x77),hu=m.l.length;const P=m.l.map((a,i)=>{const x=Array.isArray(a[3])?a[3]:[];return{hu:i,ch:ok(CHK,x[0],'gary'),hat:/^[a-z]{0,10}$/.test(x[1]||'')?x[1]||'':'',bk:/^[a-z]{0,10}$/.test(x[2]||'')?x[2]||'':'',sk:ok(bk,x[3],'orange'),nm:RM.nm(a[1])}});
  /* 电脑的名字和样子也照种子，每个人看到的一样 */const NM='包子 阿旺 豆豆 小胖 团子 汤圆 毛毛 大壮 可乐 布丁 土豆 皮皮 年糕 奶茶 阿福 花卷 丸子 栗子 雪糕 饭团'.split(' ');for(let i=P.length;i<N_;i++){const j=Math.floor(R()*NM.length);P.push({hu:-1,ch:CHK[Math.floor(R()*5)],sk:bk[Math.floor(R()*15)],nm:NM.splice(j,1)[0]})}
  const mi=map(m.o)>=0?map(m.o):Math.floor(rng(m.sd^0x3C)()*MAPS.length);
  const n=cur=mk(m,me,hu,pub);C.NET=n;const q=await C.begin({sd:m.sd,map:MAPS[mi].k,P,me,seat:me,T:210,bk:.95});n.attach(C.W);C.next();
  const left=()=>m.at-SOC.now();const ms=Math.max(900,Math.min(2300,left()-2300));if(left()>1500){if(!await C.intro(q,{ms,n:Math.max(0,Math.min(3,Math.floor((left()-ms-400)/560)))}))return}if(cur!==n||n.dead)return;document.getElementById('hud').hidden=false;C.go_()}
 function mk(m,me,hu,pub){const n={m,me,pub,sq:0,sf:0,seq:[],ei:0,ev:[],es:[],tk:[],tn:0,tr:[],gone:{},yl:0,yd:[],lr:0,W:null,dead:0,
  T:()=>(SOC.now()-m.at)/1000,
  /* 刚切回来、刚连上的人先让一让（yl 让到第几秒）：他手机里的那一局是旧的，先照别人的对好 */
  boss(){const t=n.T();let f=-1;for(let s=0;s<hu;s++)if(!n.gone[s]&&(s===me||RM.live(s)&&RM.gap(s)<3500)){if(!((s===me?n.yl:n.yd[s])>t))return s;if(f<0)f=s}return f<0?me:f},
  own(){const W=n.W,b=n.boss()===me;for(const p of W.B){if(p.i<hu&&p.i!==me){const aw=n.gone[p.i]||!RM.live(p.i)||RM.gap(p.i)>5500;p.bot=aw?1:0}const r=p.i===me?0:p.bot&&b?0:1;if(p.rm&&!r){/* 接手：从最后知道的样子接着滚 */p.v=p.r**3;p.tg=null;p.tt=0;p.stuck=0;if(p.in>=0)p.inT=Math.max(p.inT,.5)}p.rm=r}n.b=b},
  attach(W){n.W=W;W.own=0;W.seat=me;W.net={move:(b,dt)=>move(W,b,dt)};W.tx=(...a)=>{n.ev.push([++n.ei,now(),a.map(r2)]);n.hot=1};W.tk=(b,o)=>{n.tk.push(e4((o.id<<5|b.i)));n.tn++;if(n.tk.length>600)n.tk.splice(0,300)};for(const b of W.B){b.la=now();b.tx=b.x;b.tz=b.z;b.tr=b.r}n.own()},
  tick(raw){const W=n.W;if(!W||n.dead)return false;const t=n.T();if(t<0)return false;if(t-W.t>3)n.yl=t+8;if(Math.abs(t-W.t)>.4)W.t=Math.min(W.T-.001,t);else W.t+=(t-W.t)*.04;const q=now();if(q-n.ow>400||!n.ow){n.ow=q;n.own()}if(q-n.sf>(n.hot?85:130)){n.sf=q;n.send()}return true},
  pack(){const W=n.W,q=now();n.ev=n.ev.filter(e=>q-e[1]<2800);let l=0;const E=[];for(let i=n.ev.length-1;i>=0;i--){const e=[n.ev[i][0],...n.ev[i][2]];l+=JSON.stringify(e).length+1;if(l>1150)break;E.unshift(e)}
   return[m.i,++n.sq,W.B.filter(b=>!b.rm&&!b.out).map(b=>[b.i,Math.round(b.x*40),Math.round(b.z*40),Math.round(b.vx*20),Math.round(b.vz*20),Math.round(b.r*1000),Math.round(b.y*20),FL.reduce((a,k,i)=>a|(b[k]>0?1<<i:0),0)|(b.bug?256:0)|(b.in+1)<<9,b.n]),n.tn,n.tk.slice(-150).join(''),E,n.b&&W.w.rx?W.w.rx.map(x=>x.off>0?0:[Math.round(x.x*10),Math.round(x.z*10),Math.round(x.a*50)]):0,/* 谁出局了、我让到第几秒 */W.B.reduce((a,b)=>a|(b.out?1<<b.i:0),0),n.yl>n.T()?Math.round(n.yl):0]},
  send(){n.hot=0;const p=n.pack();let s=JSON.stringify(p);if(s.length>2950){p[4]=p[4].slice(-240);s=JSON.stringify(p)}RM.fast(s)},
  recv(s,p){const W=n.W;if(!W||n.dead||!(p[1]>(n.seq[s]||0))||!Array.isArray(p[2]))return;n.seq[s]=p[1];const q=now();n.yd[s]=+p[8]||0;
   {let re=0;/* 同时好久没收到每个人的：断线的是我自己 */if(n.lr&&q-n.lr>5500){re=1;let c=0;for(let i=0;i<hu;i++)if(i!==me&&n.gone[i]!==2)c++;if(c>1)n.yl=n.T()+8}n.lr=q;/* 以为他走了，其实回来了：还给他自己滚 */if(n.gone[s]===1&&RM.live(s)){n.gone[s]=0;re=1;const b=W.B[s];if(b)C.feed(C.esc(b.nm||'朋友')+' 回来了')}if(re)n.own()}
   const bs=s===n.boss(),say=i=>i===s||bs&&(i>=hu||W.B[i].bot);
   /* 我这边以为出局、其实还在滚的，放回来 */for(const a of p[2]){const b=W.B[a[0]];if(!b||!b.out||b.i===me||!say(b.i)||W.t-b.ot<2.5)continue;alive(W,b);b.rm=1;b.x=b.tx=a[1]/40;b.z=b.tz=a[2]/40;b.r=b.tr=a[5]/1000;b.v=b.r**3}
   for(const a of p[2]){const b=W.B[a[0]];if(!b||b.out||!b.rm||b.i<hu&&!b.bot&&b.i!==s)continue;b.tx=a[1]/40;b.tz=a[2]/40;b.vx=a[3]/20;b.vz=a[4]/20;b.tr=a[5]/1000;b.ty=a[6]/20;b.la=q;const f=a[7];FL.forEach((k,i)=>b[k]=f>>i&1?Math.max(.45,k==='bub'||k==='guard'?.45:0):0);b.bug=f>>8&1;const h=(f>>9)-1;if(h<0&&b.in>=0&&b.inT<3){b.in=-1}b.n=a[8];if(b.first===undefined){b.first=1}}
   /* 谁吃了哪样东西 */const c=p[3],w=p[4].length/4,a0=n.tr[s]===undefined?c-w:n.tr[s];for(let i=Math.max(a0,c-w);i<c;i++){const v=d4(p[4],(i-(c-w))*4),b=W.B[v&31];if(b&&b.rm)takeR(W,b,v>>5)}n.tr[s]=Math.max(c,n.tr[s]||0);
   W.nap=1;try{for(const e of p[5]){if(!(e[0]>(n.es[s]||0)))continue;n.es[s]=e[0];apply(W,e,s)}}catch(x){console.warn('net',x)}W.nap=0;
   /* 断线那几秒里出局的，照名单补上 */if(p[7]>0)for(const b of W.B)if(p[7]>>b.i&1&&!b.out&&b.i!==me&&say(b.i)){const k=W.king===b.i;gone(W,b);W.ev.push(['eat',{a:null,b,king:k}])}
   if(Array.isArray(p[6])&&!n.b&&W.w.rx)p[6].forEach((a,i)=>{const x=W.w.rx[i];if(!x)return;if(!a){if(!(x.off>0))x.off=2;return}const X=a[0]/10,Z=a[1]/10;if(x.off>0||H(X-x.x,Z-x.z)>12){x.x=X;x.z=Z;x.off=0}else{x.x+=(X-x.x)*.35;x.z+=(Z-x.z)*.35}x.a=a[2]/50})},
  /* gone：1 没消息了（回来还算他的） 2 自己按了离开 */left(s,nm,q){const W=n.W;if(n.gone[s]){if(q)n.gone[s]=2;return}n.gone[s]=q?2:1;if(!W||n.dead)return;const b=W.B[s];if(b&&!b.out)C.feed(C.esc(b.nm||nm||'朋友')+' 离开了，电脑接着滚');n.own()},
  /* 时间到：各自报最后多大，再一起排名次 */final(cb){const W=n.W;RM.slow([m.i,W.B.filter(b=>!b.rm&&!b.out).map(b=>[b.i,Math.round(b.r*1000)])]);n.send();setTimeout(()=>{if(!n.dead)cb()},1500)},
  slow(s,z){const W=n.W;if(!W||!Array.isArray(z)||z[0]!==m.i||!Array.isArray(z[1]))return;for(const[i,r]of z[1]){const b=W.B[i];if(b&&b.rm&&!b.out){b.r=b.tr=r/1000;b.v=b.r**3}}},
  /* out：回首页，房间也离开；不然房间一直占着，「开始」「找朋友玩」都按不动 */quit(out){if(n.dead)return;n.ev.push([++n.ei,now(),['Q']]);if(n.W)n.send();n.dead=1;if(cur===n)cur=null;const W=n.W;if(W){W.tx=null;W.net=null;W.tk=null}RM.over();/* 马上离开，别人那边会收到，电脑接手 */if(pub)RM.leave();else if(out){/* 别的朋友还在打：只拿走自己的，房间留给他们打完 */if(RM.N)RM.N.ph='play';RM.leave()}n.out=1},
  back(){setTimeout(()=>RM.back(),60)}};
 function apply(W,e,s){const B=W.B,b=B[e[2]];switch(e[1]){
  case'x':if(b&&b.rm&&!b.out){b.r=e[9];b.v=b.r**3;burst(W,b,e[3],e[4],e[5],e[6],e[7],e[8])}return;
  case'm':if(b&&b.rm&&!b.out)shed(W,b,e[3],e[4],e[5],e[6],e[7]);return;
  case'e':{const v=B[e[3]];if(v&&!v.out&&v.rm&&(v.i===s||v.bot||v.i>=hu))eat(W,b||null,v,e[4]);else if(v&&!v.out&&v.i===me&&n.boss()!==me&&RM.gap(s)<2000&&b)eat(W,b,v,e[4]);return}
  case'c':{const c=W.cr.find(c=>c.id===e[3]);if(c){c.off=1;if(b)W.ev.push(['crumb',{b,c}])}return}
  case's':if(b&&b.rm&&!b.out)spit(W,b,e[3],e[4],e[5],e[6],e[7],e[8]);return;
  case'h':if(W.hz[e[2]])launchH(W,W.hz[e[2]],e[3],e[4],e[5],e[6],e[7]);return;
  case'k':if(b&&b.rm&&!b.out)skill(W,b);return;case'u':if(b&&b.rm)getPu(W,b,e[3]);return;case'o':if(b&&b.rm)openBx(W,b,e[3],e[4]);return;case'd':if(b&&b.rm)drip(W,b,e[3],e[4],e[5],e[6]);return;
  case'b':{const a=B[e[3]];if(b&&a&&!b.out&&!a.out&&b.rm)bugIn(W,b,a);return}case'r':if(b&&b.in>=0)unbug(W,b,e[3]>=0?1:0);return;
  case'g':if(b&&b.rm){b.bug=e[3];W.ev.push([e[3]?'bug':'bugoff',{b}])}return;case'q':{const x=W.w.rx&&W.w.rx[e[2]],p=B[e[3]];if(x&&p){x.off=16;W.ev.push(['rex',{b:p,x}])}return}
  case'p':{const h=W.hz[e[3]];if(b&&b.rm&&h)popH(W,b,h);return}case'j':return;case'Q':n.left(s,'',1);return}}
 return n}
 /* 别人的球：照他送来的位置和速度，自己补中间 */
 function move(W,b,dt){for(const k of FL)if(b[k]>0)b[k]-=dt;if(b.in>=0){const a=W.B[b.in];if(a&&!a.out){b.x=a.x;b.z=a.z;b.y=a.y;b.inT-=dt;if(b.inT<-1){b.in=-1}return}b.in=-1}
  const g=Math.min(.55,(now()-b.la)/1000),X=b.tx+b.vx*g,Z=b.tz+b.vz*g,ox=b.x,oz=b.z,d=H(X-ox,Z-oz),k=d>14+b.r*3?1:1-Math.exp(-dt*9);b.x+=(X-ox)*k;b.z+=(Z-oz)*k;b.r+=((b.tr||b.r)-b.r)*Math.min(1,dt*7);b.v=b.r**3;b.mx=Math.max(b.mx,b.r);if(W.M.rule==='step')b.gy=W.hAt?W.hAt(b.x,b.z):b.gy;b.y+=((b.ty||0)-b.y)*Math.min(1,dt*12);const mx=b.x-ox,mz=b.z-oz,l=H(mx,mz);if(l>b.r*.004&&k<1)b.a+=Math.atan2(Math.sin(Math.atan2(mx,mz)-b.a),Math.cos(Math.atan2(mx,mz)-b.a))*Math.min(1,dt*9)}
 return{RM,open:h=>RM.open(h),entry:()=>RM.entry(),
  /* own：自己选了地图，只跟也选这张的人一起；没选的，大家排同一队 */quick({again,map:mk_,own,solo}){const i=MAPS.findIndex(m=>m.k===mk_);RM.quick({k:(own?'bl'+mk_:'ball')+VER,v:VER,wait:again?3600:8000,need:2,opts:{map:i},text:own?'正在找也想去「'+MAPS[i].n+'」的人…':'正在找一起滚的人…',solo})}}}
