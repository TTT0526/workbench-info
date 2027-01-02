/* ---------- Q 版 Gary ----------
   整个人由一组数字（P）决定：位置、歪多少、手脚在哪、眉毛多高……
   动作只改数字，画面只读数字，所以回放只要把数字存起来再放一次。
   长相就是游戏里的正版 Gary：头、鼻子、眼睛、眉毛、嘴、红帽、衣服、裤子、鞋都取自 app-src/glb/gary.glb
   （零件在 garyparts.js），只把身体和腿缩短成 Q 版比例。他是光头，帽子掉了就是光的。
   手脚是会弯的软管，没有关节接缝；手会被推到肚子和头外面，不会穿模。
   坐标：脸朝 +z，yaw=0 面向镜头，yaw=+90° 朝右。 */
import * as T from 'three';
import RAW from './garyparts.js';
import HAND from './garyhand.js';
import PANTS from './garypants.js';
import {smooth,PI,H2,cl,mix,sm,ap,spr,sg,mat,noise,tex,fuse,M4,sph,cyl,cap,lathe,worm} from './kit.js';
export const BASE={ar:0,br:0,aw:0,bw:0,/* 手腕：转、弯 */x:0,y:0,z:0,yaw:0,roll:0,pit:0,sx:1,sy:1,sz:1,hip:0,lean:0,twist:0,side:0,
 hp:0,hy:0,hr:0,hu:0,                                  // 头：低抬、左右、歪、伸脖子
 ax:.40,ay:.50,az:.06,bx:.40,by:.50,bz:.06,ao:1,bo:1,  // 左手 a(+x) 右手 b(-x)，ao/bo 手张开
 fx:.13,fy:0,fz:.03,fp:0,gx:.13,gy:0,gz:.03,gp:0,ft:.3, // 左脚 f 右脚 g，fp 脚尖抬，ft 外八
 bh:0,ba:.25,bs:0,lid:.3,eye:1,px:0,py:0,ps:1,         // 眉高、眉怒、一高一低、眼皮、眼大、眼珠
 mo:0,mw:1,ms:0,tooth:0,mu:0,puff:0,red:0,black:0,wet:0, // 嘴开、嘴宽、笑、露牙、胡子翘、鼓脸、脸红、熏黑
 hat:0,hatR:0,hv:1,vis:1,
 mR:0,mL:0,tR:0,tP:0,bz2:0};                            // 惯性：胡子、帽子、肚子（程序自己算）
export const KEYS=Object.keys(BASE);
const mB=new T.Matrix4(),FZ=new T.Vector3(0,0,1),V=()=>new T.Vector3(),v1=V(),v2=V(),v3=V(),v4=V(),q1=new T.Quaternion(),UP=new T.Vector3(0,1,0);
const g2=(d,x,y,z,w)=>{const a=(d.x-x)**2+(d.y-y)**2+(d.z-z)**2;return Math.exp(-a/(w*w))};
/* 正版的头是一颗圆头：半径 .2 x .215 x .2（模型单位），放大 HK 倍 */
export const HK=1.5,LEG=.19;/* HK 头多大；LEG 腿比最早那版长多少 */const HS=[.2*HK,.215*HK,.2*HK];
export function headPt(x,y,z,k=1,o=V()){o.set(x,y,z).normalize();return o.set(o.x*HS[0]*k,o.y*HS[1]*k,o.z*HS[2]*k)}
/* 取正版零件：缩放、平移，顺便给一份贴布料用的坐标 */
const b64=(s,C)=>{const a=atob(s),u=new Uint8Array(a.length);for(let i=0;i<a.length;i++)u[i]=a.charCodeAt(i);return new C(u.buffer)};
function part(k,sx=1,sy=sx,sz=sx,x=0,y=0,z=0,keep){const[m,p,n,ix]=RAW[k],P=b64(p,Int16Array),N=b64(n,Int8Array);let I=b64(ix,Uint16Array);const c=P.length/3,A=new Float32Array(P.length),B=new Float32Array(P.length),U=new Float32Array(c*2);for(let i=0;i<c;i++){const a=P[i*3]/32767*m,b=P[i*3+1]/32767*m,d=P[i*3+2]/32767*m;A[i*3]=a*sx+x;A[i*3+1]=b*sy+y;A[i*3+2]=d*sz+z;v1.set(N[i*3]/sx,N[i*3+1]/sy,N[i*3+2]/sz).normalize();B[i*3]=v1.x;B[i*3+1]=v1.y;B[i*3+2]=v1.z;U[i*2]=(A[i*3]+A[i*3+2]*.8)*1.1;U[i*2+1]=A[i*3+1]*1.5}
 if(keep){const o=[];for(let i=0;i<I.length;i+=3)if(keep(P,N,I,i,m))o.push(I[i],I[i+1],I[i+2]);I=new Uint16Array(o)}const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(A,3));g.setAttribute('normal',new T.BufferAttribute(B,3));g.setAttribute('uv',new T.BufferAttribute(U,2));g.setIndex(new T.BufferAttribute(I,1));return g}
