import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
from tl import *
SR=48000;n=int(DUR*SR);rng=np.random.default_rng(3);D=np.load('sim.npz')
new=lambda:np.zeros((n+SR*4,2))
def add(b,t,x,g=1,pan=0):
    i=int(t*SR)
    if i<0 or i>=n:return
    x=x[:len(b)-i];a=(pan+1)*np.pi/4;b[i:i+len(x),0]+=x*g*np.cos(a)*1.2;b[i:i+len(x),1]+=x*g*np.sin(a)*1.2
flt=lambda x,f,k,o=2:sosfilt(butter(o,f,k,fs=SR,output='sos'),x,axis=0)
T=lambda d:np.arange(int(d*SR))/SR
# ---- physics ticks
tick=new();bank=[]
for k in range(24):
    t=T(.09);f=rng.uniform(1500,2700);x=sum(a*np.sin(2*np.pi*f*r*t+rng.uniform(0,6))*np.exp(-t*d) for a,r,d in((1,1,75),(.55,2.32,120),(.3,3.9,190)));x+=rng.normal(size=len(t))*np.exp(-t*900)*.5;bank.append(x*np.minimum(1,t/.0004))
floor=[]
for k in range(8):
    t=T(.2);f=rng.uniform(150,230);floor.append((np.sin(2*np.pi*f*t)*np.exp(-t*32)+.25*rng.normal(size=len(t))*np.exp(-t*300))*np.minimum(1,t/.0008))
last={}
for tt,s,x,k in D['ev']:
    q=int(tt*250);last[q]=last.get(q,0)+1
    if last[q]>2:continue
    g=min(1,(s/26))**1.4
    add(tick,tt,(floor if k else bank)[rng.integers(8 if k else 24)],g*(.5 if k else .30),np.clip(x/11,-.9,.9))
add(tick,.045,floor[0],1.1);add(tick,.045,bank[3],.9)
# ---- pops: pentatonic marimba, each class own direction
mus=new();pops=new()
def mar(f,d=.5):
    t=T(d);return (np.sin(2*np.pi*f*t)*np.exp(-t*9)+.35*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*28))*np.minimum(1,t/.002)
