/* 身体细节：接在动画后面跑，所有游戏的角色共用。
   头和上身有惯性、起跳落地有弹性、会眨眼、坐下躺下不会陷进地里；
   长衣摆会被腿顶开，披风会飘。每一帧先还原上一帧加的东西，不会越加越多。 */
import * as T from './gary/three.module.min.js';
const V=()=>new T.Vector3(),a=V(),b=V(),v=V(),w=V(),q=new T.Quaternion(),e=new T.Euler(),im=new T.Matrix4(),cl=(x,l)=>Math.max(-l,Math.min(l,x));
function setup(r){const o={r,hd:[],eyes:[],sh:[],b:{},p:V(),v:V(),sp:V(),sv:V(),sq:0,sqv:0,lift:0,bl:1+Math.random()*3,t:Math.random()*9,sv_:[],hand:[],first:1,cloth:[],ct:0};
 r.traverse(n=>{const s=n.name;if(/^Gary_\|_(Head|Red_cap)$|^Dog_head$/.test(s)&&!(n.parent&&/^Dog_head$/.test(n.parent.name)))o.hd.push(n);else if(/^Eye(\d*)$/.test(s)||/^eye(\d*)$/.test(s)&&n.isMesh)o.eyes.push(n);else if(/^Chest$|^Dog_body$/.test(s))o.ch=n;else if(s==='Seat')o.seat=n;else if(/^Hand_-?1$/.test(s))o.hand.push(n);else if(/^Red_shoes(\d*)$/.test(s))o.sh.push(n);if(/^(Hip|Leg-?1|Calf-?1|Spine)$/.test(s))o.b[s]=n});
 /* 小猫的尾巴和腿：接紧，不要一颗一颗散开 */if(r.getObjectByName('tail5'))r.traverse(n=>{if(!n.isMesh||n.userData.fx)return;if(/^tail\d$/.test(n.name)){n.userData.fx=1;n.scale.multiplyScalar(1.5-.07*+n.name[4])}else if(/^leg\d*$/.test(n.name)){n.userData.fx=1;n.scale.x*=1.25;n.scale.z*=1.3;n.scale.y*=1.12;n.position.y+=.05}});
 o.man=!!(o.b.Hip&&o.b['Calf1']);return o}
/* 看材质的名字，决定它是皮肤、头发、布、毛还是鞋子 */
const KD=[[/skin|\| Dave \| Skin|blush/i,'KSKIN',.52],[/must|hair|curls/i,'KHAIR',.5],[/eyeW|Pearl\.001/,'KEYE',.12],[/dark iris|V4 \| dark|^dark$|^eye$/i,'KEYE',.04],[/^(cat|cream|stripe|fur|fur light|pale|rust|ear dark|muzzle dark|pen white|pen black|earin-?1)$/,'KFUR',.82],[/tomato/i,'KSHOE',.24],[/rubber/i,'KSHOE',.55],[/shirt|khaki|capR|bun tie/i,'KCLOTH',.86],[/^(nose|pinknose|pen orange|tongue)$/,'KSHOE',.3]];
function dressM(m){if(!m.isMeshStandardMaterial||m.transparent&&!m.map)return;const d=m.defines||(m.defines={});if(d.KDONE!==undefined)return;d.KDONE='';for(const[x,k,r]of KD)if(x.test(m.name)){d[k]='';m.roughness=r;m.metalness=0;if(k==='KEYE')m.envMapIntensity=1.8;m.needsUpdate=true;return}if(m.map&&m.roughness>.4){d.KCLOTH='';m.needsUpdate=true}}
/* 面太少的地方细分一次，照着法线鼓起来，轮廓就圆了 */
function round1(g){const P=g.attributes.position,N=g.attributes.normal;if(!N||g.morphAttributes.position||g.attributes.skinIndex)return;const n=P.count,ix=g.index?g.index.array:Uint32Array.from({length:n},(_,i)=>i),p=[],q=[],I=[],M=new Map();for(let i=0;i<n;i++){p.push(P.getX(i),P.getY(i),P.getZ(i));q.push(N.getX(i),N.getY(i),N.getZ(i))}
 const mid=(i,j)=>{const k=i<j?i*65536+j:j*65536+i;let m=M.get(k);if(m!==undefined)return m;m=p.length/3;M.set(k,m);const d=[0,1,2].map(c=>p[j*3+c]-p[i*3+c]),di=d[0]*q[i*3]+d[1]*q[i*3+1]+d[2]*q[i*3+2],dj=d[0]*q[j*3]+d[1]*q[j*3+1]+d[2]*q[j*3+2],r=[];for(let c=0;c<3;c++){p.push((p[i*3+c]+p[j*3+c])/2+(dj*q[j*3+c]-di*q[i*3+c])*.125);r.push(q[i*3+c]+q[j*3+c])}const l=Math.hypot(...r)||1;q.push(r[0]/l,r[1]/l,r[2]/l);return m};
 for(let t=0;t<ix.length;t+=3){const a=ix[t],b=ix[t+1],c=ix[t+2],x=mid(a,b),y=mid(b,c),z=mid(c,a);I.push(a,x,z,x,b,y,z,y,c,x,y,z)}
 for(const k of Object.keys(g.attributes))g.deleteAttribute(k);g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('normal',new T.Float32BufferAttribute(q,3));g.setIndex(I)}
