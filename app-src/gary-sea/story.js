/* ---------- 剧情、任务、村民、宝箱 ---------- */
const GOOSE_Q=8,W=(i,x,z)=>{const I=IK(i);return[I.x+x,I.z+z]};
const xp=v=>{if(S.lv>=MAXL)return;S.xp+=v;let u=0;while(S.lv<MAXL&&S.xp>=need(S.lv)){S.xp-=need(S.lv);S.lv++;u++}if(u){healAll();big('升到 '+S.lv+' 级！',S.lv===2?'学会了第二招':S.lv===4?'学会了大招':'血和攻击都变强了','gr');SX.fan();fx('pil',P.x,P.y,P.z,0xffe04a,{r:1.6,h:9,l:.9});fx('ring',P.x,P.y+.2,P.z,0xffe04a,{r:4,l:.7});btns();save();lbPush().catch(()=>{})}hudP()};
const give=(k,q)=>{const G_=GEAR[k];if(!S.gear.includes(k)){S.gear.push(k);const c=GEAR[S.eq[G_.t]],b=!c||G_.r>c.r;if(b)S.eq[G_.t]=k;wpnSet();q||card('拿到'+SLOT[G_.t],G_.n,art(k),RAR[G_.r],G_.d+(b?'。已经帮你穿上':''),stT(G_))}else S.bank+=150+G_.r*150;save()};
const ST_={at:'攻击',hp:'血量',sp:'跑速',cr:'暴击',ki:'攒气',cd:'冷却缩短',ls:'打人回血'},stT=g=>Object.keys(ST_).filter(k=>g[k]).map(k=>`${ST_[k]} +${Math.round(g[k]*100)}%`).join('　');
const art=k=>'art/'+k+'.webp',face=k=>'../gary-cards/art/c-'+k+'.webp';
const NPC=[
 {k:'panda',n:'胖达村长',i:'vil',x:2.6,z:-1.6,a:.2},{k:'pig',n:'猪猪铁匠',i:'vil',x:-4.6,z:9.6,a:.4,sh:'forge',l:['叮叮当当！要不要把装备敲得更硬一点？'],b:'强化装备'},{k:'rabbit',n:'兔子船匠',i:'vil',x:5.5,z:41,a:-.8,sh:'ship',q:8,l:['你这艘橘子皮船，味道真香。','拿木头来，我帮你改得更快、更硬、更会开炮。'],b:'改装船'},{k:'frog',n:'阿蛙',i:'vil',x:-14,z:1.5,a:1.2,sh:'codex',b:'看图鉴',l:['听说锅盖船长抢锅，是因为他小时候只有一个锅，还是漏的。','好惨。可是他也不能抢我的锅啊！']},{k:'orange',n:'橘子头',i:'vil',x:12.5,z:-1.5,a:-.6,sh:'side',b:'看委托',l:['红圈亮起来就快按「闪」！','刚好躲开的话，时间会变慢，你的下一击会超级痛。']},
 {k:'frog',n:'树蛙向导',i:'jun',x:-47,z:18,a:1.4,l:['芭蕉林的猴子会跳起来砸你，看地上的圈！','芭蕉王住在最里面。他连打几招以后会累，那时候冲上去。']},{k:'dino',n:'恐龙老爹',i:'vol',x:-3,z:52,a:.1,l:['岩浆很烫，不要踩。','变成「爆汁状态」就能飞过去，想怎么走就怎么走。']},
 {k:'robot',n:'车手阿铁',i:'race',x:57,z:9,a:1.6,act:'race',l:['嘀嘀！开浴缸赛车，三圈，跑第一有大奖！'],b:'开始比赛'},{k:'shark',n:'鲨鱼教练',i:'hoop',x:7,z:26,a:.3,act:'hoop',l:['三个打三个，先拿 11 分的赢。','靠近篮筐按「投」就会灌篮，超级帅。'],b:'开始打球'},{k:'ninja',n:'忍者店长',i:'shot',x:40,z:-2.5,a:1.6,act:'shot',l:['三个对三个，抢中间的果汁机。','被喷到只会变成泡泡，三秒就回来，放心喷。'],b:'开始对喷'},{k:'alien',n:'外星庄家',i:'dice',x:-29,z:-5,a:-1.7,act:'dice',l:['丢骰子，买地，盖房子！','这里不用真橘子买地，输了也不会扣你的钱。'],b:'开始玩'},{k:'straw',n:'稻草人管家',i:'home',x:3.6,z:-19,a:.0,act:'home',l:['主人回来啦！盖好东西，晚上海盗才抢不走你的橘子。'],b:'盖东西'}];
