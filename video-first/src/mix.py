import subprocess,numpy as np,soundfile as sf,scipy.signal as ss
from scipy.ndimage import maximum_filter1d as mf,uniform_filter1d as uf
from ed import T,D,b,TOTAL,FPS
SR=48000;N=int(TOTAL/FPS*SR);X=np.zeros((N+SR*8,2));V=np.zeros_like(X)
def rd(p,ch=1):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac',str(ch),'-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float).reshape(-1,ch)
def s(n,le=None,semi=0,p='sfx/'):
    a=rd(p+n+'.mp3')[:,0];a/=abs(a).max();i=np.argmax(abs(a)>.25);a=a[max(0,i-40):];r=2**(semi/12);a=np.interp(np.arange(0,len(a)-1,r),np.arange(len(a)),a);a=a[:int(le*SR)] if le else a;k=min(len(a)//3,4000);a[-k:]*=np.linspace(1,0,k);return a
def put(a,t,g,rv=0,pan=0):
    i=int(t*SR);q=np.stack([a*(1-max(pan,0)),a*(1+min(pan,0))],1)*g;X[i:i+len(q)]+=q;V[i:i+len(q)]+=q*rv
S7='../v7/sfx/';shot=s('632821',1.6);big=s('855652',1.2,-2);ch=s('182806',3.3);sub=s('802075',2.5,-3,S7);body=s('348242',.5,-5,S7);wh=s('719636',.5,-3,S7);cock=s('632822',1.2);bolt=s('561471',.6);click=s('677159',.5);case=s('773860',1.0);b2=s('204204',.8)
def bang(t,g=1,tail=.25):
    for a,k,r in((shot,.75,tail),(big,.65,tail),(body,.6,0),(sub,.5,.1)):put(a,t,k*g,r)
put(click,.0,.35,.2);put(bolt,b,.40,.2,-.2);put(cock,2*b,.55,.2,.2)
bang(D,1.05);put(wh,T['scope']-.17,.5,.2);bang(T['scope']+b/2,.75);put(case,T['scope']+b/2+.28,.30,.3,.4)
put(wh,T['eye']-.02,.40,.2,-.3);put(b2,T['eye']+b/2,.45,.2);bang(T['lens'],.55,.1);put(click,T['fire']-.03,.6,.1);put(wh,T['fire'],.35)
for k in range(3):put(body,T['tri']+k*b/8,.55+.1*k);put(bolt,T['tri']+k*b/8,.35,.1,(k-1)*.5)
bang(T['nt'],.7,.2);bang(T['you'],.9,.35);put(cock,T['hush']+.05,.75,.35)
for a,g in((shot,1),(big,.9),(body,.8),(sub,.9)):put(a,T['end']-.035,g,0)
mu=rd('../v7/mus/t/400.mp3',2);o=13.23-D;mu=mu[int(o*SR):int(o*SR)+N+SR*8];mu=np.pad(mu,((0,N+SR*8-len(mu)),(0,0)));t=np.arange(len(mu))/SR;g=np.where(t<D,1.25,1.)
g*=np.where((t>D-.12)&(t<D-.004),.02,1);h=t-T['hush'];g*=np.where(h>0,np.clip(1-h/.03,0,1),1)
for a,w in((D,.35),(T['scope']+b/2,.35),(T['lens'],.25),(T['nt'],.3),(T['you'],.4)):h=t-a;g*=1-w*np.where((h>=0)&(h<.5),np.exp(-np.maximum(h,0)/.12),0)
rng=np.random.default_rng(1);n=int(1.1*SR);ir=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR/.24)[:,None];ir=ss.sosfilt(ss.butter(2,[250,6000],'bp',fs=SR,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0));rv=np.stack([ss.fftconvolve(V[:,c],ir[:,c])[:len(V)] for c in(0,1)],1)
x=(mu*uf(g,96)[:,None]*.72+(X+rv)*.60)[:N];e=int(T['end']*SR)+int(.07*SR);x[e-2400:e]*=np.linspace(1,0,2400)[:,None];x[e:]=0;G=.7
for _ in range(6):
    y=np.tanh(x*G*.9)/.9;y*=uf(np.minimum(1,.82/np.maximum(mf(abs(y).max(1),301),1e-9)),151)[:,None];sf.write('mix.wav',y,SR,subtype='PCM_24')
    l=float([k for k in subprocess.run('ffmpeg -v info -i mix.wav -af ebur128 -f null -',shell=True,capture_output=True,text=True).stderr.split('\n') if 'I:' in k][-1].split()[1]);G*=10**((-12.5-l)/20)
print('LUFS',l,'peak',abs(y).max(),[(a,round(20*np.log10(np.sqrt((y[int(a*SR):int(c*SR)]**2).mean())+1e-9),1)) for a,c in((0,.8),(1.6,2.3),(D,D+.2),(3.7,4.5),(5.8,6.6),(6.7,6.95),(7.0,7.09),(7.12,7.3))])
