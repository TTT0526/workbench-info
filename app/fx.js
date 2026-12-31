/* 画面底层：所有游戏的 three 都从这里拿。一次加上手绘质感、边缘光、彩色阴影、环境反光和调色。
   原本的游戏代码不用改；手机跑不动、游戏自己关掉阴影时，反光也会跟着关。 */
import * as T from './gary/three.module.min.js';
import {batcher} from './batch.js';
export * from './gary/three.module.min.js';
const C=T.ShaderChunk,rep=(s,a,b)=>{if(!s.includes(a))throw Error('fx '+a);return s.replace(a,()=>b)};
/* 细节：vO 是物体自己的坐标（算上缩放），所以会动的东西花纹不会滑 */
const VP=`varying vec3 vO;
#if defined(KSKIN)||defined(KHAIR)||defined(KFUR)||defined(KCLOTH)||defined(KSHOE)
#define KP
attribute vec3 kP;
#endif
`,VM=`
	{vec3 oS=vec3(length(modelMatrix[0].xyz),length(modelMatrix[1].xyz),length(modelMatrix[2].xyz));
	#ifdef USE_INSTANCING
	oS*=vec3(length(instanceMatrix[0].xyz),length(instanceMatrix[1].xyz),length(instanceMatrix[2].xyz));
	#endif
	vO=position*oS;}
#ifdef KP
	vO=kP;
#endif`;
const FP=`varying vec3 vO;
vec3 vO0;
float gN(vec3 p){return sin(p.x*1.1+sin(p.y*1.7+p.z*.6)*1.3)*sin(p.z*1.3+sin(p.x*.9+1.7)*1.4+p.y*.8);}
vec3 gB(vec3 n,float h,float k){vec3 px=dFdx(vO0),py=dFdy(vO0),r1=cross(py,n),r2=cross(n,px);float d=dot(px,r1);vec3 g=sign(d)*(dFdx(h)*r1+dFdy(h)*r2);return normalize(abs(d)*n-k*g);}
float gH(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
`;
/* 角色的材质：皮肤、头发、布料、皮毛、鞋子各有各的做法 */
const FK=`
	#ifdef USE_ENVMAP
	vO0=-vViewPosition;float gW=length(fwidth(vO)),gK=1.-smoothstep(.12,.6,gW*14.);
	#ifdef KSKIN
	{float b=gN(vO*2.1)*.5+gN(vO*5.+2.)*.5;diffuseColor.rgb*=vec3(1.+b*.035,1.-b*.02,1.-b*.045);float p=gN(vO*62.)*gK;diffuseColor.rgb*=1.+p*.022;}
	#endif
	#ifdef KHAIR
	{float a=sin(vO.x*34.+gN(vO*3.)*3.)*.5+sin(vO.x*71.+vO.z*47.+gN(vO*6.)*2.)*.5;a*=1.-smoothstep(.1,.5,gW*9.);diffuseColor.rgb*=1.+a*.3+gN(vO*3.3)*.12;normal=gB(normal,a*.005,1.);}
	#endif
	#ifdef KFUR
	{float a=0.;vec3 q=vO*vec3(24.,10.,24.);a=gN(q)*.6+gN(q*2.1+3.)*.4;a*=1.-smoothstep(.12,.6,gW*7.);diffuseColor.rgb*=1.+a*.2+gN(vO*2.7)*.08;}
	#endif
	#ifdef KCLOTH
	{float w=sin((vO.x+vO.z)*88.)*sin(vO.y*88.);w*=1.-smoothstep(.1,.32,gW*24.);float f=gN(vO*vec3(2.6,1.5,2.6)+gN(vO*1.3)*1.6);
	normal=gB(normal,f*.02,1.);diffuseColor.rgb*=1.+w*.06+f*.05;}
	#endif
	#ifdef KSHOE
	{float f=gN(vO*5.);normal=gB(normal,f*.004,1.);diffuseColor.rgb*=1.+f*.05;}
	#endif
	#endif`;
