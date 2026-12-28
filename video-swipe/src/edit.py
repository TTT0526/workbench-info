# The edit. python edit.py out [f0 f1 step | list a+b+c] ; plates in p/<name>/NNN.jpg (192-frame loops), 60 fps
import cv2,numpy as np,os,sys,math,functools,bisect
from events import *
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1);HERE=os.path.dirname(os.path.abspath(__file__));W_,H_=1080,1920;NP=192
YY,XX=np.mgrid[0:H_,0:W_].astype(np.float32)
def cl(x,a=0.,b=1.):return max(a,min(b,x))
def io(u,p=2.6):u=cl(u);return u**p/(u**p+(1-u)**p)
def out(u,p=3):return 1-(1-cl(u))**p
def dec(t,k):return math.exp(-t*k) if t>=0 else 0.
AV={}
def avail(n):
    if n not in AV:AV[n]=sorted(int(f[:3]) for f in os.listdir(f'{HERE}/p/{n}') if f.endswith('.jpg'))
    return AV[n]
@functools.lru_cache(40)
def rd(n,i,q):return cv2.imread(f'{HERE}/p/{n}/{i:03d}.jpg',cv2.IMREAD_REDUCED_COLOR_2 if q else cv2.IMREAD_COLOR)
RATE=dict(ferro=.125,pins=.14,silk=.10,flute=.12,knot=.055,merc=.10,tunnel=.16,fibre=.12,twist=.11,gem=.045)
def groove(b):f=b%1;return math.floor(b)+.35*f+.65*(1-(1-f)**2.6)        # every beat gives the picture a push
def P(n,b,q=0,rate=None,lin=False):
    ph=((b if lin else groove(b))*(rate or RATE[n]))%1*NP;A=avail(n);k=bisect.bisect_right(A,ph)-1;a=A[k];c=A[(k+1)%len(A)];gap=(c-a)%NP or NP;w=((ph-a)%NP)/gap
    x=rd(n,a,q)
    if w<.08:return x
    y=rd(n,c,q);return y if w>.92 else cv2.addWeighted(x,1-w,y,w,0)
