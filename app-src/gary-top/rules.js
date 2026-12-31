/* ---------- 规则：不碰画面，电脑可以自己打几千场来调平衡 ----------
   碗形的场，半径 5；转速(sp)掉到 0 就倒，被撞出缺口就出场。 */
const TY={a:{n:'攻击',e:'⚔️',c:'#e8402a',d:'撞得最痛'},d:{n:'防守',e:'🛡️',c:'#2f7fe0',d:'撞不动，也不怕痛'},s:{n:'持久',e:'⏳',c:'#2fa84a',d:'转得最久'},b:{n:'平衡',e:'⭐',c:'#e8a01a',d:'什么都会一点'}};
/* 五行：KE 谁克谁，SG 谁生谁（上一回合生这一回合，开场就有怒气） */
const EL={j:{n:'金',c:'#e0a812',x:0xffd23a,d:'金刀砍木'},m:{n:'木',c:'#3fa82f',x:0x7aea4a,d:'树根穿土'},w:{n:'水',c:'#1f8fe8',x:0x4ac0ff,d:'大水灭火'},h:{n:'火',c:'#ee4420',x:0xff5a1a,d:'烈火熔金'},t:{n:'土',c:'#a8692c',x:0xd89a52,d:'土墙挡水'}},KE={j:'m',m:'t',t:'w',w:'h',h:'j'},SG={j:'w',w:'m',m:'h',h:'t',t:'j'},RLY=35;
const TIP={a:['冲刺脚','跑得最快'],d:['稳重脚','不快不慢，很稳'],s:['长跑脚','转得最久'],b:['万能脚','样样都有一点']};
const RAR=[{n:'普通',c:'#8f99a6'},{n:'稀有',c:'#2f8cf0'},{n:'史诗',c:'#a04fe8'},{n:'传说',c:'#f0901a'},{n:'神话',c:'#f0305a'}];
/* t 类型，r 稀有度，p 橘子价，$ 真钱价，k 绝招，co 颜色，sh 外形，d 介绍 */
const TOPS=[
 {k:'orange',el:'m',n:'小橘陀',t:'b',r:0,p:0,s:'dash',co:[0xff8a1f,0x3fae4a,0xfff0c8],sh:'petal',nb:6,d:'Gary 用橘子皮做的第一颗陀螺'},
 {k:'pan',el:'j',n:'铁锅盖',t:'d',r:0,p:500,s:'shield',co:[0x5a6470,0xb8c2cc,0xd8442e],sh:'round',nb:8,d:'从 Dave 的厨房借来的，没打算还'},
 {k:'donut',el:'t',n:'甜甜圈',t:'s',r:0,p:500,s:'heal',co:[0xff8fc0,0xe0a050,0xfff4d8],sh:'wave',nb:10,d:'糖霜很滑，所以转得久'},
 {k:'chili',el:'h',n:'小辣椒',t:'a',r:0,p:600,s:'dash',co:[0xe02a1a,0x2f9a3a,0xffd23a],sh:'saw',nb:3,d:'脾气不好，看到人就撞'},
 {k:'sushi',el:'t',n:'寿司卷',t:'s',r:1,p:1400,s:'heal',co:[0x1f3a2a,0xf6f4ea,0xff7a4a],sh:'round',nb:12,d:'海苔包得很紧，越转越稳'},
 {k:'cactus',el:'m',n:'仙人掌',t:'d',r:1,p:1500,s:'quake',co:[0x3f9a4a,0x2a6a3a,0xff6aa0],sh:'star',nb:10,d:'谁碰谁痛'},
 {k:'wave',el:'w',n:'大浪花',t:'b',r:1,p:1500,s:'tide',co:[0x2a8fe0,0xe8f8ff,0x1fd0d8],sh:'wave',nb:5,d:'把人卷起来，丢到旁边去'},
 {k:'mill',el:'t',n:'老石磨',t:'d',r:1,p:1700,s:'quake',co:[0x8a8f96,0x6a5a4a,0xd8c8a0],sh:'gear',nb:8,d:'老奶奶磨豆浆用的，超级重'},
 {k:'cone',el:'w',n:'冰淇淋',t:'s',r:1,p:1800,s:'ice',co:[0xbfeee6,0xe8b46a,0xff9ac0],sh:'petal',nb:5,d:'冻得你动不了'},
 {k:'burger',el:'t',n:'大汉堡',t:'b',r:1,p:1900,s:'giant',co:[0xd8892f,0x4fae3a,0xe0382a],sh:'round',nb:9,d:'吃饱就变大'},
 {k:'saw',el:'j',n:'飞锯',t:'a',r:2,p:4200,s:'clone',co:[0xd0d8e2,0xe8402a,0x23262e],sh:'saw',nb:9,d:'分成好几片一起锯过来'},
 {k:'turtle',el:'w',n:'玄武甲',t:'d',r:2,p:4400,s:'shield',co:[0x2f8f6a,0x1f4a3a,0xf0d050],sh:'hex',nb:6,d:'缩起来就谁也打不动'},
 {k:'drum',el:'h',n:'雷鼓',t:'a',r:2,p:4600,s:'bolt',co:[0x7a3fe0,0xffe04a,0x2a1f5a],sh:'star',nb:4,d:'敲一下，打一道雷'},
 {k:'fan',el:'m',n:'龙卷扇',t:'s',r:2,p:4600,s:'tornado',co:[0x1fc0a8,0xe8fff8,0x0f6a7a],sh:'blade',nb:4,d:'夏天很凉，对手很慌'},
 {k:'cube',el:'w',n:'水晶方',t:'b',r:2,p:4800,s:'ice',co:[0x6ae0ff,0xffffff,0x3a6ae0],sh:'hex',nb:4,d:'整颗是冰雕出来的'},
 {k:'magnet',el:'j',n:'磁铁王',t:'d',r:2,p:5000,s:'magnet',co:[0xe0302a,0xe8ecf2,0x3a3f4a],sh:'claw',nb:2,d:'过来，你给我过来'},
 {k:'phoenix',el:'h',n:'火凤凰',t:'a',r:3,p:12000,$:9.9,s:'fire',co:[0xff5a1a,0xffc83a,0xb81a1a],sh:'wing',nb:3,d:'翅膀一张，整个场都在烧'},
 {k:'icedragon',el:'w',n:'冰霜龙',t:'d',r:3,p:12000,$:9.9,s:'ice',co:[0x5ac8ff,0xeafaff,0x2a5ac0],sh:'claw',nb:4,d:'北边冰湖底下睡了一百年'},
 {k:'moon',el:'j',n:'月光轮',t:'s',r:3,p:13000,$:9.9,s:'heal',co:[0x5a4fc0,0xfff0b0,0x231f5a],sh:'moon',nb:3,d:'月亮不下山，它就不会停'},
 {k:'lion',el:'j',n:'黄金狮',t:'b',r:3,p:14000,$:9.9,s:'quake',co:[0xf0b020,0xfff0b8,0xa82a1a],sh:'petal',nb:8,d:'吼一声，全场都要抖'},
 {k:'galaxy',el:'t',n:'银河眼',t:'s',r:4,p:32000,$:19.9,s:'magnet',co:[0x3a1fa0,0x5ae0ff,0xff5ad8],sh:'moon',nb:4,d:'里面装着一整个银河'},
 {k:'thunder',el:'m',n:'雷霆龙王',t:'a',r:4,p:32000,$:19.9,s:'bolt',co:[0x1a2a5a,0xffe04a,0x4ac8ff],sh:'claw',nb:3,d:'龙一睁眼，天就黑了'},
 {k:'fox',el:'h',n:'九尾狐',t:'d',r:4,p:34000,$:19.9,s:'fire',co:[0xfff4ee,0xff4a6a,0xffb04a],sh:'blade',nb:9,d:'九条尾巴，九团狐火'},
 {k:'god',el:'m',n:'橘子神',t:'b',r:4,p:36000,$:19.9,s:'rain',co:[0xffa01a,0xfff0a0,0x3fc04a],sh:'wing',nb:6,d:'传说每一颗橘子都是它生的'}];
