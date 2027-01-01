/* ---------- 陀螺大战的规则：不碰画面 ----------
   一颗陀螺 = 五个零件：徽章、攻击环、重力盘、转轴、轴尖。上场以后它自己打，玩家只按绝招和加油。
   两台手机要各自算、算出来一模一样，所以乱数用种子，三角函数自己写，不用手机内建的。 */
export const DT=1/90,TAU=6.283185307179586,PI=TAU/2;
const sin=x=>{x-=TAU*Math.round(x/TAU);if(x>PI/2)x=PI-x;else if(x<-PI/2)x=-PI-x;const q=x*x;return x*(1+q*(-1/6+q*(1/120+q*(-1/5040+q*(1/362880-q/39916800)))))},cos=x=>sin(x+PI/2),hyp=(a,b)=>Math.sqrt(a*a+b*b),cl=(v,a,b)=>v<a?a:v>b?b:v;
export {sin as dsin,cos as dcos};
/* ---------- 零件 ---------- */
export const SLOT=[{k:'b',n:'徽章',d:'决定绝招'},{k:'r',n:'攻击环',d:'撞得痛不痛'},{k:'d',n:'重力盘',d:'多重、多稳'},{k:'x',n:'转轴',d:'重心高低，扣得紧不紧'},{k:'t',n:'轴尖',d:'怎么走，转多久'}];
export const RAR=[{n:'普通',c:'#7f8c9c',x:0x9fb0c2},{n:'稀有',c:'#2b86ee',x:0x3f9cff},{n:'史诗',c:'#a044ea',x:0xb45cff},{n:'传说',c:'#f08a12',x:0xffb52a}];
export const TY={a:{n:'攻击型',s:'攻击',c:'#e8442c',d:'冲出去撞飞对手，自己也累得快'},d:{n:'防守型',s:'防守',c:'#2f7fe0',d:'又重又稳，让对手自己撞累'},s:{n:'耐力型',s:'耐力',c:'#2fa84a',d:'省着力气转，等对手先停'},b:{n:'平衡型',s:'平衡',c:'#e09a12',d:'什么都会一点，不怕遇到谁'}};
/* 谁比较怕谁：攻击 > 耐力 > 防守 > 攻击 */
export const BEAT={a:'s',s:'d',d:'a'};
/* 十六个系列，每个系列五个零件。c 是三个主色，m 是声音的材质（金属 m、塑胶 p、水晶 c） */
export const SET=[
 {k:'ju',n:'橘风',t:'b',r:0,c:[0xff8a1c,0x46b04a,0xffe9b0],m:'p',d:'Gary 的第一套。圆圆的，很听话'},
 {k:'la',n:'小辣',t:'a',r:0,c:[0xe5261a,0x2f9d3c,0xffd23a],m:'p',d:'脾气大，看到人就冲'},
 {k:'ti',n:'老铁',t:'d',r:0,c:[0x59636f,0xc3ccd6,0xe2542c],m:'m',d:'从 Dave 的厨房借来的，没打算还'},
 {k:'tq',n:'甜圈',t:'s',r:0,c:[0xff86bd,0xe2a657,0xfff6de],m:'p',d:'糖霜很滑，所以转得久'},
 {k:'la2',n:'青浪',t:'b',r:1,c:[0x1f86e8,0xdff6ff,0x18cfd6],m:'c',d:'一浪接一浪，把人往外推'},
 {k:'lei',n:'响雷',t:'a',r:1,c:[0x6a35e0,0xffe03a,0x2a1c5e],m:'m',d:'敲一下，天上就回一下'},
 {k:'ji',n:'沙棘',t:'d',r:1,c:[0x3f9f4c,0xe8c98a,0xff5f9e],m:'p',d:'谁碰谁痛'},
 {k:'sh',n:'霜花',t:'s',r:1,c:[0x7fdcff,0xffffff,0x4a7cf0],m:'c',d:'冷冷的，谁都别想急'},
 {k:'sun',n:'风隼',t:'b',r:2,c:[0x12b99a,0xf2fff9,0xffb52a],m:'m',d:'俯冲的时候，只听得到风'},
 {k:'shi',n:'金狮',t:'a',r:2,c:[0xf5ac18,0xb8321a,0xfff0b4],m:'m',d:'一吼，扣子都松了'},
 {k:'xuan',n:'玄甲',t:'d',r:2,c:[0x1f7a5c,0x20352f,0xf2cf4a],m:'m',d:'缩起来，谁也搬不动'},
 {k:'yue',n:'月影',t:'s',r:2,c:[0x4c3fc4,0xfff0ae,0x1d1850],m:'c',d:'月亮不下山，它就不停'},
 {k:'long',n:'苍龙',t:'b',r:3,c:[0x1454c8,0xffd24a,0x3fe0ff],m:'m',d:'盘在中间，等着飞上天'},
 {k:'huang',n:'炎凰',t:'a',r:3,c:[0xff3d12,0xffc22e,0xa8120e],m:'m',d:'烧光了，再从火里站起来'},
 {k:'wei',n:'九尾',t:'d',r:3,c:[0xfff3ea,0xff3f63,0xffb84a],m:'c',d:'九条尾巴，九团火'},
 {k:'xing',n:'星河',t:'s',r:3,c:[0x3418a8,0x55e4ff,0xff56d6],m:'c',d:'里面装着一整条银河'}];
