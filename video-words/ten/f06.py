# 06  8 BILLION - a crowd of tiny people-dots seen from above keeps arranging itself into words, until only two are left
from ras import *
SPB=3600/100;END=36;CUTS=()
C3=lambda h:rgb(hexc(h))
BG=C3('EFEAE0');INK=C3('26304A');A_=C3('FF5A36');B_=C3('2F6BFF');N=6400;F_='ArchivoBlack-Regular.ttf'
def pts(lines,seed):                                   # N places inside the letters, evenly packed
    Wm,Hm=880,1500;m=np.zeros((Hm,Wm),np.uint8);L=lines.split('/');hs=[min(400,815/LINE(s,.09,F_)[1]) for s in L];g=44;y=(Hm-sum(hs)-g*(len(L)-1))/2
    for s,h in zip(L,hs):
        P=[np.int32(np.round((c*h+np.array([Wm/2+x*h,y+h/2]))*16)) for ch,x in LINE(s,.09,F_)[0] for c in GL(ch,False,F_)[0]];cv2.fillPoly(m,P,255,cv2.LINE_AA,4);y+=h+g
    yy,xx=np.nonzero(m>127);r=np.random.default_rng(seed);area=len(yy);d=math.sqrt(area/N)*1.0;best=None
    for q in np.linspace(.7,1.3,40):                   # hex grid whose count lands on N
        dd=d*q;j,i=np.mgrid[0:int(Hm/(dd*.866))+1,0:int(Wm/dd)+1];X=(i+(j%2)*.5)*dd;Y=j*dd*.866;ok=(X<Wm-1)&(Y<Hm-1);X=X[ok];Y=Y[ok];o=m[Y.astype(int),X.astype(int)]>127;n=o.sum()
        if n>=N:best=(X[o],Y[o])
    X,Y=best;k=r.permutation(len(X))[:N];return np.stack([(X[k]-Wm/2)/100,(Y[k]-Hm/2)/100],1)
SC=[(0,'crowd'),(4,'8/BILLION'),(9,'PEOPLE'),(13,'AND YOU/FOUND'),(18,'EACH/OTHER')]
@lru_cache(None)
def plan():
    r=np.random.default_rng(1);P=[np.stack([r.uniform(-6.5,6.5,N),r.uniform(-10.5,10.5,N)],1)]
    for k,(t,w) in enumerate(SC[1:]):
        Q=pts(w,k);a=np.argsort(np.round(P[-1][:,0]*1.2)*100+P[-1][:,1]);c=np.argsort(np.round(Q[:,0]*1.2)*100+Q[:,1]);o=np.empty_like(Q);o[a]=Q[c];P.append(o)
    out=P[0]*3.4+np.sign(P[0])*.8;P.append(out);return P,r.uniform(0,1,N),r.uniform(0,2*pi,N),r.uniform(.85,1.12,N)
DISC=[(cos(a),sin(a)) for a in np.linspace(0,2*pi,11)[:-1]]
@nb.njit(fastmath=True,cache=True)
def discs(out,dep,P,R,Z,C,ox,oy):
    H,W=dep.shape
    for i in range(len(P)):
        r=R[i];x,y=P[i,0]+ox,P[i,1]+oy
        if x<-r or y<-r or x>W+r or y>H+r:continue
        for b in range(max(0,int(y-r)),min(H,int(y+r)+2)):
            for a in range(max(0,int(x-r)),min(W,int(x+r)+2)):
                if (a-x)**2+(b-y)**2<=r*r and Z[i]>=dep[b,a]:dep[b,a]=Z[i];out[b,a,0]=C[i,0];out[b,a,1]=C[i,1];out[b,a,2]=C[i,2]
def pos(b):
    P,rnd,ph,sz=plan();T=[t for t,_ in SC]+[23.5];p=P[0]+np.stack([np.sin(ph+b*.9)*.35,np.cos(ph*1.7+b*.8)*.35],1);mv=np.zeros(N)
    for k in range(1,6):
        t=T[k] if k<5 else 24;u=np.clip((b-t+.9-rnd*.7)/(1.55 if k<5 else 3.2),0,1);e=u*u*u*(u*(6*u-15)+10);q=P[k];d=q-p;L=np.hypot(d[:,0],d[:,1])+1e-6;nrm=np.stack([-d[:,1],d[:,0]],1)/L[:,None]
        p=p+d*e[:,None]+nrm*(np.sin(u*pi)*np.minimum(L*.16,.9)*np.sin(ph))[:,None];mv=np.maximum(mv,np.sin(u*pi))
    return p,mv,sz
HA,HB=1711,3308
def render(b,ox,oy):
    p,mv,sz=pos(b);out=np.empty((H,W,3),np.float32);out[:]=BG;dep=np.full((H,W),-1e9,np.float32)
    # the two of us
    ta=np.array([-.62,0.]);tb=np.array([.62,0.]);u=sm(b,24.0,28.5);v=sm(b,29.0,31.0)
    a0=p[HA].copy();b0=p[HB].copy();P=plan()[0]
    if b>24:a0=P[4][HA]*(1-u)+ta*u;b0=P[4][HB]*(1-u)+tb*u
    a0=a0*(1-v)+np.array([-.235,0])*v;b0=b0*(1-v)+np.array([.235,0])*v;p[HA]=a0;p[HB]=b0
    zoom=sm(b,25.5,31.5);tilt=.62*(1-sm(b,2.4,4.6))+.42*sm(b,13.6,16.5)*(1-sm(b,17.0,19))+.10+.45*sm(b,25,30)
    D=np.interp(b,[0,3,5,36],[8.5,9.5,13.0,12.8])-9.0*zoom;yaw=.22*sin(b*.23)*(1-zoom*.6);cam=orb((0,0,0),D,yaw*.6,0,yaw*.25);R=RX(-tilt)
    hop=np.abs(np.sin(b*pi+plan()[2]))*(.05+.22*mv);n=N;body=.052*sz;body=np.where((np.arange(n)==HA)|(np.arange(n)==HB),body*1.35,body)
    G=np.stack([p[:,0],p[:,1],np.zeros(n)],1);col=np.tile(INK,(n,1)).astype(np.float32);kk=sm(b,.6,1.6);col[HA]=A_;col[HB]=B_
    def disc(q,r,c,zb):
        w=cam.v(q@R.T);z=np.maximum(w[:,2],.1);s=np.stack([W/2+cam.f*w[:,0]/z,H/2+cam.f*w[:,1]/z],1);rr=np.where(w[:,2]>.3,cam.f*r/z,0);discs(out,dep,s,rr.astype(np.float32),(-w[:,2]+zb).astype(np.float32),c.astype(np.float32),ox,oy)
    sh=np.tile(BG*.83,(n,1));disc(G+np.stack([hop*.5+.035,hop*.5+.035,np.zeros(n)],1),body*1.05,sh,-50)
    for k in range(4):                                 # a little rounded pawn : stacked discs, lit from the top
        h=k/3;q=G.copy();q[:,2]=-(hop+.02+h*.13);disc(q,body*(1.0-.30*h),col*(.62+.38*h) if k<3 else col*.80+255*.12,k*.001)
    if b>34.9:pass
    return np.clip(out,0,255).astype(np.uint8)
def sub(b):return 5
if __name__=='__main__':main()
