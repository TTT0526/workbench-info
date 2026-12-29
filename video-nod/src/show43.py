# THIS VIDEO I'LL SHOW YOU - one take on a plaster wall; the window light does the cutting.
# blender -b -P show.py -- OUT F0 F1 PCT SAMPLES   |   python3 show.py OUT f1+f2+.. PCT SAMPLES
import bpy,sys,math,os,time
from math import sin,cos,pi,radians
from mathutils import Vector,Matrix
A=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
OUT=A[0];FR=[int(x) for x in A[1].split('+')] if len(A)==4 else list(range(int(A[1]),int(A[2])));PCT,SMP=int(A[-2]),int(A[-1])
FONT=os.environ.get('FONT','/tmp/claude-0/s/567922471561/scratchpad/ten/fonts/Jost-400.ttf');LIM=float(os.environ.get('LIM','1e9'));T0=time.time()
GLOW=float(os.environ.get('GLOW','26'));FPS=30;SPB=FPS*60/130.61;NF=int(16.8*FPS);R=.17;GZ=16.;AZ=radians(-31.5);W=3.3;XA=-4.45;XB=1.15;WT=6.4;XT=-3.2
cl=lambda x,a=0.,b=1.:min(b,max(a,x));sm=lambda u:(lambda u:u*u*(3-2*u))(cl(u));eo=lambda u:1-(1-cl(u))**3
def back(u):u=cl(u);c=1.15;return 1+(c+1)*(u-1)**3+c*(u-1)**2
def nodf(u):return 0. if u<=0 or u>=1 else sin(pi*u**.55)**1.4
KK=lambda s:[s,s+1,s+2,s+2.75,s+3.5]
EASE={'sm':sm,'out':eo,'lin':cl,'in':lambda u:cl(u)**2}
def track(keys):                                        # (start beat, value, duration, ease) - value float or tuple
    ks=[(t,Vector(v) if isinstance(v,(tuple,list)) else float(v),d,e) for t,v,d,e in keys]
    def f(b):
        v=ks[0][1]
        for t,val,d,e in ks[1:]:
            if b<=t:break
            u=EASE[e]((b-t)/d) if d>0 else 1.;v=v.lerp(val,u) if isinstance(v,Vector) else v+(val-v)*u
        return v
    return f
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'
def pbsdf(T,c,r,metal=0,coat=0,bump=0):
    b=T.nodes.new('ShaderNodeBsdfPrincipled');b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=metal
    if coat:b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.05
    if not metal and not coat:b.inputs['Specular IOR Level'].default_value=.15
    if bump:
        t=T.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=bump[0];t.inputs['Detail'].default_value=9;bp=T.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump[1];bp.inputs['Distance'].default_value=.02
        T.links.new(t.outputs['Fac'],bp.inputs['Height']);T.links.new(bp.outputs['Normal'],b.inputs['Normal'])
    return b
def mat2(n,a,b=None):                                   # a (and optional b, mixed by the object's "gold" property)
    m=bpy.data.materials.new(n);m.use_nodes=True;T=m.node_tree;T.nodes.remove(T.nodes['Principled BSDF']);out=T.nodes['Material Output'];pa=pbsdf(T,*a)
    if b is None:T.links.new(pa.outputs[0],out.inputs[0]);return m
    pb=pbsdf(T,*b);at=T.nodes.new('ShaderNodeAttribute');at.attribute_type='OBJECT';at.attribute_name='gold';mx=T.nodes.new('ShaderNodeMixShader')
    T.links.new(at.outputs['Fac'],mx.inputs[0]);T.links.new(pa.outputs[0],mx.inputs[1]);T.links.new(pb.outputs[0],mx.inputs[2])
    ge=T.nodes.new('ShaderNodeNewGeometry');sx=T.nodes.new('ShaderNodeSeparateXYZ');T.links.new(ge.outputs['Normal'],sx.inputs[0]);lt=T.nodes.new('ShaderNodeMath');lt.operation='LESS_THAN';lt.inputs[1].default_value=-.5;T.links.new(sx.outputs['Z'],lt.inputs[0])
    ag=T.nodes.new('ShaderNodeAttribute');ag.attribute_type='OBJECT';ag.attribute_name='glow';mu=T.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';T.links.new(lt.outputs[0],mu.inputs[0]);T.links.new(ag.outputs['Fac'],mu.inputs[1])
    m2=T.nodes.new('ShaderNodeMath');m2.operation='MULTIPLY';m2.inputs[1].default_value=GLOW;T.links.new(mu.outputs[0],m2.inputs[0]);em=T.nodes.new('ShaderNodeEmission');em.inputs[0].default_value=(1.,.70,.40,1);T.links.new(m2.outputs[0],em.inputs[1])
    ad=T.nodes.new('ShaderNodeAddShader');T.links.new(mx.outputs[0],ad.inputs[0]);T.links.new(em.outputs[0],ad.inputs[1]);T.links.new(ad.outputs[0],out.inputs[0]);return m
