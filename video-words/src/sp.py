# TIME. - every line gets its own real 3D space. python3 sp.py OUT [b1+b2+.. | f0 f1]   time unit = beats (110 bpm)
import os
os.environ['OPENBLAS_NUM_THREADS']=os.environ['OMP_NUM_THREADS']='1'
import skia,numpy as np,math,sys,os,random
from math import sin,cos,pi,exp
from functools import lru_cache
from multiprocessing import Pool
from wf import glyph,PA,IN,RE,mixc,cl,sm,eo,ei,spr
W,H=1080,1920;SPB=3600/110;END=38;NEAR=.12
import cv2;cv2.setNumThreads(1)
# ---------- camera and solids. world: x right, y down, z away
def RX(a):c,s=cos(a),sin(a);return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def RY(a):c,s=cos(a),sin(a);return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def RZ(a):c,s=cos(a),sin(a);return np.array([[c,-s,0],[s,c,0],[0,0,1]])
class Cam:
    def __init__(s,eye,yaw=0,pit=0,rol=0,f=1500):s.e=np.array(eye,float);s.R=RZ(rol)@RX(pit)@RY(yaw);s.f=f
    def v(s,P):return (P-s.e)@s.R.T
    def p(s,V):return np.stack([W/2+s.f*V[:,0]/V[:,2],H/2+s.f*V[:,1]/V[:,2]],1)
def orb(T,D,yaw=0,pit=0,rol=0,f=1500):c=Cam((0,0,0),yaw,pit,rol,f);c.e=np.array(T,float)-c.R.T@np.array([0,0,D]);return c
@lru_cache(None)
def GL(ch,dense=False):
    C,w=glyph(ch);o=[]
    for c in C:
        if not dense:
            u=c-np.roll(c,1,0);v=np.roll(c,-1,0)-c;c=c[abs(u[:,0]*v[:,1]-u[:,1]*v[:,0])>2e-3*(np.hypot(*u.T)*np.hypot(*v.T))]
        o.append(c)
    x0=min(c[:,0].min() for c in o);x1=max(c[:,0].max() for c in o);return [c-np.array([(x0+x1)/2,.5]) for c in o],x1-x0
@lru_cache(None)
def LINE(s,gap=.055):                                  # [(char, centre x)], width ; cap height 1
    x=0;L=[]
    for ch in s:
        if ch==' ':x+=.26;continue
        w=GL(ch)[1];L.append((ch,x+w/2));x+=w+gap
    x-=gap;return [(c,a-x/2) for c,a in L],x
RECT=lambda w,h:[np.array([[-w,-h],[w,-h],[w,h],[-w,h]])/2.]
def tone(c,t):return mixc(c,PA,t*.55) if skia.ColorGetR(c)<60 else mixc(c,IN,t)
def path(cv,polys,col):
    b=skia.PathBuilder() if hasattr(skia,'PathBuilder') else skia.Path()
    for p in polys:b.addPolygon([skia.Point(x,y) for x,y in p.tolist()],True) if hasattr(b,'addPolygon') else b.addPoly([skia.Point(x,y) for x,y in p.tolist()],True)
    q=b.detach() if hasattr(b,'detach') else b;q.setFillType(skia.PathFillType.kWinding);cv.drawPath(q,skia.Paint(Color=col,AntiAlias=True))
def clip(V):
    o=[];n=len(V)
    for i in range(n):
        a,b=V[i],V[(i+1)%n];A,B=a[2]>NEAR,b[2]>NEAR
        if A:o.append(a)
        if A!=B:t=(NEAR-a[2])/(b[2]-a[2]);o.append(a+(b-a)*t)
    return np.array(o) if len(o)>2 else None
