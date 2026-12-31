/* ---------- 动作库：每个角色有自己的走路样子、招式姿势、发呆动作 ----------
   rot(部位, 轴, 角度)：在原来的动作上再转一点。轴 0 前后点头 1 左右转 2 左右歪 */
const RQ=new T.Quaternion(),RQ2=new T.Quaternion(),RV=new T.Vector3(),RAX=[[1,0,0],[0,1,0],[0,0,1]];
const BN={head:['Gary_|_Head','Dog_head'],spine:['Spine','Dog_body'],legR:['Leg1'],legL:['Leg-1'],calR:['Calf1'],calL:['Calf-1'],tail:['tail'],neck:['neck'],fl:['leg_FL','wing_FL'],fr:['leg_FR','wing_FR'],bl:['leg_BL','foot_BL'],br:['leg_BR','foot_BR'],cap:['Gary_|_Red_cap']};
function rotB(h,b,ax,an){const o=h.n[(BN[b]||[b]).find(n=>h.n[n])];if(!o||!an)return;h.f.getWorldQuaternion(RQ);RV.fromArray(RAX[ax]).applyQuaternion(RQ);o.parent.getWorldQuaternion(RQ2).invert();RV.applyQuaternion(RQ2).normalize();o.quaternion.premultiply(RQ.setFromAxisAngle(RV,an))}
const S_=(t,f,a=1)=>Math.sin(t*f)*a,HMP=u=>Math.sin(cl(u,0,1)*PI),INO=(u,e=.16)=>ss(0,e,u)*(1-ss(1-e,1,u));
/* 发呆动作：名字、几秒、姿势 f(u 进度, t 秒, 工具, k 淡入淡出) */
const EMO={
 gary:[['抓肚子',3,(u,t,q,k)=>{q.R([.25,-.15+S_(t,15,.14),1],k);q.L([-1,.1,.1],k*.4);q.F.rotation.x-=.14*k;q.r('head',2,S_(t,3,.12)*k)}],
  ['偷吃橘子',3.4,(u,t,q,k)=>{const n=Math.min(3,Math.floor(u*4)),e=HMP(u*4%1);q.R([lerp(.5,-.1,e),lerp(.1,1,e),1],k);q.r('head',0,.22*e*k);q.r('head',1,S_(t,2.1,.5)*k*(1-e));if(u<.85)q.hand('orange',1-n*.24,1);if(e>.9&&Math.random()<.4)spark(P.x+Math.sin(P.a)*.35,P.y+1.5,P.z+Math.cos(P.a)*.35,2,JUI,1.4)}],
  ['打瞌睡',5,(u,t,q,k)=>{const n=(t*.45)%1,d=n<.8?ss(0,.8,n):1-ss(.8,.9,n);q.r('head',0,.75*d*k);q.F.rotation.z+=S_(t,1.4,.07)*k+.12*d*k;q.F.rotation.x+=.16*d*k;q.R([.35,-1,.15],k);q.L([-.35,-1,.15],k);if(n>.8&&n<.83)q.say('嗯？！','#ffe04a');else if(Math.random()<.02)q.say('Z','#bfd8ff')}],
  ['大叔舞',4.2,(u,t,q,k)=>{const b=S_(t,9);q.F.position.x+=b*.16*k;q.F.rotation.z+=-b*.2*k;q.F.position.y+=Math.abs(S_(t,9))*.12*k;q.F.rotation.y+=S_(t,2.25,.5)*k;const a=Math.floor(t*9/PI/2)%2;q.R(a?[.3,1.2,.3]:[.5,-.2,1],k);q.L(a?[-.5,-.2,1]:[-.3,1.2,.3],k);q.r('head',2,b*.3*k);if(Math.random()<.08)q.say('♪',rnd(['#ff8ab0','#ffe04a','#8ad0ff']))}],
  ['秀肌肉',3,(u,t,q,k)=>{const f=u<.5?1:-1,s=1+Math.abs(S_(t,10))*.05;q.R([.9,.75,.15*f],k);q.L([-.9,.75,-.15*f],k);q.F.rotation.y+=f*.5*k;q.F.rotation.x-=.16*k;q.F.scale.x*=lerp(1,s*1.07,k);q.r('head',1,-f*.6*k);if(u>.48&&u<.5)q.say('嘿！','#ffb04a')}],
  ['肚皮弹弹',2.8,(u,t,q,k)=>{const b=Math.abs(S_(t,8));q.F.position.y+=b*.3*k;q.F.scale.y*=1+(b-.5)*.24*k;q.F.scale.x*=1-(b-.5)*.18*k;q.R([.7,-.1+b*.6,.6],k);q.L([-.7,-.1+b*.6,.6],k);if(b<.1)puff(P.x,P.y+.05,P.z,1,0xf0e6cc,1.4,.6)}]],
 cat:[['追尾巴',2.6,(u,t,q,k)=>{q.F.rotation.y+=u*u*(3-2*u)*12.566;q.r('head',1,.9*k);q.r('tail',1,-.9*k);q.F.position.y+=Math.abs(S_(t,14))*.12*k}],['舔爪子',3,(u,t,q,k)=>{q.F.rotation.x-=.3*k;q.r('fr',0,-1.3*k);q.r('head',0,(.4+S_(t,9,.22))*k);q.r('head',2,.25*k)}],['伸懒腰',2.6,(u,t,q,k)=>{q.F.rotation.x+=.42*HMP(u);q.r('head',0,-.7*HMP(u));q.r('tail',0,-.8*HMP(u))}],['耍帅',2.4,(u,t,q,k)=>{q.F.rotation.y+=.7*k;q.r('head',1,-.8*k);q.r('head',0,-.25*k);q.r('tail',2,S_(t,5,.6)*k);if(u>.5&&u<.52){q.say('哼。','#ffe04a');spark(P.x,P.y+1.3,P.z,8,0xffffff,2)}}]],
 penguin:[['拍翅膀',2.4,(u,t,q,k)=>{q.r('fl',2,(.9+S_(t,26,.6))*k);q.r('fr',2,-(.9+S_(t,26,.6))*k);q.F.position.y+=Math.abs(S_(t,13))*.2*k}],['滑一跤',2.6,(u,t,q,k)=>{const d=u<.2?ss(0,.2,u):u>.7?1-ss(.7,.9,u):1;q.F.rotation.x+=1.45*d;q.F.position.y+=.28*d;q.r('head',0,-.9*d);if(u>.2&&u<.23){q.say('哎哟','#bfeaff');puff(P.x,P.y+.1,P.z,6,0xffffff,2,1)}}],['摇摇舞',3.4,(u,t,q,k)=>{q.F.rotation.z+=S_(t,8,.36)*k;q.F.position.x+=S_(t,8,.1)*k;q.r('head',2,S_(t,8,-.4)*k);q.r('fl',2,.6*k);q.r('fr',2,-.6*k)}]],
 granny:[['腰酸背痛',3,(u,t,q,k)=>{q.F.rotation.x+=.4*k;q.R([.3,-.3,-1],k);q.L([-.2,-.6,.8],k);q.r('head',0,-.4*k);if(u>.3&&u<.32)q.say('哎哟我的腰','#e0b0ff')}],['打毛线',4,(u,t,q,k)=>{const s=S_(t,16,.16);q.R([-.1,.02+s,1],k);q.L([.1,.02-s,1],k);q.r('head',0,.35*k);q.hand('yarnB',.6,0)}],['突然跳舞',3.4,(u,t,q,k)=>{const b=S_(t,13);q.F.position.y+=Math.abs(b)*.35*k;q.F.rotation.y+=t*5*k;q.R([.4,1.3,.2+b*.3],k);q.L([-.4,1.3,.2-b*.3],k);if(u>.1&&u<.12)q.say('年轻真好！','#ff8ad0')}]],
 dave:[['秀肌肉',3,(u,t,q,k)=>{const f=S_(t,3)>0?1:-1;q.R([.95,.8,.1],k);q.L([-.95,.8,.1],k);q.F.rotation.y+=f*.6*k;q.F.rotation.x-=.2*k}],['大笑',2.6,(u,t,q,k)=>{q.R([.8,-.35,.4],k);q.L([-.8,-.35,.4],k);q.F.rotation.x-=(.24+S_(t,22,.05))*k;q.r('head',0,(-.35+S_(t,22,.12))*k);if(u>.2&&u<.22)q.say('哇哈哈哈！','#ffb04a')}],['照镜子',3,(u,t,q,k)=>{q.R([-.1,.5,1],k);q.L([-.6,.95,.2+S_(t,6,.2)],k);q.r('head',1,S_(t,2,.5)*k)}]],
 knight:[['敬礼',2.4,(u,t,q,k)=>{q.R([.2,.95,.45],k);q.L([-.12,-1,0],k);q.F.rotation.x-=.07*k}],['擦盔甲',3,(u,t,q,k)=>{q.R([-.3,-.1+S_(t,14,.16),.8],k);q.r('head',0,.4*k)}],['站岗偷懒',4,(u,t,q,k)=>{const d=ss(.2,.7,u)*(1-ss(.8,.85,u));q.F.rotation.x+=.35*d;q.r('head',0,.6*d);if(u>.82&&u<.84)q.say('我没睡！','#b8d0f0')}]],
 pumpkin:[['转头',2.6,(u,t,q,k)=>{q.r('head',1,ss(.1,.9,u)*6.283);if(u>.5&&u<.52)q.say('嘻嘻','#ffa04a')}],['吓人',2.4,(u,t,q,k)=>{const b=HMP(u);q.R([.6,.9,.5+S_(t,18,.12)],k);q.L([-.6,.9,.5-S_(t,18,.12)],k);q.F.position.y+=b*.4;q.F.rotation.x+=.2*b;if(u>.4&&u<.42){q.say('哇！','#c8a0ff');spark(P.x,P.y+1.4,P.z,12,[0xc8a0ff,0xffa04a],3)}}],['飘起来',3.4,(u,t,q,k)=>{q.F.position.y+=(.5+S_(t,3,.15))*k;q.F.rotation.z+=S_(t,2,.25)*k;q.R([1,.2,.1],k);q.L([-1,.2,.1],k)}]],
 astro:[['飘浮',3.6,(u,t,q,k)=>{q.F.position.y+=(.7+S_(t,2,.2))*k;q.F.rotation.x+=S_(t,1.2,.4)*k;q.F.rotation.z+=S_(t,.9,.4)*k;q.R([.9,.5,.3],k);q.L([-.9,.2,.5],k);q.r('legR',0,-.4*k);q.r('legL',0,.3*k)}],['插旗子',2.8,(u,t,q,k)=>{q.R([.2,lerp(1.2,-.3,ss(.2,.4,u)),1],k);q.hand('flagA',1,1);if(u>.4&&u<.42)puff(P.x,P.y,P.z,8,0xe8ecf4,2,1)}],['打电话回家',3,(u,t,q,k)=>{q.R([.25,.9,.25],k);q.r('head',2,.3*k);if(u>.3&&u<.32)q.say('喂？有橘子吗？','#b0c8ff')}]]};
