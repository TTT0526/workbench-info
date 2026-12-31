"""大战僵尸：丰富的场景 + 一晚三段路的闯关。"""
CSS=r"""<style>
#wpe{position:fixed;inset:0;z-index:30;pointer-events:none;display:grid;place-items:center;background:radial-gradient(circle at 50% 45%,#3a2a6a,#120c28);clip-path:circle(0 at 50% 50%);color:#fff;text-align:center;visibility:hidden}
#wpe.in{visibility:visible;animation:wpi .45s ease-in forwards}#wpe.out{visibility:visible;animation:wpo .5s ease-out forwards}
@keyframes wpi{from{clip-path:circle(0 at 50% 20%)}to{clip-path:circle(125% at 50% 20%)}}@keyframes wpo{from{clip-path:circle(125% at 50% 75%)}to{clip-path:circle(0 at 50% 75%)}}
#wpe i{display:flex;gap:10px;justify-content:center;margin-bottom:14px}#wpe u{width:42px;height:12px;border-radius:9px;background:rgba(255,255,255,.2);text-decoration:none}#wpe u.d{background:#7ed957}#wpe u.n{background:#ffc83a;box-shadow:0 0 16px #ffc83a}
#wpe b{display:block;font:900 clamp(36px,10vmin,60px)/1.15 system-ui,"PingFang SC","Microsoft YaHei",sans-serif;color:#ffe04a;-webkit-text-stroke:8px #2a1840;paint-order:stroke fill}#wpe small{display:block;margin-top:8px;font:800 17px/1.4 system-ui,"PingFang SC","Microsoft YaHei",sans-serif}
</style>"""
def view(s,rp):
    s=rp(s,"/* 中间的橘子喷泉 */","zdeco(g);")
    s=rp(s,"/* ---------- 画面 ---------- */\nconst GEMC","/* ---------- 画面 ---------- */\nconst GEMC")
    a=open('app-tools/zombiescene.js',encoding='utf-8').read()
    s=rp(s,"const CLIP={run:",a+"const CLIP={run:")
    s=rp(s,"  if(seaI>0){flI.visible=true;","  ffT(now/1000);gateT(dt,now);if(seaI>0){flI.visible=true;")
    s=rp(s,"function director(dt){if(tut)return;","function director(dt){if(tut||stT(dt))return;")
    s=rp(s,"if(!tut&&!over)t+=dt;","if(!tut&&!over&&!SG.o)t+=dt;")
    s=rp(s,"if(pend>0&&!over&&st==='play'","if(pend>0&&!SG.tr&&!over&&st==='play'")
    s=rp(s,"dur=t+(MDE==='wild'?45:60);season((night-1)%4);","dur=t+(MDE==='wild'?45:60);nextPl();")
    s=rp(s,"night=n;season((n-1)%4);heroK=S.ch;","night=n;SG.L=MDE?[0,1,3,4,2,5]:seqOf(n);stageOn(0);heroK=S.ch;")
    s=rp(s,"HX=0;HZ=4.5;face=Math.PI;P={}","enter();if(!tu)gift();P={}")
    s=rp(s,"if(!tu)big('第 '+n+' 夜 · '+SEAS[seaI].n,'撑到天亮！')","if(!tu)big('第 '+n+' 夜 · '+PLC[SG.p].n,'等门打开，一路往前闯！')")
    s=rp(s,"t=0;big('第 '+night+' 夜','撑到天亮！')","t=0;gift();big('第 '+night+' 夜','等门打开，一路往前闯！')")
    s=rp(s,"tipS('学会了！撑到时间走完','最后打倒僵尸王，天就亮了')","tipS('学会了！时间一到，前面的门会打开','走过三个地方，打倒僵尸王，天就亮了')")
    s=rp(s,"if(st==='title')season((selN-1)%4)","if(st==='title')place(0,(selN-1)%4)")
    s=rp(s,"textContent='第 '+selN+' 夜 · '+SEAS[(selN-1)%4].n","textContent='第 '+selN+' 夜 · '+seqOf(selN).map(i=>PLC[i].n.slice(-2)).join('→')")
    s=rp(s,"season((selN-1)%4);setMute(MUTE)","place(0,(selN-1)%4);setMute(MUTE)")
    s=rp(s,"tut?'教学':boss||t>=dur?'BOSS':fmt(dur-t)","tut?'教学':boss||t>=dur?'BOSS':SG.o?'门开了':fmt((MDE?dur:dur*(SG.i+1)/SG.L.length)-t)")
    s=rp(s,"MDE?'第 '+night+' 个王':'第 '+night+' 夜'","MDE?'第 '+night+' 个王':'第 '+night+' 夜 · 第 '+(SG.i+1)+'/'+SG.L.length+' 段'")
    s=rp(s,"nD.setHex(SEAS[Math.max(0,seaI)].sky)","nD.setHex(PLC[SG.p].sky||SEAS[Math.max(0,seaI)].sky)")
    s=rp(s,"for(const i of items)if(i.k==='chest')mk(i.x,i.z,'🎁');","for(const i of items)if(i.k==='chest')mk(i.x,i.z,'🎁');if(SG.o&&!SG.tr)HZ>-8&&mk(0,-AR+1,'🚪');")
    s=rp(s,"function botM(){let x=0,z=0;","function botM(){let x=0,z=0;if(SG.o){const l=Math.hypot(HX,HZ+AR-1)||1;x-=HX/l*3;z-=(HZ+AR-1)/l*3}")
    s=rp(s,"x-=HX/AR*Math.abs(HX/AR)**3*6;z-=HZ/AR*Math.abs(HZ/AR)**3*6;","if(!SG.o){x-=HX/AR*Math.abs(HX/AR)**3*6;z-=HZ/AR*Math.abs(HZ/AR)**3*6}")
    s=rp(s,"if(pl_||st==='res')V.set(HX,12.8,HZ+7.8);","const gz=pl_&&SG.o?cl((-HZ-7)/9,0,1)*5:0;if(pl_||st==='res')V.set(HX,12.8,HZ+7.8-gz);")
    s=rp(s,"V.set(HX,.6,HZ-.6);else V.set(0,.75,HZ-2)","V.set(HX,.6,HZ-.6-gz);else V.set(0,.75,HZ-2)")
    s=rp(s,"window.G={mdGo,","window.G={SG,PLC,place,stageOn,enter,solids,mdGo,")
    s=rp(s,"d:B.d*(1+.055*(night-1))","d:B.d*(1+.055*(night-1))*(MDE||night>3?1:.82)")
    s=rp(s,"const c=$('clk');","const c=$('clk');c.style.opacity=SG.o&&HZ<-8&&!MDE?0:1;")
    i=s.index('</head>');return s[:i]+CSS+s[i:]
