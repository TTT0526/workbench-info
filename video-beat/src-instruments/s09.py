# BRASS (beats 48-56): the last picture is sucked into the bell of a horn like air into a vacuum - then every stab blows a ring back out. Polished brass letters, velvet curtain.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from score import BR
G0,G1=675,788;S=reset();setup(S);gworld((1.,.9,.8),.05,(1.,.9,.74),.75);random.seed(9)
setm(plane(140),M('stage',(.02,.012,.012),.22,coat=.5));cu,CV=grid(44,18,300,2);cu.rotation_euler=(pi/2,0,0);cu.location=(0,5.2,8);co=CV.copy();co[:,2]=.5*np.sin(co[:,0]*3.1)+.15*np.sin(co[:,0]*7.7+1);setco(cu,co);setm(cu,M('velvet',(.085,.004,.011),.95,sheen=.8))
BRS=M('brass',(.93,.68,.28),.10,metal=1);Mw=Vector((1.5,0.,3.3));dv=Vector((-.42,-1,.10)).normalized();be=empty(Mw);be.rotation_mode='QUATERNION';be.rotation_quaternion=dv.to_track_quat('Z','Y')
L=[lathe([(.16+2.3*(k/40)**5,-5.5+5.5*k/40) for k in range(41)]+[(2.52,.03),(2.56,-.05),(2.50,-.12)],128),cyl(.16,7,(0,0,-9),24)]
for k in range(3):o=cyl(.30,2.3,(0,.2,-6.6-.8*k),24);o.rotation_euler=(pi/2,0,0);L.append(o);o=cyl(.2,.12,(0,-1.25,-6.6-.8*k),24);o.rotation_euler=(pi/2,0,0);L.append(o)
for o in L:setm(o,BRS);o.parent=be
LT=[]
for o in glyphs('BRASS',ff('Bodoni'),1.75,.5,.02,1.03,(0,0,0),width=4.2):
    p=Vector(o.location);o.rotation_euler=(pi/2,0,0);setm(o,BRS);LT.append((o,Vector((p.x-4.9,-1.7,p.y))))
STB=sorted(set(t for t,_,_,_ in BR if t<60));RNG=[]
for t in STB:o=torus(1.,.018,(0,0,0),96);setm(o,M('air',(1,1,1),.3,emit=((1.,.80,.5),1.1)));o.parent=be;RNG.append((o,t))
B=redball(.42);B.parent=be
cam=camera(50);E0=Vector((-.8,-13,3.3));Q0=qlook(E0,(.1,0,3.1));RG,W=rig(E0,Q0,50,5.);Hh=W*.75;pm,ptx=pipmat(emit=.8,rough=.6,back=(.5,.3,.1));SHT,BASE=grid(W,Hh,64,48);SHT.parent=RG;setm(SHT,pm)
bpy.context.view_layer.update();IM=RG.matrix_world.inverted();ML=IM@Mw;TLc=IM@(Mw-dv*4.5);D2=np.hypot(BASE[:,0]-ML.x,BASE[:,1]-ML.y);D2/=D2.max()
def pre(g):
    b=g/SPB;f=np.clip((b-48.0-.30*D2)/.5,0,1);f=f*f*(3-2*f);f=f**1.5;an=3.2*f*(1-.6*D2);dx=BASE[:,0]-ML.x;dy=BASE[:,1]-ML.y;co=BASE.copy()
    co[:,0]=ML.x+(dx*np.cos(an)-dy*np.sin(an))*(1-f);co[:,1]=ML.y+(dx*np.sin(an)+dy*np.cos(an))*(1-f);co[:,2]=ML.z*f;h=np.clip((b-48.55-.1*D2)/.3,0,1)[:,None]**2;co=co*(1-h)+np.array(TLc)[None,:]*h;setco(SHT,co);pipset(ptx,'strings',g)
for g in range(G0-6,G1+84):
    b=g/SPB;pk=sum(math.exp(-(b-t)*7) for t in STB if b>=t)
    for o,t in RNG:u=(b-t)/.8;s=(2.45+2.4*u) if 0<u<1 else .001;o.scale=(s,s,s*(1-u) if 0<u<1 else .001);o.location=(0,0,.15+6.5*u if 0<u<1 else -3);key(o,g,'scale','location')
    be.scale=(1+.05*pk,)*3;key(be,g,'scale');u=max((b-50.75)/1.4,0);B.location=(0,-2.2*u*u,-1.05+17*u);key(B,g,'location')
    for i,(o,p) in enumerate(LT):o.location=p+Vector((0,0,.0));o.rotation_euler=(pi/2+.20*sum(math.exp(-(b-t-.03*(4-i))*5)*sin((b-t)*11) for t in STB if b>=t+.03*(4-i)),0,0);key(o,g,'location','rotation_euler')
    u=cl((b-48)/8);v=sm((b-48.35)/1.7);camblend(cam,E0,Q0,(-2.6+2.2*u,-14.8+1.3*u,2.9-.3*u),(-.6,0,2.15),v);key(cam,g)
area((-8,-7,9),(0,0,3),4200,4,(1.,.9,.74));area((9,2,5),(1,0,3),1500,5,(.6,.75,1.));area((0,-3,12),(0,3,5),200,10,(1.,.6,.5))
print('BUILT s09',round(time.time()-T0,1),flush=True);render(S,G0,G1,pre,tag='brass',mpost=80)
