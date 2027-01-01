/* 分数这件事，两种玩法共用：跑的时候的大分数、前面那一位是谁、里程碑长路、死亡结算、小排行榜、出门带的券。
   mode 是 'run'（经典跑酷）或 'chase'（高尔夫球追车） */
const $=i=>document.getElementById(i),cl=(v,a,b)=>v<a?a:v>b?b:v,fmt=n=>Math.floor(n).toLocaleString('en-US'),esc=x=>String(x).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const DB='https://gary-1ca20-default-rtdb.asia-southeast1.firebasedatabase.app';
/* ---------- 出门带的券 ---------- */
export const TKT={shd:{e:'🛡️',n:'护盾',d:'一开始就有护盾，挡一次'},mag:{e:'🧲',n:'磁铁',d:'前 20 秒，橘子自己飞过来'},dash:{e:'⚡',n:'冲刺',d:'一出门就冲一大段'},star:{e:'⭐',n:'双倍',d:'前 25 秒，分数两倍'},rv:{e:'❤️',n:'复活',d:'出事时免费再来一次'}};
/* ---------- 里程碑：o 橘子，t 券[种类,张数]，w 皮肤[哪一栏,哪一个]，title 称号 ---------- */
export const MILE={
 run:[[1000,{o:5}],[2500,{t:['shd',1]}],[5000,{o:8}],[8000,{t:['mag',2]}],[12000,{t:['dash',2]}],[17000,{w:['hat','straw']}],[23000,{o:12}],[30000,{t:['rv',1]}],[40000,{title:'街头飞毛腿',o:10}],[52000,{w:['bk','bag']}],[66000,{t:['star',3]}],[82000,{o:20}],[100000,{w:['hat','chef']}],[125000,{t:['rv',2]}],[155000,{title:'追风的人',o:20}],[190000,{t:['shd',5]}],[230000,{o:30}],[280000,{w:['bk','cape']}],[340000,{t:['star',5]}],[420000,{title:'整条街最快',o:30}],[520000,{t:['rv',4]}],[650000,{o:50}],[800000,{t:['dash',10]}],[1000000,{title:'百万 Gary',o:100}]],
 chase:[[800,{o:5}],[2000,{t:['shd',1]}],[4000,{o:8}],[7000,{t:['mag',2]}],[11000,{t:['dash',2]}],[16000,{o:10}],[22000,{t:['rv',1]}],[30000,{w:['hat','cowboy']}],[40000,{title:'老司机',o:10}],[52000,{t:['star',3]}],[66000,{o:20}],[82000,{w:['bk','balloon']}],[100000,{t:['rv',2]}],[125000,{title:'打球的人',o:20}],[155000,{t:['shd',5]}],[190000,{o:30}],[230000,{t:['star',5]}],[280000,{title:'大球的克星',o:30}],[340000,{t:['rv',4]}],[420000,{o:60}],[520000,{title:'一杆进洞',o:100}]]};
/* 没网的时候，街坊邻居当目标（写明是街坊，不假装是真人） */
const NPC={run:[['cat','小猫',700],['granny','老奶奶',1800],['penguin','企鹅',3600],['dave','Dave',6500],['orange','阿橘',11000],['frog','蛙哥',18000],['panda','胖达外卖',29000],['shark','鲨鱼仔',46000],['alien','咕噜星人',72000],['robot','铁蛋',115000],['xiaoliu','小六',185000],['ballball','球球',300000]],
 chase:[['cat','小猫',500],['granny','老奶奶',1500],['penguin','企鹅',3200],['dave','Dave',6000],['frog','蛙哥',10500],['orange','阿橘',17000],['panda','胖达外卖',27000],['shark','鲨鱼仔',43000],['robot','铁蛋',68000],['alien','咕噜星人',110000],['xiaoliu','小六',180000],['ballball','球球',300000]]};
export const lookOf=c=>{const[k,h='',b='']=String(c||'').split('.');return{ch:/^[a-z]{2,12}$/.test(k)?k:'gary',hat:/^[a-z]*$/.test(h)?h:'',bk:/^[a-z]*$/.test(b)?b:''}},avU=c=>`../av/${lookOf(c).ch}.webp`;

