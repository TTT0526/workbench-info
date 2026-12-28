import numpy as np,soundfile as sf,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
from cutmap import M,DUR
SR=48000;n=int(DUR*SR);rng=np.random.default_rng(5);new=lambda:np.zeros((n+SR*5,2))
def raw(b,t,x,g=1,pan=0):
    i=int(max(0,t)*SR);x=x[:len(b)-i];a=(pan+1)*np.pi/4;b[i:i+len(x),0]+=x*g*np.cos(a)*1.3;b[i:i+len(x),1]+=x*g*np.sin(a)*1.3
def add(b,t,x,g=1,pan=0,cut=False):
    if cut:
        m=int((M(t+len(x)/SR)-M(t))*SR);x=x[:m].copy();k=int(.03*SR);x[-k:]*=np.linspace(1,0,k)
    raw(b,M(t),x,g,pan)
flt=lambda x,f,k,o=2:sosfilt(butter(o,f,k,fs=SR,output='sos'),x,axis=0)
T=lambda d:np.arange(int(d*SR))/SR
N=lambda d:rng.normal(size=int(d*SR))
hz=lambda m:440*2**((m-69)/12)
env=lambda t,d,a,r:np.minimum(1,t/a)*np.minimum(1,np.maximum(0,d-t)/r)
fx=new();mu=new();am=new()
# ambience: air + crickets, loopable
w=flt(N(DUR+5),[120,700],'band');am[:,0]+=w[:len(am)]*.035;am[:,1]+=flt(N(DUR+5),[120,700],'band')[:len(am)]*.035
for t0 in np.arange(0,DUR-.4,1.1):
    for k in range(3):
        t=T(.05);raw(am,t0+k*.075,np.sin(2*np.pi*4300*t)*np.sin(np.pi*t/.05)**2*(.6+.4*np.sin(2*np.pi*170*t)),.010*(0 if M(12.3)<t0<M(16.6) else 1),.7)
def rust(d,lo=900,hi=5000,pk=.4):
    t=T(d);u=t/d;x=flt(N(d),[lo,hi],'band');g=np.interp(u,np.linspace(0,1,int(d*28)+3),rng.uniform(.25,1,int(d*28)+3));return x*g*np.sin(np.pi*u**(np.log(.5)/np.log(pk)))**1.5
def thud(f=70,k=9,d=.6):
    t=T(d);return np.sin(2*np.pi*(f*t+f*.9*(1-np.exp(-t*30))/30))*np.exp(-t*k)+.25*flt(N(d),500,'low')*np.exp(-t*40)
def box_(m,d=2.2):
    t=T(d);f=hz(m);return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*q) for a,r,q in((1,1,2.6),(.35,2.01,4),(.22,5.4,14),(.08,8.9,25)))*np.minimum(1,t/.002)
def strg(m,d,a=.6,r=.6,trem=0,bend=0):
    t=T(d);x=0
    for dt in(-.004,.0,.0045):
        f=hz(m+bend*(t/d)**2)*(1+dt+.002*np.sin(2*np.pi*5*t+dt*900));ph=2*np.pi*np.cumsum(f)/SR+rng.uniform(0,6);x=x+sum(np.sin(k*ph)/k**1.3 for k in range(1,9))
    x=flt(x,2600,'low')*env(t,d,a,r)
    return x*(1-.55*(.5+.5*np.sin(2*np.pi*trem*t))) if trem else x
def pluck(m,d=.7):
    t=T(d);f=hz(m);return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(5+3*k))/k for k in range(1,6))*np.minimum(1,t/.002)
def boop(m0,m1,d=.16):
    t=T(d);return np.sin(2*np.pi*np.cumsum(hz(m0+(m1-m0)*t/d))/SR)*np.sin(np.pi*t/d)**.7
def heart(t,g=1):add(fx,t,thud(48,13,.4),.55*g);add(fx,t+.22,thud(44,15,.4),.38*g)
# A : suspense
for t0,g in((.0,1),(.95,1),(1.85,1.1),(3.05,1.1),(3.8,1.2)):heart(t0,g)
add(mu,0,strg(38,4.6,.03,.5,0),.075,cut=True);add(mu,.0,strg(62,4.0,1.6,.3,9),.022,-.4,cut=True);add(mu,1.2,strg(63,2.8,1.2,.2,10,1),.022,.4,cut=True)
for t0,d in((.05,.7),(.8,.8),(1.7,.6),(2.6,.7)):add(fx,t0,rust(d),.10,.4)
for k in range(4):t=T(.05);add(fx,1.75+k*.085,np.sin(2*np.pi*(2100+k*160)*t)*np.exp(-t*140),.10,.3)   # claw ticks
for k in range(3):add(fx,3.4+k*.16,boop(79+k,83+k,.09),.05)   # toes
add(fx,3.95,boop(70,62,.2),.07);add(fx,3.95,rust(.35),.12)
# cover: melts to comedy pizz
add(fx,4.62,rust(1.35,350,3200,.55),.34);
for k,(q,m) in enumerate(((4.72,55),(5.02,59),(5.32,62),(5.62,67),(5.92,71),(6.52,55),(7.22,60))):add(mu,q,pluck(m),.13);add(mu,q,pluck(m+12),.05,.3)
for q in(6.50,7.20):add(fx,q,thud(95,22,.3),.42)
add(fx,7.55,rust(.7,500,3500),.2)
for q,m in((8.42,76),(8.56,80),(8.70,83)):add(mu,q,box_(m,1.4),.09)
t=T(.8);add(fx,8.55,np.sin(2*np.pi*np.cumsum(90+14*np.sin(2*np.pi*3*t))/SR)*(.5+.5*np.sign(np.sin(2*np.pi*24*t))*.6)*env(t,.8,.1,.3),.10)
# closet
def creak(d):
    t=T(d);u=t/d;rate=np.interp(u,[0,.2,.45,.6,.8,1],[34,52,40,75,58,30])*(1+.06*np.interp(t,np.arange(0,d+.05,.05),rng.normal(size=len(np.arange(0,d+.05,.05)))));p=np.cumsum(rate)/SR;x=np.zeros(len(t));i=np.nonzero(np.diff(np.floor(p)))[0];x[i]=rng.uniform(.5,1,len(i));y=sum(flt(x,[f*.94,f*1.06],'band')*g for f,g in((620,1),(1180,.9),(1750,.6),(2900,.35)));return y/np.abs(y).max()*env(t,d,.1,.3)