class It:                                              # one solid: outline, placement (matrix+offset or a bending function), depth, colours
    __slots__=('C','M','t','d','c','bk','fn','fog','bg','on')
    def __init__(s,C,M,t,d,c,bk=None,fn=None,fog=0,bg=IN,on=None):s.C,s.M,s.t,s.d,s.c,s.bk,s.fn,s.fog,s.bg,s.on=C,M,np.asarray(t,float),d,c,bk,fn,fog,bg,on
    def w(s,c,z):
        P=np.concatenate([c,np.full((len(c),1),z)],1)
        return s.fn(P) if s.fn else P@s.M.T+s.t
def solid(cv,cam,s):
    F=[cam.v(s.w(c,-s.d/2)) for c in s.C];B=[cam.v(s.w(c,s.d/2)) for c in s.C];zmin=min(min(a[:,2].min(),b[:,2].min()) for a,b in zip(F,B));zmax=max(max(a[:,2].max(),b[:,2].max()) for a,b in zip(F,B))
    if zmax<NEAR:return
    near=zmin<NEAR
    if not near:
        q=np.concatenate([cam.p(a) for a in F+B])
        if q[:,0].max()<-40 or q[:,0].min()>W+40 or q[:,1].max()<-40 or q[:,1].min()>H+40:return
    col=lambda t,c=s.c:(lambda k:mixc(k,s.bg,s.fog) if s.fog>.004 else k)(tone(c,t))
    if s.fog>.985:return
    # sides
    Q=[]
    if s.d>1e-3:
        for a,b in zip(F,B):
            r=np.concatenate([a[1:],a[:1]]);r2=np.concatenate([b[1:],b[:1]]);n=np.cross(r-a,b-a);l=np.linalg.norm(n,axis=1)+1e-12;n/=l[:,None];vis=(n*a).sum(1)<0
            nw=n@cam.R
            for i in np.where(vis)[0]:
                lit=-nw[i,1]*.55-nw[i,0]*.25*(1 if nw[i,0]>0 else -.6);Q.append((-(a[i,2]+r[i,2]+b[i,2]+r2[i,2]),round((.56+lit*.26)*9)/9,np.stack([a[i],r[i],r2[i],b[i]])))
        Q.sort(key=lambda k:k[0]);run=[];last=None
        def flush():
            if run:path(cv,run,col(last))
        for _,t,q in Q:
            if near:
                q=clip(q)
                if q is None:continue
            xy=cam.p(q);A=(xy[:,0]*np.roll(xy[:,1],-1)-np.roll(xy[:,0],-1)*xy[:,1]).sum()
            if A<0:xy=xy[::-1]
            if last is not None and t!=last:flush();run=[]
            last=t;run.append(xy)
        flush()
    # the cap that faces us
    a=F[0];nn=np.zeros(3)
    for c in F:nn+=np.cross(c,np.concatenate([c[1:],c[:1]])).sum(0)
    nn/=np.linalg.norm(nn)+1e-12;front=(nn@a.mean(0))*SGN>0
    X=F if front else B;t=.18*(1-min(1,abs(nn[2])))**.8
    if near:X=[k for k in map(clip,X) if k is not None]
    if X:path(cv,[cam.p(k) for k in X],col(t,s.c if front or s.bk is None else s.bk))
    return front
SGN=1
def draw(cv,cam,items):
    for s in sorted(items,key=lambda s:-(np.linalg.norm((s.w(np.zeros((1,2)),0)[0]-cam.e)))):
        f=solid(cv,cam,s)
        if s.on:
            for k in s.on(bool(f)):solid(cv,cam,k)
def text(s,M,t,h,d,c,**k):                             # rigid line of type, cap height h, centred on t
    return [It([q*h for q in GL(ch)[0]],M,np.asarray(t,float)+M@np.array([x*h,0,0]),d,c,**k) for ch,x in LINE(s)[0]]
