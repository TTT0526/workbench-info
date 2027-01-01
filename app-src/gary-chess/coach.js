/* ---------- 军师：推荐买谁、往哪个方向走、怎么排、装备给谁、输在哪里 ----------
   全部只看盘面算，不碰画面，node 里也能跑。给的都是「建议」，玩家可以不照做。 */
import{PL,PC,PO,TR,DUO,JB,IT_,ITS,COLS,ROWS,MAXLV,NEED,all,nSame,canBuy,traits,ofT,uVal,fitV,mkFight,runF,mkR,teamOf,leaper,live,isMon,monTeam,boss,income,JN}from'./rules.js';
const T3=['nb','an','fr','se','sp','gd','wa','sh','mg','as'],isD=k=>!!DUO[k],front=k=>PO[k].j==='gd'||PO[k].j==='wa',cl=(v,a,b)=>Math.max(a,Math.min(b,v));
/* 十个方向：都是电脑互打几万场挑出来的，前面几个便宜好找 */
export const PLANS=[
 {k:'an',n:'动物园',d:'人好找，打得又快，新手最稳'},
 {k:'nb',n:'街坊队',d:'一开打全队就有护盾'},
 {k:'mg',n:'法师团',d:'靠技能炸全场，前面要有人挡'},
 {k:'as',n:'刺客团',d:'一开场就跳进对面后排'},
 {k:'sh',n:'射手队',d:'站得远打得痛，别让人靠近'},
 {k:'fr',n:'水果摊',d:'越打血越多，慢慢磨赢'},
 {k:'se',n:'海鲜大餐',d:'开打就有怒气，技能放得最早'},
 {k:'gd',n:'铁桶阵',d:'全队都很硬，打不穿'},
 {k:'wa',n:'吸血战士',d:'边打边回血，越打越猛'},
 {k:'sp',n:'太空队',d:'天上一直劈雷下来'}].map((p,i)=>({...p,i,u:PL.find(q=>q[0]===p.k)[1],e:TR[p.k][1]}));
