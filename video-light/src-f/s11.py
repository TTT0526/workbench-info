# LIGHTS OUT (beats 60-64): the ball has hit the lamp. One bare bulb swings and dies; the last two words are only there as long as it glows. Then black.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
G0,G1=844,900;S=reset();setup(S);world((.6,.7,1.),.004);random.seed(11)
setm(plane(140),woodm((.03,.016,.009),(.11,.06,.03),(1,10,10),.42,.25));VEL=M('velvet',(.30,.012,.025),.8,sheen=1.);CU=[curtain(-1,mat=VEL),curtain(1,mat=VEL)];FT=[point((x,-4.8,.22),0,(1.,.72,.45),.08) for x in(-4.5,-3,-1.5,0,1.5,3,4.5)]
wall=plane(140,(0,3.3,0));wall.rotation_euler=(pi/2,0,0);setm(wall,M('wall',(.10,.098,.095),.92,bump=(220,.2)))
IV=M('ivory',(.82,.79,.71),.6);F=ff('Archivo')
for t_,z in(('LIGHTS',4.45),('OUT.',3.0)):o=text(t_,F,1.15,.12,.008,1.04);place(o,(.5,.5,0),(0,3.2,z));o.rotation_euler=(pi/2,0,0);setm(o,IV)
PZ=10.5;CL=5.2;pv=empty((0,1.6,PZ));BM=M('bulb',(1,1,1),.3,emit=((1.,.6,.3),0.));bulb=sphere(.2,(0,0,-CL));setm(bulb,BM);bulb.parent=pv;bulb.visible_shadow=False;cord=rod((0,0,0),(0,0,-CL+.2),.018);setm(cord,M('cord',(.01,.01,.01),.6));cord.parent=pv;cap=cyl(.12,.22,(0,0,-CL+.28),20);setm(cap,M('cap',(.6,.45,.2),.3,metal=1));cap.parent=pv
pl=point((0,0,-CL),0,(1.,.72,.45),.06,pv);B=redball(.3);cam=camera(50)
MT=[motes(130,((-8,8),(-9,3),(.3,8)),1),motes(130,((-8,8),(-9,3),(.3,8)),2)]
for g in range(G0-6,G1+6):
    b=g/SPB;drift(MT,g,b-60)
    for c_ in CU:c_.scale=(.54+.47*sm((b-60.6)/2.0),1,1);key(c_,g,'scale')
    for f_ in FT:lkey(f_,g,55*math.exp(-max(b-60,0)*.9))
    b=b;t=max(b-60,0);k=math.exp(-t*1.25)*(1-sm((t-2.3)/.8));lkey(pl,g,1700*k);ekey(BM,g,30*k);pv.rotation_euler=(0,.85*math.exp(-t*.22)*cos(2*pi*t/2.6),0);key(pv,g,'rotation_euler')
    z=5.3;v=0;y=.3;tt=t*60/128.;h0=5.0;T1=math.sqrt(2*h0/9.8);
    if tt<T1:z=.3+h0-4.9*tt*tt
    else:
        tr=tt-T1;e=.5;vv=9.8*T1*e;z=.3
        while vv>.3:
            d=2*vv/9.8
            if tr<d:z=.3+vv*tr-4.9*tr*tr;break
            tr-=d;vv*=e
    B.location=(1.4+1.5*tt,.9,z);key(B,g,'location')
    look(cam,Vector((.8-.5*sm(t/4),-13.5+.8*sm(t/4),3.2)),Vector((0,3.3,3.7)));key(cam,g)
print('BUILT s11',round(time.time()-T0,1),flush=True);render(S,G0,G1,None,tag='end',mpost=2)
