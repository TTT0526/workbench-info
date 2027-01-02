/* ---------- 画面、镜头、回放、按键 ---------- */
import * as T from 'three';
import {PI,cl,mix,sm,ap,rnd,cnv,mat,fuse,M4,sph,worm} from './kit.js';
import {Gary,KEYS} from './gary.js';
import {envLight} from './light.js';
import {buildHouse,sky,FH,L,R,PZ,LX,HOLE,SP} from './house.js';
import {FX} from './fx.js';
import {Sim,OR} from './sim.js';
import {Snd} from './snd.js';
import {PROPS} from './props/index.js';
const $=i=>document.getElementById(i),cv=$('c'),Q=new URLSearchParams(location.search),TEST=Q.has('test');
const r=new T.WebGLRenderer({canvas:cv,antialias:true,powerPreference:'high-performance',preserveDrawingBuffer:TEST});r.shadowMap.enabled=true;r.shadowMap.type=T.PCFSoftShadowMap;
const sc=new T.Scene(),cam=new T.PerspectiveCamera(24,1,1,90),lt=envLight(r,sc);lt.key.position.set(-3.5,13,10);lt.key.target.position.set(-.6,4,0);Object.assign(lt.key.shadow.camera,{left:-7.2,right:5.6,top:8.6,bottom:-7});lt.key.shadow.mapSize.set(1536,1536);sky(sc);
const H=buildHouse(sc);
/* 道具自己把样子和声音装上去 */for(const p of PROPS){const me=(g,mt,x=0,y=0,z=0,pa=H.g,c=1)=>{const a=new T.Mesh(g,mt);a.position.set(x,y,z);a.castShadow=!!c;a.receiveShadow=true;pa.add(a);return a},gr=(x=0,y=0,z=0,pa=H.g)=>{const a=new T.Group();a.position.set(x,y,z);pa.add(a);return a};Object.assign(H.W,p.W);p.build&&p.build(H,me,gr);H.props.push(p);if(p.sounds)Snd.add(p.sounds)}
const fx=new FX(sc),gP=new Gary(sc,{thief:1}),gH=new Gary(sc);
/* 手上的东西：汤勺、汽水 */
const ladle=new T.Group();{const m=mat(0xc2c8cc,{r:.3,m:.75,env:1.1}),a=new T.Mesh(new T.CylinderGeometry(.013,.013,.42,8),m),b=new T.Mesh(sph(.06,12,8),m);a.position.y=.16;b.position.y=.38;b.scale.y=.6;ladle.add(a,b);sc.add(ladle)}
const sodaM=H.bot.clone(true);sc.add(sodaM);
/* 手里的东西会自己对准嘴巴 */const hv=new T.Vector3(),mv_=new T.Vector3(),UPv=new T.Vector3(0,1,0),hq=new T.Quaternion();function inHand(o,near,back){const A=gH.arms[0];A.q.updateWorldMatrix(true,false);hv.set(0,.06,.02);A.q.localToWorld(hv);gH.face(0,-.2,.4,mv_).sub(hv);const d=mv_.length(),k=sm(1-(d-near)/.25);mv_.normalize().lerp(UPv,1-k).normalize();hq.setFromUnitVectors(UPv,mv_);o.quaternion.copy(hq);o.position.copy(hv).addScaledVector(mv_,-back)}
/* 橘子 */
const OM=(()=>{const g=sph(1,20,14),p=g.attributes.position;for(let i=0;i<p.count;i++){const y=p.getY(i),d=1-.1*Math.exp(-((1-y)**2)/.02)-.05*Math.exp(-((1+y)**2)/.02);p.setXYZ(i,p.getX(i)*1.03,y*.94*d,p.getZ(i)*1.03)}g.computeVertexNormals();const lf=sph(1,10,6);const G=fuse([{g,c:0xf58a16},{g:worm([[0,.8,0],[.01,1.0,0],[.05,1.14,0]],u=>.07-.02*u,{n:5,k:6}),c:0x6b4a22},{g:lf,c:0x3f9a3a,m:M4(.3,1.0,.04,.34,.05,.17,0,.2,.35)}]);const pores=new T.CanvasTexture(cnv(128,128,(c)=>{c.fillStyle='#808080';c.fillRect(0,0,128,128);for(let i=0;i<700;i++){c.fillStyle=`rgba(40,40,40,${rnd(.1,.4)})`;c.beginPath();c.arc(rnd(128),rnd(128),rnd(.6,1.5),0,7);c.fill()}}));pores.wrapS=pores.wrapT=T.RepeatWrapping;pores.repeat.set(3,2);const m=new T.InstancedMesh(G,mat(0xffffff,{vc:true,r:.5,bump:pores,bs:.8,rim:.8,env:.7}),48);m.castShadow=m.receiveShadow=true;m.frustumCulled=false;m.instanceMatrix.setUsage(T.DynamicDrawUsage);sc.add(m);return m})();
/* 视线：淡淡的一片光，一眼知道他看得到哪里 */
const cone=(()=>{const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute([0,1.25,0,1,.02,0,1,2.0,0],3));g.setAttribute('uv',new T.Float32BufferAttribute([0,.5,1,0,1,1],2));g.setIndex([0,1,2]);const m=new T.Mesh(g,new T.MeshBasicMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,map:new T.CanvasTexture(cnv(128,64,(c)=>{const a=c.createLinearGradient(0,0,128,0);a.addColorStop(0,'rgba(255,255,255,.85)');a.addColorStop(.6,'rgba(255,255,255,.4)');a.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=a;c.fillRect(0,0,128,64)}))}));m.renderOrder=5;sc.add(m);return m})();
/* ---------- 规则和声音接起来 ---------- */
const v3=new T.Vector3(),v4=new T.Vector3(),log=[];let best=+(store('b')||0),plays=+(store('n')||0),replay=null,saved=null,sT=0;
function store(k,v){try{if(v===undefined)return localStorage.getItem('gprank.'+k);localStorage.setItem('gprank.'+k,v)}catch(e){return null}}
const S=new Sim({W:H.W,fx,roofTop:H.roofTop,head:()=>{gP.apply();gP.top(v3);gP.hat.getWorldQuaternion(q0);v4.set(0,1,0).applyQuaternion(q0);return{x:v3.x,y:v3.y,z:v3.z,r:Math.atan2(v4.x,v4.y)}},snd:(n,o)=>{log.push([S.t,n,o]);if(log.length>500)log.splice(0,200);if(!S.title)Snd.play(n,o)},ev:onEv});const q0=new T.Quaternion();
gP.P=S.p.P;gH.P=S.h.P;
const words=[];const w0=fx.word.bind(fx);fx.word=(s,x,y,o)=>{words.push([S.t,s,x,y,o]);if(words.length>60)words.shift();w0(s,x,y,o)};
/* ---------- 录下来，挑最好笑的一段重播 ---------- */
const HZ=30,RN=HZ*16,KN=KEYS.length,WK=Object.keys(H.W),ON=48,FS=KN*2+ON*5+WK.length+1+150*9,ring=[];let recT=0,ri=0;
function rec(){let f=ring.length<RN?new Float32Array(FS):ring.shift();let o=0;for(const P of[S.p.P,S.h.P])for(const k of KEYS)f[o++]=P[k];for(let i=0;i<ON;i++){const q=S.os[i];if(q){f[o]=q.x;f[o+1]=q.y;f[o+2]=q.z;f[o+3]=q.rot;f[o+4]=q.s==='gone'?0:1}else f[o+4]=0;o+=5}for(const k of WK)f[o++]=H.W[k];f[o++]=fx.n;f.set(fx.D.subarray(0,fx.n*9),o);f.t=S.t;ring.push(f)}
function keep(){const b=S.best;if(!b||b===saved?.b||S.t<b.t1+1.5)return;if(saved&&b.n<saved.b.n)return;const a=Math.max(b.t0-1.1,b.t1-9);saved={b,f:ring.filter(f=>f.t>=a&&f.t<=b.t1+1.5).map(f=>{const c=f.slice();c.t=f.t;return c}),w:words.filter(w=>w[0]>=a&&w[0]<=b.t1+1.5),s:log.filter(w=>w[0]>=a&&w[0]<=b.t1+1.5),n:b.n}}
const RP={},RH={},RW={},RO=[];
function playFrame(t){const F=replay.f;let i=replay.i;while(i<F.length-2&&F[i+1].t<=t)i++;replay.i=i;const a=F[i],b=F[i+1],u=cl((t-a.t)/Math.max(.001,b.t-a.t));let o=0;for(const P of[gP.P,gH.P])for(const k of KEYS){P[k]=mix(a[o],b[o],Math.abs(b[o]-a[o])>3?0:u);o++}for(let j=0;j<ON;j++){const q=RO[j]||(RO[j]={});q.on=a[o+4]&&b[o+4];q.x=mix(a[o],b[o],u);q.y=mix(a[o+1],b[o+1],u);q.z=mix(a[o+2],b[o+2],u);q.rot=mix(a[o+3],b[o+3],u);o+=5}for(const k of WK){H.W[k]=mix(a[o],b[o],Math.abs(b[o]-a[o])>3?0:u);o++}const c=u<.5?a:b;fx.draw(c.subarray(o+1),c[o])}
/* ---------- 镜头 ---------- */
const C={x:0,y:4.7,w:8,asp:1,sx:0,sy:0};
function size(){const w=innerWidth,h=innerHeight;r.setPixelRatio(Math.min(devicePixelRatio||1,TEST?1:2)*(size.q||1));r.setSize(w,h,false);C.asp=w/h;cam.aspect=C.asp;cam.updateProjectionMatrix()}addEventListener('resize',size);size();
const full=()=>Math.max(7.65,12.7*C.asp);
function aim(dt){let x=0,y=4.72,w=full(),k=3.2;const p=S.p.P,h=S.h.P;
 if(replay){const t=gH.P;x=cl(t.x,-1.7,1.7);w=Math.max(5.0,5.4*C.asp/.46*.6);y=t.y+.8-w/C.asp*.17;if(t.y>FH*1.6)y=Math.min(y,2*FH+.2);k=replay.k||7;replay.k=7}
 else if(S.title){y=4.5}
 else if(S.look){w=Math.max(S.look.w,full()*.93);y=S.look.y-.9;k=5}
 else if(S.phase==='won'){x=-4.5;w=Math.max(4.7,5.6*C.asp);y=S.card?.6-.18*w/C.asp:1.9;k=3}
 else if(S.phase==='lost'){if(S.ended&&S.t<S.endT){const u=S.flyUp;x=-1.5;w=Math.max(u?9.4:7.6,(u?13.5:9)*C.asp);y=u?5.3:3;k=6}else if(S.ended&&S.t<S.endT+2.0){x=-4.5;w=Math.max(5,6*C.asp);y=2.1;k=5}else if(S.ended){x=cl(h.x*.55-.3,-1.6,1);w=Math.max(5.6,7*C.asp);y=h.y+.8-(S.card?.18:.03)*w/C.asp;k=4}else{x=cl(h.x*.5-.6,-1.6,1);w=Math.max(6.6,full()*.9);y=mix(4.72,h.y+2,.35)}}
 else{const same=Math.abs(p.y-h.y)<1.5,gag=S.h.st==='gag';if(same)w*=gag?.72:.8;const o=w/2-1.0;x=gag&&same?cl(h.x*.4,-.9,.9):cl(p.x*.12,-.22,.22);if(p.x<x-o)x=p.x+o;if(p.x>x+o)x=p.x-o;if(same)y=mix(4.72,p.y+2.4,gag?.45:.25)}
 const e=1-Math.exp(-k*dt);C.x+=(x-C.x)*e;C.y+=(y-C.y)*e;C.w+=(w-C.w)*e;const d=C.w/2/Math.tan(cam.fov*PI/360)/C.asp,s=S.shk*(replay?0:1)+(replay?replay.sh||0:0),t=performance.now()/1000;C.sx=Math.sin(t*61)*.07*s;C.sy=Math.cos(t*53)*.09*s;cam.position.set(C.x*.9+C.sx,C.y+d*.095+C.sy,d);cam.lookAt(C.x+C.sx,C.y+C.sy,0);cam.updateMatrixWorld()}