const IDS7=1.35;let IDA=null,IDW=14;const emoL=k=>EMO[k]||EMO.gary;
function emoGo(i){const e=emoL(P.k)[i];if(e){S.kn.emo=1;IDA={e,t:0,m:1}}}
function idleStep(dt){const busy=P.sp>.5||P.act||P.ch>0||P.air||P.stun>0||P.dead>0||HOP||P.zp||P.emo>0||P.burst>0||foes().some(m=>m.ag&&hyp(m.x-P.x,m.z-P.z)<14);if(busy||(TU||FL||!$('tip').hidden)&&!(IDA&&IDA.m)){IDA=null;IDW=12+Math.random()*6;return}if(IDA){IDA.t+=dt;if(IDA.t>=IDA.e[1]*IDS7){IDA=null;IDW=14+Math.random()*10}}else if((IDW-=dt)<0){const L=emoL(P.k);let e=rnd(L);if(e===idleStep.l)e=L[(L.indexOf(e)+1)%L.length];idleStep.l=e;IDA={e,t:0}}}
/* 每个角色跑起来的样子 */
const RUNP={
 gary(q,w,v){q.F.rotation.z+=S_(w,1,.1);q.r('head',2,S_(w,1,-.14));q.r('head',0,Math.abs(S_(w,1))*.1);if(v>.95){const f=S_(w,2,.45);q.R([.55,.15+f,-.8],.85);q.L([-.55,.15-f,-.8],.85);q.F.rotation.x+=.12}},
 cat(q,w){q.F.rotation.x+=S_(w,1.5,.1);q.r('tail',1,S_(w,.8,.5));q.F.position.y+=Math.abs(S_(w,.75))*.1},
 penguin(q,w){q.F.rotation.z+=S_(w,1,.24);q.F.position.y+=Math.abs(S_(w,1))*.07;q.r('fl',2,.7+S_(w,2,.3));q.r('fr',2,-.7-S_(w,2,.3));q.r('head',2,S_(w,1,-.22))},
 granny(q,w){q.F.rotation.x+=.18;q.r('head',0,-.2);q.L([-.35,-.55,.6+S_(w,1,.15)],.8);q.F.rotation.z+=S_(w,1,.07)},
 dave(q,w){q.F.rotation.x-=.16;q.F.rotation.z+=S_(w,1,.13);q.r('head',0,-.16);q.R([.75,-.5,S_(w,1,.5)],.7);q.L([-.75,-.5,-S_(w,1,.5)],.7)},
 knight(q,w){q.F.rotation.x-=.05;q.R([.25,-.45,S_(w,1,.95)],.8);q.L([-.25,-.45,-S_(w,1,.95)],.8)},
 pumpkin(q,w){q.F.position.y+=.18+S_(w,.5,.08);q.F.rotation.x+=.2;q.r('head',1,S_(w,.5,.35));q.R([.8,.1,-.7],.8);q.L([-.8,.1,-.7],.8)},
 astro(q,w){q.F.position.y+=Math.abs(S_(w,.5))*.34;q.F.rotation.x+=.08;q.R([.85,.1+S_(w,.5,.3),.2],.7);q.L([-.85,.1-S_(w,.5,.3),.2],.7)}};