pen=[0,3,5,7,10];note=lambda b,i:b*2**((pen[i%5]+12*(i//5))/12)
E=D['popev']
for c in range(5):
    e=E[E[:,1]==c];m=len(e)
    for j,(tt,_,x) in enumerate(e):
        u=j/m;i=int((1-u)*13) if c<3 else int(u*13);
        if j%2==0:add(pops,tt,mar(note(220,i+rng.integers(0,2))),.085*(1 if m<100 else .8),np.clip(x/10,-.8,.8))
for t0,g in((2.95,.6),(4.05,1),(4.95,.5),(14.0,.6),(14.95,1),(15.9,.5)):
    for k in range(9):add(pops,t0+k*.085,mar(note(440,k)),.05*g*(1-k/12),(-1)**k*k/12)
# ---- piano (felt) + pad
def pno(f,d=3.,v=1):
    t=T(d);x=sum((.6**k)*np.sin(2*np.pi*f*(k+1)*(1+.0004*k*k)*t)*np.exp(-t*(1.1+.7*k)) for k in range(6));return v*x*np.minimum(1,t/.008)*np.minimum(1,(d-t)/.3)
def pad(fs,d):
    t=T(d);x=0
    for f in fs:
        for dt in(-.003,.0,.0035):x=x+np.sin(2*np.pi*f*(1+dt)*t+rng.uniform(0,6))+.25*np.sin(4*np.pi*f*(1+dt)*t)
    return x/len(fs)*np.minimum(1,t/.9)*np.minimum(1,(d-t)/.9)
hz=lambda m:440*2**((m-69)/12)
CH=[(45,57,60,64,71),(41,53,57,60,67),(48,55,60,64,74),(43,55,59,62,69)]
B=.8;t0=2.6;c=0
while t0<17.2:
    ch=CH[c%4];L=4*B
    add(mus,t0,pno(hz(ch[0]),3.5),.20);add(mus,t0,pad([hz(x) for x in ch[1:4]],min(L+.8,17.45-t0)),.035)
    for k,i in enumerate([1,2,3,4,3,2,3,1]):
        q=t0+k*B/2
        if q<17.2:add(mus,q,pno(hz(ch[i]+12),1.8),.075*(1.25 if k%4==0 else .9),.25*np.sin(k))
    t0+=L;c+=1
for tt,ms in((21.95,(57,64)),(23.6,(53,60)),(25.0,(52,59,64))):
    for m in ms:add(mus,tt,pno(hz(m),4),.13)
for tt,m in((22.8,72),(23.3,71),(24.3,69),(25.0,76)):add(mus,tt,pno(hz(m),3),.09)
for m in(41,53,57,60,64,67):add(mus,28.35,pno(hz(m),4.2),.14)
add(mus,28.35,pad([hz(x) for x in(53,57,60,67)],4.15),.06)
for k,m in enumerate((72,76,79,84,83,79)):add(mus,29.0+k*.5,pno(hz(m),2),.075,.3*np.sin(k*2))
# ---- fx
fx=new()
t=T(1.6);boom=np.sin(2*np.pi*(38*t+60*(1-np.exp(-t*18))/18))*np.exp(-t*3.6)+.5*flt(rng.normal(size=len(t)),900,'low')*np.exp(-t*26)
add(fx,PHONE_IN+.17,boom,.75)
def whoosh(d,f0,f1,pk):
    m=int(d*SR);x=rng.normal(size=m);u=np.linspace(0,1,m);y=np.zeros(m)
    for k in range(10):
        f=f0*(f1/f0)**((k+.5)/10);y+=flt(x,[f*.75,f*1.3],'band')*np.exp(-((u*10-k-.5)/1.3)**2)
    return y*np.where(u<pk,(u/pk)**2,((1-u)/(1-pk))**1.5)
add(fx,PHONE_IN-.12,whoosh(.32,3000,500,.85),.5);add(fx,PHONE_OUT-.02,whoosh(.55,400,3500,.5),.5)
for ti in(6.85,9.45,12.1,27.3):add(fx,ti,whoosh(.5,500,2200,.35),.28)
add(fx,18.45,whoosh(2.7,250,1800,.8),.35)
for k in range(1,8):add(fx,PHONE_IN+.55*k,whoosh(.16,1500,3200,.4),.35)   # feed swipes
for p in D['popev'][D['popev'][:,1]==3]:                                # swallowed blips
    t=T(.07);add(fx,p[0]+.78,np.sin(2*np.pi*(900*t+5200*t*t))*np.exp(-t*50),.07,p[2]/12)
t=T(1.5);dr=np.sin(2*np.pi*(520*t-90*t*t))*np.minimum(1,t/.3)*np.minimum(1,(1.5-t)/.3);add(fx,24.0,dr,.03)
t=T(.5);add(fx,25.5,mar(1046,.9),.09)
r=whoosh(1.5,200,3500,.98);add(fx,DUR-1.5,r,.4)
# ---- reverb
L=int(2.2*SR);ir=rng.normal(size=(L,2))*np.exp(-np.arange(L)/SR*3.2)[:,None];ir=flt(flt(ir,5000,'low'),180,'high');ir/=np.sqrt((ir**2).sum(0))
rv=lambda b,w:b+w*np.stack([fftconvolve(b[:,k],ir[:,k])[:len(b)] for k in(0,1)],1)
# ---- VO
vo=new();dur=[]
for i,t in enumerate(VO):
    x,sr=sf.read(f'vo58/{i}.wav');x=resample_poly(x,SR//sr,1);x=flt(x,75,'high');x=x/np.sqrt((x[np.abs(x)>.02]**2).mean())*.13
    e=np.sqrt(flt(x**2,12,'low').clip(1e-9));x=x*np.where(e>.12,(e/.12)**-.35,1);x=x+.25*flt(x,3500,'high')
    add(vo,t,x);dur.append(len(x)/SR)
    if i+1<len(VO):assert t+dur[-1]<VO[i+1]+.02,(i,t+dur[-1])
print('vo end',VO[-1]+dur[-1]);np.save('vodur.npy',dur)
env=np.sqrt(flt((vo.sum(1))**2,4,'low').clip(0));duck=1-.5*np.clip(env/.08,0,1)
bed=(rv(mus,.35)*.5+rv(pops,.25)*.9)*duck[:,None]+(rv(tick,.12)*.8+rv(fx,.2)*.7)*(1-.35*np.clip(env/.08,0,1))[:,None]
# loop wrap: tails that ring past the end come back at the start
def wrap(b):
    o=b[:n].copy();o[:SR]+=(b[n:n+SR])*np.linspace(1,0,SR)[:,None];return o
rms=lambda b:20*np.log10(np.sqrt((b**2).mean())+1e-9)
print('rms vo/bed/tick/mus',[round(rms(b[:n]),1) for b in(vo,bed,tick,mus)])
def fin(m,name):
    m=wrap(m);pk=np.abs(m).max();m=np.tanh(m*1.6)/1.6;sf.write(name,m*.9/np.abs(m).max(),SR,subtype='PCM_24');print(name,'peak',pk)
fin(rv(vo,.05)+bed,'mix.wav');fin(bed*1.5,'mix_novo.wav')
