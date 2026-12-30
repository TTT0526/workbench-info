import numpy as np,trimesh,time,json
from PIL import Image
from scipy import ndimage as nd
import scipy.sparse as sp,scipy.sparse.linalg as sl
exec(open('meas.py').read().split("W=1000")[0])
X0=-.018;q[:,0]-=X0;Pv=L(v);Pv[:,0]-=X0;T0=time.time()
QC=z['q'].copy()
def cam(v):F_,sx,sy,tx,ty=QC;fl=1/np.tan(np.radians(F_)/2);zz=1.9-v[...,0];return 512+512*fl*sx*v[...,1]/zz+tx,512-512*fl*sy*v[...,2]/zz+ty,zz
def px(P):W_=n*(P[...,0:1]+X0+o)+up*P[...,1:2]+f*P[...,2:3];x,y,_=cam(W_);return x,y
qx,qy=x,y
# ---------- 原图分成几种料子 ----------
R_=im[...,:3];lum=R_.mean(2);sat=R_.max(2)-R_.min(2);yy,xx=np.mgrid[:1024,:1024];A0=nd.binary_erosion(im[...,3]>.6,iterations=2)
h=np.load('hm.npz');B=h['B'];Kh=int(h['K']);HM=h['h'].astype(np.float32)          # 刘海：3 倍精细
hmS=np.zeros((1024,1024),bool);sm3=HM[Kh//2::Kh,Kh//2::Kh];hmS[B[1]:B[1]+sm3.shape[0],B[0]:B[0]+sm3.shape[1]]=sm3>.5
r_,g_,b_=[R_[...,k] for k in range(3)]
red=A0&(r_>.5)&(g_<.33)&(b_<.36)|(A0&(r_>.38)&(r_-g_>.28)&(b_-g_<.12)&(g_<.25));navy=A0&(lum<.34)&(b_>r_+.02);dark=A0&(lum<.45)&~navy&~red
skin=A0&(r_>.55)&(r_-b_>.1)&~red;white=A0&(lum>.62)&(sat<.12)
face=nd.binary_closing(A0&(yy>250)&(yy<470)&(xx>335)&(xx<560)&~nd.binary_dilation(hmS,iterations=3),iterations=1)
E_=lambda cx,cy,rx,ry:((xx-cx)/rx)**2+((yy-cy)/ry)**2<1
face|=E_(477,366,42,35)|(E_(357,367,25,34)&A0)
hair=dark&(yy<655)&~face&~((xx>566)&(xx<628)&(yy>350)&(yy<436)&(lum>.3))&~((yy>470)&(xx>388)&(xx<630))
ear0=(xx>562)&(xx<634)&(yy>342)&(yy<444);hair&=~ear0&~nd.binary_dilation(red&(yy<370),iterations=7)
def fill(m,blur=0,er=1):
    m=nd.binary_erosion(m,iterations=er) if er else m;ii=nd.distance_transform_edt(~m,return_distances=False,return_indices=True);t=R_[ii[0],ii[1]]
    if blur:
        s=nd.gaussian_filter(t,(blur,blur,0));t=np.where(m[...,None],t,s)
    return t
PH=dict(face=fill(face,5),hair=fill(hair,0,5),white=fill(white&(yy>505)&(yy<632)&(xx>392)&(xx<540),9,6),skirt=fill(navy&(yy>628)&(yy<745),0,2),
 legR=fill(skin&(yy>735)&(yy<826)&(xx<465),2,2),legL=fill(skin&(yy>735)&(yy<834)&(xx>470),2,2),sockR=fill(white&(yy>815)&(xx<460),1,2),sockL=fill(white&(yy>815)&(xx>470),1,2),
 armL=fill(skin&(yy>490)&(yy<560)&(xx>585),2,2),armR=fill(skin&(yy>480)&(yy<550)&(xx<345),2,2),slvL=fill(A0&(yy>478)&(yy<570)&(xx>520)&(xx<600)&(white|navy)&(xx-(yy-478)*.0>520),0,1),slvR=fill(A0&(yy>478)&(yy<560)&(xx>338)&(xx<384)&(white|navy),0,1),
 neck=fill(skin&(yy>462)&(yy<500)&(xx>420)&(xx<510),2,1))
def smp(img,x,y):return np.stack([nd.map_coordinates(img[...,k],[y,x],order=1,mode='nearest') for k in range(3)],-1)
CA=np.degrees(np.arctan2(.9456-X0,1.667))
# ---------- 平滑的半径图 ----------
def rmap(u,t,r,w,nu,nt,lam,per=True,fallback=None,fw=.002):
    iu=(u*nu).astype(int)%nu if per else (u*nu).astype(int).clip(0,nu-1);it=(t*nt).astype(int).clip(0,nt-1);k=it*nu+iu;N_=nu*nt;Wt=np.bincount(k,w,N_);Rr=np.bincount(k,w*r,N_)
    m=Wt>0;val=np.zeros(N_);val[m]=Rr[m]/Wt[m];ww=np.minimum(Wt,8)/8.
    if fallback is not None:val=np.where(m,val,fallback.ravel());ww=np.where(m,ww,fw)
    D1=sp.diags([1,-2,1],[-1,0,1],shape=(nu,nu)).tolil()
    if per:D1[0,-1]=1;D1[-1,0]=1
    else:D1[0,:]=0;D1[-1,:]=0
    D2=sp.diags([1,-2,1],[-1,0,1],shape=(nt,nt)).tolil();D2[0,:]=0;D2[-1,:]=0
    A_=sp.kron(sp.eye(nt),D1.tocsr());B_=sp.kron(D2.tocsr(),sp.eye(nu));M_=sp.diags(ww+1e-6)+lam*(A_.T@A_+B_.T@B_);return sl.spsolve(M_.tocsc(),ww*val).reshape(nt,nu)
def rs(R,u,t,per=True):
    nt,nu=R.shape;Q_=np.c_[R[:,-2:],R,R[:,:2]] if per else np.pad(R,((0,0),(2,2)),mode='edge');return nd.map_coordinates(Q_,[(t*nt-.5).clip(0,nt-1),u*nu-.5+2],order=1,mode='nearest')
sst=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
# ---------- 贴图拼成一张 ----------
AT=4096;ATL=np.zeros((AT,AT,4),np.float32);ATL[...,3]=1;cur=[4,4,0];PARTS={}
def tile(img):
    H_,W_=img.shape[:2]
    if cur[0]+W_+4>AT:cur[0]=4;cur[1]+=cur[2]+6;cur[2]=0
    x,y=cur[0],cur[1];assert y+H_+4<=AT,('贴图满',y,H_)
    pad=np.pad(img if img.shape[2]==4 else np.dstack([img,np.ones((H_,W_))]),((3,3),(3,3),(0,0)),mode='edge');ATL[y-3:y+H_+3,x-3:x+W_+3]=pad;cur[0]+=W_+7;cur[2]=max(cur[2],H_)
    return lambda u,v:np.stack([(x+.5+u*(W_-1))/AT,1-(y+.5+v*(H_-1))/AT],-1)
def grid(nm,P,uvf,U=None,V=None,keep=None,flip=False):
    nt,nu=P.shape[:2]
    if U is None:V,U=np.meshgrid(np.linspace(0,1,nt),np.linspace(0,1,nu),indexing='ij')
    I=np.arange(nt*nu).reshape(nt,nu);a,b,c_,d_=I[:-1,:-1].ravel(),I[:-1,1:].ravel(),I[1:,:-1].ravel(),I[1:,1:].ravel()
    k=np.ones(len(a),bool) if keep is None else keep[:-1,:-1].ravel()|keep[1:,1:].ravel()|keep[:-1,1:].ravel()|keep[1:,:-1].ravel()
    F_=np.r_[np.c_[a,c_,b][k],np.c_[b,c_,d_][k]];F_=F_[:,::-1] if flip else F_;add(nm,P.reshape(-1,3),F_,uvf(U.ravel(),V.ravel()))
def add(nm,P,F_,uv,Nn=None):
    if Nn is None:
        key=np.round(P*20000).astype(np.int64);_,iv=np.unique(key,axis=0,return_inverse=True);iv=iv.ravel();t=P[F_];fn=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);A_=np.zeros((iv.max()+1,3));[np.add.at(A_,iv[F_[:,k]],fn) for k in range(3)];Nn=A_[iv];Nn/=np.linalg.norm(Nn,axis=1,keepdims=True)+1e-12
    u,iv=np.unique(F_,return_inverse=True);PARTS.setdefault(nm,[]).append((P[u],iv.reshape(-1,3),uv[u],Nn[u]))
