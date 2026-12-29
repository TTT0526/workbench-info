# SILENCE (beats 28-32): one stroke tears the last picture along a zigzag - and the music stops. In the dark the letters let go and float as if the air were gone; the roll pulls them back into line.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
G0,G1=394,450;S=reset();setup(S);gworld((.6,.7,1.),.02,(1.,.86,.66),.25);random.seed(8)
setm(plane(140),M('floor',(.02,.02,.024),.28,coat=.5));wall=plane(140,(0,4.4,0));wall.rotation_euler=(pi/2,0,0);setm(wall,M('wall',(.022,.024,.032),.92,bump=(240,.25)))
IVm=M('ivory',(.82,.79,.71),.5);LT=[]
for o in glyphs('SILENCE',ff('Jost'),.8,.16,.008,1.45,(0,0,0),anchor=(.5,.5,0)):
    p=Vector(o.location);o.rotation_mode='XYZ';setm(o,IVm);LT.append((o,Vector((p.x,0,p.y+3.7)),Vector((random.uniform(-1,1),random.uniform(-.6,.2),random.uniform(-.8,1))),Vector((random.uniform(-1,1),random.uniform(-1,1),random.uniform(-1,1)))))
DU=[]
for i in range(70):
    o=disc(random.uniform(.012,.03),(0,0,0),6,.01);o.rotation_euler=(pi/2,0,0);setm(o,M('dust',(1,1,1),.5,emit=((1.,.9,.75),1.2)));DU.append((o,Vector((random.uniform(-8,8),random.uniform(-7,3),random.uniform(.3,7.5))),Vector((random.uniform(-1,1),random.uniform(-1,1),random.uniform(-1,1)))*.25))
B=redball(.42);BF=Vector((.25,-.11-.42,3.7));MD=Vector((1.,-.75,.35)).normalized()
cam=camera(50);E0=Vector((0,-15,3.7));Q0=qlook(E0,(0,0,3.7));RG,W=rig(E0,Q0,50,5.);Hh=W*.75;pm,ptx=pipmat(emit=.8,rough=.6,back=(.03,.02,.015));NT=11;ZZ=[(k/NT,.5+(.055 if k%2 else -.055)) for k in range(NT+1)]
PT=piece(ZZ+[(1,1),(0,1)],W,Hh,(0,0),0);PB=piece([(0,0),(1,0)]+ZZ[::-1],W,Hh,(0,0),0);CT,CBm=Vector(PT.location),Vector(PB.location)
for o in(PT,PB):o.parent=RG;setm(o,pm)
kl=area((-7,-6,9),(0,0,3.7),0,3.5,(1.,.88,.68))
for g in range(G0-6,G1+24):
    b=g/SPB;e=eo((b-28.0)/.55)+1.2*cl((b-28.4)/.5)**2
    PT.location=CT+Vector((.06*e,Hh*.55*e,.1*e));PB.location=CBm+Vector((-.06*e,-Hh*.55*e,.1*e));PT.rotation_euler=(0,0,.05*e);PB.rotation_euler=(0,0,.05*e);key(PT,g,'location','rotation_euler');key(PB,g,'location','rotation_euler')
    t=max(b-28,0);fl=(1-math.exp(-t*.9))*(1-sm((b-30.5)/1.05));rl=cl((b-30)/1.6)*(1-cl((b-31.7)/.1))
    d=7*(1-cl((b-27.6)/.4))**1.5 if b<28 else 4.2*(1-math.exp(-t*.7));B.location=BF+MD*d+Vector((0,0,.25*sin(t*.9)));key(B,g,'location')
    for i,(o,p,dv,ax) in enumerate(LT):
        o.location=p+dv*1.9*fl+Vector((.05*rl*sin(b*53+i),0,.05*rl*cos(b*47+i*2)));o.rotation_euler=(pi/2+ax.x*1.3*fl,ax.y*1.6*fl,ax.z*.9*fl);key(o,g,'location','rotation_euler')
    for o,p,dv in DU:o.location=p+dv*t;key(o,g,'location')
    lkey(kl,g,4200*(.25+.75*sm((b-30.4)/1.4)) if b>=28 else 4200)
    u=sm((b-28.05)/3.9);v=sm((b-28.05)/1.2);camblend(cam,E0,Q0,lerp(E0,(1.3,-11.2,3.9),u),(0,0,3.7),v,radians(-5*u));key(cam,g)
area((8,-3,2),(0,0,3.7),380,6,(.6,.75,1.))
print('BUILT s06',round(time.time()-T0,1),flush=True);render(S,G0,G1,lambda g:pipset(ptx,'africa',g),tag='silence',mpost=20)
