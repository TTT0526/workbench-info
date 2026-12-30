at3=lambda k,*a:np.logical_and.reduce(a)
def vt(sel,y0,y1,cen,nu,nt,lam):# 竖着的筒：每个方位、每个高度的半径
    p=q[sel];t=(y1-p[:,1])/(y1-y0);cx,cz=cen(p[:,1]);dx=p[:,0]-cx;dz=p[:,2]-cz;return rmap((np.degrees(np.arctan2(dx,dz))/360)%1,t,np.hypot(dx,dz),np.ones(len(p)),nu,nt,lam)
def vP(R,az,y,y0,y1,cen,off=0):
    a_=np.radians(az);r=rs(R,(az/360)%1,(y1-y)/(y1-y0))+off;cx,cz=cen(y);return np.stack([cx+np.sin(a_)*r,y+0*r,cz+np.cos(a_)*r],-1)
def vbake(R,y0,y1,cen,img,W_,H_,ya,yb,lo,hi,off=0,az0=-180,az1=180):
    Y,Z=np.meshgrid(np.linspace(yb,ya,H_),np.linspace(az0,az1,W_),indexing='ij');x,y=px(vP(R,refl(Z,lo,hi),Y,y0,y1,cen,off));return smp(img,x,y),Z,Y
def cenf(sel,ks):
    p=q[sel];ys=np.linspace(*ks);cx=[];cz=[]
    for y in ys:
        k=np.abs(p[:,1]-y)<.012;a=p[k];cx.append((np.percentile(a[:,0],2)+np.percentile(a[:,0],98))/2 if len(a)>20 else np.nan);cz.append((np.percentile(a[:,2],2)+np.percentile(a[:,2],98))/2 if len(a)>20 else np.nan)
    def fx(v):v=np.array(v);k=~np.isnan(v);v=np.interp(ys,ys[k],v[k]);return nd.gaussian_filter1d(v,1.2,mode='nearest')
    cx,cz=fx(cx),fx(cz);return lambda y:(np.interp(y,ys,cx),np.interp(y,ys,cz))
L_o,H_o=CA-74,CA+74
# ---------- 上衣 ----------
isw=(np.abs(q[:,0])<.118)&(q[:,1]<.05)&(q[:,1]>-.155)&(c.mean(1)>-1)&~((q[:,2]<-.055)&(c.mean(1)<.2)&(c[:,2]<c[:,0]));y0,y1=-.152,.05;cT=lambda y:(np.zeros_like(y),np.zeros_like(y)+.03)
RT=vt(isw,y0,y1,cT,72,30,3.);NK=lambda Y:sst(Y,.0,.05)
def sP(Z,Y,off=0):
    P=vP(RT,Z,Y,y0,y1,cT,off);k=NK(Y);a_=np.radians(Z);r1=.052+off;Q_=np.stack([np.sin(a_)*r1,Y,.028+np.cos(a_)*r1],-1);s_=np.minimum(np.abs(P[...,0]),.108)*np.sign(P[...,0]);P[...,0]=s_;return P*(1-k[...,None])+Q_*k[...,None]