/* 绝招：w 什么时候按最好（near 快撞上、edge 他靠场边、low 自己快没力、fast 他冲得正快） */
export const WHEN={near:['快撞上的时候','两颗快碰到的那一下按'],edge:['他靠场边的时候','他跑到外圈时按'],low:['自己快没力的时候','力气剩一点点时按'],fast:['他冲得正快的时候','他跑得最快时按']};
export const ULT=[
 {n:'橘子旋风',w:'edge',d:'刮一阵风，把对手卷到场边去'},{n:'火箭冲',w:'near',d:'对准他冲过去，这一下特别痛'},{n:'铁壁',w:'near',d:'一下子变硬，他撞多大力，自己就弹多远'},{n:'再转一圈',w:'low',d:'马上补回一大截力气'},
 {n:'大浪',w:'edge',d:'一道浪往外推，靠边的直接冲出去'},{n:'落雷',w:'fast',d:'天上劈一道雷，冲得越快越痛'},{n:'满身刺',w:'near',d:'长出一圈刺，谁撞过来谁受伤'},{n:'冰霜地',w:'fast',d:'他脚下结冰，收不住，一直滑'},
 {n:'疾风连击',w:'near',d:'快到看不清，连撞好几下'},{n:'狮吼',w:'near',d:'一声吼把他震开，扣子也震松'},{n:'震地',w:'edge',d:'整个场子抖一下，谁都站不稳'},{n:'月光',w:'low',d:'变成影子，撞不到，还慢慢恢复'},
 {n:'苍龙升天',w:'near',d:'龙从底下往上顶，把他掀翻'},{n:'浴火',w:'low',d:'从火里站起来，身边烧一圈'},{n:'九尾火',w:'near',d:'九团狐火绕着转，又挡又烧'},{n:'黑洞',w:'fast',d:'把他吸过来，力气也吸过来'}];
/* 走法 */
export const WALK={ring:{n:'绕圈',d:'绕着场子一圈一圈走'},rush:{n:'冲撞',d:'绕外圈，看准了就冲过去'},hold:{n:'站桩',d:'站在正中间，不怎么动'},calm:{n:'慢转',d:'慢慢绕小圈，省力气'},rose:{n:'画花',d:'一下靠里、一下靠外，猜不到'},zig:{n:'闪电步',d:'冲到一半会突然拐弯'},hunt:{n:'追着跑',d:'一直跟着对手，黏住不放'},slip:{n:'躲着走',d:'对手靠近，它就溜开'},wait:{n:'等你来',d:'站着等，靠近了才扑上去'}};
/* 每个零件：[名字, 攻,守,耐,速,重,高,扣,怒, 一句话, 其他] */
const PB=[
 ['小橘徽',0,0,0,0,0,0,0,1,'轻轻的，怒气涨得快一点'],['辣椒徽',1,0,0,0,0,0,0,0,'小小一根，火气很大'],['铁锅徽',0,1,0,0,1,0,0,-1,'一小块生铁，压得住'],['糖霜徽',0,1,1,0,0,0,0,1,'滑滑的，转起来不费力'],
 ['浪头徽',1,0,0,1,0,0,0,1,'一道小浪，跑得顺'],['雷鼓徽',0,0,-1,0,0,0,0,2,'一直在打雷，怒气涨最快'],['仙人掌徽',0,2,0,0,0,0,1,0,'长得很扎实，不容易松'],['雪花徽',0,0,2,0,0,0,0,1,'冷静，慢慢存怒气'],
 ['隼头徽',0,0,0,2,-1,0,0,1,'很轻，风一吹就走'],['狮王徽',2,0,-1,0,1,1,0,0,'一整颗狮头，砸下去很有分量'],['龟甲徽',0,1,0,-1,1,0,1,0,'一块厚甲，又重又牢'],['弯月徽',0,1,2,0,-1,0,0,0,'薄薄一片月亮，几乎没重量'],
 ['龙头徽',1,0,0,0,1,1,0,0,'龙头很重，攻守都有'],['凤首徽',1,0,1,1,0,1,1,1,'火一直烧，越打越旺'],['狐面徽',0,2,1,0,0,0,1,0,'狐狸不急，它等你'],['星云徽',0,1,2,0,0,-1,0,1,'轻得像没有东西']];
/* b 咬合：越尖越大，忽轻忽重；c 撞人时自己被弹掉多少力气；n 几个角 */
const PR=[
 ['橘瓣环',1,1,0,0,0,0,0,0,'六瓣圆圆的，不挑对手',{b:.3,c:.26,n:6}],['三齿辣环',5,0,-1,1,0,0,-1,0,'三颗尖牙，咬到就痛',{b:.75,c:.36,n:3}],['厚锅环',-1,4,1,-1,2,0,0,0,'整圈都是厚铁，撞上去会滑开',{b:.1,c:.12,n:0}],['糖圈环',0,3,3,0,1,0,0,0,'圆圆滑滑，别人咬不住',{b:.05,c:.14,n:0}],
 ['卷浪环',3,2,0,1,0,0,0,0,'五道浪往同一边卷，会把人带偏',{b:.4,c:.26,n:5}],['闪电环',4,-2,-1,1,0,1,0,0,'四道闪电，打中一下吓一跳',{b:.9,c:.4,n:4}],['满天刺环',1,5,0,0,1,0,1,0,'一圈小刺，撞它自己也痛',{b:.35,c:.05,n:12}],['冰晶环',0,2,4,0,0,0,0,0,'六片薄冰，转起来像没有风',{b:.2,c:.16,n:6}],
 ['羽刃环',4,1,1,2,0,0,0,0,'四片羽刃，又快又连续',{b:.35,c:.22,n:8}],['鬃火环',4,0,-1,-1,1,1,0,0,'一圈火鬃毛，重重砸下去',{b:.6,c:.34,n:3}],['六角甲环',-1,4,0,-1,2,0,1,0,'六块厚甲，角度刚好把人弹走',{b:.15,c:.08,n:6}],['双月环',0,2,4,0,1,0,0,0,'两弯月亮一前一后，越转越顺',{b:.25,c:.16,n:2}],
 ['盘龙环',2,1,0,0,1,0,0,0,'龙盘成一圈，头咬人、背挡人',{b:.45,c:.22,n:3}],['火羽环',6,0,1,1,0,1,1,0,'三片大火翼，一扇就飞',{b:.7,c:.36,n:3}],['九尾环',1,5,1,0,0,0,0,0,'九条尾巴轻轻一拨，力气就卸掉',{b:.2,c:.1,n:9}],['星轨环',0,2,5,0,0,-1,0,0,'两道星轨自己转，碰到会滑过去',{b:.1,c:.12,n:0}]];