/* 搭配：上盖管攻击和防守，核心管五行和绝招，脚管速度和耐力。三个都一样就是原装。写成 ~abc 三个字母，对战时传得快 */
const CMP={},ch=k=>String.fromCharCode(97+TOPS.findIndex(t=>t.k===k)),bk=(r,c,t)=>r===c&&c===t?r:'~'+ch(r)+ch(c)+ch(t),PT=k=>{if(typeof k!=='string')return null;if(k[0]!=='~')return TOPS.some(t=>t.k===k)?[k,k,k]:null;if(k.length!==4)return null;const a=[...k.slice(1)].map(c=>TOPS[c.charCodeAt(0)-97]);return a.every(Boolean)?a.map(t=>t.k):null};
const TP=k=>{if(typeof k!=='string')return;if(k[0]!=='~')return TOPS.find(t=>t.k===k);if(CMP[k])return CMP[k];const p=PT(k);if(!p)return;const[a,c,t]=p.map(q=>TOPS.find(x=>x.k===q));return CMP[k]={k,mix:1,rg:a.k,n:a.n+'·'+EL[c.el].n,t:a.t,tt:t.t,el:c.el,s:c.s,r:Math.round((a.r+c.r+t.r)/3),rr:(a.r+c.r+t.r)/3,p:0,co:[a.co[0],a.co[1],c.co[2]],sh:a.sh,nb:a.nb,d:a.n+'的上盖、'+c.n+'的核心、'+t.n+'的脚'}};
/* 现成的搭配 */
const REC=[{n:'急冲小子',k:['chili','orange','chili'],d:'便宜又快，追着人撞'},{n:'不倒翁',k:['pan','donut','donut'],d:'撞不动，又转得久'},{n:'冰墙',k:['mill','cone','sushi'],d:'先冻住，再慢慢磨'},{n:'浪里飞锯',k:['saw','wave','chili'],d:'一锯一浪，全推出场'},{n:'雷电乌龟',k:['turtle','drum','fan'],d:'缩着打雷，谁都没办法'},{n:'黑洞',k:['magnet','magnet','saw'],d:'吸过来，再追上去'},{n:'火山狮',k:['lion','phoenix','moon'],d:'又壮又烫，还停不下来'},{n:'灭火专家',k:['phoenix','icedragon','thunder'],d:'冻住你，再狠狠撞一下'}];
const SKL={dash:['火箭冲','朝对手冲过去，这一下痛两倍'],shield:['铁壁','2.6 秒内几乎撞不动，还会弹开对手'],heal:['再转一圈','马上补回转速'],quake:['震地','把旁边的人全部震开'],fire:['火圈','身边烧一圈火，靠近就掉转速'],ice:['冰冻','把对手冻住，不能动'],bolt:['落雷','天上打雷，直接劈在对手头上'],magnet:['大吸力','把对手吸过来，再一次弹飞'],clone:['分身','分出三颗小陀螺一起撞'],giant:['变巨大','变大变重 4.5 秒'],tide:['大浪','一道大浪把旁边的人冲出去'],tornado:['龙卷风','把对手卷到场边'],rain:['橘子雨','天上掉橘子砸对手']};
const ST={a:[1.105,.965,.96,1.08],d:[1,1.05,1,.94],s:[.97,1.03,1.08,.98],b:[1.01,1.01,1.01,1]},UPM=10,RP=.018,LP=.022;
const stat=(t,lv=1)=>{const m=1+(t.rr??t.r)*RP+(lv-1)*LP,q=ST[t.tt||t.t];return{atk:ST[t.t][0]*m,def:ST[t.t][1]*m,sta:q[2]*m,spd:q[3]*(1+(m-1)*.4)}};
const em=(a,b)=>KE[a]===b?1.075:KE[b]===a?.935:1;
const AR=5,GAPS=[Math.PI/2,Math.PI/2+2.0944,Math.PI/2-2.0944],GW=.43,adf=(a,b)=>Math.abs(Math.atan2(Math.sin(a-b),Math.cos(a-b))),inGap=(a,w=GW)=>GAPS.some(g=>adf(a,g)<w);
/* o: k 陀螺，lv 等级，tm 队伍，ai 电脑的本事 0~1（没有就是玩家） */
function mkTop(o){const t=TP(o.k),s=o.fair?stat({t:t.t,tt:t.tt,r:2},5):stat(t,o.lv);return{...o,t,s,el:t.el,x:0,y:0,vx:0,vy:0,sp:0,mx:100,r:.62,m:t.t==='d'?1.06:1,en:o.en||0,dc:0,ix:0,iy:0,f:{},hx:0,tilt:0,think:Math.random()*.3,dl:0,buf:o.buf||1}}
function mkB(L,o={}){const B={L,ev:[],t:0,ice:o.ice||0,lava:o.lava||0,wild:o.wild||0,inf:o.inf||0,pks:o.pks||0,gv:o.gv||0,hot:o.hot||0,ga:0,pk:[],pt:2.2,rains:[],lv:0,end:0,pc:{},id:0};L.forEach((p,i)=>{p.id=i});B.id=L.length;return B}
/* q 0~1 是拉绳的准度 */
function launch(B,p,q,a,rr=3.4){p.x=Math.cos(a)*rr;p.y=Math.sin(a)*rr;const v=2.6+q*2.2;p.vx=-Math.sin(a)*v*.8-Math.cos(a)*v*.45;p.vy=Math.cos(a)*v*.8-Math.sin(a)*v*.45;p.sp=p.mx*(.74+.26*q);if(q>.93)p.en=Math.max(p.en,35);p.live=1}
const foes=(B,p)=>B.L.filter(q=>q.live&&q.tm!==p.tm&&!q.mini),near1=(B,p)=>foes(B,p).sort((a,b)=>Math.hypot(a.x-p.x,a.y-p.y)-Math.hypot(b.x-p.x,b.y-p.y))[0];
const E=(B,e,p,o={})=>B.ev.push({e,p,...o});
function hurt(B,p,n,by){if(!p.live||p.f.ghost>0)return;if(p.f.shield>0)n*=.18;if(p.god)n*=.25;if(by)n*=em(by.el,p.el);p.sp-=n;p.hit=1;p.last=by;p.lastT=B.t;p.en=Math.min(100,p.en+n*2.3);if(by&&by.live)by.en=Math.min(100,by.en+n*2.5)}
/* 冲：手指朝着对手（差不到 25 度）会帮你瞄准；越偏帮得越少，偏过 55 度就完全听手指的，这一下算「闪」：0.34 秒内被撞到不痛也不飞 */
function dash(B,p){if(p.dc>0||!p.live||p.f.ice>0)return 0;const q=near1(B,p);let dx=p.ix,dy=p.iy,side=0;if(q&&Math.hypot(dx,dy)<.2){dx=q.x-p.x;dy=q.y-p.y}else if(q){const a=q.x-p.x,b=q.y-p.y,l=Math.hypot(a,b)||1,m=Math.hypot(dx,dy),ang=Math.acos(Math.max(-1,Math.min(1,(dx*a+dy*b)/(m*l))))*57.296,k=.45*Math.max(0,Math.min(1,(55-ang)/30));side=ang>=55&&l<4.4?1:0;dx=dx/m*(1-k)+a/l*k;dy=dy/m*(1-k)+b/l*k}const l=Math.hypot(dx,dy)||1,v=6.4*p.s.spd;p.vx=p.vx*.3+dx/l*v;p.vy=p.vy*.3+dy/l*v;p.f.dash=.42;p.dc=B.wild?1.1:2.4;p.sp-=.9;if(side){p.f.dodge=.34;p.dg=0}E(B,'dash',p,{side});return 1}
const dodged=(B,p,by)=>{if(p.dg)return;p.dg=1;p.en=Math.min(100,p.en+14);p.dc=Math.min(p.dc,.9);E(B,'dodge',p,{by})};
function skill(B,p){if(p.en<100||!p.live||p.f.ice>0)return 0;p.en=0;const s=p.t.s,q=near1(B,p),A=p.s.atk;E(B,'skill',p,{s,q});
 if(s==='dash'){p.f.dash=.7;p.f.pow=.8;if(q){const l=Math.hypot(q.x-p.x,q.y-p.y)||1;p.vx=(q.x-p.x)/l*10;p.vy=(q.y-p.y)/l*10}}
 else if(s==='shield')p.f.shield=2.9;else if(s==='heal'){p.sp=Math.min(p.mx,p.sp+8.5*p.s.sta)}
 else if(s==='quake'){for(const o of foes(B,p)){const dx=o.x-p.x,dy=o.y-p.y,l=Math.hypot(dx,dy)||1;if(l<4.6){const k=(1-l/7)*8.6/o.s.def;o.vx+=dx/l*k;o.vy+=dy/l*k;hurt(B,o,10.5*A/o.s.def,p)}}p.f.quake=.4}
 else if(s==='tide'){for(const o of foes(B,p)){const dx=o.x-p.x,dy=o.y-p.y,l=Math.hypot(dx,dy)||1;if(l<5){const r=Math.hypot(o.x,o.y)||1,k=(1-l/9)*7.2/o.s.def;o.vx+=(dx/l*.55+o.x/r*.45)*k;o.vy+=(dy/l*.55+o.y/r*.45)*k;hurt(B,o,12.5*A/o.s.def,p)}}}
 else if(s==='fire')p.f.fire=4.6;else if(s==='ice'){if(q){q.f.ice=1.9;hurt(B,q,9.5*A/q.s.def,p);q.vx*=.2;q.vy*=.2}}
 else if(s==='bolt'){if(q){hurt(B,q,9.3*A/q.s.def,p);const a=Math.atan2(q.y,q.x);q.vx+=Math.cos(a)*2.6;q.vy+=Math.sin(a)*2.6;q.f.stun=.5}}
 else if(s==='magnet')p.f.magnet=1.3;else if(s==='giant')p.f.giant=4.5;else if(s==='tornado'){if(q){q.f.torn=1.15;q.f.tb=p;hurt(B,q,10*A/q.s.def,p)}}
 else if(s==='clone'){for(let i=0;i<3;i++){const c=mkTop({k:p.k,lv:p.lv,tm:p.tm,ai:.7});c.mini=1;c.r=.34;c.m=.4;c.life=4.2;c.own=p;const a=i*2.094+Math.random();c.x=p.x+Math.cos(a)*.8;c.y=p.y+Math.sin(a)*.8;c.vx=Math.cos(a)*3;c.vy=Math.sin(a)*3;c.sp=100;c.live=1;c.id=B.id++;B.L.push(c);E(B,'born',c)}}
 else if(s==='rain'){for(let i=0;i<9;i++)B.rains.push({t:.25+i*.17,p,q})}return 1}