I3=np.eye(3)
def tick(b,ts,w=.16):return sum(eo(b,t,t+w*1.6,4)+.10*spr((b-t)/2.2-.03,9,30)*(b>t) for t in ts)
# ---------- 1  TIME. : a dial made of the word
TK=(1.75,2.25,2.75,3.25)
def s1(cv,b):
    cv.clear(PA);k=sm(b,1.45,2.9);u=ei(b,3.35,4.02,2.4);n=tick(b,TK);d=.02+.30*eo(b,1,1.18)+.10*spr((b-1)/2.2-.02,8,26)*(b>1)
    cam=orb((2.35*(1-k),0,0),4.2+8.4*k-.12*b*(1-k),(.30*(1-k)*eo(b,.95,1.5)-.16*k),-.14*(1-k)*eo(b,.95,1.5)+.10*k)
    tilt=RX(-u*1.36);I=[]
    for r,N_,sg,h in((2.35,12,1,.82),(4.45,24,-1,.62),(6.1,30,1,.62)):
        for i in range(N_):
            a=2*pi*i/N_+sg*n*2*pi/N_;first=r<3 and i==0
            if not first and k<.02:continue
            M=tilt@RZ(a);lead=r<3 and (round(n)+i)%N_==0;c=RE if (r<3 and k>.3 and lead) else IN if r<3 else mixc(PA,IN,.30 if r<5 else .15)
            I+=text('TIME',M,tilt@np.array([r*cos(a),r*sin(a),0]),h,d*(1 if r<3 else .5),c,bg=PA,fog=0 if first else 1-sm(k,.02,.35))
    draw(cv,cam,I)
# ---------- 2  SOMETIMES IT CRAWLS : a floor to the horizon
def s2(cv,b):
    cv.clear(IN);u=eo(b,4,5.0,4);cam=Cam((0,-3.5+.25*(b-5)*.2+1.2*(1-u),-6.2),0,.52-.55*(1-u)-ei(b,9.4,10.02,2.5)*1.0,0,1500)
    z=-4.2*(1-u)-1.55+.17*(b-4);I=[];M=RX(-pi/2);y=0
    for rep in range(-1,4):
        q=z+rep*7.0
        for s,c,dz in(('SOMETIMES',PA,3.95),('IT',RE,1.95),('CRAWLS',PA,0)):
            w=LINE(s)[1];h=min(1.65,3.75/w) if s!='IT' else 1.5;zz=q+dz;fg=sm(zz,5,20)
            I+=text(s,M,(0,0,zz),h,.42,c,fog=fg,bg=IN) if s!='SOMETIMES' else [It([k*np.array([h,1.5]) for k in GL(ch)[0]],M,(x*h,0,zz),.42,c,fog=fg,bg=IN) for ch,x in LINE(s)[0]]
    draw(cv,cam,I)
# ---------- 3  THEN STOPS : a wall that runs, then does not
def s3(cv,b):
    cv.clear(PA);st=13.45;run=min(b,st)-10;u=eo(b,10,11.2,4);x=run*1.5+.35*run**2*.5;x+=.10*spr((b-st)/2.2,10,34)*(b>st)
    p=eo(b,st,st+.22,3)+.10*spr((b-st)/2.2-.05,8,24)*(b>st);cam=orb((0,0,0),9.6-.9*sm(b,10,st)+.5*p,-.44*(1-.5*p),.14*(1-.5*p)+(1-u)*.9,.12*(1-.6*p));I=[]
    w=LINE('THEN')[1]+.32
    for r in range(-7,8):
        sg=1 if r%2 else -1;yy=r*1.17;o=(sg*x+r*.7)%w
        for i in range(-4,5):
            if r==0 and b>=st:continue
            I+=text('THEN',I3,(i*w+o-w/2,yy,0),1.0,.22*(1-.4*p),IN if b<st else mixc(IN,PA,.80*p),bg=PA)
    if b>=st:I+=text('STOPS',I3,(0,0,-1.3*p),1.0+.62*p,.55*p+.1,RE,bg=PA)
    draw(cv,cam,I)
