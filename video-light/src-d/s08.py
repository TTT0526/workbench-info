# REFLECTION (beats 36-44): black water. The word stands on it and every piano note is a drop: rings run out from where it lands and bend the reflection.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from score import PIANO,TR
G0,G1=506,619;S=reset();setup(S);world((.4,.5,1.),.006);random.seed(8)
NX,NY=220,130;WX,WY=34.,20.;wt,BASE=grid(WX,WY,NX,NY);wt.location=(0,2,0);setm(wt,M('water',(.55,.6,.7),.035,metal=1.))
for p_ in wt.data.polygons:p_.use_smooth=True
wall=plane(140,(0,14,0));wall.rotation_euler=(pi/2,0,0);setm(wall,M('far',(.004,.005,.008),.9));IV=M('ivory',(.82,.79,.71),.5);LT=[]
for o in glyphs('REFLECTION',ff('Cinzel'),.78,.22,.01,1.1,(0,0,0),anchor=(.5,0,0)):
    p=Vector(o.location);o.rotation_euler=(pi/2,0,0);o.location=(p.x,4.2,p.y+.02);setm(o,IV);LT.append((o,Vector((p.x,4.2,p.y+.02))))
def px(p):
    while p<60+TR:p+=12
    while p>84+TR:p-=12
    return -6.5+13*(p-60-TR)/24
NTS=[(bt,px(p),-.2-1.6*((p*7)%5)/4,v/127*(.5 if d<.25 else 1.)) for bt,d,p,v in PIANO if bt<60];TOP={}
for bt,d,p,v in PIANO:
    if 36<=bt<60:TOP[bt]=max(TOP.get(bt,0),p)
TL=sorted(TOP.items());B=redball(.3);DR=[]
for bt,p in TL:
    if bt<44.5:o=sphere(.07);setm(o,M('drop',(.6,.65,.75),.05,metal=1.));DR.append((o,bt,px(p)))
bx=BASE[:,0];by=BASE[:,1]+2
def pre(g):
    b=g/SPB;z=np.zeros(len(BASE))
    for bt,x,y,a in NTS:
        age=b-bt
        if 0<age<5:r=np.hypot(bx-x,by-y);c=age*2.3;z+=.085*a*math.exp(-age*.75)*np.cos((r-c)*4.2)*np.exp(-((r-c)/1.1)**2)
    co=BASE.copy();co[:,2]=z;setco(wt,co)
k1=spot((-10,-5,2.6),(-8,4.2,.5),0,24,(1.,.9,.78),.05,.5);k2=area((9,6,3),(0,4.2,.8),0,5,(.55,.7,1.));cam=camera(50)
MT=[motes(40,((-8,8),(-6,6),(.3,5)),1),motes(40,((-8,8),(-6,6),(.3,5)),2)]
for g in range(G0-6,G1+24):
    b=g/SPB;drift(MT,g,b-36);sw=sm((b-36.0)/1.6);look(k1,(-10,-5,2.6),(-8+8.3*sw,4.2,.5));key(k1,g);k1.data.spot_size=radians(24+26*sm((b-37.2)/1.3));k1.data.keyframe_insert('spot_size',frame=g);lkey(k1,g,22000*(1+.5*sm((b-37.2)/1.3)));lkey(k2,g,600*sm((b-38.0)/1.5))
    for i,(o,p) in enumerate(LT):o.location=p;key(o,g,'location')
    for o,bt,x in DR:u=(b-bt+.5)/.5;o.location=(x,-.9,7*(1-cl(u)**2)+.05) if 0<=u<1 else (x,-.9,-2);key(o,g,'location')
    i=max([k for k,(t,p) in enumerate(TL) if b>=t],default=-1);t0,p0=TL[i] if i>=0 else (36.,72+TR);t1,p1=TL[i+1] if i+1<len(TL) else (t0+1.5,p0);u=cl((b-t0)/max(t1-t0,1e-6));x=px(p0)+(px(p1)-px(p0))*u
    B.location=(x,.9,.3+.03+(1.3*(t1-t0)**.8)*hop(u)+(6*(1-eo((b-36)/.5)) if i<0 else 0));key(B,g,'location')
    w=wflow(b,36,44);look(cam,Vector((-2.0+4.0*w,-10.5+1.0*w,2.0-.4*w)),Vector((0,3.5,.35)));key(cam,g)
print('BUILT s08',round(time.time()-T0,1),flush=True);render(S,G0,G1,pre,tag='reflect',mpost=20)
