/* ---------- 雕陀螺用的工具 ----------
   每个零件由金属(m)、烤漆塑胶(l)、水晶(c)、发光(g)四种材料拼起来；同一种材料的合成一块，画起来快。
   坐标：半径 1 是攻击环最外面，轴尖的尖端在 y=0。 */
import * as T from 'three';
const TAU=Math.PI*2,gc=new Map(),C_=new T.Color(),V3=(x,y,z)=>new T.Vector3(x,y,z);
const memo=(k,f)=>{let g=gc.get(k);if(!g)gc.set(k,g=f());return g},fr=x=>x-Math.floor(x);
/* 外形的轮廓：角度 → 半径 */
export const SH={round:()=>1,petal:(a,n)=>.8+.2*Math.pow(Math.abs(Math.cos(a*n/2)),.6),wave:(a,n)=>.92+.08*Math.sin(a*n+.8*Math.sin(a*n)),saw:(a,n)=>{const f=fr(a*n/TAU);return .7+.3*Math.pow(1-f,1.3)*Math.min(1,f*14)},star:(a,n)=>{const f=Math.abs(fr(a*n/TAU)*2-1);return .74+.26*Math.pow(f,1.6)},gear:(a,n)=>{const f=fr(a*n/TAU);return f<.08?.87+.13*f/.08:f<.5?1:f<.58?1-.13*(f-.5)/.08:.87},hex:(a,n)=>{const s=TAU/n,f=fr(a/s)*s-s/2;return Math.cos(s/2)/Math.cos(f)},claw:(a,n)=>{const f=fr(a*n/TAU);return .68+.32*Math.pow(Math.max(0,1-f*1.25),.7)*Math.min(1,f*9)},blade:(a,n)=>{const f=fr(a*n/TAU);return .74+.26*Math.sin(Math.min(1,f*1.15)*Math.PI)**.8*(1-.35*f)},wing:(a,n)=>{const f=fr(a*n/TAU);return .66+.34*Math.pow(1-f,.8)*Math.min(1,f*8)},moon:(a,n)=>{const f=fr(a*n/TAU);return .72+.28*Math.sqrt(Math.max(0,1-(f*2-1)**2))}};
/* 平放的厚片：轮廓往上挤出来，边缘有倒角。hole 是中间的洞 */
export function slab(sh,n,k,h,bv=.03,hole=0,N=180){N=Math.round(N*.66/6)*6;return memo(['sl',sh,n,k,h,bv,hole,N].join(),()=>{const s=new T.Shape(),f=SH[sh];for(let i=0;i<=N;i++){const a=i/N*TAU,r=f(a,n)*(k-bv);s[i?'lineTo':'moveTo'](Math.cos(a)*r,Math.sin(a)*r)}if(hole){const o=new T.Path();o.absarc(0,0,hole+bv,0,TAU,true);s.holes.push(o)}return up(new T.ExtrudeGeometry(s,{depth:Math.max(.001,h-bv*2),bevelEnabled:true,bevelThickness:bv,bevelSize:bv,bevelSegments:2,curveSegments:24}),bv)})}
const up=(g,bv)=>{g.rotateX(-Math.PI/2);g.translate(0,bv,0);return g};
/* 任意形状的厚片：pts 是点，或者一个 T.Shape */
export function ext(k,mk,h,bv=.02,cs=8){return memo('ex'+k+h+bv,()=>up(new T.ExtrudeGeometry(mk(),{depth:Math.max(.001,h-bv*2),bevelEnabled:bv>0,bevelThickness:bv,bevelSize:bv,bevelSegments:h<.036?1:2,curveSegments:cs}),bv))}
export const lathe=(p,s=48)=>memo('la'+p.join()+s,()=>new T.LatheGeometry(p.map(q=>new T.Vector2(Math.max(0,q[0]),q[1])),s>24?Math.round(s*.7):s));
export const sph=(r=1,a=18,b=12)=>memo('sp'+r+a,()=>new T.SphereGeometry(r,Math.max(6,Math.round(a*.82)),Math.max(4,Math.round(b*.8)))),con=(r,h,n=12)=>memo('co'+[r,h,n],()=>new T.ConeGeometry(r,h,n)),cyl=(a,b,h,n=20)=>memo('cy'+[a,b,h,n],()=>new T.CylinderGeometry(a,b,h,n)),box=(a,b,c)=>memo('bx'+[a,b,c],()=>new T.BoxGeometry(a,b,c)),tor=(r,q,n=48,m=8,arc=TAU)=>memo('to'+[r,q,n,m,arc],()=>new T.TorusGeometry(r,q,q<.03?Math.min(m,5):m,Math.round(n*.75),arc).rotateX(Math.PI/2)),cap=(r,h)=>memo('ca'+[r,h],()=>new T.CapsuleGeometry(r,h,2,6)),ico=(r,d=0)=>memo('ic'+r+d,()=>new T.IcosahedronGeometry(r,d)),oct=r=>memo('oc'+r,()=>new T.OctahedronGeometry(r)),dod=r=>memo('do'+r,()=>new T.DodecahedronGeometry(r));
/* 切割过的宝石：上面平平一块，旁边一圈切面，下面收尖 */
export const gem=(r=.1,n=8,h=1)=>memo('gm'+[r,n,h],()=>new T.LatheGeometry([[0,-.7],[1,.0],[.98,.12],[.62,.42],[0,.42]].map(q=>new T.Vector2(q[0]*r,q[1]*r*h)),n).toNonIndexed());
/* 水晶柱：六角，两头尖 */
export const cry=(r,h,n=6)=>memo('cr'+[r,h,n],()=>new T.LatheGeometry([[0,0],[r*.75,h*.08],[r,h*.6],[0,h]].map(q=>new T.Vector2(...q)),n).toNonIndexed());
/* 沿着一条线拉出来的条：尾巴、火苗、角、龙身。rf(t) 给宽和高，m 是一圈几个边 */
export function tube(P,rf,o={}){const{n=22,m=9,flat=0,closed=false,ten=.5}=o,cv=new T.CatmullRomCurve3(P.map(p=>V3(...p)),closed,'catmullrom',ten),U=V3(...(o.up||[0,1,0])),pos=[],ix=[],A=V3(),B=V3(),N_=V3();for(let i=0;i<=n;i++){const t=i/n,p=cv.getPoint(t),q=cv.getTangent(t);if(i===0){A.crossVectors(q,U);if(A.lengthSq()<1e-4)A.crossVectors(q,V3(0,0,1))}else A.addScaledVector(q,-A.dot(q));A.normalize();N_.crossVectors(A,q).normalize();const r=rf(t),w=Array.isArray(r)?r[0]:r,h=Array.isArray(r)?r[1]:r;for(let j=0;j<m;j++){const a=j/m*TAU,c=Math.cos(a)*w,s=Math.sin(a)*h;B.copy(p).addScaledVector(A,c).addScaledVector(N_,s);pos.push(B.x,B.y,B.z)}}
 for(let i=0;i<n;i++)for(let j=0;j<m;j++){const a=i*m+j,b=i*m+(j+1)%m,c=a+m,d=b+m;ix.push(a,c,b,b,c,d)}if(!closed)for(const e of[0,n]){const p=cv.getPoint(e/n),k=pos.length/3;pos.push(p.x,p.y,p.z);for(let j=0;j<m;j++){const a=e*m+j,b=e*m+(j+1)%m;e?ix.push(b,a,k):ix.push(a,b,k)}}
 let g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setIndex(ix);if(flat)g=g.toNonIndexed();g.computeVertexNormals();return g}
