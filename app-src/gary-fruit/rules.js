/* ---------- 果园消消乐的规则：不碰画面，机器人也能玩 ----------
   一格里的东西 a[i]：{id, t 谁的头 0-5(-1 没有), s 特殊的人, z 睡着(还要吵几次), b 泡泡, r 绳子, g 大鹅(血), o 要送到底的橘子, k 拍照站好了}
   s：1 企鹅横滑 2 企鹅直滑 3 Gary 爆炸 4 奶奶拐杖(十字) 5 Dave 锅盖(弹三下) 6 超级橘子(收光一种头)
   B.ob[i]={k,h} 占住一格的东西：box 箱子 yarn 毛线 ket 番茄酱 egg 蛋 boss 大王；B.ice[i] 垫在下面的冰
   B.P 每条「掉落的路」：从入口排到出口。洞、传送门、往上掉、横着流，都只是路不一样 */
export const NM=['Gary','Dave','老奶奶','小猫','企鹅','球球'];
export const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
export const maskOf=s=>{const r=s.split('/'),W=r[0].length,H=r.length,m=new Uint8Array(W*H);r.forEach((q,y)=>[...q].forEach((c,x)=>{m[y*W+x]=c==='#'?1:0}));return{W,H,m}};
/* 掉落的路 */
export function flow(m,W,H,f='d'){const P=[],col=(x,y0,y1,d)=>{const c=[];for(let y=d>0?y0:y1;d>0?y<=y1:y>=y0;y+=d)if(m[y*W+x])c.push(y*W+x);return c},row=(y,d)=>{const c=[];for(let x=d>0?0:W-1;d>0?x<W:x>=0;x+=d)if(m[y*W+x])c.push(y*W+x);return c};
 if(f==='u')for(let x=0;x<W;x++)P.push(col(x,0,H-1,-1));else if(f==='r'||f==='l')for(let y=0;y<H;y++)P.push(row(y,f==='r'?1:-1));
 else if(f==='s'){const h=H>>1;for(let x=0;x<W;x++){P.push(col(x,0,h-1,-1),col(x,h,H-1,1))}}
 else if(f==='x'){/* 左右两块：左边掉到底，从右边上面出来 */const w=W>>1;for(let x=0;x<w;x++)P.push([...col(x,0,H-1,1),...col(W-w+x,0,H-1,1)])}
 else for(let x=0;x<W;x++)P.push(col(x,0,H-1,1));return P.filter(p=>p.length)}
export const dirOf=f=>({d:[0,-1],u:[0,1],r:[-1,0],l:[1,0],s:[0,0],x:[0,-1]}[f||'d']);
const cp=o=>{const r={};for(const k in o)r[k]={...o[k]};return r};
export function make(L,seed,o={}){const{W,H}=L,N=W*H,B={L,W,H,N,c:L.c,ok:L.m.slice(),P:flow(L.m,W,H,L.fl),a:Array(N).fill(null),ice:{...L.ice},ob:cp(L.ob||{}),mv:o.free?Infinity:L.mv,goal:L.g.map(g=>({...g,h:0})),r:rng(seed||Date.now()&0x7fffffff),id:1,o,used:0,turn:0,best:0,pts:0,heads:0,kh:0,who:0,sc:[0,0],scare:0,chick:3,rt:0,mf:0,og:L.org?L.org.n:0,boss:L.boss?{...L.boss,hp:L.boss.hp}:null};
 if(B.boss){const i=B.boss.i;for(const q of[i,i+1,i+W,i+W+1])B.ob[q]={k:'boss',h:99}}
 for(let k=0;k<400;k++){for(let i=0;i<N;i++){B.a[i]=null;if(!B.ok[i]||B.ob[i])continue;let t,q=0;do t=B.c[B.r()*B.c.length|0];while(++q<40&&at3(B,i,t));B.a[i]={t,s:0,id:B.id++}}if(L.tw==='photo'||moves(B).length>2)break}
 for(const i in L.rope||{})if(B.a[i])B.a[i].r=L.rope[i];for(const i in L.slp||{})if(B.a[i])B.a[i].z=L.slp[i];for(const i of L.bub||[])if(B.a[i])B.a[i].b=1;
 if(L.org){const st=B.P.map(p=>p[0]).filter(i=>B.a[i]&&!B.a[i].r),n=Math.min(L.org.cap,L.org.n);for(let k=0;k<n&&st.length;k++){const i=st.splice(B.r()*st.length|0,1)[0];B.a[i]={t:-1,s:0,o:1,id:B.id++};B.og--}}
 for(let k=0;k<(o.boost||0);k++){const I=[];for(let i=0;i<N;i++)if(plain(B.a[i]))I.push(i);if(!I.length)break;const i=I[B.r()*I.length|0];B.a[i]={t:-1,s:[3,4,5,1][k%4],id:B.a[i].id}}
 if(L.tw==='photo')calm(B);return B}