# ---------- 头 ----------
CH=np.array([0,.2,.0]);dq=q-CH;rq=np.linalg.norm(dq,axis=1);azq=np.degrees(np.arctan2(dq[:,0],dq[:,2]));elq=np.degrees(np.arcsin(dq[:,1]/rq))
at=lambda m:m[qy.astype(int).clip(0,1023),qx.astype(int).clip(0,1023)]
bg=(c[:,0]-c[:,1]>.28);hd=(q[:,1]>.055)&~bg&(~((np.abs(q[:,0])>.195)&(q[:,1]<.31)&(q[:,2]<.07)&(q[:,2]>-.13)))&(np.abs(q[:,0])<.27)
uu=(azq/360)%1;tt=(90-elq)/180
hs=hd&(at(hair)|~vis)&(c.mean(1)<.5)&~((azq>50)&(azq<85)&(q[:,1]<.19)&(q[:,1]>.09)&(q[:,2]>-.01)&(c.mean(1)>.3));RH=rmap(uu[hs],tt[hs],rq[hs],np.ones(hs.sum()),96,60,60.)
RH=.5*RH+.5*nd.gaussian_filter(RH,1.2,mode=('nearest','wrap'))
fc=hd&vis&at(face)&(q[:,2]>.05)
s2=np.r_[uu[fc],(-uu[fc])%1];RF=rmap(s2,np.r_[tt[fc]]*1 if 0 else np.r_[tt[fc],tt[fc]],np.r_[rq[fc],rq[fc]],np.ones(2*fc.sum()),96,60,14.,fallback=.5*(RH+RH[:,::-1])*.87,fw=.02)
def star(R,az,el,off=0):a_=np.radians(az);e_=np.radians(el);r=rs(R,(az/360)%1,(90-el)/180)+off;return CH+np.stack([np.sin(a_)*np.cos(e_)*r,np.sin(e_)*r,np.cos(a_)*np.cos(e_)*r],-1)
def refl(az,lo,hi):# 看不到的方位折回看得到的范围
    s=hi-lo;k=(az-lo)%(2*s);return lo+np.where(k>s,2*s-k,k)
