/* ---------- 回合中间：换一颗，或换一个零件 ---------- */
import {$,esc,ic,S,save,lvs,nameOf,autoName,pic,thumb,SX,PARTS,SET,typeOf} from './ctx.js';
import {SLOT,TY,RAR,BEAT,bars,ULT,WALK} from './rules.js';
let Q=null;export const midOpen=()=>!!Q;
/* o={sc,rd,foe:{n,p},b 现在这颗,sec 限时} → 选好的那颗 */
export function mid(o){return new Promise(r=>{Q={...o,b:JSON.parse(JSON.stringify(o.b)),s:-1,r,T:o.sec||0};draw();$('mid').hidden=false;$('ml').scrollTop=0;if(o.sec)Q.iv=setInterval(()=>{Q.T-=.25;const e=$('mdt');if(e)e.textContent=Math.max(0,Math.ceil(Q.T));if(Q.T<=0)ok()},250)})}
export function midClose(){if(!Q)return;clearInterval(Q.iv);$('mid').hidden=true;const q=Q;Q=null;q.r(null)}
function ok(){if(!Q)return;clearInterval(Q.iv);$('mid').hidden=true;const q=Q;Q=null;q.r(q.b)}
const tyB=p=>{const t=typeOf(p);return`<u style="background:${TY[t].c}">${TY[t].n}</u>`};
function draw(){const q=Q,p=q.b.p,a=typeOf(p),b=typeOf(q.foe.p),adv=BEAT[a]===b?`<em class="up">通常${TY[a].s}比较会赢${TY[b].s}</em>`:BEAT[b]===a?`<em class="dn">${TY[b].s}比较会赢${TY[a].s}，换换看？</em>`:'';
 $('ml').innerHTML=`<div class="msc"><b>${q.sc[0]}</b><span>${q.t||`第 ${q.rd} 回合打完`}<small>先拿 3 分就赢</small></span><b class="f">${q.sc[1]}</b></div>
 <div class="mvs"><div><img alt="" src="${thumb(p,q.b.s||0)}"><b>${esc(q.b.n||autoName(p))}</b>${tyB(p)}</div><i>VS</i><div><img alt="" src="${thumb(q.foe.p,q.foe.s||0)}"><b>${esc(q.foe.n)}</b>${tyB(q.foe.p)}</div></div>${adv?`<p class="adv">${adv}</p>`:''}
 <h3>换一颗上场</h3><div class="mtp">${S.tp.map((t,i)=>`<button data-t="${i}" class="${t.p.join()===p.join()?'on':''}"><img alt="" src="${thumb(t.p,t.s||0)}"><b>${esc(nameOf(t))}</b></button>`).join('')}</div>
 <h3>或只换一个零件</h3><div class="msl">${SLOT.map((x,s)=>`<button data-s="${s}" class="${q.s===s?'on':''}"><i class="pc" style="${pic(s*16+p[s])}"></i><b>${x.n}</b></button>`).join('')}</div>
 ${q.s>=0?`<div class="mpt">${PARTS[q.s].filter(x=>S.pt[x.id]).sort((x,y)=>y.r-x.r).map(x=>`<button data-p="${x.i}" class="pt r${x.r} ${p[q.s]===x.i?'on':''}" style="--k:${RAR[x.r].c}"><i class="pc" style="${pic(x.id)}"></i><b>${x.n}</b><small>${q.s===0?ULT[x.i].n:q.s===4?WALK[x.o.k].n:x.r?RAR[x.r].n:'普通'}</small></button>`).join('')}</div>`:''}`;
 $('mgo').innerHTML=`下一回合！${q.sec?`<small id="mdt">${Math.ceil(q.T)}</small>`:''}`}
$('ml').addEventListener('click',e=>{const b=e.target.closest('button');if(!b||!Q)return;let to=0;const d=b.dataset,y=$('ml').scrollTop,xs=[...$('ml').querySelectorAll('.mtp,.mpt')].map(e=>e.scrollLeft);if(d.t!=null){Q.b=JSON.parse(JSON.stringify(S.tp[+d.t]));SX.clack(SET[Q.b.p[1]].m,.7)}else if(d.s!=null){Q.s=Q.s===+d.s?-1:+d.s;to=Q.s>=0;SX.tap()}else if(d.p!=null){Q.b.p[Q.s]=+d.p;Q.b.n='';SX.clack(SET[+d.p].m,.8)}draw();$('ml').scrollTop=y;[...$('ml').querySelectorAll('.mtp,.mpt')].forEach((e,i)=>e.scrollLeft=xs[i]||0);/* 点开一个部位：把那一排零件滑到看得到的地方 */if(to){const e=$('ml').querySelector('.mpt'),m=$('ml'),k=e.getBoundingClientRect().bottom-m.getBoundingClientRect().bottom;if(k>0)m.scrollTop+=k}});
$('mgo').addEventListener('click',()=>{SX.ready();ok()});
