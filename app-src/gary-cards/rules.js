/* ---------- 三选一大乱斗的规则：不碰画面，电脑可以自己打几百场来调平衡 ----------
   x 从 -7.6（我的大王）到 7.6（对面大王），y 是左右。 */
const JOB={gd:{n:'肉盾',hp:980,at:42,as:1.05,rg:1,sp:1.75},wa:{n:'战士',hp:660,at:66,as:.9,rg:1,sp:1.95},as:{n:'刺客',hp:430,at:74,as:.66,rg:.95,sp:2.9},sh:{n:'射手',hp:370,at:60,as:.85,rg:4.8,sp:1.7},mg:{n:'法师',hp:390,at:66,as:1.3,rg:4.3,sp:1.6}};
const RAR=[{n:'普通',c:'#7f8b98'},{n:'稀有',c:'#2f8cf0'},{n:'史诗',c:'#a04fe8'},{n:'传说',c:'#f0901a'},{n:'神话',c:'#f0305a'}];
/* p 橘子价，w 需要打到第几关 */
const CH=[
 {k:'cat',n:'小猫',r:0,p:0,j:'as',s:['连环爪','连抓 5 下']},{k:'orange',n:'阿橘',r:0,p:0,j:'mg',s:['果汁加油','给最伤的 3 个队友回血']},{k:'dave',n:'Dave',r:0,p:0,j:'gd',s:['平底锅钩子','把最远的敌人钩过来打晕']},{k:'frog',n:'蛙哥',r:0,p:0,j:'wa',s:['一口吞','把人吞进肚子再吐出来']},{k:'rabbit',n:'兔兔',r:0,p:0,j:'sh',s:['胡萝卜连发','乱射 8 根胡萝卜']},{k:'pig',n:'猪猪',r:0,p:0,j:'gd',s:['野猪冲锋','撞飞一整路的人']},
 {k:'granny',n:'老奶奶',r:1,p:600,j:'mg',s:['毛线缠住','缠住 3 个敌人']},{k:'panda',n:'胖达',r:1,p:700,j:'gd',s:['外卖箱','全队得到护盾']},{k:'pumpkin',n:'南瓜头',r:1,p:800,j:'gd',s:['鬼脸','旁边的人全部着火']},{k:'penguin',n:'企鹅',r:1,p:900,j:'mg',s:['暴风雪','冻住一群人']},{k:'shark',n:'鲨鱼仔',r:1,p:900,j:'wa',s:['大咬一口','血少的一口咬掉']},{k:'astro',n:'太空人',r:1,p:1000,j:'sh',s:['激光炮','打穿一整条线']},
 {k:'idol',n:'街舞小子',r:2,p:1800,j:'wa',s:['全场蹦迪','旁边的人跟着跳舞']},{k:'ninja',n:'忍者',r:2,p:2000,j:'as',s:['影分身','变出 2 个分身']},{k:'straw',n:'草莓妹',r:2,p:2200,j:'as',s:['甜蜜突袭','跳到最伤的人身边一刀']},{k:'alien',n:'咕噜星人',r:2,p:2400,j:'mg',s:['变鸡射线','把 2 个敌人变成鸡']},
 {k:'octo',n:'章鱼博士',r:3,p:4200,j:'sh',s:['墨汁池','一大滩墨，站着就掉血']},{k:'xiaoliu',n:'小六',r:3,p:4500,j:'sh',s:['狗群冲锋','乱咬 9 下']},{k:'robot',n:'铁蛋',r:3,p:4800,j:'gd',s:['火箭拳','一拳打飞一群人']},{k:'dino',n:'恐龙仔',r:3,p:5000,j:'wa',s:['变大喷火','变成巨龙，喷一片火']},
 {k:'ballball',n:'球球',r:4,p:9000,j:'mg',s:['可爱暴击','全场敌人看呆']},{k:'goldie',n:'橘子王',r:4,p:10000,j:'wa',s:['黄金审判','天上砸下大金橘']},{k:'knight',n:'银河骑士',r:4,p:11000,j:'as',s:['银河斩','瞬移斩 6 个人']}];
const CP=k=>CH.find(c=>c.k===k);
/* 强化：整场一直有，可以叠 */
const BUF=[
 {k:'atk',e:'👊',n:'拳头变大',d:'全队攻击 +24%',r:0},{k:'hp',e:'🍚',n:'多吃三碗',d:'全队血量 +28%',r:0},{k:'as',e:'⚡',n:'手速爆表',d:'全队出手快 18%',r:0},{k:'def',e:'🛡️',n:'铁布衫',d:'全队少受 14% 伤害',r:0},
 {k:'cr',e:'🎯',n:'专打要害',d:'18% 机会打出两倍半伤害',r:1},{k:'vp',e:'🧛',n:'吸血鬼',d:'打人回血 14%',r:1},{k:'en',e:'🔥',n:'火气很大',d:'绝招快 40%',r:1},{k:'rv',e:'⏱️',n:'打不死',d:'倒下后快很多就回来',r:1},{k:'sd',e:'🫧',n:'泡泡护身',d:'每次出场都带护盾',r:1},
 {k:'mt',e:'🎆',n:'一次打两个',d:'射手和法师多打一个人',r:2},{k:'th',e:'🌵',n:'刺猬装',d:'谁打我谁痛 20%',r:2},{k:'bm',e:'💣',n:'临走前炸你',d:'队友倒下就爆炸',r:2},{k:'kg',e:'💗',n:'大王补血',d:'大王马上回 30% 血',r:2},{k:'mo',e:'🎁',n:'贪心一点',d:'马上再选一次',r:2},
 {k:'up',e:'🌟',n:'全员升星',d:'场上每个人都升一星',r:3}];