const PD=[
 ['橘皮盘',1,1,1,0,1,0,0,0,'不轻不重，刚刚好'],['轻铁盘',2,0,0,2,0,0,0,0,'挖空的铁盘，跑得快'],['秤砣盘',0,2,0,-1,3,0,0,0,'跟秤砣一样重，撞不动'],['饼干盘',0,2,3,0,2,0,0,0,'边上厚中间薄，转得久'],
 ['水纹盘',1,2,1,1,0,0,0,0,'水一样平，走得稳'],['铆钉盘',2,0,0,0,1,1,-1,0,'钉满铆钉，撞下去加倍'],['沙石盘',0,4,0,-1,4,0,0,0,'压成一块的沙石，很沉'],['冻湖盘',0,3,4,0,1,-1,0,0,'平得像结冰的湖，摩擦很小'],
 ['风洞盘',0,2,2,3,0,0,0,1,'风从洞里穿过去，越跑越快'],['金爪盘',2,1,-1,0,3,1,0,0,'四只金爪，砸下去就抓住'],['山岩盘',0,4,3,-1,4,-1,1,0,'一座小山，谁来都一样'],['星盘',0,2,4,0,1,0,0,0,'重量全在外圈，停不下来'],
 ['龙鳞盘',1,1,0,0,3,0,0,0,'一片叠一片，撞不穿'],['熔岩盘',3,1,1,1,3,0,0,1,'里面还在烧，怒气也跟着烧'],['勾玉盘',0,5,2,0,2,0,1,0,'三颗勾玉互相拉着，很稳'],['行星盘',0,2,5,0,2,0,0,0,'四颗行星绕着跑，自己会转']];
const PX=[
 ['果核轴',1,1,0,0,0,0,1,0,'短短一截，普通好用'],['辣梗轴',1,0,-1,1,0,1,0,0,'站得高，往下撞更痛'],['粗钢轴',0,1,1,-1,1,-1,2,0,'又粗又矮，扣得很紧'],['细棒轴',0,1,2,0,0,0,1,0,'细细一根，摩擦小'],
 ['弹簧轴',0,1,0,1,0,0,1,0,'里面有弹簧，撞到会缓一下'],['高压轴',2,0,-1,1,0,2,-1,1,'通了电，站得最高，也最容易松'],['根须轴',0,2,0,0,0,-1,3,0,'根抓得很深，几乎拆不散'],['冰柱轴',0,2,3,0,0,-1,1,0,'冷冰冰，转起来很安静'],
 ['涡轮轴',0,1,1,3,0,0,1,1,'一直往里吸风，跑得快'],['獠牙轴',2,0,0,0,1,1,0,0,'四根獠牙往下压，砸得更重'],['石柱轴',0,2,3,-1,1,-2,2,0,'最矮最稳，铲得到别人的底'],['月柱轴',0,1,3,0,-1,0,1,0,'一柱月光，轻轻站着'],
 ['龙脊轴',0,1,0,1,0,0,2,0,'一节一节的龙骨，又韧又牢'],['焰心轴',1,0,1,2,0,1,1,1,'中间烧着一团火，越打越快'],['神木轴',0,4,1,0,1,-1,3,0,'老树的心，谁也扭不断'],['光年轴',0,1,4,1,0,0,2,0,'一道光从中间穿过去']];
/* 轴尖：k 走法 R 绕多大圈 V 走多快 G 抓地 A 冲多猛 P 隔几秒冲一次 F 磨掉多少力气 */
const PT=[
 ['圆头尖',0,0,1,0,0,0,0,0,'绕着圈走，不快不慢',{k:'ring',R:2.1,V:3.2,G:2.2,A:7,P:3.4,F:1}],['平头尖',2,0,-1,3,0,0,0,0,'底下是平的，抓地冲得猛',{k:'rush',R:3.1,V:4.8,G:2.8,A:15,P:1.9,F:1.2}],['大圆尖',0,3,3,-2,1,0,0,0,'又大又圆，站着就不想走',{k:'hold',R:.25,V:1.2,G:3.4,A:0,P:9,F:.52}],['滚珠尖',0,2,3,0,0,0,1,0,'一颗小滚珠，几乎不磨地',{k:'calm',R:1,V:1.7,G:1.3,A:0,P:9,F:.9}],
 ['滑浪尖',2,1,0,2,0,0,0,0,'一下冲近、一下滑远，画一朵花',{k:'rose',R:2,V:4,G:2.4,A:8,P:3,F:1.08}],['闪电尖',3,-1,-2,3,0,0,0,0,'冲到一半会拐弯，躲都躲不掉',{k:'zig',R:2.9,V:5,G:3.2,A:16,P:1.6,F:1.24}],['三脚尖',0,5,1,-2,1,-1,1,0,'三只脚站着，歪了会自己扶正',{k:'hold',R:.3,V:1,G:4,A:0,P:9,F:.8}],['冰针尖',0,2,5,0,0,0,1,0,'细得像针，停在一个点上转',{k:'calm',R:.6,V:1.3,G:1,A:0,P:9,F:.74}],
 ['旋风尖',3,1,0,4,0,0,1,0,'黏着对手绕，一直撞一直撞',{k:'hunt',R:2.2,V:4.8,G:2.7,A:9,P:1.5,F:1}],['狮爪尖',3,1,-2,0,1,0,0,0,'先瞄准，再一口气扑过去',{k:'rush',R:2.6,V:3.4,G:2.6,A:20,P:2.7,F:1.3}],['磐石尖',0,4,1,-3,1,-1,0,0,'放下去就不动了',{k:'hold',R:.1,V:.6,G:5,A:0,P:9,F:.66}],['月针尖',0,1,5,1,-1,0,0,0,'看到人来就轻轻让开',{k:'slip',R:1.5,V:2.4,G:1.7,A:0,P:9,F:.84}],
 ['龙珠尖',1,0,1,1,0,0,0,0,'先盘着，靠近了就扑上去',{k:'wait',R:.7,V:2.4,G:2.5,A:10,P:2.8,F:1.18}],['火羽尖',4,-1,-1,4,0,0,0,0,'一路烧过去，最快也最耗力',{k:'rush',R:2.6,V:5.6,G:3,A:19,P:1.6,F:1.2}],['铃铛尖',0,4,1,-1,0,0,1,0,'叮一声站住，轻轻把人弹开',{k:'wait',R:1.2,V:1.4,G:3,A:6,P:3.4,F:1.2}],['流星尖',0,1,5,2,0,0,1,0,'走椭圆的轨道，撞不太到它',{k:'slip',R:1.8,V:2.9,G:1.8,A:0,P:9,F:.72}]];
