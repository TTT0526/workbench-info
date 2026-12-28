import cv2,numpy as np;from edit import *
os.makedirs('cm',exist_ok=True);r=[]
E=lambda k:cv2.getStructuringElement(2,(k,k))
for p in range(234,252):
    a=grab_('box',p,W,H,.76,.5,1.0);s=cv2.resize(a,(540,960),interpolation=3);y=cv2.GaussianBlur(cv2.cvtColor(s,6),(0,0),1.5);m=(y<36).astype(np.uint8)
    o=cv2.morphologyEx(m,cv2.MORPH_OPEN,E(23));n,L,st,_=cv2.connectedComponentsWithStats(o);k=(L==1+st[1:,4].argmax()).astype(np.uint8)
    near=cv2.dilate(k,E(31));t=np.full(m.shape,cv2.GC_BGD,np.uint8);t[(near>0)&(y<75)]=cv2.GC_PR_BGD;t[(near>0)&(m>0)]=cv2.GC_PR_FGD;t[cv2.erode(k,E(9))>0]=cv2.GC_FGD
    cv2.grabCut(s,t,None,np.zeros((1,65)),np.zeros((1,65)),3,cv2.GC_INIT_WITH_MASK);g=((t==1)|(t==3)).astype(np.uint8);g=cv2.morphologyEx(g,cv2.MORPH_OPEN,E(11));n,L,st,_=cv2.connectedComponentsWithStats(g);g=(L==1+st[1:,4].argmax()).astype(np.uint8)
    inv,LL,st2,_=cv2.connectedComponentsWithStats(1-g)
    for q in range(1,inv):
        if st2[q,4]<2500:g[LL==q]=1
    g=np.clip((cv2.GaussianBlur(cv2.resize(g.astype(np.float32),(W,H)),(0,0),4)-.5)*3+.5,0,1);cv2.imwrite(f'cm/{p}.png',(g*255).astype(np.uint8));r.append(cv2.resize((a*.35+g[...,None]*np.array([0,120,255])*.65).astype(np.uint8),(180,320)))
cv2.imwrite('mk.jpg',np.vstack([np.hstack(r[:9]),np.hstack(r[9:])]))