/* 疯狂：马上发生 */
const CRZ=[
 {k:'giant',e:'🦣',n:'全队变巨人',d:'10 秒内又大又痛',r:1},{k:'rain',e:'🍊',n:'橘子雨',d:'20 颗大橘子砸下来',r:0},{k:'goose',e:'🪿',n:'大鹅冲锋',d:'一群大鹅冲过全场，见人就撞',r:1},{k:'ice',e:'🧊',n:'全场结冰',d:'敌人冻住 4 秒',r:1},{k:'rocket',e:'🚀',n:'火箭炸大王',d:'直接轰对面大王',r:1},
 {k:'clone',e:'👯',n:'全员分身',d:'每个人多一个自己，12 秒',r:2},{k:'steal',e:'🧲',n:'挖墙脚',d:'对面最强的人过来帮我 16 秒',r:2},{k:'tiny',e:'🐜',n:'敌人变小',d:'10 秒内又小又弱',r:0},{k:'hole',e:'🕳️',n:'黑洞',d:'把敌人吸成一团再炸开',r:2},{k:'meteor',e:'☄️',n:'三颗陨石',d:'哪里人多砸哪里',r:1},
 {k:'rage',e:'😡',n:'全队暴走',d:'9 秒内出手快一倍',r:0},{k:'peel',e:'🍌',n:'满地香蕉皮',d:'敌人踩到就滑倒',r:0},{k:'chick',e:'🐔',n:'变成鸡',d:'4 个敌人变成鸡 6 秒',r:1},{k:'gary',e:'🧢',n:'Gary 亲自下场',d:'大王变巨人，打 13 秒',r:3},{k:'disco',e:'🪩',n:'全场蹦迪',d:'敌人停下来跳舞，我们回血',r:1},{k:'wind',e:'🌪️',n:'龙卷风',d:'把敌人全部吹回老家',r:0},{k:'back',e:'💫',n:'全员复活',d:'倒下的马上回来，还补满血',r:0}];
const BF=k=>BUF.find(b=>b.k===k),CZ=k=>CRZ.find(b=>b.k===k);
const LX=7.6,WY=3.5,GAP=12,SM=[0,1,1.75,2.9],KM={ninja:.82,knight:.9,xiaoliu:.94,cat:.95,granny:1.12,penguin:1.12,orange:1.12,astro:1.08,pumpkin:1.06,frog:1.06},MAXU=9,rn=n=>Math.floor(Math.random()*n),pk=a=>a[rn(a.length)],hy=Math.hypot;
const E=(B,e,o={})=>B.ev.push({e,...o});
/* 一边：dk 出战卡组，lv 每个角色的等级，m 强度倍数，kh 大王血 */
const side=o=>({b:{},u:0,ult:0,dk:o.dk,lv:o.lv||{},m:o.m||1,q:o.q??1,kh:o.kh||5200,ps:0,hero:o.hero});
function king(B,t){const S=B.S[t],u={id:B.id++,tm:t,kg:1,k:S.hero,s:1,x:t?LX:-LX,y:0,hp:S.kh,mx:S.kh,at:(48+B.lvA[t])*S.m,as:1,rg:4.6,sp:2.4,cd:.5,en:0,f:{},dir:t?-1:1,r:.62,sh:0};B.U.push(u);S.K=u;return u}
function stat(S,k,s){const c=CP(k),J=JOB[c.j],m=(1+c.r*.05)*(1+((S.lv[k]||1)-1)*.05)*SM[s]*S.m*(KM[k]||1),b=S.b;return{mx:J.hp*m*(1+.28*(b.hp||0)),at:J.at*m*(1+.24*(b.atk||0)),as:J.as/(1+.18*(b.as||0)),rg:J.rg,sp:J.sp}}
function add(B,t,k,s,o={}){const S=B.S[t],q=stat(S,k,s),c=CP(k),u={id:B.id++,tm:t,k,s,c,j:c.j,...q,hp:q.mx,cd:.3+Math.random()*.4,en:20+Math.random()*25,f:{},dir:t?-1:1,x:o.x??(t?1:-1)*(LX-1.1-Math.random()*.5),y:o.y??(Math.random()-.5)*WY*1.7,r:.34+.05*(s-1),sh:(S.b.sd||0)*.22*q.mx,born:B.t};if(o.cl){u.cl=1;u.lf=o.cl;u.mx*=.5;u.hp=u.mx;u.at*=.6}if(u.j==='as'&&!o.x){u.jp=.35}B.U.push(u);if(!u.cl)E(B,'in',{id:u.id,u});return u}
const own=(B,t)=>B.U.filter(u=>u.tm===t&&!u.kg&&!u.cl&&!u.st0),foes=(B,u)=>B.U.filter(v=>v.tm!==u.tm&&!v.dead&&!(v.f.eat>0)),near=(B,u,L=foes(B,u))=>{let b=null,d=1e9;for(const v of L){const q=hy(v.x-u.x,v.y-u.y)-(v.kg?.3:0);if(q<d){d=q;b=v}}return b};
/* 受伤 */
function hurt(B,v,n,by,o={}){if(v.dead||v.f.god>0)return 0;const S=B.S[v.tm];n*=1-Math.min(.6,1-.86**(S.b.def||0));if(v.f.tiny>0)n*=1.35;if(v.kg&&by&&by.kg)n*=.5;if(B.mad)n*=B.mad;let cr=0;if(by&&!o.no&&!by.kg){const c=(B.S[by.tm].b.cr||0)*.18;if(Math.random()<c){n*=2.5;cr=1}}
 if(v.sh>0){const q=Math.min(v.sh,n);v.sh-=q;n-=q}v.hp-=n;v.hit=.14;v.en=Math.min(100,v.en+n/v.mx*38);if(by&&!o.no){const b=B.S[by.tm].b;if(b.vp)by.hp=Math.min(by.mx,by.hp+n*.14*b.vp);if(S.b.th&&!v.kg&&!by.kg)hurt(B,by,n*.2*S.b.th,v,{no:1});B.S[by.tm].ult=Math.min(100,B.S[by.tm].ult+n*.0016/B.S[by.tm].m)}
 E(B,'hurt',{v,n,cr,big:o.big});if(v.hp<=0)die(B,v,by);return n}