/* 手感和平衡的几个数字，都放在这里 */
export const CF={atk:.037,def:.05,sta:.01,spd:.035,mass:.045,dmg:2.5,kn:2,rec:.6,fr:1.26,fs:.034,tF:.18,lkT:3.6,lk:.12,od:16,ok:.19};
const SK=['A','D','S','V','W','H','L','R'];
/* PARTS[槽][系列] */
export const PARTS=[PB,PR,PD,PX,PT].map((L,s)=>L.map((a,i)=>({id:s*16+i,s,i,n:a[0],v:Object.fromEntries(SK.map((k,j)=>[k,a[1+j]])),d:a[9],o:a[10]||{},set:SET[i],r:SET[i].r,t:SET[i].t})));
export const PART=id=>PARTS[id>>4][id&15];
export const ALL=PARTS.flat();
/* ---------- 一颗陀螺的代号：1 + 五个字母 + 贴纸，例如 1aabca3 ---------- */
export const STK=['','橘','冲','王','稳','赢','龙','猫','8','★','♥','⚡','☾','!!','NO.1','财'];
export const enc=(p,s=0)=>'1'+p.map(i=>String.fromCharCode(97+i)).join('')+(s?s.toString(16):'');
export const dec=c=>{if(typeof c!=='string'||!/^1[a-p]{5}[0-9a-f]?$/.test(c))return null;return{p:[...c.slice(1,6)].map(x=>x.charCodeAt(0)-97),s:c[6]?parseInt(c[6],16):0}};
/* 同系列几件 */
export const setOf=p=>{const n={};for(const i of p)n[i]=(n[i]||0)+1;const k=+Object.keys(n).sort((a,b)=>n[b]-n[a])[0];return n[k]>=3?{i:k,n:n[k],f:n[k]>=5?2:1}:null};
export const SETB={a:['攻击更痛','绝招更猛'],d:['更挨得住','绝招更猛'],s:['转得更久','绝招更猛'],b:['怒气涨更快','绝招更猛']};
/* 这颗算哪一型：看五个零件加起来最突出的那一样 */
export function typeOf(p){const f=setOf(p);if(f&&f.f===2)return SET[f.i].t;const v=sum(p),w=PARTS[4][p[4]].o.k,a=v.A+(w==='rush'||w==='zig'||w==='hunt'?2.5:0),d=v.D+v.W*.5+(w==='hold'?2:0),s=v.S+(w==='calm'||w==='slip'?1.5:0),m=Math.max(a,d,s),o=[a,d,s].sort((x,y)=>y-x);return m<4.6||o[0]-o[1]<1.6?'b':m===a?'a':m===d?'d':'s'}
export function sum(p){const v={A:0,D:0,S:0,V:0,W:0,H:0,L:0,R:0};p.forEach((i,s)=>{const q=PARTS[s][i].v;for(const k of SK)v[k]+=q[k]});return v}
/* 画面上那几条：0~1 */
export const bars=(p,lv=0)=>{const v=sum(p),k=1+lv*.03;return{A:cl((v.A+5)/21*k,.04,1),D:cl((v.D+4)/25*k,.04,1),S:cl((v.S+5)/22*k,.04,1),V:cl((v.V+6)/18*k,.04,1),W:cl((v.W+3)/14,.03,1),H:cl((v.H+5)/11,.03,1)}};
/* 组成一颗：算出上场要用的数字。lv 是五个零件的等级（1~5），fair 时大家一样 */
export function mkTop(p,o={}){const v=sum(p),lv=o.lv||[1,1,1,1,1],r=p.map((i,s)=>PARTS[s][i].r),m=o.fair?1.02:1+r.reduce((a,b)=>a+b,0)/5*.008+(lv.reduce((a,b)=>a+b,0)/5-1)*.01,st=setOf(p),R=PARTS[1][p[1]].o,K=PARTS[4][p[4]].o,f=st?st.f:0,ty=st?SET[st.i].t:'';
 return{p,r,lv,ty:typeOf(p),st,u:p[0],w:K,
  atk:(1+v.A*CF.atk)*m*(ty==='a'?1+f*.025:1),def:(1+v.D*CF.def)*m*(ty==='d'?1+f*.025:1),sta:(1+v.S*CF.sta)*m*(ty==='s'?1+f*.025:1),spd:1+v.V*CF.spd,mass:cl(1+v.W*CF.mass,.7,2),hgt:cl(.5+v.H*.09,0,1),lock:(1+v.L*.12)*m,rage:(1+v.R*.1)*(ty==='b'?1+f*.06:1),
  bite:R.b,rec:R.c,um:f===2?1.12:1,rad:RK*(.78+cl(v.W,-2,8)*.006)}}
