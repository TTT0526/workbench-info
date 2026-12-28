# BOXING CUT. 24 fps. Film time 0 = track time 6.40; drop at 6.40 (track 12.80). one beat = .8 s
import cv2,numpy as np,sys,os,math,functools
cv2.setNumThreads(1);FPS=24;W,H=1080,1920;VD='/tmp/claude-0/s/567922471561/scratchpad/v7/vid/';D=6.40;B=.8;OFF=6.40
# start, clip, [(time, source frame)], [(time, x centre)], zoom from->to
S=[
 (0.0 ,'40969',[(0,1.5),(.7,4.4),(1.55,7.6)],[(0,.435),(1.6,.415)],(1.0,1.10)),
 (1.6 ,'4596',[(1.6,404),(3.2,450)],[(1.6,.44)],(1.05,1.14)),
 (3.2 ,'40965',[(3.2,130),(4.8,162)],[(3.2,.60)],(1.02,1.12)),
 (4.8 ,'40955',[(4.8,196),(5.75,206.5),(6.15,209),(6.40,218),(6.44,219)],[(4.8,.50),(5.7,.52),(6.4,.46)],(1.0,1.08)),
 (6.40,'40968',[(6.40,124),(7.05,134),(7.2,138),(7.75,146),(8.0,151)],[(6.4,.60),(7.2,.63),(8,.62)],(1.02,1.08)),
 (8.00,'40967',[(8.0,138),(8.6,154),(8.8,161),(9.35,167),(9.6,172)],[(8,.60),(8.8,.66),(9.6,.68)],(1.02,1.08)),
 (9.60,'40957',[(9.6,3),(9.8,9.5),(10.05,12),(10.4,17)],[(9.6,.57)],(1.0,1.05)),
 (10.40,'40957',[(10.4,54),(10.75,57.5),(11.2,62)],[(10.4,.66),(11.2,.66)],(1.0,1.05)),
 (11.20,'40971',[(11.2,66),(11.6,75),(11.8,80),(12.0,88),(12.4,93),(12.8,100)],[(11.2,.5)],(1.0,1.05)),
 (12.80,'40972',[(12.8,82),(13.1,90),(13.6,96),(14.0,105),(14.4,110)],[(12.8,.5)],(1.12,1.0)),
 (14.40,'40971',[(14.4,118),(15.0,124),(15.2,127.5),(15.45,130),(15.9,130.7),(16.0,131)],[(14.4,.5)],(1.0,1.10)),
 (16.00,'40956',[(16.0,113),(16.2,116.5),(16.6,121),(16.8,123)],[(16.0,.46),(16.8,.38)],(1.0,1.05)),
 (16.80,'40954',[(16.8,114),(17.2,121),(17.6,126)],[(16.8,.79),(17.2,.80),(17.6,.77)],(1.22,1.30)),
 (17.60,'40974',[(17.6,128),(18.1,140),(18.4,147),(18.9,152),(19.2,156)],[(17.6,.5)],(1.0,1.06)),
 (19.20,'40955',[(19.2,154),(20.8,158.6)],[(19.2,.47)],(1.05,1.22)),
 (20.80,'40969',[(20.8,0),(21.5,3.6),(22.4,7.8),(22.47,9.5),(22.9,20),(23.5,34),(24.05,46)],[(20.8,.435),(22.4,.415),(23.3,.345),(24.05,.32)],(1.0,1.12)),
]
END=24.05;TOTAL=round((END+.6)*FPS)
# contact moments (time, weight, direction of the blow)
HIT=[(6.40,1.2,1),(7.20,1.0,1),(8.80,1.0,1),(9.80,.7,1),(10.40,.95,1),(11.60,.6,-1),(12.0,.9,-1),(13.1,.8,1),(13.94,.7,-1),(15.2,1.0,-1),(16.2,.9,-1),(17.2,.6,1),(18.4,1.1,1),(22.42,1.6,-1)]
@functools.lru_cache(4)
def cap(n):return [cv2.VideoCapture(f'{VD}{n}.mp4'),0]
@functools.lru_cache(24)
def rd(n,i):
    c=cap(n)
    if i<c[1] or i>c[1]+60:c[0].set(1,i);c[1]=i
    while c[1]<=i:
        k,x=c[0].read();c[1]+=1
        if not k:return rd(n,i-1)
    return x
def lin(k,t):
    if t<=k[0][0]:return k[0][1],0
    for (a,p),(b,q) in zip(k,k[1:]):
        if t<b:return p+(q-p)*(t-a)/(b-a),(q-p)/(b-a)/FPS
    return k[-1][1],0
def smooth(k,t):
    for (a,p),(b,q) in zip(k,k[1:]):
        if t<b:u=min(1,max(0,(t-a)/(b-a)));return p+(q-p)*u*u*(3-2*u)
    return k[-1][1]