export function makeMeta(X){const{S,save,T,M,at,cyl,sph,beep,sweep,toast}=X;
S.tkt=S.tkt||{};S.mi=S.mi||{run:[],chase:[]};S.mi.run=S.mi.run||[];S.mi.chase=S.mi.chase||[];S.cbs=S.cbs||0;S.tkon=S.tkon||{};S.ctop=S.ctop||[];
const best=m=>m==='chase'?S.cbs:S.bs||0,tk=k=>S.tkt[k]||0;

/* ---------- 云端的榜 ---------- */
const LB={},RT={};async function pull(b){const c=new AbortController(),w=setTimeout(()=>c.abort(),8000);try{const r=await fetch(`${DB}/lbx/${b}.json?orderBy=%22s%22&limitToLast=100`,{signal:c.signal,cache:'no-store'});if(!r.ok)throw Error(r.status);const o=await r.json();return Object.entries(o||{}).filter(([,v])=>v&&v.s>0).map(([id,v])=>({id,n:(window.Acct&&Acct.nm?Acct.nm(v.n,id):v.n)||'无名',s:+v.s,c:v.c,x:v.x||'',l:v.l||1})).sort((a,b)=>b.s-a.s)}finally{clearTimeout(w)}}
async function old(){const c=new AbortController(),w=setTimeout(()=>c.abort(),8000);try{const r=await fetch(`${DB}/lb2.json?orderBy=%22s%22&limitToLast=100`,{signal:c.signal,cache:'no-store'});if(!r.ok)return[];return Object.entries(await r.json()||{}).filter(([,v])=>v&&v.s>0).map(([id,v])=>({id,n:(window.Acct&&Acct.nm?Acct.nm(v.n,id):v.n)||'无名',s:+v.s,c:String(v.c||'').split('.')[0],x:fmt(v.d||0)+' 米',l:1})).sort((a,b)=>b.s-a.s)}catch(e){return[]}finally{clearTimeout(w)}}
/* 榜单五分钟拿一次；拿不到就空着，画面照样能玩 */
async function rows(b,force){const o=LB[b];if(o&&!force&&Date.now()-o.t<3e5)return o.l;if(RT[b])return RT[b];return RT[b]=(async()=>{try{let l=await pull(b);if(b==='run'&&l.length<8){const q=await old(),h=new Set(l.map(r=>r.id));l=[...l,...q.filter(r=>!h.has(r.id))].sort((a,b)=>b.s-a.s)}LB[b]={l,t:Date.now(),ok:1}}catch(e){if(b==='run'&&!LB[b]){const l=await old();if(l.length)LB[b]={l,t:Date.now(),ok:1}}if(!LB[b])LB[b]={l:[],t:Date.now()-2.4e5,ok:0}}finally{RT[b]=null}return LB[b].l})()}
const uid=()=>window.Acct&&Acct.user?Acct.user.uid:'';
/* 好友也算进来：好友的名片里没有分数，所以从榜里认出来，标成好友 */
let FR=new Set();const friends=async()=>{try{if(window.SOC&&SOC.me&&!FR.size)FR=new Set((await SOC.list()).map(f=>f.uid))}catch(e){}};
/* 一路上要追的人，从低到高 */
function targets(m){const L=((LB[m]||{}).l||[]).filter(r=>r.id!==uid()).map((r,i)=>({k:FR.has(r.id)?'fr':'lb',n:r.n,c:r.c,s:r.s}));const top=L.length?Math.min(...L.map(r=>r.s)):1e12,b=best(m);const N=NPC[m].filter(([,, s])=>s<top*.9||L.length<6).map(([c,n,s])=>({k:'npc',n,c,s}));const A=[...L,...N];if(b>200)A.push({k:'me',n:'你的纪录',c:X.look().ch,s:b});return A.sort((a,b)=>a.s-b.s)}
/* ---------- 跑的时候 ---------- */
let H=null,sv=0,lastS=0,bT=0,shown='',rT=0;
const hud=$('hr');
const nextOf=(s)=>{const g=Math.max(120,s*.025);for(let i=H.ti;i<H.T.length;i++)if(H.T[i].s>s){/* 太挤的一群人只追最前面那个，不会一直跳；自己的纪录一定要停下来看 */let j=i;while(j<H.T.length-1&&H.T[j].k!=='me'&&H.T[j].k!=='fr'&&H.T[j+1].s-s<g)j++;return j}return-1};
function run(m,o={}){H={m,T:o.off?[]:targets(m),ti:0,j:-1,mi:0,off:o.off,rec:0,b0:best(m),got:[],pass:0,x:o.x||0};sv=lastS=0;shown='';hud.hidden=false;hud.className=m+(o.off?' off':'');$('hrs').className='';$('hrs').textContent='0';const L=MILE[m];while(H.mi<L.length&&S.mi[m].includes(H.mi))H.mi++;H.mi=0;H.j=o.off?-1:nextOf(0);drawR(0);$('hrw').hidden=!!o.off;}
const TG={lb:'排行榜上的',fr:'好友',npc:'街坊',me:'自己'};
function drawR(s){const r=H.T[H.j],e=$('hrw');if(!r){if(!H.off&&!e.hidden){e.innerHTML='<b>前面没有人了！你就是第一名</b>';e.className='no1'}return}e.className='k-'+r.k;e.innerHTML=`<i style="background-image:url(${avU(r.c)})"></i><span><b>${esc(r.n)}</b><em>${fmt(r.s)}</em></span><u><s></s></u><strong></strong>`;H.p0=H.j?H.T[H.j-1].s:0;if(H.p0>s)H.p0=s;tickR(s)}
function tickR(s){const r=H.T[H.j],e=$('hrw');if(!r||!e.lastChild)return;const d=r.s-s,k=cl((s-H.p0)/Math.max(1,r.s-H.p0),0,1);e.querySelector('s').style.transform=`scaleX(${k})`;e.lastChild.innerHTML='<small>还差</small>'+fmt(Math.max(0,d));e.classList.toggle('hot',d<Math.max(150,r.s*.06))}
/* s 分数，o 橘子，mu 倍数，mt 倍数还剩几成，d 米 */
function tick(dt,s,o,mu,mt,d){if(!H)return;H.s=s;/* 分数会滚：追得快，看得到每一位在跳 */const df=s-sv;sv=df<1?s:Math.min(s,sv+Math.max(df*Math.min(1,dt*9),dt*60));if(s-lastS>45+s*.002&&bT<=0){bT=.16;const e=$('hrs');e.classList.remove('up');void e.offsetWidth;e.classList.add('up')}lastS=s;if(bT>0)bT-=dt;const t=fmt(sv);if(t!==shown){shown=t;$('hrs').textContent=t}
 if((rT-=dt)<=0){rT=.12;$('hro').textContent=o;$('hrm').textContent=fmt(d)+' 米';const mm=$('hrx');mm.hidden=mu<2;if(mu>1){mm.firstChild.textContent='×'+mu;mm.style.setProperty('--p',cl(mt,0,1)*100+'%')}if(H.off)return;tickR(s)}
 if(H.off)return;
 /* 超过前面那一位 */let r=H.T[H.j];if(r&&s>=r.s){H.pass++;const me=r.k==='me';H.ti=H.j+1;X.mark&&X.mark.pass();if(me)record();else{const w=$('hrp');w.innerHTML=`<i style="background-image:url(${avU(r.c)})"></i><b>超过 ${esc(r.n)}！</b>`;w.className='';void w.offsetWidth;w.className='on';[0,1,2,3].forEach(i=>sweep(520*1.26**i,540*1.26**i,.13,'triangle',.07,i*.065));X.party(1)}H.j=nextOf(s);drawR(s)}
 else if(!H.rec&&H.b0>200&&s>H.b0)record();
 const L=MILE[H.m];while(H.mi<L.length&&s>=L[H.mi][0]){const i=H.mi++;if(!S.mi[H.m].includes(i)&&L[i][0]>H.b0){H.got.push(i);mile(L[i])}}}
/* 破纪录：整个画面停一拍，金光、皇冠、礼花 */
function record(){if(H.rec)return;H.rec=1;$('hrs').classList.add('gold');if(document.body.classList.contains('chs')){setTimeout(recShow,3100);return}recShow()}
function recShow(){if(!H||hud.hidden)return;const e=$('hrb');e.innerHTML='<small>打破自己的纪录</small><b>新纪录！</b><i></i>';e.className='';void e.offsetWidth;e.className='on';APP.sfx('medal');[523,659,784,1047,1319,1568].forEach((f,i)=>sweep(f,f,.3,'triangle',.08,i*.07));X.party(3);try{navigator.vibrate&&navigator.vibrate([50,40,50,40,120])}catch(_){}}
const rwT=r=>[r.o?r.o+' 橘子':'',r.t?TKT[r.t[0]].n+'券 ×'+r.t[1]:'',r.w?wN(r.w):'',r.title?'称号「'+r.title+'」':''].filter(Boolean).join('、');
const wN=w=>{const L=(APP.WL||{})[w[0]]||[],x=L.find(c=>c.k===w[1]);return x?x.n:'新装扮'},wH=w=>{try{return(APP.own()[w[0]]||[]).includes(w[1])}catch(e){return false}};
const WEM={straw:'👒',chef:'👨‍🍳',cowboy:'🤠',bag:'🎒',balloon:'🎈',cape:'🦸'};
const rwE=r=>r.title?'👑':r.w?WEM[r.w[1]]||'🎁':r.t?TKT[r.t[0]].e:'🍊';
function mile(q){const e=$('hrp');e.innerHTML=`<i class="em_">${rwE(q[1])}</i><b>${fmt(q[0])} 分！<small>回去可以领：${rwT(q[1])}</small></b>`;e.className='';void e.offsetWidth;e.className='on m';APP.sfx('star',2);[784,988,1175,1568].forEach((f,i)=>sweep(f,f,.22,'triangle',.08,i*.08));X.party(2)}
const back=()=>{hud.hidden=false};
const stop=()=>{hud.hidden=true;$('hrp').className=$('hrb').className=''};
/* 下一个里程碑、下一个人：给 3D 的牌子用 */
const ahead=()=>{if(!H||H.off)return[];const L=MILE[H.m],o=[];let i=H.mi;while(i<L.length&&(S.mi[H.m].includes(i)||L[i][0]<=H.b0))i++;if(i<L.length)o.push({t:'mile',s:L[i][0],id:'m'+i,r:L[i][1]});const r=H.T[H.j];if(r)o.push({t:'man',s:r.s,id:'r'+H.j,n:r.n,c:r.c,k:r.k});return o};

/* ---------- 路上的 3D 牌子 ---------- */
const IM={};const img=u=>IM[u]||(IM[u]=new Promise(r=>{const i=new Image();i.onload=()=>r(i);i.onerror=()=>r(null);i.src=u}));
const ft='"PingFang SC","Microsoft YaHei","Noto Sans SC",sans-serif';
function board(a){const k=document.createElement('canvas');k.width=a.t==='mile'?768:384;k.height=a.t==='mile'?192:224;const x=k.getContext('2d'),tx=new T.CanvasTexture(k);tx.colorSpace=T.SRGBColorSpace;const rr=(c,a,b,w,h,r)=>{x.fillStyle=c;x.beginPath();x.roundRect(a,b,w,h,r);x.fill()};const g=new T.Group();x.textBaseline='middle';
 if(a.t==='mile'){rr('#7a2e0a',0,0,768,192,40);rr('#ffb02e',9,9,750,174,34);rr('#fff6dc',20,20,728,152,26);x.fillStyle='#d8420c';x.textAlign='left';x.font='900 104px '+ft;x.fillText(fmt(a.s),48,100);const w=x.measureText(fmt(a.s)).width;x.font='900 46px '+ft;x.fillText('分',58+w,118);x.textAlign='right';x.fillStyle='#6a3a10';x.font='900 40px '+ft;x.fillText('里程碑',716,62);x.fillStyle='#b8560f';x.font='800 34px '+ft;x.fillText(rwT(a.r).slice(0,11),716,122);
  const p=new T.Mesh(new T.PlaneGeometry(9.2,2.3),new T.MeshBasicMaterial({map:tx,transparent:true,toneMapped:false,fog:false}));p.position.y=6.4;g.add(p);g.pn=p;for(const s of[-1,1]){for(let i=0;i<6;i++)g.add(at(cyl(.36,.36,.98,i%2?0xffffff:0xffa52e,.5),s*4.5,.5+i*.98,0));g.add(at(sph(.55,0xffd23a,.3,.5),s*4.5,6.2,0));for(const[j,c]of[[0,0xe8483a],[1,0x3f8fe8],[2,0x3fae7a]])g.add(at(sph(.42,c,.35),s*(4.5+j*.35-.3),7.6+j*.5,-.2))}}
 else{const c={lb:'#3f8fe8',fr:'#3fae5a',npc:'#a4623a',me:'#f0641e'}[a.k];rr(c,0,0,384,224,46);rr('#fffaf0',12,12,360,200,36);x.fillStyle=c;x.textAlign='center';x.font='900 40px '+ft;x.fillText(a.n.slice(0,7),248,74);x.fillStyle='#3a2a1a';x.font='900 52px '+ft;x.fillText(fmt(a.s),248,146,220);x.save();x.beginPath();x.arc(78,112,58,0,7);x.fillStyle='#ffe2b0';x.fill();x.clip();img(avU(a.c)).then(i=>{if(!i)return;x.save();x.beginPath();x.arc(78,112,58,0,7);x.clip();x.drawImage(i,20,54,116,116);x.restore();tx.needsUpdate=true});x.restore();
  const p=new T.Mesh(new T.PlaneGeometry(3.6,2.1),new T.MeshBasicMaterial({map:tx,transparent:true,toneMapped:false,fog:false}));p.position.y=3.6;g.add(p);g.add(at(cyl(.09,.11,2.7,0xffffff,.5),0,1.35,-.05),at(cyl(.4,.5,.18,0x4a4f55,.6),0,.09,-.05))}
 g.traverse(o=>{o.castShadow=false});g.tx=tx;return g}

/* ---------- 里程碑长路 ---------- */
const can=m=>MILE[m].map((q,i)=>i).filter(i=>!S.mi[m].includes(i)&&best(m)>=MILE[m][i][0]);
function give(r){if(r.o)S.bank+=r.o;if(r.t)S.tkt[r.t[0]]=tk(r.t[0])+r.t[1];if(r.title){S.ttl=S.ttl||[];if(!S.ttl.includes(r.title))S.ttl.push(r.title);}if(r.w){if(wH(r.w)){S.bank+=30;return'30 橘子（这件你已经有了）'}APP.giveW(r.w[0],r.w[1]);return rwT(r)}return rwT(r)}
function take(m,l){const tx=[];const rv=[];for(const i of l){if(S.mi[m].includes(i)||best(m)<MILE[m][i][0])continue;S.mi[m].push(i);const r=MILE[m][i][1];if(r.w&&!wH(r.w))rv.push(r.w);tx.push(give(r))}if(!tx.length)return;save();APP.sfx('get');X.refresh();if(rv.length){/* 一件一件亮相 */const nx=()=>{const w=rv.shift();if(!w)return;APP.reveal({n:wN(w),t:'里程碑礼物',e:WEM[w[1]]||'🎁',r:1,d:'在首页的皮肤店就能换上'});const t=setInterval(()=>{if(!document.getElementById('aRv')){clearInterval(t);nx()}},150)};nx()}else toast('收下：'+(tx.length>3?tx.slice(0,3).join('、')+' 等 '+tx.length+' 样':tx.join('、')));roadUI(m)}
function roadUI(m){const L=MILE[m],b=best(m),c=can(m),nx=L.findIndex(q=>q[0]>b),e=$('mlb');e.innerHTML=`<header><button class="x" aria-label="关掉">✕</button><h2>里程碑</h2><div class="tb"><button data-m="run" class="${m==='run'?'on':''}">经典跑酷</button><button data-m="chase" class="${m==='chase'?'on':''}">高尔夫球追车</button></div><p>最高 <b>${fmt(b)}</b> 分${nx>=0?`，再 <b>${fmt(L[nx][0]-b)}</b> 分到下一个`:'，全部走完了！'}</p>${c.length?`<button class="all">一次领 ${c.length} 份</button>`:''}</header><ol>${L.map((q,i)=>{const got=S.mi[m].includes(i),ok=!got&&b>=q[0],pv=i?L[i-1][0]:0,k=cl((b-pv)/(q[0]-pv),0,1);return`<li class="${got?'got':ok?'ok':i===nx?'nx':''}" data-i="${i}"><u><s style="height:${k*100}%"></s></u><i>${got?'✅':rwE(q[1])}</i><div><b>${fmt(q[0])} 分</b><small>${rwT(q[1])}</small></div>${ok?'<button>领取</button>':got?'<em>领过了</em>':i===nx?`<em>还差 ${fmt(q[0]-b)}</em>`:''}</li>`}).join('')}</ol>`;
 $('mlo').hidden=false;const go=e.querySelector('.ok,.nx');if(go){const o=e.querySelector('ol');o.scrollTop=Math.max(0,go.offsetTop-o.offsetTop-90)}
 e.querySelector('.x').onclick=()=>{$('mlo').hidden=true;APP.sfx('back')};for(const t of e.querySelectorAll('.tb button'))t.onclick=()=>{APP.sfx('tap');roadUI(t.dataset.m)};const a=e.querySelector('.all');if(a)a.onclick=()=>take(m,can(m));for(const t of e.querySelectorAll('li.ok'))t.onclick=()=>take(m,[+t.dataset.i])}
$('mlo').addEventListener('click',e=>{if(e.target===$('mlo'))$('mlo').hidden=true});

/* ---------- 首页：下一个里程碑、出门带什么、切换玩法 ---------- */
function strip(m){const L=MILE[m],b=best(m),c=can(m).length,nx=L.findIndex(q=>q[0]>b),e=$('mls');if(c){e.className='ok';e.innerHTML=`<i>🎁</i><span><b>有 ${c} 份里程碑礼物</b><small>点一下，一次领完</small></span><em>领取</em>`}else if(nx>=0){const p=nx?L[nx-1][0]:0;e.className='';e.innerHTML=`<i>${rwE(L[nx][1])}</i><span><b>${fmt(L[nx][0])} 分</b><small>送 ${rwT(L[nx][1])}</small><u><s style="width:${cl((b-p)/(L[nx][0]-p),0,1)*100}%"></s></u></span><em>差 ${fmt(L[nx][0]-b)}</em>`}else{e.className='';e.innerHTML='<i>👑</i><span><b>里程碑全部走完了</b><small>现在只剩你自己的纪录</small></span>'}}
function bag(){const e=$('tkr'),K=['shd','mag','dash','star'].filter(k=>tk(k)>0);e.hidden=!K.length;for(const k in S.tkon)if(!tk(k))S.tkon[k]=0;e.innerHTML=K.length?'<b>带上路</b>'+K.map(k=>`<button data-k="${k}" class="${S.tkon[k]?'on':''}" aria-label="${TKT[k].n}券"><i>${TKT[k].e}</i>${TKT[k].n}<q>${tk(k)}</q></button>`).join(''):''}
$('tkr').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const k=b.dataset.k;S.tkon[k]=S.tkon[k]?0:1;save();APP.sfx('tap');bag();if(S.tkon[k])toast(TKT[k].n+'券：'+TKT[k].d)});
/* 出门：把勾起来的券用掉 */
const spend=()=>{const o={};for(const k of['shd','mag','dash','star'])if(S.tkon[k]&&tk(k)>0){S.tkt[k]--;o[k]=1;if(!S.tkt[k])S.tkon[k]=0}save();return o};

