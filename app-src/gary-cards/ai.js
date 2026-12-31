/* ---------- 电脑人：看场上缺什么、手上有什么，再决定。跟玩家一样只有这么多橘子汁，不偷看、不作弊 ---------- */
import {CARDS,CK,UD,AR,FOES} from './cards.js';
import {FX} from './rel.js';
import {zone,WX,BX,TX,TY,JMAX,CAP} from './rules.js';
const ab=Math.abs,mn=Math.min,mx=Math.max,cl=(v,a,b)=>v<a?a:v>b?b:v;
/* 谁克谁：每一对都真的打一架，把剩下的血折成几杯橘子汁，存成表（tools/rel.mjs 算的）。正的是 a 剩得多 */
const FK=CARDS.filter(c=>c.t!=='s').map(c=>c.k),FI=Object.fromEntries(FK.map((k,i)=>[k,i]));
export const vs=(a,b)=>{const i=FI[a],j=FI[b];return i==null||j==null?0:(FX.charCodeAt(i*FK.length+j)-77)/4};
/* 赚了几杯：对面少掉的，减掉我少掉的 */
export const gain=(a,b)=>vs(a,b)+CK[b].c-CK[a].c;
/* 法术对谁有用 */
export const spv=(s,k)=>{const c=CK[s],q=UD[k];if(!c.dmg)return s==='fridge'?.3:0;const n=q.cnt||1,f=mn(1,c.dmg/(q.hp+(q.sh||0)));if(s==='banana'||s==='cart'){if(q.fl||q.bld)return-.5}return f*(CK[k]?q.c:1)-c.c*.8};
/* 这张牌最克谁、最怕谁（牌的说明里用） */
export function rel(k){const c=CK[k],L=CARDS.filter(q=>q.t!=='s'&&q.k!==k&&q.at);if(c.t==='s'){if(!c.dmg||k==='lid')return{g:[],b:[]};return{g:L.map(q=>[q.k,spv(k,q.k)]).sort((a,b)=>b[1]-a[1]).filter(q=>q[1]>.2).slice(0,3).map(q=>q[0]),b:[]}}const s=L.filter(q=>q.t==='u').map(q=>[q.k,c.t==='b'?gain(k,q.k):c.tg==='b'?-gain(q.k,k):(gain(k,q.k)-gain(q.k,k))/2]).sort((a,b)=>b[1]-a[1]),sp=['rain','pan','cart','lid'].map(q=>[q,spv(q,k)]).filter(q=>q[1]>.9).sort((a,b)=>b[1]-a[1]).slice(0,1).map(q=>q[0]);return{g:c.tg==='b'?[]:s.filter(q=>q[1]>.6).slice(0,3).map(q=>q[0]),b:[...sp,...s.filter(q=>q[1]<-.6).slice(-3).reverse().map(q=>q[0])].slice(0,3)}}
/* ---------- 自动组牌：有扛的、有打天上的、有拆塔的、有法术，平均三到四杯 ---------- */
export const role=dk=>{const C=dk.map(k=>CK[k]);return{avg:C.reduce((s,c)=>s+c.c,0)/mx(1,C.length),air:C.filter(c=>c.tg==='a'||c.k==='rain'||c.k==='hive').length,bld:C.filter(c=>c.tg==='b'||c.k==='pig'||c.k==='robot'||c.k==='goldie'||c.k==='ninja'||c.k==='shark'||c.k==='knight').length,tank:C.filter(c=>c.t==='u'&&c.hp>=1300).length,sp:C.filter(c=>c.t==='s').length,ar:C.filter(c=>c.ar||c.swp||c.cone||c.multi).length,cheap:C.filter(c=>c.c<=3).length,b:C.filter(c=>c.t==='b').length}};
export const rate=(dk,lv={})=>{const r=role(dk);let s=0;s-=ab(r.avg-3.5)*2.2;s+=mn(3,r.air)*2+(r.air?0:-5);s+=mn(2,r.bld)*2+(r.bld?0:-4);s+=mn(1,r.tank)*2-(r.tank>2?2:0);s+=r.sp===2?3:r.sp===1?2:r.sp===3?1:-1.5*mx(0,r.sp-3);s+=mn(3,r.ar)*1.3;s+=mn(4,r.cheap)*.6;s+=r.b===1?1.2:r.b>1?-1.2*(r.b-1):0;for(const k of dk)s+=(lv[k]||1)*.22+CK[k].q*.12;return s};
export function auto(pool,lv={},must=[],R=Math.random,n=140){pool=pool.filter(k=>CK[k]);let b=null,q=-1e9;const M=must.filter(k=>pool.includes(k)).slice(0,8);for(let i=0;i<n;i++){const L=M.slice(),P=pool.filter(k=>!L.includes(k));while(L.length<8&&P.length)L.push(P.splice(Math.floor(R()*P.length),1)[0]);const s=rate(L,lv)+R()*1.2;if(s>q){q=s;b=L}}return b||pool.slice(0,8)}
/* 牌组少了什么，用一句人话提醒 */
export function tips(dk){const r=role(dk),o=[];if(dk.length<8)return['还差 '+(8-dk.length)+' 张牌'];if(!r.air)o.push('没有打得到天上的牌，蜜蜂来了会很惨');else if(r.air<2)o.push('打得到天上的牌只有一张，再多放一张比较稳');if(!r.bld)o.push('没有专门拆塔的牌，很难赢');if(!r.sp)o.push('没有法术，小鸡一大群时会很头痛');if(r.sp>3)o.push('法术太多，场上会没有人');if(!r.tank)o.push('没有大块头扛在前面');if(r.avg>4.2)o.push('牌都太贵了，橘子汁会不够喝');if(r.b>2)o.push('建筑太多，没有人去进攻');if(!r.ar)o.push('没有一次打一片的牌');return o.slice(0,2)}
export const foe=(i,ar,R=Math.random)=>{const F=FOES[i%FOES.length],pool=CARDS.filter(c=>c.a<=ar).map(c=>c.k);const s=F.s.filter(k=>pool.includes(k));return{...F,dk:auto(pool,{},s,R,60)}};
/* ---------- 难度：th 多久想一次 er 几成会随便乱出 re 看到有人来多久才反应 co 懂多少克制 sp 懂多少法术 fu 汁存到几杯才进攻 wa 汁满了还在发呆几秒 mob 看台满了多久才想到要冲 ---------- */
export const LV=[{n:'简单',c:'#5fb84a',th:[4,6.6],er:.62,re:3.2,co:.1,sp:.1,fu:7,wa:2,mob:10},{n:'普通',c:'#2f8cf0',th:[2,3.7],er:.35,re:2,co:.45,sp:.45,fu:8,wa:1,mob:6},{n:'困难',c:'#f0901a',th:[1.2,2.4],er:.19,re:1.3,co:.74,sp:.7,fu:8.8,wa:.2,mob:3.5},{n:'疯狂',c:'#e8303a',th:[.5,1],er:.02,re:.6,co:1,sp:1,fu:9.3,wa:0,mob:1.5}];
export const PLY={th:[1.6,3],er:.3,re:1.7,co:.55,sp:.5,fu:8.2,wa:.6,mob:5};/* 一般玩家大概的样子，用来量难度 */
export const brain=(s,q,R=Math.random)=>({s,q,R,n:1.2+R()*1.5,see:{},pick:null,ft:0});
const W=u=>{const d=UD[u.k];return(d.c||1)/(d.cnt||1)*(.35+.65*u.h/u.m)*(u.mb?.4:1)};
/* 每一步叫一次。回 null 没动作；{think} 正在想；{s,k,x,y} 出牌 */
export function think(B,A,dt){const s=A.s,q=A.q,S=B.S[s],R=A.R,g=s?-1:1;if(B.over||B.nx>0)return null;A.n-=dt;
 for(const u of B.U)if(u.s!==s&&A.see[u.i]==null)A.see[u.i]=B.t;
 if(A.pick){if((A.pick.t-=dt)>0)return null;const p=A.pick;A.pick=null;if(p.k!=='mob'&&(!S.h.includes(p.k)||S.j<CK[p.k].c))return null;return{s,k:p.k,x:p.x,y:p.y}}
 A.ft=S.sw>=B.cap-1e-6?A.ft+dt:0;if(A.n>0)return null;A.n=q.th[0]+R()*(q.th[1]-q.th[0]);
 const F=B.U.filter(u=>u.s!==s&&!u.x_&&(B.t-(A.see[u.i]??B.t))*.05>=q.re),M=B.U.filter(u=>u.s===s&&!u.x_),ln=u=>u.x<0?0:1,Y=u=>u.y*g,mv=u=>!UD[u.k].bld,tw=(L,l)=>L.find(u=>u.k==='tw'&&ln(u)===l);
 const j=S.j,H=S.h.filter(k=>CK[k].c<=j+1e-6),jt=n=>(n+(R()-.5)*(1+q.er*3)),px=x=>cl(x,-WX+.6,WX-.6),put=(k,x,y)=>act(A,k,px(x),g*cl(y,-10.3,10.3));
 const th=[0,0],my=[0,0],fr=[-20,-20],E=[[],[]];for(const u of F)if(mv(u)&&Y(u)<4.4){const l=ln(u);th[l]+=W(u);E[l].push(u)}for(const u of M)if(mv(u)&&u.k!=='orange'||mv(u)){const l=ln(u);my[l]+=W(u);if(Y(u)>fr[l])fr[l]=Y(u)}else if(UD[u.k].lf&&!UD[u.k].trap&&!UD[u.k].juice)my[ln(u)]+=W(u)*.6;
 /* 看台满了 */if(A.ft>q.mob*(.5+R())){const l=th[0]-my[0]>th[1]-my[1]?0:1,df=th[l]-my[l]>2.2,a=my[0]>my[1]?0:1,L=df?l:a;return put('mob',jt(L?BX:-BX),df?-5:-2.4)}
 if(!H.length)return null;
 /* 有时候就是会乱出 */if(R()<q.er){if(j<q.fu&&!(th[0]+th[1]>1.5&&R()<.5))return null;const k=H[Math.floor(R()*H.length)],c=CK[k],a=R()<.5?-1:1;if(c.t==='s'){const L=F.length?F:B.U.filter(u=>u.s!==s);const t=L[Math.floor(R()*L.length)];return t?put(k,jt(t.x),jt(t.y*g)):null}return put(k,a*(1.5+R()*5.5),-2-R()*7.5)}
 /* 法术：算好他们等一下会走到哪，打得到够多才丢 */let b=null;if(R()<q.sp)for(const k of H){const c=CK[k];if(c.t!=='s')continue;const own=k==='spice'||k==='popcorn',lt=own?.6:k==='pan'?1.2:k==='rain'?1.15:k==='fridge'?.8:.6,fy=w=>UD[w.k].bld||!w.mv?w.y:w.y+(w.s?-1:1)*UD[w.k].sp*lt,L=own?M.filter(mv):F.filter(u=>!UD[u.k].trap);let top=0;for(const u of L){const x=u.x,y=fy(u);let v=0;for(const w of own?M:B.U){if(!own&&w.s===s||w.x_)continue;const e=UD[w.k],dx=w.x-x,dy=fy(w)-y,r=(k==='cart'?1.6:k==='banana'?1.7:c.ar||2)+e.r*.6;if(k==='cart'?ab(dx)>r||ab(dy)>4.5:dx*dx+dy*dy>r*r)continue;if(own){if(e.bld)continue;v+=k==='spice'?(w.w||w.g&&Y(w)>-2?.42:.08)*W(w):mn(1,(w.m-w.h)/240)*.9*mn(1,W(w))}else if(w.k==='tw'||w.k==='kg'){const n=(c.dmg||0)*.36;v+=w.h<=n?(B.sud||w.k==='kg'?20:5):n/w.m*(B.ph?14:7)+(k==='fridge'&&M.filter(m=>mv(m)&&(m.x-w.x)*(m.x-w.x)+(m.y-w.y)*(m.y-w.y)<26).reduce((a,m)=>a+W(m),0)>3?2.4:0)}else if((k==='banana'||k==='cart')&&(e.fl||e.bld))continue;else if(k==='banana')v+=mn(.55,W(w)*.4);else if(k==='fridge')v+=W(w)*.42;else if(k==='whistle')v+=W(w)*.22;else v+=W(w)*mn(1,c.dmg/w.h)*(w.h<=c.dmg?1.1:.8)+(k==='lid'?mn(.25,W(w)*.15):0)}
   if(k==='popcorn')v+=S.sw>B.cap-2.4&&S.sw<B.cap?1.6:.35;if(k==='whistle')v+=B.S[1-s].sw>6?2.3:B.S[1-s].sw>3?1:.2;v-=c.c*(q.sv||1.25)*(j>9.6?.75:1);if(v>top){top=v;if(!b||v>b[3])b=[k,x,y*g,v]}}}
 if(b&&b[3]>.12){if(b[0]==='cart')b[2]-=2.2;return put(b[0],b[1]+(R()-.5)*q.er*2.5,b[2]+(R()-.5)*q.er*2.5)}
 /* 守：哪条路比较危险，用刚好够的牌挡 */const nd=l=>th[l]-my[l]*(fr[l]>5?.25:.8)-(tw(M,l)?.5:0),l=nd(0)>nd(1)?0:1,need=nd(l);
 if(need>.35){const L=E[l],w=th[l]||1,cx=L.reduce((a,u)=>a+u.x*W(u),0)/w,cy=mn(...L.map(Y)),only=L.every(u=>UD[u.k].tg==='b');let best=null,bs=-1.2-(cy<-3?2:0);for(const k of H){const c=CK[k];if(c.t==='s'||c.juice)continue;let e=0;for(const u of L){const n=CK[u.k]?u.k:'cat';e+=W(u)/w*(q.co*gain(k,n)+(1-q.co)*(R()*5-2.5))}e=e*mn(1.5,.6+need*.16)-mx(0,c.c-need-1.6)*.45*q.co;if(c.tg==='b')e-=4*q.co;if(c.t==='b'&&only)e+=1.5*q.co;if(k==='spring')e-=.4;e+=(R()-.5)*(1-q.co)*3;if(e>bs){bs=e;best=k}}
  if(best){const c=CK[best];let x=cx,y;if(c.t==='b'){x=cx*.42;y=-4.7;if(best==='spring'){x=cx;y=mx(-7.5,cy-2.2)}if(best==='fan')y=-5.6}else if(c.rg>3){x=cx*.62;y=mx(-9.8,mn(-6,cy-4.8))}else{x=cx*.94;y=mx(-9.6,mn(-2,cy-.9))}return put(best,jt(x),jt(y))}}
 if(A.w0>0){A.w0-=1;return null}
 /* 攻：先跟上已经冲出去的，再来是汁快满了才开新的一路 */const a=my[0]*(fr[0]>-6?1:.4)>my[1]*(fr[1]>-6?1:.4)?0:1,full=B.ph?mn(q.fu,8.2):q.fu;
 if(my[a]>2.4&&fr[a]>-5&&j>=(B.ph?4:5.2)&&need<1){let best=null,bs=-9;for(const k of H){const c=CK[k];if(c.t!=='u')continue;const v=(c.rg>3?2.4:c.heal?2:c.ar||c.swp||c.cone?1.8:c.tg==='b'?1.6:1)*q.co-c.c*.12+(j-c.c>1?.4:0)+R()*(2.4-q.co*1.6);if(v>bs){bs=v;best=k}}if(best){const c=CK[best];return put(best,jt(a?BX:-BX),c.any?6.5:mn(-1.6,fr[a]-(c.rg>3?3.2:1.6)))}}
 if(j>=full){let best=null,bs=-9;const wk=[0,1].filter(l=>!!tw(F,l)||!B.U.some(u=>u.s!==s&&u.k==='tw')).sort((x,y)=>(tw(F,x)?.h??0)-(tw(F,y)?.h??0)),L=R()<.35+q.co*.5&&wk.length?wk[0]:R()<.5?0:1;for(const k of H){const c=CK[k];if(c.t==='s')continue;const tank=c.t==='u'&&c.hp>=1300;let v=c.juice?(B.ph?.5:4.6):c.sp_?3:c.t==='b'?-1:tank?3.4:c.tg==='b'?2.6:c.any?2.2:c.sp>=1.8?1.9:1.5;v=v*q.co+R()*(3-q.co*2);if(v>bs){bs=v;best=k}}
  if(best){const c=CK[best],tank=c.t==='u'&&c.hp>=1300,x=L?BX:-BX;if(c.any){const t=tw(F,L)||B.U.find(u=>u.k==='kg'&&u.s!==s);if(t)return put(best,t.x+(t.x<0?1.6:-1.6),t.y*g-1.2)}return put(best,jt(c.t==='b'?x*.7:x),c.t==='b'?-6.6:tank&&!B.sud?-9.8:c.tg==='b'||c.sp>=1.8||c.run?-1.7:-7.6)}}
 return null}
const act=(A,k,x,y)=>{A.pick={k,x,y,t:.3+A.R()*(.3+A.q.er*.6)};if(A.q.wa&&A.R()<.3)A.w0=1;return{think:1,k}};
