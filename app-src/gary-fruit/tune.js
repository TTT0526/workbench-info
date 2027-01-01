/* 让「普通人」把一关玩很多次，量出要几步、多松。300 关以前是先量好的（steps.js），以后的由手机自己试玩几十次 */
import {make,won,lost,stuck,shuffle,human,tap,play,tick,daveMove,dozes} from './rules.js';
import {level} from './levels.js';
export function game(L,seed,cap){const B=make({...L,mv:cap},seed);let sh=0;while(B.mv>0&&!won(B)&&!lost(B)){let g=0;while(stuck(B)&&g++<4){shuffle(B);sh++}const m=human(B);if(!m){shuffle(B);if(++sh>25)break;continue}m[1]<0?tap(B,m[0]):play(B,...m);if(won(B))break;if(L.tw==='duel'){B.who=1;let q=0;while(stuck(B)&&q++<4)shuffle(B);const d=dozes(B)?null:daveMove(B);if(d)d[1]<0?tap(B,d[0]):play(B,...d);B.who=0}else tick(B)}return{win:won(B),used:B.used,sh,B}}
/* 希望十次过几次：前 20 关几乎一定过，慢慢变难；大关、大王再难一点 */
export const want=L=>{const n=L.n;if(n<=20)return .99;const b=.95-Math.min(1,(n-20)/200)*.13;return b-(L.kd==='big'?.07:L.kd==='boss'?.04:0)};
/* 300 关以后的三颗星、两颗星：普通人一般步数的几成（前 300 关是照「提示」走量出来的，见 steps.js） */
export const K3=.6,K2=.83;
/* 用一种松紧玩 T 次 */
function one(n,ez,T){const D=Math.min(1,n/220),L=level(n,{ez}),p=want(L);if(L.tw==='guard'||L.tw==='duel'){let w=0;const h=[];for(let s=0;s<T;s++){const g=game(L,n*911+s,L.gmv);if(g.win)w++;h.push(g.B.heads)}h.sort((a,b)=>a-b);return{ez,mv:L.gmv,s3:L.guard?Math.round(h[T>>1]*1.35/5)*5:0,s2:0,p:w/T,md:99,ok:w/T>=p-(L.tw==='duel'?.05:0)}}
 const U=[],hi=(L.kd==='boss'||L.kd==='big'?32+D*14:n<10?20:26+D*14)+(L.org?8:0),cap=Math.round(hi*1.5);let sh=0;for(let s=0;s<T;s++){const g=game(L,n*911+s,cap);U.push(g.win?g.used:999);sh+=g.sh}U.sort((a,b)=>a-b);const q=k=>U[Math.min(T-1,Math.floor(T*k))],m=q(p),md=q(.5),mv=m>900?Math.round(Math.max(hi,Math.min(52,q(.8)+1))):Math.max(n<8?7:12,Math.min(m+1,Math.max(q(.8)+1,Math.round(md*1.7)+5))),s3=Math.max(2,mv-Math.max(2,Math.round(md*K3)));
 return{ez,mv,s3,s2:Math.max(1,Math.min(s3-1,mv-Math.round(md*K2))),p:U.filter(u=>u<=mv).length/T,sh:sh/T,md,may:m<900,ok:m<900&&mv<=hi&&sh/T<4,tw:L.tw}}
export function tune(n,T=60,from=1){let b=null,r=null;for(let ez=n<=3?2:from;ez<7;ez++){b=one(n,ez,T);if(b.ok)break;if(b.may)r=b}if(!b.ok)return r||b;
 /* 几步就过完的关，新东西还没发生就结束了：多摆一点，还走得完就用 */
 if(n>10&&b.ez===from&&!b.tw)for(const ez of[0,7,8]){if(b.md>8)break;const c=one(n,ez,T);if(!c.ok)break;b=c}return b}