# ---------- 4  TURNS OVER : a board of tiles
def s4(cv,b):
    cv.clear(RE);u=eo(b,16,16.5,4);e=ei(b,19.2,19.77,2.4);cam=Cam((0,0,-11.2+1.2*(1-u)+.12*(b-16)),0,0);T0=RY(.30-.42*sm(b,16.2,19)+e*1.45)@RX(-.10+.14*sm(b,16.5,19));I=[];tw,th=1.0,1.42
    for r in range(-4,5):
        for c in range(5):
            dl=.115*math.hypot((c-2)*1.0,r*1.15);a=0
            for t0 in(16.95,):a+=pi*(lambda q:q*q*(3-2*q))(cl((b-t0-dl)/.62))
            a2=2*pi*(lambda q:q*q*(3-2*q))(cl((b-18.15-dl)/.75))
            M=T0@RY(a2)@RX(-a);P=T0@np.array([(c-2)*(tw+.07),r*(th+.07),-.9*abs(sin(a))-.5*abs(sin(a2/2))]);over=False
            def on(f,M=M,P=P,c=c,r=r):
                ch='TURNS'[c] if f else 'OVER.'[c];M2=M if f else M@RX(pi)
                if ch==' ':return []
                g=GL(ch)[0];s_=.98;return [It([k*s_ for k in g],M2,P+M2@np.array([0,0,-.09-.05]),.10,(PA if f else RE if r==0 else IN),bg=RE)]
            I.append(It(RECT(tw,th),M,P,.18,IN,bk=PA,bg=RE,on=on))
    draw(cv,cam,I)
# ---------- 5  REPEATS : drums
def s5(cv,b):
    cv.clear(RE);R_=2.05;e=ei(b,21.15,21.92,2.6);u=eo(b,19.75,20.3,4);pit=.20+.10*sm(b,20,21.2)+e*1.24;D=9.2-e*7.0;cam=Cam((0,-sin(pit)*D,-cos(pit)*D),0,pit);I=[];q=.62*u+(b-19.75)*.62-1.2
    for r in range(-3,4):
        t0=19.7 if r==0 else 20.5 if abs(r)==1 else 20.8 if abs(r)==2 else 21.05
        if b<t0:continue
        g=eo(b,t0,t0+.3,3);sg=1 if r%2==0 else -1;y=r*1.16*g;L,w=LINE('REPEATS');k=2*pi/4/(w+.24)
        for n in range(4):
            for ch,x in L:
                a=(n*pi/2+x*k+sg*q);M=RY(-a);z=-cos(a);col=IN if r==0 else PA
                I.append(It(GL(ch)[0],M,(R_*sin(a),y,-R_*cos(a)),.20,col,bk=mixc(RE,IN,.35),bg=RE,fog=.35*sm(z,-.1,.9)))
    draw(cv,cam,I)
# ---------- 6  RUNS OUT : a corridor, and its end
def s6(cv,b):
    cv.clear(IN);t=b-21.9;z=3*t+4.2*t**2.6;I=[];k=1-sm(b,23.55,23.97);cam=Cam((.0,0,0),.05*sin(t*2),0,.10*t*k);L,w=LINE('RUNS');s_=1.55;w=(w+.3)*s_
    for side,(Z,X,sg) in enumerate((((-1,0,0),(0,0,1),1),((1,0,0),(0,0,-1),-1),((0,-1,0),(0,0,-1),-1),((0,1,0),(0,0,1),1))):
        Z=np.array(Z,float);X=np.array(X,float);M=np.stack([X,np.cross(Z,X),Z],1);o=(z+side*.9)%w
        for n in range(-1,11):
            for ch,x in L:
                zz=n*w+sg*x*s_+w/2-o
                if zz<-.9 or zz>24:continue
                I.append(It([q*s_ for q in GL(ch)[0]],M,Z*1.32+np.array([0,0,zz]),.16,PA,bg=IN,fog=1-(1-sm(zz,4,23))*k))
    s=ei(b,22.6,24,4);I+=text('OUT',I3,(0,0,60-53.2*s),1.75,.5,RE,bg=IN,fog=1-sm(b,22.7,23.3));draw(cv,cam,I)
