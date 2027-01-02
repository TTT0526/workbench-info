/* 共用小工具：数学、缓动、材质、贴图、合并模型 */
import * as T from 'three';
export const PI=Math.PI,H2=PI/2;
export const cl=(v,a=0,b=1)=>v<a?a:v>b?b:v,mix=(a,b,t)=>a+(b-a)*t,sm=t=>{t=cl(t);return t*t*(3-2*t)},rnd=(a=1,b)=>b==null?Math.random()*a:a+Math.random()*(b-a),sg=v=>v<0?-1:1;
export const E={in:t=>t*t,in3:t=>t*t*t,out:t=>1-(1-t)*(1-t),out3:t=>1-(1-t)**3,io:sm,back:t=>{const c=1.9;t-=1;return 1+(c+1)*t*t*t+c*t*t},el:t=>t<=0?0:t>=1?1:1-Math.pow(2,-9*t)*Math.cos(t*PI*5)};
/* 跟帧率无关的靠近 */
export const ap=(a,b,k,dt)=>a+(b-a)*(1-Math.exp(-k*dt));
/* 弹簧：返回新的 [位置, 速度] 写回对象 */
export function spr(o,k,to,f,d,dt){const v=k+'V';o[v]=(o[v]||0)+((to-o[k])*f*f-(o[v]||0)*2*d*f)*dt;o[k]+=o[v]*dt}
/* 关键帧：[[t,v],[t,v,ease]...] */
export function kf(t,K){if(t<=K[0][0])return K[0][1];for(let i=1;i<K.length;i++)if(t<=K[i][0]){const a=K[i-1],b=K[i];return mix(a[1],b[1],(E[b[2]]||sm)((t-a[0])/(b[0]-a[0])))}return K[K.length-1][1]}
export function cnv(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);return c}
export function tex(w,h,f,rx=1,ry=1,col=true){const t=new T.CanvasTexture(cnv(w,h,f));t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(rx,ry);if(col)t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;return t}
const RIM={value:new T.Color(0xffd9a8)},RIMI={value:.35};export const rim=RIM,rimI=RIMI;
/* 布、皮肤：标准材质加一圈柔光边，不要塑料反光 */
export function mat(c,o={}){const m=new T.MeshStandardMaterial({color:c,roughness:o.r??.78,metalness:o.m??0,map:o.map||null,bumpMap:o.bump||null,bumpScale:o.bs??1,emissive:o.e??0,emissiveIntensity:o.ei??1,side:o.side??T.FrontSide,vertexColors:!!o.vc,transparent:!!o.tr,opacity:o.op??1,envMapIntensity:o.env??.6});
 const s=o.rim??0;if(s)m.onBeforeCompile=S=>{S.uniforms.uRim=RIM;S.uniforms.uRI=RIMI;S.fragmentShader='uniform vec3 uRim;uniform float uRI;\n'+S.fragmentShader.replace('#include <opaque_fragment>',`{float f=1.-saturate(dot(normal,normalize(vViewPosition)));f=f*f*f;outgoingLight+=uRim*(diffuseColor.rgb*.75+.06)*f*uRI*${(s*2.6).toFixed(2)};}\n#include <opaque_fragment>`)};if(s)m.customProgramCacheKey=()=>'rim'+s;return m}
export const noise=(()=>{let b=null,k=null;return{weave:()=>b||(b=tex(128,128,(g,w,h)=>{const d=g.createImageData(w,h);for(let y=0;y<h;y++)for(let x=0;x<w;x++){const v=128+40*Math.sin(x*PI/2)*Math.cos(y*PI/2)+rnd(-22,22),i=(y*w+x)*4;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}g.putImageData(d,0,0)},6,6,false)),felt:()=>k||(k=tex(128,128,(g,w,h)=>{g.fillStyle='#808080';g.fillRect(0,0,w,h);for(let i=0;i<2600;i++){const v=rnd(70,190)|0;g.strokeStyle=`rgba(${v},${v},${v},.45)`;g.beginPath();const x=rnd(w),y=rnd(h),a=rnd(7);g.moveTo(x,y);g.lineTo(x+Math.cos(a)*5,y+Math.sin(a)*5);g.stroke()}},4,4,false))}})();
/* 合并几个几何体（只留位置、朝向、uv），可带颜色 */
export function fuse(L){let n=0,m=0;const G=L.map(q=>{const g=q.g||q;if(q.m)g.applyMatrix4(q.m);if(!g.index){const a=[];for(let i=0;i<g.attributes.position.count;i++)a.push(i);g.setIndex(a)}n+=g.attributes.position.count;m+=g.index.count;return g}),P=new Float32Array(n*3),N=new Float32Array(n*3),U=new Float32Array(n*2),C=new Float32Array(n*3),I=new Uint32Array(m),col=new T.Color();let o=0,k=0;
 G.forEach((g,j)=>{const c=g.attributes.position.count;P.set(g.attributes.position.array.subarray(0,c*3),o*3);N.set(g.attributes.normal.array.subarray(0,c*3),o*3);if(g.attributes.uv)U.set(g.attributes.uv.array.subarray(0,c*2),o*2);if(L[j].keep&&g.attributes.color)C.set(g.attributes.color.array.subarray(0,c*3),o*3);else{col.set(L[j].c??0xffffff);for(let i=0;i<c;i++){C[(o+i)*3]=col.r;C[(o+i)*3+1]=col.g;C[(o+i)*3+2]=col.b}}for(let i=0;i<g.index.count;i++)I[k++]=g.index.getX(i)+o;o+=c});
 const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(P,3));g.setAttribute('normal',new T.BufferAttribute(N,3));g.setAttribute('uv',new T.BufferAttribute(U,2));g.setAttribute('color',new T.BufferAttribute(C,3));g.setIndex(new T.BufferAttribute(I,1));return g}