/* 软管手脚 */
class Hose{constructor(rings,mats,k=18){/* rings: [t, 半径, 材质号] */this.R=rings;this.k=k;const n=rings.length,P=this.P=new Float32Array(n*(k+1)*3),N=this.N=new Float32Array(n*(k+1)*3),U=new Float32Array(n*(k+1)*2),g=this.g=new T.BufferGeometry(),I=[];let st=0,cur=rings[0][2];for(let i=0;i<n;i++)for(let j=0;j<=k;j++){U[(i*(k+1)+j)*2]=j/k;U[(i*(k+1)+j)*2+1]=rings[i][0]}
  for(let i=0;i<n-1;i++){const m=rings[i+1][2];if(m!==cur){g.addGroup(st,I.length-st,cur);st=I.length;cur=m}for(let j=0;j<k;j++){const A=i*(k+1)+j,B=A+k+1;I.push(A,A+1,B,B,A+1,B+1)}}g.addGroup(st,I.length-st,cur);
  g.setAttribute('position',new T.BufferAttribute(P,3).setUsage(T.DynamicDrawUsage));g.setAttribute('normal',new T.BufferAttribute(N,3).setUsage(T.DynamicDrawUsage));g.setAttribute('uv',new T.BufferAttribute(U,2));g.setIndex(I);this.m=new T.Mesh(g,mats);this.m.frustumCulled=false;this.m.castShadow=true;this.m.receiveShadow=true}
 set(a,c,b){/* 二次曲线 a-c-b */const{R,k,P,N}=this,t=v1,X=v2,Y=v3,ref=v4.set(0,0,1);t.subVectors(b,a).normalize();if(Math.abs(t.z)>.8)ref.set(1,0,0);let o=0;const n=R.length;for(let i=0;i<n;i++){const u=R[i][0],w=1-u,A=w*w,B=2*w*u,C=u*u,x=a.x*A+c.x*B+b.x*C,y=a.y*A+c.y*B+b.y*C,z=a.z*A+c.z*B+b.z*C;t.set((c.x-a.x)*w+(b.x-c.x)*u,(c.y-a.y)*w+(b.y-c.y)*u,(c.z-a.z)*w+(b.z-c.z)*u);if(t.lengthSq()<1e-8)t.subVectors(b,a);t.normalize();X.copy(ref).addScaledVector(t,-ref.dot(t)).normalize();Y.crossVectors(t,X);ref.copy(X);/* 参考方向一路带着走，不会扭 */
   const r=R[i][1],sl=i<n-1&&i>0?(R[i+1][1]-R[i-1][1])/(Math.max(.03,(R[i+1][0]-R[i-1][0]))*.5):0;for(let j=0;j<=k;j++){const h=j/k*PI*2,cs=Math.cos(h),sn=Math.sin(h),nx=X.x*cs+Y.x*sn,ny=X.y*cs+Y.y*sn,nz=X.z*cs+Y.z*sn;P[o]=x+nx*r;P[o+1]=y+ny*r;P[o+2]=z+nz*r;const s=cl(-sl,-1,1)*.6;N[o]=nx+t.x*s;N[o+1]=ny+t.y*s;N[o+2]=nz+t.z*s;o+=3}}
  this.end=this.end||V();this.end.subVectors(b,c);if(this.end.lengthSq()<1e-6)this.end.subVectors(b,a);this.end.normalize();this.g.attributes.position.needsUpdate=true;this.g.attributes.normal.needsUpdate=true}}
