"""大战僵尸：五种新僵尸、十个僵尸王。"""
import re
def view(s,rp):
    s=rp(s,"const bolts=[];",open('app-tools/zombieboss.js',encoding='utf-8').read()+"const bolts=[];")
    s=rp(s,"const i=(night-1)%3,k=['gary','dave','granny'][i],[x,z]","const B=BOS[SG.p],k=B.k,[x,z]")
    s=rp(s,"n:BN[i]});","n:B.n,B});")
    s,n=re.subn(r"\+\['「把橘子全部交出来！」'.*?\]\[i\]\+'</small>'","+B.say+'</small>'",s);assert n==1
    s=rp(s,"bossC.cur=null;playOn(bossC,'run',.1,.8);crown.visible=true;","bossC.cur=null;playOn(bossC,'run',.1,.8);dressB(B);")
    s=rp(s,"if(q.boss)busy=bossT(q,dt);","if(q.boss)busy=bossX(q,dt);else if(ZAI[q.k]&&frz<=0&&!(q.fz>0)&&alive&&!over)busy=ZAI[q.k](q,dt,d,dx,dz);if(q.dead)continue;")
    s=rp(s,"if(d<q.r+.38&&!stop)hurt(q.d)}","if(d<q.r+.38&&!stop&&!(q.hy>.6)&&!q.hid)hurt(q.d)}bx(dt);")
    s=rp(s,"q.rise>0?-5.5*(q.rise/2.05):0,q.z)","q.hid?-30:q.rise>0?-5.5*(q.rise/2.05):q.hy||0,q.z)")
    s=rp(s,"bossC.g.scale.set(1.25/sq*h,1.25*sq/h,1.25/sq*h)","const z_=q.p2?1.45:1.25;bossC.g.scale.set(z_/sq*h,z_*sq/h,z_/sq*h)")
    s=rp(s,"bossC.mixer.update(frz>0&&boss&&!intro?0:dt)}","bossC.mixer.update(frz>0&&boss&&!intro?0:dt)}drawB(now);")
    s=rp(s,"for(const g of goo)put(PJ.spit,g.x,.8,g.z,1.3);","for(const g of goo)g.k&&g.k!=='spit'?put(PJ[g.k],g.x,g.k==='chalk'?.5:.8,g.z,g.k==='orange'?1.7:.95,g.t*4,g.t*5):put(PJ.spit,g.x,.8,g.z,1.3);")
    s=rp(s,"if(n>=2&&p>.35||p>.75)a.push(['fat',1+p*2]);return a}","if(n>=2&&p>.35||p>.75)a.push(['fat',1+p*2]);kindX(a,p);return a}")
    s=rp(s,"for(let i=0;i<n;i++)spawn(pickK(),...out())}","for(let i=0;i<n;i++){const k=pickK();seeZ(k);spawn(k,...out())}}")
    s=rp(s,"if(q.boss){bossDead(q);return}","dieX(q);if(q.boss){bossDead(q);return}")
    s=rp(s,"function clearF(){EX.length=0;","function clearF(){EX.length=fal.length=swp.length=DZ.length=0;")
    s=rp(s,"function start(n,tu){if(!ready||st==='play'||!S.own.includes(S.ch))return;EX.length=0;","function start(n,tu){if(!ready||st==='play'||!S.own.includes(S.ch))return;EX.length=fal.length=swp.length=DZ.length=0;")
    s=rp(s,'...Object.values(PJ),...Object.values(itI)].forEach(up)','...Object.values(PJ),...Object.values(ACC),...Object.values(itI)].forEach(up)')
    s=rp(s,"function botM(){let x=0,z=0;","function botM(){let[x,z]=botD();")
    s=rp(s,"'</div><h2>随身道具</h2>","'</div><h2>僵尸</h2><div class=\"rows\">'+Object.keys(ZTIP).map(k=>`<div><span><b>${ZN[k]}</b><i>${ZTIP[k]}</i></span></div>`).join('')+'</div><h2>十个僵尸王</h2><div class=\"rows\">'+BOS.map((b,i)=>`<div><span><b>${b.n}</b><i>在${PLC[i].n}等你。血剩一半会变身，多一招</i></span></div>`).join('')+'</div><h2>随身道具</h2>")
    s=rp(s,"E=$('bkb').querySelectorAll('.rows');","E=[...$('bkb').querySelectorAll('.rows')].filter((_,i)=>i===0||i===3);")
    s=rp(s,'window.G={SG,','window.G={get bo(){return boss},FD,BOS,BM,WP,PA,Z:()=>Z,spawn,bossIn,EX,resume,finish,hurt,kindX,SG,')
    s=rp(s,"{const f=fence(AR*2+1);f.rotation.y=r;g.add(at(f,x,0,z))}","{if(z>AR){for(const q of[-1,1])g.add(at(fence(AR-3),q*(AR/2+2),0,z));continue}const f=fence(AR*2+1);f.rotation.y=r;g.add(at(f,x,0,z))}")
    return s
