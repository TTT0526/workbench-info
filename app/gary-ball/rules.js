/* ---------- 滚大球的规则：只有数字，没有画面，node 里也能跑一整局 ----------
   W 是一局：B 球 hz 碰不得的 cr 掉在地上的碎块 pu 道具 bx 橘子箱。
   每个球由一台机器说了算（b.rm 是别人的球）；做了事就叫 W.tx 告诉大家，画面从 W.ev 拿事件。 */
import {DM} from './dims.js';
import {MAPS,mapOf,TR} from './maps.js';
export {MAPS,mapOf,DM};
export const HALF=320,PITCH=40,NC=16,START=.42,EAT=1.15,T_=210,RMAX=160;/* 再大就比地图还大，边界会翻过来 */
const H=Math.hypot,PI2=Math.PI*2;
export const cl=(v,a,b)=>v<a?a:v>b?b:v;
const wr=a=>Math.atan2(Math.sin(a),Math.cos(a)),q3=v=>Math.round(v*1e3)/1e3,sn=a=>Math.round(Math.sin(a)*1e6)/1e6,cs=a=>Math.round(Math.cos(a)*1e6)/1e6;
/* 同一个种子，每台手机盖出同一张地图 */
export const rng=s=>{s=s>>>0||1;return()=>{s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}};
const hash=(a,b)=>Math.imul(a^Math.imul(b+0x9E37,0x85EBCA6B),0xC2B2AE35)>>>0;
/* ---------- 角色的小本事：有趣，但不决定胜负；没有任何一招会让别人不能动 ---------- */
export const SK={gary:{n:'大吼',i:'📢',cd:19,d:'吼一声，附近的小东西全飞过来，旁边的人被吹开一点'},dave:{n:'冲刺',i:'💨',cd:15,d:'往前猛冲 2 秒，追人逃命都好用'},cat:{n:'大跳',i:'🐾',cd:13,d:'跳过去！在空中谁也吃不到你，落地砸出一圈'},granny:{n:'毛线衣',i:'🧶',cd:19,d:'穿上毛线衣 5 秒，不会爆，也不会被吃'},penguin:{n:'滑肚皮',i:'🐧',cd:16,d:'滑行 4 秒，再大的东西也挡不住你'}};
export const CHK=Object.keys(SK);
export const PUK=['mag','spd','x2','rk','bub'],PUN={mag:['磁铁','🧲','近的东西自己飞过来'],spd:['加速','⚡','跑快 5 秒'],x2:['双倍','✖️2','长大加倍 6 秒'],rk:['飞天','🚀','飞上天再砸下来'],bub:['泡泡','🫧','帮你挡一次']};
/* 多大：半径 → 看得懂的字 */
export const fmt=r=>{const d=r*2;return d<1?Math.round(d*100)+' 厘米':(d<10?d.toFixed(2):d.toFixed(1))+' 米'};
/* 滚到多大能吃什么：照这张地图真的有的东西算，[半径,图标,名字]。最后两样是特大号的和占四格的 */
const TI={};export const tiers=M=>TI[M.k]||(TI[M.k]=TR[M.k].split(' ').map((q,i)=>{const[k,n]=q.split('='),d=DM[k],w=i===7?9:i===8?29:0,s=w?Math.min(w/d[1],(i===7?44:92)/d[2]):i<5?1.1:1;return[(M.rule==='hole'?d[1]/.95:d[0]/.8)*s,d[5],n||d[4]]}));
/* 段位：按一局的名次加减 */
export const RANKS=[['弹珠',0],['乒乓球',60],['足球',160],['大西瓜',320],['雪球王',560],['小行星',900],['大木星',1400],['太阳',2100]];
export const rankOf=p=>{let i=0;while(i<RANKS.length-1&&p>=RANKS[i+1][1])i++;return{i,n:RANKS[i][0],a:RANKS[i][1],b:RANKS[i+1]?RANKS[i+1][1]:0}};
export const rankGain=(place,n,rp)=>{const u=(place-1)/Math.max(1,n-1),i=rankOf(rp||0).i;const g=place===1?45:place<=3?30:u<.34?20:u<.6?10:u<.8?0:-8;return g<0&&i<1?0:g<0?g-Math.min(10,i*2):g};
/* ---------- 格子：东西按大小分五层，大球就不用管小东西 ---------- */
const GT=[[.24,5,.4],[.6,8,.8],[1.6,14,1.8],[5,28,6.5],[1e9,64,46]].map(([m,c,p])=>({m,c,p,n:Math.ceil(HALF*2/c)+2}));
const tierOf=s=>s<.24?0:s<.6?1:s<1.6?2:s<5?3:4;
const gi=(g,x,z)=>cl(Math.floor((x+HALF)/g.c)+1,0,g.n-1)*g.n+cl(Math.floor((z+HALF)/g.c)+1,0,g.n-1);
export function link(W,o){const T=o.tr,k=gi(GT[T],o.x,o.z);if(o.gi===k)return;if(o.gi>=0)unlink(W,o);o.gi=k;(W.G[T][k]||(W.G[T][k]=[])).push(o)}
export function unlink(W,o){if(o.gi<0)return;const l=W.G[o.tr][o.gi],i=l.indexOf(o);if(i>=0){l[i]=l[l.length-1];l.pop()}o.gi=-1}
export function near(W,x,z,R,t0,f){for(let T=t0;T<5;T++){const g=GT[T],r=R+g.p,a0=cl(Math.floor((x-r+HALF)/g.c)+1,0,g.n-1),a1=cl(Math.floor((x+r+HALF)/g.c)+1,0,g.n-1),b0=cl(Math.floor((z-r+HALF)/g.c)+1,0,g.n-1),b1=cl(Math.floor((z+r+HALF)/g.c)+1,0,g.n-1),L=W.G[T];for(let i=a0;i<=a1;i++)for(let j=b0;j<=b1;j++){const l=L[i*g.n+j];if(l)for(let q=l.length-1;q>=0;q--)if(l[q])f(l[q])}}}
export const lowT=r=>r>34?3:r>13?2:r>5?1:0;
/* ---------- 厨房的高低：地板、椅子、桌面，四边有斜坡 ---------- */
export const KT={R1:236,R2:142,H1:3,H2:8.4,L1:17,L2:25,w:20,o:[.5,-.5]};
export function hAt(W,x,z){if(W.M.rule!=='step')return 0;const d=Math.max(Math.abs(x),Math.abs(z)),K=KT;if(d<=K.R2)return K.H2;const s=Math.abs(x)>=Math.abs(z)?z:x;if(d<=K.R2+K.L2)for(const o of K.o)if(Math.abs(s-o*K.R2)<K.w/2)return K.H1+(K.H2-K.H1)*(1-(d-K.R2)/K.L2);if(d<=K.R1)return K.H1;if(d<=K.R1+K.L1)for(const o of K.o)if(Math.abs(s-o*K.R1)<K.w/2)return K.H1*(1-(d-K.R1)/K.L1);return 0}
/* ---------- 盖地图：先排每一格是什么，走近了才真的摆东西 ---------- */
const cc=i=>(i-7.5)*PITCH;
export function layout(W){const M=W.M,R=rng(W.sd^0x51ED),K=W.K=new Array(NC*NC).fill('');const n=W.N;
 /* 出生点：排成格子，离得远远的 */
 const cols=n>16?5:4,rows=4,S=[];for(let a=0;a<cols;a++)for(let b=0;b<rows;b++){const x=cols===5?1+Math.round(a*3.25):1+a*4+(R()<.5?1:0),z=1+b*4+(R()<.5?1:0);S.push([x,z])}for(let i=S.length-1;i>0;i--){const j=Math.floor(R()*(i+1));[S[i],S[j]]=[S[j],S[i]]}
 if(M.rule==='step')for(const s of S)for(const a of[0,1]){/* 厨房：别生在台阶边上 */const v=Math.abs(cc(s[a]));if(Math.abs(v-KT.R1)<22)s[a]+=cc(s[a])>0?1:-1;else if(Math.abs(v-KT.R2)<22)s[a]+=cc(s[a])>0?1:-1;s[a]=cl(s[a],0,NC-1)}
 W.sp=S.slice(0,n);for(const[a,b]of W.sp)K[a*NC+b]='start';
 /* 山、岛、飞船：占四格 */W.mega=[];let g=0;while(W.mega.length<7&&g++<400){const inr=W.mega.length<3,a=inr?4+Math.floor(R()*7):Math.floor(R()*14)+0,b=inr?4+Math.floor(R()*7):Math.floor(R()*14)+0,c=[[a,b],[a+1,b],[a,b+1],[a+1,b+1]];if(c.some(([x,z])=>x>=NC||z>=NC||K[x*NC+z]))continue;const x=(a-7)*PITCH,z=(b-7)*PITCH;if(W.mega.some(m=>H(m[0]-x,m[1]-z)<118))continue;if(M.rule==='step'&&[[-32,-32],[32,32],[-32,32],[32,-32],[0,0]].some(([p,q],_,A)=>hAt(W,x+p,z+q)!==hAt(W,x,z)))continue;for(const[p,q]of c)K[p*NC+q]='mega';W.mega.push([x,z,(a)*NC+b,M.U[W.mega.length%M.U.length],R()])}
 for(let i=0;i<K.length;i++)if(!K[i])K[i]=M.lay[Math.floor(R()*M.lay.length)];W.ch=new Array(NC*NC).fill(null)}
