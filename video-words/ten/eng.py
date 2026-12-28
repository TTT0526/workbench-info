# eng.py - solid type in real 3D space (flat shaded, skia). Films import this and set PAL / FONT.
# TIME. - every line gets its own real 3D space. python3 sp.py OUT [b1+b2+.. | f0 f1]   time unit = beats (110 bpm)
import os
os.environ['OPENBLAS_NUM_THREADS']=os.environ['OMP_NUM_THREADS']='1'
import skia,numpy as np,math,sys,os,random
from math import sin,cos,pi,exp
from functools import lru_cache
from multiprocessing import Pool

from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
W,H=1080,1920;NEAR=.12
hexc=lambda h:skia.Color(int(h[:2],16),int(h[2:4],16),int(h[4:],16))
mixc=lambda a,b,t:skia.Color(*[int(round(f(a)+(f(b)-f(a))*min(1,max(0,t)))) for f in(skia.ColorGetR,skia.ColorGetG,skia.ColorGetB)])
cl=lambda x,a=0,b=1:min(b,max(a,x))
sm=lambda t,a,b:(lambda u:u*u*(3-2*u))(cl((t-a)/(b-a)))
eo=lambda t,a,b,p=4:1-(1-cl((t-a)/(b-a)))**p
ei=lambda t,a,b,p=3:cl((t-a)/(b-a))**p
def spr(t,k=7,w=22):return 0 if t<0 else exp(-t*k)*cos(t*w)
class P_:LIGHT=hexc('F0EADC');DARK=hexc('171513');LITE=.55;FONT='anton.ttf';SIDE=(.56,.26)
HERE=os.path.dirname(os.path.abspath(__file__))
@lru_cache(None)
def face(f):
    t=TTFont(f'{HERE}/fonts/{f}')
    if 'fvar' in t:
        from fontTools.varLib import instancer
        t=instancer.instantiateVariableFont(t,{a.axisTag:a.maxValue for a in t['fvar'].axes if a.axisTag=='wght'})
    gs=t.getGlyphSet();cm=t.getBestCmap();p=DecomposingRecordingPen(gs);gs[cm[72]].draw(p);cap=max(q[1] for o,a in p.value for q in a);return gs,cm,cap
@lru_cache(None)
def glyph(ch,f):
    gs,cm,CAP=face(f);p=DecomposingRecordingPen(gs);gs[cm[ord(ch)]].draw(p);C=[];cur=[]
    def seg(a,b):n=max(1,int(math.dist(a,b)/(CAP*.06)));return[(a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n) for k in range(1,n+1)]
    for op,a in p.value:
        if op=='moveTo':cur=[a[0]]
        elif op=='lineTo':cur+=seg(cur[-1],a[0])
        elif op=='qCurveTo':
            q=list(a)
            if q[-1] is None:q=q[:-1];st=((q[0][0]+q[-1][0])/2,(q[0][1]+q[-1][1])/2);q=q+[st];cur=[st]
            s=cur[-1]
            for i in range(len(q)-1):
                c=q[i];e=q[i+1] if i==len(q)-2 else((q[i][0]+q[i+1][0])/2,(q[i][1]+q[i+1][1])/2);n=max(3,min(12,int(math.dist(s,e)/(CAP*.03))));cur+=[((1-u)**2*s[0]+2*u*(1-u)*c[0]+u*u*e[0],(1-u)**2*s[1]+2*u*(1-u)*c[1]+u*u*e[1]) for u in[k/n for k in range(1,n+1)]];s=e
        elif op=='curveTo':
            s=cur[-1];c1,c2,e=a;cur+=[((1-u)**3*s[0]+3*u*(1-u)**2*c1[0]+3*u*u*(1-u)*c2[0]+u**3*e[0],(1-u)**3*s[1]+3*u*(1-u)**2*c1[1]+3*u*u*(1-u)*c2[1]+u**3*e[1]) for u in[k/12 for k in range(1,13)]]
        elif op=='closePath':
            if math.dist(cur[-1],cur[0])>1:cur+=seg(cur[-1],cur[0])[:-1]
            elif len(cur)>1:cur=cur[:-1]
            C.append(np.array(cur,float)/CAP);cur=[]
    for c in C:c[:,1]=1-c[:,1]
    big=max(C,key=lambda c:np.ptp(c[:,0])*np.ptp(c[:,1]));A=(big[:,0]*np.roll(big[:,1],-1)-np.roll(big[:,0],-1)*big[:,1]).sum()
    return [c if A>0 else c[::-1] for c in C],gs[cm[ord(ch)]].width/CAP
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
def GL(ch,dense=False,f=None):
    C,w=glyph(ch,f or P_.FONT);o=[]
    for c in C:
        if not dense:
            u=c-np.roll(c,1,0);v=np.roll(c,-1,0)-c;c=c[abs(u[:,0]*v[:,1]-u[:,1]*v[:,0])>2e-3*(np.hypot(*u.T)*np.hypot(*v.T))]
        o.append(c)
    x0=min(c[:,0].min() for c in o);x1=max(c[:,0].max() for c in o);return [c-np.array([(x0+x1)/2,.5]) for c in o],x1-x0
