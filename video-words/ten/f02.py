# 02  LOOK TWICE - every block is two words: one from the front, another from the side
from eng import *
import numba as nb
SPB=30;END=33;CUTS=()
F_='Anton-Regular.ttf'
BG=[hexc('F4B9A7'),hexc('F4B9A7'),hexc('BFD8C2'),hexc('F2D27A'),hexc('B9C6EE'),hexc('111111')]
S_=360                                                 # letter resolution (cap height in samples)
@lru_cache(None)
def bm(ch):                                            # letter stretched to a square-ish tile: S_ tall, WD wide
    WD=int(S_*.60);C,w=GL(ch,False,F_);im=np.zeros((S_,WD),np.uint8);P=[np.round(np.stack([(c[:,0]/w+.5)*(WD-1),(c[:,1]+.5)*(S_-1)],1)*16).astype(np.int32) for c in C];cv2.fillPoly(im,P,255,lineType=cv2.LINE_AA,shift=4);
    if ch=='I':im[:]=0;im[:,int(WD*.32):int(WD*.68)]=255;im[:int(S_*.17)]=255;im[-int(S_*.17):]=255
    return (im>127).astype(np.uint8)
@lru_cache(None)
def bmr(ch):return bm(ch)[:,::-1].copy()
def E_(a):                                             # soft distance to edges for clean normals : not needed for flat shading
    return a
@nb.njit(fastmath=True,cache=True)
def cast(out,dep,A,B,R,ex,ey,ez,f,cx,hw,hh,hd,W,H,x0,x1,y0,y1,cA,cB,cT,ox,oy):
    # the solid { front letter A(x,y) } AND { side letter B(z,y) }, ray-marched with exact voxel steps
    SH,SW=A.shape
    for py in range(y0,y1):
        for px in range(x0,x1):
            u=(px+.5+ox-W/2)/f;v=(py+.5+oy-H/2)/f
            dx=R[0,0]*u+R[1,0]*v+R[2,0];dy=R[0,1]*u+R[1,1]*v+R[2,1];dz=R[0,2]*u+R[1,2]*v+R[2,2]
            t0=1e-3;t1=1e9;ax=-1
            for k in range(3):
                o=(ex-cx,ey,ez)[k];d=(dx,dy,dz)[k];h=(hw,hh,hd)[k]
                if abs(d)<1e-9:
                    if abs(o)>h:t1=-1
                    continue
                a=(-h-o)/d;b=(h-o)/d
                if a>b:a,b=b,a
                if a>t0:t0=a;ax=k
                if b<t1:t1=b
            if t0>=t1 or t0>=dep[py,px]:continue
            # voxel DDA, grid SW x SH x SW
            gx=(ex-cx+dx*t0+hw)/(2*hw)*SW;gy=(ey+dy*t0+hh)/(2*hh)*SH;gz=(ez+dz*t0+hd)/(2*hd)*SW
            vx=dx/(2*hw)*SW;vy=dy/(2*hh)*SH;vz=dz/(2*hd)*SW
            i=min(max(int(gx),0),SW-1);j=min(max(int(gy),0),SH-1);k=min(max(int(gz),0),SW-1)
            sx=1 if vx>0 else -1;sy=1 if vy>0 else -1;sz=1 if vz>0 else -1
            tx=((i+(sx>0))-gx)/vx if abs(vx)>1e-9 else 1e9;ty=((j+(sy>0))-gy)/vy if abs(vy)>1e-9 else 1e9;tz=((k+(sz>0))-gz)/vz if abs(vz)>1e-9 else 1e9
            ix=abs(1/vx) if abs(vx)>1e-9 else 1e9;iy=abs(1/vy) if abs(vy)>1e-9 else 1e9;iz=abs(1/vz) if abs(vz)>1e-9 else 1e9
            t=0.
            while True:
                if A[j,i] and B[j,k]:
                    c=cA if ax==2 else cB if ax==0 else cT
                    dep[py,px]=t0+t;out[py,px,0]=c[0];out[py,px,1]=c[1];out[py,px,2]=c[2];break
                if tx<ty and tx<tz:t=tx;tx+=ix;i+=sx;ax=0
                elif ty<tz:t=ty;ty+=iy;j+=sy;ax=1
                else:t=tz;tz+=iz;k+=sz;ax=2
                if i<0 or j<0 or k<0 or i>=SW or j>=SH or k>=SW:break
rgb=lambda c:np.array([skia.ColorGetB(c),skia.ColorGetG(c),skia.ColorGetR(c)],np.float32)