/* 花纹钉在衣服和皮肤上：动作怎么拉伸都不会滑 */
const kM=new T.Matrix4(),kI=new T.Matrix4();
function pin(o,n){const g=n.geometry;if(!g||g.attributes.kP||!g.attributes.position)return;n.updateWorldMatrix(true,false);const p=g.attributes.position,k=new Float32Array(p.count*3),e=n.matrixWorld.elements,s=[0,4,8].map(i=>Math.hypot(e[i],e[i+1],e[i+2])),R=o.r.parent||o.r,q=1.9/(Math.hypot(...R.matrixWorld.elements.slice(0,3))*1||1)*.5;for(let i=0;i<p.count;i++){k[i*3]=p.getX(i)*s[0]*q;k[i*3+1]=p.getY(i)*s[1]*q;k[i*3+2]=p.getZ(i)*s[2]*q}g.setAttribute('kP',new T.BufferAttribute(k,3))}
/* 手指、眉毛这些小东西本来就看不出棱角，不用再细分；头、身体才需要 */const bigE=(o,n)=>sizE(o,n)>.16,sizE=(o,n)=>{const g=n.geometry;if(!g.boundingSphere)g.computeBoundingSphere();n.updateWorldMatrix(true,false);const R=o.r.parent||o.r;return g.boundingSphere.radius*n.matrixWorld.getMaxScaleOnAxis()/(R.matrixWorld.getMaxScaleOnAxis()||1)};
const findCloth=o=>{o.cloth=[];o.r.traverse(n=>{if(n.isMesh){const g=n.geometry,m=n.material;/* 瞳孔、眉毛、珍珠的影子看不见，不画 */if(!n.userData.sz7&&g&&g.attributes.position){n.userData.sz7=1;if(n.castShadow&&!n.isSkinnedMesh&&sizE(o,n)<.1)n.castShadow=false}if(g&&!g.userData.rd&&!n.userData.cloth&&!Array.isArray(m)&&!m.map&&!m.vertexColors&&g.attributes.position){g.userData.rd=1;if(g.attributes.position.count<420&&KD.some(k=>k[0].test(m.name))&&(g.attributes.position.count<60||bigE(o,n)))round1(g)}pin(o,n)}if(n.isMesh)Array.isArray(n.material)?n.material.forEach(dressM):dressM(n.material);if(n.isMesh&&n.userData.cloth)o.cloth.push(n)})};
export function before(o){for(const[n,k,was,set]of o.sv_)if(n[k].equals(set))n[k].copy(was);o.sv_.length=0}
const mod=(o,n,k,f)=>{const was=n[k].clone();f(n[k]);o.sv_.push([n,k,was,n[k].clone()])};
export function after(o,dt){if(!(dt>0))return;dt=Math.min(dt,.05);const r=o.r;o.t+=dt;if(!r.parent)return;
 r.parent.updateWorldMatrix(true,false);r.updateMatrix();a.copy(r.position).applyMatrix4(r.parent.matrixWorld);
 if(o.first||a.distanceTo(o.p)>2.2){o.p.copy(a);o.v.set(0,0,0);o.first=0}
 v.copy(a).sub(o.p).divideScalar(dt);o.p.copy(a);w.copy(v).sub(o.v);o.v.lerp(v,Math.min(1,dt*22));
 /* 世界里的加速度，换到角色自己的方向 */
 r.parent.getWorldQuaternion(q);w.applyQuaternion(q.invert());
 const S=o.sp,s=o.sv;s.x+=cl(w.x*.55,3)-(S.x*150+s.x*13)*dt;s.z+=cl(w.z*.55,3)-(S.z*150+s.z*13)*dt;S.x=cl(S.x+s.x*dt,.3);S.z=cl(S.z+s.z*dt,.3);
 o.sqv+=cl(w.y*.42,2.4)-(o.sq*210+o.sqv*15)*dt;o.sq=cl(o.sq+o.sqv*dt,.13);
 const br=Math.sin(o.t*2.1)*.006;
 for(const h of o.hd)mod(o,h,'quaternion',x=>x.multiply(q.setFromEuler(e.set(-S.z*.9-o.sq*.9+Math.sin(o.t*1.3)*.018,Math.sin(o.t*.7)*.03,S.x*.9+Math.sin(o.t*.9)*.014))));
 if(Math.abs(o.sq)+Math.abs(br)>.001)mod(o,r,'scale',x=>{x.y*=1-o.sq*.8+br;x.x*=1+o.sq*.45;x.z*=1+o.sq*.45});
 if(o.ch&&(Math.abs(S.x)+Math.abs(S.z))>.004)mod(o,o.ch,'quaternion',x=>x.multiply(q.setFromEuler(e.set(-S.z*.22,0,S.x*.22))));
 o.bl-=dt;if(o.bl<.13){const k=Math.abs(o.bl-.065)/.065;for(const y of o.eyes)mod(o,y,'scale',x=>{x.y*=.08+.92*Math.min(1,k)});if(o.bl<0)o.bl=Math.random()<.18?.3:1.8+Math.random()*3.6}
 o.dt=dt;if(!o.manual)late(o)}