export const parts=()=>geos();
const G={};function geos(){if(G.ok)return G;G.ok=1;const K=HK;
 G.head=part('skull',K);G.nose=part('nose',K);G.brow=part('brow',K*1.08,K*1.15,K*1.1);G.eye=part('ew',K);G.pup=part('pupil',K);G.lip=part('mouth',K*1.1,K*.2,K*.9);
 /* 红帽：底面挖空，里面是深色的，飞起来看得到帽子里面 */const CY=.13;G.capY=CY*K;G.beret=part('dome',K*.965,K*.76,K*.95,0,-CY*K*.965+.0265*K,0,(P,N,I,i,m)=>{let r=0,y=0;for(let k=0;k<3;k++){const a=I[i+k]*3;r=Math.max(r,Math.hypot(P[a],P[a+2])*m/32767);y+=N[a+1]/381}return!(r<.137&&y<-.3)});
 {/* 帽口：把洞的边修成一个平整的圈 */const g=G.beret,p=g.attributes.position,ix=g.index.array,ky=(x,y,z)=>x.toFixed(4)+y.toFixed(4)+z.toFixed(4),id=[],mp=new Map(),ed=new Map();for(let i=0;i<p.count;i++){const q=ky(p.getX(i),p.getY(i),p.getZ(i));if(!mp.has(q))mp.set(q,mp.size);id.push(mp.get(q))}for(let i=0;i<ix.length;i+=3)for(const[a,b]of[[0,1],[1,2],[2,0]]){const x=id[ix[i+a]],y=id[ix[i+b]],q=x<y?x+'_'+y:y+'_'+x;ed.set(q,(ed.get(q)||0)+1)}const bd=new Set();for(const[q,c]of ed)if(c===1)for(const x of q.split('_'))bd.add(+x);let n=0,ys=0,zz=0,yz=0,zs=0;for(let i=0;i<p.count;i++)if(bd.has(id[i])){n++;ys+=p.getY(i);zs+=p.getZ(i);zz+=p.getZ(i)**2;yz+=p.getY(i)*p.getZ(i)}const k=(yz-ys*zs/n)/(zz-zs*zs/n),c0=(ys-k*zs)/n-.004,R0=.142*K;for(let i=0;i<p.count;i++)if(bd.has(id[i])){const x=p.getX(i),z=p.getZ(i),r=Math.hypot(x,z)||1;p.setXYZ(i,x/r*R0,c0+k*z/r*R0,z/r*R0)}const tl=-Math.atan(k);G.capRim=new T.TorusGeometry(R0,.011*K,10,44);G.capRim.applyMatrix4(M4(0,c0,0,1,1,1,H2+tl,0,0));G.capIn=new T.SphereGeometry(1,32,12,0,PI*2,0,H2);G.capIn.applyMatrix4(M4(0,c0,0,R0,.1*K,R0,tl,0,0))}
 /* 胡子：左右各一撮，长短粗细照原模型，加上一绺一绺的毛 */G.must=worm([[-.004*K,0,0],[.03*K,.0,.001*K],[.06*K,-.001*K,-.004*K],[.09*K,-.003*K,-.014*K],[.118*K,-.004*K,-.03*K]],u=>.003+.0275*K*Math.pow(Math.sin(cl(u*.96+.02)*PI),.62),{n:28,k:22,groove:.15,gn:7,flat:1});
 G.ball=sph(1,22,16);G.lid=new T.SphereGeometry(1,28,18,-PI*1.15,PI*1.15).rotateZ(-H2);/* 眼皮：两端固定在眼角，绕横轴盖下来 */
 const skinG=({m,p,n,i,bi,bw,c})=>{const P=b64(p,Int16Array),N=b64(n,Int8Array),k=P.length/3,A=new Float32Array(P.length),B=new Float32Array(P.length),C=new Float32Array(P.length),q=c?b64(c,Uint8Array):null;for(let j=0;j<P.length;j++){A[j]=P[j]/32767*m;B[j]=N[j]/127}for(let j=0;j<k;j++)for(let h=0;h<3;h++)C[j*3+h]=q&&q[j]?[1.14,1.24,1.34][h]:1;const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(A,3));g.setAttribute('normal',new T.BufferAttribute(B,3));g.setAttribute('color',new T.BufferAttribute(C,3));const U=new Float32Array(k*2);for(let j=0;j<k;j++){U[j*2]=(A[j*3]+A[j*3+2]*.8)*1.1;U[j*2+1]=A[j*3+1]*1.5}g.setAttribute('uv',new T.BufferAttribute(U,2));g.setAttribute('skinIndex',new T.BufferAttribute(b64(bi,Uint8Array),4));g.setAttribute('skinWeight',new T.BufferAttribute(b64(bw,Uint8Array),4,true));g.setIndex(new T.BufferAttribute(b64(i,Uint16Array),1));return g};G.hand=skinG(HAND);{/* 手腕那一圈跟着前臂走，手弯下去时不会翘出来 */const p=G.hand.attributes.position,I=G.hand.attributes.skinIndex.array,W=G.hand.attributes.skinWeight.array;for(let j=0;j<p.count;j++){const w=sm((p.getY(j)+.006)/.034);if(w<=0)continue;let m=0;for(let h=0;h<4;h++){W[j*4+h]=Math.round(W[j*4+h]*(1-w));if(W[j*4+h]<W[j*4+m])m=h}I[j*4+m]=16;let t=0;for(let h=0;h<4;h++)if(h!==m)t+=W[j*4+h];W[j*4+m]=255-t}}G.pants=skinG(PANTS);
 G.sock=lathe(smooth([[.001,.235],[.045,.228],[.064,.205],[.068,.16],[.066,.10]],14),22);G.shoeA=part('shoe',.5,.5,.5,0,.013,-.012);G.soleA=fuse([{g:part('sole',.5,.5,.5,0,.013,-.012)},{g:sph(1,28,12),m:M4(0,.016,.041,.1,.014,.182)}]);
 G.shirt=part('tee',.52,.42,.5,0,.345,.0);G.neck=part('neck',.56,.5,.56,0,.845,.0);
 G.mask=(()=>{const g=sph(1.0,64,40),p=g.attributes.position,d=V(),o=V();for(let i=0;i<p.count;i++){d.fromBufferAttribute(p,i).normalize();const a=Math.abs(d.x),h=.23-.1*sm((a-.62)/.35);headPt(d.x,d.y,d.z,mix(.96,1.03,sm((h-Math.abs(d.y-.27))/.07+.5)),o);p.setXYZ(i,o.x,o.y,o.z)}g.computeVertexNormals();return g})();
 return G}
