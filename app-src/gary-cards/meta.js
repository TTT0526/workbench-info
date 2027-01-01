/* ---------- 存档、牌的等级、箱子、奖杯之路 ----------
   存在 gidle1 里，跟以前同一份。以前的栏位（own lv bs bt dk…）都留着不动，新的另外放 */
import {CARDS,CK,AR,arOf,START} from './cards.js';import {NEED,LMAX} from './rules.js';import {auto} from './ai.js';
export const DF=[{n:'简单',c:'#5fb84a',up:20,dn:5},{n:'普通',c:'#2f8cf0',up:26,dn:7},{n:'困难',c:'#f0901a',up:32,dn:9},{n:'疯狂',c:'#e8303a',up:40,dn:10}],PVP={up:30,dn:12};
/* 箱子：w 再打几场就能开，m 或者等几分钟；n 抽几次；p 每次抽到各种稀有度的机会(%)；a 数量倍数 */
export const BOX=[{n:'纸箱',c:'#c88a4a',w:1,m:20,k:3,p:[72,23,4.4,.5,.1],a:1},{n:'野餐篮',c:'#4a9ae0',w:2,m:60,k:4,p:[58,31,9,1.7,.3],a:1.4},{n:'工具箱',c:'#a04fe8',w:3,m:180,k:5,p:[44,37,15,3.2,.8],a:2},{n:'金橘箱',c:'#f0a01a',w:5,m:480,k:6,p:[26,40,25,7,2],a:3,g:2}];
const CYC=[0,0,1,0,1,0,2,0,1,0,0,1,0,2,0,1,0,3,0,1,0,0,2,1];/* 赢第几场给什么箱子，轮着来 */
export const SLOT=4;
export const ROAD=[[30,{b:0}],[60,{c:'rabbit',n:4}],[100,{o:20}],[150,{c:'orange',n:4}],[190,{b:1}],[230,{c:'bee',n:6}],[270,{o:20}],[310,{b:1}],[350,{c:'panda',n:3}],[400,{b:1}],[450,{o:25}],[500,{c:'ninja',n:1}],[550,{b:2}],[600,{c:'penguin',n:3}],[660,{b:1}],[720,{o:25}],[780,{c:'idol',n:1}],[840,{b:2}],[900,{c:'pumpkin',n:4}],[970,{b:2}],[1040,{o:30}],[1110,{c:'robot',n:1}],[1180,{b:2}],[1250,{c:'balloon',n:2}],[1330,{b:3}],[1410,{o:30}],[1490,{c:'dino',n:1}],[1570,{b:2}],[1650,{c:'xiaoliu',n:1}],[1750,{b:3}],[1850,{o:40}],[1950,{c:'ballball',n:1}],[2050,{b:3}],[2200,{c:'knight',n:1}],[2400,{b:3}],[2600,{c:'goldie',n:1}],[2800,{b:3}],[3000,{o:60}],[3300,{b:3}],[3600,{b:3}],[4000,{o:80}]];
const day=()=>{const d=new Date;return d.getFullYear()*1e4+(d.getMonth()+1)*100+d.getDate()};
/* 打开旧存档：买过的角色换成同一张牌，等级照比例带过来 */
export function fix(S){S.bank=S.bank||0;S.lv=S.lv||{};S.own=S.own||[];S.bs=S.bs||0;let got=[];if(S.cv!==2){S.cv=2;S.cs=S.cs||{};const old=S.n>0||S.bs>0||S.own.length>6;for(const k of S.own)if(CK[k]&&!S.cs[k]){S.cs[k]=[1+Math.min(6,Math.floor((S.lv[k]||1)/3)),0];got.push(k)}if(old){for(const k of START)S.cs[k]=S.cs[k]||[1,0];S.tp=S.tb=Math.min(320,S.bs*10);S.od=1}else got=[]}
 S.cs=S.cs||{};S.tp=S.tp||0;S.tb=Math.max(S.tb||0,S.tp);S.rd=S.rd||0;S.chs=S.chs||[];S.td=S.td||{d:0,n:0};S.df=S.df||0;S.dm=S.dm||0;S.nb=S.nb||0;S.cw=S.cw||0;S.tu=S.tu||0;S.nu=S.nu||[];S.di=S.di||0;S.obx=(S.obx||[]).filter(o=>o&&BOX[o.k]);
 for(const k in S.cs)if(!CK[k])delete S.cs[k];S.dks=(S.dks||[]).slice(0,5);for(let i=0;i<5;i++){const d=(S.dks[i]||[]).filter((k,n,a)=>S.cs[k]&&a.indexOf(k)===n);S.dks[i]=d}if(!S.dks[S.di].length)S.dks[S.di]=best(S);return got}
