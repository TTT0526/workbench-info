# TITLE + IMPACT (beats 0-12): a flat poster that turns out to be a real board on a table; every kick is the red ball landing, and the type is shaken loose until the last hit throws it at the lens.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from score import KB
G0,G1=0,169;S=reset();setup(S);world((1.,.96,.9),.22);random.seed(4)
setm(plane(160,(0,0,-.55)),woodm((.045,.02,.011),(.15,.07,.032),(.5,6,6),.32,.5));bd=prism(rr(13.4,10.4,.3,8),.55,(0,0,-.55));setm(bd,M('board',(.80,.755,.66),.7,bump=(240,.05),spec=.2));INK=M('ink',(.012,.012,.014),.92,spec=.08)
F=ff('Archivo');LT=[]
for txt,cap,x,y,t0,wd in(('THIS VIDEO',.56,-3.34,1.78,0,None),("I'LL SHOW YOU",.56,-3.34,.90,1,None),('IMPACT',1.5,-3.4,-1.42,2,6.1)):
    for o in glyphs(txt,F,cap,.05,.004,1.02,(x,y,.012),width=wd):setm(o,INK);LT.append((o,Vector(o.location),t0))
B=redball(.40);IMP=Vector((3.3,-1.0,0));cam=camera(60);E0=Vector((0,0,8*60/36))
top=area((0,0,16),(0,0,0),5200,16,(1.,.97,.93));side=area((-11,-7,7),(0,0,0),0,6,(1.,.90,.78));rim=area((10,8,3),(0,0,-1),0,5,(.75,.85,1.))
HK=[t for t in KB if 4<=t<12];ST={}
for o,p,t0 in LT:
    L=[(p.copy(),0.,0.)];d=(Vector((p.x,p.y,0))-IMP).length
    for k,t in enumerate(HK):
        A=.07+.085*k;q,rz,_=L[-1];L.append((q+Vector((random.uniform(-1,1),random.uniform(-1,1),0))*A*.22,rz+random.uniform(-1,1)*A*.5,(.55+.45*random.random())*A*max(1.3-.1*d,.35)))
    ST[o.name]=(L,d,random.uniform(-1,1),random.uniform(-1,1))
for g in range(G0-4,G1+24):
    b=g/SPB
    for o,p,t0 in LT:
        L,d,r1,r2=ST[o.name];s=back((b-t0)/.14,2.2) if b>=t0 else 0.;o.scale=(max(s,.001),)*3;q,rz,_=L[0];z=0.;tx=ty=0.
        for k,t in enumerate(HK):
            u=(b-t-.03*d)/.47
            if u<=0:break
            q1,rz1,h=L[k+1];e=sm(u);q=L[k][0].lerp(q1,e);rz=L[k][1]+(rz1-L[k][1])*e;z=h*hop(u);tx=r1*.5*hop(u)*min(1,h*2);ty=r2*.5*hop(u)*min(1,h*2)
        u=(b-11.5-.02*d)/1.6
        if u>0:z=(5.5+3*abs(r1))*(1-(1-min(u,1.5))**2);tx+=r1*5*u;ty+=r2*5*u;q=q+Vector((p.x-IMP.x,p.y-IMP.y,0))*.5*u
        o.location=(q.x,q.y,.012+z);o.rotation_euler=(tx,ty,rz);key(o,g,'scale','location','rotation_euler')
    s=back((b-2)/.14,2.2) if b>=2 else 0.;B.scale=(max(s,.001),)*3;z=.40
    if b>=3:
        T=[3]+HK+[12.4];i=max(k for k,t in enumerate(T) if b>=t);t0,t1=T[i],T[min(i+1,len(T)-1)];u=(b-t0)/max(t1-t0,1e-6);z=.40+(3.4 if i==0 else 1.9*(t1-t0)**1.3)*hop(u)
    B.location=(IMP.x,IMP.y,z);key(B,g,'scale','location');pk=sum(math.exp(-(b-t)*5) for t in HK if b>=t);bd.location.z=-.55-.05*sum(math.exp(-(b-t)*9)*math.cos((b-t)*14) for t in HK if b>=t);key(bd,g,'location')
    v=sm((b-3.05)/1.5);w=cl((b-4)/8);camblend(cam,E0,QDOWN,orbit((0,0,-.2),17.5-1.6*w-.35*pk,-30+44*sm(w),34+5*w),(0,0,-.2),v);key(cam,g)
    e=sm((b-3.0)/1.0);lkey(side,g,4200*e);lkey(rim,g,900*e);lkey(top,g,5200-3600*e)
print('BUILT s01',round(time.time()-T0,1),flush=True);render(S,G0,G1,None,tag='impact',mpost=20)