const _e=new T.Euler(),_q=new T.Quaternion();
export const M4=(x=0,y=0,z=0,sx=1,sy=sx,sz=sx,rx=0,ry=0,rz=0)=>new T.Matrix4().compose(new T.Vector3(x,y,z),_q.setFromEuler(_e.set(rx,ry,rz)).clone(),new T.Vector3(sx,sy,sz));
/* 圆角方块：家具都用它，不要尖角 */
export function rbox(w,h,d,r=.06,s=3){r=Math.min(r,w/2,h/2,d/2);const g=new T.BoxGeometry(1,1,1,s*2+1,s*2+1,s*2+1),p=g.attributes.position,n=g.attributes.normal,v=new T.Vector3(),c=new T.Vector3(),S=[w/2-r,h/2-r,d/2-r];
 for(let i=0;i<p.count;i++){const a=[p.getX(i),p.getY(i),p.getZ(i)],q=a.map((t,j)=>{const u=Math.round((t+.5)*(s*2+1));/* 0..2s+1：两端各 s 段是圆角 */const k=u<=s?-1+u/s:u>s?(u-s-1)/s:0;return[u<=s?-S[j]:S[j],u<=s?-(1-u/s):(u-s-1)/s]});
  v.set(q[0][1],q[1][1],q[2][1]);/* 立方体面上的点推到球面 */const x=v.x,y=v.y,z=v.z;v.set(x*Math.sqrt(1-y*y/2-z*z/2+y*y*z*z/3),y*Math.sqrt(1-z*z/2-x*x/2+z*z*x*x/3),z*Math.sqrt(1-x*x/2-y*y/2+x*x*y*y/3));if(v.lengthSq()<1e-6)v.set(n.getX(i),n.getY(i),n.getZ(i));v.normalize();
  c.set(q[0][0],q[1][0],q[2][0]).addScaledVector(v,r);const f=i/p.count*6|0;/* 贴图坐标照真正的位置算，不会拉歪 */if(f<2)g.attributes.uv.setXY(i,c.z/d+.5,c.y/h+.5);else if(f<4)g.attributes.uv.setXY(i,c.x/w+.5,c.z/d+.5);else g.attributes.uv.setXY(i,c.x/w+.5,c.y/h+.5);p.setXYZ(i,c.x,c.y,c.z);n.setXYZ(i,v.x,v.y,v.z)}return g}
export const sph=(r=1,w=20,h=14)=>new T.SphereGeometry(r,w,h),cyl=(a,b,h,n=20,hs=1,o=false)=>new T.CylinderGeometry(a,b,h,n,hs,o),cap=(r,l,c=6,n=12)=>new T.CapsuleGeometry(r,l,c,n),lathe=(P,n=36)=>new T.LatheGeometry(P.map(p=>new T.Vector2(p[0],p[1])),n);
/* 一条会变粗细的管子（胡子、眉毛、水管） */
export function worm(pts,rad,{n=18,k=12,groove=0,gn=7,flat=1}={}){const c=new T.CatmullRomCurve3(pts.map(p=>new T.Vector3(...p))),P=[],I=[],U=[],X=new T.Vector3(),Y=new T.Vector3(),t=new T.Vector3(),Z=new T.Vector3(0,0,1);
 for(let i=0;i<=n;i++){const u=i/n,p=c.getPoint(u);c.getTangent(u,t);X.copy(Z).addScaledVector(t,-Z.dot(t)).normalize();Y.crossVectors(t,X);const r=rad(u);for(let j=0;j<=k;j++){const a=j/k*PI*2,q=r*(1-groove*(.5+.5*Math.cos(a*gn+u*3)));P.push(p.x+(X.x*Math.cos(a)*flat+Y.x*Math.sin(a))*q,p.y+(X.y*Math.cos(a)*flat+Y.y*Math.sin(a))*q,p.z+(X.z*Math.cos(a)*flat+Y.z*Math.sin(a))*q);U.push(j/k,u);if(i<n&&j<k){const A=i*(k+1)+j,B=A+k+1;I.push(A,A+1,B,B,A+1,B+1)}}}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('uv',new T.Float32BufferAttribute(U,2));g.setIndex(I);g.computeVertexNormals();/* 接缝的朝向补平 */const N=g.attributes.normal;for(let i=0;i<=n;i++){const a=i*(k+1),b=a+k;X.set(N.getX(a)+N.getX(b),N.getY(a)+N.getY(b),N.getZ(a)+N.getZ(b)).normalize();N.setXYZ(a,X.x,X.y,X.z);N.setXYZ(b,X.x,X.y,X.z)}return g}
/* 轮廓线变圆滑 */
export function smooth(P,n){const c=new T.CatmullRomCurve3(P.map(p=>new T.Vector3(p[0],p[1],0)),false,'centripetal');return Array.from({length:n+1},(_,i)=>{const p=c.getPointAt(i/n);return[Math.max(.001,p.x),p.y]})}
