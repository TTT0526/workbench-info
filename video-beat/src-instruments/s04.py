# TABLA (beats 20-24): the last picture rolls up like a scroll; a pair of tabla on rani-pink ground, a dot rangoli that grows one ring per stroke, the bols stamped clockwise in the corners.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from score import TABLA
G0,G1=281,338;S=reset();setup(S);world((1.,.93,.9),.18);random.seed(2)
setm(plane(90),M('rani',(.36,.012,.10),.85,bump=(300,.2),sheen=.2));CR=M('skin',(.82,.76,.60),.6);BLK=M('syahi',(.012,.012,.014),.42);MG=M('genda',(.80,.30,.012),.7);TL=M('teal',(.012,.30,.30),.7);WH=M('chalk',(.86,.84,.78),.9);LEA=M('leather',(.25,.12,.05),.7)
def tabla(c,R,H,bm,sy,cm):
    e=empty((c[0],c[1],0));L=[setm(lathe([(R*.72,0),(R*1.04,H*.42),(R*1.0,H*.82),(R*.93,H)],96),bm),setm(disc(R*.93,(0,0,H),96,.02),CR),setm(torus(R*.95,.085,(0,0,H),96),LEA),setm(disc(R*.38,(sy[0],sy[1],H+.022),64,.012),BLK),setm(torus(R*.86,.30,(0,0,.16),96),cm)]
    for o in L:o.parent=e
    return e
DY=tabla((1.25,.30),1.25,1.75,woodm((.10,.04,.02),(.30,.14,.06),(1,1,6),.45,.4),(0,0),MG);BY=tabla((-2.15,-.30),1.75,1.55,M('copper',(.72,.33,.16),.24,metal=1),(.32,.2),TL)
RN=[]
for k in range(6):
    r=3.75+.56*k;n=20+6*k;e=join([disc(.17-.008*k,(r*cos(2*pi*i/n),r*sin(2*pi*i/n),.003),20,.02) for i in range(n)]);only(e);bpy.ops.object.transform_apply(location=True);e.location=(-.45,0,0);setm(e,(WH,MG,TL)[k%3]);RN.append(e)
F=ff('Abril');BOL=[]
for (txt,t),(ax,x,y) in zip((('DHA',20),('DHIN',21),('DHA',22),('TUN',23)),((0,-5.3,2.75),(1,5.3,2.75),(1,5.3,-3.25),(0,-5.3,-3.25))):
    o=text(txt,F,.62,.03,.004);place(o,(ax,0,0),(x,y,.01));setm(o,WH);BOL.append((o,t))
B=redball(.3);ST=[t for t,nm in TABLA];TR=[t for t,nm in TABLA if not nm[0].startswith('ghe')] ;GH=[t for t,nm in TABLA if nm[0].startswith('ghe')]
cam=camera(70);HC=12*70/36;E0=Vector((0,0,HC));RG,W=rig(E0,QDOWN,70,HC-4.);Hh=W*.75;pm,ptx=pipmat(emit=.8,rough=.6,back=(.80,.74,.60));SHT,BASE=grid(W,Hh,2,90);SHT.parent=RG;setm(SHT,pm);R0=.42
def pre(g):
    b=g/SPB;yr=-Hh/2+Hh*1.03*cl((b-20.02)/.62);co=BASE.copy();s_=yr-co[:,1];m=s_>0;an=s_[m]/R0;r_=np.maximum(R0-.011*an,.12);co[m,1]=yr-r_*np.sin(an);co[m,2]=R0-r_*np.cos(an);co[:,1]+=Hh*1.3*cl((b-20.62)/.3)**2;setco(SHT,co);pipset(ptx,'china',g)
for g in range(G0-6,G1+24):
    b=g/SPB
    for k,e in enumerate(RN):
        t=ST[min(2*k,len(ST)-1)];u=(b-t)/.3;s=back(u,1.6) if u>0 else .001;e.scale=(s,s,1);e.rotation_euler=(0,0,(1-eo(u))*(1.2 if k%2 else -1.2)+.05*b*(1 if k%2 else -1));key(e,g,'scale','rotation_euler')
    for o,t in BOL:stamp(o,g,b,t,.01,.14,1.5)
    T=[19.5]+TR+[24.6];i=max(k for k,t in enumerate(T) if b>=t) if b>=T[0] else 0;t0,t1=T[i],T[min(i+1,len(T)-1)];u=(b-t0)/max(t1-t0,1e-6);B.location=(1.25+.35*cos(i*2.4),.30+.35*sin(i*2.4),1.75+.03+.3+(4. if i==0 else 1.5*(t1-t0)**1.2)*hop(u));key(B,g,'location')
    s=1-.07*sum(math.exp(-(b-t)*9) for t in GH if b>=t);BY.scale=(1+(1-s)*.5,1+(1-s)*.5,s);key(BY,g,'scale');s=1-.04*sum(math.exp(-(b-t)*12) for t in TR if b>=t);DY.scale=(1,1,s);key(DY,g,'scale')
    u=cl((b-20)/4);v=sm((b-20.1)/1.5);camblend(cam,E0,QDOWN,orbit((0,-.15,.5),23.-.7*u,-5+10*u,77-3*u),(0,-.15,.5),v);key(cam,g)
area((-8,-6,9),(0,0,0),5200,5,(1.,.93,.82));area((7,6,7),(0,0,0),700,10,(.85,.9,1.))
print('BUILT s04',round(time.time()-T0,1),flush=True);render(S,G0,G1,pre,tag='tabla',mpost=20)
