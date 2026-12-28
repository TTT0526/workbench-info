# LIFT - original 3D re-enactment: two original figures on a sunset court. python court.py s OUT PCT SPP t1 t2.. | r OUT a b [GPU]
import bpy,math,numpy as np,sys,os,time
from mathutils import Vector,Matrix
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
from kit import *
HERE=os.path.dirname(os.path.abspath(__file__))
V=lambda *a:np.array(a,float);nm=lambda v:v/(np.linalg.norm(v)+1e-9);Z=V(0,0,1);pi=math.pi
def sm(t,a,b):
    x=min(1,max(0,(t-a)/(b-a)));return x*x*(3-2*x)
def key(t,ks):
    if t<=ks[0][0]:return np.array(ks[0][1],float)
    for(a,p),(b,q) in zip(ks,ks[1:]):
        if t<=b:return np.array(p,float)+(np.array(q,float)-np.array(p,float))*sm(t,a,b)
    return np.array(ks[-1][1],float)
def rz(a):c,s=math.cos(a),math.sin(a);return np.array([[c,-s,0],[s,c,0],[0,0,1.]])
def sph(nu=28,nv=18):
    v=[(math.sin(pi*i/nv)*math.cos(2*pi*j/nu),math.sin(pi*i/nv)*math.sin(2*pi*j/nu),math.cos(pi*i/nv)) for i in range(nv+1) for j in range(nu)]
    f=[(i*nu+j,(i+1)*nu+j,(i+1)*nu+(j+1)%nu,i*nu+(j+1)%nu) for i in range(nv) for j in range(nu)];return np.array(v),f
SV,SF=sph(44,28)
def part(name,sc,loc,m,par=None,keep=None,warp=None):
    v=SV*np.array(sc);f=SF
    if warp:v=warp(v)
    if keep is not None:
        k=keep(SV);f=[q for q in SF if all(k[i] for i in q)]
    o=mesh(name,v,f,m);o.location=loc
    if par:o.parent=par
    return o
class Tb:
    def __init__(s,name,m,n=18,k=16):
        s.n,s.k=n,k;f=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k)]+[tuple(range(k))[::-1],tuple((n-1)*k+j for j in range(k))]
        s.o=mesh(name,np.zeros((n*k,3)),f,m)
    def set(s,P,R,side=None,Rb=None):
        C=cr(P,s.n);r=np.maximum(1e-4,cr(np.asarray(R,float)[:,None],s.n)[:,0]);rb=r if Rb is None else np.maximum(1e-4,cr(np.asarray(Rb,float)[:,None],s.n)[:,0])
        if side is None:T,N,B=frames(C)
        else:
            T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;N=side[None]-T*(T@side)[:,None];N/=np.linalg.norm(N,axis=1)[:,None]+1e-9;B=np.cross(T,N)
        a=np.linspace(0,2*pi,s.k,endpoint=False);Vv=C[:,None]+r[:,None,None]*np.cos(a)[None,:,None]*N[:,None]+rb[:,None,None]*np.sin(a)[None,:,None]*B[:,None]
        s.o.data.vertices.foreach_set('co',Vv.astype('f').ravel());s.o.data.update();return s
def ik(S,T,a,b,pole):
    d=T-S;L=np.linalg.norm(d)+1e-9;d=d/L;L2=min(L,(a+b)*.995);x=(a*a-b*b+L2*L2)/(2*L2);h=math.sqrt(max(a*a-x*x,0));p=pole-d*(pole@d);p=nm(p);return S+d*x+p*h,S+d*L2
def MW(o,loc,X,Y,Zv,sc=(1,1,1)):
    m=Matrix.Identity(4)
    for i,(a,q) in enumerate(zip((X,Y,Zv),sc)):
        for j in range(3):m[j][i]=a[j]*q
    for j in range(3):m[j][3]=loc[j]
    o.matrix_world=m
