/* 商业版共用底层：独立存档、十个游戏共用一个橘子钱包、升级解锁。
   每个页面最先载入它，游戏本身照旧用 localStorage，不用知道自己在 App 里。 */
(()=>{
const PX='app:',SV=['gparty1','gpsave','gstall1','gzombie1','gball1','gidle1','gchess1','ggate1','gtop1','gsea1','gfruit1'],MT=['gm','gsm','gbm','gcm','gqm','ggm'];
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

/* 十个游戏，一开始全部能玩。ms=进度的五个目标，v=现在到哪，t=怎么写 */
/* 橘子海大冒险先收起来（剧情类以后再说）：首页看不到，存档照样留着。要放回来，把它加进 GS 就好 */
const SEA0={k:'sea',d:'gary-sea',n:'橘子海大冒险',s:'黄金大橘子被抢走了！Gary 推出小船，出海去要回来',sv:'gsea1',c:'#1f86d8',ms:[4,13,22,37,53],v:s=>s.q||0,t:n=>'故事第 '+n+' 段'};
const GS=[
 {k:'party',ru:'大赛分',d:'gary-party',n:'互坑大闯关',s:'五十个人一起比，每一轮玩的都不一样，最后只有一个冠军',sv:'gparty1',c:'#f0641e',ms:[1,3,10,30,80],v:s=>s.cr||0,t:n=>'拿 '+n+' 次冠军'},
 {k:'run',d:'gary',n:'街头快跑',rk:[['run','经典跑酷','分'],['chase','高尔夫球追车','分']],s:'Gary 只想走路回家，满街的水果却活了过来',sv:'gpsave',c:'#f0842a',ms:[5000,17000,52000,155000,420000],v:s=>s.bs||0,t:n=>n.toLocaleString('en-US')+' 分'},
 {k:'fruit',ru:'关',d:'gary-fruit',n:'果园消消乐',s:'全街的人挤在一起动不了，三个一样的排一排，就能送他们回家',sv:'gfruit1',c:'#3f9a3a',ms:[10,40,100,180,300],v:s=>s.lv>1?s.lv-1:0,t:n=>'过了 '+n+' 关'},
 {k:'stall',ru:'金币',d:'gary-stall',n:'汉堡小摊',s:'整条街的人都来排队，厨师却只有 Gary 一个',sv:'gstall1',c:'#d9443a',ms:[6,24,55,85,115],v:s=>Object.values(s.st||{}).reduce((a,b)=>a+(+b||0),0),t:n=>'开店拿到 '+n+' 颗星'},
 {k:'zombie',d:'gary-zombie',n:'大战僵尸',s:'天一黑，邻居全变成僵尸。守住基地，趁空档去找武器，撑到天亮',sv:'gzombie1',c:'#4a6a8a',ms:[2,6,11,16,21],v:s=>Object.keys(s.zs||{}).length,t:n=>'守住 '+n+' 个地方'},
 {k:'ball',ru:'米',rd:100,d:'gary-ball',n:'滚大球',s:'Gary 捡到一颗会粘东西的橘子，越滚越停不下来',sv:'gball1',c:'#3f8fd9',ms:[12,25,40,55,75],v:s=>Math.floor((s.best||0)*10)/10,t:n=>n+' 米大'},
 {k:'cards',ru:'奖杯',d:'gary-cards',n:'大乱斗',s:'丢一张牌，跳出一个人。先拆掉他的塔；倒下的人还会从看台冲回来',sv:'gidle1',c:'#c8508a',ms:[100,350,900,1650,2600],v:s=>s.tb||0,t:n=>n.toLocaleString('en-US')+' 奖杯'},
 {k:'chess',ru:'段位分',d:'gary-chess',n:'自走棋',s:'买角色、凑队伍、摆阵。八个人里，只有一个能抱走金杯',sv:'gchess1',c:'#7a5fd0',ms:[150,450,1000,1800,3000],v:s=>s.cups||0,t:n=>n.toLocaleString('en-US')+' 段位分'},
 {k:'gate',rk:[['gate','守关星星','颗'],['gateend','无尽守城','波'],['gateday','今天的挑战','分']],d:'gary-gate',n:'死守城门',s:'城门会讲话，也会痛。亡灵大军来了，帮它撑住',sv:'ggate1',c:'#9a2f22',ms:[5,14,25,38,50],v:s=>s.lv||0,t:n=>'守住 '+n+' 关'},
 {k:'top',d:'gary-top',rk:[['top','总分','分'],['topinf','守擂台','个']],n:'陀螺大战',s:'亲手拼一颗陀螺，丢进场子里，看谁转到最后',sv:'gtop1',c:'#7a3fd0',ms:[3,8,15,22,30],v:s=>s.best||0,t:n=>'打赢 '+n+' 关'}],PAY=[40,80,150,250,400];
const prog=g=>{const v=g.v(J(R.get(g.sv))||{}),n=g.ms.filter(x=>v>=x).length;return{v,n,go:g.ms[n]}};
/* 每个游戏自己的进度到了目标，就送橘子（只送一次） */
const claim=()=>{const out=[];edit(h=>{h.mg=h.mg||{};for(const g of GS){const n=prog(g).n;for(let i=h.mg[g.k]||0;i<n;i++){h.w=(h.w||0)+PAY[i];out.push({g:g.n,t:g.t(g.ms[i]),o:PAY[i]})}h.mg[g.k]=Math.max(n,h.mg[g.k]||0)}});return out};
/* ---------- 今天的任务 ----------
   每天五个，五个不同的游戏：互坑大闯关一个、常玩的两个、别的两个。目标跟着星星变难。
   m=一局里最好的，s=今天加起来；大冒险直接看存档比早上多了多少 */
const TPOOL=[
 {id:'par1',k:'party',s:'r',n:q=>3+q,t:n=>`闯过 ${n} 轮`,o:110},{id:'par2',k:'party',s:'f',n:()=>1,t:()=>'打进决赛一次',o:130},{id:'par3',k:'party',s:'k',n:()=>3,t:n=>`把 ${n} 个人坑下去`,o:110},
 {id:'sea1',k:'sea',sv:'kills',n:q=>12+q*4,t:n=>`打倒 ${n} 只怪`,o:100},{id:'sea2',k:'sea',sv:'fb',n:()=>3,t:n=>`钓到 ${n} 条鱼`,o:160,if:s=>s.lv>=6},{id:'sea3',k:'sea',sv:'q',n:()=>1,t:()=>'完成一段故事',o:200,if:s=>(s.q||0)<45},
 {id:'run1',k:'run',m:'d',n:q=>600+q*300,t:n=>`一局跑 ${n} 米`,o:90},{id:'run3',k:'run',m:'cs',n:q=>[1500,3000,6000,10000,16000,25000][q],t:n=>`高尔夫球追车拿 ${n.toLocaleString('en-US')} 分`,o:110},{id:'run2',k:'run',m:'o',n:q=>50+q*25,t:n=>`一局捡 ${n} 颗橘子`,o:90},
 {id:'fru1',k:'fruit',s:'w',n:()=>2,t:n=>`过 ${n} 关`,o:80},{id:'fru2',k:'fruit',s:'c',n:()=>150,t:n=>`送 ${n} 个人回家`,o:80},
 {id:'sta1',k:'stall',s:'w',n:()=>2,t:n=>`开店 ${n} 天，都有星星`,o:100},{id:'sta2',k:'stall',m:'st',n:()=>2,t:n=>`一天拿到 ${n} 颗星`,o:90},
 {id:'zom1',k:'zombie',s:'k',n:q=>200+q*80,t:n=>`打倒 ${n} 只僵尸`,o:100},{id:'zom2',k:'zombie',s:'w',n:()=>1,t:()=>'撑到天亮一次',o:120},{id:'zom3',k:'zombie',s:'b',n:()=>4,t:n=>`打开 ${n} 个宝箱`,o:100},
 {id:'bal1',k:'ball',m:'z',n:q=>[6,12,22,32,42,50][q],t:n=>`滚到 ${n} 米大`,o:100},{id:'bal2',k:'ball',s:'f',n:()=>1,t:()=>'一局拿到前两名',o:100},
 {id:'car1',k:'cards',s:'w',n:()=>2,t:n=>`打赢 ${n} 场`,o:100},{id:'car2',k:'cards',s:'tw',n:()=>4,t:n=>`拆掉 ${n} 座塔`,o:90},{id:'che1',k:'chess',s:'f',n:()=>1,t:()=>'一局进前四名',o:130},
 {id:'gat1',k:'gate',s:'w',n:()=>1,t:()=>'守住城门一次',o:110},{id:'gat2',k:'gate',s:'v',n:()=>10,t:n=>`挡下 ${n} 波敌人`,o:100},
 {id:'top1',k:'top',s:'w',n:()=>2,t:n=>`陀螺打赢 ${n} 场`,o:100}];
const today=()=>{const d=new Date;return d.getFullYear()*1e4+(d.getMonth()+1)*100+d.getDate()},seaS=()=>J(R.get('gsea1'))||{};
const fresh=h=>{const d=today();if(h.dt&&h.dt.d===d)return 0;let x=d*7919%2147483647||1;const rnd=()=>(x=x*48271%2147483647)/2147483647,mix=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(rnd()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a},ks=GS.map(g=>g.k),gf=h.gf||{},a=mix(ks.filter(k=>k!=='party'&&gf[k])),b=mix(ks.filter(k=>k!=='party'&&!gf[k])),S=seaS(),pick=['party',...a.slice(0,2),...b.slice(0,2),...a.slice(2),...b.slice(2)].slice(0,5);
 h.dt={d,v:{},c:{},b:{kills:S.kills||0,fb:S.fb||0,q:S.q||0},l:pick.map(k=>{const l=TPOOL.filter(t=>t.k===k&&(!t.if||t.if(S))),t=l[Math.floor(rnd()*l.length)];return[t.id,t.n(Math.min(5,prog(GS.find(g=>g.k===k)).n))]})};return 1};
const tkVal=(h,t)=>t.sv?Math.max(0,(seaS()[t.sv]||0)-(h.dt.b[t.sv]||0)):h.dt.v[t.k+'.'+(t.m||t.s)]||0;
const tasks=()=>{const h=hub();if(fresh(h))put(h);return h.dt.l.map(([id,n])=>{const t=TPOOL.find(t=>t.id===id&&GS.some(g=>g.k===t.k));return t&&{id,k:t.k,n,t:t.t(n),o:Math.round(t.o*.32/5)*5,v:tkVal(h,t),c:h.dt.c[id]}}).filter(Boolean)};
/* 游戏每一局结束报一次：M 是这一局的成绩，A 是要加起来的 */
const told={};const tell=()=>{for(const t of tasks())if(me&&t.k===me.k&&t.v>=t.n&&!t.c&&!hub().dt.t?.[t.id]&&!told[t.id]){told[t.id]=1;edit(h=>{(h.dt.t=h.dt.t||{})[t.id]=1});dot();setTimeout(()=>toast(`✅ 任务做好了：<b>${t.t}</b><br>回岛上的「任务」领 ${t.o} 🍊`,3600),1600)}};
function did(M,A){try{if(!me)return;edit(h=>{fresh(h);const v=h.dt.v;for(const k in M||{})if(M[k]>(v[me.k+'.'+k]||0))v[me.k+'.'+k]=Math.floor(M[k]);for(const k in A||{})if(A[k]>0)v[me.k+'.'+k]=(v[me.k+'.'+k]||0)+Math.floor(A[k])});tell()}catch(e){}}
/* 领奖：橘子由页面加，这里记下来，顺便给一点经验 */
const take=id=>{const t=tasks().find(t=>t.id===id);if(!t||t.c||t.v<t.n)return 0;edit(h=>{h.dt.c[id]=1;h.tkn=(h.tkn||0)+1});const k=GS.find(g=>g.k===t.k).sv,o=J(R.get(k));if(o){o.glx=(+o.glx||0)+40;R.set(k,JSON.stringify(o))}return Math.round(t.o*.32/5)*5};
const SHOP=3,me=[...GS,SEA0].find(g=>location.pathname.includes('/'+g.d+'/'));
/* 打完一局：先看总结，主按钮是回首页；要不要再来，玩家自己按。中途的「下一段」和联机房间不动 */
if(me&&!['top','party','run','sea'].includes(me.k))addEventListener('DOMContentLoaded',()=>{const r=document.getElementById('res');if(!r)return;const fix=()=>{const h=r.querySelector('#rh,#rhome,[data-a="home"],button.hm:not(.n1)'),p=r.querySelector('#rn,#rnext,[data-a="go"],button.n1');if(!h||!p)return;const skip=/下一段|继续|回房间|一起|等他/.test(p.textContent),on=h.classList.contains('aPri');if(skip){if(on){h.classList.remove('aPri');p.classList.remove('aSec');h.parentNode.append(h)}return}if(on&&h.nextElementSibling===p)return;p.before(h);h.classList.add('aPri');p.classList.add('aSec');/* 守城门有自己的按钮样子：按钮已经绑好了，这里只把样子对调 */if(document.documentElement.dataset.g==='gate'&&p.classList.contains('go')){h.classList.remove('hm');h.classList.add('go');p.classList.remove('go');p.classList.add('hm')}};new MutationObserver(fix).observe(r,{childList:true,subtree:true,characterData:true,attributes:true,attributeFilter:['hidden']});fix()});

/* 第一次玩完一个游戏，经验多给一点，鼓励大家每个都试 */
function xp(n,rn){if(!rn||!me)return n;const h=hub();h.gf=h.gf||{};if(!h.gf[me.k]){h.gf[me.k]=1;put(h);return Math.max(n,130)}return n}
const dot=()=>{const a=document.querySelector('.aHome');if(a)a.classList.add('dot')};
function toast(h,ms=3200){let e=document.getElementById('aToast');if(!e){e=document.createElement('div');e.id='aToast';document.body.appendChild(e);void e.offsetWidth}e.innerHTML=h;e.classList.add('on');clearTimeout(toast.t);toast.t=setTimeout(()=>e.classList.remove('on'),ms)}
/* 离开画面：橘色圆圈收起来，再去下一个地方 */
function go(u){let e=document.getElementById('aGo');if(!e){e=document.createElement('div');e.id='aGo';document.body.appendChild(e)}e.className='';void e.offsetWidth;e.className='on';setTimeout(()=>location.href=u,430)}
/* 安卓版：真钱商品先收起来，等接好 Google 付款再开；分享和返回键交给手机 */
/* 根据屏幕刷新间隔限帧。已经错过的刷新也计入等待时间。 */
{
 const lowPower = !!hub().lp;
 const touch = matchMedia('(pointer:coarse)').matches;
 const cap = lowPower ? 1.25 : touch ? 1.7 : 2;
 if (window.devicePixelRatio > cap) {
   try { Object.defineProperty(window, 'devicePixelRatio', {configurable:true, get:()=>cap}); } catch (_) {}
 }

 const requestNative = window.requestAnimationFrame.bind(window);
 const cancelNative = window.cancelAnimationFrame.bind(window);
 const pending = new Map();
 let nextId = 0, scheduled = null, lastTick = null, lastDraw = null, interval = 16.7;

 function schedule() {
   if (scheduled === null && pending.size) scheduled = requestNative(tick);
 }

 function tick(time) {
   scheduled = null;
   const elapsed = time - lastTick;
   if (lastTick !== null && elapsed > 3 && elapsed < 60) {
     interval += (elapsed - interval) * (elapsed < interval ? 0.2 : 0.012);
   }
   lastTick = time;
   const stride = lowPower ? Math.max(1, Math.round(33.3 / interval))
                          : interval > 10 ? 1 : Math.max(1, Math.round(16.7 / interval));
   if (stride > 1 && lastDraw !== null && time - lastDraw < (stride - 0.5) * interval) {
     schedule();
     return;
   }
   lastDraw = time;
   // 回调中新增的请求留给下一帧；同一帧内仍可取消后面的回调。
   const batch = Array.from(pending.keys());
   for (const id of batch) {
     const callback = pending.get(id);
     if (!callback) continue;
     pending.delete(id);
     try { callback(time); } catch (error) { setTimeout(()=>{ throw error; }); }
   }
   schedule();
 }

 window.requestAnimationFrame = callback => {
   const id = ++nextId;
   pending.set(id, callback);
   schedule();
   return id;
 };
 window.cancelAnimationFrame = id => {
   pending.delete(id);
   if (!pending.size && scheduled !== null) {
     cancelNative(scheduled);
     scheduled = null;
   }
 };
}
const NAT=!!window.GApp;/* 手机 App 的文件都在包里：不装离线缓存，以前装过的也清掉，不然会混进网站的旧文件 */if(NAT&&'serviceWorker' in navigator)try{navigator.serviceWorker.register=()=>new Promise(()=>{});navigator.serviceWorker.getRegistrations().then(l=>l.forEach(r=>r.unregister())).catch(()=>{});window.caches&&caches.keys().then(l=>l.forEach(k=>caches.delete(k))).catch(()=>{})}catch(e){}if(NAT){const sh=async d=>{let b='';if(d.files&&d.files[0])b=await new Promise((r,j)=>{const f=new FileReader();f.onload=()=>r(String(f.result).split(',')[1]);f.onerror=j;f.readAsDataURL(d.files[0])});GApp.share([d.text,d.url].filter(Boolean).join('\n'),b)};navigator.share=sh;navigator.canShare=()=>true}
let bkT=0;window.BACK=()=>{const v=e=>e&&!e.hidden&&e.getClientRects().length,X=[...document.querySelectorAll('#rl .rX,#ga .gaX,#ga .gaG,.ov .x,.rmv .x,.pg [data-a=x],.pg .rb')].filter(v);if(X.length){X[X.length-1].click();return 1}if(!me)return 0;if(Date.now()-bkT<2500){go('../');return 1}bkT=Date.now();toast('再按一次，回到岛上');return 1};
/* 声音能不能自己响：App 可以；网页要玩家碰过屏幕，先偷偷问一下浏览器 */
const snd=f=>{const go=()=>{try{f()}catch(e){}};if(NAT)return setTimeout(go,60);try{const a=new(window.AudioContext||webkitAudioContext)();setTimeout(()=>{const ok=a.state==='running';a.close();if(ok)go()},200)}catch(e){}};
/* ---------- 加载画面：每个游戏一进来先看到封面、故事和进度条，准备好了才拉开 ---------- */
const TIP=['Gary 只是想出门走走。','老奶奶织的护盾，挡得住一辆车。','Dave 说橘子都是他的。没有人信。','小猫很急，但是小费很大方。','僵尸也喜欢吃橘子，只是接不住。','按住任何东西一会儿，可以看详细说明。','手机发热的话，设定里有省电模式。'],tipR=()=>TIP[Math.floor(Math.random()*TIP.length)];
const ldH=(pic,t,s)=>`<div class="lb" style="background-image:url(${pic})"></div><div class="lp" style="background-image:url(${pic})"></div><div class="lt"><h2>${t}</h2><p>${s}</p><u><i></i></u><small>${tipR()}</small></div>`;
if(me&&!/[?&]nold/.test(location.search)){const e=document.createElement('div');e.id='ldr';e.style.setProperty('--c',me.c);e.innerHTML=ldH('../k-'+me.k+'.jpg',me.n,me.s);document.documentElement.appendChild(e);const b=e.querySelector('i');let v=6,n=0;const iv=setInterval(()=>{n++;const q=i=>document.getElementById(i),sp=q('splash'),go=q('go'),er=q('err'),w=sp&&sp.querySelector('u i'),bad=er&&!er.hidden,rd=bad||document.readyState!=='loading'&&(sp?sp.classList.contains('off')||sp.hidden:go&&!go.disabled)||document.readyState==='complete'&&!sp&&!go;v=Math.max(v+(94-v)*.02,w?Math.min(94,parseFloat(w.style.width)||0):0);b.style.width=v+'%';if(bad||rd&&n>12||n>300){clearInterval(iv);b.style.width='100%';setTimeout(()=>{e.classList.add('off');setTimeout(()=>e.remove(),500)},bad?0:180)}},80)}
if(me&&me.k==='sea')setInterval(()=>{if(!document.hidden)try{tell()}catch(e){}},9000);
/* 得到新东西：整个画面亮起来，隆重亮相。o={n 名字,t 小标题,img 图,e 表情,r 稀有度 0~4,d 一句说明}。点一下收起来 */
const RVC=['#8a93a0','#2f86e0','#9a4fe0','#f08a1a','#e8386a'],RVN=['普通','稀有','史诗','传说','神话'];let rvA=null;
function reveal(o){const r=Math.max(0,Math.min(4,Math.round(o.r??1))),c=o.c||RVC[r];document.getElementById('aRv')?.remove();const e=document.createElement('div');e.id='aRv';e.className='r'+r;e.style.setProperty('--c',c);
 e.innerHTML=`<i class="ray"></i><i class="gl"></i>${[...Array(18+r*6)].map((_,i)=>`<s style="--a:${(i*47)%360}deg;--d:${90+(i*37)%150}px;--t:${(i%7)*.07}s;background:${i%3?c:'#fff'}"></s>`).join('')}<div class="it">${o.img?`<img alt="" src="${o.img}">`:`<span>${o.e||'🎁'}</span>`}</div><small>✨ ${o.t||'得到新东西'} ✨</small><b>${o.n||''}</b>${o.r==null?'':`<em>${RVN[r]}</em>`}${o.d?`<p>${o.d}</p>`:''}<u>点一下继续</u>`;
 (document.getElementById('app')||document.body).append(e);const t0=Date.now();e.addEventListener('pointerdown',ev=>{ev.stopPropagation();if(Date.now()-t0>650)e.remove()});setTimeout(()=>e.classList.add('on'),30);
 try{rvA=rvA||new(window.AudioContext||webkitAudioContext)();if(rvA.state==='suspended')rvA.resume();if(localStorage.getItem('mute')!=='1'){const t=rvA.currentTime;[523,659,784,1047,1319,1568].slice(0,3+r).forEach((f,i)=>{const q=rvA.createOscillator(),g=rvA.createGain();q.type='triangle';q.frequency.value=f;g.gain.setValueAtTime(.0001,t+i*.09);g.gain.exponentialRampToValueAtTime(.13,t+i*.09+.02);g.gain.exponentialRampToValueAtTime(.0001,t+i*.09+.5);q.connect(g).connect(rvA.destination);q.start(t+i*.09);q.stop(t+i*.09+.55)})}}catch(_){}
 try{navigator.vibrate&&navigator.vibrate(r>=3?[30,40,60]:30)}catch(_){}}
window.APP={reveal,did,tasks,take,snd,ldH,NAT,PAY,raw:R,hub,put,edit,GS,SHOP,me,xp,toast,go,first:new URLSearchParams(location.search).has('new'),
 prog,claim,up(){return[]},
 gate(w){if(!window.HOW)return;HOW.xp(w)}};

/* ---------- 图标：把文字里的表情符号换成自己做的 3D 图标 ---------- */
const UIB=me?'../ui/':'ui/',EM={'🍎':0,'⭐':'star','🌟':'star','🔥':'fire','🎁':'gift','👑':'crown','🛡':'shield','🏠':'house','🧊':'snow','❄':'snow','🔊':'mute0','🔇':'mute1','⚡':'bolt','❤':'heart','🏆':'trophy','⚔':'swords','♾':'inf','🧲':'magnet','💡':'bulb','🔒':'lock','📖':'book','💀':'skull','❓':'ask','🛒':'cart','🛍':'cart','💎':'gem','💣':'bomb','🪙':'coin','📦':'crate','📢':'horn','📣':'horn','🎯':'target','✅':'check','⏰':'clock','⏱':'clock','⏳':'clock','🍳':'zw_pan','🧶':'zw_yarn','🍅':'zw_tom','🦢':'zw_gse','🌶':'zw_chi','🩴':'zw_slip','🐟':'zw_fish','🧤':'zw_glv','🥛':'zw_milk','👟':'zw_shoe','🍔':'zw_brg','🍀':'zw_clo','🔍':'zw_len','🫧':'zw_bub','🍌':'zw_ban','🎳':'zw_bow','🌪':'zw_fan','🐝':'zw_bee','🔦':'zw_lsr','🍭':'zw_cdy','🔋':'zw_bat','🌵':'zw_cac'};
const RX=/(🍊|🍳|🧶|🍅|🦢|🌶|🩴|🐟|🧤|🥛|👟|🍔|🍀|🔍|🫧|🍌|🎳|🌪|🐝|🔦|🍭|🔋|🌵|⭐|🌟|🔥|🎁|👑|🛡|🏠|🧊|❄|🔊|🔇|⚡|❤|🏆|⚔|♾|🧲|💡|🔒|📖|💀|❓|🛒|🛍|💎|💣|🪙|📦|📢|📣|🎯|✅|⏰|⏱|⏳)\uFE0F?/u,RG=new RegExp(RX.source,'gu');
const near=/[\d,.kKwW万）)＋+×x%]\s*$/,nxt=/^\s*[＋+×x]?\s*\d/;
function icon(n){const t=n.nodeValue;if(!RX.test(t))return;const p=n.parentNode;if(!p||/^(SCRIPT|STYLE|TEXTAREA|OPTION|TITLE)$/.test(p.nodeName)||p.closest&&p.closest('[data-noem],svg'))return;const f=document.createDocumentFragment();let i=0;for(const m of t.matchAll(RG)){const a=t.slice(i,m.index),b=t.slice(m.index+m[0].length);if(a)f.appendChild(document.createTextNode(a));const e=document.createElement('x-i');let k=EM[m[1]];if(m[1]==='🍊'){const pv=a||(n.previousSibling&&n.previousSibling.textContent)||'',nx=b||(n.nextSibling&&n.nextSibling.textContent)||'';k=near.test(a.trim()?a:pv)||nxt.test(b.trim()?b:nx)?'orange':'fruit'}e.className='em'+(k==='orange'?' or':'');e.style.backgroundImage=`url(${UIB}${k}.webp)`;f.appendChild(e);i=m.index+m[0].length}const r=t.slice(i);if(r)f.appendChild(document.createTextNode(r));p.replaceChild(f,n)}
function scan(r){if(r.nodeType===3)return icon(r);if(r.nodeType!==1||!RX.test(r.textContent))return;const w=document.createTreeWalker(r,4),L=[];while(w.nextNode())if(RX.test(w.currentNode.nodeValue))L.push(w.currentNode);L.forEach(icon)}
const emo=()=>{scan(document.body);new MutationObserver(l=>{for(const m of l)if(m.type==='characterData')icon(m.target);else m.addedNodes.forEach(scan)}).observe(document.body,{childList:true,subtree:true,characterData:true})};
document.readyState==='loading'?document.addEventListener('DOMContentLoaded',emo):emo();
if(!me)return;
/* ---------- 游戏里面：统一的首页排版 ---------- */
document.documentElement.classList.add('inapp');document.documentElement.dataset.g=me.k;
/* 首页只留几个键：开始、更多玩法、找朋友、底栏；「怎么玩」是右上的问号，其他收进「更多」 */
const D_=i=>document.getElementById(i);
function pop(id,t,el){const P=document.createElement('div');P.id=id;P.hidden=true;P.innerHTML=`<div><button class="x" aria-label="关掉">✕</button><h2>${t}</h2></div>`;P.firstElementChild.appendChild(el);document.body.appendChild(P);for(const v of['pointerdown','pointerup','pointermove','touchstart','touchend'])P.addEventListener(v,e=>e.stopPropagation());P.addEventListener('click',e=>{e.stopPropagation();if(e.target===P||e.target.closest('button'))P.hidden=true});return P}
function tidy(){const w=document.querySelector('.hwr'),go=D_('go');if(!go||D_('qB')||!w&&me.k!=='gate')return;
 const s=document.createElement('div');s.className='sub2';
 if(w){const m=w.querySelector('.m');if(m){m.textContent='更多玩法';s.appendChild(m)}}
 if(me.k==='gate'&&D_('md')){const m=document.createElement('button');m.className='m';m.textContent='更多玩法';const P=pop('mdP','更多玩法',D_('md'));m.onclick=()=>P.hidden=false;s.appendChild(m)}
 const b=D_('bnt')||D_('bco')||D_('bdu');if(b){if(b.id!=='bnt'){const x=document.createElement('button');x.className='rmbtn';x.id='bfrd';x.onclick=()=>b.click();b.style.display='none';s.appendChild(x);x.innerHTML='<b>'+(b.id==='bdu'&&D_('tpk')?'真人对战':'找朋友玩')+'</b>'}else{b.querySelector('b').textContent='找朋友玩';s.appendChild(b)}}
 if(s.children.length)(D_('bct')||go).after(s);
 const q=document.createElement('button');q.id='qB';q.className='sq';q.textContent='?';q.setAttribute('aria-label','怎么玩');q.onclick=e=>{e.stopPropagation();const h=w?w.querySelector('.h'):D_('bhp');if(h)h.click()};(D_('title')||D_('card').firstElementChild).appendChild(q);
 if(me.k==='run'){const E=document.querySelector('.ent'),h=D_('hq'),sc=E.querySelector('[data-p="scp"]');h.insertBefore(sc,h.firstChild);const P=pop('moP','更多',h),n=document.createElement('button');n.id='moB';n.innerHTML=`<svg viewBox="0 0 24 24" style="width:29px;height:29px;fill:#8e5324;stroke:none"><rect x="3" y="3" width="8" height="8" rx="2.5"/><rect x="13" y="3" width="8" height="8" rx="2.5"/><rect x="3" y="13" width="8" height="8" rx="2.5"/><rect x="13" y="13" width="8" height="8" rx="2.5"/></svg><small>更多</small>`;n.onclick=()=>P.hidden=false;E.appendChild(n);const d=()=>n.classList.toggle('dot',!!h.querySelector('.dot'));d();new MutationObserver(d).observe(h,{subtree:true,attributes:true,attributeFilter:['class']})}}
function dress(){
 const nav=document.querySelector('nav.gms');
 const h=document.createElement('a');h.className='aHome';h.href='../';h.setAttribute('aria-label','回岛上');h.innerHTML='<svg viewBox="0 0 24 24"><path d="M4 11.500 12 4.500l8 7"/><path d="M6.500 10v9.500h11V10"/><path d="M10 19.500V14h4v5.500"/></svg><span>街上</span>';h.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();go('../')});
 if(nav){nav.innerHTML='';nav.appendChild(h)}else{const t=document.getElementById('title');if(t)t.appendChild(h)}
 const IC=k=>`<x-i class="em" style="background-image:url(${UIB}${k}.webp)"></x-i>`;
 if(me.k==='run'){const q=document.getElementById('hq'),E=document.querySelector('.ent');for(const p of['acs','msp'])q.appendChild(E.querySelector(`[data-p="${p}"]`));const w_=E.querySelector('[data-p="how"]');if(w_)w_.remove();
  const set=(r,p,k,n)=>{const b=r.querySelector(`[data-p="${p}"]`);if(!b)return;const o=b.querySelector('svg'),sm=b.querySelector('small');if(o)o.outerHTML=IC(k);else if(n)b.innerHTML=IC(k);if(n&&!b.querySelector('small'))b.insertAdjacentHTML('beforeend',`<small>${n}</small>`)};
  set(q,'evp','day','活动');set(q,'skp','bolt','技能');for(const p of['evp','skp']){const b=q.querySelector(`[data-p="${p}"]`);b.innerHTML=IC(p==='evp'?'day':'bolt')+`<small>${p==='evp'?'活动':'技能'}</small>`}
  set(q,'acs','star');set(q,'msp','list');set(E,'chp','who');set(E,'outp','shirt');set(E,'hatp','hat');set(document,'scp','scene');set(E,'vehp','board');
  const L=document.getElementById('lbb');L.innerHTML=IC('trophy')+'<small>排行</small>';q.appendChild(L)}
 const T={'升级':'up','属性':'up','排行':'trophy','图鉴':'book','角色':'who','造型':'shirt','球':'globe','陀螺':'top','活动':'day','场景':'scene','关卡':'list','道具':'hammer'};
 for(const b of document.querySelectorAll('#row button,#trow button'))for(const w in T)if(b.textContent.trim().endsWith(w)){b.innerHTML=IC(T[w])+`<span>${w}</span>`;break}
 tidy()}
