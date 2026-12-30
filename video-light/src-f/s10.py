# PRISM (beats 52-60), drawn as a cartoon: flat colour, thick ink outlines, halftone dots, a crystal with a face. The last picture is a sliding puzzle whose tiles slide away. One white beam goes in; a colour comes out on every brass stab and, in the next bar, each colour pops its own letter.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from score import BR,KB
G0,G1=731,844;S=reset();setup(S);world((0,0,0),0.);random.seed(10);PL=empty((0,0,0));PL.rotation_euler=(pi/2,0,0)
def sh(polys,m,d,par=None,at=(0,0)):o=flat(polys,0.);o.parent=par or PL;o.location=(at[0],at[1],d);setm(o,m);return o
def grp(x,y,d=0.):e=empty((0,0,0));e.parent=PL;e.location=(x,y,d);return e
INK=FL('ink',(0,0,0),0.);WH=FL('white',(1,1,1),1.6)
sh([rect(-40,-15,40,25)],gradY('bg',[(0,(.006,.008,.04)),(.6,(.02,.01,.07)),(1,(.04,.014,.09))],0.,8.),-3.)
sh([circ(-7.2+.44*i+(.22 if j%2 else 0),-.4+.38*j,.02+.15*max(0,1-j/20.)**1.4,10) for j in range(22) for i in range(34)],FL('dots',(.05,.035,.16)),-2.9)
SB=grp(-.3,4.5,-2.6);sh([[(0,0),(16*cos(2*pi*k/14-.1),16*sin(2*pi*k/14-.1)),(16*cos(2*pi*k/14+.1),16*sin(2*pi*k/14+.1))] for k in range(14)],FL('burst',(.040,.022,.11)),0,par=SB)
PR=grp(-.3,4.55,.3);tri=[(-.85,-1.05),(.85,-1.05),(1.35,.15),(.6,1.3),(-.6,1.3),(-1.35,.15)];cg=(0,.13);sh([[(cg[0]+(x-cg[0])*1.14,cg[1]+(y-cg[1])*1.14) for x,y in tri]],INK,0,par=PR);sh([rect(-1.3,.13,1.3,.17),[(-.62,1.3),(-.58,1.3),(-.28,.15),(-.32,.15)],[(.58,1.3),(.62,1.3),(.32,.15),(.28,.15)]],FL('facet',(.25,.55,.95),1.),.015,par=PR);sh([tri],gradY('glass',[(0,(.30,.70,1.)),(1,(.86,.97,1.))],-1.,1.3,1.25),.01,par=PR)
sh([[(-.86,-.82),(-.62,-.82),(-.06,.86),(-.14,.98)]],WH,.02,par=PR);EY=grp(0,-.28,.03);EY.parent=PR;sh([circ(-.34,0,.2,22,.82),circ(.34,0,.2,22,.82)],WH,0,par=EY);sh([circ(-.30,-.03,.09,14),circ(.38,-.03,.09,14)],INK,.01,par=EY)
sh([[(.22*cos(a),-.66+.13*sin(a)) for a in [pi+pi*k/10 for k in range(11)]]+[(.22*cos(a),-.66+.06*sin(a)) for a in [2*pi-pi*k/10 for k in range(11)]]],INK,.03,par=PR)
WBe=grp(-8.,4.6,.2);sh([rect(0,-.21,7.05,.21)],INK,0,par=WBe);sh([rect(0,-.13,7.02,.13)],WH,.01,par=WBe)
COL=[(1.,.10,.08),(1.,.68,.04),(.12,.85,.22),(.10,.42,1.),(.66,.22,1.)];LX=[-2.9,-1.45,0,1.45,2.9];P0=Vector((-.3,3.5));RY=[];LT=[];FB=ff('Bangers')
for i,(c,x) in enumerate(zip(COL,LX)):
    d=Vector((x,2.45))-P0;L=d.length;e=grp(P0.x,P0.y,.1+.01*i);e.rotation_euler=(0,0,math.atan2(d.y,d.x));sh([[(0,-.12),(L,-.42),(L,.42),(0,.12)]],INK,0,par=e);sh([[(0.05,-.06),(L-.04,-.34),(L-.04,.34),(.05,.06)]],FL('ray%d'%i,c,.9),.005,par=e);RY.append(e)
    le=grp(x,1.35,.5);ol=text('PRISM'[i],FB,1.5,.001,.085,bres=0);place(ol,(.5,.5,0));ol.parent=le;ol.location=(0,0,-.1);setm(ol,INK);s2=text('PRISM'[i],FB,1.5,.001,.085,bres=0);place(s2,(.5,.5,0));s2.parent=le;s2.location=(.13,-.13,-.3);setm(s2,INK)
    f0=text('PRISM'[i],FB,1.5,0,0);place(f0,(.5,.5,0));f0.parent=le;f0.location=(0,0,.1);setm(f0,FL('lo%d'%i,(.05,.04,.15)));f1=text('PRISM'[i],FB,1.5,0,0);place(f1,(.5,.5,0));f1.parent=le;f1.location=(0,0,.12);setm(f1,FL('hi%d'%i,c,1.))
    st=sh([star4(0,0,1.5,.6,9)],FL('pow%d'%i,(1.,.92,.25),1.4),-.2,at=(x,1.35));LT.append((le,f1,st))