SK=[lin('C68E6B'),lin('E2B592'),lin('B07A52'),lin('F0C7A8')]
dark=mat('dark',lin('1A1210'),.5);white=mat('white',lin('F2EFEA'),.35);irisM=mat('iris',lin('3B2416'),.25);blk=mat('blk',lin('050505'),.2);mouthM=mat('mouth',lin('4A1418'),.5);shoeM=mat('shoe',lin('EDEDED'),.5);glint=mat('gl',(1,1,1,1),.1,Emission_Strength=3.);glint.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,1,1,1)
class Guy:
    def __init__(s,n,H=1.8,w=1.,skin=0,shirt='202022',pants='2A2C33',sleeve=1,hair='curl',haircol='1C130E',cap='C8262B',lod=1):
        s.n,s.k,s.w,s.sleeve,s.hairt=n,H/1.8,w,sleeve,hair;k=s.k;s.skin=mat(n+'sk',SK[skin],.48,Subsurface_Weight=.12,Subsurface_Scale=.01);s.sh=mat(n+'sh',lin(shirt),.85,Sheen_Weight=.3);s.pa=mat(n+'pa',lin(pants),.9);hm=mat(n+'hr',lin(haircol),.75)
        s.torso=Tb(n+'to',s.sh,22,22);s.neck=Tb(n+'nk',s.skin,8,14);s.arm=[Tb(n+'ar%d'%i,s.sh if sleeve==2 else s.skin,18,14) for i in(0,1)];s.slv=[Tb(n+'sl%d'%i,s.sh,10,14) for i in(0,1)] if sleeve==1 else [];s.leg=[Tb(n+'lg%d'%i,s.pa,18,14) for i in(0,1)]
        s.hand=[part(n+'hd%d'%i,(1,1,1),(0,0,0),s.skin) for i in(0,1)];s.shoe=[part(n+'so%d'%i,(1,1,1),(0,0,0),shoeM) for i in(0,1)]
        h=s.head=bpy.data.objects.new(n+'head',None);COL.objects.link(h)
        def chin(v):
            v=v.copy();d=np.clip(-v[:,2]/(.118*k),0,1);v[:,0]*=1-.26*d**1.5;v[:,1]=v[:,1]*(1-.10*d)-.010*k*d;return v
        part(n+'skull',(.090*k,.103*k,.118*k),(0,0,0),s.skin,h,warp=chin)
        for sx in(-1,1):
            part(n+'ear',(.011*k,.02*k,.028*k),(sx*.089*k,.012*k,-.012*k),s.skin,h)
        part(n+'nose',(.015*k,.021*k,.019*k),(0,-.098*k,-.02*k),s.skin,h)
        s.eye=[];s.lid=[];s.brow=[]
        for sx in(-1,1):
            c=V(sx*.036,-.079,.014)*k;part(n+'scl',(.0185*k,)*3,c,white,h);ir=part(n+'ir',(.0105*k,.006*k,.0105*k),c,irisM,h);pu=part(n+'pu',(.0056*k,.004*k,.0056*k),c,blk,h);gl=part(n+'gl',(.002*k,.002*k,.002*k),c,glint,h)
            lid=part(n+'lid',(.0197*k,)*3,c,s.skin,h,keep=lambda q:q[:,2]>-.02);s.eye.append((c,ir,pu,gl));s.lid.append(lid)
            if lod:s.brow.append(part(n+'br',(.021*k,.008*k,.0055*k),(0,0,0),hm,h))
        s.mo=part(n+'mo',(1,1,1),(0,0,0),mouthM,h);s.te=part(n+'te',(1,1,1),(0,0,0),white,h)
        g=np.random.default_rng(len(n)*7+int(H*100))
        part(n+'fade',(.092*k,.105*k,.120*k),(0,0,0),hm,h,keep=lambda q:(q[:,2]>.12-.9*np.clip(q[:,1]+.25,0,1))&((q[:,1]>-.55)|(q[:,2]>.62)))
        if hair=='curl':
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1);io=bpy.context.object;iv=np.array([v.co[:] for v in io.data.vertices]);iff=[tuple(p.vertices) for p in io.data.polygons];bpy.data.objects.remove(io)
            vs=[];fs=[]
            for i in range(230):
                d=nm(g.normal(size=3));
                if d[2]<.18-.35*max(0,d[1]) or (d[1]<-.72 and d[2]<.55):continue
                r=g.uniform(.017,.027)*k;c=d*V(.092,.105,.118)*k*(1.0+.12*max(0,d[2]))+d*r*.45;c[2]+=.012*k*max(0,d[2]);c[1]-=.012*k*max(0,d[2])
                fs+=[tuple(a+len(vs) for a in q) for q in iff];vs+=list(iv*r+c)
            o=mesh(n+'curls',vs,fs,hm);o.parent=h
        else:
            cm=mat(n+'cap',lin(cap),.8)
            part(n+'cap',(.096*k,.110*k,.124*k),(0,0,.004*k),cm,h,keep=lambda q:q[:,2]>.22-.25*np.clip(q[:,1],-1,0))
            b=part(n+'brim',(.074*k,.075*k,.007*k),(0,.150*k,.022*k),cm,h);b.rotation_euler=(-.22,0,0);part(n+'btn',(.011*k,.011*k,.006*k),(0,0,.128*k),cm,h)
    def pose(s,root,yaw,lean=0,roll=0,head=(0,0,0),hl=None,hr=None,fl=None,fr=None,mouth=0,smile=0,brow=0,btilt=0,look=(0,0),wide=.3,sw=0):
        k,w=s.k,s.w;R=rz(yaw);f=R@V(0,-1,0);sd=R@V(1,0,0);u=nm(Z*math.cos(lean)+f*math.sin(lean)+sd*math.sin(roll));P=np.array(root,float)
        Sh=P+u*.52*k;s.Sh=Sh;s.P=P;s.f=f;s.sd=sd;s.u=u;fb=nm(f-u*(f@u))
        s.torso.set([P-u*.07*k,P+u*.02*k,P+u*.20*k,P+u*.38*k,Sh,Sh+u*.045*k],np.array([.135,.165,.158,.19,.185,.07])*w*k,sd,np.array([.09,.118,.112,.125,.105,.06])*w*k)
        Hc=Sh+u*.205*k+fb*.012*k;hy,hp,hr_=head;Rh=rz(yaw+hy);hf=Rh@V(0,-1,0);hs=Rh@V(1,0,0);hu=nm(u*.6+Z*.4);hf=nm(hf-hu*(hf@hu));hf2=nm(hf*math.cos(hp)-hu*math.sin(hp));hu2=nm(hu*math.cos(hp)+hf*math.sin(hp));hs=nm(np.cross(hu2,hf2))
        hs2=nm(hs*math.cos(hr_)+hu2*math.sin(hr_));hu3=nm(np.cross(hs2,-hf2));MW(s.head,Hc,hs2,-hf2,hu3);s.Hc=Hc;s.hf=hf2;s.hu=hu3;s.hs=hs2
        s.neck.set([Sh+u*.0*k,Sh+u*.06*k,Hc-hu3*.06*k],[.058*w*k,.05*w*k,.05*w*k])
        s.hands=[]
        for i,(sg,tg) in enumerate(((1,hl),(-1,hr))):
            Sp=Sh-u*.035*k+sd*sg*.2*w*k
            if tg is None:tg=Sp-u*.53*k+sd*sg*.07*k+fb*(.06+.05*math.sin(sw+i*pi))*k
            E,Wr=ik(Sp,np.array(tg,float),.29*k,.265*k,sd*sg*.55-Z*.7-f*.35);ra=np.array([.058,.052,.044,.04,.033])*(.75+.25*w)*k
            s.arm[i].set([Sp,(Sp+E)/2,E,(E+Wr)/2,Wr],ra)
            if s.slv:s.slv[i].set([Sp-nm(E-Sp)*.02,Sp+(E-Sp)*.3,Sp+(E-Sp)*.62],[ra[0]+.016*k,ra[0]+.014*k,ra[1]+.016*k])
            d=nm(Wr-E);x=nm(np.cross(d,Z+sd*.01));y=np.cross(d,x);MW(s.hand[i],Wr+d*.05*k,x,y,d,(.026*k,.045*k,.062*k));s.hands.append(Wr)
        lifted=P[2]>.97*k
        for i,(sg,tg) in enumerate(((1,fl),(-1,fr))):
            Hp=P+sd*sg*.085*w*k-u*.03*k
            if tg is None:tg=(Hp-Z*.80*k+f*(.10+.10*math.sin(sw*1.3+i*pi))*k+sd*sg*.03) if lifted else V(Hp[0]+sd[0]*sg*.03,Hp[1]+sd[1]*sg*.03,.085*k)
            tg=np.array(tg,float);Kn,An=ik(Hp,tg,.44*k,.43*k,f+Z*.2);rl=np.array([.088,.078,.06,.052,.042])*(.7+.3*w)*k;s.leg[i].set([Hp,(Hp+Kn)/2,Kn,(Kn+An)/2,An],rl)
            ff=nm(f*V(1,1,0)) if not lifted else nm(f-Z*.5);up=nm(Z-ff*(ff@Z));MW(s.shoe[i],An+ff*.065*k-up*.035*k,np.cross(ff,up),ff,up,(.048*k,.125*k,.05*k))
        # face
        for i,(c,ir,pu,gl) in enumerate(s.eye):
            o=V(look[0]*.006,-.0135,look[1]*.005)*k;ir.location=c+o;pu.location=c+o+V(0,-.0035,0)*k;gl.location=c+o+V(.004,-.0065,.004)*k;s.lid[i].rotation_euler=(-(.95-1.0*wide),0,0)
        for i,b in enumerate(s.brow):
            sx=(-1,1)[i];b.location=V(sx*.037,-.089,.046+.014*brow)*k;b.rotation_euler=(0,sx*btilt*-1,0)
        mw=(.021+.011*smile+.004*mouth)*k;mh=(.0035+.027*mouth)*k;s.mo.location=V(0,-.086,-.062-.006*mouth)*k;s.mo.scale=(mw,.02*k,mh);s.te.location=V(0,-.090,-.062-.006*mouth+mh*.55)*k;s.te.scale=(mw*.78,.012*k,max(1e-4,mh*.30*(mouth>.2)))
