# RISE 103 - own song in the shape of the reference (103 bpm, F# minor): quiet intro -> bass in -> build -> four-on-the-floor drop -> one last hit
from eng import *
import sys
def mixdown(s,T,G):
    for k in T:print('  ',k,db(T[k]*G.get(k,1)),end=';')
    print();return sum(T[k]*G.get(k,1) for k in T)
def place(s,w,hits):
    o=np.zeros(s.N)
    for b,g in hits:
        i=int(s.t(b)*SR)
        if 0<=i<s.N:o[i:i+len(w)]+=w[:s.N-i]*g
    return np.stack([o,o],1)
def kickw(f0=210,f1=48,dec=.22):
    n=int(.4*SR);t=np.arange(n)/SR;f=f1+(f0-f1)*np.exp(-t*36);w=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/dec*3.)*np.minimum(1,t/.0008);ck=hp(np.random.default_rng(1).normal(size=(n,1)),2500)[:,0]*np.exp(-t*500)*.35;return np.tanh((w+ck)*1.6)
def subn(s,notes):
    o=np.zeros(s.N)
    for b,d,p,g in notes:
        i=int(s.t(b)*SR);n=int((d*s.spb+.08)*SR);t=np.arange(n)/SR;f=440*2**((p-69)/12);e=np.minimum(1,t/.01)*np.minimum(1,(n/SR-t)/.07).clip(0);w=(np.sin(2*np.pi*f*t)+.25*np.sin(4*np.pi*f*t))*e*g
        if i<s.N:o[i:i+n]+=w[:s.N-i]
    o=np.tanh(o*1.8)/1.3;return np.stack([o,o],1)
