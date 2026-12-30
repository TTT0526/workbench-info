/* ---------- 公开找人：排队、配对 ----------
   排队的人各放一张纸条：段位分、时间、版本。后来的人挑一个最接近的，把自己的编号写在对方的纸条上，同时撕掉自己的。
   服务器规则保证：同一张纸条只有一个人写得上去，两个人同时互挑也只会成功一次。 */
const AGE=26000,VER=1;
export function findMatch(game,r,cb){const me=Acct.user.uid,P='mq/'+game,T={'.sv':'timestamp'};let dead=0,t0=performance.now(),hb=0,mine=0,to=0,fails=0;const skip=new Set(cb.skip||[]);
 const put=async()=>{await SOC.q('PUT',P+'/'+me,{r:Math.round(r),t:T,v:VER});mine=1;hb=performance.now()};
 const end=(peer,own)=>{dead=1;clearTimeout(to);cb.found(peer.u,peer.r,own)};
 const tick=async()=>{if(dead)return;try{if(!SOC.me)await SOC.card();if(!mine)await put();else if(performance.now()-hb>8000){hb=performance.now();await SOC.q('PATCH',P+'/'+me,{t:T})}if(dead)return;
   const L=await SOC.q('GET',P+'?orderBy="t"&startAt='+(SOC.now()-AGE)+'&limitToLast=60')||{};if(dead)return;const m=L[me];
   if(m&&m.w){const q=L[m.w];end({u:m.w,r:q?q.r:r},1);return}
   if(!m){const x=await SOC.q('GET',P+'/'+me);if(dead)return;if(x&&x.w){end({u:x.w,r},1);return}mine=0}
   const w=(performance.now()-t0)/1000,gap=w<6?150:w<14?400:1e9,C=Object.keys(L).filter(k=>k!==me&&!L[k].w&&L[k].v===VER&&!skip.has(k)&&Math.abs(L[k].r-r)<=gap).sort((a,b)=>Math.abs(L[a].r-r)-Math.abs(L[b].r-r));cb.wait(w,Object.keys(L).filter(k=>k!==me&&!L[k].w).length);fails=0;
   for(const k of C.slice(0,3)){if(dead||!mine)break;try{await SOC.q('PATCH',P,{[me]:null,[k+'/w']:me});if(dead){SOC.q('DELETE','mt/'+SOC.pid(me,k)+'/'+me).catch(()=>{});return}mine=0;end({u:k,r:L[k].r},0);return}catch(e){if(e.net)throw e;/* 被别人先挑走，或自己已经被挑中 */const x=await SOC.q('GET',P+'/'+me);if(dead)return;if(x&&x.w){end({u:x.w,r},1);return}if(!x)mine=0}}
  }catch(e){if(dead)return;if(!e.net&&++fails>2){stop();cb.fail(0);return}if(e.net&&++fails>5){stop();cb.fail(1);return}}
  if(!dead)to=setTimeout(tick,1700+Math.random()*900)};
 const stop=()=>{if(dead)return;dead=1;clearTimeout(to);leave(game)};tick();return{stop}}
export const leave=game=>{if(window.Acct&&Acct.user)SOC.q('DELETE','mq/'+game+'/'+Acct.user.uid,undefined,1).catch(()=>{})};
/* ---------- 段位：每段三级，每级 100 分 ---------- */
export const RK=[['木陀','#a8744a'],['铁陀','#8a94a4'],['铜陀','#c87a3a'],['银陀','#9ab0c8'],['金陀','#e8a81a'],['钻陀','#3ab4e8'],['橘王','#f0641e']];
export const rkOf=p=>{p=Math.max(0,p|0);const i=Math.min(6,Math.floor(p/300)),k=i===6?0:2-Math.floor(p%300/100),q=i===6?p-1800:p%100;return{i,n:RK[i][0]+(i===6?'':' '+['Ⅰ','Ⅱ','Ⅲ'][k]),c:RK[i][1],q,m:i===6?0:100}};
/* 赢了加多少、输了扣多少：对手越强加越多；越高段位输得越多 */
export const rkWin=(p,o,s)=>Math.round(Math.max(12,Math.min(36,24+(o-p)*.04)))+Math.min(12,Math.max(0,s-1)*4),rkLose=(p,o)=>p<300?0:Math.round(Math.max(6,Math.min(28,(p<900?12:p<1500?17:21)-(o-p)*.03)));
