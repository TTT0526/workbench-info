# snd.py - shared sound kit: licensed music laid on the picture's beats + recorded percussion / field sounds. exec'd with BPM,TOT,MUS,P0,MBPM set
import subprocess,math,os,glob,numpy as np,soundfile as sf,scipy.signal as ss
from scipy.ndimage import maximum_filter1d as mf,uniform_filter1d as uf
V11=os.path.abspath('../v11');SR=48000;B=60/BPM;N=int(TOT*SR);T=lambda b:b*B
def rd(p,ch):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac',str(ch),'-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float).reshape(-1,ch)
m=rd(MUS,2);m/=abs(m).max();M=np.zeros((N,2))
def song(b0,b1,k,g=1,fi=.012,fo=.012,late=0):
    i=int((b0*B-.02)*SR);j=int((b1*B-.015)*SR);a=int((P0+late+k*60/MBPM-.02)*SR);o=max(0,-i,-a);q=m[a+o:a+j-i].copy();t=np.arange(len(q))/SR;q*=(np.clip(t/fi,0,1)*np.clip((len(q)/SR-t)/fo,0,1))[:,None];e=min(len(q),N-(i+o));M[i+o:i+o+e]+=q[:e]*g
X=np.zeros((N+SR*10,2));V=np.zeros_like(X);C={};VS=V11+'/../snd/VSCO-2-CE-master/Percussion/'
def s(n,semi=0,a=0,le=None,rev=0,lead=.3,fd=.25):
    if n not in C:C[n]=rd((__import__('glob').glob(VS+n+'*.wav')+__import__('glob').glob(VS+'Timpani/'+n+'*.wav'))[0] if n[0].isalpha() else f'{V11}/fx/{n}.mp3',1)[:,0]
    q=C[n][int(a*SR):];q=q/abs(q[:int((le or 9)*SR)]).max();i=int(np.argmax(abs(q)>lead));q=q[max(0,i-60):];r=2**(semi/12);q=np.interp(np.arange(0,len(q)-1,r),np.arange(len(q)),q)
    if le:q=q[:int(le*SR)].copy();k=int(len(q)*fd);q[-k:]*=np.linspace(1,0,k)**1.5
    return q[::-1] if rev else q
def put(q,b,g,rv=.15,pan=0,end=0,dt=0):
    i=int((T(b)+dt)*SR)-(len(q) if end else 0);q=q[max(0,-i):];i=max(i,0);z=np.stack([q*(1-max(pan,0)),q*(1+min(pan,0))],1)*g;X[i:i+len(z)]+=z;V[i:i+len(z)]+=z*rv
BD=lambda v,r=1:f'BDrumNewhit_v{v}_rr{r}_Sum';SN=lambda v,r=1:f'Snare2-HitSN_v{v}_rr{r}_Sum';CL='Claves1_Hit_v3_rr1_Sum';LH='LogDrumHi_MedM_v3_rr1_Sum';LL='LogDrumLo_MedM_v3_rr1_Sum';TI='Timpani1_Hit_v3_rr1_Sum';CR='cymbal-crash1_ff_rr1';CM='cymbal-crash1_mf_rr1';BR='BrakeDrum1_Hammer_v3_Sum';QU='Quinto-HitN_v3_rr1_Sum';CO='Conga-HitN_v3_rr1_Sum'
def boom(b,g=1):put(s(BD(7),0,0,1.6),b,.95*g,.25);put(s('348242',-4,0,.3),b,.55*g,.1)

WH='733890_6703998'
def dive(b,g=.3,semi=-4,pan=0):put(s(WH,semi),b,g,.35,pan,1)
def finish(name,solo=(),duck=(),sfx=.8,mus=1.0):
    bt=np.arange(N)/SR/B;h=np.ones(N)
    for b,w in duck:q=(bt-b)*B;h*=1-w*np.where((q>=0)&(q<.4),np.exp(-np.maximum(q,0)/.09),0)
    r=np.random.default_rng(1);n=int(1.6*SR);ir=r.normal(size=(n,2))*np.exp(-np.arange(n)/SR/.30)[:,None];ir=ss.sosfilt(ss.butter(2,[200,5000],'bp',fs=SR,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0));rv=np.stack([ss.fftconvolve(V[:,c],ir[:,c])[:len(V)] for c in(0,1)],1)
    so=np.full(N,.62)
    for a,z in solo:so[(bt>=a)&(bt<z)]=1.15
    x=M*h[:,None]*mus+(X+rv)[:N]*uf(so,480)[:,None]*sfx;x*=np.clip((TOT-.02-np.arange(N)/SR)/.2,0,1)[:,None];G=.7
    for _ in range(6):
        y=np.tanh(x*G*.6)/.6;y*=uf(np.minimum(1,.86/np.maximum(mf(abs(y).max(1),301),1e-9)),151)[:,None];sf.write(name,y,SR,subtype='PCM_24')
        lu=float([k for k in subprocess.run(['ffmpeg','-v','info','-i',name,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr.split('\n') if 'I:' in k][-1].split()[1]);G*=10**((-14-lu)/20)
    print(name,'LUFS',lu,'per beat',[int(20*np.log10(np.sqrt((y[int(a*B*SR):int((a+1)*B*SR)]**2).mean())+1e-5)) for a in range(int(TOT/B))])
