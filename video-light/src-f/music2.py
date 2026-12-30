import sys;sys.path.insert(0,'/tmp/claude-0/s/567922471561/scratchpad/mu');sys.path.insert(0,'/tmp/claude-0/s/567922471561/scratchpad/v18')
from eng import *
from score import *
OUTD='/tmp/claude-0/s/567922471561/scratchpad/v18';KY=2**(TR/12)
def place(s,w,hits):
    o=np.zeros(s.N)
    for b,g in hits:
        i=int(s.t(b)*SR)
        if 0<=i<s.N:o[i:i+len(w)]+=w[:s.N-i]*g
    return np.stack([o,o],1)
def kickw(f0=190,f1=42,dec=.32):
    n=int(.4*SR);t=np.arange(n)/SR;f=f1+(f0-f1)*np.exp(-t*34);w=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/dec*3.)*np.minimum(1,t/.0008)
    ck=hp(np.random.default_rng(1).normal(size=(n,1)),2500)[:,0]*np.exp(-t*500)*.16;return np.tanh((w+ck)*2.2)
def donkw(f=311.13*2**(2/12),dec=.11):
    n=int(.3*SR);t=np.arange(n)/SR;pf=f*(1+.9*np.exp(-t*90));ph=2*np.pi*np.cumsum(pf)/SR;md=np.sin(ph*1.5)*2.2*np.exp(-t*28);return np.sin(ph+md)*np.exp(-t/dec*2.6)*np.minimum(1,t/.001)
def sub128(s):
    n=np.arange(s.N)/SR;b=n/s.spb;f=np.full(s.N,32.70*KY)
    for bar in list(range(1,8))+list(range(9,15)):
        a=bar*4+3.5;m=(b>=a)&(b<bar*4+4);f[m]=(51.91+(49.0-51.91)*((b[m]-a)/.5))*KY
    f=ss.sosfiltfilt(ss.butter(1,45,fs=SR,output='sos'),f);ph=2*np.pi*np.cumsum(f)/SR;a=np.zeros(s.N)
    for q,g in KICK:
        i=int(s.t(q)*SR);k=np.arange(s.N-i)/SR;a[i:]=g*np.minimum(1,k/.012)*np.exp(-k*.55)
    for lo,hi,r in((3.,4.,5.),(32.6,36.,2.2),(60.8,99.,1.6)):
        m=(b>=lo)&(b<hi)
        if m.any():a[m]*=np.exp(-(n[m]-n[m][0])*r)
    w=np.sin(ph)*a;w=np.tanh(w*4.5)*.6+np.tanh(np.sin(ph*2)*a*1.5)*.22+np.tanh(np.sin(ph*3)*a*1.2)*.10;g_=ss.sosfiltfilt(ss.butter(2,[90,520],'bandpass',fs=SR,output='sos'),np.tanh(np.sin(ph)*a*10));w=w+.13*g_;return np.stack([w,w],1)
def gongw(f=65.41*2**(2/12),dur=6.):
    n=int(dur*SR);t=np.arange(n)/SR;w=np.zeros(n)
    for r,a,d,det in((1,1.,.8,.9),(2.0,.6,1.1,1.3),(2.92,.4,1.5,2.1),(4.16,.25,2.,3.),(5.43,.16,2.6,4.2),(6.8,.1,3.4,5.),(9.1,.06,4.5,7.)):
        w+=a*np.exp(-t*d)*(np.sin(2*np.pi*f*r*t)+.6*np.sin(2*np.pi*(f*r+det)*t+1.))*(1 if r<2.5 else np.minimum(1,t/.25)**.5)
    w*=np.minimum(1,t/.004);return w/np.abs(w).max()
def mixdown(T,G):
    for k in T:print('  ',k,db(T[k]*G.get(k,1)),end=';')
    print();return sum(T[k]*G.get(k,1) for k in T)