function die(B,v,by){v.hp=0;if(v.kg){if(!B.over){v.dead=1;kingDown(B,v)}return}v.dead=1;E(B,'die',{v,by});const S=B.S[v.tm],h=v.tm0??v.tm;if(S.b.bm){E(B,'boom',{x:v.x,y:v.y,r:1.7,c:0});aoe(B,v,v.x,v.y,1.7,v.at*2.6*S.b.bm)}if(!v.cl){const H=B.S[h];B.dead.push({tm:h,k:v.k,s:v.s,t:6.5*.6**(H.b.rv||0)})}}
function kingDown(B,v){const t=v.tm;if(t===1&&B.md){B.kills++;E(B,'ko',{v});B.nx=1.6;return}B.over=t?1:-1;E(B,'over',{w:t?1:0,v})}
const aoe=(B,by,x,y,r,n,f)=>{for(const v of foes(B,by))if(hy(v.x-x,v.y-y)<r+v.r){hurt(B,v,n*(v.kg?.55:1),by,{big:1,no:1});if(f&&!v.dead)f(v)}};
const push=(v,dx,dy,p)=>{if(v.kg)return;const l=hy(dx,dy)||1,q=p/(v.j==='gd'?1.5:1)/(v.f.gi>0?2:1);v.vx=(v.vx||0)+dx/l*q;v.vy=(v.vy||0)+dy/l*q},stun=(v,k,t)=>{if(v.kg)t*=.3;v.f[k]=Math.max(v.f[k]||0,t)};
const off=u=>u.f.st>0||u.f.ice>0||u.f.dn>0||u.f.eat>0||u.f.slip>0;
/* 每个人的绝招 */
function cast(B,u){const S=B.S[u.tm],F=foes(B,u),A=u.at,fr=B.U.filter(v=>v.tm===u.tm&&!v.dead&&!v.kg),T=near(B,u,F);if(!T)return;u.en=0;u.sk=.5;const rt=n=>{for(let i=0;i<n;i++)B.shq.push({t:i*.07,u,v:null})};E(B,'cast',{u,t:T});const cr=(r)=>{let b=T,m=0;for(const v of F){let n=0;for(const w of F)if(hy(v.x-w.x,v.y-w.y)<r)n++;if(n>m){m=n;b=v}}return b};
 switch(u.k){
 case'cat':for(let i=0;i<5;i++)B.shq.push({t:i*.08,u,v:T,m:1.05,me:1});break;
 case'orange':fr.sort((a,b)=>a.hp/a.mx-b.hp/b.mx).slice(0,3).forEach(v=>{const h=A*5.5;v.hp=Math.min(v.mx,v.hp+h);E(B,'heal',{v,n:h})});break;
 case'dave':{const v=F.filter(q=>!q.kg).sort((a,b)=>hy(b.x-u.x,b.y-u.y)-hy(a.x-u.x,a.y-u.y))[0]||T;if(!v.kg){E(B,'hook',{u,v,x:v.x,y:v.y});v.x=u.x+u.dir*.9;v.y=u.y}hurt(B,v,A*3,u);stun(v,'st',1.6);break}
 case'frog':{if(T.kg)hurt(B,T,A*3,u);else{T.f.eat=1.6;T.eb=u;E(B,'eat',{u,v:T})}break}
 case'rabbit':rt(8);break;
 case'pig':{const y=u.y;E(B,'dashl',{u,x:u.x,y});for(const v of F)if(Math.abs(v.y-y)<1.1&&(v.x-u.x)*u.dir>-.3&&(v.x-u.x)*u.dir<6.5){hurt(B,v,A*3*(v.kg?.6:1),u);push(v,u.dir,(v.y-y)||.2,7);stun(v,'st',.8)}u.x=Math.max(-LX+1,Math.min(LX-1,u.x+u.dir*4));break}
 case'granny':F.sort((a,b)=>hy(a.x-u.x,a.y-u.y)-hy(b.x-u.x,b.y-u.y)).slice(0,3).forEach(v=>{hurt(B,v,A*1.7,u);stun(v,'yarn',2);stun(v,'st',2)});break;
 case'panda':for(const v of fr){v.sh+=A*4.2;E(B,'shield',{v})}break;
 case'pumpkin':E(B,'boom',{x:u.x,y:u.y,r:2.3,c:3});aoe(B,u,u.x,u.y,2.3,A*1.4,v=>{v.f.bn=4;v.bd=A*.55;v.bb=u});u.sh+=u.mx*.18;break;
 case'penguin':{const v=cr(2.3);E(B,'boom',{x:v.x,y:v.y,r:2.3,c:1});aoe(B,u,v.x,v.y,2.3,A*2,w=>stun(w,'ice',1.7));break}
 case'shark':{const w=F.filter(v=>hy(v.x-u.x,v.y-u.y)<3).sort((a,b)=>a.hp/a.mx-b.hp/b.mx)[0]||T,n=hurt(B,w,A*(w.hp<w.mx*.45?6:3.4),u,{big:1});u.hp=Math.min(u.mx,u.hp+n*.5);E(B,'bite',{v:w});break}
 case'astro':{const a=Math.atan2(T.y-u.y,T.x-u.x);E(B,'laser',{u,a});for(const v of F){const dx=v.x-u.x,dy=v.y-u.y,l=dx*Math.cos(a)+dy*Math.sin(a),d=Math.abs(-dx*Math.sin(a)+dy*Math.cos(a));if(l>0&&d<.75)hurt(B,v,A*3.7*(v.kg?.6:1),u,{big:1})}break}
 case'idol':E(B,'boom',{x:u.x,y:u.y,r:2.6,c:4});aoe(B,u,u.x,u.y,2.6,A*2,v=>stun(v,'dn',2));break;
 case'ninja':for(let i=0;i<2;i++)add(B,u.tm,u.k,u.s,{cl:5,x:u.x+(Math.random()-.5),y:u.y+(i?.8:-.8)});E(B,'poof',{x:u.x,y:u.y});break;
 case'straw':{const v=F.filter(q=>!q.kg).sort((a,b)=>a.hp-b.hp)[0]||T;E(B,'blink',{u,x:u.x,y:u.y});u.x=v.x-u.dir*.6;u.y=v.y;hurt(B,v,A*4.4,u,{big:1});if(v.dead)u.en=70;break}
 case'alien':F.filter(v=>!v.kg&&!(v.f.ck>0)).sort((a,b)=>b.at-a.at).slice(0,2).forEach(v=>{v.f.ck=3.6;hurt(B,v,A,u);E(B,'chick',{v})});break;
 case'octo':{const v=cr(2.2);B.zn.push({x:v.x,y:v.y,r:2.1,t:4,tm:u.tm,d:A*.85,by:u,k:'ink'});break}
 case'xiaoliu':rt(9);break;
 case'robot':E(B,'boom',{x:T.x,y:T.y,r:1.9,c:0});aoe(B,u,T.x,T.y,1.9,A*3.2,v=>{push(v,u.dir,v.y-u.y,9);stun(v,'st',1)});u.sh+=u.mx*.15;break;
 case'dino':u.f.gi=Math.max(u.f.gi||0,5);E(B,'fire',{u});for(const v of F){const dx=(v.x-u.x)*u.dir,dy=Math.abs(v.y-u.y);if(dx>-.4&&dx<4&&dy<.7+dx*.5){hurt(B,v,A*2.6*(v.kg?.6:1),u,{big:1});v.f.bn=3;v.bd=A*.5;v.bb=u}}break;
 case'ballball':E(B,'love',{u});for(const v of F){hurt(B,v,A*1.9*(v.kg?.5:1),u);stun(v,'st',1.2)}break;
 case'goldie':{const v=cr(2.4);B.fall.push({t:.55,T:.55,x:v.x,y:v.y,r:2.5,n:A*4.6,by:u,k:'gold',tm:u.tm});break}
 case'knight':{E(B,'blink',{u,x:u.x,y:u.y});const L=F.slice().sort(()=>Math.random()-.5).slice(0,6);L.forEach((v,i)=>{B.shq.push({t:i*.09,u,v,m:1.5,me:1,bl:1})});break}}}