let P_=null;
export function chunk(W,ci){if(W.ch[ci])return W.ch[ci];const L=W.ch[ci]=[],M=W.M,R=rng(hash(W.sd,ci+1)),cx=cc(Math.floor(ci/NC)),cz=cc(ci%NC),rnd=a=>a[Math.floor(R()*a.length)],k=W.K[ci],hole=W.hole,kt=M.rule==='step',road=M.gs==='road'||M.gs==='lane';
 const add=(k,x,z,a,s)=>{const d=DM[k];s=s||.9+q3(R())*.25;x=q3(x);z=q3(z);const sz=d[0]*s,cr=d[1]*s,o={k,id:ci<<10|L.length,x,z,y:0,a:a===undefined?q3(R()*6.283):a,s,sz,cr,h:d[2]*s,nd:hole?cr/.95:sz/.8,gz:hole?Math.min(sz,cr*1.2):sz,tr:tierOf(hole?cr/.72:sz),gi:-1,off:0,mv:d[3],hx:x,hz:z,wt:0,go:0,q:Math.floor(R()*4),cu:R()};if(kt)o.y=hAt(W,x,z);L.push(o);return o};
 const free=(x,z,r)=>{for(const o of L)if(o.sz>.22&&(o.x-x)**2+(o.z-z)**2<((o.cr+r)*1.03+.1)**2)return false;return true};
 const tryA=(k,x,z,a,s)=>{const d=DM[k],r=d[1]*(s||1);if(Math.abs(x)>HALF-r-1||Math.abs(z)>HALF-r-1||!free(x,z,r))return null;if(kt&&(r>.5)){const h=hAt(W,x,z);for(const[p,q]of[[r,0],[-r,0],[0,r],[0,-r]])if(hAt(W,x+p,z+q)!==h)return null}return add(k,x,z,a,s)};
 const B_=15.5,rr=()=>(R()*2-1)*B_*.94,at=(ks,n,t=5)=>{for(let i=0;i<n;i++)for(let j=0;j<t;j++)if(tryA(rnd(ks),cx+rr(),cz+rr()))break};
 const trail=(ks,x,z,n,gap,jit=.15)=>{let a=R()*6.283;const b=(R()-.5)*.5,k=rnd(ks);for(let i=0;i<n;i++){if(Math.abs(x-cx)<19.4&&Math.abs(z-cz)<19.4)tryA(k,x+(R()-.5)*jit,z+(R()-.5)*jit);x+=cs(a)*gap;z+=sn(a)*gap;a+=b}},heap=(ks,x,z,n,r)=>{for(let i=0;i<n;i++){const a=R()*6.283,q=Math.sqrt(R())*r;tryA(rnd(ks),x+cs(a)*q,z+sn(a)*q)}};
 const fit=(k,w,hm)=>{const d=DM[k];return Math.min(w/d[1],hm/d[2])};
 if(k==='start'){/* 每个人的起点都一样丰盛：先一圈小的，再一圈中的，角落有大的 */for(let i=0;i<96;i++){const a=i*.37,r=1.7+i*.098;tryA(M.S0[Math.floor(i/6)%M.S0.length],cx+cs(a)*r,cz+sn(a)*r)}for(let i=0;i<26;i++){const a=i*.2417*2+.3,r=6.4+(i%3)*2.6;tryA(M.S1[i%M.S1.length],cx+cs(a)*r,cz+sn(a)*r)}for(let i=0;i<9;i++){const a=i*.698+.2,r=14.2;tryA(M.S2[i%M.S2.length],cx+cs(a)*r,cz+sn(a)*r)}for(const[s,u]of[[1,1],[-1,-1],[1,-1]])tryA(rnd(M.X),cx+s*13.6,cz+u*13.6);at(M.N,4);at(M.S0,30)}
 else if(k==='home'){for(const s of[-1,1])for(const u of[-9.5,0,9.5])if(R()<.86)tryA(rnd(M.H),cx+u+(R()-.5),cz+s*10,s>0?0:3.142);at(M.T,4);at(M.X,1);at(M.S2,7);at(M.N,2);trail(M.S0,cx-9,cz,9,1.7);trail(M.S0,cx+1,cz+2,8,1.6);at(M.S1,13);at(M.S0,8)}
 else if(k==='plaza'){tryA(rnd(M.G),cx,cz,0,1);for(let i=0;i<8;i++){const a=i*.785+.39;tryA(rnd(M.X),cx+cs(a)*12.4,cz+sn(a)*12.4,-a-1.57)}for(let i=0;i<4;i++)heap(M.S1,cx+cs(i*1.57+.78)*8,cz+sn(i*1.57+.78)*8,6,2.6);at(M.S2,7);at(M.S1,10);at(M.N,3);at(M.S0,16)}
 else if(k==='park'){at(M.BT.filter(k=>k!=='bus').concat(M.T),2);at(M.T,10);at(M.X,3);at(M.S2,11);at(M.N,5);for(let i=0;i<3;i++)trail(M.S0,cx+rr()*.7,cz+rr()*.7,9,1.5);at(M.S1,13)}
 else if(k==='city'){for(const[u,v]of[[-8.5,-8.5],[8.5,8.5],[8.5,-8.5],[-8.5,8.5]])if(R()<.82)tryA(rnd(M.G),cx+u,cz+v,rnd([0,1.571,3.142,4.712]),1);at(M.V,4);at(M.S2,8);at(M.N,3);at(M.S1,11);trail(M.S0,cx-10,cz,12,1.7)}
 else if(k==='lot'){for(let i=0;i<4;i++)for(let j=0;j<3;j++)if(R()<.85)tryA(rnd(M.V),cx-10.5+i*7,cz-9.5+j*9.5,j%2?3.142:0);tryA(rnd(M.BT),cx+rr()*.5,cz+4.7,1.571);at(M.S2,6);at(M.S1,13);at(M.S0,14)}
 else if(k==='ring'){tryA(rnd(M.BT),cx,cz);for(const[r,ks,n]of[[7,M.S1,13],[9.6,M.S2,11],[12.6,M.X,8]])for(let i=0;i<n;i++){const a=i/n*PI2;tryA(rnd(ks),cx+cs(a)*r,cz+sn(a)*r,q3(-a+1.57))}at(M.N,5);at(M.S0,16)}
 else if(k==='swirl'){for(let i=0;i<62;i++){const a=i*.42,r=1.2+i*.21;tryA(i%8===7?rnd(M.S2):i%3?M.S0[i%M.S0.length]:rnd(M.S1),cx+cs(a)*r,cz+sn(a)*r)}for(const s of[-1,1])for(const u of[-1,1])tryA(rnd(M.H),cx+s*11.6,cz+u*11.6);at(M.N,5);at(M.X,3)}
 else if(k==='market'){for(const z of[-10,-3.4,3.4,10])for(let i=0;i<6;i++)tryA(rnd(i%2?M.X:M.S2),cx-12.5+i*5,cz+z,z>0?3.142:0);for(const z of[-6.7,0,6.7]){trail(M.S0,cx-12,cz+z,11,1.7,.4);for(let i=0;i<8;i++)tryA(rnd(M.S1),cx-12+i*3.3,cz+z+1)}at(M.N,7)}
 else if(k==='field'){/* 空旷的野地：一堆一堆的，东一棵西一间 */if(R()<.4)tryA(rnd(M.BT),cx+rr()*.7,cz+rr()*.7);if(R()<.62)tryA(rnd(M.H),cx+rr()*.8,cz+rr()*.8);at(M.T,7);at(M.X,4);at(M.V,1);at(M.S2,9);at(M.N,4);for(let i=0;i<2;i++)heap(M.S1,cx+rr()*.7,cz+rr()*.7,6,3);for(let i=0;i<3;i++)heap(M.S0,cx+rr()*.8,cz+rr()*.8,8,2.6);at(M.S1,5)}
 else if(k==='land'){tryA(rnd(M.L),cx,cz,0,1);at(M.T,5);at(M.S2,12);at(M.N,5);at(M.X,3);at(M.S1,11);trail(M.S0,cx+rr()*.8,cz+rr()*.8,9,1.6)}
 else if(k==='giant'){const g=rnd(R()<.6?M.L.concat(M.G):M.G.concat(M.BT));tryA(g,cx,cz,rnd([0,1.571,3.142,4.712]),q3(fit(g,8.5+R()*5,44)));at(M.S2,9);at(M.S1,12);at(M.N,4);at(M.X,4);at(M.H,1);at(M.S0,10)}
 else if(k==='mega'){const m=W.mega.find(m=>m[2]===ci);if(m)add(m[3],m[0],m[1],q3(m[4]*6.283),q3(fit(m[3],27+m[4]*8,92)));/* 山脚下也有东西吃 */const m2=m||W.mega.find(m=>[0,1,NC,NC+1].some(d=>m[2]+d===ci)),far=(x,z,r)=>H(x-m2[0],z-m2[1])>36+r;for(const[ks,n]of[[M.T,5],[M.S2,8],[M.S1,10],[M.X,2],[M.N,3],[M.S0,10]])for(let i=0;i<n;i++)for(let j=0;j<6;j++){const x=cx+rr()*1.15,z=cz+rr()*1.15,q=rnd(ks);if(far(x,z,DM[q][1])&&tryA(q,x,z))break}}
 /* 中间的个头：房子放大一号，长到一半的时候专门吃这个 */if(k!=='start'&&k!=='mega'){const n=k==='giant'||k==='land'?1:2;for(let i=0;i<n;i++)for(let j=0;j<5;j++){const g=rnd(R()<.5?M.H:R()<.6?M.G:M.BT),d=DM[g],w=4.2+R()*3.4;if(tryA(g,cx+rr()*.8,cz+rr()*.8,rnd([0,1.571,3.142,4.712]),q3(w/d[0])))break}}
 /* 空地再补一点，越往后越有得吃 */if(k!=='start'&&k!=='mega')for(const[ks,n]of[[M.H,1.3],[M.BT,.5],[M.X,5],[M.T,7],[M.V,2.4],[M.S2,8],[M.N,2],[M.S1,8]])for(let i=Math.floor(n+R());i>0;i--)for(let j=0;j<4;j++)if(tryA(rnd(ks),cx+rr()*1.04,cz+rr()*1.04))break;if(k!=='start'){heap(M.S0,cx+rr(),cz+rr(),7,2.4);heap(M.S0,cx+rr(),cz+rr(),6,2.2)}
 /* 路边：路灯、行人、车 */
 if(road&&k!=='mega'){for(let u=-13;u<=13;u+=13){if(R()<.75)tryA(rnd(M.LP),cx+16.1,cz+u,-1.571,1);if(R()<.75)tryA(rnd(M.LP),cx+u,cz+16.1,3.142,1)}if(R()<.8)trail(M.S0,cx+18.4,cz+rr(),7,1.5);if(R()<.8)trail(M.S0,cx+rr(),cz+18.4,7,1.5);if(R()<.42&&Math.floor(ci/NC)<NC-1){const o=add(M.V[0],cx+20+(R()<.5?1.6:-1.6),cz+rr(),0,1);o.mv=2;o.ax=0;o.sg=o.x>cx+20?1:-1;o.a=o.sg>0?0:3.142}if(R()<.42&&ci%NC<NC-1){const o=add(M.V[0],cx+rr(),cz+20+(R()<.5?1.6:-1.6),1.571,1);o.mv=2;o.ax=1;o.sg=o.z>cz+20?-1:1;o.a=o.sg>0?1.571:-1.571}}
 for(const o of L){link(W,o);if(o.mv)W.mv.push(o)}W.nO+=L.length;return L}