const at3=(B,i,t)=>{const{W,a}=B,x=i%W,q=j=>j>=0&&a[j]&&a[j].t===t;return x>1&&q(i-1)&&q(i-2)||q(i-W)&&q(i-2*W)||x>0&&q(i-1)&&q(i-W)&&q(i-W-1)};
export const plain=c=>!!c&&c.t>=0&&!c.s&&!c.z&&!c.b&&!c.r&&!c.g&&!c.k&&!c.o;
export const canMove=(B,i)=>{const c=B.a[i];return!!c&&B.ok[i]&&!c.z&&!c.b&&!c.r&&!c.g&&!c.k};
const mt=c=>c&&c.t>=0&&!c.s&&!c.z&&!c.g&&!c.k?c.t:-1;
export const near=(B,i,j)=>{const W=B.W;return i>=0&&j>=0&&(Math.abs(i-j)===W||Math.abs(i-j)===1&&(i/W|0)===(j/W|0))};
/* 找出所有连起来的：直线三个以上，或是田字四个 */
export function find(B){const{W,H,N,a}=B,T=new Int8Array(N).fill(-1),hr=new Uint8Array(N),vr=new Uint8Array(N),sq=new Uint8Array(N);for(let i=0;i<N;i++)if(B.ok[i])T[i]=mt(a[i]);let any=0;
 for(let y=0;y<H;y++)for(let x=0;x<W;){const t=T[y*W+x];let e=x+1;if(t>=0)while(e<W&&T[y*W+e]===t)e++;if(t>=0&&e-x>2){any=1;for(let q=x;q<e;q++)hr[y*W+q]=e-x}x=e}
 for(let x=0;x<W;x++)for(let y=0;y<H;){const t=T[y*W+x];let e=y+1;if(t>=0)while(e<H&&T[e*W+x]===t)e++;if(t>=0&&e-y>2){any=1;for(let q=y;q<e;q++)vr[q*W+x]=e-y}y=e}
 for(let y=0;y<H-1;y++)for(let x=0;x<W-1;x++){const i=y*W+x,t=T[i];if(t>=0&&T[i+1]===t&&T[i+W]===t&&T[i+W+1]===t){any=1;sq[i]=sq[i+1]=sq[i+W]=sq[i+W+1]=1}}
 if(!any)return[];const seen=new Uint8Array(N),G=[];for(let i=0;i<N;i++){if(seen[i]||!(hr[i]||vr[i]||sq[i]))continue;const t=T[i],q=[i],g=[];seen[i]=1;while(q.length){const j=q.pop();g.push(j);const x=j%W;for(const k of[x<W-1?j+1:-1,x?j-1:-1,j+W<N?j+W:-1,j-W])if(k>=0&&!seen[k]&&T[k]===t&&(hr[k]||vr[k]||sq[k])){seen[k]=1;q.push(k)}}
  let h=0,v=0,S=0,X=-1,cr=0;for(const j of g){h=Math.max(h,hr[j]);v=Math.max(v,vr[j]);S|=sq[j];if(hr[j]&&vr[j]&&cr<2){X=j;const x=j%W,s=k=>k>=0&&k<N&&T[k]===t;const mid=x>0&&x<W-1&&hr[j-1]&&hr[j+1]&&s(j-1)&&s(j+1)||s(j-W)&&s(j+W)&&vr[j-W]&&vr[j+W];cr=mid?2:1}}
  G.push({t,g,x:X,s:h>4||v>4?6:cr?cr>1?4:3:h===4?1:v===4?2:S?5:0})}return G}
/* 把 i 换成现在的样子以后，会收到哪些格子 */
export function lineAt(B,i){const{W,N,a}=B,t=mt(a[i]);if(t<0||!B.ok[i])return null;const x=i%W,ok=k=>k>=0&&k<N&&B.ok[k]&&mt(a[k])===t,H=[],V=[];for(let k=i-1;k>=i-x&&ok(k);k--)H.push(k);for(let k=i+1;k<i-x+W&&ok(k);k++)H.push(k);for(let k=i-W;ok(k);k-=W)V.push(k);for(let k=i+W;ok(k);k+=W)V.push(k);const r=[i];let s=0;if(H.length>1)r.push(...H);if(V.length>1)r.push(...V);
 for(const u of[-1,1])for(const v of[-W,W]){if(x+u<0||x+u>=W)continue;if(ok(i+u)&&ok(i+v)&&ok(i+u+v)){s=1;for(const k of[i+u,i+v,i+u+v])if(!r.includes(k))r.push(k)}}
 if(r.length<3)return null;r.s=H.length>3||V.length>3?6:H.length>1&&V.length>1?3.5:H.length===3||V.length===3?1:s?5:0;return r}
