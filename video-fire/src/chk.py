import cv2,numpy as np
from multiprocessing import Pool
def g(i):
    x=cv2.imread(f'out/{i:05d}.jpg',cv2.IMREAD_REDUCED_COLOR_8)[69:171];l=(x/255.)**2.2;return (l@np.array([.0722,.7152,.2126])).astype(np.float32)
if __name__=='__main__':
    with Pool(4) as p:L=np.stack(p.map(g,range(1359),chunksize=40))
    m=L.mean((1,2));d=np.abs(np.diff(L,axis=0)).mean((1,2));print('black',[i for i in range(1359) if m[i]<.0008][:1],sum(m<.0008),'frozen',sum((d<1e-6)&(m[:-1]>.001)))
    # WCAG measures flashes on the full screen incl. black bars; the window is 42% of it
    ev=np.zeros(L.shape,np.int8);ref=L[0].copy();dr=np.zeros(L[0].shape,int)
    for i in range(1,len(L)):
        up=(L[i]-ref>.1)&(ref<.8);dn=(ref-L[i]>.1)&(L[i]<.8);ev[i]=((up&(dr<=0))|(dn&(dr>=0)));dr=np.where(up,1,np.where(dn,-1,dr));ref=np.where(up|dn,L[i],np.where(dr>0,np.maximum(ref,L[i]),np.where(dr<0,np.minimum(ref,L[i]),ref)))
    c=np.cumsum(ev,0);W=np.array([((c[min(i+60,1358)]-c[i])>6).mean() for i in range(0,1300,10)]);o=np.argsort(-W)[:6];print('window area >3 flashes/s:',[(round(k/6,1),round(100*W[k])) for k in o],'of full screen max %.0f%%'%(W.max()*42.2))