/* ---------- 场上 ---------- */
/* 盘放大、陀螺相对变小：地方大了，跑得也要快一点才有速度感 */const RK=.86,OK_=1.12,VK=1.18;export const AR=5.6,GAPS=[PI/2,PI/2+TAU/3,PI/2-TAU/3],GW=.36;const GC=GAPS.map(g=>[cos(g),sin(g)]),CGW=cos(GW);
export const inGap=(x,y)=>{const r=hyp(x,y)||1;for(const g of GC)if((x*g[0]+y*g[1])/r>CGW)return true;return false};
/* 每颗陀螺在场上的样子（全部是数字，倒回去重算才方便）。o：tm 队伍，ai 会不会自己按绝招（0~1），bf 强一点或弱一点 */
const T0={x:0,y:0,vx:0,vy:0,w:0,tl:0,en:0,lk:3,on:0,out:0,pt:0,md:0,mt:0,dx:0,dy:0,ph:0,ch:1,
 pw:0,sh:0,sp:0,fi:0,gh:0,fa:0,sl:0,to:0,mg:0,up:0,rf:0,hw:0,ht:-9,wu:-1,wl:0,
 pk:0,fm:1,ff:1,dd:0,mx:0,hn:0,ud:0,un:0,uk:0,dt:0,ab:0,fl:0,wh:0,ll:0,ds:0,ct:0,kb:0,rn:0,cn:0};
export function mkB(L,o={}){const B={n:0,t:0,rs:(o.sd||1)>>>0||1,end:0,win:-1,how:0,ice:o.ice||0,lava:o.lava||0,wild:o.wild||0,hot:o.hot||0,lt:3,lx:0,ly:0,pc:{},ev:[],P:L.map((q,i)=>({...T0,id:i,tm:q.tm??i,ai:q.ai??-1,bf:q.bf||1,en:q.en||0,god:q.god||0,c:q.c}))};return B}
export const snap=B=>({...B,pc:{...B.pc},ev:[],P:B.P.map(p=>({...p}))});
const rnd=B=>{let x=B.rs;x^=x<<13;x>>>=0;x^=x>>>17;x^=x<<5;x>>>=0;B.rs=x;return x/4294967296};
const E=(B,e,p,o)=>{B.ev.push({e,n:B.n,p,...o})};
export const foes=(B,p)=>B.P.filter(q=>q.on&&q.tm!==p.tm);
export function near(B,p){let b=null,d=99;for(const q of B.P)if(q.on&&q.tm!==p.tm){const l=hyp(q.x-p.x,q.y-p.y);if(l<d){d=l;b=q}}return b}
/* 发射：绕着场边滑进来 */
export function launch(B){const n=B.P.length,a0=rnd(B)*TAU;B.P.forEach((p,i)=>{const a=a0+i*TAU/n,r=n>2?4.1:3.8,v=4.4+p.c.spd;p.x=cos(a)*r;p.y=sin(a)*r;p.vx=-sin(a)*v*.8-cos(a)*v*.35;p.vy=cos(a)*v*.8-sin(a)*v*.35;p.w=90+rnd(B)*10;p.fm=.88+rnd(B)*.24;p.ff=.86+rnd(B)*.28;p.on=1;p.pt=.9+rnd(B)*.7;p.ph=rnd(B)*TAU;p.en=Math.max(p.en,18)})}
/* 现在按绝招好不好：1 是刚刚好 */
export function sweet(B,p){const q=near(B,p),w=ULT[p.c.u].w;if(w==='low')return p.w<36?1:0;if(!q)return 0;const dx=q.x-p.x,dy=q.y-p.y,l=hyp(dx,dy)||1;if(w==='near'){const v=((p.vx-q.vx)*dx+(p.vy-q.vy)*dy)/l,g=l-p.c.rad-q.c.rad;return g<1.7&&v>1.5&&g/v<.42?1:0}if(w==='edge')return hyp(q.x,q.y)>3.35?1:0;return hyp(q.vx,q.vy)>4.7?1:0}
function hurt(B,q,n,by,k=1){if(!q.on||n<=0)return 0;let m=n;if(q.sh>0)m*=.3;if(q.fi>0&&q.c.u===14)m*=.6;if(q.god)m*=.3;q.ab+=n-m;q.w-=m;q.dt+=m;q.en=Math.min(100,q.en+m*1.5*q.c.rage);if(by&&by!==q){by.dd+=m;if(m>by.mx)by.mx=m;by.en=Math.min(100,by.en+m*1.15*by.c.rage);q.hw=by.id;q.ht=B.t}return m}
const loose=(B,q,n)=>{if(n<=0||q.god)return;if(q.sh>0)n*=.3;n/=q.c.lock;const a=Math.ceil(q.lk);q.lk-=n;q.ll+=n;if(Math.ceil(q.lk)<a&&q.lk>0)E(B,'click',q.id,{v:Math.ceil(q.lk)})};
/* 绝招 */
export function ult(B,p){if(!p.on||p.en<100||B.end)return 0;const g=sweet(B,p),u=p.c.u,q=near(B,p),k=(g?1.55:1)*p.c.um*p.bf,A=.6+.4*p.c.atk;p.en=0;p.un++;if(g)p.uk++;p.ut=B.t;const d0=p.dd;let dx=0,dy=0,l=9,rq=0;if(q){dx=q.x-p.x;dy=q.y-p.y;l=hyp(dx,dy)||1;rq=hyp(q.x,q.y)||1}
 E(B,'ult',p.id,{u,g,q:q?q.id:-1});
 const dash=v=>{if(!q)return;const tx=q.x+q.vx*.12-p.x,ty=q.y+q.vy*.12-p.y,m=hyp(tx,ty)||1;p.vx=tx/m*v;p.vy=ty/m*v;p.md=1;p.mt=.5},push=(f,r)=>{if(!q)return;const s=f/(.55+.45*q.c.mass)*(q.sh>0?.3:1);q.vx+=(dx/l*(1-r)+q.x/rq*r)*s;q.vy+=(dy/l*(1-r)+q.y/rq*r)*s};
 if(u===0){if(q){q.to=.85*k;hurt(B,q,6.5*A*k,p)}}
 else if(u===1){p.pw=.9;p.pk=1.2+1.05*k;dash(9)}
 else if(u===2){p.sh=2.1+.5*k;p.rf=1.35*k}
 else if(u===3){p.w=Math.min(100,p.w+6.5*k*(.5+.5*p.c.sta));p.tl=0}
 else if(u===4){if(q&&l<5.4){push(6.4*k*(1-l/11),.6);hurt(B,q,6*A*k,p)}}
 else if(u===5){if(q){hurt(B,q,7.2*A*k,p);loose(B,q,.2*k);q.vx*=.35;q.vy*=.35;q.tl=Math.min(1,q.tl+.35)}}
 else if(u===6){p.sp=3.4;p.pk=1.2*k;p.sh=.5}
 else if(u===7){if(q){q.sl=2.1*k;hurt(B,q,4.8*A*k,p)}}
 else if(u===8){p.fa=1.5+.4*k;p.pk=k;dash(5.5)}
 else if(u===9){if(q){push(4.6*k,.2);hurt(B,q,5.6*A*k,p);loose(B,q,.62*k)}}
 else if(u===10){if(q){push(5.6*k*(l<4.4?1:.45),.5);hurt(B,q,6.6*A*k,p);q.tl=Math.min(1,q.tl+.5)}}
 else if(u===11){p.gh=1.7+.4*k;p.pk=k}
 else if(u===12){p.up=.9;p.pk=1.3*k;dash(8.8)}
 else if(u===13){p.w=Math.min(100,p.w+4.6*k);p.fi=2.3;p.pk=.9*k;p.tl=0}
 else if(u===14){p.fi=3;p.pk=k*.8;p.sh=Math.max(p.sh,.35)}
 else if(u===15){if(q){p.mg=1.1;p.pk=k}}
 p.ud+=p.dd-d0;return g?2:1}
