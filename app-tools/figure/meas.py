import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
exec(open('doll.py').read().split("# 只留看得清")[0])
L=lambda p:np.c_[(p@n)-o,p[:,2],(p@f)]
P=L(v);print('范围',P.min(0).round(3),P.max(0).round(3))
i,w=sample(v,F,1500000);p=(v[F[i]]*w[...,None]).sum(1);x,y,d=cam(p);vis=d<D[(y/2).astype(int).clip(0,511),(x/2).astype(int).clip(0,511)]+.02;c=np.stack([nd.map_coordinates(tex[...,k],[y.clip(1,1022),x.clip(1,1022)],order=1) for k in range(3)],-1);cc=(c0[F[i]]*w[...,None]).sum(1);c=np.where(vis[:,None],c,cc);q=L(p)
W=1000;out=[]
for ax,sg,nm in((0,2,'front'),(2,0,'side')):
    I=np.ones((W,W,3));o_=np.argsort(q[:,sg]);X=((q[:,ax]+.6)/1.2*W).astype(int).clip(0,W-1);Y=((.6-q[:,1])/1.2*W).astype(int).clip(0,W-1);I[Y[o_],X[o_]]=c[o_]
    J=Image.fromarray((I*255).clip(0,255).astype('uint8'));dr=ImageDraw.Draw(J)
    for k in range(-5,6):
        t=(k/10+.6)/1.2*W;dr.line([(t,0),(t,W)],fill=(0,160,255));dr.text((t+2,2),f'{k/10}',fill=(255,0,0));t=(.6-k/10)/1.2*W;dr.line([(0,t),(W,t)],fill=(0,160,255));dr.text((2,t+2),f'{k/10}',fill=(255,0,0))
    out.append(np.asarray(J))
Image.fromarray(np.concatenate(out,1)).save('meas.png');Ci=L(C[None])[0];print('相机',Ci)