const swp=(B,i,j)=>{const a=B.a,c=a[i];a[i]=a[j];a[j]=c};
export function can(B,i,j){if(!near(B,i,j)||!canMove(B,i)||!canMove(B,j))return false;const p=B.a[i],q=B.a[j];if(B.L.tw==='photo')return true;if(p.s||q.s)return true;if(p.t===q.t)return false;swp(B,i,j);const r=lineAt(B,i)||lineAt(B,j);swp(B,i,j);return!!r}
export function moves(B){const L=[],{W,N}=B;for(let i=0;i<N;i++)if(B.ok[i]&&B.a[i])for(const j of[(i+1)%W?i+1:-1,i+W<N?i+W:-1])if(j>0&&can(B,i,j))L.push([i,j]);return L}
/* 还需要什么 */
const need=(B,k)=>{for(const g of B.goal)if(g.k===k&&g.h<g.n)return 1;return 0};
const NB=(B,i)=>{const{W,N}=B,x=i%W,r=[];if(x<W-1)r.push(i+1);if(x)r.push(i-1);if(i+W<N)r.push(i+W);if(i>=W)r.push(i-W);return r};
/* 一格有多想收 */
function want(B,k){let v=0;const c=B.a[k],o=B.ob[k];if(o)v+=o.k==='boss'?1.6:need(B,o.k)?2.4:o.k==='ket'?1.5:.5;if(B.ice[k]&&need(B,'ice'))v+=2;if(c){if(c.g)v+=5;if(c.t>=0&&need(B,'h'+c.t))v+=1;if(c.r&&need(B,'rope'))v+=2;else if(c.r)v+=.6;if(c.b&&need(B,'bub'))v+=2.2;if(c.z&&need(B,'slp'))v+=2.2;if(B.L.tw==='duel')v+=.6}return v}
const area=(B,i,s)=>{const{W,H}=B,x=i%W,y=i/W|0,R=[];if(s===1||s===4)for(let u=0;u<W;u++)R.push(y*W+u);if(s===2||s===4)for(let v=0;v<H;v++)R.push(v*W+x);if(s===3)for(let v=-2;v<3;v++)for(let u=-2;u<3;u++)if(Math.abs(u)+Math.abs(v)<4&&x+u>=0&&x+u<W&&y+v>=0&&y+v<H)R.push((y+v)*W+x+u);return R.filter(k=>B.ok[k])};
const rank=[0,3,3,4,4,3.4,8];
export function val(B,[i,j]){const a=B.a,p=a[i],q=a[j];let v=0;if(j<0||j===i||p.s||q&&q.s){/* 放特殊的人 */if(q&&p.s&&q.s&&j!==i)return 14+rank[p.s]+rank[q.s];const s=p.s||q.s,at=p.s?(j>=0?j:i):i,o=p.s?q:p;if(s===6){if(!o||o.t<0)return 5;let n=0;for(const c of a)if(mt(c)===o.t)n++;return n*(need(B,'h'+o.t)?1.5:.5)}if(s===5){let m=0;for(let k=0;k<B.N;k++)if(B.ok[k])m=Math.max(m,want(B,k));return 1.5+m*3}for(const k of area(B,at,s))v+=want(B,k)+.15;return v}
 swp(B,i,j);const S=new Set();for(const k of[i,j]){const r=lineAt(B,k);if(r){v+=rank[Math.floor(r.s)||0]*(r.s?1:0)+1;for(const c of r)S.add(c)}if(a[k]&&a[k].o)v+=k>Math.min(i,j)?1.5:-1}const ad=new Set();for(const k of S){v+=want(B,k);for(const n of NB(B,k))if(!S.has(n)&&(B.ob[n]||a[n]&&(a[n].z||a[n].b||a[n].g)))ad.add(n)}for(const n of ad)v+=want(B,n);
 if(B.L.org)for(const p of B.P)for(let k=0;k<p.length;k++)if(a[p[k]]&&a[p[k]].o)for(let q=k+1;q<p.length;q++)if(S.has(p[q]))v+=2;swp(B,i,j);return v}
