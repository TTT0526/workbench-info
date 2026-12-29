# CHINA (beats 16-20): the last picture folds shut like a six-panel screen; imperial-yellow silk, vermilion calligraphy, and two bronze cymbals whose clash prints each big character.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from score import TOM,CYM
G0,G1=225,281;S=reset();setup(S);gworld((1.,.95,.85),.16,(1.,.86,.62),.45);random.seed(3)
setm(plane(80),M('silk',(.66,.33,.012),.55,bump=(420,.2),sheen=.15));RED=M('zhu',(.40,.012,.010),.55,bump=(150,.12));INK=M('mo',(.02,.018,.018),.7);BRZ=M('tong',(.86,.60,.24),.2,metal=1,bump=(10,.02))
setm(bars([s for w,h in((9.45,6.95),(9.15,6.65)) for s in(((-w/2,-h/2),(w/2,-h/2)),((w/2,-h/2),(w/2,h/2)),((w/2,h/2),(-w/2,h/2)),((-w/2,h/2),(-w/2,-h/2)))],.045,.006,.003),RED)
F='MaShanZheng-Regular.ttf';QP=[Vector((-2.15,.55,0)),Vector((2.2,.55,0))];Q=[]
for p in QP:o=cglyph('\u9535',F,3.5,.05,.008);o.location=(p.x,p.y,.02);setm(o,RED);Q.append(o)
DG=[]
for i in range(len(TOM)):o=cglyph('\u549a',F,.74,.02);o.location=(-4.18+i*.93,-2.72,.02);o.rotation_euler=(0,0,radians(random.uniform(-9,9)));setm(o,INK);DG.append(o)
def cymbal():
    e=empty();c=lathe([(0,.34),(.22,.33),(.46,.26),(.60,.15),(.85,.10),(2.15,0.)],128);setm(c,BRZ);c.parent=e;k=sphere(.13,(0,0,.36));setm(k,RED);k.parent=e;r=bars([((0,0),(.25,-1.9))],.16,.012,.34);setm(r,RED);r.parent=e;return e
CA,CB=cymbal(),cymbal();DA=Vector((-1,.42,0)).normalized();DB=-DA
cam=camera(70);HC=10*70/36;E0=Vector((0,0,HC));RG,W=rig(E0,QDOWN,70,HC-3.4);Hh=W*.75;pm,ptx=pipmat(emit=.8,rough=.5,back=(.55,.38,.10));NP=6;PN=[]
for i in range(NP):o=piece(((i/NP,0),((i+1)/NP,0),((i+1)/NP,1),(i/NP,1)),W,Hh,(0,0),0);o.parent=RG;setm(o,pm);PN.append(o)
for g in range(G0-6,G1+24):
    b=g/SPB;th=radians(87)*sm((b-16.02)/.5);sx=-W*1.5*cl((b-16.45)/.4)**2;p=W/NP
    for i,o in enumerate(PN):o.location=(-W/2+(i+.5)*p*cos(th)+sx,0,p/2*sin(th));o.rotation_euler=(0,th if i%2 else -th,0);key(o,g,'location','rotation_euler')
    for k,(t,P_) in enumerate(zip(CYM,QP)):
        if t-.5<=b<t+.6 or (k==0 and b<t) or (k==1 and b>=t):
            u=(b-t)/.45;d=7.5*(1-eo(u+1))+.0 if u<0 else 9.5*cl(u/1.2)**1.6;sh=.5 if abs(u)<.05 else 0
            CA.location=P_+DA*(.5+d)+Vector((0,0,.12));CB.location=P_+DB*(.5+d)+Vector((0,0,.55));CA.rotation_euler=(radians(5),0,b*2.);CB.rotation_euler=(radians(-9),radians(4),-b*2.)
    key(CA,g,'location','rotation_euler');key(CB,g,'location','rotation_euler')
    for t,o in zip(CYM,Q):s=1+.10*math.exp(-(b-t)*6) if b>=t else .001;o.scale=(s,s,1);key(o,g,'scale')
    for (t,_,_),o in zip(TOM,DG):stamp(o,g,b,t,.02,.12,1.6)
    u=cl((b-16)/4);v=sm((b-16.03)/1.1);pk=sum(math.exp(-(b-t)*5) for t in CYM if b>=t);jx=.12*pk*sin(b*40);jy=.12*pk*cos(b*33)
    camblend(cam,E0,QDOWN,orbit((jx,jy,0),19.2-.8*u-1.1*pk,-6+10*u,83-6*u),(jx,jy,0),v,radians(4-8*u));key(cam,g)
area((7,6,7),(0,0,0),1500,4.5,(1.,.92,.80));area((-5,-6,9),(0,0,0),150,12,(.85,.9,1.))
print('BUILT s03',round(time.time()-T0,1),flush=True);render(S,G0,G1,lambda g:pipset(ptx,'taiko',g),tag='china',mpost=20)
