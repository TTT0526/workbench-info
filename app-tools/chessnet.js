/* ---------- 真人自走棋 ----------
   每个人自己买角色、摆位置；时间到把阵容交出去。座位最前面、还活着的人当裁判：配对、替电脑下棋、算输赢，再告诉大家。
   在自己手机上，自己永远是 0 号；座位号（房间里的顺序）和这里的编号用 lo/se 换算。 */
let CN=null,CUP=null,ROM=null;const cnK=PC.map(p=>p.k),cnI=Object.keys(IT_),CB='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_';
const lo=s=>s===CN.me?0:s<CN.me?s+1:s,se=i=>i===0?CN.me:i<=CN.me?i-1:i;
const cnRoom=()=>CUP||(CUP=import('../room.js').then(({makeRoom})=>ROM=makeRoom({g:'chess',code:'d4',file:'gary-chess',title:'真人自走棋',color:'#8a4ad8',max:8,bots:1,wait:3000,rule:'和朋友一起下，不够 8 个人就电脑补。每回合有时间限制，留到最后的赢。段位分不会变。',ding:()=>SX.tap(),me:()=>({c:PO[S.fav]?S.fav:'gary',x:[S.on]}),desc:()=>'',
 start:cnStart,fast:cnIn,left(s,nm){const n=CN;if(!n)return;const p=G&&G.P[lo(s)];if(!p||p.gone||p.hp<=0)return;p.gone=1;toast(nm+' 离开了，电脑接着下')},home(){if(CN)cnOff();title()}})));
async function cnOpen(h){SX.tap();try{(await cnRoom()).open(h)}catch(e){CUP=null;toast('联机载入失败，连上网络再试')}}
const cnBoss=()=>{for(let s=0;s<CN.m.l.length;s++){const p=G.P[lo(s)];if(p.hp>0&&!p.gone&&(s===CN.me||ROM.live(s)))return s}return CN.me};
/* 阵容压成一串：角色、星和位置、造型、装备 */
const tEnc=p=>p.board.map(u=>CB[cnK.indexOf(u.k)]+CB[u.y*7+u.x]+CB[u.s*8+(skOf(p,u.k)&7)]+CB[u.it.length]+u.it.map(k=>CB[cnI.indexOf(k)]).join('')).join('');
function tDec(p,s){const o=[];p.skm=p.skm||{};for(let i=0;i+3<s.length;){const c=j=>CB.indexOf(s[i+j]),k=cnK[c(0)],n=c(3),q=c(2);if(!k)break;const u={id:UIDN++,k,s:Math.max(1,Math.min(3,q>>3)),x:c(1)%7,y:Math.min(3,Math.floor(c(1)/7)),it:[...s.slice(i+4,i+4+n)].map(x=>cnI[CB.indexOf(x)]).filter(Boolean).slice(0,3)};if(q&7)p.skm[k]=q&7;else delete p.skm[k];if(!o.some(v=>v.x===u.x&&v.y===u.y)&&o.length<11)o.push(u);i+=4+n}return o}
function cnStart(m,me){const n=CN={m,me,T:{},rd:0,sub:0,dl:0};MDE='';tut=0;for(const v of TV)delV(v);TV=[];hideO();LT=null;UND=null;trimFG();musicOn();SX.go();
 const B=mkR(m.sd^5),bn=[...BN].filter(x=>!m.l.some(a=>a[1]===x)).sort(()=>B()-.5),av=[...AV].sort(()=>B()-.5),nm=[...Array(8)].map((_,s)=>m.l[s]?ROM.nm(m.l[s][1]):'电脑 '+bn[s]);const ord=[...Array(8)].map((_,i)=>se(i));
 G=newGame((m.sd+me*7717)>>>0,ord.map(s=>nm[s]),ME,ord.map(()=>.55));G.sd=m.sd;G.P.forEach((p,i)=>{const s=ord[i];p.seat=s;p.hu=!!m.l[s];p.av=i?av[s]:'🧢';p.lk=.25;p.hc=0;p.skm={};if(!p.hu&&i){const r=mkR(m.sd+s);for(const q of PC)if(r()<.15)p.skm[q.k]=1+r.i(2)}});G.place=m.sd%6;n.iv=setInterval(()=>cnTick(),400);enterPrep(0);big('真人对战！',m.l.length+' 个人，'+(8-m.l.length)+' 个电脑')}
