# Score v2: real recorded orchestra samples (VSCO-2 CE, CC0) + CC0 field recordings, spotted to picture.
import numpy as np,soundfile as sf,subprocess,glob,re,os,sys
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
from fractions import Fraction
from cutmap import M,DUR
SR=48000;n=int(DUR*SR);rng=np.random.default_rng(7);new=lambda:np.zeros((n+SR*6,2))
SND=os.environ.get('SND','/tmp/claude-0/s/567922471561/scratchpad/snd');VS=glob.glob(SND+'/VSCO*')[0]
flt=lambda x,f,k,o=2:sosfilt(butter(o,f,k,fs=SR,output='sos'),x,axis=0)
db=lambda g:10**(g/20)
def shift(x,semi):
    r=2**(semi/12);f=Fraction(1/r).limit_denominator(200);return resample_poly(x,f.numerator,f.denominator) if abs(semi)>.01 else x
def put(b,t,x,g=0,pan=0):
    i=int(max(0,t)*SR);x=x[:len(b)-i];a=(pan+1)*np.pi/4;b[i:i+len(x),0]+=x*db(g)*np.cos(a)*1.414;b[i:i+len(x),1]+=x*db(g)*np.sin(a)*1.414
def fade(x,a,r):
    x=x.copy();i,j=int(a*SR),int(r*SR);i=min(i,len(x));j=min(j,len(x))
    if i:x[:i]*=np.linspace(0,1,i)
    if j:x[-j:]*=np.cos(np.linspace(0,np.pi/2,j))
    return x
# ---------- sampler
PC=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11);_c={}
def load(p):
    if p not in _c:
        x,s=sf.read(p,always_2d=True);x=x.mean(1);x=resample_poly(x,160,147) if s==44100 else x
        k=np.nonzero(np.abs(x)>.06*np.abs(x).max())[0][0];x=x[max(0,k-int(.004*SR)):]
        _c[p]=x
    return _c[p]
BANK={}
def bank(name,pat,pick='',off=24):
    d={}
    for p in sorted(glob.glob(f'{VS}/{pat}')):
        m=re.search(r'_([A-G])(#?)(-?\d)(?=[_.])',os.path.basename(p))
        if m and re.search(pick,os.path.basename(p)):d.setdefault(12*int(m[3])+PC[m[1]]+(m[2]=='#')+off,[]).append(p)
    BANK[name]=d
bank('cpz','Strings/Cello Section/pizzT/*','_v1');bank('vpz','Strings/Violin Section/Pizz/*','_v1');bank('apz','Strings/Viola Section/pizz/*','_v1')
bank('bpz','Strings/Solo Contrabass/Pizz/*','_v1');bank('bsus','Strings/Solo Contrabass/SusNV/*','_v1');bank('btr','Strings/Solo Contrabass/Trem/*','_v1')
bank('ctr','Strings/Cello Section/trem/*','_v1');bank('vtr','Strings/Violin Section/Trem/*','_v1');bank('csp','Strings/Cello Section/spic/*','_v2');bank('asp','Strings/Viola Section/spic/*','_v2')
bank('vsus','Strings/Violin Section/susVib/*','_v1');bank('asus','Strings/Viola Section/susvib/*','_v1');bank('csus','Strings/Cello Section/susvib/*','_v1')
bank('bn','Woodwinds/Bassoon/stac/*','_v1');bank('bns','Woodwinds/Bassoon/vib/*','_v1|_v2');bank('cl','Woodwinds/Clarinet/stac/*','_v1');bank('fl','Woodwinds/Flute/susvib/*');bank('fls','Woodwinds/Flute/stac/*','_v1')
bank('harp','Strings/Harp/*',off=12);bank('glk','Percussion/Glock/*')
rr={}
def note(b,ins,m,t,d,g,pan=0,a=0,r=.12):
    B=BANK[ins];k=min(B,key=lambda q:(abs(q-m),q));L=B[k];rr[ins]=rr.get(ins,-1)+1;x=load(L[rr[ins]%len(L)])
    x=x[:int((d+r+.1)*SR*2**((m-k)/12))+200];x=shift(x,m-k);x=x[:int((d+r)*SR)]
    x=x/np.sqrt((x[:int(.4*SR)]**2).mean()+1e-9)*.1
    put(b,t,fade(x,a,r),g+rng.uniform(-.8,.8),pan)
def swell(b,ins,m,t,d,g0,g1,pan=0,cut=.03):
    c=new();note(c,ins,m,t,d-cut,0,pan,.05,cut);i,j=int(t*SR),int((t+d+.1)*SR);c[i:j]*=db(np.linspace(g0,g1,j-i))[:,None]**1;b+=c
