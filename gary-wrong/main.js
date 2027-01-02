/* ---------- 画面、手指、开场 ---------- */
import * as T from 'three';
import {PI,H2,cl,mix,sm,E,rnd,ap,mat,noise,tex,cnv,fuse,M4,rbox,sph,cyl,lathe,smooth,worm} from './kit.js';
import {KEYS,Gary} from './gary.js';
import {sun} from './light.js';
import {build,sky,F,W0} from './world.js';
import {MAKE} from './items.js';
import {FX} from './fx.js';
import {XRay} from './xray.js';
import {Snd} from './sounds.js';
import {CREDITS} from './music.js';
import {Game,P_,wrap,walk} from './game.js';
import task from './tasks/index.js';
const $=i=>document.getElementById(i),Q=new URLSearchParams(location.search),TEST=Q.has('test');
function store(k,v){try{if(v===undefined)return localStorage.getItem('gwrong.'+k);localStorage.setItem('gwrong.'+k,v)}catch(e){return null}}
const r=new T.WebGLRenderer({canvas:$('c'),antialias:true,powerPreference:'high-performance',preserveDrawingBuffer:TEST});r.shadowMap.enabled=true;r.shadowMap.type=T.PCFSoftShadowMap;
const sc=new T.Scene(),cam=new T.PerspectiveCamera(50,1,.1,400),L=sun(r,sc),sk=sky(sc);sc.fog=new T.Fog(0xcfe3ec,40,150);
await (document.fonts&&document.fonts.load?Promise.race([document.fonts.load('40px "ZCOOL KuaiLe"','Gary又错了不欢迎'),new Promise(f=>setTimeout(f,2500))]):0);
const H=build(sc),me=H.me,M=H.M;
/* ===== 院子里的东西 ===== */
{/* 伞桶 */const g=H.gr(-1.32,0,.12);me(lathe(smooth([[.001,.01],[.1,.01],[.125,.1],[.14,.28],[.15,.3],[.14,.31],[.12,.29],[.1,.06],[.001,.05]],22),28),M.clay,0,0,0,g);
 /* 水龙头 */const t=H.gr(1.98,0,-1.32);me(cyl(.03,.03,.72,12),M.steel,0,.36,0,t);me(new T.TorusGeometry(.055,.03,10,16,PI),M.steel,0,.72,.055,t).rotation.y=H2;me(cyl(.028,.032,.09,12),M.steel,0,.68,.11,t);const w=me(new T.TorusGeometry(.05,.013,8,20),M.red2,0,.86,0,t);w.rotation.x=H2;me(cyl(.01,.01,.1,8),M.steel,0,.8,0,t);
 /* 一盘水管，中间打了个结 */const P=[];for(let i=0;i<=60;i++){const a=i/60*PI*2*2.6,q=.34+.02*Math.sin(a*2)+i*.0006;P.push([2.72+Math.cos(a)*q,.045+i*.0032,.1+Math.sin(a)*q*.9])}me(worm(P,()=>.027,{n:150,k:8}),M.rubber);me(worm([[2.50,.2,.38],[2.40,.33,.45],[2.55,.38,.52],[2.62,.27,.43],[2.48,.22,.52],[2.42,.3,.60],[2.52,.4,.46]],()=>.03,{n:40,k:8}),M.rubber);
 /* 喝过长高水的杂草 */const q=[],lf=(x,y,z,s,a,b)=>q.push({g:sph(1,14,8),m:M4(x,y,z,.16*s,.5*s,.03*s,b,0,a),c:0x4f8f34});for(let i=0;i<7;i++){const a=i*.9,h=1.5+(i*37%10)*.11,x=3.85+Math.cos(a)*.22,z=1.2+Math.sin(a)*.2,bx=Math.cos(a)*.35-.1,bz=Math.sin(a)*.3;q.push({g:worm([[x,0,z],[x+bx*.2,h*.5,z+bz*.2],[x+bx,h,z+bz]],u=>.045-.03*u,{n:12,k:8}),c:0x5d9a3a});for(let j=1;j<4;j++)lf(x+bx*j*.25+(j%2?.13:-.13),h*j*.24,z+bz*j*.25,.75-j*.1,j%2?-1.0:1.0,.2);q.push({g:sph(1,16,12),m:M4(x+bx,h+.06,z+bz,.1,.15,.1,0,0,-bx*.6),c:i%2?0xd7e85a:0xf0c93a})}me(fuse(q),mat(0xffffff,{vc:true,r:.75,rim:.8}))}