function cnPrep(){const n=CN;n.rd=G.round;n.sub=0;n.T={};n.dl=performance.now()+(G.round===1?50:G.P[0].pick?45:36)*1000;n.f=null;cnBar()}
/* 时间到或按了准备：没选的装备先选，空位先补上，交阵容 */
function cnSub(){const n=CN;if(n.sub||st!=='prep')return;const p=me();if(p.pick)choose(p,0);if(!all(p).length)for(let i=0;i<5&&p.board.length+p.bench.filter(Boolean).length<p.lv;i++)if(canBuy(p,i))buy(G,p,i);while(p.board.length<p.lv&&p.bench.some(Boolean)){const u=pickTeam({board:[],bench:p.bench},1)[0],j=PO[u.k].j;let ok=0;for(const y of j==='gd'||j==='wa'?[3,2,1,0]:j==='as'?[2,1,3,0]:[0,1,2,3]){for(const x of[3,2,4,1,5,0,6])if(!p.board.some(v=>v.x===x&&v.y===y)){place(p,u,{x,y});ok=1;break}if(ok)break}if(!ok)break}
 n.sub=1;n.mine=tEnc(p);st='wait';BUSY=true;SEL=null;shopO(0);inf();hideO();$('und').hidden=true;view=ME;lookUI();syncP();hud();$('go2').disabled=true;n.T[n.me]=[n.mine,p.lv,p.g];n.sf=0;cnTick()}
function cnTick(){const n=CN;if(!n||!G)return;const now=performance.now();
 if(document.hidden&&W&&st==='fight'&&!W.over){while(!W.over)tick(W.w0||W);(W.w0||W).ev.length=0;endFight()}
 if(st==='prep'&&!n.sub){if(now>n.dl)cnSub();else cnBar();return}
 if(st==='wait'&&n.sub){cnBar();if(now-(n.sf||0)>1500){n.sf=now;if(n.f&&cnBoss()===n.me)ROM.fast(n.f);else ROM.fast([n.m.i,n.rd,'r',n.mine,me().lv,me().g])}if(cnBoss()===n.me&&!n.f)cnJudge(now>n.dl+28000)}
 else if(n.f&&n.fj&&now-(n.sf||0)>1500&&now-n.ft<22000){n.sf=now;ROM.fast(n.f)}}
function cnIn(s,m){const n=CN;if(!n||!G)return;const p=G.P[lo(s)];if(p.gone||!Array.isArray(m))return;if(m[2]==='r'&&typeof m[3]==='string'){if(m[1]===n.rd)n.T[s]=[m[3],m[4]|0,m[5]|0];else if(m[1]===n.rd+1)n.N=[...(n.N&&n.N[0]===m[1]?n.N:[m[1]]),[s,m[3],m[4]|0,m[5]|0]]}else if(m[2]==='f'){if(m[1]===n.rd&&!n.fj&&(st==='prep'||st==='wait')){if(!n.sub){n.sub=1;n.mine=tEnc(me());st='wait';BUSY=true;shopO(0);inf();hideO();view=ME;lookUI()}cnFight(m)}else if(m[1]>n.rd&&(st==='prep'||st==='wait')){toast('你离开太久了，这一局先结束',3200);cnOff();title()}else if(m[1]===n.rd+1)n.F=m}}
/* 裁判：人都交齐了就配对、打完、公布 */
function cnJudge(late){const n=CN,hu=n.m.l.map((_,s)=>s).filter(s=>{const p=G.P[lo(s)];return p.hp>0&&!p.gone&&(s===n.me||ROM.live(s))});if(!late&&hu.some(s=>!n.T[s]))return;
 for(const p of live(G)){const s=p.seat;if(n.T[s]&&p.i!==ME){p.board=tDec(p,n.T[s][0]);p.lv=n.T[s][1]}else if(p.i!==ME&&(!p.hu||p.gone||!ROM.live(s)))botTurn(G,p)}
 /* 配对和随机用大家共同的种子，编号先换成座位 */const T_=live(G).map(p=>[p.seat,tEnc(p),p.lv,p.i===ME||p.hu&&!p.gone?0:p.g]),M=pair(G).map(q=>[se(q.a),q.b==null?-1:se(q.b),q.m?1:0,q.ghost?1:0]);const f=[n.m.i,n.rd,'f',T_,M,0];cnTeams(f);const R=[];for(const q of M){const m={a:lo(q[0]),b:lo(q[1]<0?q[0]:q[1]),m:q[2],ghost:q[3]},w=runF(cnW(q));for(const r of fightRes(G,m,w))R.push([se(r.i),r.win,r.dmg,r.other==null?-1:se(r.other),r.mon?1:0])}f[5]=R;n.f=f;n.sf=performance.now();ROM.fast(f);setTimeout(()=>{if(CN===n)ROM.fast(f)},500);cnFight(f)}