Y,Z=np.meshgrid(np.linspace(.05,-.15,300),np.linspace(-180,180,720),indexing='ij');x,y=px(sP(refl(Z,-26,H_o-14),Y));t=smp(PH['white'],x,y);t=np.clip(t*1.03,0,1);P=sP(Z,Y);XI=lambda y:.0445*np.clip((y+.018)/.066,0,1)**.9;XO=lambda y:np.interp(y,[-.036,-.02,.0,.02,.035,.05],[0,.034,.071,.097,.112,.12]);fr_=np.abs(Z)<90;V_=fr_&(Y>-.02)&(np.abs(P[...,0])<XI(Y)+.004);t[V_]=np.where((Y[V_]<.014)[:,None],np.array([.1,.13,.22]),np.where((Y[V_]<.0215)[:,None],np.array([.95,.94,.95]),np.array([.93,.74,.64])));uvf=tile(t)
Y,Z=np.meshgrid(np.linspace(.05,-.15,28),np.linspace(-180,180,73),indexing='ij');P=sP(Z,Y,.002);P[-1]=sP(Z[-1:],Y[-1:]+.003,-.004)[0];grid('shirt',P,uvf)
# 领子和领巾：两层布
def cloth(nm,mask,img,off,yb,ya,back=None,th=.006,W_=760,H_=360,az=100):
    ms=nd.gaussian_filter(nd.zoom(mask.astype(np.float32),2,order=1),1.6);Y,Z=np.meshgrid(np.linspace(yb,ya,H_),np.linspace(-az,az,W_),indexing='ij');x,y=px(sP(Z,Y,off));m=nd.map_coordinates(ms,[y*2,x*2],order=1);col=smp(img,x,y)
    if back is not None:xf,yf=px(sP(-Z,Y,off));wf=sst(Z,-40,-30);m=m*wf+nd.map_coordinates(ms,[yf*2,xf*2],order=1)*(1-wf);col=col*wf[...,None]+smp(img,xf,yf)*(1-wf[...,None])
    if back is not None:m,col=back(Z,Y,m,col)
    m=nd.gaussian_filter(m,3. if back is None else .8);uvf=tile(np.dstack([col,np.clip((m-.5)*3+.5,0,1)]));g1,g2=(100,64) if back is None else (200,46);Y,Z=np.meshgrid(np.linspace(yb,ya,g2),np.linspace(-az,az,g1),indexing='ij');sc=lambda A_:nd.map_coordinates(A_,[(yb-Y)/(yb-ya)*(H_-1),(Z+az)/(2*az)*(W_-1)],order=1);d_=sc(nd.distance_transform_edt(m>.5)/H_*(yb-ya));e=1-sst(d_,0,.007);mg=sc(m);grid(nm,sP(Z,Y,off-.0035*e),uvf,keep=mg>.15);uvi=tile(np.dstack([col*.6,np.clip((m-.5)*3+.5,0,1)])[::3,::3]);grid(nm,sP(Z,Y,off-th),uvi,keep=mg>.15,flip=True)
torso=(yy>468)&(yy<640)&(xx>388)&(xx<545)
NVm=nd.binary_closing(torso&(yy<548)&(xx<530)&navy,iterations=5)&~nd.binary_dilation(red,iterations=1)&torso&~nd.binary_dilation(skin&(yy<492),iterations=1);rm=nd.binary_closing(red&torso,iterations=2)
lb,k_=nd.label(NVm);NVm=lb==1+np.argmax(nd.sum(NVm,lb,range(1,k_+1)));cimg=fill(NVm|rm*0>0,0,1)
def cback(Z,Y,m,col):# 看不到的后面：水手服的方领子
    k=sst(np.abs(Z),92,102);P=sP(Z,Y);mb=((np.abs(P[...,0])<.092)&(Y>-.04)).astype(float);NVc=np.array([.1,.13,.22]);WHc=np.array([.86,.86,.88]);d_=np.minimum(.092-np.abs(P[...,0]),Y+.04);st=((d_>.008)&(d_<.0125))|((d_>.018)&(d_<.0225));cb=np.where((st&(d_>0))[...,None],WHc,NVc);return m*(1-k)+mb*k,col*(1-k[...,None])+cb*k[...,None]
def cback(Z,Y,m,col):# 水手领：前面 V 字，后面方的，两条白边跟着外沿走
    P=sP(Z,Y);X=np.abs(P[...,0]);NVc=np.array([.095,.125,.215]);WHc=np.array([.9,.9,.92]);fr_=np.abs(Z)<92;s_=np.where(Y<.02,.62,.72);df=(XO(Y)-X)*s_;di=X-XI(Y);db=np.minimum(.094-X,Y+.042);d=np.where(fr_,df,db);mm=np.where(fr_,np.minimum(df,di),db);st=((d>.0065)&(d<.0105))|((d>.0155)&(d<.0195));sh=.92+.14*sst(Y,-.03,.04);return np.clip(mm/.0022+.5,0,1),np.where(st[...,None],WHc,NVc)*sh[...,None]
