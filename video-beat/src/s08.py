# TENSION (beats 40-48): four taut wires slice the last picture into five bands that slide apart; on varnished wood the wires shake exactly when the violins play, the ball lands on them, pearl letters appear one per note.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from score import VSP,VLN
G0,G1=563,675;S=reset();setup(S);gworld((1.,.93,.85),.05,(1.,.95,.88),.5);random.seed(6)
setm(plane(90),woodm((.014,.008,.005),(.06,.028,.014),(.6,14,14),.24,.9))
SY=[1.2,.4,-.4,-1.2];SZ=.52;STm=[M('steel',(.80,.81,.83),.18,metal=1),M('steel2',(.80,.81,.83),.18,metal=1),M('wound',(.80,.62,.36),.3,metal=1),M('wound2',(.72,.52,.28),.3,metal=1)];NS=80;X0,X1=-13.,5.2;SO=[]
for i,y in enumerate(SY):
    o=cyl(.022+.009*i,1.,(0,0,0),10);only(o);bpy.ops.object.modifier_apply(modifier='e');bpy.data.objects.remove(o)
    V=[];F=[];n=8;r=.022+.009*i
    for k in range(NS+1):V+=[(X0+(X1-X0)*k/NS,y+r*cos(2*pi*j/n),SZ+r*sin(2*pi*j/n)) for j in range(n)]
    for k in range(NS):F+=[(k*n+j,k*n+(j+1)%n,(k+1)*n+(j+1)%n,(k+1)*n+j) for j in range(n)]
    me=bpy.data.meshes.new('str');me.from_pydata(V,[],F)
    for p in me.polygons:p.use_smooth=True
    o=bpy.data.objects.new('str',me);S.collection.objects.link(o);setm(o,STm[i]);SO.append((o,np.array(V,dtype=np.float64)))
PINm=M('pin',(.90,.66,.24),.2,metal=1)
for y in SY:setm(cyl(.09,.9,(X1,y,.45),20),PINm);setm(cyl(.15,.06,(X1,y,.9),20),PINm)
PRL=M('pearl',(.86,.84,.80),.18,coat=1.);LT=glyphs('TENSION',ff('DMSerif'),.92,.06,.012,1.12,(1.0,-2.62,.03),anchor=(.5,0,0))
for o in LT:setm(o,PRL)
B=redball(.3)
US=sorted(set(p for _,_,p,_ in VSP));SI={p:3-(k%4) for k,p in enumerate(US)};EV=[(t,d,SI[p],v/127*.8,5.) for t,d,p,v in VSP]+[(t,d,k%2,v/127,1.1/max(d,.5)) for k,(t,d,p,v) in enumerate(VLN)]
def amp(b,i):
    a=0.
    for t,d,si,v,dc in EV:
        if si==i and b>=t:a+=v*(math.exp(-(b-t)*dc) if dc>2 else cl((b-t)/.1)*(1 if b<t+d else math.exp(-(b-t-d)*4)))
    return min(a,1.3)
cam=camera(50);HC=10*50/36;E0=Vector((0,0,HC));RG,W=rig(E0,QDOWN,50,HC-3.);Hh=W*.75;pm,ptx=pipmat(emit=.8,rough=.5,back=(.02,.02,.02));VB=[0]+[.5+y*HC/(HC-SZ)/7.5 for y in SY[::-1]]+[1];BD=[]
for i in range(5):o=piece(((0,VB[i]),(1,VB[i]),(1,VB[i+1]),(0,VB[i+1])),W,Hh,(0,0),0);o.parent=RG;setm(o,pm);BD.append((o,Vector(o.location)))
foc=empty((1.0,-1.6,SZ*.5));cam.data.dof.use_dof=True;cam.data.dof.focus_object=foc
def pre(g):
    b=g/SPB;rg=np.random.default_rng(g)
    for i,(o,V) in enumerate(SO):
        a=amp(b,i)*.12;co=V.copy();sx=(co[:,0]-X0)/(X1-X0);co[:,1]+=a*np.sin(np.pi*sx)*np.sin(rg.uniform(0,6.28))+a*.4*np.sin(2*np.pi*sx)*np.sin(rg.uniform(0,6.28));co[:,2]+=.3*a*np.sin(np.pi*sx)*np.sin(rg.uniform(0,6.28));setco(o,co)
    pipset(ptx,'rhythm',g)
ON=sorted(t for t,_,_,_ in VSP)
for g in range(G0-6,G1+24):
    b=g/SPB
    for i,(o,p) in enumerate(BD):u=cl((b-40.0-.045*i)/.55)**1.7;o.location=p+Vector(((1 if i%2 else -1)*W*1.25*u,0,0));key(o,g,'location')
    for i,o in enumerate(LT):stamp(o,g,b,ON[i]+.6,.03,.14,1.5)
    T=[39.2]+[t for t,d,p,v in VLN if t<56]+[56.8];i=max(k for k,t in enumerate(T) if b>=t) if b>=T[0] else 0;t0,t1=T[i],T[min(i+1,len(T)-1)];u=(b-t0)/max(t1-t0,1e-6);ya=SY[(i-1)%2];yb=SY[i%2]
    B.location=(2.6-.5*(i%3),ya+(yb-ya)*sm(u) if i>0 else yb,SZ+.32+(6. if i==0 else 1.6*(t1-t0)**.9)*hop(u));key(B,g,'location')
    u=cl((b-40)/8);v=sm((b-40.5)/2.4);camblend(cam,E0,QDOWN,orbit((.9,-1.25,.3),11.8-1.2*u,-36+22*sm(u),25+4*u),(.9,-1.25,.3),v);key(cam,g);cam.data.dof.aperture_fstop=60-58.8*sm((b-41)/2);cam.data.dof.keyframe_insert('aperture_fstop',frame=g)
area((-5,6,8),(0,0,0),1700,5,(1.,.92,.80));area((7,-6,5),(0,0,0),500,8,(.85,.9,1.));area((0,0,14),(0,0,0),350,14)
print('BUILT s08',round(time.time()-T0,1),flush=True);render(S,G0,G1,pre,tag='tension',mpost=20)