LO,HI=CA-84,CA+84
def bake(R,img,W_,H_,az0,az1,el1,el0,off=0,lo=LO,hi=HI):
    E,Z=np.meshgrid(np.linspace(el1,el0,H_),np.linspace(az0,az1,W_),indexing='ij');Z2=refl(Z,lo,hi);x,y=px(star(R,Z2,E,off));return smp(img,x,y)
E,Z=np.meshgrid(np.linspace(60,-75,560),np.linspace(-90,90,760),indexing='ij');sf=lambda Z_:smp(PH['face'],*px(star(RF,Z_,E)));t1=sf(Z);t2=sf(np.abs(Z))
# 远的那只眼睛在原图里是斜着看的：眼眶按近的眼睛画，瞳孔和高光不翻转
_e,_z=np.meshgrid(np.arange(-30,20,.5),np.arange(5,50,.5),indexing='ij');_x,_y=px(star(RF,_z,_e));_k=np.argmin(np.hypot(_x-463,_y-368));ZA,EA=_z.ravel()[_k],_e.ravel()[_k];print('瞳孔方位',ZA,EA)
wi=1-sst(np.hypot((Z+ZA)/8.3,(E-EA)/12.2),.86,1.0);t3=sf(Z+2*ZA);wm=1-sst(Z,-9,-1);t=t1*(1-wm[...,None])+t2*wm[...,None];t=t*(1-wi[...,None])+t3*wi[...,None];uvf=tile(t);E,Z=np.meshgrid(np.linspace(60,-75,60),np.linspace(-90,90,80),indexing='ij');grid('head',star(RF,Z,E),uvf);E,Z=np.meshgrid(np.linspace(-75,-90,5),np.linspace(-90,90,80),indexing='ij');grid('head',star(RF,Z,E),lambda u,v:uvf(u*0+.5,v*0+1.))
RB=nd.gaussian_filter(np.maximum(RH,RF+.012),1.1,mode=('nearest','wrap'));_h=sst(np.linspace(90,-90,60)[:,None],28,50);RB=RB*(1-_h)+nd.gaussian_filter(RB,(7,22),mode=('nearest','wrap'))*_h;RH=RH*(1-_h)+RB*_h
# ---------- 后脑头发 ----------
E,Z=np.meshgrid(np.linspace(90,-62,420),np.linspace(-180,180,900),indexing='ij');Zr=np.where(np.abs(Z)<100,np.abs(Z),refl(np.abs(Z),44,100));_x,_y=px(star(RH,Zr,np.maximum(E,-34)));t=smp(PH['hair'],_x,_y);t=t*(.86+.14*sst(E,-40,20))[...,None];uvf=tile(t);E,Z=np.meshgrid(np.linspace(90,-62,52),np.linspace(-180,180,97),indexing='ij');Ph=star(RH,Z,E);kp=(np.abs(Z)>66)|(E>52);grid('hair_back',Ph,uvf,keep=kp)
E,Z=np.meshgrid(np.linspace(-62,-80,5),np.linspace(-180,180,97),indexing='ij');grid('hair_back',star(RH,Z,E)*[1,1,1]+[0,.012,0],lambda u,v:uvf(u,v*0+1.),keep=np.abs(Z)>66)
# ---------- 刘海和鬓角：一层有厚度的头发 ----------
def hmask(x,y):return nd.map_coordinates(HM,[(y-B[1])*Kh,(x-B[0])*Kh],order=1,mode='nearest')
Wb,Hb=1000,760;ea,eb=66,-52;E,Z=np.meshgrid(np.linspace(ea,eb,Hb),np.linspace(-86,86,Wb),indexing='ij');hz=-47.
Zs=np.where(Z<hz,-Z*1.0,Z);x,y=px(star(RB,Z,E,.012));x2,y2=px(star(RB,-Z,E,.012));m1=hmask(x,y);m2=hmask(x2,y2);_Py=star(RB,Z,E,.012)[...,1];hzz=-11.-32*sst(_Py,.213,.24);wB=sst(Z,hzz-5,hzz+4);m=m1*wB+m2*(1-wB);m[(E>47)]=1
aZ=np.abs(Z);m=np.maximum(m,np.maximum(1-sst(Z,-10,-4),sst(Z,24,29))*sst(_Py,.255,.275));m=np.maximum(m,(1-sst(Z,-35,-30))*sst(_Py,.19,.205));m=np.maximum(m,sst(aZ,52,56)*sst(_Py,.14,.16));m=m*(1-sst(aZ,69,72)*(1-sst(_Py,.18,.195)));m=nd.gaussian_filter(m,5.5);wC=sst(Z,-34,-22);wC=np.minimum(wC,wB);col=smp(PH['hair'],x,y)*wC[...,None]+smp(PH['hair'],x2,y2)*(1-wC[...,None])
uvb=tile(np.dstack([col,np.clip((m-.5)*3+.5,0,1)]))
gz,ge=150,130;E,Z=np.meshgrid(np.linspace(ea,eb,ge),np.linspace(-86,86,gz),indexing='ij');mg=nd.map_coordinates(m,[(ea-E)/(ea-eb)*(Hb-1),(Z+86)/172*(Wb-1)],order=1);dt=nd.distance_transform_edt(nd.zoom((m>.5).astype(float),.25,order=1)>.5)*4/Hb*(ea-eb);dg=nd.map_coordinates(dt,[(ea-E)/(ea-eb)*(dt.shape[0]-1),(Z+86)/172*(dt.shape[1]-1)],order=1)
top=1-sst(E,38,62);edge=1-sst(dg,0,3.2);off=.004+.013*top-.0085*edge*top+.0035*top*np.sin(np.radians(Z)*26+np.sin(E*.07)*1.5)*(1-edge)
side=sst(np.abs(Z),70,86);off=off-.012*side;grid('bangs',star(RB,Z,E,off),uvb,keep=mg>.2);dkb=tile(np.tile(np.array([[[.09,.06,.05]]]),(4,4,1)));_uv=uvb
m_in=np.dstack([col*.7,np.clip((m-.5)*3+.5,0,1)])[::3,::3];uvi=tile(m_in);grid('bangs',star(RB,Z,E,off-.0055),uvi,keep=mg>.2,flip=True)
exec(open('parts2.py').read())
