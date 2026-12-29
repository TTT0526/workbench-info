# TUTTI (beats 56-60): the frame splits on the beat until four instruments play side by side. Built from frames that already exist.   python tutti.py FRAMES_DIR
import sys,os,cv2,numpy as np
src=sys.argv[1];H,W=810,1080;SPB=30*60/128.;G0,G1=788,900;GAP=5;os.makedirs(os.path.join(src,'tutti'),exist_ok=True)
def load(tag,g):
    for k in list(range(0,200))+[-i for i in range(1,200)]:
        p=os.path.join(src,tag,f'{g-k:04d}.jpg')
        if os.path.exists(p):
            x=cv2.imread(p);return x if x.shape[:2]==(H,W) else cv2.resize(x,(W,H),interpolation=cv2.INTER_AREA)
    return np.zeros((H,W,3),np.uint8)
def crop(x,w,h,z=1.):
    s=max(w/W,h/H)*z;y=cv2.resize(x,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_LINEAR);a=(y.shape[0]-h)//2;b=(y.shape[1]-w)//2;return y[a:a+h,b:b+w]
sm=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)));KK=[56,57,58,58.75,59.5]
for g in range(G0,G1):
    b=g/SPB;n=g-G0;pk=sum(np.exp(-(b-t)*7) for t in KK if b>=t);z=1+.05*pk
    a=sm((b-56)/.22);c=sm((b-57)/.22);d=sm((b-58)/.22)                         # the three cuts
    F=np.zeros((H,W,3),np.uint8);xs=int(round(W-W/2*a));ys=int(round(H/2*c));yl=int(round(H-H/2*d))
    br=load('brass',g);dr=load('drum',min(113+n,185));ky=load('keys',min(506+n,580));st=load('strings',min(619+n,692))
    F[ys+(GAP if c>0 else 0):,xs+(GAP if a>0 else 0) if a>0 else 0:]=crop(br,W-(xs+GAP if a>0 else 0),H-(ys+GAP if c>0 else 0),z) if a>0 else br
    if a>0 and xs-0>GAP:
        wl=W//2-GAP;F[:yl-(GAP if d>0 else 0),xs-W//2:xs-W//2+wl][:, max(0,W//2-xs):]=crop(dr,wl,yl-(GAP if d>0 else 0),z)[:, max(0,W//2-xs):] if xs-W//2>=0 else crop(dr,wl,yl-(GAP if d>0 else 0),z)[:,W//2-xs:][:, :0] if False else crop(dr,wl,yl-(GAP if d>0 else 0),z)[:, max(0,W//2-xs):]
    if c>0 and ys>GAP:F[:ys-GAP,W//2+GAP:]=crop(ky,W//2-GAP,H//2-GAP,z)[H//2-GAP-(ys-GAP):,:]
    if d>0 and H-yl>GAP:F[yl+GAP:,:W//2-GAP]=crop(st,W//2-GAP,H//2-GAP,z)[:H-yl-GAP,:]
    cv2.imwrite(os.path.join(src,'tutti',f'{g:04d}.jpg'),F,[1,95])
print('tutti done')
