import numpy as np,soundfile as sf,scipy.signal as ss,glob,subprocess
from events import *
SR=48000;BL=int(SR*60/BPM);N=BL*BEATS;rng=np.random.default_rng(3)
P=[l for l in subprocess.run(['dpkg','-L','sonic-pi-samples'],capture_output=True,text=True).stdout.split('\n') if l.endswith('.flac')];SM={p.split('/')[-1][:-5]:p for p in P}
def smp(n,semi=0):
    a,sr=sf.read(SM[n]);a=a.mean(1) if a.ndim>1 else a;r=sr/SR*2**(semi/12);return np.interp(np.arange(0,len(a)-1,r),np.arange(len(a)),a)/np.abs(a).max()
bus={k:np.zeros((N,2)) for k in('kick','bass','drum','shk','mel','chord','fx','rev')}
def put(b,a,beat,g=1,pan=0,ms=0,rev=0):
    i=int(round(beat*BL+ms*SR/1000));l,r=np.cos((pan+1)*np.pi/4)*1.414,np.sin((pan+1)*np.pi/4)*1.414
    if a.ndim==1:a=np.stack([a*l,a*r],1)
    ix=(i+np.arange(len(a)))%N;np.add.at(bus[b],ix,a*g)          # tails wrap: seamless loop
    if rev:np.add.at(bus['rev'],ix,a*g*rev)
def env(n,a,d):t=np.arange(n)/SR;return np.minimum(t/a,1)*np.exp(-t/d)
def hp(x,f):return ss.sosfilt(ss.butter(2,f,'hp',fs=SR,output='sos'),x,axis=0)
def lp(x,f):return ss.sosfilt(ss.butter(2,f,'lp',fs=SR,output='sos'),x,axis=0)
def bp(x,a,b):return ss.sosfilt(ss.butter(2,[a,b],'bp',fs=SR,output='sos'),x,axis=0)
def hz(m):return 440*2**((m-69)/12)
def kick():
    n=int(.34*SR);t=np.arange(n)/SR;f=46+150*np.exp(-t/.018)+40*np.exp(-t/.06);x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.13);x[:220]+=hp(rng.normal(size=220),2500)*np.linspace(.35,0,220);return np.tanh(1.6*x)
def logd(m,d=.42,v=1):   # log drum: gliding woody bass that still speaks on a phone
    n=int((d+.12)*SR);t=np.arange(n)/SR;f=hz(m)*(1+.95*np.exp(-t/.014)+.05*np.exp(-t/.1));p=2*np.pi*np.cumsum(f)/SR
    x=np.sin(p+1.7*np.exp(-t/.07)*np.sin(2*p))+.55*np.sin(2*p)*np.exp(-t/.16)+.34*np.sin(3*p)*np.exp(-t/.09)+.2*np.sin(5.02*p)*np.exp(-t/.03)
    e=np.minimum(t/.002,1)*np.exp(-t/(d*.62))*np.clip((d+.1-t)/.05,0,1);return np.tanh(2.1*x*e*v)*.8
def shk(v):
    n=int(.085*SR);t=np.arange(n)/SR;x=hp(rng.normal(size=n),6200);return x*np.minimum(t/.012,1)*np.exp(-t/.024)*v
def glass(m,d=.7,v=1):  # the note the viewer "plays"
    n=int(d*2.4*SR);t=np.arange(n)/SR;f=hz(m);x=np.sin(2*np.pi*f*t+1.5*np.exp(-t/.06)*np.sin(2*np.pi*f*3.0*t))*np.exp(-t/(d*.5))+.35*np.sin(2*np.pi*f*2.003*t)*np.exp(-t/(d*.25))+.18*np.sin(2*np.pi*f*5.4*t)*np.exp(-t/.05);x[:90]*=np.linspace(0,1,90);return x*v*.5
