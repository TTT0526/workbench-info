/* 商业版共用底层：独立存档、七个游戏共用一个橘子钱包、升级解锁。
   每个页面最先载入它，游戏本身照旧用 localStorage，不用知道自己在 App 里。 */
(()=>{
const PX='app:',SV=['gpsave','gstall1','gzombie1','gball1','gidle1','gchess1','ggate1'],MT=['gm','gsm','gbm','gcm','gqm','ggm'];
let raw;try{raw=window.localStorage;raw.getItem('x')}catch(e){const m={};raw={getItem:k=>k in m?m[k]:null,setItem(k,v){m[k]=''+v},removeItem(k){delete m[k]}}}
const J=x=>{try{return JSON.parse(x)}catch(e){return null}},R={get:k=>raw.getItem(PX+k),set:(k,v)=>raw.setItem(PX+k,v),del:k=>raw.removeItem(PX+k)};
const hub=()=>J(R.get('ahub'))||{w:0},put=h=>R.set('ahub',JSON.stringify(h)),edit=f=>{const h=hub();f(h);put(h);return h};
const fix=k=>MT.includes(k)?'mute':k;
const get=k=>{k=fix(k);const v=R.get(k);if(!SV.includes(k))return v;const w=hub().w||0,o=J(v);if(!o)return w?JSON.stringify(k==='gpsave'?{bank:w,own:[0],hat:0,ms:[],lv:{}}:{bank:w}):null;o.bank=w;return JSON.stringify(o)};
const set=(k,v)=>{k=fix(k);v=''+v;if(SV.includes(k)){const o=J(v);if(o){const w=Math.max(0,Math.round(+o.bank||0));edit(h=>{h.w=w});o.bank=0;v=JSON.stringify(o)}}R.set(k,v)};
const api={getItem:k=>get(''+k),setItem:(k,v)=>set(''+k,v),removeItem:k=>R.del(fix(''+k))};
try{Object.defineProperty(window,'localStorage',{configurable:true,value:new Proxy({},{get:(t,k)=>typeof k!=='string'?undefined:k in api?api[k]:get(k)??undefined,set:(t,k,v)=>(set(k,v),true),deleteProperty:(t,k)=>(R.del(fix(k)),true),has:(t,k)=>k in api||get(k)!=null})})}catch(e){}
/* 从浏览器的「上一页」回来时，页面还是旧的，重新读一次钱包 */
addEventListener('pageshow',e=>{if(e.persisted)location.reload()});

/* 七个游戏，一开始全部能玩。ms=进度的五个目标，v=现在到哪，t=怎么写 */
const GS=[
 {k:'run',d:'gary',n:'街头快跑',s:'躲开满街的水果，看你能跑多远',sv:'gpsave',c:'#f0842a',ms:[2000,8000,20000,50000,100000],v:s=>s.bs||0,t:n=>n.toLocaleString('en-US')+' 分'},
 {k:'stall',d:'gary-stall',n:'汉堡小摊',s:'照着单子叠汉堡，别让客人等太久',sv:'gstall1',c:'#d9443a',ms:[3,7,14,25,40],v:s=>s.day>1?s.day:0,t:n=>'第 '+n+' 天'},
 {k:'zombie',d:'gary-zombie',n:'大战僵尸',s:'丢橘子撑到天亮，打倒僵尸王',sv:'gzombie1',c:'#4a6a8a',ms:[3,6,10,15,20],v:s=>s.n>1?s.n:0,t:n=>'第 '+n+' 夜'},
 {k:'ball',d:'gary-ball',n:'滚大球',s:'见什么粘什么，把整座城卷走',sv:'gball1',c:'#3f8fd9',ms:[3,8,20,45,80],v:s=>Math.floor((s.best||0)*10)/10,t:n=>n+' 米大'},
 {k:'cards',d:'gary-cards',n:'合成牌',s:'两张一样的牌，合成更强的',sv:'gidle1',c:'#c8508a',ms:[5,10,16,24,40],v:s=>s.best||0,t:n=>'第 '+n+' 层'},
 {k:'chess',d:'gary-chess',n:'自走棋',s:'八个人一起下，活到最后的赢',sv:'gchess1',c:'#7a5fd0',ms:[100,300,700,1200,2000],v:s=>s.cups||0,t:n=>n.toLocaleString('en-US')+' 段位分'},
 {k:'gate',d:'gary-gate',n:'死守城门',s:'Gary 骑士带兵，挡住亡灵大军',sv:'ggate1',c:'#9a2f22',ms:[2,4,6,8,10],v:s=>s.lv||0,t:n=>'守住 '+n+' 关'}],PAY=[200,300,500,900,1500];
const prog=g=>{const v=g.v(J(R.get(g.sv))||{}),n=g.ms.filter(x=>v>=x).length;return{v,n,go:g.ms[n]}};
/* 每个游戏自己的进度到了目标，就送橘子（只送一次） */
const claim=()=>{const out=[];edit(h=>{h.mg=h.mg||{};for(const g of GS){const n=prog(g).n;for(let i=h.mg[g.k]||0;i<n;i++){h.w=(h.w||0)+PAY[i];out.push({g:g.n,t:g.t(g.ms[i]),o:PAY[i]})}h.mg[g.k]=Math.max(n,h.mg[g.k]||0)}});return out};
const SHOP=3,me=GS.find(g=>location.pathname.includes('/'+g.d+'/'));
/* 第一次玩完一个游戏，经验多给一点，鼓励大家每个都试 */
function xp(n,rn){if(!rn||!me)return n;const h=hub();h.gf=h.gf||{};if(!h.gf[me.k]){h.gf[me.k]=1;put(h);return Math.max(n,130)}return n}
const dot=()=>{const a=document.querySelector('.aHome');if(a)a.classList.add('dot')};
function toast(h,ms=3200){let e=document.getElementById('aToast');if(!e){e=document.createElement('div');e.id='aToast';document.body.appendChild(e);void e.offsetWidth}e.innerHTML=h;e.classList.add('on');clearTimeout(toast.t);toast.t=setTimeout(()=>e.classList.remove('on'),ms)}
/* 离开画面：橘色圆圈收起来，再去下一个地方 */
function go(u){let e=document.getElementById('aGo');if(!e){e=document.createElement('div');e.id='aGo';document.body.appendChild(e)}e.className='';void e.offsetWidth;e.className='on';setTimeout(()=>location.href=u,430)}
window.APP={raw:R,hub,put,edit,GS,SHOP,me,xp,toast,go,first:new URLSearchParams(location.search).has('new'),
 prog,claim,up(a,b){if(b>=SHOP&&a<SHOP){dot();return['<b>🛍️ 商店开门了！</b>回街上看看，有见面礼']}return[]},
 gate(w){if(!window.HOW)return;HOW.xp(w)}};

if(!me)return;
/* ---------- 游戏里面：统一的首页排版 ---------- */
document.documentElement.classList.add('inapp');document.documentElement.dataset.g=me.k;
function tidy(){const w=document.querySelector('.hwr');if(w){w.querySelector('.h').textContent='怎么玩';const m=w.querySelector('.m');if(m)m.textContent='更多玩法';const q=document.getElementById('hq');if(me.k==='run'&&q)w.after(q)}}
function dress(){
 const nav=document.querySelector('nav.gms');
 const h=document.createElement('a');h.className='aHome';h.href='../';h.setAttribute('aria-label','回街上');h.innerHTML='<svg viewBox="0 0 24 24"><path d="M4 11.500 12 4.500l8 7"/><path d="M6.500 10v9.500h11V10"/><path d="M10 19.500V14h4v5.500"/></svg><span>街上</span>';h.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();go('../')});
 if(nav){nav.innerHTML='';nav.appendChild(h)}else{const t=document.getElementById('title');if(t)t.appendChild(h)}
 if(me.k==='run'){const q=document.getElementById('hq'),E=document.querySelector('.ent');for(const p of['acs','msp'])q.appendChild(E.querySelector(`[data-p="${p}"]`));const w_=E.querySelector('[data-p="how"]');if(w_)w_.remove();const ic={evp:'<path d="M4 10h16v10H4zM3 7h18v3.500H3zM12 7v13"/><path d="M12 7C9 7 7.500 5.800 7.500 4.500S10.500 2.800 12 7c1.500-4.200 4.500-3.800 4.500-2.500S15 7 12 7"/>',skp:'<path d="M13.500 2.500 5 13.500h6l-1.500 8 9-11.500h-6z"/>'},nm={evp:'活动',skp:'技能'};for(const p in ic){const b=q.querySelector(`[data-p="${p}"]`);b.innerHTML=`<svg viewBox="0 0 24 24">${ic[p]}</svg><small>${nm[p]}</small>`}const L=document.getElementById('lbb');L.innerHTML='<svg viewBox="0 0 24 24"><path d="M3.500 20.500v-7H9v7M9 20.500V8h6v12.500M15 20.500V11.500h5.500v9M2.500 20.500h19"/></svg><small>排行</small>';q.appendChild(L)}
 const P={up:'<path d="M12 20V5M5.500 11.500 12 5l6.500 6.500"/>',rk:'<path d="M3.500 20.500v-7H9v7M9 20.500V8h6v12.500M15 20.500V11.500h5.500v9M2.500 20.500h19"/>',bk:'<path d="M12 6.500C10 5 7 4.500 3.500 5v13.500C7 18 10 18.500 12 20c2-1.500 5-2 8.500-1.500V5C17 4.500 14 5 12 6.500zM12 6.500V20"/>',ch:'<circle cx="12" cy="7.500" r="3.800"/><path d="M4.500 20.500c.6-4.400 3.400-6.700 7.500-6.700s6.900 2.300 7.500 6.700"/>',sk:'<path d="M8 3.500 3 7l2.200 3.800L7.500 9.500V21h9V9.500l2.300 1.300L21 7l-5-3.500c-.8 1.700-2.200 2.500-4 2.500S8.800 5.200 8 3.500z"/>',ba:'<circle cx="12" cy="12" r="8.500"/><path d="M4 9.500c5 2.500 11 2.500 16 0M9 4c-2 5-2 11 0 16"/>'},T={'升级':'up','属性':'up','排行':'rk','图鉴':'bk','角色':'ch','造型':'sk','球':'ba'};
 for(const b of document.querySelectorAll('#row button,#trow button'))for(const w in T)if(b.textContent.trim().endsWith(w)){b.innerHTML=`<svg viewBox="0 0 24 24">${P[T[w]]}</svg><span>${w}</span>`;break}
 tidy()}
document.readyState==='loading'?document.addEventListener('DOMContentLoaded',dress):dress();
APP.tidy=tidy;
/* 开场故事看完直接进教学，不用再按一次 */
if(APP.first&&me.k!=='run')history.replaceState(null,'','./');
if(APP.first&&me.k==='gate'){let n=0;const t=setInterval(()=>{const b=document.getElementById('go');if(++n>300)return clearInterval(t);if(window.G&&b){clearInterval(t);setTimeout(()=>{if(!G.S.tut)b.click()},700)}},100)}
if(APP.first&&me.k==='run'){history.replaceState(null,'','./');let n=0;const t=setInterval(()=>{const b=document.getElementById('go');if(++n>400)return clearInterval(t);if(window.GLB&&b&&!b.disabled){clearInterval(t);setTimeout(()=>b.click(),350)}},100)}
})();
