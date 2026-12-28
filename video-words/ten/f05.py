# 05  DOMINO - one small push. 1,900 dominoes fall and their hidden side spells it out
from ras import *
SPB=3600/120;END=33;CUTS=()
C3=lambda h:rgb(hexc(h))
FL=C3('E9683A');IV=C3('FFF1DC');BLU=C3('1F3FD6');DK=C3('2A1410');F_='Anton-Regular.ttf'
NC,NR=68,66;DX,DZ=.186,.262;HT=.46                       # columns, rows, spacing, height
ACT=[('ONE/SMALL/PUSH',3.2,'front'),('MOVES/EVERY/THING',16.2,'diag')]
@lru_cache(None)
def field(k):
    w,t0,mode=ACT[k];m=bitmap(w,NC,NR,F_,.93,.10,DZ/DX*1.0);r,c=np.mgrid[0:NR,0:NC];r=r.ravel();c=c.ravel();X=(c-(NC-1)/2)*DX;Zz=((NR-1)/2-r)*DZ      # row 0 = far
    rr=NR-1-r                                          # the wave starts at the row nearest to us
    d=rr*.100+np.abs(c-(NC-1)/2)*.030 if k==0 else rr*.068+c*.050
    return X,Zz,m.ravel(),t0+d,r,c
def fall(t):                                           # 0 upright .. 1 resting on the next one
    return np.where(t<=0,0,np.where(t>=1,1-.05*np.exp(-(t-1)*5)*np.abs(np.sin((t-1)*9)),np.clip(t,0,1)**2.1))
def render(b,ox,oy):
    k=0 if b<15 else 1;X,Z,m,T0,r,c=field(k);n=len(X);out=np.empty((H,W,3),np.float32);out[:]=FL;dep=np.zeros((H,W),np.float32)
    up=ei(b,13.6,14.9,2) if k==0 else 1-eo(b,15,16,4)   # between acts the whole floor flips
    a=fall((b-T0)/.95);th=a*(pi/2*.84)+(np.where((c==NC//2)&(r==NR-1),.10*np.sin(np.clip((b-1)/.5,0,2)*pi)*(b<2),0) if k==0 else 0)
    if k==0:
        u=sm(b,2.6,10.6);zf=np.interp(b,[0,4,11,15],[-7.6,-7.6,1.5,2]);cam=orb((0,-.1*(1-u),(-8.0)*(1-u)+.15*u),4.6+16.0*u-.10*max(0,b-11),.34*(1-u)-.10*u*0,.30*(1-u)+1.30*u)
    else:
        u=sm(b,16.0,23.5);cam=orb((0,0,(-5.5)*(1-u)+.15*u),9.0+11.4*u-.12*max(0,b-23.5),-.55*(1-u),.55*(1-u)+1.30*u)
        if b>28:cam=orb((0,0,.15),19.86-.12*(b-28),0,1.30)
    # pivot on the far bottom edge; they fall away from us so the near face ends up on top
    fl=up*pi*0;M=rotx(-th);h=HT;S=np.tile(np.array([DX*.86,h,.062]),(n,1));cen=np.stack([X,-(h/2)*np.cos(th)-.031*np.sin(th),Z+(h/2)*np.sin(th)],1)
    if up>0:cen[:,1]-=up*14*(.6+.4*np.sin(X*3.1+Z*1.7)**2);M=rotx(-th-up*3)
    col=np.empty((n,6,3),np.float32);col[:]=IV;col[:,0]=np.where(m[:,None],BLU if k==0 else DK,IV);hot=(c==NC//2)&(r==NR-1) if k==0 else (c==4)&(r==NR-1);col[hot]=BLU
    if k==0 and b<4.2:                                 # before the fall nothing gives the secret away
        pass
    col[:,0]=np.where((a<.02)[:,None],IV,col[:,0]) if True else col[:,0];g=np.clip((a-.02)/.25,0,1)[:,None];col[:,0]=IV*(1-g)+np.where(m[:,None],BLU if k==0 else DK,IV)*g;col[hot]=BLU
    if b>=28.9:                                        # everything goes at once, except one
        f=np.maximum(0,b-28.9-.02*np.hypot(X,Z));cen[:,1]+=np.where(hot,0,9*f*f);cen[:,0]+=np.where(hot,0,X*.10*f);M=np.where(hot[:,None,None],M,rotx(-th-2.2*f))
    # shadows on the floor : flattened copies
    sh=cen.copy();L=.55;ff=np.tile(np.array([DX*.86,.004,1]),(n,1));ff[:,2]=h*np.sin(th)*.9+.22*np.cos(th)+.10
    if b<28.9 and up<.05:
        s2=np.stack([X+.06,np.full(n,.004),Z+h*np.sin(th)*.45+.10*np.cos(th)],1);boxes(out,dep,cam,s2,np.tile(np.eye(3),(n,1,1)),ff,np.tile(FL*.72,(n,1)),ox,oy,lit=np.array([0,-1,0.]))
    boxes(out,dep,cam,cen,M,S,col,ox,oy)
    if .2<b<4.6:                                       # the push: a ball rolls in
        t=np.interp(b,[.2,3.2,4.15,4.6],[0,0,1,1.05]);p=np.array([[(NC//2-(NC-1)/2)*DX,-.24,-11.2+(2.55)*t**1.4]]) if False else None
    return np.clip(out,0,255).astype(np.uint8)
def sub(b):return 6
if __name__=='__main__':main()