cloth('collar',NVm,PH['skirt'],.0085,.05,-.06,cback,.007,2400,460,180)
cloth('scarf',rm,fill(rm,0,1),.0165,.03,-.105,None,.007,520,380,75)
# 脖子
rt=np.linspace(0,1,2);Y,Z=np.meshgrid(np.linspace(.11,.02,8),np.linspace(-180,180,33),indexing='ij');a_=np.radians(Z);P=np.stack([np.sin(a_)*.043,Y,.028+np.cos(a_)*.043],-1);x,y=px(P);t=smp(PH['neck'],np.full((8,8),470.),np.full((8,8),482.))*.93;grid('head',P,tile(t))
# ---------- 裙子 ----------
isk=(q[:,1]<-.145)&(q[:,1]>-.285)&(c.mean(1)<.33)&(np.abs(q[:,0])<.17)&(c[:,2]>c[:,0]-.02);y0,y1=-.278,-.14;cS=lambda y:(np.zeros_like(y),np.zeros_like(y)+.018);RS=vt(isk,y0,y1,cS,120,18,.12)
gs=nd.gaussian_filter(RS,(1.5,8),mode=('nearest','wrap'));H1=np.linspace(0,1,18)[:,None];azs=(np.arange(120)+.5)/120*360;fold=lambda az,h:.0095*h*(np.abs(((az/360*20)%1)-.5)*4-1);_mx=gs.mean(1,keepdims=True);_ln=np.linspace(float(_mx[1,0]),float(_mx.max())*1.045,18)[:,None];RS=gs*(np.maximum(_ln,_mx)/_mx)+.4*(RS-gs)
def kP(Z,Y,off=0):h=np.clip((y1-Y)/(y1-y0),0,1);bk=sst(np.abs(refl(Z*0+Z,L_o,H_o)-Z),0,20);return vP(RS,Z,Y,y0,y1,cS,off+fold(Z,h)*(.45+.55*bk))
Y,Z=np.meshgrid(np.linspace(-.14,-.277,230),np.linspace(-180,180,900),indexing='ij');x,y=px(kP(refl(Z,-26,H_o-6),Y));uvf=tile(smp(PH['skirt'],x,y));Y,Z=np.meshgrid(np.linspace(-.14,-.277,16),np.linspace(-180,180,181),indexing='ij');grid('skirt',kP(Z,Y),uvf);uvi=tile(np.tile(np.array([[[.05,.065,.11]]]),(4,4,1)));grid('skirt',np.concatenate([kP(Z,Y)[-1:],kP(Z,Y,-.008)[::-1][:9]]),uvi)
# ---------- 腿、袜子 ----------
leg=lambda s:(q[:,1]<-.285)&(q[:,1]>-.45)&(q[:,0]*s>.004)&(c.mean(1)>.35)
for s,nm in((1,'L'),(-1,'R')):
    sel=leg(s)&(np.abs(q[:,0])<.14);ce=cenf(sel,(-.445,-.29,14));y0,y1=-.45,-.285;RL=vt(sel,y0,y1,ce,48,20,1.2)
    def lP(Z,Y,off=0):P=vP(RL,Z,np.minimum(Y,-.29),y0,y1,ce,off);P[...,1]=Y;P[...,0]-=np.maximum(0,Y+.29)*.15*s;return P
    lo,hi=L_o+4,H_o-4
    Y,Z=np.meshgrid(np.linspace(-.2,-.43,220),np.linspace(-180,180,420),indexing='ij');x,y=px(lP(refl(Z,lo,hi),np.clip(Y,-.402,-.293)));t=smp(PH['leg'+nm],x,y);uvf=tile(t);Y,Z=np.meshgrid(np.linspace(-.2,-.43,24),np.linspace(-180,180,41),indexing='ij');grid('leg_'+nm,lP(Z,Y,-.001),uvf)
    Y,Z=np.meshgrid(np.linspace(-.403,-.458,90),np.linspace(-180,180,420),indexing='ij');x,y=px(lP(refl(Z,lo,hi),np.clip(Y,-.434,-.409)));t=smp(PH['sock'+nm],x,y);uvf=tile(t);Y,Z=np.meshgrid(np.linspace(-.403,-.458,9),np.linspace(-180,180,41),indexing='ij');P=lP(Z,np.maximum(Y,-.44),.0045);P[...,1]=Y;P[0]=lP(Z[:1],Y[:1]-.002,-.001)[0];grid('sock_'+nm,P,uvf)