BRASS=((.92,.58,.17),.30,1)
ML=mat2('let',((.66,.56,.46),.85,0,0,(240,.12)),BRASS);MW=mat2('wall',((.60,.50,.40),.92,0,0,(150,.22)));MD=mat2('dot',((.33,.02,.015),.18,0,1),((1.,.72,.30),.16,1))
fnt=bpy.data.fonts.load(FONT);ST={}
def only(o):
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
def bbox(o):
    v=[o.matrix_world@x.co for x in o.data.vertices];return min(p.x for p in v),max(p.x for p in v),min(p.y for p in v),max(p.y for p in v),min(p.z for p in v),max(p.z for p in v)
def rawline(txt,k,x,y,thick=float(os.environ.get('THICK','.13'))):
    c=bpy.data.curves.new('t','FONT');c.body=txt;c.font=fnt;c.extrude=thick/2/k;c.bevel_depth=.016/k;c.bevel_resolution=3;c.resolution_u=16;c.space_character=float(os.environ.get('TRACK','1.24'));o=bpy.data.objects.new('t',c);S.collection.objects.link(o)
    o.scale=(k,k,k);o.location=(x,y,0);bpy.context.view_layer.update();only(o);bpy.ops.object.convert(target='MESH');o=bpy.context.object;b=bbox(o);o.data.transform(o.matrix_world@Matrix.Translation(((x-b[0])/k,0,0)));o.matrix_world=Matrix();o.data.materials.clear();o.data.materials.append(ML);return o
def finish(o,up):
    bpy.context.view_layer.update();x0,x1,y0,y1,z0,z1=bbox(o);o.data.transform(Matrix.Translation((-(x0+x1)/2,-y0,-z0)));o.location=((x0+x1)/2,y0,0);o.rotation_mode='XYZ';o['gold']=0.;o['glow']=0.;ST[o.name]=dict(T=z1-z0,up=up,home=((x0+x1)/2,y0),x1=x1,ev=[]);return o
def letters(o,up):
    only(o);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.separate(type='LOOSE');bpy.ops.object.mode_set(mode='OBJECT');P=sorted(bpy.context.selected_objects,key=lambda q:bbox(q)[0]);G=[]
    for p in P:
        b=bbox(p)
        if G and b[1]<G[-1][1]+.02:G[-1][0].append(p)            # a hole or dot inside the previous glyph
        else:G.append([[p],b[1]])
    L=[]
    for g,_ in G:
        if len(g)>1:
            bpy.ops.object.select_all(action='DESELECT')
            for q in g:q.select_set(True)
            bpy.context.view_layer.objects.active=g[0];bpy.ops.object.join()
        L.append(finish(g[0],up))
    return L
def width(txt):
    o=rawline(txt,1,0,0);b=bbox(o);bpy.data.objects.remove(o);return b[1]-b[0],b[3]-b[2]
CAP=width('H')[1]
def jline(txt,top,up=False,wd=W,k=None,x0=0.):                # one line, justified to wd (or at scale k), cap top at `top`
    k=k or wd/width(txt)[0];cap=CAP*k;L=letters(rawline(txt,k,x0,top-cap),up);return dict(L=L,base=top-cap,top=top,cap=cap,cy=top-cap/2,x1=max(ST[o.name]['x1'] for o in L))
def ev(L,kind,t,*a,stag=0.):
    for i,o in enumerate(L):ST[o.name]['ev'].append((kind,t+stag*i)+a)