const scr=(x,y,z=.3)=>{v3.set(x,y,z).project(cam);return[(v3.x*.5+.5)*innerWidth,(-v3.y*.5+.5)*innerHeight]};
const put=(el,x,y,z)=>{const a=scr(x,y,z);el.style.transform=`translate(${a[0].toFixed(1)}px,${a[1].toFixed(1)}px)`};
/* ---------- 每一格画面 ---------- */
const m4=new T.Matrix4(),q1=new T.Quaternion(),e1=new T.Euler(),s1=new T.Vector3(OR,OR,OR);
function draw(){gP.apply();gH.apply();const os=replay?RO:S.os;let n=0;os.forEach((o,i)=>{if(replay?!o.on:0)return;const st=o.s==='stack'||o.s==='fly';q1.setFromEuler(e1.set(.25*Math.sin(i*2.1),i*1.3,o.rot||0));OM.setMatrixAt(n++,m4.compose(v3.set(o.x,o.y,o.z),q1,s1))});OM.count=n;OM.instanceMatrix.needsUpdate=true;if(!replay)fx.draw();fx.words();H.apply(replay?replay.t:S.t||tt);ladle.visible=H.W.ladle>.5;sodaM.visible=H.W.hand>.5;if(ladle.visible)inHand(ladle,.42,.06);if(sodaM.visible)inHand(sodaM,.55,.16);H.cart.rotation.z=Math.sin((S.t||0)*26)*.12*(S.cartK||0);
 const h=S.h,on=!replay&&!S.title&&S.phase==='play'&&h.calm&&!h.blind&&h.st!=='chase'&&h.st!=='alert'&&h.st!=='lad'&&!h.onL;cone.visible=on;if(on){const rg=(h.st==='search'?4.4:3.3)+S.anger*.35;cone.position.set(h.P.x+h.dir*.25,h.P.y-(h.st==='tv'?.22:0),.32);cone.scale.set(h.dir*ap(cone.scale.x*h.dir||rg,rg,.3,1),1,1);cone.material.opacity=mix(.16,.5,cl(h.det*1.5));cone.material.color.setRGB(1,mix(.9,.25,cl(h.det*1.6)),mix(.6,.15,cl(h.det*1.6)))}
 r.render(sc,cam);hud()}
