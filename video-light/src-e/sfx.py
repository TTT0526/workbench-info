# quiet foley under the music, every sound placed on the picture event it belongs to (same score times as the pictures)
import numpy as np,soundfile as sf,scipy.signal as ss,math,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from score import PIANO,TR
x,SR=sf.read(sys.argv[1] if len(sys.argv)>1 else 'light128.wav');OUTW=sys.argv[2] if len(sys.argv)>2 else 'light128_fx.wav';N=len(x);fx=np.zeros((N,2));rg=np.random.default_rng(18);T=lambda b:b*60/128.
def bp(y,lo,hi):s=ss.butter(2,[lo,hi],'bandpass',fs=SR,output='sos');return ss.sosfilt(s,y)
def put(y,t,db,pan=0.):
    i=int(t*SR);y=y[:max(N-i,0)];g=10**(db/20)/(np.abs(y).max()+1e-9);fx[i:i+len(y),0]+=y*g*(1-max(pan,0));fx[i:i+len(y),1]+=y*g*(1+min(pan,0))
def env(n,a,d):t=np.arange(n)/SR;return np.minimum(t/a,1)*np.exp(-t/d)
def click(f=2800,d=.012):n=int(.08*SR);t=np.arange(n)/SR;return (rg.normal(0,1,n)*np.exp(-t/.002)+.7*np.sin(2*pi*f*t)*np.exp(-t/d))
def tink(fs=(2217,3690,5140,6900),d=.22):n=int(.9*SR);t=np.arange(n)/SR;return sum(np.sin(2*pi*f*t)*np.exp(-t/(d/(1+k*.5)))/(k+1) for k,f in enumerate(fs))
def clack(f=520):n=int(.12*SR);t=np.arange(n)/SR;return bp(rg.normal(0,1,n),f*.7,f*2.2)*np.exp(-t/.018)+.5*np.sin(2*pi*f*t)*np.exp(-t/.02)
def swish(lo,hi,dur,a=.3):n=int(dur*SR);t=np.arange(n)/dur/SR*SR/SR;u=np.arange(n)/n;return bp(rg.normal(0,1,n),lo,hi)*np.sin(pi*u)**(1/a if a<1 else 1)
def crackle(dur,rate):n=int(dur*SR);y=np.zeros(n);k=rg.random(n)<rate/SR;y[k]=rg.normal(0,1,k.sum());return bp(ss.lfilter([1],[1,-.6],y),1200,9000)
def plip(f0,f1):n=int(.09*SR);t=np.arange(n)/SR;f=f0+(f1-f0)*(t/.09)**.5;return np.sin(2*pi*np.cumsum(f)/SR)*env(n,.002,.022)
pi=math.pi
for b,pn in((0,-.4),(1,.4),(2,0)):put(click(2600+300*b),T(b),-21,pn)                       # three lamps
put(tink(),T(4),-22);                                                                         # ball meets the bulb
for k in range(11):put(clack(1500+60*k)*.6,T(8.0+.05*k+.2),-30,.5-k*.1)                    # blind slats turn
put(crackle(.42*60/128,900)*np.linspace(.4,1,int(.42*60/128*SR)),T(16.0),-25)                 # paper crumples
for i in range(10):put(clack(420+25*i),T(20.0+.05*i+.4),-27,-.6+i*.13)                       # ten tiles fall
n=int(T(1.1)*SR);put(crackle(T(1.1),500)+.5*swish(800,5000,T(1.1))*1,T(24.0),-26)            # the picture burns away
d=T(35.95)-T(32.7);n=int(d*SR);u=np.arange(n)/n;hiss=(bp(rg.normal(0,1,n),3000,11000)*.5+crackle(d,260)[:n]*1.6)*(.25+.75*u**1.5);hiss[-int(.02*SR):]*=np.linspace(1,0,int(.02*SR));put(hiss,T(32.7),-13) # the fuse
def px(p):
    while p<60+TR:p+=12
    while p>84+TR:p-=12
    return (p-60-TR)/24
TOP={}
for bt,dd,p,v in PIANO:
    if 36<=bt<44.5:TOP[bt]=max(TOP.get(bt,0),p)
for bt,p in TOP.items():u=px(p);put(plip(700+500*u,1300+700*u),T(bt),-23,(u-.5)*1.2)        # a drop per piano note
put(swish(1500,7000,T(.3)),T(44.0),-25);put(swish(1500,7000,T(.5))[::-1],T(44.38),-26)        # iris closes, opens
for k in range(6):put(clack(700+40*k)*.6,T(52.0+.1*k+.25),-30,-.5+k*.2)                      # puzzle tiles slide off
put(tink((1870,3120,4410,6200),.3),T(60),-18);th=int(.25*SR);t=np.arange(th)/SR;put(np.sin(2*pi*70*t*np.exp(-t*3))*np.exp(-t/.06),T(60)+1.01,-22,.3) # bulb is hit; the ball lands in the dark
y=x+fx;pk=np.abs(y).max();y=y/max(pk/.94,1.);sf.write(OUTW,y,SR,subtype='PCM_16')
r=lambda a:20*np.log10(np.sqrt((a**2).mean())+1e-9)
print('sr',SR,'peak before',round(pk,3));W=[('lamps',0,2.5),('blind',8,9),('crumple',16,16.5),('tiles',20,21),('burn',24,25.1),('fuse',32.7,35.95),('drops',36,44.5),('iris',44,45),('end',60,62.5)]
for nm,a,b in W:i,j=int(T(a)*SR),int(T(b)*SR);print(nm,'music',round(r(x[i:j]),1),'fx',round(r(fx[i:j]),1),'fx peak',round(20*np.log10(np.abs(fx[i:j]).max()+1e-9),1))
