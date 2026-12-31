/* ---------- 果园消消乐的规则：不碰画面，机器人也能玩 ----------
   格子：{t:水果 0-6, s:0 普通 1 横条 2 直条 3 炸弹 4 彩虹}；null=空；箱子另外记在 B.box，冰记在 B.ice */
export const W=7,H=8,N=W*H;const X=i=>i%W,Y=i=>i/W|0,IN=(x,y)=>x>=0&&y>=0&&x<W&&y<H;
export const FR=[['orange','橘子'],['straw','草莓'],['grape','葡萄'],['pear','青梨'],['banana','香蕉'],['blue','蓝莓'],['peach','水蜜桃']];
const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
/* 一关的样子。n 从 1 开始；同一关每次目标都一样 */
export function level(n){const r=rng(n*7919+13),T=n<4?4:n<11?5:n%7===0||n<20?5:6,hard=n>9&&n%10===0,easy=n%10===1;let c=[0,1,2,3,4,5,6];for(let i=6;i>0;i--){const j=r()*(i+1)|0;[c[i],c[j]]=[c[j],c[i]]}if(n<4)c=[0,1,2,3,4,5,6];/* 橘子和水蜜桃颜色近，不放在同一关 */{const i=c.indexOf(0),j=c.indexOf(6),k=Math.max(i,j);c.push(c.splice(k,1)[0])}c=c.slice(0,T);
 const g=[],ice={},box={};const kind=n<=3?0:n<=6?[0,1,0][n-4]:n<=9?[2,1,0][n-7]:[0,1,2,3,1,0,2,3][n%8];const k=Math.min(1,n/70);
 /* 0 收水果 1 化冰 2 开箱子 3 冰加箱子 */
 const pat=(m,o)=>{const L=[];for(let y=0;y<H;y++)for(let x=0;x<W;x++){const cx=Math.abs(x-3),cy=Math.abs(y-3.5);if([()=>cx+cy<3.6,()=>y>4&&y<7,()=>(x+y)%2===0&&y>1,()=>cx>1&&y>1&&y<7,()=>cy<1&&cx<4,()=>cx===cy-.5||cx===cy+.5,()=>cx<2&&cy<3,()=>y===3||y===4||x===3][m]())L.push(y*W+x)}return L};
 if(kind===1||kind===3){const L=pat(r()*8|0);for(const i of L)ice[i]=n>24&&r()<k*.55?2:1;g.push({k:'ice',n:Object.keys(ice).length})}
 if(kind===2||kind===3){const m=[[14,20,28,34],[23,24,25,30,31,32],[0,6,49,55,21,27],[15,19,36,40],[16,18,30,32,37,39],[21,22,26,27]][r()*6|0];for(const i of m){box[i]=n>30&&r()<k*.6?2:1;delete ice[i]}g[0]&&(g[0].n=Object.keys(ice).length);g.push({k:'box',n:m.length})}
 if(kind===0){const q=n<4?1:n<14?2:3;for(let i=0;i<q;i++)g.push({k:'f'+c[i],n:n===1?9:n===2?12:Math.round((q===1?18:q===2?16:14)+k*12+r()*4)})}else if(n>12&&kind!==3)g.push({k:'f'+c[0],n:Math.round(12+k*10)});
 return{n,c,g,ice,box,hard,mv:STEP(n,kind,g,ice,box,T,hard,easy)}}