# ---------------- the wall: a title block, and a list further down
y=2.1;S1=[]
for t in ('THIS VIDEO','I\u2019LL SHOW YOU'):l=jline(t,y,wd=WT,x0=XT);S1.append(l);y=l['base']-.32
T1=(S1[0]['top'],S1[-1]['base']);BT=(XT+WT+R+.10,S1[-1]['base']+R);TC=(T1[0]+T1[1])/2
a_,b_=S1[0]['L'],S1[1]['L'];assert len(a_)==9 and len(b_)==11,(len(a_),len(b_))
ev(a_,'rise',0,stag=.05);ev(b_[:4],'rise',1,stag=.04);ev(b_[4:8],'rise',2,stag=.04);ev(b_[8:],'rise',2.75,stag=.04)
cols=(('LIGHT','SHADOW','FOCUS'),('DEPTH','GOLD','TIME'));caps={t:CAP*W/width(t)[0] for c_ in cols for t in c_};hs=[sum(caps[t] for t in c_) for c_ in cols];HH=max(hs)+2*.30;LT=-8.;LS={}
for c_,x0,h in zip(cols,(XA,XB),hs):
    gap=(HH-h)/2;y=LT
    for t in c_:l=jline(t,y,up=t=='LIGHT',x0=x0);LS[t]=l;y=l['base']-gap;l['dot']=(x0+W+R+.10,l['base']+R);print(t,len(l['L']),round(l['cap'],2),round(l['base'],2))
LB=LT-HH;LC=(LT+LB)/2;CA=XA+W/2+.2;CB=XB+W/2+.2;print('title',T1,'list',LT,LB,flush=True)
ev(LS['SHADOW']['L'],'rise',8,stag=.04);ev(LS['FOCUS']['L'],'rise',12,stag=.04)
for o,t in zip(LS['DEPTH']['L'],KK(16)):ST[o.name]['ev'].append(('drop',t))
for o,t in zip(LS['GOLD']['L'],KK(20)):ST[o.name]['ev'].append(('flip',t,True))
ev(LS['TIME']['L'],'rise',24,stag=.04)
for n,t in zip(('LIGHT','SHADOW','FOCUS','DEPTH','TIME'),KK(28)):ev(LS[n]['L'],'flip',t,False,stag=.05)
ev(LS['LIGHT']['L'],'lift',31.5)
for e in ST.values():e['ev'].sort(key=lambda q:q[1])
bpy.ops.mesh.primitive_plane_add(size=600,location=(0,-5,0));bpy.context.object.data.materials.append(MW)
bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=R);BALL=bpy.context.object;bpy.ops.object.shade_smooth();BALL.data.materials.append(MD);BALL['gold']=0.
# ---------------- light: sun elevation, window edges (l,r,b,t on the wall), mullions
EL=track([(0,44,0,'sm'),(9,35,.35,'out'),(10,27,.35,'out'),(10.75,20,.35,'out'),(11.5,14,.35,'out'),(11.9,40,.9,'sm'),(15.6,44,.5,'sm'),(23.5,30,.5,'sm'),(28,26,.35,'out'),(29,22,.35,'out'),(30,18,.35,'out'),(30.75,14,.35,'out'),(31.5,10,.35,'out')])
AZT=track([(0,-31.5,0,'sm')]+[(t,-31.5-72*(i+1),.42,'out') for i,t in enumerate(KK(24))])
def sund(b):e=radians(EL(b));a=radians(AZT(b));return Vector((cos(e)*cos(a),cos(e)*sin(a),-sin(e)))
lL=LS['LIGHT'];xs=[ST[o.name]['x1']+.12 for o in lL['L']];xs[-1]=XA+W+.62;sl=XA-.32
WIN=track([(0,(XT-.35,XT+WT+.75,T1[1]-.7,T1[0]+.45),0,'sm'),(3.45,(sl,sl+.01,lL['base']-.4,lL['top']+.3),.5,'sm')]+[(t,(sl,x,lL['base']-.4,lL['top']+.3),.3,'out') for t,x in zip(KK(4),xs)]+
          [(7.62,(sl,XA+W+1.7,LS['SHADOW']['base']-1.3,LS['SHADOW']['top']+.3),.4,'sm'),(11.6,(sl,XA+W+.75,LS['FOCUS']['base']-.45,LT+.3),.5,'sm'),(15.62,(XA-.6,XB+W+40,LB-40,LT+.55),.45,'out')])