DIS=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def crop(n,i,cx,cy,z):
    x=rd(n,i);h,w=x.shape[:2];s=min(h/H,w/W)/z;ww,hh=W*s,H*s;px=min(max(cx*w,ww/2),w-ww/2);py=min(max(cy*h,hh/2),h-hh/2)
    return cv2.warpAffine(x,np.array([[s,0,px-ww/2],[0,s,py-hh/2]],np.float32),(W,H),flags=(cv2.INTER_CUBIC if s<1 else cv2.INTER_AREA if 0 else cv2.INTER_LINEAR)|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REFLECT)
Y,X=np.mgrid[0:H,0:W].astype(np.float32);VG=(1-.42*np.clip(((X-540)/900)**2+((Y-900)/1350)**2,0,1.4)**1.3)[...,None]
def frame(fi):
    t=fi/FPS+1e-4
    if t>=END or 1.55<=t<1.6 :return np.zeros((H,W,3),np.uint8)
    k=max(j for j,s in enumerate(S) if t>=s[0]);t0,n,ks,cx,z=S[k];t1=S[k+1][0] if k+1<len(S) else END;u=(t-t0)/(t1-t0);p,v=lin(ks,t);c=smooth(cx,t) if len(cx)>1 else cx[0][1];zz=z[0]+(z[1]-z[0])*u;dy=0
    for a,w,d in HIT:           # one clean push along the blow, no shaking
        h=t-a
        if 0<=h<.6:e=w*math.exp(-h*7);zz*=1+.055*e;c+=.010*e*d*math.cos(h*16);dy+=.006*e*math.sin(h*20+1)
    i=int(p);f=p-i;a=crop(n,i,c,.5+dy,zz)
    if v<.72 and .06<f<.94:
        b=crop(n,i+1,c,.5+dy,zz);g=[cv2.cvtColor(cv2.resize(q,(W//3,H//3),interpolation=cv2.INTER_AREA),6) for q in(a,b)];F=cv2.resize(DIS.calc(g[0],g[1],None),(W,H))*3;G=cv2.resize(DIS.calc(g[1],g[0],None),(W,H))*3
        if np.percentile(np.abs(F),97)>70:a=crop(n,i+(f>.5),c,.5+dy,zz)   # too fast to interpolate cleanly: keep the real frame
        else:
            A=cv2.remap(a,X-F[...,0]*f,Y-F[...,1]*f,1,borderMode=2);C=cv2.remap(b,X-G[...,0]*(1-f),Y-G[...,1]*(1-f),1,borderMode=2);a=cv2.addWeighted(A,1-f,C,f,0)
    elif v>=.72 and v<=1.35 and f>.5:a=crop(n,i+1,c,.5+dy,zz)
    elif v>1.35:              # fast part of the ramp: true motion blur from in-between frames
        q=[crop(n,int(round(p+s*v*.5)),c,.5+dy,zz).astype(np.float32) for s in(-.5,0,.5)];a=np.clip(sum(q)/3,0,255).astype(np.uint8)
    o=a.astype(np.float32)/255
    if n in('40967','40968','40969','40965'):o=np.clip(o+.55*(o-cv2.GaussianBlur(o,(0,0),2.2)),0,1)
    l=(o@np.array([.114,.587,.299],np.float32))[...,None]
    if n in('40957','40956'):   # source lights pulse green: hold one balance
        m=o.reshape(-1,3).mean(0);q=np.array([.97,.97,1.06],np.float32);k=q/(m/m.mean());o=o*np.clip(k,.7,1.35);l=(o@np.array([.114,.587,.299],np.float32))[...,None]
    if n=='4596':o=o*1.75;l=l*1.75;o=np.clip(l+(o-l)*.75,0,1)*np.array([1.12,1.02,.94],np.float32);
    if n=='40957':o=np.clip(l+(o-l)*.82,0,1)*np.array([1.05,.97,1.0],np.float32)
    o=np.clip(o,0,1);o=o*.55+.45*o*o*(3-2*o);o=o*(1-(np.maximum(o-.75,0)*.35))*VG
    if t<1.55 or n=='40969' and t<22.4:o*=.92
    r=np.random.default_rng(fi).normal(0,.013,(H//2,W//2)).astype(np.float32);return np.clip((o+cv2.resize(r,(W,H))[...,None])*255,0,255).astype(np.uint8)
def job(a):cv2.imwrite(a[1],frame(a[0]),[1,96])
if __name__=='__main__':
    from multiprocessing import Pool
    d=sys.argv[1];os.makedirs(d,exist_ok=True);F=[i for r in sys.argv[2].split('+') for i in range(round(float(r.split('-')[0])*FPS),round(float(r.split('-')[1])*FPS)+1)] if len(sys.argv)>2 else range(TOTAL)
    with Pool(4) as p:p.map(job,[(i,f'{d}/{i:04d}.jpg') for i in F],12 if len(F)>80 else 2)
    print('done',len(F),TOTAL)
