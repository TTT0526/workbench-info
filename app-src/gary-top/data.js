/* ---------- 对手、陀螺箱、碎片、推荐、战斗报告：都不碰画面 ---------- */
import {SET,SLOT,PARTS,PART,ALL,ULT,WHEN,WALK,TY,typeOf,sum,setOf,mkTop,fight,rate} from './rules.js';
export const VEN=[{k:'st',n:'橘子街',d:'平平的场子，看谁撞得准',c:'#e8862a'},{k:'be',n:'沙滩',d:'海风吹着，心情很好',c:'#1fa8d0'},{k:'fa',n:'老工厂',d:'铁做的盘，撞起来特别响',c:'#6a7682'},{k:'ic',n:'冰湖',d:'地很滑，冲出去就收不住',ice:1,c:'#3a8ae0'},{k:'vo',n:'火山口',d:'地上亮红光的地方会烫，站在上面掉力气',lava:1,c:'#c23a1a'},{k:'sk',n:'天空王座',d:'最厉害的人都在这里',c:'#8a5ae0'}];
export const WN={gary:'Gary',dave:'Dave',granny:'老奶奶',cat:'小猫',penguin:'企鹅',xiaoliu:'小六',ballball:'球球'};
const L_=s=>[...s].map(c=>c.charCodeAt(0)-97);
/* 挑战之路：[谁, 陀螺的名字, 五个零件, 他说的话]。五关一个地方，第五关是 Dave */
const RD=[['cat','毛线球','ddddd','喵，看我转！'],['ballball','皮球一号','adaad','我圆，它也圆'],['penguin','冰棒','dhddd','融化之前打完它'],['granny','老花镜','cccdc','慢慢来，不急'],['dave','铁头','ccbcb','橘子都是我的，陀螺也是！'],
 ['xiaoliu','小浪花','eeaee','浪来了，站稳哦'],['cat','跳跳鱼','bebie','抓得到我吗'],['ballball','沙堡','ggcgg','我堆了一个下午'],['penguin','碎冰机','hhdhh','凉快凉快'],['dave','大鲨鱼','ebeff','这片海也是我的！'],
 ['granny','缝纫机','cgkgc','哒哒哒，缝好了'],['xiaoliu','电老鼠','fffff','小心触电'],['cat','铁爪','jbfbj','爪子刚磨过'],['ballball','大齿轮','gckck','我很重，先说好'],['dave','起重机','kckkk','推得动我再说！'],
 ['penguin','冰上飞','hhlhl','这里是我家'],['cat','雪地猫','iieii','快到你看不见'],['granny','暖炉','kogkg','外面冷，进来坐'],['xiaoliu','北极星','lllll','它从来不停'],['dave','雪怪','jjkjj','吼——！'],
 ['ballball','小火球','njnbn','烫烫烫！'],['cat','烫脚猫','nfjnf','地板太热，停不下来'],['granny','老砂锅','kkokk','小火慢慢炖'],['xiaoliu','流火','nnini','借你一点火'],['dave','火山王','nnnnn','你看，整座山都听我的！'],
 ['penguin','云上冰','phphp','这么高，也有冰'],['cat','九条命','ooooo','掉一条，还有八条'],['ballball','小行星','ppppp','我绕着自己转'],['granny','传家龙','mmmmm','我年轻的时候，也是冠军'],['dave','天王','mnmnn','赢了我，橘子……分你一半！']];
const rs=n=>{let s=(n*7919+13)%2147483647;return()=>(s=s*48271%2147483647)/2147483647};
export function foeOf(n){const v=Math.floor((n-1)/5)%6,b=(n-1)%5===4;if(n<=30){const[w,nm,p,say]=RD[n-1];return{n,v,boss:b,w,nm,p:L_(p),say,lv:Math.min(5,1+Math.floor((n-1)/6)),ai:Math.min(.78,.04+(n-1)*.024+(b?.06:0)),bf:.8+Math.min(.2,(n-1)*.0066)+(b?.03:0)}}
 /* 三十关以后没有尽头：对手自己乱配，越来越强 */
 const r=rs(n),T=8+Math.floor(r()*8),p=[0,1,2,3,4].map(()=>r()<.45?T:4+Math.floor(r()*12)),W=['cat','granny','penguin','xiaoliu','ballball'];return{n,v,boss:b,w:b?'dave':W[Math.floor(r()*5)],nm:SET[p[1]].n+['旋风','铁骑','怪客','独角','闪客'][Math.floor(r()*5)],p,say:b?'我又回来了！':'听说你很厉害',lv:5,ai:.8,bf:Math.min(1.22,1+(n-30)*.006)}}
/* ---------- 陀螺箱 ----------
   一箱是一整颗陀螺，拆成五个零件，每个部位一个。每箱至少有一个稀有以上；每十箱一定有一个传说 */