document.readyState==='loading'?document.addEventListener('DOMContentLoaded',dress):dress();
APP.tidy=tidy;
/* 玩久了提醒休息：连续 45 分钟，等这一局打完才出来，不会打断 */
{const RS=['我的橘子都累了，你还没累？','站起来，像我一样扭两下！','去喝口水，僵尸我先看着。','看看窗外，最远那棵树有没有橘子？'],now=()=>Date.now();setInterval(()=>{if(document.hidden)return;const h=hub(),r=h.rst||{a:now(),l:now()};if(now()-r.l>9e5)r.a=now();r.l=now();edit(x=>x.rst=r);if(now()-r.a<27e5||document.getElementById('rstC'))return;const v=q=>{const e=document.querySelector(q);return e&&!e.hidden&&e.offsetWidth>0};if(me&&!v('#title')&&!v('#card')&&!v('#res')&&!v('#over'))return;
 const d=document.createElement('div');d.id='rstC';d.innerHTML=`<div><h2>休息一下吧</h2><p>你已经玩了 ${Math.round((now()-r.a)/6e4)} 分钟。<br>${RS[Math.random()*4|0]}</p><button>好，等下再玩</button><button class="s">再玩一下</button></div>`;d.onclick=e=>{const b=e.target.closest('button');if(!b)return;edit(x=>x.rst={a:now(),l:now()});d.remove();if(!b.className&&me)location.href='../'};document.body.appendChild(d)},2e4)}