/* 特殊的人点两下就能放：当成 [i,-1] */
export const taps=B=>{const L=[];for(let i=0;i<B.N;i++)if(B.a[i]&&B.a[i].s)L.push([i,-1]);return L};
/* 先在脑子里走一遍，只看不靠运气的那一下 */
export function peek(B,i,j){const S={...B,a:B.a.map(c=>c&&{...c}),ice:{...B.ice},ob:cp(B.ob),goal:B.goal.map(g=>({...g})),boss:B.boss&&{...B.boss},sc:[...B.sc],ok:B.ok.slice(),r:rng(7),peek:1};const w=j<0?tap(S,i):play(S,i,j);if(!w)return null;let l=0,p=0;S.goal.forEach((g,k)=>{l+=Math.max(0,g.n-g.h);p+=(Math.min(g.n,g.h)-Math.min(g.n,B.goal[k].h))/g.n});return{w:w[0],left:l,prog:p,S}}
export function hint(B){if(B.L.tw==='photo')return photoHint(B);const L=[...moves(B),...taps(B)];if(!L.length)return null;const V=L.map(m=>[val(B,m)+(m[1]<0?-1.5:0),m]).sort((a,b)=>b[0]-a[0]).slice(0,7);let b=V[0][1],v=-1;for(const[s,m]of V){const p=peek(B,...m),q=(p.left===0?1e3:0)+p.prog*60+s;if(q>v){v=q;b=m}}return b}
export function why(B,m){if(B.L.tw==='photo')return'往相框那边挪一格';const p=m&&peek(B,...m);if(!p)return'';if(p.left===0&&!B.L.tw)return'这一步就能过关';const w=p.w;if(m[1]<0)return'点他两下，他就出动';if(w.clr.some(c=>c.g))return'这一步能赶走大鹅';if(w.boss)return'这一步打得到大王';const o=w.ob[0];if(o)return{box:'这一步能敲到箱子',yarn:'这一步能解开毛线',ket:'这一步能擦掉番茄酱',egg:'这一步能救小鸡'}[o.k]||'这一步能敲到东西';if(w.ice.length)return'这一步能敲到冰';if(w.wake.length)return'这一步能吵醒人';if(w.pop.length)return'这一步能戳破泡泡';if(w.free.length)return'这一步能解开绳子';if(w.born.length)return'这里能变出特别的人';return'这里能连起来'}
/* ---------- 走一步 ---------- */
export function play(B,i,j){if(!can(B,i,j))return null;B.used++;if(B.mv!==Infinity)B.mv--;const a=B.a;swp(B,i,j);B.kh=0;if(B.L.tw==='photo')return photoStep(B,[j,i]);const P=a[j],Q=a[i];/* P 是手指拖过去的那个，现在在 j */let st=null;if(P.s&&Q.s)st=combo(B,i,j,P,Q);else if(P.s||Q.s){const c=P.s?P:Q,at=P.s?j:i,o=P.s?Q:P;c.u=1;st={f:[{i:at,s:c.s,d:0,t:o.t>=0&&mt(o)>=0?o.t:-1}]}}return run(B,st,[j,i])}
export function tap(B,i){const c=B.a[i];if(!c||!c.s)return null;B.used++;if(B.mv!==Infinity)B.mv--;B.kh=0;c.u=1;return run(B,{f:[{i,s:c.s,d:0,t:-1}]},[])}
/* 两个特别的人换在一起 */
function combo(B,i,j,P,Q){P.u=Q.u=1;const s=[P.s,Q.s].sort((a,b)=>a-b),[x,y]=s,row=q=>q===1||q===2,h=[i];if(y===6)return x===6?{f:[{i:j,s:'all',d:0}],h}:{f:[{i:j,s:6,d:0,t:-1,turn:x}],h};
 if(row(x)&&row(y))return{f:[{i:j,s:'star',d:0}],h};if(row(x)&&y===3)return{f:[{i:j,s:'wide',d:0}],h};if(row(x)&&y===4)return{f:[{i:j,s:'comb',d:0}],h};if(y===5)return{f:[{i:j,s:5,d:0,n:x===5?8:3,carry:x===5?0:x}],h};if(x===3&&y===3)return{f:[{i:j,s:3,d:0,R:4}],h};if(x===3&&y===4)return{f:[{i:j,s:4,d:0},{i:j,s:3,d:120,R:3}],h};return{f:[{i:j,s:'wide',d:0},{i:j,s:'star',d:200}],h}}