BE=grp(0,0,1.2);sh([circ(0,0,.38,32)],INK,0,par=BE);sh([circ(0,0,.30,32)],FL('br',(.9,.05,.04),1.),.01,par=BE);sh([circ(-.1,.11,.07,14)],WH,.02,par=BE)
ST=[x[0] for x in BR if 52<=x[0]<56];S2=[x[0] for x in BR if 56<=x[0]<60];HK=[t for t in KB if 52<=t<60]
cam=camera(50);E0=Vector((0,-13.5,3.6));Q0=qlook(E0,(0,0,3.6));RG,W=rig(E0,Q0,50,5.);Hh=W*.75;pm,ptx=pipmat(emit=.8,rough=.6,back=(.02,.02,.02));TL=[];NX_,NY_=4,3
for j in range(NY_):
    for i in range(NX_):o=piece(((i/NX_,j/NY_),((i+1)/NX_,j/NY_),((i+1)/NX_,(j+1)/NY_),(i/NX_,(j+1)/NY_)),W,Hh,(0,0),0);o.parent=RG;setm(o,pm);TL.append((o,Vector(o.location),i,j))
for g in range(G0-6,G1+24):
    b=g/SPB
    for o,p,i,j in TL:
        u=cl((b-52.0-.05*(i+2*j))/.5)**2;dx,dy=((1,0),(0,1),(-1,0),(0,-1))[(i+j)%4];o.location=p+Vector((dx*W*1.1*u,dy*Hh*1.2*u,0));o.scale=(1,1,1) if b<52.85 else (.001,.001,.001);key(o,g,'location','scale')
    pk=sum(math.exp(-(b-t)*6) for t in HK if b>=t);WBe.scale=(max(eo((b-52.0)/.45),.001),1+.25*pk,1);key(WBe,g,'scale');PR.scale=(1+.09*pk,1-.07*pk,1);PR.rotation_euler=(0,0,.05*sin(b*pi/2));key(PR,g,'scale','rotation_euler')
    EY.scale=(1,.12 if (b%2.)<.09 else 1,1);key(EY,g,'scale');SB.rotation_euler=(0,0,.12*(b-52));SB.scale=(1+.06*pk,1+.06*pk,1);key(SB,g,'rotation_euler','scale')
    for i,e in enumerate(RY):e.scale=(max(back((b-ST[i])/.25,1.6),.001) if b>=ST[i] else .001,1+.3*pk,1);key(e,g,'scale')
    for i,(le,f1,st) in enumerate(LT):
        u=b-S2[i];a=sm((b-52.5-.08*i)/.3);s=a*(1+.45*math.exp(-u*5)*cos(u*9) if u>=0 else 1)*(1+.04*pk);le.scale=(max(s,.001),max(a*(1-.3*math.exp(-u*5)*cos(u*9)) if u>=0 else a,.001),1);key(le,g,'scale');f1.scale=(1,1,1) if u>=0 else (.001,.001,.001);key(f1,g,'scale')
        s=back(u/.14,2.)*(1-sm((u-.3)/.5)) if u>=0 else 0;st.scale=(max(s,.001),max(s,.001),1);st.rotation_euler=(0,0,.5*u);key(st,g,'scale','rotation_euler')
    T=[51.5]+S2+[59.55];i=max(k for k,t in enumerate(T) if b>=t) if b>=T[0] else 0;t0,t1=T[i],T[min(i+1,len(T)-1)];u=cl((b-t0)/max(t1-t0,1e-6));P=[Vector((-5.6,1.))]+[Vector((x,2.5)) for x in LX]+[Vector((2.9,2.5))];pa,pb=P[i],P[min(i+1,len(P)-1)];p=pa.lerp(pb,u)
    z=cl((b-59.55)/.45)**2;BE.location=(p.x,p.y+(.55+.8*(t1-t0))*hop(u)*(1 if i<6 else 0)+7.5*z,1.2);sq=1+.3*hop(min(u*5,1))*(1 if 0<i<6 else 0);BE.scale=(sq*(1-.25*z),(1+.6*z)/sq,1);key(BE,g,'location','scale')
    w=wflow(b,52,60);v=sm((b-52.15)/1.2);camblend(cam,E0,Q0,orb(E0+Vector((0,1.3*w,-.25*w)),(0,0,3.6-.15*w),radians(-6+12*w)),(0,0,3.6-.15*w),v);key(cam,g)
print('BUILT s10',round(time.time()-T0,1),flush=True);render(S,G0,G1,lambda g:pipset(ptx,'focus',g),tag='prism',mpost=4)
