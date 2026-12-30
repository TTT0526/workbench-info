# LIGHT / JAPAN (beats 16-20), drawn like anime: flat colour, black outlines, a huge setting sun, speed lines that burst on every big-drum hit. The last picture is crumpled into a paper ball and thrown away.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from score import DON,KA
G0,G1=225,281;S=reset();setup(S);world((0,0,0),0.);random.seed(3);PL=empty((0,0,0));PL.rotation_euler=(pi/2,0,0)
def sh(polys,m,d,par=None,at=(0,0)):o=flat(polys,0.);o.parent=par or PL;o.location=(at[0],at[1],d);setm(o,m);return o
sh([rect(-60,-20,60,40)],gradY('sky',[(0,(.9,.24,.04)),(.2,(.36,.03,.13)),(.5,(.05,.012,.11)),(1,(.004,.006,.03))],1.,15.),-8.)
halo=sh([circ(0,0,4.3,72)],FL('halo',(1.,.36,.08),.9),-7.6,at=(0,2.6));sun=sh([circ(0,0,3.3,72)],FL('sun',(1.,.80,.42),1.5),-7.5,at=(0,2.6));fl=sh([star4(0,0,9.,.035)],FL('flare',(1.,.9,.7),.8),-7.4,at=(0,2.6))
sh([rect(-60,-20,60,1.05)],FL('sea',(.018,.010,.05)),-7.);sh([rect(-w,z,w,z+.045) for z,w in((.92,3.1),(.78,2.3),(.62,2.7),(.47,1.6),(.3,2.0),(.14,1.1))],FL('glint',(1.,.5,.12),1.1),-6.9)
CLD=[]
for cx,cz,sc,d in((-6.5,6.6,1.,-6.2),(5.8,7.6,.8,-6.0),(-3.,8.6,.6,-5.6),(7.5,4.6,.7,-5.2)):
    c=sh([circ(dx*sc,dz*sc,r*sc,28) for dx,dz,r in((-1.6,0,.75),(-.6,.35,1.),(.6,.2,.9),(1.6,-.05,.65))]+[rect(-2.1*sc,-.75*sc,2.1*sc,-.05*sc)],FL('cl%d'%len(CLD),(.34,.07,.22)),d,at=(cx,cz));CLD.append((c,cx,cz))
SL=empty((0,0,0));SL.parent=PL;SL.location=(0,3.7,-1.2);tri=[]
for k in range(60):a=2*pi*(k+random.random()*.7)/60;r0=random.uniform(4.6,7.);w=random.uniform(.008,.026);tri.append([(r0*cos(a),r0*sin(a)),(15*cos(a-w),15*sin(a-w)),(15*cos(a+w),15*sin(a+w))])
sl=sh(tri,FL('speed',(1.,1.,1.),1.15),0,par=SL)
KE=empty((0,0,0));KE.parent=PL;KE.location=(0,3.95,0);FJ='DelaGothicOne-Regular.ttf';kf,ko=cglyph2('\u5149',FJ,3.0,.10);ks=cglyph2('\u5149',FJ,3.0,.10)[1]
for o,m,p in((kf,FL('kf',(1.,.98,.93),2.4),(0,0,.16)),(ko,FL('ko',(0,0,0),0.),(0,0,.02)),(ks,FL('ks',(.85,.05,.08),1.),(.24,-.24,0))):o.parent=KE;o.location=p;setm(o,m)
KN=[]
for i,ch in enumerate('\u30d2\u30ab\u30ea'):
    e=empty((0,0,0));e.parent=PL;e.location=(5.1,5.6-i*1.05,.3);f,o=cglyph2(ch,FJ,.85,.06)
    for q,m,d in((f,FL('nf%d'%i,(1.,.84,.10),1.2),.02),(o,FL('no%d'%i,(0,0,0),0.),-.1)):q.parent=e;q.location=(0,0,d);setm(q,m)
    KN.append(e)
