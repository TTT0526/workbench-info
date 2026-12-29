/* ---------- 两个人对战的连线 ----------
   不直接连对方的手机（那样会看到彼此的 IP），全部经过 Firebase。
   房主那边算输赢；客人那边自己先跑一样的规则，收到房主的结果再对齐，所以推下去马上有反应。 */
import {step,dash,skill,mkTop} from './rules.js';
export const DT=1/90;const r2=x=>Math.round(x*100)/100,cl=(v,a,b)=>Math.max(a,Math.min(b,+v||0)),FK=['dash','pow','shield','quake','fire','ice','stun','magnet','giant','torn'];
const enc=p=>[p.id,p.tm,p.k,r2(p.x),r2(p.y),r2(p.vx),r2(p.vy),r2(p.sp),Math.round(p.en),r2(p.dc),r2(p.ix),r2(p.iy),FK.map((k,i)=>p.f[k]>0?i+':'+r2(p.f[k]):'').filter(Boolean).join(),p.mini?1:0,p.live?1:0];
/* 房主 */
export function hostSide(B,rd){let n=0,ei=0,ev=[],ack=0,age=0,ds=0,ss=0,wd=0,ws=0,ck=0;const O=B.L[1];return{host:1,
 input(m){if(!Array.isArray(m)||m[0]!==rd||!(m[1]>ack))return 0;ack=m[1];age=0;O.ix=cl(m[2],-1,1);O.iy=cl(m[3],-1,1);if(m[4]>ds){ds=m[4];wd=.3}if(m[5]>ss){ss=m[5];ws=.5}return 1},
 tick(){ck+=DT;age+=DT;if(wd>0){wd-=DT;if(dash(B,O))wd=0}if(ws>0){ws-=DT;if(skill(B,O))ws=0}const i=B.ev.length;step(B,DT);void i},
 /* 画面处理事件之前先抄一份给对方 */
 note(){for(const e of B.ev){const p=e.p;let x=null;if(e.e==='skill')x=[e.s,e.q?e.q.id:-1];else if(e.e==='dash'&&p!==O||e.e==='burst'||e.e==='stop')x=[];else if(e.e==='out')x=[r2(p.x),r2(p.y)];else if(e.e==='rain')x=[r2(e.x),r2(e.y)];else if(e.e==='end')x=[B.win];if(x)ev.push([++ei,e.e,p?p.id:-1,...x,ck])}ev=ev.filter(e=>ck-e[e.length-1]<2.5).slice(-14)},
 pack(){return JSON.stringify([rd,++n,ack,Math.round(age*90),r2(B.t),B.L.filter(p=>!p.mini||p.live).map(enc),ev.map(e=>e.slice(0,-1))])}}}