/* 耙子 */const rake=new T.Group();sc.add(rake);{me(cyl(.018,.02,1.62,10),M.wood,0,.02,-.82,rake).rotation.x=H2;me(rbox(.46,.03,.05,.01),M.red2,0,.03,.02,rake);const q=[];for(let i=0;i<9;i++)q.push({g:cyl(.008,.004,.13,6),m:M4(-.2+i*.05,.09,.03,1,1,1,.1,0,0)});me(fuse(q),M.iron,0,0,0,rake)}
H.batch();
const gary=new Gary(sc);gary.root.traverse(o=>{if(o.isMesh)o.frustumCulled=false});const xray=new XRay(gary),fx=new FX(sc);
const G3={};for(const k in MAKE){const g=G3[k]=MAKE[k]();g.userData.ms=[];g.traverse(o=>{if(o.isMesh)g.userData.ms.push([o,o.material])});sc.add(g)}G3.rake=rake;
/* 拿着的水管：从水龙头一路拖到手上 */const hoseM=new T.Mesh(new T.BufferGeometry(),M.rubber);hoseM.castShadow=true;hoseM.frustumCulled=false;sc.add(hoseM);
const jetM=new T.Mesh(cyl(.05,.028,1,14,1,true),new T.MeshStandardMaterial({color:0xbfeaff,roughness:.1,transparent:true,opacity:.75,emissive:0x5fb8e8,emissiveIntensity:.35}));jetM.frustumCulled=false;sc.add(jetM);
const glM=new T.Sprite(new T.SpriteMaterial({map:new T.CanvasTexture(cnv(128,128,g=>{g.translate(64,64);const a=g.createRadialGradient(0,0,0,0,0,62);a.addColorStop(0,'rgba(255,255,255,1)');a.addColorStop(.2,'rgba(255,250,210,.7)');a.addColorStop(1,'rgba(255,240,160,0)');g.fillStyle=a;for(const[x,y]of[[62,5],[5,62]]){g.beginPath();g.ellipse(0,0,x,y,0,0,7);g.fill()}g.rotate(PI/4);g.scale(.5,.5);for(const[x,y]of[[62,5],[5,62]]){g.beginPath();g.ellipse(0,0,x,y,0,0,7);g.fill()}})),transparent:true,depthTest:false,blending:T.AdditiveBlending,toneMapped:false}));glM.renderOrder=15;sc.add(glM);
const burnt=mat(0x2a2625,{r:.9,rim:.4});
/* ===== 规则 ===== */
const S=new Game({H,fx,task,sound:(n,o)=>{if(S_.on)Snd.play(n,o)},music:{play:k=>Snd.music(k),cut:()=>Snd.cut()},emit});const S_={on:1};
gary.P=S.P;S.asp=1;
const v=new T.Vector3(),v2=new T.Vector3(),q0=new T.Quaternion(),q1=new T.Quaternion(),e=new T.Euler(),XA=new T.Vector3(1,0,0);
S.face=(x,y,z,o)=>{gary.face(x,y,z,v);o[0]=v.x;o[1]=v.y;o[2]=v.z};
S.mouth=()=>{H.apply(S.t);H.fBig.updateWorldMatrix(true,false);H.fBig.localToWorld(v.set(0,-.05,.62));return[v.x,v.y,v.z]};
/* 水是一道一道的：从壶嘴沿着抛物线落到地上，只有落地时才溅起水珠 */
const stM=new T.MeshStandardMaterial({color:0xbfe9ff,roughness:.05,transparent:true,opacity:.8,emissive:0x3f93c8,emissiveIntensity:.22}),ST={m:[0,1,2].map(()=>{const a=new T.Mesh(new T.BufferGeometry(),stM);a.frustumCulled=false;a.renderOrder=3;sc.add(a);return a}),last:-9,t0:0,o:null};
S.stream=o=>{if(S.t-ST.last>.12)ST.t0=S.t;ST.last=S.t;ST.o=o};
S.water=(it,c)=>{const g=G3[it.id];g.localToWorld(v.copy(g.userData.tip));const j=it.id==='juice',vy=j?-.05:.12,Tt=(vy+Math.sqrt(vy*vy+18*Math.max(.05,v.y-.07)))/9;/* 刚好落在花的根上 */S.stream({x:v.x,y:v.y,z:v.z,vx:(F.x-.05-v.x)/Tt,vy,vz:(F.z+.07-v.z)/Tt,n:j?1:3,r:j?.021:.0105,c:c||0xbfe9ff})};
function streams(){const o=ST.o,age=S.t-ST.t0,off=S.t-ST.last;for(const a of ST.m)a.visible=false;if(!o||S.mode==='rewind'||off>.7)return;stM.color.set(o.c);stM.emissive.set(o.c).multiplyScalar(.35);const G=o.g||9,fl=o.fl??.07;let T1=(o.vy+Math.sqrt(Math.max(0,o.vy*o.vy+2*G*(o.y-fl))))/G;const head=Math.min(T1,age),tail=off>.05?off-.05:0;if(head-tail<.03)return;for(let i=0;i<o.n;i++){const k=o.n>1?i-1:0,sx=k*.16,pts=[];for(let j=0;j<=7;j++){const q=mix(tail,head,j/7),w=q*.012*Math.sin(S.t*31-q*40+i*2);pts.push([o.x+o.vx*(1+k*.1)*q+sx*q*Math.cos(S.P.yaw)+w,o.y+o.vy*q-G*q*q/2,o.z+o.vz*(1+k*.1)*q-sx*q*Math.sin(S.P.yaw)])}const a=ST.m[i];a.geometry.dispose();a.geometry=worm(pts,u=>o.r*(1-.25*u)*(1+.28*Math.sin(u*17-S.t*46+i*2)),{n:22,k:7});a.visible=true;if(head>=T1-.01&&off<.05&&Math.random()<.5){const e=pts[7];fx.add('drop',e[0],fl+.01,e[2],{vx:rnd(-.8,.8),vy:rnd(.5,1.3),vz:rnd(-.3,.8),g:-9,d:.2,s0:.012,s1:.014,s2:.008,c:o.c,L:.24})}}}
S.splash=(P,n)=>{for(let i=0;i<n;i++)fx.add('drop',P.x+rnd(-.35,.35),P.y+rnd(.5,1.3),P.z+rnd(0,.5),{vx:rnd(-2.5,2.5),vy:rnd(.5,3.5),vz:rnd(-.5,2),g:-9,d:.2,s0:.02,s1:.03,s2:.02,c:Math.random()<.4?0xffffff:0xa9dffb,L:.7})};
/* ===== 镜头 ===== */
function size(){const w=innerWidth,h=innerHeight;r.setPixelRatio(Math.min(devicePixelRatio||1,TEST?1:2)*(size.q||1));r.setSize(w,h,false);cam.aspect=S.asp=w/h;cam.fov=w>h?38:50;cam.updateProjectionMatrix()}addEventListener('resize',size);size();
function look(){const c=S.cam,d=c.w/2/Math.tan(cam.fov*PI/360)/cam.aspect,s=(c.sh||0),t=S.t,sx=Math.sin(t*67)*.06*s,sy=Math.cos(t*59)*.07*s,cp=Math.cos(c.pit);cam.position.set(c.x+Math.sin(c.yaw)*cp*d+sx,Math.max(.25,c.y+Math.sin(c.pit)*d)+sy,c.z+Math.cos(c.yaw)*cp*d);cam.lookAt(c.x+sx,c.y+sy,c.z);cam.updateMatrixWorld();fx.cq=cam.quaternion;
 /* 影子跟着看的地方 */L.key.position.set(c.x-7,12,c.z+9);L.key.target.position.set(c.x,0,c.z)}