const F1=`
	float gY=dot(viewMatrix[1].xyz,normal);
	#if !defined(USE_SKINNING)&&!defined(USE_MAP)&&defined(USE_ENVMAP)
	{vec3 a=diffuseColor.rgb;float mx=max(a.r,max(a.g,a.b)),mn=min(a.r,min(a.g,a.b)),sat=(mx-mn)/(mx+.001),fw=length(fwidth(vO));
	float k1=1.-smoothstep(.25,1.1,fw*2.2),k2=1.-smoothstep(.2,.9,fw*9.),up=smoothstep(.75,.95,gY);
	float n=gN(vO*1.6)*.055+gN(vO*5.3+4.)*.04*k1;
	/* 草地：深浅方格加草屑 */
	float gr=smoothstep(.06,.2,(a.g-max(a.r*.92,a.b))/(mx+.001))*up;
	if(gr>0.){vec3 c=floor(vO*.42+.001);n+=gr*(mod(c.x+c.y+c.z,2.)-.5)*.07*(1.-smoothstep(.2,.7,fw*.42));float h=gH(floor(vO*11.));n+=gr*k2*((h>.86?.2:0.)-(h<.12?.13:0.));diffuseColor.r*=1.+gr*k2*(h>.86?.25:0.);}
	/* 石头、路面：颗粒 */
	float st=(1.-smoothstep(.12,.34,sat))*up;
	if(st>0.){float h=gH(floor(vO*16.));n+=st*k2*(h-.5)*.09;}
	/* 木头：木纹 */
	float wd=smoothstep(.0,.05,a.r-a.g)*smoothstep(.0,.03,a.g-a.b)*smoothstep(.45,.7,sat)*(1.-smoothstep(.16,.4,mx))*(1.-smoothstep(3.3,4.1,a.r/(a.g+.001)))*smoothstep(1.7,2.3,a.g/(a.b+.0005))*(1.-smoothstep(11.,17.,a.g/(a.b+.0005)));
	if(wd>0.)n+=wd*k1*gN(vO*vec3(3.,15.,15.))*.16;
	diffuseColor.rgb*=1.+n;
	/* 表面细微起伏 */{float q=(gN(vO*1.6)*.05+gN(vO*5.3+4.)*.035*k1+(wd>0.?wd*k1*gN(vO*vec3(3.,15.,15.))*.12:0.)),dq=max(abs(dFdx(q)),abs(dFdy(q)));q*=1.-smoothstep(.02,.05,dq);normal=gB(normal,q*.3,1.-smoothstep(8.,24.,length(vViewPosition)));}}
	#endif`;
const F2=`
	reflectedLight.directDiffuse*=vec3(1.6,1.52,1.38);reflectedLight.indirectDiffuse*=vec3(.74,.77,.86);
	{vec3 d=reflectedLight.directDiffuse+reflectedLight.indirectDiffuse;float lA=dot(diffuseColor.rgb,vec3(.3,.59,.11))+.002,lv=dot(d,vec3(.3,.59,.11))/lA,sh=1.-smoothstep(.3,1.05,lv);
	vec3 tint=mix(vec3(1.),vec3(.88,.92,1.2),sh)*mix(vec3(.74,.72,.86),vec3(1.),smoothstep(-1.,.15,gY));
	reflectedLight.directDiffuse*=tint;reflectedLight.indirectDiffuse*=tint;
	float fr=1.-saturate(dot(normal,normalize(vViewPosition)));fr*=fr*fr;
	float flat_=smoothstep(.93,.995,gY);
	#ifdef KSKIN
	/* 光透过皮肤：明暗交界带一点红，边缘像水蜜桃 */
	reflectedLight.directDiffuse+=diffuseColor.rgb*vec3(.62,.13,.05)*smoothstep(.05,.45,lv)*smoothstep(1.25,.45,lv)*.55;reflectedLight.indirectDiffuse*=vec3(1.07,1.,.97);
	reflectedLight.directDiffuse+=fr*vec3(1.,.72,.55)*(diffuseColor.rgb*.6+.04)*.5;
	#endif
	#if defined(KCLOTH)||defined(KFUR)||defined(KHAIR)
	/* 布和毛的绒边 */
	{float fz=1.-saturate(dot(normal,normalize(vViewPosition)));reflectedLight.directDiffuse+=pow(fz,2.2)*(diffuseColor.rgb*.9+.035)*(.25+.5*min(lv,1.2));}
	#endif
	reflectedLight.directDiffuse+=fr*(1.-flat_)*smoothstep(-.35,.6,gY)*(diffuseColor.rgb*.75+.05)*vec3(1.05,1.,.95)*min(lv,1.4);
	#ifdef USE_ENVMAP
	reflectedLight.indirectSpecular*=(.55+.45*fr)*(1.-.7*flat_*step(.55,roughnessFactor))*clamp(lv*1.1,.25,1.2);
	#endif
	}`;
