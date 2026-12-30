"""跑酷排行榜多一栏「衣橱榜」：拥有的角色、衣服、帽子越稀有，分数越高。买来的、挑战玩出来的一样算。"""
def view(s,rp):
    s=rp(s,'<button data-t="me">我的记录</button>','<button data-t="wd">衣橱榜</button><button data-t="me">我的记录</button>')
    s=rp(s,"async function lbLoad(){const o=await lbReq('/lb2.json?","""/* 普通 10、稀有 30、史诗 80、传说 200、神话 500；衣服和帽子配成一对再加 60。一开始就有的不算 */
const WV=[10,30,80,200,500];function wdS(){let s=0,o=0,h=0,c=0;for(const i of new Set(S.outOwn))if(i&&OUT[i]){s+=WV[OUT[i].r]||0;o++}for(const i of new Set(S.own))if(i&&HATS[i]){s+=WV[HATS[i].r]||0;h++}for(const k of new Set(S.chOwn)){const x=CHARS.find(x=>x.k===k);if(x&&k!=='gary'){s+=WV[x.r]||0;c++}}for(const p of PAIR)if(S.outOwn.includes(p[1])&&S.own.includes(p[2]))s+=60;return{s,o,h,c}}
async function wdPush(){const U=ACT.user;if(!LBU||!U)return;const w=wdS(),c=lookE(),g=[w.s,w.o,w.h,c,U.n,U.uid].join('|');if(!w.s||S.wsent===g)return;await lbReq('/lb11/'+U.uid+'.json?auth='+encodeURIComponent(await ACT.token()),{method:'PUT',body:JSON.stringify({n:U.n,s:w.s,c,o:w.o,h:w.h,t:{'.sv':'timestamp'}})});S.wsent=g;save()}
const lbSub=r=>r.wd?`衣服 ${r.o}　帽子 ${r.h}`:fmt(r.d)+' 米';
async function lbLoad(){if(lbTab==='wd'){const o=await lbReq('/lb11.json?orderBy=%22s%22&limitToLast=100');return Object.entries(o||{}).filter(([,v])=>v&&typeof v.s==='number').map(([id,v])=>({id,wd:1,n:(ACT.nm?ACT.nm(v.n,id):cleanN(v.n))||'无名',s:v.s,o:+v.o||0,h:+v.h||0,c:v.c})).sort((a,b)=>b.s-a.s)}const o=await lbReq('/lb2.json?""")
    s=rp(s,"<i>${fmt(r.s)}</i><small>${fmt(r.d)} 米</small>","<i>${fmt(r.s)}</i><small>${lbSub(r)}</small>")
    s=rp(s,"${esc(r.n)}<small>${fmt(r.d)} 米</small>","${esc(r.n)}<small>${lbSub(r)}</small>")
    s=rp(s,"$('lbs').textContent=i>=0?'你排第","if(lbTab==='wd'){const w=wdS();$('lbs').innerHTML=`我的衣橱 <b>${fmt(w.s)}</b> 分${i>=0?'，排第 '+(i+1)+' 名':ACT.user?'':'，登录就能上榜'}<br>越稀有分数越高，买的、玩出来的都算`;return}$('lbs').textContent=i>=0?'你排第")
    s=rp(s,"try{await lbPush()}catch(e){}try{const r=await lbLoad()","try{await(lbTab==='wd'?wdPush():lbPush())}catch(e){}try{const r=await lbLoad()")
    s=rp(s,"{lbTab=b.dataset.t;lbDraw();if(lbTab==='all'&&Array.isArray(lbRows))lbPod(lbSeq)}","{const o=lbTab;lbTab=b.dataset.t;if(o===lbTab)return;if(lbTab==='me'){lbSeq++;lbDraw()}else lbOpen()}")
    s=rp(s,"S.bs=s;save();lbPush().catch(()=>{});return rec","S.bs=s;save();lbPush().catch(()=>{});wdPush().catch(()=>{});return rec")
    s=rp(s,"addEventListener('gary-acct',()=>{lbPush().catch(()=>{})})","addEventListener('gary-acct',()=>{lbPush().catch(()=>{});wdPush().catch(()=>{})})")
    s=rp(s,"window.G={get NR","window.G={wdS,lookE,get NR")
    return s
