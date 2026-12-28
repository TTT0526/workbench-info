# fire-trail plates 1920x1080: python3 prep.py ; ranges are source frames, lead = frames used to grow the trail before the shot starts
import cv2,numpy as np,os,sys
from multiprocessing import Pool
S={'i1':('43667',0,62,0,.55),'i2':('43666',184,250,6,.6),'a':('43672',0,112,0,1),'b':('43667',56,125,6,1),'c':('43670',250,320,8,1),'d':('43683',8,112,6,.8),'e':('43682',6,140,4,.75),
   'g':('43672',322,420,6,1),'h':('43667',252,300,8,1),'k':('43670',340,430,6,1),'l':('43672',456,560,6,1),'m':('43682',384,450,6,.8),'n':('43670',452,507,8,.9),'face':('43682',182,226,3,.6),'o':('43672',196,262,8,1),'p':('43667',118,186,6,1),'w':('43666',236,330,8,1)}
def go(k):
    cv2.setNumThreads(1);i,a,b,ld,amt=S[k];c=cv2.VideoCapture(f'hd/{i}.mp4');os.makedirs(f'pl/{k}',exist_ok=True);f=max(0,a-ld);c.set(1,f);T=None;dec=np.array([.80,.885,.95],np.float32)
    while f<=b:
        o,x=c.read()
        if not o:break
        x=cv2.resize(x,(1920,1080),interpolation=cv2.INTER_AREA).astype(np.float32)/255
        r=x[...,2];m=np.clip((r-.60)/.25,0,1)*np.clip((r-x[...,0]-.14)/.2,0,1);F=x*m[...,None]
        T=F if T is None else np.maximum(cv2.GaussianBlur(T,(5,5),0)*dec,F)
        if f>=a:
            g=cv2.resize(cv2.GaussianBlur(cv2.resize(T,(240,135),interpolation=cv2.INTER_AREA),(0,0),7),(1920,1080));t=T*(1-m[...,None])*amt
            y=x*1.06;y=y+t*np.array([.75,.92,1.08],np.float32)*(1-.35*y)+g*np.array([.16,.30,.55],np.float32)*amt
            y=np.where(y>.8,.8+.2*np.tanh((y-.8)/.2),y);cv2.imwrite(f'pl/{k}/{f:03d}.jpg',np.clip(y,0,1)*255.0+0,[1,95])
        f+=1
    return k,f-a
if __name__=='__main__':
    with Pool(4) as p:print(p.map(go,sys.argv[1:] or sorted(S,key=lambda k:-(S[k][2]-S[k][1])),chunksize=1))
