# WCAG general flash: pairs of opposing changes >=10% rel. luminance (darker <0.8) that happen TOGETHER over >=25% of the picture; limit 3 per second
import cv2,numpy as np,glob,sys
from multiprocessing import Pool
from tl import *
def ld(f):return cv2.resize(cv2.imread(f,cv2.IMREAD_REDUCED_COLOR_8),(54,96),interpolation=3).astype(np.float32)/255
if __name__=='__main__':
    with Pool(4) as p:V=np.array(p.map(ld,sorted(glob.glob(sys.argv[1]+'/*.jpg')),32))
    Y=np.where(V<=.04045,V/12.92,((V+.055)/1.055)**2.4)@np.array([.0722,.7152,.2126]);T=[];last=0;ref=Y[0].copy()
    # accumulate monotone change per pixel over up to 6 frames
    for i in range(1,len(Y)):
        best=0
        for k in range(1,7):
            if i-k<0:break
            d=Y[i]-Y[i-k];lo=np.minimum(Y[i],Y[i-k])<.8;u=((d>=.1)&lo).mean();v=((d<=-.1)&lo).mean()
            if max(u,v)>=.25:best=1 if u>v else -1;break
        if best and best!=last:T.append((i,best));last=best
    t=np.array([a for a,_ in T]);w=[(((t>=i)&(t<i+60)).sum()) for i in range(len(Y))];print('transitions',len(T),'max per s',max(w),'(limit 6)');print('over at beats',sorted({int(i/24) for i in range(len(Y)) if w[i]>6}));print([round(a/24,1) for a in t])
