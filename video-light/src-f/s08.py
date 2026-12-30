# REFLECTION (beats 36-44), in a primeval forest: a black pool between giant trunks. Sun comes down through the canopy in shafts that sweep in from the left, fireflies drift, and every piano note is a drop from the leaves that bends the reflection of the word.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from score import PIANO,TR
G0,G1=506,619;S=reset();setup(S);world((.25,.6,.4),.01);random.seed(8)
NX,NY=220,130;WX,WY=34.,20.;wt,BASE=grid(WX,WY,NX,NY);wt.location=(0,2,0);setm(wt,M('water',(.38,.55,.42),.035,metal=1.))
for p_ in wt.data.polygons:p_.use_smooth=True
wall=plane(140,(0,22,0));wall.rotation_euler=(pi/2,0,0);setm(wall,M('far',(.003,.006,.004),.9));IV=M('ivory',(.82,.79,.71),.5);LT=[]
for o in glyphs('REFLECTION',ff('Cinzel'),.78,.22,.01,1.1,(0,0,0),anchor=(.5,0,0)):
    p=Vector(o.location);o.rotation_euler=(pi/2,0,0);o.location=(p.x,4.2,p.y+.02);setm(o,IV);LT.append((o,Vector((p.x,4.2,p.y+.02))))
BARK=M('bark',(.035,.026,.018),.9,bump=(5,1.));MOSS=M('moss',(.02,.06,.02),.9,bump=(30,.6))
for x,y,r in((-9.5,7.5,1.1),(-5.6,11.,.8),(-1.5,13.5,1.3),(3.4,10.5,.7),(7.6,8.,1.2),(11.5,12.,.9),(-13.,12.,1.4),(1.2,17.,1.),(-7.5,16.,.9),(8.5,16.5,1.1)):
    t=cyl(r,18,(x,y,8.6),20,r*.72);setm(t,BARK);setm(cyl(r*1.5,1.3,(x,y,.4),20,r*.98),MOSS)
VM=M('vine',(.03,.05,.02),.8)
for k in range(22):
    x=random.uniform(-12,12);y=random.uniform(5.,14);z=random.uniform(2.2,7.);p=Vector((x,y,15.))
    for j in range(4):q=Vector((x+.5*sin(j*1.7+k),y+.3*cos(j*1.3+k),15-(15-z)*(j+1)/4));setm(rod(p,q,.035,6),VM);p=q
def frond(L,n,wd):                                    # a fern frond: a stem with pairs of leaflets that get shorter towards the tip
    P=[[(-.03,0),(.03,0),(.012,L),(-.012,L)]]
    for i in range(n):
        u=(i+1)/(n+1);y=L*u;l=wd*(1-u)**.7*(.55+.45*sin(u*pi)**.5)+.08;w=L/n*.42
        for sd in(-1,1):a=sd*radians(62-20*u);P.append([(0,y-w),(l*.6*sin(a)+w*.3,y+l*.6*cos(a)-w*.6),(l*sin(a),y+l*cos(a)),(l*.5*sin(a)-w*.3,y+l*.5*cos(a)+w*.5),(0,y+w)])
    return P
LF=[M('leaf%d'%k,c,.45,sheen=.3) for k,c in enumerate(((.012,.07,.02),(.02,.10,.03),(.01,.05,.025)))]
for k,(x,y,rz,tilt,L) in enumerate(((-7.6,1.5,.5,58,4.6),(-6.6,2.6,-.2,40,3.8),(-8.6,3.6,.9,66,5.),(7.4,1.2,-.5,56,4.4),(6.5,2.8,.3,42,3.6),(8.8,3.4,-1.,68,5.2),(-4.6,6.2,.2,35,3.),(4.8,6.4,-.1,38,3.2),(-10.5,.2,1.2,72,5.6),(10.6,.4,-1.2,70,5.4),(-2.6,7.4,.4,30,2.4),(2.4,7.8,-.3,28,2.6))):
    o=flat(frond(L,15,L*.34),0.);o.rotation_euler=(radians(tilt),0,rz);o.location=(x,y,.05);setm(o,LF[k%3])
    for q in o.data.polygons:q.use_smooth=False
fog((60,46,18),(0,6,8.9),.010,.75)
def px(p):
    while p<60+TR:p+=12
    while p>84+TR:p-=12
    return -6.5+13*(p-60-TR)/24