/* 姿势全部摆好以后才做：贴地、顶开衣摆。g 是可以往上托的那一层，gy 是脚下地面的高度 */
export function late(o,g=o.r,gy){const dt=o.dt||.016,r=o.r;if(!r.parent)return;
 if(o.man||gy!==undefined){let need=0;r.updateWorldMatrix(true,true);const y0=gy===undefined?a.setFromMatrixPosition(r.parent.matrixWorld).y:gy,k=r.matrixWorld.getMaxScaleOnAxis(),low=(n,h)=>{if(n){a.setFromMatrixPosition(n.matrixWorld);need=Math.max(need,h*k-(a.y-y0))}};
  if(o.man){low(o.seat,.38);low(o.b.Calf1,.2);low(o.b['Calf-1'],.2);low(o.ch,.5);for(const h of o.hd)low(h,.36);for(const h of o.hand)low(h,.12)}else{low(o.ch,.42);for(const h of o.hd)low(h,.36)}
  o.lift+=(need/k-o.lift)*Math.min(1,dt*30);if(o.lift>.008){if(g===r)mod(o,g,'position',x=>{x.y+=o.lift*r.scale.y});else g.position.y+=o.lift*k}}
 if((o.ct-=dt)<=0){o.ct=.5;findCloth(o)}
 for(const m of o.cloth)if(shown(m,r))(m.userData.cloth==='cape'?cape:skirt)(o,m,dt)}
const shown=(m,r)=>{for(let n=m;n&&n!==r;n=n.parent)if(!n.visible)return 0;return 1};
function own(m){const u=m.userData;if(m.geometry!==u.mine){u.src=m.geometry;u.mine=m.geometry.clone();m.geometry=u.mine;u.base=u.src.attributes.position.array;u.col=null;m.frustumCulled=false}return u}
/* 衣摆：两条腿当成圆柱。每一竖条布以腰为轴往外掀，掀到刚好不碰腿；布的长度不变，像真的衣服 */
const L=[[V(),V(),V()],[V(),V(),V()]],P=V(),RT=[.225,.2],E=V(),F=V();
function hit(p){for(const l of L)for(let k=0;k<2;k++){E.copy(l[k+1]).sub(l[k]);F.copy(p).sub(l[k]);const t=Math.max(0,Math.min(1,F.dot(E)/(E.lengthSq()+1e-6)));F.addScaledVector(E,-t);if(F.lengthSq()<(RT[k]+.03)**2)return 1}return 0}
const CX=.05,HY=.1;
function weld(u,g){const B=u.base,n=B.length/3,mp=new Map();u.at=new Uint16Array(n);u.q=[];for(let i=0;i<n;i++){const k=Math.round(B[i*3]*2e3)+','+Math.round(B[i*3+1]*2e3)+','+Math.round(B[i*3+2]*2e3);let x=mp.get(k);if(x===undefined){mp.set(k,x=u.q.length);const X=B[i*3],Y=B[i*3+1],Z=B[i*3+2]-CX;u.q.push({x:X,y:Y,r:Math.hypot(X,Z),a:Math.atan2(X,Z)})}u.at[i]=x}
 u.K=40;u.th=new Float32Array(u.K);u.P=new Float32Array(u.q.length*3);u.N=new Float32Array(u.q.length*3);u.w=0;u.cols=Array.from({length:u.K},()=>[]);for(const p of u.q){p.c=((Math.round((p.a+Math.PI)/6.28319*u.K)%u.K)+u.K)%u.K;if(p.y<HY)u.cols[p.c].push(p)}u.low=u.q.some(p=>p.y<HY-.08)}
