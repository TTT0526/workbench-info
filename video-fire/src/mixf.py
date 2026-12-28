import subprocess,numpy as np,soundfile as sf,scipy.signal as ss,os,sys
from scipy.ndimage import maximum_filter1d as mf,uniform_filter1d as uf
SR=48000;B=.48;I=8*B;TOT=(8+39.2)*B;N=int(TOT*SR);FX='../../snd/fire/';V7='../../v7/sfx/'
def rd(p,ch=2):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac',str(ch),'-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float).reshape(-1,ch)
p='mu/410.mp3' if os.path.exists('mu/410.mp3') else '../../v7/mus/t/410.mp3'
m=rd(p);m/=abs(m).max()
# exact drop: steepest low-band rise near 15.36
lo=ss.sosfiltfilt(ss.butter(3,[35,200],'bp',fs=SR,output='sos'),m.mean(1));e=uf(lo**2,int(.006*SR));a,b=int(15.2*SR),int(15.5*SR);k=a+np.argmax(e[a:b]>.12*e[a:b].max());print('drop in track',k/SR)
m=m[k-int(I*SR):][:N];t=np.arange(len(m))/SR;bt=(t-I)/B
g=np.interp(bt,[-8,-7,-1,-.5,-.49,-.01,0,40],[2.0,3.2,4.2,4.6,.0,.0,1,1])           # lift the quiet intro, half a beat of nothing, then the drop
X=np.zeros((N+SR*6,2));V=np.zeros_like(X)
def s(n,semi=0,le=None,rev=0,d=FX,lead=.25):
    a=rd(d+n+'.mp3',1)[:,0];a/=abs(a).max();i=int(np.argmax(abs(a)>lead));a=a[max(0,i-48):];r=2**(semi/12);a=np.interp(np.arange(0,len(a)-1,r),np.arange(len(a)),a);a=a[:int(le*SR)] if le else a;q=min(len(a)//3,6000);a[-q:]*=np.linspace(1,0,q);return a[::-1] if rev else a
def put(a,b,g,rv=.1,pan=0,end=0):
    i=int((I+b*B)*SR)-(len(a) if end else 0);a=a[max(0,-i):];i=max(i,0);q=np.stack([a*(1-max(pan,0)),a*(1+min(pan,0))],1)*g;q=q[:len(X)-i];X[i:i+len(q)]+=q;V[i:i+len(q)]+=q*rv
fb=s('267887_5025429',-2);fb2=s('683179_2578040',-3);bu=s('539972_12029332',-4);wh=s('733890_6703998',-4);sw=s('877976_19512113',-3);ig=s('637533_612689',-2);boom=s('826215_13332713',0,3.0);sub=s('802075',-3,2.5,0,V7);body=s('348242',-5,.5,0,V7);cr=rd(FX+'848457_14122564.mp3',1)[:,0];cr/=np.percentile(abs(cr),99.7)
def crack(b0,b1,g):n=int((b1-b0)*B*SR);q=cr[int(2*SR):int(2*SR)+n].copy();f=int(.04*SR);q[:f]*=np.linspace(0,1,f);q[-f:]*=np.linspace(1,0,f);put(q,b0,g,.1)
crack(-8,-.5,.32);put(ig,-8,.5,.3);put(wh,-6,.35,.3,-.3);put(fb,-4,.45,.3,.3);put(wh,-2,.40,.3)
put(s('826215_13332713',0,1.4,1),-.5,.55,.2,0,1);put(s('267887_5025429',-6,None,1),-.5,.5,.2,0,1)
def slam(b,g=1,w=fb,pan=0):put(body,b,.50*g,.12);put(sub,b,.42*g,.08);put(bu,b,.42*g,.18);put(w,b,.40*g,.15,pan)
slam(0,1.25);put(boom,0,.45,.2)
for b,gg,w,pn in((4,.9,fb2,-.3),(7,.85,fb,.3),(11,.9,fb2,0),(13,.85,fb,-.2),(16,1.1,fb,0),(20,1.25,fb2,-.5),(21,1.1,fb,0),(22,1.15,fb2,.5),(27,1.1,fb,0),(29,.85,fb2,.3),(33,1.3,fb,0),(35,.95,fb2,-.3),(38,1.35,bu,0)):slam(b,gg,w,pn)
put(boom,16,.35,.2);put(boom,33,.5,.2);put(boom,38,.55,.4)
# effects-only groove: beats 20-27, no music at all
tk=s('855652',0,.16,0,'../sfx/') if os.path.exists('../sfx/855652.mp3') else s('348242',7,.12,0,V7)
bd=s('348242',-7,.45,0,V7);bm=s('348242',-1,.25,0,V7);sb=s('802075',-1,.8,0,V7)
for b in(20,21,22):
    put(sw,b+.5,.55,.08,.5);put(bm,b+.5,.40,.08,-.3);put(tk,b+.75,.34,.12,.3);put(s('733890_6703998',2,.22,1),b+1,.35,.05,0,1)
for j,(k,g) in enumerate(((0,1),(2,.7),(1,.8),(2,.75),(0,.95),(1,.8),(2,.75),(1,.9),(0,1.2))):
    b=23+j*.25;pn=((j%3)-1)*.55;put(sw,b,.42*g,.05,pn)
    if k==0:put(bd,b,.75*g,.1);put(sb,b,.5*g,.05);put(bu,b,.45*g,.12,pn)
    if k==1:put(bm,b,.70*g,.12,pn);put(tk,b,.35*g,.15,pn)
    if k==2:put(tk,b,.50*g,.15,pn)
put(boom,25,.45,.25);put(bd,25.5,.6,.15);put(bm,25.75,.6,.15,.3);put(bd,26,1.0,.25);put(sb,26,.6,.1)
put(s('826215_13332713',0,.9,1),27,.6,.2,0,1)
for b in(-8,-6,-4,-2):put(bd,b,.45,.3);put(sb,b,.35,.15)
for b in(1.2,2.2,5.6,8.4,12,14,17.3,18.2,28,30,34-.7,36.2,37):put(wh,b,.28,.12,.35*(-1)**int(b*10))
for b in(3,10,19,26,34):crack(b,b+1,.42);put(s('267887_5025429',-5,.40,1),b+1,.42,.1,0,1)     # time stop: only the fire, then it sucks back into the hit
crack(30.75,33,.55);put(s('826215_13332713',0,1.0,1),33,.5,.15,0,1)
h=np.ones(len(m))
for b,w in((0,.35),(4,.3),(7,.25),(16,.35),(27,.3),(33,.4),(38,.2)):q=t-(I+b*B);h*=1-w*np.where((q>=0)&(q<.4),np.exp(-np.maximum(q,0)/.09),0)
# real silence in the gaps, final cut
for b0,b1 in((-9,-4),(19.98,26.99),(30.75,32.98)):h*=np.where((bt>b0)&(bt<b1),.0,1)
h=uf(h*np.where(bt>38.35,np.clip(1-(bt-38.35)/.3,0,1),1),96)
# small speakers: add harmonics of the 808 so the bass is audible on a phone
L=ss.sosfilt(ss.butter(4,[35,160],'bp',fs=SR,output='sos'),m,axis=0);har=ss.sosfilt(ss.butter(2,[180,1400],'bp',fs=SR,output='sos'),np.tanh(L*5),axis=0)
rng=np.random.default_rng(1);n=int(1.2*SR);ir=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR/.28)[:,None];ir=ss.sosfilt(ss.butter(2,[200,5000],'bp',fs=SR,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0));rv=np.stack([ss.fftconvolve(V[:,c],ir[:,c])[:len(V)] for c in(0,1)],1)
x=np.zeros((N,2));x[:len(m)]=(m+.22*har)*(g*h)[:,None]*.80
fxb=(np.arange(N)/SR-I)/B;gt=np.ones(N);HT=[20,20.5,20.75,21,21.5,21.75,22,22.5,22.75]+[23+.25*j for j in range(9)]+[25.5,25.75,26]
for a_,b_ in zip(HT,HT[1:]):q=(fxb>=a_)&(fxb<b_);u=(fxb[q]-a_)/(b_-a_);gt[q]=np.where(u<.35,1,np.maximum(.10,1-(u-.35)/.45))
q=(fxb>=26)&(fxb<26.86);gt[q]=np.interp(fxb[q],[26,26.2,26.45,26.86],[1,.7,.30,.45]);gt[(fxb>=26.86)&(fxb<26.995)]=.02
gt=np.minimum(uf(gt,48),1);wt=np.where((fxb>=20)&(fxb<26.2),1.35,1.0);x+=(X+rv)[:N]*(.62*gt*wt)[:,None];dk=np.ones(N)
for b_ in(4,16,33,38):dk[(fxb>=b_-.17)&(fxb<b_-.004)]=.06
x*=uf(dk,96)[:,None];f=np.clip((TOT-.02-np.arange(N)/SR)/.35,0,1);x*=f[:,None];G=.9
for _ in range(7):
    y=np.tanh(x*G*.85)/.85;y*=uf(np.minimum(1,.84/np.maximum(mf(abs(y).max(1),301),1e-9)),151)[:,None];sf.write('fire.wav',y,SR,subtype='PCM_24')
    l=float([k for k in subprocess.run('ffmpeg -v info -i fire.wav -af ebur128 -f null -',shell=True,capture_output=True,text=True).stderr.split('\n') if 'I:' in k][-1].split()[1]);G*=10**((-11.5-l)/20)
np.save('X.npy',X[:N].astype(np.float32));print('LUFS',l,'peak',abs(y).max());db=lambda a,b:round(20*np.log10(np.sqrt((y[int((I+a*B)*SR):int((I+b*B)*SR)]**2).mean())+1e-9),1)
print({k:db(*k) for k in((-8,-4),(-4,-.6),(-.45,-.05),(0,1),(2,3),(3.1,3.7),(4,5),(10.1,10.7),(16,17),(19.1,19.7),(20,23),(23,25.2),(25.2,26),(26.1,26.7),(27,28),(31,32.6),(33,34),(35,37.9),(38,38.4),(38.9,39.15))})