MUL=track([(0,(.5,0.),0,'sm'),(3.45,(1.4,.9),.5,'sm')])
SUNE=track([(0,1,0,'sm'),(32,0,.12,'lin')]);GLW=track([(0,0,0,'sm'),(31.95,1,.2,'out'),(34.05,0,.06,'lin')])
# ---------------- ball
LD=[(4,lL['dot'],2.6,.55),(8,LS['SHADOW']['dot'],.8,.5),(12,LS['FOCUS']['dot'],.8,.5),(16,LS['DEPTH']['dot'],2.2,.55),(20,LS['GOLD']['dot'],.9,.5),(23.5,LS['GOLD']['dot'],.5,.45),(24,LS['TIME']['dot'],.9,.5)]+[(t,LS['TIME']['dot'],.3,.4) for t in KK(28)]
def ball(b):
    p=BT
    for i,(t,q,h,d) in enumerate(LD):
        if b>=t:p=q;continue
        if b>t-d:u=(b-(t-d))/d;return Vector((p[0]+(q[0]-p[0])*u,p[1]+(q[1]-p[1])*u,R+h*4*u*(1-u)))
        break
    return Vector((p[0],p[1],R))
# ---------------- camera
c=lambda n:LS[n]['cy']
CBc=(LS['DEPTH']['top']+LS['TIME']['base'])/2;cl_=c('LIGHT')
EYE=track([(0,(.3,TC-4.2,19.8),0,'sm'),(0,(.3,TC-4.0,18.7),3.5,'lin'),(3.45,(CA+.1,cl_-.35-3.2,15.),.7,'sm'),(7.5,(CA+.1,c('SHADOW')-.3-3.2,15.),.7,'sm'),(11.45,(CA+.3,c('FOCUS')-11.5,10.5),.9,'sm'),(14.9,(CB+.1,CBc-3.4,16.),1.1,'sm'),
           (19.5,(CB+1.1,CBc-4.6,15.6),1.4,'sm'),(23.5,(CB,CBc-3.2,16.2),1.0,'sm'),(27.5,(.5,LC-5.8,27.),1.4,'sm'),(29,(2.0,LC-7.0,26.),3,'sm'),(32,(CA+.1,cl_-3.6,15.5),2.4,'out')])
TGT=track([(0,(.2,TC,0),0,'sm'),(3.45,(CA,cl_-.35,0),.7,'sm'),(7.5,(CA,c('SHADOW')-.3,0),.7,'sm'),(11.45,(CA,c('SHADOW')-.1,0),.9,'sm'),(14.9,(CB,CBc,0),1.1,'sm'),(27.5,(.2,LC,0),1.4,'sm'),(32,(CA,cl_,0),2.4,'out')])
FOC=track([(0,(.2,TC,0),0,'sm'),(3.45,(CA,cl_,0),.7,'sm'),(7.5,(CA,c('SHADOW'),0),.7,'sm'),(11.5,(CA,cl_,0),.5,'sm'),(13,(CA,c('SHADOW'),0),.45,'out'),(14,(CA,c('FOCUS'),0),.45,'out'),(15,(CB,CBc,0),1,'sm'),(27.5,(.2,LC,0),1.4,'sm'),(32,(CA,cl_,0),2.4,'out')])
LNF=track([(0,1.4,0,'sm'),(11.5,math.log(.055),.6,'sm'),(14.9,1.4,1.0,'sm')])            # log f-stop
cam=bpy.data.cameras.new('c');cam.lens=85;cam.sensor_fit='HORIZONTAL';cam.sensor_width=36;co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co;cam.dof.use_dof=True;co.rotation_mode='QUATERNION'
sun=bpy.data.lights.new('s','SUN');sun.angle=radians(.7);so=bpy.data.objects.new('s',sun);S.collection.objects.link(so);so.rotation_mode='QUATERNION'
fl=bpy.data.lights.new('f','AREA');fl.size=14;fl.color=(.80,.74,.78);fo=bpy.data.objects.new('f',fl);S.collection.objects.link(fo);fo.rotation_mode='QUATERNION'
def plane(sx,sy):
    bpy.ops.mesh.primitive_plane_add(size=1);o=bpy.context.object;o.scale=(sx,sy,1);o.visible_camera=False;o.visible_glossy=False;return o