def T_(im,z=1,r=0,dx=0,dy=0,c=(540,1000)):
    if abs(z-1)<1e-3 and abs(r)<1e-3 and abs(dx)+abs(dy)<.5:return im
    M_=cv2.getRotationMatrix2D(c,math.degrees(r),z);M_[0,2]+=dx;M_[1,2]+=dy;return cv2.warpAffine(im,M_,(W_,H_),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def mirror(im):h=im[:,:540];return np.concatenate([h,h[:,::-1]],1)
def mix(a,b,m):  # b where m
    m=m[...,None] if m.ndim==2 else m;return a+(b-a)*m
f32=lambda x:x.astype(np.float32)
def pull(A,B,p0,p1,u,lag=.42,par=.34):
    """B is dragged over A by the finger going p0->p1: the edge bends around the fingertip."""
    dx,dy=p1[0]-p0[0],p1[1]-p0[1];l=math.hypot(dx,dy)+1e-6;dx/=l;dy/=l;R=540*abs(dx)+960*abs(dy);e=io(u)
    fx,fy=p0[0]+(p1[0]-p0[0])*e,p0[1]+(p1[1]-p0[1])*e
    S=(XX-540)*dx+(YY-960)*dy;q=np.abs(-(XX-fx)*dy+(YY-fy)*dx)/900.
    v=np.clip(u*(1+lag)-lag*np.minimum(q,1.)**1.25,0,1);E=v**2.6/(v**2.6+(1-v)**2.6);fr=-R-40+(2*R+80)*E
    sd=fr-S;m=np.clip(sd/2.5+.5,0,1);sh=par*2*R*E;w=np.exp(-np.maximum(sd,0)/90)*70*np.sin(np.pi*e)
    a=cv2.remap(A,XX-dx*sh,YY-dy*sh,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    nb=.55*2*R*(1-E)-w;b=cv2.remap(B,XX+dx*nb,YY+dy*nb,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    a=f32(a)*(1-.72*np.exp(-np.maximum(-sd,0)/120)*math.sin(math.pi*e))[...,None];b=f32(b)
    o=mix(a,b,m);edge=np.exp(-(sd/5.)**2)+.35*np.exp(-np.abs(sd)/38);o+=(edge*230*math.sin(math.pi*e)**.5)[...,None]*np.array([1,.96,.9],np.float32)
    return o
# ---------- finger path -------------------------------------------------
KEY=[(0,C,M,.3)]
for b,x,y,pl,mv,n in SWIPE:KEY.append((sw(b),x,y,.42))
CIR=(12.,16.);CC=(540,1000);CR=330
KEY.append((16.6,C,M,.5))
for b,x,y,pl in DIAG:KEY.append((sw(b),x,y,.44))
for b,cx,cy in CELLS:KEY.append((sw(b),180+360*cx,320+640*cy if cy!=1 else 960,.3 if b%1 else .36))
for b,x,y,pl,mv in WHIP:KEY.append((b,x,y,.36))
KEY.sort()
def cang(b):    # clock hand, starting at the bottom, 2 beats a turn, stepping on the half beats
    t=(b-12)*2;return math.floor(t)+io(t%1,2.0)*.8+.2*(t%1)
def tang(b):
    a=0
    for t in TURN:a+=io((b-(sw(t)-.4))/.4+0,2.4)
    return a
def finger(b):
    if CIR[0]<=b<CIR[1]:a=cang(b)*math.pi/2+math.pi/2;return CC[0]+CR*math.cos(a),CC[1]+CR*math.sin(a)
    if 31.95<=b<35.62:
        a=tang(b)*math.pi/2+math.pi/2;x,y=540+300*math.cos(a),960+300*math.sin(a);u=io((b-31.95)/.35);return 900+(x-900)*u,1600+(y-1600)*u
    px=(C,M)
    if b>=35.62:a=tang(35.62)*math.pi/2+math.pi/2;px=(540+300*math.cos(a),960+300*math.sin(a))
    elif b>=16:px=(540,1330)
    for t,x,y,w in KEY:
        if b>=35.62 and t<35.7:continue
        if 16<=b<35.62 and t<16:continue
        if b>=t:px=(x,y);continue
        u=(b-(t-w))/w;e=io(u);return (px[0]+(x-px[0])*e,px[1]+(y-px[1])*e) if u>0 else px
    return px
HIT=sorted([1,2,3]+[sw(e[0]) for e in SWIPE]+[12.5,13,13.5,14,14.5,15,15.5]+[sw(t) for t in TAPS]+[sw(e[0]) for e in DIAG]+[sw(e[0]) for e in CELLS]+[sw(t) for t in TURN]+[e[0] for e in WHIP]+[sw(t) for t in ZOOM])
TARGET=[(t,x,y) for t,x,y,w in KEY if t>3.9 and not 16<t<17]
def nexthit(b):i=bisect.bisect_right(HIT,b);return HIT[i-1] if i else -9
# ---------- type ---------------------------------------------------------
@functools.lru_cache(20)
def txt(s,size,sp=0):
    f=ImageFont.truetype(f'{HERE}/font.ttf',size);L=s.split('\n');w=max(f.getlength(t) for t in L);im=Image.new('L',(W_,int(size*1.08*len(L)+size*.6)));d=ImageDraw.Draw(im)
    for i,t in enumerate(L):d.text(((W_-f.getlength(t))/2,i*size*1.06),t,font=f,fill=255)
    return np.asarray(im,np.float32)/255
def text(o,s,y,size,a,z=1.):
    if a<=.01:return
    m=txt(s,size)
    if abs(z-1)>1e-3:h=m.shape[0];m=cv2.warpAffine(m,cv2.getRotationMatrix2D((540,h/2),0,z),(W_,h))
    h=m.shape[0];sh=cv2.GaussianBlur(m,(0,0),14);r=o[y:y+h];r*=(1-.6*a*np.minimum(sh*1.6,1))[...,None];r+=(255-r)*(m*a)[...,None]
def ring(o,x,y,r,th,a,fill=0,glow=.5,col=(255,255,255),arc=None):
    R=int(r+th+90);x0,x1,y0,y1=max(0,int(x)-R),min(W_,int(x)+R),max(0,int(y)-R),min(H_,int(y)+R)
    if x1<=x0 or y1<=y0 or a<=0:return
    X=XX[y0:y1,x0:x1]-x;Y=YY[y0:y1,x0:x1]-y;d=np.sqrt(X*X+Y*Y);m=np.clip(th/2-np.abs(d-r)+.7,0,1)
    if arc is not None:m=m*((np.arctan2(X,-Y)/math.tau%1)<arc)
    q=o[y0:y1,x0:x1];
    if fill:q*=(1-.35*fill*np.clip(r-d,0,1))[...,None];q+=(255-q)*(.20*fill*np.clip(r-d,0,1))[...,None]
    g=glow*np.exp(-np.abs(d-r)/22.);q*=(1-.45*a*np.exp(-np.abs(d-r)/30.))[...,None];q+=(np.array(col,np.float32)-q)*(m*a)[...,None];q+=(g*a*90)[...,None]
def cursor(o,b,sc=1.,a=1.,arc=None):
    x,y=finger(b)
    for k in range(9,0,-1):        # light trail
        u,v=finger(b-k*.022)
        if math.hypot(u-x,v-y)>12:ring(o,u,v,70*sc*(1-k*.05),3,.32*(1-k/10)*a,0,.25)
    h=b-nexthit(b);pu=dec(h,7);ring(o,x,y,(86+16*pu)*sc,10,a,1,.6)
    if arc is not None:ring(o,x,y,118*sc,8,a,0,.4,(90,190,255),arc)
    if h<.55:ring(o,x,y,(92+230*out(h/.55))*sc,5*(1-h/.55)+.5,(1-h/.55)*.8*a,0,.2)
def guide(o,b):                    # ghost of the next landing point with a closing circle, so the thumb can be on time
    for t,x,y in TARGET:
        d=t-b
        if 0<d<.95:
            fx,fy=finger(b)
            if math.hypot(fx-x,fy-y)<60:return
            a=out((.95-d)/.3)*.75;ring(o,x,y,58,4,a*.8,0,.2);ring(o,x,y,60+190*d,4,a*(1-d*.6),0,.2);return
# ---------- scenes -------------------------------------------------------
def strips_kick(o,b,times,amp=70):   # line-cut jolt on the off-beat chord stabs
    for t in times:
        h=b-sw(t)
        if 0<=h<.16:
            g=amp*(1-h/.16)**2;n=9;o=o.copy()
            for k in range(n):y0,y1=k*H_//n,(k+1)*H_//n;o[y0:y1]=np.roll(o[y0:y1],int(g*(1 if k%2 else -1)*(1+.5*math.sin(k*2.1+t))),1)
    return o
def show(n,b,t0,mir=False,z0=.13,extra=0):
    im=P(n,b);im=mirror(im) if mir else im;h=b-t0;return T_(im,1.03+z0*dec(h,4.5)+.03*max(0,h)*.6+extra,.02*math.sin(b*1.3))
def seq(b,EV,first,ft,wd,mir=False,par=.34):
    cur,ct,p=first,ft,None;pts=None
    for k,e in enumerate(EV):
        t=sw(e[0]);
        if b>=t:cur,ct,p=e[3],t,(e[1],e[2]);continue
        if b>t-wd:
            q=finger(t-wd-1e-4);u=(b-(t-wd))/wd;return pull(show(cur,b,ct,mir),show(e[3],b,t+9,mir,extra=.10*u),q,(e[1],e[2]),u,par=par)
        break
    return f32(show(cur,b,ct,mir))
ST=['knot','merc','pins','flute','gem','tunnel'];CP=['knot','silk','flute','gem','fibre','merc','twist','pins','tunnel'];TP=['tunnel','silk','gem','flute','knot','merc','fibre','pins','twist'];ZP=['merc','gem','pins','silk','flute','twist','tunnel']
def frame(b):
    cur=1.;arc=None;hide=0
    if b<4-.42:
        z=1.06+.05*sum(dec(b-k,6) for k in(0,1,2,3) if b>=k)+.02*b;o=f32(T_(P('ferro',b),z));o*=(1-.45*np.exp(-((YY-560)/330)**2))[...,None]*.92
        a=1-cl((b-3.05)/.35);text(o,'PUT YOUR\nTHUMB HERE',430,132,a,1+.05*dec(b%1,7));text(o,'then follow the beat',1195,58,a*.92)
    elif b<12:o=seq(b,SWIPE,'ferro',0,.42);o=strips_kick(o,b,(8.5,9.75,10.5+.5,11.5) if b>=8.3 else ())
    elif b<16:
        a=cang(b);k=int(a//4);u=(a%4)/4 if a<8 else 1.;A,B=[('silk','knot'),('knot','fibre')][min(k,1)]
        th=(np.arctan2(YY-CC[1],XX-CC[0])/math.tau-.25)%1;d=u-th;rr=np.hypot(XX-CC[0],YY-CC[1]);m=np.clip(d*math.tau*rr/2.5+.5,0,1)*(u>0);m=np.where(th>.995,0,m)
        ia=T_(P(A,b),1.08+.05*dec(b%.5,8),-.25*u);ib=T_(P(B,b),1.18-.10*u,.55*(1-u));sd=d*math.tau*rr;o=mix(f32(ia)*(1-.6*np.exp(-np.maximum(-sd,0)/110))[...,None],f32(ib),m)
        o+=((np.exp(-(sd/5)**2)+.3*np.exp(-np.abs(sd)/34))*190*(rr<2200)*math.sin(math.pi*cl(u*.98+.01))**.4)[...,None]
    elif b<20:
        t=b-16;im=T_(P('fibre',16*RATE['fibre']/.045+t,rate=.045,lin=True),1.08+.10*t+.02*t*t,.05*t);o=f32(im);d=np.hypot(XX-540,YY-1000);v=cl(t/3.3);rad=1500*(1-v)**1.5+70
        o*=(np.clip((rad-d)/(80+500*(1-v))+.5,0,1)**1.2)[...,None]*(1-.25*v);arc=cl((t-.4)/3.05)
        a=cl((t-.55)/.15)*(1-cl((t-3.2)/.25));text(o,'HOLD',600,190,a,1+.10*v)
        if b>=19.5:o*=0
        cur=1-.3*v
    elif b<24-.44:
        k=max(i for i,t in enumerate(TAPS) if b>=(sw(t) if i else 20));n=6;o=np.zeros((H_,W_,3),np.float32);sl=XX+(YY-960)*.18;wS=(W_+360)/n
        ims=[]
        A=f32(T_(P(ST[k-1],b),1.12)) if k else o.copy();B=f32(T_(P(ST[k],b),1.05+.14*dec(b-sw(TAPS[k]),5)));o=A
        t0=sw(TAPS[k]) if k else 20.
        for s in range(n):
            u=out((b-t0-abs(s-2.5)*.035)/.24,3.2);di=1 if (s+k)%2 else -1;x0=-180+s*wS;m=np.clip(sl-x0,0,1)*np.clip(x0+wS-sl,0,1)
            if u<=0:continue
            off=int(di*(1-u)*H_);c=np.roll(B,off,0) if abs(off)<H_ else B;vis=(YY>=off) if di>0 else (YY<H_+off);o=mix(o,c,m*vis);
            if u<.999:e=np.exp(-np.abs(YY-(off if di>0 else H_+off))/16)*m*200*(1-u);o+=e[...,None]
            o*=(1-.55*(1-out((b-t0)/.5))*(np.abs(sl-x0)<3))[...,None]
        text(o,'TAP',640,190,(1-cl((b-22.2)/.3))*.95,1+.16*dec(b-t0,8))
    elif b<27.9 and b<28-.12:o=seq(b,DIAG,'tunnel',23.5+SW,.44,True,.5);o=strips_kick(o,b,(24.5,25.25,26.75,27.75),50)
    elif b<32:
        o=np.zeros((H_,W_,3),np.float32);pop=out((b-27.88)/.3)
        for j in range(9):
            cx,cy=j%3,j//3;i=[(c[1],c[2]) for c in CELLS].index((cx,cy));t=sw(CELLS[i][0]);h=b-t;im=P(CP[i],b+i*.3,1);z=1.0+.22*dec(h,5) if h>=0 else 1.0
            w,hh=int(360/z*1.0),int(640/z);x0,y0=270-w//2,480-hh//2;c=f32(cv2.resize(im[y0:y0+hh,x0:x0+w],(352,632),interpolation=cv2.INTER_LINEAR))
            g=c.mean(2,keepdims=True)*.34
            if h<0:c=np.repeat(g,3,2)
            elif h<.3:       # colour spreads out from the fingertip
                m=np.clip((out(h/.3,2)*430-np.hypot(XX[:632,:352]-176,YY[:632,:352]-316))/14,0,1);c=g+(c-g)*m[...,None]
            ap=out((b-27.88-.03*(cx+cy))/.25);s=int(316*(1-ap));o[cy*640+4+s:cy*640+636-s,cx*360+4:cx*360+356]=c[s:632-s]
        u=io((b-31.55)/.42,2.2)
        if u>0:            # last cell swallows the screen
            x0,y0=int(724*(1-u)),int(1284*(1-u));x1,y1=int(1076+4*u),int(1916+4*u);im=f32(T_(P(CP[8],b+8*.3),1.0));ww,hh=x1-x0,y1-y0;z=max(ww/1080,hh/1920)
            r=cv2.resize(im,(W_,H_)) if u>.999 else cv2.resize(im,(max(ww,int(1080*z)),max(hh,int(1920*z))));o[y0:y1,x0:x1]=r[(r.shape[0]-hh)//2:(r.shape[0]-hh)//2+hh,(r.shape[1]-ww)//2:(r.shape[1]-ww)//2+ww]
    elif b<36-.36:
        a=tang(b);d=np.hypot(XX-540,YY-960);k=sum(b>=sw(t)-.2 for t in TURN);bnd=[0,150,300,470,680,1200];gr=[0]+[r*out((b-31.98-.05*i)/.4) for i,r in enumerate(bnd[1:-1])]+[1200];o=None
        for i in range(5):
            r0,r1=gr[i],gr[i+1]
            if r1<=r0+1:continue
            q=k-1 if (i%2==0) else k-1;n=TP[(i*2+(k if i<4 else 0))%9] if i<4 else TP[(k+8)%9] if k else 'tunnel';ang=(1 if i%2 else -1)*a*math.pi/2*(1 if i<4 else .25)
            im=f32(T_(P(n,b),1.25 if i<4 else 1.12,ang,0,0,(540,960)));m=np.clip(d-r0,0,1)*np.clip(r1-d,0,1)
            if i<4:im*=(1-.5*np.exp(-(r1-d)/14)-.35*np.exp(-np.maximum(d-r0,0)/10))[...,None];im+=(70*np.exp(-((d-r1+5)/3)**2))[...,None]
            o=im*m[...,None] if o is None else o+im*m[...,None]
    elif b<39.25:
        def one(q):return seq(q,WHIP,TP[(6+8)%9],35.5,.36,False,.6)
        mv=any(e[0]-.36<b<e[0] for e in WHIP);o=(one(b-.010)+one(b)+one(b+.010))/3 if mv else one(b)
    elif b<40:
        S_=[39.25,39.5,39.625,39.75,39.8125,39.875];k=sum(b>=s for s in S_)-1;o=f32(T_(P('knot',39.25+k*2.3),1.12*1.32**k,.35*k*(-1)**k,0,0,(540,1000)));h=b-S_[k];o*=.55+.45*dec(h,3)+.25*dec(h,20)
        if b>=39.93:o*=0
    elif b<44:
        k=max(i for i,t in enumerate(ZOOM) if b>=(sw(t) if i else 40));t0=sw(ZOOM[k]) if k else 40.;nx=(sw(ZOOM[k+1]) if k+1<7 else 44.2);u=cl((b-t0)/(nx-t0));e=io(u,1.7)
        A=f32(T_(P(ZP[k-1],b),1.0+1.5*e,.5*e)) if k else np.zeros((H_,W_,3),np.float32);R=86+1180*out(u*1.25,2.4);d=np.hypot(XX-540,YY-1000);B=f32(T_(P(ZP[k],b),.0+1.5-.45*out(u*1.2),-.4*(1-out(u))))
        m=np.clip(R-d,0,1);o=mix(A*(1-.6*np.exp(-np.maximum(d-R,0)/90))[...,None],B*(1-.55*np.exp(-np.maximum(R-d,0)/40)*(1-u))[...,None],m);o+=(np.exp(-((d-R)/6)**2)*200*(1-u))[...,None]
    else:
        u=io((b-44)/1.5,1.8);z=1.06+.05*sum(dec(b-k,6) for k in(44,45,46,47))+.10*(1-out((b-44)/3.9,2));o=f32(T_(P('ferro',b),z))*cl((b-44)/1.6)*.92;d=np.hypot(XX-540,YY-1000);R=1300*(1-u)**1.4
        o*=(1-.45*cl((b-45.5)/1.5)*np.exp(-((YY-560)/330)**2))[...,None]
        if R>4:im=f32(T_(P('tunnel',b),1.05+1.2*u,2.6*u));o=mix(o*(1-.7*np.exp(-np.maximum(d-R,0)/120))[...,None],im,np.clip(R-d,0,1));o+=(np.exp(-((d-R)/6)**2)*190)[...,None]
        a=cl((b-46.6)/.5);text(o,'PUT YOUR\nTHUMB HERE',430,132,a,1+.05*dec(b%1,7));text(o,'then follow the beat',1195,58,a*.92)
    if 3.0<b<39 and not 12<=b<23.0 and not 31.6<b<35.7:guide(o,b)
    if not 39.93<=b<40:cursor(o,b,cur,1,arc)
    return o
VG=(1-.30*(((XX-540)/760)**2+((YY-960)/1250)**2)**1.3)[...,None].clip(.45,1)
def finish(o,i):
    b=i/FPB;h=b-nexthit(b);o=o*VG
    if h<.12 and b>3.9:s=int(round(7*(1-h/.12)));o[...,0]=np.roll(o[...,0],s,1) if s else o[...,0];o[...,2]=np.roll(o[...,2],-s,1) if s else o[...,2]
    hl=cv2.resize(np.maximum(o-165,0),(270,480),interpolation=cv2.INTER_AREA);hl=cv2.resize(cv2.GaussianBlur(hl,(0,0),9),(W_,H_));o=o+hl*.55
    r=np.random.default_rng(i%24);g=cv2.resize(r.normal(0,2.2,(960,540)).astype(np.float32),(W_,H_))[...,None];return np.clip(o+g,0,255).astype(np.uint8)
def job(a):i,p=a;cv2.imwrite(p,finish(frame(i/FPB),i),[1,97]);return i
if __name__=='__main__':
    from multiprocessing import Pool
    d=sys.argv[1];os.makedirs(d,exist_ok=True);F=[round(float(x)*FPB) for x in sys.argv[2].split('+')] if len(sys.argv)==3 else range(*map(int,sys.argv[2:5]))
    J=[(i,f'{d}/{i:04d}.jpg') for i in F]
    with Pool(int(os.environ.get('NPR',12))) as pool:
        for i in pool.imap_unordered(job,J,4):pass
    print('done',len(J))
