import subprocess,numpy as np,soundfile as sf,scipy.signal as ss
from scipy.ndimage import maximum_filter1d as mf,uniform_filter1d as uf
from ride import T,D,b,TOTAL,FPS
SR=48000;N=int(TOTAL/FPS*SR);X=np.zeros((N+SR*8,2));V=np.zeros_like(X)
def rd(p,ch=1):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac',str(ch),'-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float).reshape(-1,ch)
def s(n,le=None,semi=0,p='sfx/'):
    a=rd(p+n+'.mp3')[:,0];a/=abs(a).max();i=np.argmax(abs(a)>.25);a=a[max(0,i-40):];r=2**(semi/12);a=np.interp(np.arange(0,len(a)-1,r),np.arange(len(a)),a);a=a[:int(le*SR)] if le else a;k=min(len(a)//3,4000);a[-k:]*=np.linspace(1,0,k);return a
def put(a,t,g,rv=0,pan=0):
    i=int(t*SR);q=np.stack([a*(1-max(pan,0)),a*(1+min(pan,0))],1)*g;X[i:i+len(q)]+=q;V[i:i+len(q)]+=q*rv
S7='../v7/sfx/';MO='../snd/moto/';sub=s('802075',2.5,-3,S7);body=s('348242',.5,-5,S7);wh=s('719636',.5,-3,S7);cock=s('632822',1.2,-3);click=s('677159',.5)
glove=s('704921_13293233',None,-1,MO);key=rd(MO+'818298_13610145.mp3')[:,0];key=key[int(1.35*SR):int(1.9*SR)];key/=abs(key).max()
def cut(n,a0,le,semi,fi,fo):
    a=rd(MO+n+'.mp3')[:,0];a=a[int(a0*SR):];r=2**(semi/12);a=np.interp(np.arange(0,min(len(a)-1,le*SR*r),r),np.arange(len(a)),a);a/=np.percentile(abs(a),99.5);k=int(fi*SR);a[:k]*=np.linspace(0,1,k)**1.5;k=int(fo*SR);a[-k:]*=np.linspace(1,0,k);return a
crack=s('855652',.5,-6)
def pk(a):e=np.convolve(abs(a),np.ones(96)/96,'same');return np.argmax(e>.5*e.max())/SR
print('lead',[round(pk(q)*1000) for q in(body,sub,crack)])
def hit(t,g):put(body,t-pk(body),.75*g,.2);put(sub,t-min(pk(sub),.05),.85*g,.1);put(crack,t-pk(crack),.38*g,.3)
put(glove,.10,.30,.2,-.2);put(glove,b+.05,.35,.2,.2);put(glove,2*b,.40,.2);put(wh,D-.22,.55,.2)
hit(D,1.0);put(glove,D+.22,.6,.1);put(key,T['dash']-.12,.7,.15);put(click,T['dash'],.5,.1)
put(cut('737755_13973196',.25,1.05,0,.04,.35),T['dash']-.05,.75,.15);hit(T['dash'],.45)
put(wh,T['tilt']-.05,.35,.2,-.3);put(cock,T['tilt']+.05,.35,.2);put(wh,T['helm']-.2,.6,.25,.2)
put(cut('408624_7676852',.15,T['hush']-T['helm']+.02,-1,.35,.02),T['helm'],.62,.18)          # one acceleration carries the whole ride
hit(T['red'],1.15);put(wh,T['wide']-.05,.45,.2,.4);hit(T['throt'],.6);put(glove,T['throt'],.5,.1)
put(cut('536730_1415754',.9,T['hush']-T['throt'],2,.08,.02),T['throt'],.60,.2);put(wh,T['rear']-.2,.7,.3);hit(T['rear'],1.0)
put(sub,T['hush']+.02,.5,.3);hit(T['end']-.03,.9)
mu=rd('../v7/mus/t/400.mp3',2);o=13.23-D;mu=mu[int(o*SR):int(o*SR)+N+SR*8];mu=np.pad(mu,((0,N+SR*8-len(mu)),(0,0)));t=np.arange(len(mu))/SR;g=np.where(t<D,1.25,1.)
g*=np.where((t>D-.12)&(t<D-.004),.02,1);h=t-T['hush'];g*=np.where(h>0,np.clip(1-h/.03,0,1),1)
for a,w in((D,.3),(T['dash'],.25),(T['red'],.4),(T['throt'],.2),(T['rear'],.35)):h=t-a;g*=1-w*np.where((h>=0)&(h<.5),np.exp(-np.maximum(h,0)/.14),0)
rng=np.random.default_rng(1);n=int(1.1*SR);ir=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR/.24)[:,None];ir=ss.sosfilt(ss.butter(2,[250,6000],'bp',fs=SR,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0));rv=np.stack([ss.fftconvolve(V[:,c],ir[:,c])[:len(V)] for c in(0,1)],1)
x=(mu*uf(g,96)[:,None]*.72+(X+rv)*.60)[:N];e=int(T['end']*SR)+int(.07*SR);x[e-2400:e]*=np.linspace(1,0,2400)[:,None];x[e:]=0;G=.7
for _ in range(6):
    y=np.tanh(x*G*.9)/.9;y*=uf(np.minimum(1,.82/np.maximum(mf(abs(y).max(1),301),1e-9)),151)[:,None];sf.write('ride.wav',y,SR,subtype='PCM_24')
    l=float([k for k in subprocess.run('ffmpeg -v info -i ride.wav -af ebur128 -f null -',shell=True,capture_output=True,text=True).stderr.split('\n') if 'I:' in k][-1].split()[1]);G*=10**((-12.5-l)/20)
print('LUFS',l,'peak',abs(y).max(),[(a,round(20*np.log10(np.sqrt((y[int(a*SR):int(c*SR)]**2).mean())+1e-9),1)) for a,c in((0,.8),(1.6,2.3),(D,D+.2),(3.4,4.1),(5,6.2),(6.7,7.4),(7.5,7.8),(7.95,8.2))])