# ---------- 袖子和手臂：横着的筒 ----------
def ht(s,xa,xb,sel,nu,nt,lam):
    p=q[sel];X=np.abs(p[:,0]);xs=np.linspace(xa,xb,10);cy=[];cz=[]
    for a in xs:
        k=np.abs(X-a)<.012;b=p[k];cy.append((np.percentile(b[:,1],2)+np.percentile(b[:,1],98))/2 if len(b)>20 else np.nan);cz.append((np.percentile(b[:,2],2)+np.percentile(b[:,2],98))/2 if len(b)>20 else np.nan)
    def fx(v):v=np.array(v);k=~np.isnan(v);return nd.gaussian_filter1d(np.interp(xs,xs[k],v[k]),1.5,mode='nearest')
    cy,cz=fx(cy),fx(cz);ce=lambda x:(np.interp(x,xs,cy),np.interp(x,xs,cz));dy=p[:,1]-ce(X)[0];dz=p[:,2]-ce(X)[1];R=rmap((np.degrees(np.arctan2(dy,dz))/360)%1,(X-xa)/(xb-xa),np.hypot(dy,dz),np.ones(len(p)),nu,nt,lam);return R,ce
def hP(R,ce,s,xa,xb,Z,X,off=0):a_=np.radians(Z);r=rs(R,(Z/360)%1,(X-xa)/(xb-xa))+off;cy,cz=ce(X);return np.stack([s*X,cy+np.sin(a_)*r,cz+np.cos(a_)*r],-1)
for s,nm,ss,ae in((1,'L',.172,.285),(-1,'R',.168,.262)):
    X=np.abs(q[:,0])*(q[:,0]*s>0);notail=~((q[:,2]<-.03)&(c.mean(1)<.3)&(c[:,2]<c[:,0]+.01))
    sel=(X>.075)&(X<ss)&(q[:,1]<.052)&(q[:,1]>-.085)&notail&((X>.11)|(q[:,1]>-.05));Rs_,ce=ht(s,.075,ss,sel,40,14,2.);xa,xb=.075,ss;lo,hi=-62,58
    XX,Z=np.meshgrid(np.linspace(.07,ss-.001,240),np.linspace(-180,180,420),indexing='ij');x,y=px(hP(Rs_,ce,s,xa,xb,refl(Z,lo,hi),XX));t=smp(PH['white'],np.full(x.shape,455.),540+0*y)*0+np.array([.93,.92,.93])*(.97+.03*np.cos(np.radians(Z)))[...,None];ck=ss-.043;st=((XX>ck+.0135)&(XX<ck+.0185))|((XX>ck+.0255)&(XX<ck+.0305));t[XX>ck]=np.array([.095,.125,.215]);t[st]=np.array([.92,.92,.94]);uvf=tile(t)
    XX,Z=np.meshgrid(np.linspace(.07,ss-.001,18),np.linspace(-180,180,41),indexing='ij');P=hP(Rs_,ce,s,xa,xb,Z,XX,.0025-.022*(1-sst(XX,.088,.112)));grid('sleeve_'+nm,P,uvf,flip=s>0);uvi=tile(np.tile(np.array([[[.07,.09,.16]]]),(4,4,1)));grid('sleeve_'+nm,np.concatenate([P[-1:],hP(Rs_,ce,s,xa,xb,Z,XX,-.006)[::-1][:6]]),uvi,flip=s>0)
    sel=(X>ss-.01)&(X<ae+.01)&(q[:,1]<.05)&(q[:,1]>-.06)&(c[:,0]>.45)&(c[:,0]-c[:,2]>.05);Ra,ca=ht(s,ss-.01,ae+.01,sel,36,14,3.);xa,xb=ss-.01,ae+.01
    XX,Z=np.meshgrid(np.linspace(ss-.014,ae+.004,240),np.linspace(-180,180,360),indexing='ij');x,y=px(hP(Ra,ca,s,xa,xb,refl(Z,-60,58),np.clip(XX,ss+.012,ae)));uvf=tile(smp(PH['arm'+nm],x,y))
    XX,Z=np.meshgrid(np.linspace(ss-.014,ae+.012,18),np.linspace(-180,180,37),indexing='ij');grid('arm_'+nm,hP(Ra,ca,s,xa,xb,Z,np.minimum(XX,ae+.012),.0004-.0134*(1-sst(XX,ss-.002,ss+.014))-.006*sst(XX,ae+.002,ae+.012)),uvf,flip=s>0)
    if s>0:hand0=(ce,ca,Ra,xa,xb,ae)
    else:armR=(ca,Ra,xa,xb,ae)