function fin(u,g,pos){const A=pos.array,at=u.at,Pp=u.P,N=u.N;for(let i=0;i<at.length;i++){const k=at[i]*3;A[i*3]=Pp[k];A[i*3+1]=Pp[k+1];A[i*3+2]=Pp[k+2]}N.fill(0);const ix=g.index&&g.index.array,m=ix?ix.length:at.length;for(let t=0;t<m;t+=3){const i=at[ix?ix[t]:t]*3,j=at[ix?ix[t+1]:t+1]*3,k=at[ix?ix[t+2]:t+2]*3,ax=Pp[j]-Pp[i],ay=Pp[j+1]-Pp[i+1],az=Pp[j+2]-Pp[i+2],bx=Pp[k]-Pp[i],by=Pp[k+1]-Pp[i+1],bz=Pp[k+2]-Pp[i+2],nx=ay*bz-az*by,ny=az*bx-ax*bz,nz=ax*by-ay*bx;for(const c of[i,j,k]){N[c]+=nx;N[c+1]+=ny;N[c+2]+=nz}}
 const O=g.attributes.normal.array;for(let i=0;i<at.length;i++){const k=at[i]*3,l=Math.hypot(N[k],N[k+1],N[k+2])||1;O[i*3]=N[k]/l;O[i*3+1]=N[k+1]/l;O[i*3+2]=N[k+2]/l}pos.needsUpdate=true;g.attributes.normal.needsUpdate=true}
const turn=(p,th,out)=>{/* 腰上面不动；下面绕腰转 th */if(p.y>=HY)return out.set(p.x,p.y,Math.cos(p.a)*p.r+CX);const h=HY-p.y,R0=.61,dr=p.r-R0,r=R0+dr*Math.cos(th)+h*Math.sin(th),y=HY-h*Math.cos(th)+dr*Math.sin(th);return out.set(Math.sin(p.a)*r,y,Math.cos(p.a)*r*(.9+.1*Math.min(1,th))+CX)};
function skirt(o,m,dt){if(!o.man||o.sh.length<2)return;const u=own(m),g=m.geometry;if(!u.col){weld(u,g);u.col=1}if(!u.low)return;if(m.material&&!m.material.transparent&&m.material.side!==T.DoubleSide){m.material.side=T.DoubleSide;m.material.needsUpdate=true}
 m.updateWorldMatrix(true,false);im.copy(m.matrixWorld).invert();const loc=(n,t)=>t.setFromMatrixPosition(n.matrixWorld).applyMatrix4(im);
 for(let k=0;k<2;k++){const s=k?'-1':'1';loc(o.b['Leg'+s],L[k][0]);loc(o.b['Calf'+s],L[k][1])}
 for(const h of o.sh){h.updateWorldMatrix(true,false);loc(h,P);const k=Math.abs(P.x-L[0][0].x)<Math.abs(P.x-L[1][0].x)?0:1;L[k][2].copy(P);L[k][2].y+=.18}
 const K=u.K,f=new Float32Array(K);for(let c=0;c<K;c++){const q=u.cols[c];let th=0;for(;th<1.5;th+=.1){let no=0;for(const p of q)if(hit(turn(p,th,P))){no=1;break}if(!no)break}f[c]=th}
 const W=6;for(let c=0;c<K;c++){let x=0;for(let k=-W;k<=W;k++){const z=Math.cos(k/(W+1)*1.571);x=Math.max(x,f[(c+k+K)%K]*z)}const a=c/K*6.28319-Math.PI;x+=Math.max(-.06,-(Math.sin(a)*o.sp.x+Math.cos(a)*o.sp.z)*1.3)+Math.max(0,Math.min(.3,-o.v.y*.03))+Math.sin(o.t*7+a*3)*.018;u.th[c]+=(x-u.th[c])*Math.min(1,dt*(x>u.th[c]?40:12))}
 const n=u.q.length;for(let i=0;i<n;i++){const p=u.q[i],s=(p.a+Math.PI)/6.28319*K,c=Math.floor(s),k=s-c,t=u.th[(c%K+K)%K]*(1-k)+u.th[(c+1)%K]*k;turn(p,t,P);u.P[i*3]=P.x;u.P[i*3+1]=P.y;u.P[i*3+2]=P.z}
 fin(u,g,g.attributes.position)}
