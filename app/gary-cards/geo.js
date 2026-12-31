/* ---------- 积木：所有布景、建筑、小动物都用这几块拼，一样东西拼成一个模型，一次画完 ---------- */
import * as T from 'three';
const V=new T.Vector3(),E_=new T.Euler(),Q_=new T.Quaternion();let CG=[],MX=null;const gC={};
export const GL=(c,m=2.4)=>({c,m});
const gB=new T.BoxGeometry(1,1,1),gS=new T.SphereGeometry(1,12,9),gs=new T.SphereGeometry(1,8,6),gt=new T.SphereGeometry(1,6,4),gI=new T.SphereGeometry(1,20,14);
const cylG=(k,n)=>gC[k+'_'+n]||(gC[k+'_'+n]=new T.CylinderGeometry(k,1,1,n));
export const mm=(x,y,z,rx,ry,rz,sx,sy,sz)=>new T.Matrix4().compose(new T.Vector3(x,y,z),Q_.setFromEuler(E_.set(rx||0,ry||0,rz||0)).clone(),new T.Vector3(sx,sy,sz));
export const add=(g,c,m)=>CG.push([g,c,MX?MX.clone().multiply(m):m]);
export const B=(w,h,d,c,x=0,y=0,z=0,rx,ry,rz)=>add(gB,c,mm(x,y,z,rx,ry,rz,w,h,d));
export const O_=(r,c,x=0,y=0,z=0,sx=1,sy=1,sz=1,rx,ry,rz)=>add(gS,c,mm(x,y,z,rx,ry,rz,r*sx,r*sy,r*sz));
export const OO=(r,c,x=0,y=0,z=0,sx=1,sy=1,sz=1,rx,ry,rz)=>add(gI,c,mm(x,y,z,rx,ry,rz,r*sx,r*sy,r*sz));
export const o_=(r,c,x=0,y=0,z=0,sx=1,sy=1,sz=1,rx,ry,rz)=>add(gs,c,mm(x,y,z,rx,ry,rz,r*sx,r*sy,r*sz));
export const t_=(r,c,x=0,y=0,z=0,sx=1,sy=1,sz=1,rx,ry,rz)=>add(gt,c,mm(x,y,z,rx,ry,rz,r*sx,r*sy,r*sz));
/* 圆柱：k 是上面比下面小多少，0 就是圆锥 */
export const C=(k,r,h,c,x=0,y=0,z=0,n=12,rx,ry,rz)=>add(cylG(k,n),c,mm(x,y,z,rx,ry,rz,r,h,r));
export const RING=(R_,r,c,x,y,z,rx,ry,n=20,rz=0,m=6)=>add(gC['t'+R_+'_'+r+'_'+n+'_'+m]||(gC['t'+R_+'_'+r+'_'+n+'_'+m]=new T.TorusGeometry(R_,r,m,n)),c,mm(x,y,z,rx,ry,rz,1,1,1));
/* 圆角方块：看起来软一点，招牌、台子、箱子用 */
export const RB=(w,h,d,c,x=0,y=0,z=0,rx,ry,rz,q=.08)=>{const k='r'+[w,h,d,q].map(v=>Math.round(v*50)).join('_');let g=gC[k];if(!g){const s=new T.Shape(),a=w/2-q,b=h/2-q,r=Math.min(a,b,q*2.2);s.moveTo(-a+r,-b);s.lineTo(a-r,-b);s.quadraticCurveTo(a,-b,a,-b+r);s.lineTo(a,b-r);s.quadraticCurveTo(a,b,a-r,b);s.lineTo(-a+r,b);s.quadraticCurveTo(-a,b,-a,b-r);s.lineTo(-a,-b+r);s.quadraticCurveTo(-a,-b,-a+r,-b);g=new T.ExtrudeGeometry(s,{depth:Math.max(.01,d-q*2),bevelEnabled:true,bevelSize:q,bevelThickness:q,bevelSegments:2,curveSegments:3});g.translate(0,0,-d/2+q);g=idx(g);gC[k]=g}add(g,c,mm(x,y,z,rx,ry,rz,1,1,1))};
const idx=g=>{const n=g.attributes.position.count,a=new Uint16Array(n);for(let i=0;i<n;i++)a[i]=i;g.setIndex(new T.BufferAttribute(a,1));return g};
/* 一整组一起移动、转、放大 */
export const G=(x,y,z,rx,ry,rz,s,f)=>{const o=MX,m=mm(x,y,z,rx,ry,rz,s,s,s);MX=o?o.clone().multiply(m):m;try{f()}finally{MX=o}};
export function geo(f,ao=1){CG=[];f();const p=[],n=[],c=[],ix=[],col=new T.Color(),N=new T.Matrix3();for(const[g,cc,m]of CG){const P=g.attributes.position,A=g.attributes.normal,I=g.index,b=p.length/3;N.getNormalMatrix(m);const h=typeof cc==='object'?cc.c:cc,k=typeof cc==='object'?cc.m:1;col.setHex(h);
  for(let i=0;i<P.count;i++){V.fromBufferAttribute(P,i).applyMatrix4(m);p.push(V.x,V.y,V.z);V.fromBufferAttribute(A,i).applyMatrix3(N).normalize();n.push(V.x,V.y,V.z);c.push(col.r*k,col.g*k,col.b*k)}for(let i=0;i<I.count;i++)ix.push(b+I.getX(i))}
 const o=new T.BufferGeometry();o.setAttribute('position',new T.Float32BufferAttribute(p,3));o.setAttribute('normal',new T.Float32BufferAttribute(n,3));o.setAttribute('color',new T.Float32BufferAttribute(c,3));o.setIndex(ix);o.computeBoundingBox();CG=[];return ao&&T.ao7?T.ao7(o,ao):o}
