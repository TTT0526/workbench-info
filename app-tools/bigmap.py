"""滚大球：地图从 5×5 个街区变 7×7，面积大约两倍，东西也跟着多。"""
def view(s,rp):
    s=rp(s,"HALF=100,","HALF=140,")
    i=s.index("let gnd=null,LN=0;");j=s.index("/* 每种准备多少个 */");b=s[i:j]
    def r(a,c,n=1):
        nonlocal b
        assert b.count(a)==n,(a,b.count(a));b=b.replace(a,c)
    r("for(let i=-10;i<10;i++)for(let j=-10;j<10;j++)","for(let i=-14;i<14;i++)for(let j=-14;j<14;j++)")
    r("i<150;i++)disc(1.5+","i<290;i++)disc(1.5+");r("*96","*136",2)
    r("for(let i=-2;i<2;i++)","for(let i=-3;i<3;i++)",3);r("for(let q=-2;q<2;q++)","for(let q=-3;q<3;q++)",2)
    r("j=-24;j<25","j=-34;j<35");r("[-1.5,-.5,.5,1.5]","[-2.5,-1.5,-.5,.5,1.5,2.5]",3)
    r("i<34;i++){const x=(Math.random()*2-1)*94,z=(Math.random()*2-1)*94","i<66;i++){const x=(Math.random()*2-1)*134,z=(Math.random()*2-1)*134")
    r("'land','land','swirl','home'].sort(()=>Math.random()-.5);","'land','land','swirl','home'].sort(()=>Math.random()-.5),far=['city','city','city','city','city','city','home','home','home','home','park','park','park','market','market','lot','lot','ring','ring','swirl','land','land','land','plaza'].sort(()=>Math.random()-.5);")
    r("for(let x=-2;x<3;x++)for(let z=-2;z<3;z++)block(!x&&!z?'plaza':Math.max(Math.abs(x),Math.abs(z))<2?ring.pop():outer.pop(),","for(let x=-3;x<4;x++)for(let z=-3;z<4;z++)block(!x&&!z?'plaza':Math.max(Math.abs(x),Math.abs(z))<2?ring.pop():Math.max(Math.abs(x),Math.abs(z))<3?outer.pop():far.pop(),")
    r("u=-92;u<96","u=-132;u<136");r("Math.random()*180-90","Math.random()*260-130",2);r("k<12;k++){const u=","k<17;k++){const u=")
    r("(Math.random()*2-1)*95","(Math.random()*2-1)*135");r("(Math.random()*2-1)*94","(Math.random()*2-1)*134",2)
    r("[[P.H,16],[P.BT,6],[P.X,64],[P.T,46],[P.V,26],[P.S2,190],[P.N,60],[P.S1,330]]","[[P.H,30],[P.BT,12],[P.X,118],[P.T,86],[P.V,48],[P.S2,350],[P.N,110],[P.S1,600]]")
    r("k<56;k++)heap","k<104;k++)heap");r("k<26;k++)heap","k<48;k++)heap")
    return s[:i]+b+s[j:]
