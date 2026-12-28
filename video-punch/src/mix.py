import subprocess,numpy as np,soundfile as sf,scipy.signal as ss
from scipy.ndimage import maximum_filter1d as mf,uniform_filter1d as uf
from cut import HIT,END,TOTAL,OFF
SR=48000;N=int(TOTAL/24*SR);SF='../sfx/';rng=np.random.default_rng(1)
def rd(p,ch=1):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac',str(ch),'-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float).reshape(-1,ch)
def f(x,lo=None,hi=None,o=2):
    if lo:x=ss.sosfilt(ss.butter(o,lo,'hp',fs=SR,output='sos'),x,axis=0)
    if hi:x=ss.sosfilt(ss.butter(o,hi,'lp',fs=SR,output='sos'),x,axis=0)
    return x
def s(n,on=0,semi=0,le=None):
    a=rd(SF+n+'.mp3')[:,0];r=2**(semi/12);a=a[int(on*SR):];a=np.interp(np.arange(0,len(a)-1,r),np.arange(len(a)),a);a=a[:int(le*SR)] if le else a;k=min(len(a)//3,3000);a[-k:]*=np.linspace(1,0,k);return a/abs(a).max()
fx=np.zeros((N+SR*8,2));sd=np.zeros((N+SR*8,2))
def put(a,t,g,pan=0,rev=0):
    i=int(t*SR);j=0
    if i<0:j=-i;i=0
    a=a[j:];q=np.stack([a*np.cos((pan+1)*np.pi/4),a*np.sin((pan+1)*np.pi/4)],1)*1.414*g;fx[i:i+len(q)]+=q;sd[i:i+len(q)]+=q*rev
B1,B2=s('348242',.004),s('348243',.006);BG=s('766865',.024);BG2=s('766864',.03,0,.45);SM=s('517744',.465,-1);SL=s('539163',.18,-3,.35);HV=s('879268',0,-3);PH=s('524956',.01,-2);WH=s('719636',.03,-2);WH2=s('719636',.03,-5);BB=s('348246',0,-3);SUB=s('428073',.12,-2);BM=s('802075',0,-4)
for k,(t,w,d) in enumerate(HIT[:-1]):          # every blow: glove smack + body + low weight, a little different each time
    put((B1,B2)[k%2],t,.62*w,.12*d,.10);put((BG,BG2)[k%2],t,.42*w,.25*d,.14);put(SM,t,.34*w,.1*d,.16);put(PH,t,.50*w)
    if w>=.9:put(SL,t,.20*w,0,.25);put(HV,t,.40*w,0,.1)
    put(WH if k%2 else WH2,t-.17,.30*w,-.4*d)
put(BM,6.40,.7,0,.3);put(BB,6.40,.7,0,.2)
# opening: the glove is about to land, cut
put(WH2,1.36,.35,.3);put(f(B1,None,220),1.56,.55)
br=rd(SF+'163383.mp3')[:,0];br/=abs(br).max();put(br[:int(4.2*SR)],1.9,.22,.1,.1);put(br[int(1.7*SR):int(3.6*SR)],19.3,.42,0,.15)
hb=f(PH,None,110,3);hb/=abs(hb).max()
for t,g in((.25,.6),(.52,.4),(1.15,.7),(4.9,.6),(5.17,.4),(19.9,.7),(20.18,.45),(20.95,.9),(21.23,.6)):put(hb,t,g*.55)
# final blow
T=HIT[-1][0]
for a,g,r in((B1,.8,.25),(BB,.95,.3),(SM,.75,.35),(SL,.5,.45),(HV,.75,.2),(BG,.6,.2),(SUB,.8,0),(BM,1.0,.3)):put(a,T,g,0,r)
cr=f(rd(SF+'486214.mp3')[:,0],180);cr/=np.percentile(abs(cr),99.9)
for a,b,g,h in((6.4,19.2,.045,2600),(T+.12,END,.15,6500)):
    m=int((b-a)*SR);x=f(cr[int(3*SR):int(3*SR)+m],None,h);e=np.minimum(np.arange(m)/(SR*.35),1);put(x*e,a,g,0,.1)
ring=np.sin(2*np.pi*3150*np.arange(int(1.6*SR))/SR)*np.exp(-np.arange(int(1.6*SR))/SR/.7);put(ring,T+.05,.018)
# music: the real track, untouched arrangement, ducked under the blows
mu=rd('../mus/t/297.mp3',2)[int(OFF*SR):int(OFF*SR)+N+SR*8].copy();mu=np.pad(mu,((0,N+SR*8-len(mu)),(0,0)))
g=np.ones(len(mu));t=np.arange(len(mu))/SR
for a,w,_ in HIT[:-1]:h=t-a;g*=1-.38*w*np.where((h>=-.01)&(h<.5),np.exp(-np.maximum(h,0)/.11),0)
g*=np.where(t<6.40,1.35,1);g*=np.clip((6.38-t)/.03,0,1)*(t<6.39)+(t>=6.39);g*=np.where((t>6.16)&(t<6.385),np.clip((6.2-t)/.04,0,1),1);g*=np.clip((21.75-t)/1.5,0,1)
n=int(.9*SR);ir=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR/.20)[:,None];ir=f(ir,250,5500);ir/=np.sqrt((ir**2).sum(0));rv=np.stack([ss.fftconvolve(sd[:,c],ir[:,c])[:len(sd)] for c in(0,1)],1)
x=(mu*g[:,None]*.62+(fx+rv)*.62)[:N];c=int(END*SR);x[c-120:c]*=np.linspace(1,0,120)[:,None];x[c:]=0
x[int(T*SR):]*=.74
q=int((T-.42)*SR);z=int(T*SR);x[q:z-40]*=np.linspace(1,.0,z-40-q)[:,None]**3
G=.6
for _ in range(6):
    y=np.tanh(x*G*.9)/.9;e=abs(ss.resample_poly(y,4,1,axis=0)).reshape(-1,4,2).max((1,2));y=y*uf(np.minimum(1,.80/np.maximum(mf(e,301),1e-9)),151)[:,None];y[c:]=0;sf.write('mix.wav',y,SR,subtype='PCM_24')
    l=float([k for k in subprocess.run('ffmpeg -v info -i mix.wav -af ebur128 -f null -',shell=True,capture_output=True,text=True).stderr.split('\n') if 'I:' in k][-1].split()[1]);G*=10**((-12.5-l)/20)
print('LUFS',l)
for a,b in((0,1.5),(1.6,6.1),(6.17,6.38),(6.4,12.8),(12.8,19.2),(19.2,21.9),(22.1,22.4),(22.42,22.8),(22.8,24.05),(24.06,24.6)):print(a,'%.1f dB'%(20*np.log10(np.sqrt((y[int(a*SR):int(b*SR)]**2).mean())+1e-7)))
lo=np.abs(f(y[:,0],None,140));print('hit low jump dB',[round(20*np.log10((lo[int(a*SR):int((a+.12)*SR)].max()+1e-6)/(lo[int((a-.12)*SR):int((a-.02)*SR)].max()+1e-6)),1) for a,_,_ in HIT])