def keys(ms,d,v=1,cut=2600):
    n=int((d+.35)*SR);t=np.arange(n)/SR;o=np.zeros((n,2))
    for k,m in enumerate(ms):
        for de,pn in((-.05,0),(.05,1)):f=hz(m+de);x=np.sin(2*np.pi*f*t+(1.1*np.exp(-t/.18)+.15)*np.sin(2*np.pi*f*t))+.22*np.sin(2*np.pi*f*7*t)*np.exp(-t/.03);o[:,pn]+=x*np.minimum(t/.004,1)*np.exp(-t/(d*1.1))*np.clip((d+.3-t)/.25,0,1)
    return lp(o,cut)*v/len(ms)
def whoosh(d,pn0,pn1,f0=500,f1=5200,v=1):  # rises INTO the arrival, moves with the finger
    n=int(d*SR);u=np.arange(n)/n;x=rng.normal(size=n);o=np.zeros(n);seg=16
    for k in range(seg):
        a=int(k*n/seg);w=np.zeros(n);w0=max(0,a-n//seg);w1=min(n,a+2*n//seg);w[w0:w1]=np.hanning(w1-w0);fc=f0*(f1/f0)**(k/seg);o+=bp(x,fc*.7,fc*1.4)*w
    o*=u**2.2*np.clip((1-u)/.05,0,1);pn=pn0+(pn1-pn0)*u;return np.stack([o*np.cos((pn+1)*np.pi/4),o*np.sin((pn+1)*np.pi/4)],1)*v
KK=kick();F4=65;SN=smp('drum_snare_soft');SNAP=smp('perc_snap');RIM=smp('elec_tick') if 'elec_tick' in SM else SNAP
# ---- drums per bar: section levels
sec=[.35,1,1,1,0,1.25,1.25,1.25,1.25,.9,1.3,.4]
SHA=[1,.32,.62,.46]
for bar in range(12):
    g=sec[bar];b0=bar*4
    if g==0:continue
    for k in range(16):
        b=b0+k/4;last=bar==9 and k>=12
        if last:continue
        put('shk',shk(1),sw(b),g*.30*SHA[k%4]*(1+.12*rng.normal()),.25*np.sin(k*1.3),4+rng.normal()*1.2)
        if g>.5:
            if k in(3,6,11,14):put('drum',SN,sw(b),.055 if k in(3,11) else .085,-.15,6)          # ghosts
    if g>.5:
        for k in((0,4,8,12) if bar<9 else (0,4,8,12)):put('kick',KK,b0+k/4,.80)
        if bar in(2,6,8,10):put('kick',KK,sw(b0+3.75),.5)
        for q in(1,3):put('drum',SNAP,b0+q,.42,.05,-9,.18);put('drum',hp(SN,900),b0+q,.30,-.05,-6,.12)  # backbeat slightly early
        for q,n,v in((.75,'tabla_tas1',.20),(1.5,'tabla_na',.16),(2.25,'tabla_tas1',.13),(2.75,'tabla_tun1',.24),(3.5,'tabla_na',.18)):put('drum',smp(n,-2),sw(b0+q),v*g,.45 if q<2 else -.45,3,.12)
    else:
        for q in(1,2,3):put('drum',SNAP,b0+q,.30,0,0,.4)
# ---- log drum riffs (beat, midi, len); accents live off the beat
R1=[(0,29,.5),(.75,29,.22),(1.5,32,.3),(2.5,36,.28),(3.25,34,.22),(3.5,32,.35)]
R2=[(0,25,.5),(.75,25,.22),(1.5,29,.3),(2.25,32,.2),(2.5,32,.28),(3.25,27,.22),(3.75,27,.2)]
R3=[(0,29,.5),(.5,41,.14),(.75,29,.2),(1.5,32,.28),(1.75,34,.2),(2.5,36,.3),(3,41,.14),(3.25,39,.2),(3.5,36,.2),(3.75,32,.18)]
R4=[(0,24,.5),(.75,24,.2),(1.25,36,.14),(1.5,27,.28),(2.5,31,.28),(2.75,34,.2),(3.25,36,.2),(3.5,34,.2),(3.75,31,.18)]
for bar,(r,g) in enumerate(((R1,.5),(R1,.85),(R2,.9),(R4,.85),(None,0),(R3,1.05),(R2,1),(R3,1.05),(R4,1.05),(R1,.9),(R3,1.1),(R1,.45))):
    if r:
        for b,m,l in r:
            if bar==0 and b<1:continue
            if bar==9 and b>=3:continue
            put('bass',logd(m,l),sw(bar*4+b),g*.62,0,9 if b%1 else 3)
# ---- chords: short off-beat stabs
CH=[(53,56,60,63,67),(49,53,56,60,63),(51,55,58,63,65),(48,51,55,58,63)]
for bar,(c,g,pat) in enumerate(((0,.5,(0,)),(0,.8,(.5,1.75,2.5)),(1,.85,(.5,1.75,2.5)),(3,.8,(.5,1.75,3.25)),(1,1.,(0,)),(0,1.1,(.5,1.25,2.5,3.75)),(1,1.1,(.5,1.75,2.5)),(2,1.1,(.5,1.25,2.5,3.75)),(3,1.1,(.5,1.75,3.25)),(1,.9,(.5,1.5,2.5)),(0,1.2,(0,.75,1.5,2.5,3.25)),(0,.6,(0,)))):
    for b in pat:put('chord',keys([m+12 for m in CH[c]] if bar in(5,7,10) else CH[c],2.2 if pat==(0,) else .24,1),sw(bar*4+b),g*.42,0,7,.35)
# ---- the viewer's notes + whooshes
def arrive(b,semi,x0,x1,v=1,wd=.42):
    t=sw(b);put('mel',glass(F4+12+semi),t,.40*v,(x1-540)/620,0,.45);put('mel',glass(F4+semi,.5),t,.22*v,0,0,.3);w=whoosh(wd*60/BPM,(x0-540)/400,(x1-540)/400);put('fx',w,t-wd,.55*v,0,0,.15)
px=C
for b,x,y,pl,mv,n in SWIPE:arrive(b,n,px,x);px=x
for k,b in enumerate((12,12.5,13,13.5,14,14.5,15,15.5)):put('mel',glass(F4+12+(0,3,7,10,12,10,7,15)[k],.45),b,.26,np.cos(k*np.pi/2)*.7,0,.5)
for k,b in enumerate(TAPS):put('mel',glass(F4+12+(12,10,7,3,5,7)[k],.5),sw(b),.34,(-.6,.6,-.3,.3,0,.5)[k],0,.35)
for (b,x,y,pl),n in zip(DIAG,(12,7,15,10,3)):arrive(b,n,px,x,.9);px=x
for k,(b,cx,cy) in enumerate(CELLS):put('mel',glass(F4+12+(0,3,5,7,10,12,15,17,19)[k],.4),sw(b),.32,(cx-1)*.6,0,.35)
for k,b in enumerate(TURN):put('mel',glass(F4+12+(19,15,12,10,12,7)[k],.45),sw(b),.32,(-1)**k*.5,0,.35)
for k,(b,x,y,pl,mv) in enumerate(WHIP):arrive(b,(0,3,5,7,10,12,15)[k],px,x,.85,.3);px=x
for k,b in enumerate(ZOOM):put('mel',glass(F4+12+(12,15,19,17,15,12,10)[k],.6),sw(b),.36,0,0,.4)
# stutter: the same slice of drums repeated, getting shorter, then nothing
for k,b in enumerate((39,39.25,39.5,39.625,39.75,39.8125,39.875)):put('drum',SNAP,b,.30+.05*k,(-1)**k*.4,0,.1);put('fx',hp(SN,1500),b,.22,0,0,.1)
# break: breath in, rising noise, gap, drop
n=int(3.4*BL);u=np.arange(n)/n;rz=rng.normal(size=(n,2));o=np.zeros((n,2))
for k in range(24):
    w=np.zeros(n);a=k*n//24;w0,w1=max(0,a-n//24),min(n,a+2*n//24);w[w0:w1]=np.hanning(w1-w0);fc=300*(9000/300)**(k/24);o+=bp(rz,fc*.75,min(fc*1.35,20000))*w[:,None]
put('fx',o*(u**2)[:,None],16,.55,0,0,.2)
t=np.arange(n)/SR;f=hz(53)*2**(u*1.0);put('fx',np.sin(2*np.pi*np.cumsum(f)/SR)*u**2*(.6+.4*np.sin(2*np.pi*np.cumsum(4+18*u**2)/SR)),16,.12,0,0,.3)
for k in range(4):put('kick',lp(KK,140),16+k*.9+(0 if k<3 else -.1),.55-.05*k)            # heartbeat slowing under the hold
def boom(b,v):n=int(1.5*SR);t=np.arange(n)/SR;x=np.sin(2*np.pi*np.cumsum(38+50*np.exp(-t/.07))/SR)*np.exp(-t/.45)+.25*lp(rng.normal(size=n),1800)*np.exp(-t/.12);put('fx',np.tanh(1.5*x),b,v,0,0,.25)
boom(20,.55);boom(40,.5);boom(4,.32);boom(44,.4)
w=whoosh(1.2*60/BPM,0,0,6000,300,1)[::-1];put('fx',w,44,.5,0,0,.3)
# ---- mix
g=np.ones(N)                                       # pump from the kick
for bar in range(12):
    if sec[bar]>.5:
        for q in range(4):i=(bar*4+q)*BL;m=int(.24*SR);g[i:i+m]=np.minimum(g[i:i+m],.38+.62*(np.arange(m)/m)**.8)
bus['bass']=lp(bus['bass'],5200)*(.5+.5*g)[:,None];bus['chord']=hp(bus['chord'],220)*g[:,None]
ir=rng.normal(size=(int(1.5*SR),2))*np.exp(-np.arange(int(1.5*SR))/SR/.32)[:,None];ir=hp(lp(ir,7000),350);ir/=np.sqrt((ir**2).sum(0))
r=np.fft.irfft(np.fft.rfft(bus['rev'],axis=0)*np.fft.rfft(ir,N,axis=0),N,axis=0)*g[:,None]**.5      # circular: loops
mix=sum(bus[k]*v for k,v in dict(kick=.80,bass=.80,drum=1.35,shk=2.3,mel=1.05,chord=1.35,fx=.8).items())+r*.75
gap=np.ones(N);a,b=int(19.5*BL),int(20*BL);gap[a:b-300]=0;gap[a-600:a]=np.linspace(1,0,600);gap[b-300:b]=np.linspace(0,1,300)
a,b=int(39.92*BL),40*BL;gap[a:b-100]=0;mix*=gap[:,None]
np.save('stems.npy',np.array([np.abs(bus[k]).max() for k in bus]))
m3=np.tile(mix,(3,1));m3=m3+.75*hp(m3,4200)+.25*hp(m3,1500)-.18*lp(m3,75)      # air for phones, less mud
def lim(x,c=.86):                                   # look-ahead limiter, static gain: no pumping, loops exactly
    e=np.abs(ss.resample_poly(x,4,1,axis=0)).reshape(-1,4,2).max((1,2)) if False else np.abs(x).max(1)
    from scipy.ndimage import maximum_filter1d,uniform_filter1d
    g=np.minimum(1,c/np.maximum(maximum_filter1d(e,385),1e-9));return x*uniform_filter1d(g,193)[:,None]
g0=1.0
for it in range(5):
    y=lim(np.tanh(m3*g0*.9)/.9);sf.write('t.wav',y[N:2*N],SR,subtype='FLOAT')
    l=float([q for q in subprocess.run('ffmpeg -v info -i t.wav -af ebur128 -f null -',shell=True,capture_output=True,text=True).stderr.split('\n') if 'I:' in q][-1].split()[1]);g0*=10**((-13-l)/20)
x=y[N:2*N];sf.write('music.wav',x,SR,subtype='PCM_24')
for bar in range(12):
    s=x[bar*4*BL:(bar*4+4)*BL];print(bar+1,'rms %.1f'%(20*np.log10(np.sqrt((s**2).mean())+1e-9)),'low/mid/high',[round(20*np.log10(np.sqrt((bp(s[:,0],a,b)**2).mean())+1e-9),1) for a,b in((35,160),(160,2500),(2500,12000))])
print('loop step',np.abs(x[0]-x[-1]).max(),'typical',np.abs(np.diff(x[-200:],axis=0)).max(),'stem peaks',dict(zip(bus,np.load('stems.npy').round(2))))