# ---------- 直接从模型上取下来的小零件：手、耳朵、鞋 ----------
V8=Pv;cv=np.stack([nd.map_coordinates(tex[...,k],[px(V8)[1][...,0].clip(1,1022),px(V8)[0][...,0].clip(1,1022)],order=1) for k in range(3)],-1) if px(V8)[0].ndim>1 else smp(tex,*px(V8))
def patch(sel,it=6,lam=.5):
    k=sel[F].all(1);K=F[k];u,iv=np.unique(K,return_inverse=True);tm=trimesh.Trimesh(V8[u],iv.reshape(-1,3),process=False);cc_=trimesh.graph.connected_components(tm.face_adjacency,nodes=np.arange(len(tm.faces)),min_len=1);b=max(cc_,key=len);tm.update_faces(np.isin(np.arange(len(tm.faces)),b));tm.remove_unreferenced_vertices()
    E1=np.r_[tm.edges,tm.edges[:,::-1]];AD=sp.csr_matrix((np.ones(len(E1)),(E1[:,0],E1[:,1])),shape=(len(tm.vertices),)*2);AD.data[:]=1;DG=np.asarray(AD.sum(1)).ravel()[:,None]+1e-9;v_=np.asarray(tm.vertices).copy()
    for i in range(it):v_+=.5*(AD@v_/DG-v_);v_-=.52*(AD@v_/DG-v_)
    return v_,np.asarray(tm.faces).copy()
def pcrop(img,x0,x1,y0,y1,K_=2):
    Yy,Xx=np.meshgrid(np.linspace(y0,y1,(y1-y0)*K_),np.linspace(x0,x1,(x1-x0)*K_),indexing='ij');tf=tile(smp(img,Xx,Yy));return lambda P:(lambda a,b:tf(((a-x0)/(x1-x0)).clip(0,1),((b-y0)/(y1-y0)).clip(0,1)))(*px(P))
a_,b_c,d_=V8.T
hv_,hf_=patch((a_>.272)&(np.abs(b_c+.01)<.055)&(cv[:,0]>.45)&(cv[:,0]-cv[:,2]>.06),8);uh=pcrop(PH['armL'],640,750,495,560);add('hand_L',hv_,hf_,uh(hv_))
cR,RaR,xa_,xb_,aeR=armR;yL,zL=hand0[1](np.array([.283]));yR,zR=cR(np.array([aeR]));m_=hv_*[-1,1,1]+[.283-aeR+.004,yR[0]-yL[0],zR[0]-zL[0]];add('hand_R',m_,hf_[:,::-1],uh(hv_))
ev,ef=patch((a_>.172)&(a_<.245)&(b_c>.098)&(b_c<.196)&(d_>-.012)&(d_<.105)&(cv[:,0]>.5)&(cv[:,0]-cv[:,2]>.1)&(cv[:,0]-cv[:,1]<.4),5);earm=A0&(xx>568)&(xx<628)&(yy>350)&(yy<436)&(r_>.5);ue=pcrop(fill(earm,1,2),566,632,346,440,3);ev2=ev+[.004,0,0];add('ear_L',ev2,ef,ue(ev));add('ear_R',ev2*[-1,1,1],ef[:,::-1],ue(ev))
for s,nm in((1,'L'),(-1,'R')):
    sm_=(b_c<-.432)&(a_*s>.004)&(cv.mean(1)<.42);v_,f_=patch(sm_,5);sh=A0&(yy>838)&((xx>474) if s>0 else (xx<460))&(lum<.45);u_=pcrop(fill(sh,0,1),*((474,575) if s>0 else (355,455)),838,916,2);add('shoe_'+nm,v_*[1,1,1],f_,u_(v_));cx,cz=v_[:,0].mean(),v_[:,2].min()+.055
