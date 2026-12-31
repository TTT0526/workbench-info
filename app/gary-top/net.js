/* ---------- 两个人对战的连线 ----------
   两台手机用同一个种子各自算同一场，只传「第几格按了绝招／加油」。
   对方按的消息晚到，就退回那一格重新算一遍，所以自己这边按下去马上有反应，两边最后看到的一样。
   胜负由房主说了算。全部经过 Firebase，看不到彼此的 IP。 */
import {step,snap,DT} from './rules.js';
export {link} from '../link.js';
export {RK,rkOf,rkWin,rkLose} from '../match.js';
const END={out:1,burst:1,stop:1,end:1},HB=130;
export function session(B0,me,key,send,now=()=>performance.now()){let B=B0,K=[snap(B)],I=[],mine=[],seen=new Set(),rn=0,rt=now(),hold=[],shown=0,ls=0,hot=0,wq=0,fin=0;
 const add=(n,w,k)=>{const q=w*1e7+n*4+k;if(seen.has(q))return 0;seen.add(q);I.push([n,w,k]);return 1},at=n=>{let L=null;for(const i of I)if(i[0]===n)(L=L||[]).push([i[1],i[2]]);/* 两边刚好同一格按：次序要一样 */if(L&&L[1])L.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);return L};
 const one=()=>{step(B,at(B.n+1));if(B.n%12===0){K.push(snap(B));if(K.length>60)K.shift()}};
 /* 退回第 n 格之前，照着所有人的按键重算到现在 */
 const back=n=>{const to=B.n;let i=K.length-1;while(i>0&&K[i].n>=n)i--;K.length=i+1;const o=B;B=snap(K[i]);const ev=[];while(B.n<to){one();for(const e of B.ev)if(e.e==='ult'&&e.n>=n||e.e==='cheer'&&e.n>=n||END[e.e])ev.push(e);B.ev.length=0}hold=hold.filter(e=>e.n<n);for(const e of ev)if(END[e.e])hold.push(e);return{o,ev:ev.filter(e=>!END[e.e]&&e.p!==me)}};
 return{get B(){return B},get gap(){return now()-rt},get rn(){return rn},key,
  press(k){const n=B.n+1;if(B.end||mine.length>14)return;add(n,me,k);mine.push([n,k]);hot=1},
  /* 对方的消息：[场次, 他算到第几格, 他按过的全部] */
  recv(m){if(!Array.isArray(m)||m[0]!==key||!(m[1]>=rn)||!Array.isArray(m[2]))return null;rn=m[1];rt=now();let lo=1e9;for(const i of m[2].slice(0,20)){const n=i[0]|0,k=i[1]===2?2:1;if(n>0&&n<20000&&add(n,1-me,k)&&n<=B.n)lo=Math.min(lo,n)}return lo<1e9?back(lo):null},
  /* 走到现在。自己跑太前面就慢一点等他，太后面就追一下 */
  tick(acc,ev){const g=now()-rt;if(fin)return 0;if(g>1500&&!B.end){wq=1;this.flush();return-1}wq=0;const est=rn+Math.min(g,900)*.09,ah=rn?B.n-est:0;let n=0;acc*=ah>26?.84:ah<-26?1.14:1;while(acc>=DT&&n++<16){acc-=DT;if(B.end&&B.n>shown+45)break;one();for(const e of B.ev)END[e.e]?hold.push(e):ev.push(e);B.ev.length=0;if(B.end&&!shown)shown=B.n}
   /* 谁停、谁飞出去这种大事，等对方也算到这里才放出来，不会先倒下又站起来 */if(hold.length){hold.sort((a,b)=>a.n-b.n);while(hold.length&&(rn>=hold[0].n||g>1300)){const e=hold.shift();ev.push(e);if(e.e==='end')fin=1}}if(!B.end)shown=0;this.flush();return acc>.12?0:acc},
  flush(f){const t=now();if(!hot&&!f&&t-ls<HB)return;hot=0;ls=t;send(JSON.stringify([key,B.n,mine]))},
  get waiting(){return wq}}}
/* ---------- 公开找人：排队、配对 ----------
   排队的人各放一张纸条：段位分、时间、版本。后来的人挑一个最接近的，把自己的编号写在对方的纸条上，同时撕掉自己的。
   2.0 换了打法，版本号写 2，不会跟旧版的人配到一起。 */
const AGE=26000,VER=2;
export function findMatch(game,r,cb){const me=Acct.user.uid,P='mq/'+game,T={'.sv':'timestamp'};let dead=0,t0=performance.now(),hb=0,mine=0,to=0,fails=0;const skip=new Set(cb.skip||[]);
 const put=async()=>{await SOC.q('PUT',P+'/'+me,{r:Math.round(r),t:T,v:VER});mine=1;hb=performance.now()};
 const end=(peer,own)=>{dead=1;clearTimeout(to);cb.found(peer.u,peer.r,own)};
 const tick=async()=>{if(dead)return;try{if(!SOC.me)await SOC.card();if(!mine)await put();else if(performance.now()-hb>8000){hb=performance.now();await SOC.q('PATCH',P+'/'+me,{t:T})}if(dead)return;
   const L=await SOC.q('GET',P+'?orderBy="t"&startAt='+(SOC.now()-AGE)+'&limitToLast=60')||{};if(dead)return;const m=L[me];
   if(m&&m.w){const q=L[m.w];end({u:m.w,r:q?q.r:r},1);return}
   if(!m){const x=await SOC.q('GET',P+'/'+me);if(dead)return;if(x&&x.w){end({u:x.w,r},1);return}mine=0}
   const w=(performance.now()-t0)/1000,gap=w<6?150:w<14?400:1e9,ok=k=>k!==me&&!L[k].w&&L[k].v===VER,C=Object.keys(L).filter(k=>ok(k)&&!skip.has(k)&&Math.abs(L[k].r-r)<=gap).sort((a,b)=>Math.abs(L[a].r-r)-Math.abs(L[b].r-r));cb.wait(w,Object.keys(L).filter(ok).length);fails=0;
   for(const k of C.slice(0,3)){if(dead||!mine)break;try{await SOC.q('PATCH',P,{[me]:null,[k+'/w']:me});if(dead){SOC.q('DELETE','mt/'+SOC.pid(me,k)+'/'+me).catch(()=>{});return}mine=0;end({u:k,r:L[k].r},0);return}catch(e){if(e.net)throw e;/* 被别人先挑走，或自己已经被挑中 */const x=await SOC.q('GET',P+'/'+me);if(dead)return;if(x&&x.w){end({u:x.w,r},1);return}if(!x)mine=0}}
  }catch(e){if(dead)return;if(!e.net&&++fails>2){stop();cb.fail(0);return}if(e.net&&++fails>5){stop();cb.fail(1);return}}
  if(!dead)to=setTimeout(tick,1700+Math.random()*900)};
 const stop=()=>{if(dead)return;dead=1;clearTimeout(to);leave(game)};tick();return{stop}}
export const leave=game=>{if(window.Acct&&Acct.user)SOC.q('DELETE','mq/'+game+'/'+Acct.user.uid,undefined,1).catch(()=>{})};