def perc(b,pat,t,g,pan=0,semi=0,r=.3,d=4):
    x=shift(load(sorted(glob.glob(f'{VS}/Percussion/{pat}'))[0]),semi)[:int(d*SR)];put(b,t,fade(x/np.abs(x).max(),0,r),g,pan)
# ---------- field recordings
def rec(i,a=0,z=None,semi=0,hp=60,lp=None,fi=.008,fo=.08):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{SND}/fs/{i}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'f4').astype(float)
    x=x[int(a*SR):int(z*SR) if z else None];x=flt(x,hp,'high');x=flt(x,lp,'low') if lp else x;x=shift(x,semi);x=fade(x,fi,fo);return x/np.abs(x).max()
fx=new();mu=new();am=new()
# ambience: bedroom tone + crickets; crickets fall silent the moment the closet eyes appear, return with the rabbit
def bed(i,a,lp=None,hp=60):
    x=rec(i,a,a+DUR+1.0,hp=hp,lp=lp,fi=0,fo=0);k=int(SR*.8);y=x[:n].copy();y[:k]=y[:k]*np.sqrt(np.linspace(0,1,k))+x[n:n+k]*np.sqrt(np.linspace(1,0,k));return y/np.sqrt((y**2).mean())
g=np.interp(np.arange(n)/SR,[0,9.55,9.8,14.0,14.9,DUR],[1,1,.0,.0,1,1])
rt=bed(656629,8,hp=70,lp=5000);cr=bed(579572,3,hp=2500)
am[:n,0]=rt*db(-52)+cr*g*db(-53);am[:n,1]=np.roll(rt,SR*7)*db(-52)+cr*g*db(-49)
hb=rec(877805,0,.36,hp=35,lp=300,fo=.1);hb2=rec(877805,.28,.62,hp=35,lp=300,fo=.1)
def heart(t,g):put(fx,t,hb,g-3);put(fx,t+.24,hb2,g)
# ---------- 1. suspense: foot out / claw (0 - 4.1)
for t0,g_ in((.30,-15),(1.25,-14),(2.2,-13),(3.0,-12),(3.65,-11)):heart(t0,g_)
put(fx,M(.05),rec(446574,.1,.9),-24,.3);put(fx,M(1.7),rec(485318,.05,.75,-3),-20,.35);put(fx,M(2.6),rec(485318,.75,1.6,-4),-19,.25)
put(fx,M(3.4),rec(493505,.2,.7),-26,-.1);put(fx,M(3.95),rec(494797),-20)
Mn=[43,46,50,51]                                   # the theme in minor: G Bb D Eb, tiptoe pizzicato
for t0,m in zip((0,.82,1.64,2.46),Mn):note(mu,'cpz',m,t0,.7,-8,-.15);note(mu,'bpz',m-12,t0,.7,-9,.1)
for t0,m in((2.87,50),(3.28,51),(3.69,54)):note(mu,'cpz',m,t0,.4,-8,-.15)
c0=M(4.62)-.12
swell(mu,'vtr',74,.0,c0,-22,-9,-.35);swell(mu,'vtr',75,1.6,c0-1.6,-24,-9,.35);swell(mu,'btr',31,.0,c0,-14,-9)
# ---------- 2. twist 1: it only tucks him in (4.2 - 8.7): breath of silence, then bassoon + pizz comedy
put(fx,M(4.62),rec(320144),-7,.1);put(fx,M(4.75),rec(587036,1.1,2.4),-15,-.1)
b0=M(4.62)+.38;q=.273
for k,(m,ins) in enumerate(((43,'bn'),(None,0),(47,'bn'),(None,0),(50,'bn'),(55,'bn'))):
    if m:note(mu,'bn',m,b0+k*q,.2,-7,.15)
    note(mu,'cpz' if k%2==0 else 'apz',(43,55,38,55,43,59)[k],b0+k*q,.3,-10,-.25)
    if k%2:note(mu,'apz',(0,59,0,59,0,62)[k],b0+k*q,.3,-12,-.05)
for t0,s,ch in((M(6.50),0,(43,55,59)),(M(7.20),1.5,(38,57,60))):
    put(fx,t0,rec(872227,.08,.4,s-2,hp=50),-6);put(fx,t0,rec(493505,.4,.7),-22)
    for m in ch:note(mu,'cpz' if m<50 else 'apz',m,t0+.02,.4,-9,.1)