export const BOX=80,RATE=[.56,.3,.115,.025],PITY=10,SHD=[4,8,20,50],EXC=[20,45,120,320];
export const upc=(id,lv)=>[6,12,25,50][PART(id).r]*lv,MAXL=5;
const pickR=(s,r,R)=>{const L=PARTS[s].filter(q=>q.r===r);return L[Math.floor(R()*L.length)]};
export function roll(S,R=Math.random,fix){const g=fix?[...fix]:(()=>{S.py=(S.py||0)+1;const q=SLOT.map(()=>{let x=R(),i=0;while(i<3&&x>=RATE[i]){x-=RATE[i];i++}return i});if(!q.some(r=>r>0))q[Math.floor(R()*5)]=1;if(q.includes(3))S.py=0;else if(S.py>=PITY){q[Math.floor(R()*5)]=3;S.py=0}return q.map((r,s)=>pickR(s,r,R).id)})();
 S.nb=(S.nb||0)+1;return g.map(id=>gain(S,id))}
/* 拿到一个零件：没有的放进工坊，有了的变碎片 */
export function gain(S,id){if(S.pt[id]){const n=SHD[PART(id).r];S.sh=(S.sh||0)+n;return{id,sh:n}}S.pt[id]=1;return{id,nw:1}}
/* 旧版的陀螺换成哪一套 */
export const OLD={orange:0,pan:2,donut:3,chili:1,sushi:3,cactus:6,wave:4,mill:2,cone:7,burger:0,saw:5,turtle:10,drum:5,fan:8,cube:7,magnet:10,phoenix:13,icedragon:12,moon:11,lion:9,galaxy:15,thunder:12,fox:14,god:13},OLDN={orange:'小橘陀',pan:'铁锅盖',donut:'甜甜圈',chili:'小辣椒',sushi:'寿司卷',cactus:'仙人掌',wave:'大浪花',mill:'老石磨',cone:'冰淇淋',burger:'大汉堡',saw:'飞锯',turtle:'玄武甲',drum:'雷鼓',fan:'龙卷扇',cube:'水晶方',magnet:'磁铁王',phoenix:'火凤凰',icedragon:'冰霜龙',moon:'月光轮',lion:'黄金狮',galaxy:'银河眼',thunder:'雷霆龙王',fox:'九尾狐',god:'橘子神'};
/* 旧存档：每颗旧陀螺送一整套（五个零件），等级跟着带过来；两颗换到同一套，第二颗变碎片。旧资料留着不删 */
export function convert(S){const out=[];for(const k in S.own||{}){const i=OLD[k];if(i==null||!(S.own[k]>0))continue;const lv=Math.max(1,Math.min(MAXL,Math.ceil(S.own[k]/2)));let sh=0;for(let s=0;s<5;s++){const id=s*16+i;if(S.pt[id]){sh+=SHD[SET[i].r];S.pt[id]=Math.max(S.pt[id],lv)}else S.pt[id]=lv}S.sh=(S.sh||0)+sh;out.push({k,i,lv,sh})}return out}
/* ---------- 自动推荐 ---------- */
const WT_={a:{A:1.2,D:.25,S:.2,V:.45,W:.3,H:.15,L:.25,R:.4},d:{A:.15,D:1.2,S:.5,V:-.1,W:.6,H:-.2,L:.7,R:.3},s:{A:.1,D:.6,S:1.25,V:.1,W:.15,H:-.1,L:.5,R:.3},b:{A:.75,D:.75,S:.75,V:.25,W:.3,H:0,L:.45,R:.5}},WK={a:{rush:3,zig:3,hunt:2.4,wait:1,rose:1},d:{hold:2.6,wait:2,calm:.6},s:{calm:2.6,slip:2.8,hold:1},b:{ring:1.6,rose:2,wait:2.4,hunt:1.2}},UK={a:[1,5,8,9,13,12],d:[2,6,10,14],s:[3,11,15,7],b:[0,4,8,12,5]};
export function suggest(S,ty){const w=WT_[ty],sc=q=>{let v=0;for(const k in w)v+=w[k]*q.v[k];if(q.s===4)v+=(WK[ty][q.o.k]||0);if(q.s===0)v+=UK[ty].includes(q.i)?2:0;return v+(S.pt[q.id]-1)*.35+q.r*.25},C=PARTS.map(L=>L.filter(q=>S.pt[q.id]).map(q=>({i:q.i,v:sc(q)})).sort((a,b)=>b.v-a.v).slice(0,5));let best=null,bv=-1e9,same=null,tv=-1e9;const go=(s,p,v)=>{if(s===5){const f=setOf(p);if(f)v+=f.f*.9;if(v>bv){bv=v;best=[...p]}if(v>tv&&typeOf(p)===ty){tv=v;same=[...p]}return}for(const c of C[s]){p[s]=c.i;go(s+1,p,v+c.v)}};go(0,[],0);/* 真的算这一型的里面挑最好的；一颗都配不出来，才拿别型的 */return same||best}
/* ---------- 跟四种类型各打几场，看看自己这颗厉不厉害 ---------- */
export const SPAR={a:[1,1,1,1,1],d:[2,2,2,2,2],s:[3,3,3,3,3],b:[0,0,0,0,0]};
export function*trial(p,lv,n=10){const me=mkTop(p,{lv}),o={};for(const t of['a','d','s','b']){let w=0;const f=mkTop(SPAR[t].map((x,s)=>x+(s<3?4:0)),{lv:[2,2,2,2,2]});for(let i=0;i<n;i++){w+=fight(me,f,900+i*7919+t.charCodeAt(0)).win===0?1:0;if(i%2)yield null}o[t]=w}yield o}
/* 建议换什么：拿有的零件一个一个换上去，跟刚才那个对手再打十几场，真的比较会赢才说 */
export function*advise(S,p,foe,n=12){const lv=q=>q.map((i,s)=>S.pt[s*16+i]||1),F=mkTop(foe.p,{lv:Array(5).fill(foe.lv||1),fair:foe.fair}),op={fb:foe.bf||1,sb:foe.ai??.5,ice:foe.ice,lava:foe.lava},run=q=>{let w=0;const M=mkTop(q,{lv:lv(q),fair:foe.fair});for(let i=0;i<n;i++)w+=fight(M,F,311+i*6007,op).win===0?1:0;return w/n},b0=run(p);yield null;let best=null;
 for(let s=0;s<5;s++){const C=PARTS[s].filter(q=>S.pt[q.id]&&q.i!==p[s]).sort((a,b)=>b.r-a.r||S.pt[b.id]-S.pt[a.id]).slice(0,7);for(const c of C){const q=[...p];q[s]=c.i;const r=run(q);yield null;if(r>b0+.12&&(!best||r>best.r))best={s,id:c.id,r,b0,p:q}}}yield{best,b0}}
