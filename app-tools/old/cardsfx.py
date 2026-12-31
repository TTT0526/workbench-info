"""合成牌大改：夜里的发光擂台、每个角色自己的 3D 招式、炸裂时刻、总伤害连击。"""
CSS="""
#hot{display:block;position:relative;width:100%;height:30px;margin:0 0 6px;border:3px solid #3a1020;border-radius:99px;overflow:hidden;background:linear-gradient(90deg,#ff3a1a,#ff9a1a,#ffe04a) 0 0/var(--p,0%) 100% no-repeat,#2a1630!important;color:#fff;padding:0;pointer-events:auto;transition:background-size .3s}#hot[hidden]{display:none}#hot b{position:relative;font:900 14px/24px var(--f);text-shadow:0 2px 0 #5a1010,0 0 4px #000}
#hot.ok{height:46px;border-color:#fff;animation:hotp .45s ease-in-out infinite alternate;box-shadow:0 0 22px #ff6a1a,0 4px 0 #8a1a08}#hot.ok b{font-size:21px;line-height:40px}#hot.on{box-shadow:0 0 26px #ff4a1a;border-color:#ffe27a}@keyframes hotp{to{transform:scale(1.035);filter:brightness(1.25)}}.low #hot{height:24px}.low #hot b{font-size:12px;line-height:18px}.low #hot.ok{height:34px}.low #hot.ok b{font-size:16px;line-height:28px}
#dmg{position:absolute;right:24px;top:14%;z-index:5;text-align:right;pointer-events:none;opacity:0;transform:skewX(-8deg);transition:opacity .25s;font-family:var(--f);color:#fff;line-height:1}#dmg.on{opacity:1}#dmg b{display:block;font-size:38px;font-weight:900;text-shadow:0 3px 0 #5a1a10,0 0 14px #ff7a1a;animation:dmb .16s}#dmg small{font-size:16px;font-weight:900;text-shadow:0 2px 0 #000}#dmg i{display:block;font-style:normal;font-weight:900;font-size:24px;color:#ffe04a;text-shadow:0 3px 0 #a02a08,0 0 12px #ff5a1a;margin-bottom:3px}#dmg.t2 b{font-size:46px;color:#ffe27a}#dmg.t2 i{font-size:30px}#dmg.t3 b{font-size:54px;color:#ffb03a}#dmg.t3 i{font-size:36px;color:#ff7a4a}#dmg.t4 b{font-size:60px;color:#ff5a4a}#dmg.t4 i{font-size:38px;color:#fff;text-shadow:0 0 18px #ff2a5a,0 3px 0 #a0082a}@keyframes dmb{from{transform:scale(1.35)}}.low #dmg{right:auto;left:14px;top:34%;text-align:left}@media (max-width:380px){#btns{gap:4px!important}#btns button{padding:0 6px!important;font-size:12px!important}}
#cut{height:230px!important;top:20%!important}#cut>div{inset:26px -20px!important}#cut i{width:190px!important;height:190px!important;border-radius:26px!important;transform:rotate(4deg);box-shadow:0 0 30px #fff}#cut b{font-size:min(40px,9.4vw)!important}#cut .hh b{font-size:min(54px,13vw)!important;letter-spacing:3px}
body.fight #hand .cd{box-shadow:0 4px 0 rgba(0,0,0,.45),0 0 9px rgba(255,255,255,.16)}body.fight #hand .cd.l1{box-shadow:0 4px 0 rgba(0,0,0,.45),0 0 15px #ffc23a}body.fight #hand .cd.l2,body.fight #hand .cd.ul{box-shadow:0 4px 0 rgba(0,0,0,.45),0 0 22px #ff6a2a,0 0 6px #fff;animation:cdg .7s ease-in-out infinite alternate}@keyframes cdg{to{filter:brightness(1.18) saturate(1.2)}}
"""
def view(s,rp):
    s=s.replace('</style>',CSS+'</style>',1)
    s=rp(s,'<div id="tags"></div>','<div id="tags"></div><div id="dmg"></div>')
    s=rp(s,'<div id="hpr">','<button id="hot" hidden></button><div id="hpr">')
    # —— 规则 ——
    s=rp(s,"function rage(c,n){","function heat(n){if(F.fren||MDE)return;F.U.hot=Math.min(100,(F.U.hot||0)+n);ev('hot')}\nfunction frenzy(){if((F.U.hot||0)<100||F.over)return false;F.U.hot=0;F.fren=1;F.acts+=2;ev('act',{v:2});draw(2);return true}\nfunction rage(c,n){")
    s=rp(s,"F.mg=(F.mg||0)+1;rage(a.c,1);","F.mg=(F.mg||0)+1;heat(a.l>1?12:6);rage(a.c,1);")
    s=rp(s,"use();F.hand.splice(i,1);cast(h);","use();F.hand.splice(i,1);heat(h.s===2?9:3);cast(h);if(!F.over&&F.fren){ev('echo');cast(h,{free:1})}")
    s=rp(s,"U.kills++;ev('die',{e:e.id});","U.kills++;ev('die',{e:e.id});heat(7);")
    s=rp(s,"if(F.over)return false;ev('eturn');","if(F.over)return false;if(F.fren){F.fren=0;ev('hot')}ev('eturn');")
    s=rp(s,"const eHP=f=>760*","const eHP=f=>HPX*760*");s=rp(s,"const FPP=8,","const HPX=1.2,FPP=8,")
    # —— 画面 ——
    s=rp(s,"/* ---------- 打架 ---------- */",open('app-tools/cardsfx.js',encoding='utf-8').read()+"/* ---------- 打架 ---------- */")
    s=rp(s,"scene.background.setHex(P.sky);scene.fog.color.setHex(P.sky);","PSKY=P.sky;if(typeof FXX_ok!=='undefined')FXX.sky(PSKY);")
    s=rp(s,"let PLI=-1;","let PSKY=0xa8daf6,PLI=-1;")
    s=s.replace("typeof FXX_ok!=='undefined'","FXR.on");s=rp(s,"let PSKY=","const FXR={on:0};let VO=-1;let PSKY=")
    s=rp(s,"/* 一张牌总共打了多少","FXR.on=1;FXX.sky(PSKY);\n/* 一张牌总共打了多少")
    s=rp(s,"const H_=[];while(E[i+1]","const H_=[];if(last&&last.fw!==1){last.fw=1;last.f1=1}else if(last)last.f1=0;while(E[i+1]")
    i=s.index("const fst=ts.length>4&&last&&last.s===2;");j=s.index("else if(v.t==='merge'){const a=VH.find(h=>h.id===v.id),b=")
    s=s[:i]+"""const ul=last&&last.s===2,L=ul?3:lv,tm=[...new Set(ts.map(q=>eM(q.e)).filter(m=>m&&!m.dead))];if(last&&tm.length)await FXX.play(a,last.s,L,tm,last.f1);let k=0;const cl0=last?FXX.col(a.k,last.s):0xffe27a;for(const q of H_){one(q,lv,ul,cl0);if(q.t==='hit'&&ts.length>2&&!ul)await wait(18);k++}await wait(ul?(ts.length>1&&last.f1&&E.slice(i+1,i+3).every(q=>q.t!=='wave')?260:36):110)}
  """+s[j:]
    s=rp(s,"function one(v,l){","function one(v,l,ul,cc){")
    s=rp(s,"num((v.cr?'暴击 ':'')+fm(v.v),","if(!ul||TL.n%4===0||v.cr&&TL.n%2)num((v.cr?'暴击 ':'')+fm(v.v),");s=rp(s,"if(l>1&&bams.length<2){","if((l>1||ul)&&!bams.length&&TL.n%5<2){")
    s=rp(s,"puff(m.x,m.h*.5,m.z+.4,v.dot?5:8+l*7,","if(!v.dot){FXX.boom(m,ul?2:l,v.burn?0xff7a2a:cc||0xffe27a,v.cr);tally(v.v)}else FXX.spark(m.x,.5,m.z,10,[0xff6a1e,0xffc23a],3,.2,.6,-2);puff(m.x,m.h*.5,m.z+.4,v.dot?0:4+l*3,")
    s=rp(s,"if(l>1&&rings.length<4)rings.push(","if(0)rings.push(")
    s=rp(s,"puff(m.x,m.h*.5,m.z,34,[0xffd23a,0xff8a2a,0xffffff,0x8ad0ff],4,4.5,.13);SX.big();","puff(m.x,m.h*.5,m.z,22,[0xffd23a,0xff8a2a,0xffffff,0x8ad0ff],4,4.5,.13);FXX.dome(m.x,m.h*.5,m.z,2.8,0xffd23a,.45);FXX.ring(m.x,.07,m.z,5,0xffb03a,.6);FXX.column(m.x,m.z,.8,8,0xffe27a,.7);FXX.spark(m.x,m.h*.5,m.z,46,[0xffd23a,0xffffff,0xff6a3a],9,.24,.9);FXX.light=1;FXX.slow=.16;SX.big();")
    s=rp(s,"for(const a of SQ)puff(a.x,.3,a.z,6,[0x8ad0ff,0xffffff],1.2,2.4)}","for(const a of SQ){FXX.dome(a.x,.8,a.z,1.35,0x5ab8ff,.6);FXX.ring(a.x,.06,a.z,1.5,0x8ad8ff,.6)}}")
    s=rp(s,"for(const a of SQ)puff(a.x,.3,a.z,5,[0x7af07a,0xffffff],1,2.6)}","for(const a of SQ){FXX.column(a.x,a.z,.55,3.4,0x6af07a,.8);FXX.spark(a.x,.2,a.z,10,[0x7af07a,0xffffff],2,.2,1,-3)}}")
    s=rp(s,"SX.ice();num('动不了！',","SX.ice();FXX.column(m.x,m.z,1,4,0x8ae4ff,.7);FXX.dome(m.x,m.h*.5,m.z,1.7,0xbff0ff,.5);num('动不了！',")
    s=rp(s,"m.s.burn+=v.v;SX.fire();","m.s.burn+=v.v;SX.fire();FXX.column(m.x,m.z,.7,3.4,0xff6a1e,.7);")
    s=rp(s,"big('全员乱斗！','三个人都出手了');","big('全员乱斗！','三个人都出手了');for(const a of SQ)FXX.hot(a.x,a.z);FXX.light=1.4;")
    s=rp(s,"else if(v.t==='rage')hudUI({rg:v.rg});","else if(v.t==='rage')hudUI({rg:v.rg});else if(v.t==='hot')hotUI();")
    s=rp(s,"if(mc>1||v.l>1)tag(","{const a_=SQ[a.c];if(a_){FXX.ring(a_.x,.06,a_.z,1.6+v.l*.8,v.l>1?0xff6a3a:0xffd23a,.5);if(v.l>1)FXX.column(a_.x,a_.z,.6,5,0xffb03a,.6)}}if(mc>1||v.l>1)tag(")
    s=rp(s,"const dt=Math.min(.034,raw)*S.sp;","const dt=Math.min(.034,raw)*S.sp*FXX.ts;")
    s=rp(s,"}cam.lookAt(cL);","}cam.lookAt(cL);{const v=!ti&&wide&&st==='fight'?Math.round(W*.2):-1;if(v!==VO){VO=v;v<0?cam.clearViewOffset():cam.setViewOffset(W,H,v,0,W,H)}}FXX.tick(dt,st==='fight'||st==='won',!!(F&&F.fren));if(st==='fight')FXX.cam(dt);")
    s=rp(s,"function hudUI(o={}){","function hudUI(o={}){hotUI();")
    # 开打：掉下来的时候地板一震
    s=rp(s,"let aT=0;function autoGo(){","$('hot').addEventListener('click',goHot);let aT=0;function autoGo(){")
    s=rp(s,"if(!AUTO||BUSY||st!=='fight'||paused||F.over)return;const m=","if(!AUTO||BUSY||st!=='fight'||paused||F.over)return;if((U.hot||0)>=100&&!F.fren&&F.acts>0){goHot();return}const m=")
    s=rp(s,"window.G={mdGo,","window.G={FXX,frenzy,goHot,hotUI,mdGo,")
    return s