function brain(B,p,dt){const k=p.ai;p.think-=dt;const q=near1(B,p);if(!q){p.ix=p.iy=0;return}if(p.think<=0){p.think=.36-.24*k+Math.random()*.2;const r=Math.hypot(p.x,p.y),dx=q.x-p.x,dy=q.y-p.y,l=Math.hypot(dx,dy)||1,dgr=inGap(Math.atan2(p.y,p.x)-B.ga,.55)&&r>3.1;let tx=0,ty=0;
  const run=(p.t.tt||p.t.t)==='s'&&p.sp>q.sp+4&&k>.35;if(dgr||r>3.9){tx=-p.x/r;ty=-p.y/r}else if(run){tx=-dx/l*.7-p.x*.18-dy/l*.5;ty=-dy/l*.7-p.y*.18+dx/l*.5}else{tx=dx/l;ty=dy/l}
  /* 道具比对手近，就先去拿 */if(B.pk.length&&!dgr&&r<=3.9&&k>.15){let o=null,d=9;for(const q of B.pk){const e=Math.hypot(q.x-p.x,q.y-p.y);if(e<d){d=e;o=q}}if(o&&d<l*1.15+.4){tx=(o.x-p.x)/(d||1);ty=(o.y-p.y)/(d||1)}}
  const w=(1-k)*1.5;p.ix=(tx+(Math.random()-.5)*w)*(.45+.55*k);p.iy=(ty+(Math.random()-.5)*w)*(.45+.55*k);
  if(p.mini)return;if(p.dc<=0&&k>.4&&q.f.dash>0&&l<3&&Math.random()<k*k*.34){const s=Math.random()<.5?1:-1;p.ix=-dy/l*s;p.iy=dx/l*s;dash(B,p);return}const behind=(p.x*dx+p.y*dy)>0;if(p.dc<=0&&!run&&l<3.4&&Math.random()<(.25+.6*k)*(behind?1.3:.7))dash(B,p);
  if(p.en>=100&&Math.random()<.2+.6*k){const s=p.t.s;if(!((s==='quake'||s==='tide'||s==='fire'||s==='magnet')&&l>3)&&!(s==='heal'&&p.sp>p.mx*.83))skill(B,p)}}}