/* ---------- 战斗报告：哪个零件立功，哪里吃亏 ---------- */
export function report(p,A,win,how){/* A 是这一场每一回合加起来的数字 */const n=Math.max(1,A.n),q=p.map((i,s)=>PARTS[s][i]),W=q[4].o.k,ring=A.dd-A.ud,L=[],B=[];
 L.push([A.ud/n/11+(A.uk/Math.max(1,A.un))*.35,0,A.un?`绝招「${ULT[p[0]].n}」放了 ${A.un} 次${A.uk?`，${A.uk} 次时机刚刚好`:''}`:'']);
 L.push([ring/n/34,1,`撞了他 ${A.hn} 下，最猛的一下打掉他${['半成','半成','一成','一成半','两成','两成半','三成'][Math.min(6,Math.round(A.mx/5))]}力气`]);
 L.push([(A.kb/n<9?.62:.2)+q[2].v.W*.05,2,'被撞的时候站得住，没有飞远']);L.push([A.ll/n<.5?.55+q[3].v.L*.06:.1,3,'扣得很紧，零件几乎没松']);L.push([(W==='rush'||W==='zig'||W==='hunt'?A.rn/n/9:.25)+(A.fl/n<48?.45:0),4,W==='rush'||W==='zig'||W==='hunt'?`冲出去 ${A.rn} 次，一直让他没得喘`:'很省力，转到最后还有劲']);
 if(how===2||A.o2)B.push([1.2-q[2].v.W*.1,2,'太轻了，被一撞就飞出场']);if(A.o3)B.push([1.3-q[3].v.L*.12,3,'扣得不够紧，被撞散了']);if(A.un===0)B.push([.8,0,'绝招一次都没放到']);else if(A.uk===0)B.push([.55,0,`绝招放得不是时候。记得${WHEN[ULT[p[0]].w][0]}再按`]);
 if(ring/n<14)B.push([.7-ring/n/40,1,'撞得不够痛，他不怕你']);if(A.fl/n>62)B.push([.5+(A.fl/n-62)/40,4,'跑得太累，力气都花在路上']);if(A.dt/n>58)B.push([.45+(A.dt/n-58)/60,2,'挨撞的时候扛不住']);
 L.sort((a,b)=>b[0]-a[0]);const g=L.find(x=>x[2]);B.sort((a,b)=>b[0]-a[0]);const bad=B.find(x=>x[1]!==g[1])||null;return{good:{id:q[g[1]].id,t:g[2]},bad:bad&&{id:q[bad[1]].id,t:bad[2]}}}
export const CNT=['dd','ud','un','uk','hn','dt','ab','fl','kb','ll','rn','wh','ds'];
/* 走法预览：同一套规则跑一遍，把脚印记下来 */
export {SET,WALK,TY,typeOf,rate};