/* 出招牌 */
const mids=(B,t)=>B.U.filter(v=>v.tm!==t&&!v.dead&&!v.kg);
function play(B,t,c){const S=B.S[t],K=S.K,E_=mids(B,t),M_=B.U.filter(u=>u.tm===t&&!u.dead&&!u.kg),P=95*(1+B.t/75)*(t?S.m:Math.max(1,S.m));B.log.push([t,c.c,c.k]);
 if(c.c==='r'){const L=own(B,t).filter(u=>u.k===c.k),d=B.dead.find(q=>q.tm===t&&q.k===c.k);const u=L[0];if(u){if(u.s<3){u.s++;Object.assign(u,stat(S,u.k,u.s));u.hp=u.mx;u.r=.34+.05*(u.s-1);E(B,'star',{u})}else{u.hp=u.mx;u.f.gi=8}}else if(d){d.s=Math.min(3,d.s+1);d.t=.1}else add(B,t,c.k,c.s||1);return}
 if(c.c==='b'){S.b[c.k]=(S.b[c.k]||0)+1;if(c.k==='kg'){K.hp=Math.min(K.mx,K.hp+K.mx*.3);E(B,'heal',{v:K,n:K.mx*.3})}else if(c.k==='mo')S.more=(S.more||0)+1;else if(c.k==='up'){for(const u of own(B,t))if(u.s<3){u.s++;E(B,'star',{u})}for(const d of B.dead)if(d.tm===t)d.s=Math.min(3,d.s+1)}
  for(const u of own(B,t)){const r=u.hp/u.mx;Object.assign(u,stat(S,u.k,u.s));u.hp=u.mx*r}if(!/^(kg|mo|up)$/.test(c.k))for(const u of own(B,t))E(B,'buff',{v:u});return}
 E(B,'crazy',{k:c.k,tm:t});
 switch(c.k){
 case'giant':for(const u of M_){u.f.gi=10;u.hp=Math.min(u.mx,u.hp+u.mx*.35)}break;
 case'rain':for(let i=0;i<20;i++)B.fall.push({t:.3+i*.17,T:.4,rnd:1,x:0,y:0,r:1.05,n:P*1.15,by:K,k:'orange',tm:t});break;
 case'goose':for(let i=0;i<9;i++)B.run.push({k:'goose',x:(t?1:-1)*(LX+1+(i%3)*.9+Math.random()*.5),y:(i%5-2)*1.45+(Math.random()-.5)*.5,v:(t?-1:1)*(6.6+Math.random()),tm:t,n:P*1.7,by:K,h:new Set()});break;
 case'ice':for(const v of mids(B,t))stun(v,'ice',4);break;
 case'rocket':B.fall.push({t:.9,T:.9,x:B.S[1-t].K.x,y:0,r:2.2,n:B.S[1-t].K.mx*.13/.55,by:K,k:'rocket',tm:t});break;
 case'clone':for(const u of M_.filter(u=>!u.cl))add(B,t,u.k,u.s,{cl:12,x:u.x-u.dir*.5,y:u.y+.6});break;
 case'steal':{const v=E_.filter(v=>!v.cl).sort((a,b)=>b.at*b.mx-a.at*a.mx)[0];if(v){v.tm0=v.tm;v.tm=t;v.dir=t?-1:1;v.f.tu=16;E(B,'steal',{v})}break}
 case'tiny':for(const v of E_)v.f.tiny=10;break;
 case'hole':{let x=0,y=0;for(const v of E_){x+=v.x;y+=v.y}const n=E_.length||1;B.zn.push({x:x/n,y:y/n,r:9,t:2.2,tm:t,k:'hole',by:K,n:P*3.4});break}
 case'meteor':for(let i=0;i<3;i++)B.fall.push({t:.7+i*.55,T:.7,pick:1,x:0,y:0,r:2,n:P*3,by:K,k:'meteor',tm:t});break;
 case'rage':for(const u of M_)u.f.rage=9;break;
 case'peel':for(let i=0;i<11;i++)B.zn.push({x:(t?-1:1)*(Math.random()*5.5-.5),y:(Math.random()-.5)*WY*1.9,r:.45,t:16,tm:t,k:'peel',by:K,n:P*.8});break;
 case'chick':E_.sort((a,b)=>b.at-a.at).slice(0,4).forEach(v=>{v.f.ck=6;E(B,'chick',{v})});break;
 case'gary':K.f.hero=13;K.f.gi=13;break;
 case'disco':for(const v of E_)stun(v,'dn',3);for(const u of M_){u.hp=Math.min(u.mx,u.hp+u.mx*.3)}break;
 case'wind':for(const v of E_){v.x+=(t?-1:1)*0;push(v,t?-1:1,(Math.random()-.5),15);hurt(B,v,P*.8,K,{no:1});stun(v,'st',.9)}break;
 case'back':for(const d of B.dead)if(d.tm===t)d.t=.05;for(const u of M_)u.hp=u.mx;break}}
