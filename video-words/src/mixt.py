# Jazz cut: "Upbeat Jazz" (Francisco Alvear, Mixkit 644) + recorded orchestral percussion (VSCO-2 CE, CC0) + few CC0 recordings
import subprocess,math,numpy as np,soundfile as sf,scipy.signal as ss
from scipy.ndimage import maximum_filter1d as mf,uniform_filter1d as uf
SR=48000;B=60/110;TOT=21.35;N=int(TOT*SR);P0=.045
def rd(p,ch):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac',str(ch),'-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float).reshape(-1,ch)
m=rd('644.mp3',2);m/=abs(m).max();M=np.zeros((N,2))
SW=[]
def T(b):                                              # picture beat -> seconds, with the same swing as the picture
    if any(a<=b<z for a,z in SW):k=math.floor(b);u=b-k;b=k+(u*1.28 if u<.5 else .64+(u-.5)*.72)
    return b*B
def song(b0,b1,k,g=1,fi=.012,fo=.012,late=0):                 # song beat k lands on picture beat b0 ; 25 ms of lead keeps the attack whole
    i=int((b0*B-.025)*SR);j=int((b1*B-.02)*SR);a=int((P0+late+k*B-.025)*SR);q=m[a:a+j-i].copy();t=np.arange(len(q))/SR;q*=(np.clip(t/fi,0,1)*np.clip((len(q)/SR-t)/fo,0,1))[:,None]
    o=max(0,-i);M[max(i,0):j]+=q[o:]*g
# song beats: 4 bass enters, 20 & 28 band stabs, 36 band in, 68 next phrase
song(.44,2.6,19.44,1.0,.01,.55,.045);song(4,13.42,24,1.5,.05,.05,.015);song(16,24,36,late=.012);song(27,27.95,11,1.9,.03,.05);song(28,36,68,late=.03);song(37.44,38.95,19.44,1.15,.01,.25,.045)
X=np.zeros((N+SR*10,2));V=np.zeros_like(X);C={};VS='../snd/VSCO-2-CE-master/Percussion/'
def s(n,semi=0,a=0,le=None,rev=0,lead=.3,fd=.25):
    if n not in C:C[n]=rd((__import__('glob').glob(VS+n+'*.wav')+__import__('glob').glob(VS+'Timpani/'+n+'*.wav'))[0] if n[0].isalpha() else f'fx/{n}.mp3',1)[:,0]
    q=C[n][int(a*SR):];q=q/abs(q[:int((le or 9)*SR)]).max();i=int(np.argmax(abs(q)>lead));q=q[max(0,i-60):];r=2**(semi/12);q=np.interp(np.arange(0,len(q)-1,r),np.arange(len(q)),q)
    if le:q=q[:int(le*SR)].copy();k=int(len(q)*fd);q[-k:]*=np.linspace(1,0,k)**1.5
    return q[::-1] if rev else q
def put(q,b,g,rv=.15,pan=0,end=0,dt=0):
    i=int((T(b)+dt)*SR)-(len(q) if end else 0);q=q[max(0,-i):];i=max(i,0);z=np.stack([q*(1-max(pan,0)),q*(1+min(pan,0))],1)*g;X[i:i+len(z)]+=z;V[i:i+len(z)]+=z*rv