const scr=(x,y,z)=>{v.set(x,y,z).project(cam);return[(v.x*.5+.5)*innerWidth,(-v.y*.5+.5)*innerHeight,v.z]};
/* ===== 东西放在哪里 ===== */
const YH={juice:1,umbrella:1,spoon:1};/* 这些是直着握的 */
function holdDir(){for(const[i,id]of[[1,S.hand],[0,S.left]]){const A=gary.arms[i];let it=id&&S.its[id];if(i===0&&S.its.spoon.st==='fist')it=S.its.spoon;if(!it||it.st==='free'||it.st==='loose'){A.hz=null;continue}const t=it.tilt||0;A.hz=A.hz||new T.Vector3();YH[it.id]?A.hz.set(0,Math.cos(t),Math.sin(t)):A.hz.set(0,-Math.sin(t),Math.cos(t))}}
function place(){for(const id in S.its){const it=S.its[id],g=G3[id];if(!g)continue;g.visible=it.vis>.5&&(S.P.vis>.5||it.st!=='hand'&&it.st!=='left'&&it.st!=='pocket'&&it.st!=='fist');
  if(id==='rake'){const u=it.up||0;g.position.set(it.x,it.y,it.z);g.rotation.set(u*1.42,it.ry,0,'YXZ');continue}
  if(it.st==='hand'||it.st==='left'||it.st==='fist'){const A=gary.arms[it.st==='hand'?1:0];A.grip.updateWorldMatrix(true,false);A.grip.getWorldPosition(v);q0.setFromEuler(e.set(0,S.P.yaw,S.P.roll+(it.sw||0),'ZYX'));q0.multiply(q1.setFromAxisAngle(XA,it.tilt||0));g.position.copy(v);g.quaternion.copy(q0);it.x=v.x;it.y=v.y;it.z=v.z;e.setFromQuaternion(q0);it.rx=e.x;it.ry=e.y;it.rz=e.z}
  else if(it.st==='pocket'){gary.pel.updateWorldMatrix(true,false);v.set(-.13,.585,-.235);gary.pel.localToWorld(v);gary.pel.getWorldQuaternion(q0);q0.multiply(q1.setFromEuler(e.set(-.16,0,.22)));g.position.copy(v);g.quaternion.copy(q0);it.x=v.x;it.y=v.y;it.z=v.z}
  else if(it.st==='loose'){const k=it.loose;g.position.set(it.x+(k!=null?Math.sin(k*1.3)*.28:0),it.y*(k!=null?.8:1)+(k!=null?Math.sin(k)*.22:0),it.z+.1);g.rotation.set(k!=null?-.6+Math.sin(k*1.7)*.8:0,k!=null?Math.sin(k*.9)*1.4:1.2,0,'YXZ')}
  else{g.position.set(it.x,it.y,it.z);g.rotation.set(it.rx,it.ry,it.rz,'YXZ')}
  if(id==='umbrella')g.userData.set(cl(it.op,0,1.05),it.burn||0);if(id==='juice')g.userData.cork.visible=!it.open||it.st==='home'||S.mode==='walk';if(id==='iron'){const b=(it.burn||0)>.5;if(g.userData.b!==b){g.userData.b=b;for(const[o,m]of g.userData.ms)o.material=b?burnt:m}}}
 /* 水管 */const nz=S.its.nozzle,on=nz.st!=='home';hoseM.visible=on||1;{const g=G3.nozzle;g.updateMatrixWorld();g.localToWorld(v.set(0,0,-.08));g.localToWorld(v2.set(0,-.02,-.34));const a=on?[2.55,.05,.45]:[2.6,.16,.38],mx=(a[0]+v2.x)/2,mz=Math.max(a[2],v2.z)+.25,pts=on?[[2.4,.1,.1],a,[mx+.3,.03,mz+.1],[mx-.35,.03,mz],[v2.x+.1,Math.max(.03,v2.y-.5),v2.z+.12],[v2.x,v2.y,v2.z],[v.x,v.y,v.z]]:[a,[2.74,.26,.34],[v2.x,v2.y,v2.z],[v.x,v.y,v.z]],b=S.W.bulge,key=pts.flat().map(x=>x.toFixed(3)).join()+b.toFixed(3);if(hoseM.userData.k!==key){hoseM.userData.k=key;hoseM.geometry.dispose();hoseM.geometry=worm(pts,u=>.027+(b>=0?.055*Math.exp(-(((u-b)/.05)**2)):0),{n:on?56:20,k:8})}}
 const j=S.W.jet;jetM.visible=j>.02;if(jetM.visible){const g=G3.nozzle;g.localToWorld(v.copy(g.userData.tip));g.localToWorld(v2.set(0,0,1.1));v2.sub(v);const l=nz.loose!=null?.9:v2.length();jetM.position.copy(v).addScaledVector(v2.normalize(),l/2);jetM.quaternion.setFromUnitVectors(e0.set(0,1,0),v2);jetM.scale.set(1.3+.2*Math.sin(S.t*70),l,1.3+.2*Math.cos(S.t*61));for(let i=0;i<2;i++)fx.add('drop',v.x+v2.x*l,v.y+v2.y*l,v.z+v2.z*l,{vx:v2.x*3+rnd(-1,1),vy:v2.y*3+rnd(0,1.5),vz:v2.z*3+rnd(-1,1),g:-9,s0:.02,s1:.026,s2:.02,c:0xc8efff,L:.5})}
 const gl=S.glint||0,sp=S.its.spoon;glM.visible=gl>0&&S.spoon&&sp.st==='pocket'&&Math.cos(S.P.yaw-S.cam.yaw)<.5;if(glM.visible){const g=G3.spoon;g.updateMatrixWorld();g.localToWorld(v.copy(g.userData.tip));const k=Math.sin(Math.min(1,gl/.5)*PI)*.34+(gl>.5?.25:0);glM.position.copy(v);glM.scale.setScalar(k+.01);glM.material.rotation=gl*3}}
