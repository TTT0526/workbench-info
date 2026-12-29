# DJEMBE (beats 24-28): the last picture is cut into rings that spin and drop away; a djembe in front of a mud-cloth wall whose rows of signs appear one per hit, the word standing on the ground.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from score import DJ
G0,G1=338,394;S=reset();setup(S);world((1.,.9,.78),.14);random.seed(5)
setm(plane(140),M('earth',(.17,.075,.03),.95,bump=(50,.5)));wall=plane(140,(0,3.3,0));wall.rotation_euler=(pi/2,0,0);setm(wall,M('bogolan',(.026,.019,.015),.95,bump=(260,.3)))
CRM=M('clay',(.78,.70,.53),.9);RST=M('rust',(.48,.13,.035),.9);WE=empty((0,3.27,0));WE.rotation_euler=(pi/2,0,0);ROWS=[];K=range(-22,23)
for r in range(11):
    y=.45+r*.64;k=r%5
    if k==0:o=bars([((i*.5,y+(.17 if i%2 else -.17)),((i+1)*.5,y+(-.17 if i%2 else .17))) for i in K],.075,.01)
    elif k==1:o=flat([circ(i*.44,y,.105) for i in K],.01)
    elif k==2:o=bars([s for i in K for s in(((i*.62-.15,y-.15),(i*.62+.15,y+.15)),((i*.62-.15,y+.15),(i*.62+.15,y-.15)))],.06,.01)
    elif k==3:o=bars([((i*.3,y-.19),(i*.3,y+.19)) for i in K for _ in(0,) if abs(i*.3)<11],.06,.01)
    else:o=bars([s for i in K for s in(((i*.8-.22,y),(i*.8,y+.22)),((i*.8,y+.22),(i*.8+.22,y)),((i*.8+.22,y),(i*.8,y-.22)),((i*.8,y-.22),(i*.8-.22,y)))],.055,.01)
    setm(o,RST if r%4==2 else CRM);o.parent=WE;ROWS.append(o)
DP=Vector((-2.75,.2,0));DE=empty(DP);WDm=woodm((.07,.03,.015),(.24,.11,.05),(1,1,5),.5,.3);RP=M('rope',(.02,.02,.022),.8);TOPZ=3.4
L=[setm(lathe([(.88,0),(.80,.08),(.60,.6),(.44,1.5),(.47,1.8),(.62,2.05),(1.02,2.6),(1.32,3.1),(1.37,TOPZ)],96),WDm),setm(disc(1.37,(0,0,TOPZ),96,.03),M('goat',(.80,.72,.56),.7,bump=(90,.15))),setm(torus(1.40,.06,(0,0,TOPZ-.03),96),RP),setm(torus(1.42,.05,(0,0,TOPZ-.2),96),RP),setm(torus(.66,.05,(0,0,2.02),96),RP)]
for k in range(16):
    a0=2*pi*k/16;a1=a0+pi/16;a2=a0+2*pi/16;L+=[setm(rod((1.43*cos(a0),1.43*sin(a0),TOPZ-.2),(.70*cos(a1),.70*sin(a1),2.04),.022,8),RP),setm(rod((.70*cos(a1),.70*sin(a1),2.04),(1.43*cos(a2),1.43*sin(a2),TOPZ-.2),.022,8),RP)]
for o in L:o.parent=DE
LT=[]
for o in glyphs('DJEMBE',ff('Syne'),1.1,.34,.012,1.,(0,0,0),width=5.6):
    p=Vector(o.location);o.rotation_euler=(pi/2,0,0);setm(o,CRM);LT.append((o,Vector((p.x-.75,1.5,p.y))))
B=redball(.3);HT=[t for t,k in DJ];KD={t:k for t,k in DJ}
cam=camera(50);E0=Vector((.2,-13.5,3.2));Q0=qlook(E0,(.2,0,3.05));RG,W=rig(E0,Q0,50,5.);Hh=W*.75;pm,ptx=pipmat(emit=.8,rough=.6,back=(.75,.70,.6));RR=[0,.42,.84,1.26,1.70,9.];RI=[]
for i in range(5):o=ringmesh(RR[i],RR[i+1],W,Hh);o.parent=RG;setm(o,pm);RI.append(o)
for g in range(G0-6,G1+24):
    b=g/SPB
    for i,o in enumerate(RI):
        u=max((b-24.0-.075*(4-i))/.6,0);o.rotation_euler=(0,0,(1 if i%2 else -1)*2.4*u**1.4);o.location=(.25*(1 if i%2 else -1)*u,-Hh*1.75*u**2.2,.12*i+.5*u);key(o,g,'location','rotation_euler')
    for r,o in enumerate(ROWS):u=(b-HT[r])/.3;s=eo(u) if u>0 else .0005;o.scale=(s,1 if u>0 else .0005,1);key(o,g,'scale')
    for i,(o,p) in enumerate(LT):
        u=(b-(24.25+.08*i))/.3;z=p.z+(3.5*(1-back(u,1.2)) if u>0 else 3.5)+.5*sum(hop((b-t)/.28) for k,t in enumerate(HT) if k%6==i and t>24.9);o.location=(p.x,p.y,z if u>0 else p.z+9);key(o,g,'location')
    T=[23.4]+HT+[28.5];i=max(k for k,t in enumerate(T) if b>=t) if b>=T[0] else 0;t0,t1=T[i],T[min(i+1,len(T)-1)];u=(b-t0)/max(t1-t0,1e-6);k=KD.get(t0,'B');off=0. if k=='B' else .8 if k=='T' else -.85
    B.location=(DP.x+off,DP.y-.2,TOPZ+.33+(3.5 if i==0 else 1.6*(t1-t0)**1.1)*hop(u));key(B,g,'location')
    s=1-.05*sum(math.exp(-(b-t)*12) for t in HT if b>=t);DE.scale=(1+(1-s)*.6,1+(1-s)*.6,s);key(DE,g,'scale')
    u=cl((b-24)/4);v=sm((b-24.1)/1.4);camblend(cam,E0,Q0,(-1.4+3.0*u,-13.6+1.4*u,3.9-1.1*u),(.35,0,2.95),v);key(cam,g)
area((-8,-7,9),(0,1,2.5),6000,4.5,(1.,.90,.74));area((8,-8,4),(0,1,2.5),700,9,(.8,.88,1.))
print('BUILT s05',round(time.time()-T0,1),flush=True);render(S,G0,G1,lambda g:pipset(ptx,'tabla',g),tag='djembe',mpost=20)
