/* 任务、等级、成就、称号墙：各是各的页面，一页只讲一件事 */
import {MED,ctxOf,titles,howTo} from './ach.js';
export function makeBooks({APP,GS,fmt,win,enter,onchange,goTo:goTo_}){
const $=i=>document.getElementById(i),E=$('book'),ic=k=>`<x-i class="em" style="background-image:url(ui/${k}.webp)"></x-i>`,TT=()=>HOW.TT||[];
const hd=(t,r='')=>`<div class="hd"><button class="rb" data-a="x" aria-label="回去"><svg viewBox="0 0 24 24"><path d="M14.500 5 8 12l6.500 7"/></svg></button><h2>${t}</h2>${r}</div>`,bar=(v,n,t)=>`<span class="bB"><i style="width:${v>0?Math.max(5,Math.min(100,v/n*100)):0}%"></i><u>${t}</u></span>`,or=n=>`<em class="bO">${ic('orange')}${fmt(n)}</em>`;
let pg='',tab='',from=null;
/* ---------- 任务：新手、今天、每周、长期 ---------- */
const left=()=>{const d=new Date,m=new Date(d.getFullYear(),d.getMonth(),d.getDate()+1)-d,h=Math.floor(m/36e5);return h?`${h} 小时后换新任务`:`${Math.max(1,Math.round(m/6e4))} 分钟后换新任务`};
/* 新手：带着把整个 App 走一遍，做完一个马上有奖 */
const NB=[['n1','打完第一局','play',c=>c.gn,1,40,'party'],['n2','玩 3 个不同的游戏','globe',c=>c.played,3,60],['n3','赢一次','trophy',c=>c.gw,1,50],['n4','去「皮肤」逛一逛','shirt',c=>c.h.vs?1:0,1,20,'@skin'],['n5','互坑大闯关打完一场','bomb',c=>c.pn('party'),1,60,'party'],['n6','街头快跑拿 3,000 分','bolt',c=>c.run,3000,60,'run'],['n7','组装过一颗陀螺，打一场','top',c=>c.pn('top'),1,60,'top'],['n8','换一个签名或头像框','scene',c=>c.pfx,1,30,'@me'],['n9','注册账号，进度不会丢','who',c=>c.ac,1,80,'@acc'],['n10','加一个好友','pals',c=>c.fr,1,80,'@pals'],['n11','跟朋友说一句话','chat',c=>c.chn,1,40,'@pals'],['n12','戴上一个称号','crown',c=>c.h.pf&&c.h.pf.h!=null?1:0,1,30,'@wall'],['n13','做完今天的 5 个任务','list',c=>c.h.bxn||0,1,80,'@day'],['n14','买下第一件皮肤','shirt',c=>c.sk,1,60,'@skin'],['n15','明天再来玩','day',c=>c.dn,2,80],['n16','升到 5 级','up',c=>c.lv,5,80],['n17','10 个游戏都玩过','gem',c=>c.played,10,200]];
const nbL=c=>NB.map(q=>({q,v:+q[3](c)||0,c:(c.h.nb||{})[q[0]]}));
/* 每周：看这一周多了多少 */
const wkId=()=>{const d=new Date;d.setHours(0,0,0,0);d.setDate(d.getDate()-(d.getDay()+6)%7);return d.getFullYear()*1e4+(d.getMonth()+1)*100+d.getDate()},WQ=[['w1','玩 20 局','play','n',20,80],['w2','赢 8 局','trophy','w',8,80],['w3','玩 5 种不同的游戏','globe','g',5,80],['w4','一共玩 60 分钟','clock','m',60,80],['w5','做完 12 个今天的任务','list','t',12,100]];
const snap=c=>({n:c.gn,w:c.gw,m:c.gm,t:c.tk,g:Object.fromEntries(GS.map(g=>[g.k,c.pn(g.k)]))});
const wkS=c=>{let k=APP.hub().wk;if(!k||k.i!==wkId()){k={i:wkId(),b:snap(c),c:{}};APP.edit(h=>{h.wk=k})}const b=k.b,v={n:c.gn-b.n,w:c.gw-b.w,m:c.gm-b.m,t:c.tk-b.t,g:GS.filter(g=>c.pn(g.k)>(b.g[g.k]||0)).length};return{k,l:WQ.map(q=>({q,v:Math.max(0,v[q[3]]),c:k.c[q[0]]}))}};
const line=(ico,sm,t,v,n,o,done,btn)=>`<div class="${done?'dn':v>=n?'ok':''}">${ico}<div>${sm?`<small>${sm}</small>`:''}<b>${t}</b>${bar(v,n,`${fmt(Math.min(v,n))} / ${fmt(n)}`)}</div>${done?'<s class="ok"></s>':v>=n?`<button class="by" ${btn[0]}>领 ${or(o)}</button>`:`<div class="gt">${or(o)}${btn[1]?`<button class="by bl" ${btn[1]}>${btn[2]||'去玩'}</button>`:''}</div>`}</div>`,md=k=>`<i class="md">${ic(k)}</i>`,th=k=>`<i class="th" style="background-image:url(k-${k}.jpg)"></i>`;
const BX=60,WX=150;
function task(){const c=ctxOf(APP,GS),nb=nbL(c),nbd=nb.every(x=>x.c),W=wkS(c),L=APP.tasks();if(!tab||tab==='n'&&nbd)tab=nbd?'d':'n';let h;
 const dot={n:nb.some(x=>!x.c&&x.v>=x.q[4]),d:L.some(t=>t.v>=t.n&&!t.c)||L.every(t=>t.c)&&!APP.hub().dt.bx,w:W.l.some(x=>!x.c&&x.v>=x.q[4])||W.l.every(x=>x.c)&&!W.k.bx};
 if(tab==='n')h=`<p class="bT_">做完就有橘子。照着走一遍，什么都会了。</p><div class="bL">${nb.sort((a,b)=>!!a.c-!!b.c||(b.v>=b.q[4])-(a.v>=a.q[4])).map(x=>line(md(x.q[2]),'',x.q[1],x.v,x.q[4],x.q[5],x.c,[`data-nb="${x.q[0]}"`,x.q[6]?x.q[6][0]==='@'?`data-go="${x.q[6].slice(1)}"`:`data-g="${x.q[6]}"`:'',x.q[6]&&x.q[6][0]==='@'?'去看看':'去玩'])).join('')}</div>`;
 else if(tab==='w'){const n=W.l.filter(x=>x.v>=x.q[4]).length,all=W.l.every(x=>x.c);h=`<div class="bX wk${n===5&&!W.k.bx?' go':''}">${ic('crate')}<div><b>${W.k.bx?'这星期的大箱子开了':'五个都做完，开大箱子'}</b>${bar(n,5,`${n} / 5`)}</div>${W.k.bx?'<s class="ok"></s>':`<button class="by" data-a="wbox" ${all?'':'disabled'}>${or(WX)}</button>`}</div><div class="bL">${W.l.map(x=>line(md(x.q[2]),'',x.q[1],x.v,x.q[4],x.q[5],x.c,[`data-wk="${x.q[0]}"`,''])).join('')}</div><p class="nt" style="text-align:center;margin-top:14px">星期一换新的</p>`}
 else if(tab==='d'){const done=L.filter(t=>t.v>=t.n).length,all=L.every(t=>t.c),bx=APP.hub().dt.bx;h=`<div class="bX${done===L.length&&!bx?' go':''}">${ic('gift')}<div><b>${bx?'今天的大礼收下了':`${['','一','两','三','四','五'][L.length]}个都做完，送大礼`}</b>${bar(done,L.length,`${done} / ${L.length}`)}</div>${bx?'<s class="ok"></s>':`<button class="by" data-a="box" ${all?'':'disabled'}>${or(BX)}</button>`}</div>
 <div class="bL">${L.map(t=>line(th(t.k),GS.find(x=>x.k===t.k).n,t.t,t.v,t.n,t.o,t.c,[`data-c="${t.id}"`,`data-g="${t.k}"`])).join('')}</div><p class="nt" style="text-align:center;margin-top:14px">${left()}</p>`}
 else h=`<div class="bL">${GS.map(g=>({g,...APP.prog(g)})).sort((a,b)=>(a.go==null)-(b.go==null)||(b.v>0)-(a.v>0)||(b.v/(b.go||1))-(a.v/(a.go||1))).map(p=>p.go==null?line(th(p.g.k),p.g.n,'五颗星全拿了',1,1,0,1,[]):line(th(p.g.k),`${p.g.n}　第 ${p.n+1} 颗星`,p.g.t(p.go),p.v,p.go,APP.PAY[p.n],0,['',`data-g="${p.g.k}"`])).join('')}</div>`;
 const T_=[...(nbd?[]:[['n','新手']]),['d','今天'],['w','每周'],['l','长期']];
 return hd('任务')+`<div class="pTb" style="grid-template-columns:repeat(${T_.length},1fr)">${T_.map(t=>`<button data-t="${t[0]}" class="${tab===t[0]?'on':''}${dot[t[0]]?' dt':''}">${t[1]}</button>`).join('')}</div>`+h}
/* ---------- 历史记录 ---------- */
const ago=t=>{const s=(Date.now()-t)/1000;return s<90?'刚刚':s<3600?Math.round(s/60)+' 分钟前':s<86400?Math.round(s/3600)+' 小时前':s<604800?Math.round(s/86400)+' 天前':(d=>d.getMonth()+1+' 月 '+d.getDate()+' 日')(new Date(t))};
function hist(){const h=APP.hub(),c=ctxOf(APP,GS),L=(h.hs||[]).filter(x=>!hF||x.g===hF),fav=GS.map(g=>[g,c.pn(g.k)]).sort((a,b)=>b[1]-a[1])[0],D=h.dp||[],now=new Date,cal=[];for(let i=27;i>=0;i--){const d=new Date(now);d.setDate(d.getDate()-i);const k=d.getFullYear()*1e4+(d.getMonth()+1)*100+d.getDate();cal.push(`<i class="${D.includes(k)?'on':''}${i?'':' td'}"></i>`)}
 return hd('记录')+`<div class="bH"><div><b>${fmt(c.gn)}</b><span>局</span></div><div><b>${fmt(c.gw)}</b><span>赢</span></div><div><b>${c.gm>=60?(c.gm/60).toFixed(c.gm<600?1:0):c.gm}</b><span>${c.gm>=60?'小时':'分钟'}</span></div><div><b>${c.dn}</b><span>天</span></div></div><div class="bC"><small>最近 28 天</small><p>${cal.join('')}</p>${fav&&fav[1]?`<em>最常玩「${fav[0].n}」，${fav[1]} 局</em>`:''}</div>
 <div class="bFl"><button data-hf="" class="${hF?'':'on'}">全部</button>${GS.filter(g=>c.pn(g.k)).map(g=>`<button data-hf="${g.k}" class="${hF===g.k?'on':''}">${g.n}</button>`).join('')}</div>
 ${L.length?`<div class="bL hs">${L.slice(0,60).map(x=>{const g=GS.find(q=>q.k===x.g);return g?`<div>${th(x.g)}<div><small>${g.n}${x.m?'　'+x.m:''}</small><b>${x.x||'打完一局'}</b></div><div class="hR">${x.w<0?'':`<em class="${x.w?'w':''}">${x.w?'赢':'输'}</em>`}<span>${ago(x.t)}</span>${or('+'+x.o)}</div></div>`:''}).join('')}</div>`:`<div class="fE sm">${ic('clock')}<p>还没有记录。去玩一局，这里就会记下来。</p></div>`}`}
let hF='';
/* ---------- 等级 ---------- */
function level(){const i=HOW.info(),R=[];for(let l=i.l+1;l<=Math.min(100,i.l+8);l++){const t=TT().find(q=>q[0]===l);R.push([l,HOW.pay(l),t])}if(i.l<100&&!R.some(r=>r[2])){const t=TT().find(q=>q[0]>i.l);if(t)R.push([t[0],HOW.pay(t[0]),t])}
 return hd('等级')+`<div class="bV"><div class="sh"><b>${i.l}</b></div><strong>${i.t}</strong>${i.l>=100?bar(1,1,'满级了！'):bar(i.x,i.n,`${fmt(i.x)} / ${fmt(i.n)}`)}<p>${i.l>=100?'你就是真正的 Gary。':'玩哪个游戏都会涨，玩得越好涨得越快。最高 100 级'}</p></div>${i.l>=100?'':'<h3>升级送什么</h3>'}<div class="bR">${R.map(r=>`<div class="${r[2]?'big':''}"><b>${r[0]}<small>级</small></b>${r[2]?`<span>新称号<br><strong>${r[2][1]} ${r[2][2]}</strong></span>`:'<span></span>'}${or(r[1])}</div>`).join('')}</div>`}
/* ---------- 成就：新手、常玩、传奇 ---------- */
let mT=0;const mL=()=>{const c=ctxOf(APP,GS),h=APP.hub(),md_=h.md||{},mc=h.mc||{},M=MED.map((q,j)=>{const v=+q[3](c)||0,o=md_[j]||v>=q[4];return{q,v,o,j,c:mc[j]}}).filter(x=>x.o||!/大冒险|地图星/.test(x.q[1]));if(M.some(x=>x.o&&!md_[x.j]))APP.edit(h=>{h.md=h.md||{};for(const x of M)if(x.o)h.md[x.j]=1});return{c,M}};
const GN={hat:APP.HATS,bk:APP.BACKS,ch:APP.CHARS};
function medal(){const{c,M}=mL(),n=M.filter(x=>x.o).length,T_=['新手','常玩','传奇'],L=M.filter(x=>x.q[6]===mT);
 L.sort((a,b)=>(b.o&&!b.c)-(a.o&&!a.c)||!!a.c-!!b.c||b.v/b.q[4]-a.v/a.q[4]);
 return hd('成就',`<div class="bN">${ic('trophy')}${n} / ${M.length}</div>`)+`<div class="pTb" style="grid-template-columns:1fr 1fr 1fr">${T_.map((t,i)=>{const q=M.filter(x=>x.q[6]===i);return`<button data-mt="${i}" class="${mT===i?'on':''}${q.some(x=>x.o&&!x.c)?' dt':''}">${t}<small>${q.filter(x=>x.o).length}/${q.length}</small></button>`}).join('')}</div>`+(mT===2&&c.sb.length?`<h3>陀螺赛季</h3><div class="pM">${c.sb.slice(-8).reverse().map(b=>`<button class="ok" data-s="${b.m}_${b.i}">${ic('trophy')}<span>${b.m%100} 月</span></button>`).join('')}</div>`:'')+`<div class="bL">${L.map(x=>{const g=x.q[7],gi=g&&GN[g[0]].find(q=>q.k===g[1]);return`<div class="${x.c?'dn':x.o?'ok':''}"><i class="md${x.o?'':' no'} m${mT}">${ic(x.q[2])}</i><div><b>${x.q[0]}</b><small>${howTo(x.q,GS)}${gi?`<u class="gf">送「${gi.n}」</u>`:''}</small>${x.o?'':bar(x.v,x.q[4],`${fmt(Math.min(x.v,x.q[4]))} / ${fmt(x.q[4])}`)}</div>${x.c?'<s class="ok"></s>':x.o?`<button class="by" data-m="${x.j}">领 ${or(x.q[5])}</button>`:or(x.q[5])}</div>`}).join('')}</div>`}
/* ---------- 称号墙 ---------- */
function wall(){const c=ctxOf(APP,GS),L=titles(c),p=APP.hub().pf||{},lb=(HOW.TT||[]).filter(t=>t[0]<=c.lv).length-1,on=p.h!=null&&L[p.h]&&L[p.h].ok?p.h:lb,nT=(HOW.TT||[]).length,cell=(t,i)=>`<button data-h="${i}" class="t${t.t}${t.ok?'':' no'}${i===on?' on':''}"><i>${t.ok?t.e:ic('lock')}</i><b>${t.n}</b><small>${i===on?'戴着':t.ok?'点一下戴上':t.h}</small></button>`;
 return hd('称号墙',`<div class="bN">${L.filter(t=>t.ok).length} / ${L.length}</div>`)+`<div class="bNow"><small>现在戴着</small><b>${L[on].e} ${L[on].n}</b></div><h3>靠本事拿</h3><div class="bW">${L.slice(nT).map((t,i)=>cell(t,i+nT)).join('')}</div><h3>跟着等级来</h3><div class="bW">${L.slice(0,nT).map(cell).join('')}</div><p class="nt" style="text-align:center;margin-top:14px">戴上的称号，好友和排行榜都看得到</p>`}
const PG={task,level,medal,wall,hist};
function draw(k){const y=E.scrollTop;E.innerHTML=PG[pg]();E.dataset.p=pg;E.scrollTop=k?y:0}
function open(p,o={}){pg=p;from=o.from||null;if(o.tab)tab=o.tab;E.hidden=false;draw()}
const paid=(n,e)=>{APP.edit(h=>{h.w=(h.w||0)+n});win();onchange();draw(1);if(e){const s=document.createElement('div');s.className='bF';s.textContent='+'+fmt(n);const r=e.getBoundingClientRect();s.style.cssText=`left:${r.left+r.width/2}px;top:${r.top}px`;document.body.appendChild(s);setTimeout(()=>s.remove(),1000)}};
E.addEventListener('click',e=>{const b=e.target.closest('button');if(!b||b.disabled)return;const d=b.dataset,at={getBoundingClientRect:((r)=>()=>r)(b.getBoundingClientRect())};
 if(d.a==='x'){E.hidden=true;const f=from;from=null;f?f():onchange();return}
 if(d.t){tab=d.t;draw();return}
 if(d.mt!=null){mT=+d.mt;draw();return}if(d.hf!=null){hF=d.hf;draw(1);return}
 if(d.g){E.hidden=true;enter(d.g);return}
 if(d.go){if(d.go==='day'){tab='d';draw();return}if(d.go==='wall'){pg='wall';draw();return}E.hidden=true;goTo_(d.go);return}
 if(d.nb){const c=ctxOf(APP,GS),x=nbL(c).find(x=>x.q[0]===d.nb);if(x&&!x.c&&x.v>=x.q[4]){APP.edit(h=>{(h.nb=h.nb||{})[d.nb]=1});paid(x.q[5],at)}return}
 if(d.wk){const c=ctxOf(APP,GS),x=wkS(c).l.find(x=>x.q[0]===d.wk);if(x&&!x.c&&x.v>=x.q[4]){APP.edit(h=>{h.wk.c[d.wk]=1});paid(x.q[5],at)}return}
 if(d.a==='wbox'){const w=wkS(ctxOf(APP,GS));if(w.l.every(x=>x.c)&&!w.k.bx){APP.edit(h=>{h.wk.bx=1;h.wkn=(h.wkn||0)+1});paid(WX,at)}return}
 if(d.c){const o=APP.take(d.c);if(o)paid(o,at);return}
 if(d.a==='box'){if(APP.tasks().every(t=>t.c)&&!APP.hub().dt.bx){APP.edit(h=>{h.dt.bx=1;h.bxn=(h.bxn||0)+1});paid(BX,at)}return}
 if(d.m!=null){const h=APP.hub();if((h.md||{})[d.m]&&!(h.mc||{})[d.m]){APP.edit(h=>{h.mc=h.mc||{};h.mc[d.m]=1});const g=MED[d.m][7];paid(MED[d.m][5],at);if(g){APP.giveW(...g);const x=GN[g[0]].find(q=>q.k===g[1]);APP.reveal({n:x.n,t:'新皮肤',img:g[0]==='ch'?'av/'+g[1]+'.webp':'ui/w_'+g[1]+'.webp',r:2,d:'去「皮肤」穿上看看'})}}return}
 if(d.s){const[m,i]=d.s.split('_');APP.toast(`🏆 ${m.slice(0,4)} 年 ${+m.slice(4)} 月，打到${['木陀','铁陀','铜陀','银陀','金陀','钻陀','橘王'][i]}`);return}
 if(d.h!=null){if(b.classList.contains('no')){APP.toast('还没拿到：'+b.querySelector('small').textContent);return}APP.edit(h=>{h.pf=h.pf||{};h.pf.h=+d.h});win(1);draw(1);if(window.Acct&&Acct.user&&window.SOC)SOC.card('hub').catch(()=>{})}});
/* 有东西可以领：任务算任务的，成就算成就的 */
const ready=()=>{const{c,M}=mL(),L=APP.tasks(),W=wkS(c);return{task:L.some(t=>t.v>=t.n&&!t.c)||L.every(t=>t.c)&&!c.h.dt.bx||nbL(c).some(x=>!x.c&&x.v>=x.q[4])||W.l.some(x=>!x.c&&x.v>=x.q[4])||W.l.every(x=>x.c)&&!W.k.bx,medal:M.some(x=>x.o&&!x.c)}};
/* 首页左边那块小牌 */
const brief=()=>{const c=ctxOf(APP,GS),nb=nbL(c),L=APP.tasks();if(!nb.every(x=>x.c)){const d=nb.filter(x=>x.c).length,g=nb.find(x=>!x.c&&x.v>=x.q[4]),n=nb.find(x=>!x.c);return g?{go:1,t:'新手奖励可以领',s:g.q[1]}:{t:`新手任务 ${d}/${nb.length}`,s:n.q[1]}}const g=L.some(t=>t.v>=t.n&&!t.c),d=L.filter(t=>t.c).length;return g?{go:1,t:'任务做好了',s:'来领橘子'}:{t:`今天的任务 ${d}/${L.length}`,s:d===L.length?'都做完了':(L.find(t=>!t.c)||{}).t}};
return{open,ready,brief,get on(){return!E.hidden}}}