CH={'F#m':[54,61,64,69],'D':[50,57,62,66],'A':[45,57,61,64],'E':[52,56,59,64],'Bm':[47,54,59,62]}
PAD={'F#m':[54,57,61,64],'D':[50,57,64,66],'A':[57,61,64,69],'E':[52,56,59,64],'Bm':[50,54,57,62]}
ROOT={'F#m':42,'D':38,'A':45,'E':40,'Bm':35}
def run():
    s=Song('rise103',102.9,73,3.2,seed=17);T={}
    PR=['F#m','D','A','E','Bm','E','D','F#m','E','Bm','D','F#m','E','Bm','D','E','F#m','E']
    # ---- guitar picking (bars 1-14) and soft pad
    gt=[];pad=[];stg=[]
    for bar,c in enumerate(PR[:14]):
        o=bar*4;n=CH[c];seq=[0,1,2,3,1,2,3,2] if bar%2==0 else [0,2,1,3,2,1,3,1]
        gt+=[(o+i*.5,.9,n[j]+(12 if (i==5 and bar%4==3) else 0),(84 if i in(0,4) else 64)+(bar>=6)*6) for i,j in enumerate(seq) if not(bar==13 and i>=6)]
        pad+=[(o,4.05,p,58) for p in PAD[c]]
        if bar>=8:stg+=[(o,4.,p+12,int(48+7*(bar-8))) for p in PAD[c][1:]]+[(o,4.,PAD[c][0],int(50+7*(bar-8)))]
    for bar,c in enumerate(PR[14:18]):
        o=(bar+14)*4;stg+=[(o,4.,p+12,104) for p in PAD[c]]+[(o,4.,PAD[c][0],100),(o,4.,PAD[c][0]-12,100)]
    stg+=[(72,3.,p,112) for p in(42,54,57,61,64,68,73)]
    T['gt']=s.midi('gt',25,s.hum(gt,.008,6),gain=.9);T['pad']=s.midi('pad',89,pad,gain=.9)
    T['stg']=s.sampler('Strings/Violin Section/susVib',[e for e in stg if e[2]>=55],rel=.35,adv=.07)+s.sampler('Strings/Cello Section/susvib',[e for e in stg if e[2]<55],rel=.35,adv=.07)
    # ---- melody (own): piano, then solo violin joins
    A=[(1,1,73),(2,.5,71),(2.5,1.5,69),(4.5,.5,66),(5,.5,69),(5.5,1,71),(6.5,1.5,69),(9,1,76),(10,.5,73),(10.5,1.5,71),(12.5,.5,68),(13,.5,71),(13.5,1,73),(14.5,1.5,71),(17,.75,78),(17.75,.75,76),(18.5,1.5,73),(20.5,.5,71),(21,.5,73),(21.5,.5,76),(22,1.8,80)]
    Bv=[(0,1,78),(1,.5,76),(1.5,.5,74),(2,1,73),(3,.5,69),(3.5,.5,73),(4,1.5,73),(5.5,.5,71),(6,.5,69),(6.5,1.5,66),(8,1,71),(9,.5,68),(9.5,.5,71),(10,1,76),(11,1,73),(12,1.5,74),(13.5,.5,73),(14,.5,71),(14.5,1.5,69)]
    V1=[(24+b,d,p) for b,d,p in Bv];V2=[(40+b,d,p) for b,d,p in Bv if b<12]+[(52,.5,71),(52.5,.5,73),(53,.5,76),(53.5,.5,78),(54,1.4,80)]
    mel=[(b,d,p,int(78+6*(d>=1))) for b,d,p in A]+[(b,d,p,88) for b,d,p in V1]+[(b,d,p,96) for b,d,p in V2]
    T['pno']=s.midi('pno',0,s.hum(mel+[(b,d,p+12,v-26) for b,d,p,v in mel if b>=24],.010,5),gain=.9)
    T['vln']=s.sampler('Strings/Solo Violin/Arco Vib',s.hum([(b,d,p,92) for b,d,p in V2],.012,4),rel=.25,adv=.06)
    # ---- drop lead: pizzicato + saw + piano, with a 16th arpeggio under it
    HK=[[78,81,78,76,78,81],[80,83,80,76,80,83],[81,85,81,78,81,85],[83,80,76]];lead=[];arp=[]
    for i,(bar,c) in enumerate(zip(range(14,18),PR[14:18])):
        o=bar*4
        for st,p in zip([0,3,6,8,11,14],HK[i]):lead.append((o+st*.25,.6,p,112 if st in(0,8) else 100))
        n=PAD[c];arp+=[(o+k*.25,.2,n[[0,1,2,3,2,1][k%6]]+12,(84 if k%4==0 else 62)) for k in range(16) if not(i==3 and k>=12)]
    lead+=[(71+k*.25,.24,p,104+k*4) for k,p in enumerate([76,80,83,88])]+[(72,2.5,85,118),(72,2.5,73,118)]
    T['pz']=s.sampler('Strings/Violin Section/Pizz',s.hum(lead,.005,4)+s.hum(arp,.004,6));T['saw']=s.midi('saw',81,s.hum(lead,.004,3),gain=.9);T['pl2']=s.midi('pl2',0,s.hum([(b,d,p,v-10) for b,d,p,v in lead]+[(b,d,p-12,v-18) for b,d,p,v in lead],.005,4),gain=.9)
    # ---- bass
    bs=[];sb=[]
    for bar in range(6,14):
        o=bar*4;r=ROOT[PR[bar]];nx=ROOT[PR[bar+1]] if bar<13 else 38
        if bar==13:bs+=[(o,1.4,r,100),(o+1.5,.4,r,80)];continue
        bs+=[(o,1.4,r,102),(o+1.5,.4,r,78),(o+2.5,1.,r+(7 if bar%2 else 0),92),(o+3.5,.4,r+(nx-r)//2 if abs(nx-r)>2 else r,80)]
    for bar in range(14,18):
        o=bar*4;r=ROOT[PR[bar]]-12
        sb+=[(o+q+.5,.42,r,1.) for q in range(4)]+[(o+q,.2,r,.55) for q in range(4)];bs+=[(o+q+.5,.4,r+24,104) for q in range(4)]+[(o+q+.75,.2,r+12,84) for q in (1,3)]
    sb+=[(72,2.6,30,1.1)];bs+=[(72,2.6,42,110)]
    T['bass']=s.midi('bass',33,s.hum(bs,.005,4),gain=.9);T['sub']=subn(s,sb)
    # ---- drums
    kk=[];rim=[];cl=[];hh=[];oh=[];roll=[];K4=[]
    for bar in range(6,14):
        o=bar*4
        if bar==13:kk+=[(o,.2,36,100)];roll+=[(o+2+i*.25,.25+.03*i) for i in range(4)]+[(o+3+i*.125,.4+.06*i) for i in range(4)];hh+=[(o+i*.25,.1,42,58+2*i) for i in range(8)];continue
        kk+=bars("x.....x...x....." if bar%2==0 else "x.....x..x.x....",36,96,start=o)
        if bar<10:rim+=[(o+1,.1,37,86),(o+3,.1,37,90)]
        else:cl+=[(o+1,.2,39,98),(o+3,.2,39,102),(o+1,.2,38,70),(o+3,.2,38,74)]
        if bar>=8:hh+=[(o+i*.25,.1,42,(72 if i%4==0 else 40 if i%2 else 58)+(bar>=10)*8) for i in range(16) if bar>=10 or i%2==0]
    for bar in range(14,18):
        o=bar*4;K4+=[(o+q,1.) for q in range(4)];cl+=[(o+1,.2,39,116),(o+3,.2,39,118),(o+1,.2,38,96),(o+3,.2,38,100)];oh+=[(o+q+.5,.25,46,92) for q in range(4)];hh+=[(o+i*.25,.1,42,70 if i%2==0 else 50) for i in range(16) if i%4!=2]
    K4.append((72,1.1));cl+=[(72,.2,39,120)]
    T['kick']=s.midi('kick',0,s.hum(kk,.003,4),True,.9)+.9*s.shots(SP['bd_fat'],[(b,(v/127)**1.4) for b,d,p,v in kk],fade=.3)
    T['kick4']=place(s,kickw(),K4)+.6*s.shots(SP['bd_haus'],K4,fade=.25)
    T['clap']=s.midi('clap',0,s.hum(rim,.004,4,late=.008)+s.hum(cl,.003,3,late=.004),True,.9)+.3*s.shots([SP['perc_snap'],SP['perc_snap2']],[(b,1.) for b,d,p,v in rim])
    T['hat']=s.midi('hat',0,s.hum(hh,.004,6)+s.hum(oh,.003,4),True,.9);T['roll']=s.shots(vp('Snare2-HitNS_v3')+vp('Snare2-HitNS_v5'),roll)
    T['crash']=s.midi('cr',0,[(24,2,49,84),(40,2,49,92),(56,3,49,118),(56,3,57,104),(64,2,49,104),(72,3,49,120),(72,3,57,112)],True,.9);T['rise']=riser(s,56,3.2,1.)+riser(s,24,1.4,.4)+riser(s,72,1.,.5);T['boom']=s.shots(SP['misc_cineboom'],[(56,1.),(72,.9)])
    tb=vp('Tamb1-Hit');T['tamb']=s.shots(tb,[(bar*4+i*.25,(1. if i%4==2 else .4)) for bar in range(10,13) for i in range(16)]+[(bar*4+i*.25,(1. if i%4==2 else .45)) for bar in range(14,18) for i in range(16)])
    # silence gap: last half beat before the drop (everything but the riser tail)
    i0=int(s.t(55.5)*SR);i1=int(s.t(56)*SR);g=np.ones(s.N);g[i0:i1]=np.exp(-np.arange(i1-i0)/(.05*SR))
    for k in T:
        if k!='rise':T[k]=T[k]*g[:,None]
    k4=T['kick4'];kall=tshape(bell(T['kick'],70,3,1),3)+tshape(k4,2);n=np.arange(s.N)/SR/s.spb
    T2=dict(kick=kall,sub=duck(T['sub'],k4,9,1,120),bass=duck(comp(sat(bell(hp(T['bass'],34),90,2,.9),1.5),-20,3,12,140),kall,4,2,110),
            clap=tshape(bell(hp(T['clap'],180),1800,2,.8),3),hat=pan(hp(T['hat'],6000),.2),roll=hp(T['roll'],150),crash=hp(T['crash'],450),rise=hp(T['rise'],900),boom=lp(T['boom'],2500),tamb=pan(hp(T['tamb'],2500),-.35),
            gt=width(bell(hp(T['gt'],140),3000,2,.8),1.3),pad=width(lp(hp(T['pad'],160),3500),1.6),stg=duck(width(hp(T['stg'],140),1.4),k4,5,2,170),
            pno=bell(hp(T['pno'],180),2800,2,.8),vln=pan(hp(T['vln'],250),-.2),pz=duck(width(hp(T['pz'],250),1.3),k4,2.5,2,120),saw=duck(width(lp(hp(T['saw'],300),5200),1.5),k4,4,2,140),pl2=hp(T['pl2'],250))
    G=dict(kick=1.3,sub=.85,bass=2.4,clap=2.4,hat=5.,roll=.5,crash=1.6,rise=.6,boom=.5,tamb=.3,gt=2.6,pad=1.8,stg=.2,pno=3.6,vln=.65,pz=.85,saw=1.6,pl2=1.9);m=mixdown(s,T2,G)
    wet=sum(T2[k_]*G[k_]*w for k_,w in dict(pno=1.3,vln=1.4,gt=.8,stg=1.,pz=1.,saw=.7,pl2=1.,clap=.6,roll=.8,pad=.5).items());m+=width(rev(wet,2.2,.2,pre=.03,lo=220,hi=7000,seed=12),1.2)+rev(T2['clap']*G['clap']+T2['hat']*G['hat']*.3+kall*.15,.45,.07,pre=.004,seed=13)
    au=np.interp(n,[0,22,24,54,56,80],[5.5,5.5,2.5,1.5,0,0]);m=m*(10**(au/20))[:,None]
    x=s.master(m,target=-11.5,amt=.5,glue=(-17,2.5,25,200));print('  ',beats_env(s,x))
    for a,b_ in((0,24),(24,56),(56,72)):print('   beats',a,b_,{k_:round(float(v),1) for k_,v in metrics(x[int(s.t(a)*SR):int(s.t(b_)*SR)]).items()})
run()
