# COLOR / EAST AFRICA (beats 24-28): the last picture is cut into rings that spin and drop away; a kanga-cloth wall whose printed rows appear one per drum hit, and the Swahili word for colour standing in front, the ball skipping along its letters.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from score import DJ
G0,G1=338,394;S=reset();setup(S);world((1.,.93,.84),.06);random.seed(5)
setm(plane(140),M('floor',(.012,.035,.04),.5,coat=.3));wall=plane(140,(0,3.3,0));wall.rotation_euler=(pi/2,0,0);setm(wall,M('kanga',(.026,.014,.010),.9,bump=(380,.25),sheen=.2))
CRM=M('white',(.84,.82,.74),.85);BK=M('ochre',(.60,.15,.012),.85);WE=empty((0,3.27,0));WE.rotation_euler=(pi/2,0,0);ROWS=[];K=range(-22,23)
for r in range(11):
    y=.45+r*.64;k=r%5
    if k==0:o=bars([((i*.5,y+(.17 if i%2 else -.17)),((i+1)*.5,y+(-.17 if i%2 else .17))) for i in K],.085,.01)
    elif k==1:o=flat([circ(i*.44,y,.12) for i in K],.01)
    elif k==2:o=bars([s for i in K for s in(((i*.62-.15,y-.15),(i*.62+.15,y+.15)),((i*.62-.15,y+.15),(i*.62+.15,y-.15)))],.07,.01)
    elif k==3:o=bars([((-12,y-.14),(12,y-.14)),((-12,y+.14),(12,y+.14))],.06,.01)
    else:o=flat([[(i*.8-.24,y),(i*.8,y+.24),(i*.8+.24,y),(i*.8,y-.24)] for i in K],.01)
    setm(o,BK if r%2 else CRM);o.parent=WE;ROWS.append(o)
LT=[]
for o in glyphs('RANGI',ff('Archivo'),1.45,.5,.02,1.04,(0,0,0),anchor=(.5,0,0)):
    p=Vector(o.location);o.rotation_euler=(pi/2,0,0);setm(o,CRM);LT.append((o,Vector((p.x,1.2,p.y))))
B=redball(.34);HT=[t for t,k in DJ]
cam=camera(50);E0=Vector((.2,-13.5,3.2));Q0=qlook(E0,(.2,0,3.05));RG,W=rig(E0,Q0,50,5.);Hh=W*.75;pm,ptx=pipmat(emit=.8,rough=.6,back=(.03,.02,.02));RR=[0,.42,.84,1.26,1.70,9.];RI=[]
for i in range(5):o=ringmesh(RR[i],RR[i+1],W,Hh);o.parent=RG;setm(o,pm);RI.append(o)
TOP=1.45+.02
for g in range(G0-6,G1+24):
    b=g/SPB
    for i,o in enumerate(RI):
        u=max((b-24.0-.075*(4-i))/.6,0);o.rotation_euler=(0,0,(1 if i%2 else -1)*2.4*u**1.4);o.location=(.25*(1 if i%2 else -1)*u,-Hh*1.75*u**2.2,.12*i+.5*u);key(o,g,'location','rotation_euler')
    for r,o in enumerate(ROWS):u=(b-HT[r])/.3;s=eo(u) if u>0 else .0005;o.scale=(s,s if u>0 else .0005,1);key(o,g,'scale')
    T=[23.4]+HT+[28.5];i=max(k for k,t in enumerate(T) if b>=t) if b>=T[0] else 0;t0,t1=T[i],T[min(i+1,len(T)-1)];u=(b-t0)/max(t1-t0,1e-6);SEQ=[0,2,4,1,3];xa=LT[SEQ[(i-1)%5]][1].x;xb=LT[SEQ[i%5]][1].x
    B.location=(xa+(xb-xa)*sm(u) if i>0 else xb,1.2,TOP+.34+(4.5 if i==0 else 1.9*(t1-t0)**1.1)*hop(u));key(B,g,'location')
    for j,(o,p) in enumerate(LT):
        u2=(b-(24.2+.07*j))/.3;sq=sum(math.exp(-(b-t)*10) for k,t in enumerate(T[1:-1]) if SEQ[k%5]==j and b>=t);o.location=(p.x,p.y,p.z+(4.*(1-back(u2,1.2)) if u2>0 else 9)-.5*.12*sq*p.z*0);o.scale=(1+.06*sq,1,1-.12*sq);key(o,g,'location','scale')
    u=cl((b-24)/4);v=sm((b-24.1)/1.4);camblend(cam,E0,Q0,(-2.2+4.4*u,-15.2+1.0*u,3.3-.7*u),(0,0,2.0),v);key(cam,g)
area((-8,-7,9),(0,1,2.5),3000,4.5,(1.,.92,.80));area((8,-8,4),(0,1,2.5),500,9,(.8,.88,1.))
print('BUILT s05',round(time.time()-T0,1),flush=True);render(S,G0,G1,lambda g:pipset(ptx,'india',g),tag='africa',mpost=20)
