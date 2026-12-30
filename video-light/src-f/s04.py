# LIGHT / CHINA (beats 20-24), played as a shadow-puppet show: a glowing screen, cut-out lanterns on sticks that swing in one per drum stroke, and the two characters for lamplight swung up by the cymbals. The last picture falls away as ten tall tiles.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from score import TOM,CYM
G0,G1=281,338;S=reset();setup(S);world((0,0,0),0.);random.seed(4);PL=empty((0,0,0));PL.rotation_euler=(pi/2,0,0)
def sh(polys,m,d,par=None,at=(0,0)):o=flat(polys,0.);o.parent=par or PL;o.location=(at[0],at[1],d);setm(o,m);return o
sh([rect(-40,-15,40,25)],gradR('screen',[(0,(.95,.50,.15)),(.33,(.50,.19,.04)),(.7,(.07,.02,.006)),(1,(.012,.004,.002))],(0,3.9),9.,.6),-.8)
BLK=FL('ying',(.035,.008,.004),1.);RED=FL('hong',(.62,.03,.015),1.);DRK=FL('anhong',(.28,.012,.008),1.);GLD=FL('jin',(1.,.60,.14),1.25);LN=[]
POS=[(-5.0,6.0),(-2.5,6.6),(0,6.2),(2.5,6.6),(5.0,6.0),(-5.3,1.8),(-2.9,1.35),(2.9,1.35),(5.3,1.8)];ORD=[2,0,4,6,7,1,3,5,8]
for k,(x,z) in enumerate(POS):
    up=z>4;pz=11.5 if up else -4.5;L=abs(pz-z);sg=-1 if up else 1;e=empty((0,0,0));e.parent=PL;e.location=(x,pz,.1+.04*k);c=(0,sg*L)
    sh([rect(-.035,min(0,sg*L),.035,max(0,sg*L))],BLK,0,par=e);sh([circ(c[0],c[1],.80,36,.86)],BLK,.005,par=e);sh([circ(c[0],c[1],.71,36,.84)],RED,.01,par=e)
    sh([circ(c[0]+dx,c[1],.70,24,.13) for dx in(-.36,0,.36)],DRK,.015,par=e);sh([rect(-.36,c[1]+.68,.36,c[1]+.84),rect(-.36,c[1]-.84,.36,c[1]-.68)]+[circ(c[0]+dx,c[1],.06,4) for dx in(-.18,.18)],GLD,.02,par=e)
    sh([rect(-.03,c[1]-1.55,.03,c[1]-.84)],RED,.012,par=e);sh([rect(-.09,c[1]-1.75,.09,c[1]-1.5)],GLD,.02,par=e);LN.append((e,x,up))
F='ZCOOLKuaiLe-Regular.ttf';Q=[]
for ch,x in(('\u706f',-1.8),('\u5149',1.9)):
    e=empty((0,0,0));e.parent=PL;e.location=(x,-5.,.5);f,o=cglyph2(ch,F,3.1,.085);Lc=8.85
    for q,m,d in((f,BLK,.14),(o,GLD,0)):q.parent=e;q.location=(0,Lc,d);setm(q,m)
    sh([rect(-.04,0,.04,Lc-1.4)],BLK,-.01,par=e);Q.append((e,x))
BE=empty((0,0,0));BE.parent=PL;sh([circ(0,0,.36,32)],BLK,0,par=BE);sh([circ(0,0,.29,32)],FL('br',(.9,.06,.03),1.),.01,par=BE)
TT=[t for t,_,_ in TOM]
cam=camera(50);E0=Vector((0,-13.5,3.8));Q0=qlook(E0,(0,0,3.8));RG,W=rig(E0,Q0,50,5.);Hh=W*.75;pm,ptx=pipmat(emit=.8,rough=.6,back=(.03,.02,.02));NP=10;PN=[]
for i in range(NP):
    e=empty((0,0,0));e.parent=RG;e.location=((i+.5)/NP*W-W/2,-Hh/2,0);o=piece(((i/NP,0),((i+1)/NP,0),((i+1)/NP,1),(i/NP,1)),W,Hh,(0,0),0);o.parent=e;o.location=(0,Hh/2,0);setm(o,pm);PN.append(e)
for g in range(G0-6,G1+24):
    b=g/SPB
    for i,e in enumerate(PN):u=max((b-20.0-.05*i)/.4,0);e.rotation_euler=(-radians(93)*min(u,1)**2,0,0);e.location.y=-Hh/2-Hh*1.2*max(u-1,0)**2;key(e,g,'rotation_euler','location')
    for k,j in enumerate(ORD):
        e,x,up=LN[j];t=TT[k];u=(b-t)/.34;A=radians(70)*(1 if (x<=0)==up else -1);e.rotation_euler=(0,0,A*(1-back(u,2.2)) if u>0 else A);e.rotation_euler.z+=.035*sin(b*2.1+j) if u>1 else 0;s=1 if u>0 else .001;e.scale=(s,s,1);key(e,g,'rotation_euler','scale')
    for (e,x),t in zip(Q,CYM):u=(b-t)/.3;A=radians(55)*(1 if x<0 else -1);e.rotation_euler=(0,0,A*(1-back(u,2.)) if u>0 else A);e.rotation_euler.z+=.02*sin(b*1.7+x) if u>1 else 0;s=1 if u>0 else .001;e.scale=(s,s,1);key(e,g,'rotation_euler','scale')
    T=[19.6]+TT+[24.6];i=max(k for k,t in enumerate(T) if b>=t) if b>=T[0] else 0;t0,t1=T[i],T[min(i+1,len(T)-1)];u=(b-t0)/max(t1-t0,1e-6);X=[-3.,-3.,2.4,-1.2,3.4,-2.2,.6,2.8,-.6,1.8,0,0,0];BE.location=(X[i]+(X[i+1]-X[i])*u,.4+(4. if i==0 else 1.+1.8*(t1-t0))*hop(u),1.2);key(BE,g,'location')
    w=wflow(b,20,24,1.);v=sm((b-20.05)/1.0);camblend(cam,E0,Q0,orb(E0+Vector((-1.4*w,1.5*w,-.9*w)),(0,0,3.8-.1*w),radians(-13)*w),(0,0,3.8-.1*w),v);key(cam,g)
print('BUILT s04',round(time.time()-T0,1),flush=True);render(S,G0,G1,lambda g:pipset(ptx,'japan',g),tag='china',mpost=20)