export const objOf=(W,id)=>chunk(W,id>>10)[id&1023];
/* ---------- 开一局 ----------
   o={sd 种子, map, P:[{hu 真人座位或-1,ch,sk,nm}], me 我是第几个, T 秒, md ''|'wild'|'inf', easy 第一次玩} */
export function mkW(o){const M=mapOf(o.map),W={M,sd:o.sd>>>0,t:0,T:o.T||T_,md:o.md||'',N:o.P.length,me:o.me??-1,hole:M.rule==='hole',herd:M.rule==='herd',easy:o.easy||0,/* 电脑长得比你慢一点点，第一次玩再慢一点 */bk:o.bk??(o.easy?.76:.88),B:[],hz:[],cr:[],pu:[],bx:[],ev:[],G:GT.map(g=>new Array(g.n*g.n).fill(null)),mv:[],hot:[],mi:0,nO:0,rg:[],ref:START,alive:o.P.length,idn:0,seat:o.seat||0,fx:o.fx?1:0,tx:null,nap:0,own:1,king:-1,end:0,w:{},onTake:null};
 layout(W);const R=rng(W.sd^0xA11CE);W.off=[q3((R()*2-1)*46),q3((R()*2-1)*46)];if(M.rule==='step')W.off=[0,0];
 o.P.forEach((p,i)=>{const[a,b]=W.sp[i],x=cc(a),z=cc(b);chunk(W,a*NC+b);W.B.push({i,hu:p.hu??-1,bot:p.hu>=0?0:1,rm:0,nm:p.nm||'',ch:SK[p.ch]?p.ch:'gary',sk:p.sk||'orange',hat:p.hat||'',bk:p.bk||'',x,z,y:hAt(W,x,z),gy:0,vx:0,vz:0,vy:0,v:START**3,r:START,mx:START,a:Math.PI,ix:0,iz:0,cd:6,mag:0,spB:0,x2:0,bub:0,inv:2,dash:0,slide:0,guard:0,hb:0,scd:0,out:0,place:0,by:-1,n:0,eat:0,bst:0,pop:0,cb:0,cbT:0,bug:0,in:-1,inT:0,bcd:0,wet:0,hid:0,slam:0,crd:0,stk:0,tier:0,pick:0,
  /* 电脑的性格 */sm:.72+R()*.28,dq:-1,dt:0,ag:.2+R()*.4,care:.5+R()*.42,tt:R()*.5,tg:null,fl:null,hn:null,hnT:0,un:0,ua:1,bad:null})});
 /* 碰不得的东西 */const nh=W.md==='wild'?46:32;for(let i=0;i<nh;i++)W.hz.push({i,k:q3(.86+R()*.3),x:0,z:0,y:0,r:1,vx:0,vz:0,mt:0,by:-1,gone:0,n:0,on:0});for(const h of W.hz)hzPut(W,h);
 /* 道具和橘子箱：什么时候、掉在哪里，都照种子 */
 W.puN=0;W.puT=6;W.bxN=0;W.bxT=[.16,.33,.5,.66,.82].map(k=>q3((k+R()*.05)*Math.min(W.T,600)));
 setup(W,R);W.hAt=(x,z)=>hAt(W,x,z);return W}
/* 大家差不多应该多大：长得慢的会快一点，长太快的会慢下来 */
export const par=W=>{const t=W.md==='inf'?Math.min(1.35,W.t/T_):W.t/W.T;return START*(W.md==='wild'?Math.exp(5.1*Math.pow(cl(t,0,1.2),.68)):Math.exp(4.36*Math.pow(cl(t,0,1.4),.86)))};
const hzR=(W,h)=>Math.max(.62,W.ref*(1.08-.42*cl(W.t/W.T,0,1)))*h.k;
/* 圈圈：后半段四周淹上来，把大家赶到中间 */
export function zoneR(W){if(W.md==='inf')return 1e4;const u=W.t/W.T;if(u<.42)return 470;if(W.M.rule==='step')return u<.78?470:205-(205-88)*cl((u-.78)/.2,0,1);return u<.94?470+(118-470)*Math.pow((u-.42)/.52,.8):118-(u-.94)/.06*20}
export const wetK=(W,x,z)=>{if(W.M.rule==='step'){const y=waterY(W);if(hAt(W,x,z)<y-.15)return 1}return H(x-W.off[0],z-W.off[1])>zoneR(W)?1:0};
export const waterY=W=>{if(W.md==='inf')return-1;const u=W.t/W.T;return u<.4?-1:u<.58?-1+(KT.H1-.7+1)*(u-.4)/.18:u<.7?KT.H1-.7:u<.84?KT.H1-.7+(KT.H2-KT.H1-.6)*(u-.7)/.14:KT.H2-1.3};
/* 再过 s 秒，那里还没被淹吗 */
export const dryAt=(W,x,z,s)=>inZone({...W,t:Math.min(W.T,W.t+s)},x,z);
const inZone=(W,x,z,m=0)=>(W.M.rule!=='step'||hAt(W,x,z)>waterY(W)+.2)&&H(x-W.off[0],z-W.off[1])<Math.min(zoneR(W)-m,1e3);
/* 找一个空位：照种子和次数算，每台手机算出来一样 */
function spot(W,tag,n,rad,far=0){const R=rng(hash(W.sd^tag,n+7)),Z=Math.min(HALF-14,zoneR({...W,t:W.t+8})*.86);let x=0,z=0;for(let i=0;i<24;i++){x=q3(cl(W.off[0]+(R()*2-1)*Z,-HALF+12,HALF-12));z=q3(cl(W.off[1]+(R()*2-1)*Z,-HALF+12,HALF-12));if(!inZone(W,x,z,rad))continue;if(W.M.rule==='step'&&hAt(W,x+rad,z)!==hAt(W,x-rad,z))continue;if(far&&W.t<4&&W.sp.some(([a,b])=>H(cc(a)-x,cc(b)-z)<far))continue;break}return[x,z]}
function hzPut(W,h){h.n++;const[x,z]=spot(W,0x4A5+h.i*977,h.n,3,13);h.x=x;h.z=z;h.y=hAt(W,x,z);h.vx=h.vz=h.mt=0;h.by=-1;h.gone=0;h.on=0;h.r=hzR(W,h)}
const act=(W,...a)=>{if(W.tx&&!W.nap)W.tx(...a)},say=(W,k,d)=>{if(W.fx)W.ev.push([k,d])};
const nid=(W,n=1)=>{const i=(W.seat+1)*1e5+W.idn;W.idn+=n;return i};
/* ---------- 每张地图自己的东西 ---------- */
function setup(W,R){const r=W.M.rule,w=W.w,pl=(n,m)=>[...Array(n)].map(()=>{let x,z,g=0;do{x=q3((R()*2-1)*(HALF-30));z=q3((R()*2-1)*(HALF-30))}while(g++<30&&(W.sp.some(([a,b])=>H(cc(a)-x,cc(b)-z)<24)||m.some(q=>H(q.x-x,q.z-z)<46)));const o={x,z,k:q3(.8+R()*.5),a:q3(R()*6.28),i:m.length};m.push(o);return o});
 if(r==='ride'){w.tr=[];pl(34,w.tr);w.dk=[];pl(13,w.dk);w.wh=[...Array(5)].map((_,i)=>({i,ax:i%2,l:(Math.floor(R()*13)-6)*PITCH,p:R()*2,v:q3(.05+R()*.03),x:0,z:0,r:1,a:0}))}
 if(r==='tide'){w.P=27;w.ps=[];pl(9,w.ps);w.pn=-1}
 if(r==='storm'){w.P=33;w.sn=-1;w.a=0;w.pt=[];pl(16,w.pt)}
 if(r==='color'){w.o=[0,1,2,3].sort(()=>R()-.5);w.P=15}
 if(r==='herd'){w.rx=[...Array(6)].map((_,i)=>{const[x,z]=spot(W,0x7E0+i,1,4,60);return{i,x,z,a:q3(R()*6),r:2,m:0,t:0,tg:-1,off:0,y:0}})}}
/* 现在涨潮吗（0~1）、有没有风（0~1）、现在什么颜色 */
export const tide=W=>{const u=W.t%W.w.P/W.w.P;return cl((u-.55)/.07,0,1)*cl((1-u)/.06,0,1)};
export const storm=W=>{const u=W.t%W.w.P/W.w.P;return cl((u-.52)/.07,0,1)*cl((1-u)/.08,0,1)};
export const colorN=(W,d=0)=>W.w.o[(Math.floor(W.t/W.w.P)+d)%4];
/* ---------- 会发生的事（每一件都能重播给别的手机） ---------- */
/* 掉一块碎块：v 有多少料，谁都能吃 */
export function crumb(W,id,x,y,z,vx,vy,vz,v,by,k=0){if(W.cr.length>170){let m=0;for(let i=1;i<W.cr.length;i++)if(W.cr[i].v<W.cr[m].v)m=i;W.cr[m].off=1;W.cr.splice(m,1)}const c={id,x,y,z,vx,vy,vz,v,by,k,t:0,r:Math.max(.13,Math.cbrt(v)*.72),off:0,a:id%7,gy:hAt(W,x,z)};W.cr.push(c);return c}
/* 爆开：掉出一地自己身上的东西 */
export function burst(W,b,hi,fr,sd,id,x,z){const h=W.hz[hi],lost=b.v*fr,n=Math.round(10+Math.min(8,b.r*.6)),R=rng(sd);if(!b.rm||W.nap)b.v-=b.rm?0:lost;b.bst++;b.hb=1.4;b.inv=Math.max(b.inv,.9);b.stk=1;for(let i=0;i<n;i++){const a=i/n*PI2+R()*.5,s=b.r*(1.5+R()*2.6)+2.4;crumb(W,id+i,x+cs(a)*b.r*.8,b.y+b.r*(W.hole?.2:1),z+sn(a)*b.r*.8,cs(a)*s,b.r*(1.6+R()*1.4)+4,sn(a)*s,lost*.93/n,b.i,1+Math.floor(R()*9))}
 if(h){const p=h.by>=0&&h.by!==b.i?W.B[h.by]:null;if(p)p.pop++;h.gone=7+R()*4;say(W,'burst',{b,h:{x:h.x,z:h.z,y:h.y,r:h.r},by:p,king:W.king===b.i});h.by=-1}else say(W,'burst',{b,h:null,by:null,king:W.king===b.i})}
