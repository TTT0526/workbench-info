# film mash-up edit. python edit.py out f0 f1 step | python edit.py out a+b+c (beats)
import cv2,numpy as np,os,sys,math,glob,functools
from tl import *
cv2.setNumThreads(1);FR='/tmp/claude-0/s/567922471561/scratchpad/v6/film/fr/';W,H=1080,1920
YY,XX=np.mgrid[0:H,0:W].astype(np.float32);cl=lambda x,a=0.,b=1.:max(a,min(b,x))
out=lambda u,p=3:1-(1-cl(u))**p
def io(u,p=2.5):u=cl(u);return u**p/(u**p+(1-u)**p)
dec=lambda t,k:math.exp(-t*k) if t>=0 else 0.
TOS={'snipe','cyb','scream','run','blast','tower','metal','smash','charge','bot','grab','hand','swing','shoot','sparkb','boom','yell','crash'}
# default framing: centre x, centre y (fractions), zoom ; gain lifts dark sources
CAM=dict(box=(.76,.5,1.0),bag=(.6,.5,1.0),rit=(.30,.5,1.0),eyes=(.62,.5,1.12),face=(.72,.5,1.0),gun1=(.50,.44,1.05),gun2=(.50,.46,1.05),storm=(.60,.42,1.15),walk=(.33,.5,1.05),drive=(.62,.5,1.05),weld=(.42,.5,1.0),floor=(.50,.52,1.0),torch=(.42,.5,1.02),
 snipe=(.55,.5,1.0),cyb=(.60,.5,1.0),scream=(.58,.5,1.0),run=(.47,.5,1.0),blast=(.57,.5,1.0),tower=(.62,.5,1.0),metal=(.55,.5,1.0),smash=(.50,.5,1.0),charge=(.56,.5,1.0),bot=(.66,.5,1.0),grab=(.60,.5,1.0),hand=(.36,.5,1.0),swing=(.68,.5,1.0),shoot=(.53,.5,1.0),sparkb=(.55,.5,1.0),boom=(.50,.5,1.0),yell=(.60,.5,1.0),crash=(.42,.5,1.0))
GAIN=dict(gun1=1.7,gun2=1.7,storm=1.5,walk=1.6,face=1.45,eyes=1.25,drive=1.3,torch=1.15,grab=1.25,box=.95,weld=.82,rit=1.0)
@functools.lru_cache(400)
def cnt(n):return len(os.listdir(FR+n))
@functools.lru_cache(14)
def rd(n,i):return cv2.imread(f'{FR}{n}/{i:04d}.jpg')
def grab_(n,i,w,h,cx,cy,z,r=0,dx=0,dy=0):
    im=rd(n,i);h0,w0=im.shape[:2];top=0;bot=h0
    if n in('weld','floor','torch'):top,bot=int(h0*.029),int(h0*.971)
    s=min((bot-top)/h,w0/w)/max(z,1.0);pad=1+abs(r)*1.2;s/=pad;ww,hh=w*s*pad,h*s*pad;x=cx*w0-dx*s;y=top+cy*(bot-top)-dy*s
    if n in TOS and x-ww/2<1300:
        top=126
        if hh>bot-top:k=(bot-top)/hh;s*=k;ww*=k;hh*=k
    x=cl(x,ww/2+2,w0-ww/2-2);y=cl(y,top+hh/2+1,bot-hh/2-1);c,q=math.cos(r)*s,math.sin(r)*s
    M=np.array([[c,-q,x-c*w/2+q*h/2],[q,c,y-q*w/2-c*h/2]],np.float32);return cv2.warpAffine(im,M,(w,h),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REFLECT)