put(fx,M(7.5),rec(644490,.6,1.7),-19,.2)
put(fx,M(7.75),rec(449926,.8,2.5,-4,hp=70,lp=1800,fi=.25,fo=.45),-10)      # it purrs
for t0,m in((M(8.42),67),(M(8.42)+.14,71),(M(8.42)+.28,74)):note(mu,'harp',m,t0,.8,-9,.2)
note(mu,'cl',62,M(8.42),.15,-12,-.2);note(mu,'cl',67,M(8.42)+.28,.15,-11,-.2)
# ---------- 3. closet (8.75 - 14.0): NO music under the creak, then dread, then chase pulse
put(fx,M(9.55),rec(610875,.05,2.3,-3,hp=90,fi=.05,fo=.4),-10,.35);put(fx,M(9.9),rec(608653,1.2,2.6,-2,hp=120,fi=.1,fo=.3),-13,.45)
e1=M(10.82);z1=M(12.4);hit=M(14.98)
perc(mu,'BDrumNewhit_v3*',e1,-14,r=.6)
note(mu,'vtr',80,e1,z1-e1-.05,-10,.35,.02,.12);note(mu,'vtr',81,e1,z1-e1-.05,-10,-.35,.02,.12);note(mu,'bsus',29,e1-.35,z1-e1+.2,-5,0,.3,.15)
heart(e1+.45,-11)
put(fx,z1+.12,rec(719670,.7,1.55,-6,hp=60,lp=2600,fi=.05,fo=.25),-14,-.1)       # it growls
s=.1365;k=0;t0=z1+.12
while t0<hit-.16:
    u=(t0-z1)/(hit-z1);m=(31,31,34,31,37,31,36,34)[k%8]+(1 if u>.45 else 0)+(2 if u>.75 else 0)
    note(mu,'csp',m+12,t0,.1,-10+7*u+(2 if k%4==0 else 0),-.2)
    if u>.4:note(mu,'asp',m+24,t0,.1,-14+8*u,.25)
    if k%4==0:perc(mu,'Timpani/Timpani2_Hit_v1_rr1*',t0,-19+7*u,.1,d=.8)
    t0+=s;k+=1
swell(mu,'vtr',69,M(13.6),hit-M(13.6)-.1,-20,-8,-.3);swell(mu,'vtr',70,M(13.6),hit-M(13.6)-.1,-20,-8,.3)
put(fx,M(13.5),rec(644490,0,1.3,-4,fi=.1),-13,.5);put(fx,hit-.24,rec(496188,0,.5,-3),-9,.2)
put(fx,hit,rec(728541,.08,.6,-5,hp=40),-2);put(fx,hit,rec(584441,.35,1.2,-2),-11,.15);perc(mu,'BDrumNewhit_v5*',hit,-7,r=.8,d=1.2)
# ~1.4 s without music: only room air and one small floorboard
put(fx,hit+.62,rec(502505,.0,.6,-2),-21,.45)
# ---------- 4. twist 2: rabbit (14.0 - 18.92): same theme, now major, harp + glock + strings. 3/4, bar = 1.23 s, bar 5 lands on the child
q=.41;R=M(16.6)
mel=[(0,71,1),(1,74,1),(2,79,1),(3,78,1),(4,76,1),(5,71,1),(6,72,1),(7,76,1),(8,81,1),(9,79,1),(10,78,1),(11,74,1),(12,79,2)]
for b_,m,d in mel:
    note(mu,'harp',m,R+b_*q,1.3,-7,.15,r=.4);note(mu,'glk',m+12,R+b_*q,1.2,-19,.3,r=.4)
    if b_>=6:note(mu,'fl',m,R+b_*q,d*q*.95,-14+min(3,(b_-6)*.6),-.2,.04,.1)
for i,(bass,ch) in enumerate(((43,(59,62)),(40,(55,59)),(36,(55,64)),(38,(54,60)),(43,(59,62)))):
    T0=R+i*3*q;note(mu,'cpz',bass,T0,.6,-10,-.2)
    for m in ch:note(mu,'asus',m,T0,3*q-.05,-19+i*.8,(-.3,.3)[m%2],.25,.35)
    if i>1:note(mu,'csus',bass+12,T0,3*q-.05,-17,-.1,.25,.35)
    if i<4:
        for j in(1,2):note(mu,'harp',ch[j-1],T0+j*q,.5,-14,-.1)