function cnTeams(f){for(const[s,t,lv,g]of f[3]){const p=G.P[lo(s)];if(!p||p.i===ME)continue;p.board=tDec(p,t);p.lv=lv;if(g)p.g=Math.max(p.g,g)}}
const cnW=q=>{const s=(CN.m.sd*31+CN.rd*977+q[0]*13+q[1]*7)>>>0,A=teamOf(G.P[lo(q[0])]);if(q[2])return boss(mkFight(A,monTeam(CN.rd),s));return mkFight(A,teamOf(G.P[lo(q[1])]),s)};
/* 我在上面那边：同一场架，换个方向看 */
function flipW(w){const M=new Map(),wrap=u=>{if(!u||typeof u!=='object')return u;let p=M.get(u);if(!p)M.set(u,p=new Proxy(u,{get(t,k){if(k==='x'||k==='px')return COLS-1-t[k];if(k==='y'||k==='py')return ROWS-1-t[k];if(k==='sd')return 1-t.sd;if(k==='tg')return wrap(t.tg);return t[k]},set(t,k,v){t[k]=v;return true}}));return p};return{w0:w,get U(){return w.U.map(wrap)},ev:{splice:()=>w.ev.splice(0).map(e=>e.x!=null?{...e,x:COLS-1-e.x,y:ROWS-1-e.y}:e)},get over(){return w.over},get t(){return w.t},get rg(){return w.rg},get cap(){return w.cap},get Z(){return w.Z},A:w.B,B:w.A,tm:[w.tm[1],w.tm[0]],get win(){return w.win===0?1:w.win===1?0:w.win}}}
async function cnFight(f){const n=CN;if(n.fj)return;n.fj=1;n.f=f;n.ft=performance.now();if(cnBoss()!==n.me&&!f._)f._=1;cnTeams(f);for(const[s]of f[3])if(s===n.me)me().board=tDec2(me(),f[3].find(t=>t[0]===n.me)[1]);
 const q=f[4].find(q=>q[0]===n.me)||f[4].find(q=>q[1]===n.me&&!q[3]);if(!q){n.fj=0;return}const top=q[0]!==n.me,foe=q[2]?null:G.P[lo(top?q[0]:q[1])],W0=cnW(q),W2=top?flipW(W0):W0;cnBar(1);WM_={a:ME,b:foe?foe.i:0,m:q[2],ghost:q[3]};G.M=[WM_];syncP();hud();document.body.className='game fight net';ulF={};HIT=[];
 const need=[];for(const u of W2.U)if(!u.mon)need.push(fig(u.k,u.sd?skOf(foe,u.k):mySk(u.k),u.s,1).catch(()=>{}));big(foe?'对上 '+esc_(foe.n.replace('电脑 ','')):'野怪来了！',foe?foe.av+' ❤️ '+foe.hp+(q[3]?'（影子）':'')+(foe.hu&&!foe.gone?'　真人！':''):'打赢会掉装备');SX.go();await Promise.race([Promise.all(need),new Promise(r=>setTimeout(r,2600))]);if(CN!==n||st!=='wait')return;clrP();W=W2;KS={};DMT=0;SLO=0;for(const u of W.U)addVW(u,foe);st='fight';BUSY=false;WT=-.9;trUI(ME)}