/* 任务：n 标题 d 要做什么 at 去哪里 c 次数 on 事件 l 做完至少几级 o 橘子 */
const vilG=()=>W('vil',2.6,-1.6);
const Q=[
 {n:'一觉醒来在海边',d:'找胖达村长说话',at:vilG,t:'panda',l:1,o:50,s:[['panda','哎呀，你终于醒了！你被海浪冲上岸，睡了整整两天，还打呼噜。'],['gary','我的橘子呢？我有一船橘子！'],['panda','被「锅盖船长」抢走啦！他把传说中的<b>黄金大橘子</b>切成三块，藏在三座岛上。'],['gary','切橘子？！太过分了，橘子要整颗吃！'],['panda','海滩上有几只小钳兵在捣乱，你拿着我的大汤勺，先去教训他们！']]},
 {n:'敲敲小钳兵',d:'打倒 5 只小钳兵',at:()=>W('vil',14,34),on:'kill',f:m=>m.k==='crab',c:5,l:2,o:120},
 {n:'海边的宝箱',d:'打开海边的宝箱',at:()=>W('vil',22,40),on:'chest',c:1,l:2,o:60},
 {n:'小猫不见了',d:'回去找胖达村长',at:vilG,t:'panda',l:2,o:80,s:[['panda','打得好！可是出大事了，小猫去偷看他们的营地，被关起来了！'],['gary','他是不是又去偷鱼？'],['panda','……对。锅盖水手的营地在西北边，去救他吧。'],['orange','看到红圈就按<b>闪</b>，刚好躲开会变慢动作哦！']]},
 {n:'救出小猫',d:'清掉锅盖水手的营地',at:()=>W('vil',-26,-20),on:'free',f:k=>k==='cat',c:1,l:3,o:200},
 {n:'换小猫上场',d:'换小猫上场，用一次技能',at:null,on:'skill',f:()=>P.k==='cat',c:1,l:3,o:100,s0:[['cat','喵！我才没有被抓，我是在卧底。'],['gary','你嘴边还有鱼骨头。'],['cat','……以后我跟你一起走。按我的<b>头像</b>就能换我上场！']]},
 {n:'修船要木头',d:'砍树，拿 10 块木头',at:()=>W('vil',-14,22),on:'wood',c:10,l:4,o:100,s0:[['panda','想出海就要有船。用汤勺敲树，就会掉木头！']]},
 {n:'橘子皮船',d:'把木头交给兔子船匠',at:()=>W('vil',5.5,41),t:'rabbit',l:4,o:150,s:[['rabbit','木头够了！我用半颗大橘子皮帮你做了一艘船，又轻又香！'],['gary','那另外半颗呢？'],['rabbit','我吃了。对了，这只<b>大鹅</b>送你，一直往前跑，他就会来载你。'],['rabbit','船停在码头。不过岛上的<b>钳老大</b>守着第一块黄金橘子，先去抢回来！']]},
 {n:'大王：钳老大',d:'打赢钳老大',at:()=>W('vil',24,-24),on:'boss',f:k=>k==='crab',c:1,l:6,o:600},
 {n:'出海！',d:'到码头上船，开去芭蕉林',at:()=>S.sail1?W('jun',-54,16):[IK('vil').dk[0],IK('vil').dk[1]],on:'isl',f:k=>k==='jun',c:1,l:7,o:200,s0:[['panda','第一块黄金橘子！还差两块。'],['panda','坐船往东边开，就是芭蕉林。海上的骰子岛、灌篮岛那些，想玩随时可以去玩。']]},
 {n:'林子里的营地',d:'清掉一个猴子营地',at:()=>W('jun',-34,30),on:'camp',f:c=>c.i==='jun',c:1,l:8,o:260},
 {n:'救出企鹅',d:'打开关着企鹅的笼子',at:()=>W('jun',-20,-16),on:'free',f:k=>k==='penguin',c:1,l:9,o:320},
 {n:'大王：芭蕉王',d:'打赢芭蕉王',at:()=>W('jun',12,-24),on:'boss',f:k=>k==='ape',c:1,l:11,o:1000,s0:[['penguin','谢谢你！他们叫我一直做冰块，说要冰镇香蕉。'],['penguin','芭蕉王在最里面。他打到累的时候会头晕，那时候最好打。']]},
 {n:'自己的岛',d:'开船去我的小岛，盖一样东西',at:()=>W('home',3.6,-19),on:'build',c:1,l:11,o:300,s0:[['gary','第二块到手！只剩火山那一块了。'],['cat','等等，我们一直睡沙滩吗？南边有座没人的小岛，去盖个家吧！']]},
 {n:'守住一个晚上',d:'在我的小岛守住一晚',at:()=>W('home',3.6,-19),on:'raid',c:1,l:12,o:500,s0:[['straw','天黑以后海盗会来抢橘子树。盖好围墙和弹弓塔，再找我说「开始守夜」。']]},
 {n:'放松一下',d:'玩两次岛上的比赛',at:()=>{const[x,z]=[P.x,P.z];return NPC.filter(n=>n.act&&n.act!=='home').map(n=>W(n.i,n.x,n.z)).sort((a,b)=>hyp(a[0]-x,a[1]-z)-hyp(b[0]-x,b[1]-z))[0]},on:'play',c:2,l:13,o:500,s0:[['granny?','听说赛车、灌篮、对喷、丢骰子，每座岛都有大奖。去玩两次，练练身手！']]},
 {n:'打海盗船',d:'打沉 3 艘锅船',at:()=>{const e=ES.filter(e=>!e.dead).sort((a,b)=>hyp(a.x-P.x,a.z-P.z)-hyp(b.x-P.x,b.z-P.z))[0];return SAIL&&e?[e.x,e.z]:SAIL?[70,-110]:dockN()},on:'sink',c:3,l:14,o:700,s0:[['panda','锅盖船长的船队堵住了去火山的路！上船，把他们打沉！']]},
 {n:'铁锅火山',d:'开船去铁锅火山',at:()=>SAIL?IK('vol').dk:hyp(P.x-72,P.z+240)<70?IK('vol').din:dockN(),on:'isl',f:k=>k==='vol',c:1,l:15,o:300},
 {n:'救出老奶奶',d:'打开关着老奶奶的笼子',at:()=>W('vol',-32,4),on:'free',f:k=>k==='granny',c:1,l:16,o:800},
 {n:'拆掉大火炉',d:'砸坏 3 座大火炉',at:()=>{const b=BOX.filter(b=>!b.dead&&b.k==='stove').sort((a,b)=>hyp(a.x-P.x,a.z-P.z)-hyp(b.x-P.x,b.z-P.z))[0];return b?[b.x,b.z]:W('vol',2,-14)},on:'stove',c:3,l:17,o:900,s0:[['granny','孩子，他们逼我煮了三天火锅，连葱都没有！'],['granny','锅盖船长的机甲靠三座大火炉供热。先砸掉火炉，再去找他算账。']]},
 {n:'最后的大王：锅盖船长',d:'打赢锅盖船长 Dave',at:()=>W('vol',2,-14),on:'boss',f:k=>k==='dave',c:1,l:20,o:3000},
 {n:'橘子大派对',d:'回橘子湾找胖达村长',at:vilG,t:'panda',l:21,o:2000,s:[['panda','三块黄金橘子都回来了！快，拼起来！'],['gary','等一下……Dave 躲在桌子底下哭。'],['dave','我只是想煮一锅大家都喜欢的火锅……可是没有人来我家吃饭。'],['granny','傻孩子，请人吃饭，说一声就好了呀。'],['gary','那今晚就吃橘子火锅！'],['cat','……这个味道，我真的不敢想。'],['panda','<b>黄金大橘子</b>送给你！以后大海随便你闯，更厉害的大王和比赛都等着你！']],g:'cha5'}];
