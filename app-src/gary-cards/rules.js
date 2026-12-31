/* ---------- 大乱斗的规则：不碰画面，node 里也能跑 ----------
   场地 x 左右 -7.6~7.6，y 前后 -10.8~10.8。0 号座位的家在 y 负的那边，1 号在正的那边，中间是马路，左右两条斑马线。
   两台手机各自算同一局，所以只用加减乘除和开方，随机数自己来，每一步都一样长（一秒 20 步）。 */
import {CARDS,CK,UD,UK} from './cards.js';
export const HZ=20,DT=1/HZ,WX=7.6,WY=10.8,RV=1,BX=5,BW=1.3,TX=5,TY=8.2,KY=12,CAP=10,JMAX=10,JT=2.8,T1=180,T2=90;
const sq=Math.sqrt,ab=Math.abs,mn=Math.min,mx=Math.max,fl=Math.floor,cl=(v,a,b)=>v<a?a:v>b?b:v;
export const rnd=B=>{B.r=(B.r+0x6D2B79F5)|0;let t=Math.imul(B.r^B.r>>>15,1|B.r);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const E=(B,e,o)=>{if(!B.mute)B.ev.push({e,...o})};
const D=u=>UD[u.k],sg=s=>s?-1:1;/* sg：往前是 y 的哪个方向 */
export const get=(B,i)=>i?B.U.find(u=>u.i===i&&!u.x_):null;
/* ---------- 开一局 ----------
   o={sd 种子, d:[我的八张,他的八张], l:[等级倍数,等级倍数], md ''|wild|inf, m:[1,1] 整体强度, j 开场几杯, fix 不洗牌, jr 涨得多快} */
export function make(o){const B={t:0,r:(o.sd|0)||1,id:1,U:[],P:[],Z:[],Q:[],S:[],ev:[],over:0,ph:0,md:o.md||'',m:o.m||[1,1],k:0,cap:o.md==='wild'?6:CAP,jr:o.jr||(o.md==='wild'?3:1),T1:o.T1||T1,sud:0,f:1};
 for(const s of[0,1]){const dk=o.d[s].slice(),q=o.fix&&o.fix[s]?dk:mix(B,dk);B.S.push({dk:q.slice(),h:q.slice(0,4),q:q.slice(4),j:o.j??5,l:o.l&&o.l[s]||{},st:[],sw:0,n:0,aw:0,u:0,kt:0,pl:0,mob:0});base(B,s)}return B}
const mix=(B,a)=>{for(let i=a.length-1;i>0;i--){const j=fl(rnd(B)*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a};
function base(B,s,m=1){const y=-sg(s);for(const x of[-TX,TX])put(B,s,'tw',x,y*TY,{m});put(B,s,'kg',0,y*KY,{m})}
/* 放一个人上场 */
function put(B,s,k,x,y,o={}){const d=UD[k],m=(o.m||1)*(B.m[s]||1)*(B.S[s].l[k]||1),h=d.hp*m*(o.hp||1),u={i:B.id++,s,k,x,y,h,m:h,a:d.at*m*(o.at||1),c:d.bld&&k!=='tw'&&k!=='kg'?.6:.15,g:0,w:0,dp:o.dp??0,st:0,fz:0,sl:0,rg:0,ck:0,bn:0,vx:0,vy:0,ln:x<0?-1:1,mb:o.mb||0,hv:0,ct:0,sh:(d.sh||0)*m*(o.hp||1),lf:o.lf||d.lf||0,rn:0,s0:-1,wt:o.wt??d.w,mv:0,x_:0};u.ct=d.sp_?1.6:d.call?1.4:d.dance?2:d.charm?1.6:d.juice||0;B.U.push(u);return u}
/* 一组人的站位：一圈一圈排开 */
const RG=[[0,0]];for(let r=1;r<5;r++){const n=r*6,S6=[[1,0],[.5,.866],[-.5,.866],[-1,0],[-.5,-.866],[.5,-.866]];for(let i=0;i<n;i++){const a=S6[fl(i/r)],b=S6[(fl(i/r)+1)%6],q=(i%r)/r;RG.push([(a[0]*(1-q)+b[0]*q)*r,(a[1]*(1-q)+b[1]*q)*r])}}
export const spots=(n,g)=>n===1?[[0,0]]:n===2?[[-g*.6,0],[g*.6,0]]:n===3?[[0,g*.6],[-g*.7,-g*.45],[g*.7,-g*.45]]:RG.slice(n<8?1:0,n<8?n+1:n).map(p=>[p[0]*g,p[1]*g]);
/* 能不能放这里：法术哪里都行；人和建筑放自己这半边，对面的塔倒了，那一边就能放深一点 */
export function zone(B,s,k,x,y){const c=CK[k],q=sg(s);if(ab(x)>WX||ab(y)>WY)return 0;if(c&&(c.t==='s'))return k!=='cart'||ab(y)<=WY?1:0;const Y=y*q,hit=B.U.some(u=>!u.x_&&D(u).bld&&sq((u.x-x)*(u.x-x)+(u.y-y)*(u.y-y))<D(u).r+(c&&c.t==='b'?c.r:.25));if(hit)return 0;if(c&&c.any)return ab(y)>=RV?1:0;if(Y<=-RV-.1)return 1;const w=x<0?-TX:TX;return Y>=RV+.1&&Y<=5.6&&!B.U.some(u=>u.k==='tw'&&u.s!==s&&!u.x_&&u.x===w)?1:0}
/* 点歪了就挪到最近可以放的地方 */
export function snap(B,s,k,x,y){x=cl(x,-WX+.3,WX-.3);y=cl(y,-WY+.2,WY-.2);if(zone(B,s,k,x,y))return[x,y];const q=sg(s);for(let r=.4;r<16;r+=.4)for(let i=0;i<16;i++){const A=[[1,0],[.92,.38],[.71,.71],[.38,.92],[0,1],[-.38,.92],[-.71,.71],[-.92,.38],[-1,0],[-.92,-.38],[-.71,-.71],[-.38,-.92],[0,-1],[.38,-.92],[.71,-.71],[.92,-.38]][i],X=x+A[0]*r,Y=y+A[1]*r;if(zone(B,s,k,X,Y))return[X,Y]}return[x,-q*4]}
/* ---------- 出牌：c={s 座位,k 牌,x,y}；k='mob' 就是看台冲回来 ---------- */
export function play(B,c){const S=B.S[c.s];if(B.over)return 0;if(c.k==='mob')return mob(B,c);const C=CK[c.k],i=S.h.indexOf(c.k);if(!C||!c.fr&&(i<0||S.j<C.c-1e-6)){E(B,'no',{s:c.s,k:c.k});return 0}
 let x=c.x,y=c.y;if(C.t!=='s'&&!c.fr){const p=snap(B,c.s,c.k,x,y);x=p[0];y=p[1]}if(!c.fr){S.j-=C.c;S.u+=C.c;S.pl++;S.h[i]=S.q.shift();S.q.push(c.k)}S.lc=c.k;E(B,'play',{s:c.s,k:c.k,x,y});
 if(C.t==='s')spell(B,c.s,C,x,y);else{const L=spots(C.cnt||1,(C.cnt>6?.62:C.cnt>3?.75:.95));for(const p of L){const u=put(B,c.s,c.k,cl(x+p[0],-WX,WX),cl(y+p[1]*sg(c.s),-WY,WY),{dp:c.dp??(C.any?1.1:C.t==='b'?.7:.8)});if(C.sh)u.sh=C.sh*(S.l[c.k]||1)*(B.m[c.s]||1);E(B,'in',{i:u.i,s:u.s,k:u.k,x:u.x,y:u.y})}}return 1}
/* 看台满了，全部冲回来：身体剩一点点，力气小一半，闹一阵子就回家 */
function mob(B,c){const S=B.S[c.s];if(S.sw<B.cap-1e-6)return 0;const L=S.st.slice(-26).map(q=>q[0]);let x=cl(c.x,-WX+1,WX-1),y=c.y*sg(c.s);y=cl(y,-WY+1,-RV-1.2)*sg(c.s);E(B,'mob',{s:c.s,x,y,n:L.length});const big=L.slice().sort((a,b)=>UD[b].hp-UD[a].hp),P=spots(mx(8,big.length),.78);big.forEach((k,i)=>{const u=put(B,c.s,k,cl(x+P[i][0],-WX,WX),cl(y-P[i][1]*sg(c.s),-WY,WY),{hp:.26,at:.45,mb:1,lf:11,dp:.7+i*.03,wt:0});u.sh=0;E(B,'in',{i:u.i,s:u.s,k:u.k,x:u.x,y:u.y,mb:1})});S.st=[];S.sw=0;S.mob++;return 1}
/* ---------- 法术 ---------- */
const inR=(u,x,y,r)=>{const a=u.x-x,b=u.y-y,q=r+D(u).r;return a*a+b*b<q*q};
const lvS=(B,s,k)=>(B.S[s].l[k]||1)*(B.m[s]||1);
function spell(B,s,C,x,y){const m=lvS(B,s,C.k);
 if(C.k==='rain'){for(let i=0;i<3;i++)B.Q.push({t:.45+i*.3,k:'rain',s,x,y,n:C.dmg*m/3});E(B,'cast',{k:C.k,s,x,y,r:C.ar})}
 else if(C.k==='pan'){B.Q.push({t:.75,k:'pan',s,x,y,n:C.dmg*m});E(B,'cast',{k:C.k,s,x,y,r:C.ar})}
 else if(C.k==='lid'||C.k==='fridge'||C.k==='whistle'){B.Q.push({t:C.k==='fridge'?.35:.15,k:C.k,s,x,y,n:C.dmg*m});E(B,'cast',{k:C.k,s,x,y,r:C.ar})}
 else if(C.k==='popcorn'){E(B,'cast',{k:C.k,s,x,y,r:C.ar});for(const u of B.U)if(u.s===s&&!u.x_&&!D(u).trap&&inR(u,x,y,C.ar))heal(B,u,C.heal*m*(D(u).bld?.6:1));for(let i=0;i<2;i++)seat(B,s,'chick',1)}
 else if(C.k==='spice'){B.Z.push({k:'spice',s,x,y,r:C.ar,t:C.rage});E(B,'cast',{k:C.k,s,x,y,r:C.ar})}
 else if(C.k==='banana'){E(B,'cast',{k:C.k,s,x,y,r:C.ar});for(const p of[[0,0],[-1.1,.7],[1.1,.7],[-.8,-1],[.8,-1]])B.Z.push({k:'peel',s,x:cl(x+p[0],-WX,WX),y:cl(y+p[1],-WY,WY),r:.42,t:22,n:C.dmg*m,w:.35})}
 else if(C.k==='cart'){B.Z.push({k:'cart',s,x,y,r:C.w,t:C.len/7.5,n:C.dmg*m,h:[]});E(B,'cast',{k:C.k,s,x,y,r:C.w})}}
function burst(B,q){const C=CK[q.k],W=D;for(const u of B.U)if(u.s!==q.s&&!u.x_&&!W(u).trap&&inR(u,q.x,q.y,C.ar)){const tw=u.k==='tw'||u.k==='kg';if(C.stun&&!(u.mb&&0)){u.st=mx(u.st,C.stun);u.w=0;u.rn=0;u.c=mx(u.c,.35)}if(C.frz){u.fz=mx(u.fz,C.frz);u.w=0}if(C.kb&&!W(u).bld)push(u,u.x-q.x,u.y-q.y,C.kb);hurt(B,u,q.n*(tw?.36:1),0)}if(C.out){const S=B.S[1-q.s];let n=C.out,c=0;while(n>.01&&S.st.length){const w=S.st.pop()[1];S.sw=mx(0,S.sw-w);c++;n-=w}if(!S.st.length)S.sw=0;E(B,'boo',{s:1-q.s,n:c})}E(B,'burst',{k:q.k,s:q.s,x:q.x,y:q.y,r:C.ar})}
/* ---------- 受伤、倒下、上看台 ---------- */
const push=(u,dx,dy,p)=>{const l=sq(dx*dx+dy*dy)||1,q=p*2.2/(1+D(u).m*.42);u.vx+=dx/l*q;u.vy+=dy/l*q;u.rn=0},heal=(B,u,n)=>{if(u.h>=u.m)return;u.h=mn(u.m,u.h+n);if(n>5)E(B,'heal',{i:u.i,n})};
function hurt(B,u,n,by){if(u.x_||u.hv>0)return;if(u.k==='kg'&&!B.S[u.s].aw)wake(B,u.s);if(u.sh>0){const q=mn(u.sh,n);u.sh-=q;n-=q;if(u.sh<=0)E(B,'crack',{i:u.i})}u.h-=n;u.ht=B.t;E(B,'hurt',{i:u.i,n});if(u.h<=0)die(B,u,by)}
function wake(B,s){const S=B.S[s];if(S.aw)return;S.aw=1;const K=B.U.find(u=>u.k==='kg'&&u.s===s);if(K)K.c=1.2;E(B,'wake',{s})}
/* 位子：大块头坐两个，小鸡四只挤一个 */
function seat(B,s,k,w){const S=B.S[s];if(S.sw>=B.cap-1e-6)return;S.st.push([k,w]);S.sw=mn(B.cap,S.sw+w);E(B,'seat',{s,k,n:S.st.length-1,w:S.sw});if(S.sw>=B.cap-1e-6){S.sw=B.cap;E(B,'full',{s})}}
function die(B,u,by){const d=D(u);u.x_=1;u.h=0;E(B,'die',{i:u.i,s:u.s,k:u.k,x:u.x,y:u.y,mb:u.mb,by});B.S[1-u.s].kt++;
 if(d.boom){const n=d.boom[1]*u.m/d.hp;B.Q.push({t:.05,k:'boom',s:u.s,x:u.x,y:u.y,r:d.boom[0],n:mn(n,d.boom[1]*1.6)})}
 if(d.dead&&!u.mb)spawn(B,u,d.dead[0],d.dead[1]);
 if(u.k==='tw'){const S=B.S[1-u.s];S.n++;wake(B,u.s);if(B.sud&&!B.over)B.over=u.s?1:2;E(B,'tower',{s:u.s,x:u.x,y:u.y})}
 else if(u.k==='kg')king(B,u);else if(!d.bld&&!u.mb&&u.wt>0)seat(B,u.s,u.k,u.wt)}
function king(B,u){if(B.md==='inf'&&u.s===1){B.k++;E(B,'ko',{s:u.s,n:B.k});for(const v of B.U)if(v.s===1&&!v.x_){v.x_=1}B.nx=2.6;return}B.S[1-u.s].n++;if(!B.over){B.over=u.s?1:2;E(B,'king',{s:u.s})}}
function spawn(B,u,k,n){const P=spots(n,.8);for(const p of P){const v=put(B,u.s,k,cl(u.x+p[0],-WX,WX),cl(u.y+p[1]+sg(u.s)*(D(u).r+.4),-WY,WY),{dp:.35,wt:.2,m:(B.S[u.s].l[u.k]||1)});E(B,'in',{i:v.i,s:v.s,k:v.k,x:v.x,y:v.y,q:1})}}
const boom=(B,s,x,y,r,n,by,o={})=>{for(const v of B.U)if(v.s!==s&&!v.x_&&!D(v).trap&&(o.air!==0||!D(v).fl)&&inR(v,x,y,r)){hurt(B,v,n*(o.tw&&(v.k==='tw'||v.k==='kg')?o.tw:1),by);if(o.kb&&!v.x_&&!D(v).bld)push(v,v.x-x,v.y-y,o.kb);if(o.slow&&!v.x_)v.sl=mx(v.sl,o.slow)}};
/* ---------- 找谁打 ---------- */
const can=(d,v)=>{const w=D(v);return!v.x_&&!w.trap&&(d.tg==='a'||!w.fl)&&(d.tg!=='b'||w.bld)&&!(v.dp>.45&&w.any)};
const dist=(u,v)=>{const a=u.x-v.x,b=u.y-v.y;return sq(a*a+b*b)};
function pick(B,u,d){let b=null,q=1e9;const twr=u.k==='tw'||u.k==='kg',see=twr?d.rg:d.bld?d.rg:d.tg==='b'?99:mx(5.4,d.rg+.6);for(const v of B.U){if(v.s===u.s||!can(d,v))continue;const l=dist(u,v)-D(v).r-(twr||d.bld?d.r:0);if(l<see&&l<q){q=l;b=v}}
 if(!b&&!d.bld&&d.tg!=='b'){q=1e9;for(const v of B.U)if(v.s!==u.s&&!v.x_&&(v.k==='tw'||v.k==='kg')){const l=dist(u,v)+(v.k==='kg'?2.5:0);if(l<q){q=l;b=v}}}return b}
/* ---------- 打中 ---------- */
function hit(B,u,d,v){const tw=v.k==='tw'||v.k==='kg';let n=u.a*(tw&&d.tw?d.tw:1);if(u.rn>=2.2&&d.run){n*=2.2;push(v,v.x-u.x,v.y-u.y,3);E(B,'ram',{i:u.i,x:v.x,y:v.y})}u.rn=0;if(d.bite&&v.h<v.m*.5){n*=d.bite;E(B,'bite',{i:v.i})}if(u.ds>0){n*=d.dash[2];u.ds=0}
 if(d.cone){const l=dist(u,v)||1,a=(v.x-u.x)/l,b=(v.y-u.y)/l;E(B,'fire',{i:u.i,a,b,r:d.cone});for(const w of B.U)if(w.s!==u.s&&!w.x_&&!D(w).trap){const x=w.x-u.x,y=w.y-u.y,f=x*a+y*b,o=ab(x*b-y*a);if(f>-.3&&f<d.cone+D(w).r&&o<.55+f*.38+D(w).r)hurt(B,w,n,u.i)}return}
 if(d.swp){E(B,'swp',{i:u.i,r:d.swp});boom(B,u.s,u.x,u.y,d.swp,n,u.i,{air:0});return}
 if(d.ar&&!d.pj){E(B,'swp',{i:u.i,r:d.ar,x:v.x,y:v.y});boom(B,u.s,v.x,v.y,d.ar,n,u.i,{air:0,kb:d.kb});return}
 hurt(B,v,n,u.i)}
function shoot(B,u,d,v,q=1){const a=u.k==='kg'?2.6:u.k==='tw'?2.4:.9;B.P.push({i:B.id++,s:u.s,k:u.k,x:u.x,y:u.y,g:v.i,tx:v.x,ty:v.y,n:u.a*q,z:a,b:u.i});E(B,'shot',{i:u.i,k:u.k})}
function land(B,p){const d=UD[p.k],v=get(B,p.g);E(B,'pop',{k:p.k,x:p.tx,y:p.ty,s:p.s});if(d.ar)boom(B,p.s,p.tx,p.ty,d.ar,p.n,p.b,{slow:d.slow});else if(v){if(d.chk&&!D(v).bld){v.ck=mx(v.ck,d.chk/(D(v).m>4?1.5:1));v.w=0;v.rn=0;E(B,'chk',{i:v.i})}hurt(B,v,p.n,p.b)}}
/* ---------- 走路 ---------- */
const side=y=>y<-RV?-1:y>RV?1:0;
function walk(B,u,d,v,dt){let gx=v.x,gy=v.y;const air=d.fl||d.hop;if(!air){const a=side(u.y),b=side(v.y);if(a!==b&&!(a===0&&b!==0&&ab(ab(u.x)-BX)<=BW)){/* 过马路：先走到斑马线 */const s=a||(u.y<0?-1:1);let bx=u.ln*BX;if(ab(u.x)>1.2)bx=(u.x<0?-1:1)*BX;else if(ab(v.x)>1.2)bx=(v.x<0?-1:1)*BX;u.ln=bx<0?-1:1;if(ab(u.x-bx)>BW-.35){gx=bx+(u.x>bx?1:-1)*(BW-.5);gy=s*(RV+.35)}else{gx=cl(v.x,bx-BW+.35,bx+BW-.35);gy=-s*(RV+.6)}}else if(a===0){gx=cl(gx,(u.x<0?-BX:BX)-BW+.3,(u.x<0?-BX:BX)+BW-.3);gy=b*(RV+.6)}}
 let dx=gx-u.x,dy=gy-u.y,l=sq(dx*dx+dy*dy)||1;dx/=l;dy/=l;
 if(!d.fl)for(const o of B.U){if(o===v||o.x_||o===u)continue;const w=D(o);if(!w.bld||w.trap)continue;const ox=o.x-u.x,oy=o.y-u.y,q=sq(ox*ox+oy*oy)||.01;if(q<w.r+d.r+.35){const f=(ox*dx+oy*dy)/q;if(f>.05){/* 沿着边绕过去：两边选一边，靠近场地中间的那边比较宽 */const ax=-oy/q,ay=ox/q,k=ax*dx+ay*dy+(ab(o.x)>3?(o.x>0?-ax:ax)*.9:0)+(u.i&1?.02:-.02),z=k>=0?1:-1;dx=dx*(1-f)*.6+ax*z*1.1;dy=dy*(1-f)*.6+ay*z*1.1;const m=sq(dx*dx+dy*dy)||1;dx/=m;dy/=m}}}
 let sp=d.sp*(u.sl>0?.62:1)*(u.rg>0?1.5:1)*(u.mb?1.25:1);if(d.run&&u.rn>=2.2)sp*=1.8;u.x+=dx*sp*dt;u.y+=dy*sp*dt;u.fx=dx;u.fy=dy;u.mv=1;if(d.run){const o=u.rn;u.rn+=sp*dt;if(o<2.2&&u.rn>=2.2)E(B,'chg',{i:u.i})}}
function bound(u,d){if(d.bld)return;u.x=cl(u.x,-WX,WX);const Y=ab(u.x)<2.4?KY-1:WY;u.y=cl(u.y,-Y,Y);if(!d.fl&&!d.hop&&ab(u.y)<RV&&!(u.hp_>0)){const bx=u.x<0?-BX:BX;if(ab(u.x-bx)>BW){if(ab(u.x-bx)<BW+.45)u.x=bx+(u.x>bx?BW:-BW);else u.y=(u.y>=0?1:-1)*RV}}}
/* ---------- 一步 ---------- */
export function step(B,cmds){B.t++;const dt=DT,T=B.t*DT;B.mute=B.quiet||0;if(cmds)for(const c of cmds)play(B,c);if(B.over){for(const u of B.U){u.mv=0}return}
 /* 时间 */if(!B.md){const L=B.T1-T;if(B.ph===0&&L<=60){B.ph=1;E(B,'x2')}if(L<=0&&!B.sud){const a=B.S[0].n,b=B.S[1].n;if(a!==b){B.over=a>b?1:2;E(B,'time',{});return}B.sud=1;B.ph=2;E(B,'ot')}if(B.sud===1&&L<=-T2+30&&B.ph===2){B.ph=3;E(B,'x3')}if(B.sud===1&&L<=-T2){B.sud=2;E(B,'drain')}
  if(B.sud===2){for(const u of B.U)if((u.k==='tw'||u.k==='kg')&&!u.x_){u.h-=u.k==='tw'?9:14}const D_=B.U.filter(u=>(u.k==='tw'||u.k==='kg')&&u.h<=0&&!u.x_);if(D_.length){const a=D_.some(u=>u.s===0),b=D_.some(u=>u.s===1);if(a&&b){const h=s=>B.U.filter(u=>u.s===s&&(u.k==='tw'||u.k==='kg')).reduce((q,u)=>q+mx(0,u.h),0),p=h(0)-h(1);B.over=p>0?1:p<0?2:3}for(const u of D_)die(B,u,0);if(B.over)return}}}
 else if(B.md==='inf'){if(B.nx>0){B.nx-=dt;if(B.nx<=0){/* 下一个对手 */B.nx=0;B.P=B.P.filter(p=>p.s===0);B.Z=B.Z.filter(z=>z.s===0);B.Q=[];B.m[1]=.62+B.k*.09;const S=B.S[1];S.j=4;S.st=[];S.sw=0;S.n=0;S.aw=0;if(B.nd){const q=mix(B,B.nd.slice());S.dk=q.slice();S.h=q.slice(0,4);S.q=q.slice(4);B.nd=null}base(B,1);for(const u of B.U)if(u.s===0&&(u.k==='tw'||u.k==='kg')&&!u.x_)heal(B,u,u.m*.3);E(B,'next',{n:B.k});B.t0=B.t}}}
 /* 橘子汁 */const j=B.jr*(B.ph===1||B.ph===2?2:B.ph===3?3:1)*(B.md==='inf'?1.5:1);B.jx=j;for(const S of B.S)S.j=mn(JMAX,S.j+j*dt/JT);
 /* 等着落地的 */for(let i=B.Q.length;i--;){const q=B.Q[i];q.t-=dt;if(q.t>0)continue;B.Q.splice(i,1);if(q.k==='rain'){for(const u of B.U)if(u.s!==q.s&&!u.x_&&!D(u).trap&&inR(u,q.x,q.y,3.2))hurt(B,u,q.n*(u.k==='tw'||u.k==='kg'?.36:1),0);E(B,'splat',{x:q.x,y:q.y})}else if(q.k==='boom'){E(B,'boom',{x:q.x,y:q.y,r:q.r,s:q.s});boom(B,q.s,q.x,q.y,q.r,q.n,0,{tw:.6})}else burst(B,q)}
 /* 地上的 */for(let i=B.Z.length;i--;){const z=B.Z[i];z.t-=dt;if(z.k==='spice'){for(const u of B.U)if(u.s===z.s&&!u.x_&&inR(u,z.x,z.y,z.r))u.rg=mx(u.rg,.5)}else if(z.k==='peel'){if(z.w>0)z.w-=dt;else for(const u of B.U)if(u.s!==z.s&&!u.x_&&!D(u).fl&&!D(u).bld&&!(u.sp_>0)&&u.dp<=0&&inR(u,z.x,z.y,z.r-.18)){u.st=mx(u.st,1.1);u.sp_=1.1;u.w=0;u.rn=0;hurt(B,u,z.n,0);E(B,'slip',{i:u.i,x:z.x,y:z.y});z.t=0;break}}else if(z.k==='cart'){z.y+=sg(z.s)*7.5*dt;for(const u of B.U)if(u.s!==z.s&&!u.x_&&!D(u).fl&&!D(u).trap&&ab(u.x-z.x)<z.r+D(u).r*.5&&ab(u.y-z.y)<.9+D(u).r){if(!D(u).bld&&D(u).m<5)u.y+=sg(z.s)*4.4*dt;if(!z.h.includes(u.i)){z.h.push(u.i);u.w=0;u.rn=0;hurt(B,u,z.n*(u.k==='tw'||u.k==='kg'?.3:1),0);E(B,'bump',{i:u.i})}}if(ab(z.y)>WY)z.t=0}if(z.t<=0){B.Z.splice(i,1);E(B,'zend',{k:z.k,x:z.x,y:z.y})}}
 /* 每个人 */const U=B.U;for(let n=0,N=U.length;n<N;n++){const u=U[n];if(u.x_)continue;const d=D(u);u.mv=0;
  if(u.dp>0){u.dp-=dt;if(u.dp<=0){u.dp=0;E(B,'land',{i:u.i,k:u.k,x:u.x,y:u.y,s:u.s});if(d.slam&&!u.mb){boom(B,u.s,u.x,u.y,d.slam[0],d.slam[1]*(u.m/d.hp),u.i,{air:0,kb:5,tw:.5});E(B,'boom',{x:u.x,y:u.y,r:d.slam[0],s:u.s,g:1})}}else continue}
  if(u.lf>0){u.lf-=dt;if(u.mb){if(u.lf<=0){u.x_=1;E(B,'home',{i:u.i,x:u.x,y:u.y,k:u.k,s:u.s});continue}}else if(!d.trap){u.h-=u.m*dt/d.lf;if(u.h<=0||u.lf<=0){die(B,u,0);continue}}else if(u.lf<=0){u.x_=1;E(B,'home',{i:u.i,x:u.x,y:u.y,k:u.k,s:u.s});continue}}
  if(u.sl>0)u.sl-=dt;if(u.rg>0)u.rg-=dt;if(u.sp_>0)u.sp_-=dt;if(u.hp_>0)u.hp_-=dt;if(u.hv>0)u.hv-=dt;
  if(u.vx||u.vy){u.x+=u.vx*dt;u.y+=u.vy*dt;u.vx*=.8;u.vy*=.8;if(ab(u.vx)+ab(u.vy)<.05)u.vx=u.vy=0;bound(u,d)}
  if(u.fz>0){u.fz-=dt;continue}if(u.st>0){u.st-=dt;continue}
  if(u.ck>0){u.ck-=dt;const q=((B.t+u.i*7)>>3)&3;u.x+=(q===0?1:q===1?-1:0)*.7*dt;u.y+=(q===2?1:q===3?-1:0)*.7*dt;bound(u,d);u.mv=1;if(u.ck<=0){u.ck=0;u.c=mx(u.c,.3)}continue}
  if(u.cs>0){u.cs-=dt;if(u.cs<=0){/* 醒过来，回自己那边 */u.cs=0;u.s=1-u.s;u.g=0;E(B,'turn',{i:u.i,b:1})}}
  /* 本事 */
  if(d.sp_){u.ct-=dt;if(u.ct<=0){u.ct=d.sp_[2];spawn(B,u,d.sp_[0],d.sp_[1])}continue}
  if(d.juice){u.ct-=dt;if(u.ct<=0){u.ct=d.juice;const S=B.S[u.s];S.j=mn(JMAX,S.j+1);E(B,'juice',{i:u.i,s:u.s,x:u.x,y:u.y})}continue}
  if(d.blow){const q=sg(u.s);for(const v of U)if(v.s!==u.s&&!v.x_&&!D(v).bld&&v.dp<=0){const f=(v.y-u.y)*q,o=ab(v.x-u.x);if(f>-.6&&f<d.blow[0]+1&&o<1.2+f*.35){const k=D(v).m,p=k<.7?2.6:k<1.6?1.5:k<3.5?1:.62;v.y+=q*p*dt;v.rn=0;hurt(B,v,d.blow[1]*(u.m/d.hp)*dt*(1+(k<.7?1:0)),0);bound(v,D(v))}}continue}
  if(d.trap){if(u.tr>0){u.tr-=dt;if(u.tr<=0){E(B,'spring',{x:u.x,y:u.y,r:d.ar});for(const v of U)if(v.s!==u.s&&!v.x_&&!D(v).fl&&!D(v).bld&&inR(v,u.x,u.y,d.ar)){hurt(B,v,u.a,0);if(v.x_)continue;const L=D(v).m>4?2.6:D(v).m>2.5?4.4:6.4;let y=v.y-sg(v.s)*L;y=cl(y,-WY,WY);if(ab(y)<RV+.2)y=(y>0?1:-1)*(RV+.3);v.jx=v.x;v.jy=v.y;v.y=y;v.st=mx(v.st,.9);v.w=0;v.rn=0;v.hp_=.05;E(B,'fling',{i:v.i,x:v.jx,y:v.jy})}u.x_=1}}else for(const v of U)if(v.s!==u.s&&!v.x_&&!D(v).fl&&!D(v).bld&&v.dp<=0&&inR(v,u.x,u.y,.8)){u.tr=.18;break}continue}
  if(d.call){u.ct-=dt;if(u.ct<=0&&!u.mb){u.ct=d.call[2];E(B,'call',{i:u.i});spawn(B,u,d.call[0],d.call[1])}}
  if(d.heal){u.ct+=dt;if(u.ct>=.5){u.ct=0;let n=0;for(const v of U)if(v.s===u.s&&v!==u&&!v.x_&&v.dp<=0&&!D(v).bld&&v.h<v.m&&dist(u,v)<3.4){v.h=mn(v.m,v.h+d.heal*.5*(u.m/d.hp)*(u.mb?2:1));n=1;E(B,'hl',{i:v.i})}if(n)E(B,'hls',{i:u.i})}}
  if(d.dance){u.ct-=dt;if(u.ct<=0){let n=0;for(const v of U)if(v.s!==u.s&&!v.x_&&v.dp<=0&&!D(v).bld&&dist(u,v)<d.dance[1]+D(v).r){n=1;v.st=mx(v.st,d.dance[2]*(D(v).m>4?.6:1));v.dn=B.t+HZ;v.w=0;v.rn=0}if(n){u.ct=d.dance[0];E(B,'dance',{i:u.i,x:u.x,y:u.y,r:d.dance[1]})}}}
  if(d.charm&&!u.mb){u.ct-=dt;if(u.ct<=0){let b=null,q=-1;for(const v of U)if(v.s!==u.s&&!v.x_&&v.dp<=0&&!D(v).bld&&!(v.cs>0)&&dist(u,v)<d.charm[1]&&D(v).hp>q&&v.k!=='ballball'){q=D(v).hp;b=v}if(b){u.ct=d.charm[0];b.s=u.s;b.g=0;b.w=0;b.rn=0;b.cs=d.charm[2]*(D(b).m>4?.7:1);b.c=mx(b.c,.4);E(B,'turn',{i:b.i,x:u.x,y:u.y})}}}
  if(u.k==='kg'&&!B.S[u.s].aw)continue;
  /* 打谁 */let v=u.g?get(B,u.g):null;if(v&&(v.s===u.s||!can(d,v)))v=null;if(v&&!u.w){const l=dist(u,v)-D(v).r-(d.bld?d.r:0);if(l>mx(d.rg+1,d.bld?d.rg+.05:6.4)&&v.k!=='tw'&&v.k!=='kg')v=null;else if((B.t+u.i)%5===0&&l>d.rg+.1){const q=pick(B,u,d);if(q)v=q}}if(!v&&(B.t+u.i)%2===0||!v&&!d.bld)v=pick(B,u,d);u.g=v?v.i:0;if(u.c>0)u.c-=dt*(u.rg>0?1.5:1)*(u.sl>0?.72:1);if(!v){u.w=0;continue}
  const l=dist(u,v)-D(v).r-(d.bld?d.r:d.r*.6);u.fx=v.x-u.x;u.fy=v.y-u.y;
  if(u.ds>0){/* 冲过去 */const q=sq(u.fx*u.fx+u.fy*u.fy)||1;u.x+=u.fx/q*11*dt;u.y+=u.fy/q*11*dt;u.hv=.1;u.mv=2;u.ds-=dt;if(l<=.4||u.ds<=0){u.ds=.01;hit(B,u,d,v);u.ds=0;u.c=d.as;u.dc=2.2;E(B,'slash',{i:u.i,x:v.x,y:v.y})}continue}if(u.dc>0)u.dc-=dt;
  if(d.dash&&!(u.dc>0)&&l>d.dash[0]&&l<d.dash[1]&&(side(u.y)===side(v.y)||ab(ab(u.x)-BX)<BW+.6)){u.ds=.9;u.dc=2.2;E(B,'dash',{i:u.i});continue}
  if(u.w>0){u.w-=dt*(u.rg>0?1.5:1);if(u.w<=0){u.w=0;if(l<d.rg+1.6){if(d.multi){const L=U.filter(q=>q.s!==u.s&&can(d,q)&&dist(u,q)-D(q).r<d.rg+.8).sort((a,b)=>(a===v?-1:b===v?1:dist(u,a)-dist(u,b)||a.i-b.i)).slice(0,d.multi);for(const q of L)shoot(B,u,d,q)}else if(d.pj)shoot(B,u,d,v);else hit(B,u,d,v)}u.c=d.as-.25}continue}
  if(l<=d.rg){if(u.c<=0){u.w=.25;E(B,'atk',{i:u.i,k:u.k,v:v.i})}}else if(!d.bld){walk(B,u,d,v,dt);bound(u,d)}}
 /* 飞着的东西 */for(let i=B.P.length;i--;){const p=B.P[i],v=get(B,p.g);if(v){p.tx=v.x;p.ty=v.y}const dx=p.tx-p.x,dy=p.ty-p.y,l=sq(dx*dx+dy*dy),q=UD[p.k].pj*dt;if(l<=q+.05){B.P.splice(i,1);land(B,p)}else{p.x+=dx/l*q;p.y+=dy/l*q}}
 /* 不要叠在一起 */const A=U.filter(u=>!u.x_&&!(D(u).trap));for(let i=0;i<A.length;i++){const a=A[i],d=D(a);for(let j=i+1;j<A.length;j++){const b=A[j],e=D(b);if(d.bld&&e.bld||!!d.fl!==!!e.fl)continue;const dx=b.x-a.x,dy=b.y-a.y,q=(d.r+e.r)*(d.bld||e.bld?1:.92),l2=dx*dx+dy*dy;if(l2>=q*q)continue;const l=sq(l2)||.01,o=(q-l)*(d.bld||e.bld?1:.45),nx=l2?dx/l:(a.i&1?1:-1),ny=l2?dy/l:.3,ma=d.bld?1e6:d.m*(a.w>0?3:1),mb=e.bld?1e6:e.m*(b.w>0?3:1),t=ma+mb;if(!d.bld){a.x-=nx*o*mb/t;a.y-=ny*o*mb/t;bound(a,d)}if(!e.bld){b.x+=nx*o*ma/t;b.y+=ny*o*ma/t;bound(b,e)}}}
 if(U.some(u=>u.x_))B.U=U.filter(u=>!u.x_)}
/* ---------- 对账：两边算的一样吗；不一样就用房主的 ---------- */
export function hash(B){let h=2166136261;const m=v=>{h=Math.imul(h^(v|0),16777619)};m(B.t);m(B.r);for(const u of B.U){m(u.i);m(u.s);m(u.x*512);m(u.y*512);m(u.h*8);m(u.c*64)}for(const S of B.S){m(S.j*256);m(S.sw*64);m(S.st.length)}return h>>>0}
const UF=['i','s','k','x','y','h','m','a','c','g','w','dp','st','fz','sl','rg','ck','vx','vy','ln','mb','hv','ct','sh','lf','rn','wt','cs','tr','ds','dc','sp_','hp_','dn','fx','fy'],r3=v=>typeof v==='number'?Math.round(v*1000)/1000:v;
export const pack=B=>JSON.stringify({b:[B.t,B.r,B.id,B.over,B.ph,B.sud,B.k,B.nx||0,B.t0||0,B.m,B.cap,B.jr,B.T1,B.md],S:B.S.map(S=>[S.h.map(k=>CK[k].i),S.q.map(k=>CK[k].i),r3(S.j),S.st.map(q=>[UD[q[0]].ix,r3(q[1])]),r3(S.sw),S.n,S.aw,S.u,S.kt,S.pl,S.mob]),U:B.U.map(u=>{const o=[];UF.forEach((f,i)=>{const v=f==='k'?D(u).ix:r3(u[f]);if(v)o.push(i,v)});return o}),P:B.P.map(p=>[p.i,p.s,UD[p.k].ix,r3(p.x),r3(p.y),p.g,r3(p.tx),r3(p.ty),r3(p.n),p.b]),Z:B.Z.map(z=>({...z,x:r3(z.x),y:r3(z.y),t:r3(z.t),n:r3(z.n)})),Q:B.Q.map(q=>({...q,x:r3(q.x),y:r3(q.y),t:r3(q.t),n:r3(q.n)}))});
export function unpack(B,s){const o=JSON.parse(s),b=o.b;[B.t,B.r,B.id,B.over,B.ph,B.sud,B.k,B.nx,B.t0,B.m,B.cap,B.jr,B.T1,B.md]=b;o.S.forEach((a,i)=>{const S=B.S[i];S.h=a[0].map(i=>CARDS[i].k);S.q=a[1].map(i=>CARDS[i].k);S.j=a[2];S.st=a[3].map(q=>[UK[q[0]],q[1]]);[S.sw,S.n,S.aw,S.u,S.kt,S.pl,S.mob]=a.slice(4)});
 B.U=o.U.map(a=>{const u={};for(const f of UF)u[f]=0;for(let i=0;i<a.length;i+=2)u[UF[a[i]]]=a[i+1];u.k=UK[u.k];u.x_=0;u.mv=0;u.s0=-1;return u});B.P=o.P.map(a=>({i:a[0],s:a[1],k:UK[a[2]],x:a[3],y:a[4],g:a[5],tx:a[6],ty:a[7],n:a[8],b:a[9],z:.9}));B.Z=o.Z;B.Q=o.Q;B.ev=[];return B}
/* ---------- 等级：重复的牌升级，一级只强一点点；对战时两边拉平，最多差一点 ---------- */
export const LMAX=12,NEED=[2,4,8,14,22,34,50,70,95,125,160];
export const lvM=(dk,lv,opp)=>{const a=dk.reduce((s,k)=>s+(lv[k]||1),0)/8,o={},e=cl((a-opp)*.02,-.02,.02);for(const k of dk)o[k]=Math.round((1+cl((lv[k]||1)-a,-3,3)*.012+e)*1000)/1000;return o};
