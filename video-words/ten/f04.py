# 04  RIGHT LIGHT - white letters on a white wall. Only the light makes them exist.
from eng import *
import numba as nb
SPB=3600/130;END=42;CUTS=()
F_='ArchivoBlack-Regular.ttf'
@lru_cache(None)
def hm(lines,hmax=440):
    m=np.zeros((H,W),np.uint8);L=lines.split('/');hs=[min(hmax,900/LINE(s,.07,F_)[1]) for s in L];g=64;tot=sum(hs)+g*(len(L)-1);y=(H-tot)/2
    for s,h in zip(L,hs):
        P=[np.int32(np.round((c*h+np.array([W/2+x*h,y+h/2]))*16)) for ch,x in LINE(s,.07,F_)[0] for c in GL(ch,False,F_)[0]];cv2.fillPoly(m,P,255,cv2.LINE_AA,4);y+=h+g
    return cv2.GaussianBlur(m,(0,0),1.1).astype(np.float32)/255
@nb.njit(fastmath=True,cache=True)
def shade(hm,Z,dx,dy,te,out,ox,oy):
    HH,WW=hm.shape;mx=min(1500.,Z/max(te,1e-3));gz=1/np.sqrt(1+te*te);lz=te*gz
    for y in range(HH):
        for x in range(WW):
            h0=hm[y,x]*Z;x1=min(x+2,WW-1);x0=max(x-2,0);y1=min(y+2,HH-1);y0=max(y-2,0)
            gx=(hm[y,x1]-hm[y,x0])*Z*.25;gy=(hm[y1,x]-hm[y0,x])*Z*.25;n=1/np.sqrt(1+gx*gx+gy*gy)
            lam=(-gx*dx*gz-gy*dy*gz+lz)*n                 # light arrives from direction (dx,dy)
            t=2.+(ox+.5)*3;s=1.;lim=(Z-h0)/max(te,1e-3)
            if lim>mx:lim=mx
            while t<lim:
                a=int(x+dx*t);b=int(y+dy*t)
                if a<0 or b<0 or a>=WW or b>=HH:break
                if hm[b,a]*Z>h0+t*te+.6:s=0.;break
                t+=3.+t*.012
            out[y,x,0]=lam;out[y,x,1]=s
# (from, words, light azimuth start->end)
SC=[(0,'LOOK',-2.75,-1.95),(8,'SOME/THINGS',-.45,-1.25),(16,'ONLY/SHOW/UP',-2.9,-2.0),(24,'IN THE/RIGHT',-.35,-1.2),(32,'LIGHT.',-2.5,-.55)]
def light(b):
    t0,w,a,z=[q for q in SC if b>=q[0]][-1];u=(b-t0)/8.
    if t0==32:
        u=cl((b-32)/8.6);el=.50+.0*u;el=1.45-(1.45-.42)*eo(b,32,33.2,3)-.36*sm(b,35.5,41.2);return w,a+(z-a)*sm(b,32.4,40),el,1-sm(b,39.6,41.7)
    lo=.40;up=eo(b,t0,t0+1.4,3) if t0 else 1;dn=sm(b,t0+6.3,t0+8);el=1.52-(1.52-lo)*up*(1-dn);return w,a+(z-a)*sm(b,t0,t0+8),el,1
@lru_cache(None)
def wall():
    r=np.random.default_rng(5);n=cv2.GaussianBlur(r.normal(size=(H,W)).astype(np.float32),(0,0),1.6);n/=n.std();m=cv2.GaussianBlur(r.normal(size=(H,W)).astype(np.float32),(0,0),14);m/=m.std();return n*.011+m*.004
def render(b,ox,oy):
    w,az,el,on=light(b);az+=ox*.05;el=max(.045,el+oy*.05);dx,dy=cos(az),sin(az);h=hm(w);out=np.zeros((H,W,2),np.float32);Z=74.
    shade(h,Z,dx,dy,math.tan(min(el,1.555)),out,ox,oy);lam=out[:,:,0];s=out[:,:,1];base=sin(el)
    noon=sm(el,1.15,1.47);e=np.clip(lam/base,0,1.9)*(1-noon)+noon;s=s*(1-noon)+noon;y,x=np.mgrid[0:H,0:W].astype(np.float32);fall=1-.16*((x/W-.5)*-dx+(y/H-.5)*-dy)-.0
    warm=sm(el,1.0,.35);sun=np.array([1-.34*warm-.30*sm(el,.3,.08),1-.12*warm-.20*sm(el,.3,.08),1.0]);amb=np.array([.50,.40,.36])*(.92-.30*sm(el,.35,.08))
    k=(np.minimum(e,1.25)*s)[:,:,None]*(sun*.60)*(1.0) ;img=(amb*(.86 if True else 1)+k)*fall[:,:,None]*(1+wall()[:,:,None]*(1+1.5*warm))
    img=img/ (1.0*.60+.40)*1.0*on;return (np.clip(img,0,1)**(1/1.55)*250).astype(np.uint8)
def sub(b):return 5
if __name__=='__main__':main()