# ---------------- set
S.render.engine='CYCLES';S.render.resolution_x=1080;S.render.resolution_y=1920;S.render.fps=30
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;nt=W.node_tree;bg=nt.nodes['Background'];SUN=nm(V(-.40,-.85,.33));tc=nt.nodes.new('ShaderNodeTexCoord');sx=nt.nodes.new('ShaderNodeSeparateXYZ');cr_=nt.nodes.new('ShaderNodeValToRGB');e=cr_.color_ramp.elements;e[0].position=.0;e[0].color=lin('F7C9A0');e[1].position=.42;e[1].color=lin('3F86E0');m_=cr_.color_ramp.elements.new(.10);m_.color=lin('A9C8EE');nt.links.new(tc.outputs['Generated'],sx.inputs[0]);nt.links.new(sx.outputs[2],cr_.inputs[0]);nt.links.new(cr_.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=1.0
sl=bpy.data.lights.new('sun','SUN');sl.energy=5.2;sl.color=(1,.70,.42);sl.angle=.035;so=bpy.data.objects.new('sun',sl);COL.objects.link(so);so.rotation_euler=Vector(tuple(-SUN)).to_track_quat('-Z','Y').to_euler()
try:S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Punchy'
except Exception as e:print('view',e)
S.view_settings.exposure=.35
asph=mat('asph',lin('23242A'),.85);bump(asph,900,.25);vary(asph,lin('1D1E23'),lin('2C2D33'),3.)
box('ground',(0,0,-.05),(140,140,.1),asph,0)
lineM=mat('line',lin('E8E6DF'),.7);keyM=mat('keyp',lin('7A2A22'),.8);vary(keyM,lin('6A231D'),lin('8A342A'),5.)
for c,sz in(((0,7.5,0),(15,.07,.004)),((0,-7.5,0),(15,.07,.004)),((7.5,0,0),(.07,15,.004)),((-7.5,0,0),(.07,15,.004)),((0,0,0),(.07,15,.004))):box('ln',(c[0],c[1],.002),sz,lineM,0)
box('key',(5.2,0,.001),(4.6,3.6,.004),keyM,0);box('key2',(-5.2,0,.001),(4.6,3.6,.004),keyM,0)
for cx,r,a0,a1 in((0,1.8,0,2*pi),(7.5,6.2,pi/2,3*pi/2),(-7.5,6.2,-pi/2,pi/2)):
    t=Tb('arc',lineM,90,6);t.set([(cx+r*math.cos(a),r*math.sin(a),.003) for a in np.linspace(a0,a1,40)],[.035]*40,Z,[.002]*40)
g=np.random.default_rng(3);trunk=mat('trunk',lin('3B2A20'),.9);LF=[mat('lf%d'%i,lin(c),.8) for i,c in enumerate(('C9651E','B4481A','D98A2B','7C7A2A','5C6B2A','A8521C'))]
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1);io=bpy.context.object;IV=np.array([v.co[:] for v in io.data.vertices]);IF=[tuple(p.vertices) for p in io.data.polygons];bpy.data.objects.remove(io)
def blobs(name,C,Rr,m,squash=1.):
    vs=[];fs=[]
    for c,r in zip(C,Rr):
        fs+=[tuple(a+len(vs) for a in q) for q in IF];vs+=list(IV*g.uniform(.85,1.15,size=IV.shape)*r*V(1,1,squash)+c)
    return mesh(name,vs,fs,m)