for(const k of['standard','physical']){const L=T.ShaderLib[k];
 L.vertexShader=rep(rep(L.vertexShader,'void main() {',VP+'void main() {'),'#include <fog_vertex>','#include <fog_vertex>'+VM);
 L.fragmentShader=rep(rep(rep(L.fragmentShader,'void main() {',FP+'void main() {'),'#include <normal_fragment_maps>','#include <normal_fragment_maps>'+FK+F1),'#include <lights_fragment_end>','#include <lights_fragment_end>'+F2)}
/* 环境图只拿来反光，不加亮整个场景 */
C.lights_fragment_maps=rep(C.lights_fragment_maps,'iblIrradiance += getIBLIrradiance( geometryNormal );','');
/* 调色：颜色更饱满，暗部干净 */
C.tonemapping_pars_fragment=rep(C.tonemapping_pars_fragment,`color = ACESOutputMat * color;
	return saturate( color );`,`color = saturate( ACESOutputMat * color );
	float gLm=dot(color,vec3(.3,.59,.11));color=max(vec3(0.),mix(vec3(gLm),color,1.17));
	return saturate(mix(color,color*color*(3.-2.*color),.16)*1.03);`);
/* 电影色调：影片那套 AgX 曲线加对比，暗部偏蓝、亮部偏暖。所有游戏都走这一条 */
const GEX=({party:.66,run:.72,stall:.68,zombie:.74,ball:.7,gate:.82,top:.62,cards:.66,chess:.68,sea:1})[document.documentElement.dataset.g]||.66;
C.tonemapping_pars_fragment=rep(C.tonemapping_pars_fragment,'vec3 CustomToneMapping( vec3 color ) { return color; }',`
#define GEX ${GEX.toFixed(3)}
vec3 CustomToneMapping(vec3 color){color=AgXToneMapping(color*GEX);vec3 s=pow(max(color,vec3(0.)),vec3(.4545));float l=dot(s,vec3(.3,.59,.11));s=mix(vec3(l),s,1.27);s=clamp((s-.5)*1.32+.5,0.,1.);s=mix(s,s*s*(3.-2.*s),.4);l=dot(s,vec3(.3,.59,.11));s+=mix(vec3(-.012,.0,.045),vec3(.018,.006,-.012),smoothstep(.15,.75,l));s=clamp(s,0.,1.);return pow(s,vec3(2.2));}`);
export const ACESFilmicToneMapping=T.CustomToneMapping;
/* 每个模型自己算缝隙和底部的阴影，载入时算进颜色里 */
export function ao7(g,amt=1){const P=g.attributes.position,N=g.attributes.normal,C=g.attributes.color,I=g.index;if(!P||!N||!C||P.count<24)return g;let x0=1e9,y0=1e9,z0=1e9,x1=-1e9,y1=-1e9,z1=-1e9;const n=P.count;for(let i=0;i<n;i++){const x=P.getX(i),y=P.getY(i),z=P.getZ(i);if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y;if(z<z0)z0=z;if(z>z1)z1=z}
 const M=Math.max(x1-x0,y1-y0,z1-z0);if(!(M>.05))return g;const G=22,h=M/G*1.0001,O=new Uint8Array((G+1)**3),W=G+1,id=(x,y,z)=>{const a=(x-x0)/h|0,b=(y-y0)/h|0,c=(z-z0)/h|0;return a<0||b<0||c<0||a>G||b>G||c>G||x<x0||y<y0||z<z0?-1:(a*W+b)*W+c};
 const t=I?I.count:n,q=i=>I?I.getX(i):i;for(let i=0;i<t;i+=3){const a=q(i),b=q(i+1),c=q(i+2),ax=P.getX(a),ay=P.getY(a),az=P.getZ(a),bx=P.getX(b)-ax,by=P.getY(b)-ay,bz=P.getZ(b)-az,cx=P.getX(c)-ax,cy_=P.getY(c)-ay,cz=P.getZ(c)-az,e=Math.min(9,Math.max(1,Math.ceil(Math.max(Math.hypot(bx,by,bz),Math.hypot(cx,cy_,cz))/h)));for(let u=0;u<=e;u++)for(let v=0;v<=e-u;v++){const k=id(ax+(bx*u+cx*v)/e,ay+(by*u+cy_*v)/e,az+(bz*u+cz*v)/e);if(k>=0)O[k]=1}}
 for(let i=0;i<n;i++){const x=P.getX(i),y=P.getY(i),z=P.getZ(i),a=N.getX(i),b=N.getY(i),c=N.getZ(i),l=Math.abs(b)>.8?[1,0,0]:[0,1,0];let ux=b*l[2]-c*l[1],uy=c*l[0]-a*l[2],uz=a*l[1]-b*l[0];const ul=Math.hypot(ux,uy,uz)||1;ux/=ul;uy/=ul;uz/=ul;const vx=b*uz-c*uy,vy=c*ux-a*uz,vz=a*uy-b*ux;let s=0,w=0;for(let d=0;d<5;d++){const an=d*1.5708,tl=d<4?.95:0,dx=a+(ux*Math.cos(an)+vx*Math.sin(an))*tl,dy=b+(uy*Math.cos(an)+vy*Math.sin(an))*tl,dz=c+(uz*Math.cos(an)+vz*Math.sin(an))*tl,dl=Math.hypot(dx,dy,dz)||1;for(const r of[1.9,3.1,4.6]){const f=r*h/dl,k=1.6-r*.22;w+=k;const Y=y+dy*f;if(Y<Math.max(y0,0)-.02){s+=k*.55;break}const j=id(x+dx*f,Y,z+dz*f);if(j>=0&&O[j]){s+=k;break}}}
  const o=Math.min(1,s/w*2.1)*amt,m=1-o*.72,dn=.9+.1*b;C.setXYZ(i,Math.min(1,C.getX(i)*m*dn),Math.min(1,C.getY(i)*(m-o*.03)*dn),Math.min(1,C.getZ(i)*(m+o*.06)*dn))}C.needsUpdate=true;return g}