/* ---------- 画面上的提示 ---------- */
const dots={};for(const p of PROPS){const k=p.id;const d=document.createElement('div');d.className='dot';d.innerHTML='<i>'+p.icon+'</i>';$('dots').append(d);dots[k]=d}
const DP=Object.fromEntries(PROPS.map(p=>[p.id,p.dot]));let tipK='',tipT=0,nTip='';
function tip(k,s,x,y,hand){if(nTip!==k){nTip=k;$('tip').innerHTML=s;$('tip').classList.toggle('hand',!!hand)}$('tip').classList.add('on');const a=scr(x,y);a[0]=cl(a[0],96,innerWidth-96);$('tip').style.transform=`translate(${a[0]|0}px,${a[1]|0}px)`;tip.u=1}
function hud(){const play=!replay&&!S.title&&S.phase==='play'&&S.p.st!=='in',p=S.p,P=p.P,h=S.h;const sp=play?S.spots():[];for(const k in dots){const s=sp.find(q=>q.k===k),d=dots[k],near=s&&s.up===(P.y>FH-.5)&&Math.abs(P.x-s.x)<.42;d.classList.toggle('on',!!s&&(near||h.st!=='gag'));d.classList.toggle('near',!!near);if(s){put(d,DP[k][0],DP[k][1]+(near?0:Math.sin(S.t*3+DP[k][0])*.04));d.style.setProperty('--p',near&&p.rs===k?cl(p.rig):0)}}
 const e=$('eye'),det=play&&h.st!=='chase'&&h.st!=='alert'&&h.st!=='gag'?h.det:0;e.classList.toggle('on',det>.06);if(det>.06){put(e,h.P.x,h.P.y+2.05);e.style.setProperty('--p',cl(det))}
 /* 新手提示：只在用得到的时候出现一句 */tip.u=0;if(play&&(TEST?Q.has('tips'):!store('k5'))){const up=P.y>FH-.3,T_=S.tips;if(!T_.move){tip('m','按住，左右拖',P.x,P.y+2.15,1);if(Math.abs(P.x+2.9)>.8)T_.move=1}
  else if(!T_.hide&&p.st!=='hide'&&!h.blind&&Math.abs(h.P.y-P.y)<4.3&&h.st==='walk'&&!up&&h.P.y<FH-.5){tip('h','他来了！<b>到空画框前放手</b>',SP.frame1,2.75)}
  else if(!T_.rigged&&!up&&sp.length){const s=sp.filter(s=>!s.up).sort((a,b)=>Math.abs(a.x-P.x)-Math.abs(b.x-P.x))[0];if(s)tip('r','走到红点前，<b>放手</b>',DP[s.k][0],DP[s.k][1]+.42)}
  else if(!T_.lad&&!up&&Math.abs(P.x-LX)<.75&&p.st!=='lad')tip('l','按住，<b>往上拖</b>',LX-.5,2.2);else if(!T_.crate&&up&&!S.n&&P.x<2.1)tip('c','走到橘子箱，顶几颗走',SP.crate,FH+1.25);else if(!T_.out&&S.n>=3)tip('o','顶着橘子<b>从门口溜</b>',L+.5,2.9);if(p.st==='hide')T_.hide=1;if(p.st==='lad'&&P.y>1)T_.lad=1;if(S.n)T_.crate=1;if(S.n>=3&&!up&&P.x<-1)T_.out=1}
 if(S.noT>S.t&&play)tip('n','还没拿到橘子呢',P.x+.3,P.y+2.3);$('tip').classList.toggle('on',!!tip.u);if(!tip.u)nTip='';
 if(hud.n!==S.n){hud.n=S.n;$('num').textContent=S.n;$('cnt').classList.remove('b');void $('cnt').offsetWidth;$('cnt').classList.add('b')}$('cnt').classList.toggle('on',play&&S.n>0);}