def seg(s,x,a,b):return db(x[int(s.t(a)*SR):int(s.t(b)*SR)])
def run():
    s=Song('light128',BPM,64,2.,seed=7);D_={};CL=[];HT=[];OH=[];CG=[];DK=[]
    for bar in range(1,15):
        if bar==8:continue
        o=bar*4;CL+=[(o+st*.25,g) for st,g in((4,1.),(10,.55),(12,1.),(15,.7))];DK+=[(o+q,1.) for q in range(4)]
        if bar>=2:HT+=[(o+i*.25,(.9 if i%4==2 else .35)) for i in range(16)]
        if bar>=9:OH+=[(o+q+.5,.8) for q in range(4)];CG+=[(o+st*.25,g) for st,g in((2,.8),(5,.7),(7,.9),(10,.8),(13,.9),(14,.7))]
    DK+=[(0,1.),(1,1.),(2,1.),(60,1.)];CL+=[(3.5,.7),(3.75,.9),(60,1.)]
    D_['kick']=place(s,kickw(),KICK)+.5*s.shots(SP['bd_tek'],KICK,fade=.12);D_['sub']=sub128(s);D_['donk']=place(s,donkw(),DK)
    D_['clap']=s.midi('clap',25,[(b,.2,39,int(118*g)) for b,g in CL],True,.9)+.5*s.shots(SP['sn_dolf'],[(b,g) for b,g in CL if g>.8],fade=.18)
    D_['hat']=s.midi('hat',25,s.hum([(b,.1,42,int(110*g)) for b,g in HT]+[(b,.2,46,int(105*g)) for b,g in OH],.003,6),True,.9)
    D_['conga']=s.midi('cg',25,s.hum([(b,.2,[63,62,64][i%3],int(112*g)) for i,(b,g) in enumerate(CG)],.004,6),True,.9)
    BD=vp('BDrumNewhit_v7')+vp('BDrumNewhit_v6');print('   bd',len(BD),'conga',len(vp('Conga-HitN')),len(vp('Conga-Tap1')),'claves',len(vp('Claves1')))
    W={}
    W['taiko']=s.shots(BD,[(b,g,-2) for b,g in DON])*.5+sub(s,[(b,g*1.2) for b,g in DON],95,44,.6)+.5*s.shots(vp('Claves1_Hit_v3'),[(b,g,-7) for b,g in KA])
    toms=[SP['drum_tom_lo_hard'],SP['drum_tom_mid_hard'],SP['drum_tom_hi_hard']];tm=np.zeros((s.N,2))
    for b,g,k in TOM:tm+=s.shots(toms[k],[(b,g,-3)])
    W['tanggu']=tm+.8*s.midi('ccym',0,[(b,.6,52,124) for b in CYM]+[(b,.3,57,100) for b in CYM],True,.9)
    tb=np.zeros((s.N,2))
    for b,names in TABLA:
        for nm in names:tb+=s.shots(SP['tabla_'+nm],[(b,1. if nm[:3] in('ghe','tun','dhe') else .8)])
    W['tabla']=tb
    W['b808']=sum(sub(s,[(b,g*.8) for b,g,k in TOM if k==j],[110,125,140][j],[49.,58.3,65.4][j]*KY/2**(2/12)*2**(2/12),.16) for j in range(3))+sub(s,[(b,.9) for b,names in TABLA if any(nm[:3] in('ghe','tun','dhe') for nm in names)],120,46,.28)+sub(s,[(b,.9) for b,k in DJ if k=='B'],110,46,.3)+sub(s,[(34+i*.25,.35+.65*i/8) for i in range(8)],95,44,.14)
    cH=vp('Conga-HitN_v3');cT=vp('Conga-Tap1')
    W['djembe']=s.shots(cH,[(b,1.,-9) for b,k in DJ if k=='B'])+sub(s,[(b,.5) for b,k in DJ if k=='B'],110,62,.25)+s.shots(cH,[(b,.85,-2) for b,k in DJ if k=='T'])+s.shots(cT,[(b,1.,2) for b,k in DJ if k=='S'])
    W['fill']=s.shots(SP['drum_snare_hard'],FILL)+s.shots(toms[0],[(35.5,.9),(35.75,1.)])+hp(riser(s,36,1.8,.5),1500)+hp(riser(s,32,1.4,.35),1500)+hp(riser(s,60,1.6,.5),1500)
    gw=gongw();g_=place(s,gw,[(32,1.),(60,.9)]);g_=g_+rev(g_,3.2,.35,pre=.02,lo=120,hi=5000,seed=9);W['gong']=g_+.7*s.shots(SP['misc_cineboom'] if 'misc_cineboom' in SP else SP['bd_boom'],[(32,1.),(60,1.)])
    for k in W:print('   world',k,db(W[k]))
    M_={}
    pn=s.midi('piano',1,s.hum(PIANO,.004,5),gain=.9);M_['piano']=bell(hp(pn,110),3200,-1.5,.8)
    vs=s.sampler('Strings/Violin Section/Spic',s.hum(VSP,.004,5),dur=False);vl=s.sampler('Strings/Solo Violin/Arco Vib',VLN,rel=.18,adv=.035)
    M_['vspic']=hp(vs,220);M_['vline']=hp(vl,250)
    bn=[(b,d,p,v) for b,d,ps,v in BR for p in ps];bs=s.midi('brass',61,s.hum(bn,.004,4),gain=.9);tp=s.midi('tpt',56,s.hum([(b,d,p,v) for b,d,ps,v in BR for p in ps[-2:]],.004,4),gain=.9);tb_=s.midi('tbn',57,[(b,d,p,v) for b,d,ps,v in BR for p in ps[:2]],gain=.9)
    M_['brass']=bell(hp(bs+.5*tp+.8*tb_,90),2600,-2,.8)
    k=D_['kick']
    # ---- drum bus: crushed like FUNK 130
    lp=lambda x,f:ss.sosfiltfilt(ss.butter(2,f,fs=SR,output='sos'),x,axis=0)
    T2=dict(kick=k,sub=duck(D_['sub'],k,7,1,70),taiko=W['taiko'],b808=W['b808']);C2=dict(donk=lp(D_['donk'],3500),clap=lp(hp(D_['clap'],250),7000),hat=lp(hp(D_["hat"],6500),14000),conga=lp(hp(D_['conga'],200),6000),tanggu=lp(W['tanggu'],7000),tabla=lp(hp(W['tabla'],60),7000),djembe=lp(W['djembe'],6500),fill=lp(W['fill'],8000))
    G=dict(kick=1.0,sub=1.3,taiko=1.0,b808=1.15);GC=dict(donk=.22,clap=.42,hat=.8,conga=.4,tanggu=.38,tabla=.5,djembe=.42,fill=.32);d=mixdown(T2,G);c=mixdown(C2,GC)
    c=c+rev(c,1.1,.14,pre=.012,seed=5)
    d=hp(d,24,2);pk_=np.abs(d).max();d/=pk_;d=np.tanh(d*DRIVE);d=width(d,.6)+width(c/pk_*2.1,1.1)
    # ---- melodic bus: clean, glued, ducked by the kick
    dl=seg(s,d,52,60);m=np.zeros((s.N,2))
    for q,(w0,w1,rel) in dict(piano=(36,44,-9.),vspic=(44,52,-15.),vline=(44,52,-11.),brass=(52,60,-8.5)).items():
        x=M_[q]*10**((dl+rel+MEL-seg(s,M_[q],w0,w1))/20);print('   mel',q,'in its window',seg(s,x,w0,w1));m+=x
    m=lp(m,13000);m=m+rev(m,2.0,.26,pre=.02,lo=250,hi=6000,seed=3);m=duck(m,k,5.5,2,130)
    gg=W['gong']/np.abs(W['gong']).max()
    gg*=10**((dl-3-seg(s,gg,32,34))/20)
    y=d+m+gg;y=y-.08*hp(y,7000);print('   bus dB 48-56: drums',dl,'melodic',seg(s,m,48,56),'| 32-40 mel',seg(s,m,32,40),'| 40-48 mel',seg(s,m,40,48),'| gong 28-30',seg(s,gg,28,30))
    y=y[:int(30.*SR)];y=y*10**((-9.5-lufs(y))/20);y=limit(np.tanh(y/1.0*1.0),-1.,la=3,rel=50);y=y*10**((-9.5-lufs(y))/20);y=limit(y,-1.,la=3,rel=50);n=int(.25*SR);y[-n:]*=np.linspace(1,0,n)[:,None]**2
    sf.write(OUTD+'/light128b.wav',y,SR,subtype='PCM_24');subprocess.run(['ffmpeg','-v','error','-y','-i',OUTD+'/light128b.wav','-b:a','256k',OUTD+'/light128b.mp3'])
    mt=metrics(y);print('beat128',round(len(y)/SR,2),'s',{k_:round(float(v),1) for k_,v in mt.items()},'lufs',lufs(y),'peak',round(float(np.abs(y).max()),3));print('  ',beats_env(s,np.vstack([y,np.zeros((s.N-len(y),2))])))
    for a,b_,nm in((0,4,'title'),(4,16,'groove'),(16,20,'japan'),(20,24,'china'),(24,28,'india'),(28,32,'france'),(32,36,'dark'),(36,44,'piano'),(44,52,'violin'),(52,60,'brass'),(60,64,'end')):print('   ',nm,seg(s,y,a,b_),end=';')
    print()
DRIVE=float(sys.argv[1]) if len(sys.argv)>1 else 3.;MEL=float(sys.argv[2]) if len(sys.argv)>2 else 0.
run()