put(fx,R+.02,rec(493505,.35,.72,-2),-20,.3)
note(mu,'bn',50,M(18.12),.15,-9,.1);note(mu,'bn',49,M(18.12)+.16,.18,-10,.1)                   # embarrassed
put(fx,M(20.25),rec(587036,1.7,2.9),-15,-.1);put(fx,M(21.3),rec(872227,.08,.4,3),-15);put(fx,M(21.5),rec(449926,2.4,4.2,-1,hp=90,lp=2200,fi=.3,fo=.6),-17)
# ---------- 5. twist 3: he was awake
for t0,m,g_ in((M(23.66),86,-12),(M(24.58),83,-15),(M(24.78),91,-13)):note(mu,'glk',m,t0,1,g_,.2,r=.4)
note(mu,'vpz',74,M(23.66),.3,-9);note(mu,'apz',67,M(24.78),.3,-10);note(mu,'vpz',79,M(24.78),.3,-10)
# ---------- 6. foot goes out again -> first frame
e=M(25.05)
for k,m in enumerate((43,47,50)):note(mu,'bn',m,e+k*.273,.2,-8,.15);note(mu,'cpz',m-12 if m>47 else m,e+k*.273,.3,-10,-.2)
put(fx,M(25.1),rec(320144,.25,1.1,1),-12,.1)
put(fx,M(26.72),rec(584441,.35,1.2,1),-13,-.3);put(fx,M(26.72),rec(872227,.08,.4,-1),-9,-.3);put(fx,M(26.86)+.05,rec(872227,.08,.4,2),-20,-.3)
note(mu,'cpz',46,M(26.72)+.05,.4,-10)
le=M(26.35);swell(mu,'btr',31,le,DUR-le,-24,-14);swell(mu,'vtr',74,le+.3,DUR-le-.3,-32,-22,-.35);put(fx,M(26.6),rec(485318,.75,1.5,-4),-23,.3)
if __name__=='__main__':
    def ir(d,k,lp,sd,pre):
        r=np.random.default_rng(sd);t=np.arange(int(d*SR))/SR;x=r.normal(size=(len(t),2))*np.exp(-t*k)[:,None];x=flt(flt(x,lp,'low'),220,'high');x=np.pad(x,((int(pre*SR),0),(0,0)));return x/np.sqrt((x**2).sum(0))
    wet=lambda b,h,g:b+db(g)*np.stack([fftconvolve(b[:,c],h[:,c])[:len(b)] for c in(0,1)],1)
    hall,room=ir(1.9,3.6,6000,1,.018),ir(.5,13,5500,2,.004)
    fold=lambda m:np.concatenate([m[:n]])+np.pad(m[n:n+SR]*np.linspace(1,0,SR)[:,None],((0,n-SR),(0,0)))
    FX=fold(wet(fx,room,-13));MU=fold(wet(mu,hall,-11))
    tt=np.arange(n)/SR
    for x0,x1,x2,x3 in((c0-.02,c0+.05,M(4.62)+.2,M(4.62)+.36),(hit+.25,hit+.6,R-.05,R-.01)):MU*=np.interp(tt,[x0,x1,x2,x3],[1,.12,.12,1])[:,None]   # real gaps, not reverb wash
    env=np.abs(FX).max(1);w=int(.05*SR);env=np.convolve(env,np.ones(w)/w,'same');MU*=db(-4*np.clip(env/.12,0,1))[:,None]   # duck under foley
    sf.write('st_fx.wav',(FX+am[:n]).astype('f4'),SR,subtype='FLOAT');sf.write('st_mu.wav',MU.astype('f4'),SR,subtype='FLOAT')
    rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-7)
    print('sec  fx  mu');[print(f'{t:4.1f} {rms(FX[int(t*SR):int((t+.5)*SR)]+am[int(t*SR):int((t+.5)*SR)]):5.0f} {rms(MU[int(t*SR):int((t+.5)*SR)]):5.0f}') for t in np.arange(0,DUR-.5,.5)]
    sf.write('mix2.wav',(FX+MU+am[:n]).astype('f4'),SR,subtype='FLOAT')

    subprocess.run('ffmpeg -v error -y -i mix2.wav -af "highpass=f=28,acompressor=threshold=-20dB:ratio=1.8:attack=15:release=180:makeup=1" m2c.wav',shell=True,check=True)
    x,_=sf.read('m2c.wav');I=float(re.findall(r'I:\s+(-[\d.]+)',subprocess.run('ffmpeg -i m2c.wav -af ebur128 -f null - 2>&1',shell=True,capture_output=True,text=True).stdout)[-1])
    sf.write('m2g.wav',(x*db(-15.5-I)).astype('f4'),SR,subtype='FLOAT')
    subprocess.run('ffmpeg -v error -y -i m2g.wav -af "aresample=192000,alimiter=limit=0.78:attack=3:release=60:level=false,aresample=48000" -c:a pcm_s16le final2.wav && ffmpeg -v error -y -i film.mp4 -i final2.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart film2.mp4',shell=True,check=True)
