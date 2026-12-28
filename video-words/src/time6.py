# LOOK CLOSER - one unbroken move. Every word lives inside a stroke of the word before it.
import skia,numpy as np,math,cmath,sys,os,cv2,bisect
from functools import lru_cache
from multiprocessing import Pool
from wf import word,fill,rot,spr,sm,eo,ei,cl,hexc,mixc,lc
W,H,FPS,SPB,END=1080,1920,60,3600/110,38
PA,IN,RE=[hexc(h) for h in('EFE6D4','131110','D8381E')]
# name, stretched height, colour, host letter index in PARENT, host kind (s=stroke h=hole), angle, part of the glyph (y range)
F0='TIME.';F1='GONE.'
A=[(F0,684,IN,None,None,0,None),
('SOMETIMES',437,PA,4,'s',0,(0,1)),('IT',714,IN,5,'s',0,(0,1)),('CRAWLS',486,PA,0,'s',0,(0,1)),('THEN',654,RE,4,'s',0,(0,1)),('STOPS',578,PA,0,'s',0,(0,1)),
('TURNS',562,IN,1,'s',0,(0,1)),('OVER',623,RE,1,'s',180,(0,1)),('REPEATS',361,PA,2,'s',90,(0,1)),('RUNS',654,IN,2,'s',0,(0,1)),('OUT',714,RE,1,'s',0,(0,1)),('GO BACK',504,PA,2,'s',0,(0,1))]
XT={}
# way out, listed outside-in: a different chain of words that ends on the same LOOK
Z=[(F1,654,IN,None,None,0,None),('STILL',578,PA,4,'s',0,(0,1)),('IT',714,IN,2,'s',0,(0,1)),('BEND',608,PA,1,'s',90,(0,1)),('IT',714,IN,0,'s',0,(0,1)),('BREAK',578,RE,0,'s',-90,(0,1)),('GO BACK',504,PA,0,'s',0,(0,1))]
WD=860
def polys(n,h):return [[np.stack([(c[:,0]-.5)*WD,(c[:,1]-.5)*h],1) for c in l] for l in word(n)[0]]
@lru_cache(None)
def host(n,h,li,kind,ang,yr,full=False):                       # biggest frame-shaped rectangle that fits the stroke / hole
    k=2;L=polys(n,h)[li];m=np.zeros((h*k+8,WD*k+8),np.uint8);P=[((c+[WD/2,h/2])*k+4) for c in L]
    cv2.fillPoly(m,[p.round().astype(np.int32) for p in P],1)
    if kind=='h':o=np.zeros_like(m);cv2.fillPoly(o,[max(P,key=lambda p:np.ptp(p[:,0])).round().astype(np.int32)],1);m=(o==1)&(m==0)
    m=m.astype(np.uint8);yy=np.arange(m.shape[0])/k/h;m[(yy<yr[0])|(yy>yr[1])]=0
    I=cv2.integral(m).astype(np.int64);w0,h0=(1380,2420) if full else (1100,1500) if ang!=90 and ang!=-90 else (760,1000);best=None
    lo,hi=4,m.shape[1]
    def fit(w):
        q=int(w*h0/w0);w=int(w)
        if q>=m.shape[0] or w>=m.shape[1]:return None
        S=I[q:,w:]-I[:-q,w:]-I[q:,:-w]+I[:-q,:-w];y,x=np.where(S>=w*q)
        if len(x)==0:return None
        j=np.argmin(abs(y+q/2-m.shape[0]/2)+0*x);X=x[y==y[j]];return (X.mean()+w/2-4)/k-WD/2,(y[j]+q/2-4)/k-h/2
    while hi-lo>1:
        md=(lo+hi)//2
        if fit(md):lo=md
        else:hi=md
    x,y=fit(lo);return x,y,lo/k/w0
def chain(C):
    S=[];bg=[PA]
    for i in range(1,len(C)):
        n,h,c,li,kd,an,yr=C[i];pn,ph,pc=C[i-1][:3];x,y,s=host(pn,ph,li,kd,an,yr,n=='GO BACK');S.append((s*cmath.exp(1j*math.radians(an)),complex(x,y)));bg.append(RE if pn in(F0,F1) else pc if kd=='s' else bg[-1])
    return S,bg
