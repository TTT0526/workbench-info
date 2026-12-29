# music engine: MIDI -> real sampled instruments (FluidR3 soundfont, VSCO-2 CE recordings, CC0 drum shots) -> mix -> master against reference
import mido,subprocess,numpy as np,soundfile as sf,scipy.signal as ss,os,json,glob,re,numba as nb
from scipy.ndimage import maximum_filter1d
SR=48000;SF2='/usr/share/sounds/sf2/FluidR3_GM.sf2';D=os.path.dirname(os.path.abspath(__file__));VS=D+'/../snd/VSCO-2-CE-master/'
SP={os.path.basename(f)[:-5]:f for f in subprocess.run("dpkg -L sonic-pi-samples | grep flac",shell=True,capture_output=True,text=True).stdout.split()}
REF=json.load(open(D+'/ref.json'));FC=np.array(REF['fc'])
NN={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def n2m(s):
    m=re.fullmatch(r'([A-G])(#|b)?(-?\d)',s);return 12*(int(m[3])+1)+NN[m[1]]+(1 if m[2]=='#' else -1 if m[2]=='b' else 0)
_c={}
def rd(p):
    if p not in _c:
        x,sr=sf.read(p,always_2d=True);x=x.astype(float)
        if x.shape[1]==1:x=np.repeat(x,2,1)
        if sr!=SR:x=ss.resample_poly(x,SR,sr)
        _c[p]=x[:,:2]
    return _c[p]
_t={}
def rdt(p):
    # one-shot with the silent lead-in trimmed, so hits land on the beat
    if p not in _t:
        x=rd(p);a=np.abs(x).max(1);i=int(np.argmax(a>.04*a.max()));i=max(0,i-int(.002*SR));_t[p]=x[i:]
    return _t[p]
def rs(x,semi):
    if abs(semi)<1e-6:return x
    r=2**(semi/12);i=np.arange(0,len(x)-1,r);j=i.astype(int);f=(i-j)[:,None];return x[j]*(1-f)+x[j+1]*f
def sos(x,s):return ss.sosfilt(s,x,axis=0)
def hp(x,f,o=2):return sos(x,ss.butter(o,f,'hp',fs=SR,output='sos'))
def lp(x,f,o=2):return sos(x,ss.butter(o,f,'lp',fs=SR,output='sos'))
def bell(x,f,g,q=1.):
    A=10**(g/40);w=2*np.pi*f/SR;a=np.sin(w)/(2*q);b=[1+a*A,-2*np.cos(w),1-a*A];aa=[1+a/A,-2*np.cos(w),1-a/A];return ss.lfilter(np.array(b)/aa[0],np.array(aa)/aa[0],x,axis=0)
def shelf(x,f,g,hi=True):
    A=10**(g/40);w=2*np.pi*f/SR;c=np.cos(w);a=np.sin(w)/2*np.sqrt(2);s=1 if hi else -1;q=2*np.sqrt(A)*a
    b=[A*((A+1)+s*(A-1)*c+q),-s*2*A*((A-1)+s*(A+1)*c),A*((A+1)+s*(A-1)*c-q)];aa=[(A+1)-s*(A-1)*c+q,s*2*((A-1)-s*(A+1)*c),(A+1)-s*(A-1)*c-q];return ss.lfilter(np.array(b)/aa[0],np.array(aa)/aa[0],x,axis=0)
@nb.njit(cache=True)
def _env(x,a,r):
    e=np.empty_like(x);y=0.
    for i in range(len(x)):
        v=x[i];y=a*y+(1-a)*v if v>y else r*y+(1-r)*v;e[i]=y
    return e
co=lambda ms:np.exp(-1/(ms*SR/1000)) if ms>0 else 0.
def comp(x,thr=-18,ratio=3,att=10,rel=120,mk=0,key=None):
    d=np.abs(x if key is None else key).max(1);L=20*np.log10(_env(d,co(att),co(rel))+1e-9);ov=np.logaddexp(0,(L-thr)/1.5)*1.5;return x*(10**((-ov*(1-1/ratio)+mk)/20))[:,None]
def duck(x,key,depth=6,att=2,rel=140):
    e=_env(np.abs(key).max(1),co(att),co(rel));e=e/(e.max()+1e-9);return x*(10**(-depth*np.clip(e*1.6,0,1)/20))[:,None]
def sat(x,d=1.5):return np.tanh(x*d)/np.tanh(d)
def tshape(x,amt=4,fast=1,slow=25):
    d=np.abs(x).max(1);f=_env(d,co(fast),co(60));s=_env(d,co(slow),co(60));g=np.clip(20*np.log10((f+1e-6)/(s+1e-6)),0,12)/12*amt;return x*(10**(g/20))[:,None]
def pan(x,p):
    m=x.mean(1) if x.ndim==2 else x;a=(p+1)*np.pi/4;return np.stack([m*np.cos(a),m*np.sin(a)],1)*1.414
def width(x,w):m=x.mean(1,keepdims=True);return m+(x-m)*w
_ir={}
def ir(t60,pre=.012,lo=250,hi=7000,seed=1):
    k=(t60,pre,lo,hi,seed)
    if k not in _ir:
        g=np.random.default_rng(seed);n=int((t60*1.3)*SR);t=np.arange(n)/SR;x=g.normal(size=(n,2))*np.exp(-6.9*t/t60)[:,None];x*=np.minimum(1,t/.004)[:,None]
        for j in range(7):
            i=int(g.uniform(.004,.045)*SR);x[i]+=g.normal(size=2)*3*(.8**j)
        x=lp(hp(x,lo),hi);x=np.vstack([np.zeros((int(pre*SR),2)),x]);_ir[k]=x/np.sqrt((x**2).sum(0).mean())
    return _ir[k]
def rev(x,t60=1.4,amt=.2,**k):
    h=ir(t60,**k);w=np.stack([ss.fftconvolve(x[:,c],h[:,c])[:len(x)] for c in(0,1)],1);return w*amt
def spec(x):
    m=x.mean(1);f,P=ss.welch(m,SR,nperseg=16384);B=np.array([P[(f>=c/2**(1/6))&(f<c*2**(1/6))].sum() for c in FC]);return 10*np.log10(B/B.sum()+1e-12)
def match(x,amt=.6,lim=5):
    d=np.clip((np.array(REF['B'])-spec(x))*amt,-lim,lim);d=np.convolve(np.pad(d,2,'edge'),[.15,.2,.3,.2,.15],'valid');d[:2]=0
    f=np.concatenate([[0],FC,[SR/2]]);g=10**(np.concatenate([[d[0]],d,[d[-1]]])/20);h=ss.firwin2(4097,f,g,fs=SR);return np.stack([ss.fftconvolve(x[:,c],h,'same') for c in(0,1)],1),d
def limit(x,ceil=-1.,la=5,rel=80):
    c=10**(ceil/20);need=np.maximum(np.abs(x).max(1)/c,1);m=maximum_filter1d(need,2*int(la*SR/1000)+1);e=np.maximum(_env(m,0.,co(rel)),m);return x/e[:,None]
def lufs(x):
    sf.write(D+'/st/_l.wav',x,SR,subtype='FLOAT');o=subprocess.run(['ffmpeg','-v','info','-i',D+'/st/_l.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1])
def metrics(x):
    m=x.mean(1);rms=np.sqrt((m**2).mean());w=np.sqrt((m[:len(m)//480*480].reshape(-1,480)**2).mean(1));s=(x[:,0]-x[:,1])/2;lo=lp(m[:,None],110,4)[:,0]
    return dict(crest=20*np.log10(abs(m).max()/rms),punch=20*np.log10(np.percentile(w,97)/(np.percentile(w,50)+1e-9)),width=20*np.log10(np.sqrt((s**2).mean())/rms+1e-9),low=10*np.log10((lo**2).mean()/(m**2).mean()))
_oo={}
def f0(x):
    m=x.mean(1);i=int(np.argmax(np.abs(m)));m=m[i+int(.04*SR):i+int(.30*SR)];m=m-m.mean();n=len(m);a=np.fft.irfft(np.abs(np.fft.rfft(m,2*n))**2)[:n];a/=a[0]+1e-12;lo,hi=SR//2200,SR//45;p=a[lo:hi];th=.85*p.max();k=next(j for j in range(1,len(p)-1) if p[j]>=th and p[j]>=p[j-1] and p[j]>=p[j+1]);return SR/(k+lo)
def octoff(key,M):
    if key not in _oo:
        v=[]
        for n in sorted(M)[::max(1,len(M)//5)]:
            f=f0(rd(sorted(M[n][sorted(M[n])[0]])[0]));v.append(round((69+12*np.log2(f/440)-n)/12)*12)
        _oo[key]=int(np.median(v));print('   oct',key,v,_oo[key])
    return _oo[key]
class Song:
    def __init__(s,name,bpm,beats,tail=2.5,sw=0.,seed=7):
        s.name,s.bpm,s.beats,s.sw=name,bpm,beats,sw;s.spb=60/bpm;s.N=int((beats*s.spb+tail)*SR);s.g=np.random.default_rng(seed);s.T={}
    def t(s,b):
        # swing: delay the 2nd and 4th 16th of every beat
        f=b%1;k=f%.5;return (b+(s.sw*.25*np.clip(1-abs(k-.25)/.125,0,1)))*s.spb
    def hum(s,notes,t=.006,v=5,late=0.):
        return [(b+(s.g.normal()*t+late)/s.spb,d,p,int(np.clip(vel+s.g.normal()*v,1,127))) for b,d,p,vel in notes]
    def midi(s,name,prog,notes,drum=False,gain=.5,bank=0):
        mf=mido.MidiFile(ticks_per_beat=960);tr=mido.MidiTrack();mf.tracks.append(tr);ch=9 if drum else 0;us=60/s.bpm;PRE=1.
        ev=[(0,0,mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(s.bpm))),(0,1,mido.Message('control_change',channel=ch,control=0,value=bank)),(0,2,mido.Message('program_change',channel=ch,program=prog))]
        for b,d,p,v in notes:
            a=s.t(b)/s.spb+PRE;ev.append((int(a*960),4,mido.Message('note_on',channel=ch,note=int(p),velocity=int(np.clip(v,1,127)))));ev.append((int((a+d)*960),3,mido.Message('note_off',channel=ch,note=int(p),velocity=0)))
        ev.append((int((s.N/SR/s.spb+PRE+1)*960),5,mido.Message('control_change',channel=ch,control=3,value=0)));ev.sort(key=lambda e:(e[0],e[1]));tk=0
        for a,_,m in ev:m.time=max(0,a-tk);tk=max(tk,a);tr.append(m)
        f=f'{D}/st/{s.name}_{name}';mf.save(f+'.mid');subprocess.run(['fluidsynth','-ni','-F',f+'.wav','-r',str(SR),'-g',str(gain),'-R','0','-C','0','-O','float','-o','synth.polyphony=512',SF2,f+'.mid'],capture_output=True)
        x=rd(f+'.wav');_c.pop(f+'.wav',None);i=int(PRE*s.spb*SR);x=x[i:i+s.N];return np.vstack([x,np.zeros((s.N-len(x),2))]) if len(x)<s.N else x
    def shots(s,path,hits,semi=0,fade=None,norm=True):
        """hits: (beat,gain[,semi]); path: file or list (round robin)"""
        P=path if isinstance(path,list) else [path];o=np.zeros((s.N,2))
        for k,h in enumerate(hits):
            x=rs(rdt(P[k%len(P)]),semi+(h[2] if len(h)>2 else 0))
            if norm:x=x/(np.abs(x).max()+1e-9)
            if fade:n=int(fade*SR);x=x[:n]*np.linspace(1,0,min(n,len(x)))[:,None]**2
            i=int(s.t(h[0])*SR)
            if i<0 or i>=s.N:continue
            o[i:i+len(x)]+=x[:s.N-i]*h[1]
        return o
    def sampler(s,folder,notes,pat='*',dur=True,rel=.12,norm=None,adv=0.):
        """real recordings mapped by pitch; notes (beat,dur,midi,vel)"""
        F=glob.glob(VS+folder+'/'+pat+'.wav');M={}
        for f in F:
            m=re.search(r'_([A-G][#b]?-?\d)_(?:v(\d)|(mf|pp|ff|p|f)\b)',os.path.basename(f))
            if m:M.setdefault(n2m(m[1]),{}).setdefault(int(m[2]) if m[2] else {'pp':1,'p':1,'mf':2,'f':3,'ff':3}[m[3]],[]).append(f)
        ks=sorted(M);o=np.zeros((s.N,2));assert ks,folder
        off=octoff(folder+pat,M)
        M={k+off:v for k,v in M.items()};ks=sorted(M)
        for k,(b,d,p,v) in enumerate(notes):
            n=min(ks,key=lambda q:abs(q-p));L=sorted(M[n]);ly=L[min(len(L)-1,int(v/128*len(L)))];fs=sorted(M[n][ly]);x=rs(rdt(fs[k%len(fs)]),p-n)
            pk=np.abs(x[:SR//2]).max()+1e-9;x=x/pk*(v/127)**1.3 if norm is None else x*norm*(v/127)**1.3
            if dur:
                n1=int(d*s.spb*SR);n2=int(rel*SR);x=x[:n1+n2].copy();m_=min(n2,max(0,len(x)-n1))
                if m_>0:x[-m_:]*=np.linspace(1,0,m_)[:,None]
            i=max(0,int((s.t(b)-adv)*SR))
            if 0<=i<s.N:o[i:i+len(x)]+=x[:s.N-i]
        return o
    def master(s,mix,target=-14.,amt=.6,glue=(-16,2.,30,200)):
        x=hp(mix,28,2);x=x/(np.sqrt((x**2).mean())+1e-9)*.1;x=comp(x,*glue);x,d=match(x,amt)
        x=x*10**((target-lufs(x))/20);x=limit(sat(x*.9,1.1)/.9,-1.);x=x*10**((target-lufs(x))/20);x=limit(x,-1.);x=x*10**((target-lufs(x))/20);x=limit(x,-1.)
        n=int(.02*SR);x[-n:]*=np.linspace(1,0,n)[:,None];sf.write(f'{D}/{s.name}.wav',x,SR,subtype='PCM_24')
        subprocess.run(['ffmpeg','-v','error','-y','-i',f'{D}/{s.name}.wav','-b:a','256k',f'{D}/{s.name}.mp3']);m=metrics(x);m['lufs']=lufs(x)
        print(s.name,round(len(x)/SR,1),'s',{k:round(float(v),1) for k,v in m.items()},'ref',{k:[round(q,1) for q in REF[k]] for k in('crest','punch','width','low')},'eq',np.round(d[::3],1).tolist(),flush=True);return x
def bars(pat,pitch,vel=100,step=.25,start=0.,dur=.2,acc=18,ghost=45):
    """'x..X..o.' per 16th: x hit, X accent, o ghost"""
    o=[]
    for i,c in enumerate(pat.replace(' ','').replace('|','')):
        if c!='.':o.append((start+i*step,dur,pitch,vel+acc if c=='X' else ghost if c=='o' else vel))
    return o

def vp(pre):return sorted(glob.glob(VS+'Percussion/'+pre+'*.wav'))
def sub(s,hits,f0=85,f1=40,dur=.9):
    o=np.zeros((s.N,2));n=int(dur*SR);t=np.arange(n)/SR;f=f1+(f0-f1)*np.exp(-t*18);w=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*4.5/dur)*np.minimum(1,t/.003)
    for b,g in hits:
        i=int(s.t(b)*SR)
        if i<s.N:o[i:i+n]+=(w[:s.N-i]*g)[:,None]
    return o
def riser(s,end,dur=2.,g=1.,src='drum_splash_hard'):
    x=rd(SP[src]);x=np.vstack([x]*3)[:int(dur*SR)];x=x/abs(x).max();x=x[::-1]*(np.linspace(0,1,len(x))**2.2)[:,None];n=np.random.default_rng(3).normal(size=(len(x),2));n=hp(lp(n,9000),1800)*(np.linspace(0,1,len(x))**3)[:,None]*.12
    o=np.zeros((s.N,2));i=int(s.t(end)*SR)-len(x);o[i:i+len(x)]=(x+n)*g;return o
def db(x):return round(float(20*np.log10(np.sqrt((x**2).mean())+1e-9)),1)
def chord(b,d,ps,v,roll=.02):return [(b+i*roll,d-i*roll,p,v-2*i) for i,p in enumerate(ps)]

def onset_lag(a,b):
    """ms that b's onsets trail a's"""
    ea=np.abs(a).max(1)[::48];eb=np.abs(b).max(1)[::48];da=np.maximum(np.diff(ea),0);dbb=np.maximum(np.diff(eb),0);c=ss.correlate(dbb,da,'full');return int(np.argmax(c[len(da)-1-60:len(da)-1+60]))-60
def beats_env(s,x):
    e=[np.sqrt((x[int(s.t(b)*SR):int(s.t(b+1)*SR)]**2).mean()) for b in range(int(s.beats))];m=max(e);return ''.join(' .:-=+*#%@'[min(9,int(v/m*9.99))] for v in e)

def early(x,sec):
    n=int(sec*SR);return np.vstack([x[n:],np.zeros((n,2))])
