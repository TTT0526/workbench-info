import numpy as np,trimesh,time,sys
from PIL import Image
from scipy import ndimage as nd
t0=time.time();z=np.load('fit.npz');q,g,v,F,N,c0=[z[k] for k in('q','g','v','F','N','c')]
N=-N;F=F[:,::-1].copy();a,o=g;n=np.array([np.sin(a),np.cos(a),0]);f=np.array([np.cos(a),-np.sin(a),0]);up=np.array([0,0,1.])
im=np.asarray(Image.open('in.png')).astype(float)/255;A=nd.binary_erosion(im[...,3]>.6,iterations=2)
# 边缘颜色往外抹，避免白边
_y,_x=np.mgrid[:1024,:1024];_br=(im[...,:3].min(2)>.55)&(im[...,:3].max(2)-im[...,:3].min(2)<.12);_zz=((_x>625)&(_y>555))|((_x<388)&(_y>545)&(_y<660)&(_x<372))|((_x>500)&(_x<545)&(_y>440)&(_y<472)&(_x+_y*1.0<1003))|((_x>655)&(_y>470)&(_y<512));_bad=nd.binary_dilation(_br&_zz,iterations=3)&_zz;A=A&~_bad
ix=nd.distance_transform_edt(~A,return_distances=False,return_indices=True);tex=im[...,:3][ix[0],ix[1]]
def cam(v):F_,sx,sy,tx,ty=q;fl=1/np.tan(np.radians(F_)/2);zz=1.9-v[...,0];return 512+512*fl*sx*v[...,1]/zz+tx,512-512*fl*sy*v[...,2]/zz+ty,zz
C=np.array([1.9,0,0]);S=(v@n-o)
# 相机深度图
m=trimesh.Trimesh(v,F,process=False);r=np.random.default_rng(2)
def sample(v,F,k):
    t=v[F];ar=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)/2;c=np.maximum(1,(ar*k+r.random(len(F))).astype(int));i=np.repeat(np.arange(len(F)),c);b=r.random((len(i),2));s=b.sum(1)>1;b[s]=1-b[s];return i,np.c_[1-b.sum(1),b]
i,w=sample(v,F,900000);p=(v[F[i]]*w[...,None]).sum(1);x,y,d=cam(p);D=np.full((512,512),9.);np.minimum.at(D,((y/2).astype(int).clip(0,511),(x/2).astype(int).clip(0,511)),d)
def look(p,nn,cc):
    x,y,d=cam(p);X=x.clip(1,1022);Y=y.clip(1,1022);c=np.stack([nd.map_coordinates(tex[...,k],[Y,X],order=1) for k in range(3)],-1)
    V=C-p;V/=np.linalg.norm(V,axis=1,keepdims=True);fa=(V*nn).sum(1);vis=d<D[(y/2).astype(int).clip(0,511),(x/2).astype(int).clip(0,511)]+.03
    w=((fa-.12)/.25).clip(0,1)*vis
    lum=cc.mean(1,keepdims=True);b=cc.copy();back=(nn@f)<0
    sh=(p[:,2]>-.12)&(p[:,2]<.13)&back&(np.abs(p@n-o)<.2)          # 背后的衣服：只有白和藏青
    b[sh]=np.where(lum[sh]>.36,np.array([[.88,.87,.88]])*(.75+.35*lum[sh]).clip(0,1),np.array([[.1,.13,.22]]))
    b=np.where((lum<.3)&(p[:,2:3]>-.1),b*1.35+.012,b);return c*w[:,None]+b*(1-w[:,None])
# 只留看得清的那一半，另一半用镜像
keep=S[F].min(1)>-.004;K=F[keep]
def tone(p):return p
def scene(R,W,dens=2.2):
    P=[];CC=[];NN=[]
    i,w=sample(v,K,W*W*dens);p=(v[K[i]]*w[...,None]).sum(1);nn=(N[K[i]]*w[...,None]).sum(1);nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9;cc=(c0[K[i]]*w[...,None]).sum(1);c=look(p,nn,cc)
    s=(p@n)-o;ok=s>-.002;p,nn,c,s=p[ok],nn[ok],c[ok],s[ok]
    p2=p-2*s[:,None]*n;n2=nn-2*(nn@n)[:,None]*n
    return np.r_[p,p2],np.r_[nn,n2],np.r_[c,c]
if __name__=='__main__':
    W=1100;p,nn,c=scene(None,W);print(len(p),time.time()-t0);ctr=n*o;ims=[]
    for az in [float(x) for x in sys.argv[2].split(',')]:
        t=np.radians(az);vd=f*np.cos(t)+n*np.sin(t);rt=np.cross(up,vd);rel=p-ctr;X=((rel@rt)/.62+1)/2*W;Y=(1-(rel[:,2]+.0)/.62)/2*W;Z=rel@vd;fr=(nn@vd)>0;L=vd*.7+rt*-.35+up*.5;L/=np.linalg.norm(L);l=(.9+.12*(nn@L)).clip(0,1.05)
        col=c*l[:,None];k=np.where(fr)[0];k=k[np.argsort(Z[k])];I=np.ones((W,W,3))*.968;I[Y[k].astype(int).clip(0,W-1),X[k].astype(int).clip(0,W-1)]=col[k];ims.append(np.asarray(Image.fromarray((I*255).clip(0,255).astype('uint8')).resize((W//2,W//2),3))[:,60:-60])
    Image.fromarray(np.concatenate(ims,1)).save(sys.argv[1]);print(time.time()-t0)