# ---------- 双马尾：一束一束的头发 ----------
rng=np.random.default_rng(5);yS=np.linspace(355,650,560);strip=np.zeros((560,260,3))
hb=hair&(xx>640);BRm=nd.binary_dilation(skin&(yy>495)&(yy<560),iterations=4)|nd.binary_dilation(red,iterations=3)
tm_=hb&~BRm;ft=fill(tm_,0,2)
for i,yv in enumerate(yS):
    cx=np.interp(yv,[355,420,500,600,650],[690,703,700,690,680]);w=np.interp(yv,[355,420,600,650],[22,38,46,40]);xs_=cx+np.linspace(-w,w,260);strip[i]=smp(ft,xs_,np.full(260,yv))
gp=(yS>492)&(yS<563);i0,i1=np.where(gp)[0][[0,-1]];tq=np.linspace(0,1,i1-i0+1)[:,None,None];strip[i0:i1+1]=strip[i0-60-(np.arange(i1-i0+1)%50)][:,:]*(1-tq)+strip[i1+1+(np.arange(i1-i0+1)[::-1]%50)]*tq
strip=.8*strip+.2*nd.gaussian_filter(strip,(20,6,0));us=tile(strip)
CRV=trimesh.path if 0 else None
from scipy.interpolate import CubicSpline
def sweep(nm,pts,w,h,seed,us,nu=26,nv=9,u0=.1,u1=.9,ref=np.array([0,0,0])):
    k=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))];k/=k[-1];cs=CubicSpline(k,pts);t=np.linspace(0,1,nu);C_=cs(t);Tn=cs(t,1);Tn/=np.linalg.norm(Tn,axis=1,keepdims=True);Nn=C_-ref;Nn[:,1]*=0;Nn-=(Nn*Tn).sum(1,keepdims=True)*Tn;Nn/=np.linalg.norm(Nn,axis=1,keepdims=True)+1e-9;Bn=np.cross(Tn,Nn);a=np.linspace(0,2*np.pi,nv);W_=w(t)[:,None];H_=h(t)[:,None];P=C_[:,None]+Bn[:,None]*(np.cos(a)*W_)[...,None]+Nn[:,None]*(np.sin(a)*H_)[...,None];Vv,Uu=np.meshgrid(t,np.abs(np.linspace(-1,1,nv)),indexing='ij');grid(nm,P,lambda u,v:us(u0+(u1-u0)*u,v),Uu,Vv)
tl=lambda s:(q[:,0]*s>.19)&(q[:,1]<.21)&(q[:,1]>-.17)&(c.mean(1)<.33)&(q[:,2]<.06)
for s,nm in((1,'L'),(-1,'R')):
    ce=cenf(tl(s),(-.15,.19,14));tie=np.array([s*.262,.232,-.03])
    for i in range(30):
        A_=i*2.39996;rr=np.sqrt((i+.5)/30);dx,dz=np.cos(A_)*rr,np.sin(A_)*rr;end=-.165-.03*np.sin(i*2.1)+.03*rr;ys=np.array([.232,.205,.15,.07,-.01,-.065,-.115,end]);cx,cz=ce(ys);cx[0],cz[0]=tie[0],tie[2];cx[1]=.5*(tie[0]+cx[1])+s*.01
        cz=cz-np.array([0,.004,.02,.035,.042,.036,.03,.028]);wd=np.array([.012,.026,.04,.045,.044,.043,.046,.053]);cu=np.array([0,0,0,0,.002,.006,.011,.017])*(1 if dx>-.2 else -.7)*s
        P=np.c_[cx+dx*wd+cu,ys,cz+dz*wd*.95+dz*np.array([0,0,0,0,0,.0,.004,.012])];u0=rng.uniform(0,.62);sweep('tail_'+nm,P,lambda t:.0195*(.45+.55*sst(t,0,.2))*np.clip(1-sst(t,.62,1.03),0,1)**.8+.0006,lambda t:.0125*(.45+.55*sst(t,0,.2))*np.clip(1-sst(t,.62,1.03),0,1)**.8+.0005,i,us,u0=u0,u1=u0+.36,ref=np.array([ce(np.array([0.]))[0][0],0,ce(np.array([0.]))[1][0]-.04]))