/* 一套阵容和我现在有的人合不合 */
export function planFit(p,P){const L=all(p),own={};for(const u of L)own[u.k]=Math.max(own[u.k]||0,u.s+Math.min(.6,(nSame(p,u.k,u.s)-1)*.3));let v=0;for(const k of P.u)if(own[k])v+=[0,1,2.4,5][Math.floor(own[k])]*PO[k].t**.35+(own[k]%1)*1.4+(ofT(PO[k],P.k)?.7:0);return v-P.i*.03}
export function dirs(p,n=3,pin){const have=new Set(all(p).map(u=>u.k)),L=PLANS.map(P=>({P,v:planFit(p,P)+(pin===P.k?99:0)+(have.size?0:P.u.filter(k=>p.shop.includes(k)).length)})).sort((a,b)=>b.v-a.v).slice(0,n);return L.map(({P,v})=>{const h=P.u.filter(k=>have.has(k)),ms=P.u.filter(k=>!have.has(k)).sort((a,b)=>PO[a].t-PO[b].t),t=all(p).length?new Set(all(p).filter(u=>ofT(PO[u.k],P.k)).map(u=>u.k)).size:0,nx=TR[P.k][2].find(x=>x>t)||TR[P.k][2].at(-1);return{k:P.k,n:P.n,e:P.e,d:P.d,v,have:h,miss:ms,t,nx,P}})}
/* ---------- 推荐买谁 ---------- */
export function advise(G,p,o={}){const L=all(p),D=dirs(p,2,o.pin),main=L.length?D[0]:null,t0=traits(p.board),bk=new Set(p.board.map(u=>u.k)),fr=p.board.filter(u=>front(u.k)).length,ba=p.board.length-fr,free=p.lv-p.board.length-p.bench.filter(Boolean).length,full=!p.bench.some(b=>!b);
 const R=p.shop.map((k,i)=>{if(!k)return null;const q=PO[k],n=nSame(p,k,1),n2=nSame(p,k,2),n3=nSame(p,k,3);let s=q.t*3+4,r='',w='';const say=(v,x,z)=>{if(v>0)s+=v;if(!r||v>say.b){r=x;w=z;say.b=v}};say.b=0;
  if(n>=2&&n2>=2)say(100,'买了马上变 ★★★','up3');else if(n>=2)say(70,'差他 1 个，买了变 ★★','up2');else if(n===1)say(q.t<4||G.round<16?24:14,'凑第 2 个，再 1 个就 ★★','pair');else if(n2)say(n2>1?26:16,'往 ★★★ 又近一步','pair');
  if(n3)s-=60;if(!n&&!n2&&p.shop.filter(x=>x===k).length>1&&p.g>=q.t*20)say(22,'商店里有两个一样的，一起买，再 1 个就 ★★','two');
  if(!L.some(u=>u.k===k)){for(const z of[q.o,q.j]){const c=(t0[z]?t0[z].n:0)+1;if(TR[z][2].includes(c)&&!bk.has(k))say(20+c*4,`凑成 ${TR[z][1]}${TR[z][0]} ${c}：${TR[z][3][TR[z][2].indexOf(c)]}`,'tr')}const m=PC.find(z=>z.d===q.d&&z.k!==k);if(bk.has(m.k))say(24,`和${m.n}是搭档：${TR[q.d][3][0]}`,'duo')}
  if(free>0){if(front(k)&&fr<Math.ceil(p.lv*.4))say(26,'前面缺人挡，他站得住','front');else if(!front(k)&&ba<Math.ceil(p.lv*.45))say(18,'缺打伤害的人','dmg');else say(12,'还有空位，先补上','body')}
  if(main&&main.v>2&&main.P.u.includes(k))say(14,`${main.n}要用他`,'dir');else if(o.pin&&main&&main.P.u.includes(k))say(24,`${main.n}要用他`,'dir');
  /* 早期太贵、和现在的人完全没关系的，先不急 */if(!r){r='先不急';s-=10}
  const ok=canBuy(p,i),c=q.t*10,it=G.round>3&&p.hp>35&&w!=='up2'&&w!=='up3'&&free<=0?Math.max(0,Math.floor(Math.min(500,p.g)/100)-Math.floor(Math.max(0,p.g-c)/100))*6:0;s-=it;if(full&&n<2)s-=30;return{i,k,s,r,w,ok}});
 const cut=free>0?24:G.round<4?36:44,S=R.filter(a=>a&&a.ok&&a.s>=cut).sort((a,b)=>b.s-a.s);let g=p.g;for(const a of S.slice(0,free>1?3:2)){if(g<PO[a.k].t*10)continue;g-=PO[a.k].t*10;a.hot=1}return R}
/* ---------- 谁上场 ---------- */
const TW={nb:.09,an:0,fr:.09,se:.1,sp:.09,gd:.1,wa:0,sh:0,mg:.08,as:0};
export function power(T){const t=traits(T),V=new Map(),seen={};let s=0;for(const u of T){let v=uVal(u)*(1+u.it.length*.13)*(seen[u.k]?.8:1);seen[u.k]=1;const q=PO[u.k];if(q.o==='an'&&t.an)v*=1+[0,.12,.24,.4][t.an.l];if(q.j==='wa'&&t.wa)v*=1+[0,.12,.2][t.wa.l];if(q.j==='sh'&&t.sh)v*=1+[0,.16,.32][t.sh.l];if(q.j==='as'&&t.as)v*=1+[0,.15,.34][t.as.l];if(t[q.d]&&t[q.d].l)v*=1.17;V.set(u,v);s+=v}
 let m=1;for(const k in TW)if(TW[k]&&t[k])m+=TW[k]*t[k].l;const f=T.filter(u=>front(u.k)).reduce((a,u)=>a+uVal(u),0)/Math.max(1,T.reduce((a,u)=>a+uVal(u),0));return s*m*(1-Math.max(0,.3-f)*.9-Math.max(0,f-.8)*.5)}
