/* ---------- 大家都要用的：画面、镜头、存档、角色、小提示 ---------- */
import * as T from 'three';
import {GLTFLoader} from '../gary/GLTFLoader.js';
import {makeWear} from '../wear.js';
import {PARTS,PART,SET,enc,dec,setOf,typeOf} from './rules.js';
import {convert,OLD} from './data.js';
import * as AN from './arena.js';
import {studio,geoTop,MK,decal,tickGlow} from './tops.js';
import {SX,init as sndInit,setMute,muted} from './snd.js';
export const $=i=>document.getElementById(i),LS=localStorage,cl=(v,a,b)=>Math.max(a,Math.min(b,v)),rnd=a=>a[Math.random()*a.length|0],fm=n=>Math.round(n).toLocaleString('en-US'),esc=x=>String(x??'').replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';'),ease=k=>1-(1-k)**3,lerp=(a,b,k)=>a+(b-a)*k,wait=ms=>new Promise(r=>setTimeout(r,ms));
export const ic=k=>`<x-i class="em" style="background-image:url(../ui/${k}.webp)"></x-i>`;
export function fail(m){$('err').innerHTML=m+'<br><button class="btn" onclick="location.reload()">再试一次</button>';$('err').hidden=false;$('splash').hidden=true}
/* ---------- 画面 ---------- */
const cv=$('c');export let R;for(const o of[{antialias:true,powerPreference:'high-performance'},{antialias:false}])try{R=new T.WebGLRenderer({canvas:cv,...o});break}catch(e){}
if(!R){fail('3D 画面没能打开。<br>把浏览器彻底关掉再开一次，通常就好了。');throw 0}
cv.addEventListener('webglcontextlost',e=>{e.preventDefault();fail('3D 画面被手机收回去了。')});
export const V={PR:Math.min(devicePixelRatio||1,2),W:1,H:1,t:0,shake:0,slow:1,low:0};R.setPixelRatio(V.PR);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.05;
export const scene=new T.Scene(),cam=new T.PerspectiveCamera(40,1,.1,200);const L=AN.init(scene,cam,()=>V.H);export const arena=L.arena;studio(R);
/* 轮廓光：从后面打一盏，陀螺的边会亮 */const rim=new T.DirectionalLight(0xa8c8ff,1.1);rim.position.set(-6,5,-8);scene.add(rim);
export const tall=()=>V.W<V.H;const SZ=[];export const onSize=f=>SZ.push(f);
export function size(){V.W=innerWidth;V.H=innerHeight;R.setSize(V.W,V.H,false);cam.aspect=V.W/V.H;cam.updateProjectionMatrix();for(const f of SZ)f()}addEventListener('resize',size);size();
/* 镜头：每个画面自己说要看哪里，这里负责顺顺地移过去 */
const tP=new T.Vector3(0,9,11),tL=new T.Vector3(),cP=tP.clone(),cL=new T.Vector3();let tF=40,cF=40,cK=3.4;
export const aim=(x,y,z,lx,ly,lz,f=40,k=3.4)=>{tP.set(x,y,z);tL.set(lx,ly,lz);tF=f;cK=k},snapCam=()=>{cP.copy(tP);cL.copy(tL);cF=tF};
export function camT(dt){const k=Math.min(1,dt*cK);cP.lerp(tP,k);cL.lerp(tL,k);cF+=(tF-cF)*k;cam.position.copy(cP);if(V.shake>0){if(APP.opt('shk')!==0){cam.position.x+=(Math.random()-.5)*V.shake*.5;cam.position.y+=(Math.random()-.5)*V.shake*.5}V.shake=Math.max(0,V.shake-dt*1.8)}cam.fov=cF;cam.lookAt(cL);cam.updateProjectionMatrix()}
const v3=new T.Vector3();export const toScr=(x,y,z)=>{v3.set(x,y,z).project(cam);return[(v3.x+1)/2*V.W,(1-v3.y)/2*V.H,v3.z<1]};
/* ---------- 存档 ---------- */
export const SK='gtop1';const D0={bank:0,own:{orange:1},use:'orange',st:1,best:0,n:0,win:0,tut:0,ds:0,dd:0};
export let S;try{S=Object.assign(JSON.parse(JSON.stringify(D0)),JSON.parse(LS.getItem(SK)||'{}'))}catch(e){S={...D0}}
export const save=()=>{try{LS.setItem(SK,JSON.stringify(S))}catch(e){}};
S.pt=S.pt||{};S.tp=(S.tp||[]).filter(b=>b&&Array.isArray(b.p)&&b.p.length===5&&b.p.every((i,s)=>S.pt[s*16+i]));S.sh=S.sh||0;S.bx=S.bx||0;S.sn=S.sn||{};
/* 第一次打开新版：旧陀螺换成零件。真的玩过旧版才算。gq 是还没按「收下」的那一份，中途关掉下次再给看一次 */
export let GIFT=null;if(S.v2&&Array.isArray(S.gq)&&S.gq.length)GIFT=S.gq;if(!S.v2){S.v2=1;if(S.n>0||S.best>0||S.tut||Object.keys(S.own||{}).length>1){GIFT=convert(S);S.tut=0;S.tp=[];S.gq=GIFT}save()}
export const starter=()=>{for(let i=0;i<5;i++)S.pt[i*16]=S.pt[i*16]||1};
export const CUR=()=>{S.cur=cl(S.cur|0,0,Math.max(0,S.tp.length-1));return S.tp[S.cur]},lvs=p=>p.map((i,s)=>S.pt[s*16+i]||1),nameOf=b=>b.n||autoName(b.p),autoName=p=>{const f=setOf(p);return f?SET[f.i].n+(f.f===2?'':'改'):SET[p[1]].n+SET[p[4]].n.slice(-1)},codeOf=b=>enc(b.p,b.s||0);
export const DAY=()=>{const d=new Date;return d.getFullYear()*1e4+(d.getMonth()+1)*100+d.getDate()};
/* ---------- 零件的小图：一张大图切出来 ---------- */
export const pic=id=>`background-image:url(parts.webp);background-position:${(id%10)/9*100}% ${Math.floor(id/10)/7*100}%`;const PI_=new Image();PI_.src='parts.webp';const PD={};
export function picURL(id){if(PD[id])return PD[id];const c=document.createElement('canvas');c.width=c.height=144;const g=c.getContext('2d'),q=PART(id),r=['#e8eef4','#cfe6ff','#ead4ff','#ffe6b0'][q.r];const l=g.createRadialGradient(72,60,8,72,72,90);l.addColorStop(0,'#fff');l.addColorStop(1,r);g.fillStyle=l;g.fillRect(0,0,144,144);if(PI_.complete&&PI_.width)g.drawImage(PI_,(id%10)*144,Math.floor(id/10)*144,144,144,0,0,144,144);return PD[id]=c.toDataURL('image/webp',.9)}
/* ---------- 整颗陀螺的小图：现画现存 ---------- */
const TH={},thS=new T.Scene();let thR=null;for(let i=0;i<4;i++)thS.add(new T.Group());thS.add(new T.HemisphereLight(0xf0f4ff,0xa89a90,1.5));{const l=new T.DirectionalLight(0xfff4e0,2.9);l.position.set(3.5,8,6);thS.add(l);const k=new T.DirectionalLight(0x9ac0ff,1.3);k.position.set(-6,3,-5);thS.add(k)}const thC=new T.PerspectiveCamera(23,1.15,.1,30);thC.position.set(0,4.2,5.1);thC.lookAt(0,.5,0);
export function thumb(p,s=0){const key=p.join()+'_'+s;if(TH[key])return TH[key];const w=276,h=240,rt=thR||(thR=new T.WebGLRenderTarget(w,h,{samples:4,type:T.UnsignedByteType})),G=geoTop(p),g=new T.Group();for(const k of['m','l','c','g'])if(G[k]){const m=new T.Mesh(G[k],MK[k]);m.userData.nb=1;m.renderOrder=k==='c'?1:0;g.add(m)}if(s)g.add(decal(s));g.rotation.y=.35;thS.add(g);tickGlow(2.3);R.setRenderTarget(rt);R.setClearColor(0,0);R.clear();R.render(thS,thC);const px=new Uint8Array(w*h*4);R.readRenderTargetPixels(rt,0,0,w,h,px);R.setRenderTarget(null);thS.remove(g);const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d'),d=x.createImageData(w,h);const gm=thumb.g||(thumb.g=Uint8ClampedArray.from({length:256},(_,i)=>{const q=i/255*1.02,a=Math.min(1,(q*(2.51*q+.03))/(q*(2.43*q+.59)+.14)*1.1);return 255*Math.pow(a,1/2.1)}));for(let y=0;y<h;y++)for(let i=0;i<w;i++){const a=((h-1-y)*w+i)*4,b=(y*w+i)*4,al=px[a+3];for(let j=0;j<3;j++)d.data[b+j]=gm[px[a+j]];d.data[b+3]=al}x.putImageData(d,0,0);return TH[key]=c.toDataURL('image/webp',.9)}
/* ---------- 角色 ---------- */
const ldr=new GLTFLoader(),CLIP={run:[0,24],idle:[29,89],jump:[94,115],look:[162,232],scratch:[237,297],wave:[302,362],stretch:[367,442]},ld={};export const A={};
const WR=makeWear(T,(c,r,o)=>new T.MeshStandardMaterial({color:c,roughness:r,...(o||{})}),(x,y,z,n,c)=>AN.spark(x,y,-z,1,c,.4,{up:1,s:.1,l:.5}));
async function mk(k,id){const r=await fetch('../gary/'+k+'.glb');if(!r.ok)throw 0;const b=await r.arrayBuffer(),g=await new Promise((ok,no)=>ldr.parse(b,'',ok,no)),c={k,g:new T.Group(),a:{},b:{},cur:null};c.g.scale.setScalar(.62);c.g.add(g.scene);g.scene.traverse(o=>{if(o.isBone||/Arm1|Hand/.test(o.name))c.b[o.name]=o;if(o.isMesh){o.castShadow=true;o.frustumCulled=false;if(o.material){o.material.metalness=0;o.material.roughness=cl(o.material.roughness,.5,.8)}}});if(!/gary|dave|granny/.test(k))g.scene.scale.setScalar(1.35);c.m=new T.AnimationMixer(g.scene);if(!/xiaoliu|ballball/.test(k))try{WR.prep(c,g.scene)}catch(e){}
 const all=new T.AnimationClip('a',Math.max(...g.animations.map(x=>x.duration)),g.animations.flatMap(x=>x.tracks));for(const n in CLIP){const a=c.m.clipAction(T.AnimationUtils.subclip(all,n,CLIP[n][0],CLIP[n][1]+1,30));if(n!=='run'&&n!=='idle'){a.setLoop(T.LoopOnce,1);a.clampWhenFinished=true}c.a[n]=a}
 c.play=(n,f=.2,s=1)=>{const a=c.a[n];a.timeScale=s;if(c.cur===a&&n!=='jump')return;a.reset().setEffectiveWeight(1).fadeIn(f).play();if(c.cur&&c.cur!==a)c.cur.fadeOut(f);c.cur=a};c.m.addEventListener('finished',()=>c.play('idle',.3));c.play('idle',0);c.g.visible=false;scene.add(c.g);return A[id]=c}
export const need=(k,id=k)=>A[id]?Promise.resolve(A[id]):ld[id]||(ld[id]=mk(k,id).catch(e=>{ld[id]=0;throw e}));
export const LOOK=()=>APP.look(),hero=()=>A.me;export async function heroUp(){const l=LOOK();if(A.me&&A.me.k!==l.ch){scene.remove(A.me.g);delete A.me;ld.me=0}await need(l.ch,'me');try{WR.put(A.me,l.hat,l.bk)}catch(e){}return A.me}
export const wearOn=(c,h,b)=>{try{if(c.an)WR.put(c,h||'',b||'')}catch(e){}};
export function charsT(dt){for(const k in A)if(A[k].g.visible){A[k].m.update(dt);WR.tick(A[k],V.t,0,dt)}}
/* 影子：打的时候主人站得远，不用投影子 */export const charShadow=v=>{for(const k in A)if(A[k].sh!==v){A[k].sh=v;A[k].g.traverse(o=>{if(o.isMesh)o.castShadow=v})}};
export const hideAll=()=>{for(const k in A)A[k].g.visible=false};
/* ---------- 画面切换 ---------- */
export const MO={cur:null,set(m,...a){const o=this.cur;if(o&&o.leave)o.leave(m);this.cur=m;document.documentElement.dataset.top=m.n;if(m.enter)m.enter(...a)}};
export const hide=(...l)=>{for(const i of l){const e=$(i);if(e)e.hidden=true}},showE=(...l)=>{for(const i of l)$(i).hidden=false};
/* ---------- 小提示、大字 ---------- */
export function toast(h,ms=2400){const e=$('toast');e.innerHTML=h;e.classList.add('on');clearTimeout(toast.t);toast.t=setTimeout(()=>e.classList.remove('on'),ms)}
export function big(a,b='',c=''){const e=$('big');e.children[0].textContent=a;e.children[1].textContent=b;e.className='';void e.offsetWidth;e.className='on '+c}
export const flashS=()=>{const e=$('fl');e.classList.remove('on');void e.offsetWidth;e.classList.add('on')};
/* Gary 说话：一句话一个泡泡 */
export function say(h,o={}){const e=$('say');if(!h){e.hidden=true;return}e.className=o.c||'';e.querySelector('i').style.backgroundImage=`url(../av/${o.w||LOOK().ch}.webp)`;e.querySelector('p').innerHTML=h;const b=e.querySelector('button');b.hidden=!o.b;b.textContent=o.b||'';b.onclick=()=>{SX.tap();o.f&&o.f()};e.hidden=false;e.style.animation='none';void e.offsetWidth;e.style.animation=''}
export const buzz=p=>{try{navigator.vibrate&&navigator.vibrate(p)}catch(e){}};
export {AN,SX,sndInit,setMute,muted,PARTS,PART,SET,typeOf,setOf,enc,dec};