# ---------- 蝴蝶结 ----------
rdc=np.array([.66,.10,.12])
def bowG(s):
    out=[];M=[]
    for e in(1,-1):
        U,Vv=np.meshgrid(np.linspace(0,1,18),np.linspace(0,2*np.pi,25),indexing='ij');h=(.24+.40*np.sin(np.minimum(1,U*.9+.03)*np.pi*.74))*np.sqrt(np.clip(1-np.maximum(0,(U-.82)/.18)**2.4,0,1));w=h*(1+.07*np.sin(Vv*5)*(1-U));out.append(np.stack([e*(U*1.02+.04),np.sin(Vv)*w+U*.1,np.cos(Vv)*w*.46],-1));M.append((.62+.5*sst(U,0,.5)+.13*np.sin(Vv*5)*(1-U)+.1*np.sin(Vv)))
    a,b=np.meshgrid(np.linspace(0,np.pi,12),np.linspace(0,2*np.pi,17),indexing='ij');out.append(np.stack([.17*np.sin(a)*np.cos(b),.23*np.cos(a),.05+.2*np.sin(a)*np.sin(b)],-1));M.append(.95+.12*np.cos(a));return out,M
for s,nm in((1,'L'),(-1,'R')):
    O_,M_=bowG(s);ca_,sa_=np.cos(.62),np.sin(.62)
    for G_,Mm in zip(O_,M_):
        G=G_*.064;G=np.stack([G[...,0]*ca_-G[...,1]*sa_,G[...,0]*sa_+G[...,1]*ca_,G[...,2]],-1);yw=np.radians(48);G=np.stack([G[...,0]*np.cos(yw)+G[...,2]*np.sin(yw),G[...,1],-G[...,0]*np.sin(yw)+G[...,2]*np.cos(yw)],-1);G=G+[.268,.242,.0];G[...,0]*=s;tx=np.clip(rdc*nd.zoom(Mm,(4,4),order=1)[...,None],0,1);grid('bow_'+nm,G,tile(tx),flip=s<0)
# ---------- 输出 ----------
img=Image.fromarray((ATL*255).clip(0,255).astype('uint8'));img.save('atlas.png');sc=trimesh.Scene();mat=trimesh.visual.material.PBRMaterial(baseColorTexture=img,roughnessFactor=.8,metallicFactor=0,alphaMode='MASK',alphaCutoff=.5,doubleSided=True);tot=0
for nm,L_ in PARTS.items():
    P=[];F_=[];U=[];Nn=[];k=0
    for a,b,c_,d in L_:P.append(a);F_.append(b+k);U.append(c_);Nn.append(d);k+=len(a)
    P=np.concatenate(P).copy();F_=np.concatenate(F_);P[:,1]+=.507;P*=1.985;g_=trimesh.Trimesh(P,F_,vertex_normals=np.concatenate(Nn),visual=trimesh.visual.TextureVisuals(uv=np.concatenate(U),material=mat),process=False);sc.add_geometry(g_,node_name=nm,geom_name=nm);tot+=len(F_)
sc.export('girl-parts.glb');print('组件',len(PARTS),list(PARTS),'面',tot,'贴图用到',cur,round(time.time()-T0,1),'秒')