TP=[(x,y) for x in np.arange(-34,35,3.4) for y in(13.5,17.5,22)]+[(x,y) for x in(13.5,17) for y in np.arange(-22,12,3.6)]+[(x,y) for x in(-26,-30) for y in np.arange(2,12,3.6)]
for i,(x,y) in enumerate(TP):
    x+=g.uniform(-1,1);y+=g.uniform(-1,1);h=g.uniform(5.5,9.5);Tb('tr',trunk,6,8).set([(x,y,0),(x,y,h*.5),(x,y,h*.8)],[.22,.16,.08])
    n=11;blobs('can',[V(x,y,h*.72)+g.normal(size=3)*V(1.5,1.5,1.0) for _ in range(n)],g.uniform(1.2,2.1,n),LF[int(g.integers(len(LF)))])
metal=mat('metal',lin('3A3D42'),.4,Metallic=.8)
for x,y in((-9,9.5),(9,9.5),(-9,-9.5),(3,11)):
    Tb('pole',metal,5,10).set([(x,y,0),(x,y,4),(x,y,8.2)],[.09,.07,.06]);box('lamp',(x,y-.4,8.25),(.5,1.0,.14),metal,.02)
bar=mat('bar',lin('E9E6E0'),.55)
for i in range(22):
    x=-11+i*1.02;box('jb',(x,9.4+.05*math.sin(i),.36),(.95,.45,.72),bar,.16)
