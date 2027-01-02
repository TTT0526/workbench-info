/* 设定：声音、画面、好友提醒、帮助、账号、关于。改了马上生效，不用按确定 */
import {NEWS} from './news.js';
export function makeSett({APP,GS,dlg,beep,watch,mute,prof,pals,...o}){
const E=document.getElementById('sett'),ic=k=>`<x-i class="em" style="background-image:url(ui/${k}.webp)"></x-i>`,back=a=>`<div class="hd"><button class="rb" data-a="${a}" aria-label="回去"><svg viewBox="0 0 24 24"><path d="M14.500 5 8 12l6.500 7"/></svg></button><h2>`;
let pg='',muted=localStorage.getItem('gm')==='1';
const sw=(k,t,v,d='')=>`<button class="sW" data-sw="${k}" role="switch" aria-checked="${!!v}"><span>${t}${d?`<small>${d}</small>`:''}</span><em class="${v?'on':''}"></em></button>`,sl=(k,t,i)=>`<label class="sL">${ic(i)}<span>${t}</span><input type="range" min="0" max="100" step="5" value="${APP.opt(k)}" data-sl="${k}" aria-label="${t}"><b>${APP.opt(k)}</b></label>`,go=(a,t,r='›')=>`<button data-a="${a}"><span>${t}</span><i>${r}</i></button>`;
const PG={
 '':()=>{const u=window.Acct&&Acct.user,m=APP.opt('msg');return back('x')+`设定</h2></div>
 <h3>声音</h3><div class="ls">${sw('snd','声音',!muted)}${sl('mus','音乐','mute0')}${sl('sfx','音效','horn')}${sw('vib','震动',APP.opt('vib'),'撞到、赢了的时候手机会震一下')}</div>
 <h3>画面</h3><div class="ls">${sw('lp','省电模式',APP.hub().lp,'手机发热、卡顿就打开')}${sw('shk','画面摇晃',APP.opt('shk'),'容易头晕就关掉')}</div>
 <h3>好友</h3><div class="ls"><div class="sG"><span>玩游戏时的提醒</span><div>${[[1,'全部'],[2,'只要邀请'],[0,'不要']].map(x=>`<button data-msg="${x[0]}" class="${m===x[0]?'on':''}">${x[1]}</button>`).join('')}</div></div>${go('pals','隐藏在线、拉黑名单')}${go('rules','聊天规则',window.RULES&&RULES.ok()?'已同意 ›':'还没同意 ›')}</div>
 <h3>帮助</h3><div class="ls">${go('tut','重看教学')}${go('story','重看故事')}${go('bug','回报问题')}</div>
 <h3>账号</h3><div class="ls">${go('prof',u?String(u.n).replace(/[<>&"]/g,''):'登录 / 注册',u?'我的主页 ›':'进度不会丢 ›')}</div>
 <h3>关于</h3><div class="ls">${go('news','更新内容',NEWS[0].v+' ›')}${sw('rest','玩久了提醒休息',!APP.hub().nr,'连续玩 45 分钟，打完那局会提醒')}<a href="https://ttt0526.github.io/workbench-info/gary-privacy.html" target="_blank" rel="noopener"><span>隐私说明</span><i>›</i></a></div><p class="nt" style="text-align:center;margin-top:16px">Gary 的世界　${NEWS[0].v}<br>没有广告。大部分东西都能用橘子换。</p>`},
 story:()=>back('bk')+`重看故事</h2></div><div class="ls">${[['intro','Gary 的世界'],...GS.map(g=>[g.k,g.n])].map(x=>`<button data-w="${x[0]}"><span>${x[1]}</span><i>›</i></button>`).join('')}</div>`,
 tut:()=>back('bk')+`重看教学</h2></div><p class="nt" style="margin-bottom:12px">点一个，下次进去就会重新带你一遍。进度不会少。</p><div class="ls">${GS.map(g=>`<button data-tu="${g.k}"><span>${g.n}</span><i>›</i></button>`).join('')}</div>`,
 news:()=>back('bk')+`更新内容</h2></div>${NEWS.map((n,i)=>`<div class="nW"><b>${n.v}</b><small>${n.d}</small>${n.s?`<p>${n.s}</p>`:''}<ul>${n.l.map(x=>`<li>${x}</li>`).join('')}</ul></div>`).join('')}`};
const draw=()=>{const y=E.scrollTop;E.innerHTML=PG[pg]();E.scrollTop=draw.k===pg?y:0;draw.k=pg};
E.addEventListener('input',e=>{const k=e.target.dataset.sl;if(!k)return;const v=+e.target.value;APP.opt(k,v);e.target.nextElementSibling.textContent=v});
E.addEventListener('change',e=>{if(e.target.dataset.sl==='sfx')APP.sfx('coin')});
E.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const d=b.dataset;
 if(d.sw){const k=d.sw;if(k==='snd'){muted=!muted;mute(muted)}else if(k==='lp'){APP.edit(h=>{h.lp=h.lp?0:1});location.reload();return}else if(k==='rest')APP.edit(h=>{h.nr=h.nr?0:1});else{APP.opt(k,APP.opt(k)?0:1);if(k==='vib'&&APP.opt('vib'))try{navigator.vibrate(40)}catch(e){}}APP.sfx('tap');draw();return}
 if(d.msg!=null){APP.opt('msg',+d.msg);APP.sfx('tap');draw();return}
 if(d.w){E.hidden=true;pg='';watch(d.w);return}
 if(d.tu){for(const q of['','_h','_w'])APP.raw.del('gseen_'+d.tu+q);APP.edit(h=>{(h.rt=h.rt||{})[d.tu]=1});APP.toast('好，下次进去会再教一遍');return}
 const a=d.a;APP.sfx(a==='x'||a==='bk'?'back':'tap');if(a==='x')E.hidden=true;else if(a==='bk'){pg='';draw()}else if(a==='prof'){E.hidden=true;prof()}else if(a==='pals'){E.hidden=true;pals()}else if(a==='rules'){if(window.RULES)RULES.view().then(draw)}else if(a==='bug')PROF.bug();else if(PG[a]){pg=a;draw()}});
return{open(p=''){pg=p;muted=localStorage.getItem('gm')==='1';E.hidden=false;draw()},draw}}
