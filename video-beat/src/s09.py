# DEPTH (beats 48-56): the last picture is sucked into a round tunnel in the wall like air into a vacuum - then every brass stab sends a ring of light back out of it. Polished brass letters.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from score import BR
G0,G1=675,788;S=reset();setup(S);gworld((1.,.9,.8),.05,(1.,.9,.74),.75);random.seed(9)
setm(plane(140),M('stage',(.02,.012,.012),.22,coat=.5))
BRS=M('brass',(.93,.68,.28),.10,metal=1);Mw=Vector((1.5,0.,3.3));dv=Vector((-.42,-1,.10)).normalized();be=empty(Mw);be.rotation_mode='QUATERNION';be.rotation_quaternion=dv.to_track_quat('Z','Y')
PAL=[(.02,.05,.20),(.66,.33,.012),(.36,.012,.10),(.60,.15,.012),(.50,.022,.014),(.012,.30,.30)];RT=2.45;L=[setm(lathe([(RT,0),(60,0)],128),M('wall',(.030,.030,.035),.85,bump=(200,.12))),setm(lathe([(RT+.02,.0),(RT+.22,.0),(RT+.22,.12),(RT+.02,.12)],128),BRS)]
for k in range(9):L.append(setm(lathe([(RT,-1.7*k),(RT,-1.7*k-1.6)],128),M('band%d'%k,PAL[k%6],.5)));L.append(setm(lathe([(RT,-1.7*k-1.6),(RT-.06,-1.7*k-1.65),(RT,-1.7*k-1.7)],128),M('glow%d'%k,(1,1,1),.4,emit=((1.,.82,.55),1.0))))
L.append(setm(disc(RT,(0,0,-15.3),96,.02),M('far',(1,1,1),.4,emit=((1.,.9,.75),1.2))))
for o in L:o.parent=be
LT=[]
for o in glyphs('DEPTH',ff('Bodoni'),1.75,.5,.02,1.03,(0,0,0),width=4.2):
    p=Vector(o.location);o.rotation_euler=(pi/2,0,0);setm(o,BRS);LT.append((o,Vector((p.x-4.9,-1.7,p.y))))
STB=sorted(set(t for t,_,_,_ in BR if t<60));RNG=[]
for t in STB:o=torus(1.,.018,(0,0,0),96);setm(o,M('air',(1,1,1),.3,emit=((1.,.80,.5),1.1)));o.parent=be;RNG.append((o,t))
B=redball(.42);B.parent=be
cam=camera(50);E0=Vector((-.8,-13,3.3));Q0=qlook(E0,(.1,0,3.1));RG,W=rig(E0,Q0,50,5.);Hh=W*.75;pm,ptx=pipmat(emit=.8,rough=.6,back=(.02,.02,.02));SHT,BASE=grid(W,Hh,64,48);SHT.parent=RG;setm(SHT,pm)
bpy.context.view_layer.update();IM=RG.matrix_world.inverted();ML=IM@Mw;TLc=IM@(Mw-dv*4.5);D2=np.hypot(BASE[:,0]-ML.x,BASE[:,1]-ML.y);D2/=D2.max()
def pre(g):
    b=g/SPB;f=np.clip((b-48.0-.30*D2)/.5,0,1);f=f*f*(3-2*f);f=f**1.5;an=3.2*f*(1-.6*D2);dx=BASE[:,0]-ML.x;dy=BASE[:,1]-ML.y;co=BASE.copy()
    co[:,0]=ML.x+(dx*np.cos(an)-dy*np.sin(an))*(1-f);co[:,1]=ML.y+(dx*np.sin(an)+dy*np.cos(an))*(1-f);co[:,2]=ML.z*f;h=np.clip((b-48.55-.1*D2)/.3,0,1)[:,None]**2;co=co*(1-h)+np.array(TLc)[None,:]*h;setco(SHT,co);pipset(ptx,'tension',g)
for g in range(G0-6,G1+84):
    b=g/SPB;pk=sum(math.exp(-(b-t)*7) for t in STB if b>=t)
    for o,t in RNG:u=(b-t)/.8;s=(2.45+2.4*u) if 0<u<1 else .001;o.scale=(s,s,s*(1-u) if 0<u<1 else .001);o.location=(0,0,.15+6.5*u if 0<u<1 else -3);key(o,g,'scale','location')
    u=max((b-50.75)/1.4,0);B.location=(0,-2.2*u*u,-1.05+17*u);key(B,g,'location')
    for i,(o,p) in enumerate(LT):o.location=p+Vector((0,0,.0));o.rotation_euler=(pi/2+.20*sum(math.exp(-(b-t-.03*(4-i))*5)*sin((b-t)*11) for t in STB if b>=t+.03*(4-i)),0,0);key(o,g,'location','rotation_euler')
    u=cl((b-48)/8);v=sm((b-48.35)/1.7);camblend(cam,E0,Q0,(-2.6+2.2*u,-17.0+1.4*u,2.9-.3*u),(-.9,0,2.55),v);key(cam,g)
area((-8,-7,9),(0,0,3),2300,4,(1.,.9,.74));area((9,-4,5),(1,0,3),500,5,(.6,.75,1.));area((0,-3,12),(0,3,5),200,10,(1.,.6,.5))
print('BUILT s09',round(time.time()-T0,1),flush=True);render(S,G0,G1,pre,tag='depth',mpost=80)
