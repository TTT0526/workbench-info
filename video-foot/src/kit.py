import bpy,math,numpy as np,time,os,sys
from mathutils import Vector,Matrix
HERE="/tmp/claude-0/s/567922471561/scratchpad/v3"
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;COL=S.collection
def lin(h):
    c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple([x/12.92 if x<.04 else((x+.055)/1.055)**2.4 for x in c]+[1])
def mat(name,c,r=.6,**k):
    m=bpy.data.materials.new(name);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=c if len(c)==4 else (*c,1);b.inputs['Roughness'].default_value=r
    for a,v in k.items():b.inputs[a.replace('_',' ')].default_value=v
    return m
def bump(m,scale,strength,kind='ShaderNodeTexNoise',detail=4,coord='Object',stretch=(1,1,1)):
    nt=m.node_tree;b=nt.nodes['Principled BSDF'];t=nt.nodes.new(kind);tc=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=stretch
    t.inputs['Scale'].default_value=scale
    if 'Detail' in t.inputs:t.inputs['Detail'].default_value=detail
    bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=strength;bu.inputs['Distance'].default_value=.01;nt.links.new(tc.outputs[coord],mp.inputs[0]);nt.links.new(mp.outputs[0],t.inputs['Vector']);nt.links.new(t.outputs[0],bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal']);return t
def vary(m,c1,c2,scale,stretch=(1,1,1)):
    nt=m.node_tree;b=nt.nodes['Principled BSDF'];t=nt.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=scale;t.inputs['Detail'].default_value=6;tc=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=stretch
    r=nt.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.32;r.color_ramp.elements[1].position=.68;r.color_ramp.elements[0].color=c1;r.color_ramp.elements[1].color=c2
    nt.links.new(tc.outputs['Object'],mp.inputs[0]);nt.links.new(mp.outputs[0],t.inputs['Vector']);nt.links.new(t.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],b.inputs['Base Color'])
def mesh(name,v,f,m=None,smooth=True):
    me=bpy.data.meshes.new(name);me.from_pydata([tuple(x) for x in v],[],[tuple(x) for x in f]);o=bpy.data.objects.new(name,me);COL.objects.link(o)
    if smooth:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if m:me.materials.append(m)
    return o
def box(name,c,s,m,bev=.012,rot=(0,0,0)):
    x,y,z=[a/2 for a in s];v=[(i*x,j*y,k*z) for i in(-1,1) for j in(-1,1) for k in(-1,1)];f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    o=mesh(name,v,f,m,False);o.location=c;o.rotation_euler=rot
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3
    return o
def area(loc,tgt,size,e,c,sy=None):
    l=bpy.data.lights.new('l','AREA');l.size=size;l.energy=e;l.color=c
    if sy:l.shape='RECTANGLE';l.size_y=sy
    o=bpy.data.objects.new('l',l);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();COL.objects.link(o);return o
# ---------- smooth tube sweep with stable topology
def cr(P,n):
    P=np.asarray(P,float);k=len(P);t=np.linspace(0,k-1,n);i=np.clip(t.astype(int),0,k-2);u=(t-i)[:,None]
    g=lambda j:P[np.clip(j,0,k-1)]
    p0,p1,p2,p3=g(i-1),g(i),g(i+1),g(i+2);return .5*(2*p1+(p2-p0)*u+(2*p0-5*p1+4*p2-p3)*u**2+(3*p1-p0-3*p2+p3)*u**3)
def frames(C):
    T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;N=np.zeros_like(T);a=np.array([0,0,1.]) if abs(T[0,2])<.9 else np.array([0,1.,0]);N[0]=a-T[0]*(a@T[0])
    for i in range(1,len(T)):N[i]=N[i-1]-T[i]*(N[i-1]@T[i])
    N/=np.linalg.norm(N,axis=1)[:,None]+1e-9;return T,N,np.cross(T,N)
class Tube:
    def __init__(s,name,m,n=28,k=20):
        s.n,s.k=n,k;f=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k)]+[tuple(range(k))[::-1],tuple((n-1)*k+j for j in range(k))]
        s.o=mesh(name,np.zeros((n*k,3)),f,m)
    def set(s,P,R,squash=None):
        C=cr(P,s.n);r=np.maximum(1e-4,cr(np.asarray(R,float)[:,None],s.n)[:,0]);u=np.linspace(0,1,s.n)
        T,N,B=frames(C);a=np.linspace(0,2*np.pi,s.k,endpoint=False);V=C[:,None]+r[:,None,None]*(np.cos(a)[None,:,None]*N[:,None]+np.sin(a)[None,:,None]*B[:,None])
        s.V=V;s.C=C;s.T=T;s.r=r;s.o.data.vertices.foreach_set('co',V.astype('f').ravel());s.o.data.update();return s