SP=[]
for k in range(14):o=sh([star4(0,0,random.uniform(.18,.42),.14)],FL('sp%d'%k,(1.,1.,.92),1.3),random.uniform(.4,1.6),at=(random.uniform(-6.5,6.5),random.uniform(.6,7.4)));SP.append((o,random.uniform(0,6.3),random.uniform(1.5,3.)))
BE=empty((0,0,0));BE.parent=PL;sh([circ(0,0,.38,32)],FL('bo',(0,0,0),0.),0,par=BE);sh([circ(0,0,.30,32)],FL('br',(.9,.05,.04),1.),.01,par=BE);sh([circ(-.1,.11,.07,14)],FL('bh',(1,1,1),1.2),.02,par=BE)
DT=[t for t,_ in DON]
cam=camera(50);E0=Vector((0,-13.5,3.6));Q0=qlook(E0,(0,0,3.6));RG,W=rig(E0,Q0,50,5.);Hh=W*.75;pm,ptx=pipmat(emit=.8,rough=.7,back=(.6,.58,.52));SHT,BASE=grid(W,Hh,48,36);SHT.parent=RG;setm(SHT,pm)
rg=np.random.default_rng(3);D=BASE.copy();D[:,2]=rg.normal(0,.3,len(D));D/=np.linalg.norm(D,axis=1)[:,None]+1e-9;BALL=D*(.42*(1+.14*rg.uniform(-1,1,len(D))))[:,None]
def pre(g):
    b=g/SPB;f=sm((b-16.0)/.42);co=BASE*(1-f)+BALL*f;co[:,2]+=.25*np.sin(f*pi)*np.sin(BASE[:,0]*5+BASE[:,1]*7);setco(SHT,co);pipset(ptx,'shadow',g)
for g in range(G0-6,G1+24):
    b=g/SPB;u=max((b-16.4)/.55,0);SHT.location=(W*.85*u,Hh*(.9*u-1.5*u*u),.5*u);SHT.rotation_euler=(3*u,2*u,5*u);key(SHT,g,'location','rotation_euler');pk=sum(math.exp(-(b-t)*5) for t in DT if b>=t)
    age=min([b-t for t in DT if b>=t],default=9);s=(1+.3*age/.5) if age<.5 else .001;SL.scale=(s,s,1);SL.rotation_euler=(0,0,.4*sum(1 for t in DT if b>=t));key(SL,g,'scale','rotation_euler')
    s=(back((b-16.0)/.3,2.2) if b>=16 else .001)*(1+.07*pk);KE.scale=(s,s,1);key(KE,g,'scale');s=1+.05*pk;sun.scale=(s,s,1);halo.scale=(1+.12*pk,1+.12*pk,1);fl.rotation_euler=(0,0,.12*(b-16));fl.scale=(1+.3*pk,1+.3*pk,1);key(sun,g,'scale');key(halo,g,'scale');key(fl,g,'rotation_euler','scale')
    for c,cx,cz in CLD:c.location.x=cx+.18*(b-16)*(1 if cx<0 else -1);key(c,g,'location')
    for i,e in enumerate(KN):u2=(b-(18.75+.33*i))/.15;s=back(u2,2.4) if u2>0 else .001;e.scale=(s,s,1);key(e,g,'scale')
    for o,ph,sp in SP:s=abs(sin(b*sp+ph))**4+.001;o.scale=(s,s,1);o.rotation_euler=(0,0,.3*b);key(o,g,'scale','rotation_euler')
    T=[15.5]+DT+[20.5];i=max(k for k,t in enumerate(T) if b>=t) if b>=T[0] else 0;t0,t1=T[i],T[min(i+1,len(T)-1)];u=(b-t0)/max(t1-t0,1e-6);X=[3.2,3.2,-2.6,1.2,-3.4,2.8,-1.5,0,0,0];BE.location=(X[i]+(X[i+1]-X[i])*u,.3+(4. if i==0 else 1.+1.8*(t1-t0))*hop(u),1.7);sq=1+.25*hop(min(u*4,1))*(1 if i>0 else 0);BE.scale=(sq,1/sq,1);key(BE,g,'location','scale')
    w=wflow(b,16,20,1.);v=sm((b-16.05)/1.0);camblend(cam,E0,Q0,orb(E0+Vector((1.6*w,1.2*w,-.7*w)),(0.1,0,3.6-.25*w),radians(13)*w),(0.1,0,3.6-.25*w),v);key(cam,g)
print('BUILT s03',round(time.time()-T0,1),flush=True);render(S,G0,G1,pre,tag='japan',mpost=20)
