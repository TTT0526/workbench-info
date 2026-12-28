# Follow the circle: the groove is assembled from the objects themselves. Real samples only (VSCO-2 CE + sonic-pi + freesound, all CC0). 120 bpm.
import sys,types,glob,subprocess,re,numpy as np,soundfile as sf
c=types.ModuleType('cutmap');c.M=lambda t:t;c.DUR=24.0;sys.modules['cutmap']=c
src=open('../v3/audio2.py').read();exec(src[:src.index('fx=new();mu=new();am=new()')])
bank('pno','Keys/Upright Nr1/*','_mf',off=12);bank('xyl','Percussion/Xylo/*',off=24)
SP=glob.glob('/usr/share/**/perc_door.flac',recursive=True)[0].rsplit('/',1)[0]
_s={}
def sp(k):
    if k not in _s:x,s=sf.read(f'{SP}/{k}.flac',always_2d=True);x=x.mean(1);x=resample_poly(x,160,147) if s==44100 else x;_s[k]=x/np.abs(x).max()
    return _s[k]
B=.5;fx=new();mu=new();dr=new()
def d(k,b,g,pan=0,semi=0,z=None):x=shift(sp(k),semi);x=x[:int(z*SR)] if z else x;put(dr,b*B,fade(x,0,.02),g,pan)
def F(i,b,g,a=0,z=None,semi=0,pan=0,fi=.004,fo=.05,hp=70,lp=None):put(fx,b*B,rec(i,a,z,semi,hp,lp,fi,fo),g,pan)
def N(ins,m,b,L,g,pan=0,r=.08,a=0):note(mu,ins,m,b*B,L*B,g,pan,a,r)
kick=lambda b,g=-6:d('bd_haus',b,g);snr=lambda b,g=-11:(d('drum_snare_soft',b,g-2),d('perc_snap',b,g-1,.15));hat=lambda b,g=-24,p=.3:d('drum_cymbal_closed',b,g,p,2)
RIFF=[(0,40,.45),(.75,40,.2),(1.5,43,.3),(2,45,.4),(2.75,46,.2),(3,47,.3),(3.5,43,.3)]
CH=[(64,67,71,74),(64,67,71,72),(60,64,67,69),(63,66,69,71)];ROOT=[0,-4,-7+12-12,-5]
def riff(b0,b1,g=-5,tr=0):
    for bar in range(int(b0//4),int(b1//4)+1):
        for o,m,L in RIFF:
            t=bar*4+o
            if b0<=t<b1:N('bpz',m+tr,t,L,g);N('cpz',m+12+tr,t,L,g-8,-.1)
def stab(b,ch,g=-9,L=.22,ins=('pno','apz')):
    for i,m in enumerate(ch):
        N(ins[0],m,b,L,g-3,-.25+.15*i,.06)
        if len(ins)>1:N(ins[1],m,b,L,g-7,.3)
def tick(b,g=-9,s=0):F(668355,b,g,semi=s,fo=.01,hp=300);F(547305,b,g-5,0,.09,s,fo=.03,hp=200)
wh=lambda b,g=-12,s=0,pan=0:F(719636 if int(b*2)%2 else 719637,b-.17,g,0,.3,s,pan,fo=.1,hp=120)
# 0-4 clock
for b in range(4):tick(b,-7)
for b in(.5,1.5,2.5):tick(b,-19,3)
for b in(0,2):kick(b,-12)
swell(mu,'vtr',71,0,4*B-.1,-28,-13,.3);swell(mu,'btr',40,1.0,4*B-1.1,-22,-14)
F(14262,3,-13,0,.49,fo=.02,hp=400);wh(4,-9)
# 4-7 coffee (spoon is heard before the cut)
F(541606,3.75,-13,.1,1.75,fo=.15,hp=500);riff(4,7)
for b in(4,5,5.75,6):kick(b)
for b in(5,):snr(b)
for b in np.arange(4,7,.5):hat(b+.0,-25)
F(455009,4,-13,.0,.12,hp=400)
wh(7,-8,-3)
# 7-10 pan
F(780969,6.8,-16,1.6,3.3,fi=.1,fo=.1,hp=300);F(336613,7.75,-9,.98,1.3,hp=150);F(872227,8,-7,.08,.4,-3);kick(8,-3);riff(7,10)
for b in(7,9.5):kick(b)
for b in(7.02,9):snr(b)
for b in np.arange(7,10,.5):hat(b+.25,-26,-.3);hat(b,-24)
for b,c_ in((8,CH[0]),(8.75,CH[0]),(9.5,CH[1])):stab(b,c_)
wh(10,-9)
# 10-13 wheel
F(14832,9.7,-10,.35,2.2,2,-.2,.15,.25,90);riff(10,13)
for b in(10,11,12,12.5):kick(b)
for b in(11,12.75):snr(b)
for b in np.arange(10,13,.25):hat(b,-24-3*(b%.5>0))
for b in(10,11.5,12):stab(b,CH[2])
wh(13,-6,-2,.3);wh(12.9,-11,4,-.3)
# 13-16 red, amber, green: groove strips down to three hits
for i,(b,m) in enumerate(((13,64),(14,67),(15,71))):
    kick(b,-5);d('elec_tick',b,-14);F(238290,b,-9,.015,.2,hp=200);N('xyl',m+12,b,.6,-12,0,.2);N('pno',m,b,.8,-7,0,.15);N('pno',m-12,b,.8,-9,0,.15);N('bpz',(40,43,47)[i],b,.8,-4)
    if i:wh(b,-13)
for b in(13.5,14.5):hat(b,-24)
perc(mu,'susCymb1-cresc-Short*',15*B-.35,-17,r=.05,d=.84);wh(16,-6,-5)
# 16-18 nothing but the needle
F(434822,16.1,-25,2,3.0,fi=.2,fo=.1,hp=300);F(337736,17.72,-10,.98,1.25,fo=.1,hp=60)
# 18-26 drop: half-beat cuts, each object plays its own accent
for b in range(18,26):kick(b,-4);hat(b+.5,-19,.2)
for b in(19,21,23,25):snr(b,-7)
for b in np.arange(18,26,.25):hat(b,-26,-.3)
perc(mu,'cymbal-crash1*',18*B,-17,r=.5,d=1.6)
riff(18,26,-3)
for b,c_ in((18,0),(18.75,0),(19.5,0),(20.25,0),(21,1),(21.5,1),(22,2),(22.75,2),(23.5,2),(24.25,3),(25,3),(25.5,3)):stab(b,CH[c_],-6)
AC=[(59287,-14,.0,.2,0),(344659,-10,.68,.95,0),(238290,-10,.01,.15,-5),(774640 if 0 else 668355,-8,0,None,-7),(570336,-13,.1,.35,3),(249750,-9,.02,.25,0),(718593,-13,.1,.35,2),(14832,-13,1.0,1.3,3),(209462,-10,2.2,2.5,5),(719637,-12,.02,.2,3),(541606,-12,.45,.7,0),(14262,-15,.0,.22,0),(780969,-15,.4,.65,0),(256481,-12,.55,.85,0),(507453,-9,.1,.3,0)]
for i,(k,g,a,z,s) in enumerate(AC):F(k,18+i*.5,g,a,z,s,(-.35,.35)[i%2],fo=.05,hp=150)
for b in np.arange(22,25.5,.25):F(238290,b,-15,.015,.12,(0,5)[int(b*4)%2],(-.5,.5)[int(b*4)%2],hp=300)
for i,m in enumerate((64,67,69,71,74,76,79,83)):N('xyl',m,36+i*.25,.4,-14,-.4+.1*i,.2);F(668355,36+i*.25,-13,semi=i,fo=.01,hp=300)
# 26-30 pizza: a bite per half beat, scale climbs
SC=[64,67,69,71,74,76,79,83]
for i in range(8):
    b=26+i*.5;F((718593,570336)[i%2],b,-10,(.18,.12)[i%2],(.5,.4)[i%2],(0,2,-2,3,1,4,-1,5)[i],(-.2,.2)[i%2],hp=120);N('xyl',SC[i]+12,b,.35,-13,.2,.1);N('vpz',SC[i],b,.35,-7,-.2);N('cpz',(40,40,45,45,43,43,47,47)[i],b,.35,-6)
for b in(26,27,28,29):kick(b,-6)
for b in(27,29,29.5,29.75):snr(b,-11)
perc(mu,'susCymb1-cresc-Median*',28.2*B,-18,r=.05,d=.89)
# 30-34 grid: each pull-back adds a layer
for j,b in enumerate((30,31,32)):
    perc(mu,'cymbal-crash1*',b*B,-19+j,r=.5,d=1.2);kick(b,-3);wh(b,-10,-j*2)
    for m in CH[(0,1,2)[j]]:N('vsus',m+12*(j>0),b,.95,-13+2*j,(-.3,.3)[m%2],.15,.02);N('asus',m,b,.95,-13+j,.1,.15,.02)
    stab(b,CH[(0,1,2)[j]],-5,.6)
for m in(71,75,78,83):N('vsus',m,33,.95,-10,(-.3,.3)[m%2],.1,.02)
stab(33,CH[3],-4,.5);riff(30,34,-3)
for b in(30.5,31.5,32.5,33,33.5):kick(b,-6)
for b in(31,33,33.5,33.75):snr(b,-8)
for b in np.arange(30,34,.25):hat(b,-23,.3*(-1)**int(b*4))
wh(34,-5,-4)
# 34-38 rain: half time, breathing space
F(832060,33.4,-22,3,5.6,fi=.3,fo=.35,hp=250);F(256481,33.9,-7,.55,1.0,hp=100)
for b,ch in((34,CH[0]),(36,CH[1])):
    for i,m in enumerate(ch):N('harp',m,b+i*.25,1.6,-6,-.3+.2*i,.4);N('harp',m+12,b+1+i*.25,1,-10,.3-.2*i,.4);N('asus',m,b,1.95,-19,.0,.3,.2)
    N('bpz',(40,36)[b==36],b,1.4,-4);kick(b,-6);snr(b+1,-13)
for b in np.arange(34,38,.5):hat(b,-29)
wh(38,-8,2)
# 38-41 washer
F(384119,37.7,-15,1,2.7,3,fi=.12,fo=.15,hp=90);riff(38,41,-4)
for b in np.arange(38,41,.5):kick(b,-7-(b%1>0)*3)
for b in(39,40.5,40.75):snr(b,-10)
for b in np.arange(38,41,.25):hat(b,-24)
for b in(38,38.75,39.5,40.25):stab(b,CH[2],-8)
wh(41,-9,-2)
# 41-44 drain: everything goes down the hole
F(80932,40.9,-8,1.6,3.25,0,fo=.12,hp=60)
for i,m in enumerate((83,79,76,74,71,67,64,62,59,55,52,47)):N('vpz' if m>60 else 'cpz',m,41+i*.25*(1-.0*i),.3,-8-.2*i,.4*np.cos(i*1.1),.1)
kick(41,-5);kick(42,-7);kick(43,-9);swell(mu,'btr',40,41*B,3*B-.12,-12,-20)
# 44-48 dark; four ticks; the light goes on; loop
for b in(44,45,46,47):tick(b,-10+(b-44))
kick(46,-16);F(238290,46.98,-7,.015,.2,hp=150);swell(mu,'vtr',71,45.5*B,2.5*B,-40,-27,.3)
def ir(d_,k,lp,sd,pre):
    r=np.random.default_rng(sd);t=np.arange(int(d_*SR))/SR;x=r.normal(size=(len(t),2))*np.exp(-t*k)[:,None];x=flt(flt(x,lp,'low'),260,'high');x=np.pad(x,((int(pre*SR),0),(0,0)));return x/np.sqrt((x**2).sum(0))
wet=lambda b,h,g:b+db(g)*np.stack([fftconvolve(b[:,c],h[:,c])[:len(b)] for c in(0,1)],1)
h=ir(1.1,6,7000,1,.012);fold=lambda m:m[:n]+np.pad(m[n:n+SR]*np.linspace(1,0,SR)[:,None],((0,n-SR),(0,0)))
gate=np.ones(n+SR*6);tt=np.arange(len(gate))/SR
for a,z in((15.97*B,17.72*B),(43.9*B,44*B)):gate*=np.interp(tt,[a-.03,a+.03,z-.01,z],[1,.0,.0,1])   # hard silence, no reverb wash
MU=fold(wet(mu,h,-13)*gate[:,None]);DR=fold(wet(dr,h,-20)*gate[:,None]);FX=fold(wet(fx,h,-18))
k=np.abs(DR).max(1);w_=int(.03*SR);k=np.convolve(k,np.ones(w_)/w_,'same');MU*=db(-3.5*np.clip(k/.18,0,1))[:,None]
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-7)
print('beat mu dr fx');print(' | '.join(f'{b}: {rms(MU[int(b*B*SR):int((b+1)*B*SR)]):.0f} {rms(DR[int(b*B*SR):int((b+1)*B*SR)]):.0f} {rms(FX[int(b*B*SR):int((b+1)*B*SR)]):.0f}' for b in range(48)))
sf.write('m.wav',(MU*db(3)+DR*db(-3)+FX*db(6)).astype('f4'),SR,subtype='FLOAT')
subprocess.run('ffmpeg -v error -y -i m.wav -af "highpass=f=30,acompressor=threshold=-16dB:ratio=2:attack=12:release=120" m2.wav',shell=True,check=True)
x,_=sf.read('m2.wav');I=float(re.findall(r'I:\s+(-[\d.]+)',subprocess.run('ffmpeg -i m2.wav -af ebur128 -f null - 2>&1',shell=True,capture_output=True,text=True).stdout)[-1])
sf.write('m3.wav',(x*db(-14-I)).astype('f4'),SR,subtype='FLOAT')
subprocess.run('ffmpeg -v error -y -i m3.wav -af "aresample=192000,alimiter=limit=0.8:attack=2:release=50:level=false,aresample=48000" -c:a pcm_s16le music.wav',shell=True,check=True)
print(subprocess.run('ffmpeg -i music.wav -af ebur128=peak=true -f null - 2>&1 | tail -13 | grep -E "I:|LRA:|Peak:"',shell=True,capture_output=True,text=True).stdout)
if 'chk' in sys.argv:
    for i in('pno','xyl'):
        r=[]
        for m in sorted(BANK[i])[::2]:
            x=load(BANK[i][m][0])[1200:1200+16384];H=np.abs(np.fft.rfft(x*np.hanning(len(x)),131072));f=np.fft.rfftfreq(131072,1/48000);p=f[60:][H[60:].argmax()];r.append(f'{m}:{69+12*np.log2(p/440):.1f}')
        print(i,r)
