/* 2.0 共用工具箱：全部游戏都载入（排在 app.js 后面）。
   APP.look()   现在的样子 {ch,hat,bk}：在首页的皮肤店换，全部游戏通用
   APP.done(o)  打完一局报一次：给橘子、经验，记历史、任务、成就。返回 {o 橘子}
   APP.enter(o) 入场大字；APP.count() 三二一开始；APP.sfx(名) 共用音效；APP.opt(名) 设定 */
(()=>{
const R=APP.raw,J=x=>{try{return JSON.parse(x)}catch(e){return null}},hub=APP.hub,edit=APP.edit;
/* ---------- 设定：音乐、音效、震动、画面摇晃、提醒 ---------- */
const OP={mus:80,sfx:100,vib:1,shk:1,msg:1,stg:1,hq:0};
const opt=(k,v)=>{const h=hub(),o=h.op||{};if(v===undefined)return k in o?o[k]:OP[k];edit(h=>{(h.op=h.op||{})[k]=v});if(k==='sfx')for(const m of MS)m.gain.value=v/100;return v};
/* 音效和音乐分开调：每个声音环境的出口前面加一个音量钮，音乐走另一条路（music.js 会用 rawOut） */
const MS=[];try{const P=(window.BaseAudioContext||window.AudioContext||window.webkitAudioContext).prototype,D=Object.getOwnPropertyDescriptor(P,'destination');if(D&&D.get){const raw=a=>D.get.call(a);APP.rawOut=raw;Object.defineProperty(P,'destination',{configurable:true,get(){const r=raw(this);if(this._m)return this._m;if(window.OfflineAudioContext&&this instanceof OfflineAudioContext)return r;const g=this.createGain();g.gain.value=opt('sfx')/100;g.connect(r);this._m=g;MS.push(g);return g}})}}catch(e){}
APP.rawOut=APP.rawOut||(a=>a.destination);
if(navigator.vibrate){const v0=navigator.vibrate.bind(navigator);try{navigator.vibrate=p=>opt('vib')?v0(p):true}catch(e){}}
/* ---------- 皮肤：一套系统，全部游戏通用 ----------
   现在只上基础的；后面的慢慢出，出的时候把 on 打开就好。有的玩家早就有了，先收着，不会不见 */
const CHARS=[{k:'gary',n:'Gary',p:0,d:'戴红帽子的男孩，什么都要试一试'},{k:'dave',n:'Dave',p:800,d:'嘴很硬的邻居，说橘子都是他的'},{k:'cat',n:'小猫',p:1200,d:'很急，但是小费很大方'},{k:'granny',n:'老奶奶',p:1600,d:'织的毛衣挡得住一辆车'},{k:'penguin',n:'企鹅',p:2000,d:'从冷气房走出来就不想回去'}];
const HATS=[{k:'',n:'不戴',p:0},{k:'straw',n:'草帽',p:300},{k:'chef',n:'厨师帽',p:500},{k:'cowboy',n:'牛仔帽',p:900}],BACKS=[{k:'',n:'不背',p:0},{k:'bag',n:'小书包',p:400},{k:'balloon',n:'气球',p:700},{k:'cape',n:'红披风',p:1000}];
const LS_={ch:CHARS,hat:HATS,bk:BACKS};
function own(){const h=hub();if(h.wo)return h.wo;const o={ch:['gary'],hat:[''],bk:['']},ad=(k,l)=>{for(const x of l||[])if(LS_[k].some(c=>c.k===x)&&!o[k].includes(x))o[k].push(x)};const g=J(R.get('gpsave'))||{},p=J(R.get('gparty1'))||{};ad('ch',g.chOwn);ad('ch',p.own);for(const k of['gball1','gzombie1'])ad('ch',(J(R.get(k))||{}).own);ad('hat',p.hto);ad('bk',p.bko);const ch=o.ch.includes(g.ch)?g.ch:'gary';edit(h=>{h.wo=o;h.lk={ch,hat:o.hat.includes(p.hat)?p.hat:'',bk:o.bk.includes(p.bk)?p.bk:''}});return o}
const look=()=>{const o=own(),l=hub().lk||{},f=k=>o[k].includes(l[k])?l[k]:o[k][0];return{ch:f('ch'),hat:f('hat'),bk:f('bk')}};
const wear=(k,v)=>{if(own()[k].includes(v))edit(h=>{h.lk={...look(),[k]:v}})};
const buy=(k,v)=>{const x=LS_[k].find(c=>c.k===v),o=own();if(!x||o[k].includes(v))return 0;if((hub().w||0)<x.p)return-1;edit(h=>{h.w-=x.p;h.wo[k].push(v);h.lk={...h.lk,[k]:v}});return 1};
const give=(k,v)=>{own();edit(h=>{if(!h.wo[k].includes(v))h.wo[k].push(v)})};
/* ---------- 打完一局 ----------
   o={q 表现 0~1, min 玩了几分钟, win 赢没赢(没有输赢就不填), mode 玩法名, text 一句成绩（第 3 名／跑了 1,240 分）, score 数字, pick 局里捡到的橘子, M/A 给每日任务的数字（M 取最大，A 累加）, extra 另外的奖励橘子}
   橘子一分钟大约 5 颗：表现好拿多一点；一天玩太多局会越来越少，这样橘子才稀罕 */
const day=()=>{const d=new Date;return d.getFullYear()*1e4+(d.getMonth()+1)*100+d.getDate()};
function done(o={}){const me=APP.me;if(!me)return{o:0};const q=Math.max(0,Math.min(1,+o.q||0)),mn=Math.max(0,Math.min(12,+o.min||0));let n=0,k=1;edit(h=>{if(!h.pd||h.pd.d!==day())h.pd={d:day(),n:0};h.pd.n++;k=h.pd.n<=8?1:h.pd.n<=16?.6:.3;n=(mn<.25&&!o.win?0/* 不到十五秒就走，没有橘子 */:Math.max(1,Math.round((mn*5*(.5+q)+(o.win?8:0)+Math.min(30,(+o.pick||0)*.12))*k)))+Math.round(+o.extra||0);
  const g=((h.gs=h.gs||{})[me.k]=h.gs[me.k]||{n:0,w:0,m:0,o:0,b:0});g.n++;if(o.win)g.w++;g.m=Math.round((g.m+mn)*10)/10;g.o+=n;if(+o.score>g.b)g.b=+o.score;
  (h.hs=h.hs||[]).unshift({g:me.k,m:String(o.mode||'').slice(0,12),x:String(o.text||'').slice(0,24),w:o.win==null?-1:o.win?1:0,o:n,t:Date.now()});h.hs.length=Math.min(h.hs.length,80);
  if(!h.dp||!h.dp.includes(day()))(h.dp=h.dp||[]).push(day());if(h.dp.length>400)h.dp.shift()});
 APP.did(o.M||{},{...(o.A||{}),n:1,...(o.win?{w:1}:{})});if(window.HOW)try{HOW.xp(mn<.25&&!o.win?2:Math.round(10+mn*6+q*10+(o.win?14:0)),o.md?1:0)}catch(e){}rankIn(o.board||me.k,o.score,o.rx);return{o:n,k}}
/* ---------- 排行榜：每个游戏一张（追车、黑洞这种另外算的，done 里写 board:'chase'），总榜和本周榜。
   只记最好的一次；没登录或没网先记着，下次有网一起送 ---------- */
const wk=(t=Date.now())=>{const d=new Date(t+288e5);const n=Math.floor((d/864e5+3)/7);return String(n%10000).padStart(4,'0')};
/* tot=1：只送总榜（以前的纪录补上来用） */function rankIn(b,sc,x,tot){sc=Math.floor(+sc||0);if(!b||!(sc>0))return;edit(h=>{h.rk=h.rk||{};for(const k of tot?[b]:[b,b+'_w'+wk()]){const o=h.rk[k];if(!o||sc>o.s)h.rk[k]={s:sc,x:String(x||'').slice(0,24),n:1}}for(const k in h.rk){const m=/_w(\d{4})$/.exec(k);if(m&&m[1]!==wk())delete h.rk[k]}});setTimeout(rankOut,600)}
let ro=0;async function rankOut(){if(ro||!window.Acct||!Acct.user||navigator.onLine===false)return;const L=Object.entries(hub().rk||{}).filter(([,o])=>o.n);if(!L.length)return;ro=1;try{const t=await Acct.token(),l=look(),c=[l.ch,l.hat,l.bk].join('.').replace(/\.+$/,'');for(const[k,o]of L){const r=await fetch(`https://gary-1ca20-default-rtdb.asia-southeast1.firebasedatabase.app/lbx/${k}/${Acct.user.uid}.json?auth=${encodeURIComponent(t)}`,{method:'PUT',body:JSON.stringify({n:Acct.user.n,s:o.s,c,x:o.x,l:Math.max(1,Math.min(100,window.HOW&&HOW.lv?HOW.lv():1)),t:{'.sv':'timestamp'}})});if(r.ok||r.status===401||r.status===400)edit(h=>{if(h.rk[k]&&h.rk[k].s===o.s)h.rk[k].n=0});else break}}catch(e){}ro=0}
addEventListener('load',()=>setTimeout(rankOut,5000));addEventListener('gary-acct',()=>{edit(h=>{for(const k in h.rk||{})h.rk[k].n=1});setTimeout(rankOut,1500)});
/* ---------- 共用音效：开场、倒数、开始、赢、输、拿到东西 ---------- */
let A=null,nb=null;const ac=()=>{if(!A){A=new(window.AudioContext||webkitAudioContext)();nb=A.createBuffer(1,A.sampleRate,A.sampleRate);const d=nb.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1}if(A.state==='suspended')A.resume();return A};
const t_=(f,d,ty,v,at=0,f2)=>{const c=ac(),t=c.currentTime+at,o=c.createOscillator(),g=c.createGain();o.type=ty;o.frequency.setValueAtTime(f,t);if(f2)o.frequency.exponentialRampToValueAtTime(f2,t+d);g.gain.setValueAtTime(.0001,t);g.gain.linearRampToValueAtTime(v,t+.012);g.gain.exponentialRampToValueAtTime(.0001,t+d);o.connect(g).connect(c.destination);o.start(t);o.stop(t+d+.03)},n_=(d,f,v,at=0,q=1,f2)=>{const c=ac(),t=c.currentTime+at,s=c.createBufferSource(),b=c.createBiquadFilter(),g=c.createGain();s.buffer=nb;s.loop=true;b.type='bandpass';b.frequency.setValueAtTime(f,t);if(f2)b.frequency.exponentialRampToValueAtTime(f2,t+d);b.Q.value=q;g.gain.setValueAtTime(.0001,t);g.gain.linearRampToValueAtTime(v,t+Math.min(.03,d*.3));g.gain.exponentialRampToValueAtTime(.0001,t+d);s.connect(b).connect(g).connect(c.destination);s.start(t,Math.random()*.5);s.stop(t+d+.05)};
const X={tap(){t_(620,.06,'triangle',.07);t_(940,.05,'sine',.04,.02)},back(){t_(520,.07,'triangle',.06,0,360)},open(){n_(.16,900,.05,0,.8,2600);t_(520,.1,'triangle',.06,0,820)},
 enter(){n_(.5,300,.16,0,.7,3200);[392,523,659,784].forEach((f,i)=>t_(f,.22,'sawtooth',.03,.18+i*.07));t_(98,.4,'sine',.2,.42,60);n_(.25,5200,.07,.44,.6)},
 count(){t_(660,.13,'square',.055);t_(660,.16,'sine',.12);n_(.04,2600,.06)},go(){t_(1047,.5,'square',.05);t_(1319,.5,'triangle',.11);t_(1568,.5,'triangle',.08);n_(.35,1800,.12,0,.6,6000);t_(120,.3,'sine',.25,0,50)},
 whistle(){for(let i=0;i<9;i++)t_(2350+(i%2)*130,.04,'square',.03,i*.033)},horn(){for(const f of[311,392,466])t_(f,.55,'sawtooth',.05);n_(.4,900,.04)},gong(){for(const[f,v]of[[98,.22],[147,.14],[233,.09],[392,.05]])t_(f,1.6,'sine',v);n_(.5,2200,.05)},
 win(){[523,659,784,1047,1319].forEach((f,i)=>{t_(f,.34,'triangle',.11,i*.1);t_(f*.5,.34,'sawtooth',.025,i*.1)});n_(.6,6000,.06,.4,.5)},lose(){[440,392,330,262].forEach((f,i)=>t_(f,.36,'triangle',.1,i*.17))},
 coin(){t_(988,.07,'square',.045);t_(1319,.2,'square',.045,.07)},get(){[784,988,1319,1568].forEach((f,i)=>t_(f,.18,'triangle',.09,i*.055))},medal(){[659,880,1109,1319,1760].forEach((f,i)=>t_(f,.42,'triangle',.09,i*.085));n_(.5,7000,.05,.3,.5)},msg(){t_(880,.09,'sine',.1);t_(1175,.14,'sine',.1,.09)},no(){t_(200,.13,'square',.05);t_(150,.17,'square',.05,.1)},
 star(i=0){const f=[784,988,1319][i%3];t_(f,.4,'triangle',.13);t_(f*2,.3,'sine',.05,.02);n_(.2,6500,.05)},tick(){t_(1500,.025,'square',.025)}};
const sfx=(k,...a)=>{try{if(localStorage.getItem('mute')==='1'||!X[k])return;X[k](...a)}catch(e){}};
/* ---------- 入场：黑边合上，大字冲进来，再拉开 ---------- */
const el=(id,h)=>{document.getElementById(id)?.remove();const e=document.createElement('div');e.id=id;e.innerHTML=h;(document.getElementById('app')||document.body).append(e);return e};
function enter(o={}){return new Promise(r=>{const e=el('aEn',`<i></i><i></i><div>${o.k?`<small>${o.k}</small>`:''}<b>${o.t||APP.me?.n||''}</b>${o.s?`<span>${o.s}</span>`:''}</div>`);e.style.setProperty('--c',o.c||APP.me?.c||'#f08a1a');sfx(o.snd||'enter');void e.offsetWidth;e.className='on';setTimeout(()=>e.className='on off',o.ms||1350);setTimeout(()=>{e.remove();r()},(o.ms||1350)+320)})}
/* 三、二、一、开始！ go 换最后那句，n 从几开始数 */
function count(o={}){return new Promise(r=>{let n=o.n??3;const e=el('aCt','<b></b>'),b=e.firstElementChild,s=()=>{b.className='';void b.offsetWidth;if(n>0){b.textContent=n;b.className='p';sfx('count');n--;setTimeout(s,o.ms||620)}else{b.textContent=o.go||'开始！';b.className='g';sfx(o.snd||'go');try{navigator.vibrate&&navigator.vibrate(35)}catch(_){}r();setTimeout(()=>e.remove(),620)}};s()})}
/* ---------- 脏话过滤：发的时候和看的时候都会过一遍 ---------- */
const BAD=['操你','草你','艹','肏','日你','干你','幹你','傻逼','傻屄','煞笔','沙雕逼','煞逼','傻b','傻B','妈逼','妈的逼','你妈的','尼玛','他妈的','他媽的','去死吧','鸡巴','雞巴','屌你','屌丝逼','婊子','贱人','贱货','臭婊','狗娘养','王八蛋','杂种','滚你妈','强奸','強姦','裸聊','约炮','約炮','做爱','做愛','阴道','陰道','阴茎','陰莖','乳头','口交','肛交','自慰','性交','色情','援交','卖淫','賣淫','嫖娼','毒品','冰毒','fuck','fuk','shit','bitch','cunt','nigger','nigga','faggot','asshole','dick','pussy','whore','slut','porn','pukimak','puki','kimak','babi','lancau','lanjiao','diu nei','cibai','chibai','kanina','knn','ccb','sohai','sundal','bodoh sial'];
const PLAIN=/[\s.*_\-·•,，。!！?？~～|/\\]+/g,RXB=BAD.map(w=>new RegExp([...w].map(c=>c.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')).join('[\\s.*_\\-·•,，。]*'),'gi'));
const clean=s=>{s=String(s||'');for(const r of RXB)s=s.replace(r,m=>'＊'.repeat(Math.min(6,[...m.replace(PLAIN,'')].length||1)));return s.replace(/(https?:\/\/|www\.)\S+/gi,'［网址］').replace(/\d[\d\s-]{6,}\d/g,'［号码］')};
Object.assign(APP,{opt,CHARS,HATS,BACKS,WL:LS_,own,look,wear,buyW:buy,giveW:give,done,sfx,enter,count,clean,today:day,rankIn,wk})})();
