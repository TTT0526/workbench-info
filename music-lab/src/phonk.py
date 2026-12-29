# sound-alike of the reel's beat style (own notes): 130.6 bpm, C phrygian, swept kicks + saturated sub + tonal donk + cowbell line
from eng import *
import sys
def mixdown(s,T,G):
    for k in T:print('  ',k,db(T[k]*G.get(k,1)),end=';')
    print();return sum(T[k]*G.get(k,1) for k in T)
REEL=[-25.7,-10.4,-2.6,-10.5,-8.4,-17.4,-18.0,-17.1,-22.9,-16.8,-23.6,-20.3,-19.2,-21.9,-26.0,-26.8,-27.3,-31.2,-32.8,-33.5,-36.3,-38.5,-40.0,-40.4,-43.6,-46.1,-49.2,-52.5,-55.5,-64.1]
def place(s,w,hits):
    o=np.zeros(s.N)
    for b,g in hits:
        i=int(s.t(b)*SR)
        if 0<=i<s.N:o[i:i+len(w)]+=w[:s.N-i]*g
    return np.stack([o,o],1)
def kickw(f0=240,f1=46,dec=.2):
    n=int(.4*SR);t=np.arange(n)/SR;f=f1+(f0-f1)*np.exp(-t*34);w=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/dec*3.)*np.minimum(1,t/.0008)
    ck=hp(np.random.default_rng(1).normal(size=(n,1)),2500)[:,0]*np.exp(-t*500)*.45;return np.tanh((w+ck)*2.2)
def donkw(f=349.23,dec=.11):
    n=int(.3*SR);t=np.arange(n)/SR;pf=f*(1+.9*np.exp(-t*90));ph=2*np.pi*np.cumsum(pf)/SR;md=np.sin(ph*1.5)*2.2*np.exp(-t*28);return np.sin(ph+md)*np.exp(-t/dec*2.6)*np.minimum(1,t/.001)
def sub808(s,KS):
    n=np.arange(s.N)/SR;f=np.full(s.N,32.70);b=n/s.spb
    for bar in range(8):
        a=bar*4+3.5;m=(b>=a)&(b<bar*4+4);f[m]=51.91+(49.0-51.91)*((b[m]-a)/.5)          # Ab1 -> G1 lift on the last half beat
    f[b>=32]=32.70;f=ss.sosfiltfilt(ss.butter(1,45,fs=SR,output='sos'),f);ph=2*np.pi*np.cumsum(f)/SR
    a=np.zeros(s.N)
    for q,g in KS:
        i=int(s.t(q)*SR);k=np.arange(s.N-i)/SR;a[i:]=np.maximum(a[i:]*0,g*(np.minimum(1,k/.012))*np.exp(-k*.55))
    a[b>=32.9]*=np.exp(-(n[b>=32.9]-n[b>=32.9][0])*4) if (b>=32.9).any() else 1
    w=np.sin(ph)*a;w=np.tanh(w*4.5)*.6+np.tanh(np.sin(ph*2)*a*1.5)*.18;return np.stack([w,w],1)
def cow(s):
    t=Song('cb',120,2,1.);x=t.midi('cb',25,[(0,.5,56,124)],True,.9);a=np.abs(x).max(1);i=int(np.argmax(a>.05*a.max()));x=x[i:i+int(.5*SR)];m=x.mean(1);F=np.abs(np.fft.rfft(m*np.hanning(len(m)),1<<17));fr=np.fft.rfftfreq(1<<17,1/SR);k=(fr>350)&(fr<700);f0_=fr[k][np.argmax(F[k])];return x/np.abs(x).max(),69+12*np.log2(f0_/440)
