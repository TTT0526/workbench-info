import numpy as np,soundfile as sf,scipy.signal as ss,subprocess
from tl import *
SR=48000;BL=int(SR*60/BPM);N=int(TOTAL/60*SR);rng=np.random.default_rng(5);SF='/tmp/claude-0/s/567922471561/scratchpad/v6/sfx/'
P=[l for l in subprocess.run(['dpkg','-L','sonic-pi-samples'],capture_output=True,text=True).stdout.split('\n') if l.endswith('.flac')];SM={p.split('/')[-1][:-5]:p for p in P}
def load(p,semi=0,on=0,le=None):
    if '/' not in p and p in SM:a,sr=sf.read(SM[p])
    else:a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',SF+p+'.mp3','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float);sr=SR
    a=a.mean(1) if a.ndim>1 else a;a=a[int(on*sr):];r=sr/SR*2**(semi/12);a=np.interp(np.arange(0,len(a)-1,r),np.arange(len(a)),a);a=a[:int(le*SR)] if le else a;a=a/np.abs(a).max();k=min(len(a)//4,2400);a[-k:]*=np.linspace(1,0,k);return a
bus={k:np.zeros((N+SR*8,2)) for k in('kick','bass','drum','hat','bell','pad','fx','rev')}
def put(b,a,beat,g=1,pan=0,ms=0,rev=0):
    i=int(round(beat*BL+ms*SR/1000))
    if i<0:a=a[-i:];i=0
    if a.ndim==1:a=np.stack([a*np.cos((pan+1)*np.pi/4)*1.414,a*np.sin((pan+1)*np.pi/4)*1.414],1)
    a=a[:len(bus[b])-i];bus[b][i:i+len(a)]+=a*g
    if rev:bus['rev'][i:i+len(a)]+=a*g*rev
def f(x,lo=None,hi=None,o=2):
    if lo:x=ss.sosfilt(ss.butter(o,lo,'hp',fs=SR,output='sos'),x,axis=0)
    if hi:x=ss.sosfilt(ss.butter(o,hi,'lp',fs=SR,output='sos'),x,axis=0)
    return x
hz=lambda m:440*2**((m-69)/12)
def kick():
    n=int(.3*SR);t=np.arange(n)/SR;x=np.sin(2*np.pi*np.cumsum(48+190*np.exp(-t/.014)+45*np.exp(-t/.05))/SR)*np.exp(-t/.12);x[:200]+=rng.normal(size=200)*np.linspace(.5,0,200);return np.tanh(2.6*x)
def b808(m,d,gl=None):      # distorted sliding 808
    n=int(d*BL);t=np.arange(n)/SR;q=np.full(n,float(m))
    if gl is not None:k=int(n*.45);q[k:]=m+(gl-m)*np.clip((np.arange(n-k))/(SR*.07),0,1)
    x=np.sin(2*np.pi*np.cumsum(hz(q)*(1+.9*np.exp(-t/.012)))/SR);x=np.tanh(4.2*x*np.exp(-t/(.9)));x=.75*x+.4*f(np.tanh(9*x),180,2600);return x*np.minimum(t/.002,1)*np.clip((n-np.arange(n))/900,0,1)
def bell(m,d=.34,v=1):       # phonk cowbell: two detuned squares through a band
    n=int((d+.25)*SR);t=np.arange(n)/SR;fr=hz(m);x=ss.square(2*np.pi*fr*t)+.8*ss.square(2*np.pi*fr*1.481*t);x=f(x,fr*.9,fr*5.5);e=.65*np.exp(-t/.035)+.35*np.exp(-t/d);return np.tanh(1.7*x*e)*v
def whoosh(d,up=True,v=1):
    n=int(d*BL);u=np.arange(n)/n;x=rng.normal(size=(n,2));o=np.zeros((n,2))
    for k in range(14):
        w=np.zeros(n);a=k*n//14;s=n//14;w0,w1=max(0,a-s),min(n,a+2*s);w[w0:w1]=np.hanning(w1-w0);c=400*(16**(k/14));o+=f(x,c*.7,c*1.5)*w[:,None]
    return (o*(u**2.4)[:,None] if up else o[::-1]*((1-u)**1.6)[:,None])*v
KK=kick();CL=load('sn_dolf');CL2=load('elec_hi_snare');HH=load('drum_cymbal_closed',5,le=.09);OH=load('drum_cymbal_open',2,le=.3);CR=load('drum_splash_hard')
IMP=load('728516',-3,.012);PUN=load('524950',-2,.015);SLAP=load('539163',0,.176,.5);MET=load('640204',-3,.184);PIPE=load('244983',-5);GLS=load('418194',-4);BOOM=load('802075',-4,0,2.2);G1=load('881368',-4,.015,.7);G2=load('578197',-2,.29,.8);TH=load('188767',-2,.09,3);TH2=load('38244',-3,1.28,4);HEY=load('527740',-3,.066);WH=load('719636',0,.03);SERV=load('740246',-3,.3);SMASH=load('848312',-3,.4,1.2)
def sub(v=1,d=.9,f0=36):n=int(d*2*SR);t=np.arange(n)/SR;return np.tanh(2*np.sin(2*np.pi*np.cumsum(f0+70*np.exp(-t/.05))/SR)*np.exp(-t/d*2.2))*v
def slam(b,s):               # layered: sub body + flesh + crack
    put('fx',sub(.75,.5+.3*s),b,.50*s);put('fx',PUN,b,.55*s,-.1,0,.12);put('fx',IMP,b,.42*s,.1,0,.2)
    if s>=1:put('fx',MET,b,.40*s,0,0,.25);put('fx',SLAP,b,.30*s)
    if s>=1.4:put('fx',BOOM,b,.8,0,0,.4);put('fx',CR,b,.22,0,0,.3)
for b,s in HIT:
    slam(b,s)
    if s>=.7 and b>1:put('fx',whoosh(.5),b-.5,.35*s,0)
# specific picture sounds
put('fx',TH,4,.75,.3,0,.3);put('fx',TH2,14,.8,-.2,0,.3)
for b,g in((9.0,.55),(9.33,.5),(9.66,.55),(11,.6),(11.25,.5),(38,.8),(38.75,.7),(39.5,.75),(15.25,.4),(15.5,.4),(15.75,.4),(23,.4),(23.25,.4),(23.5,.4),(23.75,.4)):put('fx',G1 if int(b*8)%2 else G2,b,g,.35*(-1)**int(b*4),0,.25)
for b in(5,7,7.25,10,20,34.5):put('fx',SERV,b,.22,.3,0,.2)
for b in(20,47):put('fx',SMASH,b,.35,0,0,.2)
for k in range(16):put('fx',(SLAP,GLS,PUN,PIPE)[k%4],12+k/8,.30+.012*k,(-1)**k*.5)
for k in range(8):put('fx',(SLAP,GLS,PUN,PIPE)[k%4],44+k/8,.32+.01*k,(-1)**k*.5)
for k in range(12):put('fx',(SLAP,GLS,PUN)[k%3],45+k/12,.36+.015*k,(-1)**k*.5)
for b in GRID:put('fx',PUN,b,.4,(b-37)*.8);put('fx',GLS,b,.25)
for b in PIP[1:]:put('fx',whoosh(.7),b-.7,.55);put('fx',sub(.6,.4,42),b,.45)
# ---- music
def drums(b0,bars,hard=1,fill=True):
    for br in range(bars):
        o=b0+br*4
        for q in (0,.75,1.5,2.5,3.25) if br%2==0 else (0,.75,1.5,2.25,2.75,3.5):put('kick',KK,o+q,.95*hard)
        for q in(1,3):put('drum',CL,o+q,.62*hard,0,-4,.15);put('drum',CL2,o+q,.34*hard,.1,3,.1)
        for k in range(16):
            if fill and br%2==1 and k>=14:
                for j in range(3):put('hat',HH,o+3.5+(k-14)*.25+j/12,.20+.03*j,.3)
                continue
            put('hat',HH,o+k/4,(.30,.12,.22,.15)[k%4]*(1+.1*rng.normal()),.22*(-1)**k,(0,5,0,7)[k%4])
        for q in(.5,2.5):put('hat',OH,o+q,.13)
R=[(0,0,.7,None),(.75,0,.7,None),(1.5,3,.9,None),(2.5,-2,.7,None),(3.25,0,.7,12)];R2=[(0,-4,.7,None),(.75,-4,.7,None),(1.5,-4,.7,None),(2.25,-2,.5,None),(2.75,-2,.7,None),(3.5,-5,.5,-2)]
M1=[(0,0),(.5,0),(.75,3),(1.25,0),(1.5,7),(2,5),(2.5,3),(2.75,5),(3.25,3),(3.5,-2)];M2=[(0,8),(.5,8),(.75,7),(1.25,3),(1.5,5),(2,3),(2.5,0),(2.75,3),(3.25,-2),(3.5,0)]
def tune(b0,bars,g=1,oct_=0):
    for br in range(bars):
        o=b0+br*4
        for q,m,d,gl in (R if br%2==0 else R2):put('bass',b808(30+m,d,None if gl is None else 30+gl),o+q,.62*g)
        for q,m in (M1 if br%2==0 else M2):
            put('bell',bell(66+m+oct_),o+q,.34*g,.12*(-1)**int(q*4),0,.22)
            if g>1:put('bell',bell(78+m),o+q,.13*g,-.3,0,.3)
drums(8,4);tune(8,4,1);drums(32,4,1.08);tune(32,4,1.12)
for b in(11,15,19,23,35,39,43,47):put('fx',HEY,b,.42,0,0,.3)
for b in range(8,24,2):put('fx',HEY,b,.13,.4 if b%4 else -.4,0,.3)
# intro: drone, heart, ticking bell far away
n=8*BL;t=np.arange(n)/SR;u=t/t[-1];dr=sum(ss.sawtooth(2*np.pi*hz(m)*(1+d)*t) for m in(30,37,42) for d in(-.003,.003));dr=f(dr,40,260)+.5*u[:,]*f(dr,260,1500);put('pad',np.stack([dr,np.roll(dr,400)],1)*(.25+.75*u)[:,None]*(t<7.5*60/BPM)[:,None],0,.12)
for b,g in((1,.5),(1.33,.35),(3,.55),(3.33,.4),(4.75,.6),(5.5,.6),(6.25,.6),(6.75,.6)):put('kick',f(KK,None,160),b,g*1.3)
for q,m in M1[:8]:put('bell',f(bell(66+m),None,1400),2*q,.16,0,0,.8)
put('fx',whoosh(3.4),4.1,.9)
# breakdown: half speed bell, sub pulses, riser
n=int(7.75*BL);t=np.arange(n)/SR;u=t/t[-1];dr=sum(ss.sawtooth(2*np.pi*hz(m)*(1+d)*t*(1)) for m in(26,33,38,41) for d in(-.004,.004));put('pad',np.stack([f(dr,50,500),f(np.roll(dr,500),50,500)],1)*(.5+.5*u)[:,None],24,.10)
for q,m in M2:put('bell',f(bell(66+m,.6),None,2200),24+q*1.5,.24,.3*(-1)**int(q*4),0,.9)
for k,b in enumerate((28,28.5,29,29.5,30,30.25,30.5,30.75,31,31.125,31.25,31.375,31.5,31.583,31.667)):put('drum',CL,b,.14+.028*k,(-1)**k*.2,0,.1)
put('fx',whoosh(5.6),26.1,1.1);put('fx',load('691006',0,.37,2.4)*.8,25.8,.35)
# last stand: everything drops out, heart only, then the blow
for b,g in((48.75,.8),(49.05,.5),(49.75,.9),(50.05,.55)):put('kick',f(KK,None,150),b,g*1.5)
put('fx',whoosh(1.4),49.55,.9);put('pad',np.stack([f(dr,40,200)]*2,1)[:int(2.5*BL)],48.2,.10)
# ---- mix
g=np.ones(len(bus['kick']));k=np.abs(bus['kick']).max(1)
for b0 in(8,32):
    for br in range(4):
        for q in((0,.75,1.5,2.5,3.25) if br%2==0 else (0,.75,1.5,2.25,2.75,3.5)):i=int((b0+br*4+q)*BL);m=int(.13*SR);g[i:i+m]=np.minimum(g[i:i+m],.25+.75*np.linspace(0,1,m)**.7)
for b in('bass','bell','pad'):bus[b]*=(g if b=='bass' else .4+.6*g)[:,None]
ir=rng.normal(size=(int(1.2*SR),2))*np.exp(-np.arange(int(1.2*SR))/SR/.25)[:,None];ir=f(ir,300,6500);ir/=np.sqrt((ir**2).sum(0));rv=np.stack([ss.fftconvolve(bus['rev'][:,c],ir[:,c])[:len(g)] for c in(0,1)],1)
mix=sum(bus[k]*v for k,v in dict(kick=.9,bass=.72,drum=1.0,hat=2.1,bell=.95,pad=1,fx=.72).items())+rv*.6
def mute(a,b,k=240):
    i,j=int(a*BL),int(b*BL);mix[i-k:i]*=np.linspace(1,0,k)[:,None];mix[i:j-60]=0
mute(7.5,8);mute(31.7,32);mute(50.72,51);mix=mix[:N];c=int(CUT*BL);mix[c-90:c]*=np.linspace(1,0,90)[:,None];mix[c:]=0
mix+=1.3*f(mix,3200);from scipy.ndimage import maximum_filter1d as mf,uniform_filter1d as uf
G=.5
for _ in range(6):
    y=np.tanh(mix*G);e=np.abs(ss.resample_poly(y,4,1,axis=0)).reshape(-1,4,2).max((1,2));y=y*uf(np.minimum(1,.74/np.maximum(mf(e,241),1e-9)),121)[:,None];y[c:]=0;sf.write('music.wav',y,SR,subtype='PCM_24')
    l=float([q for q in subprocess.run('ffmpeg -v info -i music.wav -af ebur128=peak=true -f null -',shell=True,capture_output=True,text=True).stderr.split('\n') if 'I:' in q][-1].split()[1]);G*=10**((-12-l)/20)
print('LUFS',l,'peak',np.abs(y).max())
for a,b in((0,4),(4,7.5),(8,12),(12,16),(16,24),(24,32),(32,40),(40,48),(48,50.7),(51,51.29)):
    s=y[int(a*BL):int(b*BL)];S=lambda lo,hi:20*np.log10(np.sqrt((f(f(s[:,0],lo),None,hi)**2).mean())+1e-9);print(a,'rms %.1f low %.1f mid %.1f high %.1f'%(20*np.log10(np.sqrt((s**2).mean())),S(35,150),S(300,2500),S(4000,14000)))
