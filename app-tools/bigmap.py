"""滚大球：地图 9×9 个街区、每局出生位置随机、东西更多、有超巨型地标，好好滚能滚到 100 米以上。"""
import re
def view(s,rp):
    s=rp(s,"HALF=100,","HALF=180,")
    i=s.index("let gnd=null,LN=0;");j=s.index("/* 每种准备多少个 */");b=s[i:j]
    def r(a,c,n=1):
        nonlocal b
        assert b.count(a)==n,(a,b.count(a));b=b.replace(a,c)
    r("for(let i=-10;i<10;i++)for(let j=-10;j<10;j++)","for(let i=-18;i<18;i++)for(let j=-18;j<18;j++)")
    r("pl(1600,1600,","pl(6000,6000,");r("i<150;i++)disc(1.5+","i<330;i++)disc(1.5+");r("*96","*176",2)
    r("for(let i=-2;i<2;i++)","for(let i=-4;i<4;i++)",3);r("for(let q=-2;q<2;q++)","for(let q=-4;q<4;q++)",2)
    RO="[-3.5,-2.5,-1.5,-.5,.5,1.5,2.5,3.5]"
    r("j=-24;j<25","j=-44;j<45");r("[-1.5,-.5,.5,1.5]",RO,3)
    r("i<34;i++){const x=(Math.random()*2-1)*94,z=(Math.random()*2-1)*94","i<90;i++){const x=(Math.random()*2-1)*174,z=(Math.random()*2-1)*174")
    # 街区：中间照旧，外面两圈越来越大
    k=b.index("for(let x=-2;x<3;x++)");e=b.index("\n",k)
    b=b[:k]+"""const far=['city','city','city','city','city','city','home','home','home','park','park','market','lot','ring','swirl','land','land','plaza','giant','giant','giant','giant','giant','giant'].sort(()=>Math.random()-.5),rim=['city','city','city','city','home','home','home','park','park','market','lot','ring','swirl','land','land','plaza','giant','giant','giant','giant','giant','giant','giant','giant','mega','mega','mega','mega','mega','mega','mega','mega'].sort(()=>Math.random()-.5);
  for(let x=-4;x<5;x++)for(let z=-4;z<5;z++){const w=Math.max(Math.abs(x),Math.abs(z)),k=!w?'plaza':w<2?ring.pop():w<3?outer.pop():w<4?far.pop():rim.pop();if(k==='giant'||k==='mega')huge(k,x*PITCH,z*PITCH,P);else block(k,x*PITCH,z*PITCH,P)}"""+b[e:]
    r("u=-92;u<96","u=-172;u<176");r("Math.random()*180-90","Math.random()*340-170",2);r("k<12;k++){const u=","k<22;k++){const u=")
    r("(Math.random()*2-1)*95","(Math.random()*2-1)*175");r("(Math.random()*2-1)*94","(Math.random()*2-1)*174",2)
    r("[[P.H,16],[P.BT,6],[P.X,64],[P.T,46],[P.V,26],[P.S2,190],[P.N,60],[P.S1,330]]","[[P.H,60],[P.BT,26],[P.X,190],[P.T,150],[P.V,84],[P.S2,520],[P.N,170],[P.S1,860]]")
    r("k<56;k++)heap","k<165;k++)heap");r("k<26;k++)heap","k<78;k++)heap")
    r("let gnd=null,LN=0;","""let gnd=null,LN=0;
/* 超巨型地标：一个街区放一座（巨型）或把整个街区占满（超巨型），滚到后面才搬得动 */
function huge(kind,cx,cz,P){const M_=kind==='mega',ks=M_?P.L.concat(P.G):P.G.concat(P.L,P.BT),k=ks[LN++%ks.length],d=def(k),w=M_?15+Math.random()*3:8+Math.random()*3.5,s=Math.min(w/d.cr,(M_?62:34)/d.h);tryAdd(k,cx,cz,rnd([0,1.57,3.14,4.71]),s);const R_=()=>(Math.random()*2-1)*BH*.95;for(const[q,n]of[[P.S2,10],[P.S1,16],[P.N,4],[P.X,4],[P.H,M_?0:2]])for(let i=0;i<n;i++)tryAdd(rnd(q),cx+R_(),cz+R_());for(let i=0;i<3;i++)trail(P.S0,cx+R_(),cz+R_(),9,1.6)}""")
    s=s[:i]+b+s[j:]
    # 走到边上的限制跟着地图变大
    a=s.index("function respawn(b){");t=s[a:]
    for x,y in(("(Math.random()*2-1)*80","(Math.random()*2-1)*HALF*.78"),("Math.abs(o.x)>97)o.x=-Math.sign(o.x)*96","Math.abs(o.x)>HALF-3)o.x=-Math.sign(o.x)*(HALF-4)"),("Math.abs(o.z)>97)o.z=-Math.sign(o.z)*96","Math.abs(o.z)>HALF-3)o.z=-Math.sign(o.z)*(HALF-4)"),("Math.abs(nx)<97&&Math.abs(nz)<97","Math.abs(nx)<HALF-3&&Math.abs(nz)<HALF-3"),(",-97,97)",",3-HALF,HALF-3)"),("Math.abs(x)<92&&Math.abs(z)<92","Math.abs(x)<HALF-8&&Math.abs(z)<HALF-8"),(",-94,94)",",6-HALF,HALF-6)"),(",-88,88)",",12-HALF,HALF-12)"),(",-85,85)",",15-HALF,HALF-15)")):
        assert x in t,x;t=t.replace(x,y)
    s=s[:a]+t
    # —— 长大：越大越快，一局能从 84 厘米滚到 100 米以上 ——
    # curve：好好滚的时候每一刻该有多大；超前太多就慢一点，落后就快一点
    s=rp(s,"const par=()=>tut?.42:.42+Math.min(1,t/150)*5.2,","const up_=()=>dur<1e6?Math.min(1,t/dur):(u=>u<1?u:1+(u-1)*.12)(t/(MDE==='wild'?110:170)),curve=()=>.42*Math.exp(4.86*up_()),HG=r=>r<2?1:Math.min(120,(r/2)**1.6),gov=(b,c,hi)=>cl((c/b.r)**(c<b.r?2.6:1.5),.004,hi),par=()=>tut?.42:curve(),")
    s=rp(s,"const cvR=()=>START+DFN[DF].cv*Math.min(1,t/dur)**.92;","const cvR=()=>curve()*[.8,.9,1.08][DF];")
    k=s.index("(!ME||tut?1:DF?");e=s.index("*(b.x3>0?3:",k)
    s=s[:k]+"(!ME||tut?1:HG(b.r)*(b.me?gov(b,curve()*(DF?.95:1.05),DF?3:4.5):gov(b,DF?cvR()*b.rt:Math.max(ME.r*1.02,curve()*.6)*b.rt,DF?9:4)))"+s[e:]
    s=rp(s,"gain(a,b.r*.8,a.me?1.15*(DF?.45:.7)**(b.ate=(b.ate||0)+1):DF?.7:1.15);","b.ate=(b.ate||0)+1;a.v+=Math.min(a.v*(a.me?.3:.16),b.v*.6)*.75**(b.ate-1);")
    s=rp(s,"if(DF&&!b.me)b.v=Math.max(b.v,(cvR()*b.rt*.72)**3);","b.v=Math.max(b.v,Math.min(a.v*.2,(DF&&!b.me?cvR()*b.rt*.72:curve()*(DF?.3:.42))**3));")
    k=s.index("b.v+=g;return g}");s=s[:k].rstrip()+"const g2=tut||b.r<3?g:Math.min(g,b.v*.1*Math.min(1,sz/b.r*1.6)*(b.x3>0?1.8:b.x2>0?1.5:1));b.v+=g2;return g2}"+s[k+len("b.v+=g;return g}"):]
    s=rp(s,"b.me?(b.r>26?.03:b.r>14?.5:1)*(MDE==='wild'?1:1.4)","b.me?1")
    # 粘走的东西过一阵子会长回来，大球才不会没东西吃（联机不长，两边才会一样）
    s=rp(s,"/* 无限、乱斗：","""function regrow(dt){if(NB||MDE||ME.r<5||(rfT-=dt)>0)return;rfT=.2;for(let i=0,c=0;i<160&&c<12;i++){const o=O[Math.floor(Math.random()*O.length)];if(!o||!o.off||o.fly||o.sz<.5||Math.hypot(o.x-ME.x,o.z-ME.z)<ME.r*3.4+8||deb.some(q=>q.o===o))continue;o.off=false;o.y=0;o.gi=-1;link(o);mat(o);if(o.mv&&!MV.includes(o))MV.push(o);c++}}
/* 无限、乱斗：""")
    s=rp(s,"if(MDE)mdT(dt);","if(MDE)mdT(dt);else regrow(dt);")
    # 出生位置：每局随机，几个球离得开开的
    s=rp(s,"const sp=[[-40,0],[40,0],[0,-40],[0,40]].sort(()=>Math.random()-.5);","const sp=[];for(let i=0;i<400&&sp.length<5;i++){const x=(Math.random()*2-1)*HALF*.72,z=(Math.random()*2-1)*HALF*.72;if(sp.every(q=>Math.hypot(q[0]-x,q[1]-z)>(i<200?80:45)))sp.push([x,z])}while(sp.length<5)sp.push([sp.length*30-60,40]);const my=sp.pop();if(!T_){[ME.x,ME.z]=my;respawnNear(ME);snap=1}")
    # 目标、阶段、称呼
    G=iter([[8,25,60],[9,28,64],[10,30,68],[11,32,72],[12,34,76],[13,36,80],[14,38,84],[15,40,88],[16,42,92],[17,44,95],[18,46,98],[20,50,100]])
    q=s.index("const EVS=");h,n=re.subn(r"go:\[[\d.]+,[\d.]+,[\d.]+\]",lambda m:"go:"+str(next(G)).replace(' ',''),s[:q]);assert n==12,n;s=h+s[q:]
    s=rp(s,"go:[9,13,18],","go:[20,55,95],");s=rp(s,"go:[11,16,21],","go:[25,65,110],")
    s=rp(s,"PLC[i].hd*(1+d*.5)","PLC[i].hd*(1+d*.5)*8")
    s=rp(s,"[8.6,'🌟','这里最大的东西']]","[10,'🌟','地标'],[17,'🏙️','巨型地标'],[30,'🌋','超巨型地标'],[50,'🌍','整座城']]")
    s=rp(s,"[22,'整条街都放不下'],[1e9,'月亮开始紧张了']","[22,'整条街都放不下'],[40,'像一整座球场'],[60,'比摩天大楼还高'],[80,'一脚一个街区'],[100,'再滚一下就 100 米了'],[130,'100 米！整座城都没了'],[1e9,'月亮开始紧张了']")
    s=rp(s,"cl(ME.r*.46,.27,2.6)","ME.r<5.6?cl(ME.r*.46,.27,2.6):ME.r*.3+.9")
    s=rp(s,"const base=Math.round(sz*7+","const pz=sz<14?sz:14+(sz-14)*.22,base=Math.round(pz*7+")
    s=rp(s,"o=Math.round((sz*5+coins)","o=Math.round(((sz<14?sz:14+(sz-14)*.22)*5+coins)")
    s=rp(s,"const s=Math.round(S.best*100),tag","const s=Math.min(99999,Math.round(S.best*100)),tag")
    s=rp(s,"const mn=D*.0042;","const mn=D*(D>90?.0056:.0042);")
    s=rp(s,"let mdD=0;","/* 过了整数大关，全屏庆祝 */const MST=[10,25,50,75,100,150];let mst=0;function mstT(){if(mst<MST.length&&ME.r*2>=MST[mst]){const m=MST[mst++];big(m+' 米！！',['大楼都要让路','一个街区不够你滚','摩天大楼算什么','整座城都在抖','100 米！你就是天灾！','月亮小心一点'][mst-1]);SFX.win1();flash=.4;flashC='255,215,90';shake=Math.max(shake,ME.r*.1);for(let i=1;i<4;i++)waves.push({x:ME.x,z:ME.z,r:ME.r,R:ME.r*(2+i*1.6),t:0,c:i%2?0xffd23a:0xff7a3a});for(const c of[0xffd23a,0xff6ad0,0x6ad8ff])puff(ME.x,ME.r,ME.z,16,c,ME.r*4,ME.r*3)}}let mdD=0;")
    s=rp(s,"  while(ME.tier<TIER.length","  if(!tut)mstT();\n  while(ME.tier<TIER.length")
    s=rp(s,"newC=[];comboMx=0;lastBig='';","newC=[];mst=0;comboMx=0;lastBig='';")
    # 透视的洞：连站在球旁边的人也要看得见
    s=rp(s,"uR.value=pl&&b.out<=0?b.r*1.75/","uR.value=pl&&b.out<=0?(b.r*1.75+.9*b.r**.62)/")
    # 横屏时，对手的方向标签贴着屏幕边，不挤在人旁边
    s=rp(s,"const top=150,ic=","const LSC=W>H&&H<520,top=LSC?62:150,ic=")
    s=rp(s,"(H/2-(dy<0?top:110))","(H/2-(dy<0?top:LSC?44:110))")
    s=rp(s,"px=W/2+dx*s,py=H/2+dy*s;ox.fillStyle=col;","px=LSC?cl(W/2+dx*s,H/2+dy*s<74?180:py_(H/2+dy*s)?122:40,W-(H/2+dy*s<150?122:H/2+dy*s>H-120?112:40)):W/2+dx*s,py=H/2+dy*s;ox.fillStyle=col;")
    s=rp(s,"function over2(dt){","const py_=y=>y>H-124||y<74;function over2(dt){")
    return s
