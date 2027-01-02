/* ---------- Q 版 Gary ----------
   整个人由一组数字（P）决定：位置、歪多少、手脚在哪、眉毛多高……
   动作只改数字，画面只读数字，所以回放只要把数字存起来再放一次。
   手脚是会弯的软管，没有关节接缝；手会被推到肚子和头外面，不会穿模。
   坐标：脸朝 +z，yaw=0 面向镜头，yaw=+90° 朝右。 */
import * as T from 'three';
import {smooth,PI,H2,cl,mix,sm,ap,spr,sg,mat,noise,tex,fuse,M4,sph,cyl,cap,lathe,worm} from './kit.js';
export const BASE={x:0,y:0,z:0,yaw:0,roll:0,pit:0,sx:1,sy:1,sz:1,hip:0,lean:0,twist:0,side:0,
 hp:0,hy:0,hr:0,hu:0,                                  // 头：低抬、左右、歪、伸脖子
 ax:.40,ay:.50,az:.10,bx:.40,by:.50,bz:.10,ao:1,bo:1,  // 左手 a(+x) 右手 b(-x)，ao/bo 手张开
 fx:.13,fy:0,fz:.03,fp:0,gx:.13,gy:0,gz:.03,gp:0,ft:.3, // 左脚 f 右脚 g，fp 脚尖抬，ft 外八
 bh:0,ba:.25,bs:0,lid:.3,eye:1,px:0,py:0,ps:1,         // 眉高、眉怒、一高一低、眼皮、眼大、眼珠
 mo:0,mw:1,ms:0,tooth:0,mu:0,puff:0,red:0,black:0,wet:0, // 嘴开、嘴宽、笑、露牙、胡子翘、鼓脸、脸红、熏黑
 hat:0,hatR:0,vis:1,
 mR:0,mL:0,tR:0,tP:0,bz2:0};                            // 惯性：胡子、帽子、肚子（程序自己算）
