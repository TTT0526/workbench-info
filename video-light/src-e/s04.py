# LIGHT / CHINA (beats 20-24): the last picture stands as ten tall tiles that fall away one after another. Nine red lanterns come on, one per drum stroke, and the cymbals stamp the two gold characters for lamplight.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from score import TOM,CYM
G0,G1=281,338;S=reset();setup(S);gworld((1.,.7,.5),.008,(1.,.75,.5),.12);random.seed(4)
setm(plane(140),M('floor',(.02,.012,.012),.3,coat=.5));wall=plane(140,(0,5,0));wall.rotation_euler=(pi/2,0,0);setm(wall,M('wall',(.03,.005,.005),.85,bump=(200,.15)))
GD=M('jin',(.90,.62,.22),.28,metal=1);BLK=M('hei',(.01,.008,.008),.5);LN=[]
POS=[(-5.0,2.5,6.0),(-2.5,3.4,6.5),(0,2.5,6.1),(2.5,3.4,6.5),(5.0,2.5,6.0),(-5.3,1.5,1.9),(-2.9,2.6,1.5),(2.9,2.6,1.5),(5.3,1.5,1.9)];ORD=[2,0,4,6,7,1,3,5,8]
for c in POS:
    e=empty(c);R,H_=.62,.95;n=30;P=[(R*(.55+.45*max(1-(2*k/n-1)**2,0)**.5)*(1+.02*math.cos(k*pi)),H_*(k/n-.5)) for k in range(n+1)];m=M('deng',(.22,.012,.01),.55,emit=((1.,.06,.02),0.));o=lathe(P,48);setm(o,m);o.parent=e;o.visible_shadow=False
    for z in(-H_/2-.04,H_/2+.04):c_=cyl(R*.5,.09,(0,0,z),28);setm(c_,GD);c_.parent=e
    r=rod((0,0,H_/2),(0,0,9),.012);setm(r,BLK);r.parent=e;ts=cyl(.05,.75,(0,0,-H_/2-.5),10);setm(ts,M('sui',(.5,.03,.02),.8));ts.parent=e;LN.append((e,m,point((0,0,0),0,(1.,.30,.14),.25,e)))
F='MaShanZheng-Regular.ttf';Q=[]
for ch,x in(('\u706f',-1.55),('\u5149',1.65)):o=cglyph(ch,F,2.6,.08,.008);o.rotation_euler=(pi/2,0,0);o.location=(x,4.2,3.85);setm(o,GD);Q.append(o)
B=redball(.3);TT=[t for t,_,_ in TOM]
cam=camera(50);E0=Vector((0,-13.5,3.8));Q0=qlook(E0,(0,0,3.8));RG,W=rig(E0,Q0,50,5.);Hh=W*.75;pm,ptx=pipmat(emit=.8,rough=.6,back=(.03,.02,.02));NP=10;PN=[]
for i in range(NP):
    e=empty((0,0,0));e.parent=RG;e.location=((i+.5)/NP*W-W/2,-Hh/2,0);o=piece(((i/NP,0),((i+1)/NP,0),((i+1)/NP,1),(i/NP,1)),W,Hh,(0,0),0);o.parent=e;o.location=(0,Hh/2,0);setm(o,pm);PN.append(e)
kl=area((0,-8,7),(0,4,3.8),0,6,(1.,.85,.6))
MT=[motes(120,((-8,8),(-9,4),(.3,7.5)),1),motes(120,((-8,8),(-9,4),(.3,7.5)),2)]
for g in range(G0-6,G1+24):
    b=g/SPB;drift(MT,g,b-20)
    for i,e in enumerate(PN):u=max((b-20.0-.05*i)/.4,0);e.rotation_euler=(-radians(93)*min(u,1)**2,0,0);e.location.y=-Hh/2-Hh*1.2*max(u-1,0)**2;key(e,g,'rotation_euler','location')
    pk=sum(math.exp(-(b-t)*5) for t in CYM if b>=t)
    for k,j in enumerate(ORD):e,m,l=LN[j];t=TT[k];on=sm((b-t)/.1) if b>=t else 0.;lkey(l,g,190*on*(1+.6*pk));ekey(m,g,1.0*on*(1+.4*pk));e.rotation_euler=(.06*sin(b*1.9+j),.05*sin(b*1.4+2*j),0);key(e,g,'rotation_euler')
    for t,o in zip(CYM,Q):u=(b-t)/.16;s=(1.7-.7*eo(u)) if u>0 else .001;o.scale=(s,s,s);key(o,g,'scale')
    lkey(kl,g,70*sum(1 for t in CYM if b>=t)+90*pk)
    T=[19.6]+TT+[24.6];i=max(k for k,t in enumerate(T) if b>=t) if b>=T[0] else 0;t0,t1=T[i],T[min(i+1,len(T)-1)];u=(b-t0)/max(t1-t0,1e-6);X=[-3.,-3.,2.4,-1.2,3.4,-2.2,.6,2.8,-.6,1.8,0,0,0];B.location=(X[i]+(X[i+1]-X[i])*u,-1.4,.3+(4. if i==0 else 1.+1.8*(t1-t0))*hop(u));key(B,g,'location')
    w=wflow(b,20,24,1.);v=sm((b-20.05)/1.0);camblend(cam,E0,Q0,orb(E0+Vector((-1.4*w,1.5*w,-.9*w)),(0,0,3.8-.1*w),radians(-13)*w),(0,0,3.8-.1*w),v);key(cam,g)
print('BUILT s04',round(time.time()-T0,1),flush=True);render(S,G0,G1,lambda g:pipset(ptx,'japan',g),tag='china',mpost=20)
