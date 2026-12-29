# GONG (beats 28-32): one stroke tears the last picture apart along a zigzag; a bronze gong in the dark, the music stops, the ring hangs, then the roll shakes it and the camera falls into the boss.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
G0,G1=394,450;S=reset();setup(S);gworld((.6,.7,1.),.03,(1.,.82,.55),.35);random.seed(8)
setm(plane(140),M('floor',(.03,.018,.012),.35,coat=.4));wall=plane(140,(0,2.4,0));wall.rotation_euler=(pi/2,0,0);setm(wall,M('nila',(.012,.014,.035),.9,bump=(240,.25)))
WE=empty((0,2.37,0));WE.rotation_euler=(pi/2,0,0);KW=[]
for i in range(-9,10):
    for j in range(0,9):
        x,y=i*1.3,j*1.3-.3;KW+=[circ(x+.33*sx,y+.33*sy,.21,14,2.,radians(45 if sx*sy>0 else -45)) for sx in(-1,1) for sy in(-1,1)]+[circ(x,y,.07,8)]
kw=flat(KW,.006);setm(kw,M('soga',(.36,.20,.05),.45,metal=.7));kw.parent=WE
BRZ=M('gangsa',(.50,.31,.10),.30,metal=1,bump=(14,.05));TK=woodm((.10,.04,.02),(.30,.13,.05),(1,1,6),.4,.5);GD=M('prada',(.85,.60,.20),.25,metal=1)
pv=empty((0,0,7.2));gg=lathe([(0,.62),(.22,.60),(.42,.48),(.56,.28),(.66,.12),(2.55,.02),(2.9,-.06),(3.05,-.3),(3.08,-.75)],128);gg.rotation_euler=(pi/2,0,0);gg.parent=pv;gg.location=(0,0,-3.5);setm(gg,BRZ)
for sx in(-1,1):o=rod((sx*1.6,0,0),(sx*1.6,.3,-.92),.035);setm(o,M('cord',(.45,.05,.03),.8));o.parent=pv
setm(box(10.2,.55,.6,(0,.15,7.5),.05),TK)
for sx in(-1,1):setm(box(.55,.55,7.8,(sx*4.7,.15,3.6),.05),TK);setm(box(.75,.75,.3,(sx*4.7,.15,7.5),.04),GD);setm(box(.9,.9,.25,(sx*4.7,.15,.12),.04),GD)
LT=[]
for o in glyphs('WAIT  FOR  IT',ff('Jost'),.3,.02,.002,1.5,(0,0,0),anchor=(.5,0,0)):
    p=Vector(o.location);o.rotation_euler=(pi/2,0,0);setm(o,M('ivory',(.8,.76,.66),.6,emit=((.8,.7,.5),.6)));LT.append((o,Vector((p.x,-.4,p.y+.42))))
B=redball(.42);hs=rod((0,0,0),(3.2,-.5,-.6),.06);setm(hs,TK);hs.parent=B;BF=Vector((0,-.62-.42,3.7));MD=Vector((1.,-.55,.25)).normalized()
cam=camera(50);E0=Vector((0,-15,3.7));Q0=qlook(E0,(0,0,3.7));RG,W=rig(E0,Q0,50,5.);Hh=W*.75;pm,ptx=pipmat(emit=.8,rough=.6,back=(.03,.02,.015));NT=11;ZZ=[(k/NT,.5+(.055 if k%2 else -.055)) for k in range(NT+1)]
PT=piece(ZZ+[(1,1),(0,1)],W,Hh,(0,0),0);PB=piece([(0,0),(1,0)]+ZZ[::-1],W,Hh,(0,0),0);CT,CBm=Vector(PT.location),Vector(PB.location)
for o in(PT,PB):o.parent=RG;setm(o,pm)
for g in range(G0-6,G1+24):
    b=g/SPB;e=eo((b-28.0)/.55)+1.2*cl((b-28.4)/.5)**2
    PT.location=CT+Vector((.06*e,Hh*.55*e,.1*e));PB.location=CBm+Vector((-.06*e,-Hh*.55*e,.1*e));PT.rotation_euler=(0,0,.05*e);PB.rotation_euler=(0,0,.05*e);key(PT,g,'location','rotation_euler');key(PB,g,'location','rotation_euler')
    d=7*(1-cl((b-27.6)/.4))**1.5 if b<28 else 9*eo((b-28)/1.3);B.location=BF+MD*d;key(B,g,'location')
    t=max(b-28,0);rl=cl((b-30)/2)**2;pv.rotation_euler=(radians(5.5)*math.exp(-t*.45)*sin(t*2.6)*(b>=28)+radians(.9)*rl*sin(b*47),radians(1.1)*rl*sin(b*61),radians(.5)*math.exp(-t*.5)*sin(t*37)*(b>=28));key(pv,g,'rotation_euler')
    for i,(o,p) in enumerate(LT):s=1. if b>=29.0+i*.13 and b<31.6 else .001;o.scale=(s,s,s);o.location=p;key(o,g,'scale','location')
    u=sm((b-28.05)/2.4);w=cl((b-30.35)/1.65)**2.4;v=sm((b-28.05)/1.2);e1=lerp(lerp(E0,(1.7,-13.6,3.1),u),(0,-4.6,3.72),w);camblend(cam,E0,Q0,e1,lerp((0,0,3.7),(0,0,3.7),w),v);key(cam,g)
area((-7,-6,9),(0,0,3.7),5200,3.5,(1.,.86,.62));area((8,-3,2),(0,0,3.7),500,6,(.6,.75,1.));area((0,-10,1),(0,0,1.2),120,4,(1.,.9,.75))
print('BUILT s06',round(time.time()-T0,1),flush=True);render(S,G0,G1,lambda g:pipset(ptx,'djembe',g),tag='gong',mpost=20)