/* 每关几步：机器人把每一关玩 80 次量出来的，慢慢玩的人十次有九次能过；第 10、20…关难一点 */
const MV=[12,12,20,27,25,31,16,43,29,15,22,22,21,16,17,20,25,18,20,32,24,23,33,36,30,26,35,29,35,22,49,37,38,26,28,33,36,26,47,34,43,19,37,42,39,26,32,41,36,26,48,33,39,29,38,26,48,29,43,43,45,31,25,40,37,29,39,34,43,20,52,46,48,34,47,36,26,33,38,39,36,30,41,41,44,34,32,42,36,28,41,40,42,32,36,43,37,23,30,42,43,32,36,44,41,31,43,43,42,30,38,27,55,34,31,44,42,32,30,41,35,34,33,41,44,23,45,44,53,28,51,54,26,34,30,42,49,34,37,32,43,32,43,44,36,32,42,49,39,29,58,44,34,18,44,50,44,31,32,42,36,30,48,46,43,33,50,28,51,29,53,35,42,33,32,46,33,30,48,47,42,21,30,44,47,31,31,35,28,29,48,44,45,35,31,31,43,32,36,38];
function STEP(n,kind,g,ice,box,T,hard){if(MV[n-1])return MV[n-1];let v=0;for(const x of g)if(x.k[0]==='f')v+=x.n;const m=v/({4:4.2,5:3.2,6:2.55}[T])+Object.values(ice).reduce((a,b)=>a+b,0)*1.35+Object.values(box).reduce((a,b)=>a+b,0)*1.7;return Math.max(18,Math.min(80,Math.round(m*(hard?1.15:1.35)+8)))}
export function make(L,seed,o={}){const B={L,c:L.c,a:Array(N).fill(null),ice:{...L.ice},box:{...L.box},mv:o.free?Infinity:L.mv,goal:L.g.map(g=>({...g,h:0})),pts:0,r:rng(seed||Date.now()&0x7fffffff),id:1,o,used:0,best:0};do{for(let i=0;i<N;i++)if(!B.box[i]){let t;do t=B.c[B.r()*B.c.length|0];while(sameL(B,i,t));B.a[i]={t,s:0,id:B.id++}}}while(!hint(B));return B}
const sameL=(B,i,t)=>{const x=X(i),y=Y(i),q=(a,b)=>IN(a,b)&&B.a[b*W+a]&&B.a[b*W+a].t===t;return x>1&&q(x-1,y)&&q(x-2,y)||y>1&&q(x,y-1)&&q(x,y-2)};
export const near=(i,j)=>Math.abs(X(i)-X(j))+Math.abs(Y(i)-Y(j))===1;
/* 找出所有连线。回传一组一组：格子、横几个、直几个、交叉点 */
function find(B){const hr=Array(N).fill(0),vr=Array(N).fill(0),a=B.a,ok=c=>c&&c.s!==4;for(let y=0;y<H;y++)for(let x=0;x<W;){const c=a[y*W+x];let e=x+1;if(ok(c))while(e<W&&ok(a[y*W+e])&&a[y*W+e].t===c.t)e++;if(ok(c)&&e-x>2)for(let q=x;q<e;q++)hr[y*W+q]=e-x;x=e}for(let x=0;x<W;x++)for(let y=0;y<H;){const c=a[y*W+x];let e=y+1;if(ok(c))while(e<H&&ok(a[e*W+x])&&a[e*W+x].t===c.t)e++;if(ok(c)&&e-y>2)for(let q=y;q<e;q++)vr[q*W+x]=e-y;y=e}
 const seen=new Set(),G=[];for(let i=0;i<N;i++){if(seen.has(i)||!hr[i]&&!vr[i])continue;const t=a[i].t,q=[i],g=[];seen.add(i);while(q.length){const j=q.pop();g.push(j);const x=X(j),y=Y(j);for(const[u,v]of[[1,0],[-1,0],[0,1],[0,-1]]){const k=(y+v)*W+x+u;if(!IN(x+u,y+v)||seen.has(k)||!a[k]||a[k].t!==t)continue;if(u?hr[j]&&hr[k]&&hr[j]===hr[k]:vr[j]&&vr[k]&&vr[j]===vr[k]){seen.add(k);q.push(k)}}}G.push({t,g,h:Math.max(...g.map(j=>hr[j])),v:Math.max(...g.map(j=>vr[j])),x:g.find(j=>hr[j]&&vr[j])})}return G}