/* 道具：敲一格、清一排、收光一种、洗一洗 */
export const smash=(B,i)=>!B.ok[i]||!B.a[i]&&!B.ob[i]?null:run(B,{f:[{i,s:'ham',d:0}]},[]);
export const sweep=(B,i)=>B.ok[i]?run(B,{f:[{i,s:4,d:0}]},[]):null;
export const grab=(B,i)=>mt(B.a[i])>=0?run(B,{f:[{i,s:6,d:0,t:B.a[i].t}]},[]):null;
export function gift(B,m){const I=[];for(let i=0;i<B.N;i++)if(plain(B.a[i]))I.push(i);const L=[];for(let k=0;k<m&&I.length;k++){const i=I.splice(B.r()*I.length|0,1)[0];B.a[i].s=1+(B.r()*4|0);B.a[i].t=-1;L.push(i)}return L}
export const blast=B=>{const f=[];for(let i=0;i<B.N;i++)if(B.a[i]&&B.a[i].s){B.a[i].u=1;f.push({i,s:B.a[i].s,d:f.length*70,t:-1})}return f.length?run(B,{f},[]):null};
/* Dave 的锅盖要弹去哪：先挑最想收的 */
function aims(B,n,H){const L=[];for(let k=0;k<B.N;k++){if(!B.ok[k]||H.has(k)||!B.a[k]&&!B.ob[k]||B.a[k]&&(B.a[k].o||B.a[k].k||B.a[k].s))continue;L.push([want(B,k)+B.r()*.9,k])}L.sort((a,b)=>b[0]-a[0]);return L.slice(0,n).map(l=>l[1])}
export function run(B,st,sw,mx=60){const out=[],{W,H:HH,N,a}=B;let n=0;if(B.peek)mx=1;for(;;){const G=find(B);if(!st&&!G.length){const w=drop(B);if(w){out.push(w);continue}break}if(++n>mx)break;
  const w={k:'w',n,clr:[],born:[],ice:[],ob:[],fx:[],free:[],wake:[],pop:[],fall:[],spawn:[],boss:0,bd:0},H=new Map(),Q=[];
  const hit=(i,m,d,f)=>{if(!B.ok[i])return;const h=H.get(i);if(h){h.d=Math.min(h.d,d);h.m=Math.max(h.m,m);h.f.add(f);return}H.set(i,{m,d,f:new Set([f])});const c=a[i];if(c&&c.s&&!c.u&&m){c.u=1;Q.push({i,s:c.s,d:d+90,t:-1})}};
  G.forEach((g,q)=>{for(const i of g.g)hit(i,1,0,'g'+q);if(g.s){const i=(n===1?sw.find(k=>g.g.includes(k)):undefined)??(g.x>=0?g.x:g.g[g.g.length>>1]);w.born.push({i,s:g.s,g:g.g})}});
  if(st){for(const f of st.f)Q.push(f);for(const i of st.h||[])hit(i,2,0,'s')}st=null;
  for(let q=0;q<Q.length;q++){const f=Q[q],x=f.i%W,y=f.i/W|0,id='f'+q,d=f.d,fx={k:f.s,i:f.i,d};w.fx.push(fx);const row=(yy,x0,dd)=>{if(yy>=0&&yy<HH)for(let u=0;u<W;u++)hit(yy*W+u,2,dd+50+Math.abs(u-x0)*34,id)},col=(xx,y0,dd)=>{if(xx>=0&&xx<W)for(let v=0;v<HH;v++)hit(v*W+xx,2,dd+50+Math.abs(v-y0)*34,id)};hit(f.i,2,d,id);
   if(f.s===1)row(y,x,d);else if(f.s===2)col(x,y,d);else if(f.s===4){row(y,x,d+60);col(x,y,d+60)}
   else if(f.s===3){const R=f.R||2;fx.R=R;for(let v=-R;v<=R;v++)for(let u=-R;u<=R;u++){const e=Math.hypot(u,v);if(e<R+.4&&x+u>=0&&x+u<W&&y+v>=0&&y+v<HH)hit((y+v)*W+x+u,2,d+170+e*36,id)}}
   else if(f.s==='wide'){for(let e=-1;e<2;e++){row(y+e,x,d+80);col(x+e,y,d+80)}}
   else if(f.s==='comb'){for(const e of[-2,0,2])row(y+e,x,d+Math.abs(e)*70);col(x,y,d)}
   else if(f.s==='star'){row(y,x,d);col(x,y,d);for(let e=1;e<Math.max(W,HH);e++)for(const u of[-1,1])for(const v of[-1,1])if(x+u*e>=0&&x+u*e<W&&y+v*e>=0&&y+v*e<HH)hit((y+v*e)*W+x+u*e,2,d+50+e*44,id)}
   else if(f.s==='all'){for(let k=0;k<N;k++)hit(k,2,d+200+Math.hypot(k%W-x,(k/W|0)-y)*60,id);fx.two=1}
   else if(f.s===5){for(const k of NB(B,f.i))hit(k,2,d+40,id);const T=aims(B,f.n||3,H);fx.to=T;fx.carry=f.carry;T.forEach((k,e)=>{const dd=d+(f.n>3?160+e*110:330*(e+1));if(f.carry){Q.push({i:k,s:f.carry,d:dd,t:-1});hit(k,2,dd,id)}else hit(k,2,dd,id+'.'+e)})}
   else if(f.s===6){let t=f.t;if(!(t>=0)){const m={};for(const c of a){const q=mt(c);if(q>=0)m[q]=(m[q]||0)+(need(B,'h'+q)?1.6:1)}t=+Object.keys(m).sort((p,q)=>m[q]-m[p])[0]}const T=[];for(let k=0;k<N;k++)if(B.ok[k]&&mt(a[k])===t)T.push(k);fx.to=T;fx.t=t;fx.turn=f.turn;T.forEach((k,e)=>{const dd=d+260+e*45;if(f.turn&&plain(a[k])){a[k].s=f.turn<3?1+(e%2):f.turn;a[k].tt=a[k].t;a[k].t=-1;a[k].u=1;Q.push({i:k,s:a[k].s,d:d+700+e*70,t:-1});hit(k,2,d+700+e*70,id)}else hit(k,2,dd,id)})}}
  /* 收走 */const adj=new Map(),bs=new Set(),two=w.fx.some(f=>f.two);for(const[i,h]of H){if(h.m===1)for(const k of NB(B,i)){const o=B.ob[k],c=a[k];if(o&&o.k==='boss')for(const f of h.f)bs.add(f);else if((o||c&&(c.z||c.b||c.g))&&!H.has(k))adj.set(k,Math.min(adj.get(k)??1e9,h.d))}else if(B.ob[i]&&B.ob[i].k==='boss')for(const f of h.f)bs.add('!'+f)}
  const goal=(k,q=1)=>{for(const g of B.goal)if(g.k===k)g.h+=q},bang=(i,p,d)=>{const o=B.ob[i];if(o.k==='boss')return;o.h-=p;if(o.k==='ket')B.kh=1;w.ob.push({i,k:o.k,h:Math.max(0,o.h),d});if(o.h<=0){delete B.ob[i];goal(o.k)}},goose=(i,d)=>{const c=a[i];if(--c.g<=0){w.clr.push({i,g:1,id:c.id,t:-1,s:0,d});a[i]=null;goal('goose')}else w.wake.push({i,id:c.id,g:c.g,d})},wake=(i,p,d)=>{const c=a[i];c.z-=p;if(c.z<=0){delete c.z;goal('slp')}w.wake.push({i,id:c.id,z:c.z||0,d})};
  for(const[i,h]of H){const c=a[i],bl=h.m===2;if(B.ob[i]){if(bl)bang(i,two?2:1,h.d);continue}if(!c){continue}if(c.o||c.k)continue;if(c.g){goose(i,h.d);continue}if(c.z){if(bl)wake(i,two?9:1,h.d);continue}
   const ic=()=>{if(B.ice[i]){B.ice[i]-=two?2:1;if(B.ice[i]<=0){delete B.ice[i];goal('ice');w.ice.push([i,0,h.d])}else w.ice.push([i,B.ice[i],h.d])}};if(c.r){c.r--;if(!c.r){delete c.r;goal('rope')}w.free.push({i,id:c.id,r:c.r||0,d:h.d});ic();continue}
   if(c.b){goal('bub');w.pop.push({i,id:c.id,d:h.d})}w.clr.push({i,t:c.tt??c.t,s:c.s,id:c.id,d:h.d,m:h.m});a[i]=null;ic();if(!c.s&&c.t>=0){goal('h'+c.t);B.heads++;B.sc[B.who]++;w.bd++}B.pts+=10*n}
  for(const[i,d]of adj){const c=a[i];if(B.ob[i])bang(i,1,d);else if(c){if(c.g)goose(i,d);else if(c.z)wake(i,1,d);else if(c.b){delete c.b;goal('bub');w.pop.push({i,id:c.id,d,free:1})}}}
  if(bs.size&&B.boss&&B.boss.hp>0){let q=0;for(const f of bs)q+=f[0]==='!'?3:1;q=Math.min(q,B.boss.hp);B.boss.hp-=q;w.boss=q;goal('boss',q);if(B.boss.hp<=0){const i=B.boss.i;for(const k of[i,i+1,i+W,i+W+1])delete B.ob[k];w.bdead=1}}
  w.born=w.born.filter(b=>{let i=b.i;if(a[i]||B.ob[i])i=b.g.find(k=>!a[k]&&!B.ob[k])??-1;if(i<0)return false;b.i=i;a[i]={t:-1,s:b.s,id:b.id=B.id++};return true});settle(B,w);out.push(w)}
 B.best=Math.max(B.best,n);return out}