SA,BA=chain(A);SZ,BZ=chain(Z)
# ---------- camera: position along the chain (0 = LOOK, 1 = CLOSER ...). keys: (beat, level, ease)
KA=[(0,-.04),(3.0,.0),(4.3,1.0),(4.95,1.0),(5.12,1.018),(5.5,1.018),(5.67,1.036),(6.1,1.04),(7.0,2.0),(8.0,2.015),(9.0,3.0),(9.5,3.01),(12.5,3.75),(12.75,4.0),(13.2,4.01),(13.45,5.0),(16,5.0),(16.25,6.0),(17.0,6.012),(18.45,7.0),(19.7,7.012),(20.2,8.0),(21.0,8.02),(21.7,9.0),(22.4,9.02),(24.0,10.0),(25.2,10.01),(25.95,11.0),(27.01,11.0)]
def ease(u,p=3.2):return .5*(2*u)**p if u<.5 else 1-.5*(2-2*u)**p
def pos(b):
    i=max(0,min(len(KA)-2,bisect.bisect_right([k[0] for k in KA],b)-1));(a,p),(z,q)=KA[i],KA[i+1];u=cl((b-a)/(z-a));d=q-p
    if a==9.5:return p+d*u
    if z==12.75:return p+d*eo(u,0,1,3)
    if z==16.25:return p+d*eo(u,0,1,3)
    if z==24.0:return p+d*(.12*u+.88*u**3.4)               # runs at STOP and is stopped dead
    return p+d*(ease(u,2.6) if d>.3 else u)
KZ=[(27,6.0),(27.85,5.78),(28.15,5.0),(29.1,4.97),(29.95,4.0),(30.35,3.985),(31.0,3.0),(31.7,2.98),(32.9,2.0),(33.4,1.98),(34.5,1.0),(34.9,.98),(36.0,0),(39,-.04)]
def posz(b):
    i=max(0,min(len(KZ)-2,bisect.bisect_right([k[0] for k in KZ],b)-1));(a,p),(z,q)=KZ[i],KZ[i+1];u=cl((b-a)/(z-a));d=q-p
    if a==27:return p+d*(.6*u+.4*u*u)
    if z==28.15:return p+d*eo(u,0,1,3)
    return p+d*(ease(u,2.4) if abs(d)>.3 else u)
def cam(S,p):                                         # screen -> coordinates of level k ; spiral about the fixed point
    k=max(0,min(len(S)-1,math.floor(p))) ;u=p-k;a,b=S[k];c=b/(1-a);r,t=cmath.polar(a);t+=0 if len(S)!=len(SA) else XT.get(k,0)*2*math.pi;au=cmath.rect(r**u,t*(3*u*u-2*u**3 if 0<=u<=1 else 0 if u<0 else 1));return k,au,c*(1-au)
def dot(b):return 0 if b>=1 else -1500*(1-ei(b,.55,1,2)) if b>.55 else None
# ---------- what each word does while the camera rests on it
def act(name,lv,i,q,h,b,out):
    if out:return None if name==F1 and b>=36.9+.25*i else q
    if name=='RUNS':k=.40*ei(b,21.9,23.4,1.5);return np.stack([q[:,0]-q[:,1]*k*(1 if i!=1 else 0),q[:,1]],1)
    if name=='GO BACK':
        T=26+.16*i
        if b<T:return None
        z=1+.16*max(0,1-(b-T)/.18);cx=lc(name,i,-WD/2,WD)[0];return np.stack([cx+(q[:,0]-cx)*z,q[:,1]*z],1)
    return q
@lru_cache(None)
def corners(n,i,k):                                   # outline without the points that lie on straight lines
    c=word(n)[0][i][k];h=np.array([1,.6]);u=(c-np.roll(c,1,0))*h;v=(np.roll(c,-1,0)-c)*h
    m=abs(u[:,0]*v[:,1]-u[:,1]*v[:,0])>1e-3*(np.hypot(*u.T)*np.hypot(*v.T)+1e-12);return np.where(m)[0] if m.sum()>2 else np.arange(len(c))
HIT=(1,4.3,5.12,5.67,7,9,12.75,13.45,16.25,18.4,20.2,21.7,24,28.15,31,34.5,36)
def vanish(b):return np.array([W/2+230*math.sin(b*.55+.4),1830+90*math.sin(b*.4)])
def thick(b):return .085*(1+.9*max(math.exp(-(b-k)*4)*(1-math.exp(-(b-k)*30)) if b>=k else 0 for k in HIT))
def shade(c,t):return mixc(c,PA,t*.52) if c==IN else mixc(c,IN,(.32 if c==PA else .24)+.36*t)
def walls(cv,W3,c,b,sc):                              # block-letter sides, lit from above-left, all running to one vanishing point
    V=vanish(b);d=thick(b)*min(1.0,sc);B={0:[],1:[],2:[]};SH=[]
    for q in W3:
        lo_=np.minimum(q.min(0),(V+(q-V)*(1-d)).min(0));hi_=np.maximum(q.max(0),(V+(q-V)*(1-d)).max(0))
        if cv.quickReject(skia.Rect.MakeLTRB(float(lo_[0]),float(lo_[1]),float(hi_[0]),float(hi_[1]))):continue
        r=np.roll(q,-1,0);e=r-q;ar=(q[:,0]*r[:,1]-r[:,0]*q[:,1]).sum();q2=V+(q-V)*(1-d);r2=V+(r-V)*(1-d)
        n_=np.stack([e[:,1],-e[:,0]],1);n_/=np.hypot(*n_.T)[:,None]+1e-9
        L_=np.abs(n_@np.array([.80,.60]));g=np.where(np.abs(n_[:,1])>.75,2,np.where(n_[:,0]*n_[:,1]<-.02,1,0))
        A4=np.stack([q,r,r2,q2],1);sg=((A4[:,1,0]-A4[:,0,0])*(A4[:,2,1]-A4[:,0,1])-(A4[:,2,0]-A4[:,0,0])*(A4[:,1,1]-A4[:,0,1]))
        for k in range(len(q)):
            if abs(sg[k])>1e-3:B[int(g[k])].append(A4[k] if sg[k]>0 else A4[k][::-1])
    for k,t in((0,.55),(1,.40),(2,.95)):
        if B[k]:fill(cv,B[k],shade(c,t))
