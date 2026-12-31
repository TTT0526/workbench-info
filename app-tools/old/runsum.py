"""跑酷：跑完先出一张结算（距离、分数、橘子、离最好成绩差多少），主按钮回首页，要不要再跑自己按。"""
JS=r"""/* ---------- 结算：跑完先看这一趟跑得怎样 ---------- */
function runSum(d,sc,rec,b0){if(MDE||NR)return;let e=document.getElementById('rsum');if(!e){e=document.createElement('div');e.id='rsum';document.getElementById('app')?document.getElementById('app').append(e):document.body.append(e)}
 const far=Math.max(b0,d,1),pc=Math.min(100,Math.round(d/far*100)),nx=[300,600,1000,1500,2200,3000,4000,5500,7500,10000].find(v=>v>d)||0,tl=rec?'新纪录！':d<120?'这次出师不利':d<600?'热身完了':d<1500?'跑得不错！':d<3000?'厉害！':'神了！';
 e.innerHTML=`<div><h1>${tl}</h1><b class="big"><i>0</i> 米</b><div class="bar"><u style="width:0%"></u><em style="left:${Math.min(100,Math.round(b0/far*100))}%"></em></div><small>${rec?(b0?`比之前最好的多 ${d-b0} 米`:'第一次留下纪录'):`最好成绩 ${b0} 米，这次差 ${b0-d} 米`}</small><div class="rw"><div><x>🏅</x><b>${fmt(sc)}</b><small>分数</small></div><div><x>🍊</x><b>+${oranges}</b><small>橘子</small></div><div><x>🎯</x><b>${nx?nx+' 米':'封顶了'}</b><small>下一个目标</small></div></div><button class="h">回首页</button><button class="a">再跑一次</button></div>`;
 e.hidden=false;const n=e.querySelector('.big i'),t0=performance.now();(function tk(){const k=Math.min(1,(performance.now()-t0)/900),q=1-(1-k)**3;n.textContent=Math.round(d*q);if(k<1&&!e.hidden)requestAnimationFrame(tk)})();requestAnimationFrame(()=>requestAnimationFrame(()=>{e.querySelector('.bar u').style.width=pc+'%'}));
 e.querySelector('.h').onclick=()=>{e.hidden=true;beep(660,.07,'triangle',.08)};e.querySelector('.a').onclick=()=>{e.hidden=true;$('go').click()}}
"""
CSS="""#rsum{position:fixed;inset:0;z-index:6;display:grid;place-items:center;padding:20px;background:rgba(30,20,10,.55)}#rsum[hidden]{display:none}
#rsum>div{width:min(360px,100%);max-height:92dvh;overflow:auto;background:#fffaf0;border:4px solid #5a2a0a;border-radius:26px;padding:18px 18px 16px;text-align:center;box-shadow:0 8px 0 rgba(40,14,0,.4);animation:rsu .35s cubic-bezier(.2,1.5,.4,1)}@keyframes rsu{from{transform:scale(.7);opacity:0}}
#rsum h1{margin:2px 0 6px;font-size:27px;color:#e0480f}#rsum .big{display:block;font-size:52px;line-height:1.05;color:#3a1a06}#rsum .big i{font-style:normal}
#rsum .bar{position:relative;height:14px;border-radius:9px;background:#ead9bd;margin:10px 6px 6px;overflow:visible}#rsum .bar u{display:block;height:100%;border-radius:9px;background:linear-gradient(90deg,#ffb03a,#f0541e);transition:width 1s cubic-bezier(.2,.8,.2,1)}#rsum .bar em{position:absolute;top:-4px;width:4px;height:22px;border-radius:2px;background:#5a2a0a;transform:translateX(-2px)}
#rsum small{display:block;font-size:13px;font-weight:800;color:#8a6a4a}#rsum .rw{display:flex;gap:8px;margin:12px 0}#rsum .rw div{flex:1;background:#fff;border:2.5px solid #e8d3b0;border-radius:15px;padding:9px 2px 8px}#rsum .rw x{display:block;font-size:22px}#rsum .rw b{display:block;font-size:18px;color:#3a1a06;margin-top:2px}
#rsum button{display:block;width:100%;border:0;border-radius:17px;font-weight:900;font-family:inherit}#rsum .h{height:56px;font-size:20px;color:#fff;background:linear-gradient(#ffb03a,#f0741e);border:3px solid #7a3206;box-shadow:0 4px 0 #7a3206}#rsum .a{height:46px;margin-top:10px;font-size:16px;color:#6b2a06;background:linear-gradient(#fffaf0,#ffe2ae);border:3px solid #c89a5a}
@media(max-height:520px){#rsum>div{width:min(620px,100%);display:grid;grid-template-columns:1fr 1fr;gap:0 16px;align-items:center}#rsum h1,#rsum .big,#rsum .bar,#rsum small{grid-column:1}#rsum .rw{grid-column:2;grid-row:1/4;margin:0}#rsum .h{grid-column:2}#rsum .a{grid-column:2}}
"""
GOAL=r"""/* ---------- 每一趟都有目标：出门先说这趟要跑到哪，到了就喊出来，再给下一个 ---------- */
let GOAL=0,goalN=0;const GMS=[300,600,1000,1500,2200,3000,4000,5500,7500,10000,14000,20000];
function goalSet(){if(MDE||NR){GOAL=0;return}goalN=0;GOAL=best>120?best:300;const g=n=>{if(st!=='run'||!GOAL||dist>200)return;if($('toast').style.opacity==='1'&&n<3){setTimeout(()=>g(n+1),2200);return}toast(best>120?`这趟的目标：超过 ${best} 米`:'这趟的目标：跑到 300 米')};setTimeout(()=>g(0),1400)}
setInterval(()=>{if(st!=='run'||!GOAL||dist<GOAL)return;goalN++;const nx=GMS.find(v=>v>dist+80);toast((goalN===1&&GOAL===best?'🎉 破纪录了！':'🎉 目标达成！')+(nx?`　下一个：${nx} 米`:''));beep(880,.12,'triangle',.08);beep(1320,.18,'triangle',.08);puff(px,1.6,-.3,16,0xffd23a,3,3);GOAL=nx||0},250);
"""
def view(s,rp):
    s=rp(s,"function home(){if(st!=='over')return;",GOAL+"function home(){if(st!=='over')return;")
    s=rp(s,"deadT=0;st='run';heat=0;","deadT=0;st='run';goalSet();heat=0;")
    s=rp(s,"function home(){if(st!=='over')return;",JS+"function home(){if(st!=='over')return;const b0_=best;")
    s=rp(s,"if(window.HOW)HOW.badge('');card();$('card').className='';","if(window.HOW)HOW.badge('');card();$('card').className='';runSum(d,sc,rec,b0_);")
    s=rp(s,"</style>",CSS+"</style>") if s.count("</style>")==1 else s.replace("</style>",CSS+"</style>",1)
    return s
