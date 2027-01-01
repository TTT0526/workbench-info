/* 「高尔夫球追车」的画面、镜头、手感、声音。规则在 chrules.js，模型在 chmodels.js。
   镜头：站在大球的头顶往前看。车在中间，球从画面下面探出头来，离车多近一眼就知道，前面的路也看得清 */
import {Game,DS,BALLR,GAPM,CARW,SEC,TH} from './chrules.js';
import {makeModels} from './chmodels.js';
const cl=(v,a,b)=>v<a?a:v>b?b:v,PI=Math.PI,lp=(a,b,k)=>a+(b-a)*k,ez=u=>{u=cl(u,0,1);return u*u*(3-2*u)};
const BR=3.45;/* 画面上的球半径 */
/* 场景：天空三色、雾、主光、环境光、路两色、围边两色、草两色、土、远处地面、柱子、洞里的灯 */
const THM={
 green:{n:'青草球场',sky:[0x3f9be8,0x9ed6f7,0xd6edf7],fog:0xd6edf7,sun:0xfff0cc,si:3.1,hi:1.5,road:[0x55b84a,0x47a840],bd:[0xffffff,0xf0641e],gr:[0x8fd06a,0x7fc45c],soil:0xb5803f,gnd:[0x8ccf6b,0x7cc25d],pil:0xfff3dc,hoop:0xffd84a,rock:0x8f7a64,fx:0},
 canyon:{n:'大峡谷',sky:[0x5b6fc8,0xf7a56b,0xf8c894],fog:0xf8c894,sun:0xffb870,si:3.0,hi:1.35,road:[0xc9b096,0xbca388],bd:[0xffffff,0xc8402a],gr:[0xe0b07c,0xd4a26c],soil:0xa9552c,gnd:[0xdcb080,0xcfa170],pil:0xf0cfa0,hoop:0xff8a3a,rock:0x9a4f2c,fx:0},
 snow:{n:'冰雪球场',sky:[0x5f9fdc,0xbfe2f7,0xe4f1fa],fog:0xe4f1fa,sun:0xfff6e4,si:2.7,hi:1.7,road:[0x9fd4ee,0x8ec8e6],bd:[0xffffff,0xe8302a],gr:[0xf7fbff,0xe9f3fb],soil:0x9db8cc,gnd:[0xeef6fc,0xdfecf6],pil:0xffffff,hoop:0x8af0ff,rock:0x7f98ae,fx:1},
 neon:{n:'夜光球场',sky:[0x0a0a2c,0x2a1a5e,0x4a2a7c],fog:0x4a2a7c,sun:0xc8b4ff,si:2.0,hi:1.5,road:[0x5c5878,0x524e6c],bd:[0xff4fd0,0x4fe8ff],gr:[0x3c3658,0x342f4e],soil:0x1a143c,gnd:[0x2c2650,0x251f45],pil:0x6a5ac8,hoop:0x4fe8ff,rock:0x2c2560,fx:2,glow:1}};
export {THM};