/* 大王绝招：按一下 */
function ult(B,t){const S=B.S[t];if(S.ult<100||S.K.dead||B.over||B.pick)return 0;S.ult=0;const L=mids(B,t);let b=B.S[1-t].K,m=0;for(const v of L){let n=0;for(const w of L)if(hy(v.x-w.x,v.y-w.y)<2.8)n++;if(n>m){m=n;b=v}}E(B,'ult',{tm:t,x:b.x,y:b.y});B.fall.push({t:.85,T:.85,x:b.x,y:b.y,r:3.1,n:330*(1+B.t/80)*S.m,by:S.K,k:'ult',tm:t});return 1}
/* 三张：一张角色、一张强化、一张疯狂 */
const wr=(L,B,t)=>{const w=L.map(c=>[10,6,3.2,1.6][c.r]*(1+Math.min(1,B.t/90)*c.r*.5));let q=Math.random()*w.reduce((a,b)=>a+b,0);for(let i=0;i<L.length;i++)if((q-=w[i])<=0)return L[i];return L[0]};
function roleC(B,t,not=[]){const S=B.S[t],have=own(B,t).concat(B.dead.filter(d=>d.tm===t)),dup=have.filter(u=>u.s<3&&!not.includes(u.k)),nw=S.dk.filter(k=>!not.includes(k)&&!have.some(u=>u.k===k));const k=dup.length&&(Math.random()<(have.length<3?.3:have.length<5?.5:.68)||!nw.length)?pk(dup).k:nw.length?pk(nw):pk(S.dk);const u=have.find(u=>u.k===k);return{c:'r',k,s:u?Math.min(3,u.s+1):1,up:!!u,r:CP(k).r}}
function deal(B,t,n){const S=B.S[t],K=S.K;if(n<2){const a=roleC(B,t),b=roleC(B,t,[a.k]),c=roleC(B,t,[a.k,b.k]);return[a,b,c]}const bl=BUF.filter(b=>!(b.k==='kg'&&K.hp>K.mx*.8)&&!(b.k==='up'&&!own(B,t).some(u=>u.s<3))&&!(b.k==='rv'&&S.b.rv>2)&&!(b.k==='mt'&&S.b.mt>1)&&!(b.k==='mo'&&S.b.mo>2)&&!(b.k==='cr'&&S.b.cr>3)),cl=CRZ.filter(c=>c.k!==S.lc&&!(c.k==='back'&&!B.dead.some(d=>d.tm===t)));const b=wr(bl,B,t),c=wr(cl,B,t);return B.wild?[{...wr(cl.filter(q=>q!==c),B,t),c:'c'},roleC(B,t),{...c,c:'c'}]:[roleC(B,t),{...b,c:'b'},{...c,c:'c'}]}
/* 电脑怎么选：q 越高越会看情况 */
function want(B,t,c){const S=B.S[t],K=S.K,h=own(B,t).length,e=mids(B,t).length,a=B.U.filter(u=>u.tm===t&&!u.dead&&!u.kg).length;if(c.c==='r')return(h<4?9:h<6?7:5)+(c.up?2.4+c.s*.5:0)+c.r*.4;if(c.c==='b')return c.k==='kg'?(K.hp<K.mx*.45?9:1):c.k==='up'?12:4.8+c.r*.9+Math.min(2,h*.3);
 const lose=e>a+1;return({giant:a*1.5,rain:e*1.2+1,goose:e*1.3+1,ice:e*1.2+(lose?2:0),rocket:6,clone:a*1.4,steal:e?6.5:0,tiny:e*1.1,hole:e*1.4,meteor:e*1.3+1,rage:a*1.2,peel:3.5,chick:e*1.3,gary:8,disco:e*1.1+1,wind:lose?8:3,back:Math.max(0,h-a)*2.5+1})[c.k]}