export const KEYS=Object.keys(BASE);
const V=()=>new T.Vector3(),v1=V(),v2=V(),v3=V(),v4=V(),q1=new T.Quaternion(),UP=new T.Vector3(0,1,0);
const g2=(d,x,y,z,w)=>{const a=(d.x-x)**2+(d.y-y)**2+(d.z-z)**2;return Math.exp(-a/(w*w))};
/* 头的形状：上窄下宽，腮帮子垂一点，眼窝凹、眉骨凸 */
function headR(d){let s=1;const a=Math.abs(d.x),e={x:a,y:d.y,z:d.z};s+=.075*g2(e,.72,-.42,.45,.5)+.05*g2(e,.45,-.35,.82,.34)+.03*g2(e,0,-.78,.62,.35)+.02*g2(e,.3,.42,.86,.28)-.045*g2(e,.34,.13,.93,.24)-.05*g2(e,0,.95,0,.6);return s}
const HS=[.405,.385,.37];
export function headPt(x,y,z,k=1,o=V()){o.set(x,y,z).normalize();const r=headR(o)*k;return o.set(o.x*HS[0]*r,o.y*HS[1]*r,o.z*HS[2]*r)}
function headGeo(k=1,filter,W=44,H=32){const g=sph(1,W,H),p=g.attributes.position,d=V(),o=V();for(let i=0;i<p.count;i++){d.fromBufferAttribute(p,i);headPt(d.x,d.y,d.z,filter?filter(d):k,o);p.setXYZ(i,o.x,o.y,o.z)}g.computeVertexNormals();/* 接缝 */const n=g.attributes.normal,w=W+1;for(let r=0;r<=H;r++){const a=r*w,b=a+W;v1.set(n.getX(a)+n.getX(b),n.getY(a)+n.getY(b),n.getZ(a)+n.getZ(b)).normalize();n.setXYZ(a,v1.x,v1.y,v1.z);n.setXYZ(b,v1.x,v1.y,v1.z)}return g}
/* 身体：梨形，肚子往前挺 */
function bodyR(y){/* y: 0 腰下缘 .. 1 脖子 */return y<.42?mix(.285,.318,Math.sin(y/.42*H2)):mix(.318,.115,Math.pow((y-.42)/.58,1.9))}
function torso(y0,y1,extra=0,n=14,hem=0){const P=[];if(hem)P.push([bodyR(y0)+extra-.03,y0+.012]);for(let i=0;i<=n;i++){const y=mix(y0,y1,i/n);P.push([Math.max(.001,bodyR(y)+extra),y])}const g=lathe(P,40),p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),r=Math.hypot(x,z)||1,f=Math.max(0,z/r);p.setXYZ(i,x,.34+y*.6,z*.9+f*f*.075*Math.exp(-((y-.3)**2)/.07))}g.computeVertexNormals();const nn=g.attributes.normal,m=P.length;for(let j=0;j<m;j++){const a=j,b=40*m+j;v1.set(nn.getX(a)+nn.getX(b),nn.getY(a)+nn.getY(b),nn.getZ(a)+nn.getZ(b)).normalize();nn.setXYZ(a,v1.x,v1.y,v1.z);nn.setXYZ(b,v1.x,v1.y,v1.z)}return g}
/* 软管手脚 */
class Hose{constructor(rings,mats,k=11){/* rings: [t, 半径, 材质号] */this.R=rings;this.k=k;const n=rings.length,P=this.P=new Float32Array(n*(k+1)*3),N=this.N=new Float32Array(n*(k+1)*3),U=new Float32Array(n*(k+1)*2),g=this.g=new T.BufferGeometry(),I=[];let st=0,cur=rings[0][2];for(let i=0;i<n;i++)for(let j=0;j<=k;j++){U[(i*(k+1)+j)*2]=j/k;U[(i*(k+1)+j)*2+1]=rings[i][0]}
  for(let i=0;i<n-1;i++){const m=rings[i+1][2];if(m!==cur){g.addGroup(st,I.length-st,cur);st=I.length;cur=m}for(let j=0;j<k;j++){const A=i*(k+1)+j,B=A+k+1;I.push(A,A+1,B,B,A+1,B+1)}}g.addGroup(st,I.length-st,cur);
  g.setAttribute('position',new T.BufferAttribute(P,3).setUsage(T.DynamicDrawUsage));g.setAttribute('normal',new T.BufferAttribute(N,3).setUsage(T.DynamicDrawUsage));g.setAttribute('uv',new T.BufferAttribute(U,2));g.setIndex(I);this.m=new T.Mesh(g,mats);this.m.frustumCulled=false;this.m.castShadow=true;this.m.receiveShadow=true}
 set(a,c,b){/* 二次曲线 a-c-b */const{R,k,P,N}=this,t=v1,X=v2,Y=v3,ref=v4.set(0,0,1);t.subVectors(b,a).normalize();if(Math.abs(t.z)>.8)ref.set(1,0,0);let o=0;const n=R.length;for(let i=0;i<n;i++){const u=R[i][0],w=1-u,A=w*w,B=2*w*u,C=u*u,x=a.x*A+c.x*B+b.x*C,y=a.y*A+c.y*B+b.y*C,z=a.z*A+c.z*B+b.z*C;t.set((c.x-a.x)*w+(b.x-c.x)*u,(c.y-a.y)*w+(b.y-c.y)*u,(c.z-a.z)*w+(b.z-c.z)*u);if(t.lengthSq()<1e-8)t.subVectors(b,a);t.normalize();X.copy(ref).addScaledVector(t,-ref.dot(t)).normalize();Y.crossVectors(t,X);ref.copy(X);/* 参考方向一路带着走，不会扭 */
   const r=R[i][1],sl=i<n-1&&i>0?(R[i+1][1]-R[i-1][1])/(Math.max(.03,(R[i+1][0]-R[i-1][0]))*.5):0;for(let j=0;j<=k;j++){const h=j/k*PI*2,cs=Math.cos(h),sn=Math.sin(h),nx=X.x*cs+Y.x*sn,ny=X.y*cs+Y.y*sn,nz=X.z*cs+Y.z*sn;P[o]=x+nx*r;P[o+1]=y+ny*r;P[o+2]=z+nz*r;const s=cl(-sl,-1,1)*.6;N[o]=nx+t.x*s;N[o+1]=ny+t.y*s;N[o+2]=nz+t.z*s;o+=3}}
  this.end=this.end||V();this.end.subVectors(b,c);if(this.end.lengthSq()<1e-6)this.end.subVectors(b,a);this.end.normalize();this.g.attributes.position.needsUpdate=true;this.g.attributes.normal.needsUpdate=true}}
