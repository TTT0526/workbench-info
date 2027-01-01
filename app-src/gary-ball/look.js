/* ---------- 着色和地面：全部自己写的小着色器，比以前轻很多 ---------- */
import * as T from 'three';
/* 离镜头比球近、又正好盖住球的东西，打网点变透明，球永远看得见 */
export const CUT={uB:{value:new T.Vector2()},uR:{value:0},uZ:{value:-1},uP:{value:new T.Vector4()},/* 贴在身边的东西：这个高度以上才变网点；离镜头多近才算挡住 */uQ:{value:new T.Vector2(1e4,-1)}};
/* 共用的光：亮的地方暖、暗的地方偏蓝、边上有一圈亮 */
const LIT=`
	{reflectedLight.directDiffuse*=vec3(1.6,1.52,1.38);reflectedLight.indirectDiffuse*=vec3(.76,.79,.9);
	float gY=dot(viewMatrix[1].xyz,normal);vec3 gd=reflectedLight.directDiffuse+reflectedLight.indirectDiffuse;float lA=dot(diffuseColor.rgb,vec3(.3,.59,.11))+.002,lv=dot(gd,vec3(.3,.59,.11))/lA,sh=1.-smoothstep(.3,1.05,lv);
	vec3 tint=mix(vec3(1.),vec3(.88,.92,1.2),sh)*mix(vec3(.74,.72,.86),vec3(1.),smoothstep(-1.,.15,gY));reflectedLight.directDiffuse*=tint;reflectedLight.indirectDiffuse*=tint;
	vec3 vd=normalize(vViewPosition);float fr=1.-saturate(dot(normal,vd));fr*=fr*fr;
	reflectedLight.directDiffuse+=fr*(1.-smoothstep(.93,.995,gY))*smoothstep(-.35,.6,gY)*(diffuseColor.rgb*.75+.05)*min(lv,1.4);
	vec3 hv=normalize(vd+normalize(uSun));reflectedLight.directDiffuse+=vec3(1.,.96,.86)*pow(saturate(dot(normal,hv)),34.)*SPEC*min(lv,1.);}`;
const uSun={value:new T.Vector3(.4,.8,.5)};export const sunV=(d,cam)=>uSun.value.copy(d).transformDirection(cam.matrixWorldInverse);
function lit(m,o={}){m.onBeforeCompile=s=>{Object.assign(s.uniforms,{uSun},o.cut?CUT:{});s.fragmentShader='uniform vec3 uSun;\n#define SPEC '+(o.spec??.1).toFixed(2)+'\n'+(o.cut?'varying float vK;uniform vec2 uB,uQ;uniform float uR;\n':'')+s.fragmentShader.replace('#include <lights_fragment_end>','#include <lights_fragment_end>'+LIT);
 if(o.cut){s.vertexShader='uniform vec4 uP;uniform vec2 uQ;varying float vK;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvK=1.;\n#ifdef USE_INSTANCING\nif(distance(instanceMatrix[3].xyz,uP.xyz)<uP.w)vK=(instanceMatrix*vec4(position,1.)).y-uP.y-uQ.x;\n#endif');s.fragmentShader=s.fragmentShader.replace('#include <clipping_planes_fragment>','#include <clipping_planes_fragment>\nif(vK>0.&&vViewPosition.z<uQ.y){float q=distance(gl_FragCoord.xy,uB)/uR,k=min(q*q*1.1-.12,mix(.3,9.,smoothstep(.5,.86,vViewPosition.z/uQ.y)));if(k<1.){vec2 g=mod(floor(gl_FragCoord.xy),4.);float th=mod(g.x*2.+g.y*3.+floor(g.y*.5)*2.,8.)/8.;if(th>k)discard;}}')}};m.customProgramCacheKey=()=>'lit'+(o.cut?1:0)+(o.spec??.1);return m}