box('bb',(7.4,0,3.4),(.06,1.8,1.1),white,.01);Tb('hp',metal,5,10).set([(8.6,0,0),(8.6,0,2.6),(7.7,0,3.2)],[.09,.08,.07]);Tb('rim',mat('rim',lin('D2441C'),.4),40,8).set([(6.95+.23*math.cos(a),.23*math.sin(a),3.05) for a in np.linspace(0,2*pi,20)],[.012]*20)
ball_=part('bball',(.12,.12,.12),(2.6,3.0,.12),mat('bbm',lin('C8581E'),.7))
# ---------------- cast
A=Guy('A',1.90,1.22,skin=2,shirt='1B1B1E',pants='15161A',sleeve=2,hair='cap',cap='C8262B')
B=Guy('B',1.72,.80,skin=1,shirt='E9B923',pants='3A4C6B',sleeve=1,hair='curl')
EX=[Guy('X%d'%i,h,w_,skin=sk,shirt=sh,pants=pa,sleeve=sl_,hair=hr,cap=cp,lod=0) for i,(h,w_,sk,sh,pa,sl_,hr,cp) in enumerate(((1.75,.95,0,'D9D5CC','2B2B30',2,'curl',''),(1.82,1.0,3,'5A7D5A','1E1E22',1,'cap','22252B'),(1.68,.9,2,'B33A3A','2E3A4E',2,'curl',''),(1.78,1.05,1,'3C5A8C','26262B',1,'cap','E8E4DA')))]
EXP=[((2.6,3.6),-2.2),((3.5,3.0),-2.5),((-3.0,4.2),-.9),((-3.9,3.5),-.6)]
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam'));COL.objects.link(cam);S.camera=cam;cam.data.sensor_fit='VERTICAL';cam.data.sensor_height=24;cam.data.clip_start=.03
def nz(t,sd):return V(*(sum(math.sin(t*f*(1+.37*j)+sd*7.1+j*2.3+i*1.7)/(1+j) for j,f in enumerate((2.1,4.7,9.3))) for i in range(3)))/1.8
SPK={'A':[(1.92,2.62,1.),(4.22,5.30,.7),(6.28,6.85,.7),(8.15,9.25,1.),(10.32,11.4,.8)],'B':[(.75,1.6,.9),(5.28,6.25,.8),(7.25,8.0,.9)]}
def talk(n,t):
    for a,b,g in SPK[n]:
        if a<=t<=b:return g*(.30+.70*abs(math.sin((t-a)*19+.4)))*min(1,(t-a)/.05)*min(1,(b-t)/.06)
    return 0