/* 客人：B.L[0] 是对手（房主），B.L[1] 是自己；队伍号对调，自己永远是 0 */
export function guestSide(B,rd,o={}){B.g=1;let n=0,le=0,seq=0,H=[],dn=0,sn=0,ck=0,lh=-9;const me=B.L[1];const flip=t=>t===0?1:0;return{host:0,
 dash(){if(!dash(B,me))return 0;dn++;me.nd=1;return 1},skill(){if(me.en<100||!me.live||me.f.ice>0)return 0;sn++;return 1},
 tick(){ck+=DT;seq++;H.push([seq,me.ix,me.iy,me.nd]);me.nd=0;if(H.length>80)H.shift();const i=B.ev.length;step(B,DT);keep(i)},
 pack(){return JSON.stringify([rd,seq,r2(me.ix),r2(me.iy),dn,sn])},
 apply(m){if(!Array.isArray(m)||m[0]!==rd||!(m[1]>n))return 0;n=m[1];const old=new Map(B.L.map(p=>[p.id,[p.x+(p.ox||0),p.y+(p.oy||0)]])),ids=new Set(),out=[];
  for(const a of m[5]){ids.add(a[0]);let p=B.L.find(q=>q.id===a[0]);if(!p){p=mkTop({k:a[2],tm:flip(a[1]),fair:1});p.id=a[0];if(a[13]){p.mini=1;p.r=.34;p.m=.4;p.own=B.L[a[1]]}B.L.push(p);out.push({e:'born',p})}
   const was=p.live;p.x=a[3];p.y=a[4];p.vx=a[5];p.vy=a[6];p.sp=a[7];p.en=a[8];p.dc=a[9];if(p!==me){p.ix=a[10];p.iy=a[11]}for(const k of FK)p.f[k]=0;for(const s of a[12]?a[12].split(','):[]){const[i,v]=s.split(':');p.f[FK[i]]=+v}p.live=a[14];if(was&&!p.live)p.gone=1}
  for(const p of B.L)if(p.mini&&!ids.has(p.id)&&p.live){p.live=0;out.push({e:'gone',p})}B.L=B.L.filter(p=>!p.mini||p.live);
  /* 从房主知道的那一刻，把自己之后的操作重跑一遍 */B.t=m[4];B.pc={};const from=m[2]+m[3],ix=me.ix,iy=me.iy,i0=B.ev.length;let c=0;if(m[2]>0)for(const h of H)if(h[0]>from&&c++<45){me.ix=h[1];me.iy=h[2];if(h[3])dash(B,me);step(B,DT)}me.ix=ix;me.iy=iy;
  const rp=B.ev.splice(i0).filter(e=>e.e==='hit');if(rp.length&&ck-lh>.3){B.ev.push(rp[rp.length-1]);lh=ck}
  for(const p of B.L){const q=old.get(p.id);if(!q)continue;const dx=q[0]-p.x,dy=q[1]-p.y,l=Math.hypot(dx,dy);if(l<2.2){p.ox=dx;p.oy=dy}else p.ox=p.oy=0}
  for(const e of m[6])if(e[0]>le){le=e[0];const p=B.L.find(q=>q.id===e[2])||null;if(e[1]==='skill')out.push({e:'skill',p,s:e[3],q:B.L.find(q=>q.id===e[4])});else if(e[1]==='rain')out.push({e:'rain',p,x:e[3],y:e[4]});else if(e[1]==='out'||e[1]==='stop'){if(p){p.live=0;p.dead=e[1];if(e[1]==='out'){p.x=e[3];p.y=e[4]}out.push({e:e[1],p})}}else if(e[1]==='end'){B.end=1;B.win=flip(e[3]);out.push({e:'end',p:null})}else if(p)out.push({e:e[1],p})}
  for(const e of out)if(e.p||e.e==='end')B.ev.push(e);return 1},
 ease(dt){const k=Math.exp(-dt*11);for(const p of B.L){p.ox=(p.ox||0)*k;p.oy=(p.oy||0)*k}}};
 function keep(i){const a=B.ev.splice(i);for(const e of a)if(e.e==='hit'){if(ck-lh>.1){lh=ck;B.ev.push(e)}}else if(e.e==='wall'||e.e==='dash'&&e.p===me)B.ev.push(e)}}
/* 管道：s 是慢的（谁在、选什么、准备好没），q 是快的（每秒十几次的位置和操作） */
export async function link(peer,cb){const me=Acct.user.uid,P='vs/'+SOC.pid(me,peer),u=x=>SOC.DB+'/'+P+'/'+x+'.json';let es=null,dead=0,fly=0,last='';const got=(k,v)=>{if(k==='s')cb.s(v&&v.d?{...J(v.d),t:v.t}:null);else if(k==='q'&&typeof v==='string')cb.q(J(v))};const J=x=>{try{return JSON.parse(x)}catch(e){return null}};
 await SOC.q('DELETE',P+'/'+me);const open=async()=>{if(dead)return;const t=await Acct.token();if(dead)return;es=new EventSource(u(peer)+'?auth='+encodeURIComponent(t));const f=e=>{const d=J(e.data);if(!d)return;const p=d.path.split('/').filter(Boolean);if(!p.length){const v=d.data||{};if(e.type==='patch'){for(const k in v)got(k,v[k])}else{got('s',v.s);got('q',v.q)}}else if(p.length===1)got(p[0],d.data);else if(p[0]==='s')SOC.q('GET',P+'/'+peer+'/s').then(v=>got('s',v)).catch(()=>{})};es.addEventListener('put',f);es.addEventListener('patch',f);const re=()=>{es.close();setTimeout(open,1200)};es.addEventListener('auth_revoked',re);es.addEventListener('cancel',re);es.onerror=()=>{if(es.readyState===2)re()}};await open();
 return{slow(o){last=JSON.stringify(o);return SOC.q('PUT',P+'/'+me+'/s',{d:last,t:{'.sv':'timestamp'}})},
  async fast(x){if(fly>3||dead)return;fly++;try{const t=await Acct.token();await fetch(u(me+'/q')+'?print=silent&auth='+encodeURIComponent(t),{method:'PUT',body:JSON.stringify(x),cache:'no-store'})}catch(e){}finally{fly--}},
  close(){if(dead)return;dead=1;if(es)es.close();SOC.q('DELETE',P+'/'+me,undefined,1).catch(()=>{})}}}