def TF(S,p,js):                                       # screen matrices of the levels js at camera position p
    k,au,bu=cam(S,p);T={k:(1+0j,0j)}
    for j in range(k,max(js)):a,t=T[j];s,d=S[j];T[j+1]=(a*s,a*d+t)
    for j in range(k,min(js),-1):a,t=T[j];s,d=S[j-1];T[j-1]=(a/s,t-a/s*d)
    return {j:(T[j][0]/au*VIEW,(T[j][1]-bu)/au*VIEW+complex(W/2,H/2)) for j in js if j in T}
LAG=.065;VIEW=.83                                     # stand further back: air around every word
def draw(cv,C,S,BG,p,b,out,lag=0):
    k,au,bu=cam(S,p);lo=max(0,k-2);cv.drawPaint(skia.Paint(Color=BG[lo]))
    js=list(range(lo,min(len(C),k+4)));f=posz if out else pos;t0=27.02 if out else -9
    TT=[TF(S,p,js)]*4 if out else [TF(S,p,js)]+[TF(S,f(max(t0,b-LAG*n)),js) for n in(1,2,3)]
    for j in range(lo,min(len(C),k+4)):
        n,h,c=C[j][:3];A2,B2=TT[0][j];hi=C[j+1][3] if j+1<len(C) else None
        if abs(A2)*WD<1.2:continue
        L=polys(n,h);P=[];D=[];WP=[];WDt=[]
        for i,l in enumerate(L):
            A3,B3=(A2,B2) if hi is None or i==hi else TT[min(3,abs(i-hi))].get(j,(A2,B2));full=(n in(F0,F1) and i==4)
            for ci,q in enumerate(l):
                if full:
                    y=dot(b)
                    if y is None:continue
                    q=q+np.array([0,y])
                q=act(n,j,i,q,h,b,out)
                if q is None:continue
                if n=='REPEATS' and not out:
                    for sg,t0 in((1,20.5),(-1,20.8)):
                        if b>t0:q2=q+np.array([0,sg*(h+75)*eo(b,t0,t0+.25,3)]);z=(q2[:,0]+1j*q2[:,1])*A3+B3;P.append(np.stack([z.real,z.imag],1));WP.append(P[-1][corners(n,i,ci)])
                z=(q[:,0]+1j*q[:,1])*A3+B3;zz=np.stack([z.real,z.imag],1);(D if full else P).append(zz);(WDt if full else WP).append(zz[corners(n,i,ci)])
        if abs(A2)>.03:
            if WP:walls(cv,WP,c,b,abs(A2)*(.6 if n=='SOMETIMES' else .8 if n in('BEND','REPEATS') else 1))
            if WDt:walls(cv,WDt,RE,b,abs(A2))
        if P:fill(cv,P,c)
        if D:fill(cv,D,RE)
        if n==F0 and dot(b)!=0:break
