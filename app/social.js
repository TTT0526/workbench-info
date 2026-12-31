/* 好友系统的底层：名片、在线状态、好友、聊天、礼物、亲密度、绑定。
   每个页面都载入，画面只在岛上（friends.js）。聊天只能发现成的句子和贴图，服务器的规则也只收编号。 */
(()=>{
const DB='https://gary-1ca20-default-rtdb.asia-southeast1.firebasedatabase.app',T={'.sv':'timestamp'},R=APP.raw;
const J=x=>{try{return JSON.parse(x)}catch(e){return null}},ME=()=>window.Acct&&Acct.user,day=()=>{const d=new Date;return d.getFullYear()*1e4+(d.getMonth()+1)*100+d.getDate()};
let off=+((J(R.get('gsoc'))||{}).off)||0,shut=0,D=null,me=null;/* shut：规则还没发布 */
async function q(m,p,v,ka){const t=await Acct.token();if(!t)throw new Error('out');const c=new AbortController(),w=setTimeout(()=>c.abort(),12000);let r;try{const[p0,qs]=p.split('?');r=await fetch(`${DB}/${p0}.json?${qs?encodeURI(qs)+'&':''}auth=${encodeURIComponent(t)}`,{method:m,body:v===undefined?undefined:JSON.stringify(v),cache:'no-store',signal:c.signal,keepalive:!!ka})}catch(e){const x=new Error('net');x.net=1;throw x}finally{clearTimeout(w)}const j=await r.json().catch(()=>null);if(!r.ok){const x=new Error('no');x.no=1;throw x}return j}
const now=()=>Date.now()+off,pid=(a,b)=>a<b?a+'/'+b:b+'/'+a,id=()=>Date.now().toString(36)+Math.random().toString(36).slice(2,6);
/* 等级不靠游戏页面也算得出来 */
const lvl=()=>{try{return Math.max(1,Math.min(999,window.HOW&&HOW.lv?HOW.lv():(J(R.get('gsoc'))||{}).l||1))}catch(e){return 1}};
const mem=f=>{const s=J(R.get('gsoc'))||{};if(f){f(s);R.set('gsoc',JSON.stringify(s))}return s};
const PF=()=>(J(R.get('ahub'))||{}).pf||{},ST_=()=>APP.GS.reduce((a,g)=>a+APP.prog(g).n,0);let ex=1;
const chr=()=>{const a=PF().a;if(a&&/^[a-z]{2,12}$/.test(a))return a;const c=(J(R.get('gpsave'))||{}).ch||'';return/^[a-z]{2,12}$/.test(c)?c:'gary'};
const AB='ABCDEFGHJKLMNPQRSTUVWXYZ23456789',code=()=>[...crypto.getRandomValues(new Uint8Array(6))].map(x=>AB[x%AB.length]).join('');
/* 自己的名片。第一次先拿一个好友码；t 用服务器时间，顺便对时 */
async function card(g,f){const u=ME();if(!u||shut)return null;const s=mem();if(s.inv&&!f&&s.uid===u.uid&&s.k)return me={uid:u.uid,k:s.k,n:u.n,l:lvl(),c:chr(),t:1};if(!me||me.uid!==u.uid){let k=s.uid===u.uid?s.k:'';if(!k){const o=await q('GET','u/'+u.uid);k=o&&o.k}for(let i=0;!k&&i<5;i++){const c=code();try{await q('PUT','fc/'+c,u.uid);k=c}catch(e){if(e.net)throw e;if(i>1){shut=1;throw e}}}me={uid:u.uid,k};mem(s=>{s.uid=u.uid;s.k=k})}
 const l=lvl();mem(s=>{s.l=l});const v={n:u.n,l,c:chr(),k:me.k,g:s.inv?'':g,t:T};if(s.b)v.b=s.b;if(ex){const p=PF();v.f=+p.f||0;v.s=+p.s||0;v.q=+p.b||0;v.h=p.h==null?-1:+p.h;v.x=ST_()}let o;try{o=await q('PUT','u/'+u.uid,v)}catch(e){if(e.no){if(ex){/* 云端规则还没更新：先不带头像框、签名这些 */ex=0;return card(g)}if(s.b){mem(s=>{delete s.b});return card(g)}shut=1}throw e}off=o.t-Date.now();mem(s=>{s.off=off});me={...me,...o,uid:u.uid};return me}
const where=()=>APP.me?APP.me.k:'hub',beat=()=>{if(!document.hidden&&ME())card(where()).then(look).catch(()=>{})};
const bye=()=>{const u=ME();if(!u||!me||!me.t||shut||mem().inv)return;q('PATCH','u/'+u.uid,{g:'',t:T},1).catch(()=>{})};
/* 有没有人找我：申请和未读，一次看完 */
let N={fr:{},nb:{}};async function look(){const u=ME();if(!u||shut)return N;const[a,b]=await Promise.all([q('GET','fr/'+u.uid),q('GET','nb/'+u.uid)]);/* 互相都发过申请：一边同意就成了好友，另一张没用的申请要撕掉 */if(a){const f=await q('GET','fs/'+u.uid).catch(()=>null)||{};for(const k in a)if(f[k]){delete a[k];q('DELETE','fr/'+u.uid+'/'+k).catch(()=>{})}}N={fr:a||{},nb:b||{}};const n=Object.keys(N.fr).length+Object.keys(N.nb).length;dispatchEvent(new CustomEvent('gary-soc',{detail:n}));const h=document.querySelector('.aHome');if(h&&n)h.classList.add('dot');return N}
const on=p=>!!p&&!!p.g&&now()-p.t<150000;
/* 好友清单：名片加亲密度 */
async function list(){const u=ME();const f=await q('GET','fs/'+u.uid)||{},ks=Object.keys(f).slice(0,60);D=(await Promise.all(ks.map(async k=>{const[p,i,b]=await Promise.all([q('GET','u/'+k).catch(()=>null),q('GET','pr/'+pid(u.uid,k)+'/i').catch(()=>0),q('GET','pr/'+pid(u.uid,k)+'/b').catch(()=>null)]);return{uid:k,p,i:i||0,b,since:f[k]}}))).filter(x=>x.p||(kill(x.uid),0));D.sort((a,b)=>on(b.p)-on(a.p)||b.i-a.i);return D}
const reqs=async()=>(await Promise.all(Object.keys(N.fr).slice(0,30).map(async k=>({uid:k,p:await q('GET','u/'+k).catch(()=>null)})))).filter(x=>x.p||(q('DELETE','fr/'+ME().uid+'/'+x.uid).catch(()=>{}),0));
const wipePair=(a,b)=>({['fs/'+a+'/'+b]:null,['fs/'+b+'/'+a]:null,['pr/'+pid(a,b)]:null,['nb/'+a+'/'+b]:null,['nb/'+b+'/'+a]:null,['iv/'+a+'/'+b]:null,['iv/'+b+'/'+a]:null,['vs/'+pid(a,b)]:null});
const kill=(k,bl)=>{const m=ME().uid;return q('PATCH','',{...wipePair(m,k),...(bl?{['bl/'+m+'/'+k]:true,['fr/'+m+'/'+k]:null}:{})})};
const MAX=50;
/* 找人对战：对方每 15 秒看一次有没有人找，90 秒内有效 */
const seen={};async function calls(){const u=ME();if(!u||shut||document.hidden||!off&&!me)return;const o=await q('GET','iv/'+u.uid)||{};for(const k in o){if(seen[k]===o[k])continue;seen[k]=o[k];if(now()-o[k]>90000){q('DELETE','iv/'+u.uid+'/'+k).catch(()=>{});continue}const[p,s]=await Promise.all([q('GET','u/'+k),q('GET','pr/'+pid(u.uid,k)+'/c').catch(()=>null)]),d=Object.values(s||{}).filter(x=>x.f===k&&x.k[0]==='d').sort((a,b)=>b.t-a.t)[0];if(p)ring(k,p,d?d.k:'d0')}}
const esc=s=>String(s).replace(/[<>&"]/g,c=>'&#'+c.charCodeAt(0)+';');
/* 邀请卡：编号 → [游戏, 文件夹, 网址参数, 找你做什么, 按钮] */
const DG={d0:['top','gary-top','vs','找你打陀螺','迎战'],d1:['gate','gary-gate','vs','找你一起守城','一起守'],d2:['ball','gary-ball','rm','找你一起滚大球','一起滚'],d3:['run','gary','rm','找你比赛跑','迎战'],d4:['chess','gary-chess','rm','找你下自走棋','加入'],d5:['stall','gary-stall','rm','找你一起开小摊','一起开'],d6:['party','gary-party','rm','找你去互坑大闯关','一起闯']};
function ring(k,p,gc){const dg=DG[gc]||DG.d0,go_=dg[1]+'/?'+dg[2]+'='+k;const n=esc(Acct.nm?Acct.nm(p.n):p.n),hub=!APP.me,T=document.getElementById('title');if(new URLSearchParams(location.search).get('vs')===k||window.VSON===k||window.ROOM&&ROOM.N&&ROOM.N.h===k){q('DELETE','iv/'+ME().uid+'/'+k).catch(()=>{});return}if(hub?document.getElementById('ui').hidden:!(APP.me.k==='top'&&T&&!T.hidden||document.body.className==='title'||(APP.me.k==='ball'||APP.me.k==='party')&&T&&!T.hidden)||window.VSON){APP.toast(n+' '+dg[3]+'，回岛上就能去',4200);delete seen[k];seen[k]=0;return}
 let e=document.getElementById('ring');if(e)e.remove();e=document.createElement('div');e.id='ring';e.innerHTML=`<i style="background-image:url(${hub?'':'../'}av/${/^[a-z]+$/.test(p.c)?p.c:'gary'}.webp)"></i><p><b>${n}</b>${dg[3]}！</p><button class="y">${dg[4]}</button><button class="n">等一下</button>`;document.body.appendChild(e);const no=()=>{e.remove();q('DELETE','iv/'+ME().uid+'/'+k).catch(()=>{})};e.querySelector('.n').onclick=no;e.querySelector('.y').onclick=()=>{no();APP.go((hub?'':'../')+go_)};setTimeout(()=>e.remove(),40000)}
const api={q,pid,DB,on,now,list,look,reqs,kill,day,get shut(){return shut},reset(){shut=0},get me(){return me},get N(){return N},get inv(){return!!mem().inv},mem,card:()=>card(where()),max:MAX,
 async add(c){c=String(c).toUpperCase().replace(/[^A-Z0-9]/g,'');if(c.length!==6||/[^A-Z2-9]/.test(c))return'好友码是 6 个字，检查一下';const m=ME().uid;if(me&&c===me.k)return'这是你自己的码，要填朋友的';const k=await q('GET','fc/'+c);if(!k)return'找不到这个码，再问一次朋友';if(D&&D.some(x=>x.uid===k))return'你们已经是好友了';if(D&&D.length>=MAX)return'好友满了，最多 '+MAX+' 个';if(N.fr[k]){await api.yes(k);return'';}try{await q('PUT','fr/'+k+'/'+m,T)}catch(e){if(e.net)throw e;return'现在不能加这个人'}return''},
 yes(k){const m=ME().uid;return q('PATCH','',{['fs/'+m+'/'+k]:T,['fs/'+k+'/'+m]:T,['fr/'+m+'/'+k]:null,['fr/'+k+'/'+m]:null})},no:k=>q('DELETE','fr/'+ME().uid+'/'+k),
 async room(k){const r=await q('GET','pr/'+pid(ME().uid,k))||{};if(N.nb[k]){delete N.nb[k];q('DELETE','nb/'+ME().uid+'/'+k).catch(()=>{})}return r},
 /* 发一句：同一天前 10 句各加 1 亲密度；超过 40 句删掉最旧的 */
 say(k,w,room){const m=ME().uid,P='pr/'+pid(m,k),u={[P+'/c/'+id()]:{f:m,k:w,t:T},['nb/'+k+'/'+m]:T};const d=day();let up=0;mem(s=>{if(s.d!==d){s.d=d;s.s={};s.hc=0}s.s=s.s||{};if((s.s[k]||0)<10){s.s[k]=(s.s[k]||0)+1;up=1}});if(up)u[P+'/i']=(room.i||0)+1;const c=Object.entries(room.c||{}).sort((a,b)=>a[1].t-b[1].t);for(const[x]of c.slice(0,Math.max(0,c.length-39)))u[P+'/c/'+x]=null;return q('PATCH','',u)},
 gift(k,g,n,room){const m=ME().uid,P='pr/'+pid(m,k),u={[P+'/g/'+id()]:{f:m,k:g,t:T},[P+'/i']:(room.i||0)+n,['nb/'+k+'/'+m]:T};if(g==='heart')u[P+'/h/'+m]=day();return q('PATCH','',u)},
 /* 找他一起玩（DG 里的编号）：聊天里留一张战帖，对方在线会跳出来 */
 call(k,g='d0'){const m=ME().uid;return q('PATCH','',{['iv/'+k+'/'+m]:T,['nb/'+k+'/'+m]:T,['pr/'+pid(m,k)+'/c/'+id()]:{f:m,k:g,t:T}})},
 take(k,g){return q('DELETE','pr/'+pid(ME().uid,k)+'/g/'+g)},
 bond(k,b){const m=ME().uid;return q('PATCH','',{['pr/'+pid(m,k)+'/b']:b,['nb/'+k+'/'+m]:T})},
 hide(v){mem(s=>{s.inv=v?1:0});return card(where(),1)},title(b){mem(s=>{if(b)s.b=b;else delete s.b});return card(where(),1)},
 async blocked(){return Promise.all(Object.keys(await q('GET','bl/'+ME().uid)||{}).slice(0,30).map(async k=>({uid:k,p:await q('GET','u/'+k).catch(()=>null)})))},unblock:k=>q('DELETE','bl/'+ME().uid+'/'+k),
 /* 删除账号时一起清干净 */
 async wipe(){const u=ME();if(!u||shut)return;await q('DELETE','mq/top/'+u.uid).catch(()=>{});{const d=new Date(now()),z={};for(let y=2026,m=12;y*100+m<=d.getUTCFullYear()*100+d.getUTCMonth()+1;m===12?(y++,m=1):m++)z['ls/top/'+(y*100+m)+'/'+u.uid]=null;await Promise.all(Object.keys(z).map(k=>q('DELETE',k).catch(()=>{})))}const f=await q('GET','fs/'+u.uid)||{},s=mem(),o={['u/'+u.uid]:null,['rm/'+u.uid]:null};for(const k in f)Object.assign(o,wipePair(u.uid,k));for(const n of Object.keys(await q('GET','iv/'+u.uid).catch(()=>null)||{}))o['iv/'+u.uid+'/'+n]=null;for(const n of Object.keys(await q('GET','fr/'+u.uid)||{}))o['fr/'+u.uid+'/'+n]=null;for(const n of Object.keys(await q('GET','bl/'+u.uid)||{}))o['bl/'+u.uid+'/'+n]=null;const k=(me&&me.k)||s.k;if(k)o['fc/'+k]=null;await q('PATCH','',o);R.del('gsoc')}};
api.DG=DG;window.SOC=api;
const start=()=>{if(!window.Acct)return;setTimeout(beat,1800);setInterval(beat,60000);setInterval(()=>calls().catch(()=>{}),15000);setTimeout(()=>calls().catch(()=>{}),4500);addEventListener('gary-acct',()=>{me=null;beat()});document.addEventListener('visibilitychange',()=>document.hidden?bye():beat());addEventListener('pagehide',bye)};
document.readyState==='complete'?start():addEventListener('load',start)})();