const CQ=()=>Q[S.q],qC=()=>{const q=CQ();return q&&q.c||0};
function ev(k,v){tutEv(k,v);evS(k,v);const q=CQ();if(!q||q.on!==k||q.f&&!q.f(v))return;S.qn+=k==='wood'?v:1;hudQ();if(S.qn>=q.c)qDone();else save()}
const recheck=()=>{const q=CQ();if(!q)return;if(q.on==='free'&&S.own.includes(q.v)||q.on==='boss'&&S.boss[q.v]||q.on==='isl'&&S.isl.includes(q.v))return qDone();if((q.on==='stove'||q.on==='mill_')&&!BOX.some(b=>b.k===q.on&&!b.dead))return qDone();if(q.on==='build'&&Object.keys(S.base).length)qDone();if(q.on==='chest'&&S.chest.includes(0))qDone()};
function qDone(){const q=CQ();if(!q)return;S.q++;S.qn=0;S.qp=[];if(q.join)setTimeout(()=>joinH(q.join),1700);S.bank+=q.o;const to=q.l;let v=need(S.lv)*.5;if(S.lv<to){v=need(S.lv)-S.xp;for(let l=S.lv+1;l<to;l++)v+=need(l)}SX.fan();if(!BS)big('任务完成',`${q.n}　+${fN(q.o)} 橘子`,'gr');xp(Math.ceil(v));if(q.g)give(q.g);save();hudQ();hudP();const n=CQ();setTimeout(()=>{const go=()=>{if(st!=='play')return;if(DLG||BS&&!BS.dead||CARD){setTimeout(go,900);return}if(n&&n.s0&&S.q===Q.indexOf(n))talk(n.s0.map(l=>[l[0].replace('granny?',S.own.includes('granny')?'granny':'panda'),l[1]]),recheck);else recheck();if(!n&&!S.end){S.end=1;save();confetti();big('大冒险完成！','大海随便你闯','bs')}};go()},1500);if(window.HOW)HOW.xp(30+S.q*4)}
/* ---------- 说话 ---------- */
let CARD=0,dlT=0;const WHO={panda:'胖达村长',gary:'Gary',cat:'小猫',orange:'橘子头',rabbit:'兔子船匠',penguin:'企鹅',granny:'老奶奶',straw:'稻草人管家',dave:'锅盖船长 Dave',crab:'钳老大',ape:'芭蕉王'};
function talk(L,f,nm){for(const k in HOLD)rel(k);J.id=null;J.x=J.y=0;stick();DLG={L,i:0,f,nm};$('dlg').hidden=false;document.body.classList.add('dl');dlS()}
function dlS(){const D=DLG,[k,t]=D.L[D.i];const f=BOSS[k]&&k!=='dave'?art('b-'+k):face(k);$('dim').src=f;tx('dnm',D.nm||WHO[k]||k);D.txt=t;D.n=0;D.plain=t.replace(/<[^>]+>/g,'');$('dtx').textContent='';$('dgo').textContent=D.i<D.L.length-1?'继续 ▶':'好！';clearInterval(dlT);dlT=setInterval(()=>{if(!DLG)return clearInterval(dlT);D.n+=2;if(D.n>=D.plain.length){$('dtx').innerHTML=t;clearInterval(dlT);D.n=1e9}else{$('dtx').textContent=D.plain.slice(0,D.n);if(D.n%4===0)SX.say()}},34)}
function dlN(sk){const D=DLG;if(!D)return;if(!sk&&D.n<1e8){clearInterval(dlT);D.n=1e9;$('dtx').innerHTML=D.txt;return}if(!sk&&++D.i<D.L.length){SX.tap();dlS();return}clearInterval(dlT);DLG=null;$('dlg').hidden=true;document.body.classList.remove('dl');D.f&&D.f()}
$('dlg').onclick=e=>{e.stopPropagation();dlN(e.target.id==='dsk')};
/* 拿到新东西的卡片 */
function card(t,n,img,r,d,s,f){CARD=1;const e=$('got');e.innerHTML=`<div style="--r:${r?r.c:'#f0901a'}"><em>${t}</em><img alt="" src="${img}"><b>${n}</b>${r?`<i>${r.n}</i>`:''}<p>${d}</p>${s?`<p class="st">${s}</p>`:''}<button class="btn">收下</button></div>`;e.hidden=false;SX.fan();const ok=e.querySelector('button');ok.onclick=()=>{SX.tap();e.hidden=true;CARD=0;f&&f()}}
const confetti=()=>{for(let i=0;i<5;i++)setTimeout(()=>{spark(P.x+(Math.random()-.5)*6,P.y+4,P.z+(Math.random()-.5)*6,30,PARTY,8,{l:1.4});puff(P.x,P.y+3,P.z,24,PARTY,8,7,.2);SX.star()},i*350)};
/* ---------- 可以互动的东西 ---------- */
let IA=null;const dockN=()=>{const I=IS.slice().sort((a,b)=>hyp(a.dk[0]-P.x,a.dk[1]-P.z)-hyp(b.dk[0]-P.x,b.dk[1]-P.z))[0];return[I.din[0],I.din[1]]};
const cagePos=c=>[c.x,c.z];
function findIA(){let b=null,bd=3;const t=(x,z,o,r=2.9)=>{const d=hyp(x-P.x,z-P.z);if(d<r&&d<bd+(o.pr||0)){bd=d;b=o}};
 if(SAIL){for(const I of IS){const d=hyp(I.dk[0]-SH.x,I.dk[1]-SH.z);if(d<10)return{n:'靠岸：'+I.n,f:()=>land(I)}}return null}
 for(const n of NPC){if(n.q&&S.q<7)continue;const[x,z]=W(n.i,n.x,n.z);t(x,z,{n:n.n,f:()=>npcGo(n)})}
 CHEST.forEach((c,i)=>{if(!S.chest.includes(i)){const[x,z]=W(c[0],c[1],c[2]);t(x,z,{n:'打开宝箱',f:()=>chest(i)})}});
 for(const c of CP_)if(campK(c)&&c.clr)t(c.x,c.z,{n:'打开笼子',f:()=>free(c)},3.4);
 if(S.q>=8)for(const I of IS)t(I.din[0],I.din[1],{n:'上船',f:()=>board(I)},4.2);if(S.q>=3)for(const I of IS)if(I.fp)t(I.fp[0],I.fp[1],{n:'钓鱼',f:()=>fishGo(I)},2.4);lifeIA(t);{const q=CQ();if(q&&q.pk)q.pk.p.forEach((p,i)=>{if(!S.qp.includes(i)){const[x,z]=spot(IK(q.pk.i),p[0],p[1]);t(x,z,{n:q.pk.n,f(){if(S.qp.includes(i))return;S.qp.push(i);SX.star();spark(x,hAt(x,z)+1,z,24,JUI,6);fx('pil',x,hAt(x,z),z,0xffe04a,{r:1,h:6,l:.6});ev('pick',i)}},3)}})}
 for(const k in BOSS){const B_=BOSS[k],[x,z]=W(B_.i,...B_.at);if(!BS&&(S.boss[k]||S.q===B_.q))t(x,z,{n:S.boss[k]?'再打一次：'+B_.n:'挑战：'+B_.n,f:()=>bossGo(k)},B_.r*.62),bd=3}
 return b}
