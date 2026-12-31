"""自走棋：站位课。只改商业版。"""
import os
def view(s,rp):
    js=open(os.path.join(os.path.dirname(__file__),'chessles.js'),encoding='utf-8').read()
    s=rp(s,"function mdGo(m){","function mdGo(m){if(m==='les'){lesGo();return}")
    s=rp(s,"function mdEnd(){const m=MDE;if(!m)return;","function mdEnd(){if(MDE==='les'){lesQuit(0);return}const m=MDE;if(!m)return;")
    s=rp(s,"const mkW=(G,m,flip)=>{const s=(G.seed*31+G.round*977+m.a*13+(m.b||0)*7)>>>0;","const mkW=(G,m,flip)=>{const s=G.fs!=null?G.fs:(G.seed*31+G.round*977+m.a*13+(m.b||0)*7)>>>0;")
    s=rp(s,"for(const[id,v]of VP)if(!keep.has(id)){delV(v);VP.delete(id)}}","for(const[id,v]of VP)if(!keep.has(id)&&!v.foe){delV(v);VP.delete(id)}}")
    s=rp(s,"camSet();if(ICN){","if(LES)lesTick(raw);camSet();if(ICN){")
    s=rp(s,"function play(ev){for(const e of ev){","function play(ev){if(LES)lesEv(ev);for(const e of ev){")
    s=rp(s,"async function endFight(){st='after';","async function endFight(){if(LES){lesEnd();return}st='after';")
    s=rp(s,"if(e.type==='pointercancel'||st!=='prep')return;if(D.st){","if(e.type==='pointercancel'||st!=='prep')return;if(LES&&(D.st||D.c&&D.c.b!=null)){SX.no();toast('这一课只在棋盘上挪位置');return}if(D.st){")
    s=rp(s,"const v=pick(e,VP);if(!v)return;if(view!==ME)","const v=pick(e,VP);if(!v)return;if(v.foe){uInfo(v.u,0);return}if(LES&&!LES.s){toast('先看这一场，下一场换你摆');return}if(view!==ME)")
    s=rp(s,"hud();tutN()};addEventListener('pointerup',dgE)","hud();tutN();if(LES)lesMark()};addEventListener('pointerup',dgE)")
    s=rp(s,"for(const q of live(G))if(q.i!==ME)botTurn(G,q);G.M=","if(!LES)for(const q of live(G))if(q.i!==ME)botTurn(G,q);G.M=")
    s=rp(s,"if(st==='prep'&&G&&G.round===n&&!paused&&!pickUI())shopO(1)","if(st==='prep'&&G&&G.round===n&&!paused&&!LES&&!pickUI())shopO(1)")
    s=rp(s,"async function goFight(){if(st!=='prep'||BUSY)return;","async function goFight(){if(st!=='prep'||BUSY)return;if(LES){lesEl.a.hidden=true;LES.mk=null}")
    s=rp(s,"/* ---------- 一整局：8 个人 ---------- */","/* ---------- 一整局：8 个人 ---------- */\n",)
    # 商业版在整页最外层放了 data-g（记是哪个游戏），暂停页原来用 closest('[data-g]') 认「继续」，结果三个按钮全被当成继续。改成只认按钮
    s=rp(s,"if(e.target.closest('[data-g]')){paused=false;","if(e.target.closest('button[data-g]')){paused=false;")
    s=rp(s,"<p>${MDE?'想停就按结束，橘子会带走。':","<p>${LES?'这堂课随时可以停，不算成绩。':MDE?'想停就按结束，橘子会带走。':")
    s=rp(s,"data-h>${MDE?'结束，拿橘子回家':'回首页'}","data-h>${LES?'不学了，回首页':MDE?'结束，拿橘子回家':'回首页'}")
    # 课的代码放在主程序的最后面（所有东西都准备好以后）
    s=rp(s,"function hideO(){for(const o of ovs)$(o).hidden=true}",js+"\nfunction hideO(){for(const o of ovs)$(o).hidden=true}")
    s=rp(s,"</style>","""#lsp{position:absolute;left:50%;top:calc(58px + env(safe-area-inset-top));transform:translateX(-50%);width:min(92%,430px);z-index:5;background:rgba(18,16,48,.9);border:2px solid rgba(255,255,255,.35);border-radius:18px;padding:10px 14px;color:#fff;font:800 14.5px/1.5 var(--f);text-align:center;pointer-events:none}#lsp b{color:#ffd54a}
#lsm{position:absolute;left:0;top:0;z-index:4;background:#ff4a8a;color:#fff;font:900 13px/1 var(--f);padding:7px 10px;border-radius:12px;white-space:nowrap;pointer-events:none;box-shadow:0 3px 0 rgba(0,0,0,.3)}#lsm:after{content:'';position:absolute;left:50%;bottom:-7px;margin-left:-7px;border:7px solid transparent;border-top-color:#ff4a8a;border-bottom:0}
#lso .lsl{text-align:left;margin:4px 6px 14px}#lso .lsl p{margin:7px 0;font:700 15px/1.5 var(--f);color:#3a2a1a}#lso .lsl b{color:#d8402a}#lso .lsl i{color:#7a5a2a}
html.les #eco>:not(#go2),html.les #pls,html.les #trs,html.les #its,html.les #sell,html.les #look,html.les #tpp,html.les #rd,html.les #cnt{display:none!important}html.les #eco{justify-content:center}html.les #go2{min-width:180px}
@media(max-height:520px){#lsp{top:8px;width:min(52%,430px);font-size:13px;padding:7px 12px}}
</style>""",)
    return s
