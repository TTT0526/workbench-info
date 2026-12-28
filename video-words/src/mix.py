import subprocess,numpy as np,soundfile as sf,scipy.signal as ss
from scipy.ndimage import maximum_filter1d as mf,uniform_filter1d as uf
SR=48000;B=.5;TOT=24.5;N=int(TOT*SR)
def rd(p,ch):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac',str(ch),'-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float).reshape(-1,ch)
m=rd('201.mp3',2);m/=abs(m).max()
# exact drop near 40.085
l=ss.sosfiltfilt(ss.butter(3,[35,150],'bp',fs=SR,output='sos'),m[int(39.8*SR):int(40.4*SR)].mean(1));e=uf(l**2,240);D=39.8+int(np.argmax(e>.15*e.max()))/SR;print('drop',D)
M=np.zeros((N,2))
def song(b0,b1,src,g=1,fi=.004,fo=.006):
    i,j=int(b0*B*SR),int(b1*B*SR);q=m[int(src*SR):int(src*SR)+j-i].copy();t=np.arange(len(q))/SR;q*=(np.clip(t/fi,0,1)*np.clip((len(q)/SR-t)/fo,0,1))[:,None];M[i:i+len(q)]+=q*g
song(4,14,D-6.0,1.7,.3);song(16,28,D,1.0);song(36,44,D+16,1.0)
X=np.zeros((N+SR*8,2));V=np.zeros_like(X);C={}
def s(n,semi=0,a=0,le=None,rev=0,lead=.3):
    if n not in C:C[n]=rd(f'fx/{n}.mp3',1)[:,0]
    q=C[n][int(a*SR):];q=q/abs(q[:int((le or 9)*SR)]).max();i=int(np.argmax(abs(q)>lead));q=q[max(0,i-60):];r=2**(semi/12);q=np.interp(np.arange(0,len(q)-1,r),np.arange(len(q)),q)
    if le:q=q[:int(le*SR)]
    k=min(len(q)//3,4000);q=q.copy();q[-k:]*=np.linspace(1,0,k);return q[::-1] if rev else q
def put(q,b,g,rv=.08,pan=0,end=0):
    i=int(b*B*SR)-(len(q) if end else 0);q=q[max(0,-i):];i=max(i,0);z=np.stack([q*(1-max(pan,0)),q*(1+min(pan,0))],1)*g;X[i:i+len(z)]+=z;V[i:i+len(z)]+=z*rv
WH,SW,BM,SB='733890_6703998','877976_19512113','826215_13332713','802075'
def slam(b,g=1):put(s('348242',-4,0,.4),b,.8*g,.1);put(s(SB,-2,0,.9),b,.55*g,.06);put(s('614063',-3,0,1.0),b,.45*g,.15)
# 0-4 HEAVY / CRACK : effects only
put(s('330248',-5,.2,.45),0,1.0,.25);put(s('792463',-9,.27,.35),.1,.6,.25);put(s('708182',-5,0,.3),.52,1.0,.15);put(s(WH,-5),1,.7,.1,0,1);slam(1,1.25);put(s('531862',0,0,1.3),1,.6,.2)
for b,g,p in((1.12,.5,-.4),(1.35,.4,.4),(1.62,.35,.1)):put(s('665085',0,.1,.22),b,g,.1,p)
put(s('719973',-3),2,1.0,.15);put(s('348242',2,0,.2),2,.6);put(s('665085',-2,.4),2.5,.6,.1,.3);put(s('682877',0,1.1,.4),2.72,.6,.1,-.3)
put(s('848312',-2,.38,1.6),3,.95,.15);put(s('719973',-6),3,.7,.1);put(s('348242',-3,0,.4),3,.7)
for k,(b,p) in enumerate(((3.45,-.4),(3.6,.3),(3.78,0))):put(s('540451',k*2-3,.15*k,.3),b,.28,.1,p)
# 4-6 BOUNCE
for i in range(6):
    b=4+.25*i;p=(i-2.5)*.22;put(s('665082',i*2),b,.75,.06,p);put(s('717769',i*2-2,0,.2),b,.38,.05,p);put(s('665082',i*2+3),b+.6,.30,.05,p) if b+.6<5.7 else 0
put(s(WH,3),5.98,.4,.1,0,1)
# 6-8 STRETCH
for b,k in((6.25,-3),(6.75,0),(7.2,3)):put(s('792463',k,.27,.24),b,.55,.08);put(s('330248',k+2,.4,.22),b,.35,.08)
put(s('708182',0,0,.5),7.74,.9,.1);slam(7.88,.7)
for k in range(4):put(s('827463',-2+k),8+.5*k,.65,.08);put(s('348242',4,0,.12),8+.5*k,.35)
# 10-14 SQUEEZE / FASTER
put(s(WH,1),10,.45,.1);[put(s('348242',-2+2*k,0,.3),b,.55,.08) or put(s('792463',-5+3*k,.27,.2),b,.4) for k,b in enumerate((10.75,11.25))];put(s('406197',-2,0,.6),11.97,.8,.12)
for k,b in enumerate((12,12.5,13,13.25,13.5,13.65,13.78,13.89)):put(s(SW,-4+k*1.3),b,.30+.05*k,.05,.5*(-1)**k)
put(s(BM,2,0,.95,1),14,.6,.1,0,1)
# 14-16 WAIT
for b in(14.5,15,15.5):put(s('509714',0),b,.55,.12)
put(s(BM,0,0,.22,1),16,.35,0,0,1)
# 16-28 with music
slam(16,1.2);put(s(BM,0,0,2.4),16,.45,.15)
for i in range(4):put(s(WH,-2-2*i,0,.4),17+.18*i,.38,.08,(i-1.5)*.3)
slam(18,.8)
for k in range(1,7):put(s('665082',-2+k),18+.25*k,.65,.04);put(s('348242',k,0,.12),18+.25*k,.30)
put(s('770035',0,.36,.6),21,.55,.12);put(s('326868',2,0,.6),21,.45,.15);put(s(WH,-3),21.98,.45,.1,0,1)
for k in range(6):put(s('717769',5,0,.15),22+.25*k,.42*.68**k,.25,.5*(-1)**k);put(s('717769',7,0,.15),23+.25*k,.42*.68**k,.25,-.5*(-1)**k) if k<4 else 0
for b,p in((24,-.5),(24.67,.5),(25.33,-.5)):put(s('263595',-3,0,.7),b,.35,.1,p)
put(s('521854',0),26.5,.45);put(s('521854',2),27,.45);put(s('263895_4056007',3,0,.45,1),28,.6,.05,0,1);put(s(WH,-6),28,.6,.05,0,1)
# 28-36 no music
for k in range(7):put(s('827463',3-k),28.75+.166*k,.42,.25,(k-3)*.12)
for k in range(4):put(s('509714',-5 if k%2 else 0),30+.5*k,1.0,.12,-.4 if k%2==0 else .4);put(s('665082',0 if k%2 else 4),30+.5*k,.30,.05)
for b in(32,32.25,32.5,33,33.25,33.5):put(s('725660',0,.1,.16),b,1.1,.08);put(s('348242',1,0,.16),b,.5)
put(s('880543',-2,.45,.42),34,.55,.12);put(s(WH,-4),34.05,.3,.1)
for k in range(8):put(s('721342',-3+(k%2)*3,0,.12),34+.25*k,.16,.05,.8-.17*k)
put(s(BM,1,0,.3,1),35.96,.25,0,0,1)
# 36-44 music back
for b,g in((36,1.3),(37,1.0)):slam(b,g)
put(s(BM,0,0,2),36,.45,.15)
for k in range(4):put(s('521854',k*2-2),38+.5*k,.6,.05);put(s('348242',k*2,0,.2),38+.5*k,.55)
put(s('263595',-5),40,.4,.1,-.4);put(s('263595',-3),41,.4,.1,.4)
for j in range(12):put(s('717769',j%6*2,0,.09),42+.055*j,.36,.05,((j%3)-1)*.6)
put(s(BM,2,0,.4,1),44,.35,0,0,1)
# 44-48 BLINK AND IT'S GONE
slam(44,.7)
for b in(45,46,47):put(s('521854',-3),b-.04,.9,.12);put(s('665082',-4),b,.8,.05);put(s('348242',-6,0,.25),b,.5)
put(s('406197',-3,0,.8),48,1.0,.1);put(s('881762',0,0,.5),48,.3,.05);put(s(SB,-4,0,.8),48,.6)
bt=np.arange(N)/SR/B;h=np.ones(N)
for b,w in((16,.35),(18,.25),(21,.3),(36,.35),(37,.25),(38,.2)):q=(bt-b)*B;h*=1-w*np.where((q>=0)&(q<.4),np.exp(-np.maximum(q,0)/.09),0)
for b in(16,36):h[(bt>b-.1)&(bt<b)]*=.05;X[:N][(bt>b-.06)&(bt<b-.002)]*=.1
L=ss.sosfilt(ss.butter(4,[35,160],'bp',fs=SR,output='sos'),M,axis=0);har=ss.sosfilt(ss.butter(2,[180,1400],'bp',fs=SR,output='sos'),np.tanh(L*5),axis=0)
r=np.random.default_rng(1);n=SR;ir=r.normal(size=(n,2))*np.exp(-np.arange(n)/SR/.18)[:,None];ir=ss.sosfilt(ss.butter(2,[250,6000],'bp',fs=SR,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0));rv=np.stack([ss.fftconvolve(V[:,c],ir[:,c])[:len(V)] for c in(0,1)],1)
fxo=(X+rv)[:N];solo=np.where((bt<4)|((bt>=14)&(bt<16))|((bt>=28)&(bt<36))|(bt>=44),1.25,.80);x=(M+.18*har)*h[:,None]*.85+fxo*uf(solo,480)[:,None]*.8
x*=np.clip((TOT-.02-np.arange(N)/SR)/.12,0,1)[:,None];G=.8
for _ in range(7):
    y=np.tanh(x*G*.85)/.85;y*=uf(np.minimum(1,.84/np.maximum(mf(abs(y).max(1),301),1e-9)),151)[:,None];sf.write('mix.wav',y,SR,subtype='PCM_24')
    lu=float([k for k in subprocess.run('ffmpeg -v info -i mix.wav -af ebur128 -f null -',shell=True,capture_output=True,text=True).stderr.split('\n') if 'I:' in k][-1].split()[1]);G*=10**((-12.5-lu)/20)
print('LUFS',lu);db=lambda a,b:round(float(20*np.log10(np.sqrt((y[int(a*B*SR):int(b*B*SR)]**2).mean())+1e-9)),1)
print({f'{a}-{b}':db(a,b) for a,b in((0,1),(1,2),(2,3),(3,4),(4,6),(6,8),(8,10),(10,12),(12,14),(14,16),(16,18),(18,20),(20,24),(24,28),(28,30),(30,32),(32,34),(34,36),(36,38),(38,42),(42,44),(44,48),(48,49))})
z=abs(y).max(1);rm=lambda a:np.sqrt((a**2).mean());o=[]
for b in(1,2,3,4,4.25,4.5,7.88,8.5,14.5,15,16,18,21,30,30.5,31,32,32.25,32.5,33,36,37,38,45,46,47,48):k=int(b*B*SR);o.append((b,round(float(20*np.log10(rm(z[k:k+1900])/(rm(z[k-2000:k-150])+1e-4))),1)))
print('attack dB',o)