def sout(cv,b):
    cv.clear(IN);a=.06*spr((b-24)/2.2,7,22);cam=Cam((0,0,0),0,0);I=[]
    for i,s in enumerate(text('OUT',I3,(0,0,6.8),1.75,.5,RE,bg=IN)):
        f=max(0,b-25.15-.22*i);M=RX(-1.9*f*f)@RY(-.34*(b-24)*.35)@RZ(.5*f*f*(i-1));s.M=M;s.t=s.t+np.array([0,9*f*f*1.6,-a*6+0*f]);I.append(s)
    draw(cv,cam,I)
# ---------- 7  GO BACK : the film itself, running backwards on a wall
PAN=((s6,23.6,22.2),(s5,21.2,20.0),(s4,18.9,16.3),(s3,13.3,10.6),(s2,9,4.8),(s1,3.3,1.2));TP=(28.1,28.5,28.9,29.3,29.7,30.1);GR=((-1,-1),(1,-1),(-1,0),(1,0),(-1,1),(1,1))
def shot(fn,b,w=300):
    h=w*16//9;s=skia.Surface(w,h)
    with s as c:c.scale(w/W,w/W);fn(c,b)
    return s.makeImageSnapshot()
def goback(cv,b):
    cam=Cam((0,0,0),0,0);I=[];e=ei(b,27.55,28.15,2.5)
    for ln,(s,y) in enumerate((('GO',-.62),('BACK',.62))):
        for i,q in enumerate(text(s,I3,(0,y*1.60,7.0+26*e),1.8,.42,PA,bg=IN,fog=e)):
            t0=26+.16*(i+2*ln)
            if b<t0:continue
            v=1-eo(b,t0,t0+.14,3);q.t=q.t+np.array([0,0,-3.2*v]);q.M=RY(.18-.12*(b-26))@RX(.05);I.append(q)
    draw(cv,cam,I)
def quad(img,cv,P,cam):
    import cv2
    V=cam.v(P)
    if V[:,2].min()<NEAR:return
    q=cam.p(V).astype(np.float32);w,h=img.width(),img.height()
    m=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),q);cv.save();cv.concat(skia.Matrix.MakeAll(*[float(k) for k in m.reshape(-1)]));cv.drawImage(img,0,0,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear),skia.Paint(AntiAlias=True));cv.restore()
def s7(cv,b,imgs=None):
    cv.clear(IN)
    if b<28.2:goback(cv,b)
    if b<28.0:return
    rk=sm(b,28.1,30.6);cam=orb((0,0,7.3),7.7-.4*rk,.16-.32*rk,.05-.08*rk);x_=max(0,b-30.5);O=[]
    if b>30.45:brk(cv,b)
    for i,(fn,b0,b1) in enumerate(PAN):
        if b<TP[i]-.02:continue
        g=eo(b,TP[i]-.02,TP[i]+.42,4);gx,gy=GR[i];pos=np.array([gx*1.02,gy*1.80,7.3]);src=np.array([gx*.8,gy*1.0,.75]);c=src+(pos-src)*g
        M=RY((1-g)*1.0*gx)@RX((1-g)*-.6);
        if x_>0:f=x_/.85;c=c+np.array([gx*(6*f+3*f*f),(gy*5.0+(i%2-.5))*f,-7*f*f]);M=RY(gx*2.6*f)@RX(-1.8*f*(gy or .5))
        O.append((-c[2],i,M,c))
    for _,i,M,c in sorted(O,key=lambda k:k[0]):
        w2,h2=.94,.94*16/9*.94
        f=solid(cv,cam,It(RECT(2*w2+.09,2*h2+.09),M,c,.16,PA,bk=mixc(PA,IN,.3),bg=IN))
        if f:quad(imgs[i],cv,np.array([[-w2,-h2,-.081],[w2,-h2,-.081],[w2,h2,-.081],[-w2,h2,-.081]])@M.T+c,cam)