exec(open(HERE+'/act.py').read())
def go(ts,out,pct,spp,gpu=False):
    S.render.resolution_percentage=round(pct);S.cycles.samples=spp;S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.02;S.cycles.use_denoising=True;S.cycles.max_bounces=5
    if gpu:
        p=bpy.context.preferences.addons['cycles'].preferences;p.compute_device_type='OPTIX';p.get_devices()
        for d in p.devices:d.use=d.type!='CPU'
        S.cycles.device='GPU';S.cycles.denoiser='OPTIX'
    else:S.render.threads_mode='FIXED';S.render.threads=int(os.environ.get('TH','4'))
    S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=95;t00=time.time();LIM=float(os.environ.get('LIM','1e9'))
    for n,t in ts:
        f=f'{out}/{n:04d}.jpg'
        if os.path.exists(f):continue
        if time.time()-t00>LIM:print('LIMIT',n,flush=True);return
        t0=time.time();shot(t);S.render.filepath=f;bpy.ops.render.render(write_still=True);print('F',n,round(t,2),round(time.time()-t0,1),flush=True)
    print('DONE',flush=True)
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:];os.makedirs(a[1],exist_ok=True)
    if a[0]=='s':go([(int(round(float(x)*30)),float(x)) for x in a[4:]],a[1],float(a[2]),int(a[3]))
    else:go([(i,i/30) for i in range(int(a[2]),int(a[3]))],a[1],100,int(a[4]) if len(a)>4 else 48,'GPU' in a)
