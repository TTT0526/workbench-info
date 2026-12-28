# refine mattes at plate size: remove dark smudge, cut inside the thin rim, soft edge
import cv2,numpy as np,glob,os,sys
from multiprocessing import Pool
def go(f):
    d,n=f.split('/')[1],os.path.basename(f)[:-4];x=cv2.imread(f);m=cv2.imread(f'pl/{d}_m/{n}.png',0);h,w=m.shape;L=cv2.GaussianBlur(cv2.resize(x,(w,h),interpolation=cv2.INTER_AREA).max(2),(0,0),1.2)
    a=(m>150).astype(np.uint8);g=np.zeros_like(a);H=h
    c,lab,st,_=cv2.connectedComponentsWithStats(a);a=(lab==1+np.argmax(st[1:,4])).astype(np.uint8)
    y0=int(h*.50);l=r=None
    for y in range(y0,h):
        q=np.where(a[y])[0]
        if y<h*.70 and len(q)>20:l,r=q[0],q[-1]
        if l is not None:
            p,z=(l,r) if y<h*.70 else (int(l+(y-h*.70)*.25),int(r-(y-h*.70)*.05));a[y,p:z]=1
    dark=(L<11).astype(np.uint8);dark[y0:]=0;out=1-a;k=np.ones((3,3),np.uint8)
    for _ in range(18):out=np.maximum(out,cv2.dilate(out,k)&dark)
    a=1-out;a=cv2.morphologyEx(a,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(9,9)));a=np.pad(a,40);a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(35,35)))[40:-40,40:-40]
    c,lab,st,_=cv2.connectedComponentsWithStats(a);a=(lab==1+np.argmax(st[1:,4])).astype(np.uint8)
    b=cv2.resize(a*255,(3413,1920),interpolation=cv2.INTER_CUBIC);b=cv2.GaussianBlur(b,(0,0),5);b=((b>127)*255).astype(np.uint8);b=cv2.erode(b,cv2.getStructuringElement(2,(11,11)));b=cv2.GaussianBlur(b,(0,0),2.0);os.makedirs(f'pl/{d}_r',exist_ok=True);cv2.imwrite(f'pl/{d}_r/{n}.png',b)
def sm(d):
    F=sorted(glob.glob(f'pl/{d}_r/*.png'));A=[cv2.imread(f,0) for f in F]
    for i,f in enumerate(F):cv2.imwrite(f,np.median(np.stack([A[max(i-1,0)],A[i],A[min(i+1,len(A)-1)]]),0).astype(np.uint8))
if __name__=='__main__':
    F=sorted(glob.glob('pl/det/*.jpg'))[8:]+sorted(glob.glob('pl/aim/*.jpg'))
    with Pool(4) as p:p.map(go,F);p.map(sm,['det','aim'])