/* Gary 的招式：挥勺、肚子撞、屁股撞、高尔夫 */
const ATKP={
 bump(q,u){const e=u<.3?-ss(0,.3,u)*.5:Math.sin((u-.3)/.7*PI);q.F.position.z+=e*.42;q.F.rotation.x-=e*.42;q.F.scale.z*=1+Math.max(0,e)*.24;q.R([.8,.15,-.7],1);q.L([-.8,.15,-.7],1);q.r('head',0,-.2*e)},
 butt(q,u){const s=ss(0,.35,u)*(1-ss(.75,1,u));q.F.rotation.y+=PI*s;q.F.position.z+=Math.sin(u*PI)*.5;q.F.rotation.x+=.42*s;q.R([.4,.9,.3],1);q.L([-.4,.9,.3],1);q.r('head',1,.7*s)},
 golf(q,u){const w=u<.32?-ss(0,.32,u):lerp(-1,1.5,ss(.32,.62,u));q.F.rotation.y+=-w*.85;q.R([lerp(.9,-.7,(w+1)/2.5),w<.2?.5-(w+1)*1.2:w*.9,.75],1);q.L([lerp(.5,-.9,(w+1)/2.5),w<.2?.4-(w+1)*1.1:w*.9,.75],1);q.r('legR',2,-.25*ss(.4,.7,u));q.F.position.y+=ss(.5,.65,u)*(1-ss(.8,1,u))*.3},
 whiff(q,u,t){q.F.rotation.y+=ss(0,.8,u)*4*PI;q.F.rotation.z+=S_(t,16,.22)*(1-u);q.R([1,.25,.1],1);q.L([-1,.25,.1],1);q.r('head',2,S_(t,14,.35));if(u>.7&&!P.act.sd){P.act.sd=1;num(P.x,P.y+2.3,P.z,rnd(['打空了…','哎哟','头好晕']),'#ffe0a0',20)}},
 juggle(q,u,t){const b=u<.4;q.R(b?[.35,.3+S_(t,26,.3),.8]:[.2,.75,1],1);q.L(b?[-.35,.3-S_(t,26,.3),.8]:[-.9,.2,-.4],1);q.F.rotation.x+=b?-.2:.22;q.r('legL',0,b?-.9:.4);if(b)for(let i=0;i<3;i++){const a=t*14+i*2.09;prop('orange',P.x+Math.cos(P.a)*Math.cos(a)*.45+Math.sin(P.a)*.5,P.y+1.9+Math.sin(a)*.4,P.z-Math.sin(P.a)*Math.cos(a)*.45+Math.cos(P.a)*.5,.8,a)}},
 sumo(q,u,t){if(u<.42){const s=ss(0,.2,u)*(1-ss(.3,.42,u));q.F.rotation.z+=.38*s;q.r('legL',2,-1.05*s);q.F.scale.y*=1-.16*(1-s);q.R([.9,-.5,.35],1);q.L([-.9,-.5,.35],1)}else{const e=Math.sin((u-.42)/.58*PI);q.R([.15,.15,1],1);q.L([-.15,.15,1],1);q.F.position.z+=e*.4;q.F.rotation.x+=.3*e;q.F.scale.y*=1-.12*e}},
 dizzy(q,u,t){q.F.rotation.z+=S_(t,9,.3)*(1-u);q.F.rotation.x+=Math.cos(t*9)*.2*(1-u);q.R([1,.3+S_(t,12,.3),0],1-u);q.L([-1,.3-S_(t,12,.3),0],1-u);for(let i=0;i<3;i++){const a=TT*6+i*2.09;prop('star',P.x+Math.sin(a)*.5,P.y+2.15,P.z+Math.cos(a)*.5,.5*(1-u),a)}},
 power(q,u,t){const j=S_(t,60,.03);q.F.position.x+=j;q.R([.8,u<.4?-.6:1.1,.1],1);q.L([-.8,u<.4?-.6:1.1,.1],1);q.F.rotation.x-=u<.4?-.3:.24;q.F.position.y+=u<.4?0:HMP((u-.4)/.6)*.6;q.r('head',0,u<.4?.4:-.45)}};