export const itemMat=()=>lit(new T.MeshLambertMaterial({vertexColors:true}),{cut:1,spec:.12});
export const charMat=()=>lit(new T.MeshLambertMaterial({vertexColors:true}),{spec:.07});
export const mapMat=o=>lit(new T.MeshLambertMaterial(o),{spec:.32});
/* ---------- 地面 ---------- */
const GV=`varying vec3 vW;varying vec3 vN;varying float vF;void main(){vec4 p=modelMatrix*vec4(position,1.);vW=p.xyz;vN=normal;vec4 m=viewMatrix*p;vF=-m.z;gl_Position=projectionMatrix*m;}`;
const GF=`precision highp float;varying vec3 vW;varying vec3 vN;varying float vF;uniform vec3 cA,cB,cR,cS,cX,z0,z1,fC,uL;uniform vec2 uO,fg,uPl;uniform float uT,uZn,uD,uW,uK;
float h1(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
vec3 liquid(vec2 p,float e){float s=clamp(26./uD,.05,1.);vec2 q=p*s*.32;float w=vn(q+uT*.35)+vn(q*1.9-uT*.42)*.6;vec3 c=mix(z0,z1,smoothstep(.45,1.15,w));float l=1.-smoothstep(.0,.07,abs(vn(q*1.4+vec2(uT*.2,-uT*.25))-.5));c+=l*.16*(z1+.3);
 float fo=e*max(s*.9,.16)+vn(p*s*.9+uT*.5)*.9-.35+sin(uT*1.7)*.25;c=mix(mix(vec3(1.),z1,.25),c,smoothstep(.0,.55,fo));return c;}
#ifdef ROAD
float ln(float d,float w,float a){return 1.-smoothstep(w-a,w+a,d);}
#endif
#ifdef TILE
uniform vec4 uP;uniform vec2 uB;uniform float uR,uZ;
#endif
void main(){vec2 p=vW.xz;
#ifdef TILE
 /* 桌子挡住球的时候，那一块变成网点 */if(vF<uZ&&vW.y>uP.y-uP.w*.89+.3){float q=distance(gl_FragCoord.xy,uB)/uR;if(q<1.){vec2 g=mod(floor(gl_FragCoord.xy),4.);float th=mod(g.x*2.+g.y*3.+floor(g.y*.5)*2.,8.)/8.;if(th>q*q*1.1-.12)discard;}}
#endif
 float a=max(fwidth(p.x)+fwidth(p.y),.001),up=step(.6,vN.y);vec3 c;
 float b1=vn(p*.055),b2=vn(p*.21+7.);c=mix(cA,cB,smoothstep(.42,.62,b1*.7+b2*.3));float fine=1.-smoothstep(.12,.5,a);
#ifdef SNOW
 c=mix(cB,cA,smoothstep(.3,.7,vn(p*.09)*.6+vn(p*.31)*.4));c*=1.-.045*smoothstep(.55,.62,vn(p*vec2(.5,1.3)))*(1.-smoothstep(.3,1.2,a));c+=step(.985,h1(floor(p*5.)))*fine*.2;
#elif defined(SAND)
 {float r=sin(p.x*1.1+p.y*2.3+vn(p*.35)*7.);c*=1.+.05*r*(1.-smoothstep(.15,.7,a));vec2 q=p*.16;float k=abs(vn(q+uT*.16)-.5)+abs(vn(q*1.3-uT*.13+4.)-.5);c+=vec3(.55,.8,.75)*(1.-smoothstep(.02,.16,k))*.24;}
#elif defined(DUNE)
 {float r=sin((p.y+sin(p.x*.045)*9.+vn(p*.08)*8.)*.55);c*=1.+.055*r;c*=1.+.035*sin((p.y*1.9+p.x*.5+vn(p*.3)*5.)*2.)*fine;}
#elif defined(CRATER)
 {vec2 g=p/27.,i=floor(g);for(int k=0;k<1;k++){vec2 o=vec2(h1(i),h1(i+9.))*.5+.25;float r=.13+h1(i+3.)*.19,d=length(fract(g)-o);c=mix(c,cB*.78,1.-smoothstep(r*.8,r*.84,d));c=mix(c,cS*.62,smoothstep(r*.84,r*.88,d)*(1.-smoothstep(r,r*1.06,d)));}{vec2 s=p*.8,k=floor(s);float h=h1(k);c+=vec3(.9,.85,1.)*step(.9,h)*(1.-smoothstep(.03,.1+.06*sin(uT*2.+h*90.),length(fract(s)-.5)))*(1.-smoothstep(.12,.5,a))*.8;}}
#elif defined(TILE)
 {vec2 g=floor(p/10.);float k=mod(g.x+g.y,2.);c=mix(cA,cX,k);vec2 f=abs(fract(p/10.)-.5);c=mix(c,vec3(.86,.8,.7),smoothstep(.485-a*.05,.49,max(f.x,f.y)));c*=.96+.08*vn(p*.4);}
#else
 {vec2 g=floor(p*.42);c*=1.+(mod(g.x+g.y,2.)-.5)*.055*(1.-smoothstep(.5,1.6,a));float h=h1(floor(p*9.));c*=1.+fine*((h>.86?.12:0.)-(h<.12?.09:0.));}
#endif
#ifdef ROAD
 {vec2 q=20.-abs(mod(p+320.,40.)-20.);float in_=step(max(abs(p.x),abs(p.y)),317.);q=mix(vec2(20.),q,in_);float d=min(q.x,q.y);c=mix(c,cS,ln(d,4.8,a));c=mix(c,cS*.86,ln(abs(d-3.45),.12,a)*(1.-smoothstep(.2,.8,a)));c=mix(c,cR*(.97+.05*vn(p*.8)),ln(d,3.3,a));
 #ifdef LANE
 vec2 u=q.x<q.y?vec2(q.x,p.y):vec2(q.y,p.x);float v=fract(u.y/7.-uT*.9-abs(u.x)*.09);c=mix(c,vec3(1.,.95,.75),step(d,3.)*smoothstep(.0,.05,v)*(1.-smoothstep(.28,.33,v))*.8);
 #else
 float on=step(d,3.3),X=step(max(q.x,q.y),5.4);float ax=step(q.x,q.y);float al=ax>.5?p.y:p.x;float ds=ln(d,.09,a)*step(fract(al*.25),.45)*(1.-X);c=mix(c,vec3(1.,.95,.84),ds*(1.-smoothstep(.35,1.2,a)));
 float o=ax>.5?p.x:p.y,ot=max(q.x,q.y),z=step(3.75,ot)*step(ot,5.2)*step(d,3.)*step(fract((o+320.)*.96),.52);c=mix(c,vec3(1.,.97,.9),z*(1.-smoothstep(.45,1.4,a)));
 #endif
 }
#endif
 if(up<.5){/* 桌子的侧面 */float s=fract(vW.y*.8);c=mix(cS*.92,cR,.55+.25*vn(vec2(vW.x+vW.z,vW.y*5.)*vec2(.35,1.)));c*=.72+.12*smoothstep(-2.,8.,vW.y);}
#ifdef FLAT
 float e=length(p-uO)-uZn,bd=max(abs(p.x),abs(p.y))-320.;
 #ifdef TILE
 e=vW.y>7.?e:-99.;
 #else
 e=max(e,bd);
 #endif
 if(e>-1.5){float m=smoothstep(-.35*max(1.,a*2.),.0,e+vn(p*.14+uT*.12)*1.3-.6);c=mix(c,liquid(p,e),m);}
 else c=mix(c,mix(z0,vec3(1.),.3),(1.-smoothstep(0.,min(16.,uD*.13),-e))*.5*uK);
#endif
 c*=uL;gl_FragColor=vec4(c,1.);
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
 gl_FragColor.rgb=mix(gl_FragColor.rgb,fC,smoothstep(fg.x,fg.y,vF));}`;