/* 自己的阵容以交出去的为准，备战席、装备都留着 */
const tDec2=(p)=>p.board,esc_=x=>ROM.esc(x);
/* 结算：用裁判公布的结果 */
const cnRes=()=>CN.f[5].map(r=>({i:lo(r[0]),win:r[1],dmg:r[2],...(r[3]>=0?{other:lo(r[3])}:{}),...(r[4]?{mon:1}:{})}));
function cnNext(){const n=CN;n.fj=0;n.f=null;cnPrep();if(n.N&&n.N[0]===n.rd)for(const q of n.N.slice(1))n.T[q[0]]=[q[1],q[2],q[3]];n.N=null;if(n.F&&n.F[1]===n.rd){const f=n.F;n.F=null;setTimeout(()=>{if(CN===n&&st==='prep')cnIn(cnBoss(),f)},300)}}
function cnBar(off){const n=CN,e=$('nbar');if(!n||off){e.hidden=true;return}let h='';if(st==='prep'){const s=Math.max(0,Math.ceil((n.dl-performance.now())/1000));h=`<b class="${s<=8?'hot':''}">${s}</b><span>秒后开打</span>`;if(s<=5&&s!==n.ls&&s>0){n.ls=s;SX.tap()}}else if(st==='wait'){const w=n.m.l.map((a,s)=>s).filter(s=>s!==n.me&&G.P[lo(s)].hp>0&&!G.P[lo(s)].gone&&ROM.live(s)&&!n.T[s]);h='<span>'+(w.length?'等 '+w.slice(0,2).map(s=>esc_(G.P[lo(s)].n)).join('、')+(w.length>2?' 等 '+w.length+' 人':''):'马上开打…')+'</span>'}e.hidden=!h;if(e._h!==h){e._h=h;e.innerHTML=h}}
function cnFinish(){const n=CN,p=me(),pl=p.place||live(G).length,o=Math.round(ORT[pl]*1.15),L=[...G.P].sort((a,b)=>(a.place||0)-(b.place||0)||b.hp-a.hp),hum=L.filter(q=>q.hu),rd=G.round;st='res';cnBar(1);clearInterval(n.iv);
 /* 我出局了，裁判的结果再多送两次，别人才接得上 */if(n.f)for(const d of[300,1500])setTimeout(()=>ROM.fast(n.f),d);
 S.bank+=o;S.n++;S.nn=(S.nn||0)+1;if(pl===1)S.nw=(S.nw||0)+1;const bst=[...all(p)].sort((a,b)=>uVal(b)-uVal(a))[0];if(bst)S.fav=bst.k;save();HOW.xp([0,150,120,100,85,70,60,50,40][pl]+rd*2);pl<4?SX.win():SX.lose();
 setTimeout(()=>{if(CN!==n)return;ROM.over();CN=null;clrW();clrP();title();ROM.result(pl===1?'👑 你赢了！':'第 '+pl+' 名',L.map(q=>`<div class="${q.i===ME?'me':''}"><b>${q.place||'·'}</b><i style="background-image:url(${ROM.av(q.i===ME?S.fav:'')})" ${q.hu?'':'hidden'}></i><span>${ROM.esc(q.i===ME?'你':q.n)}</span><small>${q.place?q.gone?'中途离开':'第 '+q.place+' 名':'还在打'}</small></div>`).join('')+`<p>撑到第 ${rd} 回合，拿到 ${o} 橘子</p>`)},1700)}
function cnOff(){const n=CN;if(!n)return;CN=null;clearInterval(n.iv);BUSY=false;$('nbar').hidden=true;if(ROM){ROM.leave();ROM.hide()}}
function cnPause(){cT($('pz')).innerHTML='<h1>联机不能暂停</h1><p>大家还在下。现在离开，电脑会替你下完。</p><button class="btn" data-g>回去下</button><button class="btn b2" data-r>怎么玩</button><button class="btn b2" data-h>离开这一局</button>';$('pz').hidden=false}
$('bnt').addEventListener('click',()=>cnOpen());