/* 旋转体的接缝补平 */
function seam(g,m){const n=g.attributes.normal,o=n.count-m;for(let j=0;j<m;j++){const a=j,b=o+j;v1.set(n.getX(a)+n.getX(b),n.getY(a)+n.getY(b),n.getZ(a)+n.getZ(b)).normalize();n.setXYZ(a,v1.x,v1.y,v1.z);n.setXYZ(b,v1.x,v1.y,v1.z)}}
const G={};function geos(){if(G.ok)return G;G.ok=1;G.head=headGeo();
 G.hair=headGeo(1,d=>{const a=Math.abs(d.x),w=.014*Math.sin(Math.atan2(d.x,d.z)*26);/* 到发际线的距离，正的是头发里 */const back=Math.min(.22-d.z+.1*sm((a-.5)/.4)*0,d.y+.42+.05*Math.sin(d.x*9)),side=Math.min(.43-d.z,d.y+.16+(.43-d.z)*.5,a-.5),e=Math.max(Math.min(back,1),side);return mix(.94,1.045+w,sm(e/.09+.5))},72,56);
 G.beret=(()=>{const g=lathe(smooth([[.001,-.02],[.30,-.02],[.325,-.005],[.335,.03],[.40,.045],[.465,.085],[.485,.13],[.465,.175],[.40,.215],[.29,.245],[.16,.262],[.05,.268],[.001,.269]],30),48),p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),a=Math.atan2(z,x),r=Math.hypot(x,z),q=sm((r-.3)/.18);p.setXYZ(i,x*(1+.03*Math.sin(a*3+1)*q),y-.045*q*Math.max(0,-x/.48)+.012*Math.sin(a*5)*q,z*(1+.02*Math.sin(a*4)*q))}g.computeVertexNormals();seam(g,31);g.rotateY(PI);const st=worm([[0,.25,0],[-.005,.30,0],[-.03,.345,.01]],u=>.022-.004*u,{n:6,k:8});return fuse([g,st])})();
 G.nose=(()=>{const g=sph(1,20,16);return fuse([{g,m:M4(0,0,0,.1,.092,.095)},{g:sph(1,12,10),m:M4(.066,-.028,-.012,.045,.04,.045)},{g:sph(1,12,10),m:M4(-.066,-.028,-.012,.045,.04,.045)}])})();
 G.ear=fuse([{g:sph(1,16,12),m:M4(0,0,0,.05,.085,.06)},{g:new T.TorusGeometry(.052,.02,8,16),m:M4(.02,.004,.012,1,1.3,1,0,.9,0)}]);
 G.brow=worm([[-.105,-.022,.0],[-.05,.012,.012],[.02,.022,.012],[.09,-.006,-.004],[.125,-.03,-.02]],u=>.006+.034*Math.pow(Math.sin(cl(u*.92+.06)*PI),.6),{n:20,k:14,groove:.3,gn:7,flat:.75});
 G.must=worm([[.0,.01,.0],[.06,.012,.022],[.13,-.022,.014],[.195,-.056,-.03],[.245,-.045,-.075],[.272,-.008,-.1]],u=>.004+.062*Math.pow(Math.sin(cl(Math.pow(u,.72)*.97+.03)*PI),.75),{n:26,k:18,groove:.24,gn:9,flat:.72});
 G.eye=sph(1,22,16);G.pup=sph(1,18,12);
 G.lid=new T.SphereGeometry(1,24,18,-PI*1.15,PI*1.15).rotateZ(-H2);/* 眼皮：两端固定在眼角，绕横轴盖下来 */G.bag=new T.TorusGeometry(1,.11,8,18,PI*.8);
 G.mouth=sph(1,22,16);G.line=worm([[-.07,.006,-.012],[0,-.004,0],[.07,.006,-.012]],u=>.0105*Math.sin(cl(u*.9+.05)*PI),{n:10,k:8});
 const F=(x,y,r,l,a,z=0)=>({g:cap(r,l,5,9),m:M4(x,y,z,1,1,1,0,0,a)});
 G.open=fuse([{g:sph(1,16,12),m:M4(0,.055,0,.078,.085,.046)},F(-.05,.155,.027,.055,.2),F(0,.172,.028,.065,0),F(.05,.158,.027,.055,-.2),F(.092,.075,.027,.05,-1.0,.014)]);
 G.fist=fuse([{g:sph(1,16,12),m:M4(0,.062,0,.08,.075,.064)},...[-.05,0,.05].map(x=>({g:sph(1,10,8),m:M4(x,.098,.03,.031,.04,.036)})),F(.062,.06,.025,.045,.9,.046)]);
 G.shoe=(()=>{const g=sph(1,24,16),p=g.attributes.position;for(let i=0;i<p.count;i++){let x=p.getX(i),y=p.getY(i),z=p.getZ(i);const f=(z+1)/2;x*=mix(.068,.096,sm(f*1.25));const top=mix(.135,.088,sm(f*1.15));y=y>0?y*top:y*.045;p.setXYZ(i,x,y+.045,z*.168+.055)}g.computeVertexNormals();return fuse([{g,c:0xd4281f},{g:(()=>{const q=sph(1,24,8),a=q.attributes.position;for(let i=0;i<a.count;i++){const z=a.getZ(i);a.setXYZ(i,a.getX(i)*mix(.078,.106,sm((z+1)/2*1.25)),cl(a.getY(i)*.2,-.024,.02)+.024,z*.18+.055)}q.computeVertexNormals();return q})(),c:0xf4ece0},{g:new T.TorusGeometry(.056,.014,8,18),m:M4(0,.12,-.025,1,1.1,1,H2-.12),c:0xf4ece0},...[0,1,2].map(i=>({g:cap(.0095,.055,3,6),m:M4(0,.128-i*.014,.055+i*.034,1,1,1,0,0,H2),c:0xf4ece0}))])})();
 G.shirt=torso(.10,1.0,.006,18,1);G.pants=torso(-.16,.2,-.004,10);{const p=G.pants.attributes.position;for(let i=0;i<p.count;i++){const y=p.getY(i);if(y<.34){const k=cl((.34-y)/.1);p.setX(i,p.getX(i)*(1-.12*k*k));p.setZ(i,p.getZ(i)*(1-.22*k*k))}}G.pants.computeVertexNormals()}
 G.belt=torso(.085,.155,.016,4);G.buckle=fuse([{g:new T.TorusGeometry(.036,.0105,8,4),m:M4(0,0,0,1.15,.95,1,0,0,PI/4)},{g:cap(.007,.04,3,6),m:M4(0,0,.004,1,1,1,0,0,H2)}]);
 G.neck=cyl(.118,.135,.16,24);G.collar=new T.TorusGeometry(.135,.03,10,28);
 G.mask=headGeo(1,d=>{const a=Math.abs(d.x),y=d.y-.135,h=.25-.11*sm((a-.62)/.35)-.05*Math.exp(-(a*a)/.012);return mix(.955,1.032,sm((h-Math.abs(y))/.07+.5))},72,56);
 return G}
