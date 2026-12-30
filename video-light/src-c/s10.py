# PRISM (beats 52-60): the last picture is a sliding puzzle whose tiles slide off the table. One white beam goes into a glass prism; a colour comes out on every brass stab, and in the next bar each colour lights its own letter.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from score import BR,KB
G0,G1=731,844;S=reset();setup(S,bounces=None);world((.5,.6,1.),.008);random.seed(10)
setm(plane(200),M('table',(.014,.014,.018),.2,coat=.5));EX=Vector((0,1.5,0));SRC=Vector((0,10.5,0))
tri=[(-1.15,1.5),(1.15,1.5),(0,3.5)];me=bpy.data.meshes.new('pr');n=3;me.from_pydata([(x,y,0) for x,y in tri]+[(x,y,1.5) for x,y in tri],[],[(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2),(2,5,3,0)]);pr=bpy.data.objects.new('pr',me);S.collection.objects.link(pr)
gm=bpy.data.materials.new('glass');gm.use_nodes=True;bs=gm.node_tree.nodes['Principled BSDF'];bs.inputs['Transmission Weight'].default_value=1.;bs.inputs['Roughness'].default_value=.03;bs.inputs['IOR'].default_value=1.5;bs.inputs['Base Color'].default_value=(.9,.95,1.,1);setm(pr,gm)
def ribbon(p0,ang,L,w0,w1,col,z):
    m=M('ray%d'%int(z*1e4),(0,0,0),.5,emit=(col,0.));o=flat([[(0,-w0/2),(L,-w1/2),(L,w1/2),(0,w0/2)]],z);o.location=(p0[0],p0[1],0);o.rotation_euler=(0,0,ang);setm(o,m);o.visible_shadow=False;return o,m
WB=ribbon(SRC,-pi/2,8.0,.16,.16,(1.,1.,1.),.012);COL=[(1.,.03,.02),(1.,.42,.02),(.05,.85,.12),(.03,.18,1.),(.5,.04,1.)];ANG=[-38,-19,0,19,38];RY=[];LT=[];F=ff('Syne')
for i,(c,a) in enumerate(zip(COL,ANG)):
    a_=radians(a);dv=Vector((sin(a_),-cos(a_),0));RY.append(ribbon(EX,math.atan2(dv.y,dv.x),4.7,.06,.5,c,.014+.001*i));m=M('lt%d'%i,(.22,.22,.22),.5,emit=(c,0.));o=text('PRISM'[i],F,1.0,.14,.01);place(o,(.5,.5,0),tuple(EX+dv*5.55+Vector((0,0,.0))));setm(o,m);LT.append((o,m,point(tuple(EX+dv*5.4+Vector((0,0,1.2))),0,c,.3)))
lamp=cyl(.45,.9,(0,10.9,.45),24);lamp.rotation_euler=(pi/2,0,0);setm(lamp,M('lamp',(.02,.02,.02),.4,metal=1));area((0,-2,12),(0,-1,0),90,14,(.7,.8,1.));B=redball(.3)
ST=[x[0] for x in BR if 52<=x[0]<56];S2=[x[0] for x in BR if 56<=x[0]<60];HK=[t for t in KB if 52<=t<60]
cam=camera(60);HC=13*60/36;E0=Vector((0,-1.6,HC));RG,W=rig(E0,QDOWN,60,HC-6.);Hh=W*.75;pm,ptx=pipmat(emit=.8,rough=.6,back=(.02,.02,.02));TL=[];NX_,NY_=4,3
for j in range(NY_):
    for i in range(NX_):o=piece(((i/NX_,j/NY_),((i+1)/NX_,j/NY_),((i+1)/NX_,(j+1)/NY_),(i/NX_,(j+1)/NY_)),W,Hh,(0,0),0);o.parent=RG;setm(o,pm);TL.append((o,Vector(o.location),i,j))
for g in range(G0-6,G1+24):
    b=g/SPB
    for o,p,i,j in TL:
        u=cl((b-52.0-.05*(i+2*j))/.5)**2;dx,dy=((1,0),(0,1),(-1,0),(0,-1))[(i+j)%4];o.location=p+Vector((dx*W*1.1*u,dy*Hh*1.2*u,0));o.scale=(1,1,1) if b<52.85 else (.001,.001,.001);key(o,g,'location','scale')
    pk=sum(math.exp(-(b-t)*6) for t in HK if b>=t);WB[0].scale=(max(sm((b-52.0)/.5),.001),1,1);key(WB[0],g,'scale');ekey(WB[1],g,5+3*pk)
    for i,(o,m) in enumerate(RY):o.scale=(max(eo((b-ST[i])/.22),.001) if b>=ST[i] else .001,1,1);key(o,g,'scale');ekey(m,g,3.2+2.2*pk)
    for i,(o,m,l) in enumerate(LT):on=sm((b-S2[i])/.1) if b>=S2[i] else 0.;ekey(m,g,2.4*on*(1+.5*pk));lkey(l,g,140*on);o.location.z=.0+.35*hop((b-S2[i])/.5) if b>=S2[i] else 0.;key(o,g,'location')
    T=[51.5]+S2+[60.0];i=max(k for k,t in enumerate(T) if b>=t) if b>=T[0] else 0;t0,t1=T[i],T[min(i+1,len(T)-1)];u=cl((b-t0)/max(t1-t0,1e-6));P=[Vector((-5,-8,0))]+[Vector((o.location.x,o.location.y,0)) for o,_,_ in LT]+[Vector((0,10.4,.3))];pa,pb=P[i],P[min(i+1,len(P)-1)]
    p=pa.lerp(pb,u if i<6 else 1);B.location=(p.x,p.y,.3+.2+(1.0+1.5*(t1-t0))*hop(u)*(1 if i<5 else .6));key(B,g,'location')
    w=wsurge(b,52,60);v=sm((b-52.15)/1.6);camblend(cam,E0,QDOWN,orbit((0,-.6+2.2*sm((b-58.6)/1.4),0),20.5-1.5*w,-14+26*w,56-14*w-10*sm((b-58.6)/1.4)),(0,-.6+2.2*sm((b-58.6)/1.4),0),v);key(cam,g)
print('BUILT s10',round(time.time()-T0,1),flush=True);render(S,G0,G1,lambda g:pipset(ptx,'focus',g),tag='prism',mpost=4)