/* 一招三段：同一招连着用，姿势会换 */
function garyAct(n){const i=n%3,v=Math.floor(n/3)%2;P.act.p=v?['bump','butt','golf'][i]:'';if(i===2){const c0=HITN;aft(.5,()=>{if(HITN===c0&&!P.act&&!P.air&&P.sp<1.5&&!BOX.some(b=>!b.dead&&hyp(b.x-P.x,b.z-P.z)<4)){act('whiff',.85,{p:'whiff'});SX.skid()}})}}
let HITN=0;
function motion(F,h,dt,set){const w=P.wk=(P.wk||0)+dt*(6.5+P.sp*1.15),A=P.act,q={F,r:(b,a,v)=>rotB(h,b,a,v),R:(d,k)=>set(1,d,k),L:(d,k)=>set(-1,d,k),say:(s,c)=>{if(TT-(q_say||-9)>.4){q_say=TT;num(P.x,P.y+2.3,P.z,s,c,22)}},hand(k,s,sd){const a=P.a,o=sd?.3:0;prop(k,P.x+Math.sin(a)*.5+Math.cos(a)*o,P.y+1.05,P.z+Math.cos(a)*.5-Math.sin(a)*o,s,a)}};h.w.updateMatrixWorld(true);
 if(A&&A.p){ATKP[A.p](q,cl(A.t/A.T,0,1),A.t);return}
 if(IDA&&P.sp<.5&&!A){const u=IDA.t/(IDA.e[1]*IDS7);IDA.e[2](u,IDA.t*.6,q,INO(u,.22));return}
 if(P.sp>.8&&!A&&!P.ar7&&!P.goose&&!(P.ch>0)){(RUNP[P.k]||RUNP.gary)(q,w,P.sp/6.2);return}
 if(P.wob>0){P.wob-=dt;const k=P.wob/.7;q.F.rotation.z+=S_(TT,17,.26)*k;q.R([1,.3+S_(TT,24,.6),.1],k);q.L([-1,.3-S_(TT,24,.6),.1],k)}
 else if(!A&&!P.air&&!(P.ch>0)&&P.k==='gary')q.r('head',1,S_(TT,.7,.14))}