export function pickBest(p,n){const L=all(p);if(L.length<=n)return L;let T=[...L].sort((a,b)=>uVal(b)-uVal(a)).slice(0,n),v=power(T);for(let g=0;g<12;g++){let b=null;for(const a of T)for(const c of L){if(T.includes(c))continue;const U=T.map(x=>x===a?c:x),w=power(U);if(w>v+.001){v=w;b=U}}if(!b)break;T=b}return T}
/* 板凳上谁换上场就能凑成羁绊：算过换了真的比较强才说，连换下谁一起讲 */
export function trade(p){const t=traits(p.board),on=new Set(p.board.map(u=>u.k)),v0=power(p.board);let b=null;for(const k of T3){if(!t[k])continue;const n=t[k].n+1;if(!TR[k][2].includes(n))continue;for(const u of p.bench){if(!u||on.has(u.k)||!ofT(PO[u.k],k))continue;for(const o of p.board){const U=p.board.map(x=>x===o?u:x),q=traits(U);if(q[k].n<n)continue;const v=power(U);if(v>v0*1.02&&(!b||v>b.v))b={u,o,k,n,v}}}}return b}
/* 现在有哪些人、站哪里、戴什么。拿来看「想的时候」有没有变过 */
export const sig=p=>p.lv+'|'+p.board.map(u=>[u.id,u.s,u.x,u.y,u.it.length]).join()+'|'+p.bench.map(u=>u?u.id+'.'+u.s+'.'+u.it.length:'').join()+'|'+p.items.join();
/* ---------- 站哪里 ---------- */
const TPL=[/* 前排从中间开始，后排在正后方 */{f:[3,2,4,1,5,0,6],b:[3,2,4,1,5,0,6]},/* 后排躲两个角落 */{f:[3,2,4,1,5,0,6],b:[0,6,1,5,2,4,3]},/* 全部靠左、靠右 */{f:[1,2,0,3,4,5,6],b:[0,1,2,3,4,5,6]},{f:[5,4,6,3,2,1,0],b:[6,5,4,3,2,1,0]},/* 前排散开 */{f:[1,5,3,0,6,2,4],b:[2,4,3,1,5,0,6]}];
export function layout(T,q=0){const M=TPL[q%TPL.length],used={},put=(x,y)=>{const k=x+','+y;if(used[k])return 0;used[k]=1;return 1},o=new Map(),S=[...T].sort((a,b)=>JB[PO[b.k].j].hp*uVal(b)-JB[PO[a.k].j].hp*uVal(a));const go=(L,xs,ys)=>{for(const u of L){let d=0;for(const y of ys){for(const x of xs)if(put(x,y)){o.set(u,{x,y});d=1;break}if(d)break}}};
 go(S.filter(u=>PO[u.k].j==='gd'),M.f,[3,2,1,0]);go(S.filter(u=>PO[u.k].j==='wa'),M.f,[3,2,1,0]);go(S.filter(u=>['sh','mg'].includes(PO[u.k].j)).sort((a,b)=>uVal(b)-uVal(a)),M.b,[0,1,2,3]);go(S.filter(u=>PO[u.k].j==='as'),M.b.slice().reverse(),[1,0,2,3]);return o}
const asT=(T,o)=>T.map(u=>({k:u.k,s:u.s,x:o.get(u).x,y:o.get(u).y,it:u.it,id:u.id}));
/* 赢多少：我剩的血减对面剩的血 */
export const margin=W=>{const f=s=>{let a=0,b=0;for(const u of W.U){if(u.sd!==s||u.cl||u.bz)continue;b+=u.mhp;if(!u.dead)a+=u.hp}return b?a/b:0};return(W.win===0?1:W.win===1?-1:0)+f(0)-f(1)};
export const foesOf=(G,p,n=3)=>live(G).filter(q=>q!==p&&q.board.length).sort((a,b)=>power(b.board)-power(a.board)).slice(0,n).map(q=>teamOf(q));
const score=(A,F,o={})=>{let s=0,n=0;for(const B of F)for(let i=0;i<(o.n||1);i++){s+=margin(runF(mkFight(A,B,1777+i*91+n)));n++}return n?s/n:0};
/* 装备给谁：先看合不合，再看谁厉害。stay=1 只分没人用的，不动已经穿上的 */
export function gear(p,T,stay){const pool=[...p.items],on=new Map(T.map(u=>[u,[...u.it]])),out=[];if(!stay)for(const u of p.bench)if(u&&!T.includes(u)&&u.it.length){pool.push(...u.it);out.push(u)}pool.sort((a,b)=>IT_[b][3]-IT_[a][3]);const left=[];for(const k of pool){const c=T.filter(u=>on.get(u).length<ITS).map(u=>[u,itVal(k,u,on.get(u).length)]).sort((a,b)=>b[1]-a[1])[0];if(!c){left.push(k);continue}on.get(c[0]).push(k)}return{on,left,out}}
const itVal=(k,u,n)=>uVal(u)*fitV(k,u)*(1+n*.12);
export const who=(p,k)=>p.board.filter(u=>u.it.length<ITS).sort((a,b)=>itVal(k,b,b.it.length)-itVal(k,a,a.it.length))[0]||null;
const WHY={gd:'他站最前面挡，越硬越好',wa:'他在前面边打边扛',as:'他专门跳进后排杀人',sh:'他站后面一直打',mg:'他靠技能吃饭'};
export const whyIt=(k,u)=>{const e=IT_[k][4],j=PO[u.k].j;if('hp'in e||'ar'in e||'sh'in e||'th'in e||'reg'in e)return j==='gd'||j==='wa'?WHY[j]:'让他耐打一点';if('sp'in e||'mp'in e)return j==='mg'?WHY.mg:'他的技能很痛';if('rev'in e||'tw'in e)return'他是最强的，多打一会儿';return WHY[j]};
export function pickIt(p){let b=0,bv=-1,u=null;(p.pick||[]).forEach((k,i)=>{const w=who(p,k),v=IT_[k][3]*1.3+(w?itVal(k,w,0)/3.2:0);if(v>bv){bv=v;b=i;u=w}});return p.pick?{i:b,k:p.pick[b],u,r:u?`给${PO[u.k].n}：${whyIt(p.pick[b],u)}`:'谁都用得上'}:null}
/* ---------- 自动排阵 ----------
   先想几种，拿去和场上最强的几个对手打几场（看不到的），挑打得最好的。每想一种就停一下，画面才不会卡 */