export function makeChase(X){const{T,R,M,at,sph,cyl,box,bk,sh}=X,$=i=>document.getElementById(i),MD=X.MD||makeModels(X);
const cs=new T.Scene(),cam=new T.PerspectiveCamera(70,1,.3,420);cs.fog=new T.Fog(0xd6edf7,110,300);
const skC=document.createElement('canvas');skC.width=4;skC.height=256;const skX=skC.getContext('2d'),skT=new T.CanvasTexture(skC);skT.colorSpace=T.SRGBColorSpace;cs.background=skT;
const hemi=new T.HemisphereLight(0xdcecff,0xa8b890,1.5),sun=new T.DirectionalLight(0xfff0cc,3.1);cs.add(hemi,sun,sun.target);sun.castShadow=true;sun.shadow.mapSize.set(1024,1024);Object.assign(sun.shadow.camera,{left:-20,right:20,top:26,bottom:-16,near:1,far:70});sun.shadow.bias=-.0006;sun.shadow.normalBias=.05;
/* 远处的大草坪：图案跟着世界走，不跟着镜头滑 */
const gC=document.createElement('canvas');gC.width=gC.height=128;const gT=new T.CanvasTexture(gC);gT.wrapS=gT.wrapT=T.RepeatWrapping;gT.colorSpace=T.SRGBColorSpace;gT.repeat.set(26,26);gT.anisotropy=4;const gnd=new T.Mesh(new T.PlaneGeometry(1040,1040),new T.MeshBasicMaterial({map:gT}));gnd.rotation.x=-PI/2;cs.add(gnd);
function gPaint(a,b){const x=gC.getContext('2d'),h=c=>'#'+c.getHexString();x.fillStyle=h(a);x.fillRect(0,0,128,128);x.fillStyle=h(b);x.fillRect(0,0,64,64);x.fillRect(64,64,64,64);gT.needsUpdate=true}
const cA=new T.Color(),cB=new T.Color(),mx=(a,b,k)=>new T.Color(a).lerp(cB.set(b),k);let thN='',thO=null,thK=1;
function paint(){const a=THM[thO||thN],b=THM[thN],k=thK,g=skX.createLinearGradient(0,0,0,256),h=c=>'#'+c.getHexString();[[0,0],[.42,1],[.6,2],[1,2]].forEach(([p,i])=>g.addColorStop(p,h(mx(a.sky[i],b.sky[i],k))));skX.fillStyle=g;skX.fillRect(0,0,4,256);skT.needsUpdate=true;cs.fog.color.copy(mx(a.fog,b.fog,k));sun.color.copy(mx(a.sun,b.sun,k));sun.intensity=lp(a.si,b.si,k);hemi.intensity=lp(a.hi,b.hi,k);gPaint(mx(a.gnd[0],b.gnd[0],k),mx(a.gnd[1],b.gnd[1],k));for(const f of flk)f.visible=b.fx>0;if(b.fx)flM.color.set(b.fx>1?0xffd0ff:0xffffff);stars.visible=thN==='neon'}
const flk=[],flM=new T.MeshBasicMaterial({color:0xffffff}),flG=new T.SphereGeometry(.09,5,4);for(let i=0;i<70;i++){const m=new T.Mesh(flG,flM);m.position.set((Math.random()-.5)*44,Math.random()*22,-Math.random()*60);m.visible=false;cs.add(m);flk.push(m)}
const stars=new T.Points(new T.BufferGeometry(),new T.PointsMaterial({color:0xffffff,size:1.6,fog:false,sizeAttenuation:false}));{const a=[];for(let i=0;i<260;i++){const u=Math.random()*PI*2,e=.08+Math.random()*.9;a.push(Math.cos(u)*Math.cos(e)*350,Math.sin(e)*350,Math.sin(u)*Math.cos(e)*350)}stars.geometry.setAttribute('position',new T.Float32BufferAttribute(a,3))}stars.frustumCulled=false;stars.visible=false;cs.add(stars);
/* 云 */const clouds=[];for(let i=0;i<9;i++){const c=MD.cloud();c.scale.setScalar(1.6+Math.random()*1.6);c.u=[Math.random()*PI*2,130+Math.random()*90,26+Math.random()*50];c.traverse(o=>{o.castShadow=false});cs.add(c);clouds.push(c)}

/* ---------- 骨架上的位置和朝向 ---------- */
const V=()=>new T.Vector3(),bs=(f,o={})=>{const sh_=Math.sin(f.h),ch=Math.cos(f.h),sp=Math.sin(f.sl),cp=Math.cos(f.sl);const F=o.F||(o.F=V()),Rr=o.R||(o.R=V()),U=o.U||(o.U=V());F.set(-sh_*cp,sp,-ch*cp);Rr.set(ch,0,-sh_);U.crossVectors(Rr,F).normalize();const b=f.b||0;if(b){const c=Math.cos(b),s=Math.sin(b),rx=Rr.x*c+U.x*s,ry=Rr.y*c+U.y*s,rz=Rr.z*c+U.z*s;Rr.set(rx,ry,rz);U.crossVectors(Rr,F).normalize()}o.x=f.x;o.y=f.y;o.z=f.z;return o};
const pos=(b,x,y,o=V())=>o.set(b.x+b.R.x*x+b.U.x*y,b.y+b.R.y*x+b.U.y*y,b.z+b.R.z*x+b.U.z*y),mB=new T.Matrix4(),nF=V(),face=(o,b)=>{mB.makeBasis(b.R,b.U,nF.copy(b.F).negate());o.quaternion.setFromRotationMatrix(mB)};
const f0={},b0={},b1={},v0=V(),v1=V(),v2=V(),v3=V();

/* ---------- 路：一块四十米 ---------- */
const CN=20,rdM=new T.MeshStandardMaterial({vertexColors:true,roughness:.9,metalness:0,side:T.DoubleSide}),glM=new T.MeshBasicMaterial({vertexColors:true,side:T.DoubleSide,toneMapped:true});let CK=new Map();
function chunk(ci,Tk){const g=new T.Group(),P=Tk.P,i0=ci*CN,i1=Math.min(P.length-1,i0+CN),ps=[],ns=[],cs_=[],ix=[],gp=[],gc=[],gi=[],B=[],tq=(A,C_,D,E_,c0,c1)=>{const k=gp.length/3;for(const v of[A,C_,D,E_])gp.push(v.x,v.y,v.z);for(const c of[c0,c1,c0,c1])gc.push(c.r,c.g,c.b);gi.push(k,k+1,k+2,k+1,k+3,k+2)};for(let i=i0;i<=i1;i++)B.push(bs(P[i],{}));
 const quad=(A,C_,D,E_,n0,n1,c)=>{const k=ps.length/3;for(const v of[A,C_,D,E_])ps.push(v.x,v.y,v.z);for(const n of[n0,n0,n1,n1])ns.push(n.x,n.y,n.z);cA.set(c);for(let q=0;q<4;q++)cs_.push(cA.r,cA.g,cA.b);ix.push(k,k+1,k+2,k+1,k+3,k+2)},nm=(b,dx,dy)=>{const l=Math.hypot(dx,dy)||1;return V().set(0,0,0).addScaledVector(b.R,-dy/l).addScaledVector(b.U,dx/l)};
 for(let j=0;j<B.length-1;j++){const i=i0+j,a=P[i],b=P[i+1];if(b.g)continue;const t=THM[TH[b.th]],w0=a.g?b.w:a.w,w1=b.w,v0_=a.g?b.vg:a.vg,v1_=b.vg,A=B[j],C_=B[j+1],st=(i>>2)%2,bd=(i>>1)%2,L=[];
  /* 横切面：[x0,y0,x1,y1,颜色]，w 和路肩分别用前后两格的 */
  const sec=(w,vg)=>{const o=w+.62,q=w+.14;return[[-(o+vg*1.3),-(1.5+vg*1.25),-(o+vg),-.55*Math.min(1,vg)],[-(o+vg),-.55*Math.min(1,vg),-o,-.04],[-o,-.4,-o,.46],[-o,.46,-q,.46],[-q,.46,-q,0],[-q,0,0,0],[0,0,q,0],[q,0,q,.46],[q,.46,o,.46],[o,.46,o,-.4],[o,-.04,o+vg,-.55*Math.min(1,vg)],[o+vg,-.55*Math.min(1,vg),o+vg*1.3,-(1.5+vg*1.25)]]},S0=sec(w0,v0_),S1=sec(w1,v1_),col=[t.soil,t.gr[st],t.bd[bd],t.bd[bd],t.bd[bd],t.road[st],t.road[st],t.bd[bd],t.bd[bd],t.bd[bd],t.gr[st],t.soil];
  for(let k=0;k<12;k++){if(b.pit===1&&k>=6&&k<=10||b.pit===-1&&k<=5&&k>=1)continue;const p=S0[k],q=S1[k];quad(pos(A,p[0],p[1]),pos(A,p[2],p[3]),pos(C_,q[0],q[1]),pos(C_,q[2],q[3]),nm(A,p[2]-p[0],p[3]-p[1]),nm(C_,q[2]-q[0],q[3]-q[1]),col[k])}
  /* 塌掉的那半边：断面和警示边 */if(b.pit){const d=b.pit,n=nm(A,0,-d);quad(pos(A,0,0),pos(A,0,-2.6),pos(C_,0,0),pos(C_,0,-2.6),n,n,t.soil);const u=nm(A,1,0);quad(pos(A,-d*.42,.03),pos(A,-d*.06,.03),pos(C_,-d*.42,.03),pos(C_,-d*.06,.03),u,u,bd?0x2b2824:0xffc51f)}
  else if(i%4<2&&w1>3){const u=nm(A,1,0);quad(pos(A,-.09,.025),pos(A,.09,.025),pos(C_,-.09,.025),pos(C_,.09,.025),u,u,0xffffff)}
  /* 断崖的断面，前沿画黑黄警示线 */const cap=(b_,S_,z,vg)=>{const n=V().copy(b_.F).multiplyScalar(z),y0=-(1.5+vg*1.25);for(const p of S_)if(Math.abs(p[2]-p[0])>.01)quad(pos(b_,p[0],p[1]),pos(b_,p[2],p[3]),pos(b_,p[0],y0),pos(b_,p[2],y0),n,n,t.soil)};if(a.g)cap(A,S0,-1,v0_);if(P[i+2]&&P[i+2].g){cap(C_,S1,1,v1_);const u=nm(C_,1,0);for(let q=0;q<9;q++){const x=-w1+q*w1*2/9;quad(pos(A,x,.03),pos(A,x+w1*2/9,.03),pos(C_,x,.03),pos(C_,x+w1*2/9,.03),u,u,q%2?0x2b2824:0xffc51f)}}
  /* 山洞 */if(b.tn){const R_=10.6,n=12,rk=t.rock,sh_=q=>new T.Color(rk).multiplyScalar((.42+.5*Math.abs(Math.cos(q/n*PI)))*(.9+((q*7+(i>>1)*3)%5)*.05));for(let q=0;q<n;q++){const a0=q/n*PI,a1=(q+1)/n*PI,X0=Math.cos(a0)*R_,Y0=Math.sin(a0)*R_-.6,X1=Math.cos(a1)*R_,Y1=Math.sin(a1)*R_-.6;tq(pos(A,X0,Y0),pos(A,X1,Y1),pos(C_,X0,Y0),pos(C_,X1,Y1),sh_(q),sh_(q+1))}if(!a.tn||!P[i+2]?.tn){/* 洞口的石头圈 */for(const q of[0,1,2,6,7,8]){const an=q/8*PI,m=MD.ms(new T.IcosahedronGeometry(1.9+(q*5%3)*.35,0),rk,1);pos(a.tn?C_:A,Math.cos(an)*13.6,Math.sin(an)*13.4-.4,m.position);m.rotation.set(q,q*2,0);m.updateMatrixWorld();g.add(m)}}}}
 const ge=new T.BufferGeometry();ge.setAttribute('position',new T.Float32BufferAttribute(ps,3));ge.setAttribute('normal',new T.Float32BufferAttribute(ns,3));ge.setAttribute('color',new T.Float32BufferAttribute(cs_,3));ge.setIndex(ix);ge.computeBoundingSphere();const m=new T.Mesh(ge,rdM);m.receiveShadow=true;m.userData.nb=1;g.add(m);if(gi.length){const q=new T.BufferGeometry();q.setAttribute('position',new T.Float32BufferAttribute(gp,3));q.setAttribute('color',new T.Float32BufferAttribute(gc,3));q.setIndex(gi);q.computeBoundingSphere();const w=new T.Mesh(q,glM);w.userData.nb=w.userData.own=1;g.add(w)}
 /* 路边布景：位置固定跟着格子走 */const hs=n=>{const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)};for(let j=1;j<B.length;j+=3){const i=i0+j,p=P[i];if(p.g||p.tn)continue;const th=TH[p.th],t=THM[th];if(p.vg>4)for(const sd of[-1,1]){const h=hs(i*1.7+sd*9);if(h<.3)continue;const d=MD.deco(th,Math.floor(hs(i*3.3+sd)*MD.DN(th))),x=p.w+2.6+hs(i*5.1+sd)*(p.vg-2.8);pos(B[j],sd*x,-.12-(x-p.w)*.07,d.position);d.scale.setScalar(.72+hs(i+sd*2)*.5);d.rotation.y=hs(i*7+sd)*6.28;g.add(d)}
  if((i%12)<3&&!p.pit&&Math.abs(p.k)<.012){const q=MD.pil(t.pil);pos(B[j],0,-.9,q.position);if(p.vg>3)q.position.y-=3;g.add(q)}}
 for(let j=0;j<B.length-1;j++){const p=P[i0+j];if(p.tn&&(i0+j)%4===0){const h=MD.hoop(THM[TH[p.th]].hoop,10.3);pos(B[j],0,-.5,h.position);face(h,B[j]);g.add(h)}}
 g.traverse(o=>{if(o.isMesh&&o!==m)o.castShadow=false});return g}