DIS=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST)
def pic(n,p,w=W,h=H,cam=None,z=1,r=0,dx=0,dy=0,flow=False):
    N=cnt(n);p=cl(p,1,N);i=int(p);f=p-i;cx,cy,z0=cam or CAM[n];K=(w,h,cx,cy,z0*z,r,dx,dy);a=grab_(n,i,*K)
    if flow and i<N and .06<f<.94:
        b=grab_(n,i+1,*K);ga,gb=[cv2.cvtColor(cv2.resize(x,(w//4,h//4),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY) for x in(a,b)]
        fl=cv2.resize(DIS.calc(ga,gb,None),(w,h))*4;X,Y=XX[:h,:w],YY[:h,:w];A=cv2.remap(a,X-fl[...,0]*f,Y-fl[...,1]*f,1,borderMode=2);B=cv2.remap(b,X+fl[...,0]*(1-f),Y+fl[...,1]*(1-f),1,borderMode=2);a=cv2.addWeighted(A,1-f,B,f,0)
    elif not flow and f>=.5 and i<N:a=grab_(n,i+1,*K)
    a=a.astype(np.float32);g=GAIN.get(n,1.)
    return grade(255*(1-np.exp(-a*g/255*1.25))/(1-math.exp(-1.25)) if g>1.05 else a*g)
def grade(a):             # one look for all films: crushed cold blacks, warm highlights, less stray colour
    y=(a@np.array([.114,.587,.299],np.float32))[...,None];a=y+(a-y)*.72;x=np.clip(a/255,0,1);x=x*x*(3-2*x)*.62+x*.38;l=np.clip(y/255,0,1);x=x*(np.array([1.10,1.0,.88],np.float32)*(1-l)+np.array([.80,.97,1.12],np.float32)*l);return np.clip(x*1.04-.012,0,1)*255
def K(b,keys):            # speed ramp: (beat, source frame) keys, piecewise linear
    for (a,p),(c,q) in zip(keys,keys[1:]):
        if b<c:return p+(q-p)*max(0,b-a)/(c-a)
    return keys[-1][1]
def fx(b):                # shake + punch from the hits
    z=1;dx=dy=r=0
    for t,s in HIT:
        h=b-t
        if 0<=h<1.2:e=s*math.exp(-h*5.5);z+=.13*e;dx+=52*e*math.sin(h*61+t*7);dy+=66*e*math.cos(h*53+t*3);r+=.022*e*math.sin(h*47+t)
    return z,dx,dy,r
FULL=[ # start, clip, speed keys, extra zoom drift per beat, flow
 (0,'box',[(0,243),(.12,245),(2,251)],.03,1),(2,'eyes',[(2,20),(3.5,70)],.10,0),(3.5,'face',[(3.5,40),(4,60),(5,84)],.05,0),(5,'cyb',[(5,2),(6,12)],.10,1),(6,'snipe',[(6,28),(6.5,37)],.12,0),(6.5,'gun1',[(6.5,60),(7,84)],.2,0),(7,'hand',[(7,4),(7.25,10)],.3,0),(7.25,'metal',[(7.25,24),(7.5,34)],.3,0),
 (8,'bot',[(8,26),(8.5,40)],.12,0),(8.5,'smash',[(8.5,56),(9,72)],.12,0),(9,'shoot',[(9,6),(9.66,18),(10,24)],.05,0),(10,'blast',[(10,34),(10.5,52),(11,60)],.08,0),(11,'tower',[(11,1),(11.5,3.4)],.1,0),(11.5,'weld',[(11.5,28),(12,75)],.2,0),
 (14,'storm',[(14,58),(14.3,62),(15,72)],.10,1),(15,'yell',[(15,1),(16,24)],.08,0),
 (20,'sparkb',[(20,8),(20.6,16),(21,26)],.05,0),(21,'rit',[(21,2),(21.25,14),(21.5,40)],.1,0),(21.5,'rit',[(21.5,62),(22,110)],.1,0),(22,'gun2',[(22,5),(22.5,48)],.15,0),(22.5,'crash',[(22.5,20),(23,36)],.1,0),(23,'yell',[(23,8),(24,27)],.10,0),
 (34,'charge',[(34,66),(34.5,81)],.1,0),(34.5,'smash',[(34.5,58),(35,73)],.15,0),(35,'crash',[(35,20),(35.5,28),(36,33)],.12,0),
 (46,'boom',[(46,3),(46.9,12),(47,16),(47.25,18),(48,27)],.03,1)]
def full(b):
    for e in reversed(FULL):
        if b>=e[0]:break
    t,n,ks,dr,fl=e;z,dx,dy,r=fx(b);cam=CAM[n] if n!='bag' else CAM['bag'];nm='box' if n=='bag' else n
    if n=='eyes':z*=1+.15*(b-t)
    whip=0
    nx=[x[0] for x in FULL if x[0]>t][:1];d=(nx[0]-b) if nx else 9
    if b>8 and 0<d<.13 and t not in(23,46):whip=(1-d/.13)
    a=pic(nm,K(b,ks),cam=cam,z=z*(1+dr*(b-t))*(1+.5*whip**2),r=r,dx=dx+whip**2*260*(-1)**int(t*2),dy=dy,flow=bool(fl))
    if whip>.05:k=int(10+130*whip);a=cv2.blur(a,(k,1))
    return a
def burst(b,t0,L,dt):
    k=min(int((b-t0)/dt+1e-6),len(L)-1);n,i=L[k].split(':');u=((b-t0)/dt)%1;return pic(n,int(i)+int(3*u) if n!='tower' else int(i),z=1.10+.16*u+.06*(k%3),dx=30*(-1)**k*(1-u),r=.02*(-1)**k)
def tri(b):               # three wide panels, slammed in one by one, then swapped in place
    S={0:[(16,'charge',(.56,.5,1),64,14),(18.5,'smash',(.5,.5,1),56,28),(19.5,'boom',(.5,.55,1.3),16,3)],1:[(16.5,'shoot',(.60,.5,1),6,16),(18,'gun1',(.5,.38,1.5),70,50),(19,'torch',(.42,.5,1.2),30,40)],2:[(17,'crash',(.45,.5,1),18,10),(18.5,'rit',(.35,.75,1.2),4,60),(19.5,'weld',(.42,.55,1.1),30,60)]}
    o=np.zeros((H,W,3),np.float32);z,dx,dy,r=fx(b)
    for j in range(3):
        y=j*640
        for e in reversed(S[j]):
            if b>=e[0]:break
        else:continue
        t,n,c,p,v=e;u=out((b-t+.05)/.22,3);a=pic(n,p+v*(b-t)*.6,1080,628,cam=c,z=z*(1+.05*(b-t))+.25*(1-u),dx=dx*.5,dy=dy*.5);s=int((1-u)*1080)*(-1)**j;a=np.roll(a,s,1)
        if s>0:a[:,:s]=0
        elif s<0:a[:,s:]=0
        if s:a=cv2.blur(a,(abs(s)//6+1,1))
        o[y+6:y+634]=a
    return o
PL=[('eyes',(.60,.40,1.5),20,9),('cyb',(.585,.42,1.15),3,5),('gun2',(.42,.45,1.1),50,8),('snipe',(.52,.5,1),28,4),('face',(.70,.5,1),50,16),('swing',(.68,.5,1),16,6),('walk',(.33,.5,1.1),20,20),('hand',(.62,.5,1),20,14),('scream',(.58,.5,1),17,14),('yell',(.6,.5,1),6,12)]
IN=(.585,.42),(.60,.40),(.33,.50),(.42,.42),(.42,.40),(.55,.36),(.50,.40),(.50,.42),(.50,.60),(.5,.4)   # where the next picture sits
def pip(b):               # picture inside picture inside picture: one continuous dive
    q=0.
    for i in range(len(PIP)-1):
        if b>=PIP[i]:q=i+(.18*cl((b-PIP[i])/(PIP[i+1]-PIP[i]))+.82*io((b-PIP[i])/(PIP[i+1]-PIP[i]),3.2))
    k=min(int(q),len(PL)-1);u=q-k;R=.20;o=None;S=(1/R)**u
    def lay(j,s,cx,cy,back):
        n,c,p,v=PL[j];w,h=int(W*s),int(H*s)
        a=pic(n,p+v*max(0,b-PIP[j]+1.2)*.9,cam=c,z=1.05,flow=(j==k and u<.4))
        M=np.array([[s,0,cx-W/2*s],[0,s,cy-H/2*s]],np.float32);x=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_AREA if s<.5 else 1);m=cv2.warpAffine(np.ones((H,W),np.float32),M,(W,H))[...,None]
        if back is None:return x
        d=cv2.warpAffine(np.ones((H,W),np.float32),np.array([[s*1.022,0,cx-W/2*s*1.022],[0,s*1.0125,cy-H/2*s*1.0125]],np.float32),(W,H))[...,None];sh=cv2.GaussianBlur(cv2.resize(d,(135,240)),(0,0),5);sh=cv2.resize(sh,(W,H))[...,None];y=back*(1-.65*sh);y=y*(1-d)+235*d;return y*(1-m)+x*m
    # camera flies so that the inner window fills the screen at u=1
    ix,iy=IN[k][0]*W,IN[k][1]*H;px=ix+(W/2-ix)*(S*R-R)/(1-R) if u else ix;py=iy+(H/2-iy)*(S*R-R)/(1-R) if u else iy
    cx=px-(ix-W/2)*S;cy=py-(iy-H/2)*S;o=lay(k,S,cx,cy,None)
    if k+1<len(PL):
        o=lay(k+1,S*R,px,py,o)
        if k+2<len(PL) and S*R>.35:jx,jy=IN[k+1];o=lay(k+2,S*R*R,px+(jx*W-W/2)*S*R,py+(jy*H-H/2)*S*R,o)
    sp=abs(math.log(S*R/R+1e-9)) if u else 0
    return o
@functools.lru_cache(8)
def _m(i,key):return None
def sil(p,z=1,dx=0,dy=0,r=0,cam=(.76,.5,1.0),person=False):   # boxer silhouette mask from the bright gym
    a=grab_('box',int(round(cl(p,1,251))),W,H,*cam[:2],cam[2]*z,r,dx,dy);y=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32);y=cv2.GaussianBlur(y,(0,0),2.0)
    m=np.clip((74-y)/34,0,1)
    if person:
        b=(cv2.resize(m,(270,480))>.5).astype(np.uint8);b=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((5,5),np.uint8));n,L,st,_=cv2.connectedComponentsWithStats(b);best=max(range(1,n),key=lambda q:st[q,4]*(1 if L[int(480*.62):,150:260].__eq__(q).any() else .1));k=(L==best).astype(np.uint8);k=cv2.dilate(cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((17,17),np.uint8)),np.ones((3,3),np.uint8));m=m*cv2.resize(cv2.GaussianBlur(k.astype(np.float32),(0,0),1.2),(W,H));m=np.maximum(m,(cv2.resize(cv2.erode(k,np.ones((7,7),np.uint8)).astype(np.float32),(W,H))))
    return a,m
def rim(m,col,w=9):e=np.clip(cv2.GaussianBlur(m,(0,0),w)*2,0,1)*(1-m);return (e**1.5)[...,None]*np.array(col,np.float32)
def firebox(b):           # the gym windows are replaced by fire: he fights inside the explosion
    p=K(b,[(32,214),(32.75,226),(33,238),(33.2,243),(33.75,247),(34,251)]);z,dx,dy,r=fx(b);_,m=sil(p,z*1.02,dx,dy,r)
    bg=np.maximum(pic('weld',K(b,[(32,30),(34,75)]),z=1.3+.1*(b-32),dx=-dx,dy=-dy),pic('boom',K(b,[(32,16),(33,19),(33.01,16),(34,20)]),cam=(.5,.62,1.7),z=1.0+.12*(b-32))*.95);bg=np.clip(bg*np.array([.55,.9,1.15],np.float32)*1.1,0,255)
    m=m[...,None];return bg*(1-m)+bg*.05*m+rim(m[...,0],(40,110,255),7)*.55
BGS=[('bot',28,16),('boom',15,5),('charge',68,20),('storm',58,6),('sparkb',8,22),('torch',36,20)]
PUN=[(40,40.75,234,245),(40.75,41.5,236,251),(41.5,42,235,246),(42,42.75,234,248),(42.75,43.5,236,251),(43.5,44,234,245)]
@functools.lru_cache(20)
def cmask(p):return cv2.imread(f'cm/{p}.png',0).astype(np.float32)/255
def man(q,z,dx,dy,r):     # cut-out boxer: mask, and a lit version of his jacket
    q=cl(q,234,251);p=int(round(q));c,s=math.cos(r)*z,math.sin(r)*z;M=np.array([[c,-s,540-c*540+s*1150+dx],[s,c,1150-s*540-c*1150+dy]],np.float32)
    m=cv2.warpAffine(cmask(p),M,(W,H),borderMode=cv2.BORDER_REPLICATE);a=cv2.warpAffine(grab_('box',p,W,H,.76,.5,1.0),M,(W,H),borderMode=cv2.BORDER_REPLICATE).astype(np.float32);return m,a
def cutout(b):            # he stays, the worlds behind him change on every punch
    k=max(i for i,t in enumerate(CUTBG) if b>=t);t=CUTBG[k];n,p,v=BGS[k];z,dx,dy,r=fx(b);bg=pic(n,p+v*(b-t),z=1.10+(z-1)*1.6+.12*(b-t),dx=dx*1.6,dy=dy*1.6,r=r*2);bg=np.clip(bg*1.35+10,0,255)
    a,c,p0,p1=PUN[k];u=(b-a)/(c-a);q=p0+(p1-p0)*out(u/.62,2.4) if u<.62 else p1-(p1-p0)*.35*io((u-.62)/.38);zz=1.0+.16*dec(b-t,4)+.05*u;o=bg
    if u<.35:
        for j in(4,3,2,1):m,_=man(q-j*1.7,zz,dx*.4-10*j,dy*.4,0);e=cv2.blur(m,(41,1))[...,None];o=o*(1-.17*e)
    m,a=man(q,zz,dx*.4,dy*.4,r*.5);col=((60,140,255),(255,205,130))[k%2];m3=m[...,None];ed=np.clip(m-cv2.GaussianBlur(m,(0,0),9),0,1)[...,None]*m3*2.2;body=np.clip(a*1.5-14,0,255)*np.array([1.0,.85,.8],np.float32)
    return o*(1-m3)+body*m3+ed*np.array(col,np.float32)*.95
def gunsparks(b):
    z,dx,dy,r=fx(b);t=max(x for x in(38,38.75,39.5) if b>=x);a=pic('gun1',K(b,[(38,40),(40,128)]),z=z*1.05,dx=dx,dy=dy,r=r);s=pic('floor',K(b,[(38,5),(40,75)]),z=1.2,dx=-dx);s2=pic('torch',K(b,[(38,20),(40,56)]),z=1.4);o=255-(255-a)*(255-np.maximum(s,s2*.6)*.62)/255;h=b-t
    f=dec(h,9);d=np.hypot(XX-540,YY-900);return np.clip(o+(np.exp(-d/(170+260*f))*330*f)[...,None]*np.array([.55,.82,1],np.float32),0,255)
def grid(b):
    L=['smash:60','weld:40','yell:9','face:58','box:236','boom:16','rit:70','shoot:12','cyb:8'];O=[4,0,8,2,6,1,7,3,5];o=np.zeros((H,W,3),np.float32);z,dx,dy,r=fx(b)
    for i,j in enumerate(O):
        t=GRID[i]
        if b<t:continue
        n,p=L[j].split(':');h=b-t;c=pic(n,int(p)+h*12,352,632,z=1.05+.35*dec(h,8),dx=dx*.2,dy=dy*.2);x,y=j%3*360+4,j//3*640+4;c=c+(255-c)*.45*dec(h,14);o[y:y+632,x:x+352]=c
    return o
def last(b):              # slow wind-up, dead silence, one blow
    p=K(b,[(48,204),(50.4,228),(50.72,231),(51,243),(52,245)]);z,dx,dy,r=fx(b);push=1+.10*cl((b-48)/2.7);a=pic('box',p,z=push*z,dx=dx,dy=dy,r=r,flow=b<50.6);d=np.hypot((XX-600)/700,(YY-800)/1100);v=cl((b-48)/2.4);return a*(1-.75*v*np.clip(d-.15,0,1))[...,None]*(1-.25*v if b<51 else 1.15)
def frame(b):
    if b>=CUT or 7.5<=b<8 or 31.7<=b<32:return np.zeros((H,W,3),np.float32)
    if 12<=b<14:return burst(b,12,F12,1/8)
    if 16<=b<20:return tri(b)
    if 24<=b<31.7:return pip(b)
    if 32<=b<34:return firebox(b)
    if 36<=b<38:return grid(b)
    if 38<=b<40:return gunsparks(b)
    if 40<=b<44:return cutout(b)
    if 44<=b<45:return burst(b,44,F44[:8],1/8)
    if 45<=b<46:return burst(b,45,F44[8:20],1/12)
    if b>=48:return last(b)
    return full(b)
VG=(1-.38*np.clip((((XX-540)/800)**2+((YY-960)/1300)**2),0,1.3)**1.4)[...,None]
def fin(o,i):
    b=i/FPB
    if b>=CUT:return np.zeros((H,W,3),np.uint8)
    e=max([s*math.exp(-(b-t)*9) for t,s in HIT if 0<=b-t<.6]+[0]);o=o*VG
    if e>.05:
        s=int(round(15*e));o=o.copy();o[...,2]=np.roll(o[...,2],s,1);o[...,0]=np.roll(o[...,0],-s,1)
    for t in(8,32,51):    # one graphic black/red impact frame pair
        h=(b-t)*FPB
        if -.01<=h<1.99:y=o.mean(2);y=cv2.GaussianBlur(y,(0,0),1.5);m=(y>np.percentile(y,58)).astype(np.float32)[...,None];o=m*np.array([28,20,225],np.float32) if h<1 else (1-m)*np.array([235,240,245],np.float32)*.8
    hl=cv2.resize(np.maximum(o-170,0),(135,240),interpolation=cv2.INTER_AREA);o=o+cv2.resize(cv2.GaussianBlur(hl,(0,0),5),(W,H))*.6
    if any(a<=b<c for a,c in SAFE) and not any(0<=(b-t)*FPB<1.99 for t in(8,32,51)):   # keep big bright areas down in the fast parts: no strobing, only small fire / muzzle light
        y=cv2.resize(np.clip(o,0,255),(54,96),interpolation=cv2.INTER_AREA)@np.array([.0722,.7152,.2126],np.float32)/255;v=float(np.percentile(y,80))
        if v>.33:x=np.clip(o/255,0,1);k=min(1,.86/max(v,1e-3));gm=math.log(.33)/math.log(min(v*k,.86));gm=min(gm,5.5);x=x*k;l=np.maximum(x@np.array([.0722,.7152,.2126],np.float32),1e-3)[...,None];o=255*np.clip(.5*np.power(x,gm)+.5*x*np.power(l,gm-1),0,1)
    g=np.random.default_rng(i%31).normal(0,4.2,(960,540)).astype(np.float32);return np.clip(o+cv2.resize(g,(W,H))[...,None]*(o.mean()>.5),0,255).astype(np.uint8)
SAFE=[(6.9,7.5),(8.2,14.0),(20.5,22.9),(32.3,32.9),(34,35),(36,40),(40.6,47.0),(47.4,48.6)]
def job(a):i,p=a;cv2.imwrite(p,fin(frame(i/FPB),i),[1,96]);return i
if __name__=='__main__':
    from multiprocessing import Pool
    d=sys.argv[1];os.makedirs(d,exist_ok=True);F=[round(float(x)*FPB) for x in sys.argv[2].split('+')] if len(sys.argv)==3 else range(*map(int,sys.argv[2:5]));J=[(i,f'{d}/{i:04d}.jpg') for i in F]
    with Pool(4) as pl:
        for _ in pl.imap_unordered(job,J,6 if len(J)>60 else 1):pass
    print('done',len(J))
