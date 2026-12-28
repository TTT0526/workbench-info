# Jazz cut: "Upbeat Jazz" (Francisco Alvear, Mixkit 644) + recorded orchestral percussion (VSCO-2 CE, CC0) + few CC0 recordings
import subprocess,math,numpy as np,soundfile as sf,scipy.signal as ss
from scipy.ndimage import maximum_filter1d as mf,uniform_filter1d as uf
SR=48000;B=60/110;TOT=26.7;N=int(TOT*SR);P0=.045
def rd(p,ch):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac',str(ch),'-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float).reshape(-1,ch)
m=rd('644.mp3',2);m/=abs(m).max();M=np.zeros((N,2))
SW=[(6,12),(18,20),(38,40)]
def T(b):                                              # picture beat -> seconds, with the same swing as the picture
    if any(a<=b<z for a,z in SW):k=math.floor(b);u=b-k;b=k+(u*1.28 if u<.5 else .64+(u-.5)*.72)
    return b*B
def song(b0,b1,k,g=1,fi=.012,fo=.012,late=0):                 # song beat k lands on picture beat b0 ; 25 ms of lead keeps the attack whole
    i=int((b0*B-.025)*SR);j=int((b1*B-.02)*SR);a=int((P0+late+k*B-.025)*SR);q=m[a:a+j-i].copy();t=np.arange(len(q))/SR;q*=(np.clip(t/fi,0,1)*np.clip((len(q)/SR-t)/fo,0,1))[:,None]
    o=max(0,-i);M[max(i,0):j]+=q[o:]*g
# song beats: 4 bass enters, 20 & 28 band stabs, 36 band in, 68 next phrase
song(.44,2.6,19.44,1.0,.01,.55,.045)                        # the stab IS the impact of HEAVY (beat 1)
song(4,14,24,1.5,.05,.05,.015);song(16,28,36,late=.012);song(34,35.75,10,1.9,.03,.06);song(36,44,68,late=.03);song(47.44,48.95,19.44,1.15,.01,.25,.045)
X=np.zeros((N+SR*10,2));V=np.zeros_like(X);C={};VS='../snd/VSCO-2-CE-master/Percussion/'
def s(n,semi=0,a=0,le=None,rev=0,lead=.3,fd=.25):
    if n not in C:C[n]=rd((__import__('glob').glob(VS+n+'*.wav')+__import__('glob').glob(VS+'Timpani/'+n+'*.wav'))[0] if n[0].isalpha() else f'fx/{n}.mp3',1)[:,0]
    q=C[n][int(a*SR):];q=q/abs(q[:int((le or 9)*SR)]).max();i=int(np.argmax(abs(q)>lead));q=q[max(0,i-60):];r=2**(semi/12);q=np.interp(np.arange(0,len(q)-1,r),np.arange(len(q)),q)
    if le:q=q[:int(le*SR)].copy();k=int(len(q)*fd);q[-k:]*=np.linspace(1,0,k)**1.5
    return q[::-1] if rev else q
def put(q,b,g,rv=.15,pan=0,end=0,dt=0):
    i=int((T(b)+dt)*SR)-(len(q) if end else 0);q=q[max(0,-i):];i=max(i,0);z=np.stack([q*(1-max(pan,0)),q*(1+min(pan,0))],1)*g;X[i:i+len(z)]+=z;V[i:i+len(z)]+=z*rv