add(fx,9.62,creak(1.95),.30,.35)
add(mu,9.4,strg(33,5.4,.9,.05),.10,cut=True);add(mu,9.4,strg(39,5.4,1.6,.05),.055,.3,cut=True)
for q in(9.7,10.5,11.25,12.5,13.1,13.75,14.2,14.6):heart(q,1.0)
add(mu,10.82,strg(75,1.5,.01,1.0,12),.035,.4);add(mu,10.82,strg(76,1.5,.01,1.0,12),.035,-.4);add(fx,10.82,thud(42,4,1.2),.5)
add(fx,12.5,boop(50,57,.1),.12);add(mu,12.98,strg(41,.7,.01,.4),.13);add(fx,12.98,thud(60,7,.6),.5)
add(mu,13.6,strg(57,1.42,1.2,.02,13,9),.05,-.3,cut=True);add(mu,13.6,strg(58,1.42,1.2,.02,14,9),.05,.3,cut=True);add(fx,13.75,rust(1.2,200,1500,.8),.16,.5)
add(fx,14.98,thud(52,4.2,1.4),1.0);add(fx,14.93,rust(.25,500,6000,.3),.5);x=flt(N(.12),[700,4000],'band')*np.exp(-T(.12)*45);add(fx,14.98,x,.35)
# --- silence 15.2..16.6, then music box
for k in range(3):add(fx,15.75+k*.28,boop(58,57,.06),.03,.4)
mel=[(16.62,79),(16.95,83),(17.28,86),(17.61,83),(17.94,88),(18.6,86),(19.1,84),(19.43,83),(19.76,79),(20.2,76),(20.53,79),(20.86,83),(21.3,84),(21.8,83),(22.3,79),(22.8,81),(23.3,83)]
r_=(M(23.3)-M(16.62))/(23.3-16.62);mq=lambda q:M(16.62)+(q-16.62)*r_
for q,m in mel:raw(mu,mq(q),box_(m),.105,.25*np.sin(q*3))
for q,ch in((16.62,(55,59,62)),(18.6,(48,55,64)),(20.2,(52,55,59)),(21.8,(50,57,60)),(23.4,(55,59,62))):
    for m in ch:raw(mu,mq(q),strg(m,1.8,.5,.8),.016)
add(fx,16.62,boop(64,76,.22),.06);add(fx,18.12,boop(60,79,.18),.09);add(fx,19.12,boop(76,69,.35),.06)
add(fx,20.3,rust(1.0),.10);add(fx,21.3,thud(110,24,.25),.25);add(fx,21.75,rust(.6,400,2500),.16)
def pop(f):t=T(.09);return np.sin(2*np.pi*(f*t+f*2.*t*t*4))*np.exp(-t*40)
add(fx,23.66,pop(500),.28);add(mu,23.68,box_(95,1.2),.08);add(fx,24.58,pop(430),.2);add(fx,24.78,pop(560),.24);add(mu,24.8,box_(91,1.),.08)
# loop back
add(fx,26.72,thud(105,20,.3),.45,-.3);add(fx,26.86,thud(120,30,.2),.15,-.3);add(fx,26.25,boop(74,60,.4),.05,-.3)
add(fx,25.12,rust(.9,350,3200,.5),.26)
for k in range(6):add(fx,25.95+k*.17,boop(79+k%3,83+k%3,.09),.05)
for q,m in((25.3,55),(25.6,59),(25.95,62)):add(mu,q,pluck(m),.12)
add(mu,26.35,strg(38,1.15,.8,.03),.075);heart(26.5,.8);heart(27.15,1.);add(fx,26.65,rust(.8),.11,.4);add(mu,26.6,strg(62,.9,.7,.03,9),.022,-.4)
ir=rng.normal(size=(int(1.5*SR),2))*np.exp(-T(1.5)*4.2)[:,None];ir=flt(flt(ir,5200,'low'),250,'high');ir/=np.sqrt((ir**2).sum(0))
wet=lambda b,g:b+g*np.stack([fftconvolve(b[:,c],ir[:,c])[:len(b)] for c in(0,1)],1)
m=wet(fx,.13)+wet(mu,.30)+am;h=m[n:n+SR//2]*np.linspace(1,0,SR//2)[:,None];m=m[:n];m[:SR//2]+=h
m=np.tanh(m*1.4)/1.4;sf.write('mix.wav',m/np.abs(m).max()*.8,SR)
subprocess.run('ffmpeg -v error -y -i mix.wav -af "loudnorm=I=-15:TP=-2:LRA=14,aresample=48000,alimiter=limit=0.8:level=false" -c:a pcm_s16le final.wav',shell=True,check=True)
print(DUR,subprocess.run('ffmpeg -i final.wav -af ebur128=peak=true -f null - 2>&1 | tail -12 | grep -E "I:|Peak:"',shell=True,capture_output=True,text=True).stdout)