const choose=(B,t,L,q)=>{const s=L.map(c=>want(B,t,c)*(1-(1-q)*Math.random())+(1-q)*Math.random()*6);return s.indexOf(Math.max(...s))};
/* o: a 我方, b 对方, md ''|inf|wild */
function mk(o){const B={t:0,U:[],id:1,ev:[],dead:[],shq:[],zn:[],fall:[],run:[],log:[],S:[side(o.a),side(o.b)],lvA:[0,0],over:0,pt:o.tut?99:.8,n:0,pick:0,mad:0,md:o.md||'',wild:o.md==='wild',kills:0,gap:o.md==='wild'?6:GAP,mk:o.next};king(B,0);king(B,1);for(const t of[0,1]){const D=B.S[t].dk.slice().sort(()=>Math.random()-.5);for(let i=0;i<(o.st||3);i++)add(B,t,D[i],B.wild?2:1)}B.ev.length=0;return B}
function pickMe(B,i){const c=B.off[i];if(!c)return;B.S[0].lc=c.k;play(B,0,c);const m=B.S[0].more;if(m){B.S[0].more=0;B.off=deal(B,0,B.n);B.again=1;return}B.again=0;B.pick=0;B.off=null}
function step(B,dt){B.t+=dt;const U=B.U;if(B.over){for(const u of U)tickF(u,dt);return}
 if(!B.md&&B.t>150||B.md&&B.t-(B.t0||0)>110){const k=1+(B.t-(B.t0||0)-(B.md?110:150))/14;if(!B.mad)E(B,'mad');B.mad=k}
 if(B.nx>0){B.nx-=dt;if(B.nx<=0){/* 无限：下一个大王 */const o=B.mk(B.kills);B.U=B.U.filter(u=>u.tm===0||u.tm0===1&&0);B.dead=B.dead.filter(d=>d.tm===0);B.S[1]=side(o);king(B,1);for(let i=0;i<Math.min(5,2+(B.kills>>1));i++)add(B,1,o.dk[i%o.dk.length],Math.min(3,1+Math.floor(B.kills/4)));const K=B.S[0].K;K.hp=Math.min(K.mx,K.hp+K.mx*.35);B.t0=B.t;B.mad=0;B.zn=[];B.fall=[];E(B,'next',{n:B.kills});}return}
 /* 发牌 */if((B.pt-=dt)<=0){B.pt=B.gap;const S=B.S[1],L=deal(B,1,B.n),i=choose(B,1,L,S.q);B.S[1].lc=L[i].k;play(B,1,L[i]);E(B,'fpick',{c:L[i]});if(S.more){S.more=0;const M=deal(B,1,3);play(B,1,M[choose(B,1,M,S.q)])}B.off=deal(B,0,B.n);B.n++;B.pick=1;E(B,'offer')}
 for(const S of B.S)S.ult=Math.min(100,S.ult+dt*2.6);if(B.S[1].ult>=100&&mids(B,1).length>1&&Math.random()<dt)ult(B,1);
 for(let i=B.dead.length;i--;){const d=B.dead[i];if((d.t-=dt)<=0){B.dead.splice(i,1);add(B,d.tm,d.k,d.s)}}
 for(let i=B.shq.length;i--;){const q=B.shq[i];if((q.t-=dt)<=0){B.shq.splice(i,1);if(q.u.dead)continue;let v=q.v;if(!v||v.dead)v=q.me?near(B,q.u):pk(foes(B,q.u));if(!v)continue;if(q.bl){q.u.x=v.x-q.u.dir*.7;q.u.y=v.y}if(q.me){hurt(B,v,q.u.at*q.m*(v.kg?.7:1),q.u);E(B,'cut',{u:q.u,v})}else shoot(B,q.u,v,.95)}}
 for(let i=B.fall.length;i--;){const f=B.fall[i];if(!f.set&&f.t<=f.T){f.set=1;const L=B.U.filter(v=>v.tm!==f.tm&&!v.dead);if(f.rnd&&L.length){const v=pk(L);f.x=v.x+(Math.random()-.5)*.9;f.y=v.y+(Math.random()-.5)*.9}else if(f.pick&&L.length){let b=L[0],m=0;for(const v of L){const n=L.filter(w=>hy(v.x-w.x,v.y-w.y)<2).length+Math.random();if(n>m){m=n;b=v}}f.x=b.x;f.y=b.y}E(B,'fall',{f})}if((f.t-=dt)<=0){B.fall.splice(i,1);E(B,'land',{f});aoe(B,f.by,f.x,f.y,f.r,f.n,v=>{push(v,v.x-f.x,v.y-f.y,f.k==='orange'?2:6);if(f.k==='meteor'||f.k==='rocket'){v.f.bn=2.5;v.bd=f.n*.08;v.bb=f.by}if(f.k!=='orange')stun(v,'st',.7)})}}
 for(let i=B.run.length;i--;){const g=B.run[i];g.x+=g.v*dt;if(Math.abs(g.x)>LX+3&&g.x*g.v>0){B.run.splice(i,1);continue}for(const v of U)if(v.tm!==g.tm&&!v.dead&&!g.h.has(v.id)&&hy(v.x-g.x,v.y-g.y)<.85+v.r){g.h.add(v.id);hurt(B,v,g.n*(v.kg?.5:1),g.by,{no:1,big:1});push(v,g.v,(Math.random()-.5)*6,8);stun(v,'st',.6);E(B,'honk',{x:g.x,y:g.y})}}
 for(let i=B.zn.length;i--;){const z=B.zn[i];z.t-=dt;if(z.k==='hole'){for(const v of U)if(v.tm!==z.tm&&!v.dead&&!v.kg){const dx=z.x-v.x,dy=z.y-v.y,l=hy(dx,dy)||1,q=Math.min(l,8.5*dt);v.x+=dx/l*q;v.y+=dy/l*q;stun(v,'st',.2)}if(z.t<=0){E(B,'boom',{x:z.x,y:z.y,r:3,c:5});aoe(B,z.by,z.x,z.y,2.6,z.n,v=>push(v,v.x-z.x,v.y-z.y,8))}}else for(const v of U)if(v.tm!==z.tm&&!v.dead&&hy(v.x-z.x,v.y-z.y)<z.r+(z.k==='peel'?.25:0)){if(z.k==='peel'){if(v.kg)continue;z.t=0;stun(v,'slip',1.5);hurt(B,v,z.n,z.by,{no:1});E(B,'slip',{v});break}v.f.sl=.3;hurt(B,v,z.d*dt*(v.kg?.5:1),z.by,{no:1})}if(z.t<=0)B.zn.splice(i,1)}
 for(const u of U){if(u.dead)continue;tickF(u,dt);if(u.lf!=null&&(u.lf-=dt)<=0){u.dead=1;E(B,'poof',{x:u.x,y:u.y});continue}if(u.f.bn>0)hurt(B,u,u.bd*dt,u.bb,{no:1});if(u.dead)continue;
  if(u.tm0!=null&&!(u.f.tu>0)){u.tm=u.tm0;delete u.tm0;u.dir=u.tm?-1:1;E(B,'steal',{v:u,bk:1})}
  if(u.eb&&!(u.f.eat>0)){const e=u.eb;u.eb=null;if(!e.dead){u.x=e.x+e.dir*1;u.y=e.y;hurt(B,u,e.at*4,e,{big:1});stun(u,'st',.6)}E(B,'spit',{v:u})}
  if(u.vx||u.vy){u.x+=u.vx*dt;u.y+=u.vy*dt;const d=Math.exp(-dt*4.5);u.vx*=d;u.vy*=d;if(hy(u.vx,u.vy)<.1)u.vx=u.vy=0}
  bound(u);u.mv=0;if(off(u)||u.sk>0){if(u.sk>0)u.sk-=dt;continue}
  if(u.jp>0){u.jp-=dt;if(u.jp<=0){const L=foes(B,u).filter(v=>!v.kg).sort((a,b)=>a.mx-b.mx),v=L[0];if(v&&Math.abs(v.x-u.x)>3){E(B,'leap',{u,x:u.x,y:u.y});u.x=v.x+u.dir*.7;u.y=v.y+(Math.random()-.5);bound(u)}}}
  const hero=u.f.hero>0;if(u.kg&&!hero){const hx=u.tm?LX:-LX;if(Math.abs(u.x-hx)>.1||Math.abs(u.y)>.1){const dx=hx-u.x,dy=-u.y,l=hy(dx,dy),q=Math.min(l,5*dt);u.x+=dx/l*q;u.y+=dy/l*q;u.mv=1;continue}}
  const gi=u.f.gi>0,ck=u.f.ck>0,v=near(B,u);if(!v)continue;const dx=v.x-u.x,dy=v.y-u.y,l=hy(dx,dy)||.01,rg=(hero?1.5:u.rg)*(gi&&u.rg<2?1.5:1)+v.r;u.dir=dx>=0?1:-1;u.cd-=dt*(u.f.rage>0?2:1)*(u.f.sl>0?.6:1);
  if(ck){const a=Math.sin(B.t*2+u.id*3)*3;u.x+=Math.cos(a)*1.2*dt;u.y+=Math.sin(a)*1.2*dt;u.mv=1;continue}
  if(l<=rg){if(u.en>=100&&!u.kg&&!u.cl)cast(B,u);else if(u.cd<=0){u.cd=u.as*(hero?.7:1);u.aT=B.t;const pw=u.at*(gi?1.6:1)*(u.f.tiny>0?.5:1)*(hero?4.2:1);u.en=Math.min(100,u.en+11*(1+.4*(B.S[u.tm].b.en||0)));if(u.rg>2&&!hero){shoot(B,u,v,1,pw);if(B.S[u.tm].b.mt&&!u.kg){const w=foes(B,u).filter(q=>q!==v&&hy(q.x-u.x,q.y-u.y)<rg+1.5).slice(0,B.S[u.tm].b.mt);for(const q of w)shoot(B,u,q,1,pw*.6)}}else{E(B,'atk',{u,v});if(hero||gi){aoe(B,u,v.x,v.y,hero?1.7:1.1,pw,q=>push(q,u.dir,q.y-u.y,hero?5:2))}else hurt(B,v,pw,u)}}}
  else if(!u.kg||hero){const s=u.sp*(gi?.9:1)*(u.f.rage>0?1.3:1)*(u.f.sl>0?.5:1)*dt;u.x+=dx/l*s;u.y+=dy/l*s;u.mv=1}}
 /* 别叠在一起 */for(let i=0;i<U.length;i++){const a=U[i];if(a.dead)continue;for(let j=i+1;j<U.length;j++){const b=U[j];if(b.dead)continue;const dx=b.x-a.x,dy=b.y-a.y,l=hy(dx,dy)||.01,d=(a.r*(a.f.gi>0?1.6:1)+b.r*(b.f.gi>0?1.6:1))*1.05;if(l<d){const p=(d-l)*.5,x=dx/l*p,y=(dy||(.01*(i-j)))/l*p;if(!a.kg){a.x-=x*(b.kg?2:1)*.6;a.y-=y*(b.kg?2:1)*.6;bound(a)}if(!b.kg){b.x+=x*(a.kg?2:1)*.6;b.y+=y*(a.kg?2:1)*.6;bound(b)}}}}
 for(let i=B.pj_.length;i--;){const p=B.pj_[i];p.t+=dt;if(p.t>=p.T){B.pj_.splice(i,1);const v=p.v;if(v.dead)continue;if(p.u.j==='mg'&&!p.u.kg){aoe(B,p.u,v.x,v.y,.9,p.n*.85);E(B,'pop',{x:v.x,y:v.y,k:p.u.k})}else hurt(B,v,p.n,p.u)}}
 if(B.U.some(u=>u.dead&&!u.kg))B.U=B.U.filter(u=>!u.dead||u.kg)}