const WF=GF.slice(0,GF.indexOf('#ifdef ROAD'))+`uniform float uA;void main(){vec2 p=vW.xz;vec3 c=liquid(p,40.)*uL;gl_FragColor=vec4(c,uA);
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
 gl_FragColor.rgb=mix(gl_FragColor.rgb,fC,smoothstep(fg.x,fg.y,vF));}`;
export const GU={cA:{value:new T.Color()},cB:{value:new T.Color()},cR:{value:new T.Color()},cS:{value:new T.Color()},cX:{value:new T.Color()},z0:{value:new T.Color()},z1:{value:new T.Color()},fC:{value:new T.Color()},uL:{value:new T.Color(1,1,1)},uO:{value:new T.Vector2()},fg:{value:new T.Vector2(30,200)},uPl:{value:new T.Vector2()},uT:{value:0},uZn:{value:999},uD:{value:10},uW:{value:0},uK:{value:0},uA:{value:.86}};
const DEFS={road:{ROAD:1,FLAT:1},lane:{ROAD:1,LANE:1,FLAT:1},snow:{SNOW:1,FLAT:1},sand:{SAND:1,FLAT:1},dune:{DUNE:1,FLAT:1},crater:{CRATER:1,FLAT:1},tile:{TILE:1,FLAT:1}};
/* hole：黑洞那一关，地上会挖洞，洞的地方不画地 */
export function groundMat(M,hole){const m=new T.ShaderMaterial({uniforms:{...GU,...CUT},vertexShader:GV,fragmentShader:GF,defines:{...DEFS[M.gs]}});if(hole){m.stencilWrite=true;m.stencilFunc=T.NotEqualStencilFunc;m.stencilRef=1;m.stencilZPass=m.stencilFail=m.stencilZFail=T.KeepStencilOp}return m}
export const waterMat=()=>new T.ShaderMaterial({uniforms:GU,vertexShader:GV,fragmentShader:WF,transparent:true,depthWrite:false});
/* 天空：上深下浅 */
export const skyMat=()=>new T.ShaderMaterial({uniforms:{a:{value:new T.Color()},b:{value:new T.Color()},s:{value:0}},side:T.BackSide,depthWrite:false,vertexShader:'varying vec3 v;void main(){v=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`varying vec3 v;uniform vec3 a,b;uniform float s;float h(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}void main(){vec3 d=normalize(v);float y=clamp(d.y,0.,1.);vec3 c=mix(b,a,pow(y,.6));if(s>.5&&d.y>0.){vec2 q=vec2(atan(d.z,d.x)*60.,asin(d.y)*70.);c+=step(.988,h(floor(q)))*smoothstep(.42,.1,length(fract(q)-.5))*.9;}gl_FragColor=vec4(c,1.);
 #include <colorspace_fragment>
 }`});
/* 影子：一片软软的椭圆，几千个一次画完 */
export const shadowMat=()=>new T.ShaderMaterial({transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2,uniforms:{fg:GU.fg,uC:{value:new T.Color(0x141a44)},uA:{value:.4}},vertexShader:'varying vec2 u;varying float f;void main(){u=position.xz;vec4 p=modelViewMatrix*instanceMatrix*vec4(position,1.);f=-p.z;gl_Position=projectionMatrix*p;}',fragmentShader:'varying vec2 u;varying float f;uniform vec2 fg;uniform vec3 uC;uniform float uA;void main(){float d=dot(u,u);if(d>1.)discard;gl_FragColor=vec4(uC,uA*(1.-smoothstep(.35,1.,d))*(1.-smoothstep(fg.x,fg.y,f)));}'});
/* 洞：里面的墙，越深越黑 */
export const holeMat=()=>{const m=new T.ShaderMaterial({side:T.BackSide,uniforms:{cR:GU.cR,cS:GU.cS,uL:GU.uL},vertexShader:'attribute vec3 iC;varying vec3 v;varying vec3 c;void main(){v=position;c=iC;gl_Position=projectionMatrix*modelViewMatrix*instanceMatrix*vec4(position,1.);}',fragmentShader:`varying vec3 v;varying vec3 c;uniform vec3 cR,cS,uL;void main(){float y=-v.y;float a=atan(v.z,v.x);vec3 k=mix(cS*.9,vec3(.42,.27,.16),smoothstep(.03,.05,y));k=mix(k,vec3(.31,.19,.13),smoothstep(.26,.28,y+sin(a*7.)*.025));k=mix(k,vec3(.2,.12,.12),smoothstep(.52,.55,y+sin(a*5.+2.)*.03));k*=.82+.18*sin(a*3.+1.2);k*=1.-smoothstep(.0,.95,y)*.92;k+=c*.12*(1.-smoothstep(0.,.4,y));gl_FragColor=vec4(k*uL,1.);
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
 }`});m.stencilWrite=true;m.stencilFunc=T.EqualStencilFunc;m.stencilRef=1;return m};
export const cutMat=()=>{const m=new T.MeshBasicMaterial({colorWrite:false,depthWrite:false,depthTest:false});m.stencilWrite=true;m.stencilFunc=T.AlwaysStencilFunc;m.stencilRef=1;m.stencilZPass=T.ReplaceStencilOp;return m};
/* 漩涡、流沙：转的一片 */
export const swirlMat=()=>new T.ShaderMaterial({transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-1,uniforms:{uT:GU.uT,a:{value:new T.Color()},b:{value:new T.Color()}},vertexShader:'varying vec2 u;void main(){u=position.xz;gl_Position=projectionMatrix*modelViewMatrix*instanceMatrix*vec4(position,1.);}',fragmentShader:'varying vec2 u;uniform float uT;uniform vec3 a,b;void main(){float d=length(u);if(d>1.)discard;float s=sin(atan(u.y,u.x)*3.+d*13.+uT*4.);vec3 c=mix(a,b,smoothstep(-.5,.7,s)*(1.-d*.4));c*=.55+.45*smoothstep(0.,.45,d);gl_FragColor=vec4(c,(1.-smoothstep(.72,1.,d))*.9);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n}'});
/* ---------- 球皮：现画的贴图。基础的几个免费，其他先收起来慢慢出 ---------- */
export const BALLS=[['orange','橘子球',1],['melon','西瓜球',1],['bask','篮球',1],['tennis','毛线球',1],['snow','大雪球',1],['donut','甜甜圈球',1],['earth','地球',0],['disco','迪斯科球',0],['lava','岩浆球',0],['candy','彩虹糖球',0],['dino','恐龙蛋球',0],['neon','霓虹球',0],['gal','银河球',0],['gold','冠军金球',0],['hole','黑洞球',0],['rain','彩虹神球',0],['sun','太阳球',0]].map(([k,n,f])=>({k,n,f}));
const TX={};export function skinCv(k){if(TX[k])return TX[k];const c=document.createElement('canvas');c.width=512;c.height=256;const x=c.getContext('2d'),R_=(a,b,w,h,s)=>{x.fillStyle=s;x.fillRect(a,b,w,h)},D_=(a,b,r,s,e=1)=>{x.fillStyle=s;for(const o of[-512,0,512]){x.beginPath();x.ellipse(a+o,b,r,r*e,0,0,7);x.fill()}};let sd=7;const rr=()=>(sd=sd*48271%2147483647)/2147483647;
  if(k==='orange'){R_(0,0,512,256,'#ff9626');for(let i=0;i<900;i++)D_(rr()*512,rr()*256,1.4+rr()*1.4,rr()<.5?'#ee7f12':'#ffab4a');for(let i=0;i<8;i++){x.strokeStyle='#ffb35c';x.lineWidth=5;x.beginPath();x.moveTo(i*64,0);x.lineTo(i*64,256);x.stroke()}R_(0,0,512,12,'#4d9a43')}
  else if(k==='melon'){R_(0,0,512,256,'#5cb85a');for(let i=0;i<9;i++){x.fillStyle='#2f7a3c';x.beginPath();for(let y=0;y<=256;y+=8)x.lineTo(i*57+Math.sin(y/14+i)*8,y);for(let y=256;y>=0;y-=8)x.lineTo(i*57+24+Math.sin(y/11+i*2)*8,y);x.fill()}}
  else if(k==='bask'){R_(0,0,512,256,'#e8762c');for(let i=0;i<1400;i++)D_(rr()*512,rr()*256,1.2,'#d4621c');x.strokeStyle='#2b2026';x.lineWidth=7;for(const p of[0,128,256,384,512]){x.beginPath();x.moveTo(p,0);x.lineTo(p,256);x.stroke()}x.beginPath();x.moveTo(0,128);x.lineTo(512,128);x.stroke()}
  else if(k==='donut'){R_(0,0,512,256,'#e0a45c');x.fillStyle='#ff8fc0';x.beginPath();x.moveTo(0,0);for(let i=0;i<=512;i+=8)x.lineTo(i,150+Math.sin(i/512*6.283*7)*16);x.lineTo(512,0);x.fill();for(let i=0;i<120;i++){x.save();x.translate(rr()*512,rr()*135);x.rotate(rr()*3);R_(-7,-2.4,14,5,['#fff','#ffd54a','#6ad0ff','#8ae06a'][i%4]);x.restore()}}
  else if(k==='tennis'){R_(0,0,512,256,'#b45ad8');x.lineWidth=5;for(let i=0;i<70;i++){x.strokeStyle=['#c878ea','#9a40c0','#dc9af4'][i%3];x.beginPath();const y=rr()*256,s=(rr()-.5)*220;x.moveTo(0,y);x.bezierCurveTo(170,y+s,340,y-s,512,y);x.stroke()}}
  else if(k==='snow'){R_(0,0,512,256,'#f4faff');for(let i=0;i<150;i++)D_(rr()*512,rr()*256,6+rr()*22,rr()<.5?'rgba(196,222,244,.35)':'rgba(255,255,255,.7)')}
  else if(k==='disco'){for(let i=0;i<32;i++)for(let j=0;j<16;j++){const v=rr();R_(i*16,j*16,15,15,v<.12?'#ff7ad0':v<.24?'#7ae0ff':v<.34?'#ffe07a':`hsl(230,20%,${55+rr()*40}%)`)}}
  else if(k==='earth'){R_(0,0,512,256,'#3a8ee0');for(const[a,b,w,h]of[[90,80,52,40],[130,165,26,48],[270,75,40,30],[280,140,34,48],[370,80,78,44],[430,175,30,20]])for(let i=0;i<14;i++)D_(a+(rr()-.5)*w*1.5,b+(rr()-.5)*h*1.5,10+rr()*16,rr()<.7?'#58b85a':'#c9b868',.8);R_(0,0,512,20,'#f4fbff');R_(0,238,512,18,'#f4fbff');for(let i=0;i<26;i++)D_(rr()*512,rr()*256,10+rr()*20,'rgba(255,255,255,.5)',.35)}
  else if(k==='lava'){R_(0,0,512,256,'#3a2430');x.lineWidth=6;for(let i=0;i<46;i++){x.strokeStyle=rr()<.6?'#ff6a1e':'#ffc93a';x.beginPath();let a=rr()*512,b=rr()*256;x.moveTo(a,b);for(let j=0;j<5;j++){a+=(rr()-.5)*80;b+=(rr()-.5)*60;x.lineTo(a,b)}x.stroke()}}
  else if(k==='gold'){const g=x.createLinearGradient(0,0,0,256);g.addColorStop(0,'#fff2b0');g.addColorStop(.5,'#f5b81e');g.addColorStop(1,'#c47a08');x.fillStyle=g;x.fillRect(0,0,512,256);x.fillStyle='#fff6cc';for(let i=0;i<8;i++)for(const y of[70,186]){x.save();x.translate(i*64+(y>100?32:0)+16,y);x.beginPath();for(let j=0;j<10;j++){const r=j%2?8:20,a=j*.6283;x.lineTo(Math.sin(a)*r,-Math.cos(a)*r)}x.fill();x.restore()}R_(0,120,512,4,'#fff0a8');R_(0,132,512,4,'#fff0a8')}
  else if(k==='hole'){R_(0,0,512,256,'#0a0614');for(let i=0;i<90;i++){x.strokeStyle=['rgba(255,150,60,.55)','rgba(255,90,170,.4)','rgba(255,220,150,.6)'][i%3];x.lineWidth=1+rr()*3;x.beginPath();const y=128+(rr()-.5)*(rr()<.6?50:120);x.moveTo(0,y);x.bezierCurveTo(170,y+26,340,y-26,512,y);x.stroke()}for(let i=0;i<200;i++)D_(rr()*512,rr()*256,.6+rr()*1.4,'#cfc2ff')}
  else if(k==='candy'){for(let i=0;i<16;i++){x.fillStyle=['#ff6a9a','#fff6fa','#ffd84a','#fff6fa','#6ad8ff','#fff6fa','#8ae07a','#fff6fa'][i%8];x.beginPath();for(let y=0;y<=256;y+=8)x.lineTo(i*32+Math.sin(y/40)*26,y);for(let y=256;y>=0;y-=8)x.lineTo(i*32+33+Math.sin(y/40)*26,y);x.fill()}}
  else if(k==='dino'){R_(0,0,512,256,'#fff0cf');for(let i=0;i<46;i++)D_(rr()*512,20+rr()*216,9+rr()*17,rr()<.7?'#5cb85a':'#3f9a4a',.85)}
  else if(k==='neon'){R_(0,0,512,256,'#120a2c');x.lineWidth=5;for(let i=0;i<17;i++){x.strokeStyle=['#ff4ab0','#4ae8ff','#b06aff'][i%3];x.beginPath();x.moveTo(i*32,0);x.lineTo(i*32,256);x.stroke()}for(let i=1;i<8;i++){x.strokeStyle=['#4ae8ff','#ff4ab0'][i%2];x.beginPath();x.moveTo(0,i*32);x.lineTo(512,i*32);x.stroke()}}
  else if(k==='rain'){for(let i=0;i<256;i++)R_(0,i,512,1.5,`hsl(${i/256*360},95%,62%)`);for(let i=0;i<140;i++)D_(rr()*512,rr()*256,1+rr()*3,'#fff')}
  else if(k==='sun'){R_(0,0,512,256,'#ffb01e');for(let i=0;i<150;i++)D_(rr()*512,rr()*256,8+rr()*24,['rgba(255,90,20,.4)','rgba(255,240,130,.5)','rgba(255,140,20,.4)'][i%3])}
  else{const g=x.createLinearGradient(0,0,512,256);g.addColorStop(0,'#2a1a6a');g.addColorStop(.35,'#7a2fb0');g.addColorStop(.65,'#2a4ac0');g.addColorStop(1,'#2a1a6a');x.fillStyle=g;x.fillRect(0,0,512,256);for(let i=0;i<40;i++)D_(rr()*512,rr()*256,14+rr()*34,['rgba(255,120,210,.16)','rgba(110,200,255,.16)'][i%2]);for(let i=0;i<360;i++)D_(rr()*512,rr()*256,.7+rr()*1.9,rr()<.8?'#fff':'#ffe07a')}
 return TX[k]=c}
const SM={};export function skinMat(k){if(SM[k])return SM[k];const t=new T.CanvasTexture(skinCv(k));t.colorSpace=T.SRGBColorSpace;t.wrapS=T.RepeatWrapping;t.anisotropy=4;const g=/lava|gal|gold|hole|disco|neon|rain|sun/.test(k);const m=mapMat({map:t});if(g){m.emissive=new T.Color(0xffffff);m.emissiveMap=t;m.emissiveIntensity=k==='disco'||k==='gold'?.25:k==='hole'?.8:.5}return SM[k]=m}
/* 段位的小图：弹珠 → 乒乓球 → 足球 → 大西瓜 → 雪球 → 小行星 → 木星 → 太阳 */
export function rankPic(i){const c=document.createElement('canvas');c.width=c.height=112;const x=c.getContext('2d'),D=(a,b,r,s)=>{x.fillStyle=s;x.beginPath();x.arc(a,b,r,0,7);x.fill()};x.save();x.beginPath();x.arc(56,56,i===7?42:54,0,7);x.clip();const F=s=>{x.fillStyle=s;x.fillRect(0,0,112,112)};
 if(i===0){F('#3a9ae8');x.lineWidth=13;for(const[s,o]of[['#ffd84a',0],['#ff6a5a',22]]){x.strokeStyle=s;x.beginPath();x.moveTo(8+o,100);x.bezierCurveTo(20+o,40,70+o,80,88+o*.6,6);x.stroke()}}
 else if(i===1){F('#fff6e6');x.strokeStyle='#f0d8b0';x.lineWidth=3;x.beginPath();x.arc(20,60,60,-1,1);x.stroke();x.fillStyle='#f0801a';x.font='900 26px system-ui';x.textAlign='center';x.fillText('★',60,66)}
 else if(i===2){F('#ffffff');const p=(a,b,r)=>{x.fillStyle='#26222e';x.beginPath();for(let k=0;k<5;k++)x.lineTo(a+Math.sin(k*1.2566)*r,b-Math.cos(k*1.2566)*r);x.fill()};p(56,56,17);x.strokeStyle='#26222e';x.lineWidth=3;for(let k=0;k<5;k++){const a=k*1.2566,u=Math.sin(a),v=-Math.cos(a);x.beginPath();x.moveTo(56+u*17,56+v*17);x.lineTo(56+u*36,56+v*36);x.stroke();p(56+u*50,56+v*50,15)}}
 else if(i===3)x.drawImage(skinCv('melon'),0,0,230,256,0,0,112,112);else if(i===4){F('#eef7ff');for(const[a,b,r]of[[30,34,12],[74,30,9],[58,66,15],[26,80,9],[88,74,11]])D(a,b,r,'#cfe4f6')}
 else if(i===5){F('#9a8f98');for(const[a,b,r]of[[34,36,13],[76,44,10],[52,78,15],[84,82,7],[22,68,7]]){D(a,b,r,'#6f6572');D(a+2,b+2,r*.75,'#857a86')}}
 else if(i===6){for(let k=0;k<9;k++){x.fillStyle=['#e8b488','#c88458','#f2d0a8','#b8704a'][k%4];x.fillRect(0,k*13,112,13)}x.fillStyle='#d8482c';x.beginPath();x.ellipse(74,72,15,9,0,0,7);x.fill()}
 else{x.restore();x.save();for(let k=0;k<12;k++){x.save();x.translate(56,56);x.rotate(k*.5236);x.fillStyle='#ff8a1e';x.beginPath();x.moveTo(-9,-38);x.lineTo(0,-55);x.lineTo(9,-38);x.fill();x.restore()}D(56,56,41,'#ffb81e');D(42,50,5,'#7a3206');D(70,50,5,'#7a3206');x.strokeStyle='#7a3206';x.lineWidth=5;x.beginPath();x.arc(56,58,16,.5,2.6);x.stroke()}
 x.restore();if(i<7){x.beginPath();x.arc(56,56,54,0,7);x.save();x.clip();const g=x.createRadialGradient(38,32,6,56,56,60);g.addColorStop(0,'rgba(255,255,255,.7)');g.addColorStop(.4,'rgba(255,255,255,0)');g.addColorStop(1,'rgba(20,10,40,.4)');x.fillStyle=g;x.fillRect(0,0,112,112);x.restore()}return c.toDataURL()}
