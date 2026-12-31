/* 皮肤：一个地方买，全部游戏都能穿。上面是 3D 试穿（画面由首页负责），下面挑 */
const RN=['角色','帽子','背饰'],KS=['ch','hat','bk'];
export function makeSkins({APP,fmt,win,beep,onlook,onclose}){
const E=document.getElementById('skin'),ic=k=>`<x-i class="em" style="background-image:url(ui/${k}.webp)"></x-i>`,or=n=>`<em class="bO">${ic('orange')}${fmt(n)}</em>`;
let tab=0,tr={};/* tr：正在试穿的，角色、帽子、背饰可以一起搭 */
const pic=(k,v)=>k==='ch'?`av/${v}.webp`:v?`ui/w_${v}.webp`:'ui/no.webp',cur=()=>({...APP.look(),...tr});
function draw(keep){const k=KS[tab],o=APP.own(),l=APP.look(),w=APP.hub().w||0,sel=tr[k]??l[k],x=APP.WL[k].find(q=>q.k===sel)||APP.WL[k][0],has=o[k].includes(x.k),on=l[k]===x.k,g=E.querySelector('.kG'),y=keep&&g?g.scrollTop:0;
 E.innerHTML=`<div class="kT"><button class="rb" data-a="x" aria-label="回去"><svg viewBox="0 0 24 24"><path d="M14.500 5 8 12l6.500 7"/></svg></button><h2>皮肤</h2><div id="wal2"><i class="or"></i>${fmt(w)}</div></div>
 <div class="kP"><div class="kB">${RN.map((n,i)=>`<button data-t="${i}" class="${i===tab?'on':''}">${ic(['who','hat','shirt'][i])}${n}<small>${o[KS[i]].length-(i?1:0)}/${APP.WL[KS[i]].length-(i?1:0)}</small></button>`).join('')}</div>
 <div class="kG">${APP.WL[k].map(q=>{const h=o[k].includes(q.k);return`<button data-v="${q.k}" class="${q.k===sel?'on':''}${h?' ok':''}"><i style="background-image:url(${pic(k,q.k)})"></i><b>${q.n}</b>${l[k]===q.k?'<small class="w">穿着</small>':h?'<small>有了</small>':or(q.p)}</button>`}).join('')}</div>
 <div class="kF"><p>${x.d||(has?'全部游戏都会穿着它。':'买了，全部游戏都能穿。')}</p>${on?`<button class="by" disabled>正在穿</button>`:has?`<button class="by" data-a="wear">${x.k?'穿上':'脱掉'}</button>`:w>=x.p?`<button class="by" data-a="buy">买　${or(x.p)}</button>`:`<button class="by" data-a="more">还差 ${or(x.p-w)}</button>`}</div><p class="kN">更多角色和造型，之后的版本慢慢来。</p></div>`;if(keep)E.querySelector('.kG').scrollTop=y}
function open(){tr={};E.hidden=false;APP.edit(h=>{h.vs=1});draw();onlook(cur())}
E.addEventListener('click',e=>{const b=e.target.closest('button');if(!b||b.disabled)return;const d=b.dataset,k=KS[tab];
 if(d.a==='x'){E.hidden=true;tr={};onlook(APP.look());onclose();return}
 if(d.t){tab=+d.t;beep(620,.06);draw();onlook(cur());return}
 if(d.v!=null){tr[k]=d.v;beep(700,.07);draw(1);onlook(cur(),k);return}
 if(d.a==='wear'){APP.wear(k,tr[k]??APP.look()[k]);delete tr[k];win(1);draw(1);onlook(cur(),k,1);push();return}
 if(d.a==='more'){APP.toast('去「任务」做任务，或多玩几局就有了');return}
 if(d.a==='buy'){const x=APP.WL[k].find(q=>q.k===tr[k]);if(!x||APP.buyW(k,x.k)!==1)return;delete tr[k];draw(1);onlook(cur(),k,1);APP.reveal({n:x.n,t:['新角色','新帽子','新背饰'][tab],img:pic(k,x.k),r:x.p>=1500?3:x.p>=800?2:1,d:'已经穿上了，全部游戏都看得到'});push()}});
const push=()=>{if(window.Acct&&Acct.user&&window.SOC)SOC.card('hub').catch(()=>{})};
return{open,get on(){return!E.hidden},cur}}