export function*think(G,p,o={}){const F=foesOf(G,p,2);if(!F.length)F.push(monTeam(1));const cur=p.board.length?teamOf(p):null,cs=cur?score(cur,F,{n:2}):-9;yield 0;let best=null;const Ts=o.pos?[[...p.board]]:[pickBest(p,p.lv)];if(!o.pos){const U=[...all(p)].sort((a,b)=>uVal(b)-uVal(a)).slice(0,p.lv);if(U.some(u=>!Ts[0].includes(u)))Ts.push(U)}
 for(const T of Ts){const g=o.pos?{on:new Map(T.map(u=>[u,u.it])),left:p.items}:gear(p,T);for(let q=0;q<TPL.length;q++){const l=layout(T,q),A=T.map(u=>({k:u.k,s:u.s,x:l.get(u).x,y:l.get(u).y,it:g.on.get(u),id:u.id})),v=score(A,F,{n:2})-(q>1?.12:q*.04);if(!best||v>best.v+.02)best={T,l,g,v,q};yield 0}}
 best.cs=cs;best.same=cur&&cs>=best.v-.03&&p.board.length>=Math.min(p.lv,all(p).length)&&best.T.every(u=>p.board.includes(u))&&(o.pos||!p.items.length);return best}
/* 「换个站法这场就赢」：就照算出来的那个站法摆，不另外想 */
export function*asSaid(p,q){const T=[...p.board],l=layout(T,q);yield 0;return{T,l,g:{on:new Map(T.map(u=>[u,u.it])),left:p.items},same:T.every(u=>l.get(u).x===u.x&&l.get(u).y===u.y)}}
/* 把想好的真的摆上去。返回每个人做了什么，给画面演 */
export function apply(p,b){const S=[],was=new Map(all(p).map(u=>[u,{on:p.board.includes(u),x:u.x,y:u.y,it:u.it.length}])),rest=all(p).filter(u=>!b.T.includes(u));for(const u of rest)if(b.g.out&&b.g.out.includes(u))u.it=[];p.board=[];const nb=p.bench.map(u=>u&&rest.includes(u)?u:null);for(const u of rest)if(!nb.includes(u)){const i=nb.indexOf(null);if(i>=0)nb[i]=u;else nb.push(u)}p.bench=nb;for(const u of b.T){const a=b.l.get(u);u.x=a.x;u.y=a.y;u.it=[...b.g.on.get(u)];p.board.push(u)}p.items=[...b.g.left];
 for(const u of b.T){const w=was.get(u),n=u.it.length-w.it;if(!w.on)S.push({u,t:'in'});else if(w.x!==u.x||w.y!==u.y)S.push({u,t:'mv'});if(n>0)S.push({u,t:'it',n})}for(const u of rest)if(was.get(u).on)S.push({u,t:'out'});return S}
