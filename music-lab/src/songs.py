from eng import *
import sys
def mixdown(s,T,G,dry=()):
    for k in T:print('  ',k,db(T[k]*G.get(k,1)),end=';')
    print();return sum(T[k]*G.get(k,1) for k in T)
# ============ 1. LATE (neo-soul groove) ============
def late():
    s=Song('late',84,32,3.,sw=.30,seed=11);T={}
    CH=[[53,56,60,63],[52,56,58,63],[51,55,56,60],None,[53,56,60,63],[52,56,58,63],[51,55,58,60],[51,55,56,60]]
    ep=[]
    for b,c in enumerate(CH):
        o=b*4
        if b==3:ep+=chord(o-.5,2.3,[49,53,56,60],74)+chord(o+1.5,.4,[49,53,56,60],50)+chord(o+2,1.8,[49,55,60,65],70)
        elif b==7:ep+=chord(o,1.6,c,80)+chord(o+2,3.5,[51,55,56,60,67],86,.03)
        else:
            a=o-.5 if b in(1,5) else o;ep+=chord(a,2.3+(o-a),c,76)+chord(o+2.5,.6,c,52)+([(o+3.5,.4,c[-1]+12,46)] if b%2==0 else [])
    T['ep']=s.midi('ep',4,s.hum(ep,.006,4),gain=.9)
    ld=[(1.5,.5,72,84),(2,.75,75,92),(3,.5,77,88),(3.5,.5,75,80),(4,1.,72,90),(5.5,.25,70,74),(5.75,.25,68,78),(6,1.6,67,88),
        (9.5,.5,68,80),(10,.5,72,86),(10.5,.5,75,90),(11,.75,79,96),(11.75,.25,77,80),(12,.8,77,90),(13,.5,73,82),(13.5,.5,72,84),(14,.5,70,80),(14.5,.5,67,84),(15,.5,65,78),(15.5,.5,68,84),
        (16,1.6,72,94),(18,.5,80,96),(18.5,.5,77,88),(19,.8,75,86),(20,.8,76,94),(21,.5,75,84),(21.5,.5,72,86),(22,.5,70,80),(22.5,.5,68,82),(23,.8,67,86),
        (24,.5,65,80),(24.5,.5,68,84),(25,.5,70,86),(25.5,.5,72,90),(26,1.,75,96),(27.25,.6,72,84),(28,1.6,77,98),(30,2.5,72,90)]
    T['gt']=s.midi('gt',26,s.hum(ld,.010,5,late=.008),gain=.9)+.35*s.midi('gt8',11,s.hum([(b,d,p+12,v-22) for b,d,p,v in ld if d>=.75],.008,4,late=.01),gain=.9)
    R=[37,36,41,34,37,36,41,41];bs=[]
    for b,r in enumerate(R):
        o=b*4;nx=R[(b+1)%8]
        if b==3:bs+=[(o,.9,34,104),(o+1.5,.4,41,84),(o+2,.9,39,100),(o+3,.4,46,84)]
        elif b==7:bs+=[(o,1.5,29,110),(o+2,3.,29,108)]
        else:bs+=[(o,.9,r,106),(o+1.75,.2,r,62),(o+2.5,.45,r+7,90),(o+3,.35,r+12,86),(o+3.5,.22,r,80),(o+3.75,.22,nx-1 if nx>=r else nx+1,84)]
    T['bass']=s.midi('bass',33,s.hum(bs,.005,4),gain=.9)
    kk=[];sn=[];hh=[];oh=[];gh=[]
    for b in range(8):
        o=b*4
        if b==7:kk+=[(o,.2,36,118),(o+2,.2,36,120)];sn+=[(o+2,.2,38,112)];hh+=[(o+i*.5,.1,42,70-10*(i%2)) for i in range(4)];continue
        kk+=bars(["X.....o...x.....","X..o......x..x..","X.....o...x....o","X.....o..x.x...."][b%4],36,100,start=o)
        sn+=bars("....X.......X...",38,98,start=o);gh+=bars([".......o.o......","..........o....o"][b%2],38,60,start=o,ghost=30)
        hh+=bars("x.xox.x.x.xox.xo" if b%2 else "x.x.x.xox.x.x.x.",42,74,start=o,ghost=44);oh+=[(o+3.5,.3,46,70)] if b in(1,5) else []
        if b==3:
            cut=lambda L:[e for e in L if e[0]<o+3];kk,sn,hh,gh=cut(kk),cut(sn),cut(hh),cut(gh)
        if b==6:sn+=[(o+3,.1,47,84),(o+3.25,.1,47,70),(o+3.5,.1,45,90),(o+3.75,.1,43,98)]
    hh=[(b_,d,p,v+(8 if (b_*2)%2==0 else -6)) for b_,d,p,v in hh]
    T['kick']=s.midi('kick',0,s.hum(kk,.003,4),True,.9);T['kick2']=s.shots(SP['bd_fat'],[(b_,(v/127)**1.5) for b_,d,p,v in kk],fade=.35)
    T['snare']=s.midi('sn',0,s.hum(sn,.004,5,late=.016)+s.hum(gh,.006,4,late=.01),True,.9);T['snap']=s.shots([SP['perc_snap'],SP['perc_snap2']],[(b_+.016/s.spb,1.) for b_,d,p,v in sn if p==38 and v>90])
    T['hat']=s.midi('hat',0,s.hum(hh+oh,.005,6),True,.9);T['crash']=s.midi('cr',0,[(16,2,49,96),(28,2,49,90),(0,2,55,70)],True,.9)
    v=rd(SP['vinyl_hiss']);T['vinyl']=np.vstack([v]*(s.N//len(v)+1))[:s.N]
    # ---- mix
    k=tshape(bell(T['kick'],70,3,1.)+bell(lp(T['kick2'],140),55,2)*.8,3);T2={}
    T2['kick']=k;T2['bass']=duck(comp(sat(bell(hp(T['bass'],32),90,2.5,.9),1.6),-20,3,15,150),k,5,2,110)
    T2['snare']=tshape(bell(T['snare'],220,2,1)+hp(T['snap'],900)*.5,3);T2['hat']=pan(hp(T['hat'],5500),.22);T2['crash']=hp(T['crash'],400)
    n=np.arange(s.N)/SR;e=hp(lp(T['ep'],6500),140);tr=.5+.5*np.sin(2*np.pi*4.3*n);e=np.stack([e[:,0]*(1-.35*tr),e[:,1]*(1-.35*(1-tr))],1);T2['ep']=width(duck(e,k,2.,2,120),1.7)
    g=bell(hp(T['gt'],180),2500,2.5,.8);gm_=g.mean(1);dl=int(.013*SR);T2['gt']=np.stack([gm_,np.concatenate([np.zeros(dl),gm_[:-dl]])*.8],1)
    T2['vinyl']=hp(T['vinyl'],1500)
    G=dict(kick=1.5,bass=2.1,snare=2.2,hat=6.,crash=2.2,ep=2.1,gt=1.35,vinyl=.45);m=mixdown(s,T2,G)
    m+=width(rev(T2['ep']*G['ep']+T2['gt']*G['gt']*1.4+T2['snare']*G['snare']*.5,1.5,.16,pre=.025),1.5)+rev(T2['snare']*G['snare']+T2['hat']*G['hat']*.3+T2['kick']*.2,.45,.09,pre=.004,seed=2)
    print('   lag kick2 vs kick',onset_lag(T['kick'],T['kick2']),'ms; snap vs snare',onset_lag(T['snare'],T['snap']),'ms');x=s.master(m,amt=.55);print('  ',beats_env(s,x));return x
# ============ 2. IMPACT (cinematic) ============
def impact():
    s=Song('impact',110,33,3.8,seed=5);T={};PR=[(0,[62,65,69]),(0,[62,65,69]),(0,[62,65,69]),(0,[62,65,69]),(0,[62,65,69]),(-4,[58,62,65]),(3,[65,69,72]),(-2,[60,64,67])]
    va=[];vc=[];vn=[]
    for b,(tr,(r,t3,f5)) in enumerate(PR):
        o=b*4;last=4 if b!=3 else 3
        pt=[r,r,t3,r,f5,r,t3,r];va+=[(o+i*.5,.3,p,(96 if i in(0,3,6) else 66)+(b>=4)*14-(b<2)*14) for i,p in enumerate(pt) if i*.5<last]
        if b>=2:
            rt=38+tr;vc+=[(o+i*.25,.2,rt+(12 if i in(2,5,10,13) else 0),(104 if i in(0,3,6,8,11,14) else 62)+(b>=4)*10) for i in range(16) if i*.25<last]
        if b>=4:vn+=[(o+i*.25,.2,[f5,r+12,t3+12,r+12][i%4]+12*(0),(98 if i%4==0 else 70)) for i in range(16)]
    T['va']=s.sampler('Strings/Viola Section/spic',s.hum(va,.007,5),adv=.035);T['vc']=s.sampler('Strings/Cello Section/spic',s.hum(vc,.006,5),adv=.04);T['vn']=s.sampler('Strings/Violin Section/Spic',s.hum(vn,.007,5),adv=.03)
    mel=[(16,1.5,74,96),(17.5,.5,77,92),(18,2,81,104),(20,1.5,82,104),(21.5,.5,81,94),(22,2,77,98),(24,1.5,84,110),(25.5,.5,81,98),(26,1,77,96),(27,1,79,100),(28,2,79,106),(30,1,84,110),(31,.25,81,100),(31.25,.25,82,104),(31.5,.25,84,108),(31.75,.25,85,112),(32,3.5,86,120)]
    T['mel']=s.sampler('Strings/Violin Section/susVib',s.hum(mel,.012,4),rel=.3,adv=.06)+.7*s.sampler('Strings/Violin Section/susVib',s.hum([(b,d,p-12,v) for b,d,p,v in mel],.012,4),rel=.3,adv=.06)
    T['pad']=s.sampler('Strings/Cello Section/susvib',[(b*4,4.1,38+tr,90) for b,(tr,_) in enumerate(PR) if b>=4]+[(b*4,4.1,45+tr,84) for b,(tr,_) in enumerate(PR) if b>=4]+[(32,3.5,38,110),(32,3.5,26+12,110)],rel=.35,adv=.06)
    hn=[];lb=[]
    HV=[[57,62,65],[58,62,65],[57,60,65],[55,60,64]]
    for i,b in enumerate(range(4,8)):
        tr=PR[b][0];hn+=[(b*4,3.9,p,96) for p in HV[i]]+[(b*4+1.5,.4,HV[i][2],104),(b*4+3,.9,HV[i][2],104)];lb+=[(b*4,1.4,38+tr,112),(b*4+1.5,1.4,38+tr,108),(b*4+3,.9,38+tr,110),(b*4,1.4,26+tr,112),(b*4+1.5,1.4,26+tr,108),(b*4+3,.9,26+tr,110)]
    hn+=[(32,3.,p,124) for p in(50,57,62,69)];lb+=[(32,3.,p,126) for p in(26,38)]
    T['horn']=s.midi('horn',60,hn,gain=.9)+.6*s.midi('brs',61,[(b,d,p,v) for b,d,p,v in hn],gain=.9);T['lowb']=s.midi('tbn',57,[e for e in lb if e[2]>=30],gain=.9)+s.midi('tuba',58,lb,gain=.9);T['horn']=early(T['horn'],.03);T['lowb']=early(T['lowb'],.03)
    sw=s.midi('swell',60,[(8,7.,50,90),(8,7.,57,90),(8,7.,38,90)],gain=.9);n=np.arange(s.N)/SR/s.spb;T['swell']=sw*(np.clip((n-8)/7,0,1)**2*(n<15.05))[:,None]
    T['choir']=s.midi('choir',52,[(b*4,4.,p+12,90) for i,b in enumerate(range(4,8)) for p in HV[i]]+[(32,3.,p,110) for p in(62,69,74)],gain=.9)
    T['pno']=s.midi('pno',0,[(b*4,3.,p,110) for b in range(4) for p in(26,38)]+[(16,3,26,125),(16,3,38,125),(32,4,26,127),(32,4,38,127),(32,4,14,120)],gain=.9)
    bd=vp('BDrumNewhit_v7')+vp('BDrumNewhit_v6');H=[]
    for b in range(8):
        o=b*4
        if b<2:H+=[(o,.75)]
        elif b<4:H+=[(o,.85),(o+1.5,.7),(o+3,.8)] if b==2 else [(o,.9),(o+1.5,.8),(o+2.5,.75)]
        else:H+=[(o,1.),(o+1.5,.85),(o+3,.9),(o+3.5,.8)]+([(o+2.5,.6)] if b%2 else [])
    H+=[(32,1.15)];T['bd']=s.shots(bd,H);T['sub']=sub(s,[(16,1.),(32,1.2)]+[(b,.45*g) for b,g in H if 16<b<32],90,36,1.3)
    T['taiko']=s.midi('taiko',116,s.hum([(b,.5,48,int(90+30*g)) for b,g in H if b>=8]+[(b,.5,43,int(80+30*g)) for b,g in H if b>=16],.006,4),gain=.9)
    T['boom']=s.shots(SP['misc_cineboom'],[(16,1.),(32,1.)])
    sh=vp('Snare2-HitNS_v6')+vp('Snare2-HitNS_v5');ss_=vp('Snare2-HitNS_v1')+vp('Snare2-taps');SN=[];GS=[]
    for b in range(4,8):
        for i,c in enumerate("X.ooX.ooX.oXo.XoX.ooX.oXXoXoXXXX"[(b%2)*16:(b%2)*16+16]):
            (SN if c=='X' else GS).append((b*4+i*.25+s.g.normal()*.004,1. if c=='X' else .55)) if c!='.' else 0
    SN+=[(32,1.)];roll=[(12+i*.125,.25+.75*(i/24)**1.6) for i in range(24)]
    T['snare']=s.shots(sh,SN)+.45*s.shots(ss_,GS)+.8*s.shots(vp('Snare2-HitNS_v3')+vp('Snare2-HitNS_v5'),roll)
    T['timp']=s.midi('timp',47,[(b*4+p,1.,38+PR[b][0] if 38+PR[b][0]>=36 else 38+PR[b][0]+12,v) for b in range(4,8) for p,v in((0,118),(3.5,96))]+[(31.5,.2,45,110),(31.75,.2,45,118),(32,3,38,127)],gain=.9)
    T['tick']=s.shots(vp('Claves1'),[(i*.25,(.9 if i%4==0 else .35 if i%2 else .55)) for i in range(60) if i%16!=15])
    T['cym']=s.shots([SP['drum_splash_hard'],SP['drum_cymbal_open']],[(16,1.),(16,.6),(24,.6),(32,1.),(32,.8)]);T['rise']=riser(s,16,2.6,1.)+riser(s,32,1.2,.6)
    for k in T:
        if k not in('rise','swell'):
            g=np.ones(s.N);i0=int(s.t(15.02)*SR);i1=int(s.t(16)*SR);g[i0:i1]=np.exp(-np.arange(i1-i0)/(.09*SR));T[k]=T[k]*g[:,None]
    bdm=tshape(bell(T['bd'],75,3,.9),3)+T['sub']*.9
    T2=dict(bd=bdm,taiko=hp(T['taiko'],60),boom=lp(T['boom'],3000),snare=tshape(hp(T['snare'],140),4),timp=T['timp'],tick=pan(hp(T['tick'],800),.3),cym=hp(T['cym'],500),rise=hp(T['rise'],700),
            va=pan(hp(T['va'],150),-.25)*1.,vc=pan(bell(hp(T['vc'],60),160,2,1),.3),vn=pan(hp(T['vn'],250),-.4),mel=pan(bell(hp(T['mel'],250),3000,2,.8),-.15),pad=pan(hp(T['pad'],45),.2),
            horn=pan(lp(hp(T['horn'],120),7000),.15),lowb=duck(sat(hp(T['lowb'],35),1.4),bdm,3,3,160),swell=T['swell'],choir=width(hp(T['choir'],250),1.3),pno=bell(T['pno'],2500,3,.8))
    G=dict(bd=1.7,taiko=1.2,boom=.5,snare=.7,timp=2.,tick=.9,cym=.55,rise=.6,va=.9,vc=.95,vn=1.2,mel=.75,pad=.5,horn=1.1,lowb=1.1,swell=2.2,choir=.65,pno=1.1);m=mixdown(s,T2,G)
    wet=sum(T2[k]*G[k]*w for k,w in dict(va=1,vc=.8,vn=1,mel=1.3,pad=1,horn=1.2,lowb=.6,choir=1.4,snare=.9,bd=.35,taiko=.6,timp=.8,cym=.6,pno=.8,tick=.6,swell=1.2).items())
    m+=width(rev(wet,2.6,.2,pre=.03,lo=180,hi=6500,seed=4),1.5);print('   lag taiko vs bd',onset_lag(T['bd'],T['taiko']),'ms; vc vs bd',onset_lag(T['bd'],T['vc']),'ms');x=s.master(m,amt=.55,glue=(-15,2.2,40,250));print('  ',beats_env(s,x));return x
# ============ 3. STRUT (disco-funk) ============
def strut():
    s=Song('strut',114,33,2.4,sw=.10,seed=21);T={}
    BL=[[(0,40,2,112),(3,40,1,80),(6,52,1,98),(8,40,2,106),(10,50,1,86),(11,52,1,98),(13,43,1,86),(14,45,1,90),(15,47,1,92)],
        [(0,45,2,112),(3,45,1,80),(6,57,1,98),(8,45,2,106),(10,55,1,86),(11,57,1,98),(13,45,1,82),(14,46,1,88),(15,47,1,92)],
        [(0,36,2,112),(3,36,1,80),(6,48,1,98),(8,36,2,106),(10,43,1,86),(11,48,1,98),(13,43,1,84),(14,45,1,88),(15,46,1,92)],
        [(0,35,2,112),(3,35,1,80),(6,47,1,98),(8,35,2,106),(10,45,1,86),(11,47,1,98),(12,42,1,86),(14,38,1,90),(15,39,1,94)]]
    GV=[[55,59,62],[55,61,66],[55,59,62,64],[51,57,62]];BV=[[62,66,71],[61,67,71],[64,67,71,74],[63,69,74]];KV=[[52,55,59,62],[55,59,61,66],[52,55,59,62],[51,57,62,66]]
    bs=[];gm=[];kb=[];br=[];kk=[];cl=[];hh=[];oh=[];sn=[]
    GP=[".x.xx.xx.x.xxx.x",".x.xx.x..xxx.x.x"]
    for b in range(8):
        o=b*4;c=b%4;brk=(b==7)
        bs+=[(o+p*.25,l*.25*.85,n,v) for p,n,l,v in BL[c] if not(brk and p>=8)]
        gm+=[(o+i*.25,.09,p,(92 if i%4==2 else 70)) for i,ch in enumerate(GP[b%2]) if ch=='x' and not(brk and i>=8) for p in GV[c]]
        kb+=chord(o,.22,KV[c],88,.004)+chord(o+1.75,.18,KV[c],70,.004)+([] if brk else chord(o+2.5,.3,KV[c],84,.004))
        if b>=4:br+=[(o,.3,p,112) for p in BV[c]]+([] if brk else [(o+2.5,.2,p,100) for p in BV[c]]+[(o+3.5,.45,p,108) for p in BV[(c+1)%4]])
        if b>=2 and not brk:br+=[]
        for i in range(16):
            q=o+i*.25
            if brk and i>=8:continue
            if i%4==0:kk.append((q,.2,36,112))
            if i%8==4:cl.append((q,.2,39,104));sn.append((q,.2,38,92))
            if i%4==2:oh.append((q,.22,46,84))
            else:hh.append((q,.1,42,78 if i%4==0 else 54))
        if b==3:sn+=[(o+3.25,.1,38,74),(o+3.5,.1,38,92),(o+3.75,.1,38,104)]
    run=[(30+i*.25,.24,p,96+i*3) for i,p in enumerate([47,51,54,57,59,63,66,69])];bs+=[(b_,d,p-12 if p-12>=35 else p,v) for b_,d,p,v in run]+[(32,2.,28,120),(32,2.,40,120)]
    br+=[(b_,d,p+12,v) for b_,d,p,v in run]+[(32,.5,p,124) for p in(62,66,71,76)];kb+=chord(32,1.5,[52,55,59,62,66],100,.004);gm+=[(32,.3,p,100) for p in GV[0]]
    kk+=[(32,.2,36,124)];cl+=[(32,.2,39,112)];sn+=[(32,.2,38,110)]
    stg=[(28+i*.25,.3,p,84+i*2) for i,p in enumerate([64,66,67,69,71,72,74,76,78,79,81,83,84,86,87,88])]+[(32,1.2,88,120),(32,1.2,76,120)]+[(b*4,3.9,p,74) for b in(4,5,6) for p in([71,78],[73,78],[71,76])[b-4]]
    lick=[];
    for b,L in((1,[71,74,76,79]),(3,[78,76,74,71]),(5,[76,79,81,83]),):
        lick+=[(b*4+3+i*.25,.22,p,96) for i,p in enumerate(L)]
    lick+=[(2.5+b*8,.4,76,90) for b in range(4)]+[(3+b*8,.8,79,96) for b in range(4)]
    T['bass']=s.midi('bass',36,s.hum(bs,.004,4),gain=.9);T['gm']=s.midi('gm',28,s.hum(gm,.004,6),gain=.9);T['kb']=s.midi('kb',7,s.hum(kb,.004,4),gain=.9);T['br']=s.midi('br',61,s.hum(br,.006,3),gain=.9)+.6*s.midi('tp',56,s.hum(br,.006,3),gain=.9)
    T['stg']=s.midi('stg',48,stg,gain=.9)+s.sampler('Strings/Violin Section/Spic',[e for e in stg if e[1]<1]);T['lick']=s.midi('lick',27,s.hum(lick,.006,5),gain=.9)
    T['kick']=s.midi('kick',0,kk,True,.9);T['kick2']=s.shots(SP['bd_haus'],[(b_,1.) for b_,*_ in kk],fade=.3);T['clap']=s.midi('clap',0,s.hum(cl,.003,3)+s.hum(sn,.003,4,late=.004),True,.9)
    T['hat']=s.midi('hat',0,s.hum(hh,.004,7)+s.hum(oh,.003,4),True,.9);T['crash']=s.midi('cr',0,[(0,2,49,100),(16,2,49,104),(32,3,49,118),(32,3,57,110)],True,.9)
    cg=vp('Conga-HitN');qn=vp('Quinto-HitN');tp_=vp('Conga-Tap')+vp('Quinto-Tap');C=[];Q=[];P=[]
    for b in range(2,8):
        o=b*4
        if b==7:
            C+=[(o+p,.9) for p in(0,1.5)];Q+=[(o+.75,.8)];continue
        P+=[(o+p,.5) for p in(0,.5,1.5,2,2.5)];Q+=[(o+p,g) for p,g in((1,.95),(3,.9),(3.5,.7))];C+=[(o+p,g) for p,g in((1.75,.85),(3.25,.75),(3.75,.9))]
    T['perc']=pan(s.shots(cg,C),.35)+pan(s.shots(qn,Q),-.3)+pan(s.shots(tp_,P),.1)*.6
    tb=vp('Tamb1-Hit');T['tamb']=s.shots(tb,[(b*4+i*.25,(1. if i%4==2 else .4)) for b in range(4,8) for i in range(16) if not(b==7 and i>=8)]+[(32,1.)]);T['rise']=riser(s,16,1.6,1.)+riser(s,32,1.,.7)
    k=tshape(bell(T['kick'],65,3,1)+bell(lp(T['kick2'],160),60,2)*.9,3)
    T2=dict(kick=k,bass=duck(comp(sat(bell(hp(T['bass'],34),95,2,.9),1.5),-20,3.5,10,120),k,4.5,2,90),clap=tshape(bell(hp(T['clap'],160),1800,2,.8),3),hat=pan(hp(T['hat'],6000),.2),crash=hp(T['crash'],450),
            gm=pan(bell(hp(T['gm'],250),2800,3,.8),-.5),kb=pan(hp(T['kb'],200),.4),br=bell(hp(T['br'],220),2400,2,.8),stg=width(hp(T['stg'],300),1.2),lick=pan(hp(T['lick'],250),.5),perc=hp(T['perc'],120),tamb=pan(hp(T['tamb'],2500),-.35),rise=hp(T['rise'],800))
    G=dict(kick=1.5,bass=2.9,clap=2.6,hat=5.7,crash=1.3,gm=1.6,kb=1.45,br=1.35,stg=.75,lick=2.2,perc=.55,tamb=.35,rise=.5);m=mixdown(s,T2,G)
    m+=width(rev(sum(T2[k_]*G[k_]*w for k_,w in dict(clap=.7,br=1.2,stg=1.4,lick=1.,kb=.5,gm=.4,perc=.8,tamb=.6).items()),1.1,.15,pre=.018,seed=6),1.5)+rev(T2['kick']*.2+T2['clap']+T2['hat']*.3+T2['perc'],.4,.06,pre=.003,seed=8)
    print('   lag kick2 vs kick',onset_lag(T['kick'],T['kick2']),'ms; bass vs kick',onset_lag(T['kick'],T['bass']),'ms');x=s.master(m,amt=.55);print('  ',beats_env(s,x));return x
# ============ 4. STOMP (percussion only) ============
def stomp():
    s=Song('stomp',98,33,2.6,sw=.12,seed=31);T={}
    bd=vp('BDrumNewhit_v7')+vp('BDrumNewhit_v6');bds=vp('BDrumNewhit_v4');B=[];Bs=[];CL=[];SH=[];SG=[];CV=[];LH=[];LL=[];CG=[];QN=[];TP=[];TB=[];TR=[];TM=[]
    for b in range(8):
        o=b*4;gap=(b==3);end=(b==7)
        for i,c in enumerate("X..x..X.x..X..x." if b%2==0 else "X..x..X.X.x.X..x"):
            if c!='.' and not(gap and i>=12) and not(end and i>=12):(B if c=='X' else Bs).append((o+i*.25,1. if c=='X' else .7))
        CL+=[(o+p,1.) for p in(1,3) if not(gap and p==3)]+([(o+3.75,.7)] if b%2 and not gap and not end else [])
        if b>=2:
            for i,c in enumerate("X.ooX.oXo.Xoo.Xo" if b%2==0 else "X.oXo.XooXo.XoXX"):
                if c!='.' and not(gap and i>=12) and not(end and i>=12):(SH if c=='X' else SG).append((o+i*.25,1. if c=='X' else .5+.2*s.g.random()))
            CV+=[(o+p,.9) for p in(0,.75,1.5,2.5,3) if not(gap and p>=3)]
        if b>=1:
            for i,c in enumerate("..h...l..h..l.h." if b%2 else "..h..l...h.l..hl"):
                if c!='.' and not(gap and i>=12) and not(end and i>=12):(LH if c=='h' else LL).append((o+i*.25,.9,(0 if c=='h' else 0)))
        if b>=4 and not end:
            TP+=[(o+p,.5) for p in(0,.5,1.5,2,2.5)];QN+=[(o+p,g) for p,g in((1,.95),(3,.9),(3.5,.7))];CG+=[(o+p,g) for p,g in((1.75,.85),(3.25,.75),(3.75,.9))]
            TB+=[(o+i*.25,1. if i%4==2 else .4) for i in range(16)];TR+=[(o+p,.8) for p in(.5,1.5,2.5,3.5)]
    TM=[(15-3+i*.25+12-12,.6+.4*i/11,i) for i in range(0)]
    fill=[(27+0,'hi',.8),(27.25,'hi',.7),(27.5,'mid',.85),(27.75,'mid',.8)]+[(31+i*.25,k,.8+.07*i) for i,k in enumerate(['hi','hi','mid','lo'])]+[(30+i*.25,k,.7+.05*i) for i,k in enumerate(['hi','mid','hi','mid'])]
    T['bd']=s.shots(bd,B+[(32,1.2)])+.8*s.shots(bds,Bs);T['sub']=sub(s,[(b_,.8*g) for b_,g in B]+[(32,1.2)],80,42,.7)
    T['clap']=sum(s.shots([SP['perc_snap'],SP['perc_snap2']],[(b_+d/s.spb,g*gg) for b_,g in CL+[(32,1.)]]) for d,gg in((0,1.),(.009,.7),(.017,.6),(-.006,.5)))+s.midi('clap',0,[(b_,.2,39,int(110*g)) for b_,g in CL+[(32,1.)]],True,.9)*4
    T['snare']=s.shots(vp('Snare2-HitNS_v6')+vp('Snare2-HitNS_v5'),SH+[(32,1.)])+.5*s.shots(vp('Snare2-taps')+vp('Snare2-HitNS_v1'),SG)
    T['clave']=s.shots(vp('Claves1'),CV);T['logh']=s.shots(vp('LogDrumHi'),LH);T['logl']=s.shots(vp('LogDrumLo'),LL)
    T['conga']=pan(s.shots(vp('Conga-HitN'),CG),.35)+pan(s.shots(vp('Quinto-HitN'),QN),-.3)+.6*pan(s.shots(vp('Conga-Tap')+vp('Quinto-Tap'),TP),.1)
    T['tamb']=s.shots(vp('Tamb1-Hit'),TB+[(32,1.)]);T['tri']=s.shots(vp('Triangle3-HitM'),TR,fade=.5)
    T['tom']=sum(s.shots(SP[f'drum_tom_{k}_hard'],[(b_,g) for b_,kk_,g in fill if kk_==k]) for k in('hi','mid','lo'));T['boom']=s.shots(SP['misc_cineboom'],[(16,.8),(32,1.)]);T['cym']=s.shots(SP['drum_splash_hard'],[(16,1.),(32,1.)]);T['rise']=riser(s,16,1.3,1.)
    bdm=tshape(bell(bell(T['bd'],80,4,.9),3500,3,.8),4)+T['sub']
    T2=dict(bd=bdm,clap=tshape(bell(hp(T['clap'],300),1500,2,.8),3),snare=tshape(hp(T['snare'],150),4),clave=pan(hp(T['clave'],700),.45),logh=pan(hp(T['logh'],120),-.4),logl=pan(hp(T['logl'],80),.25),conga=hp(T['conga'],110),tamb=pan(hp(T['tamb'],2500),-.4),tri=pan(hp(T['tri'],3000),.5),tom=bell(T['tom'],110,3,1),boom=lp(T['boom'],2500),cym=hp(T['cym'],500),rise=hp(T['rise'],800))
    G=dict(bd=1.6,clap=1.0,snare=1.05,clave=1.5,logh=1.1,logl=1.2,conga=1.1,tamb=.5,tri=.5,tom=1.1,boom=.5,cym=.65,rise=.5);m=mixdown(s,T2,G)
    wet=sum(T2[k_]*G[k_]*w for k_,w in dict(bd=.5,clap=1.2,snare=1.,clave=1.,logh=1.,logl=1.,conga=1.,tamb=.7,tri=1.,tom=1.,cym=.6).items());m+=width(rev(wet,1.3,.16,pre=.02,lo=200,seed=9),1.6)+width(rev(wet,.45,.1,pre=.004,seed=10),1.4)
    x=s.master(m,amt=.5,glue=(-15,2.2,30,180));print('  ',beats_env(s,x));return x
if __name__=='__main__':
    for n in sys.argv[1:]:globals()[n]()