const NPCQ=n=>{const q=CQ();return q&&q.t===n.k&&n.i===(q.ti||'vil')?q:null};
function npcGo(n){SX.tap();P.a=Math.atan2(IK(n.i).x+n.x-P.x,IK(n.i).z+n.z-P.z);const q=NPCQ(n);if(q){talk(q.s,()=>{if(q===Q[7]){S.wood=Math.max(0,S.wood-10);S.sail1=1}qDone()});return}
 const L=(n.l||(S.end?['今天的海风有橘子味，真舒服。','要不要再去挑战大王？他们又变强了哦。']:['去吧，橘子英雄！跟着黄色的箭头走就对了。'])).map(t=>[n.k,t]);talk(L,n.sh?()=>page({forge:'gear'}[n.sh]||n.sh):n.act==='home'?()=>homeUI():n.act?()=>actUI(n.act):null,n.n)}
function chest(i){const c=CHEST[i];S.chest.push(i);SX.fan();const[x,z]=W(c[0],c[1],c[2]);spark(x,hAt(x,z)+.8,z,26,JUI,7);loot(x,z,c[4],10);if(c[3])setTimeout(()=>give(c[3]),500);save();ev('chest',i)}
function free(c){const k=c.w;c.w='';if(!S.own.includes(k))S.own.push(k);HP[k]=mhp(k);save();c.open=0;fx('pil',c.x,hAt(c.x,c.z),c.z,0xffe04a,{r:2,h:9,l:.9});confetti();card('新伙伴',HERO[k].n,face(k),{n:HERO[k].j,c:HERO[k].c},HERO[k].d,HERO[k].s.map(s=>s[0]).join('、'),()=>{ev('free',k);hudP(1);btns()});c.t=60;hero(k).then(()=>hudP(1)).catch(()=>{})}
function bossGo(k){const D=BOSS[k];if(S.boss[k]){bSel=k;page('bsel');return}if(S.lv<D.lv-2&&!S.boss[k])toast(`${D.n}很强，建议先到 ${D.lv} 级`,3200);talk(D.say.map(t=>[k,t]),()=>bossOn(k),D.n)}
function bossDie(){const b=BS;b.dead=1;b.dt=0;HZ=[];PJ=[];LAT=[];slow=1.6;shk=1;SX.boom(1);b.stT=0;M=M.filter(m=>!m.nr);const k=b.k,D=b.D,first=!S.boss[k];S.boss[k]=(S.boss[k]||0)+1;if(b.star&&!ACT){const o=S.bs[k]||0;if(b.star>o){S.bs[k]=b.star;S.bank+=b.star*1500;S.stone+=b.star*8;setTimeout(()=>toast(`${'★'.repeat(b.star)} 第一次过！+${fN(b.star*1500)} 橘子 +${b.star*8} 石头`,3600),3200)}}else if(!S.bs[k]&&!ACT)S.bs[k]=0;if(ACT&&/^(inf|tow)$/.test(ACT.k)){setTimeout(()=>{if(BS===b)bossOff()},2200);return}
 if(!S.forms.includes(D.form)){S.forms.push(D.form);S.form=D.form}save();setTimeout(()=>{if(BS!==b)return;boomF(b.x,b.gy,b.z,6,PARTY,2);loot(b.x,b.z,first?300:140+b.lv*14,24);confetti();bossOff();big('打赢了！',D.n+(first?' '+(D.got||'交出一块黄金橘子'):' 又输了一次'),'gr');xp(Math.round(need(S.lv)*.3));if(first)setTimeout(()=>{give(D.gear);const f=()=>{if(CARD)return setTimeout(f,300);card('学会变身',FORM[D.form].n,art('f-'+D.form),{n:'变身',c:D.c},FORM[D.form].d+'。气满了就能变，在「伙伴」里可以换','',()=>ev('boss',k))};setTimeout(f,300)},1600);else ev('boss',k)},2300)}