export const auto=(G,p,o)=>{const g=think(G,p,o);let r=g.next();while(!r.done)r=g.next();return r.value};
/* 这个人该站哪里：给新手看的亮格子 */
export function spots(p,u){const l=layout([...p.board.filter(v=>v!==u),u],0),a=l.get(u),f=front(u.k),L=[];const t=(x,y)=>!p.board.some(v=>v!==u&&v.x===x&&v.y===y)&&L.push({x,y});if(!p.board.some(v=>v!==u&&v.x===a.x&&v.y===a.y))L.push(a);for(const x of[3,2,4,1,5])if(L.length<3&&!(L[0]&&L[0].x===x))t(x,f?3:0);if(!L.length)for(const y of f?[3,2,1]:[0,1,2])for(const x of[3,2,4,1,5,0,6])if(!L.length)t(x,y);return L}
/* 站错位置的人：肉在后面、脆的在最前面 */
export function wrong(p){for(const u of p.board){const j=PO[u.k].j;if(j==='gd'&&u.y<2)return{u,r:`${PO[u.k].n}很耐打，站到前面才挡得住`};if((j==='sh'||j==='mg')&&u.y>=2&&p.board.some(v=>front(v.k)))return{u,r:`${PO[u.k].n}很脆，站到最后面才安全`}}return null}
/* ---------- 钱怎么花 ---------- */
const LV=[0,1,2,2,4,7,10,13,17,22];
export function money(G,p){const r=G.round,nx=NEED[p.lv]-p.xp,c=Math.ceil(nx/4)*40,b=p.bench.filter(Boolean).length;if(p.hp<=35&&p.g>=20&&r>6)return{k:'roll',t:`血只剩 ${p.hp} 了，别存钱，换商店把人升星`};/* 该升的时候升完还有 50，或早一回合升完还有 100：不用等便宜，直接升 */if(p.lv<MAXLV&&p.g>=c&&(r>=LV[p.lv]+1&&(p.g-c>=(r<9?0:20)||p.hp<60)&&c<=80||r>LV[p.lv]&&p.g-c>=50||r>=LV[p.lv]&&p.g-c>=100))return{k:'lvl',n:c/40,t:(c>40?`按 ${c/40} 下「买经验」升 1 级，`:'再升 1 级')+'就能多上 1 个人'+(b?'，板凳上正好有人':'')};if(p.g>=120&&r>7)return{k:'roll',t:'钱够多了，换几次商店找人升星。剩 100 左右就停'};if(p.g>=50&&p.g<500&&r>2&&r<16&&p.hp>=60)return{k:'save',t:`剩下的钱先留着：每 10 金币，下回合多拿 1。现在会多拿 <b>${Math.floor(p.g/10)}</b>`};return null}
/* 照推荐玩的新手（模拟用，也是「帮我下这一回合」） */
export function novice(G,p,o={}){if(p.pick){const q=pickIt(p);p.items.push(p.pick[o.dumb?0:q.i]);p.pick=null}for(let g=0;g<14;g++){const a=advise(G,p,o).filter(x=>x&&x.hot).sort((x,y)=>y.s-x.s)[0];if(a){o.buy(G,p,a.i);continue}const m=money(G,p);if(m&&m.k==='lvl'){for(let i=0;i<m.n;i++)o.buyXp(p);continue}if(m&&m.k==='roll'&&o.reroll(G,p))continue;const full=p.bench.every(Boolean);if(full){const w=p.bench.filter(u=>u.s<2&&nSame(p,u.k,1)<2).sort((x,y)=>uVal(x)-uVal(y))[0];if(w){o.sell(G,p,w);continue}}break}if(all(p).length)apply(p,auto(G,p,{}))}
/* ---------- 输了：差在哪里。同一场架重打，只改一样，赢了就是它 ---------- */
export function truth(G,p,B,sd,o={}){const re=(A,la)=>runF(mkFight(A,B,sd,{la:la===undefined?o.la:la,lb:o.lb})).win===0,L=[],nm=u=>PO[u.k].n+(u.s>1?' '+'★'.repeat(u.s):'');const now=teamOf(p);
 if(p.items.length){const g=gear(p,p.board,1),A=p.board.map(u=>({k:u.k,s:u.s,x:u.x,y:u.y,it:g.on.get(u),id:u.id}));if(re(A))return{k:'gear',t:`你有 ${p.items.length} 件装备没人戴。戴上再打，这场就赢了`,n:'开打前看一下右边，装备别空着'}}
 for(let q=0;q<TPL.length;q++){const l=layout(p.board,q);if(re(asT(p.board,l))){const m=[...p.board].sort((a,b)=>{const d=u=>Math.hypot(l.get(u).x-u.x,(l.get(u).y-u.y)*1.6);return d(b)-d(a)})[0],a=l.get(m);if(a.x===m.x&&a.y===m.y)continue;return{k:'pos',q,id:m.id,x:a.x,y:a.y,t:`同样这些人，换个站法这场就赢：${PO[m.k].n}站到${a.y>1?'前面':'后面'}${a.x<2?'左边':a.x>4?'右边':'中间'}`,n:'下次输了，先按「自动排阵」看看怎么站'}}}
 const best=pickBest(p,p.lv);if(best.some(u=>!p.board.includes(u))){const g=gear(p,best);for(const q of[0,1]){const l=layout(best,q),A=best.map(u=>({k:u.k,s:u.s,...l.get(u),it:g.on.get(u)}));if(re(A)){const u=best.find(u=>!p.board.includes(u));return{k:'swap',id:u.id,t:`板凳上的${nm(u)}换上场，这场就赢了`,n:'板凳的人升星以后，记得看要不要换上场'}}}}
 /* 都不是站位的事：比一比人 */const sA=now.filter(u=>u.s>1).length,sB=B.filter(u=>u.s>1).length,vA=now.reduce((a,u)=>a+uVal(u),0),vB=B.reduce((a,u)=>a+uVal(u),0),tr=T=>{const t=traits(T);return Object.keys(t).filter(k=>t[k].l&&!isD(k)).length},tA=tr(now),tB=tr(B);
 for(const u of[...p.board].sort((a,b)=>uVal(b)-uVal(a)))if(u.s<3&&nSame(p,u.k,u.s)===2){const A=now.map(v=>v.id===u.id?{...v,s:v.s+1}:v);if(re(A))return{k:'star',t:`${PO[u.k].n}只差 1 个就升 ${'★'.repeat(u.s+1)}。升了，这场就赢`,n:`商店看到${PO[u.k].n}，先买`}}
 if(B.length>now.length&&p.lv<MAXLV&&p.g>=Math.ceil((NEED[p.lv]-p.xp)/4)*40)return{k:'lv',t:`对面上了 ${B.length} 个人，你只有 ${now.length} 个，手上还有 ${p.g} 金币`,n:'钱够的时候买经验，多上一个人'};
 if(sB-sA>=2)return{k:'star',t:`对面有 ${sB} 个升星的，你只有 ${sA} 个`,n:'同一个人买满 3 个，比买 3 个不同的强'};
 if(B.length>now.length)return{k:'lv',t:`对面上了 ${B.length} 个人，你只有 ${now.length} 个`,n:'第 4、7、10 回合左右各升一级，跟得上'};
 if(tB>tA)return{k:'tr',t:`对面开了 ${tB} 个羁绊，你开了 ${tA} 个`,n:'左边图标快满的，优先补'};
 if(p.g>=60&&p.hp<60)return{k:'gold',t:`你还留着 ${p.g} 金币没花`,n:'血不多的时候，钱要变成人'};
 if(vB>vA*1.12)return{k:'val',t:'对面的角色比较贵、星也比较高',n:'升到 6 级以后，商店才常出现贵的'};
 return{k:'luck',t:'两边差不多强，这场只差一点点',n:'不用大改，再升一个 ★★ 就会不一样'}}
/* 对面强在哪里：一句话 */
export function strong(T){const t=traits(T),k=Object.keys(t).filter(k=>t[k].l&&!isD(k)).sort((a,b)=>t[b].l-t[a].l||t[b].n-t[a].n)[0],s3=T.filter(u=>u.s>2)[0],s2=T.filter(u=>u.s>1).length,L=[];if(k)L.push(TR[k][1]+TR[k][0]+' '+t[k].n);if(s3)L.push(PO[s3.k].n+' ★★★');else if(s2)L.push(s2+' 个 ★★');const it=T.reduce((a,u)=>a+u.it.length,0);if(it>3)L.push(it+' 件装备');return L.join('、')||'还没成形'}