BD=lambda v,r=1:f'BDrumNewhit_v{v}_rr{r}_Sum';SN=lambda v,r=1:f'Snare2-HitSN_v{v}_rr{r}_Sum';CL='Claves1_Hit_v3_rr1_Sum';LH='LogDrumHi_MedM_v3_rr1_Sum';LL='LogDrumLo_MedM_v3_rr1_Sum';TI='Timpani1_Hit_v3_rr1_Sum';CR='cymbal-crash1_ff_rr1';CM='cymbal-crash1_mf_rr1';BR='BrakeDrum1_Hammer_v3_Sum';QU='Quinto-HitN_v3_rr1_Sum';CO='Conga-HitN_v3_rr1_Sum'
def boom(b,g=1):put(s(BD(7),0,0,1.6),b,.95*g,.25);put(s('348242',-4,0,.3),b,.55*g,.1)
# HEAVY / CRACK / BOUNCE ...
put(s('bassdrum_rub1',0,0,.4) ,.02,.30,.3);boom(1,1.15);put(s(TI,-3,0,1.2),1,.45,.3)
put(s('719973',-3),2,.75,.25);put(s(SN(9)),2,.45,.3);put(s('665085',-2,.4),2.5,.4,.2,.3);put(s('665085',0,.1,.22),2.75,.35,.2,-.3)
put(s('848312',-3,.38,1.4),3,.60,.25);boom(3,.6);put(s(CM,0,0,1.6),3,.35,.3)
for i in range(6):put(s([CO,QU][i%2],i*1.5-2,0,.35),4+.25*i,.60,.2,(i-2.5)*.22)
for b,k in((6.25,-5),(6.75,-1),(7.2,4)):put(s('792463',k,.27,.24),b,.34,.15)
put(s('708182',0,0,.5),7.74,.7,.2)
for k in range(4):put(s(LH,k*2-2,0,.4),8+.5*k,.55,.2,.25*(-1)**k)
for k,b in enumerate((10.75,11.25)):put(s(BR,-6+3*k,0,.35),b,.33,.25);put(s(BD(3)),b,.4)
put(s(BR,-10,0,.8),11.97,.5,.3)
for k,b in enumerate((12,12.5,13,13.25,13.5,13.75)):put(s('877976_19512113',-5+k*1.3),b,.16+.03*k,.15,.5*(-1)**k)
put(s('susCymb1-hit_f_rr1',0,0,1.3,1),14,.5,.2,0,1)
for b in(14.5,15,15.5):put(s(CL,0,0,.35),b,.42,.45)
put(s('susCymb1-hit_f_rr1',0,0,.22,1),16,.3,.1,0,1)
# band in
boom(16,1.1);put(s(CR,0,0,2.6),16,.55,.25);put(s('gongHit_f',0,0,2.5),16,.30,.2)
for i in range(4):put(s([QU,CO][i%2],-2-3*i,0,.3),17+.18*i,.42,.2,(i-1.5)*.3)
boom(18,.7)
for k in range(1,7):put(s(LL,k*1.5-3,0,.35),18+.25*k,.42,.12,.2*(-1)**k)
put(s('770035',0,.36,.6),21,.42,.3);put(s(CM,2,0,1.4),21,.40,.3)
for k in range(5):put(s(QU,5,0,.2),22+.25*k,.42*.66**k,.4,.5*(-1)**k);put(s(QU,7,0,.2),23+.25*k,.42*.66**k,.4,-.5*(-1)**k) if k<4 else 0
put(s(LH,0,0,.3),26.5,.4);put(s(LH,3,0,.3),27,.4);put(s('susCymb1-hit_fff_rr1',0,0,.75,1),28,.75,.1,0,1)
# no music: only wood
for k in range(7):put(s('Triangle6-HitM_v2_rr1_Sum' if 0 else LH,7-2*k,0,.18),28.75+.166*k,.26*.93**k,.6,(k-3)*.14)
for k in range(4):put(s(CL if k%2==0 else LL,0 if k%2==0 else 2,0,.4),30+.5*k,.75,.4,-.4 if k%2==0 else .4)
for b in(32,32.25,32.5,33,33.25,33.5):put(s('725660',0,.1,.16),b,1.0,.2);put(s(BD(4),4,0,.25),b,.5,.1)
put(s('880543',-2,.45,.42),34,.38,.25)
put(s('susCymb1-hit_f_rr2',0,0,.3,1),36,.4,.1,0,1)
# band back
boom(36,1.1);put(s(CR,0,0,2.2),36,.55,.25);boom(37,.8);put(s(SN(9)),37,.35,.2)
for k in range(4):put(s(SN(9),k-2,0,.3),38+.5*k,.42,.2);put(s(BD(5)),38+.5*k,.40)
put(s(CM,0,0,1.4),40,.35,.25)
for j in range(12):put(s(LH,j%6*2-2,0,.12),42+.055*j,.28,.15,((j%3)-1)*.6)
put(s('susCymb1-hit_f_rr1',0,0,.35,1),44,.4,.1,0,1)
# BLINK AND IT'S GONE : four rim shots, then the band's stab on black
boom(44,.7)
for b in(45,46,47):put(s(CL,-2,0,.35),b,.55,.45);put(s(BD(5)),b,.6,.2)
boom(48,1.1);put(s(CR,0,0,.42),48,.3,.1)
bt=np.arange(N)/SR/B;h=np.ones(N)
for b,w in((16,.2),(36,.2),(21,.2)):q=(bt-b)*B;h*=1-w*np.where((q>=0)&(q<.4),np.exp(-np.maximum(q,0)/.09),0)
r=np.random.default_rng(1);n=int(1.6*SR);ir=r.normal(size=(n,2))*np.exp(-np.arange(n)/SR/.30)[:,None];ir=ss.sosfilt(ss.butter(2,[200,5000],'bp',fs=SR,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0));rv=np.stack([ss.fftconvolve(V[:,c],ir[:,c])[:len(V)] for c in(0,1)],1)
solo=np.where((bt<4)|((bt>=14)&(bt<16))|((bt>=28)&(bt<36))|(bt>=44),1.15,.62);x=M*h[:,None]*1.0+(X+rv)[:N]*uf(solo,480)[:,None]*.8
x*=np.clip((TOT-.02-np.arange(N)/SR)/.2,0,1)[:,None];G=.7
for _ in range(7):
    y=np.tanh(x*G*.6)/.6;y*=uf(np.minimum(1,.86/np.maximum(mf(abs(y).max(1),301),1e-9)),151)[:,None];sf.write('mix2.wav',y,SR,subtype='PCM_24')
    lu=float([k for k in subprocess.run('ffmpeg -v info -i mix2.wav -af ebur128 -f null -',shell=True,capture_output=True,text=True).stderr.split('\n') if 'I:' in k][-1].split()[1]);G*=10**((-14-lu)/20)
db=lambda a,b:int(20*np.log10(np.sqrt((y[int(a*B*SR):int(b*B*SR)]**2).mean())+1e-9));z=abs(y).max(1);rm=lambda a:np.sqrt((a**2).mean())
print('LUFS',lu,'level per beat',[db(b,b+1) for b in range(48)]);o=[]
for b in(1,2,3,4,8,8.5,14.5,15,16,18,21,30,30.5,32,32.25,33,36,37,45,46,47,48):k=int(T(b)*SR);o.append((b,int(20*np.log10(rm(z[k:k+2400])/(rm(z[k-2400:k-300])+1e-4)))))
print('attack',o)