/* 加油：一回合一次。刚被撞重、摇摇晃晃的时候喊，效果最好 */
export function cheer(B,p){if(!p.on||p.ch<=0||B.end)return 0;const g=p.tl>.35||B.t-p.ht<.7&&p.wl>3||p.w<26?1:0;p.ch=0;p.w=Math.min(100,p.w+(g?5:2.5));p.tl*=.2;p.en=Math.min(100,p.en+(g?16:9));if(g)p.lk=Math.min(3,p.lk+.25);E(B,'cheer',p.id,{g});return 1}
/* 电脑（和模拟的玩家）按绝招：越会玩，越会等好时机 */
function brain(B,p){if(p.en>=100){if(p.wu<0)p.wu=B.t+1+rnd(B)*(5.5-3*p.ai);const g=sweet(B,p);if(g&&rnd(B)<(.004+.09*p.ai*p.ai)||B.t>p.wu){ult(B,p);p.wu=-1}}if(p.ch>0&&p.w<30&&rnd(B)<.004*p.ai)cheer(B,p)}
function step1(B,p){const c=p.c,K=c.w,dt=DT;for(const k of['pw','sh','sp','fi','gh','fa','sl','to','mg','up','mt'])if(p[k]>0)p[k]=Math.max(0,p[k]-dt);if(p.sh<=0)p.rf=0;if(p.mt<=0)p.md=0;
 p.en=Math.min(100,p.en+(B.wild?7:B.hot?6:4.3)*c.rage*dt);
 const k=cl(p.w/100,0,1),r=hyp(p.x,p.y)||.001,ux=p.x/r,uy=p.y/r,q=near(B,p);let R=K.R*OK_,V=K.V*VK*c.spd*(.4+.6*k);p.ph+=dt*(K.k==='rose'?1.9:1.1);
 if(K.k==='rose')R=(2+1.5*sin(p.ph))*OK_;else if(K.k==='slip')R=(K.R+.7*sin(p.ph*2))*OK_;
 let tx=-uy*V*Math.min(1,r/.5),ty=ux*V*Math.min(1,r/.5);tx+=ux*(R-r)*2;ty+=uy*(R-r)*2;
 let l=9,dx=0,dy=0;if(q){dx=q.x-p.x;dy=q.y-p.y;l=hyp(dx,dy)||1;dx/=l;dy/=l;
  if(K.k==='hunt'){tx=tx*.45+dx*V*.75;ty=ty*.45+dy*V*.75}
  if(K.k==='slip'&&l<2.5&&q.gh<=0){const e=(2.5-l)*2.1*(.4+.6*k),s=-uy*dx+ux*dy>0?-1:1;tx+=-dx*e*.7-uy*s*e*.7-ux*(r>2.4?e:0);ty+=-dy*e*.7+ux*s*e*.7-uy*(r>2.4?e:0)}
}
 /* 隔一阵子就冲一次 */
 if(q&&K.A>0&&p.md===0&&p.sl<=0){p.pt-=dt*(B.hot?1.35:1);if(p.pt<=0&&(K.k!=='wait'||l<3)&&(l>1.5||K.k==='hunt')){p.pt=K.P*(.7+rnd(B)*.6);p.md=2;p.mt=.75;p.rn++;const m=.16+rnd(B)*.14,er=(rnd(B)-.5)*(K.k==='zig'?1.2:.42),ax=q.x+q.vx*m-p.x,ay=q.y+q.vy*m-p.y,al=hyp(ax,ay)||1,cs=cos(er),sn=sin(er);p.dx=(ax*cs-ay*sn)/al;p.dy=(ax*sn+ay*cs)/al;E(B,'rush',p.id)}}
 const G=K.G*(.45+.55*k)*(B.ice?.62:1)*(p.sl>0?.12:1);let ax=(tx-p.vx)*G,ay=(ty-p.vy)*G;const am=hyp(ax,ay),lim=11*(p.sl>0?.3:1);if(am>lim){ax*=lim/am;ay*=lim/am}
 if(p.md===2&&p.sl<=0){/* 冲：盯着对手，边冲边修一点方向 */if(q){const h=(K.k==='zig'?(p.mt<.5?9:0):K.k==='hunt'?6:3.2)*dt;p.dx+=dx*h;p.dy+=dy*h;const m=hyp(p.dx,p.dy)||1;p.dx/=m;p.dy/=m}const f=(3.6+K.A*.26)*1.3*c.spd*(.45+.55*k);ax=(p.dx*f-p.vx)*8.5;ay=(p.dy*f-p.vy)*8.5}else if(p.md===1){ax*=.2;ay*=.2}else if(p.fa>0&&q){ax=(dx*7.6-p.vx)*10;ay=(dy*7.6-p.vy)*10}
 /* 碗底会把人拉回来 */const bw=p.sl>0?1.1:2.3;ax-=p.x*bw*.55;ay-=p.y*bw*.55;
 if(p.to>0){ax+=ux*9.5-uy*9;ay+=uy*9.5+ux*9}
 if(p.mg>0&&q){const f=15*p.pk;q.vx-=dx*f*dt;q.vy-=dy*f*dt;if(l<2.8){const n=Math.min(7.5*p.pk*dt,q.w);const d=hurt(B,q,n,p);p.ud+=d;p.w=Math.min(100,p.w+d*.5)}}
 if(p.fi>0)for(const o of B.P)if(o.on&&o.tm!==p.tm&&hyp(o.x-p.x,o.y-p.y)<2.35)p.ud+=hurt(B,o,4.3*p.pk*(.6+.4*c.atk)*dt,p);
 if(p.gh>0)p.w=Math.min(100,p.w+3.6*p.pk*dt);
 const sp=hyp(p.vx,p.vy);if(sp>7.5&&p.md!==1&&p.fa<=0){const f=1-1.1*dt;p.vx*=f;p.vy*=f}
 p.vx+=ax*dt;p.vy+=ay*dt;p.x+=p.vx*dt;p.y+=p.vy*dt;p.ds+=sp*dt;if(r<1.2)p.ct+=dt;
 /* 转久了会慢下来：走得越快越耗力，时间拖久了大家都撑不住 */
 let f=(CF.fr+CF.fs*Math.min(sp,7))*(1+(K.F-1)*CF.tF)/c.sta*p.ff*(1+p.tl*.35)*(p.sl>0?1.25:1);if(B.t>CF.od)f*=1+(B.t-CF.od)*CF.ok;p.w-=f*dt;p.fl+=f*dt;
 const wb=p.w<28?(28-p.w)/28*.5:0;p.tl=Math.max(wb,p.tl-dt*(.35+.75*k));
 if(B.lava&&B.lt<0&&hyp(p.x-B.lx,p.y-B.ly)<1.25)hurt(B,p,7*dt,null);
 /* 场边：墙会弹回来，红色缺口会掉出去 */
 const r2=hyp(p.x,p.y),lm=AR-c.rad*.62;if(r2>lm){const nx=p.x/r2,ny=p.y/r2,vn=p.vx*nx+p.vy*ny;if(inGap(p.x,p.y)){if(r2>AR+.45){if(p.god){p.x*=.5;p.y*=.5;p.vx=p.vy=0;return}p.on=0;p.out=2;E(B,'out',p.id,{by:B.t-p.ht<3?p.hw:-1});return}}else if(vn>0){p.x=nx*lm;p.y=ny*lm;p.vx-=nx*vn*1.62;p.vy-=ny*vn*1.62;if(vn>1.6){p.wh++;hurt(B,p,Math.min(2.6,vn*.24),null);if(vn>3.4)loose(B,p,(vn-3)*.035);p.tl=Math.min(1,p.tl+vn*.05);p.md=0;p.mt=0;E(B,'wall',p.id,{v:vn})}}}
 if(p.lk<=0){p.on=0;p.out=3;E(B,'burst',p.id,{by:p.hw});return}
 if(p.w<=0){if(p.god){p.w=30;return}p.w=0;p.on=0;p.out=1;E(B,'stop',p.id,{by:p.hw})}}