/* 天空、地面和两盏柔光灯，画成一张小图拿来反射 */
let eq=null;function sky(){if(eq)return eq;const w=128,h=64,d=new Float32Array(w*h*4);for(let y=0;y<h;y++)for(let x=0;x<w;x++){const v=y/(h-1)*2-1,u=x/w,i=(y*w+x)*4;let c;if(v>0){const t=Math.pow(v,.55);c=[1.15-.75*t,1.08-.42*t,.95+.25*t]}else{const t=Math.min(1,-v*3);c=[1.0-.62*t,.86-.52*t,.68-.42*t]}
 const s=(cu,cv,ru,rv,p)=>{const a=Math.min(Math.abs(u-cu),1-Math.abs(u-cu))/ru,b=Math.abs(v-cv)/rv,m=Math.max(0,1-Math.max(a,b)**4);c=c.map((q,j)=>q+m*p[j])};s(.2,.62,.09,.2,[9,8.2,6.6]);s(.68,.5,.06,.26,[3.6,4.4,6]);d.set([...c,1],i)}
 eq=new T.DataTexture(d,w,h,T.RGBAFormat,T.FloatType);eq.mapping=T.EquirectangularReflectionMapping;eq.magFilter=eq.minFilter=T.LinearFilter;eq.needsUpdate=true;return eq}