@lru_cache(None)
def LINE(s,gap=.055,f=None):                                  # [(char, centre x)], width ; cap height 1
    x=0;L=[]
    for ch in s:
        if ch==' ':x+=.26;continue
        w=GL(ch,False,f)[1];L.append((ch,x+w/2));x+=w+gap
    x-=gap;return [(c,a-x/2) for c,a in L],x
RECT=lambda w,h:[np.array([[-w,-h],[w,-h],[w,h],[-w,h]])/2.]
lum=lambda c:.3*skia.ColorGetR(c)+.59*skia.ColorGetG(c)+.11*skia.ColorGetB(c)
def tone(c,t):return mixc(c,P_.LIGHT,t*P_.LITE) if lum(c)<42 else mixc(c,P_.DARK,t)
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
    __slots__=('C','M','t','d','c','bk','fn','fog','bg','on','win')
    def __init__(s,C,M,t,d,c,bk=None,fn=None,fog=0,bg=0,on=None,win=None):s.C,s.M,s.t,s.d,s.c,s.bk,s.fn,s.fog,s.bg,s.on,s.win=C,M,np.asarray(t,float),d,c,bk,fn,fog,bg,on,win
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
                lit=-nw[i,1]*.55-nw[i,0]*.25*(1 if nw[i,0]>0 else -.6);wq=np.stack([a[i],r[i],r2[i],b[i]]);Q.append((-(a[i,2]+r[i,2]+b[i,2]+r2[i,2]),round((P_.SIDE[0]+lit*P_.SIDE[1])*9)/9,wq,i))
        Q.sort(key=lambda k:k[0]);run=[];last=None
        def flush():
            if run:path(cv,run,col(last))
        for _,t,q,ei_ in Q:
            q0=q
            if near:
                q=clip(q)
                if q is None:continue
            xy=cam.p(q);A=(xy[:,0]*np.roll(xy[:,1],-1)-np.roll(xy[:,0],-1)*xy[:,1]).sum()
            if A<0:xy=xy[::-1]
            if last is not None and t!=last:flush();run=[]
            last=t;run.append(xy)
            if s.win and not near:
                g=s.win(q0,ei_)
                if g:
                    flush();run=[];last=None
                    for wc,ws in g:path(cv,[cam.p(k) for k in ws],wc)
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
def text(s,M,t,h,d,c,f=None,gap=.055,**k):                             # rigid line of type, cap height h, centred on t
    return [It([q*h for q in GL(ch,False,f)[0]],M,np.asarray(t,float)+M@np.array([x*h,0,0]),d,c,**k) for ch,x in LINE(s,gap,f)[0]]
I3=np.eye(3)
def tick(b,ts,w=.16):return sum(eo(b,t,t+w*1.6,4)+.10*spr((b-t)/2.2-.03,9,30)*(b>t) for t in ts)

# ---------- render loop shared by the films
LUT=((np.arange(256)/255)**2.2).astype(np.float32);GRAIN=None
def frame(i,F):
    global GRAIN
    b0=i/F.SPB
    if b0>=F.END:return np.zeros((H,W,3),np.uint8)
    nxt=min([t for t in getattr(F,'CUTS',()) if t>b0+1e-6]+[F.END]);n=F.sub(b0) if hasattr(F,'sub') else 9
    s=skia.Surface(W,H);acc=np.zeros((H,W,3),np.float32)
    for k in range(n):
        bb=min((i+.62*k/n)/F.SPB,nxt-1e-4)
        if hasattr(F,'render'):
            a=F.render(bb,((k*.618)%1)-.5,((k*.7548)%1)-.5)
            if a is not None:acc+=LUT[a];continue
        with s as c:F.scene(c,bb)
        a=s.toarray(colorType=skia.kBGRA_8888_ColorType)[:,:,:3];acc+=LUT[a]
    a=255*(acc/n)**(1/2.2)
    if GRAIN is None:GRAIN=np.random.default_rng(2).normal(0,1.6,(H,W,1)).astype(np.float32)
    return np.clip(a+GRAIN,0,255).astype(np.uint8)
def job(a):
    i,out,mod=a
    try:cv2.imwrite(f'{out}/{i:05d}.jpg',frame(i,sys.modules[mod]),[1,95]);return 1
    except Exception:
        import traceback;print('ERR',i,traceback.format_exc()[-600:],flush=True);return 0
def main(mod='__main__'):
    F=sys.modules[mod];out=sys.argv[1];os.makedirs(out,exist_ok=True);a=sys.argv[2:]
    fr=[round(float(x)*F.SPB) for x in a[0].split('+')] if len(a)==1 else range(int(a[0]),int(a[1])) if a else range(int(F.END*F.SPB)+30)
    with Pool(4) as p:print('ok',sum(p.imap_unordered(job,[(i,out,mod) for i in fr],chunksize=1)))