G=np.random.default_rng(2).normal(0,1,(H+64,W+64,1)).astype(np.float32);G=cv2.GaussianBlur(G,(0,0),.8)[...,None]*3.0
SUB=14
bump=lambda b,a,m,n,z:sm(b,a,m)*(1-sm(b,n,z))
def scene(cv,b):
    if b<27:
        if 18.75<b<19.65:                               # FLIP: the whole picture turns over like a card
            th=2*math.pi*ease((b-18.75)/.9,1.8);cv.drawPaint(skia.Paint(Color=IN));c=math.cos(th);cv.translate(W/2,H/2);cv.scale(1-.10*abs(math.sin(th)),c if abs(c)>.002 else .002);cv.translate(-W/2,-H/2);cv.clipRect(skia.Rect.MakeWH(W,H))
        draw(cv,A,SA,BA,pos(b),b,False);return
    go=lambda lag:draw(cv,Z,SZ,BZ,posz(b-lag),b,True,lag)
    # 1. three slats, each running behind the last, sliding apart
    e=bump(b,29.05,29.4,31.0,31.55)
    if e>.002:
        Y=[0,730,960,1190,H]
        for k in range(4):
            y=Y[k];cv.save();cv.clipRect(skia.Rect.MakeLTRB(0,y,W,Y[k+1]));cv.translate([-1,1,-1,1][k]*130*e*math.sin((b-29.05)*math.pi*.8),0);go(e*.20*k);cv.restore()
        return
    # 2. slit-scan : every line of the screen is a slightly different moment
    e=bump(b,31.6,32.2,33.6,34.25)
    if e>.002:
        n=240
        for k in range(n):
            y=k*H/n;v=(y/H-.5);cv.save();cv.clipRect(skia.Rect.MakeLTRB(0,y,W,y+H/n+.5));cv.translate(W/2,H/2);cv.rotate(math.degrees(e*.44*math.sin(v*math.pi*1.4+(b-32.8)*1.3)));cv.translate(-W/2,-H/2);go(e*.42*(v+.5));cv.restore()
        return
    # 3. a dial : rings of the picture turn against each other and lock on the last beat
    e=bump(b,34.8,35.2,35.3,36.0)
    if e>.002:
        n=7
        for k in range(n-1,-1,-1):
            cv.save();r=1110 if k==n-1 else 150*(k+1);cv.clipRRect(skia.RRect.MakeOval(skia.Rect.MakeLTRB(W/2-r,H/2-r,W/2+r,H/2+r)),doAntiAlias=True) if k<n-1 else None;cv.translate(W/2,H/2);cv.rotate(math.degrees(e*(k+1)*.19*(-1)**k*(1+.35*(b-34.8))));cv.translate(-W/2,-H/2);go(e*.07*k);cv.restore()
        return
    go(0)
_y,_x=np.mgrid[0:H,0:W].astype(np.float32);_u=(_x-W/2)/(H/2);_v=(_y-H/2)/(H/2);_r2=_u*_u+_v*_v
def lens(im,k):
    if abs(k)<.004:return im
    g=(1+k*_r2)/(1+max(k,0)*1.32);return cv2.remap(im,_u*g*H/2+W/2,_v*g*H/2+H/2,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def speed(b):f=pos if b<27 else posz;lo_=27.0 if b>=27 else 0;return f(b+.04)-f(max(lo_,b-.04)) if b+.04<27 or b>=27 else 0
def frame(i):
    if i/SPB>=END:return np.zeros((H,W,3),np.uint8)
    X=np.zeros((H,W,3),np.float32);f=pos if i/SPB<27 else posz;v=abs(f((i+.6)/SPB)-f(i/SPB));SUB=int(min(44,max(12 if i/SPB<29.1 or i/SPB>36 else 20,(26 if (17.1<i/SPB<19.6 or 34.9<i/SPB<35.9) else 10)+v*420)))
    for k in range(SUB):
        b=min((i+(1.6 if (17.1<i/SPB<19.6 or 34.9<i/SPB<35.9) else .6)*k/SUB)/SPB+1e-6,END-1e-3);s=skia.Surface(W,H);scene(s.getCanvas(),b);X+=np.asarray(s.toarray(colorType=skia.kBGRA_8888_ColorType))[...,:3]
    X/=SUB;b=i/SPB;v=np.mean([speed(max(0,min(END-.1,b+d))) for d in(-.2,-.1,0,.1)]);X=lens(X,float(np.clip(v*4.2,-.30,.60)));r=np.random.default_rng(i//5);y,x=r.integers(0,64,2);X+=G[y:y+H,x:x+W];return np.clip(X+.5,0,255).astype(np.uint8)
def job(a):
    try:cv2.imwrite(f'{a[0]}/{a[1]:05d}.jpg',frame(a[1]),[1,96,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])
    except Exception:
        import traceback;print('ERR',a[1]/SPB);traceback.print_exc();raise
if __name__=='__main__':
    for C,B_ in((A,BA),(Z,BZ)):
        for c,g in zip(C,B_):assert c[2]!=g,('same colour',c[0])
    assert BA[-1]==BZ[-1],('NOW field differs',BA[-1],BZ[-1])
    o=sys.argv[1];os.makedirs(o,exist_ok=True)
    if len(sys.argv)>2 and '+' in sys.argv[2]:L=[round(float(k)*SPB) for k in sys.argv[2].split('+')]
    else:a,z=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (0,int(END*SPB)+36);L=range(a,z)
    with Pool(4) as p:p.map(job,[(o,i) for i in L],chunksize=8 if len(L)>90 else 1)
    print('ok',len(L))
