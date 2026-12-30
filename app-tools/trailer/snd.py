import numpy as np
R=44100;B=60/128;BAR=4*B
a=np.fromfile('night-2.pcm','<i2').reshape(-1,2).astype(float)/32768
n=int(R*43.6);a=a[:n].copy();t=np.arange(n)/R
# 高音收圆一点
from scipy.signal import butter,sosfilt
lo=sosfilt(butter(2,7200,'low',fs=R,output='sos'),a,axis=0);a=lo*.95
CUT=[0,2,3.5,6,7.5,8.5,10,11.5,12.5,14,15,16,17,18,19,20]
sub=np.zeros(n);rng=np.random.default_rng(3);wh=np.zeros((n,2));dk=np.ones(n)
def hit(T,g,d=.62,f0=118,f1=41):
    i=int(T*R);m=min(int(d*2.6*R),n-i)
    if m<=0:return
    q=np.arange(m)/R;f=f1+(f0-f1)*np.exp(-q/.034);sub[i:i+m]+=g*np.sin(2*np.pi*np.cumsum(f)/R)*np.exp(-q/d)*np.minimum(1,q/.003)
    dk[i:i+m]*=1-.42*g*np.exp(-q/.16)
for c in CUT:hit(c*BAR,.95 if c in(0,2,3.5,8.5,20) else .7)
for b in range(int(20*4)):
    if b%4 in(0,2) and b/4 not in CUT:hit(b*B,.36,.3)
for c in CUT[1:]:
    e=int(c*BAR*R);m=int(.5*R);s=max(0,e-m);k=np.linspace(0,1,e-s);nz=rng.normal(size=(e-s,2));z=sosfilt(butter(1,[300,2200],'band',fs=R,output='sos'),nz,axis=0);wh[s:e]+=z*(k**2.6*.085)[:,None]
mix=a*.86*dk[:,None]+sub[:,None]*.5+wh
fo=np.clip((43.4-t)/2.2,0,1)**1.4;mix*=fo[:,None];mix=np.tanh(mix*1.25)/1.12;mix*=.89/np.abs(mix).max()
(mix*32767).astype('<i2').tofile('mix.pcm');print('峰值',np.abs(mix).max(),'长',n/R)
