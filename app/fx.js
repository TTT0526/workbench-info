/* 画面底层：所有游戏的 three 都从这里拿。一次加上手绘质感、边缘光、彩色阴影、环境反光和调色。
   原本的游戏代码不用改；手机跑不动、游戏自己关掉阴影时，反光也会跟着关。 */
import * as T from './gary/three.module.min.js';
export * from './gary/three.module.min.js';
const C=T.ShaderChunk,rep=(s,a,b)=>{if(!s.includes(a))throw Error('fx '+a);return s.replace(a,()=>b)};
/* 细节：vO 是物体自己的坐标（算上缩放），所以会动的东西花纹不会滑 */
const VP=`varying vec3 vO;\n`,VM=`
	{vec3 oS=vec3(length(modelMatrix[0].xyz),length(modelMatrix[1].xyz),length(modelMatrix[2].xyz));
	#ifdef USE_INSTANCING
	oS*=vec3(length(instanceMatrix[0].xyz),length(instanceMatrix[1].xyz),length(instanceMatrix[2].xyz));
	#endif
	vO=position*oS;}`;
const FP=`varying vec3 vO;
float gN(vec3 p){return sin(p.x*1.1+sin(p.y*1.7+p.z*.6)*1.3)*sin(p.z*1.3+sin(p.x*.9+1.7)*1.4+p.y*.8);}
float gH(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
`;
const F1=`
	float gY=dot(viewMatrix[1].xyz,normal);
	#if !defined(USE_SKINNING)&&!defined(USE_MAP)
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
	float wd=smoothstep(.0,.05,a.r-a.g)*smoothstep(.0,.03,a.g-a.b)*smoothstep(.45,.7,sat)*(1.-smoothstep(.16,.4,mx));
	if(wd>0.)n+=wd*k1*gN(vO*vec3(3.,15.,15.))*.16;
	diffuseColor.rgb*=1.+n;}
	#endif`;
const F2=`
	{vec3 d=reflectedLight.directDiffuse+reflectedLight.indirectDiffuse;float lA=dot(diffuseColor.rgb,vec3(.3,.59,.11))+.002,lv=dot(d,vec3(.3,.59,.11))/lA,sh=1.-smoothstep(.3,1.05,lv);
	vec3 tint=mix(vec3(1.),vec3(.88,.92,1.2),sh)*mix(vec3(.74,.72,.86),vec3(1.),smoothstep(-1.,.15,gY));
	reflectedLight.directDiffuse*=tint;reflectedLight.indirectDiffuse*=tint;
	float fr=1.-saturate(dot(normal,normalize(vViewPosition)));fr*=fr*fr;
	float flat_=smoothstep(.93,.995,gY);
	reflectedLight.directDiffuse+=fr*(1.-flat_)*smoothstep(-.35,.6,gY)*(diffuseColor.rgb*.75+.05)*vec3(1.05,1.,.95)*min(lv,1.4);
	#ifdef USE_ENVMAP
	reflectedLight.indirectSpecular*=(.55+.45*fr)*(1.-.7*flat_*step(.55,roughnessFactor))*clamp(lv*1.1,.25,1.2);
	#endif
	}`;
for(const k of['standard','physical']){const L=T.ShaderLib[k];
 L.vertexShader=rep(rep(L.vertexShader,'void main() {',VP+'void main() {'),'#include <fog_vertex>','#include <fog_vertex>'+VM);
 L.fragmentShader=rep(rep(rep(L.fragmentShader,'void main() {',FP+'void main() {'),'#include <normal_fragment_maps>','#include <normal_fragment_maps>'+F1),'#include <lights_fragment_end>','#include <lights_fragment_end>'+F2)}
/* 环境图只拿来反光，不加亮整个场景 */
C.lights_fragment_maps=rep(C.lights_fragment_maps,'iblIrradiance += getIBLIrradiance( geometryNormal );','');
/* 调色：颜色更饱满，暗部干净 */
C.tonemapping_pars_fragment=rep(C.tonemapping_pars_fragment,`color = ACESOutputMat * color;
	return saturate( color );`,`color = saturate( ACESOutputMat * color );
	float gLm=dot(color,vec3(.3,.59,.11));color=max(vec3(0.),mix(vec3(gLm),color,1.17));
	return saturate(mix(color,color*color*(3.-2.*color),.16)*1.03);`);
/* 天空、地面和两盏柔光灯，画成一张小图拿来反射 */
let eq=null;function sky(){if(eq)return eq;const w=128,h=64,d=new Float32Array(w*h*4);for(let y=0;y<h;y++)for(let x=0;x<w;x++){const v=y/(h-1)*2-1,u=x/w,i=(y*w+x)*4;let c;if(v>0){const t=Math.pow(v,.55);c=[1.15-.75*t,1.08-.42*t,.95+.25*t]}else{const t=Math.min(1,-v*3);c=[1.0-.62*t,.86-.52*t,.68-.42*t]}
 const s=(cu,cv,ru,rv,p)=>{const a=Math.min(Math.abs(u-cu),1-Math.abs(u-cu))/ru,b=Math.abs(v-cv)/rv,m=Math.max(0,1-Math.max(a,b)**4);c=c.map((q,j)=>q+m*p[j])};s(.2,.62,.09,.2,[9,8.2,6.6]);s(.68,.5,.06,.26,[3.6,4.4,6]);d.set([...c,1],i)}
 eq=new T.DataTexture(d,w,h,T.RGBAFormat,T.FloatType);eq.mapping=T.EquirectangularReflectionMapping;eq.magFilter=eq.minFilter=T.LinearFilter;eq.needsUpdate=true;return eq}
export class WebGLRenderer extends T.WebGLRenderer{constructor(o){super(o);const r0=this.render;let env=null,busy=0;this.render=(s,c)=>{if(!busy&&s.isScene&&!this.getRenderTarget()){if(!this.shadowMap.enabled&&this.shadowMap.was){if(s.environment===env)s.environment=null}else if(!s.environment){if(!env&&env!==0){busy=1;try{const p=new T.PMREMGenerator(this);env=p.fromEquirectangular(sky()).texture;p.dispose()}catch(e){env=0}busy=0}if(env)s.environment=env}if(this.shadowMap.enabled)this.shadowMap.was=1}const q=globalThis.__cam;r0.call(this,s,q&&s.isScene&&!this.getRenderTarget()?q(c,s)||c:c)}}}

export {AnimationMixer} from './life.js';