export const own=S=>Object.keys(S.cs),lvl=(S,k)=>(S.cs[k]||[1])[0],cnt=(S,k)=>(S.cs[k]||[0,0])[1],need=(S,k)=>lvl(S,k)>=LMAX?0:NEED[lvl(S,k)-1],canUp=(S,k)=>{const n=need(S,k);return n>0&&cnt(S,k)>=n};
export const lvs=(S,dk)=>Object.fromEntries(dk.map(k=>[k,lvl(S,k)]));
export const best=(S,must=[])=>auto(own(S).length>=8?own(S):START,lvs(S,own(S)),must,Math.random,260);
export const deck=S=>{const d=S.dks[S.di];return d.length===8?d:null};
export function give(S,k,n){const c=S.cs[k];if(!c){S.cs[k]=[1,n-1];if(!S.nu.includes(k))S.nu.push(k);return{k,n,nw:1}}c[1]+=n;return{k,n,nw:0}}
export function up(S,k){if(!canUp(S,k))return 0;const c=S.cs[k];c[1]-=NEED[c[0]-1];c[0]++;return c[0]}
/* ---------- 箱子 ---------- */
export const pool=S=>{const a=arOf(S.tb);return CARDS.filter(c=>c.a<=a)};
/* 现在真正的机会：还没开放的稀有度，机会算到低一级去 */
export const odds=(S,b)=>{const P=pool(S),h=[0,1,2,3,4].map(q=>P.some(c=>c.q===q)),o=[0,0,0,0,0];BOX[b].p.forEach((v,q)=>{while(q>0&&!h[q])q--;o[q]+=v});return o};
const AM=[[3,5],[2,3],[1,1],[1,1],[1,1]];
export function roll(S,b,R=Math.random){const X=BOX[b],P=pool(S),o=odds(S,b),out=[];for(let i=0;i<X.k;i++){let r=R()*100,q=0;for(;q<4;q++){if(r<o[q])break;r-=o[q]}if(X.g&&i===X.k-1){while(q<X.g&&P.some(c=>c.q===q+1))q++}while(q>0&&!P.some(c=>c.q===q))q--;let L=P.filter(c=>c.q===q&&!out.some(e=>e.k===c.k));if(!L.length)L=P.filter(c=>!out.some(e=>e.k===c.k));/* 还没有的牌，机会多一点 */const w=L.map(c=>S.cs[c.k]?1:1.6);let z=R()*w.reduce((a,b)=>a+b,0),j=0;while(j<L.length-1&&(z-=w[j])>0)j++;const c=L[j],[a,d]=AM[c.q],n=Math.max(1,Math.round((a+R()*(d-a))*(c.q<2?X.a:c.q===2?Math.max(1,X.a*.7):1)));out.push({k:c.k,n})}out.sort((a,b)=>CK[a.k].q-CK[b.k].q);return out.map(e=>({...give(S,e.k,e.n)}))}
/* 赢了给箱子；位子满了就直接给几张牌 */
export function addBox(S,b){if(S.chs.length>=SLOT)return null;const c={k:b,t:Date.now(),w:BOX[b].w};S.chs.push(c);return c}
export const nextBox=S=>CYC[S.cw%CYC.length];
export const left=c=>Math.max(0,c.t+BOX[c.k].m*6e4-Date.now()),ready=c=>c.w<=0||left(c)<=0;
/* 已经给了、还没敲开的箱子：先记在存档里，牌拿到手才划掉，中途关掉页面也不会不见 */
export const owe=(S,k,t)=>{S.obx.push(t?{k,t}:{k})},paid=(S,k)=>{const i=S.obx.findIndex(o=>o.k===k);if(i>=0)S.obx.splice(i,1)};
export const free=S=>S.fd!==day(),takeFree=S=>{S.fd=day()};
export const TWN=8,tower=S=>{const d=day();if(S.td.d!==d)S.td={d,n:0};return S.td};
/* ---------- 奖杯 ---------- */
export function gain(S,win,df,pvp){const D=pvp?PVP:DF[df];if(win){/* 简单的打太久，奖杯会越来越少 */const cap=[700,1500,2800,9999][df]??9999,k=pvp?1:Math.max(.2,Math.min(1,1.35-S.tp/cap));const n=Math.max(3,Math.round(D.up*k));S.tp+=n;S.tb=Math.max(S.tb,S.tp);return n}const f=AR[arOf(S.tb)].tp,n=Math.min(Math.max(0,S.tp-f),D.dn);S.tp-=n;return-n}
export const road=S=>({can:ROAD.filter((r,i)=>i>=S.rd&&S.tb>=r[0]).length,nx:ROAD.find(r=>S.tb<r[0])||null});
export function claim(S){const r=ROAD[S.rd];if(!r||S.tb<r[0])return null;S.rd++;const q=r[1];if(q.c)return{...give(S,q.c,q.n),t:'c'};if(q.o){S.bank+=q.o;return{t:'o',n:q.o}}return{t:'b',b:q.b}}