/* 开场故事看完直接进教学，不用再按一次 */
if(APP.first&&me.k!=='run')history.replaceState(null,'','./');
if(APP.first&&me.k==='gate'){let n=0;const t=setInterval(()=>{const b=document.getElementById('go');if(++n>300)return clearInterval(t);if(window.G&&b){clearInterval(t);setTimeout(()=>{if(!G.S.tut)b.click()},700)}},100)}
if(APP.first&&me.k==='run'){history.replaceState(null,'','./');let n=0;const t=setInterval(()=>{const b=document.getElementById('go');if(++n>400)return clearInterval(t);if(window.GLB&&b&&!b.disabled){clearInterval(t);setTimeout(()=>b.click(),350)}},100)}
})();
/* 键盘弹出来、画面变矮的时候，把正在打字的那一格移到看得到的地方 */
{const see=()=>{const a=document.activeElement;if(a&&/^(INPUT|TEXTAREA)$/.test(a.tagName)&&a.type!=='range')a.scrollIntoView({block:'nearest'})};let t=0;const go=()=>{clearTimeout(t);t=setTimeout(see,120)};addEventListener('resize',go);if(window.visualViewport)visualViewport.addEventListener('resize',go)}
/* 商店有新版本：手机 App 会叫这里，跳出提示；按一下就更新 */
window.UPD=()=>{if(document.getElementById('upd')||sessionStorage.updN)return;const e=document.createElement('div');e.id='upd';e.innerHTML='<div><h2>有新版本！</h2><p>修好了一些问题，也加了新东西。<br>更新很快，进度不会不见。</p><button class="y">现在更新</button><button class="n">等一下再说</button></div>';for(const v of['pointerdown','pointerup','touchstart','click','keydown'])e.addEventListener(v,x=>x.stopPropagation());e.querySelector('.y').onclick=()=>{e.remove();GApp.update()};e.querySelector('.n').onclick=()=>{sessionStorage.updN=1;e.remove()};document.body.appendChild(e)};
/* 固定拿法：要两只手、要看得宽的用横屏，其他直屏。手机 App 会自动转；网页转不了，就提醒一次 */
{const me=APP.me,L=me&&['party','sea','gate','ball','zombie'].includes(me.k);if(window.GApp){try{GApp.orient&&GApp.orient(L?'l':'p')}catch(e){}}else if(L&&matchMedia('(pointer:coarse)').matches){let k=0;const c=()=>{if(k||innerWidth>innerHeight||document.hidden||!document.getElementById('go')||document.getElementById('go').disabled)return;k=1;try{if(sessionStorage.rotN)return;sessionStorage.rotN=1}catch(e){}APP.toast('<b>📱 把手机转横</b><br>画面更宽，按钮也不挤',5200)};setInterval(c,1500)}}

