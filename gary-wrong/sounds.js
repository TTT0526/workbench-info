/* 这一关自己的音效（音乐在 music.js，人声在 voice.js） */
import {Snd,lpn,bpn,sweep,sweep2,whistle2,noiseHit,X,pluck} from './snd.js';
import {PI,mix,rnd} from './kit.js';
const env=(t,a,d)=>Math.min(1,t/a)*Math.exp(-Math.max(0,t-a)*d);
Snd.add({
 thunder:[2.2,(a,n,r)=>{for(let i=0;i<r*.05;i++)a[i]+=rnd(-1,1)*1.4*(1-i/(r*.05));lpn(a,r,2.2,t=>2600*X(t,7)+110,t=>9*X(t,2.1)*(.6+.4*Math.sin(t*23+Math.sin(t*7)*3)));sweep(a,r,.5,t=>90*X(t,4)+34,t=>1.1*X(t,6))}],
 zap:[1.5,(a,n,r)=>{let p=0,q=0;for(let i=0;i<n;i++){const t=i/r,g=Math.sin(t*2*PI*17)>-.35?1:.12;p+=(112+18*Math.sin(t*39))/r;q+=(2300+900*Math.sin(t*131))/r;const s=(p%1)*2-1;a[i]+=(Math.sign(s)*.30+s*.3+(Math.random()<.10?rnd(-1,1):0)*.9+Math.sin(q*2*PI)*.10)*g*Math.min(1,(1.5-t)*9)}}],
 launch:[1.3,(a,n,r)=>{bpn(a,r,1.3,t=>380+2100*t*t,.3,t=>.9*env(t,.05,1.6));lpn(a,r,.9,t=>900*X(t,2)+160,t=>6*X(t,3.4));whistle2(a,r,1.25,t=>420+1500*t/1.25,.16)}],
 whistle:[1.15,(a,n,r)=>whistle2(a,r,1.12,t=>1900*Math.pow(.28,t/1.12),.5)],
 pour:[.42,(a,n,r)=>{bpn(a,r,.42,t=>1500+500*Math.sin(t*40),.5,t=>.16*Math.sin(t/.42*PI));for(let i=0;i<7;i++)sweep2(a,r,rnd(.02,.32),.06,t=>rnd(500,900)+t*4200,.11)}],
 drip:[.22,(a,n,r)=>{sweep2(a,r,0,.16,t=>720+t*5200,.6)}],ting:[1.1,(a,n,r)=>{for(const[f,v]of[[2093,1],[4186*1.01,.5],[6271,.25]])sweep(a,r,1.1,t=>f,t=>.34*v*Math.min(1,t*900)*X(t,5+f/2600))}],
 clink:[.5,(a,n,r)=>{for(const[f,v]of[[640,1],[1130,.7],[1790,.5],[2710,.3]])sweep(a,r,.5,t=>f,t=>.3*v*X(t,11+f/300));noiseHit(a,0,.05,.5,.7,70)}],
 squeak:[.34,(a,n,r)=>{let p=0;for(let i=0;i<n;i++){const t=i/r,f=t<.15?mix(620,1250,t/.15):mix(900,540,(t-.15)/.19);p+=f/r;const q=p%1;a[i]+=((q<.28?1:-.4)*.42+rnd(-.06,.06))*Math.sin(Math.min(1,t/.34)*PI)*(t>.14&&t<.165?.1:1)}let l=0;for(let i=0;i<n;i++){l+=(a[i]-l)*.5;a[i]=l}}],
 squeakT:[.5,(a,n,r)=>{let p=0;for(let i=0;i<n;i++){const t=i/r,f=880+240*Math.sin(t*17);p+=f/r*2*PI;a[i]+=Math.sin(p+1.6*Math.sin(p*2.01))*.22*Math.sin(t/.5*PI)*(.5+.5*Math.sin(t*90))}}],
 jet:[1.9,(a,n,r)=>{lpn(a,r,1.9,t=>5200,t=>3.2*env(t,.03,.5)*Math.min(1,(1.9-t)*5));bpn(a,r,1.9,t=>1300+700*Math.sin(t*19),.35,t=>.5*env(t,.03,.4)*Math.min(1,(1.9-t)*5));sweep(a,r,.35,t=>130*X(t,5)+50,t=>.9*X(t,9))}],
 spit:[.5,(a,n,r)=>{bpn(a,r,.5,t=>900+1600*t,.4,t=>.5*Math.sin(Math.min(1,t/.5)*PI)*(.7+.3*Math.sin(t*120)))}],
 cork:[.3,(a,n,r)=>{sweep(a,r,.25,t=>320+900*Math.min(1,t/.03),t=>.9*Math.min(1,t*700)*X(t,22));bpn(a,r,.08,t=>2100,.5,t=>.4*X(t,60))}],
 grow:[.9,(a,n,r)=>{let p=0;for(let i=0;i<n;i++){const t=i/r,f=70+420*Math.pow(t/.9,1.6)+30*Math.sin(t*50);p+=f/r;a[i]+=((p%1)*2-1)*.26*Math.sin(Math.min(1,t/.9)*PI)}let l=0;for(let i=0;i<n;i++){l+=(a[i]-l)*.16;a[i]=l*2}for(let i=0;i<16;i++)noiseHit(a,rnd(.05,.7)*r|0,.05,.5,.35,60)}],
 growl:[.8,(a,n,r)=>{let p=0;for(let i=0;i<n;i++){const t=i/r;p+=(62+26*Math.sin(t*9)+12*Math.sin(t*61))/r;a[i]+=((p%1)*2-1)*.5*Math.sin(t/.8*PI)*(.6+.4*Math.sin(t*170))}let l=0,m=0;for(let i=0;i<n;i++){l+=(a[i]-l)*.12;m+=(l-m)*.3;a[i]=m*2}}],
 chomp:[.5,(a,n,r)=>{lpn(a,r,.2,t=>2600*X(t,18)+150,t=>9*X(t,18));sweep(a,r,.3,t=>190*X(t,13)+48,t=>1.1*X(t,12));for(let i=0;i<5;i++)pluck(a,rnd(.06)*r|0,rnd(500,1100),.09,.4,{bright:.9,damp:.86})}],
 chew:[.26,(a,n,r)=>{lpn(a,r,.24,t=>1100*X(t,8)+200,t=>5*env(t,.03,15));bpn(a,r,.2,t=>500+900*t,.3,t=>.4*env(t,.02,16))}],
 wind:[3.6,(a,n,r)=>{bpn(a,r,3.6,t=>420+420*Math.sin(Math.min(1,t/3.2)*PI)+120*Math.sin(t*5),.14,t=>.34*Math.sin(Math.min(1,t/3.6)*PI));lpn(a,r,3.6,t=>500,t=>1.3*Math.sin(Math.min(1,t/3.6)*PI))}],
 huff:[.8,(a,n,r)=>{bpn(a,r,.8,t=>900-500*t,.5,t=>.34*Math.sin(Math.min(1,t/.8)*PI));let p=0,l=0;for(let i=0;i<n;i++){const t=i/r;p+=(118-50*t)/r;l+=(((p%1)*2-1)-l)*.07;a[i]+=l*.9*Math.sin(t/.8*PI)}}],
 bloom:[.9,(a,n,r)=>{for(let i=0;i<6;i++)sweep2(a,r,.06+i*.11,.16,t=>380+i*130+t*900,.42)}],
 sniff:[.5,(a,n,r)=>{for(const s of[0,.24])for(let i=0;i<.2*r;i++){const t=i/r;a[(s*r|0)+i]+=rnd(-1,1)*.35*Math.sin(t/.2*PI)}let l=0;for(let i=0;i<n;i++){l+=(a[i]-l)*.4;a[i]-=l*.6}}],
 achoo:[.6,(a,n,r)=>{bpn(a,r,.5,t=>3200*X(t,4)+900,.45,t=>.9*env(t,.012,7));sweep(a,r,.3,t=>760*X(t,4)+200,t=>.5*env(t,.01,11))}],
 bonk:[.45,(a,n,r)=>{pluck(a,0,196,.42,1.3,{bright:.75,damp:.965});sweep(a,r,.2,t=>240*X(t,10)+90,t=>.9*X(t,18));bpn(a,r,.05,t=>1400,.4,t=>.6*X(t,70))}],
 slam:[.7,(a,n,r)=>{sweep(a,r,.6,t=>120*X(t,7)+40,t=>1.2*X(t,7));lpn(a,r,.25,t=>1700*X(t,10)+140,t=>7*X(t,15))}],
 rew:[.95,(a,n,r)=>{let p=0;for(let i=0;i<n;i++){const t=i/r,f=500+1700*Math.sin(t/.95*PI)+200*Math.sin(t*70);p+=f/r;a[i]+=(((p%1)<.5?1:-1)*.10+rnd(-.16,.16)*(.4+.6*Math.abs(Math.sin(t*60))))*Math.min(1,t*20)*Math.min(1,(.95-t)*12)}}],
});
export {Snd};