const doBurst=(W,b,h,fr)=>{const sd=Math.floor(Math.random()*1e9),id=nid(W,20);act(W,'x',b.i,h?h.i:-1,fr,sd,id,b.x,b.z,b.r);burst(W,b,h?h.i:-1,fr,sd,id,b.x,b.z)};
/* 掉一点点：撞碎、被咬、被碾 */
export function shed(W,b,fr,sd,id,x,z){const lost=b.v*fr,n=6,R=rng(sd);if(!b.rm)b.v-=lost;b.stk=1;for(let i=0;i<n;i++){const a=R()*PI2,s=b.r*(1.2+R()*1.8)+2;crumb(W,id+i,x+cs(a)*b.r*.8,b.y+b.r,z+sn(a)*b.r*.8,cs(a)*s,b.r*1.8+3,sn(a)*s,lost*.93/n,b.i,1+Math.floor(R()*9))}say(W,'shed',{b,fr})}
const doShed=(W,b,fr)=>{const sd=Math.floor(Math.random()*1e9),id=nid(W,6);act(W,'m',b.i,fr,sd,id,b.x,b.z);shed(W,b,fr,sd,id,b.x,b.z)};
/* 吃掉别的球：被吃的就淘汰，四成掉在地上分给大家 */
export function eat(W,a,b,br){b.r=br||b.r;b.v=b.r**3;b.out=1;b.ot=W.t;b.place=W.alive;b.by=a?a.i:-1;W.alive--;b.in=-1;for(const q of W.B)if(q.in===b.i){q.in=-1;q.inT=0;q.bcd=8;q.inv=2}if(a){a.eat++;a.stk=2;if(!a.rm)a.v+=Math.min(b.v*.5,a.v*.5)}const R=rng(b.i*77+Math.round(b.r*1000)),n=6,id=2e6+b.i*10;for(let i=0;i<n;i++){const an=i/n*PI2+R(),s=(a?a.r:b.r)*1.7+b.r*(1+R()*1.6)+2;crumb(W,id+i,b.x,b.y+b.r,b.z,cs(an)*s,b.r*2+4,sn(an)*s,b.v*.42/n,-1,1+Math.floor(R()*9))}say(W,'eat',{a,b,king:W.king===b.i});if(W.alive<=1&&!W.end&&W.md!=='inf')W.end=1}
/* 联机对名单：断线时没收到的「谁出局了」补上；其实还在的，放回来 */
export function gone(W,b){b.out=1;b.ot=W.t;b.place=W.alive;b.by=-1;W.alive--;b.in=-1;for(const q of W.B)if(q.in===b.i){q.in=-1;q.inT=0}if(W.alive<=1&&!W.end)W.end=1}
export function alive(W,b){b.out=0;b.place=0;b.in=-1;W.alive++}
/* 吐一口：自己小一点点，往前飞；打到碰不得的东西会把它推出去 */
export function spit(W,b,id,x,z,dx,dz,v){const s=b.r*5.2+spd(W,b)*1.25;const c=crumb(W,id,x,b.y+b.r*.8,z,dx*s,b.r*.9+1.6,dz*s,v,b.i,10);c.sp=1.5;c.r=Math.max(c.r,b.r*.24);if(!b.rm)b.v-=v;b.scd=.32;say(W,'spit',{b,c})}
export function doSpit(W,b){if(b.out||b.scd>0||b.in>=0)return false;/* 肚子里有小强：先吐掉它 */const q=W.B.find(q=>q.in===b.i&&!q.out);if(q){b.scd=.5;act(W,'r',q.i,b.i);unbug(W,q,1);return true}if(b.r<.5)return false;const dx=Math.sin(b.a),dz=Math.cos(b.a),v=b.v*.055,id=nid(W);act(W,'s',b.i,id,b.x+dx*b.r,b.z+dz*b.r,dx,dz,v);spit(W,b,id,b.x+dx*b.r,b.z+dz*b.r,dx,dz,v);if(W.M.rule==='hop'){b.vx-=dx*spd(W,b)*1.5;b.vz-=dz*spd(W,b)*1.5}return true}
/* 泡泡挡掉碰不得的东西：它不见了，过一阵子再长出来 */
export function popH(W,b,h){b.bub=0;b.hb=1.2;if(!(h.gone>0))h.gone=6;say(W,'bub',{b})}
export function launchH(W,h,x,z,vx,vz,by){h.x=x;h.z=z;h.vx=vx;h.vz=vz;h.mt=2.6;h.by=by;say(W,'hroll',{h,b:W.B[by]})}
/* 小强钻进大球里：从里面吃 */
export function bugIn(W,q,a){q.in=a.i;q.inT=3.6;q.y=a.y;say(W,'bugin',{q,a})}
export function unbug(W,q,spat){const a=W.B[q.in];q.in=-1;q.inT=0;q.bcd=spat?5:8;q.inv=1.8;if(a){const g=H(q.ix,q.iz)>.2?Math.atan2(q.ix,q.iz):a.a+Math.PI,s=spd(W,a)*1.6;q.x=a.x+Math.sin(g)*(a.r+q.r);q.z=a.z+Math.cos(g)*(a.r+q.r);q.vx=Math.sin(g)*s;q.vz=Math.cos(g)*s;q.a=g;q.y=a.y+a.r*.5;q.vy=a.r*2+4;if(spat)a.v+=0}say(W,'bugout',{q,a,spat})}
/* ---------- 技能 ---------- */
export function skill(W,b){b.cd=SK[b.ch].cd*(W.md==='wild'?.4:1);if(b.ch==='gary'){b.mag=Math.max(b.mag,1.5);for(const q of W.B)if(q!==b&&!q.out&&!q.rm&&q.in<0){const d=H(q.x-b.x,q.z-b.z)||1;if(d<b.r*4+q.r+2&&!safe(q)){const k=spd(W,b)*1.5*Math.min(1.4,b.r/q.r);q.vx+=(q.x-b.x)/d*k;q.vz+=(q.z-b.z)/d*k}}}else if(b.ch==='dave')b.dash=2;else if(b.ch==='cat'){b.vy=b.r*12+2;b.y+=.01;b.slam=1}else if(b.ch==='granny')b.guard=5;else b.slide=4;say(W,'skill',{b})}
export function doSkill(W,b){if(b.cd>0||b.out||b.in>=0)return false;act(W,'k',b.i);skill(W,b);return true}
export function getPu(W,b,i){const p=W.pu.find(p=>p.i===i);if(!p||p.off)return;p.off=1;b.pick++;if(p.k==='mag')b.mag=6;else if(p.k==='spd')b.spB=5;else if(p.k==='x2')b.x2=6;else if(p.k==='bub')b.bub=14;else{b.vy=b.r*15+3;b.y+=.01;b.slam=2}say(W,'pu',{b,p})}
/* 橘子箱：撞开就爆一地，谁快谁吃 */
export function openBx(W,b,i,m){const x=W.bx.find(q=>q.i===i);if(!x||x.off)return;x.off=1;const R=rng(hash(W.sd,9000+i)),n=16,v=(m*.4)**3;for(let j=0;j<n;j++){const a=j/n*PI2+R()*.3,s=m*(2+R()*4.5)+3;crumb(W,3e6+i*40+j,x.x,x.y+m*.6,x.z,cs(a)*s,m*3+6,sn(a)*s,v*(.6+R()*.8),-1,11)}say(W,'open',{b,x})}
/* ---------- 会不会动、多快 ---------- */
const safe=b=>b.inv>0||b.guard>0||b.hid>0;
export const spd=(W,b)=>(3.7+2.3*Math.pow(b.r,.78))*cl(Math.pow(W.ref/b.r,.5),.72,1.75)*(b.dash>0?1.8:1)*(b.spB>0?1.35:1)*(b.slide>0?1.25:1)*(b.wet?.82:1)*(b.bug?1.12:1)*(W.hole?.94:1)*(b.ride>0?1.4:1);
export let KG=.62;export const setKG=v=>KG=v;
export function gain(W,b,gz,k=1){const c=par(W),u=c/b.r,f=u>1?Math.min(3.4,Math.pow(u,1.35)):Math.max(.1,Math.pow(u,1.75));const e=KG*gz**3*f*k*(b.r<2?1+.6*(2-b.r):Math.pow(b.r/2,.5))*(b.x2>0?2:1)*(W.md==='wild'?2.4:1)*(W.M.km||1)*(b.bot&&b.i!==W.me?W.bk:1);const g=Math.min(e,b.v*.2*(b.x2>0?1.5:1));b.v+=g;return g}
function take(W,b,o){if(o.off)return;o.off=1;o.et=W.t;unlink(W,o);W.rg.push(o);b.n++;let k=1;const r=W.M.rule;if(r==='color')k=o.q===colorN(W)?3:.75;gain(W,b,o.gz,k);if(W.tk)W.tk(b,o);if(o.sz>b.r*.1){b.cb++;b.cbT=1.15}if(W.onTake)W.onTake(b,o,k>1)}
/* 别人那边吃掉的 */
export function takeR(W,b,id){const o=objOf(W,id);if(!o||o.off)return;o.off=1;o.et=W.t;unlink(W,o);W.rg.push(o);b.n++;if(W.onTake)W.onTake(b,o,0,1)}
/* ---------- 一个球走一步 ---------- */
function moveB(W,b,dt){for(const k of['mag','spB','x2','bub','inv','dash','slide','guard','hb','scd','cd','bcd','crd','ride'])if(b[k]>0)b[k]-=dt;if(b.cbT>0&&(b.cbT-=dt)<=0)b.cb=0;
 const M=W.M,rule=M.rule,hole=W.hole;if(b.v>RMAX**3)b.v=RMAX**3;b.r+=(Math.cbrt(b.v)-b.r)*Math.min(1,dt*7);if(b.r>b.mx)b.mx=b.r;
 if(b.in>=0){/* 在别人肚子里：跟着走，一直吃 */const a=W.B[b.in];if(!a||a.out){b.in=-1;b.bcd=6;b.inv=2;return}b.x=a.x;b.z=a.z;b.y=a.y;const g=Math.min(a.v*.075*dt,b.v*1.1*dt);if(b.r<W.ref*.95)b.v+=g*.9;if((b.inT-=dt)<=0){act(W,'r',b.i,-1);unbug(W,b,0)}return}
 const s=spd(W,b),wet=b.wet=wetK(W,b.x,b.z);if(wet&&W.t>5)b.v=Math.max(b.v*(1-dt*(.03+.05*cl(W.t/W.T-.4,0,1))),Math.min(b.v,(W.ref*.2)**3));
 const slick=rule==='snow'?.42:rule==='tide'?1-.5*tide(W):rule==='hop'?.55:1,L=H(b.ix,b.iz),k=L>1?1/L:1,ac=Math.min(1,dt*(b.dash>0?7:4.8)*slick*cl(Math.pow(W.ref/b.r,.3),.75,1.5));b.vx+=(b.ix*k*s-b.vx)*ac;b.vz+=(b.iz*k*s-b.vz)*ac;
 if(b.pull){b.vx+=b.pull[0]*dt;b.vz+=b.pull[1]*dt;b.pull=null}
 const ox=b.x,oz=b.z;b.x+=b.vx*dt;b.z+=b.vz*dt;const lim=HALF-b.r*.55;if(Math.abs(b.x)>lim){b.x=Math.sign(b.x)*lim;b.vx*=-.3}if(Math.abs(b.z)>lim){b.z=Math.sign(b.z)*lim;b.vz*=-.3}
 /* 高低 */if(rule==='step'){const h=hAt(W,b.x,b.z),up=h-b.y;if(up>Math.max(.3,b.r*.5)&&b.vy<=0){/* 太高，翻不上去 */const hx=hAt(W,b.x,oz)-b.y>Math.max(.3,b.r*.5),hz=hAt(W,ox,b.z)-b.y>Math.max(.3,b.r*.5);if(hx||!hz){b.x=ox;b.vx*=-.15}if(hz||!hx){b.z=oz;b.vz*=-.15}b.stuck=(b.stuck||0)+dt*1.4}b.gy=hAt(W,b.x,b.z)}else b.gy=0;
 const fl=rule==='tide'?tide(W)*b.r*.55:0,gy=b.gy+fl;if(b.y>gy+.02||b.vy>0){b.vy-=dt*(rule==='hop'?b.r*9+3:b.r*26+4);b.y+=b.vy*dt;if(b.y<=gy){b.y=gy;b.vy=0;land(W,b)}}else{b.y+=(gy-b.y)*Math.min(1,dt*12);if(Math.abs(gy-b.y)<.01)b.y=gy}
 if(rule==='hop'&&b.y<=gy+.02&&b.vy<=0){if(L>.25){b.vy=b.r*5.2+1.6;b.y+=.02}}
 const air=b.y-gy>b.r*.9,rc=b.r,cmb=rule==='stick'?Math.min(1.5,b.cb*.022):0,mg=hole?(b.mag>0?b.r*2.4+2:b.r*.1):b.r*(.12+cmb+(b.mag>0?2.8:0))+(b.mag>0?2.2:0),flo=rule==='tide'?tide(W):0,sl=b.slide>0||flo>.5;
 let hit=0;if(!air)near(W,b.x,b.z,b.r+mg+.4,lowT(b.r),o=>{if(o.off||o.fly)return;const dx=o.x-b.x,dz=o.z-b.z,d=H(dx,dz)||.01;if(o.nd<=rc){if(d<(hole?b.r-o.cr*.5:b.r*.92+Math.min(o.cr,b.r)*.55)){take(W,b,o);return}if(d<b.r+o.cr*.6+mg){const p=Math.min(d,dt*(s*1.5+4)*(b.mag>0?1.7:1)*(hole&&b.mag<=0?.5:1));o.x-=dx/d*p;o.z-=dz/d*p;link(W,o);o.dy=1;if(W.onMove)W.onMove(o)}}
  else if(!hole&&!sl){const mn=b.r*.82+o.cr;if(d<mn&&b.y-b.gy<o.h*(rule==='hop'?.45:1)&&(b.vy<=0||rule!=='hop')){const px=dx/d,pz=dz/d,vn=b.vx*px+b.vz*pz;b.x-=px*(mn-d);b.z-=pz*(mn-d);if(vn>0){b.vx-=px*vn*1.25;b.vz-=pz*vn*1.25;if(vn>s*.5)hit=Math.max(hit,vn/s);b.stuck=(b.stuck||0)+dt;b.bo=o}}}});
 if(hit){if(b.i===W.me&&W.fx&&!(b.bt>W.t)){b.bt=W.t+.6;say(W,'bump',{b,o:b.bo,k:hit})}if(rule==='snow'&&hit>.72&&b.crd<=0&&b.r>.7){b.crd=1.5;doShed(W,b,.075)}}
 if(rule==='snow'&&!air&&!wet){/* 雪球：滚多远就长多少；越大长得越慢，才不会比别的地图大一倍 */const d=H(b.x-ox,b.z-oz);if(d>s*dt*.45)gain(W,b,Math.cbrt(d*b.r*b.r*.42),.3*Math.min(1,Math.pow(2/b.r,1.4)))}
 const mx=b.x-ox,mz=b.z-oz,l=H(mx,mz);b.rl=l;b.rx=mx;b.rz=mz;if(l>.2*s*dt)b.a+=wr(Math.atan2(mx,mz)-b.a)*Math.min(1,dt*9);
 b.hid=0}