/* 换过来以后有没有连线，或者是特殊水果 */
export function can(B,i,j){const a=B.a;if(!near(i,j)||!a[i]||!a[j])return false;if(a[i].s===4||a[j].s===4||a[i].s&&a[j].s)return true;[a[i],a[j]]=[a[j],a[i]];const r=line(B,i)||line(B,j);[a[i],a[j]]=[a[j],a[i]];return r}
function line(B,i){const c=B.a[i];if(!c||c.s===4)return 0;const n=(u,v)=>{let k=0,x=X(i)+u,y=Y(i)+v;while(IN(x,y)){const d=B.a[y*W+x];if(!d||d.t!==c.t||d.s===4)break;k++;x+=u;y+=v}return k};const h=1+n(1,0)+n(-1,0),v=1+n(0,1)+n(0,-1);return h>2||v>2?Math.max(h>2?h:0,v>2?v:0)+(h>2&&v>2?2:0):0}
/* 所有能走的；hint 挑一个好的 */
export function moves(B){const L=[];for(let i=0;i<N;i++)for(const j of[X(i)<W-1?i+1:-1,Y(i)<H-1?i+W:-1])if(j>=0&&can(B,i,j))L.push([i,j]);return L}
export function score(B,[i,j]){const a=B.a;if(a[i].s===4||a[j].s===4)return 9+(a[i].s&&a[j].s?6:0);if(a[i].s&&a[j].s)return 12;[a[i],a[j]]=[a[j],a[i]];let v=0;for(const k of[i,j]){const l=line(B,k);if(!l)continue;v+=l>4?9:l===4?6:3;const f=B.goal.find(g=>g.k==='f'+a[k].t);if(f&&f.h<f.n)v+=2;const x=X(k),y=Y(k);if(B.ice[k])v+=1.5;for(const[u,w]of[[1,0],[-1,0],[0,1],[0,-1]])if(IN(x+u,y+w)&&B.box[(y+w)*W+x+u])v+=2}[a[i],a[j]]=[a[j],a[i]];return v+Y(i)*.05}
/* 先在脑子里走一遍：不动真盘、不用随机数、不叫小蜜蜂；新掉下来的水果当成不认识的，不会凑成连线。
   所以这里算出来的，是不靠运气、一定会发生的结果 */
export function peek(B,i,j){if(!can(B,i,j))return null;const S={...B,a:B.a.map(c=>c&&{...c}),ice:{...B.ice},box:{...B.box},goal:B.goal.map(g=>({...g})),o:{...B.o,sim:1},unsure:0};S.r=()=>{S.unsure=1;return 0};const a=S.a,A=a[i],C=a[j];[a[i],a[j]]=[C,A];let st=null;if(A.s===4||C.s===4||A.s&&C.s)st=combo(S,i,j,C,A);const w=run(S,st,[j,i]);let n0=0,n1=0,n2=0;const g2=S.g2||S.goal.map(g=>g.h);B.goal.forEach((g,k)=>{n0+=Math.max(0,g.n-g.h);n1+=Math.max(0,S.goal[k].n-S.goal[k].h);n2+=Math.max(0,g.n-g2[k])});/* 一定能过关：只算换完这一下、和原来的水果掉下来接上的那一下 */return{S,w,left:n1,prog:n0-n1,win:n2===0&&!S.u2,obs:obs(B)-obs(S)}}
/* 提示的先后：一定能过关的 → 碰得到剩下最难的冰和箱子 → 目标真的往前走 → 做出特殊水果 → 普通消除 */
const spv=B=>{let v=0;for(const c of B.a)if(c&&c.s)v+=c.s===4?3:c.s===3?2.2:1.6;return v};
export function rate(B,m){const p=peek(B,m[0],m[1]);if(!p)return-1;if(p.win)return 1e6+p.prog;const lk=p.left===0?3e3:0;const ob=obs(B),hard=B.goal.some(g=>(g.k==='ice'||g.k==='box')&&g.h<g.n);return lk+(hard?p.obs*(ob<=6?400:120):0)+p.prog*10+Math.max(0,spv(p.S)-spv(B))*4+score(B,m)*.3}
export function hint(B){const L=moves(B);if(!L.length)return null;let b=null,v=-1e9;for(const m of L){const s=rate(B,m);if(s>v){v=s;b=m}}return b}
/* 这一步为什么好：只说换完马上看得到、不靠运气的结果 */
export function why(B,m){const p=m&&peek(B,m[0],m[1]);if(!p)return'';if(p.win)return'这一步就能过关';const a=p.w[0]||{ice:[],box:[],born:[],clr:[]},b=p.w[1];if(a.ice.some(x=>!x[1]))return'这一步能化掉冰';if(a.box.some(x=>!x[1]))return'这一步能打开箱子';if(a.ice.length)return'这一步能敲到冰';if(a.box.length)return'这一步能敲到箱子';if(b&&(b.ice.length||b.box.length))return'换完掉下来，还会碰到'+(b.ice.length?'冰':'箱子');if(a.born.length)return'这里能做出特殊水果';if(a.clr.some(c=>B.goal.some(g=>g.k==='f'+c.t&&g.h<g.n)))return'这一步能收到要的水果';return'这里能连成一排'}
/* 没得走了：把普通水果重新洗一洗 */
export function shuffle(B){const I=[];for(let i=0;i<N;i++)if(B.a[i])I.push(i);for(let k=0;k<200;k++){const c=I.map(i=>B.a[i]);for(let i=c.length-1;i>0;i--){const j=B.r()*(i+1)|0;[c[i],c[j]]=[c[j],c[i]]}const from=new Map(I.map(i=>[B.a[i].id,i]));I.forEach((i,q)=>B.a[i]=c[q]);if(k<150&&find(B).length)continue;if(find(B).length)for(const i of I)if(line(B,i))B.a[i].t=B.c[B.r()*B.c.length|0];if(!find(B).length&&moves(B).length)return I.map(i=>({from:from.get(B.a[i].id),to:i}))}return null}
/* 走一步：回传一波一波发生的事，画面照着演 */
export function play(B,i,j){const a=B.a;if(!can(B,i,j))return null;const A=a[i],C=a[j];[a[i],a[j]]=[C,A];B.used++;if(B.mv!==Infinity)B.mv--;let st=null;
 if(A.s===4||C.s===4||A.s&&C.s)st=combo(B,i,j,C,A);const n0=obs(B),o=run(B,st,[j,i]),n1=obs(B);B.dry=n1<n0?0:(B.dry||0)+1;
 /* 小蜜蜂：冰和箱子剩不多、又好几步没进展，就飞来帮忙敲一块 */if(n1&&n1<=4&&B.dry>=3||n1>4&&B.dry>=6){B.dry=0;const L=[...Object.keys(B.ice),...Object.keys(B.box)].map(Number).filter(i=>B.a[i]||B.box[i]);if(L.length){const i=L[B.r()*L.length|0];o.push(...run(B,{hit:new Set([i]),fx:[{k:'bee',i}]},[]))}}return o}
