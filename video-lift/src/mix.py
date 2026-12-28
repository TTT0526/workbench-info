import subprocess,numpy as np,soundfile as sf,scipy.signal as ss,glob
SR=48000;TOT=11.3;N=int(TOT*SR);X=np.zeros((N+SR*4,2))
def rd(p):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
def pitch(x,semi):r=2**(semi/12);return np.interp(np.arange(0,len(x)-1,r),np.arange(len(x)),x)
def put(x,t,g,pan=0):
    i=int(t*SR);x=x/(abs(x).max()+1e-9)*g;z=np.stack([x*(1-max(pan,0)),x*(1+min(pan,0))],1);X[i:i+len(z)]+=z[:len(X)-i]
def shout(x,d=3.):x=np.tanh(x/abs(x).max()*d);return ss.sosfilt(ss.butter(2,[180,6500],'bp',fs=SR,output='sos'),x)
v=lambda k:rd(f'vo/{k}.wav')
A='17';B='18'
put(shout(pitch(v('b3_'+B),1.5),2.2),.72,.55,.25)                 # whoa whoa whoa (lifted)
put(shout(pitch(v('a1_'+A),1.0),4.),1.92,.95,-.1)                # NO WAY!
put(pitch(v('a2_'+A),.5),4.22,.62,-.2)                           # wait wait hold still
put(shout(pitch(v('b1_'+B),1.5),1.6),5.30,.6,.25)                # why would you do that
put(pitch(v('a3_'+A),.5),6.30,.6,-.2)                            # don't move
put(shout(pitch(v('b4_'+B),2.),2.4),7.12,.6,.2)                  # hey hey put me down
put(shout(pitch(v('a4_'+A),1.0),3.5),8.15,.95,-.1)               # are you kidding me
put(pitch(v('a5_'+A),.5),10.34,.7,-.1)                           # he's lighter than my backpack
fx=lambda n:rd(glob.glob(f'../v11/fx/{n}*')[0] if glob.glob(f'../v11/fx/{n}*') else glob.glob(f'fx/{n}*')[0])
wh=fx('733890')
for t,g in((.30,.5),(6.98,.6)):put(pitch(wh,-3)[:int(.9*SR)],t,g)                   # lifts
for t,g in((2.12,.35),(8.28,.4)):put(fx('348242')[:int(.5*SR)],t,g)                 # feet land
for t in(1.9,8.1):                                                # red hit: sub boom
    n=int(.7*SR);q=np.arange(n)/SR;put(np.sin(2*np.pi*(52*q+30*(1-np.exp(-q*14))/14))*np.exp(-q*5),t,.9)
la=fx('678670');lb=fx('752711');lm=fx('482787')
put(la,2.25,.38,.4);put(lb,2.9,.3,-.4);put(lm[:int(2.2*SR)],8.55,.33,.3);put(la,8.9,.35,-.3);put(lb,9.6,.25,.4)
amb=fx('841542');amb=np.tile(amb,3)[:N];X[:N]+=np.stack([amb,amb],1)/abs(amb).max()*.05
X=X[:N];X[-int(.012*SR):]*=np.linspace(1,0,int(.012*SR))[:,None];X/=abs(X).max()/.97;sf.write('mix0.wav',X,SR)
subprocess.run('ffmpeg -v error -y -i mix0.wav -af loudnorm=I=-14:TP=-1.2:LRA=11 -ar 48000 mix.wav',shell=True)
print(subprocess.run('ffmpeg -v info -i mix.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2',shell=True,capture_output=True,text=True).stdout)
e=np.array([np.sqrt((X[int(t*SR):int((t+.1)*SR)]**2).mean()) for t in np.arange(0,TOT-.1,.1)]);print(''.join(' .:-=+*#%@'[min(9,int(x*30))] for x in e))