/* 掉下来、补新的。箱子、绳子会挡住；挡住的下面自己长出来 */
function settle(B,w){const a=B.a,fix=i=>B.ob[i]||a[i]&&(a[i].r||a[i].k),nw=[];for(let p=0;p<B.P.length;p++){const C=B.P[p];let e=C.length-1;while(e>=0){if(fix(C[e])){e--;continue}let s=e;while(s>0&&!fix(C[s-1]))s--;let t=e;for(let q=e;q>=s;q--){const c=a[C[q]];if(c){if(q!==t){a[C[t]]=c;a[C[q]]=null;w.fall.push({id:c.id,p,a:q,b:t})}t--}}const m=t-s+1;for(let q=t;q>=s;q--){const c={t:B.c[B.r()*B.c.length|0],s:0,id:B.id++};if(s===0&&B.og>0&&q===s){let on=0;for(const z of a)if(z&&z.o)on++;if(on<B.L.org.cap){c.t=-1;c.o=1;B.og--}}if(B.o.wild&&!c.o&&B.r()<.05){c.t=-1;c.s=1+(B.r()*5|0)}a[C[q]]=c;nw.push(C[q]);w.spawn.push({id:c.id,c,p,b:q,n:m,g:s>0})}e=s-1}}if(B.L.tw==='photo')calm(B,nw)}
/* 橘子到了出口就收下 */
function drop(B){const I=[];for(const p of B.P){const i=p[p.length-1],c=B.a[i];if(c&&c.o&&!B.ob[i])I.push(i)}if(!I.length)return null;const w={k:'w',n:0,clr:[],born:[],ice:[],ob:[],fx:[],free:[],wake:[],pop:[],fall:[],spawn:[],boss:0,org:[]};for(const i of I){w.org.push({i,id:B.a[i].id});B.a[i]=null;for(const g of B.goal)if(g.k==='org')g.h++}settle(B,w);return w}
/* ---------- 每走一步以后，盘面自己会动 ---------- */
export function tick(B){const{L,W,N,a}=B,out=[],T=++B.turn,pl=()=>{const I=[];for(let i=0;i<N;i++)if(B.ok[i]&&plain(a[i]))I.push(i);return I},pop=A=>A.splice(B.r()*A.length|0,1)[0];
 /* 番茄酱：这一步没擦到，就长一格 */
 {const K=Object.keys(B.ob).filter(i=>B.ob[i].k==='ket').map(Number);if(K.length&&!B.kh&&K.length<N*.22&&(L.ks||1)&&T%(L.ks||1)===0){const C=[];for(const i of K)for(const j of NB(B,i))if(B.ok[j]&&plain(a[j]))C.push([i,j]);if(C.length){const[f,t]=C[B.r()*C.length|0];out.push({k:'ket',f,t,id:a[t].id});a[t]=null;B.ob[t]={k:'ket',h:1};for(const g of B.goal)if(g.k==='ket')g.n++}}}
 /* 泡泡往上飘一格，飘到顶自己破掉（不算你戳的，再吹一个新的） */
 {const mv=[],pp=[];for(const p of B.P)for(let q=0;q<p.length;q++){const c=a[p[q]];if(!c||!c.b||c.bt===T)continue;c.bt=T;if(!q)continue;const j=p[q-1];if(plain(a[j])){a[p[q]]=a[j];a[j]=c;mv.push([c.id,p[q],j],[a[p[q]].id,j,p[q]])}}if(mv.length)out.push({k:'rise',mv,pp})}
 /* 大鹅往下走，走到底就叼走一只小鸡 */
 if(L.guard){const mv=[],st=[];for(const p of B.P)for(let q=p.length-1;q>=0;q--){const c=a[p[q]];if(!c||!c.g||c.gt===T)continue;c.gt=T;if(q===p.length-1){st.push({i:p[q],id:c.id});a[p[q]]=null;B.chick--;continue}const j=p[q+1];if(a[j]&&!B.ob[j]&&!a[j].g&&!a[j].r){a[p[q]]=a[j];a[j]=c;mv.push([c.id,p[q],j],[a[p[q]].id,j,p[q]])}}let bn=null;if((T-1)%L.guard.ev===0&&B.mv>3){const S=B.P.map(p=>p[0]).filter(i=>plain(a[i]));if(S.length){const i=S[B.r()*S.length|0];bn={i,old:a[i].id};a[i]={t:-1,s:0,g:L.guard.hp>1&&B.r()<.35?2:1,id:B.id++,gt:T};bn.id=a[i].id;bn.g=a[i].g}}const w={k:'w',n:0,clr:[],born:[],ice:[],ob:[],fx:[],free:[],wake:[],pop:[],fall:[],spawn:[],boss:0};settle(B,w);if(mv.length||st.length||bn)out.push({k:'geese',mv,st,bn});if(w.spawn.length)out.push(w)}
 /* 大王出招 */
 if(B.boss&&B.boss.hp>0&&T%B.boss.ev===0){const A=B.boss.act[(T/B.boss.ev-1)%B.boss.act.length],I=pl(),c=[],id=[],q=B.boss.v||2;let ob=0;for(const i in B.ob)if(B.ob[i].k!=='boss')ob++;if(A==='mix'){for(let k=0;k<q&&I.length>1;k++){const i=pop(I),j=pop(I);swp(B,i,j);c.push(i,j);id.push(a[i].id,a[j].id)/* 换完那一刻是谁，画面照这个演 */}}else if(A==='slp')for(let k=0;k<q&&I.length;k++){const i=pop(I);a[i].z=2;c.push(i)}else if(A==='rope')for(let k=0;k<q&&I.length;k++){const i=pop(I);a[i].r=1;c.push(i)}else if(A==='bub')for(let k=0;k<q&&I.length;k++){const i=pop(I);a[i].b=1;c.push(i)}else if(ob<9)for(let k=0;k<q&&I.length;k++){const i=pop(I);c.push(i);a[i]=null;B.ob[i]={k:A,h:1}}out.push({k:'boss',act:A,c,id})}
 /* 输送带往前送一格 */
 if(L.belt)for(const p of L.belt){const it=p.map(i=>a[i]),mv=[];p.forEach((i,q)=>{const j=p[(q+1)%p.length];a[j]=it[q];if(it[q])mv.push([it[q].id,i,j])});out.push({k:'belt',mv})}
 /* 整个盘转四分之一圈 */
 if(L.rot&&T%L.rot===0){const R=i=>{const x=i%W,y=i/W|0;return x*W+W-1-y},A=Array(N).fill(null),O={},I={};for(let i=0;i<N;i++){if(a[i])A[R(i)]=a[i];if(B.ob[i])O[R(i)]=B.ob[i];if(B.ice[i])I[R(i)]=B.ice[i]}for(let i=0;i<N;i++)a[i]=A[i];B.ob=O;B.ice=I;if(B.boss){const i=B.boss.i;B.boss.i=Math.min(...[i,i+1,i+W,i+W+1].map(R))}out.push({k:'rot'})}
 /* 盘面变形 */
 if(L.morph&&T%L.morph.ev===0){B.mf^=1;const m=B.mf?L.morph.m:L.m,off=[],on=[];for(let i=0;i<N;i++){if(B.ok[i]&&!m[i]){const c=a[i];off.push({i,id:c&&c.id});if(c)for(const g of B.goal)if(g.k==='slp'&&c.z||g.k==='rope'&&c.r||g.k==='bub'&&c.b)g.h++;if(c&&c.o)B.og++;a[i]=null}else if(!B.ok[i]&&m[i])on.push(i)}B.ok=m.slice();B.P=flow(m,W,B.H,L.fl);out.push({k:'morph',off,on});const w={k:'w',n:0,clr:[],born:[],ice:[],ob:[],fx:[],free:[],wake:[],pop:[],fall:[],spawn:[],boss:0};settle(B,w);out.push(w)}
 /* Dave 伸手捣蛋：偷换两个 */
 if(L.mis&&T%L.mis===0){const I=pl(),C=[];for(const i of I)for(const j of NB(B,i))if(j>i&&plain(a[j])&&a[j].t!==a[i].t)C.push([i,j]);if(C.length){const[i,j]=C[B.r()*C.length|0];swp(B,i,j);out.push({k:'mis',i,j,a:a[j].id,b:a[i].id})}}
 if(out.length)out.push(...run(B,null,[]));return out}