/* 会被打坏的东西 */
CAMP.forEach((c,i)=>{if(c[6]&&/^[sp]t\d/.test(c[6])){const[x,z]=W(c[0],c[1]+4.5,c[2]-1),h=c[6][0]==='s'?900:4200;BOX.push({k:c[6][0]==='s'?'stove':'mill_',s:c[6][0]==='s'?1:1.5,x,z,r:1.5,hp:h,mx:h,id:c[6],dead:(S.side[c[6]]||0)})}});
function boxHit(b,m){const v=Math.round(atk()*m*.9);b.hp-=v;b.fl=.12;num(b.x,hAt(b.x,b.z)+2.4,b.z,v,'#ffc08a',17);SX.hit();if(b.hp<=0&&!b.dead){b.dead=1;boomF(b.x,hAt(b.x,b.z),b.z,4,FIRE,2);loot(b.x,b.z,120,8);b.f?b.f():(S.side[b.id]=1,save(),ev(b.k))}}
function worldDraw(dt){for(const n of NPC){const[x,z]=W(n.i,n.x,n.z),d=hyp(x-P.x,z-P.z);if(d>70||n.q&&S.q<7)continue;if(ACT&&ACT.own)continue;const y=hAt(x,z),nr=d<5&&!SAIL;n.r=tA(n.r??n.a,nr?Math.atan2(P.x-x,P.z-z):n.a,Math.min(1,dt*6));manH(n.k,NPCQ(n)&&Math.sin(TT*5)>0?7:0,x,y+Math.abs(Math.sin(TT*2.2+n.x))*.05,z,n.r,1.75);const q=NPCQ(n);if(q||n.act)prop(q?'excl':n.act==='home'?'hamr':'flagA',x,y+2.35+Math.sin(TT*3)*.12,z,q?1:.8,cy)}
 CHEST.forEach((c,i)=>{const[x,z]=W(c[0],c[1],c[2]);if(hyp(x-P.x,z-P.z)>70)return;const o=S.chest.includes(i),y=hAt(x,z);if(!o){prop('chest',x,y,z,1.35*(1+Math.max(0,Math.sin(TT*3+i))*.05),Math.atan2(IK(c[0]).x-x,IK(c[0]).z-z));if(Math.random()<dt*3)spark(x,y+1,z,1,JUI,1.4,{g:-2,l:.9})}});
 for(const c of CP_){if(hyp(c.x-P.x,c.z-P.z)>70||BS)continue;const y=hAt(c.x,c.z);if(campK(c)){prop('cage',c.x,y,c.z,1);manH(c.w,Math.sin(TT*6)>0?7:0,c.x,y+.2,c.z,Math.atan2(P.x-c.x,P.z-c.z),1.45);if(c.clr)prop('excl',c.x,y+3.4+Math.sin(TT*4)*.12,c.z,1.1,cy)}else if(!(c.w||'').startsWith('st')||1){prop('stump',c.x,y,c.z,1.1);if(Math.random()<dt*9)spark(c.x,y+.6,c.z,1,FIRE,1,{g:-4})}}
 for(const b of BOX)if(!b.dead&&hyp(b.x-P.x,b.z-P.z)<80){b.fl=(b.fl||0)-dt;const y=hAt(b.x,b.z);prop(b.k,b.x,y,b.z,b.s||1,b.a||0,0,0,b.fl>0?FL_:null);if(b.hp<b.mx)hpBar(b.x,y+3.2,b.z,1.8,b.hp/b.mx,0xffa02a);if(b.k==='stove'&&Math.random()<dt*8)spark(b.x,y+2.2,b.z,1,FIRE,2,{g:-5,s:.6})}
 for(const I of IS)if(I.fp&&hyp(I.fp[0]-P.x,I.fp[1]-P.z)<60&&!(ACT&&/^(fish|photo)$/.test(ACT.k)))prop('rodP',I.fp[0]+Math.cos(I.fp[2])*1.1,hAt(I.fp[0],I.fp[1]),I.fp[1]-Math.sin(I.fp[2])*1.1,1,I.fp[2]);if(!(ACT&&ACT.own))spStep(dt);{const q=CQ();if(q&&q.pk&&hyp(IK(q.pk.i).x-P.x,IK(q.pk.i).z-P.z)<120)q.pk.p.forEach((p,i)=>{const g=S.qp.includes(i);if(g&&!q.pk.keep)return;const[x,z]=spot(IK(q.pk.i),p[0],p[1]),y=hAt(x,z);prop(q.pk.m,x,y+(q.pk.keep?0:.3+Math.sin(TT*3+i)*.1),z,q.pk.s,q.pk.keep?0:TT,0,0,g?cA.setRGB(1.6,1.4,.9):null);if(g?Math.random()<dt*5:Math.random()<dt*4)spark(x,y+1.6,z,1,JUI,1.5,{g:-2});if(!g)prop('excl',x,y+3.2+Math.sin(TT*4)*.12,z,.8,cy)})}
 for(const c of CHP){c.t+=dt}CHP=CHP.filter(c=>c.t<.3);
 for(const k in BOSS){const B_=BOSS[k];if(BS||!(S.boss[k]||S.q===B_.q))continue;const[x,z]=W(B_.i,...B_.at);if(hyp(x-P.x,z-P.z)<70){const y=hAt(x,z);at3(inst('hzr',FG_.ring,HZN,60,false),x,y+.15,z,B_.r*.6+Math.sin(TT*2)*.3,1,B_.r*.6+Math.sin(TT*2)*.3);prop('swordX',x,y+2+Math.sin(TT*2)*.15,z,1.3,TT)}}
 /* 任务的光柱 */const q=CQ(),t=q&&q.at&&!BS&&!(ACT)&&q.at();QT=t||null;if(t){const y=Math.max(0,hAt(t[0],t[1]));if(hyp(t[0]-P.x,t[1]-P.z)>4)at3(inst('qp',QPG,QPM,3,false),t[0],y,t[1],.8,16,.8,0,TT,0,cA.setHex(0xffd84a))}}
