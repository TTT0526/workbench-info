/* 任务、等级、成就、称号墙：各是各的页面，一页只讲一件事 */
import {MED,ctxOf} from './profile.js';
const TIER=l=>l>=50?3:l>=25?2:l>=12?1:0;
export function makeBooks({APP,GS,fmt,win,enter,onchange}){
const $=i=>document.getElementById(i),E=$('book'),ic=k=>`<x-i class="em" style="background-image:url(ui/${k}.webp)"></x-i>`,TT=()=>HOW.TT||[];
const hd=(t,r='')=>`<div class="hd"><button class="rb" data-a="x" aria-label="回去"><svg viewBox="0 0 24 24"><path d="M14.500 5 8 12l6.500 7"/></svg></button><h2>${t}</h2>${r}</div>`,bar=(v,n,t)=>`<span class="bB"><i style="width:${v>0?Math.max(5,Math.min(100,v/n*100)):0}%"></i><u>${t}</u></span>`,or=n=>`<em class="bO">${ic('orange')}${fmt(n)}</em>`;
let pg='',tab='d',from=null;
/* ---------- 任务 ---------- */
const left=()=>{const d=new Date,m=new Date(d.getFullYear(),d.getMonth(),d.getDate()+1)-d,h=Math.floor(m/36e5);return h?`${h} 小时后换新任务`:`${Math.max(1,Math.round(m/6e4))} 分钟后换新任务`};
function task(){const L=APP.tasks(),done=L.filter(t=>t.v>=t.n).length,all=L.every(t=>t.c),bx=APP.hub().dt.bx;let h;
 if(tab==='d')h=`<div class="bX${done===L.length&&!bx?' go':''}">${ic('gift')}<div><b>${bx?'今天的大礼收下了':`${['','一','两','三','四','五'][L.length]}个都做完，送大礼`}</b>${bar(done,L.length,`${done} / ${L.length}`)}</div>${bx?'<s class="ok"></s>':`<button class="by" data-a="box" ${all?'':'disabled'}>${or(400)}</button>`}</div>
 <div class="bL">${L.map(t=>{const g=GS.find(x=>x.k===t.k),ok=t.v>=t.n;return`<div class="${t.c?'dn':ok?'ok':''}"><i class="th" style="background-image:url(k-${t.k}.jpg)"></i><div><small>${g.n}</small><b>${t.t}</b>${bar(t.v,t.n,`${fmt(Math.min(t.v,t.n))} / ${fmt(t.n)}`)}</div>${t.c?'<s class="ok"></s>':ok?`<button class="by" data-c="${t.id}">领 ${or(t.o)}</button>`:`<div class="gt">${or(t.o)}<button class="by bl" data-g="${t.k}">去玩</button></div>`}</div>`}).join('')}</div><p class="nt" style="text-align:center;margin-top:14px">${left()}</p>`;
 else h=`<div class="bL">${GS.map(g=>({g,...APP.prog(g)})).sort((a,b)=>(a.go==null)-(b.go==null)||(b.v>0)-(a.v>0)||(b.v/(b.go||1))-(a.v/(a.go||1))).map(p=>`<div class="${p.go==null?'dn':''}"><i class="th" style="background-image:url(k-${p.g.k}.jpg)"></i><div><small>${p.g.n}　第 ${Math.min(5,p.n+1)} 颗星</small><b>${p.go==null?'五颗星全拿了':p.g.t(p.go)}</b>${bar(p.v,p.go||1,p.go==null?'完成':`${fmt(p.v)} / ${fmt(p.go)}`)}</div>${p.go==null?'<s class="ok"></s>':`<div class="gt">${or(APP.PAY[p.n])}<button class="by bl" data-g="${p.g.k}">去玩</button></div>`}</div>`).join('')}</div>`;
 return hd('任务')+`<div class="pTb two"><button data-t="d" class="${tab==='d'?'on':''}">今天</button><button data-t="l" class="${tab==='l'?'on':''}">长期</button></div>`+h}
/* ---------- 等级 ---------- */
function level(){const i=HOW.info(),R=[];for(let l=i.l+1;l<=i.l+8;l++){const t=TT().find(q=>q[0]===l);R.push([l,HOW.pay(l),t])}if(!R.some(r=>r[2])){const t=TT().find(q=>q[0]>i.l);if(t)R.push([t[0],HOW.pay(t[0]),t])}
 return hd('等级')+`<div class="bV"><div class="sh"><b>${i.l}</b></div><strong>${i.t}</strong>${bar(i.x,i.n,`${fmt(i.x)} / ${fmt(i.n)}`)}<p>玩哪个游戏都会涨，玩得越好涨得越快</p></div><h3>升级送什么</h3><div class="bR">${R.map(r=>`<div class="${r[2]?'big':''}"><b>${r[0]}<small>级</small></b>${r[2]?`<span>新称号<br><strong>${r[2][1]} ${r[2][2]}</strong></span>`:'<span></span>'}${or(r[1])}</div>`).join('')}</div>`}
/* ---------- 成就 ---------- */
function medal(){const c=ctxOf(APP,GS),h=APP.hub(),md=h.md||{},mc=h.mc||{},M=MED.map((q,j)=>{const v=q[3](c),o=md[j]||v>=q[4];return{q,v,o,j,c:mc[j]}}).filter(x=>x.o||!/大冒险/.test(x.q[1])),n=M.filter(x=>x.o).length;if(M.some(x=>x.o&&!md[x.j]))APP.edit(h=>{h.md=h.md||{};for(const x of M)if(x.o)h.md[x.j]=1});
 M.sort((a,b)=>(b.o&&!b.c)-(a.o&&!a.c)||!!a.c-!!b.c||b.v/b.q[4]-a.v/a.q[4]);
 return hd('成就',`<div class="bN">${ic('trophy')}${n} / ${M.length}</div>`)+(c.sb.length?`<h3>陀螺赛季</h3><div class="pM">${c.sb.slice(-8).reverse().map(b=>`<button class="ok" data-s="${b.m}_${b.i}">${ic('trophy')}<span>${b.m%100} 月</span></button>`).join('')}</div>`:'')+`<div class="bL" ${c.sb.length?'style="margin-top:14px"':''}>${M.map(x=>`<div class="${x.c?'dn':x.o?'ok':''}"><i class="md${x.o?'':' no'}">${ic(x.q[2])}</i><div><b>${x.q[0]}</b><small>${x.q[1]}</small>${x.o?'':bar(x.v,x.q[4],`${fmt(Math.min(x.v,x.q[4]))} / ${fmt(x.q[4])}`)}</div>${x.c?'<s class="ok"></s>':x.o?`<button class="by" data-m="${x.j}">领 ${or(x.q[5]||200)}</button>`:or(x.q[5]||200)}</div>`).join('')}</div>`}
/* ---------- 称号墙 ---------- */
function wall(){const l=HOW.info().l,p=APP.hub().pf||{},T_=TT(),best=T_.filter(t=>t[0]<=l).length-1,on=p.h!=null&&T_[p.h]&&T_[p.h][0]<=l?p.h:best;
 return hd('称号墙',`<div class="bN">${best+1} / ${T_.length}</div>`)+`<div class="bNow"><small>现在戴着</small><b>${T_[on][1]} ${T_[on][2]}</b></div><div class="bW">${T_.map((t,i)=>{const o=t[0]<=l;return`<button data-h="${i}" class="t${TIER(t[0])}${o?'':' no'}${i===on?' on':''}"><i>${o?t[1]:ic('lock')}</i><b>${t[2]}</b><small>${i===on?'戴着':o?'点一下戴上':t[0]+' 级拿到'}</small></button>`}).join('')}</div><p class="nt" style="text-align:center;margin-top:14px">戴上的称号，好友和排行榜都看得到</p>`}
const PG={task,level,medal,wall};
function draw(k){const y=E.scrollTop;E.innerHTML=PG[pg]();E.dataset.p=pg;E.scrollTop=k?y:0}
function open(p,o={}){pg=p;from=o.from||null;if(o.tab)tab=o.tab;E.hidden=false;draw()}
const paid=(n,e)=>{APP.edit(h=>{h.w=(h.w||0)+n});win();onchange();draw(1);if(e){const s=document.createElement('div');s.className='bF';s.textContent='+'+fmt(n);const r=e.getBoundingClientRect();s.style.cssText=`left:${r.left+r.width/2}px;top:${r.top}px`;document.body.appendChild(s);setTimeout(()=>s.remove(),1000)}};
E.addEventListener('click',e=>{const b=e.target.closest('button');if(!b||b.disabled)return;const d=b.dataset,at={getBoundingClientRect:((r)=>()=>r)(b.getBoundingClientRect())};
 if(d.a==='x'){E.hidden=true;const f=from;from=null;f?f():onchange();return}
 if(d.t){tab=d.t;draw();return}
 if(d.g){E.hidden=true;enter(d.g);return}
 if(d.c){const o=APP.take(d.c);if(o)paid(o,at);return}
 if(d.a==='box'){if(APP.tasks().every(t=>t.c)&&!APP.hub().dt.bx){APP.edit(h=>{h.dt.bx=1});paid(400,at)}return}
 if(d.m!=null){const h=APP.hub();if((h.md||{})[d.m]&&!(h.mc||{})[d.m]){APP.edit(h=>{h.mc=h.mc||{};h.mc[d.m]=1});paid(MED[d.m][5]||200,at)}return}
 if(d.s){const[m,i]=d.s.split('_');APP.toast(`🏆 ${m.slice(0,4)} 年 ${+m.slice(4)} 月，打到${['木陀','铁陀','铜陀','银陀','金陀','钻陀','橘王'][i]}`);return}
 if(d.h!=null){if(b.classList.contains('no')){APP.toast(`到 ${TT()[d.h][0]} 级就能拿到`);return}APP.edit(h=>{h.pf=h.pf||{};h.pf.h=+d.h});win(1);draw(1);if(window.Acct&&Acct.user&&window.SOC)SOC.card('hub').catch(()=>{})}});
/* 有东西可以领：任务算任务的，成就算成就的 */
const ready=()=>{const L=APP.tasks(),h=APP.hub(),c=ctxOf(APP,GS);return{task:L.some(t=>t.v>=t.n&&!t.c)||L.every(t=>t.c)&&!h.dt.bx,medal:MED.some((q,j)=>!(h.mc||{})[j]&&((h.md||{})[j]||q[3](c)>=q[4]))}};
return{open,ready,get on(){return!E.hidden}}}