const obs=B=>{let n=0;for(const k in B.ice)n+=B.ice[k];for(const k in B.box)n+=B.box[k];return n};
/* 两颗特殊的碰在一起 */
function combo(B,i,j,P,Q){/* P 在 i，Q 在 j */const hit=new Set([i,j]),fx=[],s=[P.s,Q.s].sort(),x=X(j),y=Y(j);P.u=Q.u=1;if(s[1]===4&&s[0]===4){for(let k=0;k<N;k++)hit.add(k);fx.push({k:'all',i:j})}else if(s[1]===4){const o=P.s===4?Q:P,t=o.t,L=[];for(let k=0;k<N;k++)if(B.a[k]&&B.a[k].t===t&&B.a[k].s!==4){L.push(k);hit.add(k);if(o.s&&!B.a[k].s)B.a[k].s=o.s===3?3:1+(B.r()*2|0)}o.u=0;fx.push({k:'rain',i:P.s===4?i:j,to:L})}
 else if(s[0]===3){for(let v=-2;v<3;v++)for(let u=-2;u<3;u++)if(IN(x+u,y+v))hit.add((y+v)*W+x+u);fx.push({k:'boom',i:j,r:2})}else if(s[1]===3){for(let q=-1;q<2;q++){if(IN(x,y+q))for(let u=0;u<W;u++)hit.add((y+q)*W+u);if(IN(x+q,y))for(let v=0;v<H;v++)hit.add(v*W+x+q)}for(let q=-1;q<2;q++){if(IN(x,y+q))fx.push({k:'row',i:(y+q)*W+x});if(IN(x+q,y))fx.push({k:'col',i:y*W+x+q})}}
 else{for(let u=0;u<W;u++)hit.add(y*W+u);for(let v=0;v<H;v++)hit.add(v*W+x);fx.push({k:'row',i:j},{k:'col',i:j})}return{hit,fx}}