function shoot(B,u,v,m,n){const d=hy(v.x-u.x,v.y-u.y);const p={u,v,n:(n??u.at)*m,t:0,T:.1+d/11,x:u.x,y:u.y};B.pj_.push(p);E(B,'shot',{p})}
const bound=u=>{const l=LX-.5;u.x=Math.max(-l-(u.kg?.5:0),Math.min(l+(u.kg?.5:0),u.x));u.y=Math.max(-WY,Math.min(WY,u.y))};
function tickF(u,dt){for(const k in u.f)if(u.f[k]>0)u.f[k]=Math.max(0,u.f[k]-dt);if(u.hit>0)u.hit-=dt}
const mk0=o=>{const B=mk(o);B.pj_=[];return B};
/* ---------- 关卡：六个舞台，每处五关，最后一关是大王 ---------- */
const VEN=[{n:'橘子街牌桌',k:'st'},{n:'海边牌桌',k:'be'},{n:'糖果牌桌',k:'cd'},{n:'冰雪牌桌',k:'ic'},{n:'火山牌桌',k:'vo'},{n:'银河牌桌',k:'sk'}];
const BOSS=['dave','granny','frog','penguin','dino','knight'],BN={dave:'Dave',granny:'老奶奶',frog:'蛙哥',penguin:'企鹅',dino:'恐龙仔',knight:'银河骑士',pig:'猪猪',shark:'鲨鱼仔',panda:'胖达',robot:'铁蛋',alien:'咕噜星人',octo:'章鱼博士'};
function lev(n){const v=Math.floor((n-1)/5)%6,b=n%5===0,over=Math.max(0,n-30);const pool=CH.filter(c=>c.r<=Math.min(4,Math.floor((n+2)/6))).map(c=>c.k),h=b?BOSS[v]:['pig','shark','panda','robot','alien','octo','dave','frog'][(n*3+v*2+(n>>3))%8];const dk=[];let i=n*7;while(dk.length<Math.min(8,6)&&i<n*7+400){const k=pool[(i*5+((i*i)%7))%pool.length];if(!dk.includes(k))dk.push(k);i++}
 const m=n===1?.5:n===2?.62:n===3?.72:Math.min(.84,.72+n*.007)+Math.max(0,n-18)*.004+(b?.02:0)+over*.02,ev=1+Math.floor(n/5);return{n,v,b,hero:h,dk,m,q:Math.min(.95,.1+n*.035),kh:5200*(.8+.02*Math.min(n,30))*(b?1.1:1),lv:Object.fromEntries(CH.map(c=>[c.k,ev])),r:over}}
const infF=n=>{const L=lev(Math.min(30,3+n*2));return{...L,m:.62+n*.075,kh:2600+n*450,q:Math.min(.9,.3+n*.05)}};
const pay=(n,first)=>Math.round((95+n*11)*(n%5===0?1.6:1)*(first?1.5:.75)),upc=(c,l)=>Math.round([90,120,170,240,330][c.r]*(1+(l-1)*.7)/10)*10;
export{JOB,RAR,CH,CP,BUF,CRZ,BF,CZ,LX,WY,GAP,SM,mk0 as mk,step,pickMe,play,ult,deal,choose,want,own,mids,VEN,BN,lev,infF,pay,upc,add};