/* ---------- 死亡结算 ---------- */
let RS=null;function result(o){/* {m,score,d,or,o 橘子,ex 额外说明,rec,b0,hard,note} */const m=o.m,sc=Math.floor(o.score),e=$('rs2'),L=targets(m).filter(r=>r.k!=='me'),up=L.filter(r=>r.s>sc),dn=L.filter(r=>r.s<=sc).reverse(),nr=up[0];
 /* 名次只照真的排行榜算，和排行榜那一页对得上：街坊不占号码。这一局不是自己最好的，就不写第几名 */const B=(LB[m]||{}).l||[],ot=B.filter(r=>r.id!==uid()),real=ot.length>5,bst=Math.max(best(m),sc),rkOf=s=>ot.filter(r=>r.s>s).length+1+(bst>s?1:0),rk=real&&sc>=bst&&(B.length<100||sc>B[B.length-1].s)?rkOf(sc):0;
 /* 前面两位都是街坊的话，最上面换成离你最近的那位真人，看得到差多少 */const rl=up.find(r=>r.k!=='npc'),far=rl&&up.indexOf(rl)>1,U=far?[rl,nr]:up.slice(0,2).reverse();
 const rows=[...U,{me:1,n:'你',c:X.look().ch,s:sc},...dn.slice(0,up.length<2?4-up.length:2)].slice(0,5),mi=rows.findIndex(r=>r.me),kp=[nr||dn[1],far?rl:dn[0]],c=can(m).length,mx=nr?nr.s:sc,mn=dn[0]?dn[0].s:0;
 e.className=(o.rec?'rec ':'')+m;e.innerHTML=`<div class="top"><small>${o.rec?'':o.tl||''}</small><b class="n">0</b>${o.rec?'<em class="st">新纪录</em>':''}<span>${o.line||''}</span></div><div class="sh"><div class="gp">${nr?`<p>${rk?`${uid()?'现在':'登录就能'}排第 <b>${fmt(rk)}</b> 名，`:''}再 <b>${fmt(nr.s-sc)}</b> 分就超过 <b>${esc(nr.n)}</b></p><u><s></s></u>`:'<p><b>前面没有人了，你是第一名！</b></p>'}</div>
 <ol>${rows.map((r,i)=>`<li class="${r.me?'me':kp.includes(r)?'':'z'}"><q>${r.me?rk||'▶':!real?i<mi?'▲':'▼':r.k==='npc'?'':rkOf(r.s)}</q><i style="background-image:url(${avU(r.c)})"></i><span>${esc(r.n)}${r.k==='npc'?'<small>街坊</small>':r.k==='fr'?'<small class="f">好友</small>':''}</span><b>${fmt(r.s)}</b></li>`).join('')}</ol>
 <div class="rw"><div><x>🍊</x><b>+${o.o}</b><small>${o.ex||'橘子'}</small></div><div><x>🏅</x><b>${fmt(Math.max(o.b0||0,sc))}</b><small>最高分</small></div>${c?`<button class="gf"><x>🎁</x><b>${c} 份</b><small>里程碑，点我领</small></button>`:`<div><x>📏</x><b>${fmt(o.d)}</b><small>米</small></div>`}</div>
 <button class="h">回首页</button><button class="a">再来一局</button></div>`;e.hidden=false;const n=e.querySelector('.n'),t0=performance.now(),D=Math.min(1700,700+sc*.05);let lt=0;RS={};const my=RS;
 (function rl(){if(RS!==my||e.hidden)return;const k=Math.min(1,(performance.now()-t0-350)/D),q=k<0?0:1-(1-k)**3;n.textContent=fmt(sc*q);if(k>0&&k<1&&performance.now()-lt>55){lt=performance.now();beep(420+q*700,.03,'triangle',.045)}if(k<1)requestAnimationFrame(rl);else{n.classList.add('dn');if(sc>0){beep(1047,.2,'triangle',.08);sweep(1568,1568,.3,'triangle',.07,.09)}const s=e.querySelector('.gp s');if(s)s.style.width=cl((sc-mn)/Math.max(1,mx-mn),.04,1)*100+'%';if(o.rec)setTimeout(()=>{if(RS!==my)return;e.classList.add('stmp');sweep(170,60,.22,'square',.12);sweep(90,40,.3,'sine',.2,.01);X.shake(.5);X.party(3);APP.sfx('win');try{navigator.vibrate&&navigator.vibrate([90])}catch(_){}},260)}})();
 e.querySelector('.h').onclick=()=>{off();APP.sfx('back');o.home()};e.querySelector('.a').onclick=()=>{off();o.again()};const g=e.querySelector('.gf');if(g)g.onclick=()=>roadUI(m)}