/* 弯曲的腿：在曲线 a-c-b 的 u 处放一个坐标架，y 轴朝上、z 轴朝前 */
function curveM(a,c,b,u,m){const w=1-u,A=w*w,B=2*w*u,C=u*u,y=V().set((a.x-c.x)*w+(c.x-b.x)*u,(a.y-c.y)*w+(c.y-b.y)*u,(a.z-c.z)*w+(c.z-b.z)*u).normalize(),x=V().set(1,0,0);x.addScaledVector(y,-x.dot(y)).normalize();const z=V().crossVectors(x,y);return m.makeBasis(x,y,z).setPosition(a.x*A+c.x*B+b.x*C,a.y*A+c.y*B+b.y*C,a.z*A+c.z*B+b.z*C)}
/* 会动的手：每根手指三节，curl 0 张直、1 握拳，spread 张开多少 */
class Hand{constructor(p,m,s){this.g=new T.Group();this.g.scale.set(s*HS_,HS_,HS_);p.add(this.g);const F=HAND.bones,M=F.map(([o,x,y,z])=>new T.Matrix4().makeBasis(new T.Vector3(...x),new T.Vector3(...y),new T.Vector3(...z)).setPosition(...o)),par=i=>i===0?-1:(i-1)%3===0?0:i-1;this.b=M.map(()=>new T.Bone());this.r=[];M.forEach((w,i)=>{const q=par(i),l=q<0?w.clone():M[q].clone().invert().multiply(w),b=this.b[i];l.decompose(b.position,b.quaternion,b.scale);b.scale.set(1,1,1);this.r.push(b.quaternion.clone());(q<0?this.g:this.b[q]).add(b)});const fb=this.fb=new T.Bone();this.g.add(fb);this.s=s;const k=this.m=new T.SkinnedMesh(geos().hand,m);k.frustumCulled=false;k.castShadow=k.receiveShadow=true;this.g.add(k);k.bind(new T.Skeleton([...this.b,fb],[...M.map(w=>w.clone().invert()),new T.Matrix4()]),new T.Matrix4());/* 握东西的地方：手心里，y 轴顺着握柄（从小指到食指） */this.grip=new T.Group();this.grip.position.set(-.034,-.082,-.002);this.grip.rotation.x=H2;this.b[0].add(this.grip);this.c=this.sp=-9}
 pose(c,sp){if(Math.abs(c-this.c)<.004&&Math.abs(sp-this.sp)<.004)return;this.c=c;this.sp=sp;const z=new T.Vector3(0,0,1),x=new T.Vector3(1,0,0),y=new T.Vector3(0,1,0);for(let f=0;f<4;f++){const rest=cl(1-c*1.6)*[.0,.05,.11,.18][f],a=[c*1.38+rest,c*1.62+rest*.8,c*.95+rest*.5],s=[.11,.03,-.04,-.13][f]*(sp-.75)*(1-cl(c*1.3)*.5);for(let j=0;j<3;j++){const b=this.b[1+f*3+j];b.quaternion.copy(this.r[1+f*3+j]);if(j===0)b.quaternion.multiply(q1.setFromAxisAngle(x,-s));b.quaternion.multiply(q1.setFromAxisAngle(z,-a[j]))}}
  const t=cl(c);for(let j=0;j<3;j++){const b=this.b[13+j];b.quaternion.copy(this.r[13+j]);if(j===0)b.quaternion.multiply(q1.setFromAxisAngle(x,mix(sp>1?-.25*(sp-1):.1,.25,t))).multiply(q1.setFromAxisAngle(y,-.55*t));b.quaternion.multiply(q1.setFromAxisAngle(z,-[.28,.55,.75][j]*t-(1-t)*[.05,.1,.12][j]))}}}