/* 落地：砸出一圈 */
function land(W,b){const q=b.slam;b.slam=0;if(!q&&W.M.rule!=='hop')return;const R_=b.r*(q?2.2+q*.8:1.75);say(W,'slam',{b,R:R_,q});near(W,b.x,b.z,R_,lowT(b.r),o=>{if(!o.off&&!o.fly&&o.nd<=b.r*1.02&&H(o.x-b.x,o.z-b.z)<R_)take(W,b,o)})}
/* ---------- 球和球、球和碰不得的东西 ---------- */
function pairs(W,dt){const B=W.B;for(let i=0;i<B.length;i++){const a=B[i];if(a.out||a.in>=0)continue;for(let j=i+1;j<B.length;j++){const b=B[j];if(b.out||b.in>=0||a.rm&&b.rm)continue;const dx=b.x-a.x,dz=b.z-a.z,g=a.r>=b.r?a:b,s=g===a?b:a,m=a.r+b.r,m2=m+g.r*.75;if(dx>m2||dx<-m2||dz>m2||dz<-m2)continue;const d=H(dx,dz)||.01;if(d>m2||Math.abs(a.y-b.y)>g.r*.9)continue;const big=g.r>s.r*EAT;
  /* 贴得太近会被慢慢吸过去：快逃，还逃得掉 */if(big&&d>m*.8&&!s.rm&&!safe(s)&&!s.bug&&W.t>12){const k=spd(W,s)*2.3*(1-(d-m)/(g.r*.75))*dt;s.vx+=(g.x-s.x)/d*k;s.vz+=(g.z-s.z)/d*k;s.suck=W.t+.2}
  if(d>m)continue;
  if(s.bug&&s.bcd<=0&&g.r>s.r*1.7&&d<g.r*.95&&!B.some(q=>q.in===g.i)){if(!s.rm){act(W,'b',s.i,g.i);bugIn(W,s,g)}continue}
  if(big){if(s.rm||d>=(W.hole?g.r*.96:g.r+s.r*.2)||safe(s)||g.inv>0&&g.hb>0)continue;const kick=v=>{const k=spd(W,s)*v;s.vx=(s.x-g.x)/d*k;s.vz=(s.z-g.z)/d*k};
   if(s.bub>0){s.bub=0;s.inv=1.6;kick(2.2);say(W,'bub',{b:s});continue}
   if(W.easy&&s.i===W.me&&W.t<55){kick(1.8);s.inv=1.2;say(W,'near',{b:s,a:g});continue}
   if(W.md==='inf'&&s.i===W.me){/* 无限：不会出局，被咬掉一块弹开 */kick(2.4);s.inv=2.4;doShed(W,s,.22);say(W,'near',{b:s,a:g});continue}
   act(W,'e',g.i,s.i,s.r);eat(W,g,s);continue}
  if(W.hole)continue;/* 差不多大：互相弹开 */const px=dx/d,pz=dz/d,o=(m-d)/2,f=(spd(W,a)+spd(W,b))*.5;if(!a.rm){a.x-=px*o;a.z-=pz*o;a.vx=-px*f;a.vz=-pz*f}if(!b.rm){b.x+=px*o;b.z+=pz*o;b.vx=px*f;b.vz=pz*f}if((a.i===W.me||b.i===W.me)&&!(W.bpT>W.t)){W.bpT=W.t+.35;say(W,'bonk',{a,b})}}}}
