/* ---------- 真人 1v1：两台手机各算同一局，只传「第几步在哪里出什么牌」 ----------
   每个人先说好「到第 h 步为止我不会再出牌了」，两边都说好的步数才往前算，所以不会算出不一样的结果。
   每两秒对一次账；不一样，或有人断线回来，就用当家的那边整份重发（ep 是第几版，房主的比较大）。
   这里不碰画面也不碰网络，send 由外面给，node 里可以直接测。 */
import {step,hash,pack,unpack,play} from './rules.js';import {CARDS,CK} from './cards.js';
export const PART=2300,GONE=8;
const ci=k=>k==='mob'?-1:CK[k].i,ck=i=>i<0?'mob':CARDS[i].k,r2=v=>Math.round(v*100)/100;
/* o={me 我的座位, B, send(包), now() 秒, say(状态)} 状态：wait 在等 / ok / bot 电脑接手 / back 对方回来了 / sync 重新对齐 */
export function link(o){const me=o.me,pe=1-me,N={ep:0,B:o.B,H:[14,14],D:12,cn:0,got:0,ack:0,out:[],in:[],hs:{},hp:null,bot:0,left:0,hold:0,snap:null,rx:{},last:o.now(),sq:0,rq:0,em:null,mg:9,pg:9,rate:1,mm:[],st:'',wt:0,bad:0,fin:0};
 const say=s=>{if(N.st!==s){N.st=s;o.say&&o.say(s)}};
 const bump=()=>{N.ep=(N.ep>>1)*2+2+(me===0?1:0)};
 /* 我出牌：排在已经说好的那一步后面 */
 N.play=(k,x,y,s=me)=>{const t=Math.max(N.bot&&!N.hold?N.B.t+1:N.H[me]+1,N.B.t+1);if(s===me||N.bot){const c={n:++N.cn,t,s,k,x:r2(x),y:r2(y)};N.out.push(c);N.in.push(c);return c}};
 /* 还没轮到的牌（介面要先扣掉橘子汁） */N.pend=s=>N.in.filter(c=>c.s===s&&c.t>N.B.t);
 /* 可以往前算一步吗 */N.can=()=>{const t=N.B.t+1;return!N.hold&&t<=N.H[me]&&(N.bot||t<=N.H[pe])};
 N.step=()=>{const t=N.B.t+1,C=N.in.filter(c=>c.t===t).sort((a,b)=>a.s-b.s||a.n-b.n);if(C.length)N.in=N.in.filter(c=>c.t>t);step(N.B,C);if(t%40===0){N.hs[t]=hash(N.B);delete N.hs[t-400];N.hq=[t,N.hs[t]];check()}N.mm.push((N.bot?20:N.H[pe])-N.B.t)};
 function check(){const h=N.hp;if(h&&N.hs[h[0]]!=null&&N.hs[h[0]]!==h[1]&&!N.bot){N.bad++;N.hp=null;if(me===0){bump();freeze();say('sync')}}}
 /* 把现在的样子整份打包，自己也从这一份重新开始（四舍五入才会一样），等对方拿到 */
 function freeze(){const s=pack(N.B);unpack(N.B,s);const q=s.replace(/"/g,'`'),P=[];for(let i=0;i<q.length;i+=PART)P.push(q.slice(i,i+PART));N.snap={P,t:N.B.t,i:0};N.in=N.in.filter(c=>c.t>N.B.t&&c.s===me);N.out=N.out.filter(c=>c.t>N.B.t&&c.s===me);N.hs={};N.hq=0;N.hp=null;N.got=0;N.hold=o.now();N.H[me]=N.B.t+N.D;N.H[pe]=N.B.t}
 /* 每 0.1 秒寄一次 */
 N.tick=()=>{const now=o.now();/* 自己切出去过（计时器停了）：那段时间不是对方不见了，别拿自己这份旧的去盖掉人家 */const gp=now-(N.tk||now);N.tk=now;if(gp>2){N.last=Math.min(now,N.last+gp);if(N.hold)N.hold=Math.min(now,N.hold+gp)}if(N.mm.length>12){N.mg=Math.min(...N.mm);N.mm=[]}
  if(N.hold&&!N.left&&now-N.hold>7){/* 等不到，继续让电脑玩 */N.hold=0;N.snap=null;N.bot=1;N.H[pe]=0;say('bot')}
  if(!N.bot&&!N.fin&&(N.left||now-N.last>GONE)){N.bot=1;N.hold=0;N.snap=null;bump();N.in=N.in.filter(c=>c.t>N.B.t);say('bot')}
  if(!N.hold)N.H[me]=Math.max(N.H[me],N.B.over?1e7:N.B.t+N.D);N.out=N.out.filter(c=>c.n>N.ack);if(N.left&&(N.lc=(N.lc||0)+1)%8)return;/* 房间说他走了：慢慢寄就好，说不定会回来 */
  const p=[++N.sq,N.ep,N.H[me],N.cn,N.got,N.rq,N.hq&&!N.hold?N.hq:0,N.mg,N.out.slice(0,24).map(c=>[c.n,c.t,c.s,ci(c.k),c.x,c.y]),N.em||0];if(N.snap){const S=N.snap,i=S.i++%S.P.length;p.push([S.t,i,S.P.length,S.P[i],N.cn])}o.send(p)};
 N.recv=p=>{const now=o.now();if(!Array.isArray(p)||p[0]<=N.rq&&p[0]>N.rq-1e5&&p[1]<=N.ep)return;N.rq=p[0];N.last=now;const ep=p[1];N.left=0;
  if(p[9]&&p[9][0]!==N.eg){N.eg=p[9][0];o.emo&&o.emo(p[9][1])}
  if(ep<N.ep){/* 对方还停在旧的：他断线过，现在回来了，整份给他 */if(N.bot&&!N.hold){freeze();say('back')}return}
  if(ep>N.ep){/* 当家的那边换了新版：收齐了就换过去 */const s=p[10];if(!s)return;const R=N.rx.ep===ep&&N.rx.t===s[0]?N.rx:(N.rx={ep,t:s[0],P:[]});R.P[s[1]]=s[3];for(let i=0;i<s[2];i++)if(R.P[i]==null){say('sync');return}
   const mine=N.in.filter(c=>c.s===me&&c.t>s[0]);unpack(N.B,R.P.join('').replace(/`/g,'"'));N.ep=ep;N.bot=0;N.hold=0;N.snap=null;N.in=[];N.out=[];N.cn=0;N.ack=0;N.got=0;N.hs={};N.hq=0;N.hp=null;N.H[pe]=N.B.t;N.H[me]=N.B.t+N.D;N.rx={};N.re=1;o.load&&o.load();/* 断线前按下去还没算的，重新出一次 */for(const c of mine.slice(0,2))N.play(c.k,c.x,c.y);N.gb=p[3]-p[8].length;N.got=N.gb;say('ok')}
  else if(N.hold){/* 对方拿到了，继续 */N.hold=0;N.snap=null;N.bot=0;N.ack=N.out.length?N.out[0].n-1:N.cn;say('ok')}
  if(N.bot)return;
  for(const c of p[8]){if(c[0]!==N.got+1)continue;N.got=c[0];if(c[1]>N.B.t)N.in.push({n:c[0],t:c[1],s:c[2],k:ck(c[3]),x:c[4],y:c[5]});else N.late=(N.late||0)+1}
  N.ack=Math.max(N.ack,p[4]);if(N.got>=p[3])N.H[pe]=Math.max(N.H[pe],p[2]);if(p[6]&&(!N.hp||p[6][0]>N.hp[0])){N.hp=p[6];check()}
  /* 配速：我剩的步数比对方少，表示我跑太前面，放慢一点点；两边都很紧，就把出牌再延后一点 */N.pg=p[7];const av=(N.mg+N.pg)/2;N.rate=Math.max(.9,Math.min(1.06,1+(N.mg-N.pg)*.012));if(av<2.5)N.D=Math.min(28,N.D+(av<1?2:1));else if(av>7&&N.D>10&&(N.dc=(N.dc||0)+1)>20){N.dc=0;N.D--}};
 N.leave=()=>{N.left=1};
 /* 画面用：卡住多久了 */N.stuck=()=>{const w=!N.can()&&!N.B.over;if(!w){N.wt=0;return 0}if(!N.wt)N.wt=o.now();return o.now()-N.wt};
 return N}
