# 自走棋：真人对战。只改商业版。
def view(s,rp):
    s=rp(s,"function gsave(){if(MDE)return;","function gsave(){if(MDE||CN)return;")
    s=rp(s,"async function goFight(){if(st!=='prep'||BUSY)return;","async function goFight(){if(st!=='prep'||BUSY)return;if(CN){const p=me();if(p.pick){pickUI();return}if(!all(p).length){SX.no();shopO(1);toast('先买一个角色吧');return}cnSub();return}")
    s=rp(s,"$('go2').textContent=isMon(G.round)?'打野怪':'开战';gsave();","$('go2').textContent=CN?'准备好了':isMon(G.round)?'打野怪':'开战';gsave();if(CN)cnNext();")
    s=rp(s,"const R_=[];for(const m of G.M){const w=m===WM_?W:runF(mkW(G,m));R_.push(...fightRes(G,m,w))}const my=","const R_=[];if(CN)R_.push(...cnRes());else for(const m of G.M){const w=m===WM_?W:runF(mkW(G,m));R_.push(...fightRes(G,m,w))}const my=")
    s=rp(s,"if(p.hp<=0||G.over){finish();return}enterPrep(1);","if(p.hp<=0||G.over){finish();return}BUSY=false;enterPrep(1);")
    s=rp(s,"function finish(){if(MDE)","function finish(){if(CN){cnFinish();return}if(MDE)")
    s=rp(s,"acc-=DT;tick(W);play(W.ev.splice(0))","acc-=DT;tick(W.w0||W);play(W.ev.splice(0))")
    s=rp(s,"$('pause').addEventListener('click',()=>{if(!/prep|fight/.test(st))return;","$('pause').addEventListener('click',()=>{if(CN){cnPause();return}if(!/prep|fight/.test(st))return;")
    s=rp(s,"if(e.target.closest('[data-g]')){paused=false;","if(CN&&e.target.closest('[data-h]')){$('pz').hidden=true;cnOff();clrW();clrP();title();return}if(e.target.closest('[data-g]')){paused=false;")
    s=rp(s,"/* ---------- 首页 ---------- */",open('app-tools/chessnet.js',encoding='utf-8').read()+"/* ---------- 首页 ---------- */")
    s=rp(s,'<button class="go" id="go" disabled>载入中…</button>','<button class="go" id="go" disabled>载入中…</button><button class="rmbtn" id="bnt"><b>真人对战</b><small>找好友，最多 8 个人</small></button>')
    s=rp(s,'<div id="title">','<div id="nbar" hidden></div><div id="title">')
    s=rp(s,"let ICN=0;HOW.mount(","if(/[?&]rm=/.test(location.search)){const iv=setInterval(()=>{if(st==='title'&&!$('go').disabled){clearInterval(iv);cnRoom().then(r=>r.entry()).catch(()=>toast('联机载入失败，连上网络再试'))}},200)}\nlet ICN=0;HOW.mount(")
    s=rp(s,"window.DBG={","window.DBG={get CN(){return CN},cnOpen,cnSub,get ROM(){return ROM},get G(){return G},get W(){return W},get st(){return st},S,buy,canBuy,place,all,")
    i=s.index('</style>')
    s=s[:i]+"#nbar{position:absolute;left:50%;top:calc(104px + env(safe-area-inset-top));transform:translateX(-50%);z-index:6;display:flex;align-items:center;gap:7px;background:rgba(36,26,56,.86);border:2px solid #ffd23a;border-radius:999px;color:#fff;padding:5px 15px;font-weight:900;font-size:14.5px;white-space:nowrap;pointer-events:none}#nbar[hidden]{display:none}#nbar b{font-size:20px;color:#ffe27a;min-width:1.2em;text-align:center}#nbar .hot{color:#ff7a5a}\n"+s[i:]
    return s