let QT=null;const QPG=(()=>{const g=FG_.pil.clone();return g})(),QPM=new T.MeshBasicMaterial({vertexColors:true,transparent:true,opacity:.62,blending:T.AdditiveBlending,depthWrite:false,side:2,toneMapped:false});
IT.excl=['！','',()=>{C(.62,.17,.5,GL(0xffc81a),0,.45,0,10,PI);o_(.13,GL(0xffc81a),0,.04,0)}];IT.flagA=['旗','',()=>{for(let i=0;i<5;i++)C(0,.13,.3,GL(0x4ad0ff),Math.sin(i*1.257)*.15,Math.cos(i*1.257)*.15+.2,0,4,0,0,-i*1.257);o_(.13,GL(0x4ad0ff),0,.2,0)}];IT.hamr=['锤','',()=>{C(1,.04,.5,0xb9773f,0,.2,0,8,0,0,.5);B(.34,.18,.18,0xb8c2cc,-.12,.44,0,0,0,.5)}];IT.swordX=['挑战','',()=>{for(const s of[-1,1]){C(1,.05,1.1,0xd8dde6,0,.5,s*.03,8,0,0,s*.7);O_(.17,0xffc83a,s*-.36,.92,s*.03,1,1.2,.5,0,0,s*.7)}}];
/* ---------- 第一次玩：边走边教 ---------- */
let TU=null;const TUT=[['move','左边按住拖动，就能走路',()=>P.sp>2],['cam','右边空的地方拖一拖，可以转镜头',()=>cyT>0],['basic','按大按钮「打」，敲敲旁边的木箱',0,'a'],['dodge','按「闪」会翻滚，这时候谁都打不到你',0,'d'],['beam','按住「气」攒力，放开就喷出橘子光波',0,'c']];
function tutEv(k,v){if(TU&&TUT[TU.i]&&TUT[TU.i][0]===k)tutN()}
function tutN(){TU.i++;SX.star();TU.w=0;if(TU.i>=TUT.length){TU=null;S.tut=1;save();$('tip').hidden=true;P.ki=100;btns();toast('都学会了！跟着<b>黄色光柱</b>去找胖达村长',3600);return}tutS()}
function tutS(){const t=TUT[TU.i];if(t[3]){btns();const e=btE(t[3]);e&&e.classList.add('hl')}if(t[0]==='beam')P.ki=Math.max(P.ki,60);$('tip').hidden=false;$('tip').querySelector('p').innerHTML=t[1]}
function tutStep(dt){if(!TU)return;TU.w+=dt;const t=TUT[TU.i];if(t[2]&&TU.w>.5&&t[2]())tutN();else if(t[0]==='beam')P.ki=Math.max(P.ki,60)}