NTS=[(bt,px(p),-.2-1.6*((p*7)%5)/4,v/127*(.5 if d<.25 else 1.)) for bt,d,p,v in PIANO if bt<60];TOP={}
for bt,d,p,v in PIANO:
    if 36<=bt<60:TOP[bt]=max(TOP.get(bt,0),p)
TL=sorted(TOP.items());B=redball(.3);DR=[]
for bt,p in TL:
    if bt<44.5:o=sphere(.07);setm(o,M('drop',(.6,.7,.62),.05,metal=1.));DR.append((o,bt,px(p)))
bx=BASE[:,0];by=BASE[:,1]+2
def pre(g):
    b=g/SPB;z=np.zeros(len(BASE))
    for bt,x,y,a in NTS:
        age=b-bt
        if 0<age<5:r=np.hypot(bx-x,by-y);c=age*2.3;z+=.085*a*math.exp(-age*.75)*np.cos((r-c)*4.2)*np.exp(-((r-c)/1.1)**2)
    co=BASE.copy();co[:,2]=z;setco(wt,co)
SUN=Vector((-13,-3,16.5));sun=spot(tuple(SUN),(-9,4.2,.5),0,34,(1.,.90,.62),.06,.25);GB=empty(tuple(SUN));GB.rotation_mode='QUATERNION';gp=[]
for k in range(55):x=random.uniform(-1.,1.);y=random.uniform(-1.,1.);gp.append(circ(x,y,random.uniform(.05,.14),8,random.uniform(1.5,3.),random.uniform(0,3.1)))
gb=flat(gp,0.);gb.parent=GB;gb.location=(0,0,-2.6);setm(gb,M('canopy',(0,0,0),1.));k2=area((9,-4,6),(0,4.2,.8),0,8,(.35,.8,.55));bk=area((0,20,10),(0,8,3),0,26,(.55,.9,.45));cam=camera(50)
FF_=[];fm=M('fly',(1,1,1),.4,emit=((.75,1.,.25),30.))
for k in range(34):o=sphere(.035);setm(o,fm);o.visible_shadow=False;FF_.append((o,random.uniform(-9,9),random.uniform(-3,9),random.uniform(.4,4.5),random.uniform(0,6.3),random.uniform(.5,1.4)))
MT=[motes(40,((-8,8),(-6,6),(.3,5)),1),motes(40,((-8,8),(-6,6),(.3,5)),2)]
for g in range(G0-6,G1+24):
    b=g/SPB;drift(MT,g,b-36);sw=sm((b-36.0)/1.8);tg=Vector((-9+9.3*sw+.5*sin(b*.5),4.2,.5));look(sun,tuple(SUN),tuple(tg));key(sun,g);GB.rotation_quaternion=qlook(SUN,tg);GB.keyframe_insert('rotation_quaternion',frame=g);lkey(sun,g,210000*sm((b-35.9)/.6)*(1+.25*sm((b-37.2)/1.3)));lkey(k2,g,900*sm((b-36.4)/1.5));lkey(bk,g,1500*sm((b-36.2)/1.2))
    for i,(o,p) in enumerate(LT):o.location=p;key(o,g,'location')
    for o,bt,x in DR:u=(b-bt+.5)/.5;o.location=(x,-.9,7*(1-cl(u)**2)+.05) if 0<=u<1 else (x,-.9,-2);key(o,g,'location')
    for o,x,y,z,ph,sp in FF_:t=b-36;o.location=(x+.8*sin(t*.4*sp+ph),y+.6*cos(t*.33*sp+ph*2),z+.35*sin(t*.7*sp+ph*3));s=.2+.8*max(sin(t*1.3*sp+ph),0)**2;o.scale=(s,s,s);key(o,g,'location','scale')
    i=max([k for k,(t,p) in enumerate(TL) if b>=t],default=-1);t0,p0=TL[i] if i>=0 else (36.,72+TR);t1,p1=TL[i+1] if i+1<len(TL) else (t0+1.5,p0);u=cl((b-t0)/max(t1-t0,1e-6));x=px(p0)+(px(p1)-px(p0))*u
    B.location=(x,.9,.3+.03+(1.3*(t1-t0)**.8)*hop(u)+(6*(1-eo((b-36)/.5)) if i<0 else 0));key(B,g,'location')
    w=wflow(b,36,44);look(cam,Vector((-3.2+6.4*w,-10.5+1.0*w,2.0-.4*w)),Vector((0,3.5,1.1-.5*w)));key(cam,g)
print('BUILT s08',round(time.time()-T0,1),flush=True);render(S,G0,G1,pre,tag='reflect',mpost=20)