/* 用道具：锤子敲一格 */
export function smash(B,i){if(!B.a[i]&&!B.box[i])return null;return run(B,{hit:new Set([i]),fx:[{k:'ham',i}]},[])}
/* 过关以后，剩下的步数变成礼物 */
export function gift(B,m){const I=[];for(let i=0;i<N;i++)if(B.a[i]&&!B.a[i].s)I.push(i);const L=[];for(let k=0;k<m&&I.length;k++){const i=I.splice(B.r()*I.length|0,1)[0];B.a[i].s=1+(B.r()*3|0);L.push(i)}return L}
export function blast(B){const S=[];for(let i=0;i<N;i++)if(B.a[i]&&B.a[i].s)S.push(i);return S.length?run(B,{hit:new Set(S),fx:[]},[]):null}
function run(B,st,sw){const out=[],a=B.a;let n=0;for(;;){const G=st?[]:find(B);if(!st&&!G.length)break;n++;const hit=st?st.hit:new Set(),fx=st?st.fx:[],born=[],w={clr:[],born,ice:[],box:[],fx,fall:[],spawn:[],pts:0,n};
  for(const g of G){for(const i of g.g)hit.add(i);let s=0;if(g.h>4||g.v>4)s=4;else if(g.h>2&&g.v>2)s=3;else if(g.h===4)s=1;else if(g.v===4)s=2;if(s){const i=(n===1?sw.find(k=>g.g.includes(k)):undefined)??g.x??g.g[g.g.length>>1];if(!a[i].s)born.push({i,t:g.t,s})}}st=null;
  /* 特殊水果一个带一个 */const Q=[...hit];for(let q=0;q<Q.length;q++){const i=Q[q],c=a[i];if(!c||!c.s||c.u)continue;c.u=1;const x=X(i),y=Y(i),ad=k=>{if(!hit.has(k)){hit.add(k);Q.push(k)}};if(c.s===1){for(let u=0;u<W;u++)ad(y*W+u);fx.push({k:'row',i})}else if(c.s===2){for(let v=0;v<H;v++)ad(v*W+x);fx.push({k:'col',i})}else if(c.s===3){for(let v=-1;v<2;v++)for(let u=-1;u<2;u++)if(IN(x+u,y+v))ad((y+v)*W+x+u);fx.push({k:'boom',i,r:1})}else{if(B.o.sim&&n>1)B.unsure=1;const m={};for(const d of a)if(d&&d.s!==4)m[d.t]=(m[d.t]||0)+1;const t=+Object.keys(m).sort((p,q)=>m[q]-m[p])[0],L=[];for(let k=0;k<N;k++)if(a[k]&&a[k].t===t&&a[k].s!==4){L.push(k);ad(k)}fx.push({k:'rain',i,to:L})}}
  const bx=new Set();for(const i of hit){const c=a[i];if(c){w.clr.push({i,t:c.t,s:c.s,id:c.id});a[i]=null;const g=B.goal.find(g=>g.k==='f'+c.t);if(g&&c.s!==4)g.h++;w.pts+=10*n;const x=X(i),y=Y(i);for(const[u,v]of[[1,0],[-1,0],[0,1],[0,-1]]){const k=(y+v)*W+x+u;if(IN(x+u,y+v)&&B.box[k])bx.add(k)}if(B.ice[i]){B.ice[i]--;w.ice.push([i,B.ice[i]]);if(!B.ice[i]){delete B.ice[i];const g=B.goal.find(g=>g.k==='ice');if(g)g.h++}}}else if(B.box[i])bx.add(i)}
  for(const i of bx){B.box[i]--;w.box.push([i,B.box[i]]);w.pts+=20;if(!B.box[i]){delete B.box[i];const g=B.goal.find(g=>g.k==='box');if(g)g.h++}}
  if(B.o.sim&&n<=2){B.g2=B.goal.map(g=>g.h);B.u2=B.unsure}
  for(const b of born){a[b.i]={t:b.t,s:b.s,id:b.id=B.id++}}
  /* 掉下来、补新的：箱子会挡住，箱子下面自己长出来 */for(let x=0;x<W;x++){let y=H-1;while(y>=0){if(B.box[y*W+x]){y--;continue}let top=y;while(top>0&&!B.box[(top-1)*W+x])top--;let e=y;for(let q=y;q>=top;q--){const c=a[q*W+x];if(c){if(q!==e){a[e*W+x]=c;a[q*W+x]=null;w.fall.push({from:q*W+x,to:e*W+x})}e--}}const m=e-top+1;for(let q=e;q>=top;q--){const c=B.o.sim?{t:-B.id,s:0,id:B.id++}:{t:B.c[B.r()*B.c.length|0],s:0,id:B.id++};if(!B.o.sim&&B.o.wild&&B.r()<.05)c.s=1+(B.r()*3|0);a[q*W+x]=c;w.spawn.push({i:q*W+x,d:m,t:c.t,s:c.s,id:c.id,g:top>0})}y=top-1}}
  B.pts+=w.pts;out.push(w);if(n>60)break}B.best=Math.max(B.best,n);return out}
export const won=B=>B.goal.every(g=>g.h>=g.n);