export const stuck=B=>B.L.tw!=='photo'&&!taps(B).length&&!moves(B).length;
/* 没得走了：普通的头重新洗一洗 */
export function shuffle(B){const I=[];for(let i=0;i<B.N;i++)if(B.ok[i]&&plain(B.a[i]))I.push(i);const from=new Map(I.map(i=>[B.a[i].id,i])),P=B.L.tw==='photo';for(let k=0;k<260;k++){const c=I.map(i=>B.a[i]);for(let i=c.length-1;i>0;i--){const j=B.r()*(i+1)|0;[c[i],c[j]]=[c[j],c[i]]}I.forEach((i,q)=>B.a[i]=c[q]);if(k>150)for(const i of I)if(lineAt(B,i))B.a[i].t=B.c[B.r()*B.c.length|0];if(P&&k>20){calm(B,I);break}if(!find(B).length&&(P||moves(B).length))break}for(let k=0;k<30&&find(B).length;k++)for(const i of I)if(lineAt(B,i))B.a[i].t=B.c[B.r()*B.c.length|0];return I.map(i=>({from:from.get(B.a[i].id),to:i}))}
/* ---------- 反转关一：全家福 ----------
   今天千万不能消！可以随便换，把写着的人送进相框就站好；三个一样的碰到一起会互相吓跑 */