P2=[('LOVE','HATE','F6B8C6','D8262C','16161A'),('GOOD','EVIL','BFE0CB','0E6B4F','16161A'),('REAL','FAKE','F7D774','16161A','E2571E'),('WORK','PLAY','BCD0F7','1B2A6B','FF5A36'),('FEAR','HOPE','EADFCB','16161A','2C6BED'),('LOST','HOME','F2B48C','5B2333','FFF4E0')]
def word3(out,dep,w,cam,yaws,y,h,ox,oy,ca,cb,x=0,z=0,gap=1.16,pit=0):
    a,b=w;ct=ca*.45+cb*.45+18
    for n in range(4):
        hw=h*.30;px=x+(n-1.5)*h*.60*gap;R=RY(yaws[n])@RX(pit);p=np.array([px,y,z]);e=R.T@(cam.e-p);RR=cam.R@R
        q=np.array([[sx*hw,sy*h/2,sz*hw] for sx in(-1,1) for sy in(-1,1) for sz in(-1,1)])@R.T+p;v=cam.v(q)
        if v[:,2].min()<.2:continue
        s=cam.p(v);x0,x1=int(max(0,s[:,0].min()-2)),int(min(W,s[:,0].max()+3));y0,y1=int(max(0,s[:,1].min()-2)),int(min(H,s[:,1].max()+3))
        if x0<x1 and y0<y1:cast(out,dep,bm(a[n]),bmr(b[n]),RR,e[0],e[1],e[2],cam.f,0.,hw,h/2,hw,W,H,x0,x1,y0,y1,ca,cb,ct,ox,oy)
C3=lambda h:rgb(hexc(h))
turn=lambda b,t,w=.85:(lambda u:u*u*u*(u*(6*u-15)+10))(cl((b-t)/w))
def shadow(out,cam,x,y,z,w,d,a):                       # contact shadow under the block
    P=cam.p(cam.v(np.array([[x-w,y,z-d],[x+w,y,z-d],[x+w,y,z+d],[x-w,y,z+d]])));m=np.zeros((H//4,W//4),np.float32);cv2.fillPoly(m,[np.int32(P/4)],a);m=cv2.resize(cv2.GaussianBlur(m,(0,0),9),(W,H));out*=(1-m)[:,:,None]
# (start, pair, first turn, next)
SEQ=[(0,0,2.6),(6,1,7.8),(11,2,12.6),(16,3,17.0),(18,4,19.0),(20,5,21.0)]
def render(b,ox,oy):
    if b>=28.5:return None
    out=np.empty((H,W,3),np.float32);dep=np.full((H,W),1e9,np.float32)
    if b<22:
        t0,k,t1=[q for q in SEQ if b>=q[0]][-1];A,B_,bg,ca,cb=P2[k];nx=[q[0] for q in SEQ if q[0]>b]+[22];fast=t0>=16;w=.62 if fast else 1.15
        u=eo(b,t0,t0+(.35 if fast else .55),4) if t0>0 else eo(b,0,.7,4);e=ei(b,nx[0]-.3,nx[0]+.02,3)
        yaw=[(turn(b,t1+i*(.10 if fast else .20),w))*(-pi/2) for i in range(4)]
        if not fast:yaw=[y+(-pi/2)*0 for y in yaw]
        sw=.13*sin((b-t0)*.55+.4)*(1-turn(b,t1-.3,.3)*(1-turn(b,t1+1.6,.8)))
        g=turn(b,t1+.2,w+.3);c0=C3(bg);c1=c0*.62+C3(ca)*.0+C3(cb)*.0+255*.0;out[:]=c0*(1-g*.0)
        cam=orb((0,0,0),12.8-1.0*u-.05*(b-t0),sw*.0,.16*sin((b-t0)*.4+.3)+.10*g*(1-g)*4)
        y=(1-u)*6*(1 if k%2 else -1)-e*7*(1 if k%2 else -1)
        shadow(out,cam,0,1.6,.1,2.2*(1-abs(y)*.1),.5,.20*max(0,1-abs(y)*.5))
        word3(out,dep,(A,B_),cam,[q+.0+sw*1.0 for q in yaw],y,2.15,ox,oy,C3(ca),C3(cb))
    else:                                              # the tower: six truths, twelve words
        t=b-22;u=eo(b,22,23,4);out[:]=C3('F3ECDC');cam=orb((0,0,0),12.9+(1-u)*-3-.10*t,.0,.05+.10*sin(t*.5))
        for r,(A,B_,bg,ca,cb) in enumerate(P2):
            e=eo(b,22+.09*r,22.7+.09*r,4);y=(r-2.5)*1.52
            q=[(turn(b,24+.12*r+.05*i,.7)-turn(b,25.5+.12*(5-r)+.05*(3-i),.7)+4*turn(b,26.95+.04*r,1.4))*(-pi/2)*(1 if r%2 else 1) for i in range(4)]
            word3(out,dep,(A,B_),cam,q,y,1.36,ox,oy,C3(ca) if ca!='FFF4E0' else C3('16161A'),C3(cb) if cb!='FFF4E0' else C3('C98A2B'),x=(1-e)*(9 if r%2 else -9))
    return np.clip(out,0,255).astype(np.uint8)
def scene(cv,b):
    P_.LIGHT=hexc('F3ECDC');cv.clear(hexc('D8262C'));u=eo(b,28.5,29,4);cam=orb((0,0,0),8.6-.12*(b-28.5),.22-.10*(b-28.5),.06);I=[]
    for s,t0,y,h in(('IT',28.5,-2.72,1.1),('DEPENDS',28.5,-1.42,1.1),('WHERE',29.5,.12,1.1),('YOU',30,1.42,1.1),('STAND.',30.5,2.72,1.1)):
        if b<t0:continue
        e=eo(b,t0,t0+.25,4);I+=text(s,I3,(0,y,-2.5*(1-e)),h,.42,hexc('F3ECDC'),f=F_,bg=hexc('D8262C'))
    draw(cv,cam,I)
def sub(b):return 5 if b>=28.5 else 8
if __name__=='__main__':main()