/* 撞在一起 */
function clash(B,a,b){const dx=b.x-a.x,dy=b.y-a.y,l=hyp(dx,dy)||.01,d=a.c.rad+b.c.rad;if(l>=d||a.gh>0||b.gh>0)return;const nx=dx/l,ny=dy/l,ma=a.c.mass*(a.sh>0?2.4:1),mb=b.c.mass*(b.sh>0?2.4:1),M=ma+mb,o=d-l;a.x-=nx*o*mb/M;a.y-=ny*o*mb/M;b.x+=nx*o*ma/M;b.y+=ny*o*ma/M;const rv=(a.vx-b.vx)*nx+(a.vy-b.vy)*ny;if(rv<=0)return;
 const J=rv*1.55/(1/ma+1/mb);a.vx-=nx*J/ma;a.vy-=ny*J/ma;b.vx+=nx*J/mb;b.vy+=ny*J/mb;const ky=a.id*8+b.id;if(B.t-(B.pc[ky]??-9)<.14)return;B.pc[ky]=B.t;
 const go=(p,q,s)=>{const c=p.c,e=q.c,k=cl(p.w/100,0,1),x=rnd(B),cr=x>1-.16*c.bite;let ro=(1-.4*c.bite+x*.9*c.bite)*(.78+rnd(B)*.44)*p.fm;if(cr)ro+=.45;const pw=p.pw>0?p.pk:p.up>0?1+.45*p.pk:p.fa>0?.62*p.pk:p.md===2?1.24:1,cu=q.pw>0||q.up>0||q.fa>0?.38:q.md===2?.76:1;
   let P=c.atk*(.62+.155*Math.min(rv,11))*(.4+.6*k)*ro*pw*cu*p.bf*(B.hot?1.12:1);/* 重心：低的铲到别人的底，高的往下砸 */const h=c.hgt-e.hgt;const D=P*CF.dmg/e.def*(h>0?1+h*.22:1);let Kn=P*CF.kn/(e.mass*(.36+.8*cl(q.w/100,0,1)))*(h<0?1-h*.3:1);if(q.sh>0)Kn*=.3;
   const got=hurt(B,q,D,p);if(p.pw>0||p.up>0||p.fa>0)p.ud+=got;q.wl=got;q.vx+=nx*s*Kn-ny*s*Kn*.3;q.vy+=ny*s*Kn+nx*s*Kn*.3;q.kb+=Kn;q.tl=Math.min(1,q.tl+D*.05+(h<0?-h*.12:0)+(p.up>0?.5:0));if(D>CF.lkT||p.up>0)loose(B,q,(Math.max(0,D-CF.lkT)*CF.lk+(p.up>0?.34*p.pk:0))*(1+c.bite*.3)*(1.9-1.5*cl(q.w/100,0,1)));p.hn++;if(cr)p.cn++;
   /* 撞别人，自己也会弹掉一点力气；对方越硬弹越多 */const rc=c.rec*P/pw*(.55+.45*e.def)*CF.rec;p.w-=rc;p.fl+=rc;return{D:got,cr,P}};
 const A=go(a,b,1),C=go(b,a,-1);
 for(const[p,q,s,D]of[[a,b,1,C],[b,a,-1,A]]){/* 铁壁：他多大力，弹他多远 */if(p.rf>0&&p.sh>0){const f=(1.7+D.P*1.25)*p.rf/(.6+.4*q.c.mass);q.vx+=nx*s*f;q.vy+=ny*s*f;p.ud+=hurt(B,q,D.P*1.35*p.rf,p);E(B,'reflect',p.id,{q:q.id})}if(p.sp>0){p.ud+=hurt(B,q,(1.3+D.P*.85)*p.pk,p);loose(B,q,.06*p.pk)}}
 if(a.pw>0){a.pw=0;a.md=0}if(b.pw>0){b.pw=0;b.md=0}if(a.up>0)a.up=0;if(b.up>0)b.up=0;if(a.md)a.mt=Math.min(a.mt,.05);if(b.md)b.mt=Math.min(b.mt,.05);
 const D=Math.max(A.D,C.D);E(B,'hit',a.id,{q:b.id,v:rv,d:D,to:A.D>=C.D?b.id:a.id,x:a.x+nx*a.c.rad,y:a.y+ny*a.c.rad,cr:A.cr&&A.D>=C.D||C.cr&&C.D>A.D?1:0})}