const off=()=>{RS=null;$('rs2').hidden=true};

/* ---------- 小排行榜 ---------- */
let tab='all',bm='run',seq=0;async function open(m){bm=m;tab='all';$('lb').hidden=false;draw()}
async function draw(){const q=++seq,E=$('lb').firstElementChild,b=tab==='wk'?bm+'_w'+(APP.wk?APP.wk():''):bm;E.innerHTML=`<button class="x" id="lbx" aria-label="关掉">✕</button><h1>🏆 排行榜</h1><div class="tb"><button data-m="run" class="${bm==='run'?'on':''}">经典跑酷</button><button data-m="chase" class="${bm==='chase'?'on':''}">追车</button></div><div id="lbt">${[['all','总榜'],['wk','这星期'],['me','我的']].map(([k,n])=>`<button data-t="${k}" class="${tab===k?'on':''}">${n}</button>`).join('')}</div><div id="lbl"><p>正在看大家跑了多少…</p></div><div id="lbn"></div>`;
 E.querySelector('.x').onclick=()=>{$('lb').hidden=true;APP.sfx('back')};for(const t of E.querySelectorAll('.tb button'))t.onclick=()=>{bm=t.dataset.m;APP.sfx('tap');draw()};for(const t of E.querySelectorAll('#lbt button'))t.onclick=()=>{tab=t.dataset.t;APP.sfx('tap');draw()};
 const el=$('lbl'),bt=$('lbn'),me={n:window.Acct&&Acct.user?Acct.user.n:'你',c:[X.look().ch,X.look().hat,X.look().bk].join('.'),s:best(bm)};
 if(tab==='me'){const L=(bm==='run'?S.top:S.ctop)||[];el.innerHTML=L.length?'<ol>'+L.map((r,i)=>`<li class="${i?'':'me'}"><q>${i+1}</q><i style="background-image:url(${avU(String(r.c||'gary').split('.')[0])})"></i><span>${esc(r.t||'')}<small>${fmt(r.d||0)} 米</small></span><b>${fmt(r.s)}</b></li>`).join('')+'</ol>':'<p>还没有记录，先出门跑一趟！</p>';return}
 const L=await rows(b,1);if(q!==seq)return;const ok=(LB[b]||{}).ok;if(!L.length){el.innerHTML=ok?`<p>${tab==='wk'?'这星期':''}还没有人上榜。<br>你来当第一名！</p>`:'<p>现在连不上网，看不到大家的分数。<br>连上再打开一次就好。</p>';if(!ok)return}
 const id=uid(),i=L.findIndex(r=>r.id===id),pod=[1,0,2].map(j=>{const r=L[j];return r?`<div class="p${j}${r.id===id?' me':''}"><em>${['👑','🥈','🥉'][j]}</em><div class="ph" data-ph="${j}" style="background-image:url(${avU(r.c)})"></div><b>${esc(r.n)}</b><i>${fmt(r.s)}</i><u>${j+1}</u></div>`:`<div class="p${j} em_"><div class="ph">？</div><b>等你来</b><i>—</i><u>${j+1}</u></div>`}).join('');
 if(L.length)el.innerHTML=`<div id="pod">${pod}</div><ol>${L.slice(3).map((r,j)=>`<li class="${r.id===id?'me':''}"><q>${j+4}</q><i style="background-image:url(${avU(r.c)})"></i><span>${esc(r.n)}${FR.has(r.id)?'<small class="f">好友</small>':r.x?`<small>${esc(r.x)}</small>`:''}</span><b>${fmt(r.s)}</b></li>`).join('')}</ol>`;
 bt.innerHTML=id?`<div class="mine"><q>${i>=0?i+1:'—'}</q><i style="background-image:url(${avU(me.c)})"></i><span>${esc(me.n)}<small>${i>0?`再 ${fmt(L[i-1].s-L[i].s)} 分追上 ${esc(L[i-1].n)}`:i===0?'你是第一名！':me.s?'还没进前 100 名':'还没有成绩'}</small></span><b>${fmt(i>=0?L[i].s:me.s)}</b></div>`:'<button id="lbo">登录，让大家看到你的分数</button>';const lo=$('lbo');if(lo)lo.onclick=()=>{$('lb').hidden=true;Acct.open()};
 for(let j=0;j<3;j++){const r=L[j];if(!r)break;try{const u=await X.photo(lookOf(r.c),j);if(q!==seq||$('lb').hidden)return;const p=el.querySelector(`[data-ph="${j}"]`);if(p&&u)p.style.backgroundImage=`url(${u})`}catch(e){}}}
$('lb').addEventListener('click',e=>{if(e.target===$('lb'))$('lb').hidden=true});
setTimeout(()=>{rows('run');rows('chase');friends()},2500);
return{run,tick,stop,back,ahead,board,result,off,strip,bag,spend,roadUI,open,can,tk,best,rows,record,get H(){return H},get on(){return!!RS},TKT,MILE,targets,fmt,LB}}