const PKS=['spin','rage','fast','guard'];
function step(B,dt){B.t+=dt;const L=B.L;if(B.gv)B.ga+=B.gv*dt;
 /* 道具回合：场上冒出道具，谁先碰到谁拿 */if(B.pks&&!B.end&&!B.g){B.pt-=dt;if(B.pt<=0&&B.pk.length<2){B.pt=3.2+Math.random()*2;const a=Math.random()*6.283,r=.7+Math.random()*2.5,o={x:Math.cos(a)*r,y:Math.sin(a)*r,k:PKS[Math.floor(Math.random()*4)],t:0,id:B.pi=(B.pi||0)+1};B.pk.push(o);E(B,'pkNew',null,{o})}
  for(const o of B.pk){o.t+=dt;if(o.t>.4)for(const p of L)if(p.live&&!p.mini&&Math.hypot(p.x-o.x,p.y-o.y)<p.r+.42){o.off=1;if(o.k==='spin')p.sp=Math.min(p.mx,p.sp+13);else if(o.k==='rage')p.en=Math.min(100,p.en+45);else if(o.k==='fast'){p.f.fast=3.2;p.dc=0}else p.f.shield=1.7;E(B,'pick',p,{o});break}if(o.t>9)o.off=1}B.pk=B.pk.filter(o=>!o.off)}
for(const p of L)if(p.live){const f=p.f;for(const k in f)if(typeof f[k]==='number'&&f[k]>0)f[k]=Math.max(0,f[k]-dt);p.dc=Math.max(0,p.dc-dt);if(!p.mini)p.en=Math.min(100,p.en+(B.wild?9:2.6)*(B.hot?2.2:1)*dt);if(!B.g&&p.life!=null&&(p.life-=dt)<=0){p.live=0;E(B,'gone',p);continue}
  if(f.dodge>0&&!p.dg)for(const q of foes(B,p)){const dx=q.x-p.x,dy=q.y-p.y,l=Math.hypot(dx,dy);if(l<1.9&&(q.f.dash>0||Math.hypot(q.vx,q.vy)>4.2)){dodged(B,p,q);break}}
  if(p.ai!=null&&!B.g)brain(B,p,dt);const w=p.sp/p.mx,r=Math.hypot(p.x,p.y),R_=.62*(p.mini?.55:1)*(f.giant>0?1.6:1);p.r+=(R_-p.r)*Math.min(1,dt*8);
  let ax=-p.x*4.4,ay=-p.y*4.4;ax+=-p.y*.9*w;ay+=p.x*.9*w;const im=Math.hypot(p.ix,p.iy),g=im>1?1/im:1,S=f.ice>0||f.stun>0?0:9.2*p.s.spd*(.5+.5*w)*(B.ice?.62:1)*(f.fast>0?1.45:1);ax+=p.ix*g*S;ay+=p.iy*g*S;
  if(f.torn>0){const a=Math.atan2(p.y,p.x);ax+=Math.cos(a)*7.5-Math.sin(a)*9;ay+=Math.sin(a)*7.5+Math.cos(a)*9}
  if(f.magnet>0)for(const q of foes(B,p)){const dx=p.x-q.x,dy=p.y-q.y,l=Math.hypot(dx,dy)||1;q.vx+=dx/l*15*dt;q.vy+=dy/l*15*dt;if(f.magnet-dt<=0&&l<3.4){q.vx=-dx/l*8.4/q.s.def;q.vy=-dy/l*8.4/q.s.def;hurt(B,q,21*p.s.atk/q.s.def,p);E(B,'burst',p)}}
  if(f.fire>0)for(const q of foes(B,p))if(Math.hypot(p.x-q.x,p.y-q.y)<2.4){hurt(B,q,9.6*p.s.atk/q.s.def*dt,p)}
  const fr=(B.ice?.28:.62)+(f.dash>0?0:Math.hypot(p.vx,p.vy)>5?.9:0);p.vx+=(ax-p.vx*fr)*dt;p.vy+=(ay-p.vy*fr)*dt;p.x+=p.vx*dt;p.y+=p.vy*dt;
  let dc=1.75/p.s.sta;if(B.t>22)dc*=1+Math.min(6,(B.t-22)*.2);if(B.inf&&p.tm===0)dc*=.35;if(B.lava&&B.lt>0&&Math.hypot(p.x-B.lx,p.y-B.ly)<1.25){hurt(B,p,9*dt,null)}p.sp-=dc*dt*(p.mini?0:1);
  const r2=Math.hypot(p.x,p.y),lim=AR-p.r*.62;if(r2>lim){const a=Math.atan2(p.y,p.x),nx=Math.cos(a),ny=Math.sin(a),vn=p.vx*nx+p.vy*ny;if(inGap(a-B.ga)&&!(p.f.giant>0)){if(!B.g&&r2>AR+.55){if(p.god||B.inf&&p.tm===0){p.x=p.y=0;p.vx=p.vy=0;p.sp=Math.max(p.sp,45);E(B,'save',p);continue}p.live=0;p.dead='out';E(B,'out',p,{by:p.last});continue}}else if(vn>0){p.x=nx*lim;p.y=ny*lim;p.vx-=nx*vn*1.72;p.vy-=ny*vn*1.72;if(vn>2.4){hurt(B,p,Math.min(3,vn*.3),null);E(B,'wall',p,{v:vn,a})}}}
  if(B.g)p.sp=Math.max(.01,p.sp);else if(p.sp<=0){if(p.god||B.inf&&p.tm===0){p.sp=p.mx*.8;E(B,'save',p)}else{p.live=0;p.dead='stop';E(B,'stop',p,{by:p.last})}}}
 for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){const a=L[i],b=L[j];if(!a.live||!b.live||a.tm===b.tm&&(a.mini||b.mini))continue;const dx=b.x-a.x,dy=b.y-a.y,l=Math.hypot(dx,dy)||.01,d=a.r+b.r;if(l>=d)continue;const nx=dx/l,ny=dy/l,o=(d-l)/2;const ma=a.m*(a.f.giant>0?2.3:1)*(a.f.shield>0?3:1),mb=b.m*(b.f.giant>0?2.3:1)*(b.f.shield>0?3:1),M=ma+mb;a.x-=nx*o*2*mb/M;a.y-=ny*o*2*mb/M;b.x+=nx*o*2*ma/M;b.y+=ny*o*2*ma/M;const rv=(a.vx-b.vx)*nx+(a.vy-b.vy)*ny;if(rv<=0)continue;const ky=a.id+'_'+b.id,fresh=B.t-(B.pc[ky]||-9)>.13;B.pc[ky]=B.t;const gl=a.f.dodge>0||b.f.dodge>0,J=rv*(gl?1:1.5)/(1/ma+1/mb);a.vx-=nx*J/ma;a.vy-=ny*J/ma;b.vx+=nx*J/mb;b.vy+=ny*J/mb;if(!fresh)continue;
  const go=(p,q,s)=>{if(q.f.dodge>0){dodged(B,q,p);return 0}const pw=p.f.pow>0?2.5:p.f.dash>0?1.5:1,k=(1.25+Math.min(rv,11)*.36)*p.s.atk/q.s.def*pw/(q.m*(q.f.giant>0?2:1))*(p.mini?.4:1);q.vx+=nx*s*k;q.vy+=ny*s*k;const tx=-ny*s,ty_=nx*s;q.vx+=tx*k*.28;q.vy+=ty_*k*.28;const dm=(.35+Math.min(rv,11)*.3)*p.s.atk/q.s.def*pw*(p.mini?1.55:1)*(p.f.giant>0?2:1)*p.buf*(B.wild?1.35:1);hurt(B,q,dm,p.own||p);return dm*em(p.el,q.el)};
  const d1=go(a,b,1),d2=go(b,a,-1);E(B,'hit',a,{q:b,v:rv,x:a.x+nx*a.r,y:a.y+ny*a.r,d:Math.max(d1,d2),big:rv>5.5||a.f.pow>0||b.f.pow>0,ke:KE[a.el]===b.el?1:KE[b.el]===a.el?-1:0})}
 for(const r of B.rains)if((r.t-=dt)<=0){const q=r.q&&r.q.live?r.q:near1(B,r.p);r.done=1;if(q){const x=q.x+(Math.random()-.5)*1.5,y=q.y+(Math.random()-.5)*1.5;E(B,'rain',r.p,{x,y});if(Math.hypot(q.x-x,q.y-y)<1.1){hurt(B,q,1.38*r.p.s.atk/q.s.def,r.p);q.vx+=(q.x-x)*2.2;q.vy+=(q.y-y)*2.2}}}B.rains=B.rains.filter(r=>!r.done);
 if(B.lava){B.lt=(B.lt||0)-dt;if(B.lt<-3.2){B.lt=2.6;const a=Math.random()*6.3,r=1+Math.random()*2.4;B.lx=Math.cos(a)*r;B.ly=Math.sin(a)*r;E(B,'lava',null,{x:B.lx,y:B.ly})}}
 if(!B.end&&!B.g){const T=new Set(L.filter(p=>p.live&&!p.mini).map(p=>p.tm));if(T.size<=1){B.end=1;B.win=T.size?[...T][0]:(L.filter(p=>!p.mini).sort((a,b)=>b.lastT-a.lastT)[0]||{}).tm;E(B,'end',null)}}}
