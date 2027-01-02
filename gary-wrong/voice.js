/* ---------- Gary 的声音（暂时用代码做的） ----------
   做法：喉咙的嗡声，经过嘴形的共鸣，再加一点气。最后要换成真人录音的话：
   把录音放进 VOICE_FILES，名字一样就会自动用录音，不用改别的地方。 */
import {PI,cl,mix} from './kit.js';
export const VOICE_FILES={/* 例：aiyo:'data:audio/mp3;base64,…' */};
const F={a:[760,1180,2500,1],o:[520,860,2400,.95],e:[520,1300,2400,.9],E:[600,1750,2500,.9],i:[300,2150,2900,.75],u:[330,800,2250,.8],m:[240,950,2100,.42],n:[250,1400,2300,.42]};
/* 每个音：[嘴形起, 嘴形终, 秒, 音高起, 音高终, 响, 气声, 开头子音] */
export const LINES={
 hum:['嗯？',[['m','m',.12,96,104,.7,.1],['m','m',.24,104,172,.8,.1]]],
 hmph:['哼！',[['m','m',.05,120,135,.5,.5,'h'],['m','m',.26,138,84,1,.25]]],
 mumble:['嘀咕',[['u','o',.11,104,98,.7,.1,'b'],['a','E',.13,100,112,.8,.1,'g'],['o','m',.12,106,92,.6,.1],['i','e',.1,98,96,.6,.1,'t'],['u','a',.15,94,104,.8,.1,'b'],['o','m',.24,98,76,.6,.15]]],
 mumble2:['又嘀咕',[['e','e',.1,92,100,.6,.1,'g'],['a','o',.16,104,94,.8,.1,'b'],['i','i',.08,98,98,.5,.1,'t'],['o','u',.14,98,86,.7,.1,'g'],['m','m',.2,88,72,.6,.1]]],
 sigh:['唉……',[['a','a',.16,128,122,.7,.5,'h'],['a','i',.5,122,70,.7,.65]]],
 aiyo:['哎哟！',[['a','i',.17,190,255,1,.1],['i','o',.1,255,262,1,.1],['o','o',.34,265,120,1,.15]]],
 oof:['呃！',[['e','o',.17,205,92,1.1,.3]]],
 scream:['啊啊啊！',[['a','a',.18,230,420,1.1,.1],['a','E',.75,440,500,1.2,.12],['a','o',.35,490,170,1,.2]],{vib:9,dep:.05}],
 zap:['被电',[['a','E',.12,260,380,1,.05],['E','a',1.25,390,430,1.2,.05]],{trem:19,dep:.16,vib:23}],
 yelp:['咿！',[['i','i',.22,340,560,1,.05]]],
 smug:['哼哼哼',[['m','m',.1,128,112,.9,.3,'h'],['m','m',.05,90,90,.02,0],['m','m',.1,122,106,.9,.3,'h'],['m','m',.05,90,90,.02,0],['m','m',.2,118,86,.9,.3,'h']]],
 what:['啥？！',[['a','a',.3,135,265,1.1,.1,'s']]],
 cough:['咳咳',[['e','e',.09,120,80,.5,1.6,'h'],['m','m',.13,80,80,.01,0],['e','e',.13,112,74,.5,1.6,'h']]],
 fly:['飞走',[['a','a',.15,260,420,1.1,.1],['a','o',1.35,430,210,1,.12]],{vib:7,dep:.03,fade:1}],
 gulp:['吞口水',[['u','u',.07,170,105,.9,0],['m','m',.06,90,90,.01,0],['u','o',.07,120,190,.7,0]]],
 yes:['对嘛。',[['u','E',.16,118,128,.9,.1,'d'],['m','a',.3,122,84,.9,.15]]],
 brr:['发抖',[['u','u',.9,150,120,.7,.5]],{trem:15,dep:.05,vib:15}],
};
export function renderVoice(name,sr){const[,S,o={}]=LINES[name],tot=S.reduce((s,q)=>s+q[2],0)+.12,n=Math.ceil(tot*sr),out=new Float32Array(n);let ph=0,at=0,sd=name.length*97+7,jit=0,tl=0;const rr=()=>(sd=(sd*16807)%2147483647)/2147483647*2-1;
 const z=[0,0,0,0].map(()=>[0,0]),reson=(k,x,f,bw)=>{const r=Math.exp(-PI*bw/sr),c=2*r*Math.cos(2*PI*f/sr),y=(1-r)*Math.sqrt(1+r*r-2*r*Math.cos(4*PI*f/sr))*x+c*z[k][0]-r*r*z[k][1];z[k][1]=z[k][0];z[k][0]=y;return y};
 const seg=[];for(const q of S){seg.push([at,q]);at+=q[2]}let env=0,cf=null;for(let i=0;i<n;i++){const t=i/sr;let k=0;while(k<seg.length-1&&t>=seg[k+1][0])k++;const[t0,q]=seg[k],u=cl((t-t0)/q[2]),A=F[q[0]],B=F[q[1]],su=u*u*(3-2*u),tf=[0,1,2,3].map(j=>mix(A[j],B[j],su));/* 嘴形慢慢变 */if(!cf)cf=tf.slice();const g=1-Math.exp(-1/(sr*.014));for(let j=0;j<4;j++)cf[j]+=(tf[j]-cf[j])*g;
  if(i%64===0)jit+=(rr()*.02-jit)*.3;let f0=mix(q[3],q[4],su)*(1+jit+(o.vib?o.dep*Math.sin(t*2*PI*o.vib):.008*Math.sin(t*36)));const old=ph;ph+=f0/sr;const p=ph%1;/* 喉咙：慢慢打开，快快合上 */const op=.62,gl=p<op?.5*(1-Math.cos(PI*p/op)):p<op+.14?Math.cos((p-op)/.14*PI/2):0,dg=gl-tl;tl=gl;/* 低音时沙哑：一下重一下轻 */const cr=f0<105?(Math.floor(ph)%2?.72:1):1;
  let am=q[5]*cf[3]*(t<t0+.02&&k===0?(t-t0)/.02:1);const cons=q[7],ct=t-t0;let nz=rr()*q[6]*.05*(.5+.5*gl);if(cons==='h'&&ct<.07)nz+=rr()*.12*(1-ct/.07);if((cons==='b'||cons==='d'||cons==='g')&&ct<.028)am*=.05;if((cons==='t')&&ct<.035){am*=.1;nz+=rr()*.12*(1-ct/.035)}let hi=0;if(cons==='s'&&ct<.09){am*=.05;hi=rr()*.16*Math.sin(ct/.09*PI)}if(o.trem)am*=.35+.65*(Math.sin(t*2*PI*o.trem)>-.2?1:.15);if(o.fade)am*=1-.85*t/tot;const end=Math.min(1,(tot-.1-t)/.05);env+=((end>0?am*end:0)-env)*.01;
  const x=dg*9*cr*env+nz*Math.max(.25,env);let y=reson(0,x,cf[0],90)+reson(1,x,cf[1],120)*.75+reson(2,x,cf[2],190)*.4+reson(3,x,3400,260)*.16;out[i]=Math.tanh(y*1.6)+hi*.5}
 let pk=1e-4,ss=0;for(const v of out){pk=Math.max(pk,Math.abs(v));ss+=v*v}const G=Math.min(.95/pk,.3/Math.sqrt(ss/n));for(let i=0;i<n;i++)out[i]*=G*Math.min(1,(n-i)/400);return out}