const C={skin:0xe2a27a,skin2:0xd98d68,hair:0x3b2316,red:0xd1261d,green:0x2f8f4b,khaki:0xb99260,leather:0x5a3520,gold:0xe7b548};
export class Gary{
 constructor(scene,o={}){const g=geos(),t=this;t.P={...BASE};t.thief=!!o.thief;t.S={};
  const sk=t.skin=mat(C.skin,{r:.62,rim:1,env:.5}),sk2=t.skin2=mat(C.skin2,{r:.55,rim:1,env:.5}),hair=mat(C.hair,{r:.72,rim:.7}),red=mat(C.red,{r:.92,bump:noise.felt(),bs:1.6,rim:1}),
   stripe=o.thief?tex(8,256,(q,w,h)=>{for(let i=0;i<8;i++){q.fillStyle=i%2?'#23242e':'#efe9dc';q.fillRect(0,i*32,w,32)}}):null,
   shirt=o.thief?mat(0xffffff,{r:.9,map:stripe,bump:null,rim:.9}):mat(C.green,{r:.9,bump:noise.weave(),bs:.8,rim:.9}),cuffC=o.thief?0x23242e:0x25763c,pants=mat(o.thief?0x3a3d4c:C.khaki,{r:.9,bump:noise.weave(),bs:.6,rim:.7}),
   sl=o.thief?(()=>{const m=shirt.clone();m.map=tex(8,128,(q,w,h)=>{for(let i=0;i<4;i++){q.fillStyle=i%2?'#23242e':'#efe9dc';q.fillRect(0,i*32,w,32)}},1,2.6);m.onBeforeCompile=shirt.onBeforeCompile;m.customProgramCacheKey=shirt.customProgramCacheKey;return m})():shirt,
   white=t.white=mat(0xfffdf6,{r:.22,env:.9}),black=mat(0x17110f,{r:.18,env:1}),dark=mat(0x3d0f10,{r:.7}),tongue=mat(0xd9655f,{r:.5}),shoeM=mat(0xffffff,{r:.48,vc:true,rim:.5});
  const me=(geo,m,p,s=1)=>{const a=new T.Mesh(geo,m);a.castShadow=!!s;a.receiveShadow=true;p.add(a);return a},gr=p=>{const a=new T.Group();p.add(a);return a};t.me=me;
  t.root=gr(scene);t.sq=gr(t.root);t.piv=gr(t.sq);t.yaw=gr(t.piv);t.low=gr(t.yaw);/* 脚在 low，身体在 up */t.up=gr(t.low);
  t.bodyG=gr(t.up);t.shirtM=me(g.shirt,shirt,t.bodyG);t.pantsM=me(g.pants,pants,t.bodyG);me(g.belt,mat(C.leather,{r:.5}),t.bodyG);const bk=me(g.buckle,mat(C.gold,{r:.3,m:.8,env:1.2}),t.bodyG,0);bk.position.set(0,.412,.335);bk.rotation.x=-.05;
  t.neck=gr(t.up);const nk=me(g.neck,sk,t.neck);nk.position.set(0,.93,0);const col=me(g.collar,o.thief?mat(0x23242e,{r:.9,rim:.8}):mat(0x267a3e,{r:.9,rim:.8}),t.bodyG);col.position.set(0,.915,.004);col.rotation.x=H2-.1;
  t.head=gr(t.up);t.hs=gr(t.head);/* 头缩放 */me(g.head,sk,t.hs);me(g.hair,hair,t.hs);
  for(const s of[1,-1]){const e=me(g.ear,sk2,t.hs);headPt(s*.97,-.02,-.08,1.0,e.position);e.rotation.y=s>0?0:PI}
  t.nose=me(g.nose,sk2,t.hs);t.nose.position.copy(headPt(0,-.1,1,1.08));
  t.eyes=[1,-1].map(s=>{const q=gr(t.hs);q.position.copy(headPt(s*.315,.155,.93,.93));q.rotation.y=s*.2;q.rotation.x=-.06;const b=gr(q);me(g.eye,white,b,0).scale.set(.108,.125,.082);const p=me(g.pup,black,b,0),hl=me(g.pup,t.hlM||(t.hlM=new T.MeshBasicMaterial({color:0xffffff})),b,0),lg=gr(b),l=me(g.lid,sk,lg,0);lg.scale.set(.1145,.1315,.089);const bg=me(g.bag,sk2,b,0);bg.scale.set(.098,.082,.05);bg.rotation.z=PI+ (PI-PI*.8)/2;bg.position.set(0,-.052,.046);return{s,q,b,p,hl,l,bg}});
  t.brows=[1,-1].map(s=>{const q=gr(t.hs),b=me(g.brow,hair,q,0);if(s<0)b.scale.x=-1,b.material=t.hairF||(t.hairF=Object.assign(hair.clone(),{side:T.DoubleSide}));q.userData.s=s;return q});
  t.must=[1,-1].map(s=>{const q=gr(t.hs),b=me(g.must,hair,q);q.position.copy(headPt(0,-.34,1,1.045));q.position.x=s*.006;if(s<0){b.scale.x=-1;b.material=t.hairF}return q});
  t.mo=gr(t.hs);t.mo.position.copy(headPt(0,-.56,.83,1));t.mo.rotation.x=.42;t.moIn=me(g.mouth,dark,t.mo,0);t.tg=me(g.mouth,tongue,t.mo,0);t.th=me(g.mouth,white,t.mo,0);t.ln=me(g.line,dark,t.mo,0);
  t.cheek=[1,-1].map(s=>{const m=me(sph(1,16,12),sk,t.hs,0);m.position.copy(headPt(s*.62,-.34,.72,.9));return m});
  if(o.thief){t.mask=me(g.mask,mat(0x1d1d26,{r:.85,rim:.9,side:T.DoubleSide}),t.hs,0);const kn=gr(t.hs);kn.position.copy(headPt(0,.1,-1,1.04));for(const s of[1,-1]){const r=me(worm([[0,0,0],[s*.06,-.03,-.05],[s*.09,-.12,-.07]],u=>.03*(1-u*.3),{n:8,k:8,flat:.5}),t.mask.material,kn,0)}}
  t.hat=gr(t.hs);t.beret=me(g.beret,red,t.hat);t.hat.position.set(0,.235,-.02);t.hat0=.235;t.hat.rotation.set(-.07,0,-.1);
  /* 手脚 */
  const arm=[[0,.088,0],[.1,.096,0],[.25,.092,0],[.4,.087,0],[.52,.085,0],[.575,.087,0],[.6,.083,0],[.6,.056,0],[.605,.054,1],[.7,.053,1],[.8,.05,1],[.9,.047,1],[1,.05,1]],leg=[[0,.135,0],[.18,.13,0],[.36,.12,0],[.55,.108,0],[.75,.1,0],[.9,.102,0],[.97,.104,0],[1,.09,0],[1,.04,0]];
  t.arms=[1,-1].map(s=>{const h=new Hose(arm,[sl,sk]);t.up.add(h.m);const q=gr(t.up),a=me(g.open,sk,q),b=me(g.fist,sk,q);if(s<0){a.scale.x=b.scale.x=-1;a.material=b.material=t.skF||(t.skF=sk.clone(),t.skF.side=T.DoubleSide,t.skF.onBeforeCompile=sk.onBeforeCompile,t.skF.customProgramCacheKey=sk.customProgramCacheKey,t.skF)}return{s,h,q,a,b,hold:gr(q)}});
  t.legs=[1,-1].map(s=>{const h=new Hose(leg,[pants]);t.low.add(h.m);const q=gr(t.low);me(g.shoe,shoeM,q);return{s,h,q}});
  t._c0=new T.Color(C.skin);t._c1=new T.Color(C.skin2);t._r=new T.Color(0xe63a1c);t._k=new T.Color(0x2c2523);t.apply()}
 /* 惯性：胡子、帽子、肚子跟着身体晃 */
 second(dt){const P=this.P,S=this.S;if(!S.i){S.i=1;S.mr=S.tr=S.tp=S.bz=0;S.x=P.x;S.y=P.y;S.vx=S.vy=0}const vx=(P.x-S.x)/dt,vy=(P.y-S.y)/dt,axx=cl((vx-S.vx)/dt,-60,60),ay=cl((vy-S.vy)/dt,-90,90);S.x=P.x;S.y=P.y;S.vx=ap(S.vx,vx,30,dt);S.vy=ap(S.vy,vy,30,dt);
  const f=Math.sin(P.yaw)||.001,st=S.hipv==null?0:((P.hip-S.hipv)/dt-(S.hv||0))/dt;S.hv=S.hipv==null?0:(P.hip-S.hipv)/dt;S.hipv=P.hip;const dn=cl(ay*.012+st*.006,-1,1);
  spr(S,'mr',cl(-dn*.9,-.9,.9),17,.22,dt);spr(S,'tr',cl(-axx*.006-vx*.02,-.35,.35),11,.3,dt);spr(S,'tp',cl(dn*.5,-.4,.4),13,.25,dt);spr(S,'bz',cl(-dn*.5,-.25,.25),15,.2,dt);
  P.mR=P.mL=S.mr;P.tR=S.tr*Math.cos(P.yaw);P.tP=S.tp+S.tr*f;P.bz2=S.bz}
 apply(){const t=this,P=t.P;for(const k of['mr','tr','tp','bz'])if(t.S[k]==null)t.S[k]=0;
  t.root.visible=P.vis>.5;t.root.position.set(P.x,P.y,P.z);t.sq.scale.set(P.sx,P.sy,P.sz);const c=.72;t.piv.position.y=c;t.piv.rotation.set(0,0,P.roll);t.yaw.rotation.set(P.pit,P.yaw,0,'YXZ');t.low.position.y=-c;
  t.up.position.set(P.side,P.hip,0);t.up.rotation.set(0,0,0);t.up.position.y+=.36;t.up.rotation.set(P.lean,P.twist,-P.side*.6,'YXZ');/* 以胯为轴弯腰 */for(const a of t.up.children)if(a===t.bodyG||a===t.neck)a.position.y=-.36;
  const b=P.bz2;t.bodyG.scale.set(1-b*.12,1+b*.1,1-b*.16);t.bodyG.position.y=-.36-b*.03;
  t.head.position.set(0,.86+P.hu,.02);t.head.rotation.set(P.hp,P.hy,P.hr,'YXZ');t.hs.position.set(0,0,0);t.neck.scale.set(1,1+P.hu*3.2,1);t.neck.position.y=-.36-P.hu*3.2*.85;
  /* 脸 */const ew=P.eye;for(const e of t.eyes){const s=e.s;e.b.scale.set(mix(1,ew,.75),ew,mix(1,ew,.5));const x=cl(P.px*.55-e.q.rotation.y*.35,-.75,.75),y=cl(P.py*.55,-.7,.7),z=Math.sqrt(Math.max(.1,1-x*x-y*y)),r=.05*P.ps;e.p.position.set(x*.108*.95,y*.125*.95,z*.082*.95);e.p.scale.set(r,r*1.12,.0085);e.p.lookAt(e.b.localToWorld(v1.set(x*.5,y*.5,1)));e.hl.position.set(x*.104+.016,y*.12+.02,z*.082+.003);e.hl.scale.set(.0125*P.ps**.5,.0125*P.ps**.5,.004);
    const l=cl(P.lid+P.bs*s*.12,-.1,1.02);e.l.rotation.x=mix(.32,3.05,Math.pow(Math.max(0,l),1.25));e.l.parent.rotation.z=-s*P.ba*.28;}
  for(const q of t.brows){const s=q.userData.s,y=.50+P.bh*.16+P.bs*s*.08;headPt(s*.33,y,.9-Math.max(0,P.bh)*.12,1.055,q.position);q.rotation.set(-.35,s*.3,s*(P.ba*.62-.02),'YXZ')}
  t.must.forEach((q,i)=>{const s=i?-1:1;q.rotation.set(0,-s*.1,s*(-.08+P.mu*.55+(s>0?P.mL:P.mR)),'YXZ');q.scale.setScalar(1+P.puff*.05)});
  const mo=Math.max(0,P.mo),w=.082*P.mw;t.moIn.visible=mo>.03;t.ln.visible=mo<=.06;t.moIn.scale.set(w*(1+mo*.1),.008+mo*.105,.035+mo*.012);t.moIn.position.y=-mo*.055;t.tg.visible=mo>.2;t.tg.scale.set(w*.62,mo*.05,.03);t.tg.position.set(0,-mo*.115,.014+mo*.006);t.th.visible=P.tooth>.1&&mo>.08;t.th.scale.set(w*.8,.02+.012*P.tooth,.02);t.th.position.set(0,-mo*.055+mo*.082,.02+mo*.008);t.ln.scale.set(P.mw*(1+P.ms*.3),1+P.ms*.9,1);t.ln.rotation.z=P.bs*.1;
  t.cheek.forEach(m=>{const k=.05+P.puff*.075+P.ms*.012;m.scale.set(k*1.15,k,k*.9);m.visible=P.puff>.05||P.ms>.2});
  t.hat.position.y=t.hat0+P.hat;t.hat.rotation.set(-.07+P.tP*.7,0,-.1-P.tR+P.hatR);
  const r=cl(P.red),k=cl(P.black);t.skin.color.copy(t._c0).lerp(t._r,r*.72).lerp(t._k,k*.85);t.skin2.color.copy(t._c1).lerp(t._r,r*.85).lerp(t._k,k*.85);if(t.skF)t.skF.color.copy(t._c0).lerp(t._k,k*.5);t.skin.emissive.setRGB(r*.16,0,0);
  /* 手：肩膀到手，手肘往外往后弯 */
  for(const A of t.arms){const s=A.s,L=s>0?'a':'b',sh=v1.set(s*.205,.475,0).clone(),h=v2.set(s*P[L+'x'],P[L+'y']-.36+.36*0,P[L+'z']).clone();
   out(h,0,.06,.05,.345,.40,.37);out(h,0,.88+P.hu,.02,.43,.42,.42);const d=h.distanceTo(sh),len=Math.max(.56,d*1.01),bend=Math.sqrt(Math.max(0,len*len-d*d))*.62,c=sh.clone().add(h).multiplyScalar(.5);v3.subVectors(h,sh).normalize();v4.set(s*.85,-.35,-.75);v4.addScaledVector(v3,-v4.dot(v3));if(v4.lengthSq()<1e-4)v4.set(0,-1,0);v4.normalize();c.addScaledVector(v4,bend);out(c,0,.06,.05,.33,.38,.36);A.h.set(sh,c,h);A.q.position.copy(h);A.q.position.addScaledVector(A.h.end,-.03);
   q1.setFromUnitVectors(UP,A.h.end);A.q.quaternion.copy(q1);const op=P[L+'o'];A.a.visible=op>.5;A.b.visible=op<=.5;A.a.rotation.y=A.b.rotation.y=(P[L+'r']||0)+(s>0?-.5:.5)}
  for(const B of t.legs){const s=B.s,K=s>0?'f':'g',q=B.q,hipY=.36+P.hip*1,a=v1.set(s*.125+P.side,hipY+.01,0).clone();q.position.set(s*P[K+'x'],P[K+'y'],P[K+'z']);q.rotation.set(-P[K+'p'],s*P.ft,0,'YXZ');const k=v2.set(0,.125,-.022).applyQuaternion(q.quaternion).add(q.position).clone(),d=a.distanceTo(k),len=Math.max(.27,d*1.005),bend=Math.sqrt(Math.max(0,len*len-d*d))*.75,c=a.clone().add(k).multiplyScalar(.5);v3.subVectors(k,a).normalize();v4.set(s*.35,0,1);v4.addScaledVector(v3,-v4.dot(v3)).normalize();c.addScaledVector(v4,bend);B.h.set(a,c,k)}}
 /* 头顶的世界坐标（放橘子） */
 top(o){this.root.updateWorldMatrix(true,true);return this.hat.localToWorld(o.set(0,.262,0))}
 face(x,y,z,o){return this.hs.localToWorld(o.set(x,y,z))}
}
function out(p,cx,cy,cz,rx,ry,rz){const x=(p.x-cx)/rx,y=(p.y-cy)/ry,z=(p.z-cz)/rz,d=Math.sqrt(x*x+y*y+z*z);if(d<1&&d>1e-4){p.x=cx+x/d*rx;p.y=cy+y/d*ry;p.z=cz+z/d*rz}}