const e0=new T.Vector3();
/* ===== 每一格 ===== */
function sync(){holdDir();gary.apply();const P=S.P,ly=-.57*Math.sin(Math.min(H2,Math.abs(P.pit)));if(ly)gary.root.position.y+=ly;gary.root.updateMatrixWorld(true);place()}
function draw(){sync();const P=S.P;xray.set(S.xr&&P.vis>.5);H.apply(S.t);const W=S.W,sn=cl(W.sun,.2,1.15),fl=S.fl;L.key.intensity=3.1*Math.pow(sn,1.5)+fl*3;L.hemi.intensity=.75*mix(1,sn,.5)+fl*1.6;sc.environmentIntensity=mix(1,sn,.62);r.toneMappingExposure=1+fl*.9;sk.uniforms.d.value=cl((1-sn)*1.5);sc.fog.color.setRGB(.63*sn+.02,.77*sn+.02,.83*sn+.04);streams();look();fx.draw();fx.words();r.render(sc,cam);hud()}
/* ===== 画面上的字 ===== */
let actK='',hintT=0;const B=document.body;
function hint(s,d=3){$('hint').textContent=s;$('hint').classList.add('on');hintT=d}
function hud(){const a=S.actions()[0],b=$('act');b.classList.toggle('on',!!a);if(a){if(actK!==a.t){actK=a.t;b.textContent=a.t;b.classList.toggle('big',!!a.big)}const p=scr(a.x,a.y,a.z),w=b.offsetWidth,h=scr(S.P.x,S.P.y+1.95,S.P.z);/* 不要盖住他的脸 */if(Math.abs(h[0]-p[0])<w/2+34&&p[1]>h[1]-10&&p[1]-64<h[1]+90)p[1]=h[1]-4;b.style.transform=`translate(${cl(p[0]-w/2,8,innerWidth-w-8).toFixed(1)}px,${cl(p[1]-64,70,innerHeight-150).toFixed(1)}px)`;b.f=a.f}$('pocket').classList.toggle('on',!!S.spoon&&S.mode==='walk'&&!S.gen&&S.knows);$('pocket').classList.toggle('q',!S.seen.has('zapSpoon'));$('umb').classList.toggle('on',S.left==='umbrella'&&S.mode==='walk'&&!S.gen)}
$('task').firstChild.textContent=task.title;
function dots(){$('dots').innerHTML=task.order.map(k=>`<i class="${S.seen.has(k)?'y':''}"></i>`).join('')}
$('cr').textContent='音乐：'+CREDITS.map(c=>c.filter(Boolean).join('，')).join('；');
function emit(k,x){
 if(k==='start'){B.className='ok film';Snd.music('task')}
 if(k==='done'){const win=x===task.answer,o=task.outcomes[x],intro=S.intro;dots();if(!TEST)store('seen',[...S.seen].join());B.classList.remove('film');$('cT').textContent=win?'Gary 这次对了':'Gary 又错了';$('card').className=win?'win':'';Snd.play(win?'bloom':'slam',{v:.9});if(!win)Snd.say('hmph',{v:.7});
  if(intro){$('card').classList.add('slam');S.introT=2.1;return}
  $('cL').textContent=S.seen.size===5&&!S.all?'五种倒霉，全被你找到了':o.line;S.all=S.seen.size===5;$('cS').innerHTML=task.order.map(k=>`<span class="${S.seen.has(k)?'y':''}${k===x?' f':''}">${S.seen.has(k)?task.outcomes[k].name:'？'}</span>`).join('');$('again').textContent=win?(S.seen.size<5?'再试试别的':'再玩一次'):'再试一次';$('card').classList.add('on')}
 if(k==='rewind'){$('card').className='';$('vhs').classList.add('on');Snd.play('rew',{v:.6})}
 if(k==='ready'){$('vhs').classList.remove('on');B.className='ok walk';dots();Snd.music('walk');if(S.intro){S.intro=0;S.knows=0;setTimeout(()=>hint('拖动手指，让 Gary 走路',4),300)}else S.knows=1}
 if(k==='empty')hint('两手空空，浇什么花',2);if(k==='toss')hint('汤匙丢掉了',1.6);if(k==='take'&&!S.took){S.took=1;hint('走到花旁边，按「浇花」',3)}}