BD=lambda v,r=1:f'BDrumNewhit_v{v}_rr{r}_Sum';SN=lambda v,r=1:f'Snare2-HitSN_v{v}_rr{r}_Sum';CL='Claves1_Hit_v3_rr1_Sum';LH='LogDrumHi_MedM_v3_rr1_Sum';LL='LogDrumLo_MedM_v3_rr1_Sum';TI='Timpani1_Hit_v3_rr1_Sum';CR='cymbal-crash1_ff_rr1';CM='cymbal-crash1_mf_rr1';BR='BrakeDrum1_Hammer_v3_Sum';QU='Quinto-HitN_v3_rr1_Sum';CO='Conga-HitN_v3_rr1_Sum'
def boom(b,g=1):put(s(BD(7),0,0,1.6),b,.95*g,.25);put(s('348242',-4,0,.3),b,.55*g,.1)
# few sounds, each one an arrival
WH='733890_6703998'
def dive(b,g=.3,semi=-4,pan=0):put(s(WH,semi),b,g,.35,pan,1)
boom(1,1.0)
for k,b in enumerate((1.75,2.25,2.75)):put(s('509714',-5 if k%2 else 0),b,.55,.4,-.35 if k%2 else .35)
for b,k in((4.3,-3),(5.12,0),(5.67,3),(7,-3),(9,-5)):put(s(LL,k,0,.4),b,.55,.25)
put(s('susCymb1-bow-2',-7,0,1.7),9.6,.20,.5)
put(s(SN(9),0,0,.35),12.7,.5,.25);dive(13.42,.5,3);put(s(BR,-4,0,.3),13.45,.5,.2)
for k,b in enumerate((14.5,15,15.5)):put(s('509714',-5 if k%2 else 0),b,.85,.4,-.35 if k%2 else .35)
put(s('susCymb1-hit_f_rr1',0,0,.6,1),16,.45,.1,0,1)
boom(16,1.1);put(s(CR,0,0,2.6),16,.55,.25)
dive(18.0,.65,-7);put(s(BD(5)),18.4,.6,.2);dive(19.1,.45,3);put(s(SN(9),0,0,.35),19.45,.45,.25);put(s(BD(5)),20.2,.5,.2)
for b in(20.5,20.8):put(s(LL,0,0,.35),b,.55,.2,-.3 if b<20.6 else .3)
put(s(BD(5)),21.7,.5,.2)
put(s('susCymb1-hit_fff_rr1',0,0,.9,1),24,.8,.1,0,1)
boom(24,1.2);put(s(BR,-8,0,.5),24,.45,.25)
dive(25.85,.3,-5)
for k in range(6):put(s('725660',0,.1,.14),26+.16*k,.9,.2);put(s(BD(4),4,0,.22),26+.16*k,.45,.1)
put(s('susCymb1-hit_f_rr2',0,0,.4,1),28.1,.4,.1,0,1)
boom(28.1,1.1);put(s(CR,0,0,2.2),28.1,.5,.25)
for b in(29.2,31.0):put(s(SN(9),0,0,.35),b,.5,.25)
put(s('770035',0,.36,.6),29.2,.35,.3)
dive(32.8,.5,-6);put(s(BD(5)),32.9,.6,.2)
put(s('Ratchet1-Fast',0,0,.62),34.9,.28,.2);put(s('susCymb1-hit_fff_rr1',0,0,.8,1),36,.8,.1,0,1)
boom(36,1.2);put(s(CM,0,0,1.6),36,.4,.35)
[put(s('509714',-5 if k%2 else 0),36.9+.25*k,.85,.4,-.35 if k%2 else .35) for k in range(4)]
boom(38,1.15);put(s(CR,0,0,.45),38,.3,.1)
bt=np.arange(N)/SR/B;h=np.ones(N)
for b,w in((16,.2),(28.1,.2)):q=(bt-b)*B;h*=1-w*np.where((q>=0)&(q<.4),np.exp(-np.maximum(q,0)/.09),0)
r=np.random.default_rng(1);n=int(1.6*SR);ir=r.normal(size=(n,2))*np.exp(-np.arange(n)/SR/.30)[:,None];ir=ss.sosfilt(ss.butter(2,[200,5000],'bp',fs=SR,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0));rv=np.stack([ss.fftconvolve(V[:,c],ir[:,c])[:len(V)] for c in(0,1)],1)
solo=np.where((bt<4)|((bt>=12.6)&(bt<14))|((bt>=14)&(bt<16))|((bt>=24)&(bt<28))|(bt>=36.5),1.15,.62);x=M*h[:,None]*1.0+(X+rv)[:N]*uf(solo,480)[:,None]*.8
x*=np.clip((TOT-.02-np.arange(N)/SR)/.2,0,1)[:,None];G=.7
for _ in range(7):
    y=np.tanh(x*G*.6)/.6;y*=uf(np.minimum(1,.86/np.maximum(mf(abs(y).max(1),301),1e-9)),151)[:,None];sf.write('mixt.wav',y,SR,subtype='PCM_24')
    lu=float([k for k in subprocess.run('ffmpeg -v info -i mixt.wav -af ebur128 -f null -',shell=True,capture_output=True,text=True).stderr.split('\n') if 'I:' in k][-1].split()[1]);G*=10**((-14-lu)/20)
db=lambda a,b:int(20*np.log10(np.sqrt((y[int(a*B*SR):int(b*B*SR)]**2).mean())+1e-9));z=abs(y).max(1);rm=lambda a:np.sqrt((a**2).mean())
print('LUFS',lu,'level per beat',[db(b,b+1) for b in range(38)]);o=[]
for b in(1,4.3,14.5,15,16,20.1,24,26,26.25,28.1,29.2,36,37,37.5,38):k=int(T(b)*SR);o.append((b,int(20*np.log10(rm(z[k:k+2400])/(rm(z[k-2400:k-300])+1e-4)))))
print('attack',o)
