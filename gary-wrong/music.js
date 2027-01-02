/* ---------- 音乐 ----------
   真的录音，不是代码算的。要换歌，只改下面这一行。v 是音量，once 是只放一次。 */
export const SLOT={
 intro:{file:'silly-intro',v:.55,once:1},
 walk:{file:'unused-shop-loop',v:.4},
 task:{file:'the-builder',v:.42},
};
export const CREDITS=[
 ['Silly Intro','Alexander Nakarada','creatorchords.com','CC BY 4.0'],
 ['Unused Shop Loop',"Steven O'Brien",'steven-obrien.net',''],
 ['The Builder','Kevin MacLeod','incompetech.com','CC BY 4.0'],
];
/* 播放器：换歌会淡入淡出；cut() 是出事那一下马上静掉 */
export class Player{constructor(){this.b={};this.cur=null;this.k='';this.pos={}}
 open(C,out){this.C=C;this.out=out;if(this.k){const k=this.k;this.k='';this.play(k)}}
 async load(k){const s=SLOT[k];if(!s||!this.C)return;if(!this.b[s.file])this.b[s.file]=(async()=>{const m=await import('./music/'+s.file+'.js'),a=atob(m.default),u=new Uint8Array(a.length);for(let i=0;i<a.length;i++)u[i]=a.charCodeAt(i);const b=await new Promise((ok,no)=>{const p=this.C.decodeAudioData(u.buffer,ok,no);p&&p.catch&&p.catch(no)});/* MP3 头尾有一点点空白，循环时跳过 */b.pad=Math.max(0,b.duration-m.dur);b.len=m.dur;return b})().catch(()=>null);return this.b[s.file]}
 stop(f=.25){const c=this.cur;if(!c)return;this.cur=null;const t=this.C.currentTime;this.pos[c.k]=c.s.loop?(c.off+(t-c.t0))%c.len:0;c.g.gain.cancelScheduledValues(t);c.g.gain.setTargetAtTime(0,t,f/3);try{c.s.stop(t+f*2)}catch(_){}}
 cut(){this.k='';if(this.C)this.stop(.03)}
 async play(k,{from}={}){if(k===this.k&&(this.cur||!this.C))return;this.k=k;if(!this.C)return;this.stop(.3);if(!k)return;const b=await this.load(k);if(!b||this.k!==k||this.cur)return;const S=SLOT[k],C=this.C,s=C.createBufferSource(),g=C.createGain(),t=C.currentTime,p=Math.min(.05,b.pad/2),off=from??this.pos[k]??0;s.buffer=b;if(!S.once){s.loop=true;s.loopStart=p;s.loopEnd=Math.min(b.duration,p+b.len)}g.gain.value=0;g.gain.setTargetAtTime(S.v,t,.12);s.connect(g).connect(this.out);s.start(t,p+off);this.cur={k,s,g,t0:t,off,len:b.len}}}