function roads(G){const a=Math.max(0,Math.floor((G.s-34)/DS/CN)),b=Math.min(Math.floor((G.T.P.length-2)/CN)-1,Math.floor((G.s+(low?210:270))/DS/CN));for(const[k,g]of CK)if(k<a||k>b){cs.remove(g);for(const q of g.children)if(q.userData.nb)q.geometry.dispose();CK.delete(k)}let n=0;for(let i=a;i<=b;i++)if(!CK.has(i)&&n<(G.fresh?99:1)){n++;const g=chunk(i,G.T);CK.set(i,g);cs.add(g)}}
/* 弯道里的光带 */
const lnC=document.createElement('canvas');lnC.width=64;lnC.height=64;{const x=lnC.getContext('2d');x.fillStyle='rgba(60,220,255,.42)';x.fillRect(0,0,64,64);x.strokeStyle='#fff';x.lineWidth=11;x.lineJoin='round';x.beginPath();x.moveTo(6,44);x.lineTo(32,18);x.lineTo(58,44);x.stroke()}const lnT=new T.CanvasTexture(lnC);lnT.wrapS=lnT.wrapT=T.RepeatWrapping;const lnM=()=>new T.MeshBasicMaterial({map:lnT,transparent:true,depthWrite:false,side:T.DoubleSide,polygonOffset:true,polygonOffsetFactor:-2,toneMapped:false,fog:false});
function mkLine(o,Tk){const ps=[],uv=[],ix=[];const n=Math.ceil((o.e-o.s)/2);for(let i=0;i<=n;i++){const s=o.s+(o.e-o.s)*i/n,b=bs(Tk.at(s,f0),b1);for(const d of[-.95,.95]){pos(b,o.x+d,.06,v0);ps.push(v0.x,v0.y,v0.z);uv.push(d>0?1:0,s/2.2)}if(i<n)ix.push(i*2,i*2+1,i*2+2,i*2+1,i*2+3,i*2+2)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(ps,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(ix);g.computeBoundingSphere();const m=new T.Mesh(g,lnM());m.userData.own=1;return m}

/* ---------- 粒子 ---------- */
const PN=260,pI=new T.InstancedMesh(new T.IcosahedronGeometry(1,1),new T.MeshBasicMaterial({toneMapped:false}),PN),pa=[],m4=new T.Matrix4(),q4=new T.Quaternion(),s3=V();pI.frustumCulled=false;pI.setColorAt(0,cA);cs.add(pI);
const puff=(p,n,c,o={})=>{for(let i=0;i<n&&pa.length<PN;i++){const a=Math.random()*6.283,v=(o.v||4)*(.3+Math.random()*.7);pa.push({x:p.x+(Math.random()-.5)*(o.r||.4),y:p.y+(Math.random()-.5)*(o.r||.4),z:p.z+(Math.random()-.5)*(o.r||.4),vx:Math.cos(a)*v+(o.d?o.d.x:0),vy:(o.u||4)*(.3+Math.random()*.8)+(o.d?o.d.y:0),vz:Math.sin(a)*v+(o.d?o.d.z:0),g:o.g??13,t:0,l:(o.l||.6)*(.7+Math.random()*.6),s:(o.s||.16)*(.6+Math.random()*.8),c:Array.isArray(c)?c[Math.random()*c.length|0]:c})}};
function parts(dt){let j=0;q4.identity();for(const p of pa){p.t+=dt;if(p.t>=p.l)continue;p.vy-=p.g*dt;p.x+=p.vx*dt;p.y+=p.vy*dt;p.z+=p.vz*dt;m4.compose(v0.set(p.x,p.y,p.z),q4,s3.setScalar(p.s*(1-p.t/p.l)));pI.setMatrixAt(j,m4);pI.setColorAt(j,cA.set(p.c));pa[j++]=p}pa.length=j;pI.count=j;pI.instanceMatrix.needsUpdate=true;if(pI.instanceColor)pI.instanceColor.needsUpdate=true}
/* 飞出去的碎块 */const fly=[];function fling(m,v,l=1.4){fly.push({m,v,t:0,l,w:[Math.random()*8-4,Math.random()*8-4,Math.random()*8-4]})}
function flyT(dt){for(let i=fly.length-1;i>=0;i--){const q=fly[i];q.t+=dt;q.v.y-=24*dt;q.m.position.addScaledVector(q.v,dt);q.m.rotation.x+=q.w[0]*dt;q.m.rotation.y+=q.w[1]*dt;q.m.rotation.z+=q.w[2]*dt;if(q.t>q.l){cs.remove(q.m);fly.splice(i,1)}}}

/* ---------- 车、球、人 ---------- */
const CR=MD.car(),root=new T.Group(),tilt=new T.Group(),seat=new T.Group();root.add(tilt);tilt.add(CR.g);tilt.add(seat);seat.position.set(0,.05,.34);seat.rotation.y=PI;seat.scale.setScalar(.44);cs.add(root);
const BL=MD.ball(BR),bR=new T.Group();bR.add(BL.g);cs.add(bR);const clb=MD.club();clb.visible=false;clb.position.set(0,1.5,0);tilt.add(clb);
const bub=new T.Mesh(new T.SphereGeometry(1.95,22,16),new T.MeshBasicMaterial({color:0x8fd8ff,transparent:true,opacity:.22,depthWrite:false}));bub.position.y=.8;bub.visible=false;root.add(bub);
/* 球的影子圈：越近越大越黑，看得出快被压到了 */const shd=new T.Mesh(new T.CircleGeometry(1,28),new T.MeshBasicMaterial({color:0x0c1020,transparent:true,opacity:.3,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-3}));shd.rotation.x=-PI/2;const shG=new T.Group();shG.add(shd);cs.add(shG);
/* 刹车痕、漂移的烟 */
let low=0,G=null,on=0,mode='',tt=0,OB=new Map(),shk=0,slow=1,slT=0,look=0,lkT=3,cx=0,cH=9.4,cBk=10.5,cY=0,fov=70,gv=20,bxv=0,spin=0,bigK=0,dT=0,dpos=null,inT=0,ring=0,ch=null,squ=1,fcK=0,lastSec='',pbx=0,roll=0,paperY=0,cut=0,cutK=0,bsq=0,camR=0,hold=0,vdt=0;
const gvOf=g=>{const H=cH-BR,L=innerWidth/innerHeight>1.2,A=L?7.5:9,pt=Math.atan2(cH,cBk+A),tb=pt+cam.fov*PI/360+.035,tc=Math.atan2(cH-.35,cBk-1.55)+.13,k=cl((g-3)/(GAPM-6),0,1)**.85,th=lp(Math.min(tc,tb),tb,k),c=cBk-(H*Math.cos(th)-BR)/Math.sin(th);return g>3?c:lp(5.6,c,g/3)};
/* 飞在空中：照镜头真正的角度算，让球顶和眼睛一直露在画面下面，看得到它跟着一起飞 */
const gvAir=g=>{const p=Math.atan2(cP.y-cL.y,Math.hypot(cP.x-cL.x,cP.z-cL.z)),H=cP.y-bR.position.y,th=p+cam.fov*PI/360-lp(.32,.2,cl(g/GAPM,0,1)),D=Math.hypot(root.position.x-cP.x,root.position.z-cP.z);return D-(H*Math.cos(th)-BR)/Math.sin(th)};
const setFace=k=>{if(BL.k===k)return;BL.k=k;BL.fs.forEach((f,i)=>f.visible=i===k)};
function rider(){const c=X.char();if(!c)return;if(ch!==c||c.scene.parent!==seat){ch=c;seat.add(c.scene)}const an=X.isA(c);seat.scale.setScalar(an?(c.k==='penguin'?.56:.6):.44);seat.position.set(0,an?.42:.05,an?.2:.36)}
/* 坐姿：手扶方向盘；球近了就回头看、挥手大叫 */
function pose(dt,st){if(!ch)return;ch.mixer.update(dt);if(X.wear)X.wear(ch,tt,G&&mode==='run'?Math.min(1.6,G.v/26):0,dt);const an=X.isA(ch),g=G?G.gap:20,run=G&&G.ph==='run';lkT-=dt;const want=run&&(g<9||lkT<0&&lkT>-1.1)||st==='home2'?1:st==='panic'?1:0;if(lkT<-1.1)lkT=3.5+Math.random()*4;look+=(want-look)*Math.min(1,dt*9);const j=Math.sin(tt*26)*.12*(g<9||st==='panic'?1:0),d=lookD,sx=cl((G?G.vx:0)*.05,-.4,.4),air=G&&G.air,win=st==='win',cheer=G&&(G.ph==='hunt'||cheerT>0);if(cheerT>0)cheerT-=dt;
 if(an)X.pose(ch,{f:[(air||cheer?1.7:.9)+Math.sin(tt*14)*.25*(cheer?1:.2),(air||cheer?1.7:.9)-Math.sin(tt*14)*.25*(cheer?1:.2)],fo:ch.k==='penguin'?[air||cheer?1.2+Math.sin(tt*24)*.4:.3,air||cheer?1.2+Math.sin(tt*24)*.4:.3]:[0,0],b:[.2,.2],nk:-.1+j,nz:0,tl:Math.sin(tt*8)*.3},{yaw:look*d*2.5});
 else X.pose(ch,{lf:[1.5,1.5],kn:[1.5,1.5],af:air||cheer?[2.75+Math.sin(tt*15)*.3,2.75-Math.sin(tt*15)*.3]:[lp(1.12,look*(d>0?2.5:.9)+1.12*(1-look),look)+sx,lp(1.12,(d>0?.9:2.5),look)-sx],ao:air||cheer?[.35,.35]:[.06+look*.3,.06+look*.3],el:air||cheer?[.2,.2]:[.42,.42],ty:look*d*1.05,ts:-sx*.7,tf:.06-look*.1,hn:.05+j},{head:look*d*1.15})}
let lookD=1,cheerT=0;
/* ---------- 声音 ---------- */
let nz=null,rg=null,rf=null,eg=null,eo=null;function snd(){const A=X.ac();if(!A)return;if(!nz){const b=A.createBuffer(1,A.sampleRate*2,A.sampleRate),d=b.getChannelData(0);let y=0;for(let i=0;i<d.length;i++){y+=.06*((Math.random()*2-1)-y);d[i]=y*5*(1+.5*Math.sin(i/A.sampleRate*PI*2*7))}nz=A.createBufferSource();nz.buffer=b;nz.loop=true;rf=A.createBiquadFilter();rf.type='lowpass';rf.frequency.value=150;rg=A.createGain();rg.gain.value=0;nz.connect(rf).connect(rg).connect(A.destination);nz.start();eo=A.createOscillator();eo.type='sawtooth';eo.frequency.value=70;const ef=A.createBiquadFilter();ef.type='lowpass';ef.frequency.value=340;eg=A.createGain();eg.gain.value=0;eo.connect(ef).connect(eg).connect(A.destination);eo.start()}
 const live=on&&G&&!hold&&mode==='run'&&!X.muted(),k=G?1-G.gap/GAPM:0;rg.gain.setTargetAtTime(live&&G.ph==='run'&&!G.air?.05+k*k*.42:live&&G.ph==='dead'?.12:0,A.currentTime,.09);rf.frequency.setTargetAtTime(110+k*170,A.currentTime,.1);eg.gain.setTargetAtTime(live&&G.ph!=='dead'?.018:0,A.currentTime,.06);eo.frequency.setTargetAtTime(52+(G?G.v:0)*2.1+(G&&G.air?40:0)+(G&&G.bo>0?26:0),A.currentTime,.05)}
const beep=X.beep,sweep=X.sweep,hushN=()=>{if(rg)rg.gain.value=0;if(eg)eg.gain.value=0};
const boom=(v=.2)=>{sweep(130,34,.42,'sine',v);sweep(70,30,.5,'triangle',v*.7,.02)},cheerS=()=>[784,988,1175,1568].forEach((f,i)=>beep2(f,.16,i*.06));const beep2=(f,d,at_)=>sweep(f,f*1.01,d,'triangle',.075,at_);

/* ---------- 路上的东西：进来就造，出去就收 ---------- */
function mkO(o){switch(o.t){case'berry':return MD.berry();case'wall':return MD.wall(o.w,o.x>=0?-1:1);case'car':return MD.foe();case'door':return MD.door(o.x);case'mill':{const g=MD.G(MD.mill(o.x)),b=MD.blade();b.position.set(o.x,3.75,1.15);g.add(b);g.bl=b;return g}case'sand':return MD.sand(o.w,o.l);case'hole':return MD.hole();case'boost':return MD.boost();case'flag':return MD.flag();case'star':{const g=MD.G(MD.target(),MD.star());g.st=g.children[1];return g}case'or':{const m=MD.orange();m.scale.setScalar(1.25);return m}case'line':return mkLine(o,G.T)}return null}
const cen={door:1,mill:1};
function objs(dt){const L=G.T.O,far=low?150:190;for(let i=G.oi;i<L.length;i++){const o=L[i];if(o.s>G.s+far)break;if(o.dead||OB.has(o.id)||o.s<G.s-20&&!o.e)continue;const m=mkO(o);if(!m)continue;const e={o,m,t:0};if(o.t!=='line'){const b=bs(G.T.at(o.s,f0),b1);let y=0;if(o.t==='or'){y=.75;if(o.air){const j=[...L].find(q=>q.t==='jump'&&o.s>=q.s-1&&o.s<=q.e+1);if(j){const u=cl((o.s-j.s)/(j.e-j.s),0,1),a=G.T.at(j.s-.5,f0).y,c=G.T.at(j.e+.5,f0).y;y=a+(c-a)*u+4*j.h*u*(1-u)+.6-b.y}}}pos(b,cen[o.t]?0:o.x,y,m.position);face(m,b);e.y=m.position.y}cs.add(m);OB.set(o.id,e)}
 const A=G.ph!=='run'&&G.ph!=='dead';for(const[id,e]of OB){const o=e.o,m=e.m,z=(o.e||o.s)-G.s;e.t+=dt;if(z<-15||o.dead){if(!o.dead||!e.gone)cs.remove(m);if(o.t==='line'){m.geometry.dispose();m.material.dispose()}OB.delete(id);continue}
  if(o.v){const b=bs(G.T.at(o.s,f0),b1);pos(b,o.x,0,m.position);face(m,b);m.position.y+=Math.abs(Math.sin(tt*13+id))*.09;m.rotateZ(Math.sin(tt*15+id)*.04)}
  else if(o.t==='or'){m.rotation.y=tt*3+id;m.position.y=e.y+Math.sin(tt*4+id)*.09;/* 磁铁 */if(G.o.mag>0&&z<9&&z>-1){m.position.lerp(v0.copy(root.position).setY(root.position.y+.8),Math.min(1,dt*8))}}
  else if(o.t==='flag'){m.rotateY(dt*2.4)}else if(m.st){m.st.rotation.y=tt*2.6}else if(m.bl)m.bl.rotation.z=tt*1.4;else if(o.t==='line'){const act=G.s>o.s-8&&G.s<o.e,go=G.ln>0&&act;m.material.color.setHex(go?0xffe27a:0xffffff);m.material.opacity=go?1:.8+Math.sin(tt*6)*.15}
  if(cen[o.t]&&z<-2.4&&!e.hit){e.hit=1;o.dead=1;const c=[0xe8302a,0xffffff,o.t==='mill'?0x3f8fe8:0x9a8470];for(let q=-4;q<5;q+=2){pos(bs(G.T.at(o.s,f0),b1),q,2,v2);puff(v2,7,c,{v:9,u:8,s:.34,r:2.4,l:.7})}sweep(200,70,.2,'square',.05);if(o.t==='mill'&&m.bl){const w=MD.blade();w.position.copy(m.position);w.position.y+=4;cs.add(w);bs(G.T.at(G.s,f0),b1);fling(w,V().copy(b1.F).multiplyScalar(G.v).addScaledVector(b1.R,(o.x>=0?1:-1)*24).add(v0.set(0,12,0)),1)}continue}
  /* 车过去以后，大球把后面的东西全部撞飞 */if(z<-(gv-BR)+1.2&&!e.hit&&o.kill&&G.ph==='run'){e.hit=1;e.gone=1;o.dead=1;const d=bs(G.T.at(G.s,f0),b1);fling(m,V().copy(d.F).multiplyScalar(G.v*.7).addScaledVector(d.R,(o.x>=0?1:-1)*(10+Math.random()*8)).add(v0.set(0,13+Math.random()*7,0)),1.1);puff(m.position,8,[0xffffff,0xffe04a,0xe8302a],{v:8,u:9,s:.24})}
 }lnT.offset.y=-tt*1.6%1}
/* 规则那边发生的事，变成画面和声音 */
function evs(){for(const[k,a]of G.ev){const p=v2.copy(root.position);p.y+=.8;switch(k){
 case'or':beep(880,.07,'triangle',.05);beep2(1320,.08,.05);puff(p,5,[0xffc15a,0xff8a1c],{v:3,u:4});X.hud('or',G.or);break;
 case'flag':X.hud('flag',a);[659,880,1175].slice(0,a).forEach((f,i)=>beep2(f,.18,i*.07));puff(p,14,[0xffc51f,0xffffff],{v:5,u:6});X.pop(a<3?`旗子 ${a} / 3`:'三面旗齐了！反击！');break;
 case'boost':sweep(240,1300,.34,'sawtooth',.06);shk=Math.max(shk,.12);puff(p,12,[0x7af0ff,0xffffff],{v:4,u:3});break;
 case'perfect':X.pop('完美转弯！',1);cheerS();sweep(300,1500,.4,'sawtooth',.05);puff(p,20,[0xffe04a,0x7af0ff,0xffffff],{v:7,u:7});cheerT=.7;break;
 case'near':X.pop('好险！');sweep(900,1500,.12,'triangle',.05);break;
 case'mul':X.hud('mul',a);if(a>1)beep2(660*a**.5,.16,0);break;
 case'jump':sweep(200,900,.55,'triangle',.08);slT=.9;X.voice('jump');puff(root.position,14,[0xffffff,0xffe04a],{v:6,u:4});break;
 case'land':shk=Math.max(shk,a?.55:.4);boom(.16);puff(root.position,22,[0xffffff,0xe6ddcb,0xffe04a],{v:9,u:5,s:.24});X.pop(a?'正中靶心！':'落地！',a);bsq=.35;if(a){cheerS();cheerT=.6}try{navigator.vibrate&&navigator.vibrate(a?45:25)}catch(_){}break;
 case'sand':sweep(260,120,.25,'sawtooth',.04);X.pop('沙坑！车变慢了');break;
 case'plug':X.pop('球卡进洞里了！');sweep(300,80,.25,'square',.05);beep2(500,.1,.25);fcK=.9;break;
 case'gate':beep2(980,.1,0);break;
 case'star':cheerS();puff(p,26,[0xffd02e,0xffffff],{v:8,u:9});break;
 case'smash':{boom(.1);shk=Math.max(shk,.2);const e=OB.get(a.id);if(e){e.gone=1;const b=bs(G.T.at(G.s,f0),b1);fling(e.m,V().copy(b.F).multiplyScalar(G.v+14).addScaledVector(b.R,(Math.random()-.5)*22).add(v0.set(0,14+Math.random()*8,0)),1.2);puff(e.m.position,16,[0xffe04a,0xff6a4a,0xffffff],{v:9,u:9,s:.26})}X.bam();break}
 case'shield':boom(.1);shk=.4;X.pop('护盾挡住了！');puff(p,20,0x9fd8ff,{v:8,u:6});{const e=a&&OB.get(a.id);if(e){e.gone=1;fling(e.m,V().set((Math.random()-.5)*16,16,0),1)}}break;
 case'swing':sweep(1200,200,.5,'sawtooth',.07);X.big('⛳','反击！');X.ring(1);slow=.55;look=0;break;
 case'whack':{X.ring(0);slow=1;const q=a;hitT=0;X.big(q>.75?'💥':'⛳',q>.75?'完美一杆！':'打飞了！');boom(.28);sweep(2200,300,.3,'square',.09);shk=1;X.flash();try{navigator.vibrate&&navigator.vibrate([60,30,90])}catch(_){}setFace(1);break}
 case'bonk':boom(.14);sweep(900,1700,.16,'square',.06);sweep(1700,700,.2,'triangle',.06,.12);shk=.45;fcK=.4;bsq=.4;puff(bR.position,24,[0x9fe0ff,0xffffff,0xffe04a],{v:10,u:9,s:.3});X.pop(['咚！','咚咚！','别跑！','再来一下！','哭什么哭！'][Math.min(4,a-1)]+' +'+Math.round((150+a*50)*G.mul),1);X.bam();break;
 case'back':sweep(300,1200,.8,'sawtooth',.07);X.big('😡','球生气了！');break;
 case'rage':boom(.3);shk=.9;setFace(0);BL.pl.visible=true;X.pop('更生气的球回来了！快跑！');bsq=.5;break;
 case'dead':die();break}}G.ev.length=0}
let hitT=9;
function die(){BL.pf.visible=false;BL.F.visible=true;fcU=1;mode='dead';dT=0;squ=1;X.ring(0);hushN();shk=.8;X.onDie(G.why);const h=G.why==='hit';X.voice('hurt');if(h){boom(.2);sweep(1400,200,.3,'square',.08);puff(v2.copy(root.position).setY(root.position.y+1),26,[0xffe04a,0xffffff,0xe8302a],{v:9,u:9,s:.26});X.flash()}else if(G.why==='fall')sweep(1100,120,1.1,'triangle',.1);cut=1;slow=1;for(const[id,e]of OB){const o=e.o,d=o.s-G.s;if((o.kill||cen[o.t])&&d>-6&&d<22){e.gone=1;o.dead=1;bs(G.T.at(G.s,f0),b1);const c=o.s<G.s+5&&G.why==='hit';if(cen[o.t]){cs.remove(e.m);puff(e.m.position,14,[0xe8302a,0xffffff],{v:8,u:8,s:.3,r:4})}else fling(e.m,V().copy(b1.F).multiplyScalar(c?16:10).addScaledVector(b1.R,(o.x>=G.x?1:-1)*(16+Math.random()*8)).add(v0.set(0,13,0)),1)}}}

/* ---------- 每一帧 ---------- */
function place(dt){const f=G.T.at(G.s,f0),b=bs(f,b0),big=G.ph==='hunt'||G.ph==='swing'||G.ph==='back'&&G.pt<.8;bigK+=((big?1:0)-bigK)*Math.min(1,dt*5);
 pos(b,G.x,0,root.position);if(G.air)root.position.y=G.y;face(root,b);const yaw=cl(-G.vx/Math.max(16,G.v)*1.25,-.62,.62),rl=cl(-G.vx*.018,-.24,.24);roll+=(rl-roll)*Math.min(1,dt*10);
 let pt=0;if(G.air){pt=cl((G.ay||0)*.02,-.34,.34)}tilt.rotation.set(pt+(G.bo>.6?.05:0),yaw+spin,roll+(G.sl>0?Math.sin(tt*50)*.04:0));tilt.position.y=Math.sin(tt*34)*.012+(bsq>0?-Math.sin(bsq*14)*.1*bsq:0);const S=1+bigK*1.05;root.scale.set(S,S*squ,S);
 CR.wh.forEach((w,i)=>{w.children[0].rotation.x-=G.v*dt/.4;w.rotation.y=i<2?cl(-(G.tx-G.x)*.3,-.5,.5):0});CR.sw.rotation.z=cl((G.tx-G.x)*.8,-1.2,1.2);for(const q of CR.fl){q.visible=G.bo>0||G.ph==='hunt';q.scale.setScalar(.8+Math.random()*.5)}
 bub.visible=(G.sh>0||G.iv>0&&G.rv>0)&&mode==='run'&&(G.iv<=0||Math.floor(tt*12)%2===0);
 /* 漂移的烟和擦边的火花 */if(mode==='run'&&!G.air){if(Math.abs(G.vx)>7||Math.abs(f.k)>.016&&G.v>10){for(const s of[-1,1])if(Math.random()<.5)puff(pos(b,G.x+s*.75,.15,v2),1,G.ln>0?[0xffe27a,0x7af0ff]:0xf2efe8,{v:1.4,u:1.6,s:.2,l:.42,g:1})}if(G.ed&&Math.random()<.8)puff(pos(b,G.x+G.ed*.95,.4,v2),2,[0xffe04a,0xff8a2a],{v:3,u:4,s:.1,l:.3});if(G.sl>0)puff(pos(b,G.x,.2,v2),2,0xf0d28a,{v:3,u:3,s:.2,l:.4})}}
/* 大球：平常跟在后面滚；被打飞时飞到前面；反追时在前面逃 */
function ballT(dt){const g=G.gap,ph=G.ph;let c,x,y=BR,sp=G.v*dt,yaw=0;airK+=((G.air?1:0)-airK)*Math.min(1,dt*(G.air?14:3.5));gv+=(lp(gvOf(g),G.air||airK>.05?gvAir(g):0,airK)-gv)*Math.min(1,dt*(ph==='run'?lp(4,16,airK):9));pbx+=(cl(G.x*.62,-(Math.max(0,G.f.w-BR+.4)),Math.max(0,G.f.w-BR+.4))-pbx)*Math.min(1,dt*2.6);x=pbx;c=G.s-gv;bsq=Math.max(0,bsq-dt);
 if(ph==='swing'){gv=lp(gv,G.pt>1?6.4:12,Math.min(1,dt*3));c=G.s-gv;x=pbx*=.96}
 else if(ph==='hunt'){const u=cl(G.pt/1.05,0,1);if(u<1){c=lp(G.s-6,G.s+G.bd,u);y=BR+Math.sin(u*PI)*13;x=lp(0,G.bx,u);sp=dt*70;fcU=1}else{c=G.s+G.bd;x=G.bx;y=BR+Math.abs(Math.sin(G.pt*7))*.7;sp=G.v*dt;if(Math.random()<dt*22){bs(G.T.at(c,f0),b1);for(const s of[-1,1])puff(pos(b1,x+s*1.5,BR*1.25,v2),2,[0x6fd0ff,0xbfeaff],{v:3,u:5,s:.26,l:.6})}}if(u>=1&&!hitL){hitL=1;boom(.16);shk=Math.max(shk,.5)}}
 else if(ph==='back'){const u=ez(G.pt/1.4);c=lp(G.s+G.bd,G.s-12,u);y=BR+Math.sin(u*PI)*15;x=lp(G.bx,0,u);sp=-dt*30;gv=12;setFace(0)}
 else hitL=0;
 /* 前面断崖，球也会跳 */const fb=G.T.at(Math.max(2,c),f0);bs(fb,b1);if(ph==='run')for(let i=Math.max(0,G.oi-12);i<G.T.O.length;i++){const j=G.T.O[i];if(j.s>G.s+20)break;if(j.t==='jump'&&c>j.s&&c<j.e){const u=(c-j.s)/(j.e-j.s);y+=4*j.h*u*(1-u)*1.1}}
 pos(b1,x,0,bR.position);bR.position.y+=y;if(ph==='run'){/* 球永远在镜头和车的连线上，弯道里也不会歪到旁边去挡路 */v1.copy(root.position).sub(cam.position).setY(0).normalize();const cy_=root.position.y,yy=cy_+y+cl(bR.position.y-y-cy_,-5,.15);bR.position.copy(root.position).addScaledVector(v1,-gv);bR.position.y=lp(yy,cy_-airD,airK)}const sq=1-(bsq>0?Math.sin(bsq*22)*.16*bsq/.4:0)-(g<6&&ph==='run'?Math.sin(tt*24)*.012:0);bR.scale.set(1/Math.sqrt(sq),sq,1/Math.sqrt(sq));
 q4.setFromAxisAngle(b1.R,-sp/BR);BL.m.quaternion.premultiply(q4);
 /* 脸朝哪：平常朝上面的镜头，像从画面下面探出头瞪着你；要给它特写时朝镜头 */
 fcU+=((cut||camM==='front'||ph==='swing'||ph==='hunt'||ph==='back'?1:0)-fcU)*Math.min(1,dt*7);fcK=Math.max(0,fcK-dt);const m=mB;{const fd=v3.copy(root.position).sub(cam.position).setY(0).normalize();v1.copy(bR.position).sub(cam.position);const D=v1.length(),dn=-v1.y,fw=v1.dot(fd),th=Math.atan2(dn,fw)-Math.asin(Math.min(.98,BR/D)),e=PI/2-th+.3;v0.copy(fd).multiplyScalar(Math.cos(e)).addScaledVector(YU,Math.sin(e)).normalize()}
 v1.copy(cam.position).sub(bR.position).normalize();v0.lerp(v1,fcU).normalize();const up=v2.copy(b1.F).lerp(YU,fcU).normalize();const rx=V().crossVectors(up,v0).normalize(),uy=V().crossVectors(v0,rx);m.makeBasis(rx,uy,v0);BL.F.quaternion.setFromRotationMatrix(m);if(fcK>0){BL.F.rotateZ(Math.sin(tt*40)*.12)}
 
 const pk_=fcU<.5;BL.pf.visible=pk_;BL.F.visible=!pk_;if(pk_){v1.copy(v0).multiplyScalar(BR*.97).add(bR.position);BL.pf.position.copy(v1).sub(bR.position);const vy=v2.set(0,1,0).applyQuaternion(cam.quaternion);BL.pf.quaternion.copy(cam.quaternion);if(fcK>0)BL.pf.rotateZ(Math.sin(tt*40)*.1);const an_=1-cl(g/14,0,1);BL.pf.position.addScaledVector(vy,Math.sin(tt*3)*.05);for(const[i,q]of BL.pf.pu.entries())q.position.set(cl((G.x-x)*.09,-.2,.2)-(i?.06:-.06),.2+.04*an_,.12)}
 const w=THM[thN];BL.m.material.color.setRGB(1,1-Math.min(.42,G.ang*.13)*(ph==='hunt'?.2:1),1-Math.min(.5,G.ang*.16)*(ph==='hunt'?.2:1));
 /* 影子 */const sb=G.T.at(Math.max(2,c+(ph==='run'?1.2:0)),f0);bs(sb,b1);pos(b1,x,.07,shG.position);face(shG,b1);const hy=Math.max(0,y-BR);shG.visible=!sb.g;shd.scale.setScalar(BR*(1.12-Math.min(.6,hy*.04)));shd.material.opacity=.36*(1-Math.min(.6,hy*.04))}
let fcU=1,hitL=0,airK=0;const airD=1.2;const YU=new T.Vector3(0,1,0),YD=new T.Vector3(0,1,0),cP=V(),cL=V(),cPt=V(),cLt=V();let camM='';
/* 镜头 */
function fit(){const a=innerWidth/innerHeight;cam.aspect=a;const f=a<.8?71:a<1.3?64:56;cam.fov=f+fvx;cam.updateProjectionMatrix();R.setSize(innerWidth,innerHeight,false)}let fvx=0;
function camera(dt,hard){const a=innerWidth/innerHeight,L=a>1.2,G_=G,T_=G.T;let bk_=L?11.6:10.6,H=L?9.8:9.9,A=L?7.5:9;const near=1-cl(G.gap/12,0,1);if(G.ph==='run'){H+=near*2.3;bk_+=near*1.1}const f=T_.at(Math.max(1,G.s-bk_),f0);if(f.tn||T_.at(G.s,{}).tn){H=Math.min(H,8.3)}if(G.ph==='hunt'){H=8.6;bk_=15;A=16}if(G.ph==='back'){H=10;bk_=14}
 cH+=(H-cH)*Math.min(1,dt*3);cBk+=(bk_-cBk)*Math.min(1,dt*3);cx+=(G.x*.42-cx)*Math.min(1,dt*5);
 const fb=T_.at(Math.max(1,G.s-cBk),f0);bs({...fb,b:0,sl:0},b1);const by=fb.y;pos(b1,cx,0,cPt);const fa=T_.at(G.s+A,f0);bs({...fa,b:0,sl:0},b1);pos(b1,cx*.8,0,cLt);const cyT=G.air?lp(T_.at(G.s,f0).y,G.y,.55):T_.at(G.s,f0).y;if(hard)cY=cyT;cY+=(cyT-cY)*Math.min(1,dt*7);cPt.y=cY+cH+(by-T_.at(G.s,f0).y)*.35;cLt.y=lp(cY,fa.y,.55)+.2;
 /* 特写镜头：反击、压扁、开场 */let k=0;if(G.ph==='swing'){k=ez(G.pt/.55);const b=bs({...T_.at(G.s,f0),b:0,sl:0},b1);pos(b,G.x*.3+(L?7.4:5.2),L?4.6:5.8,v0);v0.addScaledVector(b.F,L?9:12.5);v1.copy(root.position).addScaledVector(b.F,-3.6);v1.y+=L?2.9:3.2}
 else if(G.ph==='hunt'&&G.pt<.8){k=1-ez(G.pt/.8);const b=bs({...T_.at(G.s,f0),b:0,sl:0},b1);pos(b,G.x*.3+(L?7.4:5.2),L?4.6:5.8,v0);v0.addScaledVector(b.F,L?9:12.5);v1.copy(root.position).addScaledVector(b.F,-3.6+G.pt*22);v1.y+=3.2+G.pt*7}
 else if(mode==='dead'){k=ez(dT/.35);const b=bs({...T_.at(G.s,f0),b:0,sl:0},b1),fl_=G.why==='fall';pos(b,G.x*.5+(L?3:1.6),fl_?8.4:L?5.4:7,v0);v0.addScaledVector(b.F,fl_?(L?11:12.5):L?8.4:10.6);v1.copy(dpos||root.position).addScaledVector(b.R,fl_?0:-1.6);v1.y+=fl_?1.6:L?.9:.2}
 else if(G.air){/* 飞起来：镜头往旁边滑一点，看得到车底下的悬崖 */const u=cl((G.s-G.jp.s)/(G.jp.e-G.jp.s),0,1);cPt.addScaledVector(b1.R,Math.sin(u*PI)*2.6);cPt.y-=Math.sin(u*PI)*2.4}
 if(k>0){cPt.lerp(v0,k);cLt.lerp(v1,k)}
 if(hard){cP.copy(cPt);cL.copy(cLt)}else{const q=Math.min(1,dt*(k>0?9:14));cP.lerp(cPt,q);cL.lerp(cLt,q)}
 cam.position.copy(cP);if(shk>0){if(X.opt('shk')){cam.position.x+=(Math.random()-.5)*shk*.8;cam.position.y+=(Math.random()-.5)*shk*.8}shk=Math.max(0,shk-dt*1.9)}else if(G.ph==='run'&&mode==='run'&&near>0&&X.opt('shk'))cam.position.y+=Math.sin(tt*44)*.05*near;
 cam.lookAt(cL);const fv=(G.bo>0?6:0)+(G.air?3:0)+Math.min(5,(G.v-21)*.16);fvx+=(fv-fvx)*Math.min(1,dt*3.5);const a2=innerWidth/innerHeight,ff=(a2<.8?71:a2<1.3?64:56)+fvx;if(Math.abs(cam.fov-ff)>.05||cam.aspect!==a2){cam.aspect=a2;cam.fov=ff;cam.updateProjectionMatrix()}}
function world(dt){const f=G.T.at(G.s,f0),y=f.y-26;gnd.position.set(root.position.x,gy+=(y-gy)*Math.min(1,dt*.8),root.position.z);gT.offset.set(root.position.x/40,-root.position.z/40);sun.target.position.copy(root.position);sun.position.copy(root.position).add(v0.set(9,24,7));for(const c of clouds){c.u[0]+=dt*.004;c.position.set(root.position.x+Math.cos(c.u[0])*c.u[1],root.position.y+c.u[2]-6,root.position.z+Math.sin(c.u[0])*c.u[1])}stars.position.copy(cam.position);
 const n=TH[G.T.at(G.s+30,f0).th];if(n!==thN){thO=thN;thN=n;thK=0;X.theme(n,THM[n].n)}if(thK<1){thK=Math.min(1,thK+dt*.5);if(Math.floor(thK*20)!==thP){thP=Math.floor(thK*20);paint()}}
 if(THM[thN].fx)for(const m of flk){m.position.y-=dt*(THM[thN].fx>1?-1.2:4);if(m.position.y<root.position.y-3||m.position.y>root.position.y+24||m.position.distanceToSquared(root.position)>2600){const b=b0;m.position.copy(root.position).addScaledVector(b.F,Math.random()*46-4).addScaledVector(b.R,(Math.random()-.5)*44);m.position.y+=THM[thN].fx>1?Math.random()*20:8+Math.random()*14}}}
let gy=-20,thP=-1;
function clean(){markOff();for(const[,g]of CK){cs.remove(g);for(const q of g.children)if(q.userData.nb)q.geometry.dispose()}CK.clear();for(const[,e]of OB)cs.remove(e.m);OB.clear();for(const q of fly)cs.remove(q.m);fly.length=0;pa.length=0}
function fresh(seed,o){clean();G=new Game(seed,o);G.fresh=1;tt=0;mode='';spin=0;squ=1;bigK=0;airK=0;slow=1;slT=0;shk=0;roll=0;pbx=0;gv=12;fcU=1;dpos=null;cut=0;look=0;lkT=4;BL.pl.visible=false;setFace(0);thN=TH[G.T.at(G.s).th];thO=null;thK=1;thP=-1;paint();gy=-24;cH=9.9;cBk=10.6;bsq=0;hitT=9;hitL=0;clb.visible=false;root.visible=true;tilt.scale.set(1,1,1);tilt.position.set(0,0,0);roads(G);G.fresh=0;lastSec='';secI=0;secQ=null}
let secI=0,secQ=null;const signs=[];
/* 段落的招牌：立在这一段开头 */
function secT(){const S=G.T.S;while(secI<S.length&&S[secI].s<G.s+190){const q=S[secI++],m=MD.sign(SEC[q.id].n,'#f0641e'),b=bs({...G.T.at(q.s+1,f0),b:0},b1);if(G.T.at(q.s+1,f0).tn)continue;pos(b,0,8.4,m.position);face(m,b);cs.add(m);signs.push([m,q])}
 for(let i=signs.length-1;i>=0;i--){const[m,q]=signs[i];if(q.s<G.s-2||!CK.size){cs.remove(m);signs.splice(i,1);if(q.s<G.s-2&&mode==='run')X.section(q.id,SEC[q.id])}else m.visible=q.s-G.s>30}}
/* 分数牌子：立在「再开这么远就到」的地方 */
const MK=new Map();function marks(dt){if(!X.ahead)return;const A=X.ahead(),k=4*G.mul*(G.o.x2>0?2:1);for(const a of A){if(MK.has(a.id))continue;const d=(a.s-G.sc)/k;if(d>125)continue;const g=X.board(a);cs.add(g);MK.set(a.id,{a,g,d,t:0})}
 for(const[id,e]of MK){e.t+=dt;const live=!e.done&&A.some(a=>a.id===id);if(live){const d=(e.a.s-G.sc)/k;if(d>170){e.g.visible=false;e.t=0;continue}e.g.visible=true;e.d+=(d-e.d)*Math.min(1,dt*9);e.s=G.s+Math.max(0,e.d)}else e.done=1;const f=G.T.at(e.s||G.s,f0),b=bs(f,b1),ml=e.a.t==='mile';pos(b,ml?0:f.w+1.9,ml?1.2:0,e.g.position);face(e.g,b);const q=Math.min(1,e.t*4);e.g.scale.setScalar(Math.max(.01,q*(ml?1.12:1.15)));if(ml){/* 靠近了就变透明，不挡路 */const o=e.done?0:Math.max(0,Math.min(1,((e.s||0)-G.s-9)/13));e.g.pn.material.opacity=o;e.g.pn.visible=o>.02}if((e.s||0)<G.s-7||!CK.size){cs.remove(e.g);e.g.tx.dispose();MK.delete(id)}}}
const markOff=()=>{for(const[,e]of MK){cs.remove(e.g);e.g.tx.dispose()}MK.clear()};
function party(k){const C=[0xffd23a,0xff5a7a,0x5fd0ff,0x7ae05a,0xffffff];for(let i=0;i<k*3;i++)setTimeout(()=>{if(!on||!G)return;bs(G.T.at(G.s,f0),b1);const rn=mode==='run';pos(b1,rn?(i%2?1:-1)*(k>2?3+Math.random()*4:6.5+Math.random()*2):G.x+(Math.random()-.5)*7,(rn?k>2?8:4:4)+Math.random()*3,v2);if(rn)v2.addScaledVector(b1.F,k>2?16:10);puff(v2,k>2?20:9,C,{v:rn&&k<3?4:8,u:6,s:rn?k>2?.34:.2:.2,l:.9})},i*80)}
const api={dbg:()=>({gv,cH,cBk,mode,dT}),cs,cam,MD,THM,get G(){return G},get on(){return on},BL,root,
 /* 首页：车停在路上，球在后面瞪着 */
 home(){on=1;fresh(7,{gap:26});G.s=26;mode='home';rider();camM='front';inT=0;hushN();X.ring(0);fit();const b=bs(G.T.at(G.s,f0),b0);place(.016);homeCam(1);roads(G)},
 /* 开跑 */
 start(seed,o={}){on=1;for(const[m]of signs)cs.remove(m);signs.length=0;fresh(seed||(Math.random()*1e9|0),o);low=X.low();mode='intro';inT=0;rider();camM='front';fit();place(.016);snd();return G},
 go(){view(0,0);mode='run';camM='';G.v=Math.max(G.v,13);cut=0;sweep(300,1200,.4,'sawtooth',.06);G.bo=.7},
 steer(px){if(G&&mode==='run')G.steer(px*sens())},key(d){kd=d},
 tap(){if(G&&mode==='run'&&G.ph==='swing'){const t=1.32,e=Math.abs(G.pt-t);G.whack(cl(1-e/.5,.1,1));return true}return false},
 club(){return G&&mode==='run'&&G.club()},
 revive(){if(!G)return;G.revive();mode='run';squ=.06;reT=.45;cut=0;dpos=null;root.visible=true;tilt.position.set(0,0,0);spin=0;gv=gvOf(G.gap);setFace(0);sweep(200,1200,.4,'triangle',.1);beep2(1400,.1,.4);X.pop('噗！吹回来了');camera(.016,0)},
 stop(){on=0;mode='';hushN();clean();for(const[m]of signs)cs.remove(m);signs.length=0;if(ch&&ch.scene.parent===seat)seat.remove(ch.scene);ch=null},
 hush:hushN,set hold(v){hold=v;if(v)hushN()},get mode(){return mode},get th(){return thN},noR:0,party,get hold(){return hold},
 /* 结算特写：输了是一张立起来的纸片，破纪录是举手欢呼 */
 pose(k){camM='front';inT=0;cut=1;squ=1;spin=0;bigK=0;hushN();for(const[m]of signs)cs.remove(m);signs.length=0;const s=G.s;fresh(7,{gap:26});G.s=26;mode=k;rider();setFace(k==='sumW'?1:2);roads(G);homeCam(1)},
 frame(raw){if(!on)return;const dt0=Math.min(.034,raw);tt+=dt0;if(hold){draw();return}
  if(mode==='home'||mode==='intro'||mode==='sumW'||mode==='sumL'){{const q=mode==='intro'?Math.min(.12,raw):dt0;inT+=q;idle(q)}parts(dt0);flyT(dt0);snd();draw();return}
  if(slT>0){slT-=dt0;}const sl=slT>0&&G.air?.62:slow;const dt=dt0*sl;
  if(mode==='run'){if(kd)G.steer(kd*13*dt0);let n=Math.max(1,Math.ceil(dt/.012));for(let i=0;i<n&&G.ph!=='dead';i++)G.step(dt/n);evs();if(mode==='run')swingT(dt0)}else if(mode==='dead')deadT_(dt0);
  if(reT>0){reT-=dt0;const u=1-reT/.45;squ=u<.6?lp(.06,1.3,ez(u/.6)):lp(1.3,1,ez((u-.6)/.4))}else if(mode==='run')squ=1;
  if(mode==='run')place(dt);objs(dt);if(mode==='run')ballT(dt);pose(dt0,mode==='dead'?'panic':'');secT();marks(dt);roads(G);camera(dt0);world(dt);parts(dt);flyT(dt);snd();X.tick(G,dt0);draw()}};const draw=()=>{if(!api.noR)R.render(cs,cam)};
let kd=0,reT=0;const sens=()=>8.6/(Math.min(innerWidth,430)*.62);
/* 反击：甩尾掉头，球杆从车顶弹出来，时机到了挥下去 */
function swingT(dt){if(G.ph==='swing'){const t=G.pt;spin=PI*ez(t/.45);clb.visible=true;clb.scale.setScalar(ez(t/.4)*.52);clb.position.y=2.1;clb.rotation.set(0,0,0);clb.rotation.x=lp(0,-2.35,ez(t/.8))+Math.sin(tt*9)*.05;X.ringAt(cl(t/1.32,0,1.4))}
 else if(G.ph==='hunt'){const t=G.pt;spin=t<.35?PI:PI+PI*ez((t-.35)/.5);if(t<.35)clb.rotation.x=lp(-2.35,1.9,ez(t/.14));else{clb.position.y=1.9;clb.rotation.x=lp(1.9,1.12,ez((t-.35)/.4));clb.rotation.z=Math.sin(t*8)*.6*ez((t-.4)/.4)}if(t>.1&&t<.16)bsq=.4}
 else if(G.ph==='back'){spin=0;clb.scale.setScalar(Math.max(0,.52*(1-G.pt/.6)));if(G.pt>.6)clb.visible=false}
 else{spin*=1-Math.min(1,dt*8);clb.visible=false}}
/* 出事：球从身上滚过去，压成一张纸 */
function deadT_(dt){dT+=dt;const f=G.T.at(G.s,f0),b=bs(f,b0),t=dT;if(!dpos){dpos=root.position.clone();dgv=gv;dsp=G.why==='hit'?Math.min(6,G.v*.12):0}
 if(G.why==='fall'){root.position.y-=dt*(4+t*22);root.position.addScaledVector(b.F,dt*5*(t<.4?1:0));tilt.rotation.x-=dt*2.6;tilt.rotation.z+=dt*3.4;const u=ez((t-.35)/.5);const c=G.s-lp(dgv,0,u);bs(G.T.at(Math.max(2,c),f0),b1);pos(b1,lp(pbx,G.x,u),0,bR.position);bR.position.y+=BR*(u>=1?.78:1)+(u<1?Math.sin(u*PI)*2:Math.abs(Math.sin(t*22))*.1*Math.max(0,1.2-t));q4.setFromAxisAngle(b1.R,-dt*(u<1?9:0));BL.m.quaternion.premultiply(q4);if(u>=1&&!dl){dl=1;boom(.2);shk=.6;setFace(2);sweep(260,130,.2,'square',.06,.1);sweep(260,130,.2,'square',.06,.34)}faceCam()}
 else{const hop=G.why==='hit'?Math.max(0,Math.sin(Math.min(1,t/.3)*PI))*1:0;root.position.copy(dpos).addScaledVector(b.F,-dsp*ez(t/.3)*.3);root.position.y+=hop;tilt.rotation.y=spin+(G.why==='hit'?ez(t/.3)*.7:0);
  /* 球滚过去 */const t0=G.why==='hit'?.34:.02,u=(t-t0)/.62,c=G.s-dgv+(dgv+2.6)*Math.min(cl(u,0,1.25),1);if(u>0||1){const cc=u>0?c:G.s-dgv;bs(G.T.at(Math.max(2,cc),f0),b1);const over=Math.abs(cc-G.s)<2.6?1:0;pos(b1,lp(lp(pbx,G.x,cl(u*2,0,1)),G.x-4.6,ez((u-.72)/.7)),0,bR.position);bR.position.y+=BR+over*.12+(u>1?Math.abs(Math.sin((u-1)*9))*.7*Math.max(0,1.5-(u-1)):0);q4.setFromAxisAngle(b1.R,-dt*(u>0&&u<1.4?(dgv+4)/.62/BR:.0));BL.m.quaternion.premultiply(q4);if(over&&!dl){dl=1;squ=.055;boom(.32);sweep(420,90,.22,'square',.1);shk=1;for(let i=0;i<3;i++)puff(v2.copy(dpos).addScaledVector(b.R,(i-1)*.8),9,[0xffffff,0xffe04a,0xffc51f],{v:9,u:3,s:.22});try{navigator.vibrate&&navigator.vibrate([90,30,60])}catch(_){}}if(u>1&&BL.k!==2){setFace(2);[0,.17,.34].forEach(q=>sweep(330,210,.13,'square',.05,q))}faceCam()}
  root.scale.set(squ<.5?1.32:1,squ,squ<.5?1.24:1);/* 变成纸片以后，被风掀起来飘一飘 */if(dl&&t>1.02){const w=t-1.02;root.position.y=dpos.y+.1+Math.sin(Math.min(1,w/.9)*PI)*1.7;tilt.rotation.x=Math.sin(w*5)*.55;tilt.rotation.z=Math.sin(w*3.7+1)*.7;root.scale.set(1.3+Math.sin(w*11)*.06,.055,1.24)}}
 if(t>1.95&&!dEnd){dEnd=1;X.over(G)}}
let dl=0,dEnd=0,dgv=9,dsp=0;const faceCam=()=>{v0.copy(cam.position).sub(bR.position).normalize();const rx=V().crossVectors(YU,v0).normalize(),uy=V().crossVectors(v0,rx);mB.makeBasis(rx,uy,v0);BL.F.quaternion.setFromRotationMatrix(mB);if(BL.k===2)BL.F.rotateZ(Math.sin(tt*18)*.09)};
const _ev=evs;/* 重新开始时，死掉的标记要清掉 */
function homeCam(h){const L=innerWidth/innerHeight>1.2,b=bs({...G.T.at(G.s,f0),b:0,sl:0},b0),su=mode==='sumW'||mode==='sumL',it=mode==='intro',k=it?ez((inT-.55)/1.15):0;pos(b,G.x,0,root.position);
 /* 首页的机位：车前面偏一点，低低地往上看，后面的球显得巨大 */const sway=Math.sin(tt*.5)*.5;pos(b,(L?(su?-1.6:-3.2):su?.9:1.5)+sway,L?2.15:su?2.6:2.7,cPt).addScaledVector(b.F,L?(su?6.4:7.4):su?6.6:8.4);pos(b,L?(su?-1.9:-2.9):0,L?1.75:su?.9:1.15,cLt);
 if(it){const a=lp(.2,PI,k),R_=lp(L?7.6:8.2,10.6,k),y=lp(2.5,9.9,k*k);pos(b,Math.sin(a)*R_,y,cPt).addScaledVector(b.F,Math.cos(a)*R_);pos(b,0,lp(1.25,.2,k),cLt).addScaledVector(b.F,lp(-1.5,9,k*k*k))}
 cP.copy(cPt);cL.copy(cLt);cam.position.copy(cP);if(shk>0){if(X.opt('shk')){cam.position.x+=(Math.random()-.5)*shk*.5;cam.position.y+=(Math.random()-.5)*shk*.5}shk=Math.max(0,shk-.03)}cam.lookAt(cL);if(su)L?view(.2,.0):view(0,.2);else if(!it)L?view(.19,-.04):view(0,.05);else view(0,0);cY=G.T.at(G.s,f0).y;cx=0;cH=9.9;cBk=10.6}
let vk='';const view=(x,y)=>{const k=x||y?[x,y,innerWidth,innerHeight].join():'';if(k===vk)return;vk=k;k?cam.setViewOffset(innerWidth,innerHeight,x*innerWidth,y*innerHeight,innerWidth,innerHeight):cam.clearViewOffset()};
function idle(dt){const it=mode==='intro',L=innerWidth/innerHeight>1.2,b=bs(G.T.at(G.s,f0),b0),w=mode==='sumW',l=mode==='sumL';pos(b,G.x,0,root.position);face(root,b);root.scale.set(1,1,1);tilt.position.set(0,0,0);bub.visible=false;
 if(l){/* 纸片车：立着晃 */const k=ez(inT/.5);root.scale.set(1.25,1.18,.05);root.rotateX(.1+Math.sin(tt*2.3)*.08);root.rotateY(Math.sin(tt*1.7)*.3);root.rotateZ(Math.sin(tt*2.9)*.07);tilt.rotation.set(0,0,0)}else tilt.rotation.set(0,w?Math.sin(tt*2)*.12+.35:.0+Math.sin(tt*.9)*.03,Math.sin(tt*(it?46:20))*.012);tilt.position.y=w?Math.abs(Math.sin(tt*5))*.28:Math.sin(tt*30)*.012;for(const q of CR.fl)q.visible=false;clb.visible=false;for(const q of CR.wh)q.children[0].rotation.x=0;
 /* 球：在后面一抖一抖；开场时抬头、冲过来 */const c=w?17:l?11:it?lp(12.6,11.2,ez(inT/2)):12.6,bx=L?1.4:w?2.6:0,f=G.T.at(G.s-c,f0);bs(f,b1);pos(b1,bx,0,bR.position);const hop=it?Math.abs(Math.sin(inT*8.5))*.55*(1-ez(inT/2.4)):l?Math.abs(Math.sin(tt*7))*.35:Math.max(0,Math.sin(tt*2.2))*.1;bR.position.y+=BR+hop;bR.scale.setScalar(1);if(it&&hop<.06&&inT-lhT>.2){lhT=inT;boom(.12);shk=Math.max(shk,.22)}
 q4.setFromAxisAngle(b1.R,it?-dt*2*ez((inT-1)/1):0);BL.m.quaternion.premultiply(q4);BL.pf.visible=false;BL.F.visible=true;faceCam();const sb=bs(G.T.at(G.s-c,f0),b1);pos(sb,bx,.07,shG.position);face(shG,sb);shG.visible=true;shd.scale.setScalar(BR*1.05);shd.material.opacity=.3;
 pose(dt,it?(inT<1.5?'panic':''):w?'win':'');if(w)cheerT=.5;G.v=0;roads(G);homeCam();world(dt)}
let lhT=0;const _start=api.start,_home=api.home,_pose=api.pose;for(const k of['start','home','pose','revive']){const f=api[k];api[k]=(...a)=>{dl=dEnd=0;lhT=0;dT=0;return f(...a)}}
addEventListener('resize',()=>{if(on)fit()});return api}