let banT=0;function banner(s,c){const b=$('ban');b.textContent=s;b.className=c||'';void b.offsetWidth;b.classList.add('on');clearTimeout(banT);banT=setTimeout(()=>b.classList.remove('on'),1900)}
/* ---------- 出丑图鉴：看过他几种出丑 ---------- */
const BOOK={spring:'弹上屋顶',soap:'滑进厨房',soapL:'撞翻橘子箱',chili:'喷火狂奔',soda:'贴在墙上',slip:'踩到橘子',miss:'发现橘子少了',admire:'夸你是好画'},book=new Set((store('bk')||'').split(',').filter(k=>BOOK[k]));let fresh=[];
/* ---------- 事件 ---------- */
function onEv(k,v){if(k==='seen'&&BOOK[v]&&!book.has(v)){book.add(v);fresh.push(v);store('bk',[...book].join(','))}if(k==='combo'&&v>1){banner('连环 ×'+v);Snd.play('combo',{n:v,v:.7})}if(k==='rage'){banner('Gary 火大了，快走！','red');Snd.play('rage',{v:.8});Snd.music('chase')}if(k==='alert')Snd.music('chase');if(k==='tip'&&v==='none'){S.noT=S.t+1.4;S.tips.none=0}if(k==='won')Snd.music('sneak');if(k==='count')$('num2').textContent=v;if(k==='end'&&S.phase==='won'){S.ended=1;S.endT=S.t}if(k==='over')S.overT=S.t;if(k==='fly')S.ended=1,S.flyUp=S.h.P.y>2,S.endT=S.t+(S.flyUp?.95:.4);if(k==='caught')Snd.music('')}
function endCard(){const won=S.phase==='won',n=S.score;S.card=1;if(won)Snd.play('win',{v:.8});else Snd.play('lose',{v:.7});const nb=n>best;if(nb){best=n;store('b',best)}const c=S.endCombo??S.maxCombo;$('eT').textContent=won?(n>=10?'搬空了 Gary 家':n>=6?'满载而归':'得手了'):'被抓到了';$('eN').textContent=n;$('eS').innerHTML=(won?'':S.had>1?`掉了 ${S.had-n} 颗。`:'')+(c>1?`最长连环 <b>×${c}</b>。`:c?'整到他一次。':'这次没整到他。')+(nb&&won?'<b>新纪录！</b>':best?`最好成绩 ${best} 颗。`:'');$('eB').innerHTML='<span>'+Object.keys(BOOK).map(k=>`<i class="${book.has(k)?'y':''}${fresh.includes(k)?' f':''}"></i>`).join('')+'</span>'+(fresh.length?`新出丑：<b>${BOOK[fresh[fresh.length-1]]}</b>`:book.size?`看过他 ${book.size} 种出丑，一共 8 种`:'他的 8 种出丑，你还没看过');$('end').classList.add('on');setTimeout(()=>{if(S.card&&saved)startReplay()},won?1900:900)}
function startReplay(){if(!saved||saved.f.length<20)return;replay={f:saved.f,t:saved.f[0].t,i:0,w:0,s:0,k:40,n:0};C.w=5.5;fx.clear();$('rep').classList.add('on')}
function stepReplay(dt){const q=replay,b=saved.b;let sp=1;for(const w of saved.w)if(w[0]<=q.t+.02&&q.t-w[0]<.34)sp=.38;q.sh=(q.sh||0)*Math.exp(-7*dt);q.t+=dt*sp;while(q.w<saved.w.length&&saved.w[q.w][0]<=q.t){const w=saved.w[q.w++];w0(w[1],w[2],w[3],w[4]);q.sh=.5}while(q.s<saved.s.length&&saved.s[q.s][0]<=q.t){const s=saved.s[q.s++];if(!q.n)Snd.play(s[1],{...s[2],k:.45})}for(const w of fx.W)w.t+=dt*sp;for(const w of fx.W)if(w.t>=w.L){w.on=0;sc.remove(w.sp)}fx.W=fx.W.filter(w=>w.on);if(q.t>=q.f[q.f.length-1].t){q.t=q.f[0].t;q.i=q.w=q.s=0;q.n++;q.k=40;for(const w of fx.W)sc.remove(w.sp);fx.W.length=0}playFrame(q.t)}
function begin(){replay=null;saved=null;ring.length=0;words.length=0;log.length=0;S.title=0;S.reset();gP.P=S.p.P;gH.P=S.h.P;gP.S={};gH.S={};Object.assign(S,{ended:0,card:0,had:0,score:0,brk:0,overT:0,endCombo:null,rigN:0,soapGo:0,cushLock:0,ax:0,cn:0,cartK:0,look:null,hv:null,noT:0});for(const i of['end','rep','ttl','ban'])$(i).classList.remove('on');document.body.classList.add('play');plays++;store('n',plays);fresh=[];if(plays>5)store('k5',1);Snd.music('sneak')}
/* ---------- 一根拇指 ---------- */
let tid=null,ox=0,oy=0;const RAD=58;
function dn(x,y,id){if(tid!=null)return;tid=id;ox=x;oy=y;S.inp={x:0,y:0,on:1};const k=$('joy');k.classList.add('on');mv(x,y)}
function mv(x,y){let dx=x-ox,dy=y-oy;const d=Math.hypot(dx,dy);if(d>RAD){/* 手指拖太远，圆心跟过来：一反方向马上有反应 */ox+=dx*(1-RAD/d);oy+=dy*(1-RAD/d);dx*=RAD/d;dy*=RAD/d}S.inp.x=dx/RAD;S.inp.y=dy/RAD;$('joy').style.transform=`translate(${ox}px,${oy}px)`;$('knob').style.transform=`translate(${dx}px,${dy}px)`}
function up(){tid=null;S.inp={x:0,y:0,on:0};$('joy').classList.remove('on')}
const pad=$('pad');pad.addEventListener('pointerdown',e=>{e.preventDefault();Snd.init();Snd.resume();if(S.title){begin();return}if(S.phase!=='play')return;try{pad.setPointerCapture(e.pointerId)}catch(_){}dn(e.clientX,e.clientY,e.pointerId)});pad.addEventListener('pointermove',e=>{if(e.pointerId===tid)mv(e.clientX,e.clientY)});for(const k of['pointerup','pointercancel','lostpointercapture'])pad.addEventListener(k,e=>{if(k==='pointerup'){/* iPhone 要在手指离开时才肯开声音 */Snd.init();Snd.resume()}if(e.pointerId===tid)up()});
addEventListener('contextmenu',e=>e.preventDefault());document.addEventListener('touchmove',e=>e.preventDefault(),{passive:false});
const keys={};addEventListener('keydown',e=>{const k=e.key;if((k===' '||k==='Enter')&&!e.repeat){Snd.init();Snd.resume();if(S.title||S.card)begin();return}if(!/^Arrow|^[wasd]$/i.test(k))return;e.preventDefault();keys[k.toLowerCase()]=1;kb()});addEventListener('keyup',e=>{delete keys[e.key.toLowerCase()];kb()});
function kb(){const x=(keys.arrowright||keys.d?1:0)-(keys.arrowleft||keys.a?1:0),y=(keys.arrowdown||keys.s?1:0)-(keys.arrowup||keys.w?1:0);S.inp={x,y,on:x||y?1:0}}
$('again').onclick=()=>{Snd.play('btn',{v:.6});begin()};let mute=store('m')==='1';const mb=()=>{$('mute').classList.toggle('off',mute);$('mute').setAttribute('aria-pressed',mute);Snd.mute(mute)};mb();$('mute').onclick=()=>{mute=!mute;store('m',mute?'1':'0');Snd.init();Snd.resume();mb()};
document.addEventListener('visibilitychange',()=>{if(document.hidden){Snd.suspend();up()}else Snd.resume()});
/* ---------- 主循环 ---------- */
let tt=0,last=0,slowN=0,fN=0,fT=0;
function tick(dt){tt+=dt;if(replay)stepReplay(dt);else{const n=Math.max(1,Math.ceil(dt/.0125));for(let i=0;i<n;i++){S.step(dt/n);gP.second(dt/n);gH.second(dt/n)}recT+=dt;if(!S.title&&recT>=1/HZ){recT%=1/HZ;rec();keep()}if(S.ended&&!S.card&&(S.phase==='won'?S.t>S.endT+.5:S.overT&&S.t>S.overT+.2))endCard();if(S.h.st==='walk'&&!S.rage&&S.phase==='play')Snd.music('sneak')}aim(dt)}
function loop(now){requestAnimationFrame(loop);const dt=Math.min(.05,(now-last)/1000||.016);last=now;if(document.hidden)return;tick(dt);draw();/* 手机跟不上就降一点清晰度，不掉格 */fN++;fT+=dt;if(fT>2){const f=fN/fT;if(f<45&&(size.q||1)>.55&&tt>3){size.q=(size.q||1)*.84;size()}fN=fT=0}}
S.title=1;S.reset();gP.P=S.p.P;gH.P=S.h.P;S.p.P.vis=0;
Object.assign(window,{S,H,fx,C,Snd,tick,draw,begin,startReplay,gP,gH,T,sc,r,cam});Object.defineProperties(window,{replay:{get:()=>replay},saved:{get:()=>saved}});
(document.fonts?.load?Promise.race([document.fonts.load('40px "ZCOOL KuaiLe"','嘣Gary'),new Promise(k=>setTimeout(k,2500))]):Promise.resolve()).catch(()=>{}).then(()=>{C.w=full();for(let i=0;i<40;i++)tick(.03);C.w=full();draw();document.body.classList.add('ok');$('ttl').classList.add('on');window.ready=1;if(!TEST)requestAnimationFrame(loop)});
