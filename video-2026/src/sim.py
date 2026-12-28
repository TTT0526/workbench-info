import numpy as np,numba as nb
from tl import *
rng=np.random.default_rng(7);N=365;R=.5;W=9.0;D=.60 # half-width, half-depth (centre range = D-R)
# tau=0 state: lead red ball + rain column, constant fall speed
V0=25.
P=np.zeros((N,3));P[0]=(-.6,0,1.3)
cols=11;k=1
z=np.sort(rng.uniform(0,1,N-1))
for i in range(1,N):
    for tr in range(4000):
        zz=4.6+50*(i/N)+rng.uniform(-1.6,1.6);c=np.array([rng.uniform(-8.4,8.4),rng.uniform(-.1,.1),zz])
        if (np.linalg.norm(P[:i]-c,axis=1)>(1.22 if tr<3000 else 1.02)).all():break
    else:raise SystemExit('pack')
    P[i]=c
START=P.copy();V=np.zeros((N,3));V[:,2]=-V0
@nb.njit(cache=True)
def step(P,V,act,h,ev,ne,t,g=62.):
    N=len(P);R=.5;W=9.;D=.6
    Q=P.copy()
    for i in range(N):
        if act[i]:
            V[i,2]-=g*h
            for k in range(3):P[i,k]+=V[i,k]*h
    for it in range(2):
      for i in range(N):
        if not act[i]:continue
        for j in range(i+1,N):
            if not act[j]:continue
            dz=P[j,2]-P[i,2]
            if dz>1 or dz<-1:continue
            dx=P[j,0]-P[i,0]
            if dx>1 or dx<-1:continue
            dy=P[j,1]-P[i,1];d2=dx*dx+dy*dy+dz*dz
            if d2<1 and d2>1e-9:
                d=np.sqrt(d2);nx=dx/d;ny=dy/d;nz=dz/d;c=(1-d)*.5
                if it==0:
                    vn=(V[j,0]-V[i,0])*nx+(V[j,1]-V[i,1])*ny+(V[j,2]-V[i,2])*nz
                    if vn<-3.5 and ne[0]<len(ev):
                        ev[ne[0],0]=t;ev[ne[0],1]=-vn;ev[ne[0],2]=(P[i,0]+P[j,0])/2;ev[ne[0],3]=0;ne[0]+=1
                P[i,0]-=c*nx;P[i,1]-=c*ny;P[i,2]-=c*nz;P[j,0]+=c*nx;P[j,1]+=c*ny;P[j,2]+=c*nz
                # tangential friction
                tx=(P[j,0]-Q[j,0])-(P[i,0]-Q[i,0]);ty=(P[j,1]-Q[j,1])-(P[i,1]-Q[i,1]);tz=(P[j,2]-Q[j,2])-(P[i,2]-Q[i,2])
                dn=tx*nx+ty*ny+tz*nz;tx-=dn*nx;ty-=dn*ny;tz-=dn*nz
                tl=np.sqrt(tx*tx+ty*ty+tz*tz)
                if tl>1e-9:
                    s=min(.5,.12*2*c/tl*.5)
                    P[i,0]+=s*tx;P[i,1]+=s*ty;P[i,2]+=s*tz;P[j,0]-=s*tx;P[j,1]-=s*ty;P[j,2]-=s*tz
        # walls
        if P[i,2]<R:
            if it==0 and V[i,2]<-3.5 and ne[0]<len(ev):
                ev[ne[0],0]=t;ev[ne[0],1]=-V[i,2];ev[ne[0],2]=P[i,0];ev[ne[0],3]=1;ne[0]+=1
            P[i,2]=R;P[i,0]-=(P[i,0]-Q[i,0])*.1
        if P[i,0]<-W+R:P[i,0]=-W+R
        if P[i,0]>W-R:P[i,0]=W-R
        if P[i,1]<-(D-R):P[i,1]=-(D-R)
        if P[i,1]>D-R:P[i,1]=D-R
    for i in range(N):
        if act[i]:
            ovz=V[i,2];ovx=V[i,0]
            s2=0.
            for k in range(3):
                V[i,k]=(P[i,k]-Q[i,k])/h*.9995
            # restitution on hard hits
            if ovz<-6 and V[i,2]>ovz*.4:V[i,2]=min(9.,-ovz*.32)
            sp=np.sqrt(V[i,0]**2+V[i,1]**2+V[i,2]**2)
            if sp>32:
                for k in range(3):V[i,k]*=32/sp
            if sp<.25:
                for k in range(3):V[i,k]*=.8
