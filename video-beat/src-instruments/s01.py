# TITLE + DRUM (beats 0-12): a flat poster that turns out to be a drumhead; every kick is the red ball landing on the skin, and the title gets shaken apart.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from score import KB
G0,G1=0,169;S=reset();setup(S);world((1.,.96,.9),.22);R=5.4;random.seed(4)
setm(plane(160,(0,0,-3.3)),M('stage',(.016,.016,.02),.55));SKIN=M('skin',(.80,.755,.66),.62,bump=(240,.05),spec=.25);CHR=M('chrome',(.82,.82,.84),.10,metal=1);INK=M('ink',(.012,.012,.014),.92,spec=.08)
skin,BV=polar(R,40,128);setm(skin,SKIN);sh=cyl(R,2.9,(0,0,-1.75),128);setm(sh,woodm((.20,.03,.02),(.52,.07,.04),(1.,1.,5.),.28,.8))
for z in(.0,-3.05):setm(torus(R+.03,.14,(0,0,z),160),CHR)
for k in range(12):
    a=2*pi*k/12;o=box(.34,.2,1.1,((R+.1)*cos(a),(R+.1)*sin(a),-1.5),.04);o.rotation_euler=(0,0,a+pi/2);setm(o,CHR);o=cyl(.035,1.5,((R+.2)*cos(a),(R+.2)*sin(a),-.75),12);setm(o,CHR)
F='ArchivoBlack-Regular.ttf';LINES=[('CAN YOU',.60,-3.3,1.62,0),('SEE',1.78,-3.36,-.62,1),('THE BEAT?',.60,-3.3,-1.78,2)];LT=[]
for txt,cap,x,y,t0 in LINES:
    for o in glyphs(txt,F,cap,.05,.004,1.02,(x,y,.012)):setm(o,INK);LT.append((o,Vector(o.location),t0))
B=redball(.46);IMP=Vector((2.55,.22,0));cam=camera(60);E0=Vector((0,0,8*60/36))
top=area((0,0,16),(0,0,0),5200,16,(1.,.97,.93));side=area((-11,-7,7),(0,0,0),0,6,(1.,.90,.78));rim=area((10,8,3),(0,0,-1),0,5,(.75,.85,1.))
HK=[t for t in KB if 4<=t<12];ST={}                                   # per letter: its pose after each kick
for o,p,t0 in LT:
    L=[(p.copy(),0.,0.)];d=(Vector((p.x,p.y,0))-IMP).length
    for k,t in enumerate(HK):
        A=.07+.085*k;q,rz,_=L[-1];L.append((q+Vector((random.uniform(-1,1),random.uniform(-1,1),0))*A*.22,rz+random.uniform(-1,1)*A*.5,(.55+.45*random.random())*A*(1.25-.09*d)))
    ST[o.name]=(L,d,random.uniform(-1,1),random.uniform(-1,1))
def pre(g):
    b=g/SPB;r=np.hypot(BV[:,0]-IMP.x,BV[:,1]-IMP.y);z=np.zeros(len(BV))
    for t in KB:
        dt=(b-t)*60/128.
        if 0<dt<1.2 and t>=4:z+=-.06*np.exp(-dt*5.5)*np.cos(2*np.pi*(dt*5.-r*.33))*np.exp(-r*.22)*np.minimum(1,(R-np.hypot(BV[:,0],BV[:,1]))*1.5)
    co=BV.copy();co[:,2]=z;setco(skin,co)
for g in range(G0-4,G1+24):
    b=g/SPB
    for o,p,t0 in LT:
        L,d,r1,r2=ST[o.name];s=back((b-t0)/.14,2.2) if b>=t0 else 0.;o.scale=(max(s,.001),)*3;q,rz,_=L[0];z=0.;tx=ty=0.
        for k,t in enumerate(HK):
            u=(b-t-.03*d)/.47
            if u<=0:break
            q1,rz1,h=L[k+1];e=sm(u);q=L[k][0].lerp(q1,e);rz=L[k][1]+(rz1-L[k][1])*e;z=h*hop(u);tx=r1*.5*hop(u)*min(1,h*2);ty=r2*.5*hop(u)*min(1,h*2)
        u=(b-11.5-.02*d)/1.6                                          # the last kick throws everything at the lens
        if u>0:z=(5.5+3*abs(r1))*(1-(1-min(u,1.5))**2);tx+=r1*5*u;ty+=r2*5*u;q=q+Vector((p.x-IMP.x,p.y-IMP.y,0))*.5*u
        o.location=(q.x,q.y,.012+z);o.rotation_euler=(tx,ty,rz);key(o,g,'scale','location','rotation_euler')
    s=back((b-1)/.14,2.2) if b>=1 else 0.;B.scale=(max(s,.001),)*3;z=.46
    if b>=3:
        T=[3]+HK+[12.4];i=max(k for k,t in enumerate(T) if b>=t);t0,t1=T[i],T[min(i+1,len(T)-1)];u=(b-t0)/max(t1-t0,1e-6);z=.46+(3.4 if i==0 else 1.9*(t1-t0)**1.3)*hop(u)
    B.location=(IMP.x,IMP.y,z);key(B,g,'scale','location')
    v=sm((b-3.05)/1.5);w=cl((b-4)/8);pk=sum(math.exp(-(b-t)*5) for t in HK if b>=t)
    camblend(cam,E0,QDOWN,orbit((0,0,-.2),18.5-1.6*w-.35*pk,-30+44*sm(w),33+5*w),(0,0,-.2),v);key(cam,g)
    e=sm((b-3.0)/1.0);lkey(side,g,4200*e);lkey(rim,g,900*e);lkey(top,g,5200-3600*e)
print('BUILT s01',round(time.time()-T0,1),flush=True);render(S,G0,G1,pre,tag='drum',mpost=20)
