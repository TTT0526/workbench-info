import numpy as np,trimesh,time
from PIL import Image
from scipy.optimize import minimize
from scipy.spatial import cKDTree
from scipy import ndimage as nd
t0=time.time();m=trimesh.load('tsr.ply',process=False)
c0=np.asarray(m.visual.vertex_colors)[:,:3]/255.;m=trimesh.Trimesh(m.vertices,m.faces,vertex_colors=np.asarray(m.visual.vertex_colors),process=False)
trimesh.smoothing.filter_taubin(m,lamb=.5,nu=.52,iterations=14)
v=np.asarray(m.vertices);F=np.asarray(m.faces);N=np.asarray(m.vertex_normals)
im=np.asarray(Image.open('in.png')).astype(float)/255;A=im[...,3]>.5
def cam(v,q):f,sx,sy,tx,ty=q;fl=1/np.tan(np.radians(f)/2);z=1.9-v[...,0];return np.stack([512+512*fl*sx*v[...,1]/z+tx,512-512*fl*sy*v[...,2]/z+ty,z],-1)
r=np.random.default_rng(1);a=m.area_faces;fi=r.choice(len(F),90000,p=a/a.sum());b=r.random((90000,2));s=b.sum(1)>1;b[s]=1-b[s];w=np.c_[1-b.sum(1),b];smp=(v[F[fi]]*w[...,None]).sum(1);sn=N[F[fi,0]]
def mask(q,S=256):
    p=cam(smp,q)/4;g=np.zeros((S,S),bool);x=p[:,0].astype(int).clip(0,S-1);y=p[:,1].astype(int).clip(0,S-1);g[y,x]=1;return nd.binary_closing(g,iterations=2)
As=np.asarray(Image.fromarray((A*255).astype('uint8')).resize((256,256)))>128
def iou(q):g=mask(q);return -((g&As).sum()/(g|As).sum())
best=minimize(iou,[38,1,1,0,0],method='Nelder-Mead',options=dict(initial_simplex=[[38,1,1,0,0],[41,1,1,0,0],[38,1.05,1,0,0],[38,1,1.05,0,0],[38,1,1,8,0],[38,1,1,0,8]],maxiter=90));q=best.x;print('对齐',-best.fun,q.round(3),time.time()-t0)
# 左右对称面
T=cKDTree(smp)
def ref(p,g):a,o=g;n=np.array([np.sin(a),np.cos(a),0]);return p-2*((p@n)-o)[...,None]*n
sub=smp[::40]
def sy(g):d,_=T.query(ref(sub,g));return np.minimum(d,.05).mean()
G=min(((sy((a,o)),a,o) for a in np.radians(np.arange(-70,71,10)) for o in(-.06,-.02,.02,.06)));g=minimize(sy,G[1:],method='Nelder-Mead').x;print('对称面 角度',np.degrees(g[0]).round(1),'偏',g[1].round(3),'误差',round(sy(g),4),time.time()-t0)
np.savez('fit.npz',q=q,g=g,v=v,F=F,N=N,c=c0)
