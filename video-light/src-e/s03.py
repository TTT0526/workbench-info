# LIGHT / JAPAN (beats 16-20): the last picture is crumpled into a paper ball and thrown away. A dark room, three paper lanterns that come on with the big drum, the character for light brushed on the nearest one.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from score import DON,KA
G0,G1=225,281;S=reset();setup(S);world((.5,.6,1.),.012);random.seed(3)
setm(plane(140),M('floor',(.02,.02,.026),.35,coat=.4));wall=plane(140,(0,5,0));wall.rotation_euler=(pi/2,0,0);setm(wall,M('wall',(.012,.018,.05),.9,bump=(240,.2)))
sl=bars([((x,0),(x,9)) for x in np.arange(-12,12.1,.8)]+[((-12,z),(12,z)) for z in(2.4,4.8,7.2)],.07,.05);sl.rotation_euler=(pi/2,0,0);sl.location=(0,4.9,0);setm(sl,M('lattice',(.012,.01,.01),.6))
BLK=M('sumi',(.008,.008,.008),.7);LN=[]
def lantern(c,R,Hh_,col=(1.,.74,.42)):
    e=empty(c);n=44;P=[(R*max(1-(2*k/n-1)**2,0)**.42*(1+.014*math.cos(k*pi*2.0)),Hh_*(k/n-.5)) for k in range(1,n)];m=M('washi',(.9,.85,.72),.8,emit=(col,0.));o=lathe(P,64);setm(o,m);o.parent=e;o.visible_shadow=False
    for z in(-Hh_/2+.02*Hh_,Hh_/2-.02*Hh_):c_=cyl(R*.42,.1,(0,0,z),32);setm(c_,BLK);c_.parent=e
    r=rod((0,0,Hh_/2),(0,0,9),.012);setm(r,BLK);r.parent=e;l=point((0,0,0),0,col,.2,e);return e,m,l
L0=lantern((.3,.4,3.9),1.55,2.6);L1=lantern((-4.6,2.6,5.3),.95,1.6);L2=lantern((4.9,3.0,4.7),.95,1.6);FJ='YujiSyuku-Regular.ttf'
kj=cglyph('\u5149',FJ,1.5,.012);kj.rotation_euler=(pi/2,0,0);kj.parent=L0[0];kj.location=(0,-1.56,0);setm(kj,BLK);IV=M('ivory',(.82,.79,.71),.7);KN=[]
for i,ch in enumerate('\u3072\u304b\u308a'):o=cglyph(ch,FJ,.5,.02);o.rotation_euler=(pi/2,0,0);o.location=(-4.6,4.82,3.4-i*.62);setm(o,IV);KN.append(o)
B=redball(.3);DT=[t for t,_ in DON];ONT=[(L0,16,900),(L1,17,340),(L2,18,340)]
cam=camera(50);E0=Vector((0,-13.5,3.6));Q0=qlook(E0,(0,0,3.6));RG,W=rig(E0,Q0,50,5.);Hh=W*.75;pm,ptx=pipmat(emit=.8,rough=.7,back=(.6,.58,.52));SHT,BASE=grid(W,Hh,48,36);SHT.parent=RG;setm(SHT,pm)
rg=np.random.default_rng(3);D=BASE.copy();D[:,2]=rg.normal(0,.3,len(D));D/=np.linalg.norm(D,axis=1)[:,None]+1e-9;BALL=D*(.42*(1+.14*rg.uniform(-1,1,len(D))))[:,None]
def pre(g):
    b=g/SPB;f=sm((b-16.0)/.42);co=BASE*(1-f)+BALL*f;co[:,2]+=.25*np.sin(f*pi)*np.sin(BASE[:,0]*5+BASE[:,1]*7);setco(SHT,co);pipset(ptx,'shadow',g)
MT=[motes(120,((-8,8),(-9,4.5),(.3,7.5)),1),motes(120,((-8,8),(-9,4.5),(.3,7.5)),2)]
for g in range(G0-6,G1+24):
    b=g/SPB;drift(MT,g,b-16);u=max((b-16.4)/.55,0);SHT.location=(W*.85*u,Hh*(.9*u-1.5*u*u),.5*u);SHT.rotation_euler=(3*u,2*u,5*u);key(SHT,g,'location','rotation_euler');pk=sum(math.exp(-(b-t)*5) for t in DT if b>=t)
    for (e,m,l),t,pw in ONT:on=sm((b-t)/.12) if b>=t else 0.;lkey(l,g,pw*on*(1+.5*pk));ekey(m,g,(1.1+.7*pk)*on);e.rotation_euler=(.05*sin(b*1.7+t),.06*sin(b*1.3+t*2),0);key(e,g,'rotation_euler')
    for i,o in enumerate(KN):u2=(b-(18.75+.33*i))/.15;s=back(u2,2.) if u2>0 else .001;o.scale=(s,s,s);key(o,g,'scale')
    T=[15.5]+DT+[20.5];i=max(k for k,t in enumerate(T) if b>=t) if b>=T[0] else 0;t0,t1=T[i],T[min(i+1,len(T)-1)];u=(b-t0)/max(t1-t0,1e-6);X=[3.2,3.2,-2.6,1.2,-3.4,2.8,-1.5,0,0,0];B.location=(X[i]+(X[i+1]-X[i])*u,-1.6,.3+(4. if i==0 else 1.+1.8*(t1-t0))*hop(u));key(B,g,'location')
    w=wflow(b,16,20,1.);v=sm((b-16.05)/1.0);camblend(cam,E0,Q0,orb(E0+Vector((1.6*w,1.2*w,-.7*w)),(0.1,0,3.6-.25*w),radians(13)*w),(0.1,0,3.6-.25*w),v);key(cam,g)
area((0,-10,6),(0,0,3),40,10,(.6,.7,1.))
print('BUILT s03',round(time.time()-T0,1),flush=True);render(S,G0,G1,pre,tag='japan',mpost=20)
