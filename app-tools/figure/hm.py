import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as nd
im=Image.open('in.png');K=3;B=(285,110,755,665);c=im.crop(B).resize(((B[2]-B[0])*K,(B[3]-B[1])*K),3);a=np.asarray(c).astype(float)/255;rgb=a[...,:3];al=a[...,3]>.5
lum=rgb.mean(2);sat=rgb.max(2)-rgb.min(2);dark=(lum<.40)&al
yy,xx=np.mgrid[:a.shape[0],:a.shape[1]];X=xx/K+B[0];Y=yy/K+B[1]
E=lambda cx,cy,rx,ry:((X-cx)/rx)**2+((Y-cy)/ry)**2<1
eye=E(477,366,44,37)|E(357,367,27,36)
brow=(Y>294)&(Y<310)&(((X>438)&(X<490))|((X>338)&(X<368)))&(lum>.27)
h=dark&~eye&~brow&(Y<478)&(X<582);h&=~((Y>455)&(X<520));h&=~((Y>300)&(X<322)&(Y>470))
h=nd.binary_opening(h,iterations=1);l,n=nd.label(h);s=nd.sum(h,l,range(1,n+1));h=l==(1+np.argmax(s));h=nd.binary_closing(h,iterations=3);h=nd.binary_fill_holes(h)&~eye
np.savez('hm.npz',h=h,B=B,K=K)
v=rgb.copy();v[h]=v[h]*.35+np.array([1,0,1])*.65;v[~al]=1;Image.fromarray((np.concatenate([rgb,v],1)*255).astype('uint8')[450:1140]).save('hm.png')