# ---------- 8  BREAK IT
@lru_cache(None)
def shards():
    from shapely.geometry import Polygon,MultiPoint
    from shapely.ops import voronoi_diagram
    from shapely.geometry.polygon import orient
    r=random.Random(5);cx,cy=.25,.1;P=[(cx+(.12+3.2*r.random()**1.3)*cos(a),cy+(.12+3.2*r.random()**1.2)*sin(a)) for a in [r.uniform(0,2*pi) for _ in range(85)]]
    cells=list(voronoi_diagram(MultiPoint(P),envelope=Polygon([(-6,-6),(6,-6),(6,6),(-6,6)])).geoms);out=[]
    for s,y,h in(('BREAK',-.98,1.75),('IT',.98,1.75)):
        for ch,x in LINE(s)[0]:
            C=[k*h+np.array([x*h,y]) for k in GL(ch)[0]];C.sort(key=lambda k:-Polygon(k).area);g=Polygon(C[0])
            for k in C[1:]:g=g.difference(Polygon(k))
            for ce in cells:
                q=g.intersection(ce)
                for p in getattr(q,'geoms',[q]):
                    if p.geom_type!='Polygon' or p.area<.0015:continue
                    p=orient(p,SH);c=np.array(p.centroid.coords[0]);out.append(([np.array(k.coords)[:-1]-c for k in[p.exterior,*p.interiors]],c,ch))
    rr=np.random.default_rng(3);return [(C,c,ch,rr.normal(size=3),rr.uniform(.6,1.4)) for C,c,ch in out]
SH=1
def brk(cv,b):
    t0=31.55;u=eo(b,30.5,31.0,4);cam=Cam((0,0,0),.10-.14*(b-30.5),.03,0);dt=max(0,(b-t0)/1.83)
    if b<t0:
        I=text('BREAK',I3,(0,-.98,7.6+3*(1-u)),1.75,.5,RE,bg=IN,fog=1-u)+text('IT',I3,(0,.98,7.6+3*(1-u)),1.75,.5,PA,bg=IN,fog=1-u)
    else:
        f=.62*(1-exp(-dt*11))+.42*dt+4.5*max(0,dt-.52)**2;I=[]
        for C,c,ch,ax,sp in shards():
            v=np.array([c[0]-.25,c[1]-.1,0]);r=np.linalg.norm(v)+.15;d=v/r*(.9+.5/r);p=np.array([c[0],c[1],7.6])+d*f*1.5*sp+np.array([0,0,-1])*f*(2.4/(.6+r))*sp*1.3
            M=RY(ax[0]*f*1.25)@RX(ax[1]*f*1.25)@RZ(ax[2]*f*.6);I.append(It(C,M,p,.5,PA if (ch in 'IT') else RE,bg=IN))
    draw(cv,cam,I)
def s8(cv,b):cv.clear(IN);brk(cv,b)
# ---------- 9  BEND IT : a wall that twists into a column and back
def s9(cv,b):
    cv.clear(PA);tw=1.0*sm(b,33.25,34.15)*(1-sm(b,34.25,34.98));sp=2*pi*sm(b,33.15,35.0);wv=.0;cam=Cam((0,0,-12.2+1.0*(1-eo(b,33,33.5))),0,0,0);I=[]
    for r in range(-5,6):
        s='BEND IT';sc=1.62;y0=r*1.80
        for ch,x in LINE(s)[0]:
            def fn(P,x=x,y0=y0):
                X=(P[:,0]+x)*sc;Y=P[:,1]*sc+y0;Z=P[:,2];a=sp+tw*Y*.62;return np.stack([X*np.cos(a)+Z*np.sin(a),Y,-X*np.sin(a)+Z*np.cos(a)],1)
            I.append(It(GL(ch,True)[0],None,(0,0,0),.34,RE if r==0 else IN,bk=mixc(RE,IN,.12) if r else IN,bg=PA,fn=fn))
    draw(cv,cam,I)