def run():
    s=Song('funk130',130.61,33,1.6,seed=3);T={};KP=[0,4,8,11,14];KS=[];DK=[];CL=[];HT=[];OH=[];CG=[];SH=[]
    for bar in range(8):
        o=bar*4;gap=(bar==3)
        for st in KP:
            if gap and st>=11:continue
            KS.append((o+st*.25,1. if st in(0,4,8) else .9))
        DK+=[(o+q,1.) for q in range(4) if not(gap and q==3)]
        CL+=[(o+st*.25,g) for st,g in((4,1.),(8,.55),(11,.85),(14,.9)) if not(gap and st>=14)]
        if bar>=2:HT+=[(o+i*.25,(.9 if i%4==2 else .35)) for i in range(16) if not(gap and i>=12)]
        if bar>=4:
            OH+=[(o+q+.5,.8) for q in range(4)];CG+=[(o+st*.25,g) for st,g in((2,.8),(6,.7),(7,.9),(10,.8),(13,.9),(15,.7))]
        if gap:SH+=[(o+3+i*.125,.35+.65*i/7) for i in range(8)]
    KS.append((32,1.1));CL.append((32,1.));DK.append((32,1.))
    T['kick']=place(s,kickw(),KS)+.5*s.shots(SP['bd_tek'],[(b,g) for b,g in KS],fade=.12);T['sub']=sub808(s,KS);T['donk']=place(s,donkw(),DK)
    T['clap']=s.midi('clap',25,[(b,.2,39,int(118*g)) for b,g in CL]+[(b,.1,40,int(60+60*g)) for b,g in SH],True,.9)+.5*s.shots(SP['sn_dolf'],[(b,g) for b,g in CL if g>.8],fade=.18)
    T['hat']=s.midi('hat',25,s.hum([(b,.1,42,int(110*g)) for b,g in HT]+[(b,.2,46,int(105*g)) for b,g in OH],.003,6),True,.9)
    T['conga']=s.midi('cg',25,s.hum([(b,.2,[63,62,64][i%3],int(112*g)) for i,(b,g) in enumerate(CG)],.004,6),True,.9)
    cb,cp=cow(s);print('   cowbell pitch',round(cp,2))
    A=[(0,72),(3,72),(6,75),(8,73),(11,72),(14,68)];B=[(0,72),(3,72),(6,79),(8,80),(10,79),(12,75),(14,73)];C=[(0,72),(2,72),(3,75),(6,73),(8,72),(11,68),(12,67),(14,68)];Dd=[(0,72),(3,75),(6,79),(8,80),(9,79),(11,75),(12,73),(14,72),(15,73)]
    M=[(3*4+st*.25,p,.8) for st,p in[(8,72),(11,72),(14,73)]]
    for bar,ph in zip(range(4,8),(A,B,C,Dd)):M+=[(bar*4+st*.25,p,1. if st%4==0 else .85) for st,p in ph]
    M+=[(32,72,1.)]
    o=np.zeros((s.N,2))
    for b,p,g in M:
        x=rs(cb,p-cp)*g;i=int(s.t(b)*SR);o[i:i+len(x)]+=x[:s.N-i]
    T['cow']=o
    pad=s.midi('pad',89,[(bar*4,4.,p,70) for bar in range(4,8) for p in((48,55,60) if bar%2==0 else (49,56,61))],gain=.9);T['pad']=lp(hp(pad,150),1800)
    rise=riser(s,16,1.5,1.);T['rise']=hp(rise,1500)
    k=T['kick'];T2=dict(kick=k,sub=duck(T['sub'],k,7,1,70),donk=T['donk'],clap=tshape(hp(T['clap'],250),3),hat=hp(T['hat'],6500),conga=hp(T['conga'],200),cow=bell(hp(T['cow'],350),1100,3,.8),pad=T['pad'],rise=T['rise'])
    G=dict(kick=1.0,sub=.95,donk=1.0,clap=1.3,hat=1.3,conga=1.6,cow=.95,pad=.6,rise=.12);m=mixdown(s,T2,G)
    m+=rev(T2['clap']*G['clap']+T2['cow']*G['cow']+T2['conga']*G['conga'],.7,.07,pre=.01,seed=5)
    # ---- crushed master like the reference: drive until the crest factor is close to the reel's
    m=hp(m,24,2);m/=np.abs(m).max();best=None
    for dr in(1.5,2,3,4,6,8,11,15):
        y=np.tanh(m*dr);mm=y.mean(1);cr=20*np.log10(np.abs(mm).max()/np.sqrt((mm**2).mean()))
        if best is None or abs(cr-TARGET)<abs(best[0]-TARGET):best=(cr,dr,y)
    print('   drive',best[1],'crest after drive',round(float(best[0]),1));y=best[2]
    import eng;keep=eng.REF['B'];eng.REF['B']=REEL;y2,d=match(y,.75,12);eng.REF['B']=keep;y2=np.tanh(y2/np.abs(y2).max()*1.6);y2=width(y2,.5)
    y2=y2*10**((-9.-lufs(y2))/20);y2=limit(y2,-1.,la=3,rel=40);n=int(.03*SR);y2[-n:]*=np.linspace(1,0,n)[:,None]
    sf.write(f'{D}/{s.name}.wav',y2,SR,subtype='PCM_24');subprocess.run(['ffmpeg','-v','error','-y','-i',f'{D}/{s.name}.wav','-b:a','256k',f'{D}/{s.name}.mp3'])
    mt=metrics(y2);print(s.name,round(len(y2)/SR,1),{k_:round(float(v),1) for k_,v in mt.items()},'lufs',lufs(y2),'| reel: crest 4.3 punch 1.7 width -30.9 low -0.3');print('   eq',np.round(d[::3],1).tolist());print('   spec mine',np.round(spec(y2)[::3],1).tolist());print('   spec reel',np.round(np.array(REEL)[::3],1).tolist());print('  ',beats_env(s,y2))
TARGET=float(sys.argv[1]) if len(sys.argv)>1 else 6.
run()