/* 披风：越往下飘得越开，跟着速度和转身甩 */
function cape(o,m,dt){const u=own(m),B=u.base,A=m.geometry.attributes.position.array;if(!u.col){let mx=-9,mn=9;for(let i=1;i<B.length;i+=3){mx=Math.max(mx,B[i]);mn=Math.min(mn,B[i])}u.col=[mx,mx-mn]}
 const up=cl(-o.v.y*.05,.35),lf=(m.userData.lift||.16)+up;for(let i=0;i<B.length;i+=3){const k=(u.col[0]-B[i+1])/u.col[1],k2=k*k;A[i]=B[i]-o.sp.x*1.8*k2+Math.sin(o.t*5+k*4)*.03*k;A[i+1]=B[i+1]+k2*(lf*.6);A[i+2]=B[i+2]-k2*lf-k*(.05+Math.sin(o.t*8.5-k*5.5+B[i]*2.4)*.075)}
 m.geometry.attributes.position.needsUpdate=true;m.geometry.computeVertexNormals()}
export class AnimationMixer extends T.AnimationMixer{update(dt){const o=this.life||(this.life=setup(this.getRoot()));before(o);super.update(dt);after(o,dt);return this}
 late(g,gy){const o=this.life;if(o){o.manual=1;late(o,g,gy)}}}
/* 站着的动作原本是从长片里剪出来的一小段，头尾接不起来，每两秒手会顿一下。
   这里把它换成同样姿势、同样幅度的圆滑起伏：头尾完全相接，速度也相接，再慢一点像呼吸。所有游戏的角色都用。 */
export function calm7(c){if(c.calm7)return c;c.calm7=1;const N=40,D=c.duration||1,P=D*1.35;for(const t of c.tracks){const n=t.getValueSize(),I=t.createInterpolant(),S=[];for(let i=0;i<N;i++){const v=Array.from(I.evaluate(D*i/N)).slice(0,n);if(n===4&&S.length){const p=S[S.length-1];if(v[0]*p[0]+v[1]*p[1]+v[2]*p[2]+v[3]*p[3]<0)for(let k=0;k<4;k++)v[k]=-v[k]}S.push(v)}
  const A=[];for(let k=0;k<n;k++){let m=0,a1=0,b1=0,a2=0,b2=0;for(let i=0;i<N;i++){const x=S[i][k],w=i/N*6.283185;m+=x;a1+=x*Math.cos(w);b1+=x*Math.sin(w);a2+=x*Math.cos(2*w);b2+=x*Math.sin(2*w)}A.push([m/N,a1*2/N*.8,b1*2/N*.8,a2*2/N*.35,b2*2/N*.35])}
  const T_=new Float32Array(N+1),V_=new Float32Array((N+1)*n);for(let i=0;i<=N;i++){T_[i]=P*i/N;const w=(i%N)/N*6.283185;let l=0;for(let k=0;k<n;k++){const[m,a,b,d,e]=A[k],x=m+a*Math.cos(w)+b*Math.sin(w)+d*Math.cos(2*w)+e*Math.sin(2*w);V_[i*n+k]=x;l+=x*x}if(n===4){l=1/(Math.sqrt(l)||1);for(let k=0;k<4;k++)V_[i*4+k]*=l}}t.times=T_;t.values=V_}c.duration=P;return c}