# ---------- 10  STILL GONE.
def s10(cv,b):
    cv.clear(PA);cam=Cam((0,0,0),0,0)
    if b<36:I=text('STILL',I3@RY(.16),(0,0,7.0+.6*(1-eo(b,35,35.3))),1.75,.5,IN,bg=PA)
    else:
        L=text('GONE.',RY(-.14),(0,0,6.6+.25*spr((b-36)/2.2,8,24)),1.75,.5,IN,bg=PA);I=[]
        for i,s in enumerate(L):
            if i==4:s.c=RE;I.append(s);continue
            e=ei(b,36.9+.25*i,36.9+.25*i+.30,2.2);s.t=s.t+np.array([0,0,55*e]);s.fog=sm(e,.25,.95);s.M=s.M@RY(1.2*e)
            if e<1:I.append(s)
    draw(cv,cam,I)
CUT=((0,s1),(4,s2),(10,s3),(16,s4),(19.75,s5),(21.9,s6),(24,sout),(26,s7),(31.5,s8),(33,s9),(35,s10))
GRAIN=None;LUT=((np.arange(256)/255)**2.2).astype(np.float32)
def frame(i):
    global GRAIN
    if i/SPB>=END:return np.zeros((H,W,3),np.uint8)
    b0=i/SPB;fn=[f for t,f in CUT if b0>=t-1e-6][-1];nxt=min([t for t,f in CUT if t>b0+1e-6]+[END])
    fast=(3.3<b0<5)|(9.4<b0<10.6)|(19.1<b0<20.2)|(21.2<b0<24)|(30.4<b0<31)|(32.4<b0<33);n=18 if fast else 9
    if 14<b0<15.95:n=2
    if 5<b0<9.3 or 24.5<b0<25.1 or 26.95<b0<27.5 or 31<b0<31.5 or 35.4<b0<35.95 or 36.4<b0<36.85:n=3
    imgs=None
    if fn is s7 and b0>28:
        imgs=[shot(f,z0+(z1-z0)*cl((b0-TP[k])/2.7)) if b0>=TP[k]-.03 else None for k,(f,z0,z1) in enumerate(PAN)]
    acc=np.zeros((H,W,3),np.float32);s=skia.Surface(W,H)
    for k in range(n):
        b=min((i+.62*k/n)/SPB,nxt-1e-4)
        with s as c:fn(c,b,imgs) if fn is s7 else fn(c,b)
        a=s.toarray(colorType=skia.kBGRA_8888_ColorType)[:,:,:3]
        acc+=LUT[a] if n>1 else a
    a=255*(acc/n)**(1/2.2)
    if GRAIN is None:GRAIN=np.random.default_rng(2).normal(0,1.5,(H,W,1)).astype(np.float32)
    return np.clip(a+GRAIN,0,255).astype(np.uint8)
def job(i):
    import cv2
    try:cv2.imwrite(f'{OUT}/{i:05d}.jpg',frame(i),[1,95]);return 1
    except Exception as e:
        import traceback;print('ERR',i,round(i/SPB,2),traceback.format_exc()[-500:],flush=True);return 0
if __name__=='__main__':
    OUT=sys.argv[1];os.makedirs(OUT,exist_ok=True);a=sys.argv[2:]
    F=[round(float(x)*SPB) for x in a[0].split('+')] if len(a)==1 else range(int(a[0]),int(a[1])) if a else range(int(END*SPB)+36)
    with Pool(4) as p:print('ok',sum(p.imap_unordered(job,F,chunksize=1)))