/* 雕出来的一圈面：里圈 r0，外圈 rf(角度)，高度 yf(角度, 里到外 0~1)，底 yb */
export function loft(r0,rf,yf,yb,o={}){const nt=Math.min(7,o.nt||6),na=Math.round((o.na||144)*.7/12)*12,pos=[],ix=[];for(let i=0;i<na;i++){const a=i/na*TAU,R=rf(a);for(let j=0;j<=nt;j++){const t=j/nt,r=r0+(R-r0)*t;pos.push(Math.cos(a)*r,yf(a,t),Math.sin(a)*r)}}
 const w=nt+1;for(let i=0;i<na;i++){const k=(i+1)%na;for(let j=0;j<nt;j++){const a=i*w+j,b=k*w+j;ix.push(a,b,a+1,b,b+1,a+1)}}
 const wall=(f,flip)=>{const s=pos.length/3;for(let i=0;i<na;i++){const a=i/na*TAU,[r,y]=f(a);pos.push(Math.cos(a)*r,y,Math.sin(a)*r,Math.cos(a)*r,yb,Math.sin(a)*r)}for(let i=0;i<na;i++){const a=s+i*2,b=s+(i+1)%na*2;flip?ix.push(a,a+1,b,b,a+1,b+1):ix.push(a,b,a+1,b,b+1,a+1)}};wall(a=>[rf(a),yf(a,1)],0);wall(a=>[r0,yf(a,0)],1);
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setIndex(ix);g.computeVertexNormals();return g}
/* ---------- 图案形状（躺平，朝 +x） ---------- */
export const shp={
 leaf:(l=.4,w=.14,b=.06)=>()=>{const s=new T.Shape();s.moveTo(0,0);s.quadraticCurveTo(l*.35,w+b,l,b*.4);s.quadraticCurveTo(l*.45,-w*.7+b,0,0);return s},
 feather:(l=.5,w=.12,b=.12)=>()=>{const s=new T.Shape();s.moveTo(0,-w*.35);s.quadraticCurveTo(l*.45,-w+b*.2,l,b);s.quadraticCurveTo(l*.8,w*.55+b*.5,l*.72,w*.5+b*.35);s.lineTo(l*.66,w*.7+b*.25);s.lineTo(l*.5,w*.62+b*.1);s.lineTo(l*.43,w*.85);s.lineTo(l*.26,w*.72);s.lineTo(0,w*.4);return s},
 bolt:(s_=1)=>()=>{const s=new T.Shape();[[1,.06],[.28,.34],[.36,.1],[-.5,.2],[.06,-.24],[.02,-.02]].forEach((p,i)=>s[i?'lineTo':'moveTo'](p[0]*s_,p[1]*s_));return s},
 moon:(R=.5,r=.42,d=.18)=>()=>{const s=new T.Shape(),x=(R*R-r*r+d*d)/(2*d),a=Math.acos(Math.min(1,x/R)),y=Math.sqrt(Math.max(0,R*R-x*x)),b=Math.atan2(y,x-d);s.absarc(0,0,R,a,TAU-a,false);s.absarc(d,0,r,TAU-b,b,true);return s},
 star:(R=.1,k=.45,n=5)=>()=>{const s=new T.Shape();for(let i=0;i<n*2;i++){const a=i*Math.PI/n,q=i%2?R*k:R;s[i?'lineTo':'moveTo'](Math.cos(a)*q,Math.sin(a)*q)}return s},
 flame:(l=.4,w=.14)=>()=>{const s=new T.Shape();s.moveTo(0,-w*.5);s.bezierCurveTo(l*.35,-w*1.1,l*.55,-w*.2,l,w*.25);s.bezierCurveTo(l*.7,w*.35,l*.62,w*.5,l*.72,w*.95);s.bezierCurveTo(l*.42,w*.95,l*.36,w*.7,l*.3,w*1.15);s.bezierCurveTo(l*.12,w*.9,0,w*.7,0,w*.5);return s},
 magatama:(R=.2)=>()=>{const s=new T.Shape();s.absarc(0,0,R,Math.PI,0,false);s.absarc(R*.5,0,R*.5,0,Math.PI,true);s.absarc(-R*.5,0,R*.5,0,Math.PI,false);return s},
 scale:(r=.1)=>()=>{const s=new T.Shape();s.moveTo(-r*.5,-r*.9);s.quadraticCurveTo(r*.3,-r*1.05,r*1.1,0);s.quadraticCurveTo(r*.3,r*1.05,-r*.5,r*.9);s.closePath();return s},
 wedge:(r0,r1,a)=>()=>{const s=new T.Shape();s.absarc(0,0,r1,-a,a,false);s.absarc(0,0,r0,a,-a,true);return s},
 poly:(p)=>()=>{const s=new T.Shape();p.forEach((q,i)=>s[i?'lineTo':'moveTo'](...q));return s}};
