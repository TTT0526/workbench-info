# LIGHT / KOREA (beats 28-32), shot like a night scene in a K-drama: wet street, one street lamp, soft out-of-focus city lights that come on with every hand-drum stroke, petals falling through the lamplight, and the word written by hand as a small neon sign. The last picture melts and runs down like wax.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from score import DJ
G0,G1=394,450;S=reset();setup(S);world((.20,.30,.8),.035);random.seed(6)
setm(plane(160),M('wet',(.022,.024,.032),.16,coat=.7,bump=(26,.06)));wall=plane(200,(0,30,0));wall.rotation_euler=(pi/2,0,0);setm(wall,M('far',(.004,.005,.010),.9))
PM=M('pole',(.03,.03,.034),.35,metal=1.);LX=-2.7;setm(cyl(.075,5.5,(LX,.6,2.75),14),PM);setm(rod(Vector((LX,.6,5.45)),Vector((LX+1.25,.6,5.75)),.05,8),PM);hm=M('head',(1,1,1),.4,emit=((1.,.80,.52),0.));hd=sphere(.2,(LX+1.3,.6,5.62));hd.scale=(1.5,1,.55);setm(hd,hm);hd.visible_shadow=False
lamp=spot((LX+1.3,.6,5.5),(LX+1.7,.3,0),0,104,(1.,.78,.50),.18,.7);moon=area((8,-6,9),(0,0,1),0,9,(.45,.60,1.));pk_=point((1.2,-.9,2.6),0,(1.,.45,.62),.25)
NM=M('neon',(1,1,1),.4,emit=((1.,.72,.80),0.));bit=cglyph('\ube5b','NanumPenScript-Regular.ttf',2.5,.05);bit.rotation_euler=(pi/2,0,0);bit.location=(1.25,0,2.55);setm(bit,NM);sub=text('l i g h t',ff('Playfair'),.2,.006,0,1.2);place(sub,(.5,.5,0),(1.25,0,.95));sub.rotation_euler=(pi/2,0,0);sm2=M('sub',(1,1,1),.5,emit=((1.,.86,.80),0.));setm(sub,sm2)
HT=[t for t,k in DJ];BC=[(1.,.36,.55),(.25,.85,.9),(1.,.62,.22),(.95,.9,.85),(.6,.4,1.)];BK=[]
for k in range(46):
    r=random.uniform(.5,1.5);m,mx=glow('bk%d'%k,BC[k%5],random.uniform(.5,1.1));o=flat([circ(0,0,r,30)],0.);o.rotation_euler=(pi/2,0,0);o.location=(random.uniform(-24,24),random.uniform(17,28),random.uniform(.4,12));setm(o,m);o.visible_shadow=False;BK.append((mx,k%len(HT),random.uniform(.22,.5)))
PT=[];pm_=M('petal',(.95,.50,.62),.55,sheen=.5)
for k in range(64):o=flat([[(-.075,-.02),(.0,-.055),(.085,-.01),(.07,.04),(-.03,.05)]],0.);setm(o,pm_);PT.append((o,random.uniform(-5.5,5.5),random.uniform(-4,2.5),random.uniform(0,9),random.uniform(.9,1.5),random.uniform(0,6.3),random.uniform(1.5,4.)))
B=redball(.3)
cam=camera(50);E0=Vector((0,-16,3.6));Q0=qlook(E0,(0,0,3.3));RG,W=rig(E0,Q0,50,5.);Hh=W*.75;pm,ptx=pipmat(emit=.8,rough=.6,back=(.03,.02,.02));SHT,BASE=grid(W,Hh,64,48);SHT.parent=RG;setm(SHT,pm)
xn=BASE[:,0]/W+.5;yn=BASE[:,1]/Hh+.5;SP=.75+.5*np.sin(xn*23.)*np.sin(xn*7.3+1.)+.35*np.sin(xn*61.+2.)
def pre(g):
    b=g/SPB;t=max(b-28.0,0);co=BASE.copy();d_=np.maximum(t*2.3*SP-.25*yn,0)**2;co[:,1]-=d_*Hh*(1.5-.6*yn);co[:,0]+=.05*np.sin(yn*9+xn*30)*np.minimum(d_,1.);setco(SHT,co);pipset(ptx,'india',g)
def flick(b,t0):                                     # a tube lamp catching: two blinks, then steady
    u=b-t0;return 0. if u<0 else (1. if u>.55 else (1. if (u<.08 or .2<u<.3 or u>.42) else .12))
for g in range(G0-6,G1+24):
    b=g/SPB;off=1-sm((b-32.0)/.3);L=flick(b,27.9)*off;lkey(lamp,g,26000*L);ekey(hm,g,14*L);lkey(moon,g,900*off);n=flick(b,29.0)*(1-sm((b-32.05)/.2));ekey(NM,g,5.5*n);lkey(pk_,g,420*n);ekey(sm2,g,2.2*sm((b-30.0)/.5)*off)
    for mx,k,a in BK:t=HT[k];fkey(mx,g,a*(sm((b-t)/.25) if b>=t else 0.)*(1-sm((b-32.0-.02*k)/.2)))
    for o,x,y,z0,v,ph,sp in PT:t=b-28;z=(z0-v*t)%9.;o.location=(x+.35*sin(t*.9+ph),y,z);o.rotation_euler=(t*sp+ph,t*sp*.6,ph+t*.7);key(o,g,'location','rotation_euler')
    T=[27.5]+HT+[32.6];i=max(k for k,t in enumerate(T) if b>=t) if b>=T[0] else 0;t0,t1=T[i],T[min(i+1,len(T)-1)];u=(b-t0)/max(t1-t0,1e-6);X_=[-3.6+7.2*((j*5)%12)/11 for j in range(len(T)+1)];B.location=(X_[i]+(X_[i+1]-X_[i])*u,-2.2,.3+(4. if i==0 else .9+1.7*(t1-t0))*hop(u));key(B,g,'location')
    w=wflow(b,28,32,1.);v=sm((b-28.05)/1.0);camblend(cam,E0,Q0,orb(E0+Vector((1.4*w,1.6*w,-1.3*w)),(.3,0,3.0-.5*w),radians(12)*w),(.3,0,3.0-.5*w),v);key(cam,g)
print('BUILT s06',round(time.time()-T0,1),flush=True);render(S,G0,G1,pre,tag='korea',mpost=20)