/* 走一格。I 是这一格按下的键 [[谁, 1 绝招 | 2 加油]] */
export function step(B,I){B.n++;B.t=B.n*DT;if(I)for(const[i,k]of I){const p=B.P[i];if(p)k===1?ult(B,p):cheer(B,p)}
 if(B.lava){B.lt-=DT;if(B.lt<-2.4){B.lt=3.4;const a=rnd(B)*TAU,r=.6+rnd(B)*2.6;B.lx=cos(a)*r;B.ly=sin(a)*r;E(B,'lava',-1,{x:B.lx,y:B.ly})}}
 for(const p of B.P)if(p.on){if(p.ai>=0&&!B.end)brain(B,p);step1(B,p)}
 const P=B.P;for(let i=0;i<P.length;i++)if(P[i].on)for(let j=i+1;j<P.length;j++)if(P[j].on&&P[i].on)clash(B,P[i],P[j]);
 if(!B.end){let t=-1,n=0;for(const p of P)if(p.on&&p.tm!==t){t=p.tm;n++}if(n<=1){let q=null;for(const p of P)if(p.out&&(!q||p.w<q.w||p.tm!==t))q=p;B.end=1;if(n===0){/* 同时停：刚刚力气多的赢 */const s=[...P].sort((a,b)=>(a.out===1)-(b.out===1)||b.dd-a.dd)[0];t=s.tm;q=P.find(p=>p.tm!==t)}B.win=t;B.how=q?q.out:1;E(B,'end',-1)}}}
export const PTS=[0,1,2,2],HOWN=['','停下来了','飞出场了','撞散架了'];
/* 快速打完一场（算胜率、算建议用）：a、b 是 mkTop 的结果 */
export function fight(a,b,sd,o={}){const B=mkB([{c:a,ai:o.sa??.6,bf:o.fa},{c:b,ai:o.sb??.6,bf:o.fb}],{sd,...o});for(let i=0;i<4;i++)rnd(B);launch(B);while(!B.end&&B.n<7000){step(B);B.ev.length=0}return B}
export const rate=(a,b,n,sd=7,o)=>{let w=0;for(let i=0;i<n;i++)w+=fight(a,b,sd+i*7919,o).win===0?1:0;return w/n};