function hazards(W,dt){const u=cl(W.t/W.T,0,1),lim=Math.round(W.hz.length*(1-.74*Math.pow(cl((u-.25)/.6,0,1),1)));for(const h of W.hz){if(h.gone>0){if((h.gone-=dt)<=0&&h.i<lim)hzPut(W,h);else if(h.gone<=0)h.gone=2;continue}h.r+=(hzR(W,h)-h.r)*Math.min(1,dt*2);h.on=Math.min(1,h.on+dt*1.5);if(h.i>=lim&&h.mt<=0||!inZone(W,h.x,h.z,-h.r)){h.gone=3;say(W,'hgone',{h});continue}
  if(h.mt>0){h.mt-=dt;const k=Math.exp(-dt*.75);h.x+=h.vx*dt;h.z+=h.vz*dt;h.vx*=k;h.vz*=k;h.y=hAt(W,h.x,h.z);if(h.mt<=0){h.vx=h.vz=0;h.by=-1}if(Math.abs(h.x)>HALF-h.r){h.x=Math.sign(h.x)*(HALF-h.r);h.vx*=-.8}if(Math.abs(h.z)>HALF-h.r){h.z=Math.sign(h.z)*(HALF-h.r);h.vz*=-.8}}
  if(h.on<.6)continue;for(const b of W.B){if(b.out||b.in>=0)continue;const dx=b.x-h.x,dz=b.z-h.z,m=b.r+h.r;if(dx>m||dx<-m||dz>m||dz<-m)continue;const d=H(dx,dz);if(b.y-h.y>h.r*1.4)continue;if(b.r<h.r*.92){if(d<h.r*.95)b.hid=1;continue}if(b.rm||b.hb>0||b.guard>0||b.inv>.95||h.mt>0&&h.by===b.i)continue;const big=b.r>h.r*(h.mt>0?.95:1.06);if(!big||d>b.r*.86+h.r*.7)continue;if(b.bub>0){act(W,'p',b.i,h.i);popH(W,b,h);continue}doBurst(W,b,h,W.king===b.i?.42:.34);break}}}
function crumbs(W,dt){for(const c of W.cr){if(c.off)continue;c.t+=dt;if(c.sp>0)c.sp-=dt;const mv=c.y>c.gy+c.r*.52||c.vy>0||Math.abs(c.vx)+Math.abs(c.vz)>.05;if(mv){c.vy-=dt*(c.r*22+14);c.x=cl(c.x+c.vx*dt,-HALF+1,HALF-1);c.z=cl(c.z+c.vz*dt,-HALF+1,HALF-1);c.y+=c.vy*dt;c.gy=hAt(W,c.x,c.z);const fl=c.gy+c.r*.5;if(c.y<fl){c.y=fl;c.vy=c.vy<-4?-c.vy*.36:0;const k=c.vy?.72:.1;c.vx*=k;c.vz*=k;if(Math.abs(c.vx)+Math.abs(c.vz)<.4)c.vx=c.vz=0}c.a+=dt*5}
  if(c.t>28){c.off=1;continue}
  /* 吐出去的打到碰不得的东西：把它推出去 */if(c.sp>0&&c.by>=0&&W.B[c.by]&&!W.B[c.by].rm)for(const h of W.hz)if(!h.gone&&h.mt<=1.9&&H(h.x-c.x,h.z-c.z)<h.r+c.r+.3&&c.y-h.y<h.r*2.2){const b=W.B[c.by],l=H(c.vx,c.vz)||1,s=Math.max(spd(W,b)*1.9,h.r*4.5);c.off=1;act(W,'c',-1,c.id);act(W,'h',h.i,h.x,h.z,c.vx/l*s,c.vz/l*s,b.i);launchH(W,h,h.x,h.z,c.vx/l*s,c.vz/l*s,b.i);break}
  if(c.off)continue;for(const b of W.B){if(b.out||b.rm||b.in>=0||c.by===b.i&&c.t<(c.sp?1.5:1.25))continue;const m=b.r+Math.min(c.r,b.r*1.2)*.6+(b.mag>0?b.r*2:b.r*.35)+.15,dx=c.x-b.x,dz=c.z-b.z;if(dx>m||dx<-m||dz>m||dz<-m)continue;const d=H(dx,dz);if(d>m||c.y-b.y>b.r*2.6)continue;if(d>b.r*(W.hole?.9:1)+Math.min(c.r,b.r)*.35){const p=dt*(spd(W,b)*1.4+3);c.x-=dx/d*p;c.z-=dz/d*p;continue}c.off=1;act(W,'c',b.i,c.id);eatC(W,b,c);break}}
 if(W.cr.some(c=>c.off))W.cr=W.cr.filter(c=>!c.off)}
export function eatC(W,b,c){if(!b.rm)b.v+=Math.min(c.v*(b.x2>0?1.4:1),b.v*.85);b.cb++;b.cbT=1.15;b.n++;say(W,'crumb',{b,c})}
/* ---------- 地图自己的机关 ---------- */
function rules(W,dt){const r=W.M.rule,w=W.w,p=par(W);
 if(r==='ride'){for(const q of w.tr){q.r=Math.min(20,p*1.05*q.k+1);if(q.cd>0)q.cd-=dt;if(!inZone(W,q.x,q.z,q.r))q.off=1;if(q.off)continue;for(const b of W.B)if(!b.out&&!b.rm&&b.in<0&&b.y<b.r*.3&&b.vy<=0&&H(b.x-q.x,b.z-q.z)<q.r+b.r*.3&&b.r<q.r*2.2){b.vy=b.r*13+q.r*3+4;b.y+=.02;b.slam=1;q.cd=.4;act(W,'j',b.i,q.i);say(W,'tramp',{b,q})}}
  for(const q of w.dk){q.r=Math.min(30,p*2.7*q.k+3.5);q.a+=dt*1.5;if(!inZone(W,q.x,q.z,q.r))q.off=1;if(q.off)continue;for(const b of W.B){if(b.out||b.rm||b.y>b.r*.4)continue;const dx=b.x-q.x,dz=b.z-q.z,d=H(dx,dz);if(d<q.r&&b.r<q.r*.8){const v=spd(W,b)*1.1*Math.min(1,d/q.r+.3);b.pull=[(-dz/(d||1)*v+dx/(d||1)*v*.75)*2.4,(dx/(d||1)*v+dz/(d||1)*v*.75)*2.4]}}}
  for(const q of w.wh){const u=(W.t*q.v+q.p)%2,s=(u<1?u:2-u)*2-1;q.r=Math.min(24,p*2.1+1.6);const v=s*(HALF-20);q.x=q.ax?v:q.l;q.z=q.ax?q.l:v;q.a=v/q.r;q.dr=u<1?1:-1;q.off=!inZone(W,q.x,q.z,-q.r);if(q.off)continue;for(const b of W.B){if(b.out||b.rm||b.hb>0||safe(b)||b.y>q.r)continue;const al=q.ax?b.x-q.x:b.z-q.z,la=q.ax?b.z-q.z:b.x-q.x;if(Math.abs(la)<q.r*.32+b.r*.8&&Math.abs(al)<q.r*.62+b.r*.7&&b.r<q.r*1.5){b.hb=1.6;b.vy=b.r*10+5;b.y+=.02;b.slam=1;const k=spd(W,b)*1.6;b[q.ax?'vz':'vx']=Math.sign(la||1)*k;b[q.ax?'vx':'vz']=q.dr*k;if(b.r>.6)doShed(W,b,.05);say(W,'wheel',{b})}}}
  const m=v=>Math.abs(((v+HALF)%PITCH+PITCH)%PITCH-PITCH/2)>16.7;for(const b of W.B)if(!b.out&&(m(b.x)||m(b.z))&&b.r<9)b.ride=.2}
 else if(r==='tide'){const k=tide(W),n=Math.floor(W.t/w.P),a=Math.sin(W.t*.13)*3;if(k>.4)for(const b of W.B)if(!b.out&&!b.rm){const v=spd(W,b)*.5*k;b.pull=[Math.cos(a+b.z*.012)*v,Math.sin(a+b.x*.012)*v]}
  if(w.pn<n&&W.t%w.P<w.P*.5){/* 退潮：留下大珍珠 */if(n>0){const R=rng(hash(W.sd,700+n));for(let i=0;i<4;i++){const q=w.ps[(n*4+i)%w.ps.length];if(!inZone(W,q.x,q.z,6))continue;const v=(p*.38)**3;for(let j=0;j<9;j++){const an=j*.7,d=p*(1+j*.38);crumb(W,4e6+n*100+i*10+j,q.x+cs(an)*d,p*3+R()*4,q.z+sn(an)*d,0,0,0,v*(.7+R()*.6),-1,12)}say(W,'pearl',{x:q.x,z:q.z,n})}}w.pn=n}}
 else if(r==='storm'){const k=storm(W),n=Math.floor(W.t/w.P);if(w.sn!==n){w.sn=n;w.a=q3(rng(hash(W.sd,800+n))()*6.28);w.cn=0}w.k=k;if(k>.05){const cx=Math.cos(w.a),cz=Math.sin(w.a);for(const b of W.B)if(!b.out&&!b.rm&&b.guard<=0){const v=spd(W,b)*3.1*k*cl(1.5-b.r/W.ref*.75,.12,1.15);b.pull=[cx*v,cz*v]}
   const want=Math.floor(W.t%w.P*2.4);while(w.cn<want){w.cn++;const R=rng(hash(W.sd,n*997+w.cn)),Z=Math.min(300,zoneR(W)*.9),x=W.off[0]+(R()*2-1)*Z,z=W.off[1]+(R()*2-1)*Z;if(Math.abs(x)<HALF-5&&Math.abs(z)<HALF-5){const s=p*9+8;crumb(W,5e6+n*200+w.cn,x,p*4+4,z,cx*s,2,cz*s,(p*.36)**3*(.6+R()*.8),-1,13)}}}
  for(const q of w.pt){q.r=Math.min(26,p*3.2*q.k+2.5);for(const b of W.B)if(!b.out&&!b.rm&&b.y<=.1&&b.r<q.r*.7&&b.guard<=0){const dx=q.x-b.x,dz=q.z-b.z,d=H(dx,dz)||1;if(d<q.r){const v=spd(W,b)*2.1*(1-d/q.r*.5);b.pull=[(dx/d-dz/d*.7)*v,(dz/d+dx/d*.7)*v]}}}}
 else if(r==='herd')for(const x of w.rx){if(x.off>0){if((x.off-=dt)<=0){const[a,b]=spot(W,0x7E0+x.i,Math.floor(W.t)+3,4);x.x=a;x.z=b;x.off=0}continue}x.r=Math.min(26,p*1.55+1.1);x.t+=dt;let g=null,gd=1e9;for(const b of W.B){if(b.out||b.in>=0)continue;const d=H(b.x-x.x,b.z-x.z)-b.r;if(d<gd){gd=d;g=b}}if(!g)continue;const run=g.r>x.r*1.12,see=gd<x.r*7+14,a=see?Math.atan2(g.x-x.x,g.z-x.z)+(run?Math.PI:0):Math.atan2(W.off[0]-x.x,W.off[1]-x.z)+Math.sin(W.t*.4+x.i*2)*1.7;x.a+=wr(a-x.a)*Math.min(1,dt*(see?2.6:1));const v=(3.7+2.3*Math.pow(x.r,.78))*(x.m>0?.15:see?.82:.4);if(x.m>0)x.m-=dt;x.x=cl(x.x+Math.sin(x.a)*v*dt,-HALF+8,HALF-8);x.z=cl(x.z+Math.cos(x.a)*v*dt,-HALF+8,HALF-8);
  for(const b of W.B){if(b.out||b.rm||b.in>=0||b.y>b.r)continue;const d=H(b.x-x.x,b.z-x.z);if(d>b.r+x.r*.62)continue;if(b.r>x.r*1.1){x.off=16;act(W,'q',x.i,b.i);gain(W,b,b.r*1.1,2.2);say(W,'rex',{b,x});break}if(b.hb<=0&&!safe(b)&&x.m<=0){x.m=1.6;b.hb=1.5;const k=spd(W,b)*1.9;b.vx=(b.x-x.x)/(d||1)*k;b.vz=(b.z-x.z)/(d||1)*k;b.vy=b.r*5+3;b.y+=.02;if(b.r>.6)doShed(W,b,.1);say(W,'chomp',{b,x})}}}}