/* ---------- 常用的小零件 ---------- */
export const LEAFS=[0x5da556,0x79b85a,0x4a9455],PASTEL=[0xffffff,0xffd9a8,0xffc4c4,0xc8e6ff,0xd2f0c0,0xf6e39a],CARC=[0xf0584a,0x4a9fe0,0xffc93a,0xffffff,0x5fc08a,0xff8f3a,0x9a7ae0];
export const eye=(x,y,z,r=.03)=>{o_(r,0x1d1b22,x,y,z);o_(r,0x1d1b22,-x,y,z)};
/* 有神的眼睛：白底、黑眼珠、亮点，凶的时候加眉毛 */
export const eyeW=(x,y,z,r,brow=0,c=0x1d1b22)=>{for(const s of[-1,1]){o_(r,0xffffff,s*x,y,z,1,1.15,.6);t_(r*.58,c,s*x*.94,y-r*.05,z+r*.45,1,1.15,.6);t_(r*.2,GL(0xffffff,1.4),s*x*.94+r*.16,y+r*.3,z+r*.75);if(brow)B(r*1.7,r*.42,r*.4,brow,s*x*1.02,y+r*1.22,z+r*.35,0,0,s*.42)}};
export const orange=(r,x,y,z,lf=1)=>{O_(r,0xff9320,x,y,z,1.03,.95,1.03);if(lf){C(.7,r*.1,r*.32,0x6a4a2c,x,y+r*1.02,z,5);o_(r*.42,0x4fa84a,x+r*.36,y+r*1.08,z,1,.22,.52,0,.3,.35)}};
export const roof4=(w,h,c,y,ry=Math.PI/4)=>C(0,w*.76,h,c,0,y+h/2,0,4,0,ry);
export const win=(x,y,z,w,h,c=0x8fd0ec)=>{B(w+.14,h+.14,.08,0xfffaf0,x,y,z);B(w,h,.12,c,x,y,z)};
export const wheel=(x,z,r=.26)=>{for(const s of[-1,1]){C(1,r,.18,0x2b2830,s*x,r,z,12,0,0,Math.PI/2);C(1,r*.5,.2,0xd8d4cc,s*x,r,z,8,0,0,Math.PI/2)}};
export const treeG=(c,s=1)=>()=>{C(.7,.17*s,1.3*s,0x8a6444,0,.65*s,0,8);O_(.85*s,c,0,1.95*s,0);O_(.58*s,c,.55*s,1.6*s,.15*s);O_(.6*s,c,-.5*s,1.7*s,-.2*s);O_(.55*s,c,.05*s,2.6*s,-.05*s)};