let q_say=0;
const emoPg=()=>['动作',`<p class="nt">${HERO[P.k].n}会的动作。换角色，动作也不一样。</p><div class="mg">${emoL(P.k).map((e,i)=>`<button data-em="${i}">${im(face(P.k))}${e[0]}</button>`).join('')}</div>`];
/* 武器越稀有，挥起来越夸张：普通的什么都没有，稀有拖光，史诗带星火，传说掀起冲击波 */
function wpFx(i){if(P.burst>0)return;const g=GEAR[S.eq.w];if(!g||g.r<1)return;const r=g.r,c=parseInt(RAR[r].c.slice(1),16),a=P.a;aft(.11,()=>{const x=P.x+Math.sin(a)*1.1,z=P.z+Math.cos(a)*1.1;fx('arc',P.x,P.y+.95,P.z,c,{r:2.1+r*.45,ry:a+(i%2?.35:-.35),l:.2+r*.03});if(r>=2)spark(x,P.y+1,z,5+r*4,[c,0xffffff],3.5+r,{s:.35+r*.06});if(r>=3){fx('ring',x,P.y+.15,z,c,{r:1.6+r*.7,l:.3});shk=Math.max(shk,.08)}if(r>=4){fx('pil',x+Math.sin(a)*1.6,P.y,z+Math.cos(a)*1.6,c,{r:.8,h:6,l:.35});shk=Math.max(shk,.18)}})}