ids=np.arange(1,N);rng.shuffle(ids);cls=np.full(N,4);a=0
for ci,(n,c,*_) in enumerate(CL[:4]):cls[ids[a:a+c]]=ci;a+=c
assert (cls==4).sum()==44
pop=np.zeros(N);wave=np.full(N,1e9)
for ci,(n,c,w0,p0,pd) in enumerate(CL):
    I=np.where(cls==ci)[0];pop[I]=p0+pd*np.sort(rng.random(len(I)))
pop[0]=27.35
PHZ=12.6
state=np.zeros(N,int);act=np.ones(N,np.bool_)
SUB=30;h=1/FPS/SUB
F=NF+1
OP=np.zeros((F,N,3),'f');OV=np.zeros((F,N,3),'f');OR=np.full((F,N),R,'f')
ev=np.zeros((60000,4));ne=np.zeros(1,np.int64);T0=np.zeros(N);PS=np.zeros((N,3));TG=np.zeros((N,3));popev=[]
for f in range(F):
    t=f/FPS
    OP[f]=P;OV[f]=V
    for i in np.where(state==3)[0]:
        u=min(1,(t-T0[i])/.8)
        if u>=1:OR[f,i]=0;continue
        e=u*u*(3-2*u)*.5+u*u*.5
        b=lambda e:(1-e)**3*PS[i]+3*(1-e)**2*e*(PS[i]+[0,-7,2])+3*(1-e)*e*e*(TG[i]+[TG[i][0]*.8,-6,-3])+e**3*TG[i]
        q=b(e);OV[f,i]=(b(min(1,e+.01))-q)/.01*(3*u*(1-u)+u)/.8
        OP[f,i]=q;OR[f,i]=R*min(1,(1-e)/.18)
    OR[f][(state==2)&(P[:,2]<-22)]=0
    if f==F-1:break
    for s in range(SUB):
        tt=t+s*h
        for i in np.where((state==0)&(pop<=tt))[0]:
            act[i]=False;popev.append((tt,cls[i],P[i,0]))
            if cls[i]==3:
                state[i]=3;T0[i]=tt;PS[i]=P[i];TG[i]=(rng.uniform(-2,2),-3.75,PHZ+rng.uniform(-3.5,3.5))
            else:
                state[i]=2;V[i]=(rng.normal(0,2.2),-rng.uniform(13,20),rng.uniform(5,12))
        step(P,V,act,h,ev,ne,tt)
        m=state==2
        V[m,2]-=55*h;P[m]+=V[m]*h
# slow-mo rain for loop
import math
ts=np.arange(F)/FPS
rate=np.where(ts<RAMP0,0,.27+.73*np.clip((ts-(DUR-.45))/.45,0,1)**2)
tau=np.zeros(F)
for f in range(F-2,-1,-1):tau[f]=tau[f+1]-(rate[f]+rate[f+1])/2/FPS
for f in range(F):
    if ts[f]>=RAMP0:
        assert (state>=2).all()
        OP[f]=START;OP[f,:,2]-=V0*tau[f];OV[f]=0;OV[f,:,2]=-V0*rate[f];OR[f]=R
print('tau start',tau[int(RAMP0*FPS)])
# colour wave time per ball
for ci,(n,c,w0,p0,pd) in enumerate(CL):
    I=np.where(cls==ci)[0];ff=int(min(w0,DUR)*FPS)
    wave[I]=w0+ (OP[ff,I,2]*.028+np.abs(OP[ff,I,0])*.02 if w0<90 else 0)
np.savez('sim.npz',P=OP,V=OV,R=OR,cls=cls,wave=wave,pop=pop,ev=ev[:ne[0]],popev=np.array(popev))
inn=lambda t:((OP[int(t*FPS),:,2]<40)&(pop>t))
for t in(1,2,2.7,6.9,9.4,12.1,15,18.4,21.5,27):
    f=int(t*FPS);m=pop>t;Q=OP[f][m];d=np.linalg.norm(Q[:,None]-Q[None],axis=2)+np.eye(len(Q))*9
    print(t,m.sum(),'top',Q[:,2].max().round(1),'minD',d.min().round(3),'meanspeed',np.abs(OV[f][m]).mean().round(2),'red',OP[f,0].round(2))
print('events',ne)