/* ===== 开场：飞过小镇，找到 Gary ===== */
const FLY=[[0,{x:7,y:3,z:-36,yaw:-2.5,pit:.36,w:17}],[1.9,{x:-3,y:4.2,z:-21,yaw:-1.75,pit:.34,w:13}],[3.6,{x:-1,y:3,z:-5,yaw:-.95,pit:.2,w:9.5}],[5.1,{x:0,y:2.75,z:-2.2,yaw:0,pit:.05,w:6.6}]];
function flyAt(t){let i=0;while(i<FLY.length-2&&t>FLY[i+1][0])i++;const a=FLY[Math.max(0,i-1)],b=FLY[i],c=FLY[i+1],d=FLY[Math.min(FLY.length-1,i+2)],u=cl((t-b[0])/(c[0]-b[0])),o={};for(const k in b[1]){const m=(p,q)=>(q[1][k]-p[1][k])/Math.max(.01,q[0]-p[0])*(c[0]-b[0]),m0=i?m(a,c):m(b,c)*.6,m1=i<FLY.length-2?m(b,d):0,u2=u*u,u3=u2*u;o[k]=b[1][k]*(2*u3-3*u2+1)+m0*(u3-2*u2+u)+c[1][k]*(3*u2-2*u3)+m1*(u3-u2)}return o}
function*opening(){const s=S,P=s.P,W=s.W;let t=0;while(t<5.1){t+=yield;s.cut(flyAt(t));s.o=P_({bo:.12,by:.53});s.C.k=60}
 s.C.k=5;s.hl=.15;s.to(W,'browH',.35,.2);yield*s.wait(.35);s.hl=.55;s.to(W,'browH',-.1,.3);s.snd('door',{v:.8});s.to(W,'door',1,.4,'back');P.vis=1;yield*s.wait(.25);s.shot({x:.1,y:1.7,z:-.4,w:s.fw(4.2),pit:.07},1.8);yield*s.walkTo(.05,-1.2,{v:1.2});s.to(W,'door',0,.35,'in');setTimeout(()=>{},0);yield*s.walkTo(.1,-.1,{v:1.15});s.snd('shut',{v:.6});
 /* 站着看一眼天，没什么盼头 */yield*s.hold(.8,(t)=>({...s.stand(0),hp:-.16*sm(t/.4),py:.5,lid:.55,hip:-.02-.03*sm((t-.5)/.4)}),8);s.say('sigh',{v:.6});yield*s.hold(.3,t=>({...s.stand(0),hp:.2,hip:-.05}),8);
 s.rec=[];s.rt=1;B.className='ok film intro';s.glint=.5;yield*task.approach(s);yield*task.outcomes.zapCan.play(s);s.done('zapCan')}
