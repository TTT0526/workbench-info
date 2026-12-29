# ALL AT ONCE (beats 56-60): the frame is cut on three kicks until four scenes play side by side. Built from frames that already exist.   python tutti.py FRAMES_DIR
import sys,os,cv2,numpy as np
src=sys.argv[1];H,W=810,1080;SPB=30*60/128.;G0,G1=785,900;GAP=3;os.makedirs(os.path.join(src,'tutti'),exist_ok=True)
def load(tag,g):
    for k in list(range(0,200))+[-i for i in range(1,200)]:
        p=os.path.join(src,tag,f'{g-k:04d}.jpg')
        if os.path.exists(p):
            x=cv2.imread(p);return x if x.shape[:2]==(H,W) else cv2.resize(x,(W,H),interpolation=cv2.INTER_AREA)
    return np.zeros((H,W,3),np.uint8)
def put(F,img,x0,y0,x1,y1,z):
    w,h=x1-x0,y1-y0
    if w<4 or h<4:return
    s=max(w/W,h/H)*z;y=cv2.resize(img,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_LINEAR);a=(y.shape[0]-h)//2;b=(y.shape[1]-w)//2;F[y0:y1,x0:x1]=y[a:a+h,b:b+w]
sm=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)));KK=[56,57,58,58.75,59.5]
for g in range(G0,G1):
    b=g/SPB;n=max(g-788,0);pk=sum(np.exp(-(b-t)*7) for t in KK if b>=t);z=1+.05*pk
    a=sm((b-56)/.22);c=sm((b-57)/.22);d=sm((b-58)/.22);xs=int(round(W/2*a));ys=int(round(H/2*c));yl=int(round(H-H/2*d));F=np.zeros((H,W,3),np.uint8)
    put(F,load('depth',g),xs+(GAP if xs else 0),ys+(GAP if ys else 0),W,H,z)
    put(F,load('impact',min(113+n,185)),0,0,xs-GAP,yl-(GAP if d>0 else 0),z)
    put(F,load('rhythm',min(506+n,580)),W//2+GAP,0,W,ys-GAP,z)
    put(F,load('tension',min(619+n,692)),0,yl+GAP,W//2-GAP,H,z)
    cv2.imwrite(os.path.join(src,'tutti',f'{g:04d}.jpg'),F,[1,95])
print('tutti done')