/* 会跑的：看到大球就逃；车子沿着路开 */
function movers(W,dt){const L=W.mv,n=L.length;if(!n)return;/* 正在逃的每一格都动，其他的轮着来 */const hot=W.hot;let j=0;for(const o of hot){if(o.off||o.fly){o.ht=0;continue}if(mover(W,o,dt))hot[j++]=o;else o.ht=0}hot.length=j;const step=Math.max(1,Math.ceil(n/9)),D=dt*n/step;let q=W.mi;for(let c=0;c<step;c++){if(q>=n)q=0;const o=L[q++];if(o.off||o.fly||o.ht)continue;if(o.mv===2){const v=5.2*o.sg*D;if(o.ax){o.x+=v;if(Math.abs(o.x)>HALF-3)o.x=-Math.sign(o.x)*(HALF-4)}else{o.z+=v;if(Math.abs(o.z)>HALF-3)o.z=-Math.sign(o.z)*(HALF-4)}link(W,o);o.dy=1;continue}if(mover(W,o,D)){o.ht=1;hot.push(o)}}W.mi=q}
function mover(W,o,D){let th=null,td=1e9;for(const b of W.B){if(b.out||b.r<o.nd||o.sz<b.r*.06)continue;const m=3+b.r*2.4,dx=b.x-o.x;if(dx>m||dx<-m)continue;const dz=b.z-o.z;if(dz>m||dz<-m)continue;const d=H(dx,dz)-b.r;if(d<2.6+b.r*(W.herd?1.3:.9)&&d<td){td=d;th=b}}let v=0;if(th){o.a=Math.atan2(o.x-th.x,o.z-th.z)+Math.sin(W.t*2+o.hx)*.35;v=W.herd?spd(W,th)*.52*cl(o.nd/th.r+.35,.4,1.05):Math.min(3.1,spd(W,th)*.4);if(!o.yl){o.yl=1;if(th.i===W.me)say(W,'yell',{o})}}else{o.yl=0;if((o.wt-=D)<0){o.wt=1+Math.random()*3;o.go=Math.random()<.6;o.a=H(o.x-o.hx,o.z-o.hz)>7?Math.atan2(o.hx-o.x,o.hz-o.z):Math.random()*6.283}v=o.go?.8:0}
 if(v){const nx=o.x+Math.sin(o.a)*v*D,nz=o.z+Math.cos(o.a)*v*D;if(Math.abs(nx)<HALF-3&&Math.abs(nz)<HALF-3&&(W.M.rule!=='step'||hAt(W,nx,nz)===hAt(W,o.x,o.z))){o.x=nx;o.z=nz;o.dy=1;o.ws=th?16:8;link(W,o)}}else if(o.ws){o.ws=0;o.dy=1}return!!th}
/* 吃掉的东西过一阵子会长回来 */
function regrow(W){const L=W.rg;let c=0,wt=W.md?14:26;while(L.length&&W.t-L[0].et>wt&&c<60){const o=L.shift();c++;if(!o.off)continue;let ok=inZone(W,o.hx,o.hz,2);if(!ok)continue;for(const b of W.B)if(!b.out&&H(b.x-o.hx,b.z-o.hz)<b.r*(b.i===W.me?4.6:1.7)+o.cr+4){ok=false;break}if(!ok){o.et=W.t-wt+6;L.push(o);continue}o.off=0;o.x=o.hx;o.z=o.hz;o.fly=0;o.back=1;link(W,o);if(W.onBack)W.onBack(o)}}
/* ---------- 电脑怎么想：不强，会看路，会躲大的，偶尔去吃小的 ---------- */
function think(W,b,dt){const wild=W.md==='wild',rule=W.M.rule;if((b.tt-=dt)<=0||!b.tg||b.tg.off){b.tt=.4+Math.random()*.35;b.fl=null;let best=null,bs=0;const rc=b.r*.985,up=rule==='step'?b.y+Math.max(.3,b.r*.5):1e9;/* 厨房：够不着的高处先不想 */
  for(const q of W.B){if(q===b||q.out||q.in>=0)continue;const d=H(q.x-b.x,q.z-b.z)-q.r-b.r;if(q.r>b.r*1.1){/* 有时候吃得太专心，没注意到 */if(b.dq!==q.i){b.dq=q.i;b.dt=W.t+(Math.random()<.45?1.2+Math.random()*2.2:0)}if(!safe(b)&&W.t>b.dt&&d<q.r*1.5+b.r*1.2+2){if(!b.fl||d<b.fl.d_){b.fl=q;q.d_=d}}}else if(b.r>q.r*EAT*1.03&&!safe(q)&&d<b.r*2.6+2&&q.y<up+q.r&&W.t>(q.hu>=0?46:20)&&(q.hu<0||b.ag>.3)){const s=b.ag*(q.hu>=0?.5:1)*b.r*3/(d+b.r);if(b.hn===q&&b.hnT<3.4||Math.random()<b.ag*.35){if(s>bs){bs=s;best=q}}}}
  if(best){if(b.hn!==best){b.hn=best;b.hnT=0}}else{b.hn=null}
  if(!best)for(const c of W.cr){if(c.off||c.gy>up||c.by===b.i&&c.t<1.3)continue;const d=H(c.x-b.x,c.z-b.z);if(d<b.r*7+8){const s=Math.min(c.v,b.v)/b.v*9/(d/b.r+1.6);if(s>bs){bs=s;best=c}}}
  if(bs<1.2)for(const p of W.pu){if(p.off||p.y>up)continue;const d=H(p.x-b.x,p.z-b.z);if(d<b.r*5+7&&Math.random()<.5){best=p;bs=1.3;break}}
  if(bs<1.2)for(const p of W.bx){if(p.off||p.y>p.gy+1||p.gy>up)continue;const d=H(p.x-b.x,p.z-b.z);if(d<b.r*9+22&&Math.random()<.5){best=p;bs=1.3;break}}
  if(bs<.7){let is=0,io=null;const col=rule==='color'?colorN(W):-1,R=b.r*5.5+7;near(W,b.x,b.z,R,lowT(b.r),o=>{if(o.off||o.nd>rc||o.gz<b.r*.06||o.y>up)return;const dx=o.x-b.x,dz=o.z-b.z,l=H(dx,dz),d=Math.max(.15,l-b.r*.6),al=(dx*b.vx+dz*b.vz)/((l+b.r*.3)*spd(W,b)+.1),s=Math.pow(o.gz,1.65)*(1+.4*al)/(d+b.r*.75)*(b.bad===o?0:1)*(col<0?1:o.q===col?1+1.6*b.sm:.75)*(.8+.4*((o.cu*7919+b.i*.37)%1));if(s>is){is=s;io=o}});if(io)best=io}
  if(!best){const a=Math.atan2(W.off[0]-b.x,W.off[1]-b.z)+(Math.random()-.5)*2.2,d=b.r*12+8;best={x:b.x+Math.sin(a)*d,z:b.z+Math.cos(a)*d,wp:1}}
  /* 圈缩了：先往里面走 */if(W.t/W.T>.4){if(rule==='step'){const y=waterY(W)+1.6,h=hAt(W,b.x,b.z);if(h<y&&h<KT.H2-.1&&W.t/W.T>(h<KT.H1-.1?.38:.62)){const K=KT,up=b.r*.5>(h<KT.H1-.1?K.H1:K.H2-K.H1);best=up?{x:0,z:0,wp:1}:ramp(b,h<K.H1-.1?K.R1:K.R2,h<K.H1-.1?K.L1:K.L2)}}if((rule!=='step'||b.y>7)&&H(b.x-W.off[0],b.z-W.off[1])>zoneR({...W,t:W.t+4})-b.r*1.2)best={x:W.off[0]+(b.x-W.off[0])*.5,z:W.off[1]+(b.z-W.off[1])*.5,wp:1}}
  b.tg=best}
 if(b.hn){b.hnT+=dt;if(b.hnT>3.4){b.hn=null;b.tg=null;b.tt=0}}
 let x,z;const f=b.fl;if(f&&!f.out){x=(b.x-f.x)/b.r;z=(b.z-f.z)/b.r;const l=H(x,z)||1;x/=l;z/=l;const c=H(b.x-W.off[0],b.z-W.off[1]),zr=Math.min(zoneR(W),HALF)*.8;if(c>zr){x-=(b.x-W.off[0])/c*.9;z-=(b.z-W.off[1])/c*.9}
   /* 小的会躲进碰不得的东西里 */if(b.sm>.86)for(const h of W.hz)if(!h.gone&&b.r<h.r*.85&&H(h.x-b.x,h.z-b.z)<h.r*4+b.r*4){x=h.x-b.x;z=h.z-b.z;const l=H(x,z);if(l<h.r*.4){x=z=0}break}}
 else{const g=b.tg||b;x=g.x-b.x;z=g.z-b.z}let l=H(x,z)||1;x/=l;z/=l;
 /* 前面有搬不动的，绕过去 */let sx=0,sz=0;if(!W.hole){const lk=b.r*1.7+1.2;near(W,b.x,b.z,lk+b.r*.5,Math.max(1,lowT(b.r)),o=>{if(o.off||o.nd<=b.r||b.slide>0)return;const dx=o.x-b.x,dz=o.z-b.z,al=dx*x+dz*z;if(al<0)return;const pe=dx*-z+dz*x,gap=Math.abs(pe)-o.cr-b.r;if(gap<.1&&al<lk+o.cr+b.r){const w=(1-Math.max(0,gap))*(pe>0?-1:1)/(al/(b.r+o.cr)+.2);sx+=-z*w;sz+=x*w}})}
 /* 碰不得的东西：多半会躲，偶尔看漏 */for(const h of W.hz){if(h.gone||b.r<h.r||b.guard>0)continue;const dx=h.x-b.x,dz=h.z-b.z,d=H(dx,dz);if(d>h.r+b.r*2.6+3)continue;if(h.sn!==b.i+'_'+h.n){h.sn=b.i+'_'+h.n;b.ms=Math.random()>b.care}if(b.ms)continue;const al=dx*x+dz*z,pe=dx*-z+dz*x;if(al>0||d<h.r+b.r*1.15){const w=1.7*(h.r+b.r*1.3)/(d+.1);sx+=-dx/d*w*.8+(pe>0?z:-z)*w;sz+=-dz/d*w*.8+(pe>0?-x:x)*w}}
 b.stuck=Math.max(0,(b.stuck||0)-dt*.35);if(b.stuck>.45){b.stuck=0;b.bad=b.tg;b.tg=null;b.un=.65;b.ua=Math.random()<.5?1:-1}if(b.un>0){b.un-=dt;const q=x;x=-z*b.ua-x*.4;z=q*b.ua-z*.4}
 x+=sx*1.25;z+=sz*1.25;const m=H(x,z)||1,k=Math.min(1,dt*7),th=b.fl?1:.9+.08*b.sm;b.ix+=(x/m*th-b.ix)*k;b.iz+=(z/m*th-b.iz)*k;
 if(b.cd<=0&&W.t>14&&Math.random()<dt*(b.fl?.55:.1))doSkill(W,b);
 if(b.scd<=0&&Math.random()<dt*.5){if(W.B.some(q=>q.in===b.i)){if(Math.random()<.8)doSpit(W,b)}else if(W.t>40&&b.ag>.3)for(const h of W.hz){if(h.gone||h.mt>0)continue;const d=H(h.x-b.x,h.z-b.z);if(d>h.r+b.r+h.r*2)continue;const q=W.B.find(q=>!q.out&&q!==b&&q.r>h.r&&H(q.x-h.x,q.z-h.z)<h.r*6);if(q&&Math.abs(wr(Math.atan2(h.x-b.x,h.z-b.z)-Math.atan2(q.x-h.x,q.z-h.z)))<.4){b.a=Math.atan2(h.x-b.x,h.z-b.z);doSpit(W,b);break}}}}
