# TITLE + LIGHT (beats 0-8): a dark room. Three clicks: two wall lamps find the title, then a bare bulb comes on over five standing letters. The ball hits the bulb and every shadow in the room starts to swing.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from score import KB
G0,G1=0,113;S=reset();setup(S);world((.6,.7,1.),.012);random.seed(1)
setm(plane(140),woodm((.03,.016,.009),(.11,.06,.03),(1,10,10),.42,.25));VEL=M('velvet',(.30,.012,.025),.8,sheen=1.);CU=[curtain(-1,mat=VEL),curtain(1,mat=VEL)];FT=[point((x,-4.8,.22),0,(1.,.72,.45),.08) for x in(-4.5,-3,-1.5,0,1.5,3,4.5)]
wall=plane(140,(0,3.3,0));wall.rotation_euler=(pi/2,0,0);setm(wall,M('wall',(.10,.098,.095),.92,bump=(220,.2)))
IV=M('ivory',(.82,.79,.71),.6);F=ff('Archivo');L1=text('THIS VIDEO',F,.5,.04,.004,1.04);place(L1,(.5,.5,0),(0,3.27,6.15));L1.rotation_euler=(pi/2,0,0);setm(L1,IV)
L2=text("I'LL SHOW YOU",F,.5,.04,.004,1.04);place(L2,(.5,.5,0),(0,3.27,5.35));L2.rotation_euler=(pi/2,0,0);setm(L2,IV);LT=[]
for o in glyphs('LIGHT',F,1.5,.6,.02,1.05,(0,0,0),anchor=(.5,0,0)):
    p=Vector(o.location);o.rotation_euler=(pi/2,0,0);o.location=(p.x,.9,p.y);setm(o,IV);LT.append(o)
s1=spot((-4,-6,9),(0,3.3,6.25),0,25,(1.,.9,.75),.05,.5);s2=spot((4,-6,9),(0,3.3,5.25),0,25,(1.,.9,.75),.05,.5)
PZ=9.0;CL=5.3;pv=empty((0,2.05,PZ));BM=M('bulb',(1,1,1),.3,emit=((1.,.78,.45),0.));bulb=sphere(.2,(0,0,-CL));setm(bulb,BM);bulb.parent=pv;bulb.visible_shadow=False;cord=rod((0,0,0),(0,0,-CL+.2),.018);setm(cord,M('cord',(.01,.01,.01),.6));cord.parent=pv;cap=cyl(.12,.22,(0,0,-CL+.28),20);setm(cap,M('cap',(.6,.45,.2),.3,metal=1));cap.parent=pv
pl=point((0,0,-CL),0,(1.,.80,.52),.06,pv);fill=area((0,-9,5),(0,1,2.5),0,9,(.7,.8,1.))
B=redball(.34);cam=camera(50);HK=[t for t in KB if 4<=t<8.2]
MT=[motes(130,((-8,8),(-9,3),(.3,8)),1),motes(130,((-8,8),(-9,3),(.3,8)),2)]
for g in range(G0-4,G1+24):
    b=g/SPB;drift(MT,g,b-0)
    for c_ in CU:c_.scale=(1-.46*eo((b+.45)/1.2),1,1);key(c_,g,'scale')
    for f_ in FT:lkey(f_,g,55 if b>=0 else 0)
    b=b;lkey(s1,g,30000 if b>=0 else 0);lkey(s2,g,22000 if b>=1 else 0);L2.scale=(1,1,1) if b>=1 else (.001,.001,.001);key(L2,g,'scale');on=b>=2;pk=sum(math.exp(-(b-t)*6) for t in HK if b>=t)
    lkey(pl,g,(1500+900*pk) if on else 0);ekey(BM,g,(28+14*pk) if on else 0);lkey(fill,g,170 if on else 0)
    th=.62*math.exp(-(b-4)*.10)*sin(2*pi*(b-4)/2.9) if b>=4 else 0.;pv.rotation_euler=(0,th,0);key(pv,g,'rotation_euler')
    if b<4:u=cl((b-3.3)/.7);p=Vector((7.5,-2.5,7.2)).lerp(Vector((.42,1.75,PZ-CL)),u**1.3)
    else:
        T=[4]+[t for t in HK if t>4]+[8.6];i=max(k for k,t in enumerate(T) if b>=t);t0,t1=T[i],T[min(i+1,len(T)-1)];u=(b-t0)/max(t1-t0,1e-6);X=[.42,-3.4,3.6,-1.2,2.2,-4.2,0,0];xa,xb=X[i],X[i+1];ya=1.75 if i==0 else -1.3;za=PZ-CL if i==0 else .34
        p=Vector((xa+(xb-xa)*u,ya+(-1.3-ya)*u,za+(.34-za)*u+(1.2+1.6*(t1-t0))*hop(u)))
    B.location=p;key(B,g,'location')
    w=wflow(b,2,8);t_=Vector((0,0,3.6)).lerp(Vector((0,0,2.7)),w);look(cam,orb(Vector((0,-15.5,3.9)).lerp(Vector((-1.6,-13.6,2.6)),w),t_,radians(-15)*w),t_);key(cam,g)
print('BUILT s01',round(time.time()-T0,1),flush=True);render(S,G0,G1,None,tag='light',mpost=20)