class Fur:
    """hairs rooted on a Tube; rebuilt every frame from (u,a)"""
    def __init__(s,name,m,cnt,length,rad=.0016,seg=5,seed=0,lay=.55,umax=1.):
        g=np.random.default_rng(seed);s.u=g.random(cnt)*umax;s.a=g.random(cnt);s.L=length*(.55+.7*g.random(cnt));s.j=g.normal(size=(cnt,3));s.seg=seg;s.lay=lay
        s.cv=bpy.data.hair_curves.new(name);s.cv.add_curves([seg]*cnt);s.o=bpy.data.objects.new(name,s.cv);COL.objects.link(s.o);s.cv.materials.append(m)
        r=np.tile(rad*np.linspace(1,.12,seg),cnt).astype('f');at=s.cv.attributes.get('radius') or s.cv.attributes.new('radius','FLOAT','POINT');at.data.foreach_set('value',r)
    def set(s,t,grav=.25,jit=.28,scale=1.,flow=1.):
        n,k=t.n,t.k;x=s.u*(n-1.001);i=x.astype(int);fx=(x-i)[:,None];y=s.a*k;j=y.astype(int)%k;fy=(y-np.floor(y))[:,None];j2=(j+1)%k;V=t.V
        p=(V[i,j]*(1-fx)+V[i+1,j]*fx)*(1-fy)+(V[i,j2]*(1-fx)+V[i+1,j2]*fx)*fy
        c=t.C[i]*(1-fx)+t.C[i+1]*fx;N=p-c;N/=np.linalg.norm(N,axis=1)[:,None]+1e-9
        d=N*(1-s.lay)+t.T[i]*s.lay*flow+s.j*jit*.5;d/=np.linalg.norm(d,axis=1)[:,None]
        L=(s.L*scale)[:,None];q=np.linspace(0,1,s.seg)[None,:,None]
        P=p[:,None]-N[:,None]*.003+d[:,None]*L[:,None]*q+np.array([0,0,-1.])*grav*L[:,None]*q**2+N[:,None]*L[:,None]*.25*np.sin(q*2.2)
        s.cv.position_data.foreach_set('vector',P.astype('f').ravel());s.o.data.update_tag()
class Eye:
    """glowing eye: texture on a curved card"""
    N=192
    def __init__(s,name,col,strength):
        n=s.N;s.col=np.array(col);s.im=bpy.data.images.new(name,n,n,alpha=True,float_buffer=False)
        g=17;v=[];f=[];
        for i in range(g):
            for j in range(g):
                x=j/(g-1)*2-1;y=i/(g-1)*2-1;v.append((x,-.38*math.sqrt(max(0,1-.42*(x*x+y*y))),y))
        for i in range(g-1):
            for j in range(g-1):f.append((i*g+j,i*g+j+1,(i+1)*g+j+1,(i+1)*g+j))
        m=bpy.data.materials.new(name);nt=m.node_tree;nt.nodes.clear();o=nt.nodes.new('ShaderNodeOutputMaterial');mx=nt.nodes.new('ShaderNodeMixShader');tr=nt.nodes.new('ShaderNodeBsdfTransparent');em=nt.nodes.new('ShaderNodeEmission');t=nt.nodes.new('ShaderNodeTexImage');t.image=s.im;s.tn=t;t.extension='CLIP';em.inputs[1].default_value=strength;s.em=em
        nt.links.new(t.outputs[0],em.inputs[0]);nt.links.new(t.outputs[1],mx.inputs[0]);nt.links.new(tr.outputs[0],mx.inputs[1]);nt.links.new(em.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],o.inputs[0])
        s.o=mesh(name,v,f,m);uv=s.o.data.uv_layers.new();co=np.array(v)
        for l in s.o.data.loops:uv.data[l.index].uv=((co[l.vertex_index,0]+1)/2,(co[l.vertex_index,2]+1)/2)
        y,x=np.mgrid[0:n,0:n];s.x=(x+.5)/n*2-1;s.y=(y+.5)/n*2-1
    def draw(s,open_=1.,slant=0.,happy=0.,px=0.,py=0.,pr=.42,slit=1.):
        x,y=s.x,s.y;aa=s.N/2;c=lambda d:np.clip(.5-d*aa,0,1);d=np.hypot(x,y)-.93;up=y-(-.95+1.9*open_-slant*x*.75-(.0 if happy else .12)*x*x);lo=(-.95+happy*1.25-happy*1.1*x*x)-y
        a=c(np.maximum(np.maximum(d,up),lo));p=c(np.hypot((x-px)/slit,y-py)-pr);h=c(np.hypot(x-px+.17,y-py-.2)-.12)
        rim=np.clip(1-np.hypot(x-px,y-py)*.45,0.35,1)[...,None];im=np.zeros((s.N,s.N,4),'f');im[...,:3]=s.col*rim;im[...,:3]*=(1-p[...,None]);im[...,:3]+=h[...,None]*p[...,None]*np.array([1,.95,.8]);im[...,3]=a
        s.c=getattr(s,'c',0)+1;s.im=bpy.data.images.new(f'{s.o.name}_{s.c}',s.N,s.N,alpha=True);s.im.pixels.foreach_set(im.ravel());s.im.update();s.tn.image=s.im
def look(o,eye,tgt,roll=0):
    o.location=eye;q=(Vector(tgt)-Vector(eye)).to_track_quat('-Z','Y');o.rotation_euler=(q.to_matrix()@Matrix.Rotation(roll,3,'Z')).to_euler()
