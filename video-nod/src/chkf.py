import cv2,numpy as np,sys,os
from multiprocessing import Pool
D,a,z=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
def g(i):
    x=cv2.imread(f'{D}/{i:05d}.jpg',cv2.IMREAD_REDUCED_COLOR_8);return ((x/255.)**2.2@np.array([.0722,.7152,.2126])).astype(np.float32)
if __name__=='__main__':
    F=[i for i in range(a,z) if os.path.exists(f'{D}/{i:05d}.jpg')]
    with Pool(2) as p:L=np.stack(p.map(g,F,chunksize=40))
    ev=np.zeros(L.shape,np.int8);ref=L[0].copy();dr=np.zeros(L[0].shape,int)
    for i in range(1,len(L)):
        up=(L[i]-ref>.1)&(ref<.8);dn=(ref-L[i]>.1)&(L[i]<.8);ev[i]=((up&(dr<=0))|(dn&(dr>=0)));dr=np.where(up,1,np.where(dn,-1,dr));ref=np.where(up|dn,L[i],np.where(dr>0,np.maximum(ref,L[i]),np.where(dr<0,np.minimum(ref,L[i]),ref)))
    c=np.cumsum(ev,0);n=len(L);print('frames',len(F),'missing',z-a-len(F));print('% of screen with >3 flashes/s, per second:',[max(int(100*((c[min(i+60,n-1)]-c[i])>6).mean()) for i in range(s*60,min(s*60+60,n),10)) for s in range((n+59)//60)])
    d=np.abs(np.diff(L,axis=0)).mean((1,2));print('largest frame jumps',[(F[k+1],round(F[k+1]/32.727,2),round(float(d[k]),2)) for k in np.argsort(-d)[:8]]);print('black frames',[F[k] for k in range(n) if L[k].mean()<.0005][:1])