/* ---------- 闯关：6 个地方，每处 5 关，最后一关是大王；30 关以后一直往上 ---------- */
const VEN=[{k:'st',n:'橘子街',e:'🏘️'},{k:'be',n:'沙滩',e:'🏖️'},{k:'fa',n:'老工厂',e:'🏭'},{k:'ic',n:'冰湖',e:'❄️',ice:1,d:'地很滑，不好停'},{k:'vo',n:'火山口',e:'🌋',lava:1,d:'红光亮起来就快闪开'},{k:'sk',n:'天空王座',e:'👑'}];
const WHO=['dave','granny','cat','penguin','xiaoliu','ballball'],WN={dave:'Dave',granny:'老奶奶',cat:'小猫',penguin:'企鹅',xiaoliu:'小六',ballball:'球球'};
const POOL=[['donut','pan','chili','chili'],['sushi','wave','cone','cactus'],['mill','burger','saw','drum'],['turtle','fan','cube','icedragon'],['magnet','phoenix','moon','lion'],['galaxy','fox','thunder','god']],BOSS=['mill','turtle','magnet','icedragon','phoenix','thunder'];
function foeOf(n){const v=Math.floor((n-1)/5)%6,i=(n-1)%5,b=i===4,over=Math.max(0,n-30);const k=b?BOSS[v]:POOL[v][(i+Math.floor(over/6))%4];return{n,v,boss:b,k,lv:Math.min(10,1+Math.floor((n-1)/4)),ai:Math.min(1,.04+(n-1)*.026+(b?.08:0)),buf:(n<5?[0,.93,.93,.9,.95][n]:1)+(b?.06:0)+over*.015,w:b?'dave':WHO[1+(n*7+v)%5],...team(n,v,k)}}
/* 对手带三颗，五行都不一样；后面的地方，第三颗是他自己改装的 */
function team(n,v,k){const L=[k],E=[TP(k).el],P=[...POOL[v],...POOL[Math.max(0,v-1)],...POOL[Math.max(0,v-2)],'orange','donut'];for(let i=0;i<P.length&&L.length<3;i++){const q=P[(i+n)%P.length];if(!E.includes(TP(q).el)){L.push(q);E.push(TP(q).el)}}if(v>=2&&L[2])L[2]=bk(L[2],L[2],L[0]);return{tms:L}}
/* 对手下一回合出哪颗：越厉害，越会挑克你上一颗的 */
function foeNext(f,my,last){const L=f.tms,c=L.find(k=>KE[TP(k).el]===my);if(c&&Math.random()<f.ai*.55)return c;const o=L.filter(k=>k!==last);return o[Math.floor(Math.random()*o.length)]||L[0]}
const pay=(n,first)=>Math.round((50+n*6.5)*(foeOf(n).boss?1.8:1)*(first?1.5:.7));
const upc=(t,lv)=>Math.round([90,130,190,280,400][t.r]*(1+(lv-1)*.85)/10)*10;
export{TY,EL,KE,SG,RLY,TIP,REC,bk,PT,em,foeNext,RAR,TOPS,TP,SKL,stat,AR,GAPS,GW,inGap,mkTop,mkB,launch,near1,dash,skill,step,VEN,WN,WHO,foeOf,pay,upc,UPM};