BIG=700;GT,GB,GL,GR=plane(BIG,BIG),plane(BIG,BIG),plane(BIG,BIG),plane(BIG,BIG);MV,MH1,MH2=plane(.11,BIG),plane(BIG,.11),plane(BIG,.11)
import random;random.seed(11);LV=[];LF=[]
def poly(p):n=len(LV);LV.extend([tuple(q) for q in p]);LF.append(list(range(n,n+len(p))))
for bi in range(5):
    a=radians(196+bi*17+random.uniform(-5,5));p=Vector((3.2,-.2-bi*.75,0));dv=Vector((cos(a),sin(a),0))
    for sg in range(10):
        q=p+dv*.42;n=Vector((-dv.y,dv.x,0));poly([p+n*.02,q+n*.016,q-n*.016,p-n*.02]);p=q;dv=Matrix.Rotation(radians(random.uniform(-10,10)),3,'Z')@dv
        for sd in(-1,1):
            if random.random()<.85:
                la=math.atan2(dv.y,dv.x)+sd*radians(random.uniform(32,68));ld=Vector((cos(la),sin(la),0));ln=Vector((-ld.y,ld.x,0));Lh=random.uniform(.40,.66)
                poly([p+ld*Lh*(1-cos(t))/2+ln*Lh*.30*sin(t)*(.55+.45*cos(t/2)) for t in [2*pi*k/14 for k in range(14)]])
lm=bpy.data.meshes.new('leaf');lm.from_pydata(LV,[],LF);LEAF=bpy.data.objects.new('leaf',lm);S.collection.objects.link(LEAF);LEAF.visible_camera=False;LEAF.visible_glossy=False;LZ=7.
LPOS=track([(0,(34,LS['SHADOW']['base']-.2,0),0,'sm'),(7.5,(XA+W-1.3,LS['SHADOW']['base']-.2,0),.6,'out'),(11.55,(34,LS['SHADOW']['base']-.2,0),.7,'in')])
w=bpy.data.worlds.new('w');w.use_nodes=True;WT=w.node_tree;bg=WT.nodes['Background'];bg.inputs[0].default_value=(.03,.027,.027,1);bg2=WT.nodes.new('ShaderNodeBackground');bg2.inputs[0].default_value=(1.,.88,.70,1)
lp=WT.nodes.new('ShaderNodeLightPath');mx=WT.nodes.new('ShaderNodeMixShader');WT.links.new(lp.outputs['Is Glossy Ray'],mx.inputs[0]);WT.links.new(bg.outputs[0],mx.inputs[1]);WT.links.new(bg2.outputs[0],mx.inputs[2]);WT.links.new(mx.outputs[0],WT.nodes['World Output'].inputs[0]);S.world=w
def state(e,b,d):
    T=e['T']+.03;x,y=e['home'];z=0. if e['up'] else -T;rx=ry=g=0.
    for q in e['ev']:
        k,t=q[0],q[1]
        if k=='rise':
            u=(b-(t-.10))/.36
            if u>0:z=-T*(1-back(u))
        elif k=='drop':
            u=(b-(t-.8))/.8
            if u>=1:v=cl((b-t)/.4);z=.14*sin(pi*v)*(1-v)
            elif u>0:Lr=15*(1-u*u);x+=-d.x*Lr+6*(1-u)**2;y+=-d.y*Lr;z=-d.z*Lr
        elif k=='flip':
            u=(b-(t-.62))/.62
            if u>=1:z=0.;g=1.
            elif u>0:z=(-T*(1-cl(u/.25)) if q[2] else 0.)+.9*sin(pi*u);ry=2*pi*sm((u-.12)/.88);g=cl((u-.36)/.2)
        elif k=='nod':rx+=q[2]*nodf((b-t)/q[3])
        elif k=='lift':
            u=(b-t)/.45
            if u>0:z=.2*sm(u)
    return x,y,z,rx,ry,g
def quat(o,v,key):
    q=v.to_track_quat('-Z','Y');p=PQ.get(key)
    if p is not None and p.dot(q)<0:q.negate()
    PQ[key]=q.copy();o.rotation_quaternion=q