function calm(B,I){I=I||B.a.map((c,i)=>plain(c)?i:-1).filter(i=>i>=0);for(let k=0;k<60;k++){let b=0;for(const i of I)if(B.a[i]&&lineAt(B,i)){b=1;B.a[i].t=B.c[B.r()*B.c.length|0]}if(!b)return}for(const i of B.a.keys())if(plain(B.a[i])&&lineAt(B,i))for(const t of B.c){B.a[i].t=t;if(!lineAt(B,i))break}}
function photoStep(B,sw){const S=B.L.photo,out=[],sit=[];for(const i of sw){const c=B.a[i];if(c&&S[i]===c.t&&!c.k){c.k=1;sit.push({i,id:c.id});for(const g of B.goal)if(g.k==='photo')g.h++}}if(sit.length)out.push({k:'sit',sit});const n=find(B).length;if(n){B.scare++;out.push({k:'scare'});out.push(...run(B,null,[]))}
 /* 掉下来刚好站对位置，也算 */const s2=[];for(const i in S){const c=B.a[i];if(c&&c.t===S[i]&&plain(c)){c.k=1;s2.push({i:+i,id:c.id});for(const g of B.goal)if(g.k==='photo')g.h++}}if(s2.length)out.push({k:'sit',sit:s2});return out}
export function photoHint(B){/* 每个空位找最近的人，走一步，路上不能凑成三个 */const S=B.L.photo,{W,N}=B;let b=null,bv=1e9;for(const s in S){const e=+s;if(B.a[e]&&B.a[e].k)continue;const D=new Int16Array(N).fill(-1),q=[e];D[e]=0;for(let h=0;h<q.length;h++){const i=q[h];if(D[i]>0&&B.a[i].t===S[s]){/* 往回走一步 */for(const j of NB(B,i))if(D[j]===D[i]-1&&canMove(B,j)&&B.a[j].t!==B.a[i].t){swp(B,i,j);const bad=!(j===e)&&lineAt(B,j)||lineAt(B,i);swp(B,i,j);const v=D[i]*2+(bad?30:0)+(S[i]!==undefined?1:0);if(v<bv){bv=v;b=[i,j]}}if(bv<=D[i]*2)break}for(const j of NB(B,i))if(D[j]<0&&B.ok[j]&&canMove(B,j)){D[j]=D[i]+1;q.push(j)}}}return b}
export const won=B=>{const t=B.L.tw;if(t==='guard')return B.mv<=0&&B.chick>0;if(t==='duel')return B.sc[0]>=B.L.duel.n;return B.goal.length>0&&B.goal.every(g=>g.h>=g.n)};
export const lost=B=>{const t=B.L.tw;if(t==='guard')return B.chick<=0;if(t==='duel')return B.sc[1]>=B.L.duel.n&&B.sc[0]<B.L.duel.n;if(t==='photo'&&B.scare>=3)return!won(B);return B.mv<=0&&!won(B)};
/* 抢消关：每隔几步 Dave 会打瞌睡，那一次不动 */
export const dozes=B=>{const z=B.L.duel.nap;return z>0&&B.used%z===0};
/* Dave 在抢消关怎么选：越后面越会选 */
export function daveMove(B){const L=[...moves(B),...taps(B)];if(!L.length)return null;const k=B.L.duel.sk;if(B.r()>k)return L[B.r()*L.length|0];return L.map(m=>[val(B,m)*(1-k*.5)+B.r()*4,m]).sort((a,b)=>b[0]-a[0])[0][1]}
/* 会玩一点点的普通人：用来量每一关要给几步 */
export function human(B,k=.62){if(B.L.tw==='photo'){if(B.r()<.12){const L=moves(B).filter(([i,j])=>{swp(B,i,j);const b=lineAt(B,i)||lineAt(B,j);swp(B,i,j);return!b});if(L.length)return L[B.r()*L.length|0]}return photoHint(B)}const L=moves(B),T=taps(B);if(T.length&&(B.r()<.35||!L.length))return T[B.r()*T.length|0];if(!L.length)return null;if(B.r()>k)return L[B.r()*L.length|0];let b=L[0],v=-1;for(const m of L){const s=val(B,m)+B.r()*2.5;if(s>v){v=s;b=m}}return b}