export class WebGLRenderer extends T.WebGLRenderer{constructor(o){super(o);const r0=this.render;let env=null,busy=0;let seen=new WeakSet();this.warm=()=>{seen=new WeakSet()};/* 着色器一次全部交给显卡同时编译，不要编一个等一个 */this.debug.checkShaderErrors=false;globalThis.__R=this;/* 小岛和小摊自己没有省电模式：连续卡 3 秒就先降清晰度，再关影子和花纹 */
let last=0,avg=.016,slow=0,lv=0;const dg=document.documentElement.dataset.g,BT_=this.bt_=(!dg||['party','run','stall','top','ball'].includes(dg))?batcher(()=>this.domElement.height||800):null,auto=!dg||dg==='stall';const ease=s=>{const n=performance.now(),d=(n-last)/1e3;last=n;if(d>.4||d<.002||document.hidden)return;avg+=(d-avg)*.05;if(avg<.036){slow=0;return}if((slow+=d)<3)return;slow=0;avg=.03;if(!lv++){this.setPixelRatio(Math.min(1.25,this.getPixelRatio()));return}if(lv===2){this.shadowMap.enabled=false;s.traverse(o=>{for(const m of[].concat(o.material||[]))m.needsUpdate=true})}};
this.render=(s,c)=>{if(!busy&&s.isScene&&!this.getRenderTarget()){if(auto)ease(s);if(!this.shadowMap.enabled&&this.shadowMap.was){if(s.environment===env)s.environment=null}else if(!s.environment){if(!env&&env!==0){busy=1;try{const p=new T.PMREMGenerator(this);env=p.fromEquirectangular(sky()).texture;p.dispose()}catch(e){env=0}busy=0}if(env)s.environment=env}if(this.shadowMap.enabled)this.shadowMap.was=1}if(!busy&&s.isScene&&s.children.length>3&&!seen.has(s)){seen.add(s);try{this.compile(s,c)}catch(e){}}if(!this.vg&&!busy&&s.isScene&&!this.getRenderTarget()&&this.domElement.isConnected&&this.domElement.clientWidth>innerWidth*.8){this.vg=document.createElement('div');this.vg.style.cssText='position:fixed;inset:0;pointer-events:none;background:radial-gradient(ellipse at 50% 46%,rgba(0,0,0,0) 58%,rgba(16,12,40,.24) 100%)';this.domElement.after(this.vg)}const mb=BT_&&!busy&&s.isScene&&s.children.length>3&&!this.getRenderTarget()&&!globalThis.__nb;if(mb)BT_.before(s,c,this.shadowMap.enabled);const q=globalThis.__cam;/* 画到一半出错，也一定要把藏起来的东西放回去 */try{r0.call(this,s,q&&s.isScene&&!this.getRenderTarget()?q(c,s)||c:c)}finally{if(mb)BT_.after()}}}}

export {AnimationMixer} from './life.js';
import {calm7} from './life.js';
/* 剪出「站着」的动作时，顺手把它变圆滑 */
export const AnimationUtils={...T.AnimationUtils,subclip(c,n,...x){const r=T.AnimationUtils.subclip(c,n,...x);return n==='idle'?calm7(r):r}};