const ramp=(b,R,L)=>{let m=null,md=1e9;for(const o of KT.o)for(const[x,z]of[[R+L+2,o*R],[-R-L-2,o*R],[o*R,R+L+2],[o*R,-R-L-2]]){const d=H(x-b.x,z-b.z);if(d<md){md=d;m=[x,z]}}if(md<b.r+7||Math.abs(Math.abs(m[0])>Math.abs(m[1])?b.z-m[1]:b.x-m[0])<5&&md<L+8){const a=Math.abs(m[0])>Math.abs(m[1]);return{x:a?Math.sign(m[0])*(R-8):m[0],z:a?m[1]:Math.sign(m[1])*(R-8),wp:1}}return{x:m[0],z:m[1],wp:1}};
/* ---------- 走一步 ---------- */
export const board=W=>W.B.slice().sort((a,b)=>a.out-b.out||(a.out?a.place-b.place:b.r-a.r));
export function step(W,dt){if(W.end)return;W.t+=dt;
 /* 大家的中间大小、谁最大、谁最小 */if(!(W.rt>W.t)){W.rt=W.t+.5;const l=W.B.filter(b=>!b.out).map(b=>b.r).sort((a,b)=>a-b);if(l.length)W.rfT=l[l.length>>1];let k=-1,m=0,s=null;for(const b of W.B)if(!b.out){if(b.r>m){m=b.r;k=b.i}if(!s||b.r<s.r)s=b}if(W.t>18&&k>=0){W.king=k;/* 皇冠跟着现在最大的走，跟右上角的榜一样；大过一截才喊，免得两个人差不多大时一直喊 */const p=W.kSay??-1;if(p!==k&&(p<0||W.B[p].out||W.B[k].r>W.B[p].r*1.04)){W.kSay=k;say(W,'king',{b:W.B[k],p:p>=0?W.B[p]:null})}}
  /* 最小的那个变小强 */if(W.t>36&&W.alive>4&&W.md!=='inf')for(const b of W.B){if(b.rm||b.out)continue;if(!b.bug&&!(b.bgN>1)&&b===s&&b.r<W.ref*.8&&W.king>=0&&b.r<W.B[W.king].r*.56){b.bug=1;b.bgN=(b.bgN||0)+1;b.bcd=1;act(W,'g',b.i,1);say(W,'bug',{b})}else if(b.bug&&b.in<0&&b.r>W.ref*.96){b.bug=0;act(W,'g',b.i,0);say(W,'bugoff',{b})}}}
 W.ref+=((W.rfT||START)-W.ref)*Math.min(1,dt*1.5);
 /* 无限：电脑过一会儿又会回来 */if(W.md==='inf')for(const b of W.B)if(b.out&&b.bot&&W.t-b.ot>14){const[x,z]=spot(W,0xBEE+b.i,Math.floor(W.t),6);b.out=0;b.r=Math.max(.6,W.B[W.me<0?0:W.me].r*(.35+Math.random()*.5));b.v=b.r**3;b.x=x;b.z=z;b.y=hAt(W,x,z);b.inv=3;b.vx=b.vz=0;b.tg=null;W.alive++}
 for(const b of W.B){if(b.out)continue;if(b.rm){W.net&&W.net.move(b,dt);continue}if(b.bot)think(W,b,dt);moveB(W,b,dt)}
 rules(W,dt);hazards(W,dt);pairs(W,dt);
 /* 有小强在肚子里：一直变小 */for(const q of W.B)if(q.in>=0&&!q.out){const a=W.B[q.in];if(a&&!a.rm&&!a.out)a.v*=1-.07*dt}
 crumbs(W,dt);movers(W,dt);if(!(W.rgT>W.t)){W.rgT=W.t+.5;regrow(W)}
 /* 第一名一路掉橘子 */const kg=W.king>=0?W.B[W.king]:null;if(kg&&!kg.out&&!kg.rm&&kg.in<0&&W.alive>2&&W.t>26&&!(W.kd>W.t)){W.kd=W.t+2.4;const v=kg.v*.011,id=nid(W);if(kg.r>1){act(W,'d',kg.i,id,kg.x,kg.z,v);drip(W,kg,id,kg.x,kg.z,v)}}
 items(W,dt);
 if(W.t>=W.T){W.t=W.T;W.end=1}}
export function drip(W,b,id,x,z,v){if(!b.rm)b.v-=v;const a=b.a+Math.PI+(id%7-3)*.16,s=b.r*1.1+1.5;crumb(W,id,x+Math.sin(a)*b.r,b.y+b.r*1.4,z+Math.cos(a)*b.r,Math.sin(a)*s,b.r*1.6+2,Math.cos(a)*s,v,b.i,11);say(W,'drip',{b})}
function items(W,dt){const p=par(W),pn=Math.floor((W.t-5)/(W.md==='wild'?1.5:3.2));/* 照时钟出现，每台手机一样 */if(pn-W.puN>14)W.puN=pn-14;while(W.puN<pn){const i=W.puN++,[x,z]=spot(W,0x90B,i,2);W.pu.push({i,k:PUK[Math.floor(rng(hash(W.sd,5000+i))()*PUK.length)],x,z,y:hAt(W,x,z),t:0,off:0})}
 for(const q of W.pu){q.t+=dt;if(q.off)continue;if(q.t>40||!inZone(W,q.x,q.z)){q.off=1;continue}for(const b of W.B)if(!b.out&&!b.rm&&b.in<0&&H(q.x-b.x,q.z-b.z)<b.r+Math.max(.6,p*.3)&&b.y-b.gy<b.r*1.5){act(W,'u',b.i,q.i);getPu(W,b,q.i);break}}
 if(W.pu.length>40)W.pu=W.pu.filter(q=>!q.off);
 if(W.md==='inf'){if(W.t>(W.bxN+1)*30)addBx(W)}else if(W.bxN<W.bxT.length&&W.t>W.bxT[W.bxN])addBx(W);
 for(const q of W.bx){if(q.off)continue;q.t+=dt;q.y=Math.max(q.gy,q.gy+(1-q.t/1.3)*(p*16+18));if(q.y>q.gy+.5)continue;if(!inZone(W,q.x,q.z)){q.off=1;continue}if(!q.dn){q.dn=1;say(W,'bxland',{x:q})}for(const b of W.B)if(!b.out&&!b.rm&&b.in<0&&H(q.x-b.x,q.z-b.z)<b.r+p*.6+.6){act(W,'o',b.i,q.i,p);openBx(W,b,q.i,p);break}}}
function addBx(W){const i=W.bxN++,[x,z]=spot(W,0xB0C5,i,4);W.bx.push({i,x,z,gy:hAt(W,x,z),y:99,t:0,off:0});say(W,'bx',{x:W.bx[W.bx.length-1]})}
/* 时间到或只剩一个：排好名次 */
export function finish(W){W.end=1;const L=W.B.filter(b=>!b.out).sort((a,b)=>b.r-a.r);L.forEach((b,i)=>b.place=i+1);return board(W)}
/* 没走近的格子，趁空闲慢慢摆 */
export function fill(W,n=1){let c=0;while(W.fi===undefined||W.fi<NC*NC){W.fi=W.fi||0;const i=W.fi++;if(W.ch[i])continue;chunk(W,i);if(++c>=n)return false}return true}