function begin(){if(S.mode!=='title')return;$('ttl').classList.remove('on');Snd.music('intro');S.intro=1;S.mode='intro';S.keep=null;S.hand='iron';S.its.iron.st='hand';Object.assign(S.P,{x:0,y:.28,z:-2.35,yaw:0,vis:0});B.className='ok intro';S.gen=opening()}
function skip(){if(!S.intro)return;S.gen=null;S.tw.length=0;fx.clear();S.seen.add('zapCan');S.mode='card';$('card').className='';S.P.vis=1;S.cut({x:.2,y:1.45,z:2.4,w:S.fw(4),yaw:0,pit:.2});S.reset()}
/* ===== 一根拇指 ===== */
let tid=null,ox=0,oy=0;const RAD=54,pad=$('pad'),wake=()=>{Snd.init();Snd.resume()};
const mv=(x,y)=>{let dx=x-ox,dy=y-oy;const d=Math.hypot(dx,dy);if(d>RAD){ox+=dx*(1-RAD/d);oy+=dy*(1-RAD/d);dx*=RAD/d;dy*=RAD/d}S.inp.x=dx/RAD;S.inp.y=dy/RAD;$('joy').style.transform=`translate(${ox}px,${oy}px)`;$('knob').style.transform=`translate(${dx}px,${dy}px)`},up=()=>{tid=null;S.inp={x:0,y:0,on:0};$('joy').classList.remove('on')};
pad.addEventListener('pointerdown',q=>{q.preventDefault();wake();if(S.mode==='title')return begin();if(S.mode!=='walk'||tid!=null)return;try{pad.setPointerCapture(q.pointerId)}catch(_){}tid=q.pointerId;ox=q.clientX;oy=q.clientY;S.inp={x:0,y:0,on:1};$('joy').classList.add('on');mv(ox,oy)});
pad.addEventListener('pointermove',q=>{if(q.pointerId===tid){if(S.mode!=='walk')return up();mv(q.clientX,q.clientY);if(Math.hypot(S.inp.x,S.inp.y)>.5&&!S.moved){S.moved=1;hintT=Math.min(hintT,.5);setTimeout(()=>S.mode==='walk'&&!S.took&&hint('挑一样东西，去浇花',3),1600)}}});
for(const k of['pointerup','pointercancel','lostpointercapture'])pad.addEventListener(k,q=>{if(k==='pointerup')wake();if(q.pointerId===tid)up()});
const tap=(id,f)=>$(id).addEventListener('click',q=>{q.stopPropagation();wake();f(q)});
tap('act',()=>$('act').f&&$('act').f());tap('pocket',()=>S.toss());tap('umb',()=>S.dropLeft());tap('again',()=>{if(S.out===task.answer)S.keep={spoon:1};S.rewind()});tap('skip',skip);
let muted=store('mute')==='1';const um=()=>{Snd.mute(muted);$('mute').classList.toggle('off',muted)};um();tap('mute',()=>{muted=!muted;store('mute',muted?1:0);um()});
const keys={};addEventListener('keydown',q=>{keys[q.key]=1;if(q.key===' '||q.key==='Enter'){wake();if(S.mode==='title')begin();else if(S.mode==='card'&&!S.intro)$('again').click();else if($('act').classList.contains('on')&&$('act').f)$('act').f()}kb()});addEventListener('keyup',q=>{keys[q.key]=0;kb()});function kb(){if(tid!=null)return;const x=(keys.ArrowRight||keys.d?1:0)-(keys.ArrowLeft||keys.a?1:0),y=(keys.ArrowDown||keys.s?1:0)-(keys.ArrowUp||keys.w?1:0);S.inp={x,y,on:x||y?1:0}}
document.addEventListener('visibilitychange',()=>{document.hidden?Snd.suspend():Snd.resume()});document.addEventListener('contextmenu',q=>q.preventDefault());
/* ===== 转起来 ===== */
S.cut(flyAt(0));S.P.vis=0;S.seen=new Set((store('seen')||'').split(',').filter(k=>task.outcomes[k]));dots();
let tt=0;function tick(dt){tt+=dt;if(S.mode==='title'){const c=flyAt(0);S.cut({...c,yaw:c.yaw+Math.sin(tt*.12)*.12,x:c.x+Math.sin(tt*.1)*1.2})}const n=Math.max(1,Math.ceil(dt/.0167));for(let i=0;i<n;i++){S.step(dt/n);if(S.mode!=='rewind')gary.second(dt/n)}if(TEST)sync();if(S.introT>0){S.introT-=dt;if(S.introT<=0)S.rewind()}if(hintT>0){hintT-=dt;if(hintT<=0)$('hint').classList.remove('on')}}
let last=0,ema=16,slowN=0;function loop(t){requestAnimationFrame(loop);const dt=Math.min(.05,(t-last)/1000||.016);last=t;tick(dt);draw();/* 手机跟不上就把画面调小一点 */ema=ema*.95+dt*1000*.05;if(ema>27&&++slowN>90&&(size.q||1)>.55){size.q=(size.q||1)*.82;slowN=0;size()}else if(ema<27)slowN=0}
tick(.016);draw();r.compile(sc,cam);Object.assign(window,{S,G3,H,T,cam,sc,r,gary,F_:F,tick,draw,begin,skip,Snd,fx,flyAt,task,ready:1});B.className='ok';$('ttl').classList.add('on');if(!TEST)requestAnimationFrame(loop);
