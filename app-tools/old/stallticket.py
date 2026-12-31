"""小摊：把「连单」做成看得见的小票。规则一点没改（两单之间不到 11 秒才算连上，每满 6 单手速全开 7 秒），只是让人看得见。只改商业版。"""
def view(s,rp):
    # 小票：六个章 + 会变短的票根。票根在真正断掉之前半秒多就走完，不用压最后 0.1 秒
    s=rp(s,"function comboUI(){const e=$('combo');if(combo>=2){",
"""let fevE=0,tkOld=0;const TKW=10.4;
function tkInit(e){if(e.firstChild&&e.firstChild.className==='tk')return;e.innerHTML='<div class="tk"><span>'+'<i></i>'.repeat(6)+'</span><em></em><u><s></s></u></div>'}
function tkTick(){const e=$('combo');if(!e.classList.contains('on')||!e.firstChild)return;const s=e.querySelector('s');if(s)s.style.transform='scaleX('+Math.max(0,Math.min(1,1-(time-lastServe)/TKW)).toFixed(3)+')'}
function tkTear(){const e=$('combo');if(!e.classList.contains('on'))return;e.classList.add('tear');setTimeout(()=>{e.classList.remove('tear');if(combo<1)e.classList.remove('on')},420)}
function fevEnd(){if(fevE>0)fl('🔥 这 7 秒多赚了 +'+fevE,0,CY+1.5,0,'#ffd54a',20);fevE=0;comboUI()}
function comboUI(){const e=$('combo');if(combo>=1&&!tut){tkInit(e);const fv=fever>0,n=fv?6:combo%6,I=e.querySelectorAll('i');I.forEach((d,i)=>{d.className=i<n?'on':i===n&&n===5&&!fv?'nx':'';if(i===n-1&&combo!==tkOld&&!fv)d.classList.add('new')});tkOld=combo;e.firstChild.classList.toggle('fv',fv);e.firstChild.classList.toggle('n5',n===5&&!fv);e.querySelector('em').textContent=fv?'🔥 手速全开 · 每单 ×1.5':n===5?'下一单 · 手速全开':'连 '+combo+' 单';e.style.bottom=((W>H?0:$('panel').offsetHeight)+(day<=2?54:12))+'px';e.classList.remove('tear');e.classList.add('on');tkTick()}else if(combo<1&&e.classList.contains('on')&&!e.classList.contains('tear'))tkTear();else if(tut)e.classList.remove('on')}
function comboUI_old(){const e=$('combo');if(combo>=2){""")
    # 时间到了票根自己撕下来：和原来「下一单从 1 算起」是同一回事，只是早一点让人看见（两人小摊里帮手那边照店主的来）
    s=rp(s,"function step(dt){time+=dt;if(lockT>0)lockT-=dt;if(fever>0)fever-=dt;",
           "function step(dt){time+=dt;if(lockT>0)lockT-=dt;if(fever>0){fever-=dt;if(fever<=0)fevEnd()}if(combo>0&&time-lastServe>=11&&!(KN&&!KN.host)){combo=0;comboUI()}tkTick();")
    s=rp(s,"cu.pay=pay;earn+=pay;served++;comboUI();","cu.pay=pay;earn+=pay;served++;if(fever>0)fevE+=Math.round(pay-pay/1.5);comboUI();")
    # 出错：不弹「断了」的字，小票撕掉就是了
    s=rp(s,"if(combo>1)fl('连击断了',0,CY+1.2,0,'#ff8a70',16);combo=0;comboUI();lockT=.3}","combo=0;comboUI();lockT=.3}")
    s=rp(s,"get time(){return time},","get time(){return time},get combo(){return combo},set combo(v){combo=v;comboUI()},set lastServe(v){lastServe=v},get lastServe(){return lastServe},get fever(){return fever},serveTest(){combo=time-lastServe<11?combo+1:1;lastServe=time;if(combo%6===0&&fever<=0)fever=7;comboUI();return combo},")
    s=rp(s,"#combo{position:absolute;left:14px;bottom:0;",""".tk{background:#fffdf4;border-radius:8px 8px 3px 3px;padding:7px 9px 6px;box-shadow:0 3px 0 rgba(0,0,0,.25);transform-origin:50% 100%;min-width:132px;font:900 12px/1 var(--f);color:#7a4a22;text-align:center;border-bottom:2px dashed #d8c8a8}
.tk span{display:flex;gap:5px;justify-content:center}.tk i{width:15px;height:15px;border-radius:50%;border:2px dashed #cdb894;box-sizing:border-box;display:block}.tk i.on{border:0;background:radial-gradient(circle at 35% 30%,#ffb04a,#f0621e)}.tk i.new{animation:tkS .28s cubic-bezier(.3,1.8,.5,1)}.tk i.nx{border:2px solid #ffb01e;animation:tkN .7s ease-in-out infinite}
@keyframes tkS{from{transform:scale(2.2);opacity:.3}}@keyframes tkN{50%{box-shadow:0 0 0 4px rgba(255,176,30,.45);transform:scale(1.15)}}
.tk em{display:block;font-style:normal;margin:6px 0 5px;white-space:nowrap}.tk.n5 em{color:#e0521a}.tk.fv em{color:#e0301a}.tk.fv{background:#fff1d8;box-shadow:0 3px 0 rgba(0,0,0,.25),0 0 14px #ff8a1e}
.tk u{display:block;height:5px;border-radius:3px;background:#eadfc8;overflow:hidden}.tk s{display:block;height:100%;background:#7ac05a;transform-origin:0 50%;border-radius:3px}.tk.n5 s{background:#ffb01e}.tk.fv u{visibility:hidden}
#combo{transform:rotate(-4deg)!important;font-size:12px!important}#combo.kick{animation:none!important}#combo.tear .tk{animation:tkT .42s ease-in forwards}@keyframes tkT{30%{transform:rotate(6deg)}to{transform:translate(-30px,60px) rotate(-28deg);opacity:0}}
#combo{position:absolute;left:14px;bottom:0;""")
    return s
