# 跑酷：多人一起跑。只改商业版。
def view(s,rp):
    s=rp(s,"function loadChar(k){return loaded[k]||(loaded[k]=new Promise(","function loadChar(k,ck=k){return loaded[ck]||(loaded[ck]=new Promise(")
    s=rp(s,"const n=Math.max(0,Math.min(2,lane+d));if(n!==lane){","const n=Math.max(0,Math.min(NR?3:2,lane+d));if(n!==lane){")
    s=rp(s,"mvLane(d);beep(380,.06,'triangle',.04)}}","mvLane(d);beep(380,.06,'triangle',.04);if(NR)nrBump(d)}}")
    s=rp(s,'async function chase(T_){if(W.big)return;','async function chase(T_){if(W.big||NR)return;')
    s=rp(s,"const cl_=l=>Math.max(0,Math.min(2,l|0));","const cl_=l=>Math.max(0,Math.min(NR?3:2,l|0));") if "const cl_=l=>Math.max(0,Math.min(2,l|0));" in s else s
    s=rp(s,"function fruitLine(l,z,ft,item){if(!item&&","function fruitLine(l,z,ft,item){if(item==='_')item='';else if(!item&&")
    s=rp(s,"const put=(k,l,z,x)=>{const K=KIND[k],m=mkO(K);","const put=(k,l,z,x)=>{const K=KIND[k],m=mkO(K);if(NR)m.scale.x*=.86;")
    s=rp(s,"function over(){st='over';","function over(){if(NR){if(nrHit())return;nrWait()}st='over';")
    s=rp(s,"setTimeout(()=>{if(st!=='over')return;if(revN<3","setTimeout(()=>{if(st!=='over'||NR)return;if(revN<3")
    s=rp(s,"(MDE==='inf'?Math.min(26,t*.07):MDE?7:0);if(TUT)speed=14;","(MDE==='inf'?Math.min(26,t*.07):MDE?7:0);if(NR)speed=nrSpd(dist)*(NR.bo>0?1.25:1)*(NR.sl>0?.5:1)*nrPull();if(TUT)speed=14;")
    s=rp(s,"nextRow-=adv;if(nextRow<=0&&!WP&&(!gateO||gateO.doors)){spawnRow();landSafe()}fillGap(dt);","if(NR)nrRow();else{nextRow-=adv;if(nextRow<=0&&!WP&&(!gateO||gateO.doors)){spawnRow();landSafe()}fillGap(dt)}")
    s=rp(s,"{if(TUT)continue;if(MDE){mdHit(o);continue}","{if(TUT||NR&&NR.iv>0)continue;if(MDE){mdHit(o);continue}")
    s=rp(s,"rec=MDE?false:lbRec();if(!MDE&&d>best)","rec=MDE||NR?false:lbRec();if(!MDE&&!NR&&d>best)")
    s=rp(s,"function home(){if(st!=='over')return;xpEnd();","function home(){if(st!=='over')return;if(!NR)xpEnd();")
    s=rp(s,"function pause(){if(st!=='run'||paused)return;","function pause(){if(NR){if(!document.hidden&&st==='run')nrPause();return}if(st!=='run'||paused)return;")
    s=rp(s,"  if(P){P.mixer.update(dt);motion(dt);","  if(NR)nrTick(dt,adv);\n  if(P){P.mixer.update(dt);motion(dt);")
    s=rp(s,"let revN=0,rvT=0,","\n"+open('app-tools/runnet.js',encoding='utf-8').read()+"\nlet revN=0,rvT=0,")
    s=rp(s,'<button id="go" disabled>载入中…</button>','<button id="go" disabled>载入中…</button><button class="rmbtn" id="bnt"><b>两人竞速</b><small>四条道，先到终点的赢</small></button>')
    s=rp(s,'<div id="tu" hidden></div>','<div id="nrh" hidden></div><button id="nrb" hidden><b>📦</b><small>丢箱子</small></button><div id="tu" hidden></div>')
    s=rp(s,"#sk{position:fixed;","""#nrh{position:fixed;left:10px;top:calc(118px + env(safe-area-inset-top));z-index:5;pointer-events:none;display:grid;gap:3px}#nrh[hidden],#nrb[hidden]{display:none}#nrh div{display:flex;align-items:center;gap:5px;background:rgba(40,22,8,.62);color:#fff;border-radius:9px;padding:3px 8px 3px 6px;font-size:13px;font-weight:800}#nrh u{position:relative;display:block;width:150px;height:20px;margin-top:12px;background:linear-gradient(rgba(255,255,255,.85),rgba(255,255,255,.85)) 0 8px/100% 5px no-repeat;text-decoration:none}#nrh s{position:absolute;top:2px;width:15px;height:15px;margin-left:-7px;border-radius:50%;background:#f08a1a;border:2px solid #fff;z-index:1}#nrh s.o{background:#3f8fe0;z-index:0}#nrh em{position:absolute;left:0;top:19px;font:800 12.5px system-ui;color:#fff;text-shadow:0 1px 3px #000}#nrh .me{background:rgba(240,138,26,.92)}#nrh .x{opacity:.6}#nrh span{max-width:5em;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}#nrh i{font-style:normal;font-size:11px;white-space:nowrap}#nrh.hot::after{content:'';position:fixed;inset:0;box-shadow:inset 0 0 46px 14px rgba(255,60,30,.75)}
#nrb{position:fixed;left:16px;bottom:calc(26px + env(safe-area-inset-bottom));z-index:5;width:74px;height:74px;border-radius:50%;border:3px solid #fff;color:#fff;padding:0;display:grid;place-items:center;align-content:center;background:conic-gradient(#e0402a var(--p,0%),#6a5a52 0);box-shadow:0 5px 0 #7a1c10;opacity:.85;touch-action:none}#nrb b{font-size:24px;font-weight:900;line-height:1}#nrb small{font-size:12px;font-weight:800}#nrb.ok{opacity:1;animation:nrb .7s infinite alternate}@keyframes nrb{to{transform:scale(1.1)}}
#sk{position:fixed;""")
    s=rp(s,"window.G={mdGo,","{if(/[?&]rm=/.test(location.search)){const iv=setInterval(()=>{if(st==='ready'&&P){clearInterval(iv);nrRoom().then(r=>r.entry()).catch(()=>toast('联机载入失败，连上网络再试'))}},200)}}\nwindow.G={get NR(){return NR},get rawObs(){return obs},get lane(){return lane},mv:d=>doMove(d),nrOpen,get ROM(){return ROM},nrPush,mdGo,")
    return s
