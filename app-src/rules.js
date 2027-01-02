/* 聊天规则：第一次要发东西给别人之前，先看规则、按同意。不同意一样能玩，只是不能发。
   选择记在 ahub.rule 里，跟着账号走，换手机也在。规则的内容有大改，就把 VER 加一，大家会再看一次。
   RULES.ok()     同意了没
   RULES.ask(w)   还没同意就打开来问，回 true / false。w：chat 聊天，name 取名字
   RULES.first()  从来没问过才打开（选过「不同意」就不再自己跳出来）
   RULES.view()   在设定里重看
   同意以后会发一个 gary-rule 事件，聊天的输入栏靠它解锁 */
(()=>{
if(window.RULES)return;
const VER=1,U=APP.me?'../':'',rec=()=>{const r=APP.hub().rule;return r&&r.v===VER?r:null},ok=()=>{const r=rec();return!!(r&&r.ok)};
const save=y=>{APP.edit(h=>{h.rule={v:VER,ok:y?1:0,t:Date.now()}});dispatchEvent(new Event('gary-rule'))};
const L=[
 ['chat','好好说话','不骂人、不嘲笑、不威胁，别人不想聊就不要一直烦他。'],
 ['no','不发色情和血腥','色情、暴力、吓人的都不行，用暗号也不行。跟未成年人有关的色情内容，绝对禁止。'],
 ['heart','不歧视别人','不拿种族、宗教、国家、性别、长相或身体状况来攻击人。'],
 ['lock','保护好自己','不说真名、电话、地址、学校，也不问别人要。不跟只在游戏里认识的人见面。'],
 ['horn','不骗人、不打广告','不骗橘子、不骗钱、不骗密码，不假装是别人或官方，不一直重复发。'],
 ['bomb','不碰违法和危险的事','毒品、赌博、武器都不聊，也不可以叫人伤害自己或别人。']];
const W={chat:['第一次聊天前，先看一下','不同意也能照样玩、跟好友一起玩，只是不能聊天、发语音和表情。'],name:['名字大家都看得到，取名前先看一下','不同意就先不取名字，游戏照样能玩。']};
const css=document.createElement('style');css.textContent=`
#rl{--rf:"PingFang SC","HarmonyOS Sans SC","Microsoft YaHei",system-ui,sans-serif;position:fixed;inset:0;z-index:395;display:grid;grid-template:minmax(0,1fr)/minmax(0,1fr);place-items:center;padding:max(12px,env(safe-area-inset-top)) 12px max(12px,env(safe-area-inset-bottom));background:rgba(20,10,32,.72);font-family:var(--rf);touch-action:manipulation;pointer-events:auto}
#rl *{box-sizing:border-box}#rl>div{width:min(440px,100%);max-height:100%;display:flex;flex-direction:column;background:linear-gradient(#fffaf0,#ffeccb);border:4px solid #8a4a1a;border-radius:22px;overflow:hidden;color:#4a2a12;box-shadow:0 10px 0 rgba(0,0,0,.3);animation:rlp .24s cubic-bezier(.2,1.3,.4,1)}@keyframes rlp{from{transform:scale(.86);opacity:0}}
#rl header{flex:none;display:flex;align-items:center;gap:10px;margin:0;padding:10px 12px;background:linear-gradient(#ffb03a,#f0801a);color:#fff;text-align:left}#rl header i{flex:none;width:46px;height:46px;border-radius:50%;border:2.5px solid #fff;background:#ffe3ae center/cover}#rl header div{flex:1;min-width:0}
#rl h2{margin:0;padding:0;font:900 21px/1.25 var(--rf);letter-spacing:0;color:#fff;text-align:left;text-shadow:0 1.5px 2px rgba(90,40,0,.6);-webkit-text-stroke:0;transform:none;animation:none}#rl header small{display:block;font:800 13px/1.35 var(--rf);color:#fff;opacity:1;text-shadow:0 1px 2px rgba(90,40,0,.6)}
#rl .rX{flex:none;width:44px;height:44px;padding:0;border:0;border-radius:12px;background:#d9482f;color:#fff;font:900 18px/1 system-ui;cursor:pointer}
#rl .rB{flex:1 1 auto;min-height:0;overflow:hidden auto;padding:12px 14px 4px;-webkit-overflow-scrolling:touch;touch-action:pan-y;overscroll-behavior:contain;text-align:left}
#rl p{margin:0 0 10px;padding:0;font:700 14.5px/1.55 var(--rf);color:#5a3a1e;text-align:left;text-shadow:none}#rl p b{color:#b8460f}
#rl ul{list-style:none;margin:0 0 11px;padding:0;display:grid;gap:7px}#rl li{display:flex;align-items:center;gap:10px;margin:0;padding:8px 11px 8px 9px;background:#fff;border:2.5px solid #e8cfa0;border-radius:15px;text-align:left}#rl li i{flex:none;width:36px;height:36px;background:center/contain no-repeat}#rl li b{display:block;font:900 15.5px/1.3 var(--rf);color:#4a2a12}#rl li span{display:block;font:700 13.5px/1.45 var(--rf);color:#6b4a2c}
#rl footer{flex:none;margin:0;padding:10px 14px 12px;background:#ffe3ae;border-top:2.5px solid #e2b878;text-align:center}#rl footer small{display:block;margin:0 0 9px;font:700 12.5px/1.45 var(--rf);color:#6b4526}#rl footer div{display:flex;gap:9px}
#rl footer button{flex:1;min-width:0;height:50px;padding:0 6px;border:0;border-radius:15px;font:900 17px/1 var(--rf);white-space:nowrap;cursor:pointer;touch-action:manipulation}#rl .rY{flex:1.7;color:#fff;background:linear-gradient(#6cd04a,#3a9a2c);box-shadow:0 4px 0 #22681a;text-shadow:0 1.5px 0 rgba(0,0,0,.25)}#rl .rN{color:#6b4526;background:linear-gradient(#f7e3bf,#e3c48c);box-shadow:0 4px 0 #a37c40}#rl footer button:active{transform:translateY(3px);box-shadow:none}
@media(orientation:landscape) and (max-height:520px){#rl{padding-top:8px;padding-bottom:8px;padding-left:max(12px,env(safe-area-inset-left));padding-right:max(12px,env(safe-area-inset-right))}#rl>div{width:min(780px,100%)}#rl header{padding:6px 10px}#rl header i{width:38px;height:38px}#rl .rB{padding-top:9px}#rl ul{grid-template-columns:1fr 1fr}#rl footer{display:flex;align-items:center;gap:12px;padding:8px 12px 10px;text-align:left}#rl footer small{flex:1;margin:0}#rl footer div{flex:1.25}#rl footer button{height:46px}}`;
document.head.appendChild(css);
let box=null,wait=null;
/* 关掉或按「不同意」都算没同意；已经同意的人只是重看，关掉不会改变 */
function open(w){return new Promise(r=>{const a=ok(),t=W[w]||W.chat,e=box=document.createElement('div');e.id='rl';e.setAttribute('role','dialog');e.setAttribute('aria-modal','true');e.setAttribute('aria-label','聊天规则');
 e.innerHTML=`<div><header><i style="background-image:url(${U}av/gary.webp)"></i><div><h2>聊天规则</h2><small>${a?'你已经同意了，随时可以再看':t[0]}</small></div><button class="rX" aria-label="关掉">✕</button></header>
 <div class="rB"><p>你发给别人的东西都要照这些规则：<b>打字、语音、表情、贴图</b>，还有大家看得到的<b>名字</b>。对好友和陌生人都一样。</p><ul>${L.map(x=>`<li><i style="background-image:url(${U}ui/${x[0]}.webp)"></i><div><b>${x[1]}</b><span>${x[2]}</span></div></li>`).join('')}</ul>
 <p><b>有人这样对你：</b>在「好友」打开跟他的聊天，按右上角的齿轮，就能举报或拉黑。</p><p><b>不照规则：</b>脏话、网址和电话号码会自动遮掉。被举报的话我们会看，严重的会停用账号。</p></div>
 <footer>${a?'':`<small>${t[1]}</small>`}<div>${a?'<button class="rY">知道了</button>':'<button class="rN">不同意</button><button class="rY">我同意，会遵守</button>'}</div></footer></div>`;
 for(const v of['pointerdown','pointerup','pointermove','touchstart','touchend','touchmove','mousedown','keydown','keyup','click'])e.addEventListener(v,x=>x.stopPropagation(),{passive:true});
 const end=y=>{if(box!==e)return;box=null;e.remove();if(!a)save(y);r(a||y)};
 e.querySelector('.rY').addEventListener('click',()=>{APP.sfx&&APP.sfx('get');end(true)});e.querySelector('.rX').addEventListener('click',()=>end(false));const n=e.querySelector('.rN');if(n)n.addEventListener('click',()=>end(false));
 const f=document.activeElement;if(f&&f.blur)f.blur();document.body.appendChild(e)})}
const show=w=>wait||(wait=open(w).finally(()=>{wait=null}));
window.RULES={ok,ask:w=>ok()?Promise.resolve(true):show(w),first:w=>rec()?Promise.resolve(ok()):show(w),view:()=>show('chat'),get asked(){return!!rec()}};
/* 聊天窗比这个文件先准备好的话，叫它再看一次 */
dispatchEvent(new Event('gary-rule'))})();