/* ---------- 雕刻台 ---------- */
export class Sc{constructor(){this.L={m:[],l:[],c:[],g:[]};this.M=new T.Matrix4();this.S=[]}
 /* 加一块：形状、材料、颜色、位置；o.r 转，o.s 缩放，o.q 粗糙度 */
 a(g,k,c,x=0,y=0,z=0,o={}){const m=new T.Matrix4(),e=o.r?new T.Euler(...o.r,o.e||'YXZ'):new T.Euler(),s=o.s==null?[1,1,1]:Array.isArray(o.s)?o.s:[o.s,o.s,o.s];m.compose(V3(x,y,z),new T.Quaternion().setFromEuler(e),V3(...s)).premultiply(this.M);this.L[k].push({g,m,c,q:o.q??(k==='m'?.24:k==='l'?.3:.08),c2:o.c2,ax:o.ax||0});return this}
 /* 绕着中间摆 n 个，f 里面都当作在 +x 那边做 */
 rep(n,f,a0=0){const b=this.M.clone();for(let i=0;i<n;i++){this.M.copy(b).multiply(new T.Matrix4().makeRotationY(-(a0+i/n*TAU)));f(i)}this.M.copy(b);return this}
 at(x,y,z,o,f){const b=this.M.clone(),m=new T.Matrix4(),s=o.s||1;m.compose(V3(x,y,z),new T.Quaternion().setFromEuler(new T.Euler(...(o.r||[0,0,0]),o.e||'YXZ')),V3(s,s,s));this.M.multiply(m);f();this.M.copy(b);return this}
 /* 合起来：每种材料一块，顺便把缝隙的阴影算进颜色里 */
 bake(ao){const all=[],rng={};let nv=0;for(const k in this.L){rng[k]=[nv,nv];for(const p of this.L[k]){all.push(p);nv+=p.g.attributes.position.count}rng[k][1]=nv}const P=new Float32Array(nv*3),N=new Float32Array(nv*3),C=new Float32Array(nv*3),Q=new Float32Array(nv),IX={},v=V3(),nm=new T.Matrix3(),n_=V3(),c2=new T.Color();let o=0;const full=[];
  for(const k in this.L){const I=IX[k]=[],b0=rng[k][0];for(const p of this.L[k]){const g=p.g,A=g.attributes.position,B=g.attributes.normal,f=p.m.determinant()<0;nm.getNormalMatrix(p.m);C_.set(p.c);if(p.c2!=null)c2.set(p.c2);let lo=1e9,hi=-1e9;if(p.c2!=null){for(let i=0;i<A.count;i++){const q=p.ax===0?A.getX(i):p.ax===1?A.getY(i):p.ax===2?A.getZ(i):Math.hypot(A.getX(i),A.getZ(i));lo=Math.min(lo,q);hi=Math.max(hi,q)}}
    for(let i=0;i<A.count;i++){v.fromBufferAttribute(A,i).applyMatrix4(p.m);n_.fromBufferAttribute(B,i).applyMatrix3(nm).normalize();const j=(o+i)*3;P[j]=v.x;P[j+1]=v.y;P[j+2]=v.z;N[j]=n_.x;N[j+1]=n_.y;N[j+2]=n_.z;let r=C_.r,gg=C_.g,bb=C_.b;if(p.c2!=null){const q=p.ax===0?A.getX(i):p.ax===1?A.getY(i):p.ax===2?A.getZ(i):Math.hypot(A.getX(i),A.getZ(i)),t=(q-lo)/(hi-lo||1);r+=(c2.r-r)*t;gg+=(c2.g-gg)*t;bb+=(c2.b-bb)*t}C[j]=r;C[j+1]=gg;C[j+2]=bb;Q[o+i]=p.q}
    const ii=g.index,ct=ii?ii.count:A.count,at=i=>(ii?ii.getX(i):i)+o;for(let i=0;i<ct;i+=3){const a=at(i),b=at(i+1),c=at(i+2);if(f)I.push(a-b0,c-b0,b-b0);else I.push(a-b0,b-b0,c-b0);full.push(a,b,c)}o+=A.count}}
  const mk=(a,b,I)=>{const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(P.subarray(a*3,b*3),3));g.setAttribute('normal',new T.BufferAttribute(N.subarray(a*3,b*3),3));g.setAttribute('color',new T.BufferAttribute(C.subarray(a*3,b*3),3));g.setAttribute('aR',new T.BufferAttribute(Q.subarray(a,b),1));g.setIndex(I);return g};if(ao&&nv>30)ao(mk(0,nv,full));const out={};for(const k in rng)if(rng[k][1]>rng[k][0]){const G=out[k]=mk(rng[k][0],rng[k][1],IX[k]);G.userData.ed=1;G.computeBoundingSphere()}return out}}