PQ={};OB={n:bpy.data.objects[n] for n in ST};GLS={o.name for o in LS['LIGHT']['L']}
for f in range(NF+1):
    b=f/SPB;d=sund(b)
    for n,e in ST.items():
        o=OB[n];x,y,z,rx,ry,g=state(e,b,d);o.location=(x,y,z);o.rotation_euler=(rx,ry,0);o['gold']=g;o['glow']=GLW(b) if n in GLS else 0.;o.keyframe_insert('["glow"]',frame=f);o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_euler',frame=f);o.keyframe_insert('["gold"]',frame=f)
    BALL.location=ball(b);BALL['gold']=sm((b-23.2)/.3);BALL.keyframe_insert('location',frame=f);BALL.keyframe_insert('["gold"]',frame=f)
    e_,g_=EYE(b),TGT(b);co.location=e_;quat(co,g_-e_,'c');co.keyframe_insert('location',frame=f);co.keyframe_insert('rotation_quaternion',frame=f)
    cam.dof.focus_distance=(e_-FOC(b)).length;cam.dof.aperture_fstop=math.exp(LNF(b));cam.dof.keyframe_insert('focus_distance',frame=f);cam.dof.keyframe_insert('aperture_fstop',frame=f)
    E=SUNE(b);el=EL(b);k=cl((el-10)/30);quat(so,d,'s');so.keyframe_insert('rotation_quaternion',frame=f);sun.energy=6.5*E*(.69/max(.08,sin(radians(el))))**.6;sun.color=(1.,.50+.30*k,.26+.32*k);sun.keyframe_insert('energy',frame=f);sun.keyframe_insert('color',frame=f)
    fo.location=g_+Vector((5,-7,7));quat(fo,Vector((-5,7,-7)),'f');fl.energy=700*E;fo.keyframe_insert('location',frame=f);fo.keyframe_insert('rotation_quaternion',frame=f);fl.keyframe_insert('energy',frame=f)
    for nd,v in((bg,E),(bg2,.85*E)):nd.inputs[1].default_value=v;nd.inputs[1].keyframe_insert('default_value',frame=f)
    l,r,bt,tp=WIN(b);mv,mh=MUL(b);sh=Vector((d.x,d.y,0))*(GZ/d.z);cy=(bt+tp)/2;H=BIG/2
    LEAF.location=LPOS(b)+sh*(LZ/GZ)+Vector((0,0,LZ));LEAF.rotation_euler=(0,0,sum(.06*(-1)**i*nodf((b-t)/.7) for i,t in enumerate(KK(8))));LEAF.keyframe_insert('location',frame=f);LEAF.keyframe_insert('rotation_euler',frame=f)
    for o,p in((GT,(0,tp+H,GZ)),(GB,(0,bt-H,GZ)),(GL,(l-H,cy,GZ)),(GR,(r+H,cy,GZ)),(MV,(l+(r-l)*mv,cy,GZ+.01)),(MH1,((l+r)/2,cy+(tp-bt)*mh,GZ+.01)),(MH2,((l+r)/2,cy-(tp-bt)*mh,GZ+.01))):
        o.location=Vector(p)+sh;o.keyframe_insert('location',frame=f)
S.render.engine='CYCLES';S.cycles.samples=SMP;S.cycles.use_denoising=True;S.render.resolution_x=1080;S.render.resolution_y=810;S.render.resolution_percentage=PCT;S.render.fps=FPS;S.frame_start=0;S.frame_end=NF
S.render.use_motion_blur=True;S.render.motion_blur_shutter=.5
S.render.use_persistent_data=True
try:S.cycles.denoising_use_gpu=True
except Exception as e:print('dn',e)
if os.environ.get('GPU'):
    try:
        p=bpy.context.preferences.addons['cycles'].preferences;p.compute_device_type=os.environ['GPU'];p.get_devices()
        for dv in p.devices:dv.use=dv.type!='CPU'
        S.cycles.device='GPU';print('GPU',[(dv.name,dv.use) for dv in p.devices])
    except Exception as e:print('gpu fail',e)
else:S.render.threads_mode='FIXED';S.render.threads=4
try:S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
except Exception as e:print('look',e)
S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=95;os.makedirs(OUT,exist_ok=True);print('BUILT',round(time.time()-T0,1),'objects',len(ST),flush=True)
for f in FR:
    p=os.path.join(os.path.abspath(OUT),f'{f:04d}.jpg')
    if os.path.exists(p):continue
    if time.time()-T0>LIM:print('LIMIT at',f);break
    t1=time.time();S.frame_set(f);S.render.filepath=p;bpy.ops.render.render(write_still=True);print('FRAME',f,round(time.time()-t1,1),flush=True)
print('DONE',len([f for f in FR if os.path.exists(os.path.join(os.path.abspath(OUT),f'{f:04d}.jpg'))]),'of',len(FR),flush=True)