const HS_=1.36;
/* 颜色也照原模型 */
const L=(r,g,b)=>new T.Color().setRGB(r,g,b),C={skin:L(.70,.325,.175),hair:L(.126,.059,.027),red:L(.706,.035,.041),green:L(.0127,.28,.0915),khaki:L(.459,.293,.1275),shoe:L(.599,.0143,.0316),sole:L(.891,.883,.836),mouth:L(.176,.014,.025),black:L(.02,.02,.03)};
export class Gary{
 constructor(scene,o={}){const g=geos(),t=this;t.P={...BASE};t.bones={arms:[],legs:[]};t.thief=!!o.thief;t.S={};
  const sk=t.skin=mat(C.skin,{r:.52,rim:.45,env:.5}),sk2=t.skin2=sk,hair=mat(C.hair,{r:.72,rim:.6}),red=mat(C.red,{r:.92,bump:noise.felt(),bs:1.6,rim:1}),
   stripe=o.thief?tex(8,256,(q,w,h)=>{for(let i=0;i<8;i++){q.fillStyle=i%2?'#23242e':'#efe9dc';q.fillRect(0,i*32,w,32)}}):null,
   shirt=o.thief?mat(0xffffff,{r:.9,map:stripe,bump:null,rim:.9}):mat(C.green,{r:.9,bump:noise.weave(),bs:.8,rim:.9}),cuffC=o.thief?0x23242e:0x25763c,pants=mat(o.thief?0x3a3d4c:C.khaki,{r:.92,bump:noise.weave(),bs:.6,rim:.12}),
   sl=o.thief?(()=>{const m=shirt.clone();m.map=tex(8,128,(q,w,h)=>{for(let i=0;i<4;i++){q.fillStyle=i%2?'#23242e':'#efe9dc';q.fillRect(0,i*32,w,32)}},1,2.6);m.onBeforeCompile=shirt.onBeforeCompile;m.customProgramCacheKey=shirt.customProgramCacheKey;return m})():shirt,
   white=t.white=mat(0xfffdf6,{r:.22,env:.9}),black=mat(C.black,{r:.18,env:1}),dark=mat(0x3d0810,{r:.7}),lip=mat(C.mouth,{r:.55}),tongue=mat(0xd9655f,{r:.5}),shoeM=mat(C.shoe,{r:.5,rim:.6}),soleM=mat(C.sole,{r:.7});
  const me=(geo,m,p,s=1)=>{const a=new T.Mesh(geo,m);a.castShadow=!!s;a.receiveShadow=true;p.add(a);return a},gr=p=>{const a=new T.Group();p.add(a);return a};t.me=me;
  t.root=gr(scene);t.sq=gr(t.root);t.piv=gr(t.sq);t.yaw=gr(t.piv);t.low=gr(t.yaw);/* 脚在 low，身体在 up */t.up=gr(t.low);
  t.bodyG=gr(t.up);t.shirtM=me(g.shirt,shirt,t.bodyG);
  t.neck=gr(t.up);me(g.neck,sk,t.neck);
  t.head=gr(t.up);t.hs=gr(t.head);/* 头缩放 */me(g.head,sk,t.hs);
  const K=HK;t.nose=me(g.nose,sk,t.hs);t.nose.position.set(0,-.005*K,.2*K);
  t.eyes=[1,-1].map(s=>{const q=gr(t.hs);q.position.set(s*.072*K,.062*K,.168*K);q.rotation.y=s*.16;q.rotation.x=-.1;const b=gr(q);me(g.eye,white,b,0);const p=me(g.pup,black,b,0),hl=me(g.ball,t.hlM||(t.hlM=new T.MeshBasicMaterial({color:0xffffff})),b,0),lg=gr(b),l=me(g.lid,sk,lg,0);lg.scale.set(.051*K,.061*K,.0325*K);return{s,q,b,p,hl,l}});
  t.brows=[1,-1].map(s=>{const q=gr(t.hs);me(g.brow,hair,q,0);q.userData.s=s;return q});
  t.must=[1,-1].map(s=>{const q=gr(t.hs),b=me(g.must,hair,q);q.position.set(0,-.062*K,.197*K);if(s<0){b.scale.x=-1;b.material=t.hairF=Object.assign(hair.clone(),{side:T.DoubleSide})}return q});
  t.mo=gr(t.hs);t.mo.position.set(0,-.108*K,.1675*K);t.mo.rotation.x=.42;t.moIn=me(g.ball,dark,t.mo,0);t.tg=me(g.ball,tongue,t.mo,0);t.th=me(g.ball,white,t.mo,0);t.ln=me(g.lip.clone(),lip,t.mo,0);t.ln0=t.ln.geometry.attributes.position.array.slice();
  t.cheek=[1,-1].map(s=>{const m=me(sph(1,16,12),sk,t.hs,0);m.position.copy(headPt(s*.62,-.34,.72,.9));return m});
  if(o.thief){t.mask=me(g.mask,mat(0x1d1d26,{r:.85,rim:.9,side:T.DoubleSide}),t.hs,0);const kn=gr(t.hs);kn.position.copy(headPt(0,.27,-1,1.03));for(const s of[1,-1]){const r=me(worm([[0,0,0],[s*.06,-.03,-.05],[s*.09,-.12,-.07]],u=>.03*(1-u*.3),{n:8,k:8,flat:.5}),t.mask.material,kn,0)}}
  t.hat=gr(t.hs);t.beret=me(g.beret,red,t.hat);me(g.capIn,mat(0x5a0d10,{r:.95,side:T.BackSide}),t.hat,0);me(g.capRim,mat(0x7c1216,{r:.9,rim:.5}),t.hat);t.hat0=g.capY;t.hat.position.set(0,t.hat0,0);
  /* 手脚 */
  const arm=[[0,.004,0],[.003,.05,0],[.015,.07,0],[.035,.086,0],[.065,.097,0],[.1,.103,0],[.15,.106,0],[.2,.1065,0],[.26,.1055,0],[.32,.104,0],[.38,.102,0],[.43,.101,0],[.47,.1,0],[.485,.094,0],[.485,.07,0],[.487,.071,1],[.54,.071,1],[.6,.07,1],[.66,.069,1],[.72,.068,1],[.74,.0655,1],[.79,.0615,1],[.84,.0565,1],[.88,.0528,1],[.92,.0502,1],[.96,.0475,1],[1,.042,1]];
  const hm=t.handM=mat(C.skin,{r:.52,rim:.45,env:.5,vc:true});t.arms=[1,-1].map(s=>{const h=new Hose(arm,[sl,sk]);t.up.add(h.m);const q=gr(t.up),w=gr(t.up),hd=new Hand(w,hm,s);return{s,h,q,w,hd,grip:hd.grip,hold:gr(q)}});
  /* 裤子是一整块；每条腿沿着弯曲的线放四段骨头 */t.legs=[1,-1].map(s=>{const q=gr(t.low);me(g.shoeA,shoeM,q);me(g.soleA,soleM,q);me(g.sock,soleM,q);return{s,q,b:PANTS.u.map(()=>{const b=new T.Bone();t.low.add(b);return b})}});t.pel=new T.Bone();t.low.add(t.pel);{const[tx,ty,tz]=PANTS.top,[bx,by,bz]=PANTS.bot,inv=[new T.Matrix4()];for(const s of[1,-1]){const A=v1.set(s*tx,ty,tz).clone(),B=v2.set(s*bx,by,bz).clone(),c=A.clone().add(B).multiplyScalar(.5);for(const u of PANTS.u)inv.push(curveM(A,c,B,u,new T.Matrix4()).invert())}t.pelH=.36+LEG;const m=t.pantsM=new T.SkinnedMesh(g.pants,pants);m.frustumCulled=false;m.castShadow=m.receiveShadow=true;t.low.add(m);m.bind(new T.Skeleton([t.pel,...t.legs[0].b,...t.legs[1].b],inv),new T.Matrix4())}
  t._c0=C.skin.clone();t._r=new T.Color(0xe63a1c);t._k=new T.Color(0xa2a3a8);t.apply()}
 /* 惯性：胡子、帽子、肚子跟着身体晃 */
 second(dt){const P=this.P,S=this.S;if(!S.i){S.i=1;S.mr=S.tr=S.tp=S.bz=0;S.x=P.x;S.y=P.y;S.vx=S.vy=0}const vx=(P.x-S.x)/dt,vy=(P.y-S.y)/dt,axx=cl((vx-S.vx)/dt,-60,60),ay=cl((vy-S.vy)/dt,-90,90);S.x=P.x;S.y=P.y;S.vx=ap(S.vx,vx,30,dt);S.vy=ap(S.vy,vy,30,dt);
  const f=Math.sin(P.yaw)||.001,st=S.hipv==null?0:((P.hip-S.hipv)/dt-(S.hv||0))/dt;S.hv=S.hipv==null?0:(P.hip-S.hipv)/dt;S.hipv=P.hip;const dn=cl(ay*.012+st*.006,-1,1);
  spr(S,'mr',cl(-dn*.9,-.9,.9),17,.22,dt);spr(S,'tr',cl(-axx*.006-vx*.02,-.35,.35),11,.3,dt);spr(S,'tp',cl(dn*.5,-.4,.4),13,.25,dt);spr(S,'bz',cl(-dn*.5,-.25,.25),15,.2,dt);
  P.mR=P.mL=S.mr;P.tR=S.tr*Math.cos(P.yaw);P.tP=S.tp+S.tr*f;P.bz2=S.bz}
 apply(){const t=this,P=t.P;for(const k of['mr','tr','tp','bz'])if(t.S[k]==null)t.S[k]=0;
  t.root.visible=P.vis>.5;t.root.position.set(P.x,P.y,P.z);t.sq.scale.set(P.sx,P.sy,P.sz);const c=.72+LEG*.5;t.piv.position.y=c;t.piv.rotation.set(0,0,P.roll);t.yaw.rotation.set(P.pit,P.yaw,0,'YXZ');t.low.position.y=-c;
  t.up.position.set(P.side,P.hip,0);t.up.rotation.set(0,0,0);t.up.position.y+=.36+LEG;t.up.rotation.set(P.lean,P.twist,-P.side*.6,'YXZ');/* 以胯为轴弯腰 */for(const a of t.up.children)if(a===t.bodyG||a===t.neck)a.position.y=-.36;
  const b=P.bz2;t.bodyG.scale.set(1-b*.12,1+b*.1,1-b*.16);t.bodyG.position.y=-.36-b*.03;
  t.head.position.set(0,.80+P.hu,.02);t.head.rotation.set(P.hp,P.hy,P.hr,'YXZ');t.hs.position.set(0,0,0);t.neck.scale.set(1,1+P.hu*3.2,1);t.neck.position.y=-.36-P.hu*3.2*.85;
  /* 脸 */const ew=P.eye,K=HK;for(const e of t.eyes){const s=e.s,l=cl(P.lid+P.bs*s*.12,-.1,1.02),/* 平常眼睛是压扁的（照原模型），睁大才变圆 */sy=mix(1.02,s>0?.68:.64,sm(l/.42))*mix(1,ew,.95);e.b.scale.set(1.06*mix(1,ew,.75),sy,1.06*mix(1,ew,.5));const x=cl(P.px*.5-e.q.rotation.y*.3,-.62,.62),y=cl(P.py*.5,-.6,.6)-.04,z=Math.sqrt(Math.max(.1,1-x*x-y*y)),k=P.ps;e.p.position.set(x*.048*K,y*.058*K,z*.0165*K);e.p.scale.set(k,k*.95,1);e.hl.position.set(x*.048*K+.0075*K*k,y*.058*K+.0095*K*k,z*.0165*K+.0115*K);e.p.visible=e.hl.visible=l<.86;e.hl.scale.set(.006*K*k**.5,.0075*K*k**.5,.003*K);
    e.l.rotation.x=mix(.25,3.05,Math.pow(Math.max(0,l),1.15));e.l.visible=l>.04;e.l.parent.rotation.z=-s*P.ba*.5}
  for(const q of t.brows){const s=q.userData.s,y=.118+P.bh*.04+P.bs*s*.018;const x=.072,zz=.2*Math.sqrt(Math.max(.05,1-(x/.2)**2-(y/.215)**2));q.position.set(s*x*K,y*K,(zz+.009)*K);q.rotation.set(-.5-P.bh*.1,s*.34,s*(P.ba*.75+.08),'YXZ')}
  t.must.forEach((q,i)=>{const s=i?-1:1;q.rotation.set(0,-s*.06,s*(.03+P.mu*.5+(s>0?P.mL:P.mR)),'YXZ');q.scale.setScalar(1+P.puff*.05)});
  const mo=Math.max(0,P.mo),w=.088*P.mw;t.moIn.visible=mo>.03;t.ln.visible=mo<=.06;t.moIn.scale.set(w*(1+mo*.1),.008+mo*.1,.032+mo*.012);t.moIn.position.y=-mo*.05;t.tg.visible=mo>.2;t.tg.scale.set(w*.62,mo*.048,.03);t.tg.position.set(0,-mo*.107,.012+mo*.006);t.th.visible=P.tooth>.1&&mo>.08;t.th.scale.set(w*.8,.02+.012*P.tooth,.02);t.th.position.set(0,-mo*.05+mo*.077,.018+mo*.008);
  {const q=Math.round(P.ms*50);if(q!==t._ms){t._ms=q;const a=t.ln.geometry.attributes.position,o=t.ln0;for(let i=0;i<a.count;i++){const x=o[i*3]/.1;a.setY(i,o[i*3+1]+(x*x-.35)*P.ms*.022)}a.needsUpdate=true}}t.ln.scale.set(P.mw,1,1);t.ln.rotation.z=-.05+P.bs*.1;
  t.cheek.forEach(m=>{const k=.05+P.puff*.075+P.ms*.012;m.scale.set(k*1.15,k,k*.9);m.visible=P.puff>.05||P.ms>.2});
  t.hat.visible=P.hv>.5;t.hat.position.y=t.hat0+P.hat;t.hat.rotation.set(P.tP*.6,0,-P.tR*.9+P.hatR);
  const r=cl(P.red),k=cl(P.black);t.skin.roughness=t.handM.roughness=mix(.52,.12,cl(P.wet));t.shirtM.material.roughness=mix(.9,.32,cl(P.wet));t.pantsM.material.roughness=mix(.92,.36,cl(P.wet));t.skin.color.copy(t._c0).lerp(t._r,r*.72).lerp(t._k,k*.74);t.handM.color.copy(t.skin.color);t.handM.emissive.copy(t.skin.emissive);t.skin.emissive.setRGB(r*.16,0,0);
  /* 手：肩膀到手，手肘往外往后弯 */
  for(const A of t.arms){const s=A.s,L=s>0?'a':'b',sh=v1.set(s*.222,.455,.0).clone(),h=v2.set(s*P[L+'x'],P[L+'y']-.36-.075*sm((P[L+'y']-.95)/.35)-.07*sm((.62-P[L+'y'])/.15),P[L+'z']).clone();
   out(h,0,.06,.05,.345,.40,.37);out(h,0,.80+P.hu,.02,.37,.37,.37);const d=h.distanceTo(sh),len=Math.max(.6,d*1.01),bend=Math.sqrt(Math.max(0,len*len-d*d))*.62,c=sh.clone().add(h).multiplyScalar(.5);v3.subVectors(h,sh).normalize();v4.set(s*.85,-.35,-.75);v4.addScaledVector(v3,-v4.dot(v3));if(v4.lengthSq()<1e-4)v4.set(0,-1,0);v4.normalize();c.addScaledVector(v4,bend);out(c,0,.06,.05,.33,.38,.36);A.h.set(sh,c,h);t.bones.arms[s>0?0:1]=[sh,sh.clone().multiplyScalar(.25).addScaledVector(c,.5).addScaledVector(h,.25),h.clone()];A.q.position.copy(h);A.q.position.addScaledVector(A.h.end,-.03);
   q1.setFromUnitVectors(UP,A.h.end);A.q.quaternion.copy(q1);
   /* 手掌朝向：手背朝外，垂下时手心对着大腿，往前伸时大拇指朝上；ar 让手腕转，aw 让手腕弯 */const Y=v3.copy(A.h.end).negate(),X=v4.set(s,.35,-.2).addScaledVector(Y,-v4.dot(Y)).normalize();if(s<0)X.negate();const Z=V().crossVectors(X,Y);if(A.hz){/* 握着东西：手顺着握柄的方向 *//* 握柄跟前臂同一个方向时，手腕往下弯着提 */Z.copy(A.hz).addScaledVector(Y,-Y.dot(A.hz)).normalize();const w=cl(-Z.y*1.8);if(w>0)Y.addScaledVector(UP,w*1.25).normalize();Z.copy(A.hz).addScaledVector(Y,-Y.dot(A.hz)).normalize();X.crossVectors(Y,Z)}mB.makeBasis(X,Y,Z);A.w.quaternion.setFromRotationMatrix(mB).multiply(q1.setFromAxisAngle(UP,s*P[L+'r'])).multiply(q1.setFromAxisAngle(FZ,-s*P[L+'w']));A.w.position.copy(h);{const a=A.h.end.clone().negate().applyQuaternion(q1.copy(A.w.quaternion).invert());a.x*=s;A.hd.fb.quaternion.setFromUnitVectors(UP,a.normalize())}const op=P[L+'o'];A.hd.pose(cl(1-op)*.86+.14*cl(2-op)*(op>1?1:1)*.9+.06,op>1?1+(op-1)*1.6:1)}
  for(const B of t.legs){const s=B.s,K=s>0?'f':'g',q=B.q,hipY=.36+LEG+P.hip*1,a=v1.set(s*.122+P.side,hipY+.06,.002).clone();q.position.set(s*P[K+'x'],P[K+'y'],P[K+'z']);q.rotation.set(-P[K+'p'],s*P.ft,0,'YXZ');const k=v2.set(0,.14,-.006).applyQuaternion(q.quaternion).add(q.position).clone(),d=a.distanceTo(k),len=Math.max(.272+LEG,d*1.002),bend=Math.sqrt(Math.max(0,len*len-d*d))*.62,c=a.clone().add(k).multiplyScalar(.5);v3.subVectors(k,a).normalize();v4.set(s*.35,0,1);v4.addScaledVector(v3,-v4.dot(v3)).normalize();c.addScaledVector(v4,bend);/* 脚踝那头顺着鞋子的方向出来 */v3.set(0,1,0).applyQuaternion(q.quaternion);c.lerp(v3.multiplyScalar(d*.5).add(k),cl((len-d)*3.2,0,.5));t.bones.legs[s>0?0:1]=[a,a.clone().multiplyScalar(.25).addScaledVector(c,.5).addScaledVector(k,.25),k];B.b.forEach((o,i)=>{curveM(a,c,k,PANTS.u[i],mB);mB.decompose(o.position,o.quaternion,o.scale)})}
  /* 骨盆跟着身体弯一点 */{const e=P.lean*.55,y=t.pelH;t.pel.rotation.set(e,P.twist*.5,-P.side*.6,'YXZ');t.pel.position.set(0,-y,0).applyEuler(t.pel.rotation).add(v1.set(P.side,y+P.hip,0))}}
 /* 头顶的世界坐标（放橘子） */
 top(o){this.root.updateWorldMatrix(true,true);return this.hat.localToWorld(o.set(0,.14*HK,0))}
 face(x,y,z,o){return this.hs.localToWorld(o.set(x,y,z))}
}
function out(p,cx,cy,cz,rx,ry,rz){const x=(p.x-cx)/rx,y=(p.y-cy)/ry,z=(p.z-cz)/rz,d=Math.sqrt(x*x+y*y+z*z);if(d<1&&d>1e-4){p.x=cx+x/d*rx;p.y=cy+y/d*ry;p.z=cz+z/d*rz}}
